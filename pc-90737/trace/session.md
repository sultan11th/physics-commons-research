# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90737. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T22:56:59 to 2026-12-23T23:38:47.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T22:57:00

[Instruction text removed. It starts the work on PC-90737 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T22:57:02

````
command:
cd /WORK/PC-9005734; date -u; ls -la . input out 2>/dev/null; wc *.md; cat notes_plan.md; cat notes_statement.md | head -150
````

### TOOL RESULT  2026-12-23T22:57:02

````
Wed Dec 23 22:57:02 UTC 2026
.:
total 88
drwxrwxr-x   7 user user  4096 Dec 23 22:56 .
drwxrwxr-x 283 user user 12288 Dec 23 22:48 ..
-rw-rw-r--   1 user user  7530 Dec 23 22:46 notes_statement.md
drwxrwxr-x   7 user user  4096 Dec 23 22:53 dl
drwxrwxr-x   2 user user  4096 Dec 23 22:34 input
drwxrwxr-x   2 user user  4096 Dec 23 22:46 out
-rw-rw-r--   1 user user  6373 Dec 23 22:46 notes_plan.md
-rw-rw-r--   1 user user  5914 Dec 23 22:56 notes_literature.md
drwxrwxr-x   3 user user  4096 Dec 23 22:56 probe
drwxrwxr-x   2 user user  4096 Dec 23 22:54 runs

input:
total 48
drwxrwxr-x 2 user user  4096 Dec 23 22:34 .
drwxrwxr-x 7 user user  4096 Dec 23 22:56 ..
-rw-rw-r-- 1 user user     2 Dec 23 22:34 accepted_results.json
-rw-rw-r-- 1 user user  6689 Dec 23 22:34 problem.json
-rw-rw-r-- 1 user user  1787 Dec 23 22:34 proposal_comments.md
-rw-rw-r-- 1 user user 15319 Dec 23 22:34 proposal_issue.md
-rw-rw-r-- 1 user user    69 Dec 23 22:34 related_index.md
-rw-rw-r-- 1 user user     2 Dec 23 22:34 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 22:46 .
drwxrwxr-x 7 user user 4096 Dec 23 22:56 ..
-rw-rw-r-- 1 user user 1297 Dec 23 22:56 log.md
-rw-rw-r-- 1 user user 2055 Dec 23 22:56 sources.md
   79  1353  7530 notes_statement.md
   60  1084  6373 notes_plan.md
   54   950  5914 notes_literature.md
  333  5401 32036 total
[setup line removed]

## Main target
Theorem. For every mu in (-6,6) there are beta_0(mu) < infinity and c(mu) > 0 with liminf_{L to infinity} n_0(L,beta,mu) >= c(mu) for every beta >= beta_0(mu). The model is hard-core bosons with nearest-neighbour hopping on the periodic cubic torus, in the grand-canonical state. This is the whole Task (Milestone 4). It contains Milestones 1 and 3. Milestone 2 (ground states) should follow from the same estimates.

## What counts as settled
A complete proof for every mu in (-6,6), all large L (odd and even), and a constant uniform in beta >= beta_0(mu). The order is L to infinity first. The one computer-assisted part (a finite-dimensional inequality in rho, G, z, u) needs a certificate with outward rounding and an independent fast check. The grid evidence below is not that certificate.

## Routes
### Route A (preferred): two-copy infrared bound at positive temperature
1. Two-copy folding. On two copies the hopping splits into two entrywise nonnegative channels for every mu. Known at T=0 in 2D (Misaki, hexagonmath 2612.04243v2, unrefereed). The algebra is short, site-local and independent of dimension. Reprove it. Routine.
2. Opposite Peierls phases on the two channels give |Tr exp(-beta H_phase)| <= Tr exp(-beta H). The second variation gives an integrated infrared bound for the Gibbs state. Derived here, routine to write out.
3. Lower bound for the time integral by log-convexity, with an explicit 2/beta correction. Derived here, routine.
4. Sum rules, double commutator, two-sided bound on the nearest-neighbour density correlation, product trial state. Routine.
5. Passage L to infinity at fixed beta, then beta to infinity. The correction has the integrable singularity 1/(beta w_p) in three dimensions. The points where w_p = 0 are handled by a_p <= a_0. Sketched, routine but needs care.
6. The final inequality: with these constraints the non-condensed density is strictly below rho for every rho in (0,1/2]. OPEN, with strong numerical support. It needs a certifica
[... 11784 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:57:02

````
command:
cd /WORK/PC-9005734; cat notes_literature.md | head -120; python3 -I /TOOLS/list_issues.py PC-9005734 | head -40
````

### TOOL RESULT  2026-12-23T22:57:03

````
[setup line removed]
Closest earlier result: Misaki, Hexagon 2612.04243v2 (2D ground state, every filling, folding plus cubic infrared bound, Lemma "Cubic infrared bound"). In 3D at T > 0: Goel, Zenodo 25550277 v5, Corollary 8.1 (near saturation only).

Judgement call: the statement is not public, but the method mostly is. If the test were the method and not the statement, this would be PARTLY KNOWN. All 2026 sources below are unrefereed and I did not check their proofs.

## Target 1 (main): 3D, positive temperature, every mu in (-6,6)
Abstract statement: for the nearest-neighbour spin-1/2 XY ferromagnet on (Z/L)^3 in any uniform z field below saturation, the averaged transverse two-point function of the Gibbs state is bounded below, uniformly in large L and in beta >= beta_0(field).

Known parts of the range:
- mu = 0: Dyson, Lieb, Simon 1978 (as quoted in the proposal, not opened).
- 6 - mu_* < |mu| < 6, low T: Goel v5 (23 December 2026), Corollary 8.1, small unspecified mu_*. v5 is newer than the v2 the plan used. Its scope is unchanged (small filling).
- Small density, ground state and low T: Mishra and Senthilkumar, Zenodo 25267560 (record description only).

Near misses, none of which gives the target:
- `openai/math` family 271 (Heisenberg ferromagnet, d >= 3, low T). Section 1.4 of "Spontaneous magnetization in the quantum Heisenberg ferromagnet" has a hard-core boson consequence. It needs the full SU(2) symmetric point (extra nearest-neighbour attraction) and density 1/2. Not the XY model, no field. The plan missed this source and a release must cite it.
- `openai/math` family 267: continuum hard spheres, dilute. Not lattice.
- Goel, Hexagon 2612.04547: thermal Neel and pair order in d >= 3, half-filled Hubbard at strong coupling, no applied field. A method without reflection positivity, so a possible competitor.
- Misaki, Hexagon 2612.06659v1: 3D soft-core, U/t <= 2^-26. 2612.06186v1 (XXZ): square lattice, ground states. 2612.06586v1 (BKT): 2D, no condensation. 2612.06500v1: 3D and 4D random interchange, unweighted.

Verdict: CLEAR. The middle band of mu is open in everything I found.

## Target 2 (fallback, Milestone 2): 3D ground states, every mu in (-6,6)
Abstract statement: the same bound for the beta to infinity limit at fixed L, then L to infinity.
- Not found as a stated theorem. The 2D version is Misaki's theorem.
- It is the most exposed target: same method, one dimension up, where the infrared sums are easier. It would read as an extension.
- Is it a corollary of the 2D theorem by adding couplings between layers? I found no such inequality. A small numerical test (`probe/mono.py`, random couplings on 3 to 5 sites) gives negative derivatives of a bond correlation in another coupling, at mu = 0 and mu != 0. So the general monotonicity fails. This does not exclude a special argument for uniform layers.
Verdict: open, weaker value. Not worth doing alone.

## Target 3 (method): infrared bound for Gibbs states at any field, without reflection positivity
Abstract statement: if two copies of H split into two entrywise nonnegative channels, opposite phases cannot raise the trace, and the second variation bounds avg sin^2(p) times the time integral of g_p h_p.
- Plan steps 1 and 2 are largely PUBLIC. D'Ambrosio, Hexagon 2612.05908v2 (22 December 2026), Section "A trace comparison for two copies", does the fold, the signs, the trace comparison and the second variation (Duhamel form) for Gibbs states, on general graphs, any dimension, hard and soft bosons. It credits Misaki.
- It uses them for "condensation implies superfluid stiffness" and assumes condensation. It says its bounds "do not establish a phase diagram".
- The T = 0 cubic infrared bound is Misaki's (`infrared.tex`, lines 80 to 146).
- Not found: the momentum-space bound with constant G/2 at positive temperature, the log-convexity step with the 2/beta correction, and the 3D closing inequality.
Verdict: PARTLY KNOWN. Do not claim the thermal two-copy comparison as new.

## Route B 
[... 1940 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:57:06

````
command:
cd /WORK/PC-9005734; sed -n 1,200p input/proposal_issue.md | cut -c1-1800; cat input/proposal_comments.md | head -30; cat out/log.md out/sources.md; ls -R dl | head -60
````

### TOOL RESULT  2026-12-23T22:57:06

````
# [New problem] Bose–Einstein condensation of three-dimensional hard-core lattice bosons away from half filling at positive temperature (the spin-1/2 XY model in a longitudinal field)

### Field
Mathematical physics; quantum statistical mechanics of lattice bosons and quantum magnets (hard-core Bose gas, spin-1/2 XY model, Bose–Einstein condensation, reflection positivity)

### Statement

**Model.** For an integer $`L \ge 3`$ let $`\Lambda_L = (\mathbb{Z}/L\mathbb{Z})^3`$ be the periodic simple-cubic torus, with its $`3L^3`$ unordered nearest-neighbour edges $`\{x,y\}`$. On $`\mathcal{H}_L = (\mathbb{C}^2)^{\otimes L^3}`$ let $`b_x = S_x^-`$, $`b_x^\dagger = S_x^+`$ and $`n_x = b_x^\dagger b_x = S_x^z + \tfrac12 \in \{0,1\}`$ (hard-core bosons: operators at different sites commute, $`b_x^2 = 0`$, $`b_x b_x^\dagger + b_x^\dagger b_x = 1`$). For $`\mu \in \mathbb{R}`$,

```math
H_{L,\mu} = -\sum_{\{x,y\}} \bigl(b_x^\dagger b_y + b_y^\dagger b_x\bigr) - \mu \sum_{x \in \Lambda_L} n_x
= -2\sum_{\{x,y\}} \bigl(S_x^x S_y^x + S_x^y S_y^y\bigr) - \mu \sum_{x} S_x^z - \tfrac{\mu}{2} L^3 .
```

The hopping band is $`-2(\cos k_1 + \cos k_2 + \cos k_3) \in [-6, 6]`$, so the filling is strictly between 0 and 1 exactly for $`\mu \in (-6, 6)`$. For $`\beta \in (0,\infty)`$ let $`\langle A \rangle_{L,\beta,\mu} = \mathrm{Tr}(A\, e^{-\beta H_{L,\mu}})/\mathrm{Tr}(e^{-\beta H_{L,\mu}})`$ be the grand-canonical Gibbs state, and define the condensate density (the occupation of the zero-momentum mode per site)

```math
n_0(L,\beta,\mu) = \frac{1}{L^6} \sum_{x,y \in \Lambda_L} \langle b_x^\dagger b_y \rangle_{L,\beta,\mu} = \frac{1}{L^6} \sum_{x,y \in \Lambda_L} \langle S_x^+ S_y^- \rangle_{L,\beta,\mu} .
```

Every term is nonnegative, because $`e^{-\beta H_{L,\mu}}`$ and $`b_x^\dagger b_y`$ have nonnegative matrix elements in the occupation basis. The diagonal terms contribute $`\rho/L^3 \to 0`$, with $`\rho`$ the density. The particle–hole map $`b_x \leftrightarrow b_x^\dagger`$ sends $`\mu`$ to $`-\mu`$ and leaves the off-diagonal terms unchanged, so the cases $`\mu`$ and $`-\mu`$ below are equivalent.

**Task.** Prove that for every $`\mu \in (-6, 6)`$ there are $`\beta_0(\mu) < \infty`$ and $`c(\mu) > 0`$ such that

```math
\liminf_{L \to \infty} n_0(L,\beta,\mu) \ \ge\ c(\mu) \qquad \text{for every } \beta \ge \beta_0(\mu).
```

Equivalently, $`\liminf_{\beta\to\infty} \liminf_{L\to\infty} n_0(L,\beta,\mu) > 0`$ for every $`\mu \in (-6,6)`$. A disproof is the exact negation: one $`\mu \in (-6,6)`$ with $`\liminf_{\beta\to\infty} \liminf_{L\to\infty} n_0(L,\beta,\mu) = 0`$. For $`\mu = 0`$ (half filling), along even $`L`$, this is the theorem of Dyson, Lieb and Simon [1, Theorem 5.2], whose infrared-bound argument controls this zero-mode quantity (our reading). The formalization (periodic tori, grand-canonical state, the zero-mode density, $`L \to \infty`$ before $`\beta \to \infty`$, a bound uniform in large $`\beta`$) is ours.

**Source of the problem.** Fernández, Fröhlich and Ueltschi [2, Section 1, p. 2], on the hard-core Bose gas, which "is equivalent to the xy model with spin 1/2 in a magnetic field proportional to µ": "The presence of a Bose condensate has been rigorously established for µ = 0 (the line of hole-particle symmetry). See [7] for a proof valid at low temperatures in three dimensions, and [14] for an analysis of the ground state in two dimensions. The proofs exploit reflection positivity and infrared bounds, a method that was originally introduced for the classical Heisenberg model in [11]. At present, there are no rigorous results about the presence of a condensate for µ ≠ 0, or for finite U." (Their [7] is [1] below.) Lieb, Seiringer, Solovej and Yngvason [3, Section 11.1, p. 141 of the arXiv version], on hard-core bosons at half filling: "For this, however, the hard core and half-filling conditions are essential because they imply a particle-hole symmetry that is crucial for the proofs to work. Naturally, BEC is expecte
[... 16929 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:57:07

````
command:
cd /WORK/PC-9005734; cat probe/dual3d.py; wc -l probe/*.py; cat runs/dual3d.log | head -40; cat runs/refine.log | head -40; nproc; uptime; ls /TOOLS/python3; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-23T22:57:08

````
# Upper bound on non-condensed density in 3D, T->0 limit of the Gibbs constraints, t=1, u=-mu>=0, rho<=1/2, D=1-2rho
# avg (1-gamma)a = rho-G ; avg eps = 6G-u rho (eps>=0) ; avg w a^2c^2/(aM+D eps) <= 3G/4 ; M=12G+uD-6 z gamma
# dual: avg_p sup_{a,eps}[a-k(1-g)a-lam*B-eta*eps] + k(rho-G)+lam*3G/4+eta(6G-u rho). Want < rho.
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
N=20
x=(np.arange(N)+.5)*np.pi/N; i,j,k=np.meshgrid(range(N),range(N),range(N),indexing='ij'); m=(i<=j)&(j<=k)
i,j,k=i[m],j[m],k[m]; mult=np.where((i==j)&(j==k),1,np.where((i==j)|(j==k),3,6))/N**3
W=np.sin(x[i])**2+np.sin(x[j])**2+np.sin(x[k])**2; g=(np.cos(x[i])+np.cos(x[j])+np.cos(x[k]))/3
A=np.concatenate([[0],np.geomspace(1e-4,60,110)])[None,:,None]; T=np.concatenate([[0],np.geomspace(1e-3,1,16)])[None,None,:]
def bound(rho,G,z,u):
    D=1-2*rho; M=np.maximum(12*G+u*D-6*z*g,1e-9)[:,None,None]; eps=T*M; c=A+D
    B=W[:,None,None]*A**2*c**2/np.maximum(A*M+D*eps,1e-12)
    def F(v):
        kk,lam,eta=v[0],np.exp(v[1]),np.exp(v[2])
        s=(A*(1-kk*(1-g[:,None,None]))-lam*B-eta*eps).max(axis=(1,2))
        return (mult*s).sum()+kk*(rho-G)+lam*.75*G+eta*(6*G-u*rho)
    best=min((minimize(F,v0,method='Nelder-Mead',options=dict(maxiter=90,xatol=1e-3,fatol=1e-6)) for v0 in ([1.,0.,-1.],)),key=lambda r:r.fun)
    return best.fun,best.x
def job(rho):
    out=[]
    Gcap=min(rho,.28868)
    for u in np.linspace(max(0,6-24*rho),6,9):
        lo=max(rho*(1-rho),((6-u)**2/24+u*rho)/6)
        if lo>Gcap+1e-12: continue
        for G in np.linspace(lo,Gcap,3):
            for z in ((1-2*rho)**2-4*G*G,min(1,(1-2*rho)**2+4*G*G)):
                if 12*G+u*(1-2*rho)-6*z<-1e-9: z=(12*G+u*(1-2*rho))/6
                f,v=bound(rho,G,z,u); out.append((f/rho,u,G,z,*v))
    return rho,max(out),len(out)
if __name__=='__main__':
    with Pool(5) as p:
        for rho,w,n in p.imap(job,[.5,.45,.4,.35,.3,.25,.2,.15,.1,.06,.03,.01]):
            print('rho %.2f worst noncondensed/rho <= %.4f at u=%.3f G=%.4f z=%.3f duals k=%.2f loglam=%.2f logeta=%.2f (n=%d)'%(rho,*w,n),flush=True)
  31 probe/chain_check.py
  35 probe/dual3d.py
  35 probe/ir_check.py
  19 probe/moment_check.py
  25 probe/mono.py
  19 probe/refine.py
 164 total
rho 0.50 worst noncondensed/rho <= 0.9217 at u=0.000 G=0.2500 z=-0.250 duals k=0.99 loglam=-0.97 logeta=-1685.73 (n=24)
rho 0.45 worst noncondensed/rho <= 0.9020 at u=0.750 G=0.2477 z=-0.235 duals k=1.10 loglam=-1.09 logeta=-8.77 (n=30)
rho 0.40 worst noncondensed/rho <= 0.8782 at u=1.500 G=0.2406 z=-0.192 duals k=1.18 loglam=-1.14 logeta=-10.30 (n=36)
rho 0.35 worst noncondensed/rho <= 0.8459 at u=2.250 G=0.2289 z=-0.120 duals k=1.24 loglam=-1.19 logeta=-5.68 (n=42)
/WORK/PC-9005734/probe/dual3d.py:16: RuntimeWarning: overflow encountered in exp
  kk,lam,eta=v[0],np.exp(v[1]),np.exp(v[2])
/WORK/PC-9005734/probe/dual3d.py:17: RuntimeWarning: invalid value encountered in multiply
  s=(A*(1-kk*(1-g[:,None,None]))-lam*B-eta*eps).max(axis=(1,2))
/WORK/PC-9005734/probe/dual3d.py:18: RuntimeWarning: invalid value encountered in scalar multiply
  return (mult*s).sum()+kk*(rho-G)+lam*.75*G+eta*(6*G-u*rho)
/WORK/PC-9005734/probe/dual3d.py:17: RuntimeWarning: overflow encountered in multiply
  s=(A*(1-kk*(1-g[:,None,None]))-lam*B-eta*eps).max(axis=(1,2))
rho 0.30 worst noncondensed/rho <= 0.8124 at u=2.250 G=0.2102 z=-0.017 duals k=1.40 loglam=-1.40 logeta=-31.94 (n=48)
rho 0.25 worst noncondensed/rho <= 0.7712 at u=3.000 G=0.1875 z=0.109 duals k=1.47 loglam=-1.29 logeta=-4.36 (n=54)
/WORK/PC-9005734/probe/dual3d.py:16: RuntimeWarning: overflow encountered in exp
  kk,lam,eta=v[0],np.exp(v[1]),np.exp(v[2])
/WORK/PC-9005734/probe/dual3d.py:17: RuntimeWarning: invalid value encountered in multiply
  s=(A*(1-kk*(1-g[:,None,None]))-lam*B-eta*eps).max(axis=(1,2))
/WORK/PC-9005734/probe/dual3d.py:18: RuntimeWarning: invalid value encountered in scalar mul
[... 2998 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:58:45

````
command:
cd /WORK/PC-9005734; mkdir -p out/src out/runs work; cat > notes.md <<'E'
# Notes
- 2026-12-23 23:05. KEY SIMPLIFICATION: drop eps completely: eps^- <= M gives aM+D eps <= cM so B >= w a^2 (a+D)/M. Then only (rho,G) stay.
  With G = rho(1-rho)+delta the trial-state bound becomes (u-6D)^2 <= 144 delta, so M <= 6D^2(1-gamma)+12G+12 D sqrt(delta)+24G^2|gamma|.
  Small rho closes without eps: kappa=k/rho, F/rho -> k + 3lambda/4 + O(sqrt rho).
- k>=0 automatic (f=g h convex and symmetric on [0,beta]). eps^+>=0 since h(beta)=a<=c=h(0).
- Compactness: contradiction along beta_j->inf, L_j->inf with n_0->0, then one dual inequality at the limit point (rho,G).
E
cat > work/scan.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
N=40
x=(np.arange(N)+.5)*np.pi/N; i,j,k=np.meshgrid(range(N),range(N),range(N),indexing='ij'); m=(i<=j)&(j<=k)
i,j,k=i[m],j[m],k[m]; mult=np.where((i==j)&(j==k),1,np.where((i==j)|(j==k),3,6))/N**3
W=np.sin(x[i])**2+np.sin(x[j])**2+np.sin(x[k])**2; g=(np.cos(x[i])+np.cos(x[j])+np.cos(x[k]))/3
def F(ka,la,rho,de):
    D=1-2*rho; G=rho*(1-rho)+de
    M=6*D*D*(1-g)+12*G+12*D*np.sqrt(de)+24*G*G*abs(g)
    th=np.maximum(1-ka*(1-g),0); r=la*W/M
    a=(-D+np.sqrt(D*D+3*th/r))/3
    s=th*a-r*a*a*(a+D)
    return ((mult*s).sum()+ka*(rho-G)+.75*la*G)/rho
for rho in [.5,.45,.4,.35,.3,.25,.2,.15,.1,.05,.02,.01,.001]:
    out=[]
    for f in [0,.001,.01,.05,.1,.2,.3,.5,.8,1]:
        de=f*rho**2
        r=min((minimize(lambda v:F(np.exp(v[0]),np.exp(v[1]),rho,de),v0,method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-7)) for v0 in ([np.log(.4/rho),-.9],[np.log(.2/rho),-1.5])),key=lambda r:r.fun)
        out.append('%.3f(%.2f,%.2f)'%(r.fun,np.exp(r.x[0])*rho,np.exp(r.x[1])))
    print(rho,' '.join(out),flush=True)
E
/TOOLS/python3 -I work/scan.py
````

### TOOL RESULT  2026-12-23T22:58:49

````
/WORK/PC-9005734/work/scan.py:18: RuntimeWarning: overflow encountered in exp
  r=min((minimize(lambda v:F(np.exp(v[0]),np.exp(v[1]),rho,de),v0,method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-7)) for v0 in ([np.log(.4/rho),-.9],[np.log(.2/rho),-1.5])),key=lambda r:r.fun)
/WORK/PC-9005734/work/scan.py:13: RuntimeWarning: invalid value encountered in scalar multiply
  return ((mult*s).sum()+ka*(rho-G)+.75*la*G)/rho
/WORK/PC-9005734/work/scan.py:10: RuntimeWarning: overflow encountered in multiply
  th=np.maximum(1-ka*(1-g),0); r=la*W/M
/WORK/PC-9005734/work/scan.py:11: RuntimeWarning: invalid value encountered in divide
  a=(-D+np.sqrt(D*D+3*th/r))/3
0.5 0.922(0.49,0.38) 0.922(0.50,0.38) 0.921(0.50,0.38) 0.913(0.52,0.36) 0.901(0.54,0.33) 0.871(0.59,0.30) 0.834(0.64,0.27) 0.740(0.73,0.22) 0.525(1.15,0.15) 0.000(2845975769460857169695419054567371469288655104400971355499440699911214808297392110061479337485069285402395053445599235297387233073028174660932226889824579320104539270269835300565538201632939471074354461444542893246826334965890783555213500791724236790932810568305614187307939222916781976790017167589376.00,0.00)
/PYTHON/lib/python3.12/site-packages/scipy/optimize/_optimize.py:870: RuntimeWarning: invalid value encountered in subtract
  np.max(np.abs(fsim[0] - fsim[1:])) <= fatol):
/WORK/PC-9005734/work/scan.py:19: RuntimeWarning: overflow encountered in exp
  out.append('%.3f(%.2f,%.2f)'%(r.fun,np.exp(r.x[0])*rho,np.exp(r.x[1])))
0.45 0.902(0.49,0.35) 0.903(0.49,0.34) 0.902(0.49,0.34) 0.894(0.51,0.33) 0.882(0.53,0.31) 0.851(0.57,0.28) 0.814(0.61,0.26) 0.723(0.69,0.22) 0.513(1.11,0.14) -inf(inf,0.00)
0.4 0.878(0.47,0.31) 0.879(0.47,0.31) 0.879(0.48,0.31) 0.871(0.49,0.30) 0.859(0.51,0.29) 0.828(0.54,0.27) 0.792(0.57,0.25) 0.705(0.66,0.21) 0.500(1.07,0.14) 0.000(437100398322822730886995735656953376634359976858719347137226330944724607357894294809364241463246873186092692437007141819547740640345068987120354697252338548073738562113820470420254155430212884649995715185359673314548645888.00,0.00)
0.35 0.849(0.45,0.29) 0.850(0.45,0.29) 0.850(0.45,0.29) 0.844(0.46,0.28) 0.832(0.48,0.27) 0.803(0.50,0.26) 0.769(0.53,0.25) 0.685(0.62,0.21) 0.485(1.03,0.14) 0.000(402201065990917867435569332397776498944326496466526424116482705169211155491679998484093448442342750323566092313789015561670172992626632468166447326978098025824966802224778562492186545851604938682443381103615595762480301212813617993993948699666139832123392.00,0.00)
0.3 0.815(0.42,0.27) 0.817(0.42,0.27) 0.818(0.42,0.27) 0.813(0.43,0.27) 0.802(0.44,0.26) 0.775(0.46,0.25) 0.743(0.49,0.24) 0.662(0.59,0.20) 0.469(0.99,0.13) 0.000(616545260497779855598658527218724545864608991131886662312519159504797100061720412867966296432618635638788520488432766075217445332952955347522678479364116554007146744729804727209639201042170066327681988401529141772867655977179633246770950246214931193746963737731770557136896.00,0.00)
0.25 0.779(0.38,0.26) 0.781(0.38,0.26) 0.783(0.38,0.26) 0.780(0.39,0.26) 0.770(0.40,0.25) 0.746(0.43,0.24) 0.715(0.46,0.23) 0.637(0.55,0.19) 0.451(0.94,0.13) 0.000(940252774069899644132775650311150813670299705428469720978130964832101816028196402963709038927992776130864013622758856596635161508162068548224387806906836201727120482662207044847336162737307224538709872012053994204469133312.00,0.00)
0.2 0.741(0.34,0.25) 0.743(0.34,0.25) 0.746(0.34,0.25) 0.743(0.36,0.24) 0.735(0.37,0.24) 0.711(0.39,0.23) 0.682(0.43,0.21) 0.607(0.52,0.18) 0.430(0.88,0.12) -inf(inf,0.00)
0.15 0.696(0.31,0.23) 0.698(0.31,0.23) 0.701(0.31,0.23) 0.699(0.32,0.22) 0.691(0.34,0.22) 0.669(0.36,0.21) 0.642(0.39,0.20) 0.571(0.48,0.17) 0.404(0.82,0.11) 0.000(1678094720507356657335138500953427152683572078102567836308607983142010709134574245261355696407379547979235266269511429651369608199430826274058488034766103119967116430219477350925435893597481383091794982138677447507474259712779210353352346003856193859470654170365582143495691938815243232535452358911417384
[... 2691 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:01:01

````
command:
cd /WORK/PC-9005734; cat >> notes.md <<'E'
- 23:20 Finite beta made explicit: a^2(a+D)/(M+2a tau) is a parallel sum, so sup_a[theta a - lam w B] <= s_0(p) + tau theta^2/(2 lam w), tau=1/beta.
  Final inequality for all L, beta: n_0*Theta(kappa) >= rho - F, F = avg_{w>0} s_0 + kappa(rho^2-dh+tau log2/6) + (3/4)lam G + (tau/(2lam)) avg theta_+^2/w,
  dh = G-rho(1-rho)+tau log2/6 in [0, rho^2+tau log2/6], Theta = 1+3(1-2k/3)_+ +3(1-4k/3)_+ +(1-2k)_+ (corners, a_q<=a_0).
  Condition beta rho^2 >= 1/t gives beta_0 = C/(6-|mu|)^2 explicit. rho >= (6-u)/24 - tau log2/(6-u).
  Small rho (<=1/200) analytic with kappa=1/(4rho), lam=1/4. Certificate on [1/200,1/2] x f=dh/rho^2.
E
cat > work/scan2.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
N=40; t=float(sys.argv[1])
x=(np.arange(N)+.5)*np.pi/N; i,j,k=np.meshgrid(range(N),range(N),range(N),indexing='ij'); m=(i<=j)&(j<=k)
i,j,k=i[m],j[m],k[m]; mult=np.where((i==j)&(j==k),1,np.where((i==j)|(j==k),3,6))/N**3
W=np.sin(x[i])**2+np.sin(x[j])**2+np.sin(x[k])**2; g=(np.cos(x[i])+np.cos(x[j])+np.cos(x[k]))/3
def F(ka,la,rho,f):
    de=f*rho*rho; D=1-2*rho; G=rho*(1-rho)+de
    M=6*D*D*(1-g)+12*G+12*D*np.sqrt(de)+24*G*G*abs(g)
    th=np.maximum(1-ka*(1-g),0); r=la*W/M
    a=(-D+np.sqrt(D*D+3*th/r))/3
    s=th*a-r*a*a*(a+D); tau=t*rho*rho
    return ((mult*(s+tau*th**2/(2*la*W))).sum()+ka*(rho*rho-de+tau*np.log(2)/6)+.75*la*G)/rho
Th=lambda k:1+3*max(0,1-2*k/3)+3*max(0,1-4*k/3)+max(0,1-2*k)
for rho in [.5,.49,.45,.4,.3,.2,.1]:
    out=[]
    for f in [0,.02,.1,.3]:
        ob=lambda v:-(1-F(np.exp(v[0]),np.exp(v[1]),rho,f))/Th(np.exp(v[0]))
        r=minimize(ob,[np.log(.5/rho),-1.],method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-7))
        ka,la=np.exp(r.x); out.append('c %.4f F %.3f (k%.3f,l%.3f)'%(-r.fun,F(ka,la,rho,f),ka,la))
    print(rho,' | '.join(out),flush=True)
E
for t in 0 .05 .1 .2; do echo t=$t; python3 -I work/scan2.py $t; done
````

### TOOL RESULT  2026-12-23T23:01:04

````
t=0
0.5 c 0.0402 F 0.926 (k1.083,l0.342) | c 0.0431 F 0.923 (k1.111,l0.330) | c 0.0589 F 0.910 (k1.238,l0.285) | c 0.1487 F 0.851 (k1.500,l0.223)
0.49 c 0.0430 F 0.923 (k1.109,l0.333) | c 0.0460 F 0.921 (k1.138,l0.322) | c 0.0627 F 0.908 (k1.269,l0.278) | c 0.1547 F 0.845 (k1.500,l0.224)
0.45 c 0.0576 F 0.911 (k1.231,l0.295) | c 0.0606 F 0.911 (k1.263,l0.287) | c 0.0830 F 0.903 (k1.418,l0.250) | c 0.1782 F 0.822 (k1.500,l0.230)
0.4 c 0.0875 F 0.902 (k1.441,l0.250) | c 0.0918 F 0.905 (k1.482,l0.245) | c 0.1227 F 0.877 (k1.500,l0.242) | c 0.2060 F 0.794 (k1.500,l0.238)
0.3 c 0.1805 F 0.819 (k1.500,l0.251) | c 0.1797 F 0.820 (k1.500,l0.255) | c 0.1974 F 0.803 (k1.500,l0.258) | c 0.2566 F 0.743 (k1.639,l0.238)
0.2 c 0.2591 F 0.741 (k1.703,l0.245) | c 0.2542 F 0.746 (k1.738,l0.246) | c 0.2654 F 0.735 (k1.837,l0.239) | c 0.3181 F 0.682 (k2.130,l0.214)
0.1 c 0.3615 F 0.638 (k2.758,l0.201) | c 0.3557 F 0.644 (k2.822,l0.203) | c 0.3646 F 0.635 (k3.001,l0.198) | c 0.4104 F 0.590 (k3.520,l0.180)
t=.05
0.5 c 0.0366 F 0.932 (k1.072,l0.353) | c 0.0394 F 0.929 (k1.099,l0.341) | c 0.0544 F 0.915 (k1.221,l0.296) | c 0.1407 F 0.859 (k1.500,l0.228)
0.49 c 0.0394 F 0.929 (k1.097,l0.343) | c 0.0421 F 0.926 (k1.125,l0.332) | c 0.0580 F 0.913 (k1.252,l0.288) | c 0.1469 F 0.853 (k1.500,l0.229)
0.45 c 0.0535 F 0.916 (k1.217,l0.304) | c 0.0564 F 0.915 (k1.247,l0.296) | c 0.0774 F 0.906 (k1.394,l0.259) | c 0.1712 F 0.829 (k1.500,l0.234)
0.4 c 0.0823 F 0.904 (k1.419,l0.258) | c 0.0861 F 0.906 (k1.456,l0.253) | c 0.1165 F 0.883 (k1.500,l0.246) | c 0.1998 F 0.800 (k1.500,l0.234)
0.3 c 0.1760 F 0.824 (k1.500,l0.254) | c 0.1752 F 0.825 (k1.500,l0.258) | c 0.1929 F 0.807 (k1.500,l0.260) | c 0.2518 F 0.748 (k1.633,l0.240)
0.2 c 0.2559 F 0.744 (k1.699,l0.247) | c 0.2510 F 0.749 (k1.733,l0.248) | c 0.2622 F 0.738 (k1.831,l0.241) | c 0.3145 F 0.686 (k2.121,l0.216)
0.1 c 0.3594 F 0.641 (k2.749,l0.202) | c 0.3536 F 0.646 (k2.813,l0.204) | c 0.3624 F 0.638 (k2.991,l0.199) | c 0.4078 F 0.592 (k3.503,l0.181)
t=.1
0.5 c 0.0330 F 0.938 (k1.061,l0.363) | c 0.0357 F 0.935 (k1.087,l0.351) | c 0.0499 F 0.921 (k1.205,l0.306) | c 0.1328 F 0.867 (k1.500,l0.233)
0.49 c 0.0358 F 0.935 (k1.086,l0.353) | c 0.0384 F 0.932 (k1.113,l0.342) | c 0.0535 F 0.918 (k1.235,l0.298) | c 0.1392 F 0.861 (k1.500,l0.234)
0.45 c 0.0496 F 0.921 (k1.202,l0.313) | c 0.0522 F 0.920 (k1.232,l0.305) | c 0.0720 F 0.910 (k1.373,l0.268) | c 0.1642 F 0.836 (k1.500,l0.238)
0.4 c 0.0773 F 0.907 (k1.397,l0.266) | c 0.0808 F 0.908 (k1.432,l0.261) | c 0.1104 F 0.890 (k1.500,l0.249) | c 0.1937 F 0.806 (k1.500,l0.244)
0.3 c 0.1715 F 0.829 (k1.500,l0.256) | c 0.1707 F 0.829 (k1.500,l0.260) | c 0.1884 F 0.812 (k1.500,l0.265) | c 0.2471 F 0.753 (k1.627,l0.243)
0.2 c 0.2528 F 0.747 (k1.694,l0.249) | c 0.2479 F 0.752 (k1.729,l0.250) | c 0.2589 F 0.741 (k1.826,l0.243) | c 0.3109 F 0.689 (k2.112,l0.218)
0.1 c 0.3573 F 0.643 (k2.741,l0.203) | c 0.3515 F 0.649 (k2.804,l0.205) | c 0.3601 F 0.640 (k2.980,l0.200) | c 0.4053 F 0.595 (k3.487,l0.182)
t=.2
0.5 c 0.0262 F 0.950 (k1.041,l0.383) | c 0.0286 F 0.947 (k1.066,l0.371) | c 0.0415 F 0.932 (k1.177,l0.325) | c 0.1173 F 0.883 (k1.500,l0.242)
0.49 c 0.0289 F 0.946 (k1.065,l0.372) | c 0.0312 F 0.943 (k1.091,l0.361) | c 0.0448 F 0.929 (k1.205,l0.317) | c 0.1240 F 0.876 (k1.500,l0.243)
0.45 c 0.0421 F 0.931 (k1.176,l0.331) | c 0.0444 F 0.929 (k1.205,l0.322) | c 0.0620 F 0.917 (k1.333,l0.285) | c 0.1503 F 0.850 (k1.500,l0.246)
0.4 c 0.0680 F 0.913 (k1.360,l0.281) | c 0.0708 F 0.914 (k1.392,l0.276) | c 0.0983 F 0.902 (k1.500,l0.256) | c 0.1815 F 0.819 (k1.500,l0.251)
0.3 c 0.1625 F 0.838 (k1.500,l0.261) | c 0.1618 F 0.838 (k1.500,l0.265) | c 0.1795 F 0.820 (k1.500,l0.267) | c 0.2378 F 0.762 (k1.616,l0.249)
0.2 c 0.2465 F 0.753 (k1.686,l0.253) | c 0.2416 F 0.758 (k1.719,l0.254) | c 0.2524 F 0.748 (k1.815,l0.247) | c 0.3037 F 0.696 (k2.095,l0.222)
0.1 c 0.3531 F 0.647 (k2.724,l0.205) | c 0.3472 F 0.653 (k2.787,l0.207) | c 0.3557 F 0.644 (k2.959,l0.202) | c 0.4003 F 0.600 (k3.456,l0.1
[... 3 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:02:00

````
command:
cd /WORK/PC-9005734; cat > out/src/enclose.py <<'E'
"""Outward-rounded upper bound for F/rho on a parameter cell. Floats with nextafter after each operation."""
import numpy as np
from fractions import Fraction as Q
from math import isqrt
S=10**40
PLO=Q(31415926535897932384626433832795028841971,10**40); PHI=PLO+Q(1,10**40)
up=lambda x:np.nextafter(x,np.inf)
dn=lambda x:np.nextafter(x,-np.inf)
def fup(q):
    f=float(q)
    while Q(f)<q: f=float(np.nextafter(f,np.inf))
    return f
def fdn(q): return -fup(-q)
def cos_taylor(x,hi):          # x rational in [0,1.6], alternating series, terms decrease after the first
    x2=Q(int(x*x*S)+(0 if hi else 1),S)  # x2 rounded down for an upper bound of cos, up for a lower bound
    s=Q(1); term=Q(1); k=0
    while True:
        k+=1; term=term*x2/((2*k-1)*(2*k)); term=Q(int(term*S),S)  # truncation error below is added at the end
        s+=term if k%2==0 else -term
        if term<Q(1,10**30): break
    err=Q(1,10**29)
    return s+err if hi else s-err
def cospi(t):                  # rational enclosure of cos(pi t), 0<=t<=1
    if t>Q(1,2):
        a,b=cospi(1-t); return -b,-a
    if t==Q(1,2): return Q(0),Q(0)
    if t==0: return Q(1),Q(1)
    return max(Q(-1),cos_taylor(PHI*t,False)),min(Q(1),cos_taylor(PLO*t,True))
def rsqrt_up(q): return Q(isqrt(int(q*S*S))+1,S) if q>0 else Q(0)
_nodes={}
def nodes(tm,N):
    if (tm,N) not in _nodes:
        c=[cospi(tm*i/N) for i in range(N+1)]
        s2=[max(Q(0),1-max(a*a,b*b)) for a,b in c]
        _nodes[tm,N]=(np.array([fup(b) for a,b in c]),np.array([fdn(a) for a,b in c]),np.array([fdn(x) if x>0 else 0. for x in s2]))
    return _nodes[tm,N]
_tri={}
def tri(N):
    if N not in _tri:
        i,j,k=np.meshgrid(*[np.arange(N,dtype=np.int32)]*3,indexing='ij'); m=(i<=j)&(j<=k); i,j,k=i[m],j[m],k[m]
        _tri[N]=(i,j,k,np.where((i==j)&(j==k),1.,np.where((i==j)|(j==k),3.,6.)))
    return _tri[N]
def tmax(ka):                  # rational t with theta_+ = 0 as soon as one coordinate exceeds pi t
    if 3/ka>=2: return Q(1)
    c=1-3/ka
    lo,hi=0,4096
    while hi-lo>1:
        mid=(lo+hi)//2
        if cospi(Q(mid,4096))[1]<=c: hi=mid
        else: lo=mid
    return Q(hi,4096)
def sup_cubic(th,r,D):         # upper bound of sup_{a>=0} th a - r a^2 (a+D), th>=0, r>0, D>=0 arrays
    q=up(th/r); ql=np.maximum(dn(th/r),0)
    roothi=up(np.sqrt(up(up(D*D)+up(3*q)))); rootlo=np.maximum(dn(np.sqrt(np.maximum(dn(dn(D*D)+dn(3*ql)),0))),0)
    den=dn(rootlo+D)
    ahi=np.where(th>0,up(q/np.where(den>0,den,1)),0.); alo=np.maximum(dn(ql/up(roothi+D)),0)
    ahi=np.where((th>0)&(den<=0),np.inf,ahi)
    m=np.maximum(dn(dn(r*D)*alo),0)
    return up(up(ahi*up(2*th-m))/3)
def cell_integrals(r0,r1,f0,f1,ka,la,N):
    """upper bounds (rational) of I=avg s_0 and J=avg theta_+^2/w, valid for rho in [r0,r1], f in [f0,f1]"""
    Dh,Dl=1-2*r0,1-2*r1; G=r1*(1-r1)+f1*r1*r1
    C0=6*Dh*Dh; C1=12*G+12*Dh*r1*rsqrt_up(f1); C2=24*G*G
    tm=tmax(ka); ch,cl,s2=nodes(tm,N); i,j,k,mu=tri(N)
    gh=up(up(up(ch[i]+ch[j])+ch[k])/3); gl=dn(dn(dn(cl[i+1]+cl[j+1])+cl[k+1])/3)
    s2c=np.minimum(s2[:-1],s2[1:]); w=np.maximum(dn(dn(s2c[i]+s2c[j])+s2c[k]),0)
    kl,ku=fdn(ka),fup(ka)
    th=np.maximum(up(1-dn(kl*np.maximum(dn(1-gh),0))),0)
    keep=th>0; i,j,k,mu,gh,gl,w,th=[z[keep] for z in (i,j,k,mu,gh,gl,w,th)]
    c0,c1,c2=fup(C0),fup(C1),fup(C2)
    Mf=lambda g:up(up(up(c0*up(1-g))+c1)+up(c2*np.abs(g)))
    M=np.maximum(Mf(gh),Mf(gl))
    corner=w<=0
    assert all(np.all((z[corner]==0)|(z[corner]==N-1)) for z in (i,j,k))
    n=~corner; ll=fdn(la)
    s=np.zeros_like(w); J=np.zeros_like(w)
    s[n]=sup_cubic(th[n],dn(dn(ll*w[n])/M[n]),fdn(Dl)); J[n]=up(up(th[n]*th[n])/w[n])
    # corner cubes: sin x >= x sin(h)/h, int_{[0,h]^3} dq/|q| <= 3 pi h^2/4, int dq/|q|^2 <= sqrt3 pi h/2
    # averages over the unit cell volume (1/N^3 of the box, box side tm): multiply by N^3/tm^3 to use common weight
    t1=tm/N; ratio=PHI*t1/rsqrt_dn(1-max(x*x for x in cospi(t1)))
    K1=Q(3,4)*t1*t1*ratio/(t1**3); K2=Q(86603,50000)*t1*ratio*ratio/(2*PLO)/(t1**3)
    if corner.any():
        z=corner; k1=fup(Q(38491,100000)*K1)     # 2/(3 sqrt3) < 0.38491
        s[z]=up(up(k1*up(th[z]*up(np.sqrt(th[z]))))*up(np.sqrt(up(M[z]/ll)))); J[z]=up(up(th[z]*th[z])*fup(K2))
    vol=t1**3
    tot=lambda x:Q(float(np.sum(up(x*mu))))*(1+Q(len(x)+2,2**52))*vol
    return tot(s),tot(J)
def rsqrt_dn(q): return Q(isqrt(int(q*S*S)),S)
L2HI=Q(69314718056,10**11)
def bound(cell,t):
    r0,r1,f0,f1,ka,la,N=cell
    I,J=cell_integrals(r0,r1,f0,f1,ka,la,N)
    F=I/r0+ka*r1*max(Q(0),1-f0)+ka*t*r1*L2HI/6+Q(3,4)*la*(1-r0*max(Q(0),1-f1) if f1<=1 else 1+r1*(f1-1))+t*r1*J/(2*la)
    pos=lambda x:max(Q(0),x)
    Th=1+3*pos(1-2*ka/3)+3*pos(1-4*ka/3)+pos(1-2*ka)
    return F,(1-F)/Th
E
cat > work/t1.py <<'E'
import sys,time; sys.path.insert(0,'out/src')
from enclose import *
t=Q(1,10)
for N in (30,60,100,150):
  for c in [(Q(1,2),Q(1,2),Q(0),Q(0),Q(1061,1000),Q(363,1000)),(Q(3,10),Q(3,10),Q(0),Q(0),Q(3,2),Q(256,1000)),(Q(1,10),Q(1,10),Q(0),Q(0),Q(274,100),Q(2,10))]:
    a=time.time(); F,cc=bound(c+(N,),t); print(N,float(F),float(cc),round(time.time()-a,2),flush=True)
E
python3 -I work/t1.py
````

### TOOL RESULT  2026-12-23T23:02:01

````
30 0.9927127345520507 0.0038803330393766457 0.01
30 0.8879902618262636 0.11200973817373643 0.0
30 0.689907367021937 0.31009263297806294 0.01
60 0.9647877791635907 0.01874985135059065 0.03
60 0.8574206337920705 0.14257936620792955 0.01
60 0.665623255727792 0.334376744272208 0.03
100 0.9540030919787246 0.024492496283959223 0.07
100 0.8457110034595134 0.1542889965404865 0.02
100 0.6563489753799256 0.34365102462007435 0.06
150 0.9486949689557921 0.027318972866990365 0.17
150 0.8399769247549623 0.16002307524503764 0.07
150 0.6518142741598068 0.34818572584019325 0.15
````

### TOOL CALL Bash  2026-12-23T23:02:27

````
command:
cd /WORK/PC-9005734; cat > out/src/make_certificate.py <<'E'
"""Search for multipliers and cells. Writes certificate.json. The checker never runs this file."""
import sys,json,time,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from enclose import *
from scipy.optimize import minimize
t=Q(1,10); TARGET=Q(1,50); RMIN=Q(1,200); FMAX=Q(102,100)
n=28; x=(np.arange(n)+.5)*np.pi/n
i,j,k,mult=tri(n); mult=mult/n**3
def Ff(ka,la,rho,f):
    P=min(1,np.arccos(max(-1,1-3/ka))/np.pi); y=x*P
    W=np.sin(y[i])**2+np.sin(y[j])**2+np.sin(y[k])**2; g=(np.cos(y[i])+np.cos(y[j])+np.cos(y[k]))/3
    de=f*rho*rho; D=1-2*rho; G=rho*(1-rho)+de; M=6*D*D*(1-g)+12*G+12*D*np.sqrt(de)+24*G*G*abs(g)
    th=np.maximum(1-ka*(1-g),0); q=th*M/(la*W); a=q/(D+np.sqrt(D*D+3*q)+1e-300); s=a*(2*th-la*W/M*D*a)/3; tau=.1*rho*rho
    return ((mult*(s+tau*th**2/(2*la*W))).sum()*P**3+ka*(rho*rho-de+tau*.1155)+.75*la*G)/rho
Th=lambda k:1+3*max(0,1-2*k/3)+3*max(0,1-4*k/3)+max(0,1-2*k)
def mult_opt(rho,f):
    ob=lambda v:-(1-Ff(np.exp(v[0]),np.exp(v[1]),rho,f))/Th(np.exp(v[0]))
    r=min((minimize(ob,v0,method='Nelder-Mead',options=dict(xatol=1e-3,fatol=1e-5)) for v0 in ([np.log(.5/rho),-1.],[np.log(.3/rho),-1.5])),key=lambda r:r.fun)
    return Q(round(float(np.exp(r.x[0]))*1000),1000),Q(round(float(np.exp(r.x[1]))*1000),1000),-r.fun
FC=[Q(1,50),Q(1,20),Q(1,10),Q(1,5),Q(7,20),Q(1,2),Q(7,10),Q(17,20),FMAX]
def strip(r0,r1):
    out=[]; f0=Q(0)
    while f0<FMAX:
        done=False
        for f1 in [f for f in FC[::-1] if f>f0]+[f0+Q(1,100),f0+Q(1,400)]:
            if f1>FMAX: continue
            ka,la,c=mult_opt(float(r1),float(f0+(f1-f0)/4))
            if c<float(TARGET): continue
            for N in (40,80,150):
                F,cc=bound((r0,r1,f0,f1,ka,la,N),t)
                if cc>=TARGET: done=True; break
                if cc<TARGET-(Q(1,25) if N==40 else Q(12,1000)): break
            if done: break
        if not done: return None
        out.append((r0,r1,f0,f1,ka,la,N)); f0=f1
    return out
if __name__=='__main__':
    r1=Q(1,2); w=Q(1,200); cells=[]; T=time.time()
    while r1>RMIN:
        r0=max(RMIN,Q(int(r1*(1-w)*10**5),10**5)); s=strip(r0,r1)
        if s is None:
            w=w*3/5; print('narrow',float(r1),float(w),flush=True)
            if w<Q(1,3000): sys.exit('stuck')
            continue
        cells+=s; print(round(time.time()-T),float(r0),float(r1),len(s),[(float(c[3]),c[6]) for c in s],flush=True); r1=r0; w=min(w*Q(3,2),Q(1,5))
    json.dump(dict(t=str(t),target=str(TARGET),rho_min=str(RMIN),f_max=str(FMAX),cells=[[str(z) for z in c] for c in cells]),open(sys.argv[1],'w'),indent=0)
    print('cells',len(cells),'seconds',time.time()-T)
E
OMP_NUM_THREADS=1 timeout 1500 python3 -I out/src/make_certificate.py out/certificate.json > out/runs/make_certificate.log 2>&1 & sleep 100; cd /WORK/PC-9005734; tail -n 25 out/runs/make_certificate.log
````

### TOOL RESULT  2026-12-23T23:04:07

````
[1]+  Done                    OMP_NUM_THREADS=1 timeout 1500 python3 -I out/src/make_certificate.py out/certificate.json > out/runs/make_certificate.log 2>&1
18 0.46781 0.47996 6 [(0.02, 150), (0.05, 150), (0.1, 150), (0.2, 150), (0.35, 80), (1.02, 150)]
22 0.45004 0.46781 6 [(0.02, 150), (0.05, 150), (0.1, 150), (0.2, 150), (0.35, 80), (1.02, 150)]
25 0.4244 0.45004 6 [(0.02, 150), (0.05, 150), (0.1, 150), (0.2, 150), (0.5, 150), (1.02, 40)]
28 0.38814 0.4244 6 [(0.02, 150), (0.05, 150), (0.1, 150), (0.2, 150), (0.5, 80), (1.02, 40)]
31 0.3384 0.38814 6 [(0.02, 150), (0.05, 150), (0.1, 80), (0.2, 80), (0.5, 80), (1.02, 40)]
33 0.27335 0.3384 5 [(0.05, 150), (0.1, 80), (0.2, 80), (0.5, 80), (1.02, 40)]
33 0.21868 0.27335 2 [(0.2, 80), (1.02, 150)]
34 0.17494 0.21868 2 [(0.7, 150), (1.02, 40)]
34 0.13995 0.17494 1 [(1.02, 80)]
34 0.11196 0.13995 1 [(1.02, 40)]
34 0.08956 0.11196 1 [(1.02, 40)]
34 0.07164 0.08956 1 [(1.02, 40)]
34 0.05731 0.07164 1 [(1.02, 40)]
34 0.04584 0.05731 1 [(1.02, 40)]
34 0.03667 0.04584 1 [(1.02, 40)]
34 0.02933 0.03667 1 [(1.02, 40)]
34 0.02346 0.02933 1 [(1.02, 40)]
34 0.01876 0.02346 1 [(1.02, 40)]
35 0.015 0.01876 1 [(1.02, 40)]
35 0.012 0.015 1 [(1.02, 40)]
35 0.0096 0.012 1 [(1.02, 40)]
35 0.00768 0.0096 1 [(1.02, 40)]
35 0.00614 0.00768 1 [(1.02, 40)]
35 0.005 0.00614 1 [(1.02, 40)]
cells 83 seconds 34.838255167007446
````

### TOOL CALL Bash  2026-12-23T23:05:54

````
command:
cd /WORK/PC-9005734; cat >> notes.md <<'E'
- 23:45 out/src/enclose.py + make_certificate.py give out/certificate.json (83 cells, 35 s): n_0 >= rho/50 when beta rho^2 >= 10. Final: beta_0 = 6000/(6-|mu|)^2, liminf_L inf_{beta>=beta_0} n_0 >= (6-|mu|)/1250.
  Next: out/verify.py (independent bound code: tangent bound with b >= a*), proof.md, deliverables, final prior search.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: condensation of 3D hard-core lattice bosons at every filling and low temperature.
Run as  python3 -I verify.py  from inside this folder. Needs numpy and mpmath. One core, about one minute.
Claims 4 to 6 are parts of the proof (exact rationals and outward-rounded floats).
Claims 1 to 3 are proved in proof.md. Here claim 1 is checked exactly and claims 2, 3 are tested by exact diagonalization."""
import json, sys, time, random, itertools
from fractions import Fraction as Q
from math import isqrt
import numpy as np
import mpmath as mp

T0 = time.time(); RES = {}
def report(n, ok, text):
    RES[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} {text}", flush=True)
def control(ok, text):
    RES['control ' + text] = bool(ok); print(f"  control {'ok' if ok else 'BROKEN'}: {text}", flush=True)

# ---------------------------------------------------------------- claim 1: folding, exact Gaussian integers
def claim1():
    # copy basis 00,10,01,11 (first digit = copy 1). Columns: e, sqrt2 c, sqrt2 s, d
    b1 = np.zeros((4, 4), complex); b1[0, 1] = 1; b1[2, 3] = 1
    b2 = np.zeros((4, 4), complex); b2[0, 2] = 1; b2[1, 3] = 1
    U = np.array([[1, 0, 0, 0], [0, 1, 1j, 0], [0, 1, -1j, 0], [0, 0, 0, 1]], complex)
    nrm = np.diag([1, 2, 2, 1])                      # U^* U
    ok = np.array_equal(U.conj().T @ U, nrm)
    # with u = U N^{-1/2}: u^* A u = N^{-1/2} (U^* A U) N^{-1/2}. Entries e-c, c-d carry one factor sqrt2.
    A, B = U.conj().T @ (b1 + b2) @ U, U.conj().T @ (b1 - b2) @ U
    Pc = np.zeros((4, 4)); Pc[0, 1] = Pc[1, 3] = 1
    Ps = np.zeros((4, 4)); Ps[0, 2] = Ps[2, 3] = 1
    ok &= np.array_equal(A, 2 * Pc) and np.array_equal(B, 2j * Ps)      # so b1+b2 = sqrt2 Pc, b1-b2 = i sqrt2 Ps
    n1, n2 = b1.conj().T @ b1, b2.conj().T @ b2
    ok &= np.array_equal(U.conj().T @ (n1 + n2) @ U, np.diag([0, 2, 2, 2]))   # diagonal, eigenvalues 0,1,1,2
    E, I = U.conj().T @ (n1 - n2) @ U, U.conj().T @ (1j * (b1.conj().T @ b2 - b2.conj().T @ b1)) @ U
    for sg in (1, -1):                               # I_x I_y +- (n1-n2)_x (n1-n2)_y is entrywise nonnegative
        K = np.kron(I, I) + sg * np.kron(E, E); ok &= np.all(K.imag == 0) and np.all(K.real >= 0)
    bad = np.kron(E, E); control(not np.all(bad.real >= 0), "the product of density differences alone is not entrywise nonnegative")
    return ok

# ---------------------------------------------------------------- claims 2, 3: exact diagonalization on small tori
class Torus:
    def __init__(s, dims):
        s.dims, s.d = dims, len(dims); s.sites = list(itertools.product(*map(range, dims))); s.V = len(s.sites)
        idx = {x: i for i, x in enumerate(s.sites)}; n = s.V; N = 1 << n; st = np.arange(N)
        s.nb = [[idx[tuple((x[c] + (c == a)) % dims[c] for c in range(s.d))] for x in s.sites] for a in range(s.d)]
        s.b = []
        for i in range(n):
            m = np.zeros((N, N)); o = st[(st >> i) & 1 == 1]; m[o ^ (1 << i), o] = 1; s.b.append(m)
        s.num = np.array([(st >> i) & 1 for i in range(n)], float); s.K = np.zeros((N, N))
        for a in range(s.d):
            for i in range(n):
                h = s.b[i].T @ s.b[s.nb[a][i]]; s.K -= h + h.T
        s.mom = np.array([[2 * np.pi * k / L for k, L in zip(kk, dims)] for kk in itertools.product(*map(range, dims))])
        s.pos = np.array(s.sites, float); s.w = (np.sin(s.mom) ** 2).sum(1); s.gam = np.cos(s.mom).mean(1)
    def solve(s, u):
        s.u = u; e, W = np.linalg.eigh(s.K + np.diag(u * s.num.sum(0))); s.e = e - e[0]; s.W = W
        s.B2 = []                                    # |<m|b_p|n>|^2
        wb = [W.T @ b @ W for b in s.b]
        for p in s.mom:
            ph = np.exp(1j * s.pos @ p) / np.sqrt(s.V); s.B2.append(np.abs(sum(c * m for c, m in zip(ph, wb))) ** 2)
    def state(s, beta):
        P = np.exp(-beta * s.e); P /= P.sum(); E = s.e; o = {}
        dE = E[None, :] - E[:, None]                 # E_n - E_m
        with np.errstate(divide='ignore', invalid='ignore'):
            duh = np.where(np.abs(dE) > 1e-9, (P[:, None] - P[None, :]) / dE, beta * P[:, None])
        a = np.array([(P[None, :] * X).sum() for X in s.B2]); c = np.array([(P[:, None] * X).sum() for X in s.B2])
        em = np.array([(P[None, :] * dE * X).sum() for X in s.B2]); ep = np.array([-(P[:, None] * dE * X).sum() for X in s.B2])
        R = s.W @ np.diag(P) @ s.W.T; rho = float(np.diag(R) @ s.num[0]); j = s.nb[0][0]
        G = float(np.sum(R * (s.b[0].T @ s.b[j]).T)); z = float(np.diag(R) @ ((1 - 2 * s.num[0]) * (1 - 2 * s.num[j])))
        # integral over [0,beta] of g_p(s) h_p(s), h_p(s)=g_p(beta-s), by Gauss-Legendre on pieces
        x, wt = np.polynomial.legendre.leggauss(24); ts = np.concatenate([(k + (x + 1) / 2) * beta / 4 for k in range(4)]); tw = np.tile(wt * beta / 8, 4)
        Zl = np.exp(-beta * E).sum(); L = np.exp(-np.outer(ts, E)); Lb = np.exp(-np.outer(beta - ts, E))
        I = np.array([(tw * np.einsum('tm,mn,tn->t', L, X, Lb) / Zl * np.einsum('tm,mn,tn->t', Lb, X, L) / Zl).sum() for X in s.B2])
        return dict(a=a, c=c, em=em, ep=ep, rho=rho, G=G, z=z, I=I, tau=1 / beta)
def theta_plus(ka, g): return np.maximum(1 - ka * (1 - g), 0)
def claims23():
    ok2 = ok3 = True; worst = [0, 0, 0]; wrong = False; n = 0; rng = random.Random(7)
    for dims in ((5,), (6,), (7,), (3, 3)):
        t = Torus(dims); d = t.d; V = t.V
        for u in (0., 1.1 * d, 1.8 * d):
            t.solve(u)
            for beta in (.3, 1., 3., 12.):
                o = t.state(beta); a, c, G, rho, z, tau = o['a'], o['c'], o['G'], o['rho'], o['z'], o['tau']; D = 1 - 2 * rho; n += 1; tol = 1e-9
                for al in range(d):
                    lhs = (np.sin(t.mom[:, al]) ** 2 * o['I']).mean(); worst[0] = max(worst[0], lhs / (G / 2)); wrong |= lhs > G / 4 * (1 + 1e-6)
                M = 4 * d * G + u * D - 2 * d * z * t.gam
                lhs = (t.w * a * a * (a + D) / (M + 2 * a * tau)).mean(); worst[1] = max(worst[1], lhs / (d * G / 4))
                ok2 &= worst[0] <= 1 + tol and worst[1] <= 1 + tol
                l2 = np.log(2); dh = G - rho * (1 - rho) + tau * l2 / (2 * d); Gh = rho * (1 - rho) + dh
                ok3 &= np.allclose(c, a + D, atol=tol) and np.allclose(o['em'] + o['ep'], M, atol=1e-8) and abs((t.gam * a).mean() - G) < tol
                ok3 &= abs(z - D * D) <= 4 * G * G + tol and o['ep'].min() >= -tol and G <= rho + tol and dh >= -tol and D >= -tol
                ok3 &= (u - 2 * d * D) ** 2 <= 16 * d * d * dh + 1e-8 and np.all(a <= a[0] + tol)
                Mh = 2 * d * D * D * (1 - t.gam) + 4 * d * Gh + 4 * d * D * np.sqrt(max(dh, 0)) + 8 * d * Gh ** 2 * np.abs(t.gam)
                ok3 &= np.all(M <= Mh + 1e-8)
                Z = t.w < 1e-12
                for _ in range(20):                  # the main finite-volume inequality with random multipliers
                    ka, la = rng.uniform(0, 4), np.exp(rng.uniform(-3, 1)); th = theta_plus(ka, t.gam)
                    q = th[~Z] * Mh[~Z] / (la * t.w[~Z]); x = q / (D + np.sqrt(D * D + 3 * q) + 1e-300)
                    s0 = th[~Z] * x - la * t.w[~Z] / Mh[~Z] * x * x * (x + D)
                    F = (s0 + tau * th[~Z] ** 2 / (2 * la * t.w[~Z])).sum() / V + ka * (rho - G) + d * la * G / 4
                    ok3 &= th[Z].sum() * a[0] / V >= rho - F - tol
    control(wrong, "the infrared bound with G/4 in place of G/2 is violated")
    return ok2, ok3, worst, n

# ---------------------------------------------------------------- outward rounding tools
S = 10 ** 40
PI_LO = Q(31415926535897932384626433832795028841971, S // 1); PI_LO = Q(31415926535897932384626433832795028841971, 10 ** 40); PI_HI = PI_LO + Q(1, 10 ** 40)
LOG2_HI = Q(69314718056, 10 ** 11)
def U(x): return np.nextafter(x, np.inf)
def L(x): return np.nextafter(x, -np.inf)
def f_hi(q):
    f = float(q)
    while Q(f) < q: f = float(U(f))
    return f
def f_lo(q): return -f_hi(-q)
def fl(q): return Q((q.numerator * S) // q.denominator, S)          # round down to 40 decimals
def cl(q): return -fl(-q)
def cos_small(t, upper):                             # cos(pi t) for 0<t<1/2, alternating Taylor series, remainder below 1e-28
    y = fl((PI_LO * t) ** 2) if upper else cl((PI_HI * t) ** 2)
    s, term = Q(1), Q(1)
    for k in range(1, 20): term = fl(term * y / ((2 * k - 1) * (2 * k))); s += (-1) ** k * term
    return s + Q(1, 10 ** 28) if upper else s - Q(1, 10 ** 28)
def cos_pi(t):
    if t > Q(1, 2): lo, hi = cos_pi(1 - t); return -hi, -lo
    if t == Q(1, 2): return Q(0), Q(0)
    if t == 0: return Q(1), Q(1)
    return cos_small(t, False), min(Q(1), cos_small(t, True))
def sq_hi(q): return Q(isqrt((q.numerator * S * S) // q.denominator) + 1, S)
def sq_lo(q): return Q(isqrt((q.numerator * S * S) // q.denominator), S)

def sup_hi(th, r, D):
    """Upper bound of sup_{a>=0} th*a - r*a^2*(a+D), arrays th>=0, r>0, number D>=0.
    For b>=0 convexity gives r a^3 >= r(3b^2 a-2b^3), r D a^2 >= r D(2ab-b^2). If 3rb^2+2rDb >= th then the sup is <= 2rb^3+rDb^2."""
    q = th / r; b = np.where(th > 0, q / (D + np.sqrt(D * D + 3 * q) + 1e-300), 0.) * (1 + 1e-12)
    slope = L(b * L(r * L(L(3 * b) + 2 * D)))        # lower bound of 3rb^2+2rDb (2*D is exact)
    if not np.all(slope >= th): raise ArithmeticError("tangent point too small")
    return U(U(b * b) * U(r * U(U(2 * b) + D)))

def cell_bound(cell, t):
    """Upper bound of F/rho and lower bound of (1-F/rho)/Theta on rho in [r0,r1], f in [f0,f1], tau <= t rho^2."""
    r0, r1, f0, f1, ka, la, N = cell
    if not (0 < r0 < r1 <= Q(1, 2) and 0 <= f0 < f1 and ka > 0 and la > 0 and N >= 4): raise ValueError("bad cell")
    Dhi, Dlo, G = 1 - 2 * r0, 1 - 2 * r1, r1 * (1 - r1) + f1 * r1 * r1
    m0, m1, m2 = f_hi(6 * Dhi ** 2), f_hi(12 * G + 12 * Dhi * r1 * sq_hi(f1)), f_hi(24 * G * G)
    box = Q(1)                                       # theta_+ vanishes when one coordinate p_i >= pi*box
    if 3 / ka < 2:
        box = next(Q(n, 256) for n in range(1, 257) if n == 256 or cos_pi(Q(n, 256))[1] <= 1 - 3 / ka)
    h = box / N; c = [cos_pi(h * i) for i in range(N + 1)]
    chi = np.array([f_hi(x[1]) for x in c]); clo = np.array([f_lo(x[0]) for x in c])
    s2 = [max(Q(0), 1 - max(x[0] ** 2, x[1] ** 2)) for x in c]
    s2lo = np.array([f_lo(min(s2[i], s2[i + 1])) for i in range(N)])   # sin is concave on [0,pi]
    if min(s2lo) < 0: raise ArithmeticError
    klo, llo, Df = f_lo(ka), f_lo(la), f_lo(Dlo); I = J = Q(0)
    sinh = sq_lo(1 - max(x * x for x in c[1])); ratio = PI_HI * h / sinh       # sup of x/sin x on (0, pi h]
    kI = f_hi(Q(38491, 100000) * Q(3, 4) * h * h * ratio / h ** 3); kJ = f_hi(Q(86603, 50000) * h / (2 * PI_LO) * ratio ** 2 / h ** 3)
    jj, kk = np.triu_indices(N)
    for i in range(N):                               # cells i <= j <= k with multiplicity
        m = jj >= i; j, k = jj[m], kk[m]
        mult = np.where((j == i) & (k == i), 1., np.where((j == i) | (j == k), 3., 6.))
        gu = U(U(U(chi[i] + chi[j]) + chi[k]) / 3); gl = L(L(L(clo[i + 1] + clo[j + 1]) + clo[k + 1]) / 3)
        th = np.maximum(U(1 - np.maximum(L(klo * np.maximum(L(1 - gu), 0)), 0)), 0)
        p = th > 0; j, k, mult, gu, gl, th = (x[p] for x in (j, k, mult, gu, gl, th))
        if len(j) == 0: continue
        Mg = lambda g: U(U(U(m0 * U(1 - g)) + m1) + U(m2 * np.abs(g)))          # convex in gamma: maximum at an end
        M = np.maximum(Mg(gu), Mg(gl)); w = L(L(s2lo[i] + s2lo[j]) + s2lo[k])
        ends = lambda x: (x == 0) | (x == N - 1)
        cor = (s2lo[i] == 0) & (s2lo[j] == 0) & (s2lo[k] == 0)
        if not np.all(~cor | (ends(i) & ends(j) & ends(k))) or not np.all(w[~cor] > 0): raise ArithmeticError
        vI, vJ, r = np.empty(len(j)), np.empty(len(j)), ~cor
        vI[r] = sup_hi(th[r], L(L(llo * w[r]) / M[r]), Df); vJ[r] = U(U(th[r] ** 2) / w[r])
        vI[cor] = U(kI * U(U(th[cor] * U(np.sqrt(th[cor]))) * U(np.sqrt(U(M[cor] / llo))))); vJ[cor] = U(kJ * U(th[cor] ** 2))
        grow = 1 + Q(len(j) + 2, 2 ** 52)            # relative error of a float sum of len(j) nonnegative terms
        I += Q(float(np.sum(U(vI * mult)))) * grow; J += Q(float(np.sum(U(vJ * mult)))) * grow
    I *= h ** 3; J *= h ** 3; pos = lambda x: max(Q(0), x)
    F = I / r0 + ka * r1 * pos(1 - f0) + ka * t * r1 * LOG2_HI / 6 + t * r1 * J / (2 * la)
    F += Q(3, 4) * la * max(1 - r0 * (1 - f1), 1 - r1 * (1 - f1))              # G <= rho(1-rho(1-f))
    Th = 1 + 3 * pos(1 - Q(2, 3) * ka) + 3 * pos(1 - Q(4, 3) * ka) + pos(1 - 2 * ka)
    return F, (1 - F) / Th
def coverage(cells, rmin, fmax):
    strips = {}
    for c in cells: strips.setdefault((c[0], c[1]), []).append((c[2], c[3]))
    edge = Q(1, 2)
    for (r0, r1), fs in sorted(strips.items(), key=lambda x: -x[0][1]):
        if r1 != edge: return False
        edge = r0; g = Q(0)
        for f0, f1 in sorted(fs):
            if f0 != g: return False
            g = f1
        if g < fmax: return False
    return edge <= rmin

def selftest():
    mp.mp.dps = 50; rng = random.Random(3); ok = True
    for t in [Q(1, 10 ** 6), Q(499999, 10 ** 6), Q(500001, 10 ** 6), Q(1)] + [Q(rng.randrange(1, 10 ** 6), 10 ** 6) for _ in range(400)]:
        lo, hi = cos_pi(t); v = mp.cos(mp.pi * t.numerator / t.denominator); f = lambda q: mp.mpf(q.numerator) / q.denominator
        ok &= f(lo) <= v <= f(hi) and hi - lo < Q(1, 10 ** 20)
    ok &= mp.mpf(PI_LO.numerator) / PI_LO.denominator < mp.pi < mp.mpf(PI_HI.numerator) / PI_HI.denominator and mp.log(2) < mp.mpf(69314718056) / 10 ** 11
    ok &= mp.mpf(38491) / 100000 > 2 / (3 * mp.sqrt(3)) and mp.mpf(86603) / 50000 > mp.sqrt(3)
    for _ in range(1500):
        th, r, D = rng.choice([0., 1e-15, rng.random()]), 10 ** rng.uniform(-9, 6), rng.choice([0., 1., 1e-9, rng.random()])
        v = float(sup_hi(np.array([th]), np.array([r]), D)[0]); q = mp.mpf(th) / mp.mpf(r); a = q / (D + mp.sqrt(mp.mpf(D) ** 2 + 3 * q)) if th else mp.mpf(0)
        e = th * a - mp.mpf(r) * a * a * (a + D); ok &= e <= v <= e * (1 + mp.mpf(10) ** -10) + mp.mpf(10) ** -300
    return ok

# ---------------------------------------------------------------- claim 4: small filling, exact rationals
def claim4(rho1=Q(1, 200), t=Q(1, 10)):
    """kappa = 1/(4 rho), lambda = 1/4. Constants of Lemma 9 at rho = rho1 (each is monotone in rho)."""
    eta = 4 * rho1; ok = 3 * eta <= Q(6, 100)
    P2 = Q(1213, 10000)                              # p_i^2 <= P2 on the support: 1-x^2/2+x^4/24 >= cos x at x^2=P2
    ok &= 1 - P2 / 2 + P2 ** 2 / 24 <= 1 - 3 * eta
    q = Q(1, 2) * (1 - P2 / 12); R2 = 3 * eta / q    # 1-cos x >= q x^2, |p|^2 <= R2 on the support
    wq = (2 - 3 * eta) * q                           # w >= wq |p|^2
    M = 6 * 4 + 24 + 24 * rho1; D = 1 - 2 * rho1     # M <= M*rho
    pi2 = PI_LO ** 2; rad = Q(8, 15) * sq_hi(R2) / (2 * pi2)
    I = M / (4 * Q(1, 4) * D * wq) * rad             # avg s_0 / rho
    J = rad / wq
    F = I + Q(1, 4) + Q(1, 4) * t * rho1 * LOG2_HI / 6 + Q(3, 16) + t * rho1 * J * 2
    return ok and F <= Q(49, 50), F

def main():
    ok = selftest(); RES['selftest'] = ok; print("enclosure self-test against mpmath (50 digits):", "ok" if ok else "FAILED", flush=True)
    report(1, claim1(), "folding identities and entrywise signs (exact)")
    o2, o3, worst, n = claims23()
    report(2, o2, f"thermal infrared bound and its occupation form, tested on {n} small Gibbs states, largest ratios {worst[0]:.6f} and {worst[1]:.4f}")
    report(3, o3, f"sum rules, density correlation bound, trial-state bound, main finite-volume inequality, tested on the same {n} states")
    o4, F = claim4(); report(4, o4, f"small filling rho <= 1/200: F/rho <= {float(F):.5f} <= 49/50 (exact)")
    control(not claim4(Q(1, 60))[0], "the small-filling estimate does not pass at rho = 1/60")
    C = json.load(open('certificate.json')); t, tar, rmin, fmax = (Q(C[k]) for k in ('t', 'target', 'rho_min', 'f_max'))
    cells = [tuple(map(Q, c[:6])) + (int(c[6]),) for c in C['cells']]
    base = t == Q(1, 10) and tar == Q(1, 50) and rmin == Q(1, 200) and fmax >= 1 + t * LOG2_HI / 6
    cov = coverage(cells, rmin, 1 + t * LOG2_HI / 6); worstc = Q(1); fmaxv = Q(0); good = True
    for c in cells:
        F, cc = cell_bound(c, t); good &= F < 1 and cc >= tar; worstc = min(worstc, cc); fmaxv = max(fmaxv, F)
    report(5, base and cov and good, f"certificate: {len(cells)} cells cover [1/200,1/2], largest F/rho {float(fmaxv):.5f}, smallest (1-F/rho)/Theta {float(worstc):.5f} >= 1/50")
    control(not coverage(cells[:10] + cells[11:], rmin, fmax), "a certificate with one cell removed is rejected")
    c = cells[0]; control(cell_bound(c[:5] + (c[5] * 3,) + c[6:], t)[1] < tar, "a wrong multiplier (lambda times 3) is rejected")
    # claim 6: beta0 = 6000/m^2, m = 6-|mu| in (0,6]: rho >= x m with x = 1/24 - log2/6000
    x = Q(1, 24) - LOG2_HI / 6000
    report(6, 6000 * x * x >= 10 and x / 50 >= Q(1, 1250), f"constants: rho >= {float(x):.6f} m, beta rho^2 >= {float(6000*x*x):.4f} >= 10, rho/50 >= m/1250 (exact)")
    allok = all(RES.values()); print("ALL PASS" if allok else "SOME CHECK FAILED"); print(f"time {time.time()-T0:.0f} s", file=sys.stderr)
    return 0 if allok else 1
if __name__ == '__main__': sys.exit(main())
E
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt
````

### TOOL RESULT  2026-12-23T23:05:55

````
Traceback (most recent call last):
  File "/WORK/PC-9005734/out/verify.py", line 241, in <module>
    if __name__ == '__main__': sys.exit(main())
                                        ^^^^^^
  File "/WORK/PC-9005734/out/verify.py", line 220, in main
    ok = selftest(); RES['selftest'] = ok; print("enclosure self-test against mpmath (50 digits):", "ok" if ok else "FAILED", flush=True)
         ^^^^^^^^^^
  File "/WORK/PC-9005734/out/verify.py", line 200, in selftest
    v = float(sup_hi(np.array([th]), np.array([r]), D)[0]); q = mp.mpf(th) / mp.mpf(r); a = q / (D + mp.sqrt(mp.mpf(D) ** 2 + 3 * q)) if th else mp.mpf(0)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9005734/out/verify.py", line 135, in sup_hi
    if not np.all(slope >= th): raise ArithmeticError("tangent point too small")
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ArithmeticError: tangent point too small

real	0m0.261s
user	0m0.220s
sys	0m0.040s
exit 1
````

### TOOL CALL Bash  2026-12-23T23:06:00

````
command:
cd /WORK/PC-9005734/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("if not np.all(slope >= th):","if not np.all((slope >= th) | (th == 0)):   # th = 0: b = 0 and the sup is 0\n       ")
s=s.replace("PI_LO = Q(31415926535897932384626433832795028841971, S // 1); ","")
open('verify.py','w').write(s)
E
sed -n 128,140p verify.py; time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt
````

### TOOL RESULT  2026-12-23T23:06:16

````
def sq_lo(q): return Q(isqrt((q.numerator * S * S) // q.denominator), S)

def sup_hi(th, r, D):
    """Upper bound of sup_{a>=0} th*a - r*a^2*(a+D), arrays th>=0, r>0, number D>=0.
    For b>=0 convexity gives r a^3 >= r(3b^2 a-2b^3), r D a^2 >= r D(2ab-b^2). If 3rb^2+2rDb >= th then the sup is <= 2rb^3+rDb^2."""
    q = th / r; b = np.where(th > 0, q / (D + np.sqrt(D * D + 3 * q) + 1e-300), 0.) * (1 + 1e-12)
    slope = L(b * L(r * L(L(3 * b) + 2 * D)))        # lower bound of 3rb^2+2rDb (2*D is exact)
    if not np.all((slope >= th) | (th == 0)):   # th = 0: b = 0 and the sup is 0
        raise ArithmeticError("tangent point too small")
    return U(U(b * b) * U(r * U(U(2 * b) + D)))

def cell_bound(cell, t):
    """Upper bound of F/rho and lower bound of (1-F/rho)/Theta on rho in [r0,r1], f in [f0,f1], tau <= t rho^2."""
time 16 s

real	0m16.592s
user	0m16.286s
sys	0m0.253s
exit 1
enclosure self-test against mpmath (50 digits): ok
  control ok: the product of density differences alone is not entrywise nonnegative
CLAIM 1: PASS folding identities and entrywise signs (exact)
  control ok: the infrared bound with G/4 in place of G/2 is violated
CLAIM 2: PASS thermal infrared bound and its occupation form, tested on 48 small Gibbs states, largest ratios 0.972619 and 0.9182
CLAIM 3: FAIL sum rules, density correlation bound, trial-state bound, main finite-volume inequality, tested on the same 48 states
CLAIM 4: PASS small filling rho <= 1/200: F/rho <= 0.91373 <= 49/50 (exact)
  control ok: the small-filling estimate does not pass at rho = 1/60
CLAIM 5: PASS certificate: 83 cells cover [1/200,1/2], largest F/rho 0.97986, smallest (1-F/rho)/Theta 0.02014 >= 1/50
  control ok: a certificate with one cell removed is rejected
  control ok: a wrong multiplier (lambda times 3) is rejected
CLAIM 6: PASS constants: rho >= 0.041551 m, beta rho^2 >= 10.3590 >= 10, rho/50 >= m/1250 (exact)
SOME CHECK FAILED
````

### TOOL CALL Bash  2026-12-23T23:06:22

````
command:
cd /WORK/PC-9005734; cat > work/dbg3.py <<'E'
import sys; sys.path.insert(0,'out')
from verify import *
for dims in ((5,),(6,)):
    t=Torus(dims); d=1
    for u in (0.,1.1,1.8):
        t.solve(u)
        for beta in (.3,1.,3.,12.):
            o=t.state(beta); a,c,G,rho,z,tau=[o[k] for k in('a','c','G','rho','z','tau')]; D=1-2*rho
            dh=G-rho*(1-rho)+tau*np.log(2)/(2*d); M=4*d*G+u*D-2*d*z*t.gam
            print(dims,u,beta,'cD%.1e M%.1e g%.1e z%.1e ep%.1e G%.1e dh%.1e D%.1e u%.1e a0 %.1e'%(abs(c-a-D).max(),abs(o['em']+o['ep']-M).max(),abs((t.gam*a).mean()-G),4*G*G-abs(z-D*D),o['ep'].min(),rho-G,dh,D,16*d*d*dh-(u-2*d*D)**2,(a[0]-a).min()))
E
python3 -I work/dbg3.py
````

### TOOL RESULT  2026-12-23T23:06:22

````
(5,) 0.0 0.3 cD5.6e-16 M6.8e-01 g6.9e-17 z9.0e-05 ep-1.7e-01 G4.3e-01 dh9.8e-01 D-4.4e-16 u1.6e+01 a0 0.0e+00
(5,) 0.0 1.0 cD4.4e-16 M2.4e+00 g2.8e-17 z1.3e-02 ep-6.0e-01 G2.9e-01 dh3.1e-01 D-2.2e-16 u5.0e+00 a0 0.0e+00
(5,) 0.0 3.0 cD3.9e-16 M4.0e+00 g0.0e+00 z4.4e-02 ep-1.0e+00 G1.8e-01 dh1.8e-01 D4.4e-16 u3.0e+00 a0 0.0e+00
(5,) 0.0 12.0 cD6.7e-16 M4.1e+00 g1.1e-16 z4.0e-02 ep-1.0e+00 G1.8e-01 dh1.0e-01 D2.2e-16 u1.6e+00 a0 0.0e+00
(5,) 1.1 0.3 cD1.1e-16 M9.3e-01 g4.2e-17 z8.5e-05 ep-7.9e-01 G3.5e-01 dh9.8e-01 D1.6e-01 u1.5e+01 a0 0.0e+00
(5,) 1.1 1.0 cD2.2e-16 M2.2e+00 g5.6e-17 z9.1e-03 ep-1.1e+00 G1.4e-01 dh3.1e-01 D3.6e-01 u4.8e+00 a0 0.0e+00
(5,) 1.1 3.0 cD2.8e-16 M3.4e+00 g2.2e-16 z2.8e-02 ep-1.3e+00 G5.1e-02 dh1.6e-01 D3.7e-01 u2.5e+00 a0 0.0e+00
(5,) 1.1 12.0 cD4.4e-16 M4.1e+00 g1.7e-16 z1.4e-02 ep-1.8e+00 G6.4e-02 dh1.0e-01 D2.7e-01 u1.3e+00 a0 0.0e+00
(5,) 1.8 0.3 cD1.1e-16 M1.6e+00 g0.0e+00 z7.7e-05 ep-1.3e+00 G3.0e-01 dh9.9e-01 D2.5e-01 u1.4e+01 a0 0.0e+00
(5,) 1.8 1.0 cD2.2e-16 M3.9e+00 g2.8e-17 z4.9e-03 ep-2.0e+00 G8.3e-02 dh3.1e-01 D5.6e-01 u4.5e+00 a0 0.0e+00
(5,) 1.8 3.0 cD3.3e-16 M4.9e+00 g5.6e-17 z1.1e-02 ep-2.4e+00 G1.1e-02 dh1.3e-01 D6.8e-01 u1.9e+00 a0 0.0e+00
(5,) 1.8 12.0 cD5.6e-16 M4.6e+00 g8.3e-17 z1.1e-04 ep-2.3e+00 G8.1e-05 dh6.3e-02 D6.3e-01 u7.1e-01 a0 0.0e+00
(6,) 0.0 0.3 cD5.6e-16 M6.7e-01 g8.3e-17 z1.3e-05 ep-1.7e-01 G4.3e-01 dh9.8e-01 D-4.4e-16 u1.6e+01 a0 0.0e+00
(6,) 0.0 1.0 cD5.6e-16 M2.3e+00 g8.3e-17 z5.8e-03 ep-5.8e-01 G2.9e-01 dh3.0e-01 D-4.4e-16 u4.9e+00 a0 0.0e+00
(6,) 0.0 3.0 cD1.6e-15 M4.0e+00 g2.2e-16 z2.8e-02 ep-1.0e+00 G1.8e-01 dh1.8e-01 D-6.7e-16 u2.9e+00 a0 0.0e+00
(6,) 0.0 12.0 cD2.4e-15 M4.4e+00 g2.8e-16 z3.3e-04 ep-1.1e+00 G1.7e-01 dh1.1e-01 D-6.7e-16 u1.8e+00 a0 0.0e+00
(6,) 1.1 0.3 cD2.2e-16 M9.3e-01 g1.4e-17 z1.2e-05 ep-7.9e-01 G3.5e-01 dh9.8e-01 D1.6e-01 u1.5e+01 a0 0.0e+00
(6,) 1.1 1.0 cD5.6e-16 M2.2e+00 g8.3e-17 z3.7e-03 ep-1.1e+00 G1.4e-01 dh3.0e-01 D3.6e-01 u4.7e+00 a0 0.0e+00
(6,) 1.1 3.0 cD1.2e-15 M3.3e+00 g5.6e-17 z2.0e-02 ep-1.3e+00 G5.2e-02 dh1.6e-01 D3.8e-01 u2.4e+00 a0 0.0e+00
(6,) 1.1 12.0 cD1.8e-15 M3.9e+00 g0.0e+00 z7.6e-04 ep-1.5e+00 G4.4e-02 dh9.4e-02 D3.4e-01 u1.3e+00 a0 0.0e+00
(6,) 1.8 0.3 cD1.7e-16 M1.6e+00 g0.0e+00 z1.1e-05 ep-1.3e+00 G3.0e-01 dh9.9e-01 D2.5e-01 u1.4e+01 a0 0.0e+00
(6,) 1.8 1.0 cD3.3e-16 M4.1e+00 g8.3e-17 z1.8e-03 ep-2.1e+00 G8.5e-02 dh3.1e-01 D5.6e-01 u4.5e+00 a0 0.0e+00
(6,) 1.8 3.0 cD8.9e-16 M5.2e+00 g1.4e-16 z7.2e-03 ep-2.6e+00 G1.4e-02 dh1.3e-01 D6.9e-01 u1.8e+00 a0 0.0e+00
(6,) 1.8 12.0 cD1.8e-15 M5.2e+00 g8.3e-17 z8.9e-04 ep-2.6e+00 G7.2e-04 dh5.2e-02 D6.9e-01 u6.6e-01 a0 0.0e+00
````

### TOOL CALL Bash  2026-12-23T23:06:29

````
command:
cd /WORK/PC-9005734/out; python3 -I - <<'E'
s=open('verify.py').read()
a="em = np.array([(P[None, :] * dE * X).sum() for X in s.B2]); ep = np.array([-(P[:, None] * dE * X).sum() for X in s.B2])"
assert a in s
s=s.replace(a,"em = np.array([-(P[None, :] * dE * X).sum() for X in s.B2]); ep = np.array([(P[:, None] * dE * X).sum() for X in s.B2])")
i=s.index("        with np.errstate(divide='ignore', invalid='ignore'):\n            duh"); j=s.index("        a = np.array([(P[None, :] * X)")
s=s[:i]+s[j:]
open('verify.py','w').write(s)
E
time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt
````

### TOOL RESULT  2026-12-23T23:06:46

````
time 17 s

real	0m16.686s
user	0m16.457s
sys	0m0.197s
exit 0
enclosure self-test against mpmath (50 digits): ok
  control ok: the product of density differences alone is not entrywise nonnegative
CLAIM 1: PASS folding identities and entrywise signs (exact)
  control ok: the infrared bound with G/4 in place of G/2 is violated
CLAIM 2: PASS thermal infrared bound and its occupation form, tested on 48 small Gibbs states, largest ratios 0.972619 and 0.9182
CLAIM 3: PASS sum rules, density correlation bound, trial-state bound, main finite-volume inequality, tested on the same 48 states
CLAIM 4: PASS small filling rho <= 1/200: F/rho <= 0.91373 <= 49/50 (exact)
  control ok: the small-filling estimate does not pass at rho = 1/60
CLAIM 5: PASS certificate: 83 cells cover [1/200,1/2], largest F/rho 0.97986, smallest (1-F/rho)/Theta 0.02014 >= 1/50
  control ok: a certificate with one cell removed is rejected
  control ok: a wrong multiplier (lambda times 3) is rejected
CLAIM 6: PASS constants: rho >= 0.041551 m, beta rho^2 >= 10.3590 >= 10, rho/50 >= m/1250 (exact)
ALL PASS
````

### TOOL CALL Bash  2026-12-23T23:07:18

````
command:
cd /WORK/PC-9005734/out; python3 -I - <<'E'
s=open('verify.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("M = 6 * 4 + 24 + 24 * rho1; D = 1 - 2 * rho1     # M <= M*rho","g = 1 + rho1 / 50; D = 1 - 2 * rho1               # Ghat <= g*rho because delta <= 1.02 rho^2\n    M = 24 + 12 * g + 12 * Q(101, 100) + 24 * rho1 * g * g      # Mhat <= M*rho, sqrt(1.02) <= 1.01")
r("F = I + Q(1, 4) + Q(1, 4) * t * rho1 * LOG2_HI / 6 + Q(3, 16) + t * rho1 * J * 2","F = I + Q(1, 4) + Q(1, 4) * t * LOG2_HI / 6 + Q(3, 16) * g + t * rho1 * J * 2")
r("Constants of Lemma 9 at","Constants of Lemma 8 at")
open('verify.py','w').write(s)
E
cat > src/crosscheck.py <<'E'
"""Floating-point cross-check of the certificate with separate code: random points, midpoint rule, brute-force supremum.
Usage: python3 -I crosscheck.py certificate.json"""
import json, sys, numpy as np
from fractions import Fraction as Q
C=json.load(open(sys.argv[1])); cells=[[float(Q(x)) for x in c[:6]] for c in C['cells']]; rng=np.random.default_rng(5); t=.1
n=24; g=(np.arange(n)+.5)*np.pi/n; p=np.array(np.meshgrid(g,g,g)).reshape(3,-1); p=p[:,(p[0]<=p[1])&(p[1]<=p[2])]
wt=np.where((p[0]==p[1])&(p[1]==p[2]),1,np.where((p[0]==p[1])|(p[1]==p[2]),3,6))/n**3
A=np.concatenate([[0],np.geomspace(1e-5,300,700)])[:,None]; worst=9; bad=0
for trial in range(150):
    r0,r1,f0,f1,k,l=cells[rng.integers(len(cells))]; rho=rng.uniform(r0,r1); f=min(rng.uniform(f0,f1),1.0115); tau=t*rho**2*rng.random()
    y=np.arccos(max(-1,1-3/k))/np.pi; q=p*y; W=(np.sin(q)**2).sum(0); gam=np.cos(q).mean(0)
    dh=f*rho**2; G=rho*(1-rho)+dh; D=1-2*rho; M=6*D*D*(1-gam)+12*G+12*D*dh**.5+24*G*G*abs(gam); th=np.maximum(0,1-k*(1-gam))
    s=(A*th-l*W*A**2*(A+D)/(M+2*A*tau)).max(0)      # thermal supremum itself, without the splitting lemma
    F=(wt*s).sum()*y**3+k*(rho**2-dh+tau*np.log(2)/6)+.75*l*(G-tau*np.log(2)/6)
    T=1+3*max(0,1-2*k/3)+3*max(0,1-4*k/3)+max(0,1-2*k); c=(1-F/rho)/T; worst=min(worst,c); bad+=c<.02
print('150 random points, violations of (rho-F)/Theta >= rho/50:',bad,' smallest (1-F/rho)/Theta: %.4f'%worst)
E
(python3 -I verify.py > check_output.txt; echo exit $?; grep -E 'CLAIM|ALL|BROKEN' check_output.txt) & python3 -I src/crosscheck.py certificate.json | tee runs/crosscheck.log; wait
python3 -I /TOOLS/list_issues.py PC-9005734 | tail -3; python3 -I /TOOLS/list_issues.py --comments 5734 | tail -5
````

### TOOL CALL WebSearch  2026-12-23T23:07:19

````
query:
proof Bose-Einstein condensation hard-core lattice bosons cubic lattice every filling positive temperature XY model in field without reflection positivity

mode:
extended
````

### TOOL CALL WebSearch  2026-12-23T23:07:20

````
query:
Misaki hard-core Bose gas simple cubic lattice condensation all densities positive temperature folded two-copy infrared bound Zenodo OR github.io OR hexagonmath

mode:
extended
````

### TOOL CALL Bash  2026-12-23T23:07:21

````
command:
cd /WORK/PC-9005734; ls dl/prior; wc -c dl/prior/hx_new.json dl/prior/hx_ir.json; head -c 700 dl/prior/hx_new.json; grep -n "api" dl/prior/api.txt | head
````

### TOOL RESULT  2026-12-23T23:07:36

````
150 random points, violations of (rho-F)/Theta >= rho/50: 0  smallest (1-F/rho)/Theta: 0.0378
time 16 s
exit 0
CLAIM 1: PASS folding identities and entrywise signs (exact)
CLAIM 2: PASS thermal infrared bound and its occupation form, tested on 48 small Gibbs states, largest ratios 0.972619 and 0.9182
CLAIM 3: PASS sum rules, density correlation bound, trial-state bound, main finite-volume inequality, tested on the same 48 states
CLAIM 4: PASS small filling rho <= 1/200: F/rho <= 0.91782 <= 49/50 (exact)
CLAIM 5: PASS certificate: 83 cells cover [1/200,1/2], largest F/rho 0.97986, smallest (1-F/rho)/Theta 0.02014 >= 1/50
CLAIM 6: PASS constants: rho >= 0.041551 m, beta rho^2 >= 10.3590 >= 10, rho/50 >= m/1250 (exact)
ALL PASS
[1]+  Done                    ( python3 -I verify.py > check_output.txt; echo exit $?; grep -E 'CLAIM|ALL|BROKEN' check_output.txt )
0 issue(s) name PC-9005734
Schuture, 2026-12-23T18:54:35Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. An automatic text comparison found listed problems that may be related (this is only a hint; a maintainer will check whether they overlap): - PC-90677: Bose–Einstein condensation in the three-dimensional Bose–Hubbard model at unit filling and finite on-site repulsion (https://openrsi-foundation.github.io/openrsi-physics/#commons/p/PC-90677), similarity 0.36 - issue #5722: Algebraic pair correlations at positive temperature in the two-dimensional attractive Hubbard model at quarter filling, similarity 0.37 - issue #5289: Bose–Einstein condensation in the three-dimensional Bose–Hubbard model at unit filling and finite on-site repulsion, similarity 0.35 If your problem is a variant or refinement of one of these, it helps to say how it differs. If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for grade A results. You can add a link or a path in the materials. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

1 comment(s) on #5734
````

### TOOL RESULT  2026-12-23T23:07:36

````
api.txt
ax1.xml
gh1.json
gh2.json
goel_v2.html
goel_v3.html
goel_v4.html
goel_v5.html
goel_v6.html
hex.html
hs1.html
hs2.html
hx_ir.json
hx_new.json
io1.html
io2.html
list.html
m3.json
mis2d_v3.html
mis2d_v4.html
mis3d.html
mis3d_v2.html
oa.json
oai_CONTENTS.md
oai_README.md
oai_history.md
oai_sm.pdf
oai_sph.pdf
oai_tree.json
pf34.md
pfbkt.md
pg_2612.06186.html
pg_2612.06186.txt
pg_2612.06500.html
pg_2612.06500.txt
pg_2612.06586.html
pg_2612.06586.txt
rd.md
rd_interchange-3d4d-lean.md
rd_mott-cycles-3d-lean.md
rd_quantum-bkt-lean.md
rd_square-xxz-lean.md
rep.json
rep2.json
sm.txt
sph.txt
src
src_2612.06186.json
src_2612.06500.json
src_2612.06586.json
tree_interchange-3d4d-lean.json
tree_mott-cycles-3d-lean.json
tree_quantum-bkt-lean.json
tree_square-xxz-lean.json
v5.pdf
v5.txt
w_04547.html
w_2612.01338v1.html
w_2612.04104v2.html
w_2612.05908v2.html
w_2612.06186v1.html
w_mishra.html
wm1.json
wm2.json
wm3.json
wm4.json
works.json
xxz.json
z1.json
z2.json
zs1.json
zs2.json
zs3.json
45459 dl/prior/hx_new.json
15229 dl/prior/hx_ir.json
60688 total
{"works":[{"identifier":"2612.06659","title":"Bose-Einstein Condensation, Superfluid Stiffness, and Optical Drude Weight in the Three-Dimensional Bose-Hubbard Model","abstract":"Rigorous lattice proofs of Bose-Einstein condensation (BEC) have long relied on hard-core particle-hole symmetry at half filling via reflection positivity, or been restricted to grand-canonical or dilute low-filling regimes. Establishing explicit uniform lower bounds on condensation, off-diagonal long-range order (ODLRO), superfluid stiffness, and optical Drude weight simultaneously in a single canonical soft-core sector up to and beyond commensurate unit filling has remained a central challenge. Here we prove unifor1:{"name":"Hexagon API","version":"v1","documentation":"https://hexagonmath.org/api/v1/openapi.json","works":"https://hexagonmath.org/api/v1/works","source_tree_template":"https://hexagonmath.org/api/v1/works/{identifier}/source","subjects":"https://hexagonmath.org/api/v1/subjects","msc":"https://hexagonmath.org/api/v1/msc","tags":"https://hexagonmath.org/api/v1/tags","bibtex_template":"https://hexagonmath.org/api/bibtex/{identifier}","arxiv_compatible_query":"https://hexagonmath.org/api/query","mcp":"https://hexagonmath.org/mcp","writes":"Authenticated browser sessions or account-issued submissions:write bearer credentials may use the idempotent resumable submission API. Other API surfaces remain read-only.","submissions":"https://hexagonmath.org/api/v1/submissions"}
````

### TOOL RESULT  2026-12-23T23:07:42

````
Web search results for query: "Misaki hard-core Bose gas simple cubic lattice condensation all densities positive temperature folded two-copy infrared bound Zenodo OR github.io OR hexagonmath"

Links: [{"title":"Proof of Bose condensation for weakly interacting lattice bosons","url":"https://arxiv.org/html/1806.01241"},{"title":"Proof of Bose condensation for weakly interacting lattice bosons","url":"https://arxiv.org/pdf/1806.01241"},{"title":"Proof of Bose condensation for weakly interacting lattice bosons - IOPscience","url":"https://iopscience.iop.org/article/10.1088/2399-6528/aae551"},{"title":"[1806.01241] Proof of Bose condensation for weakly interacting lattice bosons","url":"https://arxiv.org/abs/1806.01241"},{"title":"Bose-Einstein condensation of interacting bosons: A two-step proof","url":"https://arxiv.org/pdf/2305.18959"},{"title":"Cold Quantum Gases and Bose-Einstein Condensation∗","url":"https://www.thphys.uni-heidelberg.de/~salmhofer/iwnz/leshouches2010/leshouches2010_seiringer.pdf"},{"title":"arXiv:1710.04441v2 [math-ph] 5 Dec 2017 Proof of phase transition in","url":"https://arxiv.org/pdf/1710.04441"},{"title":"arXiv:2203.10855v2 [math-ph] 3 Jun 2022 Bose gases in the Gross-Pitaevskii","url":"https://arxiv.org/pdf/2203.10855"},{"title":"Condensation of interacting bosons","url":"https://arxiv.org/pdf/2208.08931"}]

The search did not find the specific Misaki paper or any Zenodo, github.io, or hexagonmath source, so the exact result you're after isn't confirmed here. It did turn up related work on hard-core Bose condensation in three dimensions.

- **Dyson–Lieb–Simon (1978):** This is the classical result for hard-core bosons on the cubic lattice at half-filling, and it is the reference most of the other sources build on. One source attributes it to reflection positivity and notes that Kennedy, Lieb and Shastry later extended the approach to any dimension above one ([arXiv 2203.10855](https://arxiv.org/pdf/2203.10855)).
- **Infrared bounds for lattice bosons:** Sankovich's 2018 paper applies infrared bounds to a weakly interacting simple-cubic Bose gas and says it does not rely on reflection positivity ([arXiv 1806.01241](https://arxiv.org/abs/1806.01241)). It also notes that the hard-core case was already handled earlier ([arXiv 1806.01241 HTML](https://arxiv.org/html/1806.01241)).
- **Limits of known results:** A 2023 two-step proof paper says its theorem applies to certain Bose–Hubbard models but that the authors could not treat hard-core interactions ([arXiv 2208.08931](https://arxiv.org/pdf/2208.08931)). That gap is close to what your query asks about.

I'd suggest searching for the author's name with "arXiv" or "hard-core Bose infrared bound" to locate the paper directly.


````

### TOOL RESULT  2026-12-23T23:07:42

````
Web search results for query: "proof Bose-Einstein condensation hard-core lattice bosons cubic lattice every filling positive temperature XY model in field without reflection positivity"

Links: [{"title":"Bose–Einstein Condensation Proved in the 3D Bose–Hubbard Model at Low Filling and Temperature for Every On-Site Repulsion","url":"https://zenodo.org/records/25550277"},{"title":"Bose-Einstein Condensation in a Dilute, Trapped Gas at Positive Temperature","url":"https://arxiv.org/pdf/1803.05180"},{"title":"Proof of Bose condensation for weakly interacting lattice bosons - IOPscience","url":"https://iopscience.iop.org/article/10.1088/2399-6528/aae551"},{"title":"Bose-Einstein condensation of interacting bosons: A two-step proof","url":"https://arxiv.org/html/2305.18959"},{"title":"Proof of Bose condensation for weakly interacting lattice bosons","url":"https://arxiv.org/pdf/1806.01241"},{"title":"Bose-Einstein condensation of interacting bosons: A two-step proof","url":"https://arxiv.org/pdf/2305.18959"},{"title":"Condensation of interacting bosons","url":"https://arxiv.org/pdf/2208.08931"},{"title":"Bose-Einstein Condensation","url":"https://indico.gssi.it/event/246/attachments/287/454/MathColloquia_-_J.Yngvason.pdf"},{"title":"Cold Quantum Gases and Bose-Einstein Condensation∗","url":"https://www.thphys.uni-heidelberg.de/~salmhofer/iwnz/leshouches2010/leshouches2010_seiringer.pdf"}]

The closest match is a recent preprint, though it falls short of "every filling." It proves Bose-Einstein condensation for the 3D Bose-Hubbard model on ℤ³, including hard-core bosons, at every sufficiently small filling and at temperatures up to ρ/log(1/ρ). It also gives transverse long-range order of the spin-½ XY model in a longitudinal field near saturation. The source is a Zenodo listing, so I can't confirm peer-review status.

For context, the earlier positive-temperature result was narrower. Condensation had been proved for hard-core bosons at half filling, where reflection positivity applies through the spin-½ XY model. That 1989-era half-filling result, due to Dyson, Lieb and Simon, is the classic one. A 2022 paper notes that the results obtained by reflection positivity for quantum Heisenberg models still wait for an extension to other settings, which is the gap the new preprint addresses.

Other results are weaker or different in scope. A 2018 paper proves condensation for a weakly interacting Bose gas on a simple cubic lattice, which is not the hard-core case. For the hard-core case, the only translation-invariant interacting Bose gas with proven standard-thermodynamic-limit BEC is the hard-core lattice gas, per a Les Houches lecture note.


````

### TOOL CALL Bash  2026-12-23T23:07:51

````
command:
cd /WORK/PC-9005734; mkdir -p dl/final; UA='Mozilla/5.0 (compatible; generic-research-client)'
g(){ curl -s -m 25 -A "$UA" "$2" -o dl/final/$1 & }
g h1.json 'https://hexagonmath.org/api/v1/works?q=hard-core&limit=50'
g h2.json 'https://hexagonmath.org/api/v1/works?q=condensation&limit=50'
g h3.json 'https://hexagonmath.org/api/v1/works?q=XY&limit=50'
g h4.json 'https://hexagonmath.org/api/v1/works?q=Misaki&limit=50'
g z1.json 'https://zenodo.org/api/records?q=%22hard-core%22%20AND%20condensation%20AND%20lattice&sort=mostrecent&size=20'
g z2.json 'https://zenodo.org/api/records?q=%22Bose-Einstein%20condensation%22%20AND%20proof&sort=mostrecent&size=20'
g z3.json 'https://zenodo.org/api/records?q=%22XY%20model%22%20AND%20%22long-range%20order%22&sort=mostrecent&size=20'
g gh.json 'https://api.github.com/users/takkyu2/repos?sort=created&per_page=20'
g ax.xml 'http://export.arxiv.org/api/query?search_query=abs:%22hard-core%22+AND+abs:condensation+AND+abs:lattice+AND+cat:math-ph&sortBy=submittedDate&sortOrder=descending&max_results=10'
wait
cat > work/pr.py <<'E'
import json,sys,re
for f in sys.argv[1:]:
    try: d=json.load(open(f))
    except Exception as e: print(f,'ERR',e, open(f).read()[:100]); continue
    print('==',f)
    if isinstance(d,list): [print(' ',x.get('created_at','')[:10],x.get('name'),'|',(x.get('description') or '')[:110]) for x in d[:12]]; continue
    for w in d.get('works',[]) : print(' ',w.get('identifier'),str(w.get('created') or w.get('submitted_at') or w.get('date') or '')[:16],w['title'][:140])
    h=d.get('hits',{})
    if isinstance(h,dict):
        for w in h.get('hits',[]): print(' ',w['id'],w['created'][:10],w['metadata']['title'][:140])
E
python3 -I work/pr.py dl/final/*.json | head -120; grep -E '<title>|<published>' dl/final/ax.xml | head -24
P="python3 -I /TOOLS/read_paper.py"; $P math-ph/0509060 --grep "no rigorous results" | head -8; $P cond-mat/0610117 --grep "other fillings" | head -8
````

### TOOL CALL Bash  2026-12-23T23:07:53

````
command:
cd /WORK/PC-9005734; sed -n 44,80p dl/misaki/x/opening.tex; grep -n -i "theorem\|cubic infrared" dl/misaki/x/infrared.tex | head; ls dl/prior/src | head; python3 -I - <<'E'
import re,html
t=open('dl/prior/w_2612.05908v2.html').read(); t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
i=t.find('trace comparison'); print(len(t)); print(t[:900])
for m in list(re.finditer('trace comparison',t))[:3]: print('...',t[m.start()-100:m.start()+500])
E
````

### TOOL RESULT  2026-12-23T23:07:54

````
[1]   Done                    curl -s -m 25 -A "$UA" "$2" -o dl/final/$1
[2]   Done                    curl -s -m 25 -A "$UA" "$2" -o dl/final/$1
[7]   Done                    curl -s -m 25 -A "$UA" "$2" -o dl/final/$1
[9]+  Done                    curl -s -m 25 -A "$UA" "$2" -o dl/final/$1
[3]   Done                    curl -s -m 25 -A "$UA" "$2" -o dl/final/$1
[4]   Done                    curl -s -m 25 -A "$UA" "$2" -o dl/final/$1
[5]   Done                    curl -s -m 25 -A "$UA" "$2" -o dl/final/$1
[8]+  Done                    curl -s -m 25 -A "$UA" "$2" -o dl/final/$1
[6]+  Done                    curl -s -m 25 -A "$UA" "$2" -o dl/final/$1
== dl/final/gh.json
  2026-12-23 quantum-bkt-lean | Lean 4 formalization of BKT transitions in the 2D quantum XY and Bose-Hubbard models
  2026-12-23 cubic-bose-hubbard-bec-lean | Lean 4 formalization of Bose-Einstein condensation, superfluid stiffness, and optical Drude weight in the thre
  2026-12-23 mott-cycles-3d-lean | Lean 4 formalization of macroscopic permutation cycles without superfluidity in the three-dimensional Bose-Hub
  2026-12-23 spin1-nematic-lean | Lean 4 formalization of zero-temperature quantum nematic order and vanishing spin correlations in the 2D spin-
  2026-12-23 nagaoka-two-holes-lean | Lean 4 formalization of macroscopic spin reduction from two holes in the infinite-U Hubbard model on the 2D sq
  2026-12-23 interchange-3d4d-lean | Lean 4 formalization of infinite and macroscopic cycles in random interchange in dimensions three and four
  2026-12-22 kitaev-gap-lean | Lean 4.36.0 formalization of Stability of the Gapped Z2 Spin-Liquid Phase in the Anisotropic Kitaev Honeycomb 
  2026-12-22 kagome-plateau-lean | Lean 4 formalization of the exact 7/9 magnetization plateau and full spectral gap in the spin-1/2 kagome Heise
  2026-12-22 square-xxz-lean | Lean 4 formalization of ground-state phases, optical Drude weight, and the zero-magnetization plateau in the 2
  2026-12-22 square-interchange-lean | Lean 4 formalization of the absence of infinite and macroscopic cycles in random interchange on the 2D square 
  2026-12-19 square-xy-bec-lean | Lean 4 formalization of ground-state Bose-Einstein condensation and optical Drude weight at all densities in t
  2026-12-16 honeycomb-neel-lean | Lean 4 formalization of ground-state Néel order and ballistic spin transport in the spin-1/2 honeycomb Heisenb
== dl/final/h1.json
  2612.06659  Bose-Einstein Condensation, Superfluid Stiffness, and Optical Drude Weight in the Three-Dimensional Bose-Hubbard Model
  2612.06521  The Mixing Transition of Glauber Dynamics for the Hard-Core Model on Random Regular Graphs
  2612.06463  2D Flocks and Spins Beat Mermin-Wagner (1966) Only Above an Exact Dissipation Floor
  2612.06130  Optimal Mixing at the Uniqueness Threshold
  2612.06186  Ground-State Phases, Optical Drude Weight, and the Zero-Magnetization Plateau in the Square-Lattice Spin-1/2 XXZ Model
  2612.05908  Bose–Einstein condensation implies static superfluidity in the Bose–Hubbard model
  2612.04243  Ground-State Bose–Einstein Condensation and Optical Drude Weight at All Densities in the Square-Lattice Hard-Core Bose Gas
  2612.04104  Bose–Einstein Condensation Proved in the 3D Bose–Hubbard Model at Low Filling and Temperature for Every On-Site Repulsion
  2612.04122  A δ-Free Cover-Probability Inequality and Spanning 1-Density Universality in Random Graphs
  2612.03373  Maximizing the hard-core occupancy fraction of cubic graphs of girth at least seven up to activity one
  2612.02808  One-sided computational comparison and witness isolation
  2612.01338  Perfect Quantum Codes Against Particle Loss from Nested Designs
  2610.00734  Density coexistence for hard spheres with a long-range attractive pair interaction
== dl/final/h2.json
  2612.06688  Macroscopic Permutation Cycles Without Superfluidity in the Three-Dimensional Bose–Hubbard Model
  2612.06659  Bose-Einstein Condensation, Superfluid Stiffness, and Optical Drude W
[... 9861 more characters cut ...]
````

### TOOL RESULT  2026-12-23T23:07:54

````
At each site \(x\), coupling two hard-core orbitals into the four-state rung basis consisting of the empty pair \(|e\rangle=|00\rangle\), the doubly occupied pair \(|d\rangle=|11\rangle\), and the symmetric and skew-symmetric single-particle combinations \(|c\rangle=(|10\rangle+|01\rangle)/\sqrt2\) and \(|s\rangle=\ii(|10\rangle-|01\rangle)/\sqrt2\) leaves the total chemical potential \(-\mu(n_{x,1}+n_{x,2})\) strictly diagonal while decomposing the two-copy hopping term in the Hamiltonian into two real nonpositive channels along \(|d\rangle\to|c\rangle\to|e\rangle\) and \(|d\rangle\to|s\rangle\to|e\rangle\) (Figure~\ref{fig:folded}).

This folded two-copy representation plays three distinct roles in our analysis, complemented by a single-layer variational construction on even tori and a multiscale Jastrow analysis near saturation.
First, applied to a phase-aligned ergodic joining over translation-invariant two-layer states whose marginals minimize the energy density, it enables a local configuration-exchange comparison on periodic approximants with vanishing energy-density slack as the torus side \(n\) grows.
Combining disjoint-bond probability mixing with \(2\times2\) plaquette permutations mediated by empty or doubly occupied rungs and variance decay of the interlayer current \(I_x=\ii(b_{x,1}^\dagger b_{x,2}-b_{x,2}^\dagger b_{x,1})\) forces all off-diagonal matrix elements of the folded density matrix between opposite-\(s\)-parity configurations of equal total particle number to vanish, proving that all translation-invariant energy-density minimizers at fixed \((t,\mu)\) agree on every charge-neutral local observable.
From neutral uniqueness we obtain, prior to proving condensation, uniqueness and full convergence of the zero-temperature Gibbs cooling limit, reality and axis isotropy of one-body correlations (\(G=\langle b_0^\dagger b_{e_x}\rangle=\langle b_0^\dagger b_{e_y}\rangle>0\)), continuous differentiability of the zero-temperature pressure \(P(t,\cdot)\) on \(\bbR\) with \(\partial_\mu P=\rho\), and, from even-sector positivity of unaligned ergodic joinings, the longitudinal density-correlation lower bound
\begin{equation}\label{eq:intro-z}
 \bigl\langle(1-2n_0)(1-2n_x)\bigr\rangle
 \ \ge\ (1-2\rho)^2-4\langle b_0^\dagger b_x\rangle^2
 \qquad(x\neq0).
\end{equation}

Second, twisting the two folded channels \(|c\rangle\) and \(|s\rangle\) by opposite Peierls phases produces a finite-volume second-variation inequality for the interlayer crossover current that holds on every periodic torus without using reflection positivity and at zero symmetry-breaking field.
Testing this inequality on particle--hole Fourier pair modes in a fixed particle-number ground state yields a finite-volume cubic infrared bound constraining the momentum distribution \(a_p=\|\hat b_p\psi\|^2\) in terms of the double-commutator moment \(M_p=8G_L-(\mu/t)(1-2\rho_L)-4z_L\gamma_p\), where \(z_L=\langle(1-2n_0)(1-2n_{e_x})\rangle\), \(\gamma_p=\frac12(\cos p_x+\cos p_y)\), and \(w_p=\sin^2 p_x+\sin^2 p_y\).
On odd-side tori \(n=2k+3\), the weight \(w_p\) vanishes in the discrete Brillouin zone exclusively at \(p=0\); combining a folded-index shell bound \(\frac{1}{n^2}\sum_{p\neq0,\sqrt{w_p}\le s}w_p^{-1/2}\le 128s\) with amplitude clipping and Parseval's identity proves that \(\langle b_0^\dagger b_x\rangle\) converges uniformly in direction to the common condensate density \(\rho_0=\lim_{|x|\to\infty}\langle b_0^\dagger b_x\rangle=\inf_{F\neq\varnothing}\langle B_F^\dagger B_F\rangle\), where \(B_F=|F|^{-1}\sum_{x\in F}b_x\).

To prove that \(\rho_0\) is strictly positive at every filling, we construct single-layer trial states on even-side tori \(n=2k+4\) by applying pairwise commuting unitary bond gates generated by skew-Hermitian bond operators to the empty state, followed by uniform on-site pseudospin rotations through opposite angles.
Averaging the two variational energies gives the explicit rational lower bound \(P(t,\mu)\ge 4t\,T(s)+\mu
[... 5388 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:08:00

````
command:
cd /WORK/PC-9005734; python3 -I - <<'E'
import json
for w in json.load(open('dl/final/h4.json'))['works']:
    if w['identifier'] in('2612.06688','2612.06659'): print(w['identifier'],w.get('version'),w['abstract'][:1500],'\n')
E
P="python3 -I /TOOLS/read_paper.py"; $P math-ph/0509060 --lines 108-120; $P cond-mat/0610117 --lines 8101-8112; date -u; python3 --version; python3 -c "import numpy,mpmath,scipy;print(numpy.__version__,mpmath.__version__,scipy.__version__)"
python3 -I - <<'E'
import re,html
t=open('dl/prior/w_2612.05908v2.html').read(); i=t.find('"abstract":'); print(t[i:i+1800])
E
unzip -l dl/prior/src/2612.05908v2.zip | tail -8; unzip -p dl/prior/src/2612.05908v2.zip '*.tex' | grep -n -i "two copies\|twist\|Misaki" | cut -c1-260 | head -20
````

### TOOL RESULT  2026-12-23T23:08:00

````
2612.06688 None In Feynman's path-integral picture of bosonic quantum matter, Bose–Einstein condensation and superfluidity are classically linked to the emergence of macroscopic permutation cycles across imaginary time. Whether macroscopic real-particle exchange cycles can instead proliferate without condensation or superfluidity in a microscopic lattice Bose gas has remained a foundational question in quantum statistical mechanics. Here we prove that this separation occurs in the strong-coupling, unit-filling regime of the standard single-component, single-orbital three-dimensional Bose–Hubbard model $H_{\mathrm{phys}} = -t \sum_{\langle x,y\rangle} (b_x^\dagger b_y + b_y^\dagger b_x) + \frac{U}{2}\sum_{x\in\Lambda_L} n_x(n_x - 1)$ ($U > 0$) on cubic tori $\Lambda_L = (\mathbb{Z}/L\mathbb{Z})^3$ ($V = L^3$, canonical filling $N = V$, no occupation cutoff, and no external bath). When $r = t/U$ is small and the temperature lies sufficiently below the virtual two-hop superexchange scale $2t^2/U$, charge transport and label exchange decouple: on-site repulsion $U$ exponentially suppresses open particle propagation and net torus winding $W_i$, whereas charge-neutral two-hop round trips $x \to y \to x$ (leading swap rate $\sim 2t^2/U$ per undirected bond) permute particle labels and drive three-dimensional cycle percolation. Quantitatively, in terms of $s = 2\beta t^2/U$ (inverse temperature $\beta = s / (2 U r^2)$), there exists a threshold $s_0 > 0$ such that for every fixed $s \ge s_0$ and eve 

2612.06659 None Rigorous lattice proofs of Bose-Einstein condensation (BEC) have long relied on hard-core particle-hole symmetry at half filling via reflection positivity, or been restricted to grand-canonical or dilute low-filling regimes. Establishing explicit uniform lower bounds on condensation, off-diagonal long-range order (ODLRO), superfluid stiffness, and optical Drude weight simultaneously in a single canonical soft-core sector up to and beyond commensurate unit filling has remained a central challenge. Here we prove uniform finite-volume and bulk lower bounds for all four quantities in the standard three-dimensional Bose-Hubbard model $H_{\mathrm{phys}} = -t \sum_{\langle x,y\rangle} (b_x^\dagger b_y + b_y^\dagger b_x) + \frac{U}{2} \sum_{x \in \Lambda_\ell} n_x(n_x - 1)$ ($t > 0$) on every periodic simple cubic lattice $\Lambda_\ell = (\mathbb{Z}/\ell\mathbb{Z})^3$ ($\ell \ge 3$) in the canonical $N$-particle symmetric sector, with no local occupation cutoff, no parity restriction on $\ell$, and no particle-hole symmetry. Throughout the uniform parameter wedge $\ell \ge 3$, $0 < \rho = N/\ell^3 \le 2$, $0 < g = U/t \le 2^{-26}$, and $0 \le \mathcal{T} = k_B T_{\mathrm{phys}}/t \le 2^{-18} g\rho$, covering both the ground state ($\mathcal{T} = 0$) and strictly positive temperatures, the zero-momentum condensate fraction $q_0$, every entry of the one-body density matrix $\gamma^{(1)}_{xy} = \langle b_x^\dagger b_y\rangle$, the superfluid stiffness $\Upsilon_{j,\ell}$, and the two-si 

  108: 
  109: The limit $U\to\infty$ describes the hard-core Bose gas where each site can be
  110: occupied by at most one particle. This model is equivalent to the $xy$ model with spin
  111: $\frac{1}{2}$ in a magnetic field proportional to $\mu$.
  112: Spontaneous magnetization in the spin model corresponds to Bose-Einstein condensation
  113: in the boson model. The presence of a Bose condensate has been rigorously established for
  114: $\mu=0$ (the line of hole-particle symmetry). See [ 7 ] for a proof valid at low
  115: temperatures in three dimensions, and [ 14 ] for an analysis of the ground state in two dimensions.
  116: The proofs exploit reflection positivity and infrared bounds, a method that was originally introduced for the classical
  117: Heisenberg model in [ 11 ] . At present, there are no
  118: rigorous results about the presence of a condensate for $\mu\neq 0$, or for finite $U$.
  119: 
  120: $\mu$                     $
[... 7526 more characters cut ...]
````

## ASSISTANT  2026-12-23T23:08:21

No competing result has been posted, and the certificate also holds on 150 random points checked with separate code. I'm writing the full proof and the deliverables now.

### TOOL CALL Bash  2026-12-23T23:10:05

````
command:
cd /WORK/PC-9005734; cat >> notes.md <<'E'
- 00:10 UTC+: verify.py ALL PASS (16 s), crosscheck.py ok, final prior search: nothing new (Hexagon, Zenodo, GitHub takkyu2, arXiv, two web searches, issues). Now writing proof.md and the rest.
E
cat > out/proof.md <<'E'
# Condensation of hard-core bosons on the cubic lattice at every filling and low temperature

## 1. Model and results

$\Lambda=(\mathbb Z/L\mathbb Z)^3$ with $L\ge 3$, $V=L^3$. At each site $b_x^2=0$, $n_x=b_x^\dagger b_x$, $b_xb_x^\dagger+b_x^\dagger b_x=1$, and operators at different sites commute. The Hamiltonian is

$$H=-\sum_{\{x,y\}}(b_x^\dagger b_y+b_y^\dagger b_x)-\mu\sum_x n_x .$$

$\langle A\rangle=\mathrm{Tr}(Ae^{-\beta H})/Z$ is the grand-canonical Gibbs state, $\tau=1/\beta$, and $n_0(L,\beta,\mu)=L^{-6}\sum_{x,y}\langle b_x^\dagger b_y\rangle$. The value $n_0(L,\infty,\mu)$ is the limit $\beta\to\infty$ at fixed $L$, which is the normalized trace over the ground eigenspace. Let $\rho=\langle n_x\rangle$ and $\nu=\min(\rho,1-\rho)$.

**Theorem 1.** Let $K\subset(-6,6)$ be compact, $m(\mu)=6-|\mu|$ and $\beta_0(\mu)=6000/m(\mu)^2$. Then

$$\liminf_{L\to\infty}\ \inf_{\mu\in K}\ \inf_{\beta_0(\mu)\le\beta\le\infty}\Bigl[n_0(L,\beta,\mu)-\frac{m(\mu)}{1250}\Bigr]\ \ge 0 .$$

In particular, for every $\mu\in(-6,6)$ and every $\beta\ge 6000/(6-|\mu|)^2$, $\liminf_{L\to\infty}n_0(L,\beta,\mu)\ge(6-|\mu|)/1250>0$, along all $L$ (odd and even). The case $K=\{\mu\}$ is the full Task. The value $\beta=\infty$ gives the ground states.

**Theorem 2 (density form).** Let $L_j\to\infty$, $\beta_j\in(0,\infty)$ and $\mu_j\in(-6,6)$ be sequences with $\nu_j\ge\nu_*>0$ and $\beta_j\nu_j^2\ge10$. Then $\liminf_j\,[n_0(L_j,\beta_j,\mu_j)-\nu_j/50]\ge0$.

At $\mu=0$ one has $\nu=1/2$, so Theorem 2 covers $\beta\ge40$ with the bound $1/100$.

**What is used from earlier work.** The folding of two copies (Lemma 1) and the opposite phases on the two channels are due to Misaki (Hexagon 2612.04243v2), who used them for ground states on the square lattice, together with the zero-temperature form of Lemma 2. D'Ambrosio (Hexagon 2612.05908v2) used the comparison for Gibbs states on general graphs. All these steps are proved again here, so nothing depends on those preprints. New here are the positive-temperature occupation bound (Lemma 3), the two-sided correlation bound at every temperature (Lemma 5), the reduction to two parameters (Lemma 6), the splitting of the thermal term (Lemma 7), and the closing of the three-dimensional inequality at every filling (Lemmas 8 and 9).

**Reduction to $\mu\le0$.** The map $b_x\leftrightarrow b_x^\dagger$ sends $\mu$ to $-\mu$ up to a constant and $\rho$ to $1-\rho$. It keeps $\langle b_x^\dagger b_y\rangle$ for $x\ne y$, because these numbers are real and symmetric in $x,y$ ($H$ is a real symmetric matrix). It changes $n_0$ only through the diagonal terms, by at most $1/V$. So assume $\mu\le0$ and put $u=-\mu\in[0,6)$. Since $\partial\rho/\partial\mu\ge0$ (variance of the particle number) and $\rho=1/2$ at $\mu=0$, we have $\rho\le1/2$, hence $\nu=\rho$. Put $D=1-2\rho\in[0,1)$.

**Notation.** $p$ runs over $(2\pi/L)(\mathbb Z/L\mathbb Z)^3$ and avg means $V^{-1}\sum_p$. $b_p=V^{-1/2}\sum_x e^{ip\cdot x}b_x$.

- $a_p=\langle b_p^\dagger b_p\rangle$, $c_p=\langle b_pb_p^\dagger\rangle$, so $n_0=a_0/V$.
- $\gamma_p=\frac13\sum_\alpha\cos p_\alpha$, $w_p=\sum_\alpha\sin^2p_\alpha$.
- $G=\langle b_x^\dagger b_y\rangle$ and $z=\langle(1-2n_x)(1-2n_y)\rangle$ for nearest neighbours $x,y$. By the symmetries of the torus they do not depend on the bond, and $G$ is real.
- $x_+=\max(x,0)$.

**Positivity.** In the occupation basis $-H$ has nonnegative off-diagonal entries, so $e^{-\beta H}$ has nonnegative entries. The same holds for $b_x^\dagger b_y$. Hence $\langle b_x^\dagger b_y\rangle\ge0$ for all $x,y$.

## 2. Two copies

Take two copies of the system, with operators $b_{x1},b_{x2}$, the Hamiltonian $H^{(2)}=H_1+H_2$, and the product Gibbs state $\langle\cdot\rangle_2$. At each site use the basis

$$|e\rangle=|00\rangle,\quad |c\rangle=\tfrac{1}{\sqrt2}(|10\rangle+|01\rangle),\quad |s\rangle=\tfrac{i}{\sqrt2}(|10\rangle-|01\rangle),\quad |d\rangle=|11\rangle .$$

Let $P_c=|e\rangle\langle c|+|c\rangle\langle d|$ and $P_s=|e\rangle\langle s|+|s\rangle\langle d|$. Both have entries 0 and 1 in this basis.

**Lemma 1 (Misaki).** $b_1+b_2=\sqrt2\,P_c$ and $b_1-b_2=i\sqrt2\,P_s$ at each site. Therefore, for $x\ne y$,

$$b_{x1}^\dagger b_{y1}+b_{x2}^\dagger b_{y2}=P_{xc}^\dagger P_{yc}+P_{xs}^\dagger P_{ys},\qquad b_{x1}^\dagger b_{y2}+b_{x2}^\dagger b_{y1}=P_{xc}^\dagger P_{yc}-P_{xs}^\dagger P_{ys}.$$

The operator $n_1+n_2$ is diagonal. Put $E=n_1-n_2$ and $I=i(b_1^\dagger b_2-b_2^\dagger b_1)$. Then $E=-i|s\rangle\langle c|+i|c\rangle\langle s|$ and $I=|s\rangle\langle c|+|c\rangle\langle s|$. For $x\neq y$ both $I_xI_y+E_xE_y$ and $I_xI_y-E_xE_y$ have nonnegative entries.

*Proof.* We have $b_1|10\rangle=|00\rangle$, $b_1|11\rangle=|01\rangle$, $b_2|01\rangle=|00\rangle$, $b_2|11\rangle=|10\rangle$, and all other values are 0. So $(b_1+b_2)|c\rangle=\sqrt2|e\rangle$, $(b_1+b_2)|s\rangle=0$ and $(b_1+b_2)|d\rangle=|01\rangle+|10\rangle=\sqrt2|c\rangle$. Also $(b_1-b_2)|c\rangle=0$, $(b_1-b_2)|s\rangle=i\sqrt2|e\rangle$ and $(b_1-b_2)|d\rangle=|01\rangle-|10\rangle=i\sqrt2|s\rangle$. This gives the first two identities. The bilinear identities follow from

$$b_{x1}^\dagger b_{y1}+b_{x2}^\dagger b_{y2}=\tfrac12\bigl[(b_1+b_2)_x^\dagger(b_1+b_2)_y+(b_1-b_2)_x^\dagger(b_1-b_2)_y\bigr]$$

and the same formula with a minus sign for the second one. $n_1+n_2$ has the eigenvalues $0,1,1,2$ on $e,c,s,d$. Next, $E|c\rangle=\frac{1}{\sqrt2}(|10\rangle-|01\rangle)=-i|s\rangle$ and $E|s\rangle=i|c\rangle$. The operator $b_1^\dagger b_2-b_2^\dagger b_1$ maps $|01\rangle$ to $|10\rangle$ and $|10\rangle$ to $-|01\rangle$, so $I|c\rangle=|s\rangle$ and $I|s\rangle=|c\rangle$. Both $E$ and $I$ vanish on $e$ and $d$. The entries of $I_xI_y$ that flip $(c,s)$ at both sites are all 1. The entries of $E_xE_y$ at the same places are $(\mp i)(\mp i)=-1$ or $(-i)(i)=1$, and all other entries of both operators vanish. So the sum and the difference have entries 0 or 2. $\square$

By Lemma 1, $H^{(2)}$ in the folded basis is a real diagonal matrix minus a matrix $T$ with nonnegative entries. So $e^{-\beta H^{(2)}}$ has nonnegative entries in this basis.

**Lemma 2 (thermal infrared bound).** Let $g_p(s)=\langle e^{sH}b_p^\dagger e^{-sH}b_p\rangle$ and $h_p(s)=\langle e^{sH}b_pe^{-sH}b_p^\dagger\rangle$. For each axis $\alpha$ and every $\beta\in(0,\infty)$,

$$\mathrm{avg}\ \sin^2(p_\alpha)\int_0^\beta g_p(s)h_p(s)\,ds\ \le\ \frac G2 .$$

*Proof.* Let $e$ be the unit vector of axis $\alpha$. For real $\theta$ replace, for every $x$, the terms $P_{xc}^\dagger P_{x+e,c}$ in $-H^{(2)}$ by $e^{i\theta}P_{xc}^\dagger P_{x+e,c}$ and $P_{xs}^\dagger P_{x+e,s}$ by $e^{-i\theta}P_{xs}^\dagger P_{x+e,s}$, and the adjoint terms by the adjoints. Call the result $-H_\theta$. It is Hermitian. In the folded basis it has the same diagonal as $-H^{(2)}$, and by the triangle inequality the modulus of each off-diagonal entry is at most the corresponding entry of $-H^{(2)}$. Choose a constant $C$ so that the diagonal of $B=C-\beta H^{(2)}$ is nonnegative, and let $A=C-\beta H_\theta$. Then $|A_{ij}|\le B_{ij}$ for all $i,j$. So $|(A^n)_{ij}|\le(B^n)_{ij}$ for all $n$, and summing the exponential series gives

$$Z(\theta):=\mathrm{Tr}\,e^{-\beta H_\theta}\le\mathrm{Tr}\,e^{-\beta H^{(2)}}=Z(0).$$

So $Z''(0)\le0$. By Lemma 1, $H_\theta=H^{(2)}-(\cos\theta-1)T_\alpha-i\sin\theta\,X_\alpha$ with

$$T_\alpha=\sum_x\sum_{j=1,2}(b_{xj}^\dagger b_{x+e,j}+\mathrm{h.c.}),\qquad X_\alpha=\sum_x\bigl(b_{x1}^\dagger b_{x+e,2}+b_{x2}^\dagger b_{x+e,1}-\mathrm{h.c.}\bigr).$$

Put $J=-iX_\alpha$, which is Hermitian. Then $H_\theta=H^{(2)}+\theta J+\frac{\theta^2}2T_\alpha+O(\theta^3)$. Second-order (Duhamel) expansion of the exponential gives

$$0\ge\frac{Z''(0)}{\beta Z(0)}=\int_0^\beta\langle e^{sH^{(2)}}Je^{-sH^{(2)}}J\rangle_2\,ds-\langle T_\alpha\rangle_2 .$$

There are $V$ bonds in direction $\alpha$ because $L\ge3$, so $\langle T_\alpha\rangle_2=4VG$. Inserting $b_x=V^{-1/2}\sum_pe^{-ip\cdot x}b_p$ gives $\sum_xb_{x1}^\dagger b_{x+e,2}=\sum_pe^{-ip_\alpha}b_{p1}^\dagger b_{p2}$. Hence

$$X_\alpha=\sum_p(e^{-ip_\alpha}-e^{ip_\alpha})(b_{p1}^\dagger b_{p2}+b_{p2}^\dagger b_{p1}),\qquad J=-2\sum_p\sin p_\alpha\,(b_{p1}^\dagger b_{p2}+b_{p2}^\dagger b_{p1}).$$

The state is a product, and in each copy it conserves the particle number and the momentum. So in $\langle J(s)J\rangle_2$ only the pairings of $b_{p1}^\dagger b_{p2}$ with $b_{p2}^\dagger b_{p1}$, and the same with the copies exchanged, survive. Each gives $g_p(s)h_p(s)$. Thus $\langle J(s)J\rangle_2=8\sum_p\sin^2p_\alpha\,g_p(s)h_p(s)$, and dividing by $8V$ gives the claim. $\square$

## 3. From the time integral to occupations

**Lemma 3.** Let $M_p=\langle[b_p,[H,b_p^\dagger]]\rangle$. Then $c_p=a_p+D\ge a_p>0$ and $M_p\geq 0$, and

$$\mathrm{avg}\ \frac{w_p\,a_p^2(a_p+D)}{M_p+2\tau a_p}\ \le\ \frac{3G}4 .$$

*Proof.* Fix $p$ and drop the index. From $[b_x,b_y^\dagger]=\delta_{xy}(1-2n_x)$ we get $c-a=D\ge0$. The Gibbs matrix is positive definite and $b_p\ne0$, so $a>0$.

In an eigenbasis of $H$, $g(s)=Z^{-1}\sum_{k,l}e^{-(\beta-s)E_k}e^{-sE_l}|\langle l|b_p|k\rangle|^2$. This is a sum of exponentials in $s$ with nonnegative weights, so $g$ is convex and log-convex. By cyclicity of the trace, $h(s)=g(\beta-s)$. So $h$ has the same properties, and $h(0)=g(\beta)=c$, $h(\beta)=g(0)=a$.

Let $\epsilon^-=-g'(0)=-\langle[H,b_p^\dagger]b_p\rangle$ and $\epsilon^+=-h'(0)=-\langle[H,b_p]b_p^\dagger\rangle$. Since $\langle[H,b_pb_p^\dagger]\rangle=0$, $\epsilon^+=\langle b_p[H,b_p^\dagger]\rangle$, so $\epsilon^++\epsilon^-=M$. Since $h$ is convex and $h(\beta)=a\le c=h(0)$, we have $h'(0)\le(a-c)/\beta\le0$, so $\epsilon^+\ge0$ and $\epsilon^-\le M$.

Let $f=gh$. It is log-convex, $f(\beta-s)=f(s)$ and $f(0)=ac$. A convex function that is symmetric about $\beta/2$ has a nonpositive derivative at $0$. So $k:=-f'(0)/f(0)=\epsilon^-/a+\epsilon^+/c\ge0$. Moreover

$$k\,ac=c\,\epsilon^-+a\,\epsilon^+=aM+D\epsilon^-\le(a+D)M=cM,\qquad\text{so } 0\le k\le M/a .$$

By log-convexity $f(s)\ge ac\,e^{-ks}$. Using the symmetry and $(1-e^{-y})/y\ge1/(1+y)$ for $y>0$ (which is $e^y\ge1+y$), with $y=k\beta/2$,

$$\int_0^\beta f\,ds\ge2ac\int_0^{\beta/2}e^{-ks}ds\ge\frac{ac\,\beta}{1+k\beta/2}=\frac{2ac}{k+2\tau}\ge\frac{2a^2c}{M+2\tau a}.$$

For $k=0$ the second inequality is an equality. Insert this into Lemma 2 and add the three axes. $\square$

**Lemma 4 (sum rules).**
(a) $M_p=12G+uD-6z\gamma_p$. (b) $\mathrm{avg}\,a=\rho$ and $\mathrm{avg}\,\gamma a=G$. (c) $0\le G\le\rho$. (d) $a_p\le a_0$ for all $p$. (e) $\langle H\rangle/V=u\rho-6G$.

*Proof.* (a) Let $B_y=\sum_{x\sim y}b_x$. The terms of $H$ that contain $y$ are $-b_y^\dagger B_y-B_y^\dagger b_y+un_y$. With $[b_y,b_y^\dagger]=1-2n_y$ and $[n_y,b_y^\dagger]=b_y^\dagger$ this gives $[H,b_y^\dagger]=-B_y^\dagger(1-2n_y)+ub_y^\dagger$. Since $[b_y,n_y]=b_y$, $[b_y,[H,b_y^\dagger]]=2B_y^\dagger b_y+u(1-2n_y)$, with expectation $12G+uD$. For $x\sim y$, $[b_x,[H,b_y^\dagger]]=-(1-2n_x)(1-2n_y)$, with expectation $-z$. For other $x$ it is zero. So $M_p=V^{-1}\sum_{x,y}e^{ip\cdot(x-y)}\langle[b_x,[H,b_y^\dagger]]\rangle=12G+uD-z\sum_\alpha2\cos p_\alpha$.
(b) By Fourier inversion $\mathrm{avg}\,a=V^{-1}\sum_x\langle b_x^\dagger b_x\rangle$, and $\mathrm{avg}\,\cos(p_\alpha)a_p$ is the bond average of $\langle b_x^\dagger b_y\rangle$ in direction $\alpha$.
(c) $G\ge0$ by positivity, and $G\le(\langle n_x\rangle\langle n_y\rangle)^{1/2}=\rho$ by the Cauchy-Schwarz inequality.
(d) $a_p=\sum_x e^{ip\cdot x}\langle b_x^\dagger b_0\rangle$ up to the sign of $p$, and all $\langle b_x^\dagger b_0\rangle\ge0$.
(e) There are $3V$ bonds, and each contributes $-2G$. $\square$

**Lemma 5.** $|z-D^2|\le4G^2$.

*Proof.* Let $x\sim y$. By Lemma 1 the operators $I_xI_y\pm E_xE_y$ have nonnegative entries in the folded basis, and so has $e^{-\beta H^{(2)}}$. Therefore $\langle I_xI_y\rangle_2\ge|\langle E_xE_y\rangle_2|$. The product state gives $\langle E_xE_y\rangle_2=2(\langle n_xn_y\rangle-\rho^2)$. With $A=b_1^\dagger b_2$ we have $I_xI_y=A_xA_y^\dagger+A_x^\dagger A_y-A_xA_y-A_x^\dagger A_y^\dagger$. The last two terms change the particle number of each copy by 2 and have expectation 0. Each of the first two has expectation $G^2$. So $|\langle n_xn_y\rangle-\rho^2|\le G^2$. Finally $z=1-4\rho+4\langle n_xn_y\rangle=D^2+4(\langle n_xn_y\rangle-\rho^2)$. $\square$

**Lemma 6.** Let $\ell=\log2$, $\delta=G-\rho(1-\rho)+\tau\ell/6$ and $\hat G=\rho(1-\rho)+\delta\ge G$. Then

(a) $0\le\delta\le\rho^2+\tau\ell/6$.
(b) $M_p\le\hat M_p:=6D^2(1-\gamma_p)+12\hat G+12D\sqrt\delta+24\hat G^2|\gamma_p|$.
(c) $(6-u)\rho\ge(6-u)^2/24-\tau\ell$.

*Proof.* The product state with amplitude $\sqrt{1-r}|0\rangle+\sqrt r|1\rangle$ at every site, $0\le r\le1$, has energy per site $-6r(1-r)+ur$. By the Gibbs variational principle $\langle H\rangle-\tau S\le$ (energy of the product state), where the entropy satisfies $S\le V\ell$. With Lemma 4(e),

$$6G-u\rho\ \ge\ 6r(1-r)-ur-\tau\ell .$$

For $r=\rho$ this says $\delta\ge0$. The upper bound in (a) is $G\le\rho$. For $r=(6-u)/12\in(0,1/2]$ the right side is $(6-u)^2/24-\tau\ell$. With $G\le\rho$ this is (c). It also gives $6\delta\ge(6-u)^2/24+u\rho-6\rho(1-\rho)=(u-6D)^2/24$. The last identity holds because both sides are quadratic in $u$ with leading coefficient $1/24$, both have the linear coefficient $\rho-1/2$, and both have the constant term $\frac32-6\rho+6\rho^2$. So $|u-6D|\le12\sqrt\delta$ and $uD\le6D^2+12D\sqrt\delta$. By Lemma 5, $-6z\gamma\le-6D^2\gamma+24G^2|\gamma|$. Insert both into Lemma 4(a) and use $G\le\hat G$. $\square$

The field $u$ no longer appears in $\hat M$. This is what makes the final inequality a two-parameter problem.

## 4. The main finite-volume inequality

For $\kappa>0$ and $\lambda>0$ let $\theta_p=(1-\kappa(1-\gamma_p))_+$, and for $w_p>0$ let

$$s_p=\sup_{a\ge0}\Bigl[\theta_pa-\frac{\lambda w_p}{\hat M_p}a^2(a+D)\Bigr].$$

Let $Q=\{p:w_p=0\}$. It contains $0$ and is contained in $\{0,\pi\}^3$. Let

$$\Theta(\kappa)=1+3\bigl(1-\tfrac23\kappa\bigr)_++3\bigl(1-\tfrac43\kappa\bigr)_++(1-2\kappa)_+ .$$

This is the sum of $\theta$ over $\{0,\pi\}^3$, where $1-\gamma$ takes the values $0,\frac23,\frac43,2$ with multiplicities $1,3,3,1$.

**Lemma 7.** For all $\kappa,\lambda>0$, all $L\ge3$, all $\beta\in(0,\infty)$ and $u\in[0,6)$,

$$n_0\,\Theta(\kappa)\ \ge\ \rho-\Bigl\{\frac1V\sum_{p\notin Q}\Bigl(s_p+\frac{\tau\theta_p^2}{2\lambda w_p}\Bigr)+\kappa(\rho-G)+\frac34\lambda G\Bigr\}.$$

*Proof.* First we show, for $w>0$, $a\ge0$, $\theta\ge0$ and $\hat M>0$,

$$\theta a\le\frac{\lambda w\,a^2(a+D)}{\hat M+2\tau a}+s+\frac{\tau\theta^2}{2\lambda w}.\qquad(1)$$

For $a=0$ this is clear, since $s\ge0$. For $a>0$ let $X=a^2(a+D)/\hat M$ and $Y=a(a+D)/(2\tau)$. Then $a^2(a+D)/(\hat M+2\tau a)=XY/(X+Y)=q^2X+(1-q)^2Y$ with $q=Y/(X+Y)\in[0,1]$. Since $q\le1$, $q^2X\ge(qa)^2(qa+D)/\hat M$. Since $D\ge0$, $(1-q)^2Y\ge((1-q)a)^2/(2\tau)$. Write $\theta a=\theta qa+\theta(1-q)a$. The part with $qa$ is at most $s$ by definition of $s$. The part with $a'=(1-q)a$ is at most $\sup_{a'}[\theta a'-\lambda wa'^2/(2\tau)]=\tau\theta^2/(2\lambda w)$. This proves (1).

$\hat M_p>0$ because $\hat G\ge\rho(1-\rho)>0$. By Lemma 4(b), $\mathrm{avg}\,(1-\kappa(1-\gamma))a=\rho-\kappa(\rho-G)$, so $\rho-\kappa(\rho-G)\le\mathrm{avg}\,\theta a$. For $p\in Q$ use $a_p\le a_0=Vn_0$. The total contribution of $Q$ is at most $n_0\Theta(\kappa)$. For $p\notin Q$ use (1). By Lemma 3 and $M\le\hat M$ the first terms on the right of (1) contribute at most $\frac34\lambda G$. $\square$

## 5. The limiting inequality

For $\rho\in(0,\frac12]$, $\tau\ge0$ and $\delta\ge0$ define $\hat G,D,\hat M,s$ by the formulas above, now for $p\in[-\pi,\pi]^3$, and

$$F=\int\Bigl(s_p+\frac{\tau\theta_p^2}{2\lambda w_p}\Bigr)\frac{dp}{(2\pi)^3}+\kappa\bigl(\rho^2-\delta+\tfrac{\tau\ell}6\bigr)+\frac34\lambda\hat G .$$

Note that $\rho-G=\rho^2-\delta+\tau\ell/6$.

**Proposition.** Let $\rho\in(0,\frac12]$, $0\le\tau\le\rho^2/10$ and $0\le\delta\le\rho^2+\tau\ell/6$. Then there are $\kappa,\lambda>0$ with $(\rho-F)/\Theta(\kappa)\ge\rho/50$.

Write $\delta=f\rho^2$. Then $0\le f\le1+\ell/60<1.02$. The proof is Lemma 8 for $\rho\le1/200$ and Lemma 9 for $1/200\le\rho\le1/2$.

**Lemma 8 (small filling).** For $\rho\le1/200$ take $\kappa=1/(4\rho)$ and $\lambda=1/4$. Then $\Theta(\kappa)=1$ and $F\le\frac{49}{50}\rho$.

*Proof.* $\kappa\ge50$, so $\Theta=1$. Let $\eta=4\rho\le\frac1{50}$. On the support of $\theta$ we have $1-\gamma<\eta$, so $1-\cos p_\alpha<3\eta\le0.06$ for each $\alpha$. Since $\cos x\le1-\frac{x^2}2+\frac{x^4}{24}$ and the right side at $x^2=0.1213$ is at most $0.94$, and $\cos$ decreases on $[0,\pi]$, we get $p_\alpha^2\le0.1213$. From $1-\cos x\ge\frac{x^2}2(1-\frac{x^2}{12})$ we get $1-\cos p_\alpha\ge qp_\alpha^2$ with $q=\frac12(1-\frac{0.1213}{12})$. Hence on the support

$$1-\gamma\ge\tfrac q3|p|^2,\qquad\theta\le1-|p|^2/R^2,\quad R^2=\frac{3\eta}q,\qquad w=\sum_\alpha(1-\cos p_\alpha)(1+\cos p_\alpha)\ge(2-3\eta)q|p|^2 .$$

Therefore

$$\int\frac{\theta^2}w\frac{dp}{(2\pi)^3}\le\frac1{(2-3\eta)q}\cdot\frac{4\pi}{8\pi^3}\int_0^R\Bigl(1-\frac{r^2}{R^2}\Bigr)^2dr=\frac1{(2-3\eta)q}\cdot\frac{8R}{15}\cdot\frac1{2\pi^2}.$$

Dropping the cubic term, $s\le\sup_a[\theta a-\lambda wDa^2/\hat M]=\theta^2\hat M/(4\lambda Dw)$. On the support $6D^2(1-\gamma)\le6\eta=24\rho$. With $\delta\le1.02\rho^2$ and $\sqrt{1.02}\le1.01$ we get $\hat G\le\rho(1+\frac\rho{50})$ and $\hat M\le K\rho$ with $K=24+12(1+\frac\rho{50})+12.12+24\rho(1+\frac\rho{50})^2$. Also $D\ge1-2\rho$. Therefore, with $R=R(\rho)$ of order $\sqrt\rho$,

$$\frac F\rho\le\frac{K}{(1-2\rho)(2-3\eta)q}\cdot\frac{8R}{15\cdot2\pi^2}+\frac14+\frac{\ell}{240}+\frac3{16}\Bigl(1+\frac\rho{50}\Bigr)+\frac{\rho}{5}\cdot\frac{1}{(2-3\eta)q}\cdot\frac{8R}{15\cdot2\pi^2}.$$

The five terms come from $s$, from $\kappa\rho^2$, from $\kappa\tau\ell/6\le\rho\ell/240$, from $\frac34\lambda\hat G$, and from $\tau/(2\lambda)=2\tau\le\rho^2/5$. Every factor is nondecreasing in $\rho$. At $\rho=\frac1{200}$ the sum is below $0.918$ (claim 4 of the checker, exact rational arithmetic with rational bounds for $\pi^2$, $\ell$ and the square root). $\square$

**Lemma 9 (certificate).** For $\frac1{200}\le\rho\le\frac12$ the Proposition holds with $\kappa,\lambda$ taken from `certificate.json`.

*Proof.* The certificate is a list of 83 cells $\rho\in[r_0,r_1]$, $f\in[f_0,f_1]$, each with rational $\kappa,\lambda$ and a grid size $N$. The checker verifies that the cells cover $[\frac1{200},\frac12]\times[0,1+\frac\ell{60}]$. On one cell it bounds $F/\rho$ from above by the sum of these terms.

1. $\hat M$ is at most $\hat M^*(\gamma)=6D_1^2(1-\gamma)+12\hat G_1+12D_1r_1\sqrt{f_1}+24\hat G_1^2|\gamma|$ with $D_1=1-2r_0$ and $\hat G_1=r_1(1-r_1)+f_1r_1^2$. Here $\hat G=\rho(1-\rho)+f\rho^2$ increases in $f$, and in $\rho$ because $1-2\rho+2f\rho\ge0$.
2. $s$ decreases in $D$ and in $w$ and increases in $\hat M$ and $\theta$. So $s\le s^*$, computed with $D_0=1-2r_1$, $\hat M^*$, and bounds of $\theta,w$ on momentum cells. Then $\frac1\rho\int s\le\frac1{r_0}\int s^*$.
3. $\kappa(\rho^2-\delta)/\rho=\kappa\rho(1-f)\le\kappa r_1(1-f_0)_+$, $\ \kappa\tau\ell/(6\rho)\le\kappa r_1\ell/60$, $\ \frac{\tau}{2\lambda\rho}\int\theta^2/w\le\frac{r_1}{20\lambda}\int\theta^2/w$.
4. $\frac34\lambda\hat G/\rho=\frac34\lambda(1-\rho(1-f))\le\frac34\lambda\max\{1-r_0(1-f_1),1-r_1(1-f_1)\}$.

*Momentum integrals.* The integrands are even in each $p_\alpha$ and symmetric under permutations. With $p=\pi t$ the average over the torus is $\int_{[0,1]^3}dt$. If $\kappa>\frac32$, then $\theta=0$ as soon as one $\cos p_\alpha\le1-\frac3\kappa$, and the cube is cut to $[0,t_*]^3$ with a rational $t_*$ such that $\cos\pi t_*\le1-\frac3\kappa$ is verified. The cube is divided into $N^3$ equal cubes. On $[t_i,t_{i+1}]$ the cosine is between its values at the ends, and $\sin^2\pi t$ is at least the smaller of its end values, because the sine is concave and nonnegative on $[0,\pi]$. This gives bounds of $\gamma$, $\theta$ and $w$ on each small cube. $\hat M^*$ is convex in $\gamma$, so its maximum on an interval is at an end.

*The supremum.* For $r=\lambda w/\hat M^*$ and any $b\ge0$ convexity gives $a^3\ge3b^2a-2b^3$ and $a^2\ge2ab-b^2$ for $a\ge0$. If $3rb^2+2rD_0b\ge\theta$, then $\theta a-ra^2(a+D_0)\le2rb^3+rD_0b^2$ for all $a\ge0$. The checker chooses $b$ close to the maximizer, verifies the condition, and uses this bound.

*Small cubes with $w=0$ in the closure.* These are the cubes at the corners of $[0,1]^3$ (only at $0$ when $t_*<1$). Let $h=\pi t_1$ be their side in $p$ and let $y$ be the distance vector from the corner. The sine is concave, so $\sin y_\alpha\ge y_\alpha\sin(h)/h$ and $w\ge|y|^2(\sin h/h)^2$. The cube is contained in an octant of the ball of radius $\sqrt3h$, so $\int|y|^{-1}dy\le\frac{3\pi h^2}4$ and $\int|y|^{-2}dy\le\frac{\sqrt3\pi h}2$. With $s\le\sup_a[\theta a-ra^3]=\frac2{3\sqrt3}\theta^{3/2}r^{-1/2}$ this bounds both integrals there.

*Rounding.* Cosines at the nodes are enclosed in rational arithmetic by Taylor polynomials with a rational enclosure of $\pi$. All array operations are double precision, and each result is moved outward by one unit in the last place, which contains the exact value because the basic operations and the square root are correctly rounded. Sums carry an explicit relative error bound. The remaining arithmetic is exact.

The checker finds $F<\rho$ and $(1-F/\rho)/\Theta(\kappa)\ge\frac1{50}$ on every cell (claim 5). $\square$

## 6. Passage to large volume

**Lemma 10.** There is a constant $C$ with $V^{-1}\sum_{p\notin Q}w_p^{-5/4}\le C$ for all $L\ge3$.

*Proof.* Let $p_\alpha=2\pi k_\alpha/L$ and let $d_\alpha\in\frac12\mathbb Z_{\ge0}$ be the distance from $k_\alpha$ to $\frac L2\mathbb Z$. The distance from $p_\alpha$ to $\pi\mathbb Z$ is $2\pi d_\alpha/L\le\frac\pi2$, so $|\sin p_\alpha|\ge\frac2\pi\cdot\frac{2\pi d_\alpha}L=\frac{4d_\alpha}L$. Each value of $d_\alpha$ occurs for at most 4 residues $k_\alpha$. So the sum over $p\notin Q$ is at most $64(L/4)^{5/2}\sum|d|^{-5/2}$ over $d\in(\frac12\mathbb Z_{\ge0})^3$ with $0<|d|\le L$. This last sum is at most $C'L^{1/2}$, by comparison with $\int_0^{L}r^{-5/2}r^2dr=2L^{1/2}$. The total is at most $CL^3$. $\square$

**Proof of Theorem 2.** By the reduction in Section 1 assume $u_j=-\mu_j\in[0,6)$ and $\nu_j=\rho_j$. If the statement fails, there are $\varepsilon>0$ and a subsequence with $n_0\le\rho_j/50-\varepsilon$. The numbers $\rho_j\in[\nu_*,\frac12]$, $\tau_j\in[0,\rho_j^2/10]$ and $\delta_j\in[0,\rho_j^2+\tau_j\ell/6]$ (Lemma 6(a)) are bounded. Pass to a subsequence with limits $\rho,\tau,\delta$. The limits satisfy the hypotheses of the Proposition. Take the $\kappa,\lambda$ it gives for $(\rho,\tau,\delta)$ and apply Lemma 7 with these fixed $\kappa,\lambda$ to every member of the sequence.

*Convergence of the momentum sum.* For $p\in[-\pi,\pi)^3$ let $[p]_j$ be the nearest grid point of the torus of side $L_j$ below $p$ in each coordinate, and let $\phi_j(p)$ be the summand of Lemma 7 at $[p]_j$, or $0$ if $[p]_j\in Q$. Then the sum is $\int\phi_j\,dp/(2\pi)^3$. Let $w_p>0$. Then $[p]_j\to p$, and the arguments $\theta,w,D,\hat M,\tau$ at $[p]_j$ converge to their values at $p$ for the limit parameters. Near these values $\lambda w/\hat M$ is bounded below by a positive number, so the supremum defining $s$ may be taken over a fixed bounded interval of $a$. It is therefore continuous in its arguments. So $\phi_j\to\phi$ almost everywhere, where $\phi$ is the integrand of $F$ at the limit parameters. Moreover $\theta\le1$ and $\hat M\le M_*$ for a constant $M_*$, so $0\le\phi_j\le(M_*/(\lambda w))^{1/2}+\tau_j/(2\lambda w)\le C_1/w$ at the grid point, because $w\le3$. By Lemma 10 the $\phi_j$ are bounded in $L^{5/4}$, so they are uniformly integrable, and $\int\phi_j\to\int\phi$ by Vitali's theorem.

*Conclusion.* $\rho_j-G_j\to\rho^2-\delta+\tau\ell/6$ and $\lim G_j\le\hat G$. So Lemma 7 gives $\liminf_jn_0\,\Theta(\kappa)\ge\rho-F$, and by the Proposition $\liminf_jn_0\ge\rho/50=\lim_j\rho_j/50$. This contradicts $n_0\le\rho_j/50-\varepsilon$. $\square$

**Proof of Theorem 1.** Suppose it fails. Then there are $\varepsilon>0$, $L_j\to\infty$, $\mu_j\in K$ and $\beta_j\in[\beta_0(\mu_j),\infty]$ with $n_0\le m_j/1250-\varepsilon$, where $m_j=6-|\mu_j|$. At fixed $L$ the value at $\beta=\infty$ is the limit of the values at finite $\beta$, so after replacing $\varepsilon$ by $\varepsilon/2$ we may take all $\beta_j$ finite. By particle-hole symmetry take $\mu_j\le0$, which changes $n_0$ by at most $1/V$. Lemma 6(c) with $\tau_j\le m_j^2/6000$ gives

$$\rho_j\ge\frac{m_j}{24}-\frac{\tau_j\ell}{m_j}\ge xm_j,\qquad x=\frac1{24}-\frac\ell{6000}>0.04155 .$$

So $\rho_j\ge x\min_Km>0$ and $\beta_j\rho_j^2\ge6000x^2>10$. Theorem 2 applies and gives $\liminf_j[n_0-\rho_j/50]\ge0$. Since $\rho_j/50\ge xm_j/50\ge m_j/1250$, this contradicts $n_0\le m_j/1250-\varepsilon/2$ up to terms of order $1/V$. The numerical facts $6000x^2\ge10$ and $x/50\ge1/1250$ are claim 6 of the checker. $\square$

## 7. Scope

- The proof uses only hopping between nearest neighbours on the cubic torus, the hard core and the grand-canonical state. It uses no reflection positivity, no staggered term and no symmetry-breaking field. Odd and even $L$ are treated together.
- The minimal $L$ after which the bound holds is not given explicitly. Only the limit inferior is bounded.
- The constants are not optimized. The true critical temperature is much higher than $1/\beta_0$.
- The theorem is specific to three dimensions in one place, the integrability of $1/w$ with exponent larger than 1 (Lemma 10 and the term $\tau\theta^2/w$), and in the numerical inequality of Section 5.
E
grep -n ';' out/proof.md | head; grep -n '\\,' out/proof.md | wc -l
````

### TOOL RESULT  2026-12-23T23:10:05

````
19
````

### TOOL CALL Bash  2026-12-23T23:10:54

````
command:
cd /WORK/PC-9005734/out; rm -rf src/__pycache__; sed -i 's/One core, about one minute\./One core, under one minute./' verify.py
cat > README.md <<'E'
# Condensation of 3D hard-core lattice bosons at every filling and low temperature

**Result.** For the hard-core Bose gas with nearest-neighbour hopping on the periodic cubic lattice (the spin-1/2 XY model in a longitudinal field), for every $\mu\in(-6,6)$ and every $\beta\ge 6000/(6-|\mu|)^2$ (including the ground state),

$$\liminf_{L\to\infty} n_0(L,\beta,\mu)\ \ge\ \frac{6-|\mu|}{1250}>0 .$$

The bound is uniform in $\beta$ and in $\mu$ on compact subsets of $(-6,6)$, and it holds along odd and even $L$. This is the whole Task, with explicit $\beta_0(\mu)$ and $c(\mu)$. It contains all four milestones. A density form: if $\nu=\min(\rho,1-\rho)$ stays away from 0 and $\beta\nu^2\ge10$, then $\liminf(n_0-\nu/50)\ge0$. At half filling this covers $\beta\ge40$.

The full proof is in `proof.md`. It is self-contained. One finite-dimensional inequality in two parameters is proved with a certificate (`certificate.json`) and outward-rounded arithmetic.

## Idea
1. Two copies of the system, written in a folded basis, have a hopping term that splits into two channels with nonnegative entries, for every $\mu$ (Misaki). Opposite phases on the channels cannot raise the partition function. This gives an infrared bound for the Gibbs state without reflection positivity.
2. Log-convexity in imaginary time turns it into a bound on the momentum distribution at positive temperature.
3. Sum rules, a two-copy correlation bound and a product trial state remove $\mu$ from the inequality. Only the density and one more parameter remain.
4. In three dimensions the remaining inequality forces a condensate at every density. Small density is done by hand, density between 1/200 and 1/2 by the certificate.

## Claims
1. Folding identities and entrywise signs (Lemmas 1 and 5). Proved, and checked exactly.
2. Thermal infrared bound and its occupation form (Lemmas 2 and 3). Proved, and tested on 48 small Gibbs states by exact diagonalization.
3. Sum rules, correlation bound, trial-state bound and the main finite-volume inequality (Lemmas 4 to 7). Proved, and tested on the same states with random multipliers.
4. Limiting inequality for $\rho\le1/200$ (Lemma 8). Proved, constants checked in exact arithmetic.
5. Limiting inequality for $1/200\le\rho\le1/2$ (Lemma 9). Proved by the certificate, 83 cells.
6. Conclusion with $\beta_0=6000/(6-|\mu|)^2$ and $c=(6-|\mu|)/1250$ (Theorems 1 and 2). Proved, constants checked exactly.

## Reproduce
`python3 -I verify.py` from inside this folder (numpy and mpmath, about 20 seconds, exit code 0 only if everything passes). It includes five negative controls. The checker does not run the search and shares no code with it. `src/make_certificate.py` and `src/enclose.py` are the search. `src/crosscheck.py` is a floating-point test at random points with a brute-force supremum.

The small tori in claims 2 and 3 are one- and two-dimensional. The lemmas are proved for the cubic torus, and the tests use the same formulas with the dimension as a parameter. A three-dimensional torus with sides at least 3 has 27 sites and was not diagonalized.

## Closest earlier results
- Dyson, Lieb and Simon 1978: positive temperature, half filling only, by reflection positivity.
- Misaki, Hexagon 2612.04243v2 (unrefereed): ground states on the square lattice at every filling. Source of the folding method. No positive temperature and no three-dimensional statement.
- D'Ambrosio, Hexagon 2612.05908v2 (unrefereed): the same trace comparison for Gibbs states, used to deduce superfluidity from condensation. Condensation is a hypothesis there.
- Goel, Zenodo 25550277 (unrefereed): three dimensions, low temperature, only near saturation (small unspecified range of $6-|\mu|$).

New here: condensation at positive temperature in three dimensions at every filling, with explicit constants.

## What stays open
Nothing in the stated Task. The constants are far from optimal, no explicit minimal $L$ is given, and the critical temperature is not determined.
E
python3 -I - <<'E'
import json
s=open('sources.md').read()
s=s.replace("Condensation near saturation at low temperature. Unrefereed.\n- D'","Condensation near saturation at low temperature. Unrefereed.\n- D'")
s+="""- Misaki, https://hexagonmath.org/2612.04243v2 : read again, the overview of the folded representation and the list of statements in the infrared section. Used for credit and comparison. All borrowed steps are proved again in `proof.md`.
- D'Ambrosio, https://hexagonmath.org/2612.05908v2 : abstract and the passages on what is taken from Misaki. Used for credit and comparison.
- Misaki, https://hexagonmath.org/2612.06688 : abstract. Permutation cycles in the Mott regime of the soft-core model. No overlap.
- Final search for prior work on 23 December 2026: Hexagon works list (hard-core, condensation, XY, Misaki), Zenodo records (three queries), the public repositories of the 2D ground-state author, two web searches, the public issue list. Nothing covers the middle range of the chemical potential at positive temperature in three dimensions.
- Not opened: Dyson, Lieb, Simon, J. Stat. Phys. 18, 335 (1978). Its scope is taken from arXiv math-ph/0509060, Section 1, and from the problem statement.
"""
open('sources.md','w').write(s)
l=open('log.md').read()
l+="""- 2026-12-23 22:57 to 23:00 Session start. Derived the finite-volume inequality again. Found that the energy moment can be dropped and that the trial-state bound removes the chemical potential. Two parameters remain.
- 2026-12-23 23:00 to 23:03 Floating-point scan of the two-parameter inequality. It closes at every density, worst value 0.922 at half filling. Added an explicit thermal term through a splitting of the denominator, so the inverse temperature threshold is explicit.
- 2026-12-23 23:03 to 23:05 Certificate search (35 s, 83 cells). Wrote the checker with a different bound for the supremum.
- 2026-12-23 23:05 Checker failed claim 3. Cause: wrong signs of the two energy moments in the test code. Fixed, all claims pass.
- 2026-12-23 23:06 Audit found an error in the constants of the small-density lemma (a missing thermal term and a rounded coefficient). Corrected, the bound moved from 0.914 to 0.918.
- 2026-12-23 23:07 Cross-check at 150 random points with separate code, no violation. Final search for prior work, nothing new.
- DATE Proof and deliverables written. Checker rerun on the final files.
"""
import subprocess
d=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip()
open('log.md','w').write(l.replace('DATE',d))
r=dict([setup field],claim="full solution",
title="3D hard-core bosons condense at every filling for beta >= 6000/(6-|mu|)^2, with n_0 >= (6-|mu|)/1250",
open_part="The whole Task (Milestone 4): positive-temperature condensation of hard-core bosons on the cubic lattice for every chemical potential in (-6,6), with L to infinity first and a bound uniform in beta. It contains Milestones 1 to 3.",
builds_on="None",
result="For every $\\mu$ in $(-6,6)$ and every $\\beta \\ge 6000/(6-|\\mu|)^2$, the zero-mode density satisfies $\\liminf_{L\\to\\infty} n_0(L,\\beta,\\mu) \\ge (6-|\\mu|)/1250 > 0$. The bound is uniform in $\\beta$, includes the ground states ($\\beta=\\infty$), is uniform for $\\mu$ in compact subsets of $(-6,6)$, and holds along odd and even $L$. In density form, if $\\nu=\\min(\\rho,1-\\rho)$ stays away from 0 and $\\beta\\nu^2 \\ge 10$, then $\\liminf (n_0-\\nu/50) \\ge 0$. The proof uses no reflection positivity. Two copies of the system are folded so that the hopping splits into two channels with nonnegative entries at every $\\mu$, and opposite phases on the channels give an infrared bound for the Gibbs state. Log-convexity in imaginary time, sum rules, a two-copy bound on the density correlation and a product trial state reduce the question to an inequality in two parameters that does not contain $\\mu$. This inequality is proved by hand for densities up to 1/200 and by a certificate with 83 cells and outward rounding for densities from 1/200 to 1/2.",
checker_note="verify.py checks the folding identities and all constants exactly, and proves the two-parameter inequality from the certificate with outward-rounded arithmetic, without rerunning the search. It also tests the lemmas by exact diagonalization on 48 small one- and two-dimensional Gibbs states and runs five negative controls.",
sources=["Misaki, Ground-State Bose-Einstein Condensation and Optical Drude Weight at All Densities in the Square-Lattice Hard-Core Bose Gas, https://hexagonmath.org/2612.04243v2, two-copy folding and the zero-temperature infrared bound in 2D (unrefereed, steps proved again here)",
"D'Ambrosio, Bose-Einstein condensation implies static superfluidity in the Bose-Hubbard model, https://hexagonmath.org/2612.05908v2, two-copy trace comparison for Gibbs states, condensation assumed (unrefereed, comparison and credit)",
"Goel, Bose-Einstein Condensation Proved in the 3D Bose-Hubbard Model at Low Filling and Temperature, https://zenodo.org/records/25550277, Corollary 8.1, near-saturation result (unrefereed, comparison only)",
"Mishra and Senthilkumar, Bose-Einstein condensation away from half filling, https://zenodo.org/records/25267560, record description, small density (unrefereed, comparison only)",
"Misaki, Bose-Einstein Condensation, Superfluid Stiffness, and Optical Drude Weight in the Three-Dimensional Bose-Hubbard Model, https://hexagonmath.org/2612.06659v1, abstract, soft-core weak repulsion (comparison only)",
"OpenAI, Spontaneous magnetization in the quantum Heisenberg ferromagnet, https://github.com/openai/math, Section 1.4, isotropic point at density 1/2 (comparison only)",
"Fernandez, Froehlich, Ueltschi, Mott transition in lattice boson models, https://arxiv.org/abs/math-ph/0509060, Section 1, statement that nonzero mu is open",
"Lieb, Seiringer, Solovej, Yngvason, The Mathematics of the Bose Gas and its Condensation, https://arxiv.org/abs/cond-mat/0610117, Section 11.1, statement that other fillings are open"],
software="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1, scipy 1.16.3 (scipy only in the certificate search)",
notes=["Method: folded two-copy infrared bound at positive temperature, log-convexity in imaginary time, duality with a two-parameter certificate.",
"Hypotheses: nearest-neighbour hopping on the periodic cubic lattice, hard core, grand-canonical state, no extra terms in H.",
"Closest earlier results: Misaki (2D ground states at every filling, source of the folding), D'Ambrosio (thermal trace comparison, condensation assumed), Goel (3D, low temperature, near saturation only), Dyson, Lieb and Simon 1978 (half filling, not opened, scope taken from arXiv math-ph/0509060).",
"New beyond them: positive-temperature condensation in 3D at every filling with explicit temperature threshold and explicit lower bound. The trace comparison itself is not claimed as new.",
"The limit of large L is not quantitative (no explicit minimal L), and the constants are not optimized.",
"The exact-diagonalization tests use rings and a 3 by 3 torus. No three-dimensional torus was diagonalized."],
[setup field])
assert len(r['title'])<=110,len(r['title'])
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
T=$(mktemp -d); cp verify.py certificate.json $T; (cd $T; python3 -I verify.py > o.txt 2>/dev/null; echo exit $?); cp $T/o.txt check_output.txt; tail -4 check_output.txt; ls -la . src runs; grep -n ';' README.md proof.md log.md sources.md summary.json | head; grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user' . | head; date -u
````

### TOOL RESULT  2026-12-23T23:11:10

````
exit 0
  control ok: a certificate with one cell removed is rejected
  control ok: a wrong multiplier (lambda times 3) is rejected
CLAIM 6: PASS constants: rho >= 0.041551 m, beta rho^2 >= 10.3590 >= 10, rho/50 >= m/1250 (exact)
ALL PASS
.:
total 100
drwxrwxr-x 5 user user  4096 Dec 23 23:10 .
drwxrwxr-x 8 user user  4096 Dec 23 22:58 ..
-rw-rw-r-- 1 user user  3994 Dec 23 23:10 README.md
drwxrwxr-x 2 user user  4096 Dec 23 23:06 __pycache__
-rw-rw-r-- 1 user user  6150 Dec 23 23:03 certificate.json
-rw-rw-r-- 1 user user  1022 Dec 23 23:11 check_output.txt
-rw-rw-r-- 1 user user  2430 Dec 23 23:10 log.md
-rw-rw-r-- 1 user user 25923 Dec 23 23:10 proof.md
-rw-rw-r-- 1 user user  4674 Dec 23 23:10 summary.json
drwxrwxr-x 2 user user  4096 Dec 23 23:07 runs
-rw-rw-r-- 1 user user  3060 Dec 23 23:10 sources.md
drwxrwxr-x 2 user user  4096 Dec 23 23:10 src
-rw-rw-r-- 1 user user 17184 Dec 23 23:10 verify.py

runs:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 23:07 .
drwxrwxr-x 5 user user 4096 Dec 23 23:10 ..
-rw-rw-r-- 1 user user   94 Dec 23 23:07 crosscheck.log
-rw-rw-r-- 1 user user 1636 Dec 23 23:03 make_certificate.log

src:
total 24
drwxrwxr-x 2 user user 4096 Dec 23 23:10 .
drwxrwxr-x 5 user user 4096 Dec 23 23:10 ..
-rw-rw-r-- 1 user user 1418 Dec 23 23:07 crosscheck.py
-rw-rw-r-- 1 user user 4714 Dec 23 23:02 enclose.py
-rw-rw-r-- 1 user user 2633 Dec 23 23:02 make_certificate.py
grep: ./__pycache__/verify.cpython-312.pyc: binary file matches
Wed Dec 23 23:11:10 UTC 2026
````

### TOOL CALL Bash  2026-12-23T23:11:20

````
command:
cd /WORK/PC-9005734/out; rm -rf __pycache__
sed -i 's/The checker does not run the search and shares no code with it\./The checker does not run the search, imports nothing from it, and bounds the supremum in a different way./' README.md
sed -i 's/22:57 to 23:00 Session start/22:57 Session start/; s/23:00 to 23:03 Floating/22:57 to 23:02 Floating/; s/23:03 to 23:05 Certificate search/23:02 to 23:03 Certificate search/; s/23:05 Checker failed/23:03 to 23:06 Checker failed/' log.md
tail -8 log.md | cut -c1-120; python3 -I -m json.tool summary.json >/dev/null && echo json ok
python3 -I /TOOLS/list_issues.py PC-9005734 | tail -1; echo "- 23:12 deliverables complete, verdict [setup value] full solution" >> ../notes.md; ls
````

### TOOL RESULT  2026-12-23T23:11:21

````
- 2026-12-23 22:56 Prior-work search done. The full statement was not found. The two-copy trace comparison for Gibbs sta
- 2026-12-23 22:57 Session start. Derived the finite-volume inequality again. Found that the energy moment can be droppe
- 2026-12-23 22:57 to 23:02 Floating-point scan of the two-parameter inequality. It closes at every density, worst value
- 2026-12-23 23:02 to 23:03 Certificate search (35 s, 83 cells). Wrote the checker with a different bound for the suprem
- 2026-12-23 23:03 to 23:06 Checker failed claim 3. Cause: wrong signs of the two energy moments in the test code. Fixed
- 2026-12-23 23:06 Audit found an error in the constants of the small-density lemma (a missing thermal term and a rounde
- 2026-12-23 23:07 Cross-check at 150 random points with separate code, no violation. Final search for prior work, nothi
- 2026-12-23 23:10 Proof and deliverables written. Checker rerun on the final files.
json ok
0 issue(s) name PC-9005734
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
````

## ASSISTANT  2026-12-23T23:11:22

Done.

## USER  2026-12-23T23:34:37

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T23:34:39

````
command:
cd /WORK/PC-9005734; date -u; ls -la . out | head -50; wc notes_review.md; cat notes_review.md
````

### TOOL RESULT  2026-12-23T23:34:40

````
Wed Dec 23 23:34:39 UTC 2026
.:
total 112
drwxrwxr-x   8 user user  4096 Dec 23 23:34 .
drwxrwxr-x 285 user user 12288 Dec 23 23:11 ..
-rw-rw-r--   1 user user  7530 Dec 23 22:46 notes_statement.md
drwxrwxr-x   8 user user  4096 Dec 23 23:07 dl
drwxrwxr-x   2 user user  4096 Dec 23 22:34 input
-rw-rw-r--   1 user user  1808 Dec 23 23:11 notes.md
drwxrwxr-x   4 user user  4096 Dec 23 23:11 out
-rw-rw-r--   1 user user  6373 Dec 23 22:46 notes_plan.md
-rw-rw-r--   1 user user  5914 Dec 23 22:56 notes_literature.md
drwxrwxr-x   3 user user  4096 Dec 23 22:56 probe
-rw-rw-r--   1 user user  9176 Dec 23 23:34 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 23 22:54 runs
drwxrwxr-x   2 user user  4096 Dec 23 23:07 work

out:
total 96
drwxrwxr-x 4 user user  4096 Dec 23 23:11 .
drwxrwxr-x 8 user user  4096 Dec 23 23:34 ..
-rw-rw-r-- 1 user user  4036 Dec 23 23:11 README.md
-rw-rw-r-- 1 user user  6150 Dec 23 23:03 certificate.json
-rw-rw-r-- 1 user user  1022 Dec 23 23:11 check_output.txt
-rw-rw-r-- 1 user user  2430 Dec 23 23:11 log.md
-rw-rw-r-- 1 user user 25923 Dec 23 23:10 proof.md
-rw-rw-r-- 1 user user  4674 Dec 23 23:10 summary.json
drwxrwxr-x 2 user user  4096 Dec 23 23:07 runs
-rw-rw-r-- 1 user user  3060 Dec 23 23:10 sources.md
drwxrwxr-x 2 user user  4096 Dec 23 23:10 src
-rw-rw-r-- 1 user user 17184 Dec 23 23:10 verify.py
  70 1633 9176 notes_review.md
[setup line removed]
Closest earlier result: Misaki, Hexagon 2612.04243v2 (square lattice, ground state, every filling, source of the two-copy folding). On the 3D positive-temperature question itself: Dyson, Lieb, Simon 1978 (mu = 0 only) and Goel, Zenodo 25550277 v5 (near saturation only, unrefereed).
[setup line removed]

# Review report, PC-9005734

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| Model: periodic cubic torus, L >= 3, hard-core bosons, nearest-neighbour hopping, chemical potential mu, no other term | settled, same model | Section 1 of the proof, same H |
| State: grand-canonical Gibbs state at beta in (0, infinity) | settled, same state | all lemmas are for this state |
| Quantity: n_0 = L^-6 sum_{x,y} <b_x^dagger b_y> | settled, same quantity | n_0 = a_0/V in Lemma 7 |
| "for every mu in (-6,6)" | settled, not narrowed | Theorem 1, mu > 0 by particle-hole symmetry (changes n_0 by at most 1/V) |
| "there are beta_0(mu) < infinity and c(mu) > 0" | settled, explicit | beta_0 = 6000/(6-abs(mu))^2, c = (6-abs(mu))/1250 |
| "liminf_{L to infinity} n_0 >= c(mu) for every beta >= beta_0(mu)", L first, bound uniform in beta | settled | Theorem 1, all L (odd and even), also beta = infinity |
| Milestones 1 to 3 (near half filling, ground states, mu = 2) | settled as special cases | Theorem 1 |

No word of the question was narrowed. "Full solution" is the right claim type.

## What I checked and how

All code below is mine (in `ref/`), written from the formulas in the proof. Logs are in `runs/`.

1. Proof, line by line. I rederived every identity by hand: the folding (Lemma 1), the phase comparison and the second-order expansion with the constant G/2 (Lemma 2), the log-convexity step (Lemma 3), the double commutator M_p = 12G + uD - 6 z gamma_p (Lemma 4), the two-copy correl
[... 7242 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:35:12

````
command:
cd /WORK/PC-9005734; P="python3 -I /TOOLS/read_paper.py"
$P 1510.03215 | head -40; $P 1510.03215 --grep Ginibre | head -20; $P 1510.03215 --grep "duplicat" | head
unzip -p dl/prior/src/2612.05908v2.zip main.tex | sed -n 105,162p | cut -c1-500
python3 -I /TOOLS/list_issues.py PC-9005734 | tail -2; python3 -I /TOOLS/list_issues.py --comments 5734 | tail -1
mkdir -p dl/dls; UA='Mozilla/5.0 (compatible; generic-research-client)'
curl -s -m 25 -A "$UA" 'https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/BF01106729?fields=title,openAccessPdf,externalIds' -o dl/dls/s2.json & curl -s -m 25 -A "$UA" 'https://api.openalex.org/works/doi:10.1007/BF01106729?select=title,open_access,locations' -o dl/dls/oa.json & curl -sL -m 25 -A "$UA" -o dl/dls/sp.pdf 'https://link.springer.com/content/pdf/10.1007/BF01106729.pdf' & wait
head -c 600 dl/dls/s2.json; echo; head -c 1200 dl/dls/oa.json; echo; file dl/dls/sp.pdf
````

### TOOL CALL WebSearch  2026-12-23T23:35:13

````
query:
Dyson Lieb Simon "Phase transitions in quantum spin systems with isotropic and nonisotropic interactions" pdf full text

mode:
standard
````

### TOOL RESULT  2026-12-23T23:35:15

````
cache file: /PAPERS/1510.03215.txt (536 lines)
# Correlation inequalities for the quantum XY model

arXiv:1510.03215 (fetched 2026-12-23)

## Abstract

We show the positivity or negativity of truncated correlation functions in the quantum XY model with spin 1/2 (at any temperature) and spin 1 (in the ground state). These Griffiths-Ginibre inequalities of the second kind generalise an earlier result of Gallavotti.

Full text source: arxiv html

section headings:
   30: ###### Abstract.
   34: ###### Key words and phrases:
   37: ###### 1991 Mathematics Subject Classification
   40: ## 1. Introduction & results
   74: ###### Theorem 1 .
   88: ###### Corollary 2 .
  106: ###### Theorem 3 .
  115: ## 2. Infinite volume limit of correlation functions
  148: ###### Proposition 4 .
  159: ###### Proof.
  193: ###### Theorem 5 .
  197: ###### Proof.
  222: ## 3. The case $S=\frac{1}{2}$
  260: ###### Lemma 6 .
  267: ###### Proof.
  283: ###### Lemma 7 .
  291: ###### Lemma 8 .
  297: ###### Proof of Lemma 8 .
  321: ###### Proof of Theorem 1 for $S=\frac{1}{2}$.
  346: ## 4. The case $S=1$
  353: ### 4.1. The new model
  408: ### 4.2. Correspondence with the spin 1 model
  430: ### 4.3. All ground states lie in the triplet subspace
  444: ###### Lemma 9 .
  450: ###### Proof of Lemma 9 .
  482: ### 4.4. Proof of Theorem 3
  500: ## References
    7: We show the positivity or negativity of truncated correlation functions in the quantum XY model with spin 1/2 (at any temperature) and spin 1 (in the ground state). These Griffiths-Ginibre inequalities of the second kind generalise an earlier result of Gallavotti.
   32: We show the positivity or negativity of truncated correlation functions in the quantum XY model with spin 1/2 (at any temperature) and spin 1 (in the ground state). These Griffiths-Ginibre inequalities of the second kind generalise an earlier result of Gallavotti.
   35: Griffiths-Ginibre correlation inequalities; quantum XY model.
   44: In his extension of Griffiths’ inequalities, Ginibre proposed a setting that also applies to quantum spin systems [ 5 ] . The goal of this note is to show that the quantum XY model fits the setting, at least with $S=\frac{1}{2}$ and $S=1$. It follows that many truncated correlation functions take a 
   84: The proof of Theorem 1 can be found in Section 3 . It is based on Ginibre’s structure [ 5 ] . It is simpler than Gallavotti’s, who used an ingenious approach based on the Trotter product formula, on a careful analysis of transition operators, and on Griffiths’ inequalities for the classical Ising mo
  239: Following Ginibre [ 5 ] , we introduce the product space ${\mathcal{H}}_{\Lambda}\otimes{\mathcal{H}}_{\Lambda}$.
  516: J. Ginibre,
\section{A trace comparison for two copies}\label{s:fold}

The fold, its signs and the phase comparison in this section follow Misaki \cite[Secs.~3.3 and 4.1]{Misaki}, who used them for hard-core ground states. We need them for Gibbs states, soft bosons, general graphs and phases that depend on the transition.

Work first at $0<\beta<\infty$. We allow a finite connected graph with real site energies and site-dependent positive repulsion, including hard-core sites. Write $t_{xy}=t_{yx}>0$ on its edges and zero otherwise, with $t_{xx}=0$. All sums over $(x,y)$ are ordered. Let $\Upsilon(A)$ be the curvature of the single-copy free energy when the directed hop from $y$ to $x$ has phase $\varepsilon A_{xy}$. Here $A_{xy}=-A_{yx}$ is real. Set $G_{xy}=\langle b_x^\dagger b_y\rangle$. These numbers are real 

Let $\mathcal H=H\otimes1+1\otimes H$. Use $\langle\!\langle\cdot\rangle\!\rangle$ for its Gibbs state and subscripts $1,2$ for the copies. At each site define
\[
 c=\frac{b_1+b_2}{\sqrt2},\qquad
 s=\frac{b_1-b_2}{i\sqrt2},\qquad
 m=b_1^\dagger b_2+b_2^\dagger b_1,\qquad N_x=n_{1x}+n_{2x}.
\]
At a soft site use the joint occupation basis of $c$ and $s$. In this basis, $m=n_c-n_s$ and $N_x=n_c+n_s$. The sum of the two interaction polynom
[... 5981 more characters cut ...]
````

### TOOL RESULT  2026-12-23T23:35:20

````
Web search results for query: "Dyson Lieb Simon "Phase transitions in quantum spin systems with isotropic and nonisotropic interactions" pdf full text"

Links: [{"title":"Phase transitions in quantum spin systems with isotropic and nonisotropic interactions","url":"https://collaborate.princeton.edu/en/publications/phase-transitions-in-quantum-spin-systems-with-isotropic-and-noni/"},{"title":"Phase transitions in the quantum Heisenberg model","url":"https://collaborate.princeton.edu/en/publications/phase-transitions-in-the-quantum-heisenberg-model/"},{"title":"phase transitions in quantum spin systems with isotropic and 21rbktlx62","url":"https://typeset.io/pdf/phase-transitions-in-quantum-spin-systems-with-isotropic-and-21rbktlx62.pdf"},{"title":"link.springer.com","url":"https://link.springer.com/chapter/10.1007/978-3-662-10018-9_12"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/math-ph/0603017"},{"title":"collaborate.princeton.edu","url":"https://collaborate.princeton.edu/en/publications/phase-transitions-in-the-quantum-heisenberg-model/fingerprints/"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0603017v1"},{"title":"lmu.de","url":"https://www.math.lmu.de/~cuenin/MSP2017/Spins.pdf"},{"title":"spdes-bib.readthedocs.io","url":"https://spdes-bib.readthedocs.io/en/latest/bib_entries/dyson.lieb.ea:78:phase.html"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0610025"}]

The search didn't turn up a verified full-text PDF of the paper. The closest hit is a third-party copy on typeset.io, which shows the Journal of Statistical Physics header (vol. 18, 1978) and part of the body. I haven't confirmed that the site is authorized to host it, so check its provenance before relying on it.

Other sources I found:

- **Publisher record:** The DOI is 10.1007/BF01106729 ([spdes-bib](https://spdes-bib.readthedocs.io/en/latest/bib_entries/dyson.lieb.ea:78:phase.html)). Springer's page for the same paper is a book-chapter listing with only a preview, not the full text ([Springer](https://link.springer.com/chapter/10.1007/978-3-662-10018-9_12)).
- **Princeton listing:** The abstract says the paper proves spontaneous magnetization at sufficiently low temperature, and so a phase transition, in several quantum spin systems in three or more dimensions ([Princeton](https://collaborate.princeton.edu/en/publications/phase-transitions-in-quantum-spin-systems-with-isotropic-and-noni/)).
- **Secondary overview:** Nachtergaele's 2006 arXiv survey treats the paper as a seminal result and reviews later developments in the field ([arXiv math-ph/0603017](https://pdf.arxiv.org/pdf/math-ph/0603017)).
- **Lecture notes:** Notes from LMU Munich reprove the antiferromagnetic Heisenberg phase transition following the Dyson–Lieb–Simon argument ([LMU](https://www.math.lmu.de/~cuenin/MSP2017/Spins.pdf)).

For a legitimate full text, try the Springer or Journal of Statistical Physics page through your institution's library access.


````

### TOOL CALL Bash  2026-12-23T23:35:26

````
command:
cd /WORK/PC-9005734; P="python3 -I /TOOLS/read_paper.py"; UA='Mozilla/5.0 (compatible; generic-research-client)'
$P 1510.03215 --lines 74-87; $P 1510.03215 --lines 236-300 | cut -c1-420; $P 1510.03215 --lines 514-519
curl -sL -m 25 -A "$UA" -o dl/dls/pr.html 'https://collaborate.princeton.edu/en/publications/phase-transitions-in-quantum-spin-systems-with-isotropic-and-noni/'
python3 -I - <<'E'
import re,html
t=open('dl/dls/pr.html').read(); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<(script|style).*?</\1>|<[^>]+>',' ',t,flags=re.S))); i=t.find('Abstract'); print(len(t),t[i:i+1200])
E
$P math-ph/0603017 --grep "Dyson" | cut -c1-500 | head -12; $P math-ph/0603017 --grep "half-filling\|XY" | cut -c1-400 | head
````

### TOOL RESULT  2026-12-23T23:35:28

````
74: ###### Theorem 1 .
   75: 
   76: Assume that $J_{A}^{i}\geq 0$ for all $A\subset\Lambda$ and all $i\in\{1,2\}$. Assume also that $S=\frac{1}{2}$. Then for all $A,B\subset\Lambda$, and all $s\in[0,1]$, we have
   77: 
   78: $\begin{split}&\Bigl\langle\prod_{x\in A}S_{x}^{1};\prod_{x\in B}S_{x}^{1}\Bigr\rangle_{s}-\Bigl\langle\prod_{x\in A}S_{x}^{1}\Bigr\rangle\,\Bigl\langle\prod_{x\in B}S_{x}^{1}\Bigr\rangle\geq 0;\\
   79: &\Bigl\langle\prod_{x\in A}S_{x}^{1};\prod_{x\in B}S_{x}^{2}\Bigr\rangle_{s}-\Bigl\langle\prod_{x\in A}S_{x}^{1}\Bigr\rangle\,\Bigl\langle\prod_{x\in B}S_{x}^{2}\Bigr\rangle\leq 0.\end{split}$
   80: 
   81: Clearly, other inequalities can be generated using spin symmetries.
   82: The corresponding inequalities for the classical XY model have been proposed in [ 7 ] .
   83: 
   84: The proof of Theorem 1 can be found in Section 3 . It is based on Ginibre’s structure [ 5 ] . It is simpler than Gallavotti’s, who used an ingenious approach based on the Trotter product formula, on a careful analysis of transition operators, and on Griffiths’ inequalities for the classical Ising model [ 4 ] . Our proof allows us to go beyond pair interactions.
   85: 
   86: A consequence of Theorem 1 is the monotonicity of certain spin correlations with respect to the coupling constants:
   87: 
  236: 
  237: (3.2)
  238: 
  239: Following Ginibre [ 5 ] , we introduce the product space ${\mathcal{H}}_{\Lambda}\otimes{\mathcal{H}}_{\Lambda}$.
  240: Given an operator $a$ on ${\mathcal{H}}_{\Lambda}$, we consider the operators $a_{+}$ and $a_{-}$ on the product space, defined by
  241: 
  242: $a_{\pm}=a\otimes{\mathchoice{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.5mul}{\rm 1\mskip-5.0mul}}\pm{\mathchoice{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.5mul}{\rm 1\mskip-5.0mul}}\otimes a.$
  243: 
  244: (3.3)
  245: 
  246: The Gibbs state in the product space is
  247: 
  248: $\langle\!\langle\cdot\rangle\!\rangle=\frac{1}{Z(\Lambda)^{2}}{\operatorname{Tr\,}}\cdot\,{\rm e}^{-H_{\Lambda,+}}\,,$
  249: 
  250: (3.4)
  251: 
  252: where $H_{\Lambda,+}=H_{\Lambda}\otimes{\mathchoice{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.5mul}{\rm 1\mskip-5.0mul}}+{\mathchoice{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.5mul}{\rm 1\mskip-5.0mul}}\otimes H_{\Lambda}$.
  253: Without loss of generality, we set $\beta=1$ in this section.
  254: We also need the Schwinger functions in the product space, namely
  255: 
  256: $\langle\!\langle\cdot;\cdot\rangle\!\rangle_{s}=\frac{1}{Z(\Lambda)^{2}}{\operatorname{Tr\,}}\cdot\,{\rm e}^{-sH_{\Lambda,+}}\,\cdot\,{\rm e}^{-(1-s)H_{\Lambda,+}}\,.$
  257: 
  258: (3.5)
  259: 
  260: ###### Lemma 6 .
  261: 
  262: For all observables $a,b$ on ${\mathcal{H}}_{\Lambda}$, we have
  263: 
  264: $\begin{split}&\langle ab\rangle-\langle a\rangle\langle b\rangle=\tfrac{1}{2}\langle\!\langle a_{-}b_{-}\rangle\!\rangle,\\
  265: &\langle a;b\rangle_{s}-\langle a\rangle\langle b\rangle=\tfrac{1}{2}\langle\!\langle a_{-};b_{-}\rangle\!\rangle_{s}.\end{split}$
  266: 
  267: ###### Proof.
  268: 
  269: It is enough to prove the second line. The right side is equal to
  270: 
  271: $\begin{split}\langle\!\langle a_{-};b_{-}\rangle\!\rangle_{s}=\frac{1}{Z(\Lambda)^{2}}\Bigl[&{\operatorname{Tr\,}}(a\otimes{\mathchoice{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.5mul}{\rm 1\mskip-5.0mul}})\,{\rm e}^{-sH_{\Lambda,+}}\,(b\otimes{\mathchoice{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.5mul}{\rm 1\mskip-5.0mul}})\,{\rm e}^{-(1-s)H_{\Lambda,+}}\,\\
  272: &\qquad\qquad+{\operatorname{Tr\,}}({\mathchoice{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.5mul}{\rm 1\mskip-5.0mul}}\otimes a)\,{\rm e}^{-sH_{\Lambda,+}}\,({\mathchoice{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.5mul}{\rm 1\mskip-5.0mul}}\otimes b)\,{\rm e}^{-(1-s)H_{\Lambda,+}}\,\\
  273: &-{\operatorname{Tr\,}}({\mathchoice{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.0mul}{\rm 1\mskip-4.5m
[... 2856 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:35:29

````
command:
cd /WORK/PC-9005734; cat > work/tighten.py <<'E'
# which cells are tight, by stored cells
import sys; sys.path.insert(0,'out')
from verify import *
C=json.load(open('out/certificate.json')); t=Q(1,10)
v=[(float(cell_bound(tuple(map(Q,c[:6]))+(int(c[6]),),t)[1]),i,c[6],float(Q(c[0])),float(Q(c[2]))) for i,c in enumerate(C['cells'])]
v.sort(); print(v[:6]); print(sum(x[0]<.022 for x in v),sum(x[0]<.025 for x in v))
E
python3 -I work/tighten.py; rm -rf out/__pycache__
````

### TOOL RESULT  2026-12-23T23:35:36

````
[(0.020143375095441, 54, '80', 0.3384, 0.05), (0.02118427615554957, 50, '80', 0.38814, 0.2), (0.022489838607873944, 63, '80', 0.21868, 0.0), (0.022751204533634703, 33, '150', 0.46781, 0.35), (0.022758073028299828, 61, '80', 0.27335, 0.2), (0.022871262505362287, 14, '150', 0.4882, 0.0)]
2 28
````

### TOOL CALL Bash  2026-12-23T23:36:23

````
command:
cd /WORK/PC-9005734; cat > out/src/refine_certificate.py <<'E'
"""Refines the momentum grid of the tight cells. Usage: python3 -I refine_certificate.py in.json out.json
Cells with (1-F/rho)/Theta below 47/2000 get a finer grid. Cells, kappa and lambda stay as they are."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enclose import *
C = json.load(open(sys.argv[1])); t = Q(C['t']); GOAL = Q(47, 2000); changed = 0; low = 1
for c in C['cells']:
    q = tuple(map(Q, c[:6])); N = int(c[6]); v = bound(q + (N,), t)[1]
    for N2 in (80, 120, 160, 200, 240):
        if v >= GOAL: break
        if N2 > N: v = bound(q + (N2,), t)[1]; c[6] = str(N2)
    changed += int(c[6]) != N; low = min(low, float(v))
    if v < GOAL: print('still below the goal', c, float(v))
json.dump(C, open(sys.argv[2], 'w'), indent=0)
print('cells', len(C['cells']), 'refined', changed, 'smallest margin %.6f' % low)
E
cp out/certificate.json work/certificate_v1.json
time python3 -I out/src/refine_certificate.py work/certificate_v1.json work/certificate_v2.json | tee out/runs/refine_certificate.log
P="python3 -I /TOOLS/read_paper.py"; $P cond-mat/0610117 --grep "Dyson, Lieb\|DLS\|KLS" | cut -c1-300 | tail -15; $P cond-mat/0610117 --lines 8080-8104
python3 -I - <<'E'
s=open('out/verify.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# 1, 2: gamma <= 1 and products instead of powers
r("gu = U(U(U(chi[i] + chi[j]) + chi[k]) / 3)","gu = np.minimum(U(U(U(chi[i] + chi[j]) + chi[k]) / 3), 1.)")
r("Mg = lambda g: U(U(U(m0 * U(1 - g)) + m1)","Mg = lambda g: U(U(U(m0 * np.maximum(U(1 - g), 0)) + m1)")
r("U(U(th[r] ** 2) / w[r])","U(U(th[r] * th[r]) / w[r])"); r("U(kJ * U(th[cor] ** 2))","U(kJ * U(th[cor] * th[cor]))")
# 3: outward printing
r("def report(n, ok, text):",'''def dec(q, n, up):                                   # decimal string of a rational, rounded up or down to n places
    k = -((-q.numerator * 10 ** n) // q.denominator) if up else (q.numerator * 10 ** n) // q.denominator
    return f"{k // 10 ** n}.{k % 10 ** n:0{n}d}"
def report(n, ok, text):''')
r("F/rho <= {float(F):.5f} <= 49/50","F/rho <= {dec(F, 5, True)} <= 49/50")
r("largest F/rho {float(fmaxv):.5f}, smallest (1-F/rho)/Theta {float(worstc):.5f} >= 1/50","F/rho <= {dec(fmaxv, 5, True)}, (1-F/rho)/Theta >= {dec(worstc, 5, False)} >= 1/50")
r("rho >= {float(x):.6f} m, beta rho^2 >= {float(6000*x*x):.4f} >= 10","rho >= {dec(x, 6, False)} m, beta rho^2 >= {dec(6000 * x * x, 4, False)} >= 10")
# 7, 8: three-dimensional test and direct trace comparison
r("# ---------------------------------------------------------------- outward rounding tools",'''def trace_comparison():
    """Direct test of the comparison in Lemma 2 on two copies of a ring: Tr exp(-beta H_theta) <= Tr exp(-beta H),
    and its second derivative against the single-copy functions g, h."""
    ok = True; big = 0.; dev = 0.
    for n in (3, 4):
        t = Torus((n,)); one = np.eye(1 << n); hop = [(t.b[i], t.b[t.nb[0][i]]) for i in range(n)]
        T = sum(np.kron(x.T @ y, one) + np.kron(one, x.T @ y) for x, y in hop); T = T + T.T
        X = sum(np.kron(x.T, y) + np.kron(y, x.T) for x, y in hop); X = X - X.T
        num = t.num.sum(0); diag = np.add.outer(num, num).ravel()
        for u in (0., .7):
            t.solve(u)
            for beta in (.5, 2.):
                Z = lambda th, sg=1: np.exp(-beta * np.linalg.eigvalsh(sg * -(np.cos(th) * T + 1j * np.sin(th) * X) + np.diag(u * diag))).sum()
                Z0 = Z(0.); big = max(big, max(Z(th) / Z0 for th in (.01, .3, 1., 2., np.pi))); o = t.state(beta)
                pred = beta * (8 * (np.sin(t.mom[:, 0]) ** 2 * o['I']).sum() - 4 * n * o['G'])     # Z''(0)/Z(0) in the proof
                dev = max(dev, abs((Z(1e-3) + Z(-1e-3) - 2 * Z0) / 1e-6 / Z0 - pred) / abs(pred))
                if n == 3 and u == 0 and beta == 2: frus = Z(np.pi / 3, -1) > Z(0., -1) * (1 + 1e-6)
    ok = big <= 1 + 1e-12 and dev < 1e-3
    control(frus, "with the opposite sign of the hopping on a triangle the trace comparison fails")
    return ok, big, dev

def cubic_torus():
    """3 x 3 x 3 torus, all sectors with at most 3 particles, at chemical potentials where 4 or more particles have
    negligible weight. Lemmas 2 to 5 hold for every real u with rho <= 1/2. Tolerance 1e-4 relative, above the truncation error."""
    sites = list(itertools.product(range(3), repeat=3)); ix = {x: i for i, x in enumerate(sites)}; V = 27
    nb = [[ix[tuple((x[c] + s * (c == a)) % 3 for c in range(3))] for a in range(3) for s in (1, -1)] for x in sites]
    sec = [list(itertools.combinations(range(V), n)) for n in range(4)]; pos = [{c: i for i, c in enumerate(q)} for q in sec]; eig = []
    for n in range(4):
        H = np.zeros((len(sec[n]),) * 2)
        for c, i in pos[n].items():
            for x in c:
                for y in nb[x]:
                    if y not in c: H[pos[n][tuple(sorted(set(c) - {x} | {y}))], i] -= 1
        eig.append(np.linalg.eigh(H))
    kvec = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]; mult = np.array([1, 6, 12, 8]) / 27     # momentum classes
    w = np.array([.75 * sum(k) for k in kvec]); gam = np.array([1 - .5 * sum(k) for k in kvec]); X = []
    for k in kvec:
        ph = np.exp(2j * np.pi * (np.array(sites) @ np.array(k)) / 3) / np.sqrt(V); X.append([])
        for n in (1, 2, 3):
            B = np.zeros((len(sec[n - 1]), len(sec[n])), complex)
            for c, i in pos[n].items():
                for x in c: B[pos[n - 1][tuple(y for y in c if y != x)], i] = ph[x]
            W0, W1 = eig[n - 1][1], eig[n][1]; X[-1].append(((W0.T @ B.real) @ W1) ** 2 + ((W0.T @ B.imag) @ W1) ** 2)
    ok = True; ratio = [0., 0.]; rng = random.Random(11); xg, wg = np.polynomial.legendre.leggauss(40); p3 = 0.
    for beta, u in ((.3, 20.), (.6, 12.), (1., 9.), (3., 7.2)):
        E = [e + u * n for n, (e, _) in enumerate(eig)]; Z = sum(np.exp(-beta * e).sum() for e in E); P = [np.exp(-beta * e) / Z for e in E]
        p3 = max(p3, P[3].sum()); tau = 1 / beta; a = []; c = []; M2 = []; I = []
        for q in X:
            a.append(sum((q[n] @ P[n + 1]).sum() for n in range(3))); c.append(sum((P[n] @ q[n]).sum() for n in range(3)))
            dE = [E[n + 1][None, :] - E[n][:, None] for n in range(3)]
            M2.append(sum(-(q[n] * dE[n] @ P[n + 1]).sum() + (P[n] @ (q[n] * dE[n])).sum() for n in range(3)))
            f = lambda s: sum(np.exp(-s * E[n]) @ q[n] @ np.exp(-(beta - s) * E[n + 1]) for n in range(3)) / Z
            I.append(sum(wt * beta / 2 * f((x + 1) * beta / 2) * f(beta - (x + 1) * beta / 2) for x, wt in zip(xg, wg)))
        a, c, M2, I = map(np.array, (a, c, M2, I)); rho = (mult * a).sum(); G = (mult * gam * a).sum(); D = 1 - 2 * rho; nn = 0.
        for n in (2, 3):
            d = (eig[n][1] ** 2) @ P[n]; nn += sum(v * sum(y in s for x in s for y in nb[x]) for s, v in zip(sec[n], d)) / (6 * V)
        z = 1 - 4 * rho + 4 * nn; M = 12 * G + u * D - 6 * z * gam; tol = 1e-4
        ratio[0] = max(ratio[0], (mult * w * I).sum() / (1.5 * G)); ratio[1] = max(ratio[1], (mult * w * a * a * (a + D) / (M + 2 * a * tau)).sum() / (.75 * G))
        ok &= max(ratio) <= 1 + tol and np.allclose(c, a + D, atol=tol) and np.allclose(M2, M, rtol=tol) and abs(nn - rho ** 2) <= G * G * (1 + tol)
        ok &= 0 < G <= rho and np.all(a <= a[0] * (1 + 1e-12))
        for _ in range(100):                         # Lemma 7 with M itself in place of its upper bound
            ka, la = rng.uniform(0, 4), np.exp(rng.uniform(-3, 1)); th = theta_plus(ka, gam)[1:]; q = th * M[1:] / (la * w[1:])
            x = q / (D + np.sqrt(D * D + 3 * q)); s0 = th * x - la * w[1:] / M[1:] * x * x * (x + D)
            ok &= a[0] / V >= rho - (mult[1:] * (s0 + tau * th ** 2 / (2 * la * w[1:]))).sum() - ka * (rho - G) - .75 * la * G - tol * rho
    return ok, ratio, p3

# ---------------------------------------------------------------- outward rounding tools''')
r('''    o2, o3, worst, n = claims23()
''','''    o2, o3, worst, n = claims23(); tc, big, dev = trace_comparison(); o3d, r3, p3 = cubic_torus()
''')
r("report(2, o2, f\"thermal infrared bound and its occupation form, tested on {n} small Gibbs states, largest ratios {worst[0]:.6f} and {worst[1]:.4f}\")",
"""report(2, o2 and tc and o3d, f"thermal infrared bound and its occupation form, tested on {n} small Gibbs states, largest ratios {worst[0]:.6f} and {worst[1]:.4f}")
    print(f"  trace comparison on two copies of rings: largest Z(theta)/Z(0) {big:.9f}, relative error of the second derivative {dev:.1e}")
    print(f"  3x3x3 torus, 4 dilute Gibbs states, sectors up to 3 particles (weight of 3 particles at most {p3:.1e}): largest ratios {r3[0]:.6f} and {r3[1]:.4f}")""")
r("report(3, o3, f","report(3, o3 and o3d, f"); r('tested on the same {n} states")','tested on the same {n} states and on the 3x3x3 torus")')
open('out/verify.py','w').write(s)
E
cp work/certificate_v2.json out/certificate.json; cd out; time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt
````

### TOOL RESULT  2026-12-23T23:36:53

````
cells 83 refined 11 smallest margin 0.023534

real	0m7.325s
user	0m6.969s
sys	0m0.348s
 8080: 
 8081: Without loss of generality we may assume $\lambda\geq 0$. This
 8082: Hamiltonian is well known as a model for interacting spins, referred
 8083: to as the XY model [ DLS ] . The last term has the interpretation of a
 8084: staggered magnetic field. We note that BEC for the lattice gas is
 8085: equivalent to off-diagonal long range order for the 1- and 2-components
 8086: of the spins.
 8087: 
 8088: The Hamiltonian ( 474 ) is clearly invariant under
 8089: simultaneous rotations of all the spins around the 3-axis. In particle
 8090: language this is the $U(1)$ gauge symmetry associated with particle
 8091: number conservation of the Hamiltonian ( 473 ).
 8092: Off-diagonal long range order (or, equivalently, BEC) implies that
 8093: this symmetry is spontaneously broken in the state under
 8094: consideration. 7 7
 8095: 7
 8096: 
 8097: See the discussion at the end of
 8098: Appendix 16 . It is notoriously difficult to prove such
 8099: symmetry breaking for systems with a continuous symmetry. One of the
 8100: few available techniques is that of reflection positivity (and
 8101: the closely related property of Gaussian domination ) and
 8102: fortunately it can be applied to our system. For this, however, the
 8103: hard core and half-filling conditions are essential because they imply
 8104: a particle-hole symmetry that is crucial for the proofs to work.
time 23 s

real	0m22.932s
user	0m22.263s
sys	0m0.444s
exit 1
enclosure self-test against mpmath (50 digits): ok
  control ok: the product of density differences alone is not entrywise nonnegative
CLAIM 1: PASS folding identities and entrywise signs (exact)
  control ok: the infrared bound with G/4 in place of G/2 is violated
  control ok: with the opposite sign of the hopping on a triangle the trace comparison fails
CLAIM 2: FAIL thermal infrared bound and its occupation form, tested on 48 small Gibbs states, largest ratios 0.972619 and 0.9182
  trace comparison on two copies of rings: largest Z(theta)/Z(0) 1.000000000, relative error of the second derivative 2.6e-06
  3x3x3 torus, 4 dilute Gibbs states, sectors up to 3 particles (weight of 3 particles at most 9.2e-05): largest ratios 0.615497 and 0.0007
CLAIM 3: FAIL sum rules, density correlation bound, trial-state bound, main finite-volume inequality, tested on the same 48 states and on the 3x3x3 torus
CLAIM 4: PASS small filling rho <= 1/200: F/rho <= 0.91783 <= 49/50 (exact)
  control ok: the small-filling estimate does not pass at rho = 1/60
CLAIM 5: PASS certificate: 83 cells cover [1/200,1/2], F/rho <= 0.97633, (1-F/rho)/Theta >= 0.02353 >= 1/50
  control ok: a certificate with one cell removed is rejected
  control ok: a wrong multiplier (lambda times 3) is rejected
CLAIM 6: PASS constants: rho >= 0.041551 m, beta rho^2 >= 10.3589 >= 10, rho/50 >= m/1250 (exact)
SOME CHECK FAILED
````

## ASSISTANT  2026-12-23T23:37:01

The certificate refinement and the outward printing work. The new 3×3×3 test fails its tolerance, so I need to know whether that comes from cutting off at 3 particles or from the mathematics.

### TOOL CALL Bash  2026-12-23T23:37:04

````
command:
cd /WORK/PC-9005734; cat > work/dbg4.py <<'E'
import sys; s=open('out/verify.py').read()
s=s.replace("        ok &= max(ratio) <= 1 + tol and np.allclose(c","        print(beta,u,'P3 %.1e'%P[3].sum(),'c',abs(c-a-D).max(),'M',abs(M2/M-1).max(),'nn (nn-rho^2)/G^2',(nn-rho**2)/G**2,'ratio',ratio)\n        ok &= max(ratio) <= 1 + tol and np.allclose(c")
s=s.replace("((.3, 20.), (.6, 12.), (1., 9.), (3., 7.2))","((.3, 20.), (.3,23.), (.3, 26.), (.6,12.), (.6, 14.), (1., 9.),(1., 11.), (3., 7.2),(3., 7.6))")
s=s.split("if __name__ == '__main__'")[0]; exec(compile(s,'v','exec')); print(cubic_torus())
E
python3 -I work/dbg4.py
````

### TOOL RESULT  2026-12-23T23:37:10

````
0.3 20.0 P3 9.2e-05 c 0.00011776624782300349 M 0.0001312266656187111 nn (nn-rho^2)/G^2 -0.7612427178351352 ratio [np.float64(0.6154973665857338), np.float64(0.000734576905074725)]
0.3 23.0 P3 6.5e-06 c 8.344152787720382e-06 M 9.12071964964678e-06 nn (nn-rho^2)/G^2 -0.742481316637032 ratio [np.float64(0.6161717297268001), np.float64(0.000734576905074725)]
0.3 26.0 P3 4.5e-07 c 5.729805239162999e-07 M 6.179526659266799e-07 nn (nn-rho^2)/G^2 -0.7392405451440703 ratio [np.float64(0.6164304765039611), np.float64(0.000734576905074725)]
0.6 12.0 P3 3.5e-05 c 7.859976596902296e-05 M 9.743822693031312e-05 nn (nn-rho^2)/G^2 -0.44358285327398356 ratio [np.float64(0.6164304765039611), np.float64(0.000734576905074725)]
0.6 14.0 P3 9.9e-07 c 2.246201633360201e-06 M 2.655325201827985e-06 nn (nn-rho^2)/G^2 -0.44185058227840734 ratio [np.float64(0.6164304765039611), np.float64(0.000734576905074725)]
1.0 9.0 P3 4.5e-05 c 0.00014707290419113672 M 0.0002104156477723551 nn (nn-rho^2)/G^2 -0.24283179967580149 ratio [np.float64(0.6164304765039611), np.float64(0.000734576905074725)]
1.0 11.0 P3 1.2e-07 c 3.8605221441834203e-07 M 4.898421056553914e-07 nn (nn-rho^2)/G^2 -0.23690100172266773 ratio [np.float64(0.6164304765039611), np.float64(0.000734576905074725)]
3.0 7.2 P3 5.6e-07 c 1.9588725109764837e-06 M 4.029899041024798e-06 nn (nn-rho^2)/G^2 -0.5432554925500336 ratio [np.float64(0.6164304765039611), np.float64(0.000734576905074725)]
3.0 7.6 P3 1.6e-08 c 5.45492364611988e-08 M 9.892957664181523e-08 nn (nn-rho^2)/G^2 -0.5432317670715701 ratio [np.float64(0.6164304765039611), np.float64(0.000734576905074725)]
(np.False_, [np.float64(0.6164304765039611), np.float64(0.000734576905074725)], np.float64(9.175619921179518e-05))
````

### TOOL CALL Bash  2026-12-23T23:37:18

````
command:
cd /WORK/PC-9005734/out; python3 -I - <<'E'
s=open('verify.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("((.3, 20.), (.6, 12.), (1., 9.), (3., 7.2))","((.05, 160.), (.3, 26.), (.6, 14.), (1., 11.), (3., 7.6))")
r("3x3x3 torus, 4 dilute","3x3x3 torus, 5 dilute")
r("Tolerance 1e-4 relative, above the truncation error.","The truncation error is proportional to the\n    weight p3 of the 3-particle sector, which must be below 2e-6 here. The tolerance is 1e-4.")
r("return ok, ratio, p3","return ok and p3 < 2e-6, ratio, p3")
r("Claims 1 to 3 are proved in proof.md. Here claim 1 is checked exactly and claims 2, 3 are tested by exact diagonalization.","Claims 1 to 3 are proved in proof.md. Here claim 1 is checked exactly and claims 2, 3 are tested by exact diagonalization\nin one and two dimensions, and on the 3 x 3 x 3 torus for dilute states.")
open('verify.py','w').write(s)
E
time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt; python3 -I src/crosscheck.py certificate.json | tee runs/crosscheck.log
````

### TOOL RESULT  2026-12-23T23:37:43

````
time 23 s

real	0m22.862s
user	0m22.345s
sys	0m0.376s
exit 0
enclosure self-test against mpmath (50 digits): ok
  control ok: the product of density differences alone is not entrywise nonnegative
CLAIM 1: PASS folding identities and entrywise signs (exact)
  control ok: the infrared bound with G/4 in place of G/2 is violated
  control ok: with the opposite sign of the hopping on a triangle the trace comparison fails
CLAIM 2: PASS thermal infrared bound and its occupation form, tested on 48 small Gibbs states, largest ratios 0.972619 and 0.9182
  trace comparison on two copies of rings: largest Z(theta)/Z(0) 1.000000000, relative error of the second derivative 2.6e-06
  3x3x3 torus, 5 dilute Gibbs states, sectors up to 3 particles (weight of 3 particles at most 9.9e-07): largest ratios 0.926873 and 0.0001
CLAIM 3: PASS sum rules, density correlation bound, trial-state bound, main finite-volume inequality, tested on the same 48 states and on the 3x3x3 torus
CLAIM 4: PASS small filling rho <= 1/200: F/rho <= 0.91783 <= 49/50 (exact)
  control ok: the small-filling estimate does not pass at rho = 1/60
CLAIM 5: PASS certificate: 83 cells cover [1/200,1/2], F/rho <= 0.97633, (1-F/rho)/Theta >= 0.02353 >= 1/50
  control ok: a certificate with one cell removed is rejected
  control ok: a wrong multiplier (lambda times 3) is rejected
CLAIM 6: PASS constants: rho >= 0.041551 m, beta rho^2 >= 10.3589 >= 10, rho/50 >= m/1250 (exact)
ALL PASS
150 random points, violations of (rho-F)/Theta >= rho/50: 0  smallest (1-F/rho)/Theta: 0.0378
````

## ASSISTANT  2026-12-23T23:37:50

All checks pass, and in three dimensions the infrared bound reaches 0.927 of its limit. Next I'm updating the proof text, credits and records.

### TOOL CALL Bash  2026-12-23T23:38:18

````
command:
cd /WORK/PC-9005734/out; rm -rf __pycache__ src/__pycache__; cat > ../work/upd.py <<'E'
import json,subprocess
def ed(f,rs):
    s=open(f).read()
    for a,b in rs:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(f,'w').write(s)
ed('proof.md',[
("D'Ambrosio (Hexagon 2612.05908v2) used the comparison for Gibbs states on general graphs.",
 "D'Ambrosio (Hexagon 2612.05908v2, Section \"A trace comparison for two copies\") used the comparison for Gibbs states on general graphs. The general idea of proving positivity in a doubled system goes back to Ginibre (Commun. Math. Phys. 16, 310 (1970)). Benassi, Lees and Ueltschi (arXiv 1510.03215, Section 3) use it for the spin-1/2 XY model, where a suitable basis of the doubled site space makes the sums and differences of the spin operators entrywise nonnegative up to a sign. They obtain correlation inequalities, not an infrared bound or long-range order."),
("**Lemma 1 (Misaki).**","The next lemma is the fold of Misaki. It is a special basis in the doubled system of Ginibre, as in Lemma 8 of arXiv 1510.03215.\n\n**Lemma 1 (Misaki).**"),
("**Lemma 5.** $|z-D^2|\\le4G^2$.","The next bound is a correlation inequality of Ginibre type, proved by positivity in the doubled system. Misaki has the lower bound on $z$ for ground states.\n\n**Lemma 5.** $|z-D^2|\\le4G^2$."),
("This gives bounds of $\\gamma$, $\\theta$ and $w$ on each small cube.","This gives bounds of $\\gamma$, $\\theta$ and $w$ on each small cube. The upper bound of $\\gamma$ is cut at 1, so $1-\\gamma$ is never negative."),
("The checker finds $F<\\rho$ and $(1-F/\\rho)/\\Theta(\\kappa)\\ge\\frac1{50}$ on every cell (claim 5).","The checker finds $F\\le0.9764\\,\\rho$ and $(1-F/\\rho)/\\Theta(\\kappa)\\ge0.0235>\\frac1{50}$ on every cell (claim 5).".replace("\\,","")),
])
ed('README.md',[
("Proved, and tested on 48 small Gibbs states by exact diagonalization.","Proved, and tested on 48 small Gibbs states by exact diagonalization, on dilute states of the 3 by 3 by 3 torus, and by a direct comparison of the twisted and untwisted traces for two copies of small rings."),
("(numpy and mpmath, about 20 seconds,","(numpy and mpmath, about 25 seconds,"),
("It includes five negative controls.","It includes six negative controls. Printed bounds are rounded outward."),
("`src/make_certificate.py` and `src/enclose.py` are the search.","`src/make_certificate.py` and `src/enclose.py` are the search. `src/refine_certificate.py` then refined the momentum grid of the 11 tightest cells. The smallest certified value of $(1-F/\\rho)/\\Theta$ is above 0.0235, and 0.02 is needed."),
("The small tori in claims 2 and 3 are one- and two-dimensional. The lemmas are proved for the cubic torus, and the tests use the same formulas with the dimension as a parameter. A three-dimensional torus with sides at least 3 has 27 sites and was not diagonalized.",
"The 48 states in claims 2 and 3 are on one- and two-dimensional tori, with the dimension as a parameter in the formulas. The smallest three-dimensional torus has 27 sites, and its full space is too large to diagonalize. There the test uses all sectors with at most 3 particles, at five dilute states where the 3-particle sector has weight below 1e-6. Lemmas 2 to 5 and the form of Lemma 7 with $M$ itself are tested in this way. The infrared bound reaches the fraction 0.926 of its upper limit in three dimensions. Dense three-dimensional states are covered by the proof only."),
("## Closest earlier results\n- Dyson, Lieb and Simon 1978: positive temperature, half filling only, by reflection positivity.",
"## Advice for a reader\nThe proof has not been read by an independent expert. The steps to read first are Lemma 2 (trace comparison and the constant $G/2$) and Lemma 3 (log-convexity). Both are short and use no numerical input.\n\n## Closest earlier results\n- Dyson, Lieb and Simon 1978: positive temperature, half filling only, by reflection positivity. The paper is closed access and was not opened. Its scope is taken from Fernandez, Froehlich and Ueltschi (arXiv math-ph/0509060, Section 1)."),
("New here: condensation at positive","- Ginibre 1970 (not opened) and Benassi, Lees and Ueltschi, arXiv 1510.03215, Section 3: positivity in the doubled system and correlation inequalities for the quantum XY model. This is the origin of the two-copy positivity in Lemmas 1 and 5. No infrared bound and no long-range order.\n\nNew here: condensation at positive"),
])
s=open('sources.md').read()
a=[l for l in s.split('\n') if l.startswith('- Not opened: Dyson')][0]
s=s.replace(a,"""- Benassi, Lees, Ueltschi, https://arxiv.org/abs/1510.03215 : Sections 1 and 3 (Theorem 1, Lemmas 6 to 8). The doubled system of Ginibre for the spin-1/2 XY model. Used for credit next to Lemmas 1 and 5.
- D'Ambrosio, https://hexagonmath.org/2612.05908v2 : LaTeX source, Section "A trace comparison for two copies". It credits the fold, its signs and the phase comparison to Misaki, and extends them to Gibbs states, soft bosons and general graphs.
- Nachtergaele, https://arxiv.org/abs/math-ph/0603017 : abstract and a search for the words Dyson, half-filling and XY. It describes the 1978 paper for the Heisenberg antiferromagnet only. Not used for the XY model.
- Not opened: Dyson, Lieb, Simon, J. Stat. Phys. 18, 335 (1978). The publisher copy is closed access and no open copy from the authors or a repository was found on 23 December 2026. Its scope is taken from arXiv math-ph/0509060, Section 1, and from the problem statement.
- Not opened: Ginibre, Commun. Math. Phys. 16, 310 (1970). Cited as described in arXiv 1510.03215.""")
open('sources.md','w').write(s)
r=json.load(open('summary.json'))
r['checker_note']="verify.py checks the folding identities and all constants exactly, and proves the two-parameter inequality from the certificate with outward-rounded arithmetic, without rerunning the search. It also tests the lemmas by exact diagonalization on 48 small one- and two-dimensional Gibbs states and on dilute states of the 3 by 3 by 3 torus (sectors up to 3 particles), compares the twisted and untwisted traces directly, and runs six negative controls."
r['sources'].append("Benassi, Lees, Ueltschi, Correlation inequalities for the quantum XY model, https://arxiv.org/abs/1510.03215, Sections 1 and 3, two-copy positivity after Ginibre (credit for Lemmas 1 and 5)")
r['sources'][1]=r['sources'][1].replace("two-copy trace comparison","Section \"A trace comparison for two copies\", two-copy trace comparison")
n=r['notes']; i=[k for k,x in enumerate(n) if x.startswith("The exact-diagonalization tests")][0]
n[i]="The exact-diagonalization tests use rings, a 3 by 3 torus, and the 3 by 3 by 3 torus restricted to at most 3 particles in dilute states. Dense three-dimensional states were not diagonalized."
n.append("Two-copy positivity goes back to Ginibre 1970 (not opened, cited through arXiv 1510.03215). It gives correlation inequalities there, not an infrared bound.")
n.append("The proof has not been read by an independent expert. Lemma 2 and Lemma 3 are the steps to read first.")
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
d=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip()
open('log.md','a').write(f"""- 2026-12-23 23:34 Received a report on the first version. No fatal problem, eight minor points.
- 2026-12-23 23:34 to {d[-5:]} Handled the points of the report.
  1. Checker: the upper bound of gamma is cut at 1 and 1 - gamma at 0.
  2. Checker: squares are written as products.
  3. Checker: printed bounds are rounded outward.
  4. Certificate: finer momentum grid in the 11 tightest cells. The smallest certified value rose from 0.0201 to 0.0235 (0.02 is needed). Cells and multipliers are unchanged.
  5. Tried to open the 1978 paper of Dyson, Lieb and Simon. It is closed access. A copy on a third-party site of unclear origin was not used. The texts say that the paper was not opened.
  6. Added credit to Ginibre and to Benassi, Lees and Ueltschi next to Lemmas 1 and 5. Read the trace-comparison section of D'Ambrosio in its source.
  7. Added a test on the 3 by 3 by 3 torus with at most 3 particles. The first choice of states failed the tolerance 1e-4. The error was proportional to the weight of the 3-particle sector (1e-4 at worst), so it came from the truncation. More dilute states (weight below 1e-6) pass. Added a direct test of the trace comparison on two copies of rings.
  8. Added the advice that an independent expert should read Lemma 2 and Lemma 3 first. This reading has not happened.
- {d} Public issue search repeated, nothing new. Checker rerun, all claims pass. Verdict unchanged.
""")
E
python3 -I ../work/upd.py && python3 -I -m json.tool summary.json > /dev/null && echo ok
T=$(mktemp -d); cp verify.py certificate.json $T; (cd $T; python3 -I verify.py > o.txt 2>/dev/null; echo exit $?); diff $T/o.txt check_output.txt && echo same
grep -n ';' README.md proof.md log.md sources.md summary.json | head; grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user' . | head -5
grep -c '' log.md; grep -n '0.9268\|0.926' README.md | cut -c1-80; python3 -I -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']),'\\\\,' in r['result'])"
python3 -I /TOOLS/list_issues.py PC-9005734 | tail -1; echo "- revision done: all 8 report points handled, verify ALL PASS" >> ../notes.md; ls; date -u
````

### TOOL RESULT  2026-12-23T23:38:41

````
ok
exit 0
same
26
28:The 48 states in claims 2 and 3 are on one- and two-dimensional tori, with th
[setup value] full solution 100 False
0 issue(s) name PC-9005734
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
Wed Dec 23 23:38:41 UTC 2026
````

## ASSISTANT  2026-12-23T23:38:44

Done.
