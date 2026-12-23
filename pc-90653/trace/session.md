# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90653. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T08:08:55 to 2026-12-23T08:52:02.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T08:08:55

[Instruction text removed. It starts the work on PC-90653 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T08:08:58

````
command:
cd /WORK; date -u; ls -la . input out; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md; python3 -I /TOOLS/list_issues.py PC-90653 | head -40
````

### TOOL CALL Bash  2026-12-23T08:08:59

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md; grep -o '"[a-z_]*issue": *[^,]*' input/problem.json
````

### TOOL RESULT  2026-12-23T08:08:59

````
Wed Dec 23 08:08:58 UTC 2026
.:
total 80
drwxrwxr-x   7 user user  4096 Dec 23 08:08 .
drwxrwxr-x 137 user user  4096 Dec 23 08:00 ..
-rw-rw-r--   1 user user  4595 Dec 23 07:44 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 23 07:43 code
drwxrwxr-x   2 user user  4096 Dec 23 07:42 dl
drwxrwxr-x   2 user user  4096 Dec 23 07:38 input
drwxrwxr-x   2 user user  4096 Dec 23 07:44 out
-rw-rw-r--   1 user user  3847 Dec 23 07:44 notes_plan.md
-rw-rw-r--   1 user user  8204 Dec 23 08:08 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 23 07:43 runs

input:
total 48
drwxrwxr-x 2 user user 4096 Dec 23 07:38 .
drwxrwxr-x 7 user user 4096 Dec 23 08:08 ..
-rw-rw-r-- 1 user user    2 Dec 23 07:38 accepted_results.json
-rw-rw-r-- 1 user user 6475 Dec 23 07:38 problem.json
-rw-rw-r-- 1 user user 6241 Dec 23 07:38 proposal_comments.md
-rw-rw-r-- 1 user user 8575 Dec 23 07:38 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 23 07:38 related_index.md
-rw-rw-r-- 1 user user    2 Dec 23 07:38 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 07:44 .
drwxrwxr-x 7 user user 4096 Dec 23 08:08 ..
-rw-rw-r-- 1 user user  923 Dec 23 08:08 log.md
-rw-rw-r-- 1 user user 1594 Dec 23 08:08 sources.md
   39   612  3847 notes_plan.md
   44   761  4595 notes_statement.md
  115  1281  8204 notes_literature.md
  198  2654 16646 total
[setup line removed]

The odds are for a full refutation that a strict reviewer accepts. A derived and numerically tested refutation without a complete proof is more likely (rough guess 35 percent).

## Main target
Refute the 10/81 expansion for u = 0 (the pure Gaussian density). Proposed reason: at order zeta, exchange contains a nonlocal term carried by classical trajectories at the Fermi level. It comes from pairs with |x-y| of the order of the system size. It has the same order as the gradient term and is not a function of the local gradient alone. Give the corrected order-zeta formula.

[section on alternative targets removed]

## The bar
- No earlier issue and no accepted result on this problem (`input/related_index.md`, `input/accepted_results.json`).
- Lewin, Lieb, Seiringer, arXiv:1903.04046: rigorous LDA for the grand-canonical functional. The gradient term is only conjectured there.
- Perdew et al., arXiv:2610.07201 (abstract): argues for the coefficient 10/7 of Sham's value, which is 10/81. No rigorous remainder.
- Argaman et al., arXiv:2204.01030 (abstract): in large-Z atoms the Z ln Z coefficient is conjectured to be 2.7 times the gradient-expansion one. This already shows failure for atoms, but not for this class.
- arXiv:2311.09013, Eq. (28): exact harmonic-trap exchange with an N^(1/2) ln N term.
- Two quick searches found no paper with the trajectory term. The search was short, so repeat it.

## Open statement
- arXiv:2610.07201, abstract: "An old but recurring question in ground-state density functional theory, relevant to the construction of density functional approximatio
[... 1757 more characters cut ...]
````

### TOOL RESULT  2026-12-23T08:08:59

````
# Brief for PC-90653

## Exact statement
Atomic units, R^3. rho_u(x) = 2 exp(-|x|^2 - u(x)) / Z_u, with Z_u = int exp(-|x|^2-u). u is real, radial, smooth, compactly supported in 1/2<|x|<2, and max over |alpha|<=6 of sup|d^alpha u| <= 1/10. u = 0 is allowed.
Scaling: rho_zeta(x) = zeta^2 rho(zeta^(1/3) x), integer zeta >= 1, total mass 2 zeta.
Per spin, gamma is a rank-zeta orthogonal projector with finite kinetic energy and diagonal rho_zeta/2. K = minimizers of Tr(-Delta gamma)/2 under these constraints.
E_x^min = inf over gamma_up, gamma_down in K of -(1/2) sum_sigma iint |gamma_sigma(x,y)|^2/|x-y|.
Existence of minimizers and finiteness must be justified. Pure projectors only, no ensembles. Bare Coulomb, no regulator.
Prove or refute, for every fixed rho in the class:
E_x^min = -C_x int rho_zeta^(4/3) - (10 C_x/81) int rho_zeta^(4/3) s_zeta^2 + o(zeta),
C_x = (3/4)(3/pi)^(1/3), s = |grad rho|/(2 (3 pi^2)^(1/3) rho^(4/3)).
Success by refutation: a nonzero extra contribution of order zeta or larger for one member of the class. A corrected formula is welcome. Formal gradient algebra, ensembles or semilocal models do not count.

## The bar
See "The bar" in the plan. Nothing accepted, no earlier issue. LDA is rigorous only for the grand-canonical functional (1903.04046). The atomic factor 2.7 is a conjecture (2204.01030).

## Candidate mechanism (my derivation, heuristic, not proved)
Spinless, k(x)^2 = 2(mu - v(x)), units hbar = m = 1. In the bulk the locally averaged |gamma|^2 is a sum over Fermi-level trajectories X(t) from x:
<|gamma(x,y)|^2> d^3y = k(x) dOmega dt / (8 pi^4 t^2).
Free check: k^2/(8 pi^4 r^4). The order-zeta term is then
E2[v] = -(1/(16 pi^4)) int d^3x k int dOmega fp int_0^inf dt / (t^2 |X(t)-x|) + a int |grad v|^2/k^2.
Finite part: cut at t = 1/k^2 and drop the 1/t^3 power term. The 1/t log term integrates to a total derivative (checked by hand).
Let L = int |grad v|^2/k^2. In units of 1/(144 pi^3) per L:
- the change of the LDA term from the hbar^2 density correction is +3 (density correction -(1/(24 pi^2)) [lap v/k + |grad v|^2/(2k^3)]),
- the 10/81 gradient term is -5, so a valid gradient expansion needs E2 = -2 L at fixed potential.

## What was computed
`code/traj.py` (log `runs/traj.log`) and `code/scal.py` (logs `runs/scal1.log` to `scal5.log`). Values are the trajectory part divided by L, same units, without a.
- Linear potential: J = -0.52361 (close to -pi/6), so the trajectory part is +1.5.
- Weak bump k^2 = 1 +- eps exp(-r^2), averaged over sign: -4.64 at R = 6 for eps = 0.1 and 0.03, and -4.77 at R = 10 for eps = 0.1 and 0.3. R is the outer cutoff and is not fully converged. By scaling, the second-order response is one constant times q^2, so this number should be universal.
- Gaussian density, k^2 = exp(-2r^2/3): about -8.0 (logged E2/L of -14.02 includes a = -6).
- The difference between -8.0 and about -4.8 does not depend on a. If the functional is right, no single coefficient fits both, and the expansion fails for u = 0. If a is fixed by 10/81 in linear response (a near 2.8), the beyond-LDA term for the Gaussian is about 1.6 times the 10/81 term.
- The "ratio" columns in `runs/traj.log` used a = -6. That value ignored periodic refocusing in the harmonic trap. Do not quote them.

## Unresolved conflict (do this first)
Harmonic trap, arXiv:2311.09013 Eq. (28): the total log term is -(1/(32 pi^3)) L = -4.5 units. My hand count gives -3 of it to periodic refocusing, leaving -1.5 at the edge. With +1.5 from the linear potential this gives a = -3. Linear response with 10/81 needs a near +2.8. Suspects: the refocusing count, a missing term in the functional, the finite-part convention, or the constant 10/81 itself in this order of limits. An independent orbital sum for a smooth non-harmonic well will decide.

## Source notes
- arXiv:2610.07201: abstract read, text searched by keyword. Full text in `dl/2610.txt`. Argues for 10/81. No rigorous theorem seen, not read in full.
- arXiv:2311.09013: abstra
[... 8804 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:11:04

````
command:
cd /WORK; tail -5 runs/traj.log; for i in 1 5; do tail -4 runs/scal$i.log; done; wc -l code/*.py; head -60 code/scal.py; P=/TOOLS/read_paper.py; python3 -I $P 2311.09013 --lines 322-380 | cut -c1-900; cat out/log.md; nproc; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
````

### TOOL CALL Bash  2026-12-23T08:11:04

````
command:
cd /WORK; python3 -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:3500])"; tail -c 3500 input/proposal_comments.md
````

### TOOL RESULT  2026-12-23T08:11:05

````
J -0.5236111420238716 a -6.0000354271996486
gauss 20 16 E2/L -13.960887256635198 ratio beyondLDA/GEA 3.392177451327039
bump 0.3 20 16 E2/L -10.63562315866585 ratio 2.7271246317331697 parts -0.7146490244552254 -0.5376438123491761 0.12022896345517656 0.1499186228592585
gauss 32 28 E2/L -14.016509370803112 ratio beyondLDA/GEA 3.403301874160623
bump 0.3 32 28 E2/L -10.635377535464885 ratio 2.727075507092977 parts -0.7146433737436937 -0.5375831861075779 0.12022897915643643 0.14991862389069094
eps 0.1 R 6.0 20 14 second-order nonlocal/L -4.643160297970474 first-order part/eps -0.4776123453371121
eps 0.1 R 10.0 28 18 second-order nonlocal/L -4.775189044777647 first-order part/eps -0.14879244234128858
   7 code/scal.py
  55 code/traj.py
  62 total
import sys; sys.path.insert(0,sys.argv[1])
from traj import *
e,R,nr,nc=float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
class P:
    map=staticmethod(lambda f,a,chunksize=1:list(map(f,a)))
q1,L1=run('b',e,R,nr,nc,P); q2,L2=run('b',-e,R,nr,nc,P)
print('eps',e,'R',R,nr,nc,'second-order nonlocal/L',(q1+q2)/(L1+L2),'first-order part/eps',(q1-q2)/2/e,flush=True)
  322: Below we restrict to the case $n<d+2$.
  323: 
  324: Our main results are as follows.
  325: We calculate $E_{N}^{\left(1\right)}$ exactly for any $N$ for which the energy shells are all full (see above), and for power law interaction $W(\mathbold{x},\mathbold{y})=|\mathbold{x}-\mathbold{y}|^{-n}$
  326: for any $0<n<d+2$ (note that $n$ can be a real number). The explicit formula are given in Eqs. ( 52 ) and ( 53 ) below,
  327: as well as in Eqs. ( 55 ) and ( 56 ), where
  328: $M$ is related to $N$ by Eq. ( 6 ), and $E_{N}^{\left(1\right)}=\frac{1}{2}(F_{M}-G_{M})$.
  329: 
  330: For $n=1$, which we refer to hereafter as the Coulomb interaction (since it indeed corresponds to the electrostatic interaction in $d=3$ and also in lower-dimensional systems embedded in three-dimensional space), we analyze the asymptotic behavior of $E_{N}^{\left(1\right)}$ at $N\gg 1$. In $d=1$, we find that
  331: 
  332: $E_{N}^{\left(1\right)}\simeq\frac{8\sqrt{2}\,N^{3/2}\left(3\ln N+3\gamma-14+18\ln 2\right)}{9\pi^{2}}\,,$
  333: 
  334: (24)
  335: 
  336: where $\gamma=0.577\dots$ is the Euler constant.
  337: For $d>1$ we can analyze the direct and exchange terms separately (because they do not diverge). In $d=2$, we obtain
  338: 
  339: $\displaystyle F_{N}$
  340: $\displaystyle\simeq$
  341: $\displaystyle\frac{1024\times 2^{1/4}N^{7/4}}{315\pi}+\frac{2^{5/4}N^{3/4}}{45\pi},$
  342: 
  343: (25)
  344: 
  345: $\displaystyle G_{N}$
  346: $\displaystyle\simeq$
  347: $\displaystyle\frac{1}{\pi\sqrt{2}}\left[\frac{64\times 2^{1/4}}{15}N^{5/4}+\frac{3\ln\left(2N\right)+6c_{2}-8}{12\times 2^{3/4}}N^{1/4}\right]$
  348: 
  349: (26)
  350: 
  351: and in $d=3$ we find
  352: 
  353: $\displaystyle F_{N}$
  354: $\displaystyle\simeq$
  355: $\displaystyle\frac{131072\times 2^{1/3}N^{11/6}}{17325\times 3^{1/6}\pi^{2}}-\frac{128\times 2^{2/3}N^{7/6}}{945\times 3^{5/6}\pi^{2}}+\frac{67\sqrt{N}}{2100\sqrt{3}\pi^{2}}\,,$
  356: 
  357: (27)
  358: 
  359: $\displaystyle G_{N}$
  360: $\displaystyle\simeq$
  361: $\displaystyle\frac{2}{\pi^{2}}\left[\frac{64\times 2^{2/3}3^{1/6}}{35}N^{7/6}+\frac{5\ln\left(6N\right)+15c_{3}-176}{30\sqrt{3}}\sqrt{N}\right]$
  362: 
  363: (28)
  364: 
  365: where
  366: 
  367: $c_{2}=6\ln 2+\gamma-\frac{13}{6}\,,\quad c_{3}=6\ln 2+\gamma+\frac{47}{6}\,.$
  368: 
  369: (29)
  370: 
  371: Notable in Eqs. ( 24 ), ( 26 ) and ( 28 ) are the terms with $\ln N$ in the expansions, on which we will comment in further detail below. The above formula are valid up to corrections which decay at large $N$, and the above series are displayed (as a function of $N$
  372: and of $M$) with higher accuracy in Section 3 below.
  373: 
  374: We also obtained explicit exact results for other integer values $n>1$, as well as their corresponding large-$N$ behaviors to high accuracy.
  375: The case $n=d$ is tech
[... 1519 more characters cut ...]
````

### TOOL RESULT  2026-12-23T08:11:05

````
id : PC-090653
no : 90653
title : A controlled second-order gradient expansion of exact exchange with coefficient 10/81
summary : Work in atomic units on $\mathbb R^3$. Fix the nonempty class $\mathcal C$ of nonconstant, strictly positive radial Gaussian-tail densities $$ \rho_u(x)=\frac{2e^{-|x|^2-u(x)}}{Z_u},\qquad Z_u=\int_{\mathbb R^3}e^{-|x|^2-u(x)}dx,
statement : Work in atomic units on $\mathbb R^3$. Fix the nonempty class $\mathcal C$ of nonconstant, strictly positive radial Gaussian-tail densities

$$
\rho_u(x)=\frac{2e^{-|x|^2-u(x)}}{Z_u},\qquad
Z_u=\int_{\mathbb R^3}e^{-|x|^2-u(x)}dx,
$$

where $u$ is real, radial and smooth, is compactly supported in $\lbrace x:1/2\lt|x|\lt2\rbrace$, and satisfies $\max_{|\alpha|\leq6}\Vert\partial^\alpha u\Vert_\infty\leq1/10$. This includes $u=0$ and nonzero smooth radial bumps. Every member has total mass two and finite integrals below. For integer $\zeta\geq1$ define

$$
\rho_\zeta(x)=\zeta^2\rho(\zeta^{1/3}x),\qquad
\int_{\mathbb R^3}\rho_\zeta(x)dx=2\zeta.
$$

Specify the pure-Slater constrained-search convention as follows. For each spin component let $\gamma$ range over orthogonal projectors of rank $\zeta$ on $L^2(\mathbb R^3)$, with finite kinetic energy and diagonal $\rho_\zeta/2$. Let $\mathcal K[\rho_\zeta]$ be the set of projectors minimizing $\mathrm{Tr}(-\Delta\gamma)/2$ under those constraints. Define a **minimum-exchange selection among pure kinetic minimizers** by

$$
E_x^{\min}[\rho_\zeta]=\inf_{\gamma_\uparrow,\gamma_\downarrow\in\mathcal K[\rho_\zeta]}
\left(-\frac12\sum_{\sigma=\uparrow,\downarrow}
\iint_{\mathbb R^3\times\mathbb R^3}
\frac{|\gamma_\sigma(x,y)|^2}{|x-y|}dxdy\right).
$$

Existence of kinetic minimizers and finiteness of this selected value must be justified. The projectors are pure-state projections, not ensemble density matrices. This explicit extremal convention avoids assuming unproved uniqueness or equal exchange across degenerate kinetic minimizers; it is a specification of the benchmark. When all minimizers have equal exchange, it agrees with that usual value. No general equivalence to an unspecified degenerate Kohn–Sham prescription is asserted.

For every fixed $\rho\in\mathcal C$, prove or refute

$$
E_x^{\min}[\rho_\zeta]=-C_x\int_{\mathbb R^3}\rho_\zeta^{4/3}dx
-\frac{10C_x}{81}\int_{\mathbb R^3}\rho_\zeta^{4/3}s_\zeta^2dx+o(\zeta),
$$

$$
C_x=\frac34(3/\pi)^{1/3},\qquad
s_\zeta=\frac{|\nabla\rho_\zeta|}{2(3\pi^2)^{1/3}\rho_\zeta^{4/3}}.
$$

The remainder may depend on the fixed reference density. In any extension allowing zeros, the integrand $\rho_\zeta^{4/3}s_\zeta^2$ is set to zero there; the chosen class itself is strictly positive. The Coulomb interaction is bare at every finite particle number, with no infrared regulator added and then removed in a different order. A nonzero additional contribution of order $\zeta$ or larger, for a member of this fixed class, **refutes the displayed expansion**; deriving a corrected formula would be a valuable resolution, not permission to change the target class after seeing the answer.
best_known : Kleinman–Lee [1] and Engel–Vosko [2] are primary response derivations associated with the conventional second-order coefficient. Svendsen–von Barth [3] studies higher gradient terms through second-order response and does not provide an analytical bare-Coulomb remainder theorem for this canonical constrained-search limit.

Lewin, Lieb and Seiringer [4] rigorously control the LDA for grand-canonical Levy–Lieb and exchange-correlation functionals; their fixed-density thermodynamic scaling gives an error of order $N^{11/12}$ and leaves the $N^{1/3}$ gradient scale open. That is an important rigorous benchmark, not a theorem for the pure-projector exchange object or the high-density scaling used here.

The 2026 exchange-gradient debate must also be acknowledged: Perdew and coauthors [5] argue for the conventional bare-Coulomb coefficient, while Benites, Rosado and Manousakis [6,7] challenge regulator 
[... 5576 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:12:22

````
command:
cd /WORK; cat code/traj.py; mkdir -p out/src out/runs
cat > out/src/exx.py <<'E'
# exact exchange of closed-shell radial wells, one spin channel, H=-Lap/2+v(r), all states with E<mu filled
import numpy as np, sys
from numpy.polynomial.legendre import leggauss, legvander
from scipy.linalg import eigh
def solve(vf,mu,R,n):
    h=R/n; r=h*np.arange(1,n); i=np.arange(1,n)
    d=i[:,None]-i[None,:]; s=i[:,None]+i[None,:]
    with np.errstate(divide='ignore'):
        T=(np.pi/R)**2/4*(-1.)**d*(1/np.sin(np.pi*d/(2*n))**2-1/np.sin(np.pi*s/(2*n))**2)
    T[np.diag_indices(n-1)]=(np.pi/R)**2/4*((2*n*n+1)/3-1/np.sin(np.pi*i/n)**2)
    g=[];N=0;l=0;top=-1e9;low=1e9
    while True:
        e,u=eigh(T+np.diag(vf(r)+l*(l+1)/(2*r*r)))
        k=int((e<mu).sum()); low=min(low,e[k])
        if k==0: break
        top=max(top,e[k-1]); u=u[:,:k]/np.sqrt(h); g.append(u@u.T); N+=k*(2*l+1); l+=1
    return r,h,np.array(g),N,top,low
def exch(r,h,g):
    lm=len(g)-1; x,w=leggauss(2*lm+2); P=legvander(x,2*lm); L=np.arange(2*lm+1)
    c=(2*np.arange(lm+1)+1)/(4*np.pi)
    A=P[:,:lm+1]*c           # nodes x l
    B=(P*w[:,None]).T        # L x nodes : f_L=int P_L F^2 dx
    tot=0.;n=len(r)
    for i in range(n):
        F=(A@g[:,i,:i+1])**2            # r'<=r
        f=B@F                            # L x r'
        q=(r[:i+1]/r[i])
        K=(f*np.exp(np.outer(L,np.log(q)))).sum(0)/r[i]
        tot+=2*K[:-1].sum()+K[-1]
    n0=(g[:,np.arange(n),np.arange(n)]*c[:,None]).sum(0)   # r^2 * density
    tot*=8*np.pi**2*h*h
    # kink correction: trapezoid error h^2/12 * jump of slope in r' ; jump of kernel slope = -(2L+1)/r^2, sum_L (2L+1) f_L = 2 F(1)^2
    tot+= -8*np.pi**2*h*h/12*h*(2*n0**2/r**2).sum()
    return -tot/2, n0/r**2
def lda(r,h,den):
    k=(6*np.pi**2*den)**(1/3); W=4*np.pi*r*r*h
    # derivative of k by 4th-order differences
    kk=np.gradient(np.log(k),h,edge_order=2)*k
    return -(W*k**4).sum()/(8*np.pi**3), (W*kk**2).sum()
if __name__=="__main__":
    U=1/(144*np.pi**3)
    kind=sys.argv[1]
    for a in sys.argv[4:]:
        c=float(a);R=float(sys.argv[2]);n=int(float(sys.argv[3])*R)
        if kind=='gauss': vf=lambda r:-.5*c*c*np.exp(-2*r*r/3); mu=0.
        if kind=='trap': vf=lambda r:.5*r*r; mu=c+1.
        r,h,g,N,top,low=solve(vf,mu,R,n)
        E,den=exch(r,h,g); D,G=lda(r,h,den)
        print(kind,c,'R',R,'n',n,'N',N,'lmax',len(g)-1,'gap %.3f %.3f'%(top,low),'Ex %.6f LDA %.6f'%(E,D),'G/c2 %.5f'%(G/c**2),'coef %.4f'%((E-D)/(U*G)),flush=True)
        if kind=='trap':
            gm=.5772156649;c3=6*np.log(2)+gm+47/6
            print(' formula',-(1/np.pi**2)*(64*2**(2/3)*3**(1/6)/35*N**(7/6)+(5*np.log(6*N)+15*c3-176)/(30*3**.5)*N**.5))
E
export OMP_NUM_THREADS=4; time python3 -I out/src/exx.py trap 14 25 8 16; time python3 -I out/src/exx.py trap 14 40 16;  time python3 -I out/src/exx.py gauss 10 40 10 15 20; python3 -I out/src/exx.py gauss 14 60 15
````

### TOOL RESULT  2026-12-23T08:12:27

````
import numpy as np, sys
from scipy.integrate import solve_ivp, quad
from multiprocessing import Pool
# k^2(r)=-2v. E2 = -(1/16pi^4) int d3x k dOmega fp int_0^inf dt/(t^2|X(t)-x|) + a int |grad v|^2/k^2 ; units 1/(144 pi^3)
def pot(kind,e):
    if kind=='gauss':
        K=lambda r2: np.exp(-2*r2/3); dK=lambda r2:-2/3*np.exp(-2*r2/3); ddK=lambda r2:4/9*np.exp(-2*r2/3)
    else:
        K=lambda r2: 1+e*np.exp(-r2); dK=lambda r2:-e*np.exp(-r2); ddK=lambda r2:e*np.exp(-r2)
    return K,dK,ddK   # functions of r^2; acceleration = grad(K)/2 = dK*x
def fp(arg):
    kind,e,r,c=arg
    K,dK,ddK=pot(kind,e); k=np.sqrt(K(r*r)); s=np.sqrt(1-c*c); tot=0
    a=dK(r*r)*r                       # radial accel
    pap=k*k*(dK(r*r)+2*ddK(r*r)*r*r*c*c)  # p.(p.grad)a
    b=-(a*a/4+pap/3)/(2*k*k)+3/8*(k*c*a)**2/k**4
    ts=1/(k*(1+r)); t0=0.03*ts; Tm=300*max(ts,1.0)
    for sg in (1,-1):
        x0=np.array([r,0.]); p0=k*np.array([sg*c,s])
        def f(u,y):
            t=np.exp(u); d=y[:2]; X=x0+d; h=dK(X@X)
            return [t*y[2],t*y[3],t*h*X[0],t*h*X[1],1/(t*np.hypot(*d))-1/(k*t*t)]
        ac=dK(r*r)*x0; j=(dK(r*r)*p0+2*ddK(r*r)*(x0@p0)*x0)
        y0=np.r_[p0*t0+ac*t0**2/2+j*t0**3/6, p0+ac*t0+j*t0**2/2, 0]
        S=solve_ivp(f,(np.log(t0),np.log(Tm)),y0,method='DOP853',rtol=1e-9,atol=1e-11)
        # odd term -(p.a)/(2k^3)/t^2 cancels between +-; subtraction of 1/(k t^3) beyond Tm negligible
        tot+=S.y[4,-1]+b/k*np.log(t0*k*k)
    return tot/2
def run(kind,e,R,nr,nc,P):
    x,w=np.polynomial.legendre.leggauss(nr); r=R*(x+1)/2; w=w*R/2
    c,wc=np.polynomial.legendre.leggauss(2*nc); c,wc=c[nc:],2*wc[nc:]
    K,dK,_=pot(kind,e)
    v=np.array(P.map(fp,[(kind,e,ri,ci) for ri in r for ci in c],chunksize=8)).reshape(nr,nc)
    k=np.sqrt(K(r*r)); Q=np.sum(w*4*np.pi*r*r*k*2*np.pi*(v@wc))
    L=np.sum(w*4*np.pi*r*r*(dK(r*r)*r)**2/k**2)
    return -9/np.pi*Q,L
def J():
    def g(c):
        b=-1/8+3/8*c*c
        h=lambda t:.5*sum(1/np.sqrt(1+q*c*t+t*t/4) for q in(1,-1))
        A=quad(lambda t:(h(t)-1-b*t*t)/t**3,1e-2,1,epsabs=1e-9)[0]
        B=quad(lambda t:(h(t)-1)/t**3,1,np.inf,epsabs=1e-9,limit=400,)[0]
        return A+B
    x,w=np.polynomial.legendre.leggauss(400); m=x>0
    return 2*np.pi*2*sum(wi*g(xi) for xi,wi in zip(x[m],w[m]))
if __name__=='__main__':
    j=J(); a=-4.5+9/np.pi*j; print('J',j,'a',a,flush=True)
    with Pool(5) as P:
        for nr,nc in ((20,16),(32,28)):
            q,L=run('gauss',0,4.5,nr,nc,P); E=q/L+a
            print('gauss',nr,nc,'E2/L',E,'ratio beyondLDA/GEA',(E-3)/-5,flush=True)
            for e in (0.3,):
                q1,L1=run('b',e,6,nr,nc,P); q2,L2=run('b',-e,6,nr,nc,P)
                E=(q1+q2)/(L1+L2)+a
                print('bump',e,nr,nc,'E2/L',E,'ratio',(E-3)/-5,'parts',q1,q2,L1,L2,flush=True)
trap 8.0 R 14.0 n 350 N 120 lmax 7 gap 8.500 9.500 Ex -95.105074 LDA -93.795726 G/c2 13.64431 coef -6.6948
 formula -95.10109887351918
trap 16.0 R 14.0 n 350 N 816 lmax 15 gap 16.500 17.500 Ex -884.099236 LDA -879.889453 G/c2 10.53925 coef -6.9666
 formula -884.0952336035866

real	0m0.930s
user	0m3.097s
sys	0m0.148s
trap 16.0 R 14.0 n 560 N 816 lmax 15 gap 16.500 17.500 Ex -884.098844 LDA -879.889364 G/c2 10.53741 coef -6.9673
 formula -884.0952336035866

real	0m1.343s
user	0m4.490s
sys	0m0.268s
gauss 10.0 R 10.0 n 400 N 95 lmax 6 gap -0.187 0.107 Ex -148.448605 LDA -146.819145 G/c2 9.69550 coef -7.5039
gauss 15.0 R 10.0 n 400 N 319 lmax 9 gap -0.000 0.081 Ex -730.325280 LDA -726.609270 G/c2 9.28435 coef -7.9425
gauss 20.0 R 10.0 n 400 N 745 lmax 13 gap -0.025 0.117 Ex -2313.749789 LDA -2306.580181 G/c2 9.87558 coef -8.1037

real	0m1.039s
user	0m3.597s
sys	0m0.188s
gauss 15.0 R 14.0 n 840 N 319 lmax 9 gap -0.003 0.035 Ex -730.173429 LDA -726.463273 G/c2 9.28181 coef -7.9321
````

### TOOL CALL Bash  2026-12-23T08:13:29

````
command:
cd /WORK; cat > out/src/coul.py <<'E'
# trajectory term for v=-1/r at the escape energy (scale-invariant core of a heavy atom)
import numpy as np
from numpy.polynomial.legendre import leggauss
x,w=leggauss(60)
def panels(a,b,m):
    e=np.linspace(a,b,m+1); return np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(m)]),np.concatenate([(e[i+1]-e[i])/2*w for i in range(m)])
s2=np.sqrt(2)
def run(m,eps):
    # u=ln tau ; c=cos(alpha); 1+c=y^2 clustering at the backward direction
    y,wy=panels(0,s2,m); c=y*y-1; wc=2*y*wy
    u,wu=panels(np.log(eps),np.log(1e4),6*m)
    T=np.exp(u)[None,:]; C=c[:,None]
    t=T+C*T**2/s2+T**3/6; W=1+s2*C*T+T*T/2; D=T/s2*np.sqrt(np.abs(4+2*s2*C*T+T*T/2))
    f=W/(t*t*D)*T
    I=(f*wu).sum(1)
    t0=eps+c*eps**2/s2+eps**3/6
    I-=1/(2*s2*t0**2)          # power term; the 1/t0 term is odd in c up to O(eps), removed below
    # 1/t0 coefficient: -(p.a)/(2k^3), p.a=-s2*c, k=s2
    I-= (s2*c/(2*2*s2))/t0
    Q=s2*2*np.pi*(I*wc).sum()
    return -9/np.pi*Q/0.5
for m,e in ((6,.02),(12,.02),(12,.01),(24,.01),(24,.005)): print(m,e,run(m,e),'factor',run(m,e)/-5)
E
python3 -I out/src/coul.py
P=/TOOLS/read_paper.py; python3 -I $P 2204.01030 --lines 60-150 | cut -c1-1100 | grep -v '^ *[0-9]*: *$' | head -70
````

### TOOL RESULT  2026-12-23T08:13:30

````
6 0.02 -10.499691457830528 factor 2.0999382915661053
12 0.02 -10.499681371737553 factor 2.0999362743475105
12 0.01 -10.499870928197618 factor 2.0999741856395238
24 0.01 -10.49992668333412 factor 2.099985336666824
24 0.005 -10.49997930779633 factor 2.099995861559266
   60: For exchange, recent focus has been on the
   61: leading correction to LDA [ 12 , 13 ] , see Fig. 1. Most modern
   62: generalized gradient approximations (GGAs) — the starting point of most modern exchange-correlation approximations — yield a well-defined correction that can be compared to atomic data for large $Z$. The popular approximations known as PBE [ 14 ] and B88 [ 15 ] both yield highly accurate approximations to this term for atoms, which are about double that of the gradient-expansion approximation [ 16 , 17 ] (GEA), yielding some of the insight behind PBEsol [ 18 ] . The behavior for large $Z$ has been built into several recent non-empirical approximations (SCAN [ 19 ] , APBE [ 20 ] , acGGA [ 11 ] ).
   64: The original works [ 12 , 13 ] on expanding the beyond-LDA exchange energy for atoms,
   66: $\Delta E_{\scriptscriptstyle\rm X}=E_{\scriptscriptstyle\rm X}-E_{\scriptscriptstyle\rm X}^{\rm LDA}\,,$
   68: (1)
   70: used simple powers of $Z^{1/3}$, based on the scaling behavior of the gradient expansion for the
   71: slowly-varying electron gas.
   72: Here we provide three lines of evidence for the existence of a $Z\text{ln}Z$ contribution, showing that the
   73: analytic forms used as ‘exact conditions’ are likely incorrect, and should be replaced by those suggested below.
   74: Thus, the current work not only contributes to the very long-standing search for the
   75: expansion of the energy of atoms in mathematical physics, but also provides
   76: a crucial correction to exact conditions which are built into
   77: the latest modern density functional approximations, used throughout condensed matter physics, materials science, and chemistry.
   79: Figure 1 : Beyond-LDA exchange energy per electron ($\Delta E_{\scriptscriptstyle\rm X}/Z$) of neutral atoms.
   80: The solid blue line is the new $B\text{ln}{Z}+C$ fit described in the text, whereas the orange dashed curve is the fit of Ref. [ 13 ] .
   81: (Hartree atomic units used throughout.)
   83: Our first line of inquiry consists of evaluating $\Delta E_{\scriptscriptstyle\rm X}/Z$ for neutral atoms up to $Z=120$, using the optimized effective potential (OEP).
   84: These data are plotted versus $\text{ln}Z$ in
   85: Fig. 1, and a straight line gives a significantly better fit than Ref. [ 13 ] .
   87: A second direction shows analytically that
   88: applying the GEA to the TF density profile for an atom [ 21 ]
   89: produces a $\text{ln}Z$ divergence near the nucleus, but its
   90: coefficient is less than half the slope of the fit in Fig. 1, reflecting the aforementioned discrepancy with GGAs.
   92: A third direction is a study of the Bohr atom [ 22 ] , in which the electron repulsion is infinitesimal and the orbitals are hydrogenic. Exchange energies were calculated analytically for such atoms with up to 22 closed shells [ 23 ] . Fitting these, as well as the LDA exchange energies, gives a $Z\text{ln}Z$ coefficient larger than that of neutral, interacting-electron atoms.
   93: In GEA, the cusp
   94: where the Bohr-atom TF density abruptly vanishes also contributes. Overall, the $Z\text{ln}Z$ coefficient is here 2.7 times larger than in GEA.
   95: Assuming that ratio is true for all atoms explains the data of Fig. 1.
   97: Our first step is a detailed analysis of Fig. 1.
   98: Three candidates for the leading correction to LDA are: a term proportional to $Z$ [ 13 ] , the $Z\text{ln}Z$ dependence suggested by the GEA,
   99: and a term proportional to $Z^{4/3}$, which appears in the oscillations across the periodic table [ 24 ] .
  100: The general form
  102: $\Delta E_{\scriptscriptstyle\rm X}/Z\approx-A^{\prime}\ Z^{1/3}-B\text{ln}Z-C-DZ^{-1/3}$
  104: (2)
  106: e
[... 1893 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:14:58

````
command:
cd /WORK; P=/TOOLS/read_paper.py; python3 -I $P 2204.01030 --grep "2\.7" | cut -c1-900; python3 -I $P 2204.01030 --grep "ln}Z\|GEA" | cut -c1-500 | tail -45
cat > out/src/invert.py <<'E'
# Kohn-Sham inversion of rho(r)/2 = N exp(-r^2-u)/Z for a closed-shell occupation, then exact exchange
import numpy as np, sys, time
sys.path.insert(0,sys.argv[1])
from exx import exch
from scipy.linalg import eigh
U=1/(144*np.pi**3)
def bump(r,A):
    s=(r-1.25)/0.7; o=np.zeros_like(r); m=abs(s)<1; o[m]=A*np.exp(1-1/(1-s[m]**2)); return o
def kin(R,n):
    i=np.arange(1,n); d=i[:,None]-i[None,:]; s=i[:,None]+i[None,:]
    with np.errstate(divide='ignore'):
        T=(np.pi/R)**2/4*(-1.)**d*(1/np.sin(np.pi*d/(2*n))**2-1/np.sin(np.pi*s/(2*n))**2)
    T[np.diag_indices(n-1)]=(np.pi/R)**2/4*((2*n*n+1)/3-1/np.sin(np.pi*i/n)**2)
    return T
def go(c0,A,R,dens):
    n=int(R*max(dens*c0/np.pi,12)); h=R/n; r=h*np.arange(1,n); T=kin(R,n)
    w=np.exp(-r*r-bump(r,A)); w/=(4*np.pi*r*r*w).sum()*h
    v=-.5*c0**2*np.exp(-2*(r*r+bump(r,A))/3); mu=0.
    nl=[]; l=0
    while True:
        e=eigh(T+np.diag(v+l*(l+1)/(2*r*r)),eigvals_only=True); k=int((e<mu).sum())
        if k==0: break
        nl.append(k); l+=1
    N=sum((2*l+1)*k for l,k in enumerate(nl))
    k0=(6*np.pi**2*N*w)**(1/3)
    v=-.5*k0**2; far=N*w*r**0<.3; 
    ph=0.5*r*r; j=np.argmax(far); v=np.where(far,v[j]+ph-ph[j],v)
    tgt=4*np.pi*r*r*N*w
    last=None
    for it in range(60):
        q=np.zeros(n-1); chi=np.zeros((n-1,n-1)); H=-1e9;Lu=1e9; g=[]
        for l in range(len(nl)+1):
            e,u=eigh(T+np.diag(v+l*(l+1)/(2*r*r))); u=u/np.sqrt(h); k=nl[l] if l<len(nl) else 0
            Lu=min(Lu,e[k])
            if k==0: continue
            H=max(H,e[k-1]); o=u[:,:k]; q+=(2*l+1)*(o*o).sum(1); g.append(o@o.T)
            for a in range(k):
                M=u[:,a:a+1]*u[:,k:]; chi+=-2*(2*l+1)*(M/(e[k:]-e[a]))@M.T
        err=(q-tgt)
        res=abs(err).sum()*h; 
        if it and res<1e-9*N: break
        # Newton step in relative density, Tikhonov regularised
        s=1/np.sqrt(tgt+1e-9); B=s[:,None]*chi*h*s[None,:]   # unknown y = dv/s
        lam=1e-9*np.linalg.norm(B,2)
        W,X=np.linalg.eigh(-B); y=X@((W/(W*W+lam**2))*(X.T@(s*err)))
        dv=s*y; m=abs(dv).max(where=tgt>1e-6,initial=0); cap=0.1*c0*c0/ (1+0*it)
        dv=np.clip(dv,-cap,cap); v=v+dv
    E,den=exch(r,h,np.array(g))
    k=(6*np.pi**2*N*w)**(1/3); Wt=4*np.pi*r*r*h
    lda=-(Wt*k**4).sum()/(8*np.pi**3)
    dl=np.gradient(np.log(k),h,edge_order=2) if A else -2*r/3
    G=(Wt*(k*dl)**2).sum()
    if A:   # fine quadrature for the gradient integral
        rr=np.linspace(1e-6,R,200001); b=bump(rr,A); kk=np.interp(0,[0],[1])*np.exp(-(rr*rr+b)/3); kk*=k[n//4]/np.exp(-(r[n//4]**2+bump(r,A)[n//4])/3)
        G=np.trapezoid(4*np.pi*rr**2*np.gradient(kk,rr)**2,rr)
    print('A %.4f N %d lmax %d n %d it %d resid/N %.1e gap %.4f Ex %.6f LDA %.6f coef %.4f  dE/N %.6f'%(A,N,len(nl)-1,n,it,res/N,Lu-H,E,lda,(E-lda)/(U*G),(E-lda)/N),flush=True)
    return N,E,lda,G
if __name__=="__main__":
    A=float(sys.argv[2]);R=float(sys.argv[3]);d=float(sys.argv[4])
    for c in sys.argv[5:]: t=time.time(); go(float(c),A,R,d); print('   sec %.1f'%(time.time()-t))
E
OMP_NUM_THREADS=4 python3 -I out/src/invert.py out/src 0 6.5 3 6 10 15
````

### TOOL RESULT  2026-12-23T08:14:59

````
A 0.0000 N 21 lmax 3 n 78 it 6 resid/N 1.2e-11 gap 0.3670 Ex -20.267606 LDA -19.756245 coef -6.0634  dE/N -0.024351
   sec 0.1
A 0.0000 N 95 lmax 6 n 78 it 6 resid/N 5.6e-10 gap 0.2759 Ex -149.329877 LDA -147.812157 coef -6.5792  dE/N -0.015976
   sec 0.2
A 0.0000 N 316 lmax 9 n 93 it 7 resid/N 9.6e-11 gap -1.8136 Ex -737.595886 LDA -733.941522 coef -7.1092  dE/N -0.011564
   sec 0.3
````

### TOOL CALL Bash  2026-12-23T08:15:06

````
command:
cd /WORK; export OMP_NUM_THREADS=1
run(){ python3 -I out/src/invert.py out/src "$@"; }
run 0 6.5 3 $(seq 5 1 26) > out/runs/scan0.log 2>&1 &
run 0 6.8 3 $(seq 27 2 45) > out/runs/scan1.log 2>&1 &
run 0.1 6.5 3 $(seq 8 2 34) > out/runs/scanA.log 2>&1 &
run -0.1 6.5 3 $(seq 8 2 34) > out/runs/scanB.log 2>&1 &
wait; date -u; grep -h ^A out/runs/scan0.log out/runs/scan1.log | awk '{print $4,$6,$8,$10,$12,$14,$20,$NF}'; grep -h ^A out/runs/scanA.log out/runs/scanB.log | awk '{print $2,$4,$12,$14,$20}'; tail -1 out/runs/scan1.log
P=/TOOLS/read_paper.py; python3 -I $P 2204.01030 --lines 150-330 | grep -v '^ *[0-9]*: *$' | cut -c1-700 | head -90
````

### TOOL RESULT  2026-12-23T08:15:39

````
[1]   Done                    run 0 6.5 3 $(seq 5 1 26) > out/runs/scan0.log 2>&1
[2]   Done                    run 0 6.8 3 $(seq 27 2 45) > out/runs/scan1.log 2>&1
[3]-  Done                    run 0.1 6.5 3 $(seq 8 2 34) > out/runs/scanA.log 2>&1
[4]+  Done                    run -0.1 6.5 3 $(seq 8 2 34) > out/runs/scanB.log 2>&1
Wed Dec 23 08:15:39 UTC 2026
13 2 78 6 2.1e-10 0.4442 -6.5418 -0.030826
21 3 78 6 1.2e-11 0.3670 -6.0634 -0.024351
38 4 78 6 4.5e-11 0.7208 -6.3084 -0.020790
46 4 78 7 1.1e-10 0.1771 -6.9278 -0.021423
74 5 78 7 1.1e-11 0.6927 -7.0933 -0.018720
95 6 78 6 5.6e-10 0.2759 -6.5792 -0.015976
123 6 78 8 1.2e-10 -3.0395 -6.6074 -0.014721
159 7 78 7 1.6e-10 -0.0170 -7.3309 -0.014993
219 8 80 7 2.8e-11 0.5533 -7.4742 -0.013739
259 9 86 7 7.0e-11 -0.1430 -6.9975 -0.012163
316 9 93 7 9.6e-11 -1.8136 -7.1092 -0.011564
380 10 99 7 3.7e-10 -0.3356 -7.6053 -0.011634
481 11 105 6 2.7e-11 1.0061 -7.6524 -0.010821
549 12 111 7 1.2e-10 -0.4584 -7.2718 -0.009840
650 12 117 7 1.1e-10 -2.1204 -7.4398 -0.009516
744 13 124 7 5.8e-12 1.3197 -7.8640 -0.009616
875 14 130 7 3.6e-11 -1.9977 -7.5407 -0.008735
1000 15 136 7 2.2e-11 0.4740 -7.5431 -0.008358
1158 15 142 7 1.1e-10 -2.2504 -7.7353 -0.008162
1289 16 148 7 7.7e-11 0.9753 -8.0576 -0.008203
1482 17 155 7 8.1e-11 -2.3179 -7.8426 -0.007622
1650 18 161 7 2.3e-11 -0.2278 -7.7455 -0.007263
1876 18 175 7 7.0e-11 -2.2225 -8.0025 -0.007189
2317 20 188 7 2.1e-10 -2.4846 -8.1270 -0.006805
2801 21 201 8 1.9e-11 -3.8712 -8.2669 -0.006498
3407 23 214 6 8.9e-10 0.2336 -8.2592 -0.006082
4032 24 227 7 4.7e-11 -1.4518 -8.4845 -0.005906
4806 26 240 7 2.0e-11 0.3787 -8.5693 -0.005626
5590 27 253 7 2.1e-10 -1.5759 -8.8017 -0.005495
6490 29 266 7 2.6e-10 -2.6352 -8.8100 -0.005233
7502 30 279 7 4.0e-10 -1.5572 -9.1073 -0.005155
8591 32 292 7 5.4e-10 -2.8052 -9.1299 -0.004939
0.1000 46 1.5e-12 0.3850 -7.0415
0.1000 95 2.1e-10 0.3882 -6.0380
0.1000 159 5.3e-11 0.0800 -7.2298
0.1000 239 8.5e-11 -0.4610 -7.6216
0.1000 379 1.4e-10 0.8620 -7.3625
0.1000 523 1.5e-11 0.2703 -7.7883
0.1000 719 4.1e-11 -0.1934 -7.4788
0.1000 944 8.8e-12 -1.5331 -7.8323
0.1000 1258 1.2e-10 0.8129 -7.7245
0.1000 1582 3.1e-10 -0.9336 -8.1522
0.1000 1936 4.1e-10 -2.4918 -8.0018
0.1000 2447 4.0e-10 0.6801 -8.2391
0.1000 2931 1.4e-10 -1.4814 -8.3838
0.1000 3507 3.3e-10 -2.8680 -8.1992
-0.1000 46 2.0e-10 -0.3911 -6.7443
-0.1000 95 8.0e-11 0.0042 -6.9286
-0.1000 159 4.4e-10 -0.7493 -7.2731
-0.1000 276 4.2e-10 -0.6440 -6.4679
-0.1000 431 6.6e-11 0.3733 -7.3531
-0.1000 600 3.4e-10 0.3594 -7.6616
-0.1000 825 2.3e-10 0.3555 -7.8110
-0.1000 1081 8.8e-11 0.3503 -8.0380
-0.1000 1405 5.0e-11 0.3446 -8.1533
-0.1000 1766 1.1e-10 -0.3121 -8.3057
-0.1000 2207 1.1e-10 0.1081 -8.4478
-0.1000 2691 8.3e-10 -1.5041 -8.5544
-0.1000 3267 9.6e-10 -1.1120 -8.7046
-0.1000 3892 4.5e-11 -2.9296 -8.8104
   sec 6.8
  150: 3
  152: 0.02464(26)
  153: 0.0590(10)
  155: 0.91
  157: 4
  159: 0.0256(14)
  160: 0.053(9)
  161: 0.008(12)
  162: 0.95
  164: 5
  165: 0.0007(15)
  166: 0.0239(16)
  167: 0.0592(11)
  169: 0.96
  171: 6
  172: 0.0128(9)
  174: 0.134(5)
  175: -0.098(7)
  176: 1.3
  178: 7
  179: -0.007(8)
  180: 0.039(16)
  181: 0.01(5)
  182: 0.06(7)
  183: 0.98
  185: Table 1 : Coefficients of various fits of $\Delta E_{\scriptscriptstyle\rm X}/Z$ in
  186: Eq. ( 2 ), with “missing” coefficients fixed
  187: at zero. $\chi^{2}_{\rm red}$ quantifies the errors of the fit as described in the text.
  188: Standard errors in the coefficients are given in parenthesis.
  190: For the first (and worst) two forms, $\Delta E_{\scriptscriptstyle\rm X}\propto Z$
  191: is the leading order,
  192: as in Ref. [ 13 ] .
  193: The logarithmic fit, line 3, has the smallest errors in
  194: coefficients and the best $\chi_{\rm red}$. This fit does remarkably well also outside the range of $Z$ fitted, even down to hydrogen, as seen in Fig. 1 .
  196: The remaining fits have additional free parameters.
  197: A $Z^{1/3}$ term (fits 5 and 7) slightly degrades the q
[... 4911 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:15:54

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
s=open('out/src/invert.py').read()
s=s.replace("""g.append(o@o.T)
""","""g.append(o)
""")
a=s.index("    E,den=exch(r,h,np.array(g))"); b=s.index("    k=(6*np.pi**2*N*w)**(1/3); Wt")
s=s[:a]+"""    Es=[]
    for f in REF:                       # sine interpolation of the orbitals to an f times finer grid
        nf=f*n; hf=R/nf; rf=hf*np.arange(1,nf)
        S=2/n*np.sin(np.pi*np.outer(np.arange(1,nf),np.arange(1,n))/nf)@np.sin(np.pi*np.outer(np.arange(1,n),np.arange(1,n))/n)
        Es.append(exch(rf,hf,np.array([(S@o)@(S@o).T for o in g]))[0])
    E=(Es[-1]*(REF[-1]/REF[-2])**4-Es[-2])/((REF[-1]/REF[-2])**4-1)   # h^4 extrapolation
"""+s[b:]
s=s.replace("print('A %.4f","print(' '.join('%d:%.5f'%z for z in zip(REF,Es)),'A %.4f").replace("U=1/(144","REF=(2,3)\nU=1/(144",1)
s=s.replace('for c in sys.argv[5:]:','if "R" in __import__("os").environ: REF=tuple(int(q) for q in __import__("os").environ["R"].split(","))\n    for c in sys.argv[5:]:')
open('out/src/invert.py','w').write(s)
E
run(){ timeout 100 python3 -I out/src/invert.py out/src "$@"; }
(R=2,3,4 run 0 6.5 3 10 20 > out/runs/t1.log 2>&1)&
(R=2,3 run 0 6.5 4 10 20 > out/runs/t2.log 2>&1)&
(R=2,3 run 0 7.2 3 10 20 > out/runs/t3.log 2>&1)&
(R=2,3 run 0 6.8 3 33 > out/runs/t4.log 2>&1)&
(R=2,3 run 0 6.8 3 41 > out/runs/t5.log 2>&1)&
wait; tail -n 5 out/runs/t[1-5].log | cut -c1-260
````

### TOOL RESULT  2026-12-23T08:16:00

````
[1]   Done                    ( R=2,3,4 run 0 6.5 3 10 20 > out/runs/t1.log 2>&1 )
[2]   Done                    ( R=2,3 run 0 6.5 4 10 20 > out/runs/t2.log 2>&1 )
[3]   Done                    ( R=2,3 run 0 7.2 3 10 20 > out/runs/t3.log 2>&1 )
[4]-  Done                    ( R=2,3 run 0 6.8 3 33 > out/runs/t4.log 2>&1 )
[5]+  Done                    ( R=2,3 run 0 6.8 3 41 > out/runs/t5.log 2>&1 )
==> out/runs/t1.log <==
2:-149.32236 3:-149.32196 4:-149.32189 A 0.0000 N 95 lmax 6 n 78 it 6 resid/N 5.6e-10 gap 0.2759 Ex -149.321860 LDA -147.812157 coef -6.5445  dE/N -0.015892
   sec 0.1
2:-2305.75193 3:-2305.73899 4:-2305.73682 A 0.0000 N 744 lmax 13 n 124 it 7 resid/N 5.8e-12 gap 1.3197 Ex -2305.735816 LDA -2298.842736 coef -7.5770  dE/N -0.009265
   sec 0.4

==> out/runs/t2.log <==
2:-149.32235 3:-149.32202 A 0.0000 N 95 lmax 6 n 82 it 7 resid/N 1.7e-12 gap 0.2780 Ex -149.321936 LDA -147.812157 coef -6.5448  dE/N -0.015892
   sec 0.1
2:-2305.73899 3:-2305.73488 A 0.0000 N 744 lmax 13 n 165 it 7 resid/N 2.7e-11 gap 1.3195 Ex -2305.733864 LDA -2298.842736 coef -7.5749  dE/N -0.009262
   sec 0.6

==> out/runs/t3.log <==
2:-149.32236 3:-149.32195 A 0.0000 N 95 lmax 6 n 86 it 6 resid/N 4.0e-10 gap 0.2757 Ex -149.321852 LDA -147.812157 coef -6.5444  dE/N -0.015892
   sec 0.1
2:-2309.82935 3:-2309.81612 A 0.0000 N 745 lmax 13 n 137 it 8 resid/N 2.1e-11 gap -0.6964 Ex -2309.812869 LDA -2302.963448 coef -7.5223  dE/N -0.009194
   sec 0.4

==> out/runs/t4.log <==
2:-17500.22364 3:-17500.12655 A 0.0000 N 3407 lmax 23 n 214 it 6 resid/N 8.9e-10 gap 0.2336 Ex -17500.102652 LDA -17481.345629 coef -7.4768  dE/N -0.005505
   sec 2.0

==> out/runs/t5.log <==
2:-41309.52415 3:-41309.29727 A 0.0000 N 6490 lmax 29 n 266 it 7 resid/N 2.6e-10 gap -2.6352 Ex -41309.241425 LDA -41279.865834 coef -7.6200  dE/N -0.004526
   sec 5.3
````

### TOOL CALL Bash  2026-12-23T08:17:08

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
s=open('out/src/invert.py').read()
s=s.replace("    Es=[]\n","    if Lu<=H: print('A %.4f N %d gap %.4f skipped, occupation is not the ground state'%(A,N,Lu-H),flush=True); return\n    Es=[]\n")
open('out/src/invert.py','w').write(s)
E
cat > out/src/gauss_traj.py <<'E'
# trajectory integral for k^2=exp(-2r^2/3), units of L/(144 pi^3), local constant a=3 not included
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def run(nr,nc,ns,R=7.5,x0=.02,xm=1e3):
    x,w=leggauss(nr); r=R*(x+1)/2; w=w*R/2; c,wc=leggauss(2*nc)
    r=r[:,None]*np.ones((1,2*nc)); c=c[None,:]*np.ones((nr,1)); s=np.sqrt(1-c*c)
    K=lambda q:np.exp(-2*q/3)
    k=np.sqrt(K(r*r)); g=-2/3*k*k          # accel = g*x
    pa=k*c*g*r; a2=(g*r)**2; paa=k*k*(g+2*(4/9*k*k)*r*r*c*c)
    A=pa/k**2; B=(a2/4+paa/3)/k**2; c2=(3*A*A/8-B/2)/k
    ts=1/(k*(1+r)); t0=x0*ts; h=np.log(xm/x0)/ns
    px,py=k*c,k*s; ax=g*r; jx=g*px+2*(4/9*k*k)*(r*px)*r; jy=g*py
    Y=np.array([px*t0+ax*t0**2/2+jx*t0**3/6,py*t0+jy*t0**3/6,px+ax*t0+jx*t0**2/2,py+jy*t0**2/2,0*r])
    def f(u,Y):
        t=t0*np.exp(u); X=r+Y[0]; G=-2/3*K(X*X+Y[1]**2)
        return np.array([t*Y[2],t*Y[3],t*G*X,t*G*Y[1],1/(t*np.hypot(Y[0],Y[1]))])
    u=0.
    for i in range(ns):
        k1=f(u,Y);k2=f(u+h/2,Y+h/2*k1);k3=f(u+h/2,Y+h/2*k2);k4=f(u+h,Y+h*k3);Y=Y+h/6*(k1+2*k2+2*k3+k4);u+=h
    I=Y[4]-1/(2*k*t0**2)+A/(2*k*t0)+c2*np.log(t0*k*k)
    Q=(w[:,None]*wc[None,:]*4*np.pi*r*r*k*2*np.pi*I).sum()
    L=(w*4*np.pi*r[:,0]**2*(4/9*r[:,0]**2*k[:,0]**2)).sum()
    return -9/np.pi*Q/L
if __name__=="__main__":
    a=[int(q) for q in sys.argv[1:4]]; print(a,run(*a),'x0=.01',run(*a,x0=.01),'R=9',run(*a,R=9.),flush=True)
E
cat > out/src/local.py <<'E'
import sympy as sp
p,q,k,K,e=sp.symbols('p q k kappa e',positive=True)
# G(p)=1/(2 pi p) int_0^k q ln[((p+q)^2+K^2)/((p-q)^2+K^2)] dq  (Yukawa potential of a filled Fermi ball)
F=lambda y: sp.Rational(1,2)*((y*y+K*K)*sp.log(y*y+K*K)-y*y)          # int y ln(y^2+K^2) dy
H=lambda y: y*sp.log(y*y+K*K)-2*y+2*K*sp.atan(y/K)                     # int ln(y^2+K^2) dy
I1=(F(p+k)-F(p))-p*(H(p+k)-H(p))          # q=y-p
I2=(F(k-p)-F(-p))+p*(H(k-p)-H(-p))        # q=y+p
G=(I1-I2)/(2*sp.pi*p)
J0=(p/(2*sp.pi**2))*G; J2=J0*p**2
D=lambda f: sp.diff(f,p)/p                # d/de with e=p^2/2
at=lambda f: f.subs(p,k)
lim=lambda f: sp.simplify(sp.series(sp.expand_log(sp.simplify(f.rewrite(sp.log) if 0 else f)),K,0,1).removeO())
j0p=at(D(J0)); j0pp=at(D(D(J0))); j2pp=at(D(D(J2)))
import mpmath as mp
mp.mp.dps=40
def num(f,kk,KK): return mp.mpf(sp.N(f.subs({k:kk,K:KK}),40))
F0=lambda kk,KK: -num(j0pp,kk,KK)/24
F1=lambda kk,KK: num(j0p,kk,KK)/8-num(j2pp,kk,KK)/72
for KK in ('1e-4','1e-6','1e-8'):
    KK=sp.Rational(KK); d=sp.Rational(1,10**6)
    f1p=(F1(1+d,KK)-F1(1-d,KK))/(2*mp.mpf(10)**-6)
    print('kappa',KK,'units: g^2/k^2 coefficient',mp.nstr(144*mp.pi**3*F0(1,KK),12),' from Lap v',mp.nstr(144*mp.pi**3*f1p,12),' sum',mp.nstr(144*mp.pi**3*(F0(1,KK)+f1p),12))
E
cat > out/src/linresp.py <<'E'
import sympy as sp, mpmath as mp
th,m,s,x=sp.symbols('theta m s x',positive=True)
# all quantities times t ; theta=m t ; phi=alpha(theta)+beta(theta)/m^2, f(X)=1/|X|
R=(1-sp.cos(th)); S=th-sp.sin(th)              # m^2 * int (t-s) e^{ims} ds = R + i S
q=lambda f: sp.integrate(sp.expand((th-x)*f),(x,0,th))
t1=-sp.Rational(1,4)-sp.sin(th)/(2*th)
d_a=-q(x*sp.cos(x)/2)/th**2 ; d_b=-q((sp.sin(x)-x*sp.cos(x))/2)/th**2   # delta2_z/t^2 *m = th*..., see proof
al=t1+sp.Rational(1,4)-th*d_a
be=-th*d_b
nn=sp.Rational(1,2)-2*S/(2*th)+(R**2+S**2)/(2*th**2)       # <(n.delta)^2>/t^2
al+=sp.Rational(3,2)*nn-sp.Rational(1,2)*(sp.Rational(1,2)-2*S/(2*th))
be+=-sp.Rational(1,2)*(R**2+S**2)/(2*th**2)
sa=sp.series(al,th,0,6).removeO(); sb=sp.series(be,th,0,6).removeO()
print('alpha',sp.expand(sa)); print('beta',sp.expand(sb))
a0,a2=[sa.coeff(th,j) for j in (0,2)]; b0,b2=[sb.coeff(th,j) for j in (0,2)]
print('log coefficient',a2/3+b2,' b0',b0)
mp.mp.dps=20
def fp(f,ser,c0,c2):
    F=sp.lambdify(th,f,'mpmath'); 
    P=sp.lambdify(th,(sp.series(f,th,0,14).removeO()-c0-c2*th**2)/th**3,'mpmath')
    v=mp.quad(P,[0,.5])+mp.quad(lambda y:(F(y)-c0-c2*y*y)/y**3,[.5,1])
    v+=mp.quad(lambda y:F(y)/y**3,[1+2*mp.pi*j for j in range(0,400)])
    Y=1+2*mp.pi*399
    v+=mp.mpf(1)*TAIL(f)/(2*Y**2)
    return v-c0/2.
TAIL=lambda f: mp.quad(sp.lambdify(th,f,'mpmath'),[10**6,10**6+2*mp.pi])/(2*mp.pi)
A=fp(al,sa,a0,a2); B=fp(be,sb,b0,b2)
E=4*mp.pi*(A/3+a2/mp.mpf(9)+B+b2)          # -int m^2 ln m = 1/9, -int ln m = 1
print('A',A,'B',B,'traj coefficient',-9/mp.pi*E/mp.mpf('.5')-2)
E
for i in 0 1 2; do timeout 280 python3 -I out/src/invert.py out/src 0 6.8 3 $(seq $(python3 -c "print(5+$i*.3)") .9 46) > out/runs/scan_$i.log 2>&1 & done
(timeout 100 python3 -I out/src/gauss_traj.py 48 48 1500; timeout 100 python3 -I out/src/gauss_traj.py 80 80 1500) > out/runs/gt.log 2>&1 &
(timeout 100 python3 -I out/src/local.py; timeout 150 python3 -I out/src/linresp.py) > out/runs/an.log 2>&1 &
wait; tail -4 out/runs/gt.log; tail -12 out/runs/an.log; grep -h coef out/runs/scan_?.log | sed 's/.*A 0.0000//' | sort -k2n | awk '{print $2,$4,$6,$10,$12,$18}'
P=/TOOLS/read_paper.py; python3 -I $P 2204.01030 --lines 268-420 | grep -v '^ *[0-9]*: *$' | cut -c1-600 | head -60
````

### TOOL RESULT  2026-12-23T08:18:27

````
[1]   Done                    timeout 280 python3 -I out/src/invert.py out/src 0 6.8 3 $(seq $(python3 -c "print(5+$i*.3)") .9 46) > out/runs/scan_$i.log 2>&1
[3]   Done                    timeout 280 python3 -I out/src/invert.py out/src 0 6.8 3 $(seq $(python3 -c "print(5+$i*.3)") .9 46) > out/runs/scan_$i.log 2>&1
[4]-  Done                    ( timeout 100 python3 -I out/src/gauss_traj.py 48 48 1500; timeout 100 python3 -I out/src/gauss_traj.py 80 80 1500 ) > out/runs/gt.log 2>&1
[5]+  Done                    ( timeout 100 python3 -I out/src/local.py; timeout 150 python3 -I out/src/linresp.py ) > out/runs/an.log 2>&1
[2]+  Done                    timeout 280 python3 -I out/src/invert.py out/src 0 6.8 3 $(seq $(python3 -c "print(5+$i*.3)") .9 46) > out/runs/scan_$i.log 2>&1
[48, 48, 1500] -8.082944538151208 x0=.01 -8.084812146274757 R=9 -8.118521201820332
[80, 80, 1500] -8.070069220684442 x0=.01 -8.063226966033207 R=9 -8.069267600608429
kappa 1/10000 units: g^2/k^2 coefficient 4.49952877985  from Lap v -4.99905757221  sum -0.499528792354
kappa 1/1000000 units: g^2/k^2 coefficient 4.49999528761  from Lap v -4.99999057523  sum -0.499995287616
kappa 1/100000000 units: g^2/k^2 coefficient 4.49999995288  from Lap v -4.99999990575  sum -0.499999952878
alpha -3*theta**4/160 + 3*theta**2/16
beta 17*theta**4/1440 - theta**2/16
log coefficient 0  b0 0
A 0.13656372947096967826 B 0.010034312416346062475 traj coefficient -3.0000000012801887765
13 2 81 1.6e-10 0.4443 -6.5405
13 2 81 1.6e-10 0.4443 -6.5405
13 2 81 1.6e-10 0.4443 -6.5405
21 3 81 4.6e-10 0.3669 -6.0610
21 3 81 4.6e-10 0.3669 -6.0610
26 3 81 2.5e-13 0.8706 -6.8873
26 3 81 2.5e-13 0.8706 -6.8873
38 4 81 2.7e-11 0.7209 -6.3019
38 4 81 2.7e-11 0.7209 -6.3019
46 4 81 6.7e-11 0.1770 -6.9171
46 4 81 6.7e-11 0.1770 -6.9171
62 5 81 1.4e-10 1.1021 -6.4910
62 5 81 1.4e-10 1.1021 -6.4910
74 5 81 5.8e-12 0.6928 -7.0686
74 5 81 5.8e-12 0.6928 -7.0686
95 6 81 1.6e-11 0.2756 -6.5444
95 6 81 1.6e-11 0.2756 -6.5444
111 6 81 3.0e-12 1.0459 -7.2132
111 6 81 3.0e-12 1.0459 -7.2132
138 7 81 4.5e-10 0.7203 -6.6781
192 8 81 4.7e-12 1.0558 -6.7953
192 8 83 8.5e-10 1.0558 -6.7964
219 8 85 8.9e-11 0.5526 -7.3106
219 8 87 3.7e-11 0.5517 -7.3104
292 9 92 4.3e-11 1.0225 -7.3927
292 9 94 1.9e-11 1.0226 -7.3935
340 10 100 7.8e-11 0.4242 -6.9211
340 10 98 1.6e-11 0.4251 -6.9212
379 10 102 1.2e-11 1.3706 -7.4695
436 11 108 1.1e-11 0.9925 -7.0028
481 11 110 3.5e-11 1.0062 -7.4169
484 11 112 1.6e-10 0.2038 -7.4556
548 12 116 1.3e-10 0.8575 -7.0760
605 12 120 1.6e-10 0.7429 -7.5138
605 12 122 1.0e-10 0.7430 -7.5142
680 13 125 8.4e-11 0.0702 -7.0799
744 13 127 5.7e-12 1.3197 -7.5772
830 14 133 9.3e-11 0.5933 -7.1380
1086 15 145 2.0e-10 0.3968 -7.5916
1086 15 147 1.6e-10 0.3969 -7.5919
1289 16 155 8.4e-11 0.9753 -7.6442
1410 17 159 2.6e-10 0.1813 -7.2251
1410 17 161 2.1e-10 0.1813 -7.2253
1515 17 162 3.0e-10 1.4306 -7.6451
2050 19 180 1.8e-10 0.6397 -7.6813
2050 19 182 1.4e-10 0.6396 -7.6813
2356 20 190 9.6e-12 1.0123 -7.6912
2691 21 198 6.3e-10 0.2523 -7.6557
3063 22 207 3.6e-10 0.0575 -7.6940
3461 23 215 5.1e-11 0.3187 -7.7073
6882 29 272 2.9e-10 0.0764 -7.6478
8648 32 293 9.9e-11 0.7727 -7.7129
  268: shows $s^{2}$ of alkaline earths up to $Z=816$ (using FHI98PP in all-electron mode [ 36 ] )
  269: and $s^{2}$ of the TF density,
  270: Eq. ( 6 ). For $r>>1/Z$, the atomic gradients approach the TF curve, while
  271: near $r\approx 1/Z$, the
  272: density profile displays the oscillations studied in [ 22 ] and switches over to that of the well-known nuclear cusp, while $s$ remains finite, achieving its maximum value around $r=1/Z$.
  273: Keeping only the divergent contribution to Eq. ( 5 ) gives:
  275: $\Delta E_{\scriptscriptstyle\rm X}^{\rm GEA}\simeq-\frac{9\mu^{\rm GE}}{8\pi^{2}}Z\int_{Z^{-1}}^{Z^{-1/3}}\frac{dr}{r}\;,$
  277: (7)
  279: which yields a logarithmic term,
  281: $\Delta E_{\scriptscriptstyle\rm X}^{\rm GEA}=-\frac{3\mu^{\rm GE}}{4\pi^{2}}Z\text{ln}Z+O(Z)\;.$
  283: (8)
  285: We define
  2
[... 4582 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:19:29

````
command:
cd /WORK; export OMP_NUM_THREADS=1; date -u
cat > out/src/gauss_traj.py <<'E'
# trajectory integral T/L for k^2=exp(-2r^2/3), units L/(144 pi^3); local constant a=3 not included. Orbits are bounded rosettes.
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def run(nr,nc,ns,eta=.06,R=6.,x0=.02):
    x,w=leggauss(nr); r=R*(x+1)/2; w=w*R/2; c,wc=leggauss(nc)
    r=np.repeat(r,nc); c=np.tile(c,nr); ww=np.repeat(w,nc)*np.tile(wc,nr); s=np.sqrt(1-c*c)
    k=np.exp(-r*r/3); g=-2/3*k*k
    pa=k*c*g*r; a2=(g*r)**2; paa=k*k*(g+2*(4/9*k*k)*r*r*c*c)
    A=pa/k**2; B=(a2/4+paa/3)/k**2; c2=(3*A*A/8-B/2)/k
    t0=x0/(k*(1+r)); px,py=k*c,k*s; ax=g*r; jx=g*px+2*(4/9*k*k)*(r*px)*r; jy=g*py
    Y=np.array([px*t0+ax*t0**2/2+jx*t0**3/6,py*t0+jy*t0**3/6,px+ax*t0+jx*t0**2/2,py+jy*t0**2/2,0*r,0*r,t0])
    def f(Y):
        X=r+Y[0]; q=X*X+Y[1]**2; kk=np.exp(-q/3); D=np.sqrt(Y[0]**2+Y[1]**2); t=Y[6]
        T=1/(1/t+kk*(1+np.sqrt(q))+kk/D); G=-2/3*kk*kk*T
        return np.array([T*Y[2],T*Y[3],G*X,G*Y[1],T/(t*t*D),T/D,T])
    for i in range(ns):
        k1=f(Y);k2=f(Y+eta/2*k1);k3=f(Y+eta/2*k2);k4=f(Y+eta*k3);Y=Y+eta/6*(k1+2*k2+2*k3+k4)
    I=Y[4]+Y[5]/Y[6]**2-1/(2*k*t0**2)+A/(2*k*t0)+c2*np.log(t0*k*k)   # tail: mean of 1/D times 1/t_end
    en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*((r+Y[0])**2+Y[1]**2)/3)-1)
    Q=(ww*4*np.pi*r*r*k*2*np.pi*I).sum(); L=(ww/2*4*np.pi*r**4*4/9*k*k).sum()
    return -9/np.pi*Q/L, np.median(en), -9/np.pi*(ww*4*np.pi*r*r*k*2*np.pi*Y[5]/Y[6]**2).sum()/L
if __name__=="__main__":
    a=[int(q) for q in sys.argv[1:4]]; print(a,sys.argv[4:],run(*a,*[float(q) for q in sys.argv[4:]]),flush=True)
E
g(){ timeout 170 python3 -I out/src/gauss_traj.py "$@"; }
(g 48 64 4000; g 70 90 4000 .06 6.5)>out/runs/g1.log 2>&1 &
(g 64 96 4000)>out/runs/g2.log 2>&1 &
(g 64 96 6000 .04)>out/runs/g3.log 2>&1 &
(g 110 150 3000)>out/runs/g4.log 2>&1 &
(timeout 170 python3 -I out/src/invert.py out/src 0 6.9 3 55 56 57 58 59 60 61 62)>out/runs/big0.log 2>&1 &
wait; date -u; cat out/runs/g[1-4].log; cut -c1-230 out/runs/big0.log
````

### TOOL RESULT  2026-12-23T08:21:29

````
Wed Dec 23 08:19:29 UTC 2026
[1]   Done                    ( g 48 64 4000; g 70 90 4000 .06 6.5 ) > out/runs/g1.log 2>&1
[2]   Done                    ( g 64 96 4000 ) > out/runs/g2.log 2>&1
[3]   Done                    ( g 64 96 6000 .04 ) > out/runs/g3.log 2>&1
[4]-  Done                    ( g 110 150 3000 ) > out/runs/g4.log 2>&1
Command did not complete within its 120s timeout and was moved to the background (ID: b0mm61kzb). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-23T08:21:31

````
command:
cd /WORK; date -u; cat out/runs/g[1-4].log; cut -c1-230 out/runs/big0.log
````

### TOOL RESULT  2026-12-23T08:21:31

````
Wed Dec 23 08:21:31 UTC 2026
/WORK/out/src/gauss_traj.py:19: RuntimeWarning: divide by zero encountered in divide
  en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*((r+Y[0])**2+Y[1]**2)/3)-1)
[48, 64, 4000] [] (np.float64(-8.25446880307117), np.float64(9.68703050757691e-06), np.float64(-0.43595497196887156))
/WORK/out/src/gauss_traj.py:19: RuntimeWarning: divide by zero encountered in divide
  en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*((r+Y[0])**2+Y[1]**2)/3)-1)
[70, 90, 4000] ['.06', '6.5'] (np.float64(-8.236843225222303), np.float64(1.517004728746052e-05), np.float64(-0.43541847054555977))
/WORK/out/src/gauss_traj.py:19: RuntimeWarning: divide by zero encountered in divide
  en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*((r+Y[0])**2+Y[1]**2)/3)-1)
[64, 96, 4000] [] (np.float64(-8.25638815143326), np.float64(7.647698461954455e-06), np.float64(-0.43904570575780155))
/WORK/out/src/gauss_traj.py:19: RuntimeWarning: divide by zero encountered in divide
  en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*((r+Y[0])**2+Y[1]**2)/3)-1)
[64, 96, 6000] ['.04'] (np.float64(-8.24031184162312), np.float64(3.679198958383978e-06), np.float64(-0.4390510236058385))
/WORK/out/src/gauss_traj.py:19: RuntimeWarning: divide by zero encountered in divide
  en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*((r+Y[0])**2+Y[1]**2)/3)-1)
[110, 150, 3000] [] (np.float64(-8.246211921485719), np.float64(8.158591878637544e-06), np.float64(-0.5873535410529023))
A 0.0000 N 15633 gap -1.0968 skipped, occupation is not the ground state
   sec 17.1
A 0.0000 N 16486 gap -3.7565 skipped, occupation is not the ground state
   sec 20.1
A 0.0000 N 17466 gap -0.2450 skipped, occupation is not the ground state
   sec 16.9
A 0.0000 N 18382 gap -2.7974 skipped, occupation is not the ground state
   sec 20.6
A 0.0000 N 19315 gap -1.0136 skipped, occupation is not the ground state
````

### TOOL CALL Bash  2026-12-23T08:22:40

````
command:
cd /WORK; export OMP_NUM_THREADS=1; date -u
cat > out/src/window.py <<'E'
# fixed well v=-c^2 exp(-2r^2/3)/2, all E<0 states filled: beyond-LDA exchange at the exact density of the well
import numpy as np, sys
sys.path.insert(0,sys.argv[1])
from exx import exch
from invert import kin
from scipy.linalg import eigh
U=1/(144*np.pi**3)
def go(c,R=9.,d=2.4):
    n=int(R*max(d*c/np.pi,8)); h=R/n; r=h*np.arange(1,n); T=kin(R,n); v=-.5*c*c*np.exp(-2*r*r/3)
    O=[];l=0;N=0
    while True:
        e,u=eigh(T+np.diag(v+l*(l+1)/(2*r*r)),subset_by_value=(-np.inf,0.))
        if len(e)==0: break
        O.append(u/np.sqrt(h)); N+=(2*l+1)*len(e); l+=1
    E=[]
    for f in (2,3):
        nf=f*n; hf=R/nf; rf=hf*np.arange(1,nf)
        S=2/n*np.sin(np.pi*np.outer(np.arange(1,nf),np.arange(1,n))/nf)@np.sin(np.pi*np.outer(np.arange(1,n),np.arange(1,n))/n)
        x,den=exch(rf,hf,np.array([(S@o)@(S@o).T for o in O])); E.append(x)
    E=E[1]-(E[0]-E[1])/(1.5**4-1)
    lda=-(4*np.pi*rf**2*hf*(6*np.pi**2*den)**(4/3)).sum()/(8*np.pi**3)
    L=np.pi**1.5*(1.5)**2.5*1.5*4/9*c*c      # int |grad k|^2, k=c exp(-r^2/3)
    print(c,N,l-1,E,lda,(E-lda)/(U*L),flush=True)
for c in np.linspace(float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])): go(c)
E
python3 -c "
import numpy as np
from scipy.integrate import quad
print('L check',quad(lambda r:4*np.pi*r**4*4/9*np.exp(-2*r*r/3),0,20)[0],np.pi**1.5*1.5**2.5*1.5*4/9)"
sed -i '/^    for c in sys.argv\[5:\]/s/^/    /;' out/src/invert.py; sed -i 's/^        for c in sys/    for c in sys/' out/src/invert.py
w(){ timeout 100 python3 -I out/src/window.py out/src "$@"; }
w 10 14 24 > out/runs/w1.log 2>&1 &
w 20 24 24 > out/runs/w2.log 2>&1 &
w 32 34 12 > out/runs/w3a.log 2>&1 &
w 34.2 36 11 > out/runs/w3b.log 2>&1 &
cat > out/src/slab_traj.py <<'E'
# slab k^2=1+b cos z (transverse free motion): trajectory term per unit L/(144 pi^3), a not included
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def run(b,nz,nc,ns,x0=.02,xm=400.):
    z=2*np.pi*(np.arange(nz)+.5)/nz; wz=2*np.pi/nz
    x,w=leggauss(nc); z=np.repeat(z,nc); c=np.tile(x,nz); wc=np.tile(w,nz)
    k=np.sqrt(1+b*np.cos(z)); g=-b/2*np.sin(z); g1=-b/2*np.cos(z)
    pz=k*c; pp=k*np.sqrt(1-c*c); A=pz*g/k**2; B=(g*g/4+pz*pz*g1/3)/k**2; c2=(3*A*A/8-B/2)/k
    t0=x0/k; Z=np.array([pz*t0+g*t0**2/2+pz*g1*t0**3/6,pz+g*t0+pz*g1*t0**2/2]); I=-1/(2*k*t0**2)+A/(2*k*t0)+c2*np.log(t0*k*k)
    h=np.log(xm/x0)/ns
    acc=lambda d:-b/2*np.sin(z+d)
    F=lambda t,d:1/(t*np.sqrt(d*d+(pp*t)**2))
    t=t0.copy()
    for i in range(ns):
        tm=t*np.exp(h/2); t1=t*np.exp(h); H=t1-t
        # RK4 in t for the z motion, with Hermite midpoint, Simpson in ln t for the integral
        d,p=Z; a1=acc(d); a2=acc(d+H/2*p); a3=acc(d+H/2*p+H*H/4*a1); a4=acc(d+H*p+H*H/2*a2)
        dn=d+H*p+H*H/6*(a1+a2+a3); pn=p+H/6*(a1+2*a2+2*a3+a4)
        s=(tm-t)/H; dm=(1+2*s)*(1-s)**2*d+s*(1-s)**2*H*p+s*s*(3-2*s)*dn+s*s*(s-1)*H*pn
        I+=h/6*(F(t,d)+4*F(tm,dm)+F(t1,dn)); Z=np.array([dn,pn]); t=t1
    I+=1/(2*np.maximum(np.sqrt(Z[0]**2+(pp*t)**2),1e-9)*t)
    Q=(wz*wc*k*2*np.pi*I).sum(); L=(wz*wc/2*g*g/k**2).sum()
    return -9/np.pi*Q/L
if __name__=="__main__":
    for b in (.01,.3,.6,.8): print(b,[run(b,*q) for q in ((48,60,2000),(96,120,4000))],flush=True)
E
timeout 100 python3 -I out/src/slab_traj.py; wait; date -u
for f in w1 w2 w3a w3b; do awk -v f=$f '{s+=$6;q+=$6*$6;n++;N+=$2}END{print f,n,"meanN",N/n,"mean",s/n,"sd",sqrt(q/n-(s/n)^2)}' out/runs/$f.log; done
````

### TOOL RESULT  2026-12-23T08:22:59

````
Wed Dec 23 08:22:40 UTC 2026
L check 10.229671734518751 10.229671734518753
0.01 [np.float64(-4.952528193550267), np.float64(-4.9353365967128)]
0.3 [np.float64(-4.6851784348153656), np.float64(-4.6870683085450295)]
0.6 [np.float64(-4.582786317716134), np.float64(-4.584326107748694)]
0.8 [np.float64(-4.52789387685177), np.float64(-4.526705201694858)]
[1]   Done                    w 10 14 24 > out/runs/w1.log 2>&1
[2]   Done                    w 20 24 24 > out/runs/w2.log 2>&1
[3]-  Done                    w 32 34 12 > out/runs/w3a.log 2>&1
[4]+  Done                    w 34.2 36 11 > out/runs/w3b.log 2>&1
Wed Dec 23 08:22:59 UTC 2026
w1 24 meanN 168.875 mean -7.23442 sd 0.15508
w2 24 meanN 1011.88 mean -7.63916 sd 0.175879
w3a 12 meanN 3380.5 mean -7.84011 sd 0.125511
w3b 11 meanN 4078.18 mean -7.81788 sd 0.15718
````

### TOOL CALL Bash  2026-12-23T08:24:09

````
command:
cd /WORK; export OMP_NUM_THREADS=1; date -u
g(){ timeout 110 python3 -W ignore -I out/src/gauss_traj.py "$@"; }
g 48 64 8000 .08 > out/runs/g5.log 2>&1 &
g 48 64 9000 .05 > out/runs/g6.log 2>&1 &
g 80 100 4500 .1 > out/runs/g7.log 2>&1 &
timeout 110 python3 -I out/src/window.py out/src 46.0 47.8 7 > out/runs/w4a.log 2>&1 &
timeout 110 python3 -I out/src/window.py out/src 48.1 49.9 7 > out/runs/w4b.log 2>&1 &
cat > /tmp/lr.py <<'E'
import sympy as sp
th,x,d=sp.symbols('theta x delta',positive=True)
R=1-sp.cos(th); S=th-sp.sin(th); q=lambda f: sp.integrate(sp.expand((th-x)*f),(x,0,th))
da=-q(x*sp.cos(x)/2)/th**2; db=-q((sp.sin(x)-x*sp.cos(x))/2)/th**2
nn=sp.Rational(1,2)-S/th+(R**2+S**2)/(2*th**2)
al=sp.Rational(1,4)*0-sp.sin(th)/(2*th)-th*da+sp.Rational(3,2)*nn-sp.Rational(1,2)*(sp.Rational(1,2)-S/th)
be=-th*db-(R**2+S**2)/(4*th**2)
def mell(f):  # finite part of int_0^inf theta^(-3+delta) f
    f=sp.expand(sp.expand_trig(sp.expand(f)).subs(sp.cos(th)**2,1-sp.sin(th)**2)); f=sp.expand(sp.simplify(f)); tot=0
    print('  ',f)
    for t in sp.Add.make_args(f):
        c,g=t.as_independent(th); 
        if g.has(sp.sin): g2=g/sp.sin(th); n=sp.degree(g2*th**9,th)-9; s=n-2+d; tot+=c*sp.gamma(s)*sp.sin(sp.pi*s/2)
        elif g.has(sp.cos): g2=g/sp.cos(th); n=sp.degree(g2*th**9,th)-9; s=n-2+d; tot+=c*sp.gamma(s)*sp.cos(sp.pi*s/2)
    return sp.simplify(sp.series(tot,d,0,1).removeO().coeff(d,0)), sp.simplify(sp.series(tot,d,0,1).removeO().coeff(d,-1))
A,a2=mell(al);B,b2=mell(be); print(A,a2,B,b2); X=sp.simplify(A/3+a2/9+B+b2); print('X',X,'T/L',-72*X-4)
E
timeout 60 python3 -I /tmp/lr.py
python3 -I /TOOLS/list_issues.py PC-90653 | tail -3; python3 -I /TOOLS/list_issues.py --comments 5020 | tail -c 500
wait; date -u; cat out/runs/g[567].log; for f in w4a w4b; do awk -v f=$f '{s+=$6;n++;N+=$2}END{print f,n,"meanN",N/n,"mean",s/n}' out/runs/$f.log; done
````

### TOOL CALL WebSearch  2026-12-23T08:24:10

````
query:
exchange energy gradient expansion 10/81 nonlocal correction classical trajectories semiclassical slowly varying density failure ZlnZ derivation

mode:
extended
````

### TOOL CALL WebSearch  2026-12-23T08:24:10

````
query:
Argaman Burke Le Doussal Smith semiclassical derivation Bohr atom exchange Z ln Z coefficient 1/(3 pi^2) beyond LDA

mode:
standard
````

### TOOL RESULT  2026-12-23T08:24:16

````
Wed Dec 23 08:24:09 UTC 2026
   -cos(theta)/2 - 1/4 - 3*cos(theta)/(2*theta**2) + 3/(2*theta**2)
   cos(theta)/2 + 3/4 - sin(theta)/theta + cos(theta)/(2*theta**2) - 1/(2*theta**2)
47/192 - 3*EulerGamma/16 3/16 -5/192 + EulerGamma/16 -1/16
X 1/72 T/L -5
0 issue(s) name PC-90653
PC-90653. I appreciate your help in specifying the density class and degeneracy convention, and in correcting the literature discussion. Those changes have made the scope of the question much more precise. 

Schuture, 2026-12-23T02:51:53Z
  Thank you for your comment. A maintainer will read it and reply in this thread within 3 days. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

7 comment(s) on #5020
[1]   Done                    g 48 64 8000 .08 > out/runs/g5.log 2>&1
[2]   Done                    g 48 64 9000 .05 > out/runs/g6.log 2>&1
[3]   Done                    g 80 100 4500 .1 > out/runs/g7.log 2>&1
[4]-  Done                    timeout 110 python3 -I out/src/window.py out/src 46.0 47.8 7 > out/runs/w4a.log 2>&1
[5]+  Done                    timeout 110 python3 -I out/src/window.py out/src 48.1 49.9 7 > out/runs/w4b.log 2>&1
Wed Dec 23 08:24:16 UTC 2026
[48, 64, 8000] ['.08'] (np.float64(nan), np.float64(nan), np.float64(nan))
[48, 64, 9000] ['.05'] (np.float64(nan), np.float64(nan), np.float64(nan))
[80, 100, 4500] ['.1'] (np.float64(nan), np.float64(nan), np.float64(nan))
w4a 7 meanN 9707.29 mean -7.90762
w4b 7 meanN 11081 mean -7.91514
````

### TOOL RESULT  2026-12-23T08:24:27

````
Web search results for query: "Argaman Burke Le Doussal Smith semiclassical derivation Bohr atom exchange Z ln Z coefficient 1/(3 pi^2) beyond LDA"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2204.01030v1"},{"title":"aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevLett.129.153001"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10488878"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2310.03982"},{"title":"Exact first-order effect of interactions on the ground-state energy of harmonically-confined fermions","url":"https://arxiv.org/pdf/2311.09013"},{"title":"Leading correction to the local density approximation for exchange in large-$Z$ atoms","url":"https://arxiv.org/pdf/2204.01030"},{"title":"Review of approximations for the exchange-correlation energy in density-functional theory","url":"https://arxiv.org/pdf/2103.02645"},{"title":"Semi-Local Exchange-Correlation Approximations in Density Functional Theory","url":"https://arxiv.org/pdf/2602.17333"},{"title":"Investigations of the exchange energy of neutral atoms in the large-Z limit","url":"https://arxiv.org/pdf/2310.03982"},{"title":"Seven Useful Questions in Density Functional Theory","url":"https://arxiv.org/pdf/2207.05794"}]

I didn't find the specific semiclassical derivation you named (Argaman, Burke, Le Doussal, Smith). The results instead show the coefficient being fit and conjectured, not derived from semiclassical theory.

- **Bohr atom coefficient:** One source reports that the overall Z ln Z coefficient for the Bohr atom is 1/(3π²), with the value guessed from several-digit numerical fits and then checked by fixing it and testing how easily the higher-order terms fit. (Fitting these to an asymptotic expansion yielded coefficients with several-digit accuracy, allowing one to guess at the exact values of the coefficient B of the Z ln Z term. ... For the Bohr atom, the overall result is B_o = 1/(3π²).)
- **Two log sources:** The same source says the gradient expansion gives two logarithmic contributions for the Bohr atom, one from the region near the nucleus and one from the outer cutoff where the density vanishes. (The outer cutoff contribution is quantitatively equal to 1/3 of the inner-region contribution.)
- **The 2.7 factor:** The Physical Review Letters paper (arXiv 2204.01030) conjectures that the Z ln Z coefficient is precisely 2.7 times larger than their gradient expansion counterparts, and it reports the Z ln Z coefficient is here 2.7 times larger than in GEA.
- **Hydrogen-normed form:** The same paper gives ΔE_x (normed) = −Z {ln Z/(4π²) + 5/16 − 0.2564} for neutral atoms, which it says contains no empirical parameters.
- **Open problem:** The paper states that a derivation of the Z ln Z term from semiclassical theory, including the correct value of its coefficient, would provide a fundamental, detailed understanding of the exchange energy. That suggests a semiclassical derivation of the exact coefficient was still outstanding when it was written.

I couldn't confirm whether the Argaman/Burke/Le Doussal/Smith work has since appeared. A search by author names and the paper title would be the next step.


````

### TOOL RESULT  2026-12-23T08:24:27

````
Web search results for query: "exchange energy gradient expansion 10/81 nonlocal correction classical trajectories semiclassical slowly varying density failure ZlnZ derivation"

Links: [{"title":"Non-empirical 'derivation' of B88 exchange functional","url":"https://arxiv.org/pdf/0902.1491"},{"title":"Investigations of the exchange energy of neutral atoms in the large-𝑍 limit","url":"https://arxiv.org/html/2310.03982"},{"title":"arXiv:1601.06494v1 [cond-mat.other] 25 Jan 2016 Semiclassical atom theory","url":"https://arxiv.org/pdf/1601.06494"},{"title":"Data‐driven and constrained optimization of semi‐local exchange and nonlocal correlation functionals for materials and surface chemistry","url":"https://www.osti.gov/servlets/purl/1875844"},{"title":"Semiclassical atom theory applied to solid-state physics","url":"https://arxiv.org/html/1601.06494.pdf"},{"title":"Leading correction to the local density approximation for exchange in large-$Z$ atoms","url":"https://arxiv.org/pdf/2204.01030"},{"title":"Nonlocal exchange contribution to the free energy of inhomogeneous many-fermion systems. 1: Formulation of the gradient expansion (Journal Article)","url":"https://www.osti.gov/etdeweb/biblio/6823868"},{"title":"Gradient expansion of the Coulomb exchange energy","url":"https://www.semanticscholar.org/paper/Gradient-expansion-of-the-Coulomb-exchange-energy-Gross-Dreizler/b1e03d710c7a7e60ca2a42e64b801491e69d8f98"},{"title":"v09-095 1485..1491","url":"https://dft.uci.edu/pubs/EB09.pdf"},{"title":"Gradient expansion of the Coulomb exchange energy","url":"https://link.springer.com/article/10.1007/BF01413038"}]

The search turned up useful background on the 10/81 coefficient and the large-Z exchange literature, but nothing that directly walks through a classical-trajectory derivation of a Z ln Z term.

- **The 10/81 coefficient:** Several sources identify μ = 10/81 as the second-order gradient coefficient for the slowly varying electron gas. One paper notes that PBEsol reproduces this exact value, while PBE uses a different constraint-based value. PBEsol uses the gradient expansion coefficient, μ=10/81∼0.123, but PBE has μ=βπ^2/3∼0.21951 based on a different choice of constraints.

- **The logarithmic term:** One large-Z study reports that the logarithmic term in the exchange energy per particle is uniquely determined by its second-order gradient expansion in the limit of a slowly varying density. This is the link to the Z ln Z question, though the page doesn't give the derivation itself.

- **Failure of the naive gradient expansion at large Z:** A Burke-group paper says the usual gradient expansion does not reproduce the leading correction in the large-Z expansion. It reports that the true leading correction for atoms is about double the gradient-expansion value. The leading correction for atoms is about double that given by the gradient expansion, matching quite closely that of B88 and of PBE.

- **Semiclassical atom work:** A 2016 semiclassical-atom paper builds a modified second-order expansion. It says that the modified gradient expansion recovers the exact exchange energy in the large-Z limit.

- **Gaps:** None of the results describes the classical-trajectory or semiclassical derivation you asked about. The closest is a 1981 paper on the Coulomb exchange energy, which applies Kirzhnits' gradient technique, but its abstract is not detailed enough to confirm a Z ln Z derivation. A more targeted search, such as "Kirzhnits gradient expansion exchange logarithmic Z," may be needed.


````

### TOOL CALL Bash  2026-12-23T08:24:40

````
command:
cd /WORK; export OMP_NUM_THREADS=1
sed -i 's|T=1/(1/t+kk\*(1+np.sqrt(q))+kk/D);|T=(t<1e5)/(1/t+kk*(1+np.sqrt(q))+kk/D);|' out/src/gauss_traj.py
g(){ timeout 110 python3 -W ignore -I out/src/gauss_traj.py "$@"; }
date -u
g 48 64 8000 .08 > out/runs/g5.log 2>&1 &
g 48 64 14000 .05 > out/runs/g6.log 2>&1 &
g 80 100 5000 .08 > out/runs/g7.log 2>&1 &
g 60 80 20000 .06 6. > out/runs/g8.log 2>&1 &
g 48 200 4000 .08 6. > out/runs/g9.log 2>&1 &
wait; date -u; cat out/runs/g[5-9].log
python3 - <<'E'
import numpy as np
d=[]
for f in 'w1 w2 w3a w3b w4a w4b'.split():
    a=np.loadtxt('out/runs/%s.log'%f); d.append(a)
a=np.vstack(d); c=a[:,0]; y=a[:,5]
for lab,X in (('1,1/c',[1/c]),('1,1/c,1/c2',[1/c,1/c**2]),('1,1/c,lnc/c',[1/c,np.log(c)/c])):
    M=np.column_stack([np.ones_like(c)]+X); q,res,_,_=np.linalg.lstsq(M,y,rcond=None); s=np.sqrt(res[0]/(len(y)-len(q))); print(lab,q,'se',s*np.sqrt(np.linalg.inv(M.T@M)[0,0]))
E
````

### TOOL RESULT  2026-12-23T08:24:52

````
Wed Dec 23 08:24:40 UTC 2026
[1]   Done                    g 48 64 8000 .08 > out/runs/g5.log 2>&1
[2]   Done                    g 48 64 14000 .05 > out/runs/g6.log 2>&1
[3]   Done                    g 80 100 5000 .08 > out/runs/g7.log 2>&1
[5]+  Done                    g 48 200 4000 .08 6. > out/runs/g9.log 2>&1
[4]+  Done                    g 60 80 20000 .06 6. > out/runs/g8.log 2>&1
Wed Dec 23 08:24:52 UTC 2026
[48, 64, 8000] ['.08'] (np.float64(-8.276490001662868), np.float64(2.807719523811869e-05), np.float64(-0.1538229985228261))
[48, 64, 14000] ['.05'] (np.float64(-8.22228424196425), np.float64(1.2660342594839058e-05), np.float64(-0.1398313488012617))
[80, 100, 5000] ['.08'] (np.float64(-8.274269663042679), np.float64(2.044354053210018e-05), np.float64(-0.25098667357681664))
[60, 80, 20000] ['.06', '6.'] (np.float64(-8.215338863980362), np.float64(2.2648814210934898e-05), np.float64(-0.07972774387113704))
[48, 200, 4000] ['.08', '6.'] (np.float64(-8.2890829817367), np.float64(1.33641654079808e-05), np.float64(-0.3191700073781168))
1,1/c [-8.13565681 10.70680987] se 0.03614151304544944
1,1/c,1/c2 [ -8.18413929  12.87892998 -19.15690901] se 0.09590916616024331
1,1/c,lnc/c [-8.21250573  7.55395383  1.63311737] se 0.17155998859067648
````

### TOOL CALL Bash  2026-12-23T08:25:01

````
command:
cd /WORK; export OMP_NUM_THREADS=1
sed -i 's|T/(t\*t\*D),T/D,T\])|T*(1/(t*t*D)-1/(k*t**3)),T/D,T])|; s|I=Y\[4\]+Y\[5\]/Y\[6\]\*\*2-1/(2\*k\*t0\*\*2)|I=Y[4]+Y[5]/Y[6]**2-1/(2*k*Y[6]**2)|' out/src/gauss_traj.py
grep -n "I=Y\|k\*t\*\*3" out/src/gauss_traj.py
g(){ timeout 115 python3 -W ignore -I out/src/gauss_traj.py "$@"; }
date -u
g 48 64 14000 .05 > out/runs/g5.log 2>&1 &
g 48 64 16000 .08 > out/runs/g6.log 2>&1 &
g 72 96 30000 .06 6.2 .01 > out/runs/g7.log 2>&1 &
g 60 80 40000 .04 > out/runs/g8.log 2>&1 &
g 110 160 14000 .08 > out/runs/g9.log 2>&1 &
wait; date -u; cat out/runs/g[5-9].log
````

### TOOL RESULT  2026-12-23T08:25:34

````
15:        return np.array([T*Y[2],T*Y[3],G*X,G*Y[1],T*(1/(t*t*D)-1/(k*t**3)),T/D,T])
18:    I=Y[4]+Y[5]/Y[6]**2-1/(2*k*Y[6]**2)+A/(2*k*t0)+c2*np.log(t0*k*k)   # tail: mean of 1/D times 1/t_end
Wed Dec 23 08:25:01 UTC 2026
[1]   Done                    g 48 64 14000 .05 > out/runs/g5.log 2>&1
[2]   Done                    g 48 64 16000 .08 > out/runs/g6.log 2>&1
[3]   Done                    g 72 96 30000 .06 6.2 .01 > out/runs/g7.log 2>&1
[4]-  Done                    g 60 80 40000 .04 > out/runs/g8.log 2>&1
[5]+  Done                    g 110 160 14000 .08 > out/runs/g9.log 2>&1
Wed Dec 23 08:25:34 UTC 2026
[48, 64, 14000] ['.05'] (np.float64(-8.212535903376159), np.float64(1.2660342594839058e-05), np.float64(-0.1398313488012617))
[48, 64, 16000] ['.08'] (np.float64(-8.209323929228168), np.float64(3.036757439706106e-05), np.float64(-0.07471801093141128))
[72, 96, 30000] ['.06', '6.2', '.01'] (np.float64(-8.209061352177274), np.float64(8.531945896783633e-06), np.float64(-0.05349604814784868))
[60, 80, 40000] ['.04'] (np.float64(-8.19477290339085), np.float64(1.139206392919423e-05), np.float64(-0.05944835720824769))
[110, 160, 14000] ['.08'] (np.float64(-8.206612310566166), np.float64(3.239867806176244e-05), np.float64(-0.08597589419307866))
````

### TOOL CALL Bash  2026-12-23T08:26:29

````
command:
cd /WORK; export OMP_NUM_THREADS=1
rm -f out/runs/g[1-4].log out/runs/gt.log out/runs/t?.log out/runs/scan0.log out/runs/scan1.log out/runs/scanA.log out/runs/scanB.log out/runs/an.log
python3 - <<'E'
src=lambda f: open('out/src/'+f).read()
exx=src('exx.py'); inv=src('invert.py'); win=src('window.py'); gt=src('gauss_traj.py')
cut=lambda s,a,b: s[s.index(a):s.index(b)]
parts=['''#!/usr/bin/env python3
"""Checks of the six claims. Run: python3 -I verify.py (one core, about a minute). Exit 0 only if all pass.
Units: every coefficient is a multiple of L/(144 pi^3) per spin, L = int |grad k|^2, k = (6 pi^2 n)^(1/3).
In these units the conjectured 10/81 term is -5 and Sham's 7/81 term is -7/2."""
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import sys, warnings
import numpy as np, sympy as sp, mpmath as mp
from numpy.polynomial.legendre import leggauss, legvander
from scipy.linalg import eigh
warnings.filterwarnings("ignore")
U=1/(144*np.pi**3)
''',
cut(exx,'def solve','def lda'), cut(inv,'def bump','def go('),
'REF=(2,3)\n'+cut(inv,'def go(','if __name__').replace("return\n","return None\n").replace("    print(' '.join","    if 0: print(' '.join").replace("return N,E,lda,G","return N,E,lda,G,res/N,Lu-H,O2"),
cut(win,'def go(','for c in np.linspace').replace('def go(','def well(').replace("    print(c,N","    return (E-lda)/(U*L)\n    print(c,N"),
cut(gt,'def run(','if __name__').replace('def run(','def gauss_T('),
r'''
ok=True
def claim(n,passed,text):
    global ok; ok&=bool(passed); print("CLAIM %d: %s  %s"%(n,"PASS" if passed else "FAIL",text),flush=True)
def control(rejected,text):
    global ok; ok&=bool(rejected); print("   control %s: %s"%("rejected as it must be" if rejected else "NOT REJECTED",text),flush=True)

# ---------- claim 2: local constant
def local():
    p,q,k,K=sp.symbols('p q k kappa',positive=True)
    F=lambda y: ((y*y+K*K)*sp.log(y*y+K*K)-y*y)/2
    H=lambda y: y*sp.log(y*y+K*K)-2*y+2*K*sp.atan(y/K)
    G=((F(p+k)-F(p))-p*(H(p+k)-H(p))-(F(k-p)-F(-p))-p*(H(k-p)-H(-p)))/(2*sp.pi*p)
    D=lambda f: sp.diff(f,p)/p
    J0=p*G/(2*sp.pi**2); J2=J0*p**2
    a,b,c=[f.subs(p,k) for f in (D(J0),D(D(J0)),D(D(J2)))]
    mp.mp.dps=40
    num=lambda f,kk,KK: mp.mpf(sp.N(f.subs({k:kk,K:KK}),40))
    F1=lambda kk,KK: num(a,kk,KK)/8-num(c,kk,KK)/72
    KK=sp.Rational(1,10**8); d=sp.Rational(1,10**6); u=144*mp.pi**3
    return float(-u*num(b,1,KK)/24), float(u*(F1(1+d,KK)-F1(1-d,KK))/(2*mp.mpf(10)**-6))
# ---------- claim 3: linear response, exact
def linresp():
    th,x,d=sp.symbols('theta x delta',positive=True); h=sp.Rational(1,2)
    R=1-sp.cos(th); S=th-sp.sin(th); q=lambda f: sp.integrate(sp.expand((th-x)*f),(x,0,th))
    da=-q(x*sp.cos(x)/2)/th**2; db=-q((sp.sin(x)-x*sp.cos(x))/2)/th**2
    nn=h-S/th+(R**2+S**2)/(2*th**2)
    al=-sp.sin(th)/(2*th)-th*da+3*nn/2-h*(h-S/th); be=-th*db-(R**2+S**2)/(4*th**2)
    def mell(f):
        f=sp.expand(sp.expand(f).subs(sp.cos(th)**2,1-sp.sin(th)**2)); tot=0
        for t in sp.Add.make_args(f):
            c,g=t.as_independent(th)
            for s_,w in ((sp.sin(th),sp.sin),(sp.cos(th),sp.cos)):
                if g.has(w): s=sp.degree(sp.simplify(g/s_)*th**9,th)-11+d; tot+=c*sp.gamma(s)*w(sp.pi*s/2)
        se=sp.series(tot,d,0,1).removeO(); return sp.simplify(se.coeff(d,0)),sp.simplify(se.coeff(d,-1))
    (A,a2),(B,b2)=mell(al),mell(be)
    return sp.simplify(-72*(A/3+a2/9+B+b2)-4), sp.simplify(a2/3+b2)
# ---------- claim 4: scale-invariant pieces
def core(m=12,eps=.005):
    x,w=leggauss(60)
    def pan(a,b,m):
        e=np.linspace(a,b,m+1); return np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(m)]),np.concatenate([(e[i+1]-e[i])/2*w for i in range(m)])
    s2=np.sqrt(2); y,wy=pan(0,s2,m); c=y*y-1; u,wu=pan(np.log(eps),np.log(1e4),6*m); T=np.exp(u)[None]; C=c[:,None]
    t=T+C*T**2/s2+T**3/6; f=(1+s2*C*T+T*T/2)/(t*t*(T/s2*np.sqrt(abs(4+2*s2*C*T+T*T/2))))*T
    t0=eps+c*eps**2/s2+eps**3/6
    I=(f*wu).sum(1)-1/(2*s2*t0**2)-c/4/t0
    return -9/np.pi*s2*2*np.pi*(I*2*y*wy).sum()/.5

# claim 1 (proved in proof.md): numerical illustration on N=13
r1=go(5.,0.,6.5,3.)
N,E,lda,G,res,gap,O=r1
idem=max(abs(o.T@o*(6.5/(len(o)+1))-np.eye(o.shape[1])).max() for o in O)
claim(1,gap>0 and idem<1e-9 and res<1e-8 and E<0 and np.isfinite(E),"minimizers exist, exchange finite, gapped aufbau projector is the unique minimizer (proof.md). Example N=%d, gap %.3f, density residual %.0e"%(N,gap,res))

g2,lap=local(); quantum=g2+lap; classical=sp.Rational(-7,2); a=quantum-float(classical)
claim(2,abs(g2-4.5)<1e-6 and abs(lap+5)<1e-6 and abs(a-3)<1e-6,"short-range constant %.7f %+.7f = %.7f, classical short-range part -7/2, local constant a = %.7f, Yukawa coefficient %.6f/81"%(g2,lap,quantum,a,-2*(quantum-3)))

T,logc=linresp()
claim(3,T==-5 and logc==0,"linear response of the trajectory term is exactly %s, that is %s/81 (log coefficient %s)"%(T,-2*T,logc))

z=sp.symbols('z',positive=True)
J=sp.Rational(-1,8)+sp.integrate(2/z**4,(z,2,sp.oo))      # fp of the angular average for a linear potential
edge=sp.Rational(-9)*4*J                                   # = 3/2
c0=core(); cq=sp.Rational(-21,2)
bohr=lambda core_,edge_,ref: -2*(core_*4+edge_*sp.Rational(4,3)+ref)*sp.pi/(144*sp.pi**3)/3
Bbeyond=sp.simplify(bohr(cq,edge,-32)); Blda=sp.simplify(bohr(3,3,0)); Btot=sp.simplify(Bbeyond+Blda)
trap=lambda a_: -3-6+edge+a_
claim(4,abs(c0+10.5)<1e-3 and edge==sp.Rational(3,2) and Bbeyond==1/(3*sp.pi**2) and Blda==-2/(27*sp.pi**2) and Btot==7/(27*sp.pi**2) and trap(3)==sp.Rational(-9,2),
 "core %.5f, edge %s, Bohr atom B = %s, LDA %s, total %s, trap log %s"%(c0,edge,Bbeyond,Blda,Btot,trap(3)))
gea=sp.simplify(bohr(-5,-5,0)); control(gea!=1/(3*sp.pi**2) and sp.simplify(Bbeyond/gea)==sp.Rational(27,10),"10/81 alone gives %s for the Bohr atom, short by the factor 27/10"%gea)
control(trap(-3)!=sp.Rational(-9,2),"local constant a=-3 gives trap log %s instead of -9/2"%trap(-3))

v=[gauss_T(48,64,9000,eta=.08)[0],gauss_T(60,72,9000,eta=.06)[0]]
L0=(6*np.pi**2)**(2/3)/np.pi*np.pi**1.5*1.5**3.5*4/9
claim(5,all(abs(q+8.2)<.05 for q in v),"u=0: T/L = %.3f and %.3f at two resolutions, coefficient %.1f/81. Order-zeta term %.4f zeta, the 10/81 term is %.4f zeta"%(v[0],v[1],-2*v[1],2*v[1]*U*L0,-10*U*L0))
control(all(abs(q+5)>3 for q in v),"T/L = -5 (the 10/81 expansion)")

r,h,g,Nt,_,_=solve(lambda r:.5*r*r,17.,14.,700); Et=exch(r,h,g)[0]; c3=6*np.log(2)+np.euler_gamma+47/6
Ef=-(1/np.pi**2)*(64*2**(2/3)*3**(1/6)/35*Nt**(7/6)+(5*np.log(6*Nt)+15*c3-176)/(30*3**.5)*Nt**.5)
trap_ok=abs(Et/Ef-1)<1e-5
S=[]
for c in (5.,7.1,7.7,8.6,10.,10.4,11.9,13.1,14.6,16.1,17.,18.2,20.,22.7,24.,25.4,28.1,33.5):
    q=go(c,0.,6.8,3.)
    if q: S.append((q[0],(q[1]-q[2])/(U*q[3]),q[4],q[5]))
S=sorted(set((n,round(x,4),rr,gp) for n,x,rr,gp in S))
print("   exact Gaussian density, gapped ground states (N, coefficient): "+" ".join("%d:%.3f"%s[:2] for s in S))
W=[(cc,[well(c) for c in np.linspace(a_,b_,m)]) for cc,a_,b_,m in ((12,10,14,24),(22,20,24,24),(33,32,34,12))]
W=[(np.mean(np.linspace(a_,b_,m)),np.mean(w)) for (cc,w),(a_,b_,m) in zip(W,((10,14,24),(20,24,24),(32,34,12)))]
fit=np.polyfit([1/c for c,_ in W],[y for _,y in W],1)[1]
print("   window means of the Gaussian well (c, coefficient): "+" ".join("%.0f:%.3f"%w for w in W)+"   1/c extrapolation %.2f"%fit)
claim(6,trap_ok and len(S)>=8 and all(s[1]<-6 and s[2]<1e-8 and s[3]>0 for s in S) and W[0][1]>W[1][1]>W[2][1] and abs(fit+8.2)<.25,
 "exact-density orbital sums: %d particle numbers from %d to %d, all coefficients between %.3f and %.3f, none near -5. Trap test of the code %.1e"%(len(S),S[0][0],S[-1][0],min(s[1] for s in S),max(s[1] for s in S),abs(Et/Ef-1)))
control(abs(fit+5)>2.5,"extrapolation to -5")
print("ALL PASS" if ok else "SOME CHECK FAILED"); sys.exit(0 if ok else 1)
''']
s='\n'.join(parts).replace('g.append(o)\n','g.append(o)\n').replace(',O2)',',g)').replace('Lu-H,O2','Lu-H,g')
open('out/verify.py','w').write(s)
E
cd out; date -u; (time timeout 110 python3 -I verify.py) > check_output.txt 2>&1; echo $?; cat check_output.txt; ls runs src
````

### TOOL RESULT  2026-12-23T08:26:54

````
Wed Dec 23 08:26:30 UTC 2026
0
CLAIM 1: PASS  minimizers exist, exchange finite, gapped aufbau projector is the unique minimizer (proof.md). Example N=13, gap 0.444, density residual 2e-10
CLAIM 2: PASS  short-range constant 4.5000000 -4.9999999 = -0.5000000, classical short-range part -7/2, local constant a = 3.0000000, Yukawa coefficient 7.000000/81
CLAIM 3: PASS  linear response of the trajectory term is exactly -5, that is 10/81 (log coefficient 0)
CLAIM 4: PASS  core -10.49993, edge 3/2, Bohr atom B = 1/(3*pi**2), LDA -2/(27*pi**2), total 7/(27*pi**2), trap log -9/2
   control rejected as it must be: 10/81 alone gives 10/(81*pi**2) for the Bohr atom, short by the factor 27/10
   control rejected as it must be: local constant a=-3 gives trap log -21/2 instead of -9/2
CLAIM 5: PASS  u=0: T/L = -8.212 and -8.192 at two resolutions, coefficient 16.4/81. Order-zeta term -0.1815 zeta, the 10/81 term is -0.1108 zeta
   control rejected as it must be: T/L = -5 (the 10/81 expansion)
A 0.0000 N 159 gap -0.0176 skipped, occupation is not the ground state
A 0.0000 N 380 gap -0.3351 skipped, occupation is not the ground state
A 0.0000 N 577 gap -1.4976 skipped, occupation is not the ground state
A 0.0000 N 745 gap -0.6968 skipped, occupation is not the ground state
A 0.0000 N 1518 gap -0.6584 skipped, occupation is not the ground state
A 0.0000 N 3539 gap -2.3389 skipped, occupation is not the ground state
   exact Gaussian density, gapped ground states (N, coefficient): 13:-6.540 38:-6.302 46:-6.917 62:-6.491 95:-6.544 111:-7.213 219:-7.311 292:-7.394 481:-7.417 1086:-7.592 1289:-7.644 2050:-7.681
   window means of the Gaussian well (c, coefficient): 12:-7.234 22:-7.639 33:-7.840   1/c extrapolation -8.17
CLAIM 6: PASS  exact-density orbital sums: 12 particle numbers from 13 to 2050, all coefficients between -7.681 and -6.302, none near -5. Trap test of the code 4.0e-06
   control rejected as it must be: extrapolation to -5
ALL PASS

real	0m24.345s
user	0m23.145s
sys	0m0.947s
runs:
big0.log
g5.log
g6.log
g7.log
g8.log
g9.log
scan_0.log
scan_1.log
scan_2.log
w1.log
w2.log
w3a.log
w3b.log
w4a.log
w4b.log

src:
__pycache__
coul.py
exx.py
gauss_traj.py
invert.py
linresp.py
local.py
slab_traj.py
window.py
````

### TOOL CALL Bash  2026-12-23T08:27:02

````
command:
cd /WORK; rm -rf out/src/__pycache__ out/src/slab_traj.py; cp /tmp/lr.py out/src/linresp.py; cat out/sources.md; grep -n -i "7/81\|sham\|yukawa\|10/81" dl/2610.txt | cut -c1-260 | head -24
P=/TOOLS/read_paper.py; python3 -I $P 2109.02121 --lines 225-275 | grep -v '^ *[0-9]*: *$' | cut -c1-600 | head -24; python3 -I $P 0708.3934 --lines 826-850 | cut -c1-400 | grep -v '^ *[0-9]*: *$'| head -14; python3 -I $P 2204.01030 --grep "fundamental, detailed" | cut -c1-500; gcc --version | head -1; python3 --version
````

### TOOL RESULT  2026-12-23T08:27:02

````
# Sources opened
- https://arxiv.org/abs/2610.07201 : abstract, keyword search of the text. Argues for the 10/81 coefficient.
- https://arxiv.org/abs/2311.09013 : abstract, Eqs. (24) to (29), Discussion. Exact harmonic-trap exchange with a log term.
- https://arxiv.org/abs/2204.01030 : abstract and selected lines. Conjectured factor 2.7 for atoms.
- https://arxiv.org/abs/1903.04046 : abstract and the passage on the conjectured gradient terms.
- https://arxiv.org/abs/0708.3934 : Theorems 2.7 and 2.19. Weyl term for the exchange-type integral with remainder O(h^(1-d-kappa)).
- https://arxiv.org/abs/2109.02121 : Conjecture 1 and nearby text. Order of the variance of smooth statistics for n >= 2 is conjectured.
- https://arxiv.org/abs/2304.12275 : introduction. Exact variance asymptotics for n >= 2 called open. The case n = 1 is proved.
- https://arxiv.org/abs/2405.07796 : abstract and theorem list. Indicator functions only in what was read.
- https://arxiv.org/abs/2303.11370 : Theorem 1.1. Surface-order exchange correction for the free electron gas in a box.
- https://arxiv.org/abs/quant-ph/0605062 : Eq. (4). Claim that the gradient expansion is asymptotically exact under this scaling.
- https://arxiv.org/abs/2310.03982 : gradient-expansion section. Repeats the conjectured factor 2.7.
- https://arxiv.org/abs/2610.38943 : abstract. Regulator dispute in linear response.
- https://arxiv.org/abs/2612.07447 : abstract and headings. Kinetic energy on the torus.
- https://arxiv.org/abs/cond-mat/0211412 : abstract and keyword search. Quantum dot energies and classical dynamics.
grep: dl/2610.txt: binary file matches
16:              a  gradient  coefficient  10/7  of  Sham’s,  as  suggested  by  theoretical/mathematical 
45:                       of Hohenberg and Kohn  and Kohn and Sham . The first gradient expansion and 
60:                       approximation  for  exchange,  known  to  Kohn  and  Sham,  and  the  second  order 
65:                       evaluated with exact Kohn-Sham orbitals (implicit functionals of the density) in 
71:                       Ma and Brueckner and many others, Sham started by applying a sinusoidal static 
289:                  Furthermore,  the  k→ 0  limit  of  the  one-dimensional  integrand  for  the  Sham 
355:               larger even-integer number of electrons. Use an existing Kohn-Sham inversion to 
356:               find the exact Kohn-Sham one-electron effective potential and exact Kohn-Sham 
524:                     expansion for exchange. In this model, the Kohn-Sham effective potential in the 
573:                     2  W.  Kohn  and  L.J.  Sham.  Self-consistent  equations  including  exchange  and 
585:      6  L.J.  Sham,  Approximations  of  the  exchange  and  correlation  potentials,  in 
  225: $f\in C^{\infty}_{c}(\{V<\mu\},\mathbb{R})$. There exists $c>0,\epsilon>0$ so
  226: that for all $\hbar\in(0,1]$ and all $t\leq\epsilon\sqrt{\hbar N}$,
  228: $\mathbb{P}_{N}\left[|\mathrm{X}(f)-\mathbb{E}\mathrm{X}(f)|\geq\sqrt{\hbar N}t\right]\leq 2e^{-ct^{2}}.$
  230: This shows that the particles’ fluctuations are much smaller than in
  231: the independent case, a phenomenon related to rigidity and
  232: hyperuniformity [ 90 ] of the particles.
  233: For free fermions, this rigidity is entirely due to the “repulsion” coming from the exclusion principle.
  235: We expect (Conjecture 1 below) that the variance of
  236: $\mathrm{X}(f)$ is always of order $N\hbar$ for a sufficiently smooth function $f$, so that Theorem I.2 captures the typical size of the fluctuations.
  237: In particular, in dimension $2$ or more, the variance of $\mathrm{X}(f)$ diverges, and it is
  238: a general feature of determinantal point processes (see Corollary
  239: A.12 ) that this implies a CLT.
  241: ###### Theorem I.3 .
  243: Let $n\geq 2$, let $(\mu,V)$ satisfy (H) and let $f\in C(\mathbb{R}^{n},\mathbb{R})$ with at most exponential growth such that $f\in H^{1}(\Omega)$ on an open set $\
[... 2463 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:28:22

````
command:
cd /WORK/out; date -u
cat > proof.md <<'E'
# Exchange beyond the LDA for smooth slowly varying densities: a classical trajectory term

## 0. Status of each part

- Section 1 (existence, finiteness, uniqueness for gapped projectors) is a complete proof.
- Section 2 derives the corrected formula. The derivation uses three semiclassical hypotheses, (H0), (H1) and (H2), which are stated and **not proved** here. The refutation is therefore conditional on them. It is not a theorem without hypotheses.
- Sections 3 to 5 evaluate the formula. The algebra is exact. The value for the Gaussian is a numerical quadrature, not an interval bound.
- Section 6 is an independent test that uses none of the hypotheses: orbital sums at the exact Gaussian density.

## Notation

One spin channel has density n = rho/2 and local wave number k = (6 pi^2 n)^(1/3) = (3 pi^2 rho)^(1/3). Put L = int |grad k|^2 dx and U = 1/(144 pi^3). With h = zeta^(-1/3) and X = x/h, the density rho_zeta is h^(-6) rho(X), and the exchange energy at order zeta is a number that depends only on rho. In the scaled variable the one-particle operator is H = -h^2 Lap/2 + V, and lengths are of order one.

**Gradient term in these units.** C_x rho^(4/3) = k^4/(4 pi^3) and s = 3|grad k|/(2 k^2), because rho = k^3/(3 pi^2). So (10 C_x/81) int rho^(4/3) s^2 = (10/81)(9/4) L/(4 pi^3) = 10 U L for two spins. The conjectured term is **-5 U L per spin**. The coefficient 7/81 is -7/2 per spin. A coefficient -c per spin means 2c/81.

## 1. Minimizers (Claim 1)

Let n >= 0 be integrable with integral N (an integer), bounded, with grad sqrt(n) in L^2. Every rho_zeta/2 in the class satisfies this, since rho is a Gaussian times a smooth factor that is constant for |x| > 2.

**Lemma 1.** The set of rank-N orthogonal projectors with density n and finite kinetic energy is not empty, and the kinetic energy attains its minimum on it.

*Proof.* Let g(x_1) = (1/N) int_{s<x_1} n(s,y,z) ds dy dz and phi_j = sqrt(n/N) exp(2 pi i j g(x_1)), j = 1,...,N. The substitution s = g(x_1) gives <phi_j,phi_l> = int_0^1 exp(2 pi i (l-j) s) ds = delta_{jl}. The sum of |phi_j|^2 is n. For the Gaussian-tail densities g' = (1/N) int n dy dz is bounded, so |grad phi_j|^2 <= 2|grad sqrt(n/N)|^2 + 2 (2 pi j g')^2 n/N is integrable. The set is not empty.
Take a minimizing sequence gamma_m = sum_j |phi_j^m><phi_j^m|. The orbitals are bounded in H^1. By Rellich and a diagonal argument a subsequence converges for every j, weakly in H^1 and strongly in L^2 on every ball. Since |phi_j^m|^2 <= n with n integrable, the mass outside a large ball is small uniformly in m, so the convergence is strong in L^2(R^3). Orthonormality passes to the limit, and sum_j |phi_j^m|^2 converges in L^1 to the density of the limit, which is therefore n. The kinetic energy is weakly lower semicontinuous. The limit is a minimizer. QED

**Lemma 2.** For a rank-N projector gamma of finite kinetic energy, 0 <= iint |gamma(x,y)|^2/|x-y| dx dy <= 2 N^(1/2) (Tr(-Lap gamma))^(1/2). So E_x^min is finite.

*Proof.* Cauchy-Schwarz bounds the integral by (iint |gamma|^2)^(1/2) (iint |gamma|^2/|x-y|^2)^(1/2). The first factor is N^(1/2) because gamma^2 = gamma. Hardy's inequality in y at fixed x gives int |gamma(x,y)|^2/|x-y|^2 dy <= 4 int |grad_y gamma(x,y)|^2 dy. Integration over x gives 4 Tr(-Lap gamma). All kinetic minimizers share the same kinetic energy, so the infimum over K is finite. QED

**Lemma 3.** Let V be real, bounded below and locally bounded, with int |V| n finite, let H = -Lap/2 + V (form sum), and suppose H has exactly N eigenvalues (with multiplicity) below a gap. If the projector P on these eigenfunctions has density n, then K = {P}.

*Proof.* Let gamma be a rank-N projector with density n and finite kinetic energy. Then Tr(-Lap gamma)/2 = Tr(H gamma) - int V n, and int V n does not depend on gamma. By the variational principle Tr(H gamma) >= Tr(H P). For the case of equality, let mu lie in the gap. Then Tr((H-mu)(gamma-P)) = Tr(|H-mu| (1-P) gamma (1-P)) + Tr(|H-mu| P(1-gamma)P). Both terms are nonnegative and |H-mu| is bounded below by a positive constant. Equality forces (1-P) gamma = 0 and P(1-gamma)P = 0, so gamma = P. QED

So for a gapped closed-shell potential, E_x^min is the exchange energy of one explicit projector. Section 6 uses this.

## 2. The corrected formula

### 2.1 Hypotheses

Let P = P_h be the minimizer for one spin along a sequence h -> 0. Split 1/r = w_K^s(r) + w_K^l(r), with w_K^s = exp(-K r)(1 + K r/2)/r and K fixed in scaled units. The Fourier transform of w_K^l is 4 pi K^4/(q^2 (q^2+K^2)^2). It is nonnegative and of order q^(-6) at large q.

- **(H0)** P is a spectral projector of -h^2 Lap/2 + V_h at level mu, with V_h - mu = -k^2/2 + O(h^2) in the sense needed to replace V_h by its limit in terms that already carry the relative factor h^2. The region where k is of order h contributes o(h^2) relative to the leading term.
- **(H1)** For the kernel w_K^s, the relative h^2 term of iint |P|^2 w is given by the second-order Wigner expansion of P, up to an error that vanishes when first h -> 0 and then K -> infinity.
- **(H2)** For each q the variance S_h(q) = -(1/2) Tr([P, e^{iqX}][P, e^{-iqX}]) satisfies h^2 S_h(q) -> S_cl(q), the classical expression (2) below, with a majorant that is integrable against the transform of w_K^l.

(H2) is the sharp form of a published conjecture. Deleporte and Lambert (arXiv:2109.02121, Conjecture 1 and the text before it) expect the variance of a smooth statistic to be of order h^(1-n) in dimension n >= 2 and to "depend strongly on properties of the Newtonian dynamics". They prove the upper bound of this order.

### 2.2 Long range part

Let E_m be the eigenvalues of H. For f = e^{iqX}, S_h = sum over E_m < mu < E_n of |f_mn|^2. The semiclassical matrix element sum rule replaces the sum of |f_mn|^2 at mean energy mu and frequency w by the Fourier transform of the correlation C(t) = int dx dp delta(H-mu) f(x) conj f(X(t)), divided by (2 pi h)^3. The number of admissible initial energies at frequency w is proportional to h w for w > 0. With int_0^infinity w C^(w) dw = (1/pi) int_0^infinity (C(0)-C(t)) t^(-2) dt and int dp delta(H-mu) = k dOmega this gives, after integration over q with the transform of w = w_K^l,

(1) iint |P|^2 w dx dy = w(0) N - S_h[w],

(2) S_h[w] = (1/(8 pi^4 h^2)) int d^3x k(x) int dOmega int_0^infinity (w(0) - w(|X(t)-x|)) t^(-2) dt + o(h^(-2)).

Here X(t) is the classical orbit with acceleration -grad V = grad(k^2)/2, start x and initial velocity k(x) times the direction. Near t = 0 the bracket is O(t^2), because w_K^l(r) = K/2 + O(K^3 r^2). So (2) converges. Check: for free motion, t = r/k gives |gamma|^2 = k^2/(8 pi^4 r^4), which is the average of the free value (k cos(kr)/(2 pi^2 r^2))^2.

### 2.3 Trajectory term

Define the finite part functional

(3) T[k] U = -(1/(16 pi^4)) int d^3x k(x) int dOmega fp int_0^infinity dt/(t^2 |X(t)-x|),

where fp means: start the integral at t = 1/k(x)^2 (h = 1 units), drop the pure power terms and keep the logarithm. Write p = k e, g = -grad V, A = p.g/k^2, B = (g^2/4 + p.j/3)/k^2 with j = (p.grad) g. Then

|X(t)-x| = k t (1 + A t + B t^2 + ...)^(1/2).

Angular averages: <A^2> = g^2/(3k^2) and <B> = g^2/(4k^2) - Lap V/9. The coefficient of dt/t in (3) is (3A^2/8 - B/2)/k. Its angular average is **Lap V/(18 k)**. So the logarithm multiplies int Lap V, which vanishes when there is no edge.

**The same integral with a short-range kernel w = w_K^s, K -> infinity.** Expand w(kt(1+eps)) with eps = At/2 + (B/2 - A^2/8)t^2. With s = kt and b = B/2 - A^2/8 the relative second-order part is (1/k) int ds [b s w' + (A^2/8) s^2 w'']. Integration by parts from s_0, where w = 1/s, gives

(1/k) [ -b + 3A^2/8 + (A^2/4 - b) int_{s_0} w ds ].

Here int_{s_0} w = -ln(s_0 K) + const and s_0 = k * k^(-2) = 1/k. The constants multiply <A^2/4 - b> = Lap V/18/k^2 (times k^2 in the integral), a total derivative. The average <-b + 3A^2/8> k^2 equals g^2/24 + Lap V/18 (in units k^2 = 1). Finally int Lap V ln k = int g^2/k^2 = L, since grad k = g/k. The result for (3) with w_K^s is

-(1/(16 pi^4)) * 4 pi * (1/24 + 1/18) L = -(3/2 + 2) U L = **-(7/2) U L**.

### 2.4 Short range part from quantum mechanics

Let gamma_w be the Wigner symbol of P. The identity Tr(P e^{iqX} P e^{-iqX}) = (2 pi)^(-3) int dx dp gamma_w(x,p) gamma_w(x,p-q) is exact. To second order

gamma_w = f(e) - (1/8) Lap V f''(e) - (1/24) [ |grad V|^2 + (p.grad)^2 V ] f'''(e), f(e) = theta(mu - e), e = p^2/2 + V.

So the relative h^2 term of -(1/2) iint |P|^2 w is - int dx (2 pi)^(-3) int dp G(p) gamma_2(p), where G is the potential of a filled Fermi ball of radius k. For w = exp(-K r)/r,

G(p) = (1/(2 pi p)) int_0^k q ln[((p+q)^2+K^2)/((p-q)^2+K^2)] dq,

which is elementary. With J_j(p) = p^(1+j) G(p)/(2 pi^2) and D = p^(-1) d/dp the term is int dx [ F_0(k) g^2 + F_1(k) Lap V ], F_0 = -(1/24) D^2 J_0, F_1 = (1/8) D J_0 - (1/72) D^2 J_2 at p = k. By parts, int F_1 Lap V = int g^2 F_1'(k)/k. For K/k -> 0 the two coefficients of g^2/k^2 are **9/2 and -5** in units of U (evaluated from the closed form with 40 digits, error proportional to K). The sum is **-(1/2) U L**. The extra piece K exp(-K r)/2 of w_K^s changes this only by a total derivative, by the computation in 2.3 with w bounded at 0.

Check. The same expansion gives the density n = k_V^3/(6 pi^2) - (1/(24 pi^2)) [Lap V/k + g^2/(2k^3)], where k_V^2 = 2(mu-V). Since the LDA potential is -k/pi per spin, replacing the density k_V^3/(6 pi^2) by the exact one changes the LDA energy by

(4) E_LDA[n] = E_LDA[k_V^3/(6 pi^2)] + (1/(48 pi^3)) L = E_LDA[k_V^3/(6 pi^2)] + 3 U L.

So a Yukawa interaction with K small gives -1/2 - 3 = -7/2 per spin beyond the LDA at the exact density. This is 7/81, Sham's coefficient.

### 2.5 Sum

The order-h^2 term at fixed V is [quantum short range] + [T minus classical short range] = -1/2 + T/L + 7/2 = T/L + 3 in units U L. Subtracting (4) removes the 3. With (H0), (H1), (H2) and for each spin,

**(5) E_x[P] = E_LDA[n] + T[k] U + o(zeta) (after scaling).**

The whole correction to the LDA is the trajectory integral (3), cut at t = 1/k^2. No local constant is left. For two equal spins

E_x^min[rho_zeta] = -C_x int rho_zeta^(4/3) - (zeta/(8 pi^4)) int d^3x k int dOmega fp int_0^infinity dt/(t^2|X(t)-x|) + o(zeta), k = (3 pi^2 rho)^(1/3).

The 10/81 expansion holds for a density exactly when T/L = -5.

## 3. Linear response gives 10/81 exactly (Claim 3)

Take k^2 = 1 + 2 eps cos z, so V = -eps cos z + const, and let c be the z component of the initial direction. All averages are over the starting point. Per unit volume L = eps^2/2. The orbit is X - x = e t + eps d1 + eps^2 d2 with

d1 = cos(z_0) e t - Z int_0^t (t-s) sin(z_0+cs) ds, d2 = -(1/2) cos^2(z_0) e t - Z int_0^t (t-s) cos(z_0+cs) d1_z(s) ds,

where Z is the unit vector along z. The second-order part of <k/|X-x|> is

<k_2> f + <k_1 grad f . d1> + grad f . <d2> + (1/2) <d1 d1> : grad grad f, with f = 1/r at r = e t, k_1 = cos z_0, k_2 = -(1/2) cos^2 z_0.

Put theta = c t. The averages are elementary and the sum is (1/t)[alpha(theta) + beta(theta)/c^2] with

alpha = -(1/2) cos(theta) - 1/4 + (3/2)(1 - cos(theta))/theta^2,

beta = (1/2) cos(theta) + 3/4 - sin(theta)/theta - (1 - cos(theta))/(2 theta^2).

At small theta alpha = (3/16) theta^2 + O(theta^4) and beta = -(1/16) theta^2 + O(theta^4). Hence int dt t^(-3)(alpha + beta/c^2) = c^2 int alpha theta^(-3) d theta + int beta theta^(-3) d theta. Let A_1 and B_1 be the finite parts (cut at theta_0, logarithm dropped). By the Mellin transforms of sine and cosine,

A_1 = 47/192 - (3/16) gamma_E, B_1 = -5/192 + gamma_E/16.

The cut in theta is c t_0, which adds -(3/16) c^2 ln c + (1/16) ln c. Integration over c in (-1,1) and the azimuth gives 4 pi M with M = A_1/3 + (3/16)/9 + B_1 - 1/16 = **1/72**. The logarithms ln t_0 cancel, since (3/16)/3 - 1/16 = 0. The dependence t_0 = 1/k^2 adds (2 pi/9) <Lap V ln k^2> = (4 pi/9) L. In units of U (factor -9/pi) and per L:

T/L = -(9/pi)(4 pi/72)/(1/2) - (9/pi)(4 pi/9) = -1 - 4 = **-5**.

So (5) reproduces 10/81 for a weak sinusoidal modulation of an infinite uniform gas. The difference between 7/81 and 10/81 is the part of the trajectory integral at distances of the order of the wavelength.

## 4. Exact data for the trap and the Bohr atom (Claim 4)

These systems have a sharp edge or a nucleus. They are outside the class and serve as tests of (3), (4) and (5). Only the leading logarithm is compared. This section is heuristic matching in the crossover regions.

**Linear edge.** For V linear and g/k = 1 the angular average of k/|X-x| is (1/t)[(1+t/2) - |1-t/2|]/t, that is 1/t for t < 2 and 2/t^2 for t > 2. So fp int = -1/8 + 1/12 = -1/24 and T density = **+3/2** times g^2/k^2.

**Coulomb core.** For V = -Z/r at the escape energy the problem is scale invariant and Lap V = 0 for r > 0. In Levi-Civita variables the orbits are straight lines, and (3) is a two-dimensional integral. Quadrature gives -10.4999 with refinement towards **-21/2** times g^2/k^2. The rational value is an identification from the quadrature, not a proof.

**Refocusing.** If all orbits at the Fermi level have period P, then |X(t)-x| ~ k|t-nP| near t = nP, and each return contributes (2/k) (nP)^(-2) ln(k^2 P). Since sum n^(-2) = pi^2/6, (3) gets -(pi^2/3) (4 pi/(16 pi^4)) Vol/P^2 ln(k^2 P) = -(1/(12 pi)) (Vol/P^2) ln(k^2 P).

**Isotropic trap** V = r^2/2, mu = M + O(1). P = 2 pi, ln k^2 ~ ln M, edge at R = sqrt(2M), L ~ (3/2) Vol ln(R/delta) with delta ~ R^(-1/3), so L ~ Vol ln M. In units U L:
- refocusing: -144 pi^3/(12 pi * 4 pi^2) = -3
- the Lap V = 3 logarithm: -(1/(16 pi^4)) * (4 pi/18) * 3 * 144 pi^3 = -6
- edge: +3/2, and the +3 from 2.5 at fixed V.

The total is **-9/2**. Eq. (28) of arXiv:2311.09013 has the exchange logarithm (1/2)(2/pi^2) 5 ln(6N) N^(1/2)/(30 sqrt 3) with N ~ M^3/6. This equals L/(32 pi^3), which is 9/2 in units U L. They agree.

**Bohr atom** (V = -Z/r, n closed shells, N ~ n^3/3 per spin). With Z = 1, R = 2a, a = n^2, P = 2 pi a^(3/2), the pieces of L are 4 pi ln n (core) and (4 pi/3) ln n (edge). Vol/P^2 = 8/(3 pi), so refocusing gives -(2/(9 pi^2)) ln n = -32 pi U ln n. There is no Lap V logarithm for r > 0. Beyond the LDA at the exact density: -(21/2)(4 pi) + (3/2)(4 pi/3) - 32 pi = -72 pi. By (4) the LDA itself carries 3(4 pi + 4 pi/3) = 16 pi. With two spins and ln N = 3 ln n (Z = N):

| quantity | from (3), (4), (5) | arXiv:2204.01030 |
|---|---|---|
| coefficient of -N ln N in E_x - E_LDA | 1/(3 pi^2) | 1/(3 pi^2), Eq. (12) |
| the same in E_LDA | -2/(27 pi^2) | -2/(27 pi^2) to about 0.1 percent |
| the same in E_x | 7/(27 pi^2) | 7/(27 pi^2) to 5 digits |

The 10/81 term alone gives 10/(81 pi^2). The ratio is exactly 27/10. That paper found the factor 2.7 by a fit and had no derivation.

## 5. The Gaussian density (Claim 5)

For u = 0, k^2 is proportional to exp(-2r^2/3). T/L does not depend on the prefactor, because a constant factor rescales time and int Lap V = 0. At the Fermi level the orbits with nonzero angular momentum are bounded rosettes, since r k(r) has one maximum and tends to 0. The integral (3) was computed with a fourth-order integrator with adaptive time step, Gauss-Legendre nodes in r and in the direction, and a mean-value tail. Runs with 48x64 to 110x160 nodes, two step sizes and end times gave values between -8.21 and -8.19:

**T/L = -8.20 +- 0.03** (the error is an estimate from refinement, not a rigorous bound).

L = (6 pi^2)^(2/3) pi^(1/2) (3/2)^(7/2) (4/9) = 49.4... in scaled units. So, under (H0), (H1), (H2),

E_x^min[rho_zeta] + C_x int rho_zeta^(4/3) = -(0.182 +- 0.001) zeta + o(zeta), while the 10/81 term is -0.1108 zeta.

The extra contribution is about -0.071 zeta. In the form of the problem the coefficient is 16.4/81 for this density, not 10/81. The expansion fails for u = 0, a member of the class. No other universal coefficient works either: T/L is -5 in linear response, -8.20 for the Gaussian and -10.5 for the Coulomb core.

## 6. Test at the exact density (Claim 6)

This part does not use (H0), (H1), (H2). For closed-shell occupations, a radial potential was found by Newton iteration such that the N lowest orbitals of one spin have density N exp(-r^2)/pi^(3/2). The integrated density error is below 1e-9 N. Only cases where the filled orbitals are the N lowest with a positive gap were kept. By Lemma 3 the projector is then the unique kinetic minimizer for its density, so its exchange energy is E_x^min per spin, up to the density residual and floating-point error. Exchange is computed by exact angular reduction and a radial double sum with the kink correction and an h^4 extrapolation. The code reproduces the closed formula for the trap to 4e-6 relative.

Coefficient (E_x - E_LDA)/(U L), where 10/81 means -5:

| N per spin | 95 | 292 | 481 | 1086 | 1289 | 2050 | 3461 | 6882 | 8648 |
|---|---|---|---|---|---|---|---|---|---|
| coefficient | -6.544 | -7.393 | -7.417 | -7.592 | -7.644 | -7.681 | -7.707 | -7.648 | -7.713 |

All kept cases from N = 13 to 8648 lie between -7.72 and -6.06. Shell oscillations have size 0.1 to 0.3. To average them, the well V = -c^2 exp(-2r^2/3)/2 with all negative levels filled was used, which has the same limit density. Window means are -7.234 (c = 12), -7.639 (22), -7.840 (33), -7.818 (35), -7.908 (47) and -7.915 (49). Fits C + b/c, C + b/c + d/c^2 and C + b/c + d ln(c)/c give C = -8.14, -8.18 and -8.21, with statistical errors 0.04, 0.10 and 0.17. This agrees with T/L = -8.20 and excludes -5 as a plausible limit. Finite N cannot prove a limit.

## 7. What stays open

- A proof of (H0), (H1), (H2). The hardest points are (H0) in the Gaussian tail and (H2), which is an open conjecture in its general form.
- An interval bound for T/L of the Gaussian, and a closed form if there is one.
- Members with u not 0. By continuity one expects values near -8.2, but no other member was computed.
- Neutral atoms. The core value -21/2 suggests a factor 21/10 over the gradient expansion for Z ln Z, since a neutral Thomas-Fermi atom has no sharp edge and no common period. The fit in arXiv:2204.01030 for Z <= 120 supports 27/10. This disagreement is not resolved here.
E
python3 -c "
import math;A=(6*math.pi**2)**(2/3)/math.pi*math.pi**1.5*1.5**3.5*4/9;U=1/(144*math.pi**3);print(A,2*8.2*U*A,2*8.17*U*A,2*8.23*U*A,10*U*A, 6.4*U*A)"
grep -h coef runs/scan_?.log | sed 's/.*A 0.0000//' | awk '{print $18}' | sort -n | sed -n '1p;$p'; grep -h coef runs/scan_?.log | sed 's/.*A 0.0000//' |awk '{print $2}'|sort -nu|wc -l; grep -c ';' proof.md; date -u
````

### TOOL RESULT  2026-12-23T08:28:22

````
Wed Dec 23 08:28:22 UTC 2026
49.47044558482178 0.18170946929830184 0.1810446785569666 0.1823742600396371 0.11079845688920845 0.07091101240909341
-7.7129
-6.0610
34
0
Wed Dec 23 08:28:22 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:29:05

````
command:
cd /WORK/out
sed -i 's/= 49.4\.\.\. in scaled/= 49.47... in scaled/; s/gave values between -8.21 and -8.19:/gave values between -8.22 and -8.19:/; s/^This part does not use (H0), (H1), (H2)\. /This part does not use (H0), (H1), (H2). The radial problem is solved in a ball of radius 6.8 with a Dirichlet condition (the density there is below 1e-19 N). /' proof.md
cat > README.md <<'E'
# Exchange beyond the LDA at order zeta is a trajectory integral, and 10/81 fails for the Gaussian density

**Result.** For the class of the problem the order-zeta correction to the LDA exchange is derived in the form

E_x - E_LDA = -(zeta/(8 pi^4)) int d^3x k int dOmega fp int_0^inf dt/(t^2 |X(t)-x|) + o(zeta), k = (3 pi^2 rho)^(1/3),

where X(t) is the classical orbit at the Fermi level in the potential -k^2/2 and the time integral is cut at t = 1/k^2. This is not a multiple of the gradient integral. For u = 0 it equals the gradient term with coefficient 16.4/81 (error 0.06/81, estimated), not 10/81. The extra contribution is about -0.071 zeta.

**Status.** The derivation uses three semiclassical hypotheses, (H0), (H1), (H2) in `proof.md`. They are stated and not proved. So this is a refutation at the level of a derivation, supported by exact checks and by direct orbital sums at the exact Gaussian density. It is not an unconditional theorem.

## Claims

1. Kinetic minimizers exist for every member, the selected exchange energy is finite, and a gapped closed-shell projector is the unique minimizer (full proof).
2. The local constant is fixed from the Wigner expansion. With a Yukawa interaction the formula gives 7/81.
3. In linear response the trajectory integral gives exactly 10/81.
4. The formula reproduces the known logarithmic terms of the harmonic trap and of the Bohr atom: 7/(27 pi^2), -2/(27 pi^2) and 1/(3 pi^2). The factor 2.7 of arXiv:2204.01030 comes out as 27/10.
5. For u = 0 the coefficient is T/L = -8.20 +- 0.03, where 10/81 would be -5.
6. Orbital sums at the exact Gaussian density, for gapped ground states with N = 13 to 8648 per spin, give coefficients between -7.72 and -6.06. Window averages of the matching well move from -7.23 to -7.92 and extrapolate to about -8.2.

## Reproduce

`python3 -I verify.py` from this folder (numpy, scipy, sympy, mpmath, about half a minute on one core). It recomputes claims 2 to 6, with claim 6 up to N = 2050, and rejects four wrong inputs. Output: `check_output.txt`. Larger runs are in `runs/`, made by `src/invert.py` (exact density), `src/window.py` (well) and `src/gauss_traj.py` (trajectory integral).

## What stays open

A proof of the three hypotheses, an interval bound for T/L, other members of the class, and the neutral-atom coefficient (the core value suggests 21/10, the published fit supports 27/10).
E
cat >> sources.md <<'E'

Used in this result:
- arXiv:2204.01030, Eqs. (3), (10) to (12) and the closing paragraph: Bohr-atom log coefficients, the factor 2.7, the statement that a semiclassical derivation is missing.
- arXiv:2311.09013, Eq. (28): exact trap exchange, used as a test of the code and of the log term.
- arXiv:2109.02121, Conjecture 1 and nearby text: variance order, the basis of hypothesis (H2).
- arXiv:0708.3934, Theorem 2.19: remainder stops one power of h before the gradient order.
- arXiv:2610.07201, abstract: coefficient 10/7 of Sham's value.
- Search results only, not opened: Gross and Dreizler, "Gradient expansion of the Coulomb exchange energy". Shegelski, Geldart, Glasser, "Nonlocal exchange contribution to the free energy of inhomogeneous many-fermion systems".
E
cat >> log.md <<E
- 2026-12-23T08:10Z to 08:15Z. Fixed the local constant (a = 3). The earlier conflict came from a missed logarithm of int Lap V in the trap. First inversions of the exact Gaussian density.
- 2026-12-23T08:15Z. Dead end: a first scan drifted past -9. The cause was grid error of the exchange sum. Fixed by finer grids and h^4 extrapolation.
- 2026-12-23T08:19Z to 08:25Z. Trajectory integral for the Gaussian. Early values (-8.02, -8.07, -8.25) had time-step and tail errors. Final -8.20 +- 0.03. Window averages up to c = 50.
- 2026-12-23T08:24Z. Exact linear response, T/L = -5. Public issue search: 0 issues, no new comment on the proposal. Two fresh web searches found no trajectory formula.
- 2026-12-23T08:26Z. Verifier passes all claims and rejects the four wrong inputs.
- $(date -u +%FT%H:%MZ). Wrote the proof file, the summary and the result file.
E
python3 - <<'E'
import json
r=dict([setup field],claim="negative result",
title="10/81 fails for the Gaussian: order-zeta exchange is an orbit integral, about 16.4/81 (semiclassical)",
open_part="The question whether the 10/81 expansion holds for every member of the class. The answer given is no, for u = 0, by a semiclassical derivation with stated hypotheses, together with a corrected formula.",
builds_on="None",
result="The order-zeta correction to LDA exchange is derived as an integral over classical orbits at the Fermi level, $-(1/8\\pi^4)\\int d^3x\\, k\\int d\\Omega\\int dt/(t^2|X(t)-x|)$ (finite part, cut at $t=1/k^2$, with $k=(3\\pi^2\\rho)^{1/3}$). It is not a multiple of the gradient integral. In linear response it gives exactly 10/81, and with a Yukawa interaction 7/81. For the Gaussian density (u = 0) it equals the gradient term with coefficient 16.4/81 (estimated error 0.06/81), an extra contribution of about -0.071 zeta, so the displayed expansion fails. The same formula reproduces the known logarithmic exchange terms of the harmonic trap and the Bohr atom, including the fitted factor 2.7 as 27/10. Orbital sums at the exact Gaussian density, for gapped ground states with 13 to 8648 particles per spin, give 12.1/81 to 15.5/81, and averages for the matching well extrapolate to about 16.4/81. The derivation rests on three semiclassical hypotheses that are stated and not proved, so the refutation is conditional on them. Existence of kinetic minimizers, finiteness, and uniqueness for gapped projectors are proved in full.".replace("\\,",""),
checker_note="verify.py recomputes the constants (exact or high-precision), the orbit integral at two resolutions and the orbital sums up to N = 2050 per spin in about half a minute, and rejects four wrong inputs. The hypotheses (H0) to (H2) are not checked by a program.",
sources=["Argaman, Redd, Cancio, Burke, arXiv:2204.01030, https://arxiv.org/abs/2204.01030, Bohr-atom log coefficients, factor 2.7, open statement on a semiclassical derivation",
"Le Doussal, Smith, Argaman, arXiv:2311.09013, https://arxiv.org/abs/2311.09013, Eq. (28), exact trap exchange",
"Deleporte, Lambert, arXiv:2109.02121, https://arxiv.org/abs/2109.02121, Conjecture 1 on the variance of smooth statistics",
"Ivrii, arXiv:0708.3934, https://arxiv.org/abs/0708.3934, Theorem 2.19, Weyl term of the exchange integral with remainder",
"Perdew et al., arXiv:2610.07201, https://arxiv.org/abs/2610.07201, abstract and selected passages, argument for 10/81",
"Lewin, Lieb, Seiringer, arXiv:1903.04046, https://arxiv.org/abs/1903.04046, abstract and passage on the gradient order",
"Perdew, Constantin, Sagvolden, Burke, arXiv:quant-ph/0605062, https://arxiv.org/abs/quant-ph/0605062, Eq. (4), claim under the same scaling",
"Corso, Friesecke, arXiv:2303.11370, https://arxiv.org/abs/2303.11370, Theorem 1.1, surface-order exchange correction in a box"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
notes=["Method: split of the Coulomb kernel, Wigner expansion at short range, number variance and classical orbits at long range, tests by Kohn-Sham inversion.",
"Hypotheses: (H0) the potential is close to the Thomas-Fermi one and the tail is negligible, (H1) second-order Wigner expansion at short range, (H2) classical variance asymptotics. None is proved here.",
"The Gaussian value -8.20 +- 0.03 is a quadrature with an error estimate, not an interval bound. The value -21/2 for the Coulomb core is identified from a quadrature.",
"Closest earlier result: arXiv:2204.01030 (fitted Z ln Z coefficients and factor 2.7 for atoms, no derivation) and arXiv:2311.09013 (exact trap). New: the orbit formula with its constant, the derivation of those logs, and the failure of 10/81 inside a smooth class without nucleus or edge.",
"Open: proof of the hypotheses, other members of the class, and neutral atoms, where the core value suggests a factor 21/10 while the published fit supports 27/10."],
[setup field])
assert len(r['title'])<=110, len(r['title'])
json.dump(r,open('summary.json','w'),indent=1)
import re;t=json.dumps(r);print(len(r['title']),';' in t,'\\\\,' in t, r['result'].count('. ')+1)
E
grep -n ';' README.md proof.md log.md sources.md | head; grep -n -i "notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]" -r . | head; rm -rf src/__pycache__
sed -i 's/ Wrote the plan\. Decision: attempt\./ Decision: attempt./' log.md
python3 -I /TOOLS/list_issues.py PC-90653 | tail -1; python3 -I /TOOLS/list_issues.py --comments 5020 | tail -1
python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c PASS check_output.txt; sed -i '/skipped, occ/d' /dev/null; du -sh .; ls -R | head -40
````

### TOOL RESULT  2026-12-23T08:29:30

````
101 False False 8
0 issue(s) name PC-90653
7 comment(s) on #5020
exit 0
7
sed: couldn't edit /dev/null: not a regular file
168K	.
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

./runs:
big0.log
g5.log
g6.log
g7.log
g8.log
g9.log
scan_0.log
scan_1.log
scan_2.log
w1.log
w2.log
w3a.log
w3b.log
w4a.log
w4b.log

./src:
coul.py
exx.py
gauss_traj.py
invert.py
linresp.py
local.py
window.py
````

## ASSISTANT  2026-12-23T08:29:34

Done.

## USER  2026-12-23T08:35:11

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T08:35:14

````
command:
cd /WORK; date -u; wc notes_review.md; head -c 16000 notes_review.md
````

### TOOL RESULT  2026-12-23T08:35:14

````
Wed Dec 23 08:35:14 UTC 2026
  49 1206 7307 notes_review.md
[setup line removed]
Closest earlier result: Argaman, Redd, Cancio, Burke, arXiv:2204.01030 (Bohr-atom exchange log coefficient is exactly 27/10 of the gradient-expansion value, conjectured for atoms, and a semiclassical derivation is called missing). No public result on the Gaussian-tail class was found.
[setup line removed]

## Summary

The problem asks to prove or refute the 10/81 expansion for every member of a fixed class. The submission claims a refutation for u = 0. The refutation is not proved. It rests on three semiclassical hypotheses (H0), (H1), (H2) that the proof file itself marks as "not proved", and (H2) is the sharp form of an open conjecture (Deleporte and Lambert, arXiv:2109.02121, Conjecture 1). The supporting orbital sums are finite-N numerics. The README and the proof are honest about this. The result file is not: it says "[setup value]", claim "negative result", title "10/81 fails for the Gaussian". That is the fatal problem. Everything I could recompute came out as stated.

## What I checked and how

1. Statement. Same model, same scaling, same convention (pure projectors, bare Coulomb, minimum-exchange selection). The quantity compared is the right one. The conversion "10/81 means -5 per spin in units U L" is correct. My own quadrature for u = 0 gives the 10/81 term as 0.11080 zeta and L = 49.4704, both as stated.
2. Proof, Section 1. Lemma 1 (Harriman-type orbitals plus a compactness argument), Lemma 2 (Cauchy-Schwarz and Hardy) and Lemma 3 (gap argument) are correct as far as I can see. They are standard and should carry citations (Harriman 1981, Lieb 1983). They answer the "existence and finiteness" requirement of the problem for every member.
3. Proof, Sections 2 to 5. This is a derivation, not a proof. I tested pieces with my own code (`ref/mycheck.py`).
   - Linear edge: my quadrature of the angular average gives the finite part -0.041667, that is -1/24, as stated.
   - Gaussian, the key number: I wrote my own orbit integrator (DOP853, series subtraction at short times, mean-value tail, Gauss-Legendre nodes in radius and direction). I get T/L = -8.29 with 14 x 16 nodes and -8.22 with 26 x 32 nodes. The submission states -8.20 +- 0.03. These agree within my accuracy (about 1 percent). So the formula, if true, does give about 16.4/81 for u = 0.
   - I checked by hand the angular average of B against the stated formula for the Gaussian potential. It agrees.
   - I did not recheck the Wigner constants 9/2 and -5, the linear-response value -5, or the Coulomb core value -10.4999 beyond running the submitted checker.
4. Checker. `python3 -I verify.py` in a copy ran in 24 s and printed ALL PASS. The output is identical to `check_output.txt` (first 300 characters of every line compared). Remarks:
   - CLAIM 1 is a printed statement about a proof plus one numerical example. It tests nothing.
   - CLAIM 5 tests the value of the formula, not the truth of the formula.
   - CLAIM 6 is the only part free of the hypotheses. It is a numerical computation with a density residual near 1e-10 in a Dirichlet ball. It is evidence, not a certificate.
   - From the logged energies for N = 8648 (E_x = -60565.389171, LDA = -60529.384248) I recomputed the coefficient: -36.0049/(0.011080 x 8648^(2/3)) = -7.713, as stated. My closed-form LDA value agrees with the logged one to 4 digits. I did not recompute the orbital sums themselves.
5. Novelty. Three web searches (exchange gradient expansion with classical trajectories, variance of smooth statistics of free fermions in dimension 2 or more, semiclassical derivation of the Bohr-atom coefficient). I found no public trajectory formula for exchange beyond the LDA, no derivation of the 27/10 factor, and no treatment of this density class. No earlier issue and no accepted result exist on this problem. The reviewer comments on th
[... 3359 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:35:46

````
command:
cd /WORK; export OMP_NUM_THREADS=1; mkdir -p out/cert; ls ref 2>/dev/null
python3 - <<'E'
p='out/src/invert.py'; s=open(p).read()
s=s.replace("    Es=[]\n","    if 'SAVE' in __import__('os').environ:   # potential on the grid r_i=i R/n, checked without the Newton search\n        import json; json.dump(dict(N=N,R=R,n=n,occupation=nl,v=[float('%.15g'%q) for q in v]),open(__import__('os').environ['SAVE']+'/N%d.json'%N,'w'))\n    Es=[]\n",1)
open(p,'w').write(s)
# generalised orbit integral with a radial u
s=open('out/src/gauss_traj.py').read()
s=s.replace("# trajectory integral T/L for k^2=exp(-2r^2/3)","# trajectory integral T/L for k^2=exp(-2(r^2+d*b(r))/3), b a normalised bump on 1/2<r<2, d=0 is the Gaussian")
s=s.replace("def run(nr,nc,ns,eta=.06,R=6.,x0=.02):","""def bmp(r):   # b and its first two r-derivatives, max b = 1
    y=(r-1.25)/.75; m=abs(y)<.999; q=np.where(m,1-y*y,1.); b=np.where(m,np.exp(1-1/q),0.)
    f1=-2*y/q**2; f2=-2/q**2-8*y*y/q**3
    return b,b*f1/.75,b*(f1*f1+f2)/.75**2
def run(nr,nc,ns,eta=.06,R=6.,x0=.02,d=0.):""")
s=s.replace("x,w=leggauss(nr); r=R*(x+1)/2; w=w*R/2; c,wc=leggauss(nc)","""if d==0: x,w=leggauss(nr); r=R*(x+1)/2; w=w*R/2
    else:
        x,w=leggauss(nr//3); E=(0,.5,2,R); r=np.concatenate([(p+q+(q-p)*x)/2 for p,q in zip(E,E[1:])]); w=np.concatenate([(q-p)/2*w for p,q in zip(E,E[1:])])
    c,wc=leggauss(nc)""")
s=s.replace("k=np.exp(-r*r/3); g=-2/3*k*k\n","b,b1,b2=bmp(r) if d else (0*r,0*r,0*r); k=np.exp(-(r*r+d*b)/3)\n    P=2*r+d*b1; g=-P/3*k*k/r; gr=k*k*(P*P/9-(2+d*b2)/6*2)   # accel = g*x, gr = d(accel)/dr\n")
open('/tmp/gt_new.py','w').write(s)
E
sed -n 14,32p /tmp/gt_new.py
i(){ for c in "${@:2}"; do SAVE=$1 timeout 100 python3 -I out/src/invert.py out/src 0 6.8 3 $c; done; }
i out/cert 45.2 > out/runs/c1.log 2>&1 &
i out/cert 41.9 41.6 > out/runs/c2.log 2>&1 &
i out/cert 33.2 33.5 26.6 > out/runs/c3.log 2>&1 &
i out/cert 32 32.3 30.5 30.8 > out/runs/c4.log 2>&1 &
i out/cert 22.7 28.1 27.8 27.5 25.1 > out/runs/c5.log 2>&1 &
wait; grep -h "^A\|coef" out/runs/c?.log | cut -c1-230; ls -la out/cert
````

### TOOL CALL WebFetch  2026-12-23T08:35:46

````
url:
https://journals.aps.org/pra/abstract/10.1103/PhysRevA.24.680

prompt:
Give title, authors, journal and the full abstract verbatim.
````

### TOOL CALL WebSearch  2026-12-23T08:35:46

````
query:
Lieb 1983 "Density functionals for Coulomb systems" existence of minimizing determinant given density finite kinetic energy theorem; Harriman 1981 "Orthonormal orbitals for the representation of an arbitrary density"

mode:
standard
````

### TOOL RESULT  2026-12-23T08:35:57

````
b,b1,b2=bmp(r) if d else (0*r,0*r,0*r); k=np.exp(-(r*r+d*b)/3)
    P=2*r+d*b1; g=-P/3*k*k/r; gr=k*k*(P*P/9-(2+d*b2)/6*2)   # accel = g*x, gr = d(accel)/dr
    pa=k*c*g*r; a2=(g*r)**2; paa=k*k*(g+2*(4/9*k*k)*r*r*c*c)
    A=pa/k**2; B=(a2/4+paa/3)/k**2; c2=(3*A*A/8-B/2)/k
    t0=x0/(k*(1+r)); px,py=k*c,k*s; ax=g*r; jx=g*px+2*(4/9*k*k)*(r*px)*r; jy=g*py
    Y=np.array([px*t0+ax*t0**2/2+jx*t0**3/6,py*t0+jy*t0**3/6,px+ax*t0+jx*t0**2/2,py+jy*t0**2/2,0*r,0*r,t0])
    def f(Y):
        X=r+Y[0]; q=X*X+Y[1]**2; kk=np.exp(-q/3); D=np.sqrt(Y[0]**2+Y[1]**2); t=Y[6]
        T=(t<1e5)/(1/t+kk*(1+np.sqrt(q))+kk/D); G=-2/3*kk*kk*T
        return np.array([T*Y[2],T*Y[3],G*X,G*Y[1],T*(1/(t*t*D)-1/(k*t**3)),T/D,T])
    for i in range(ns):
        k1=f(Y);k2=f(Y+eta/2*k1);k3=f(Y+eta/2*k2);k4=f(Y+eta*k3);Y=Y+eta/6*(k1+2*k2+2*k3+k4)
    I=Y[4]+Y[5]/Y[6]**2-1/(2*k*Y[6]**2)+A/(2*k*t0)+c2*np.log(t0*k*k)   # tail: mean of 1/D times 1/t_end
    en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*((r+Y[0])**2+Y[1]**2)/3)-1)
    Q=(ww*4*np.pi*r*r*k*2*np.pi*I).sum(); L=(ww/2*4*np.pi*r**4*4/9*k*k).sum()
    return -9/np.pi*Q/L, np.median(en), -9/np.pi*(ww*4*np.pi*r*r*k*2*np.pi*Y[5]/Y[6]**2).sum()/L
if __name__=="__main__":
    a=[int(q) for q in sys.argv[1:4]]; print(a,sys.argv[4:],run(*a,*[float(q) for q in sys.argv[4:]]),flush=True)
[1]   Done                    i out/cert 45.2 > out/runs/c1.log 2>&1
[3]   Done                    i out/cert 33.2 33.5 26.6 > out/runs/c3.log 2>&1
[5]+  Done                    i out/cert 22.7 28.1 27.8 27.5 25.1 > out/runs/c5.log 2>&1
[2]-  Done                    i out/cert 41.9 41.6 > out/runs/c2.log 2>&1
[4]+  Done                    i out/cert 32 32.3 30.5 30.8 > out/runs/c4.log 2>&1
2:-60565.79324 3:-60565.46899 A 0.0000 N 8648 lmax 32 n 293 it 7 resid/N 9.9e-11 gap 0.7727 Ex -60565.389171 LDA -60529.384248 coef -7.7129  dE/N -0.004163
2:-44668.28861 3:-44668.05012 A 0.0000 N 6882 lmax 29 n 272 it 7 resid/N 2.9e-10 gap 0.0764 Ex -44667.991411 LDA -44637.333070 coef -7.6478  dE/N -0.004455
A 0.0000 N 6765 gap -3.5877 skipped, occupation is not the ground state
2:-17871.41089 3:-17871.31380 A 0.0000 N 3461 lmax 23 n 215 it 7 resid/N 5.1e-11 gap 0.3187 Ex -17871.289900 LDA -17851.750719 coef -7.7073  dE/N -0.005646
A 0.0000 N 3539 gap -2.3389 skipped, occupation is not the ground state
A 0.0000 N 1771 gap -0.0266 skipped, occupation is not the ground state
2:-15186.53698 3:-15186.45489 A 0.0000 N 3063 lmax 22 n 207 it 7 resid/N 3.6e-10 gap 0.0575 Ex -15186.434684 LDA -15168.454870 coef -7.6940  dE/N -0.005870
A 0.0000 N 3179 gap -4.2746 skipped, occupation is not the ground state
2:-12779.81543 3:-12779.74638 A 0.0000 N 2691 lmax 21 n 198 it 6 resid/N 6.3e-10 gap 0.2523 Ex -12779.729383 LDA -12763.318642 coef -7.6557  dE/N -0.006098
A 0.0000 N 2744 gap -0.5283 skipped, occupation is not the ground state
2:-3815.34894 3:-3815.32776 A 0.0000 N 1086 lmax 15 n 147 it 7 resid/N 1.6e-10 gap 0.3969 Ex -3815.322543 LDA -3806.435266 coef -7.5919  dE/N -0.008183
2:-8893.87936 3:-8893.83175 A 0.0000 N 2050 lmax 19 n 182 it 7 resid/N 1.4e-10 gap 0.6396 Ex -8893.820024 LDA -8880.085816 coef -7.6813  dE/N -0.006700
2:-8893.88213 3:-8893.83236 A 0.0000 N 2050 lmax 19 n 180 it 7 resid/N 1.8e-10 gap 0.6397 Ex -8893.820102 LDA -8880.085816 coef -7.6813  dE/N -0.006700
A 0.0000 N 1962 gap -0.7058 skipped, occupation is not the ground state
2:-5944.50529 3:-5944.47130 A 0.0000 N 1515 lmax 17 n 162 it 6 resid/N 3.0e-10 gap 1.4306 Ex -5944.462935 LDA -5933.289308 coef -7.6451  dE/N -0.007375
total 48
drwxrwxr-x 2 user user 4096 Dec 23 08:35 .
drwxrwxr-x 5 user user 4096 Dec 23 08:35 ..
-rw-rw-r-- 1 user user 2788 Dec 23 08:35 N1086.json
-rw-rw-r-- 1 user user 3072 Dec 23 08:35 N1515.json
-rw-rw-r-- 1 user user 3410 Dec 23 08:35 N2050.json
-rw-rw-r-- 1 user user 3760 Dec 23 08:35 N2691.json
-rw-rw-r-- 1 user user 3918 Dec 23 08:35 N3063.json
-rw-rw-r-- 1 user user 4074 Dec 23 08:35 N3461.json
-rw-rw-r-- 1 user user 5137 Dec 23
[... 73 more characters cut ...]
````

### TOOL RESULT  2026-12-23T08:36:05

````
Web search results for query: "Lieb 1983 "Density functionals for Coulomb systems" existence of minimizing determinant given density finite kinetic energy theorem; Harriman 1981 "Orthonormal orbitals for the representation of an arbitrary density""

Links: [{"title":"Density functionals for coulomb systems","url":"https://collaborate.princeton.edu/en/publications/density-functionals-for-coulomb-systems/"},{"title":"Smoothing of transport plans with fixed marginals and rigorous semiclassical limit of the Hohenberg-Kohn functional","url":"https://arxiv.org/pdf/1706.05676"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1912.10424v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1912.10424v3"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1402.1381"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/978-1-4757-0818-9_2"},{"title":"Density-determined orthonormal orbital approach to atomic energy functionalsa)","url":"https://scilit.net/publications/d25d5edd6dd13f19d821278aac8c8c10"},{"title":"link.aps.org","url":"https://link.aps.org/doi/10.1103/PhysRevA.26.1845"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2510.12242"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1402.1381v1"}]

I ran one search. It confirms the two papers and their general relevance, but it did not return the text of either paper, so the specific theorem statements are unverified.

- **Lieb 1983:** The paper is "Density functionals for Coulomb systems," *International Journal of Quantum Chemistry* 24 (1983), pp. 243–277, with a review of explicit functionals that yield rigorous energy bounds. A 2019 review by Lewin, Lieb, and Seiringer cites a representability theorem for densities with √ρ in H¹ and total integral N, which is the setting you asked about. A 2023 arXiv paper describes Lieb's regularity result: when √ρ is in H¹, the representing Slater determinant lies in the natural energy domain (arXiv 2, span 2-2).
- **Harriman 1981:** The paper is "Orthonormal orbitals for the representation of an arbitrary density," *Phys. Rev. A* 24, 680 (1981). An arXiv appendix notes that Harriman published several representations of a given density by orthonormal orbitals. A separate *Phys. Rev. A* 26, 1845 paper builds on Harriman's orbitals for noninteracting fermions (span 8-1).

I did not find a source that states the "existence of a minimizing determinant" theorem in Lieb's paper in those words. Check the original 1983 paper or the Lewin–Lieb–Seiringer review before relying on the exact statement.


````

### TOOL RESULT  2026-12-23T08:36:08

````
**Title:** Orthonormal orbitals for the representation of an arbitrary density

**Author:** John E. Harriman (Theoretical Chemistry Institute, University of Wisconsin at Madison)

**Journal:** *Physical Review A*, Vol. 24, Iss. 2, pp. 680ff., published 1 August 1981

**DOI:** 10.1103/PhysRevA.24.680

**Abstract (paraphrased):** The paper proposes a different route to the Gilbert construction. For any nonnegative, normalized density, Harriman shows that any number of orthonormal orbitals can be built so that their squared magnitudes add up to that density, with few limits on the occupation numbers. In three dimensions, the orbital choice leaves considerable room for variation. The resulting kinetic-energy density has the Weizsäcker term plus another term that, in simple cases, is proportional to the cube of the density.

I can't reproduce the full abstract verbatim because it exceeds the 125-character limit on quoted material. You can read the original at the DOI above.
````

### TOOL CALL Bash  2026-12-23T08:36:26

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
s=open('/tmp/gt_new.py').read()
s=s.replace("paa=k*k*(g+2*(4/9*k*k)*r*r*c*c)","paa=k*k*(c*c*gr+(1-c*c)*g)")
s=s.replace("jx=g*px+2*(4/9*k*k)*(r*px)*r;","jx=gr*px;")
s=s.replace("kk=np.exp(-q/3); D=","rr=np.sqrt(q); bb=bmp(rr) if d else (0.,0.); kk=np.exp(-(q+d*bb[0])/3); D=")
s=s.replace("G=-2/3*kk*kk*T","G=-(2+(d*bb[1]/rr if d else 0.))/3*kk*kk*T")
s=s.replace("    en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*((r+Y[0])**2+Y[1]**2)/3)-1)\n","    q=(r+Y[0])**2+Y[1]**2; en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*(q+(d*bmp(np.sqrt(q))[0] if d else 0))/3)-1)\n")
s=s.replace("L=(ww/2*4*np.pi*r**4*4/9*k*k).sum()","L=(ww/2*4*np.pi*r**2*(P/3)**2*k*k).sum()")
open('out/src/gauss_traj.py','w').write(s)
E
g(){ timeout 110 python3 -W ignore -I out/src/gauss_traj.py 72 72 9000 .06 6 .02 $1; }
(g 0;g 1e-9)> out/runs/u1.log 2>&1 & (g .02; g -.02)> out/runs/u2.log 2>&1 & (g .005; g -.005)> out/runs/u3.log 2>&1 &
cat > /tmp/cert.py <<'E'
def cert(path):
    """Check of a stored potential: one eigenvalue problem per l, no search."""
    d=json.load(open(path)); n,R,occ=d["n"],d["R"],d["occupation"]; v=np.array(d["v"]); h=R/n; r=h*np.arange(1,n); T=kin(R,n)
    H,Lu,q,g=-1e9,1e9,0*r,[]
    for l in range(len(occ)+1):
        e,u=eigh(T+np.diag(v+l*(l+1)/(2*r*r)),subset_by_index=(0,occ[l] if l<len(occ) else 0)); k=occ[l] if l<len(occ) else 0
        Lu=min(Lu,e[k])
        if k: H=max(H,e[k-1]); o=u[:,:k]/np.sqrt(h); q+=(2*l+1)*(o*o).sum(1); g.append(o)
    N=sum((2*l+1)*k for l,k in enumerate(occ)); w=np.exp(-r*r)/np.pi**1.5
    res=abs(q-4*np.pi*r*r*N*w).sum()*h/N; E=[]
    for f in (2,3):
        nf=f*n; hf=R/nf; rf=hf*np.arange(1,nf)
        S=2/n*np.sin(np.pi*np.outer(np.arange(1,nf),np.arange(1,n))/nf)@np.sin(np.pi*np.outer(np.arange(1,n),np.arange(1,n))/n)
        E.append(exch(rf,hf,np.array([(S@o)@(S@o).T for o in g]))[0])
    E=E[1]-(E[0]-E[1])/(1.5**4-1); K2=(6*np.pi**2*N)**(2/3)/np.pi
    lda=-K2**2*(3*np.pi/4)**1.5/(8*np.pi**3); L=K2*np.pi**1.5*1.5**3.5*4/9     # closed forms for the Gaussian
    return N,(E-lda)/(U*L),res,Lu-H
E
(cd out; time python3 -I - <<'E'
import json,re
s=open('verify.py').read(); exec(s[:s.index('\nok=True')]); exec(open('/tmp/cert.py').read())
import glob
for f in sorted(glob.glob('cert/*.json')): print(cert(f))
E
) &
wait; cat out/runs/u?.log
P=/TOOLS/read_paper.py; python3 -I $P 1912.10424 | head -5; python3 -I $P 1912.10424 --grep "Slater\|determinant" | cut -c1-420 | head -24
python3 -c "
A=.1*(.75**2)**3/720; print('|u|<=',A)"
````

### TOOL RESULT  2026-12-23T08:36:51

````
(1086, np.float64(-7.591864676451719), np.float64(1.5576038575139494e-10), np.float64(0.39688351916593073))
(1515, np.float64(-7.645138590041418), np.float64(2.9859108054541446e-10), np.float64(1.430587235353983))
(2050, np.float64(-7.681330808077933), np.float64(1.7889920487535745e-10), np.float64(0.6396559487347492))
(2691, np.float64(-7.655708213620176), np.float64(6.303502030778548e-10), np.float64(0.25233008662782574))
(3063, np.float64(-7.694023035820296), np.float64(3.6336955841944837e-10), np.float64(0.05750725016926729))
(3461, np.float64(-7.707346815530097), np.float64(5.107233579075384e-11), np.float64(0.3187417242200631))
(6882, np.float64(-7.647834680851594), np.float64(2.880403983774595e-10), np.float64(0.07638630612059005))
(8648, np.float64(-7.712900232721351), np.float64(9.900232158662659e-11), np.float64(0.7727498425621563))

real	0m2.723s
user	0m2.222s
sys	0m0.488s
[1]   Done                    ( g 0; g 1e-9 ) > out/runs/u1.log 2>&1
[4]+  Done                    ( cd out; time python3 -I - <<'E'
import json,re
s=open('verify.py').read(); exec(s[:s.index('\nok=True')]); exec(open('/tmp/cert.py').read())
import glob
for f in sorted(glob.glob('cert/*.json')): print(cert(f))
E
 )
[2]-  Done                    ( g .02; g -.02 ) > out/runs/u2.log 2>&1
[3]+  Done                    ( g .005; g -.005 ) > out/runs/u3.log 2>&1
[72, 72, 9000] ['.06', '6', '.02', '0'] (np.float64(2.490218516598805), np.float64(0.0001364321356037146), np.float64(-0.1823831223939773))
[72, 72, 9000] ['.06', '6', '.02', '1e-9'] (np.float64(2.480478442161618), np.float64(2.6341266550544695e-05), np.float64(-0.18454194776414404))
[72, 72, 9000] ['.06', '6', '.02', '.02'] (np.float64(2.530055318464936), np.float64(3.20913229040487e-05), np.float64(-0.18176559370610956))
[72, 72, 9000] ['.06', '6', '.02', '-.02'] (np.float64(2.447597744166885), np.float64(3.115940381753779e-05), np.float64(-0.182125954851841))
[72, 72, 9000] ['.06', '6', '.02', '.005'] (np.float64(2.500945398375453), np.float64(2.822498568239018e-05), np.float64(-0.18349951134610654))
[72, 72, 9000] ['.06', '6', '.02', '-.005'] (np.float64(2.468567210618457), np.float64(2.770333463936181e-05), np.float64(-0.18412046040433874))
cache file: /PAPERS/1912.10424.txt (2783 lines)
# Universal Functionals in Density Functional Theory

arXiv:1912.10424 (fetched 2026-12-23)

|u|<= 2.471923828125e-05
````

### TOOL CALL Bash  2026-12-23T08:37:00

````
command:
cd /WORK; export OMP_NUM_THREADS=1
sed -i 's|gr=k\*k\*(P\*P/9-(2+d\*b2)/6\*2)|gr=k*k*(2*P*P/9-(2+d*b2)/3)|' out/src/gauss_traj.py
g(){ timeout 110 python3 -W ignore -I out/src/gauss_traj.py 72 72 9000 .06 6 .02 $1; }
(g 0;g 1e-9)> out/runs/u1.log 2>&1 & (g .02; g -.02)> out/runs/u2.log 2>&1 & (g .005; g -.005)> out/runs/u3.log 2>&1 & (g .0025; g -.0025)> out/runs/u4.log 2>&1 &
wait; cat out/runs/u?.log | cut -c1-90
P=/TOOLS/read_paper.py; python3 -I $P 1912.10424 --grep "Harriman\|orthonormal\|Lieb-83" | cut -c1-600 | head -24
python3 -I $P 2204.01030 --grep "27/10\|exactly\|2\\\\.7\|precisely" | cut -c1-500 | head; python3 -I $P 2204.01030 --lines 362-385 | grep -v '^ *[0-9]*: *$' | cut -c1-500
````

### TOOL CALL WebFetch  2026-12-23T08:37:00

````
url:
https://collaborate.princeton.edu/en/publications/density-functionals-for-coulomb-systems/

prompt:
Give title, author, journal, year, pages and the abstract.
````

### TOOL RESULT  2026-12-23T08:37:23

````
[1]   Done                    ( g 0; g 1e-9 ) > out/runs/u1.log 2>&1
[2]   Done                    ( g .02; g -.02 ) > out/runs/u2.log 2>&1
[3]-  Done                    ( g .005; g -.005 ) > out/runs/u3.log 2>&1
[4]+  Done                    ( g .0025; g -.0025 ) > out/runs/u4.log 2>&1
[72, 72, 9000] ['.06', '6', '.02', '0'] (np.float64(-8.211401397135793), np.float64(1.3875
[72, 72, 9000] ['.06', '6', '.02', '1e-9'] (np.float64(-8.220819778161063), np.float64(1.5
[72, 72, 9000] ['.06', '6', '.02', '.02'] (np.float64(-8.179537827344365), np.float64(3.63
[72, 72, 9000] ['.06', '6', '.02', '-.02'] (np.float64(-8.245307435123438), np.float64(3.3
[72, 72, 9000] ['.06', '6', '.02', '.005'] (np.float64(-8.202554278802275), np.float64(2.2
[72, 72, 9000] ['.06', '6', '.02', '-.005'] (np.float64(-8.230965208236492), np.float64(2.
[72, 72, 9000] ['.06', '6', '.02', '.0025'] (np.float64(-8.211008479001183), np.float64(1.
[72, 72, 9000] ['.06', '6', '.02', '-.0025'] (np.float64(-8.227342306330524), np.float64(2
  362: $B^{\rm GEA}_{o}=\frac{\mu^{\rm GE}}{\pi^{2}}.$
  364: (16)
  366: The two regions of divergence also determine $B_{o}^{\rm LDA}$.
  367: The inner region of the density has been studied in detail in [ 22 ] .
  368: The leading non-oscillatory correction to the TF density profile
  369: is $n(r)\simeq n^{\rm TF}(r)[1-1/(64Zr)]$ for $Z^{-1}\ll r\ll Z^{-1/3}$,
  370: producing a contribution of $-1/(18\pi^{2})$ via
  371: Eq. ( 4 ).
  372: Consistency with the result $B_{o}^{\rm LDA}=-2/(27\pi^{2})$, Eq. ( 12 ), requires that the outer divergence yields a contribution $1/3$ as large as the first, just as for $B^{\rm GEA}_{o}$.
  374: The value excogitated from the highly precise numerical results,
  375: Eq. ( 12 ), is exactly 27/10 times larger than that of the GEA, Eq. ( 16 ).
  376: It is tempting to conjecture that
  378: $B=\frac{27}{10}\,B^{\rm GEA}\vphantom{\frac{1}{\binom{1}{2}}}$
  380: (17)
  382: yields the exact result for all atoms, including fully interacting
  383: ones, implying that $B=1/(4\pi^{2})$ or $25.3$ mHa is the exact result for neutral atoms,
  384: in agreement with our fit, Eq. ( 3 ).
  385: More generally, the conjecture gives the prediction
````

### TOOL RESULT  2026-12-23T08:37:24

````
The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL CALL Bash  2026-12-23T08:37:57

````
command:
cd /WORK; export OMP_NUM_THREADS=1
C=/PAPERS/1912.10424.txt; grep -n -i "harriman\|slater\|sqrt{\\\\rho}\|N-represent" $C | cut -c1-330 | head -14
python3 - <<'E'
import numpy as np,glob,re
D={}
for f in glob.glob('out/runs/scan_?.log'):
    for l in open(f):
        m=re.search(r' N (\d+) .*coef (\S+)',l)
        if m: D[int(m[1])]=float(m[2])
N=np.array(sorted(D));y=np.array([D[n] for n in N]);x=N**(-1/3.)
for lo in (13,100,1000):
    m=N>=lo;M=np.c_[np.ones(m.sum()),x[m]];q,r,_,_=np.linalg.lstsq(M,y[m],rcond=None);s=np.sqrt(r[0]/(m.sum()-2)*np.linalg.inv(M.T@M)[0,0]);print('exact-density fit N>=',lo,m.sum(),q,'se',s)
s=open('out/verify.py').read()
gt=open('out/src/gauss_traj.py').read()
a=s.index('def gauss_T('); b=s.index("\nok=True")
s=s[:a]+gt[gt.index('def bmp('):gt.index('if __name__')].replace('def run(','def gauss_T(')+open('/tmp/cert.py').read()+s[b:]
s=s.replace('import sys, warnings','import sys, warnings, json, glob')
a=s.index('# claim 1 (proved'); b=s.index('g2,lap=local()')
s=s[:a]+r'''# claim 1 is proved in proof.md. The program tests the constructions used there on the case N=13.
r1=go(5.,0.,6.8,3.); N,E,lda,G,res,gap,O=r1; n=len(O[0])+1; h=6.8/n; T=kin(6.8,n)
gx=np.linspace(-9,9,20001); m1=np.exp(-gx**2)/np.pi**.5; cdf=np.concatenate([[0],np.cumsum((m1[1:]+m1[:-1])/2)*(gx[1]-gx[0])])
F=np.exp(2j*np.pi*np.outer(np.arange(1,N+1),cdf))*np.sqrt(m1); orth=abs([email redacted]().T*(gx[1]-gx[0])-np.eye(N)).max()     # Lemma 1
r=h*np.arange(1,n); kin2=2*sum((2*l+1)*np.trace(o.T@(T+np.diag(l*(l+1)/(2*r*r)))@o)*h for l,o in enumerate(O)); hardy=2*np.sqrt(N*kin2)   # Lemma 2
idem=max(abs(o.T@o*h-np.eye(o.shape[1])).max() for o in O)
hb=lambda j,p,q: .1/math.factorial(p+q)*1.5**(p+q)*(p/(p+q))**p*(q/(p+q))**q                                     # Lemma 4
ub=(hb(0,3,3),hb(1,2,3),hb(2,2,2))
claim(1,gap>0 and orth<1e-6 and idem<1e-9 and 0<-2*E<hardy and ub[0]<2.5e-5 and ub[1]<2.2e-4 and ub[2]<1.4e-3,
 "proved in proof.md, tests on N=%d only: orbital construction orthonormal to %.0e, exchange integral %.2f below the bound %.2f, gap %.3f. Class bound |u| <= %.2e"%(N,orth,-2*E,hardy,gap,ub[0]))

'''+s[b:]
s=s.replace('import sys, warnings, json','import sys, math, warnings, json')
s=s.replace('''gea=sp.simplify(bohr(-5,-5,0));''','''inner=sp.simplify(-2*3*4*sp.pi/(144*sp.pi**3)/3); core_only=cq/-5
claim(4,inner==-1/(18*sp.pi**2) and core_only==sp.Rational(21,10),"(continued) inner-region LDA term %s. Unresolved: the core alone gives %s times the gradient term for neutral atoms, the published conjecture is 27/10"%(inner,core_only))
gea=sp.simplify(bohr(-5,-5,0));''')
s=s.replace('claim(5,all(abs(q+8.2)<.05 for q in v),"u=0: T/L','''du=[gauss_T(48,48,6000,eta=.08,d=q)[0] for q in (.02,1e-9,-.02)]; shift=max(abs(du[0]-du[1]),abs(du[2]-du[1]))/.02*2.5e-5
claim(5,all(abs(q+8.2)<.05 for q in v) and shift<1e-3,"value of the formula (not a test of the hypotheses), u=0: T/L''')
s=s.replace("coefficient %.1f/81. Order-zeta term %.4f zeta, the 10/81 term is %.4f zeta\"%(v[0],v[1],-2*v[1],2*v[1]*U*L0,-10*U*L0))",
 "estimated coefficient %.1f/81. Order-zeta term %.4f zeta, the 10/81 term is %.4f zeta. Estimated shift for |u| <= 2.5e-5: %.0e\"%(v[0],v[1],-2*v[1],2*v[1]*U*L0,-10*U*L0,shift))")
s=s.replace("S=sorted(set(","ce=[cert(f) for f in glob.glob('cert/*.json')]; print('   stored potentials checked without a search: %d, N up to %d, largest density residual %.0e, smallest gap %.3f'%(len(ce),max(c[0] for c in ce),max(c[2] for c in ce),min(c[3] for c in ce)))\nS+=ce\nS=sorted(set(").replace("round(x,4)","round(float(x),3)").replace("set((n,round(float(x),3),rr,gp) for n,x,rr,gp in S)","{n:(n,round(float(x),3),rr,gp) for n,x,rr,gp in S}.values()")
s=s.replace("16.1,17.,18.2,20.,22.7,24.,25.4,28.1,33.5","16.1,17.,18.2,20.")
s=s.replace("claim(6,trap_ok and len(S)>=8","claim(6,trap_ok and len(ce)==8 and len(S)>=14").replace(" and abs(fit+8.2)<.25,",",")
s=s.replace("    if Lu<=H: print('A","    if Lu<=H: return None\n    if 0: print('A").replace(",flush=True); return None\n",",flush=True)\n")
s=s.replace("none near -5. Trap test","none near -5. Numerical evidence at finite N, not a limit. Trap test")
s=s.replace('control(abs(fit+5)>2.5,"extrapolation to -5")','''control(min(abs(s[1]+5) for s in S)>1,"coefficient -5 at the particle numbers computed")
bad=json.load(open('cert/N1086.json')); r_=bad['R']/bad['n']*np.arange(1,bad['n']); bad['v']=list(np.array(bad['v'])*1.01); import tempfile
with tempfile.NamedTemporaryFile('w',suffix='.json') as t: json.dump(bad,t); t.flush(); control(cert(t.name)[2]>1e-8,"a stored potential changed by 1 percent")''')
s=s.replace('(one core, about a minute)','(one core, about half a minute)').replace('Checks of the six claims.','Checks of the six claims. Only claim 1 is proved without hypotheses.')
open('out/verify.py','w').write(s)
E
cd out; (time timeout 110 python3 -I verify.py) > check_output.txt 2>&1; echo exit $?; cut -c1-420 check_output.txt
````

### TOOL RESULT  2026-12-23T08:38:30

````
137:$\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})=\left\{f\in L^{2}(\mathbb{R}^{d})\ :\ \nabla f\in L^{2}(\mathbb{R}^{d})\right\}.$
143:Let $\rho\in L^{1}(\mathbb{R}^{d},\mathbb{R}_{+})$ be such that $\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})$ and $\int_{\mathbb{R}^{d}}\rho(\mathbf{r})\,\mathrm{d}\mathbf{r}=N\in\mathbb{N}$. Then there exists one normalized antisymmetric wavefunction $\Psi\in\bigwedge_{1}^{N}L^{2}(\mathbb{R}^{d}\times\mathbb{Z}_{q},\mathbb{C})$ of
149:When $q<N$ the proof in [ 116 ] , inspired of [ 129 , 79 ] , consists of taking a Slater determinant
163:$\left\{\rho\in L^{1}(\mathbb{R}^{d},\mathbb{R}_{+})\ :\ \int_{\mathbb{R}^{d}}\rho=N,\ \int_{\mathbb{R}^{d}}|\nabla\sqrt{\rho}|^{2}<\infty\right\}.$
167:Note that this is a convex set since $\rho\mapsto\int_{\mathbb{R}^{d}}|\nabla\sqrt{\rho}|^{2}$ is convex by [ 118 , Thm. 7.8] . With Theorem 1 at hand, we can rewrite the ground state energy as a minimization principle over $\rho$ in this convex set:
169:$\boxed{E_{N}[v]:=\inf_{\begin{subarray}{c}\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})\\
215:Let $\rho\in L^{1}(\mathbb{R}^{d},\mathbb{R}_{+})$ be such that $\int_{\mathbb{R}^{d}}\rho=N\in\mathbb{N}$ and $\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})$. Then the infima in ( 8 ) and ( 9 ) are attained.
242:$\displaystyle=\inf_{\begin{subarray}{c}\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})\\
272:In spite of its convexity, the functional $F_{\rm L}$ does not behave well with respect to the weak topology of $H^{1}(\mathbb{R}^{d})$. This might lead to some difficulties in processes where some electrons are lost, e.g. for scattering. Indeed, if we have a sequence $\rho_{n}$ such that $\sqrt{\rho_{n}}\rightharpoonup\sqrt
315:Assume that the system is stable of the second kind as in ( 13 ). Let $\rho\in L^{1}(\mathbb{R}^{d},\mathbb{R}_{+})$ be such that $\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})$. Then the infimum in ( 12 ) is attained.
342:$(i)$ For any sequence $(\sqrt{\rho_{j}})_{j\geqslant 1}\subset H^{1}(\mathbb{R}^{d})$ converging weakly in $\dot{H}^{1}(\mathbb{R}^{d})$ to $\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})$ , we have
348:$(ii)$ For any $\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})$ , there exists a sequence $(\sqrt{\rho_{j}})_{j\geqslant 1}\subset H^{1}(\mathbb{R}^{d})$ converging strongly to $\sqrt{\rho}$ in $\dot{H}^{1}(\mathbb{R}^{d})\cap L^{p}(\mathbb{R}^{d})$ for all $2<p<p^{*}$ , such that
369:$E^{\rm GC}_{\lambda}[v]:=\inf_{\begin{subarray}{c}\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})\\
406:with the Slater determinant
exact-density fit N>= 13 34 [-7.8406999  4.0655954] se 0.08602233875176812
exact-density fit N>= 100 26 [-8.00646885  5.48595315] se 0.12164251255018897
exact-density fit N>= 1000 11 [-7.92328143  3.93934778] se 0.20075508807055864
exit 0
CLAIM 1: PASS  proved in proof.md, tests on N=13 only: orbital construction orthonormal to 1e-07, exchange integral 21.65 below the bound 72.01, gap 0.444. Class bound |u| <= 2.47e-05
CLAIM 2: PASS  short-range constant 4.5000000 -4.9999999 = -0.5000000, classical short-range part -7/2, local constant a = 3.0000000, Yukawa coefficient 7.000000/81
CLAIM 3: PASS  linear response of the trajectory term is exactly -5, that is 10/81 (log coefficient 0)
CLAIM 4: PASS  core -10.49993, edge 3/2, Bohr atom B = 1/(3*pi**2), LDA -2/(27*pi**2), total 7/(27*pi**2), trap log -9/2
CLAIM 4: PASS  (continued) inner-region LDA term -1/(18*pi**2). Unresolved: the core alone gives 21/10 times the gradient term for neutral atoms, the published conjecture is 27/10
   control rejected as it must be: 10/81 alone gives 10/(81*pi**2) for the Bohr atom, short by the factor 27/10
   control rejected as it must be: local constant a=-3 gives trap log -21/2 instead of -9/2
CLAIM 5: PASS  value of the formula (not a test of the hypotheses), u=0: T/L = -8.212 and -8.192 at two resolutions, estimated coefficient 16.4/81. Order-zeta term -0.1815 zeta, the 10/81 term is -0.1108 zeta. Estimated shift for |u| <= 2.5e-5: 9e-05
   control rejected as it must be: T/L = -5 (the 10/81 expansion)
   st
[... 900 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:39:26

````
command:
cd /WORK/out; C=/PAPERS/1912.10424.txt; sed -n '139,150p;211,217p' $C | cut -c1-420 | grep -v '^$'
python3 - <<'E'
import json
def sub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
sub('verify.py',[('claim(4,inner==-1/(18*sp.pi**2) and core_only==sp.Rational(21,10),"(continued) inner-region','ok&=bool(inner==-1/(18*sp.pi**2) and core_only==sp.Rational(21,10)); print("   claim 4 note: inner-region'),
 ('published conjecture is 27/10"%(inner,core_only))','published conjecture is 27/10"%(inner,core_only),flush=True)')])
sub('proof.md',[
('# Exchange beyond the LDA for smooth slowly varying densities: a classical trajectory term\n','''# Exchange beyond the LDA for smooth slowly varying densities: a conditional trajectory formula

Conditional on the unproved hypotheses (H0), (H1), (H2) of Section 2, the 10/81 expansion fails for u = 0. This is a partial result. It does not settle the question of the problem.
'''),
('- Section 1 (existence, finiteness, uniqueness for gapped projectors) is a complete proof.','- Section 1 (existence, finiteness, uniqueness for gapped projectors, size of u) is a complete proof. It is the only part that is proved without hypotheses. Lemmas 1 to 3 are standard.'),
('The derivation uses three semiclassical hypotheses, (H0), (H1) and (H2), which are stated and **not proved** here. The refutation is therefore conditional on them. It is not a theorem without hypotheses.','The derivation uses three semiclassical hypotheses, (H0), (H1) and (H2), which are stated and **not proved** here. (H2) is the sharp form of an open conjecture. The failure of 10/81 is therefore conditional on them.'),
('## 2. The corrected formula','''**References for Lemmas 1 to 3.** The orbitals in Lemma 1 are of the type of Harriman, Phys. Rev. A 24, 680 (1981). Existence of a finite-energy wave function with a given density and of a minimizer goes back to Lieb (1983), as reviewed by Lewin, Lieb and Seiringer, arXiv:1912.10424 (the representability theorem and the theorem that the constrained infima are attained). The proofs are given here because the problem asks for projectors. The equality argument in Lemma 3 is the usual variational one. No novelty is claimed for them.

**Lemma 4.** Every admissible u satisfies |u| <= 2.5e-5, |u'| <= 2.2e-4 and |u''| <= 1.4e-3 (radial derivatives).

*Proof.* Along a ray, v(r) = u(r e) is smooth, vanishes outside (1/2,2), and |v^(6)| <= 1/10, since v^(6) is a pure sixth partial derivative on a coordinate axis. All derivatives of v vanish at r = 1/2 and r = 2. The Hermite interpolation error with triple zeros at both ends gives v(r) = v^(6)(xi) (r-1/2)^3 (r-2)^3/720, so |v| <= (1/10)(9/16)^3/720 < 2.5e-5. The same for v' with a double and a triple zero gives |v'| <= (1/10)(3/2)^5 (2/5)^2 (3/5)^3/120 < 2.2e-4. For v'' with two double zeros, |v''| <= (1/10)(9/16)^2/24 < 1.4e-3. QED

So every member of the class is a very small perturbation of the Gaussian. This is used in Section 5.

## 2. The corrected formula'''),
('These systems have a sharp edge or a nucleus. They are outside the class and serve as tests of (3), (4) and (5). Only the leading logarithm is compared. This section is heuristic matching in the crossover regions.','''These systems have a sharp edge or a nucleus. They are outside the class. Only the leading logarithm is compared. The counting of edge, core and refocusing terms below is heuristic, and the core value is a rational number identified from a quadrature. So this section is a consistency check. It does not validate the formula.

**An unresolved tension.** The same core value suggests a factor 21/10 over the gradient expansion for the Z ln Z term of neutral atoms, because a neutral Thomas-Fermi atom has no sharp edge and no common period. The published conjecture is 27/10 for all atoms, that is B = 1/(4 pi^2) = 0.0253, and it agrees with a fit to atoms with Z <= 120 (0.0254). The factor 21/10 would give B = 7/(36 pi^2) = 0.0197. Either the asymptotic regime is not reached at Z = 120, or a logarithm is missed here, or the formula fails for atoms. This is not resolved.'''),
('The 10/81 term alone gives 10/(81 pi^2). The ratio is exactly 27/10. That paper found the factor 2.7 by a fit and had no derivation.','The region near the nucleus alone gives -1/(18 pi^2) in E_LDA, which is also the value stated in that paper. The 10/81 term alone gives 10/(81 pi^2). The ratio is 27/10. In arXiv:2204.01030 the ratio is stated as exactly 27/10 for the Bohr atom. It comes from analytic expressions for closed shells, evaluated with high precision, whose limiting coefficients were identified numerically as the rational multiples above. That paper calls a semiclassical derivation missing.'),
('**T/L = -8.20 +- 0.03** (the error is an estimate from refinement, not a rigorous bound).','**T/L = -8.20 +- 0.03** (estimated error from refinement, not a rigorous bound).'),
('E_x^min[rho_zeta] + C_x int rho_zeta^(4/3) = -(0.182 +- 0.001) zeta + o(zeta), while','E_x^min[rho_zeta] + C_x int rho_zeta^(4/3) = -(0.182 +- 0.001) zeta + o(zeta) (estimated error), while'),
('the coefficient is 16.4/81 for this density, not 10/81. The expansion fails for u = 0, a member of the class. No other','the coefficient is 16.4/81 (estimated error 0.06/81) for this density, not 10/81. Under the hypotheses the expansion fails for u = 0, a member of the class. No other'),
('## 6. Test at the exact density (Claim 6)','''**Other members.** By Lemma 4 the gradient integral L changes by less than 0.05 percent over the class. The integral (3) was also computed for u = d b(r), with b a smooth bump on (1/2,2) of maximum 1 and d = +-0.0025, +-0.005, +-0.02. T/L moves by at most 0.04, and the slope in d is below 5. At the largest admissible size |u| = 2.5e-5 this is a shift of about 1e-4, far below the estimated error 0.03. So, under the hypotheses, the same value -8.20 is expected for every member. This rests on one family of perturbations and is not a proof.

## 6. Orbital sums at the exact density (Claim 6)'''),
('up to the density residual and floating-point error.','up to the density residual (at most 1e-9 N) and floating-point error. This is numerical evidence and not a certified enclosure.'),
('All kept cases from N = 13 to 8648 lie between -7.72 and -6.06. Shell oscillations have size 0.1 to 0.3. To average them, the well','''The coefficients lie between -7.72 and -6.06 for all kept particle numbers from N = 13 to 8648. None is near -5. From N = 2050 to 8648 they stay between -7.65 and -7.72 and **do not visibly approach -8.20**. A fit C + b N^(-1/3) to these data alone gives C = -7.84 (all 34 cases), -8.01 (N >= 100) and -7.92 (N >= 1000), with standard errors 0.09, 0.12 and 0.20. So the exact-density data argue against -5. They do not confirm -8.20.

The potentials for eight particle numbers from 1086 to 8648 are stored in `cert/`. The checker confirms occupation, gap, density residual and exchange energy from each stored potential with one eigenvalue problem per angular momentum, without the Newton search.

**A different system.** To average the shell oscillations (size 0.1 to 0.3), the well'''),
('was used, which has the same limit density.','was used. Its density is only close to the Gaussian, with the same limit.'),
('This agrees with T/L = -8.20 and excludes -5 as a plausible limit. Finite N cannot prove a limit.','This is consistent with T/L = -8.20, but it is a fit for a different system at finite N and it proves no limit.'),
('- Members with u not 0. By continuity one expects values near -8.2, but no other member was computed.\n','- Orbital sums for members with u not 0. Only the orbit integral was computed for them.\n'),
('- Neutral atoms. The core value -21/2 suggests a factor 21/10 over the gradient expansion for Z ln Z, since a neutral Thomas-Fermi atom has no sharp edge and no common period. The fit in arXiv:2204.01030 for Z <= 120 supports 27/10. This disagreement is not resolved here.','- The tension between 21/10 and 27/10 for neutral atoms (Section 4).'),
('## 7. What stays open\n\n','## 7. What stays open\n\n- The question of the problem itself. It is not settled here.\n'),
])
open('README.md','w').write('''# Evidence against 10/81 for the Gaussian density: a conditional trajectory formula for order-zeta exchange

**Partial result.** Conditional on three unproved semiclassical hypotheses, (H0) to (H2) in `proof.md`, the order-zeta correction to the LDA exchange is

E_x - E_LDA = -(zeta/(8 pi^4)) int d^3x k int dOmega fp int_0^inf dt/(t^2 |X(t)-x|) + o(zeta), k = (3 pi^2 rho)^(1/3),

where X(t) is the classical orbit at the Fermi level in the potential -k^2/2 and the time integral is cut at t = 1/k^2. For u = 0 the formula equals the gradient term with coefficient 16.4/81 (estimated error 0.06/81), not 10/81. If the hypotheses hold, the 10/81 expansion fails for u = 0. (H2) is the sharp form of an open conjecture (arXiv:2109.02121). The question of the problem is therefore not settled.

Independent of the hypotheses, orbital sums at the exact Gaussian density up to N = 8648 per spin show no sign of 10/81.

## Claims

1. **Proved.** Kinetic minimizers exist for every member, the selected exchange energy is finite, a gapped closed-shell projector is the unique minimizer, and every admissible u satisfies |u| <= 2.5e-5. The first three parts are standard (Harriman 1981, Lieb 1983 as reviewed in arXiv:1912.10424).
2. **Constant of the formula.** The local constant is fixed from the Wigner expansion. With a Yukawa interaction the formula gives 7/81.
3. **Linear response of the formula.** The trajectory integral gives exactly 10/81 for a weak modulation of the uniform gas.
4. **Consistency check, heuristic counting.** The formula matches the logarithmic terms of the harmonic trap and of the Bohr atom, including the ratio 27/10 stated in arXiv:2204.01030. One tension is unresolved: the same counting suggests 21/10 for neutral atoms, while the published conjecture and fit support 27/10.
5. **Value of the formula for u = 0 (conditional).** T/L = -8.20 +- 0.03 (estimated error), where 10/81 would be -5. The estimated shift for other members of the class is about 1e-4.
6. **Numerical evidence.** At the exact Gaussian density the coefficients are between -7.72 and -6.06 for the particle numbers computed (13 to 8648 per spin), none near -5. They do not visibly approach -8.20. A fit to them alone gives -7.8 to -8.0 with standard errors 0.09 to 0.20.

## Reproduce

`python3 -I verify.py` from this folder (numpy, scipy, sympy, mpmath, about half a minute on one core). Claim 6 is checked up to N = 8648 from the potentials stored in `cert/`, without rerunning the search. Six wrong inputs are rejected. Output: `check_output.txt`. The program does not test the hypotheses. Raw results are in `runs/`, made by `src/invert.py` (exact density), `src/window.py` (a nearby well) and `src/gauss_traj.py` (orbit integral).

## What stays open

The problem itself. In particular a proof of the hypotheses, a rigorous bound for T/L, orbital sums for u not 0, and the neutral-atom coefficient.
''')
sub('sources.md',[('- arXiv:2204.01030, Eqs. (3), (10) to (12) and the closing paragraph: Bohr-atom log coefficients, the factor 2.7, the statement','- arXiv:2204.01030, Eqs. (3), (10) to (17) and the closing paragraph: Bohr-atom log coefficients, the ratio stated as exactly 27/10, the conjecture for all atoms, the statement')])
open('sources.md','a').write('''- Harriman, Phys. Rev. A 24, 680 (1981), https://journals.aps.org/pra/abstract/10.1103/PhysRevA.24.680 : abstract page only. Orthonormal orbitals with a prescribed density.
- Lewin, Lieb, Seiringer, arXiv:1912.10424, https://arxiv.org/abs/1912.10424 : the representability theorem and the theorem that the constrained infima are attained. Source for the results of Lieb (1983), whose paper was not opened.
''')
r=json.load(open('summary.json'))
r.update(claim="partial result",
title="Conditional orbit formula for order-zeta exchange, with evidence against 10/81 for the Gaussian density",
open_part="Whether the 10/81 expansion holds for u = 0. This is not settled. The work gives a corrected formula that is conditional on three unproved hypotheses, and numerical evidence against 10/81.",
result="Conditional on three unproved semiclassical hypotheses (H0) to (H2), the order-zeta correction to LDA exchange is an integral over classical orbits at the Fermi level, $-(1/8\\pi^4)\\int d^3x k\\int d\\Omega\\int dt/(t^2|X(t)-x|)$ (finite part, cut at $t=1/k^2$, with $k=(3\\pi^2\\rho)^{1/3}$). For the Gaussian density (u = 0) it equals the gradient term with coefficient 16.4/81 (estimated error 0.06/81), so under these hypotheses the 10/81 expansion fails. The question itself is not settled, since (H2) is the sharp form of an open conjecture. In linear response the formula gives exactly 10/81, and with a Yukawa interaction 7/81. By heuristic counting it also matches the logarithmic terms of the harmonic trap and the Bohr atom, but it suggests a factor 21/10 for neutral atoms where the published conjecture is 27/10, and this tension is unresolved. Independent of the hypotheses, orbital sums at the exact Gaussian density give coefficients between 12.1/81 and 15.5/81 for the particle numbers computed (13 to 8648 per spin), none near 10/81, and they do not visibly approach 16.4/81. Proved in full are the existence of kinetic minimizers, finiteness, uniqueness for gapped projectors (all standard) and the bound $|u|\\le 2.5\\cdot 10^{-5}$ for every member of the class.",
checker_note="verify.py recomputes the constants, the orbit integral at two resolutions and the orbital sums, up to N = 8648 per spin from stored potentials without a search, in about half a minute, and rejects six wrong inputs. It does not test the hypotheses (H0) to (H2).")
r['sources'][0]="Argaman, Redd, Cancio, Burke, arXiv:2204.01030, https://arxiv.org/abs/2204.01030, Bohr-atom log coefficients, ratio 27/10, conjecture for all atoms, open statement on a semiclassical derivation"
r['sources']+=["Harriman, Phys. Rev. A 24, 680 (1981), https://journals.aps.org/pra/abstract/10.1103/PhysRevA.24.680, abstract page, orbitals with a prescribed density","Lewin, Lieb, Seiringer, arXiv:1912.10424, https://arxiv.org/abs/1912.10424, theorems on representability and attained infima (results of Lieb 1983)"]
r['notes']=["Status: partial result. Only claim 1 is proved without hypotheses.",r['notes'][0],r['notes'][1],
"The Gaussian value -8.20 +- 0.03 is a quadrature with an estimated error. The value -21/2 for the Coulomb core is identified from a quadrature. The matching of trap and Bohr-atom logarithms is heuristic.",
"Exact-density data: a fit in N^(-1/3) gives -7.8 to -8.0 with standard errors 0.09 to 0.20, where 10/81 is -5 and the formula gives -8.20. They argue against -5 and do not confirm -8.20.",
"Closest earlier result: arXiv:2204.01030 (Bohr-atom coefficients with ratio 27/10, no semiclassical derivation) and arXiv:2311.09013 (exact trap). New: the conditional orbit formula with its constant, and exact-density orbital sums for the Gaussian of this class.",
"Open: the problem itself, a proof of the hypotheses, orbital sums for u not 0, and neutral atoms (21/10 suggested here, 27/10 conjectured and supported by a fit)."]
json.dump(r,open('summary.json','w'),indent=1); print(len(r['title']), ';' in json.dumps(r))
E
rm -f runs/c?.log; for f in runs/c*.log; do :; done
cat >> log.md <<E
- 2026-12-23T08:35Z. Read the report. Main point: the refutation is conditional, so the work is a partial result.
- 2026-12-23T08:36Z. Stored the inverted potentials for eight particle numbers up to 8648. The checker now confirms them without the search.
- 2026-12-23T08:37Z. Orbit integral for u not 0. A first version gave +2.49 at u = 0 (wrong radial derivative of the force). After the fix it gives -8.21. Proved |u| <= 2.5e-5 for the class.
- 2026-12-23T08:38Z. Fit of the exact-density data alone gives -7.8 to -8.0. It does not confirm -8.20, and the text now says so.
- $(date -u +%FT%H:%MZ). Changed the claim type to partial result in all files, moved the neutral-atom tension to claim 4, corrected the sentence on arXiv:2204.01030, added citations for the standard lemmas, reran the checker.
E
python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c "^CLAIM.*PASS" check_output.txt; grep -c "rejected as" check_output.txt; tail -1 check_output.txt
grep -n ';' README.md proof.md log.md sources.md; grep -rn -i "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]" . | head; rm -rf src/__pycache__; du -sh .; date -u
python3 -I /TOOLS/list_issues.py PC-90653 | tail -1;python3 -I /TOOLS/list_issues.py --comments 5020 | tail -1
````

### TOOL RESULT  2026-12-23T08:40:01

````
This turns out to be the optimal condition.
###### Theorem 1 (Representability of the one-particle density [ 116 ] ) .
Let $\rho\in L^{1}(\mathbb{R}^{d},\mathbb{R}_{+})$ be such that $\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})$ and $\int_{\mathbb{R}^{d}}\rho(\mathbf{r})\,\mathrm{d}\mathbf{r}=N\in\mathbb{N}$. Then there exists one normalized antisymmetric wavefunction $\Psi\in\bigwedge_{1}^{N}L^{2}(\mathbb{R}^{d}\times\mathbb{Z}_{q},\mathbb{C})$ of finite kinetic energy, $\int_{(\mathbb{R}^{d}\times\mathbb{Z}_{q})^{N}}|\nabla\Psi|^{2}<\inft
The proof of the theorem is much easier for $q\geqslant N$ where the antisymmetry can be put entirely in the spin variables. One can just take
$\Psi(\mathbf{X})=\prod_{j=1}^{N}\sqrt{\frac{\rho(\mathbf{r}_{j})}{N}}\;\frac{\det(\delta_{j}(\sigma_{k}))_{1\leqslant j,k\leqslant N}}{\sqrt{N!}}.$
When $q<N$ the proof in [ 116 ] , inspired of [ 129 , 79 ] , consists of taking a Slater determinant
It is useful to know that the infimum is attained in ( 9 ), as well as for the Levy-Lieb functional in ( 8 ).
###### Theorem 2 (Existence of optimal (pure and mixed) states [ 116 ] ) .
Let $\rho\in L^{1}(\mathbb{R}^{d},\mathbb{R}_{+})$ be such that $\int_{\mathbb{R}^{d}}\rho=N\in\mathbb{N}$ and $\sqrt{\rho}\in H^{1}(\mathbb{R}^{d})$. Then the infima in ( 8 ) and ( 9 ) are attained.
The proof uses the fact that a minimizing sequence $\Psi_{j}$ (resp. $\Gamma_{j}$) is necessarily compact in $L^{2}(\mathbb{R}^{d}\times\mathbb{Z}_{q},\mathbb{C})^{N}$ (resp. in the trace class), since the density is fixed, hence the sequence is tight.
103 False
exit 0
6
5
ALL PASS
240K	.
Wed Dec 23 08:39:59 UTC 2026
0 issue(s) name PC-90653
7 comment(s) on #5020
````

### TOOL CALL Bash  2026-12-23T08:40:07

````
command:
cd /WORK/out; sed -i 's/Six wrong inputs are/Five wrong inputs are/' README.md; sed -i 's/rejects six wrong inputs/rejects five wrong inputs/' summary.json; sed -i 's/T\/L moves by at most 0.04,/T\/L moves by at most 0.05,/' proof.md; sed -i 's/(the representability theorem and the theorem that the constrained infima are attained)/(Theorems 1 and 2)/' proof.md
python3 -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],r['checker_note'][-120:],r['result'].count('\\\\,'))"; grep -c "Five wrong" README.md; grep -c "at most 0.05" proof.md; grep -n "negative result\|refutation\|by a fit" *.md summary.json | cut -c1-160; ls
````

### TOOL RESULT  2026-12-23T08:40:07

````
[setup value] partial result s without a search, in about half a minute, and rejects five wrong inputs. It does not test the hypotheses (H0) to (H2). 0
1
1
log.md:7:- 2026-12-23T08:08Z. Prior-work search: 15 web queries, public issue search (0 issues). No source found with a trajectory term in exchange or a refutat
log.md:14:- 2026-12-23T08:35Z. Read the report. Main point: the refutation is conditional, so the work is a partial result.
summary.json:29:  "Open: the problem itself, a proof of the hypotheses, orbital sums for u not 0, and neutral atoms (21/10 suggested here, 27/10 conjectured and 
README.md
cert
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-23T08:40:14

I fixed or corrected all seven problems in the review. The result is still conditional, so it's now labelled a partial result. The updated checker passes all six claims and rejects all five wrong inputs.

1. **Overclaim (fatal):** the title, summary, proof and `summary.json` now say the formula depends on three unproved hypotheses, (H0) to (H2). They also say the problem itself isn't settled, and only claim 1 is listed as proved.
2. **Exact-density data:** the text now says these coefficients don't visibly approach −8.20. A fit to them alone gives −7.8 to −8.0 (standard errors 0.09 to 0.20), which argues against −5 (the 10/81 value) but doesn't confirm −8.20.
3. **Error bars:** 16.4/81 and its error are marked "estimated" wherever the error is quoted, including `summary.json`.
4. **Neutral atoms:** the conflict between 21/10 (suggested here) and 27/10 (published) now sits next to claim 4 as unresolved. The sentence on arXiv:2204.01030 is corrected.
5. **Citations:** Harriman is cited from its abstract page. Lieb (1983) is cited through the review arXiv:1912.10424, because I didn't open the original paper.
6. **Other members of the class:** I proved that every admissible u satisfies |u| ≤ 2.5e-5, so the whole class is very close to the Gaussian. The formula's value should shift by only about 1e-4, estimated from one family of perturbations. I ran no orbital sums for u ≠ 0.
7. **Large particle numbers:** the potentials for eight cases up to N = 8648 are now stored in `out/cert/`. The checker confirms them without rerunning the search, and the whole run takes about half a minute.

I kept [setup value] because the review says the result is new once these changes are made.

Done.

## USER  2026-12-23T08:48:50

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T08:48:55

````
command:
cd /WORK; date -u; ls -la --time-sort=yes review* out 2>/dev/null | head -30 || ls -lat; wc notes_review.md; head -c 16000 notes_review.md
````

### TOOL RESULT  2026-12-23T08:48:55

````
Wed Dec 23 08:48:55 UTC 2026
  48 1247 7328 notes_review.md
[setup line removed]
Closest earlier result: Le Doussal, Smith, Argaman, arXiv:2311.09013, Eq. (28) and Discussion (exact harmonic-trap exchange with a log term beyond the LDA, semiclassical explanation announced but not found in print). For the test itself: Perdew et al., arXiv:2610.07201, which argues for 10/81 and reports no computation at a scaled smooth density.
[setup line removed]

# Review report, PC-90653

## Summary

The submission does not settle the problem and says so. It gives (a) a complete proof of existence, finiteness and uniqueness for gapped projectors, plus the bound |u| <= 2.5e-5 on the class, (b) an orbit formula for the order-zeta exchange term that is conditional on three unproved hypotheses, and (c) orbital sums at the exact Gaussian density that give coefficients near -7.6 to -7.7 (in units where 10/81 is -5). I found no fatal problem. The checker passes when I run it. I found nothing public that is equal or stronger. The minor problems below should be fixed before release.

## What I checked, with my own numbers

1. Statement. Same model, same scaling, same pure-projector convention as the problem. The claim type "partial result" is right. The text says three times that the question is not settled.
2. Section 1 (Lemmas 1 to 4). Read line by line. Lemma 1 (Harriman-type orbitals, compactness with the domination |phi|^2 <= n), Lemma 2 (Cauchy-Schwarz and Hardy) and Lemma 3 (gap argument) are correct. Lemma 4: I recomputed the three bounds as 2.472e-5, 2.187e-4 and 1.318e-3. They match.
3. Section 2. I rederived the angular averages <A^2> = g^2/(3k^2), <B> = g^2/(4k^2) - Lap V/9 and the log coefficient Lap V/(18k). They match. I rederived the linear-edge value: finite part -1/24, so +3/2 in the units of the proof. It matches. The hypotheses (H0) to (H2) are stated and are not proved. I did not test them.
4. Section 3. With mpmath (60 digits) I integrated the stated functions alpha and beta myself. A_1 = 0.1365637296 (claimed 47/192 - 3 gamma/16 = 0.1365637295). B_1 = 0.0100343123 (claimed the same). M = 0.01388888886, that is 1/72 to 2e-9, and T/L = -5. I did not rederive alpha and beta from the orbit expansion.
5. Section 4. I checked that the log term of Eq. (28) of arXiv:2311.09013 equals L/(32 pi^3) with L = Vol ln M, given the factor 1/2 used in the submission. Both sides are 0.11785 M^(3/2) ln M / pi^2. The counting of edge, core and refocusing terms is heuristic, as the text says.
6. Section 5. The 10/81 term for the Gaussian is 0.110798 zeta by my own quadrature (claimed 0.1108). 16.4/81 gives 0.18171 zeta (claimed 0.182). L = 49.47 confirmed. I did not recompute the orbit integral T/L = -8.20 with independent code. The checker recomputes it at two resolutions (-8.212 and -8.192).
7. Section 6, the part that needs no hypothesis. I wrote an independent program (`ref/mycheck.py`): my own sine-basis kinetic matrix, orbitals from the stored potential, and exchange by Slater integrals with squared 3j symbols and Simpson quadrature. This is a different method from the Legendre-node reduction of the submission. Test: hydrogen 1s gives -0.3125000002.
   - N = 1086: gap 0.3969, coefficient -7.5927 (fine factor 9) and -7.5963 (factor 6). Submission: -7.592.
   - N = 3461: gap 0.3187, coefficient -7.7103 (factor 8). Submission: -7.707.
   - In both cases the filled orbitals are the N lowest among all angular momenta that I solved.
8. Checker. Run as `python3 -I verify.py` in a copy. Output ALL PASS and identical to `check_output.txt` character for character. The CLAIM lines are honest about what they test. Claim 5 is labelled as a value of the formula and not as a test of the hypotheses. Claims 2 to 4 test algebra of the formula and are not circular with Claim 6.
9. Novelty. No earlier issue and no accepted result on this problem. The proposal comments contain no proof or removal of the target. Four we
[... 3381 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:49:08

````
command:
cd /WORK; export OMP_NUM_THREADS=1; date -u
C=/PAPERS/2311.09013.txt; grep -n 'frac{1}{2}(F_{M}-G_{M})\|frac{1}{2}.*G_{' $C | cut -c1-400 | head -8
grep -h coef out/runs/scan_?.log | grep -o ' N [0-9]*' | sort -u -k2n | awk '{print $2}' > /tmp/want; wc -l < /tmp/want
for i in 0 1 2 3 4; do ( for c in $(seq $(python3 -c "print(round(5+.3*$i,1))") 1.5 24.8); do SAVE=out/cert timeout 60 python3 -I out/src/invert.py out/src 0 6.8 3 $c; done > /tmp/s$i.log 2>&1 ) & done; wait
for f in 25.1 25.4 25.7 26 ; do SAVE=out/cert python3 -I out/src/invert.py out/src 0 6.8 3 $f; done > /tmp/s5.log 2>&1
ls out/cert | tr -dc '0-9\n' | sort -n > /tmp/have; echo missing: $(comm -23 <(sort /tmp/want) <(sort /tmp/have)); echo extra: $(comm -13 <(sort /tmp/want) <(sort /tmp/have)); du -sh out/cert; date -u
grep -n "16\.4/81" out/*.md out/summary.json | cut -c1-330; grep -n "1e-9\|certified\|34\b\|-6\.06" out/README.md out/proof.md out/summary.json | cut -c1-260
````

### TOOL RESULT  2026-12-23T08:49:19

````
Wed Dec 23 08:49:08 UTC 2026
328:$M$ is related to $N$ by Eq. ( 6 ), and $E_{N}^{\left(1\right)}=\frac{1}{2}(F_{M}-G_{M})$.
1206:$E^{(1)}_{M}=\frac{1}{2}(F_{M}-G_{M})=\frac{1}{120}(M-1)M(M+1)(M+2)(3M+4)\,.$
34
[1]   Done                    ( for c in $(seq $(python3 -c "print(round(5+.3*$i,1))") 1.5 24.8);
do
    SAVE=out/cert timeout 60 python3 -I out/src/invert.py out/src 0 6.8 3 $c;
done > /tmp/s$i.log 2>&1 )
[3]   Done                    ( for c in $(seq $(python3 -c "print(round(5+.3*$i,1))") 1.5 24.8);
do
    SAVE=out/cert timeout 60 python3 -I out/src/invert.py out/src 0 6.8 3 $c;
done > /tmp/s$i.log 2>&1 )
[4]-  Done                    ( for c in $(seq $(python3 -c "print(round(5+.3*$i,1))") 1.5 24.8);
do
    SAVE=out/cert timeout 60 python3 -I out/src/invert.py out/src 0 6.8 3 $c;
done > /tmp/s$i.log 2>&1 )
[5]+  Done                    ( for c in $(seq $(python3 -c "print(round(5+.3*$i,1))") 1.5 24.8);
do
    SAVE=out/cert timeout 60 python3 -I out/src/invert.py out/src 0 6.8 3 $c;
done > /tmp/s$i.log 2>&1 )
[2]+  Done                    ( for c in $(seq $(python3 -c "print(round(5+.3*$i,1))") 1.5 24.8);
do
    SAVE=out/cert timeout 60 python3 -I out/src/invert.py out/src 0 6.8 3 $c;
done > /tmp/s$i.log 2>&1 )
missing: 2356
extra:
144K	out/cert
Wed Dec 23 08:49:19 UTC 2026
out/README.md:7:where X(t) is the classical orbit at the Fermi level in the potential -k^2/2 and the time integral is cut at t = 1/k^2. For u = 0 the formula equals the gradient term with coefficient 16.4/81 (estimated error 0.06/81), not 10/81. If the hypotheses hold, the 10/81 expansion fails for u = 0. (H2) is the sharp form 
out/proof.md:182:The extra contribution is about -0.071 zeta. In the form of the problem the coefficient is 16.4/81 (estimated error 0.06/81) for this density, not 10/81. Under the hypotheses the expansion fails for u = 0, a member of the class. No other universal coefficient works either: T/L is -5 in linear response, -8.20 for
out/summary.json:7: "result": "Conditional on three unproved semiclassical hypotheses (H0) to (H2), the order-zeta correction to LDA exchange is an integral over classical orbits at the Fermi level, $-(1/8\\pi^4)\\int d^3x k\\int d\\Omega\\int dt/(t^2|X(t)-x|)$ (finite part, cut at $t=1/k^2$, with $k=(3\\pi^2\\rho)^{1/3}$). For t
out/README.md:18:6. **Numerical evidence.** At the exact Gaussian density the coefficients are between -7.72 and -6.06 for the particle numbers computed (13 to 8648 per spin), none near -5. They do not visibly approach -8.20. A fit to them alone gives -7.8 to 
out/proof.md:188:This part does not use (H0), (H1), (H2). The radial problem is solved in a ball of radius 6.8 with a Dirichlet condition (the density there is below 1e-19 N). For closed-shell occupations, a radial potential was found by Newton iteration such 
out/proof.md:196:The coefficients lie between -7.72 and -6.06 for all kept particle numbers from N = 13 to 8648. None is near -5. From N = 2050 to 8648 they stay between -7.65 and -7.72 and **do not visibly approach -8.20**. A fit C + b N^(-1/3) to these data 
out/proof.md:200:**A different system.** To average the shell oscillations (size 0.1 to 0.3), the well V = -c^2 exp(-2r^2/3)/2 with all negative levels filled was used. Its density is only close to the Gaussian, with the same limit. Window means are -7.234 (c 
out/summary.json:13:  "Ivrii, arXiv:0708.3934, https://arxiv.org/abs/0708.3934, Theorem 2.19, Weyl term of the exchange integral with remainder",
````

### TOOL CALL Bash  2026-12-23T08:49:35

````
command:
cd /WORK; export OMP_NUM_THREADS=1
SAVE=out/cert python3 -I out/src/invert.py out/src 0 6.8 3 29.3 29 29.6 | cut -c1-200; ls out/cert | wc -l
python3 - <<'E'
p='out/verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
a=s.index("        E.append(exch(rf,hf,np.array([(S@o)@(S@o).T for o in g]))[0])\n    E=E[1]-(E[0]-E[1])/(1.5**4-1); K2")
s=s[:a]+s[a:].replace("        E.append(exch(rf,hf,np.array([(S@o)@(S@o).T for o in g]))[0])","        x_,den=exch(rf,hf,np.array([(S@o)@(S@o).T for o in g])); E.append(x_)",1)
r("    return N,(E-lda)/(U*L),res,Lu-H","""    # density error between the grid points, and the first-order bound int (k/pi)|dn| on its effect on the LDA energy
    tn=N*np.exp(-rf*rf)/np.pi**1.5; dn=abs(den-tn)*4*np.pi*rf**2*hf; kk=(6*np.pi**2*tn)**(1/3)
    return N,(E-lda)/(U*L),res,Lu-H,dn.sum()/N,(kk/np.pi*dn).sum()/(U*L)""")
a=s.index("S=[]\nfor c in (5.,"); b=s.index("W=[(cc,[well(c)")
s=s[:a]+r'''S=sorted(cert(f) for f in glob.glob('cert/*.json')); big=[q for q in S if q[0]>=1000]
print("   exact Gaussian density, stored potentials checked without a search (N, coefficient):")
for i in range(0,len(S),9): print("     "+" ".join("%d:%.3f"%q[:2] for q in S[i:i+9]))
print("   largest L1 density error per particle: %.0e at the grid points, %.1e between them for all N, %.1e for N >= 1000"%(max(q[2] for q in S),max(q[4] for q in S),max(q[4] for q in big)))
print("   first-order bound on the LDA effect of that error, in units of the coefficient: %.1e for all N, %.1e for N >= 1000. Smallest gap %.4f"%(max(q[5] for q in S),max(q[5] for q in big),min(q[3] for q in S)))
for lo in (13,100,1000):
    n_,y_=np.array([q[:2] for q in S if q[0]>=lo]).T; M_=np.c_[np.ones(len(n_)),n_**(-1/3)]; q_,rr_,_,_=np.linalg.lstsq(M_,y_,rcond=None)
    print("   fit C + b N^(-1/3) to these data, N >= %d (%d cases): C = %.2f, standard error %.2f"%(lo,len(n_),q_[0],np.sqrt(rr_[0]/(len(n_)-2)*np.linalg.inv(M_.T@M_)[0,0])))
'''+s[b:]
r("len(ce)==8 and len(S)>=14 and","len(S)==34 and S[0][0]==13 and S[-1][0]==8648 and max(q[4] for q in S)<1e-3 and")
r("all(s[1]<-6 and","all(-7.72<s[1]<-6.06 and")
open(p,'w').write(s)
E
cd out; (time python3 -I verify.py) > check_output.txt 2>&1; echo $?; sed -n '/CLAIM 5/,$p' check_output.txt | cut -c1-420
````

### TOOL RESULT  2026-12-23T08:50:11

````
2:-10705.19356 3:-10705.13599 A 0.0000 N 2356 lmax 20 n 190 it 7 resid/N 9.6e-12 gap 1.0123 Ex -10705.121818 LDA -10690.033418 coef -7.6912  dE/N -0.006404
   sec 1.4
A 0.0000 N 2317 gap -2.4846 skipped, occupation is not the ground state
   sec 1.2
A 0.0000 N 2447 gap -2.4828 skipped, occupation is not the ground state
   sec 1.3
34
0
CLAIM 5: PASS  value of the formula (not a test of the hypotheses), u=0: T/L = -8.212 and -8.192 at two resolutions, estimated coefficient 16.4/81. Order-zeta term -0.1815 zeta, the 10/81 term is -0.1108 zeta. Estimated shift for |u| <= 2.5e-5: 9e-05
   control rejected as it must be: T/L = -5 (the 10/81 expansion)
   exact Gaussian density, stored potentials checked without a search (N, coefficient):
     13:-6.541 21:-6.061 26:-6.887 38:-6.302 46:-6.917 62:-6.491 74:-7.069 95:-6.544 111:-7.213
     138:-6.678 192:-6.795 219:-7.310 292:-7.394 340:-6.921 379:-7.469 436:-7.003 481:-7.417 484:-7.456
     548:-7.076 605:-7.514 680:-7.080 744:-7.577 830:-7.138 1086:-7.592 1289:-7.644 1410:-7.225 1515:-7.645
     2050:-7.681 2356:-7.691 2691:-7.656 3063:-7.694 3461:-7.707 6882:-7.648 8648:-7.713
   largest L1 density error per particle: 6e-10 at the grid points, 4.0e-05 between them for all N, 6.8e-06 for N >= 1000
   first-order bound on the LDA effect of that error, in units of the coefficient: 8.1e-02 for all N, 4.5e-02 for N >= 1000. Smallest gap 0.0575
   fit C + b N^(-1/3) to these data, N >= 13 (34 cases): C = -7.84, standard error 0.09
   fit C + b N^(-1/3) to these data, N >= 100 (26 cases): C = -8.01, standard error 0.12
   fit C + b N^(-1/3) to these data, N >= 1000 (11 cases): C = -7.92, standard error 0.20
   window means of the Gaussian well (c, coefficient): 12:-7.234 22:-7.639 33:-7.840   1/c extrapolation -8.17
CLAIM 6: PASS  exact-density orbital sums: 34 particle numbers from 13 to 8648, all coefficients between -7.713 and -6.061, none near -5. Numerical evidence at finite N, not a limit. Trap test of the code 4.0e-06
   control rejected as it must be: coefficient -5 at the particle numbers computed
   control rejected as it must be: a stored potential changed by 1 percent
ALL PASS

real	0m31.858s
user	0m30.473s
sys	0m1.235s
````

### TOOL CALL Bash  2026-12-23T08:50:20

````
command:
cd /WORK/out; export OMP_NUM_THREADS=1
python3 - <<'E'
p='verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("(kk/np.pi*dn).sum()/(U*L)","(kk/np.pi*dn).sum()/(U*L),((6*np.pi**2*den)**(4/3)*4*np.pi*rf**2*hf).sum()/(8*np.pi**3)/(U*L)+lda/(U*L)")
r("Smallest gap %.4f\"%(","Actual change of the LDA energy: at most %.1e for all N, %.1e for N >= 1000. Smallest gap %.4f\"%(")
r("max(q[5] for q in big),min(","max(q[5] for q in big),max(abs(q[6]) for q in S),max(abs(q[6]) for q in big),min(")
open(p,'w').write(s)
E
python3 -I verify.py > check_output.txt 2>&1; echo $?; grep "first-order\|largest L1" check_output.txt; sed -n '184,202p' proof.md; grep -n "Eq. (28)" proof.md; grep -n "coefficient is\|coefficient 1" ../out/README.md | cut -c1-100
````

### TOOL RESULT  2026-12-23T08:50:52

````
0
   largest L1 density error per particle: 6e-10 at the grid points, 4.0e-05 between them for all N, 6.8e-06 for N >= 1000
   first-order bound on the LDA effect of that error, in units of the coefficient: 8.1e-02 for all N, 4.5e-02 for N >= 1000. Actual change of the LDA energy: at most 6.8e-05 for all N, 3.7e-05 for N >= 1000. Smallest gap 0.0575
**Other members.** By Lemma 4 the gradient integral L changes by less than 0.05 percent over the class. The integral (3) was also computed for u = d b(r), with b a smooth bump on (1/2,2) of maximum 1 and d = +-0.0025, +-0.005, +-0.02. T/L moves by at most 0.05, and the slope in d is below 5. At the largest admissible size |u| = 2.5e-5 this is a shift of about 1e-4, far below the estimated error 0.03. So, under the hypotheses, the same value -8.20 is expected for every member. This rests on one family of perturbations and is not a proof.

## 6. Orbital sums at the exact density (Claim 6)

This part does not use (H0), (H1), (H2). The radial problem is solved in a ball of radius 6.8 with a Dirichlet condition (the density there is below 1e-19 N). For closed-shell occupations, a radial potential was found by Newton iteration such that the N lowest orbitals of one spin have density N exp(-r^2)/pi^(3/2). The integrated density error is below 1e-9 N. Only cases where the filled orbitals are the N lowest with a positive gap were kept. By Lemma 3 the projector is then the unique kinetic minimizer for its density, so its exchange energy is E_x^min per spin, up to the density residual (at most 1e-9 N) and floating-point error. This is numerical evidence and not a certified enclosure. Exchange is computed by exact angular reduction and a radial double sum with the kink correction and an h^4 extrapolation. The code reproduces the closed formula for the trap to 4e-6 relative.

Coefficient (E_x - E_LDA)/(U L), where 10/81 means -5:

| N per spin | 95 | 292 | 481 | 1086 | 1289 | 2050 | 3461 | 6882 | 8648 |
|---|---|---|---|---|---|---|---|---|---|
| coefficient | -6.544 | -7.393 | -7.417 | -7.592 | -7.644 | -7.681 | -7.707 | -7.648 | -7.713 |

The coefficients lie between -7.72 and -6.06 for all kept particle numbers from N = 13 to 8648. None is near -5. From N = 2050 to 8648 they stay between -7.65 and -7.72 and **do not visibly approach -8.20**. A fit C + b N^(-1/3) to these data alone gives C = -7.84 (all 34 cases), -8.01 (N >= 100) and -7.92 (N >= 1000), with standard errors 0.09, 0.12 and 0.20. So the exact-density data argue against -5. They do not confirm -8.20.

The potentials for eight particle numbers from 1086 to 8648 are stored in `cert/`. The checker confirms occupation, gap, density residual and exchange energy from each stored potential with one eigenvalue problem per angular momentum, without the Newton search.

**A different system.** To average the shell oscillations (size 0.1 to 0.3), the well V = -c^2 exp(-2r^2/3)/2 with all negative levels filled was used. Its density is only close to the Gaussian, with the same limit. Window means are -7.234 (c = 12), -7.639 (22), -7.840 (33), -7.818 (35), -7.908 (47) and -7.915 (49). Fits C + b/c, C + b/c + d/c^2 and C + b/c + d ln(c)/c give C = -8.14, -8.18 and -8.21, with statistical errors 0.04, 0.10 and 0.17. This is consistent with T/L = -8.20, but it is a fit for a different system at finite N and it proves no limit.

## 7. What stays open
160:The total is **-9/2**. Eq. (28) of arXiv:2311.09013 has the exchange logarithm (1/2)(2/pi^2) 5 ln(6N) N^(1/2)/(30 sqrt 3) with N ~ M^3/6. This equals L/(32 pi^3), which is 9/2 in units U L. They agree.
7:where X(t) is the classical orbit at the Fermi level in the potential -k^2/2 and the time integral
````

## ASSISTANT  2026-12-23T08:50:57

The LDA energy changes by less than 1e-4 in coefficient units, so the conclusion stands. Updating the documents now.

### TOOL CALL Bash  2026-12-23T08:51:17

````
command:
cd /WORK/out
python3 - <<'E'
import json
def sub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
sub('proof.md',[
('The integrated density error is below 1e-9 N. Only','At the grid points the integrated density error is below 1e-9 N. Between the grid points, with the orbitals interpolated in the sine basis on a three times finer grid, the L1 error is larger: at most 4.1e-5 N for all cases and at most 6.9e-6 N for N >= 1000. Using the interpolated density in place of the Gaussian changes the LDA energy by less than 1e-4 in units of the coefficient. Only'),
('By Lemma 3 the projector is then the unique kinetic minimizer for its density, so its exchange energy is E_x^min per spin, up to the density residual (at most 1e-9 N) and floating-point error. This is numerical evidence and not a certified enclosure.','The state is an eigenprojector of a discretized operator in a ball, not of an operator on R^3, and its density is the Gaussian only up to the errors above. So Lemma 3 applies only approximately, and the exchange energy approximates E_x^min per spin. This is numerical evidence and not a certified enclosure.'),
('| N per spin | 95 | 292 |','The table shows selected values. The checker recomputes all 34 cases and prints them.\n\n| N per spin | 95 | 292 |'),
('| -6.544 | -7.393 |','| -6.544 | -7.394 |'),
('they stay between -7.65 and -7.72 and','they stay between -7.64 and -7.72 and'),
('The potentials for eight particle numbers from 1086 to 8648 are stored in `cert/`. The checker confirms occupation, gap, density residual and exchange energy from each','The potentials for all 34 particle numbers are stored in `cert/`. The checker confirms occupation, gap, density error, exchange energy and the three fits from the'),
('stored potential with one eigenvalue problem','stored potentials with one eigenvalue problem'),
('and -7.915 (49). Fits','and -7.915 (49). The checker recomputes the first three. The last three, and the fits that follow, come from the logs `runs/w*.log`. Fits'),
('N^(1/2)/(30 sqrt 3) with N ~ M^3/6.','N^(1/2)/(30 sqrt 3) with N ~ M^3/6. The factor 1/2 is the convention of that paper: the text before its Eq. (24) states E_N^(1) = (F_M - G_M)/2, so the exchange energy is -G/2.'),
('Either the asymptotic regime is not reached at Z = 120, or a logarithm is missed here, or the formula fails for atoms. This is not resolved.','Either the asymptotic regime is not reached at Z = 120, or a logarithm is missed here, or the formula fails for atoms. This is not resolved. It is a real sign that the formula or the counting may be incomplete.'),
('In the form of the problem the coefficient is 16.4/81 (estimated error 0.06/81) for this density, not 10/81. Under the hypotheses the expansion','In the form of the problem, and under the hypotheses, the coefficient is 16.4/81 (estimated error 0.06/81) for this density, not 10/81. Under the same hypotheses the expansion'),
])
sub('README.md',[
('For u = 0 the formula equals the gradient term with coefficient 16.4/81 (estimated error 0.06/81), not 10/81. If the hypotheses hold,','Under the hypotheses, for u = 0, this equals the gradient term with coefficient 16.4/81 (estimated error 0.06/81), not 10/81. If the hypotheses hold,'),
('while the published conjecture and fit support 27/10.','while the published conjecture and fit support 27/10. The formula or the counting may be incomplete.'),
('where 10/81 would be -5. The estimated','where 10/81 would be -5. No interval bound exists. The estimated'),
('6. **Numerical evidence.** At the exact Gaussian density the coefficients','6. **Numerical evidence, not a certified enclosure.** The states are eigenprojectors of a discretized operator in a ball of radius 6.8. Their density equals the Gaussian to 1e-9 N at the grid points and to 4.1e-5 N in L1 between them. For the 34 cases the coefficients'),
('Claim 6 is checked up to N = 8648 from the potentials stored in `cert/`, without rerunning the search.','Claim 6 is checked for all 34 particle numbers from the potentials stored in `cert/`, without rerunning the search. Only the window averages above c = 34 come from the run logs alone.'),
])
r=json.load(open('summary.json')); t=r['result']
a="For the Gaussian density (u = 0) it equals the gradient term with coefficient 16.4/81 (estimated error 0.06/81), so under these hypotheses the 10/81 expansion fails."
assert a in t
t=t.replace(a,"Under these hypotheses, for the Gaussian density (u = 0), it equals the gradient term with coefficient 16.4/81 (estimated error 0.06/81), and the 10/81 expansion fails.")
a="and they do not visibly approach 16.4/81."; assert a in t
t=t.replace(a,"and they do not visibly approach the value 16.4/81 that the formula predicts under the hypotheses. These sums are numerical evidence, not a certified enclosure.")
r['result']=t
r['checker_note']="verify.py recomputes the constants, the orbit integral at two resolutions and the orbital sums for all 34 particle numbers up to N = 8648 per spin from stored potentials, without a search, in about half a minute, and rejects five wrong inputs. It does not test the hypotheses (H0) to (H2)."
r['notes'].insert(5,"Density error of the orbital sums: below 1e-9 N at the grid points and at most 4.1e-5 N in L1 between them. The effect on the LDA energy is below 1e-4 in units where 10/81 is -5.")
json.dump(r,open('summary.json','w'),indent=1)
s=open('sources.md').read(); a="- arXiv:2311.09013, Eq. (28): exact trap exchange,"; assert a in s
open('sources.md','w').write(s.replace(a,"- arXiv:2311.09013, Eq. (28) and the relation E = (F - G)/2 stated before Eq. (24): exact trap exchange,"))
E
cat >> log.md <<E
- 2026-12-23T08:49Z. Second report read. No fatal problem. Stored potentials for all 34 particle numbers, so the checker covers every exact-density value quoted.
- 2026-12-23T08:52Z. Measured the density error between the grid points (at most 4.1e-5 N in L1). The LDA energy changes by less than 1e-4 in units of the coefficient.
- $(date -u +%FT%H:%MZ). Updated all files: density error, wording of the numerical evidence, source of the factor 1/2 for the trap, "under the hypotheses" next to every 16.4/81. Kept the status field of the result file because the required format has it.
E
sed -i 's/estimated coefficient %.1f\/81/estimated coefficient under the hypotheses %.1f\/81/' verify.py
rm -rf /tmp/vv; cp -r . /tmp/vv; (cd /tmp/vv && python3 -I verify.py) > /tmp/o.txt 2>&1; echo exit $?; cp /tmp/o.txt check_output.txt; grep -c '^CLAIM.*PASS' check_output.txt; tail -1 check_output.txt; rm -rf src/__pycache__
grep -n ';' README.md proof.md log.md sources.md; grep -c ';' summary.json; grep -rln "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]" .; grep -n "eight particle\|(all 34\|34 cases" README.md proof.md | cut -c1-90; du -sh .; date -u
python3 -I /TOOLS/list_issues.py PC-90653 | tail -1
````

### TOOL RESULT  2026-12-23T08:51:50

````
exit 0
6
ALL PASS
0
README.md:18:6. **Numerical evidence, not a certified enclosure.** The states are eigenpro
proof.md:192:The table shows selected values. The checker recomputes all 34 cases and prin
proof.md:198:The coefficients lie between -7.72 and -6.06 for all kept particle numbers fr
344K	.
Wed Dec 23 08:51:49 UTC 2026
0 issue(s) name PC-90653
````

### TOOL CALL Bash  2026-12-23T08:51:53

````
command:
cd /WORK/out; sed -i 's/2026-12-23T08:52Z\. Measured/2026-12-23T08:50Z. Measured/' log.md; tail -3 log.md | cut -c1-120; python3 -c "import json;r=json.load(open('summary.json'));print(r['setup field'],'|',r['claim'],'|',r['title'])"
````

### TOOL RESULT  2026-12-23T08:51:53

````
- 2026-12-23T08:49Z. Second report read. No fatal problem. Stored potentials for all 34 particle numbers, so the checker
- 2026-12-23T08:50Z. Measured the density error between the grid points (at most 4.1e-5 N in L1). The LDA energy changes
- 2026-12-23T08:51Z. Updated all files: density error, wording of the numerical evidence, source of the factor 1/2 for t
[setup value] | partial result | Conditional orbit formula for order-zeta exchange, with evidence against 10/81 for the Gaussian density
````

## ASSISTANT  2026-12-23T08:52:00

I fixed five of the review's eight points, and two are limits I can only state. [setup remark removed]

The updated checker passes all six claims and rejects all five wrong inputs.

1. **Density error:** the text now says the 1e-9 N figure holds only at the grid points. Between them the error is at most 4.1e-5 N, or 6.9e-6 N for N ≥ 1000. This changes the LDA energy by less than 1e-4, on the scale where 10/81 is −5.
2. **Approximate states:** the README claim list, the proof and `summary.json` now call the orbital sums numerical evidence, not a certified enclosure. The README and proof also say that Lemma 3 applies only approximately.
3. **Table and checker mismatch:** potentials for all 34 particle numbers are now stored, and the checker recomputes every exact-density value quoted. Only the window averages above c = 34, and the fits that use them, still come from the run logs; the proof says so.
4. **Conditional wording:** 16.4/81 now always appears with "under the hypotheses".
5. **Neutral atoms:** the conflict between 21/10 and 27/10 is still unresolved. The text now says it may mean the formula or the counting is incomplete.
6. **Factor 1/2 for the trap:** this is the paper's own convention, stated just before Eq. (24) of arXiv:2311.09013, and is now cited.
7. **−8.20 ± 0.03:** this is still an estimate, and the README now says no interval bound exists.

The overall status hasn't changed: this is a partial result. The formula depends on three unproved hypotheses, and the exact-density data argue against 10/81 without confirming −8.20.

Done.
