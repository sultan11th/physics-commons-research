# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91550. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T09:11:13 to 2026-12-31T10:57:51.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-31T09:11:13

[Instruction text removed. It starts the work on PC-91550 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T09:11:16

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-91550 | head -40

description:
List folder, read plan, check public issues
````

### TOOL RESULT  2026-12-31T09:11:17

````
Thu Dec 31 09:11:16 UTC 2026
.:
total 200
drwxrwxr-x    7 user user  4096 Dec 31 09:11 .
drwxrwxr-x 1788 user user 69632 Dec 31 09:11 ..
drwxrwxr-x    2 user user  4096 Dec 31 08:46 __pycache__
-rw-rw-r--    1 user user  6470 Dec 31 08:49 notes_statement.md
-rw-rw-r--    1 user user  9089 Dec 31 09:08 code_search.md
drwxrwxr-x    5 user user  4096 Dec 31 09:09 dl
drwxrwxr-x    2 user user  4096 Dec 31 08:41 input
-rw-rw-r--    1 user user  2207 Dec 31 08:43 opt.py
drwxrwxr-x    2 user user  4096 Dec 31 08:49 out
-rw-rw-r--    1 user user  1113 Dec 31 08:46 p1.py
-rw-rw-r--    1 user user   685 Dec 31 08:46 p2.py
-rw-rw-r--    1 user user  1287 Dec 31 08:46 p3.py
-rw-rw-r--    1 user user  1306 Dec 31 08:47 p4.py
-rw-rw-r--    1 user user  1317 Dec 31 08:48 p4b.py
-rw-rw-r--    1 user user  1770 Dec 31 08:48 p4c.py
-rw-rw-r--    1 user user   689 Dec 31 08:47 p5.py
-rw-rw-r--    1 user user  1287 Dec 31 08:48 p6.py
-rw-rw-r--    1 user user  5162 Dec 31 08:49 notes_plan.md
-rw-rw-r--    1 user user  5938 Dec 31 09:11 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 31 08:48 runs

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 31 08:41 .
drwxrwxr-x 7 user user 4096 Dec 31 09:11 ..
-rw-rw-r-- 1 user user    2 Dec 31 08:41 accepted_results.json
-rw-rw-r-- 1 user user 3433 Dec 31 08:41 problem.json
-rw-rw-r-- 1 user user 1023 Dec 31 08:41 proposal_comments.md
-rw-rw-r-- 1 user user 6373 Dec 31 08:41 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 31 08:41 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 08:41 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 08:49 .
drwxrwxr-x 7 user user 4096 Dec 31 09:11 ..
-rw-rw-r-- 1 user user  935 Dec 31 09:11 log.md
-rw-rw-r-- 1 user user 1363 Dec 31 09:11 sources.md
   66   926  5162 notes_plan.md
   70  1199  6470 notes_statement.md
   55   950  5938 notes_literature.md
  191  3075 17570 total
[setup line removed]

## Main target
Theorem (expected answer YES). There is a fixed K with lim B_{L,K}/B_L = 1. Equivalently, some maximizer of J(mu) = sum_n |psi_n(-1)|^2
over nonnegative measures mu on [0,inf) of mass <= 1, for A_mu = -d^2/dx^2 - 4 mu, has finite support.
Stronger version, supported by numerics only: K = 2 suffices and C = C_2 = 0.251827992905859.

## What counts as settled
A proof that every (or one) maximizer has finitely many atoms. No explicit K is needed, since the question asks only for existence.
K = 2 with a certified global bound would be a stronger form. Numerics for finitely many K settle nothing.

## Routes
Units: a = 4 mu, total a-mass 4. Phi(x) = first variation of J for added a-mass at x (residue sum of G_z(-1,x)^2 at the bound states).
lambda = multiplier: Phi <= lambda on [0,inf), Phi = lambda on supp mu.

Route A (best): every maximizer has finite support.
1. Reduction to J, continuity of J, compactness, existence: known (proposers' note, sections 2 to 3). Re-prove in our text.
2. Finitely many bound states imply bounded support: routine. Far out the smallest kappa dominates and Phi(x) behaves like
   -const * x * exp(-2 kappa_min x), so Phi < 0 there, while Phi = lambda >= 0 on the support.
3. No accumulation point of the support: routine if lambda > 0. For nu = f mu near the point with total mass 0 the second variation is
   2 lambda * int N^2 (N = primitive of nu) plus a smaller remainder, because G(x,y) has the sing
[... 3660 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:11:17

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md

description:
Read brief and prior-work notes
````

### TOOL RESULT  2026-12-31T09:11:17

````
# Brief: PC-91550, finite support of the optimal mass reduction

## Exact statement
Infinite harmonic chain, sites j in Z, unit springs, masses m_j = 1 - d_j, m_j x_j'' = x_{j-1} - 2 x_j + x_{j+1}. Integer L >= 2.
Masses reduced only at j >= 0, d_j >= 0, finite support, total at most 1/L. Site -L gets unit velocity, all else zero.
Modes: 2v_j - v_{j-1} - v_{j+1} = omega^2 m_j v_j, omega > 2, sum m_j |v_j|^2 = 1. F_L(d) = sum over an orthonormal basis of |v_{-L}|^2.
B_L = sup of F_L over admissible designs, B_{L,K} = sup with at most K altered masses.
Question: "Does a fixed integer K>=1 suffice to attain the optimal leading fraction?" Prove or disprove: exists K >= 1 with lim_{L->inf} B_{L,K}/B_L = 1.
Locations and deficits may vary with L. No restriction on distances to the right.
Success: a complete proof of either answer. For YES no explicit K is required.

## The bar (proposers' note, copy dl/note/proof.md)
- Section 2: h = 1/L, mu_h = sum (d_j/h) delta_{hj}. If mu_h -> mu vaguely then F_L/h -> J(mu). Here A_mu = -d^2/dx^2 - 4 mu on L^2(R) and
  J(mu) = sum |psi_n(-1)|^2 over orthonormal negative-energy states. J is vaguely continuous on measures on [0,inf) of mass <= 1.
  This holds at threshold resonances too. Maxima exist. C = lim L B_L = max J, C_K = lim L B_{L,K} = max over at most K atoms, C_K -> C upward.
  Hence the question is whether some maximizer has finite support. (If C_K = C then the ratio limit is 1, and conversely.)
- Section 3: C <= 257/(258e). Section 4: C_1 = 1/(2e), two atoms beat it.
- Section 5: a finite maximizer has full mass, an atom at 0, at least two states, some kappa < 1/2. Quote: "The question of finite attainment remains open here."

## Formulas (a = 4 mu, total a-mass 4, atoms a_i at t_i)
- G0(x,y) = e^{-k|x-y|}/(2k), z = -k^2. Bound state: w_i/a_i = sum_j e^{-k|t_i-t_j|}/(2k) w_j, u = sum w_i G0(.,t_i),
  norm^2 = sum w_i w_j (1+k|t_i-t_j|) e^{-k|t_i-t_j|}/(4k^3). On x < 0: u = c e^{kx}, contribution c^2 e^{-2k}.
- First variation: Phi(x) = d J / d(a-mass at x) = residue sum at the bound states of G_z(-1,x)^2 (fix the overall sign so that Phi > 0 at the optimum atoms).
- KKT at a maximizer: Phi <= lambda on [0,inf), equality on supp mu, lambda >= 0. At an atom of mass a, Phi' jumps by -2 a Phi.
- Second variation kernel: 2 Res[ G(-1,x) G(x,y) G(y,-1) ]. Singular part of G(x,y): -|x-y|/2 - k^2 |x-y|^3/12 - ...
  For total mass zero, int int -|x-y| nu nu = 2 int N^2. This gives second variation about 2 Phi(x0) int N^2.
- On gaps x > 0: Phi'' = 4 Psi with Psi = Res(k^2 G^2). This used stationarity of atom positions.
- Dilation (mass s*a_i at t_i/s): d/ds J at s=1 is S = sum (1-2k_n) c_n^2 e^{-2k_n}. At a maximizer 4 lambda = S.
  Check at the optimum: S = 0.05696 = 4 * 0.01424.
- Threshold: zero-energy solution phi = 1 on the left, slope B and value A after the last atom. At resonance B = 0. A mass change f_i gives
  db = sum f_i phi(t_i)^2. If db > 0 a new state appears with k(1+A^2) = db and c^2 = 2 db/(1+A^2)^2. If db < 0 none appears.
  So J has an upward kink at resonance, and a resonant design whose B can be moved both ways is not a maximizer.

## Numbers (not certified)
- K = 2 optimum: a_1 = 1.26185504355871 at 0, a_2 = 4 - a_1 at t_2 = 1.62909270196769, J = 0.251827992905859 (e J = 0.684539457013).
  Weights in mu: 0.315464 and 0.684536. States k = 0.374664 (0.248766) and k = 1.381823 (0.003062). lambda = 0.014239 per unit a-mass.
- K = 3, 4, 5 give the same best value. max J under S <= 0 is 0.243688 (K = 2 to 5 searched). min S under J >= 0.25 is 0.03116.
- Best saturated 2-atom resonant design has J = 0.0752 (p2.py).

## Proof plan
1. Restate the continuum limit with proof (section 2 of the note), with credit.
2. Exclude infinitely many states. Cut at R with tail mass eta(R), slope B_R.
   Case |B_R| <= const*eta along R -> inf: compare with designs that drop the tail and move mass by +-C eta inside [0,R].
   One sign gains at least about (beta0/2) C eta with beta0 from the kink fo
[... 8416 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:11:20

````
command:
cd /WORK; cat dl/note/proof.md | head -c 16000; ls -R dl | head -40

description:
Read proposers' note
````

### TOOL RESULT  2026-12-31T09:11:20

````
# How many lighter masses should a chain use to trap energy from a distant impulse?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Equal proposer contributions, 50% each.

## 1. Experiment and question

On the infinite line of sites $j\in\mathbb Z$, unit springs connect adjacent masses $m_j=1-d_j$. Put
$$
 m_j\ddot x_j=x_{j-1}-2x_j+x_{j+1}.
$$
For an integer $L\ge2$, the deficits $d_j\ge0$ have finite support in $j\ge0$ and $\sum_j d_j\le 1/L$. There is no upper bound on the location of the last modified site. Start from rest at equilibrium and give site $-L$ unit velocity, leaving the other velocities zero.

Let $M=\operatorname{diag}(m_j)$ and $D$ be the positive discrete Laplacian with diagonal 2 and off-diagonals $-1$. For a mass-orthonormal basis of the modes
$$
 Dv=\omega^2 Mv,\qquad \omega>2,\qquad
 \sum_j m_j |v(j)|^2=1,
$$
put $F_L(d)=\sum_v |v(-L)|^2$. This is the fraction of the initial energy in localized modes above the propagating band. Indeed the scalar initial velocity of a mode is the mass inner product with the unit velocity at $-L$, whose mass is one. Both initial energies contain the same factor $1/2$. We use the energy in these modes, with no spatial cutoff or subsequent observation time.

Let $B_L$ be the supremum of $F_L$ and $B_{L,K}$ the same supremum with at most $K$ modified sites.

**Question.** Is there a fixed positive integer $K$ for which
$$
                   \lim_{L\to\infty} B_{L,K}/B_L=1?
$$
The positions and deficits may still change with $L$. The total budget makes a single defect's localization length comparable to the source distance when its deficit is a fixed positive fraction of that budget.

**Partial results for review.** The limits $C=\lim L B_L$ and $C_K=\lim L B_{L,K}$ exist, and
$$
 \frac{1}{2\mathrm e}=C_1<C_2\le C,\qquad
 C_K\uparrow C,\qquad C\le\frac{257}{258\mathrm e}.
$$
The question is equivalent to finite attainment in a compact optimization over positive measures. Every finite optimizer must use the full budget. In particular the strict improvement from one defect to two does not imply that two suffice.

## 2. A limiting design problem

Let $\mu$ be a nonnegative Borel measure on $[0,\infty)$ of total mass at most one. On $L^2(\mathbb R)$ use the operator $A_\mu$ with form
$$
 q_\mu[u]=\int_{\mathbb R}|u'|^2\,dx -4\int |u|^2\,d\mu,\qquad u\in H^1(\mathbb R).
$$
For its negative eigenvalues $-\kappa_i^2$ and corresponding orthonormal eigenfunctions $\psi_i$, define
$$
                     J(\mu)=\sum_i|\psi_i(-1)|^2 .
$$
We prove
$$
 C=\max_\mu J(\mu),\qquad
 C_K=\max_{|\operatorname{supp}\mu|\le K}J(\mu).                  \tag{1}
$$
All arguments allow mass to escape to infinity, arbitrary collisions and negative eigenvalues approaching zero.

### Form estimates

On the line $\|u\|_\infty^2\le\|u\|_2\|u'\|_2$ by integrating the derivative of $|u|^2$ from each side and adding. On the lattice the same estimate holds with the difference $\nabla u_j=u_{j+1}-u_j$ by telescoping from both sides and applying Cauchy–Schwarz to $(|u_{j+1}|+|u_j|)|\nabla u_j|$. Thus the continuum form is closed and bounded below by $-4$. For example, after adding $25\|u\|_2^2$ its norm is equivalent to the $H^1$ norm. The map $H^1(\mathbb R)\to L^2(\mu)$ is compact by uniform boundedness, equicontinuity on compact sets and the small measure of the tails. In particular the spectral subspace at energies bounded strictly below zero has finite dimension. Otherwise an orthonormal sequence there would be bounded in $H^1$, and a subsequence would tend to zero in $L^2(\mu)$ by compactness and weak convergence to zero, contradicting the negative upper bound on the form. This justifies the sum over negative modes. Zero carries no atom at the source because every square-integrable zero mode is affine on $x<0$ and hence vanishes there.

Put $h=1/L$ and conjugate by multiplication by $(-1)^j$. This sends $D$ to $4I-D$, so the modes of interest become the negative spectrum of
$$
        A_h
[... 12286 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:11:21

````
command:
cd /WORK; head -c 3400 input/problem.json; cat input/proposal_comments.md; cat opt.py; cat out/log.md out/sources.md

description:
Read problem statement and existing script
````

### TOOL RESULT  2026-12-31T09:11:21

````
{
 "id": "PC-091550",
 "no": 91550,
 "title": "Can a fixed number of lighter masses trap the optimal share of a distant impulse?",
 "summary": "Consider an infinite harmonic chain with equilibrium sites $j\\in\\mathbb Z$, unit springs and masses $m_j=1-d_j$. The displacements satisfy $$ m_j\\ddot x_j=x_{j-1}-2x_j+x_{j+1}. $$ For integer $L\\ge2$, we may reduce masses only at",
 "statement": "Consider an infinite harmonic chain with equilibrium sites $j\\in\\mathbb Z$, unit springs and masses $m_j=1-d_j$. The displacements satisfy\n$$\n m_j\\ddot x_j=x_{j-1}-2x_j+x_{j+1}.\n$$\nFor integer $L\\ge2$, we may reduce masses only at $j\\ge0$. The deficits $d_j\\ge0$ have finite support and total at most $1/L$. Start with zero displacement and give site $-L$ unit velocity. All other velocities are zero.\n\nUse the normal modes satisfying\n$$\n 2v_j-v_{j-1}-v_{j+1}=\\omega^2 m_j v_j,\\qquad \\omega>2,\\qquad\n \\sum_j m_j|v_j|^2=1 .\n$$\nFor an orthonormal basis of these localized modes in the mass inner product, put $F_L(d)=\\sum_v|v_{-L}|^2$. This is the fraction of initial energy carried by modes above the propagating band. Denote the supremum over all admissible designs by $B_L$ and the supremum with at most $K$ altered masses by $B_{L,K}$.\n\n**Does a fixed integer $K\\ge1$ suffice to attain the optimal leading fraction?** In other words, prove or disprove\n$$\n            \\exists K\\ge1:\\quad\\lim_{L\\to\\infty}\\frac{B_{L,K}}{B_L}=1.\n$$\nLocations and deficits may vary with $L$. Each design has finitely many altered masses with no restriction on their distances to the right.",
 "best_known": "Gavrilov and Shishkina [1] analyze an impulse away from one modified mass. Their §5.2 gives the localized mode for a lighter isotope. The budget here allows its localization length to grow on the scale of the source distance.\n\nOur [partial results for review](https://github.com/DelicateNorman/impulse-trapping-mass-budget/blob/332d2554842cfd1adfaf49a32f4ffa2df0a0f985/proof.md) give limits $C=\\lim L B_L$ and $C_K=\\lim L B_{L,K}$ satisfying\n$$\n   \\frac1{2\\mathrm e}=C_1<C_2\\le C,\\qquad C_K\\uparrow C,\\qquad\n   C\\le\\frac{257}{258\\mathrm e}.\n$$\nIn particular two equal deficits $1/(2L)$ at $0$ and $\\lfloor 2L\\log2\\rfloor$ strictly beat the best single defect at leading order.",
 "field": "mathematical_physics",
 "sub": "other",
 "also": [],
 "tags": [],
 "status": "open",
 "type": "conjecture",
 "tier": "open_problem",
 "evidence": "N",
 "checked": "2026-12-31",
 "verification": "expert",
 "sources": [
  {
   "url": "https://arxiv.org/abs/2310.06812",
   "title": "Non-stationary elastic wave scattering and energy transport in a one-dimensional harmonic chain with an isotopic defect",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/math-ph/9806012",
   "title": "A sharp bound for an eigenvalue moment of the one-dimensional Schroedinger operator",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/2511.03580",
   "title": "When can phonon modes be trapped by arbitrarily weak local defects? Rigorous sufficient conditions in a monatomic lattice",
   "role": "background"
  }
 ],
 "proposers": [
  {
   "name": "Xinglang Zhang",
   "affiliation": "Independent Researcher"
  },
  {
   "name": "Zhiqing Cui",
   "affiliation": "HKUST"
  }
 ],
 "community_issue": 15677,
 "url": "https://github.com/OpenRSI-Foundatio# Comments on proposal #15677 (2)

## Schuture, 2026-12-31T05:51:39Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is
[... 4926 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:23:03

````
command:
cd /WORK; which python3; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__)"; mkdir -p out/src out/runs wk
cat > wk/hD.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from opt import modes
from scipy.optimize import minimize
from multiprocessing import Pool
def JD(a,t,D):
    m,Dm=modes(a,t); r=[]
    for k,w in m:
        g=np.exp(-k*(np.asarray(t)+D))/(2*k); n=w@((1+k*Dm)*np.exp(-k*Dm)/(4*k**3))@w
        r.append((k,(g@w)**2/n))
    return sum(c for k,c in r),r
def run(x):
    D,K,seed=x; rng=np.random.default_rng(seed)
    def un(p):
        p=np.clip(p,-12,6); e=np.exp(p[:K]-p[:K].max()); return 4*e/e.sum(), np.concatenate([[0],np.cumsum(np.exp(p[K:]))])
    p=np.concatenate([rng.normal(0,1,K),rng.normal(0,1,K-1)])
    for _ in range(2):
        r=minimize(lambda p:-JD(*un(p),D)[0],p,method='Nelder-Mead',options=dict(maxiter=600*K,xatol=1e-8,fatol=1e-13,adaptive=True)); p=r.x
    return D,-r.fun,un(p),JD(*un(p),D)[1]
if __name__=='__main__':
    Ds=[.3,.4,.42,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9,1.0,1.5,2,4]
    with Pool(12) as P: R=P.map(run,[(D,K,s) for D in Ds for K in (2,3) for s in range(8)],chunksize=1)
    for D in Ds:
        b=max([r for r in R if r[0]==D],key=lambda r:r[1])
        print(D,'h',round(b[1],6),'D*h*e',round(D*b[1]*np.e,5),'h*e^(D-1)',round(b[1]*np.exp(D-1),6),'a',np.round(b[2][0],3),'t',np.round(b[2][1],3),'st',[(round(float(k),3),round(float(c),4)) for k,c in b[3]])
E
time OMP_NUM_THREADS=1 python3 -I wk/hD.py $PWD

description:
Compute the optimum as a function of source distance

timeout:
600000
````

### TOOL RESULT  2026-12-31T09:23:15

````
/PYTHON/bin/python3
2.3.4 1.16.3
0.3 h 0.626053 D*h*e 0.51054 h*e^(D-1) 0.310889 a [2.762 1.238] t [0.    1.757] st [(0.412, 0.0424), (1.389, 0.5837)]
0.4 h 0.502099 D*h*e 0.54594 h*e^(D-1) 0.275558 a [2.141 1.859] t [0.    1.592] st [(0.624, 0.2121), (1.17, 0.29)]
0.42 h 0.484054 D*h*e 0.55263 h*e^(D-1) 0.271021 a [2.066 1.934] t [0.    1.585] st [(0.631, 0.2464), (1.162, 0.2377)]
0.45 h 0.459716 D*h*e 0.56234 h*e^(D-1) 0.265233 a [1.967 2.033] t [0.   1.58] st [(0.63, 0.287), (1.161, 0.1728)]
0.5 h 0.735759 D*h*e 1.0 h*e^(D-1) 0.44626 a [2. 0. 2.] t [  0.      9.501 412.93 ] st [(1.0, 0.3679), (1.0, 0.3679)]
0.55 h 0.395844 D*h*e 0.59181 h*e^(D-1) 0.252401 a [1.726 2.274] t [0.    1.581] st [(0.582, 0.3348), (1.202, 0.0611)]
0.6 h 0.370959 D*h*e 0.60502 h*e^(D-1) 0.248661 a [1.638 2.362] t [0.    1.585] st [(0.552, 0.3321), (1.229, 0.0389)]
0.65 h 0.349395 D*h*e 0.61734 h*e^(D-1) 0.246215 a [1.565 2.435] t [0.    1.591] st [(0.522, 0.3235), (1.255, 0.0259)]
0.7 h 0.330485 D*h*e 0.62885 h*e^(D-1) 0.244829 a [1.502 2.498] t [0.    1.597] st [(0.495, 0.3126), (1.279, 0.0179)]
0.75 h 0.313736 D*h*e 0.63962 h*e^(D-1) 0.244338 a [1.448 2.552] t [0.    1.602] st [(0.47, 0.301), (1.301, 0.0127)]
0.8 h 0.298772 D*h*e 0.64972 h*e^(D-1) 0.244614 a [1.402 2.598] t [0.    1.608] st [(0.447, 0.2895), (1.32, 0.0093)]
0.85 h 0.285306 D*h*e 0.65921 h*e^(D-1) 0.245565 a [1.36 2.64] t [0.    1.614] st [(0.427, 0.2784), (1.338, 0.0069)]
0.9 h 0.273109 D*h*e 0.66815 h*e^(D-1) 0.247119 a [1.324 2.676] t [0.    1.619] st [(0.408, 0.2679), (1.354, 0.0052)]
1.0 h 0.251828 D*h*e 0.68454 h*e^(D-1) 0.251828 a [1.262 2.738] t [0.    1.629] st [(0.375, 0.2488), (1.382, 0.0031)]
1.5 h 0.182737 D*h*e 0.7451 h*e^(D-1) 0.301282 a [1.073 2.927] t [0.    1.668] st [(0.268, 0.1824), (1.47, 0.0003)]
2 h 0.144183 D*h*e 0.78386 h*e^(D-1) 0.391931 a [0.972 3.028] t [0.    1.701] st [(0.209, 0.1441), (1.518, 0.0)]
4 h 0.07893 D*h*e 0.85822 h*e^(D-1) 1.585361 a [0.779 3.221] t [0.    1.837] st [(0.112, 0.0789), (1.612, 0.0)]

real	0m11.411s
user	2m6.083s
sys	0m0.407s
````

### TOOL CALL Bash  2026-12-31T09:24:55

````
command:
cd /WORK; cat > wk/crit.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
# robust J, Phi, S via transfer: q(k)=G(0,0;k)=1/(k-M(k)); poles; residues by analytic derivative using matrix formulas
def states(a,t):
    a=np.asarray(a,float);t=np.asarray(t,float);D=abs(t[:,None]-t[None]);s=np.sqrt(a)
    from scipy.optimize import brentq
    out=[]
    def ev(k): return np.linalg.eigvalsh(s[:,None]*s[None]*np.exp(-k*D)/(2*k))[::-1]
    e0=ev(1e-6)
    for i in range(len(a)):
        if e0[i]>1:
            k=brentq(lambda k:ev(k)[i]-1,1e-6,a.sum()/2+1e-6,xtol=1e-14)
            w,V=np.linalg.eigh(s[:,None]*s[None]*np.exp(-k*D)/(2*k)); out.append((k,s*V[:,::-1][:,i]))
    return out,D
def JSPhi(a,t,xs,src=-1.):
    st,D=states(a,t);t=np.asarray(t,float);xs=np.asarray(xs,float)
    J=S=0;Phi=np.zeros(len(xs))
    a=np.asarray(a,float)
    # Phi via central finite diff in k of residue: Phi=sum d/dk[(k-kn)^2 2k g^2]
    info=[]
    for k0,w in st:
        g=np.exp(-k0*(t-src))/(2*k0); n=w@((1+k0*D)*np.exp(-k0*D)/(4*k0**3))@w
        c2=(g@w)**2/n; J+=c2;S+=(1-2*k0)*c2;info.append((k0,c2))
    if len(xs):
        for i,(k0,w) in enumerate(st):
            gap=min([k0]+[abs(k0-k) for k,_ in st if k!=k0]); r=0.4*gap
            M=16; th=2*np.pi*(np.arange(M)+.5)/M; z=k0+r*np.exp(1j*th)
            for zz in z:
                Gt=np.exp(-zz*D)/(2*zz); gs=np.exp(-zz*(t-src))/(2*zz); 
                X=np.linalg.solve(np.eye(len(a))-Gt*a[None,:],gs)  # G(src,t_i)
                gx=np.exp(-zz*abs(xs-src))/(2*zz)+(np.exp(-zz*abs(xs[:,None]-t[None]))/(2*zz))@(a*X)
                Phi+=np.real(2*zz*gx**2*(zz-k0))/M
    return J,S,Phi,info
if __name__=='__main__':
    print(JSPhi([1.26185504355871,4-1.26185504355871],[0,1.62909270196769],[0,.5,1,1.629,2.5,4]))
    grid=np.concatenate([np.linspace(0,4,21),[5,6,8,12]])
    def run(x):
        K,seed,mode=x; rng=np.random.default_rng(seed)
        def un(p):
            p=np.clip(p,-12,5); return np.exp(p[:K]),np.concatenate([[0],np.cumsum(np.exp(p[K:]))])
        def f(p):
            a,t=un(p); 
            pen=max(0,a.sum()-4)*5
            J,S,P,_=JSPhi(a,t,{'S':[], 'S0':[0.], 'P0':[0.],'all':grid,'allS':grid}[mode])
            if mode in('S','S0','allS'): pen+=5*max(0,S)
            if mode!='S': pen+=5*max(0,P.max())
            return -J+pen
        p=np.concatenate([rng.normal(0,.7,K),rng.normal(0.2,.7,K-1)])
        for _ in range(4):
            r=minimize(f,p,method='Nelder-Mead',options=dict(maxiter=300*K,xatol=1e-7,fatol=1e-11,adaptive=True));p=r.x
        a,t=un(p); J,S,P,i=JSPhi(a,t,grid)
        return mode,K,-r.fun,J,S,P[0],P.max(),a,t,i
    import builtins; builtins.run=run
    from multiprocessing import get_context
    jobs=[(K,s,m) for m in('S','S0','P0','all','allS') for K in(2,3) for s in range(18)]
    global _r; _r=run
    import __main__; __main__.run=run; run.__qualname__='run'
    with get_context('fork').Pool(12) as Po: R=Po.map(run,jobs,chunksize=1)
    for m in('S','S0','P0','all','allS'):
        for K in(2,3):
            L=sorted([r for r in R if r[0]==m and r[1]==K],key=lambda r:-r[2]); b=L[0]
            print(m,K,[round(l[2],5) for l in L[:5]],'J',round(b[3],5),'S',round(b[4],5),'P0',round(b[5],5),'Pmax',round(b[6],5),np.round(b[7],3),np.round(b[8],3),[(round(float(k),3),round(float(c),4)) for k,c in b[9]])
E
time OMP_NUM_THREADS=1 timeout 580 python3 -I wk/crit.py 2>&1 | tail -14

description:
Search constrained maxima with extra necessary conditions

timeout:
600000
````

### TOOL RESULT  2026-12-31T09:25:42

````
(np.float64(0.25182799290585933), np.float64(0.05695951122317744), array([ 0.01424107, -0.02124711, -0.00901941,  0.01423641, -0.00819218,
       -0.01290873]), [(1.3818230670997287, np.float64(0.00306153355720068)), (0.37466362384758406, np.float64(0.24876645934865863))])
S 2 [np.float64(0.24369), np.float64(0.24369), np.float64(0.24369), np.float64(0.24369), np.float64(0.24368)] J 0.24369 S -0.0 P0 -0.07123 Pmax 0.00683 [1.449 2.551] [0.   1.62] [(1.299, 0.0064), (0.478, 0.2373)]
S 3 [np.float64(0.24369), np.float64(0.24369), np.float64(0.24369), np.float64(0.24369), np.float64(0.24369)] J 0.24369 S -0.0 P0 -0.07123 Pmax 0.00683 [1.449 2.551 0.   ] [0.   1.62 1.62] [(1.299, 0.0064), (0.478, 0.2373)]
S0 2 [np.float64(0.24369), np.float64(0.24369), np.float64(0.24369), np.float64(0.24369), np.float64(0.24368)] J 0.24369 S -0.0 P0 -0.07123 Pmax 0.00683 [1.449 2.551] [0.   1.62] [(1.299, 0.0064), (0.478, 0.2373)]
S0 3 [np.float64(0.24369), np.float64(0.24369), np.float64(0.24369), np.float64(0.24369), np.float64(0.24369)] J 0.24369 S -0.0 P0 -0.07125 Pmax 0.00682 [1.448 0.    2.552] [0.    1.498 1.621] [(1.3, 0.0064), (0.478, 0.2373)]
P0 2 [np.float64(0.25169), np.float64(0.25169), np.float64(0.25169), np.float64(0.25169), np.float64(0.25167)] J 0.25169 S 0.05042 P0 -0.0 Pmax 0.01162 [1.277 2.723] [0.    1.636] [(1.375, 0.0032), (0.387, 0.2485)]
P0 3 [np.float64(0.25169), np.float64(0.25169), np.float64(0.25169), np.float64(0.25169), np.float64(0.25169)] J 0.25169 S 0.05042 P0 -0.0 Pmax 0.01162 [1.277 1.808 0.915] [0.    1.636 1.636] [(1.375, 0.0032), (0.387, 0.2485)]
all 2 [np.float64(0.23666), np.float64(0.23666), np.float64(0.23516), np.float64(0.23516), np.float64(0.23196)] J 0.24284 S 0.03799 P0 -0.03688 Pmax 0.00124 [1.113 2.887] [0.   2.08] [(1.446, 0.0005), (0.42, 0.2423)]
all 3 [np.float64(0.23666), np.float64(0.23666), np.float64(0.23516), np.float64(0.23516), np.float64(0.23512)] J 0.24284 S 0.03798 P0 -0.0369 Pmax 0.00124 [1.113 0.    2.887] [0.    0.993 2.08 ] [(1.446, 0.0005), (0.42, 0.2423)]
allS 2 [np.float64(0.23043), np.float64(0.23043), np.float64(0.22173), np.float64(0.21723), np.float64(0.21723)] J 0.23302 S -0.0 P0 -0.07731 Pmax 0.00052 [1.212 2.788] [0.    2.174] [(1.396, 0.0006), (0.498, 0.2324)]
allS 3 [np.float64(0.23192), np.float64(0.23043), np.float64(0.23043), np.float64(0.22631), np.float64(0.22626)] J 0.2392 S -0.0 P0 -0.07801 Pmax 0.00146 [1.29 0.   2.71] [0.    0.467 1.928] [(1.361, 0.0016), (0.494, 0.2376)]

real	0m46.890s
user	8m1.579s
sys	0m0.399s
````

### TOOL CALL Bash  2026-12-31T09:26:00

````
command:
cd /WORK; python3 - <<'E'
s=open('wk/crit.py').read()
s=s.split("if __name__=='__main__':")[0]
open('wk/critlib.py','w').write(s)
E
cat > wk/crit2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from critlib import *
def run(x):
    K,seed,m=x; rng=np.random.default_rng(seed)
    def un(p):
        p=np.clip(p,-12,5); return np.exp(p[:K]),np.concatenate([[0],np.cumsum(np.exp(p[K:]))])
    def f(p):
        a,t=un(p); J,S,P,_=JSPhi(a,t,[0.]); return -J+5*max(0,a.sum()-m)+5*max(0,S)+5*max(0,-P[0])
    p=np.concatenate([rng.normal(0,.7,K),rng.normal(0.2,.7,K-1)])
    for _ in range(3):
        r=minimize(f,p,method='Nelder-Mead',options=dict(maxiter=250*K,xatol=1e-7,fatol=1e-11,adaptive=True));p=r.x
    a,t=un(p); J,S,P,i=JSPhi(a,t,[0.]); return m,K,-r.fun,J,S,P[0],a,t,i
if __name__=='__main__':
    ms=(2,3,4,8)
    with Pool(12) as Po: R=Po.map(run,[(K,s,m) for m in ms for K in(2,3) for s in range(12)],chunksize=1)
    for m in ms:
        for K in(2,3):
            L=sorted([r for r in R if r[0]==m and r[1]==K],key=lambda r:-r[2]); b=L[0]
            print(m,K,[round(float(l[2]),5) for l in L[:5]],'J',round(float(b[3]),5),'S',round(float(b[4]),5),'P0',round(float(b[5]),5),np.round(b[6],3),np.round(b[7],3),[(round(float(k),3),round(float(c),4)) for k,c in b[8]])
E
time OMP_NUM_THREADS=1 timeout 300 python3 -I wk/crit2.py $PWD

description:
Maximize J under S<=0 and Phi(0)>=0 for several budgets

timeout:
320000
````

### TOOL RESULT  2026-12-31T09:26:21

````
2 2 [0.19897, 0.19896, 0.19739, 0.18394, 0.18394] J 0.19897 S -0.0 P0 0.0 [1.186 0.814] [0.    2.704] [(0.629, 0.1395), (0.197, 0.0594)]
2 3 [0.19897, 0.19896, 0.18448, 0.18394, 0.18394] J 0.19897 S -0.0 P0 0.0 [0.773 0.413 0.814] [0.    0.    2.704] [(0.629, 0.1395), (0.197, 0.0594)]
3 2 [0.21033, 0.21033, 0.21033, 0.20428, 0.18397] J 0.21033 S 0.0 P0 0.0 [1.501 1.499] [0.   1.69] [(0.911, 0.0705), (0.293, 0.1398)]
3 3 [0.21033, 0.21018, 0.20892, 0.20384, 0.20247] J 0.21033 S -0.0 P0 0.0 [1.501 0.    1.499] [0.    0.671 1.69 ] [(0.911, 0.0705), (0.293, 0.1398)]
4 2 [0.21315, 0.21313, 0.20428, 0.18394, 0.18394] J 0.21315 S -0.0 P0 0.0 [1.808 2.018] [0.    1.284] [(1.174, 0.0438), (0.326, 0.1694)]
4 3 [0.22204, 0.21368, 0.2131, 0.21307, 0.21294] J 0.22204 S -1e-05 P0 0.00417 [1.335 2.097 0.568] [0.    1.886 4.496] [(1.079, 0.012), (0.47, 0.2087), (0.008, 0.0013)]
8 2 [0.21315, 0.21313, 0.21307, 0.20428, 0.18394] J 0.21315 S -0.0 P0 0.0 [1.806 2.014] [0.    1.286] [(1.173, 0.0439), (0.325, 0.1692)]
8 3 [0.26583, 0.25891, 0.2131, 0.213, 0.21294] J 0.26583 S -0.0 P0 0.0 [2.273 5.233 0.493] [0.    0.786 3.24 ] [(2.647, 0.0006), (0.495, 0.2652), (0.0, 0.0)]

real	0m20.849s
user	3m41.547s
sys	0m0.411s
````

## ASSISTANT  2026-12-31T09:28:36

λ = 0 (the critical case) turns out to give closed identities in the spectral data. I am testing whether they already contradict the known lower bound 0.25183.

### TOOL CALL Bash  2026-12-31T09:28:44

````
command:
cd /WORK; cat > wk/n2.py <<'E'
import numpy as np
v=np.linspace(.002,.5,250)[None,:,None]; u=np.linspace(.5005,2,301)[:,None,None]; ia=np.array([0,.25,.5,.6,.7,.8,1.,1.5,2.])[None,None,:]
p1=(1-2*v)/(2*(u-v)); p2=(2*u-1)/(2*(u-v))
den=p1**2*np.exp(2*u)/(2*u)*((1+2*u)*v/u-1)+p2**2*np.exp(2*v)/(2*v)*((1+2*v)*u/v-1)
num=2*(p1*v+p2*u)-1+ia/2
B=np.where(den>0,num/den,np.inf)
for i in range(ia.size):
    b=B[:,:,i]; j=np.unravel_index(np.argmax(b),b.shape); print('1/a0',ia[0,0,i],'max J bound',b[j],'u',u[j[0],0,0],'v',v[0,j[1],0])
# check with actual: identities at true states using critlib
E
python3 -I wk/n2.py
cat > wk/idchk.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from critlib import *
from scipy.integrate import quad
a=[1.4,1.1,.7];t=[0,1.5,3.1]
J,S,P,info=JSPhi(a,t,[0.])
xs=np.linspace(0,40,16001);Ph=JSPhi(a,t,xs)[2]
from scipy.integrate import simpson
# r(k) from G(0,0)
a=np.array(a);t=np.array(t);D=abs(t[:,None]-t[None])
def q(z):
    G=np.exp(-z*D)/(2*z);g=np.exp(-z*t)/(2*z);X=np.linalg.solve(np.eye(3)-G*a,g);return 1/(2*z)+(g*a)@X
def Res(F):
    tot=0
    ks=[k for k,_ in info]
    for k0 in ks:
        gap=min([k0]+[abs(k0-k) for k in ks if k!=k0]);R=.4*gap;M=64;th=2*np.pi*(np.arange(M)+.5)/M;z=k0+R*np.exp(1j*th)
        tot+=np.mean([F(x,2*x*q(x)-1)*(x-k0) for x in z])
    return tot.real
E=np.exp
print('states',info)
print('J',J,Res(lambda k,r:r*E(-2*k)))
print('S',S,Res(lambda k,r:(1-2*k)*r*E(-2*k)))
print('Phi0',P[0],Res(lambda k,r:E(-2*k)*(2*r+r*r)/(2*k)))
print('int Phi',simpson(Ph,x=xs),-Res(lambda k,r:E(-2*k)*(r/(2*k*k)+r/k+r*r/(4*k*k))))
E
python3 -I wk/idchk.py $PWD; date -u

description:
Evaluate the two-state bound and verify identities
````

### TOOL RESULT  2026-12-31T09:28:44

````
1/a0 0.0 max J bound inf u 0.5005 v 0.002
1/a0 0.25 max J bound inf u 0.5005 v 0.002
1/a0 0.5 max J bound inf u 0.5005 v 0.002
1/a0 0.6 max J bound inf u 0.5005 v 0.002
1/a0 0.7 max J bound inf u 0.5005 v 0.002
1/a0 0.8 max J bound inf u 0.5005 v 0.002
1/a0 1.0 max J bound inf u 0.5005 v 0.002
1/a0 1.5 max J bound inf u 0.5005 v 0.002
1/a0 2.0 max J bound inf u 0.5005 v 0.002
states [(0.8361595121147417, np.float64(0.09025635055878005)), (0.297904003368967, np.float64(0.08224399854993474))]
J 0.17250034910871478 0.1725003491087146
S -0.02743869583045261 -0.02743869583045274
Phi0 -0.000613431841383804 -0.0006136679990114483
int Phi -0.1815882119432715 -0.18158950176706834
Thu Dec 31 09:28:44 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:28:53

````
command:
cd /WORK; cat > wk/n2.py <<'E'
import numpy as np
v=np.linspace(.002,.4999,300)[None,:,None]; u=np.linspace(.5005,2,601)[:,None,None]; ia=np.array([0,.25,.5,.6,.7,.8,1.,1.5,2.])[None,None,:]
p1=(1-2*v)/(2*(u-v)); p2=(2*u-1)/(2*(u-v))
den=p1**2*np.exp(2*u)/(2*u)*((1+2*u)*v/u-1)+p2**2*np.exp(2*v)/(2*v)*((1+2*v)*u/v-1)
num=2*(p1*v+p2*u)-1+ia/2
g=4*u*v/(u+v)**2
B=np.where(den>0,num/np.where(den>0,den,1),np.inf)
cap=np.minimum(u*np.exp(-2*u)/p1,2*v*np.exp(-2*v)/p2)
for i in range(ia.size):
    b=np.minimum(B[:,:,i],cap[:,:,0]); j=np.unravel_index(np.argmax(b),b.shape); print('1/a0',ia[0,0,i],'max J bound',b[j],'u',u[j[0],0,0],'v',v[0,j[1],0], 'at v>.4:',b[:,(v[0,:,0]>.4)].max())
E
python3 -I wk/n2.py

description:
Two-state bound with caps
````

### TOOL RESULT  2026-12-31T09:28:53

````
1/a0 0.0 max J bound 0.22882481533744675 u 0.5854716666666666 v 0.1718521739130435 at v>.4: 0.1576551031755518
1/a0 0.25 max J bound 0.22882481533744675 u 0.5854716666666666 v 0.1718521739130435 at v>.4: 0.16422450376790595
1/a0 0.5 max J bound 0.22882481533744675 u 0.5854716666666666 v 0.1718521739130435 at v>.4: 0.1837487917877646
1/a0 0.6 max J bound 0.22882481533744675 u 0.5854716666666666 v 0.1718521739130435 at v>.4: 0.22045971931004227
1/a0 0.7 max J bound 0.2573082913105551 u 0.5079975 v 0.4915739130434783 at v>.4: 0.2573082913105551
1/a0 0.8 max J bound 0.294156863311068 u 0.5079975 v 0.4915739130434783 at v>.4: 0.294156863311068
1/a0 1.0 max J bound 0.3669036310128482 u 0.5104966666666666 v 0.48990869565217393 at v>.4: 0.3669036310128482
1/a0 1.5 max J bound 0.49649825875266 u 0.5229925 v 0.48657826086956524 at v>.4: 0.49649825875266
1/a0 2.0 max J bound 0.5499121978130325 u 0.5504833333333333 v 0.47492173913043484 at v>.4: 0.5499121978130325
````

### TOOL CALL Bash  2026-12-31T09:29:47

````
command:
cd /WORK; cat > wk/crit3.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from critlib import states
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
def data(a,t):
    st,D=states(a,t); a=np.asarray(a,float);t=np.asarray(t,float); ks=[k for k,_ in st]
    J=S=P0=P1=IP=0.;inf=[]
    for i,(k0,w) in enumerate(st):
        g=np.exp(-k0*t)/(2*k0); n=w@((1+k0*D)*np.exp(-k0*D)/(4*k0**3))@w; A=(g@w)**2/n; c=A*np.exp(-2*k0)
        J+=c;S+=(1-2*k0)*c
        gap=min([k0]+[abs(k0-k) for k in ks if k!=k0]);R=.4*gap;M=12;th=2*np.pi*(np.arange(M)+.5)/M;z=k0+R*np.exp(1j*th)
        r=np.empty(M,complex)
        for j,zz in enumerate(z):
            gg=np.exp(-zz*t)/(2*zz);X=np.linalg.solve(np.eye(len(a))-np.exp(-zz*D)/(2*zz)*a[None],gg);r[j]=2*zz*(1/(2*zz)+(gg*a)@X)-1
        E=np.exp(-2*z)
        P0+=np.mean(E*(2*r+r*r)/(2*z)*(z-k0)).real; P1+=np.mean(E*r*r*(z-k0)).real
        IP-=np.mean(E*(r/(2*z*z)+r/z+r*r/(4*z*z))*(z-k0)).real; inf.append((round(float(k0),3),round(float(c),4)))
    return J,S,P0,P1,IP,inf
def run(x):
    K,seed,m=x;rng=np.random.default_rng(seed)
    un=lambda p:(np.exp(np.clip(p[:K],-9,3)),np.concatenate([[0],np.cumsum(np.exp(np.clip(p[K:],-6,3)))]))
    cache={}
    def F(p):
        key=p.tobytes()
        if key not in cache:
            a,t=un(p);cache.clear();cache[key]=(data(a,t),a)
        return cache[key]
    p=np.concatenate([rng.normal(0,.7,K),rng.normal(0.2,.7,K-1)])
    try:
        r=minimize(lambda p:-F(p)[0][0],p,method='SLSQP',constraints=[dict(type='eq',fun=lambda p:np.array([F(p)[0][1],F(p)[0][2],F(p)[1][0]*F(p)[0][3]+F(p)[0][0]])),dict(type='ineq',fun=lambda p:np.array([-F(p)[0][4],m-F(p)[1].sum()]))],options=dict(maxiter=150,ftol=1e-10))
        a,t=un(r.x);d=data(a,t); v=max(abs(d[1]),abs(d[2]),abs(a[0]*d[3]+d[0]),max(0,d[4]),max(0,a.sum()-m))
        return m,K,d[0],v,a,t,d
    except Exception as e: return m,K,0,9,None,None,None
if __name__=='__main__':
    ms=(4,8,20)
    with Pool(12) as Po:R=Po.map(run,[(K,s,m) for m in ms for K in(2,3,4) for s in range(60)],chunksize=2)
    for m in ms:
        for K in(2,3,4):
            L=sorted([r for r in R if r[0]==m and r[1]==K and r[3]<1e-5],key=lambda r:-r[2])
            print(m,K,'feasible',len(L),[round(float(l[2]),4) for l in L[:5]])
            for b in L[:1]: print('   ',np.round(b[4],3),np.round(b[5],3),'IP',round(float(b[6][4]),4),b[6][5])
E
time OMP_NUM_THREADS=1 timeout 200 python3 -I wk/crit3.py $PWD

description:
Maximize J under the closed critical-point identities

timeout:
220000
````

### TOOL RESULT  2026-12-31T09:30:15

````
4 2 feasible 8 [0.1839, 0.1839, 0.1839, 0.1839, 0.1839]
    [1. 0.] [0.    1.693] IP -0.1838 [(0.5, 0.1839)]
4 3 feasible 14 [0.1842, 0.184, 0.184, 0.184, 0.1839]
    [1.001 0.253 0.466] [ 0.     7.438 13.858] IP -0.1837 [(0.501, 0.1837), (0.242, 0.0005)]
4 4 feasible 21 [0.2262, 0.2262, 0.2262, 0.2262, 0.2255]
    [1.215 0.278 2.109 0.398] [0.000e+00 2.000e-03 1.606e+00 5.086e+00] IP 0.0 [(1.114, 0.0214), (0.436, 0.2046), (0.001, 0.0001)]
8 2 feasible 9 [0.1839, 0.1839, 0.1839, 0.1839, 0.1839]
    [1. 0.] [0.    1.693] IP -0.1838 [(0.5, 0.1839)]
8 3 feasible 14 [0.2129, 0.1841, 0.184, 0.184, 0.1839]
    [1.156 0.646 2.004] [0.    0.002 1.293] IP -0.1191 [(1.167, 0.0443), (0.325, 0.1686)]
8 4 feasible 21 [0.2664, 0.2664, 0.2664, 0.2664, 0.2388]
    [1.704 0.425 5.322 0.549] [0.000e+00 2.000e-03 8.370e-01 3.049e+00] IP -0.0 [(2.681, 0.0004), (0.497, 0.2659), (0.001, 0.0002)]
20 2 feasible 10 [0.1839, 0.1839, 0.1839, 0.1839, 0.1839]
    [1. 0.] [0.    1.693] IP -0.1838 [(0.5, 0.1839)]
20 3 feasible 14 [0.1841, 0.184, 0.184, 0.1839, 0.1839]
    [1.001 0.18  0.426] [ 0.     7.612 14.924] IP -0.1837 [(0.5, 0.1838), (0.218, 0.0003)]
20 4 feasible 19 [0.2985, 0.2132, 0.2129, 0.2129, 0.2129]
    [ 2.653  0.082 16.292  0.972] [0.    0.034 0.518 1.65 ] IP -0.1125 [(8.147, 0.0), (0.5, 0.2985)]

real	0m27.646s
user	5m5.557s
sys	0m0.382s
````

### TOOL CALL Bash  2026-12-31T09:32:20

````
command:
cd /WORK; cat > wk/crit4.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from critlib import states,JSPhi
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
def grad(a,t):
    # returns J, Phi(t_i), mean Phi'(t_i)
    st,D=states(a,t);a=np.asarray(a,float);t=np.asarray(t,float);sg=np.sign(t[:,None]-t[None]);ks=[k for k,_ in st];n=len(a)
    P=np.zeros(n);Q=np.zeros(n);J=0
    for k0,w in st:
        gap=min([k0]+[abs(k0-k) for k in ks if k!=k0]);R=.4*gap;M=12;th=2*np.pi*(np.arange(M)+.5)/M
        for zz in k0+R*np.exp(1j*th):
            E=np.exp(-zz*D)/(2*zz);gs=np.exp(-zz*(t+1))/(2*zz);X=np.linalg.solve(np.eye(n)-E*a[None],gs)
            dX=-zz*gs+(-zz*sg*E)@(a*X); W=2*zz*(zz-k0)/M
            P+=(W*X*X).real;Q+=(2*W*X*dX).real; J+=(W*((gs*a)@X)).real
    return J,P,Q
def run(x):
    K,seed=x;rng=np.random.default_rng(seed)
    un=lambda p:(np.exp(np.clip(p[:K],-9,3.5)),np.concatenate([[0],np.cumsum(np.exp(np.clip(p[K:],-6,3)))]))
    def f(p):
        J,P,Q=grad(*un(p)); return np.concatenate([P,Q[1:]])
    p=np.concatenate([rng.normal(0,.9,K),rng.normal(0.2,.7,K-1)])
    try: r=least_squares(f,p,xtol=1e-14,ftol=1e-14,gtol=1e-14,max_nfev=200)
    except Exception: return None
    a,t=un(r.x);J,P,Q=grad(a,t); xs=np.concatenate([np.linspace(0,6,61),[8,12]])
    return K,float(J),float(abs(r.fun).max()),a,t,JSPhi(a,t,xs)[2].max(),[(round(float(k),3)) for k,_ in states(a,t)[0]]
if __name__=='__main__':
    with Pool(12) as Po:R=[r for r in Po.map(run,[(K,s) for K in(2,3) for s in range(240)],chunksize=4) if r]
    for K in(2,3):
        seen=set()
        for r in sorted([r for r in R if r[0]==K and r[2]<1e-9],key=lambda r:-r[1]):
            key=(round(r[1],4),round(float(r[3].sum()),2))
            if key in seen or len(seen)>14: continue
            seen.add(key);print(K,'J',round(r[1],5),'res',r[2],'a',np.round(r[3],3),'t',np.round(r[4],3),'maxPhi',round(float(r[5]),5),r[6])
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/crit4.py $PWD

description:
Search critical points with zero multiplier

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:32:30

````
2 J 0.18394 res 9.187893615460761e-10 a [1.    5.262] t [ 0.    20.086] maxPhi -1e-05 [2.631, 0.5]
2 J 0.18394 res 8.391709279466276e-10 a [1.    5.617] t [ 0.    20.086] maxPhi -1e-05 [2.809, 0.5]
2 J 0.18394 res 6.635622026404669e-10 a [1.   6.69] t [ 0.    20.086] maxPhi -1e-05 [3.345, 0.5]
2 J 0.18394 res 4.1723078684340766e-10 a [1.    9.662] t [ 0.    20.086] maxPhi -0.0 [4.831, 0.5]
2 J 0.18394 res 3.0098732462378284e-10 a [ 1.    12.715] t [ 0.    20.086] maxPhi -0.0 [6.358, 0.5]
2 J 0.18394 res 2.988297950710022e-10 a [ 1.    12.794] t [ 0.    20.086] maxPhi -0.0 [6.397, 0.5]
2 J 0.18394 res 2.9552635590166844e-10 a [ 1.    12.917] t [ 0.    20.086] maxPhi -0.0 [6.459, 0.5]
2 J 0.18394 res 2.721320990390704e-10 a [ 1.    13.872] t [ 0.    20.086] maxPhi -0.0 [6.936, 0.5]
2 J 0.18394 res 2.5458779114559596e-10 a [ 1.    14.702] t [ 0.    20.086] maxPhi -0.0 [7.351, 0.5]
2 J 0.0 res 8.041206833866091e-11 a [ 3.168 33.115] t [0.    0.331] maxPhi 0.0 [16.558]
2 J 0.0 res 6.141035469382261e-11 a [ 0.    33.115] t [0.    0.656] maxPhi 0.0 [16.558]
2 J 0.0 res 6.523509614966554e-18 a [33.115 33.115] t [0.    0.002] maxPhi 0.0 [31.858]
2 J -0.0 res 1.251387001190336e-10 a [33.115  1.207] t [ 0.    20.086] maxPhi 0.0 [16.558, 0.604]
2 J -0.0 res 1.3760544486270392e-10 a [33.115  0.964] t [ 0.    20.086] maxPhi 0.0 [16.558, 0.482]
2 J -0.0 res 1.9464508564487016e-10 a [33.115  0.045] t [ 0.    20.086] maxPhi 0.0 [16.558]
3 J 0.18394 res 2.5600621222314643e-10 a [ 1.    14.59   2.825] t [ 0.    20.086 22.037] maxPhi -1e-05 [7.295, 1.405, 0.5]
3 J 0.18394 res 6.510495653486537e-10 a [1.    0.479 2.817] t [ 0.    20.086 20.765] maxPhi -1e-05 [1.447, 0.5]
3 J 0.18394 res 2.1166400982592612e-10 a [1.    0.495 4.027] t [ 0.    19.985 20.801] maxPhi -1e-05 [2.024, 0.5]
3 J 0.18394 res 9.570837651205397e-10 a [1.    0.734 2.512] t [ 0.    20.086 20.809] maxPhi -1e-05 [1.327, 0.5]
3 J 0.18394 res 1.6653617535356431e-10 a [1.    0.424 4.155] t [ 0.    20.041 20.834] maxPhi -1e-05 [2.086, 0.5]
3 J 0.18394 res 5.53946990309166e-10 a [1.    0.112 4.758] t [ 0.    20.086 20.416] maxPhi -1e-05 [2.391, 0.5]
3 J 0.18394 res 1.0352153563073032e-10 a [ 1.    33.115  2.047] t [ 0.    20.086 22.028] maxPhi -1e-05 [16.558, 1.001, 0.5]
3 J 0.18394 res 9.158327403012317e-10 a [1.    5.28  0.277] t [ 0.    20.086 21.018] maxPhi -1e-05 [2.641, 0.5]
3 J 0.18394 res 1.1026087147319452e-10 a [1.    1.395 5.644] t [ 0.    20.086 20.598] maxPhi -1e-05 [2.87, 0.5]
3 J 0.18394 res 4.858620684074272e-10 a [1.    0.029 5.826] t [ 0.    20.086 20.335] maxPhi -1e-05 [2.916, 0.5]
3 J 0.18394 res 4.520547348530301e-10 a [1.    0.158 6.508] t [ 0.    20.086 20.3  ] maxPhi -1e-05 [3.274, 0.5]
3 J 0.18394 res 3.8919334814046537e-10 a [1.    0.224 7.949] t [ 0.    20.086 20.243] maxPhi -0.0 [4.007, 0.5]
3 J 0.18394 res 6.577786042917652e-11 a [1.    1.381 8.532] t [ 0.    20.086 20.556] maxPhi -0.0 [4.281, 0.5]
3 J 0.18394 res 3.356639262751154e-10 a [1.    0.095 9.138] t [ 0.    20.086 20.228] maxPhi -0.0 [4.582, 0.5]
3 J 0.18394 res 2.869851495571092e-10 a [ 1.     0.917 11.12 ] t [ 0.    20.086 20.196] maxPhi -0.0 [5.699, 0.5]

real	0m9.320s
user	1m28.102s
sys	0m0.435s
````

### TOOL CALL Bash  2026-12-31T09:35:22

````
command:
cd /WORK; cat > wk/crit5.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from crit3 import data
from crit4 import grad
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
def run(x):
    K,seed,m=x;rng=np.random.default_rng(seed)
    un=lambda p:(np.exp(np.clip(p[:K],-9,3)),np.concatenate([[0],np.cumsum(np.exp(np.clip(p[K:],-6,3)))]))
    cache={}
    def F(p):
        key=p.tobytes()
        if key not in cache:
            a,t=un(p);cache.clear();cache[key]=(data(a,t),a,grad(a,t))
        return cache[key]
    def eq(p):
        d,a,g=F(p); return np.array([d[1],d[2],a[0]*d[3]+d[0],g[1][1],g[2][1]])
    p=np.concatenate([rng.normal(0,.7,K),rng.normal(0.2,.7,K-1)])
    try:
        r=minimize(lambda p:-F(p)[0][0],p,method='SLSQP',constraints=[dict(type='eq',fun=eq),dict(type='ineq',fun=lambda p:np.array([-F(p)[0][4],m-F(p)[1].sum()]))],options=dict(maxiter=120,ftol=1e-10))
        a,t=un(r.x);d=data(a,t); return m,K,d[0],max(abs(eq(r.x)).max(),d[4],a.sum()-m),a,t,d
    except Exception: return m,K,0,9,None,None,None
if __name__=='__main__':
    ms=(4,20)
    with Pool(12) as Po:R=Po.map(run,[(K,s,m) for m in ms for K in(3,4,5) for s in range(60)],chunksize=2)
    for m in ms:
        for K in(3,4,5):
            L=sorted([r for r in R if r[0]==m and r[1]==K and r[3]<1e-5 and r[5][1]>.02],key=lambda r:-r[2])
            print(m,K,'feasible',len(L),[round(float(l[2]),4) for l in L[:6]])
            for b in L[:1]: print('   ',np.round(b[4],3),np.round(b[5],3),b[6][5])
E
sed -i "s/^import sys; sys.path.insert(0,sys.argv\[1\]+'\/wk')/import sys; sys.path.insert(0,sys.argv[1]+'\/wk')/" wk/crit5.py
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/crit5.py $PWD; date -u

description:
Maximize J with second-atom stationarity added

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:35:42

````
4 3 feasible 0 []
4 4 feasible 0 []
4 5 feasible 0 []
20 3 feasible 0 []
20 4 feasible 1 [0.0]
    [0.011 6.499 2.013 0.007] [ 0.    12.39  12.56  22.751] [(3.615, 0.0)]
20 5 feasible 1 [0.0]
    [0.    4.587 5.558 0.072 0.01 ] [ 0.     6.706  6.764  7.498 27.584] [(4.49, 0.0)]

real	0m20.264s
user	2m42.014s
sys	0m0.483s
Thu Dec 31 09:35:42 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:36:04

````
command:
cd /WORK; cat > wk/feas.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from crit3 import data
from crit4 import grad
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
subs={'noS':[1,2,3,4],'noI1':[0,1,3,4],'noP0':[0,2,3,4],'noPt':[0,1,2,4],'nodPt':[0,1,2,3],'all':[0,1,2,3,4]}
def run(x):
    K,seed,sub=x;rng=np.random.default_rng(seed)
    un=lambda p:(np.exp(-6+8.5/(1+np.exp(-p[:K]))),np.concatenate([[0],np.cumsum(np.exp(-2+4/(1+np.exp(-p[K:]))))]))
    def f(p):
        a,t=un(p); d=data(a,t); g=grad(a,t)
        return np.array([d[1],d[2],a[0]*d[3]+d[0],g[1][1],g[2][1]])[subs[sub]]/max(d[0],1e-9)
    p=np.concatenate([rng.normal(0.8,.8,K),rng.normal(0.2,.8,K-1)])
    try: r=least_squares(f,p,max_nfev=60)
    except Exception: return None
    a,t=un(r.x);return sub,K,float(abs(r.fun).max()),float(data(a,t)[0]),a,t,data(a,t)[5]
if __name__=='__main__':
    with Pool(12) as Po:R=[r for r in Po.map(run,[(K,s,sub) for sub in subs for K in(3,4) for s in range(40)],chunksize=2) if r]
    for sub in subs:
        for K in(3,4):
            L=sorted([r for r in R if r[0]==sub and r[1]==K and r[4][1]>.02 and r[4][0]>.02],key=lambda r:r[2])
            ok=[r for r in L if r[2]<1e-7]
            print(sub,K,'n',len(L),'solved',len(ok),'best res',[float('%.2g'%l[2]) for l in L[:4]],'J of solved',[round(l[3],3) for l in ok[:6]])
            b=max(ok,key=lambda r:r[3]) if ok else L[0]
            print('     ',np.round(b[4],3),np.round(b[5],3),b[6])
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/feas.py $PWD

description:
Test which subset of local equations is infeasible

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:36:20

````
noS 3 n 18 solved 0 best res [0.0041, 0.0041, 0.01, 0.01] J of solved []
      [0.999 0.069 0.399] [ 0.     7.389 14.778] [(0.5, 0.1839), (0.2, 0.0002)]
noS 4 n 16 solved 1 best res [9.7e-09, 0.0041, 0.0041, 0.0043] J of solved [0.0]
      [0.051 0.045 7.898 8.363] [0.    4.612 5.115 5.856] [(4.273, 0.0), (3.795, 0.0)]
noI1 3 n 13 solved 0 best res [0.0003, 0.0003, 0.0042, 0.0042] J of solved []
      [ 1.001 12.182  1.008] [ 0.     7.389 14.776] [(6.091, 0.0), (0.504, 0.0), (0.5, 0.1847)]
noI1 4 n 16 solved 0 best res [0.0003, 0.0042, 0.0042, 0.0084] J of solved []
      [ 1.001 12.182 12.173  1.035] [ 0.     7.389 14.777 18.467] [(6.091, 0.0), (6.086, 0.0), (0.504, 0.0), (0.5, 0.1847)]
noP0 3 n 10 solved 0 best res [0.0032, 0.0039, 0.026, 0.028] J of solved []
      [0.999 0.098 1.006] [0.    7.354 9.747] [(0.509, 0.0252), (0.498, 0.1592)]
noP0 4 n 22 solved 0 best res [0.0003, 0.00061, 0.00082, 0.0039] J of solved []
      [1.0010e+00 1.2182e+01 1.0100e+00 3.0000e-03] [ 0.     7.389 13.524 14.458] [(6.091, 0.0), (0.504, 0.0), (0.5, 0.1847)]
noPt 3 n 16 solved 5 best res [7.3e-09, 1.9e-08, 2.1e-08, 2.3e-08] J of solved [0.162, 0.129, 0.152, 0.164, 0.172]
      [0.94  0.424 0.678] [0.    0.819 3.515] [(0.593, 0.1313), (0.201, 0.0409)]
noPt 4 n 17 solved 7 best res [7.3e-09, 2.1e-08, 2.7e-08, 3.9e-08] J of solved [0.193, 0.164, 0.168, 0.165, 0.171, 0.207]
      [1.143 3.169 7.655 1.06 ] [0.    0.222 0.604 1.274] [(3.969, 0.0), (0.499, 0.207)]
nodPt 3 n 15 solved 0 best res [1.1e-07, 2e-06, 0.00028, 0.0039] J of solved []
      [1.282 6.544 2.176] [0.    1.513 2.129] [(3.3, 0.0), (0.5, 0.2244)]
nodPt 4 n 18 solved 3 best res [2.6e-09, 1.9e-08, 3.6e-08, 0.001] J of solved [0.184, 0.184, 0.185]
      [1.004 0.498 0.775 0.019] [0.    5.579 8.69  9.634] [(0.505, 0.1734), (0.423, 0.0113)]
all 3 n 11 solved 0 best res [0.0042, 0.0042, 0.0042, 0.013] J of solved []
      [1.    0.101 0.417] [ 0.     7.389 14.778] [(0.5, 0.1838), (0.21, 0.0002)]
all 4 n 24 solved 0 best res [0.0012, 0.0042, 0.01, 0.011] J of solved []
      [ 1.002 11.745  0.72   0.526] [ 0.     7.385 10.405 11.143] [(5.873, 0.0), (0.504, 0.0008), (0.501, 0.184)]

real	0m15.914s
user	2m56.059s
sys	0m0.414s
````

### TOOL CALL Bash  2026-12-31T09:37:45

````
command:
cd /WORK; cat > notes.md <<'E'
# notes PC-91550 (working)
- [09:11-09:45] Reduction known. J(a)=sum_n Res e^{-2k} r(k). lambda=S/4 at a maximizer, S=sum(1-2k_n)c_n^2.
- Finite N + lambda>0 => finite support (second variation, N = primitive). lambda=0 case: unconstrained critical point.
- Numerics (wk/crit4.py): with lambda=0 the ONLY critical point found is one atom a=1 at 0 (J=1/(2e)). Conjecture: classification theorem => lambda>0 without numerics.
- Closed identities at lambda=0 (verified): S=0, Phi(0)=0, a0*Phi'(0)=-J (energy e=0), int_0^inf Phi<=0 closed form.
- wk/feas.py: {e=0, Phi(t)=Phi'(t)=0} at second atom t plus S=0 (or Phi(0)=0) infeasible numerically (K=3,4).
- sup J on S<=0: 0.24369 (3 percent margin). On S=0,Phi(0)=0: about 0.226 at mass 4.
- Infinite N: need eta(R) I(R) <= C/lambda for all R at a maximizer; growth case I(R)/R -> inf contradicts infinite lobes. Flat zigzag case open.
E
cat > wk/feas2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from crit3 import data
from crit4 import grad
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
subs={'e,Pt,dPt':[2,3,4],'S,Pt,dPt':[0,3,4],'P0,Pt,dPt':[1,3,4],'Pt,dPt':[3,4]}
un=lambda p,K:(np.exp(-6+8.5/(1+np.exp(-p[:K]))),np.concatenate([[0],np.cumsum(np.exp(-2+4/(1+np.exp(-p[K:]))))]))
def vec(a,t):
    d=data(a,t); g=grad(a,t); return np.array([d[1],d[2],a[0]*d[3]+d[0],g[1][1],g[2][1]])/max(d[0],1e-9)
def run(x):
    K,seed,sub=x;rng=np.random.default_rng(seed)
    p=np.concatenate([rng.normal(0.6,.8,K),rng.normal(0.2,.8,K-1)])
    try: r=least_squares(lambda p:vec(*un(p,K))[subs[sub]],p,max_nfev=50)
    except Exception: return None
    a,t=un(r.x,K);return sub,K,float(abs(r.fun).max()),vec(a,t),a,t,data(a,t)
if __name__=='__main__':
    with Pool(12) as Po:R=[r for r in Po.map(run,[(K,s,sub) for sub in subs for K in(2,3,4) for s in range(60)],chunksize=2) if r]
    for sub in subs:
        for K in(2,3,4):
            ok=[r for r in R if r[0]==sub and r[1]==K and r[4][1]>.02 and r[4][0]>.02 and r[2]<1e-7 and r[6][0]>1e-3]
            print(sub,K,'solved',len(ok))
            if ok:
                V=np.array([r[3] for r in ok]); print('   S/J range',V[:,0].min().round(4),V[:,0].max().round(4),' P0/J',V[:,1].min().round(4),V[:,1].max().round(4),' e/J',V[:,2].min().round(4),V[:,2].max().round(4),'J',min(r[6][0] for r in ok).round(4),max(r[6][0] for r in ok).round(4))
                for b in (max(ok,key=lambda r:r[3][0]),max(ok,key=lambda r:r[3][1])): print('     ',np.round(b[4],3),np.round(b[5],3),b[6][5],np.round(b[3],4))
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/feas2.py $PWD

description:
Save notes and explore signs under partial stationarity

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:38:01

````
e,Pt,dPt 2 solved 0
e,Pt,dPt 3 solved 3
   S/J range 0.0113 0.0113  P0/J -0.0152 -0.0152  e/J -0.0 0.0 J 0.1847 0.1847
      [0.989 0.08  7.796] [0.    7.389 7.524] [(3.912, 0.0), (0.494, 0.1847)] [ 0.0113 -0.0152 -0.      0.     -0.    ]
      [0.989 0.062 7.796] [0.    7.389 7.524] [(3.909, 0.0), (0.494, 0.1847)] [ 0.0113 -0.0152 -0.      0.     -0.    ]
e,Pt,dPt 4 solved 3
   S/J range 0.0113 0.0186  P0/J -0.0263 -0.0152  e/J -0.0 -0.0 J 0.1847 0.1854
      [0.983 0.719 5.023 4.076] [0.    6.639 6.869 8.875] [(2.63, 0.0), (2.036, 0.0), (0.491, 0.1854)] [ 0.0186 -0.0263 -0.      0.      0.    ]
      [9.89e-01 1.22e-01 7.79e+00 4.00e-03] [0.    7.388 7.523 7.859] [(3.916, 0.0), (0.494, 0.1847)] [ 0.0113 -0.0152 -0.      0.      0.    ]
S,Pt,dPt 2 solved 0
S,Pt,dPt 3 solved 3
   S/J range -0.0 0.0  P0/J -0.0251 -0.0249  e/J -0.0217 -0.0215 J 0.1847 0.1847
      [ 1.001 10.055  7.773] [0.    7.375 7.51 ] [(6.396, 0.0), (0.5, 0.1847)] [ 0.     -0.0251 -0.0217  0.      0.    ]
      [ 1.001 12.182  7.806] [0.    7.389 7.524] [(7.149, 0.0), (0.5, 0.1847)] [ 0.     -0.0249 -0.0215  0.     -0.    ]
S,Pt,dPt 4 solved 6
   S/J range -0.0 0.0  P0/J -0.0266 -0.0249  e/J -0.0229 -0.0215 J 0.1847 0.1847
      [1.001e+00 3.664e+00 7.795e+00 7.000e-03] [ 0.     7.385  7.521 11.978] [(4.627, 0.0), (0.5, 0.1847)] [ 0.     -0.0249 -0.0216  0.     -0.    ]
      [1.001e+00 9.500e-02 7.800e+00 2.000e-03] [0.    7.389 7.524 7.66 ] [(3.917, 0.0), (0.5, 0.1847)] [ 0.     -0.0249 -0.0215  0.      0.    ]
P0,Pt,dPt 2 solved 0
P0,Pt,dPt 3 solved 0
P0,Pt,dPt 4 solved 5
   S/J range 0.0286 0.0343  P0/J -0.0 0.0  e/J 0.0325 0.0391 J 0.1847 0.1849
      [0.967 6.963 4.275 4.605] [0.    7.149 7.454 8.76 ] [(3.881, 0.0), (2.299, 0.0), (0.483, 0.1849)] [ 0.0343  0.      0.0391  0.     -0.    ]
      [9.7200e-01 1.2182e+01 7.7360e+00 9.0000e-03] [ 0.     7.389  7.525 10.167] [(7.127, 0.0), (0.486, 0.1847)] [0.0286 0.     0.0325 0.     0.    ]
Pt,dPt 2 solved 2
   S/J range -6.0098 -5.6839  P0/J -0.8599 -0.8505  e/J -48.1352 -43.68 J 0.0032 0.0042
      [6.684 4.656] [0.    7.353] [(3.342, 0.0042), (2.328, 0.0)] [ -5.6839  -0.8505 -43.68    -0.       0.    ]
      [6.684 4.656] [0.    7.353] [(3.342, 0.0042), (2.328, 0.0)] [ -5.6839  -0.8505 -43.68    -0.       0.    ]
Pt,dPt 3 solved 5
   S/J range -5.9539 -2.9158  P0/J -0.8569 -0.7445  e/J -47.3927 -14.3322 J 0.0033 0.039
      [3.916 0.048 5.674] [0.    4.365 4.649] [(2.842, 0.0), (1.958, 0.039)] [ -2.9158  -0.7445 -14.3322   0.       0.    ]
      [3.916 0.048 5.674] [0.    4.365 4.649] [(2.842, 0.0), (1.958, 0.039)] [ -2.9158  -0.7445 -14.3322   0.       0.    ]
Pt,dPt 4 solved 2
   S/J range -6.0183 -3.9421  P0/J -0.8577 -0.7976  e/J -48.2682 -23.423 J 0.0031 0.0176
      [4.942 0.028 7.618 0.11 ] [0.    4.172 4.367 5.351] [(3.812, 0.0), (2.471, 0.0176)] [ -3.9421  -0.7976 -23.423    0.      -0.    ]
      [4.942 0.028 7.618 0.11 ] [0.    4.172 4.367 5.351] [(3.812, 0.0), (2.471, 0.0176)] [ -3.9421  -0.7976 -23.423    0.      -0.    ]

real	0m15.708s
user	2m58.890s
sys	0m0.488s
````

### TOOL CALL Bash  2026-12-31T09:39:00

````
command:
cd /WORK; cat > wk/feas3.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from crit3 import data
from crit4 import grad
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
un=lambda p,K:(np.exp(-6+8.0/(1+np.exp(-p[:K]))),np.concatenate([[0],np.cumsum(np.exp(-2+4/(1+np.exp(-p[K:]))))]))
def vec(a,t,mode):
    J,P,Q=grad(a,t); s=max(J,1e-9)
    if mode=='full': r=np.concatenate([P[1:]-P[0],Q[1:]])
    elif mode=='gap': r=np.array([P[2]-P[1],Q[1],Q[2],a[1:]@Q[1:]])      # two interior atoms + energy
    elif mode=='gapnoE': r=np.array([P[2]-P[1],Q[1],Q[2]])
    elif mode=='gap0': r=np.array([P[2]-P[1],Q[1],Q[2],a[1:]@Q[1:],P[0]-P[1]])
    return r/s
def run(x):
    K,seed,mode=x;rng=np.random.default_rng(seed)
    p=np.concatenate([rng.normal(0.6,.8,K),rng.normal(0.2,.8,K-1)])
    try: r=least_squares(lambda p:vec(*un(p,K),mode),p,max_nfev=60)
    except Exception: return None
    a,t=un(r.x,K);J,P,Q=grad(a,t);return mode,K,float(abs(r.fun).max()),a,t,J,P,data(a,t)[5]
if __name__=='__main__':
    jobs=[(K,s,m) for m,Ks in(('full',(2,3,4)),('gap',(3,4)),('gapnoE',(3,)),('gap0',(4,))) for K in Ks for s in range(60)]
    with Pool(12) as Po:R=[r for r in Po.map(run,jobs,chunksize=2) if r]
    for m,K in sorted({(r[0],r[1]) for r in R}):
        ok=sorted([r for r in R if r[0]==m and r[1]==K and r[2]<1e-7 and r[5]>1e-3],key=lambda r:-r[5])
        print(m,K,'solved',len(ok))
        for b in ok[:4]: print('     ',np.round(b[3],3),np.round(b[4],3),'J',round(b[5],4),'Phi',np.round(b[6],5),b[7])
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/feas3.py $PWD

description:
Look for critical points with three or more atoms

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:39:06

````
full 2 solved 1
      [0.836 0.587] [0.    4.563] J 0.1952 Phi [0.03277 0.03277] [(0.434, 0.1494), (0.204, 0.0457)]
full 3 solved 0
full 4 solved 0
gap 3 solved 3
      [3.743 2.712 5.662] [0.    7.233 7.43 ] J 0.0443 Phi [-0.03249 -0.       0.     ] [(3.347, 0.0), (1.871, 0.0443)]
      [7.208e+00 8.600e-02 3.000e-03] [ 0.     6.387 10.254] J 0.0027 Phi [-0.0023 -0.      0.    ] [(3.604, 0.0027)]
      [7.389 7.389 7.388] [0.    7.389 7.524] J 0.0023 Phi [-0.00197  0.       0.     ] [(5.459, 0.0), (3.695, 0.0023)]
gap 4 solved 4
      [3.48  3.095 2.48  0.006] [ 0.     7.311  9.979 10.24 ] J 0.0536 Phi [-0.03823 -0.      -0.      -0.     ] [(1.74, 0.0536), (1.549, 0.0), (1.233, 0.0)]
      [3.734 4.087 7.383 4.088] [ 0.     7.377  8.077 14.723] J 0.0446 Phi [-0.03268 -0.      -0.      -0.     ] [(3.716, 0.0), (2.044, 0.0), (1.867, 0.0446), (1.689, 0.0)]
      [5.127 0.038 0.586 5.72 ] [0.    3.902 6.295 7.997] J 0.0152 Phi [-0.01224 -0.      -0.      -0.     ] [(2.86, 0.0), (2.563, 0.0152)]
      [7.381 7.017 1.374 7.344] [ 0.     7.386  7.53  10.73 ] J 0.0023 Phi [-0.002 -0.    -0.    -0.   ] [(3.771, 0.0), (3.69, 0.0023), (3.672, 0.0)]
gap0 4 solved 0
gapnoE 3 solved 6
      [3.991 0.028 3.57 ] [0.    5.072 7.283] J 0.0369 Phi [-0.02765 -0.      -0.     ] [(1.996, 0.0369), (1.785, 0.0)]
      [4.616 7.185 0.106] [ 0.     6.383 10.677] J 0.0228 Phi [-0.01788 -0.       0.     ] [(3.592, 0.0), (2.308, 0.0228)]
      [4.819 0.053 0.012] [0.    5.721 5.986] J 0.0195 Phi [-0.01542  0.       0.     ] [(2.409, 0.0195)]
      [6.034 0.007 5.359] [ 0.     4.786 10.493] J 0.0072 Phi [-0.00603 -0.      -0.     ] [(3.017, 0.0072), (2.679, 0.0)]

real	0m5.899s
user	1m2.613s
sys	0m0.414s
````

### TOOL CALL Bash  2026-12-31T09:40:18

````
command:
cd /WORK; cat > wk/iso.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from critlib import states
import numpy as np
from scipy.optimize import linprog
from multiprocessing import Pool
def spec(a,t):
    # returns k_n, logA_n and gradients wrt (a_i, t_i) by contour formulas for dual numbers
    st,D=states(a,t);a=np.asarray(a,float);t=np.asarray(t,float);n=len(a);sg=np.sign(t[:,None]-t[None]);ks=[k for k,_ in st]
    K=[];A=[];dk=[];dA=[]
    for k0,w in st:
        gap=min([k0]+[abs(k0-k) for k in ks if k!=k0]);R=.4*gap;M=24;th=2*np.pi*(np.arange(M)+.5)/M
        q1=0;P=np.zeros(n);Q=np.zeros(n);p2=np.zeros(n);q2=np.zeros(n)
        for zz in k0+R*np.exp(1j*th):   # source at 0-: residues of 2k g^2 (dA) and of (k^2-k0^2)2k g^2 (A psi^2)
            E=np.exp(-zz*D)/(2*zz);gs=np.exp(-zz*t)/(2*zz);X=np.linalg.solve(np.eye(n)-E*a[None],gs)
            dX=-zz*gs+(-zz*sg*E)@(a*X);W=2*zz*(zz-k0)/M;V=W*(zz**2-k0**2)
            P+=(W*X*X).real;Q+=(2*W*X*dX).real;p2+=(V*X*X).real;q2+=(2*V*X*dX).real;q1+=(W*(gs*a)@X).real
        K.append(k0);A.append(q1);dA.append(np.concatenate([P,a*Q]));dk.append(np.concatenate([p2,a*q2])/(q1*2*k0))
    return np.array(K),np.array(A),np.array(dk),np.array(dA)
def test(x):
    K,seed=x;rng=np.random.default_rng(seed)
    a=np.exp(rng.normal(0,1,K));t=np.concatenate([[0],np.cumsum(np.exp(rng.normal(0.1,.8,K-1)))])
    k,A,dk,dA=spec(a,t);N=len(k)
    if N>1 and min(-np.diff(k))<1e-4 or N==0 or k.min()<1e-3: return None
    # LP: exists variation v (all a_i, t_i with i>=1) with dk=0, sum da=0, dA_n/A_n>=1 all n ?
    act=[i for i in range(2*K) if i!=K]
    Aeq=np.vstack([dk[:,act],np.concatenate([np.ones(K),np.zeros(K)])[act][None]]);sc=abs(Aeq).max(1,keepdims=True)
    r=linprog(np.zeros(len(act)),A_ub=-(dA/A[:,None])[:,act],b_ub=-np.ones(N),A_eq=Aeq/sc,b_eq=np.zeros(N+1),bounds=[(None,None)]*len(act),method='highs')
    return K,N,r.status==0,a,t,k
if __name__=='__main__':
    # derivative check
    a=np.array([1.2,.9,.7]);t=np.array([0,1.4,3.]);k,A,dk,dA=spec(a,t);h=1e-6
    for i in range(6):
        aa=a.copy();tt=t.copy()
        if i<3: aa[i]+=h
        else: tt[i-3]+=h
        k2,A2,_,_=spec(aa,tt)
        if i in(1,5): print('fd',(k2-k)/h,dk[:,i],(A2-A)/h,dA[:,i])
    with Pool(12) as P:R=[r for r in P.map(test,[(K,s) for K in(2,3,4,5) for s in range(500)],chunksize=20) if r]
    from collections import Counter
    c=Counter((r[0],r[1],r[2]) for r in R)
    for key in sorted(c): print('K,N,exists raising deformation:',key,c[key])
    for r in [r for r in R if r[0]>=3 and not r[2]][:8]: print(np.round(r[3],3),np.round(r[4],3),np.round(r[5],4))
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/iso.py $PWD

description:
Test for isospectral deformations raising all weights

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:40:19

````
fd [0.20414181 0.0351219 ] [0.20414173 0.0351219 ] [-0.18529574  0.08053237] [-0.18529568  0.08053235]
fd [-0.03124576  0.10750499] [-0.03124578  0.10750502] [ 0.05723109 -0.02459444] [ 0.05723111 -0.0245944 ]
K,N,exists raising deformation: (2, 1, True) 364
K,N,exists raising deformation: (2, 2, False) 135
K,N,exists raising deformation: (3, 1, True) 158
K,N,exists raising deformation: (3, 2, False) 3
K,N,exists raising deformation: (3, 2, True) 316
K,N,exists raising deformation: (3, 3, False) 21
K,N,exists raising deformation: (3, 3, True) 2
K,N,exists raising deformation: (4, 1, True) 39
K,N,exists raising deformation: (4, 2, False) 2
K,N,exists raising deformation: (4, 2, True) 340
K,N,exists raising deformation: (4, 3, False) 3
K,N,exists raising deformation: (4, 3, True) 113
K,N,exists raising deformation: (4, 4, False) 2
K,N,exists raising deformation: (4, 4, True) 1
K,N,exists raising deformation: (5, 1, True) 9
K,N,exists raising deformation: (5, 2, True) 235
K,N,exists raising deformation: (5, 3, False) 4
K,N,exists raising deformation: (5, 3, True) 220
K,N,exists raising deformation: (5, 4, False) 2
K,N,exists raising deformation: (5, 4, True) 29
K,N,exists raising deformation: (5, 5, False) 1
[0.993 2.847 2.099] [0.    1.972 6.007] [1.4261 1.0488 0.3056]
[0.552 1.879 2.827] [0.    2.521 7.253] [1.4137 0.9425 0.0289]
[4.246 1.108 1.386] [0.    2.743 4.88 ] [2.123  0.7582 0.0092]
[0.735 3.856 1.213] [0.    3.405 4.663] [1.9347 0.3312 0.1518]
[1.393 1.585 4.749] [0.    3.213 4.467] [2.3775 0.722  0.3803]
[6.472 2.368 2.035] [0.    1.118 4.299] [3.2375 1.0504 0.9547]
[1.761 2.171 0.487] [0.    1.651 4.608] [1.16   0.618  0.0221]
[0.696 6.2   0.466] [ 0.    10.397 14.094] [3.0998 0.3477 0.1554]

real	0m0.830s
user	0m11.551s
sys	0m2.012s
````

### TOOL CALL Bash  2026-12-31T09:40:35

````
command:
cd /WORK; cat > wk/iso2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from iso import spec
import numpy as np
from scipy.optimize import linprog
from multiprocessing import Pool
def test(x):
    K,seed=x;rng=np.random.default_rng(seed+7000)
    a=np.exp(rng.normal(.3,.8,K));t=np.concatenate([[0],np.cumsum(np.exp(rng.normal(0.5,.6,K-1)))])
    k,A,dk,dA=spec(a,t);N=len(k)
    if N<K or min(-np.diff(k))<1e-3 or k.min()<1e-2: return None
    # full Jacobian (a_i,t_i)->(k,A); data gradients of x0 and mass
    Jm=np.vstack([dk,dA/A[:,None]])            # rows data (k, log A), cols params
    Ji=np.linalg.inv(Jm); gx=Ji[K,N:]; gm=Ji[:K,N:].sum(0)   # d x0/dlogA_n, d mass/dlogA_n
    # criticality: w_n A_n = alpha gx_n + beta gm_n, w>0
    c=[]
    for th in np.linspace(0,2*np.pi,20001):
        v=(np.cos(th)*gx/abs(gx).max()+np.sin(th)*gm/abs(gm).max())/A
        if v.min()>0:
            lw=np.log(v)
            c.append([lw[i]-(lw[i-1]*(k[i]-k[i+1])+lw[i+1]*(k[i-1]-k[i]))/(k[i-1]-k[i+1]) for i in range(1,N-1)]+[th])
    if not c: return K,'none',a,t,k,gx,gm,None,None
    c=np.array(c); return K,'cone',a,t,k,gx,gm,c[:,:-1].min(0),c[:,:-1].max(0)
if __name__=='__main__':
    with Pool(12) as P:R=[r for r in P.map(test,[(K,s) for K in(3,4) for s in range(1500)],chunksize=20) if r]
    for K in(3,4):
        L=[r for r in R if r[0]==K];C=[r for r in L if r[1]=='cone'];print(K,'n',len(L),'cone nonempty',len(C))
        if C: print('  min over cone of log-concavity defect: range',np.min([r[7] for r in C],axis=0),np.max([r[7] for r in C],axis=0),' max defect: range',np.min([r[8] for r in C],axis=0),np.max([r[8] for r in C],axis=0))
        for r in C[:6]: print('  ',np.round(r[2],3),np.round(r[3],3),'k',np.round(r[4],3),'gx',np.round(r[5],3),'gm',np.round(r[6],3),'defect',np.round(r[7],3),np.round(r[8],3))
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/iso2.py $PWD

description:
Examine which weights could be critical for three atoms

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:40:41

````
3 n 285 cone nonempty 228
  min over cone of log-concavity defect: range [-29.43499308] [9.21491777]  max defect: range [-7.91377139] [20.04470024]
   [1.76  2.62  6.577] [0.    3.408 5.457] k [3.289 1.3   0.873] gx [ 0.041  0.109 -0.055] gm [   3.661  334.563 1704.163] defect [0.812] [8.566]
   [1.692 1.862 1.405] [0.    1.522 7.143] k [1.068 0.702 0.407] gx [-0.262  0.003 -0.547] gm [ 0.033  0.004 -0.093] defect [-7.123] [6.042]
   [1.382 4.509 2.737] [0.    3.454 8.403] k [2.254 1.368 0.682] gx [ 0.008  0.    -0.758] gm [0.006 0.    0.132] defect [5.417] [10.366]
   [2.26  5.26  1.461] [0.    2.398 6.025] k [2.63  1.121 0.725] gx [ 0.004 -0.457 -0.   ] gm [ 0.005 -0.017  0.01 ] defect [-16.549] [-4.456]
   [2.675 7.127 0.834] [0.    5.182 7.723] k [3.564 1.338 0.332] gx [ 1.368 19.188  0.   ] gm [1.79406580e+04 1.68758802e+06 1.29000000e-01] defect [-2.796] [2.243]
   [1.23  1.953 3.285] [0.    2.736 4.732] k [1.646 0.932 0.526] gx [ 0.001 -0.004 -0.947] gm [ 0.059 -0.012 -0.165] defect [-14.801] [-4.078]
4 n 128 cone nonempty 76
  min over cone of log-concavity defect: range [-17.05534094 -12.2701261 ] [7.23689764 4.91205934]  max defect: range [-9.10604951 -5.11465408] [12.57608033 11.46816187]
   [1.497 2.913 3.32  2.353] [0.    1.101 3.524 5.966] k [1.666 1.499 1.163 0.044] gx [ 8.000e-03 -1.110e-01 -1.000e-03 -7.776e+00] gm [ 0.018  0.201  0.023 -8.083] defect [-1.566  2.557] [3.411 4.577]
   [3.423 1.374 7.701 4.536] [0.    2.966 4.825 6.852] k [3.85  2.267 1.712 0.559] gx [ 0.001  0.    -0.284 -0.   ] gm [ 9.219000e+00  1.370000e-01  1.024022e+03 -1.500000e-01] defect [ 5.434 -7.388] [ 6.544 -5.115]
   [0.954 2.056 6.038 5.272] [0.    2.395 4.975 6.537] k [3.021 2.63  1.026 0.322] gx [ 0.002  0.     0.036 -1.689] gm [ 0.001  0.007  0.099 -0.383] defect [ 7.222 -5.51 ] [12.576 -0.615]
   [2.285 2.284 2.015 3.567] [0.    3.193 4.61  6.328] k [1.789 1.25  1.137 0.398] gx [-0.    -0.011 -0.427 -0.002] gm [ 0.09  -0.107 -0.02  -0.01 ] defect [-7.27   0.326] [-1.04   4.573]
   [ 2.849  3.107 13.026  0.408] [0.    0.89  4.374 9.508] k [6.513 1.796 0.654 0.166] gx [ 949.865 -247.858   -1.284   -0.   ] gm [ 7.71711078e+08 -6.49909584e+07 -7.17496800e+04  2.00000000e-02] defect [-8.514 -0.454] [6.219 1.668]
   [3.451 1.879 9.795 2.21 ] [0.    3.605 5.398 8.348] k [4.898 1.726 1.103 0.889] gx [184.361 -33.75   -0.     -0.   ] gm [ 2.74932212e+10 -6.20135961e+08  1.14900000e+00  1.22536110e+04] defect [-7.746 -0.342] [5.569 1.265]

real	0m6.397s
user	1m10.465s
sys	0m0.357s
````

### TOOL CALL Bash  2026-12-31T09:41:01

````
command:
cd /WORK; cat > wk/iso3.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from iso import spec
import numpy as np
from scipy.optimize import linprog
from multiprocessing import Pool
from collections import Counter
def test(x):
    K,seed=x;rng=np.random.default_rng(seed+9000)
    a=np.exp(rng.normal(.2,.9,K));t=np.concatenate([[0],np.cumsum(np.exp(rng.normal(0.2,.7,K-1)))]);D=np.exp(rng.normal(0,.7))
    k,A,dk,dA=spec(a,t);N=len(k)
    if N==0 or (N>1 and min(-np.diff(k))<1e-3) or k.min()<1e-2: return None
    act=[i for i in range(2*K) if i!=K]
    lc=(dA/A[:,None]-2*D*dk)[:,act]; ma=np.concatenate([np.ones(K),np.zeros(K)])[act]
    out=[]
    # (1) all log c_n^2 raised at fixed mass ; (2) also all k_n nonincreasing ; (3) all k_n nonincreasing, all A_n raised
    for kind in(1,2,3):
        if kind==1: Au=-lc;bu=-np.ones(N)
        elif kind==2: Au=np.vstack([-lc,dk[:,act]]);bu=np.concatenate([-np.ones(N),np.zeros(N)])
        else: Au=np.vstack([-(dA/A[:,None])[:,act],dk[:,act]]);bu=np.concatenate([-np.ones(N),np.zeros(N)])
        s=abs(Au).max(1); r=linprog(np.zeros(len(act)),A_ub=Au/s[:,None],b_ub=bu/s,A_eq=ma[None],b_eq=[0],bounds=[(None,None)]*len(act),method='highs')
        out.append(r.status==0)
    return K,N,tuple(out),a,t,k,D
if __name__=='__main__':
    with Pool(12) as P:R=[r for r in P.map(test,[(K,s) for K in(2,3,4,5) for s in range(1500)],chunksize=20) if r]
    c=Counter((r[0],r[1],r[2]) for r in R)
    for key in sorted(c): print('K,N,(raise c; +k down; A up k down):',key,c[key])
    for r in [r for r in R if r[0]==3 and not r[2][0]][:8]: print(np.round(r[3],3),np.round(r[4],3),np.round(r[5],4),'D',round(r[6],3))
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/iso3.py $PWD; date -u

description:
Test deformations that raise every state weight at fixed mass

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:41:04

````
K,N,(raise c; +k down; A up k down): (2, 1, (True, True, True)) 1021
K,N,(raise c; +k down; A up k down): (2, 2, (True, False, False)) 213
K,N,(raise c; +k down; A up k down): (2, 2, (True, True, False)) 142
K,N,(raise c; +k down; A up k down): (2, 2, (True, True, True)) 119
K,N,(raise c; +k down; A up k down): (3, 1, (True, True, True)) 351
K,N,(raise c; +k down; A up k down): (3, 2, (False, False, False)) 1
K,N,(raise c; +k down; A up k down): (3, 2, (True, True, False)) 3
K,N,(raise c; +k down; A up k down): (3, 2, (True, True, True)) 1003
K,N,(raise c; +k down; A up k down): (3, 3, (True, False, False)) 12
K,N,(raise c; +k down; A up k down): (3, 3, (True, True, False)) 27
K,N,(raise c; +k down; A up k down): (3, 3, (True, True, True)) 98
K,N,(raise c; +k down; A up k down): (4, 1, (True, True, True)) 55
K,N,(raise c; +k down; A up k down): (4, 2, (True, True, False)) 2
K,N,(raise c; +k down; A up k down): (4, 2, (True, True, True)) 921
K,N,(raise c; +k down; A up k down): (4, 3, (False, False, False)) 1
K,N,(raise c; +k down; A up k down): (4, 3, (True, True, False)) 7
K,N,(raise c; +k down; A up k down): (4, 3, (True, True, True)) 464
K,N,(raise c; +k down; A up k down): (4, 4, (True, False, False)) 1
K,N,(raise c; +k down; A up k down): (4, 4, (True, True, False)) 5
K,N,(raise c; +k down; A up k down): (4, 4, (True, True, True)) 34
K,N,(raise c; +k down; A up k down): (5, 1, (True, True, True)) 13
K,N,(raise c; +k down; A up k down): (5, 2, (True, True, False)) 1
K,N,(raise c; +k down; A up k down): (5, 2, (True, True, True)) 488
K,N,(raise c; +k down; A up k down): (5, 3, (False, False, False)) 1
K,N,(raise c; +k down; A up k down): (5, 3, (True, False, False)) 2
K,N,(raise c; +k down; A up k down): (5, 3, (True, True, False)) 9
K,N,(raise c; +k down; A up k down): (5, 3, (True, True, True)) 772
K,N,(raise c; +k down; A up k down): (5, 4, (True, True, False)) 1
K,N,(raise c; +k down; A up k down): (5, 4, (True, True, True)) 194
K,N,(raise c; +k down; A up k down): (5, 5, (True, True, False)) 1
K,N,(raise c; +k down; A up k down): (5, 5, (True, True, True)) 11
[4.376 0.341 8.431] [0.    6.84  7.461] [4.2165 2.1879] D 0.398

real	0m2.647s
user	0m33.189s
sys	0m2.001s
Thu Dec 31 09:41:04 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:41:21

````
command:
cd /WORK; cat > wk/theta.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from iso import spec
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
un=lambda p,K:(np.exp(-4+6.0/(1+np.exp(-p[:K]))),np.concatenate([[0],np.cumsum(np.exp(-1.5+3.2/(1+np.exp(-p[K:2*K-1]))))]))
def parts(p,K,mode):
    a,t=un(p,K);k,A,dk,dA=spec(a,t);N=len(k)
    th=np.exp(4*np.tanh(p[2*K-1:2*K-1+N]/4)) ; th=th/th.sum()
    lc=dA/A[:,None]-2*dk
    g=th@lc                       # (d/da_i , a_i d/dt_i)
    P=g[:K];Q=g[K:]
    if mode=='noP0': r=np.concatenate([P[2:]-P[1],Q[1:]])
    else: r=np.concatenate([P[1:]-P[0],Q[1:]])
    return r,a,t,k,th,P,Q
def run(x):
    K,seed,mode=x;rng=np.random.default_rng(seed)
    p=np.concatenate([rng.normal(0.4,.9,K),rng.normal(0.2,.9,K-1),rng.normal(0,1.5,K)])
    try:
        r=least_squares(lambda p:parts(p,K,mode)[0],p,max_nfev=80); res,a,t,k,th,P,Q=parts(r.x,K,mode)
    except Exception: return None
    return mode,K,float(abs(res).max()),a,t,k,th,P,Q
if __name__=='__main__':
    with Pool(12) as Po:R=[r for r in Po.map(run,[(K,s,m) for m in('full','noP0') for K in(2,3,4) for s in range(100)],chunksize=4) if r]
    for m in('full','noP0'):
        for K in(2,3,4):
            L=sorted([r for r in R if r[0]==m and r[1]==K],key=lambda r:r[2]);ok=[r for r in L if r[2]<1e-8 and abs(r[7]).max()>1e-4]
            print(m,K,'n',len(L),'solved',len(ok),'best res',['%.1e'%r[2] for r in L[:4]])
            for r in ok[:5]: print('    a',np.round(r[3],3),'t',np.round(r[4],3),'k',np.round(r[5],3),'th',np.round(r[6],3),'P',np.round(r[7],4))
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/theta.py $PWD

description:
Search critical points with arbitrary positive state weights

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:41:45

````
full 2 n 100 solved 0 best res ['2.3e-08', '3.2e-04', '3.2e-04', '3.2e-04']
full 3 n 100 solved 1 best res ['7.0e-09', '1.1e-07', '5.1e-05', '1.0e-04']
    a [1.316 1.011 0.025] t [0.    2.672 4.897] k [0.699 0.336] th [0.698 0.302] P [-0.0761 -0.0761 -0.0761]
full 4 n 100 solved 0 best res ['1.4e-07', '1.8e-07', '1.9e-05', '4.9e-05']
noP0 2 n 100 solved 21 best res ['4.1e-15', '9.6e-15', '2.3e-14', '2.5e-14']
    a [7.041 0.022] t [0.    4.462] k [3.521] th [1.] P [-0.858  0.   ]
    a [7.284 0.018] t [0.    5.459] k [3.642] th [1.] P [-0.8627  0.    ]
    a [6.619 0.032] t [0.    4.836] k [3.31] th [1.] P [-0.8489  0.    ]
    a [7.026 0.02 ] t [0.    4.997] k [3.513] th [1.] P [-0.8577  0.    ]
    a [7.19  0.021] t [0.    4.928] k [3.595] th [1.] P [-0.8609  0.    ]
noP0 3 n 100 solved 13 best res ['9.4e-14', '1.0e-13', '1.1e-13', '2.2e-13']
    a [7.38  0.08  0.041] t [0.    5.429 5.665] k [3.69] th [1.] P [-0.8645  0.      0.    ]
    a [7.335 0.019 0.151] t [0.    5.391 5.624] k [3.668] th [1.] P [-0.8637  0.      0.    ]
    a [7.389 0.018 0.033] t [0.    5.325 5.559] k [3.694] th [1.] P [-0.8647  0.      0.    ]
    a [6.14  0.021 0.076] t [0.    4.698 8.197] k [3.07] th [1.] P [-0.8371  0.      0.    ]
    a [7.189 0.067 0.049] t [0.    4.937 5.166] k [3.594] th [1.] P [-0.8609  0.      0.    ]
noP0 4 n 100 solved 5 best res ['1.5e-14', '1.0e-12', '1.2e-12', '1.3e-12']
    a [7.376 0.079 0.025 7.385] t [ 0.     5.174  6.309 11.783] k [3.692 3.688] th [0.184 0.816] P [541.4932   0.       0.      -0.    ]
    a [5.849 0.21  5.096 0.025] t [ 0.     5.061 10.223 14.953] k [2.924 2.548] th [0.998 0.002] P [-0.8422 -0.     -0.     -0.    ]
    a [7.387 0.018 0.035 0.037] t [0.    4.461 4.684 9.382] k [3.693] th [1.] P [-0.8646  0.      0.      0.    ]
    a [6.184 0.031 0.1   0.034] t [0.    5.42  5.654 7.32 ] k [3.092] th [1.] P [-0.8383  0.      0.      0.    ]
    a [5.788 0.021 0.032 0.022] t [0.    4.144 4.39  4.661] k [2.894] th [1.] P [-0.8272 -0.     -0.     -0.    ]

real	0m23.770s
user	4m23.866s
sys	0m0.394s
````

### TOOL CALL Bash  2026-12-31T09:41:59

````
command:
cd /WORK; cat > wk/full3.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from crit4 import grad
from critlib import states
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
def run(x):
    K,seed=x;rng=np.random.default_rng(seed)
    lo=np.r_[np.full(K,.02),np.full(K-1,.1)];hi=np.r_[np.full(K,12.),np.full(K-1,12.)]
    p=np.r_[np.exp(rng.normal(.3,.7,K)),np.exp(rng.normal(.3,.6,K-1))].clip(lo*1.1,hi*.9)
    def f(p):
        a=p[:K];t=np.r_[0,np.cumsum(p[K:])];J,P,Q=grad(a,t);return np.r_[P[1:]-P[0],Q[1:]]/max(J,1e-6)
    try: r=least_squares(f,p,bounds=(lo,hi),max_nfev=60,x_scale=np.r_[np.ones(K),np.ones(K-1)])
    except Exception: return None
    a=r.x[:K];t=np.r_[0,np.cumsum(r.x[K:])];J,P,Q=grad(a,t)
    return K,float(abs(r.fun).max()),a,t,J,P,[round(float(k),3) for k,_ in states(a,t)[0]]
if __name__=='__main__':
    n={2:150,3:900,4:500}
    with Pool(12) as Po:R=[r for r in Po.map(run,[(K,s) for K in n for s in range(n[K])],chunksize=8) if r]
    for K in n:
        L=[r for r in R if r[0]==K];ok=[r for r in L if r[1]<1e-9 and r[4]>1e-2]
        print(K,'n',len(L),'solved',len(ok),'res quantiles',np.quantile([r[1] for r in L],[.01,.05,.2,.5]))
        for r in sorted(ok,key=lambda r:-r[4])[:6]: print('   a',np.round(r[2],3),'t',np.round(r[3],3),'J',round(r[4],4),'Phi',np.round(r[5],5),r[6])
        if K>2:
            for r in sorted(L,key=lambda r:r[1])[:5]: print('   near: %.1e'%r[1],np.round(r[2],3),np.round(r[3],3),'J',round(r[4],4),np.round(r[5],5),r[6])
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/full3.py $PWD

description:
Stronger search for critical points with 2, 3, 4 atoms

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:42:33

````
2 n 150 solved 11 res quantiles [9.00441702e-12 2.24966177e-10 1.76220137e-05 9.34631837e-03]
   a [1.415 3.46 ] t [0.    1.352] J 0.2629 Phi [0.01132 0.01132] [1.741, 0.388]
   a [1.379 3.288] t [0.    1.409] J 0.2605 Phi [0.01193 0.01193] [1.655, 0.385]
   a [1.214 2.515] t [0.   1.74] J 0.2478 Phi [0.01537 0.01537] [1.271, 0.37]
   a [1.158 2.25 ] t [0.    1.895] J 0.2426 Phi [0.0169 0.0169] [1.14, 0.363]
   a [1.115 2.048] t [0.    2.032] J 0.2384 Phi [0.01821 0.01821] [1.041, 0.357]
   a [1.087 1.916] t [0.    2.135] J 0.2354 Phi [0.01916 0.01916] [0.977, 0.353]
3 n 900 solved 0 res quantiles [7.98853384e-06 1.75068877e-05 6.87753901e-05 3.92810290e-02]
   near: 1.4e-09 [2.271 7.257 0.776] [0.    0.7   4.325] J 0.2992 [0.00442 0.00442 0.00442] [3.639, 0.441, 0.336]
   near: 5.4e-06 [ 0.999  0.043 11.509] [ 0.    11.995 12.095] J 0.184 [-0. -0. -0.] [5.761, 0.5]
   near: 5.5e-06 [ 1.    11.998  1.209] [ 0.    12.    15.426] J 0.184 [-0. -0. -0.] [5.999, 0.593, 0.5]
   near: 5.8e-06 [ 0.999  0.27  10.719] [ 0.    12.    12.101] J 0.184 [-0. -0. -0.] [5.406, 0.5]
   near: 5.8e-06 [ 0.999  0.182 10.694] [ 0.  12.  12.1] J 0.184 [-0. -0. -0.] [5.378, 0.5]
4 n 500 solved 0 res quantiles [6.33454814e-06 1.60542570e-05 7.71537697e-05 3.57651305e-02]
   near: 2.0e-07 [0.102 6.028 4.925 7.281] [ 0.     7.777 12.246 20.133] J 0.0 [ 0.  0. -0.  0.] [3.64, 3.014, 2.462]
   near: 2.5e-06 [0.025 4.101 0.133 3.196] [ 0.     7.379 10.681 11.772] J 0.0 [ 0. -0.  0. -0.] [2.051, 1.6]
   near: 5.1e-06 [ 0.999  0.053 11.994  0.266] [ 0.    12.    12.1   18.415] J 0.184 [-0.  0. -0.  0.] [6.005, 0.5, 0.089]
   near: 5.2e-06 [ 0.999  0.201 11.801  0.243] [ 0.    12.    12.1   19.576] J 0.184 [-0.  0. -0. -0.] [5.931, 0.5, 0.089]
   near: 6.1e-06 [0.999 0.07  9.907 0.292] [ 0.    12.    12.126 17.625] J 0.184 [-0.  0. -0.  0.] [4.964, 0.5, 0.092]

real	0m34.161s
user	6m36.873s
sys	0m0.455s
````

### TOOL CALL Bash  2026-12-31T09:44:04

````
command:
cd /WORK; cat >> notes.md <<'E'
- [09:50] K=3 saddles exist (a=2.27,7.26,.776; J=.2992, mass 10.3), so "critical => K<=2" is false. Second order needed for K<=2.
- lambda=0 relaxation: unknowns k_n, pi_n=A_n/(2k_n), Y_n = 2c(k_n)+2 sum' A_m/(k_n^2-k_m^2)-2pi_n, c(k)=int dsigma(E)/(E+k^2).
  S: sum c^2(1-2k)=0. P0: sum c^2 Y=0. I1: sum c^2 k Y = J(1-1/(2a0)) - sum c^2 pi. I0: sum c^2{1/k - pi(1+2k)/(2k^2)+Y/(2k)}>=0. HLT sum k<=2. Gram on right >=0.
E
cat > wk/relax.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
qs=np.array([2.01,2.2,2.6,3.5,6,15.])
def parts(p,N):
    k=p[:N];pi=p[N:2*N];a0=p[2*N];E=p[2*N+1:2*N+1+M];w=p[2*N+1+M:2*N+1+2*M]
    A=2*k*pi;c2=A*np.exp(-2*k);J=c2.sum()
    cc=lambda x:(w*(1+E)/(E+np.asarray(x)[:,None]**2)).sum(1)
    D=k[:,None]**2-k[None]**2+np.eye(N);X=A[None]/D;np.fill_diagonal(X,0)
    Y=2*cc(k)+2*X.sum(1)-2*pi
    return k,pi,a0,A,c2,J,cc,Y
M=3
def cons(p,N,lvl):
    k,pi,a0,A,c2,J,cc,Y=parts(p,N)
    eq=[(c2*(1-2*k)).sum(),(c2*Y).sum(),(c2*k*Y).sum()-J*(1-1/(2*a0))+(c2*pi).sum()]
    r=np.sqrt(A);L=r[:,None]*r[None]/(k[:,None]+k[None])
    q=(A[None]/(qs[:,None]**2-k[None]**2)).sum(1)+cc(qs)
    ineq=[(c2*(1/k-pi*(1+2*k)/(2*k*k)+Y/(2*k))).sum(),2-k.sum(),.5-pi[0],np.linalg.eigvalsh(np.eye(N)-L)[0]]
    ineq+=list(k[:-1]-k[1:]-1e-3)+list(1/k-cc(k))+list(q-1/(2*qs))
    if lvl>0: ineq+=list(1/(2*qs-4)-q)
    return np.array(eq),np.array(ineq)
def run(x):
    N,seed,lvl=x;rng=np.random.default_rng(seed)
    k=np.sort(rng.uniform(.05,1.6,N))[::-1];p=np.r_[k,rng.uniform(.05,.6,N),rng.uniform(.5,3),np.exp(rng.normal(0,1.5,M)),rng.uniform(0,.5,M)]
    b=[(.003,2)]*N+[(0,1)]*N+[(.05,4)]+[(0,200)]*M+[(0,5)]*M
    try: r=minimize(lambda p:-parts(p,N)[5],p,method='SLSQP',bounds=b,constraints=[dict(type='eq',fun=lambda p:cons(p,N,lvl)[0]),dict(type='ineq',fun=lambda p:cons(p,N,lvl)[1])],options=dict(maxiter=300,ftol=1e-10))
    except Exception: return None
    e,i=cons(r.x,N,lvl);return N,lvl,-r.fun,max(abs(e).max(),-i.min()),r.x
if __name__=='__main__':
    with Pool(12) as P:R=[r for r in P.map(run,[(N,s,l) for N in(1,2,3,4) for l in(0,1) for s in range(80)],chunksize=4) if r]
    for N in(1,2,3,4):
        for l in(0,1):
            L=sorted([r for r in R if r[0]==N and r[1]==l and r[3]<1e-7],key=lambda r:-r[2])
            print(N,l,'feas',len(L),[round(r[2],4) for r in L[:5]])
            if L:
                k,pi,a0,A,c2,J,cc,Y=parts(L[0][4],N);print('    k',np.round(k,3),'pi',np.round(pi,3),'c2',np.round(c2,4),'a0',round(a0,3),'Y',np.round(Y,3),'E',np.round(L[0][4][2*N+1:2*N+1+M],2),'w',np.round(L[0][4][2*N+1+M:],3))
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/relax.py

description:
Finite-dimensional relaxation of the zero-multiplier case

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:44:16

````
1 0 feas 35 [np.float64(0.1839), np.float64(0.1839), np.float64(0.1839), np.float64(0.1839), np.float64(0.1839)]
    k [0.5] pi [0.5] c2 [0.1839] a0 1.0 Y [0.] E [ 3.09 14.69  1.08] w [0.001 0.475 0.   ]
1 1 feas 30 [np.float64(0.1839), np.float64(0.1839), np.float64(0.1839), np.float64(0.1839), np.float64(0.1839)]
    k [0.5] pi [0.5] c2 [0.1839] a0 1.0 Y [-0.] E [ 0.04  0.66 38.93] w [0.077 0.011 0.203]
2 0 feas 70 [np.float64(0.2544), np.float64(0.2544), np.float64(0.2544), np.float64(0.2542), np.float64(0.2453)]
    k [0.609 0.235] pi [0.5   0.253] c2 [0.1801 0.0743] a0 1.069 Y [ 0.395 -0.958] E [  0. 200. 200.] w [0.09  0.079 0.   ]
2 1 feas 60 [np.float64(0.2543), np.float64(0.2543), np.float64(0.2543), np.float64(0.2543), np.float64(0.2543)]
    k [0.609 0.235] pi [0.5   0.252] c2 [0.1802 0.0742] a0 1.07 Y [ 0.396 -0.961] E [174.38   4.29   0.  ] w [0.079 0.    0.09 ]
3 0 feas 77 [np.float64(0.3678), np.float64(0.3678), np.float64(0.3678), np.float64(0.3678), np.float64(0.3678)]
    k [1.14  0.5   0.003] pi [0.    0.999 0.023] c2 [0.000e+00 3.677e-01 1.000e-04] a0 4.0 Y [ 3.53700e+00 -2.50000e-01  6.58627e+02] E [ 0.   17.37  2.32] w [0.003 0.827 0.   ]
3 1 feas 72 [np.float64(0.3678), np.float64(0.3678), np.float64(0.3678), np.float64(0.3678), np.float64(0.3678)]
    k [0.522 0.5   0.003] pi [0.    0.999 0.023] c2 [0.000e+00 3.677e-01 1.000e-04] a0 4.0 Y [ 9.31190e+01 -2.50000e-01  6.58627e+02] E [ 0.   95.64  4.3 ] w [0.18  0.095 0.05 ]
4 0 feas 75 [np.float64(0.3678), np.float64(0.3678), np.float64(0.3678), np.float64(0.3678), np.float64(0.3678)]
    k [0.682 0.5   0.499 0.003] pi [0.    0.999 0.    0.023] c2 [0.000e+00 3.677e-01 0.000e+00 1.000e-04] a0 4.0 Y [ 1.091900e+01 -2.500000e-01 -1.999116e+03  6.586270e+02] E [12.94  0.    6.9 ] w [0.32  0.02  0.411]
4 1 feas 74 [np.float64(0.3678), np.float64(0.3678), np.float64(0.3678), np.float64(0.3678), np.float64(0.3678)]
    k [0.502 0.501 0.5   0.003] pi [0.    0.    0.999 0.023] c2 [0.000e+00 0.000e+00 3.677e-01 1.000e-04] a0 4.0 Y [ 9.991760e+02  1.998613e+03 -2.500000e-01  6.586270e+02] E [  0.    36.21 108.08] w [0.197 0.    0.086]

real	0m12.397s
user	2m0.507s
sys	0m0.250s
````

### TOOL CALL Bash  2026-12-31T09:44:38

````
command:
cd /WORK; cat > wk/relax2.py <<'E'
import numpy as np, sys
sys.path.insert(0,sys.argv[1]+'/wk')
from relax import parts,M,qs
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
def phi_gap(k,pi,c2,Y,a0,x):
    # per state residue of 2k e^{-2k}(q u - v)^2 at x (array), and x-derivative; complex step in k and x
    H=lambda z:2*z*np.exp(-2*z)
    qt=(c2*Y-pi**2*(2-4*k)*np.exp(-2*k))/(2*pi*H(k)+1e-300)
    def F(kk,xx):
        ch=np.cosh(kk*xx);sh=np.sinh(kk*xx);return ch+(1-a0/kk)*sh, sh/kk
    x=np.atleast_1d(np.asarray(x))[:,None];h=1e-20
    def val(xx):
        u,v=F(k,xx);uk,_=F(k+1j*h,xx) if not np.iscomplexobj(xx) else (None,None)
        if uk is None:
            d=1e-5;up,_=F(k+d,xx);um,_=F(k-d,xx);g=(H(k+d)*up**2-H(k-d)*um**2)/(2*d)
        else: g=(H(k+1j*h)*uk**2).imag/h
        return (pi**2*g+2*pi*H(k)*u*(qt*u-v)).sum(1)
    P=val(x); d=1e-5; return P,(val(x+d)-val(x-d))/(2*d)
def cons(p,N,gr):
    k,pi,a0,A,c2,J,cc,Y=parts(p,N);t=p[-1]
    P,Q=phi_gap(k,pi,c2,Y,a0,np.r_[t,t*gr])
    eq=[(c2*(1-2*k)).sum(),(c2*Y).sum(),(c2*k*Y).sum()-J*(1-1/(2*a0))+(c2*pi).sum(),P[0],Q[0]]
    r=np.sqrt(A);L=r[:,None]*r[None]/(k[:,None]+k[None]);q=(A[None]/(qs[:,None]**2-k[None]**2)).sum(1)+cc(qs)
    ineq=[2-k.sum(),.5-pi[0],np.linalg.eigvalsh(np.eye(N)-L)[0]]+list(-P[1:])
    ineq+=list(k[:-1]-k[1:]-1e-3)+list(1/k-cc(k))+list(q-1/(2*qs))+list(1/(2*qs-4)-q)
    return np.array(eq),np.array(ineq)
gr=np.linspace(.1,.95,8)
def run(x):
    N,seed=x;rng=np.random.default_rng(seed)
    k=np.sort(rng.uniform(.05,1.6,N))[::-1];p=np.r_[k,rng.uniform(.05,.6,N),rng.uniform(.5,3),np.exp(rng.normal(0,1.5,M)),rng.uniform(0,.5,M),rng.uniform(.3,4)]
    b=[(.003,2)]*N+[(1e-6,1)]*N+[(.05,4)]+[(0,200)]*M+[(0,5)]*M+[(.05,12)]
    try: r=minimize(lambda p:-parts(p,N)[5],p,method='SLSQP',bounds=b,constraints=[dict(type='eq',fun=lambda p:cons(p,N,gr)[0]),dict(type='ineq',fun=lambda p:cons(p,N,gr)[1])],options=dict(maxiter=250,ftol=1e-10))
    except Exception: return None
    e,i=cons(r.x,N,gr);return N,-r.fun,max(abs(e).max(),-i.min()),r.x
if __name__=='__main__':
    with Pool(12) as P:R=[r for r in P.map(run,[(N,s) for N in(2,3,4) for s in range(100)],chunksize=4) if r]
    for N in(2,3,4):
            L=sorted([r for r in R if r[0]==N and r[2]<1e-6],key=lambda r:-r[1])
            print(N,'feas',len(L),[round(r[1],4) for r in L[:8]])
            for z in L[:2]:
                k,pi,a0,A,c2,J,cc,Y=parts(z[3],N);print('    k',np.round(k,3),'pi',np.round(pi,3),'c2',np.round(c2,4),'a0',round(a0,3),'t',round(z[3][-1],3),'Y',np.round(Y,3),'E',np.round(z[3][2*N+1:2*N+1+M],2),'w',np.round(z[3][2*N+1+M:-1],3))
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/relax2.py $PWD

description:
Relaxation using the gap conditions at the second atom

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:45:23

````
2 feas 16 [np.float64(0.2675), np.float64(0.2656), np.float64(0.2625), np.float64(0.2598), np.float64(0.2067), np.float64(0.2055), np.float64(0.2021), np.float64(0.1973)]
    k [1.532 0.468] pi [0.057 0.707] c2 [0.0081 0.2594] a0 1.738 t 1.425 Y [ 0.787 -0.025] E [138.89   2.44   0.  ] w [0.075 0.    0.153]
    k [1.54 0.46] pi [0.07  0.697] c2 [0.0099 0.2557] a0 1.699 t 1.524 Y [ 0.786 -0.031] E [ 0.    9.48 80.22] w [0.142 0.    0.109]
3 feas 21 [np.float64(0.2771), np.float64(0.2564), np.float64(0.2536), np.float64(0.248), np.float64(0.212), np.float64(0.2104), np.float64(0.2067), np.float64(0.2067)]
    k [1.543 0.454 0.003] pi [0.083 0.725 0.003] c2 [0.0117 0.2654 0.    ] a0 1.721 t 2.406 Y [ 7.31000e-01 -8.20000e-02  6.60063e+02] E [  1.91   0.   113.95] w [0.    0.148 0.084]
    k [1.125 0.433 0.431] pi [0.106 0.378 0.257] c2 [0.0251 0.1377 0.0936] a0 1.479 t 3.364 Y [   1.157  213.137 -313.944] E [  0.   199.76   0.57] w [0.135 0.068 0.   ]
4 feas 33 [np.float64(0.2868), np.float64(0.2855), np.float64(0.2696), np.float64(0.2684), np.float64(0.2444), np.float64(0.2377), np.float64(0.2339), np.float64(0.214)]
    k [1.542 0.451 0.004 0.003] pi [0.091 0.748 0.    0.009] c2 [1.28e-02 2.74e-01 0.00e+00 1.00e-04] a0 1.754 t 2.364 Y [ 6.92000e-01 -1.20000e-01  4.46658e+02  4.35102e+02] E [198.82   0.     0.  ] w [0.061 0.    0.154]
    k [1.55  0.443 0.004 0.003] pi [0.105 0.741 0.003 0.005] c2 [0.0147 0.2708 0.     0.    ] a0 1.705 t 1.396 Y [ 6.62000e-01 -1.30000e-01  5.01732e+02  4.93020e+02] E [128.     0.19   0.  ] w [0.077 0.    0.147]

real	0m44.618s
user	8m9.125s
sys	0m0.310s
````

### TOOL CALL Bash  2026-12-31T09:46:06

````
command:
cd /WORK; cat > wk/relax3.py <<'E'
import numpy as np, sys
sys.path.insert(0,sys.argv[1]+'/wk')
from relax import parts,M,qs
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
H=lambda z:2*z*np.exp(-2*z)
def sol(k,x,geo):
    # g(-1,x)=e^{-k}(q u - v): u=phi, v ; and x-derivatives (right limits) ; geo=[(pos,mass),...]
    u=np.ones_like(k);du=k*1.0;v=np.zeros_like(k);dv=np.ones_like(k);pos=0.
    for (p,m) in geo:
        if p>x: break
        d=p-pos;ch=np.cosh(k*d);sh=np.sinh(k*d)
        u,du=u*ch+du*sh/k,u*k*sh+du*ch; v,dv=v*ch+dv*sh/k,v*k*sh+dv*ch
        du=du-m*u;dv=dv-m*v;pos=p
    d=x-pos;ch=np.cosh(k*d);sh=np.sinh(k*d)
    return u*ch+du*sh/k,u*k*sh+du*ch,v*ch+dv*sh/k,v*k*sh+dv*ch
def Phis(k,pi,c2,Y,xs,geo):
    h=1e-20j;P=[];Q=[]
    for x in xs:
        u,du,v,dv=sol(k,x,geo);U,dU,_,_=sol(k+h,x,geo);uk=U.imag/1e-20;duk=dU.imag/1e-20
        z=c2*Y
        P.append((2*pi**2*H(k)*u*uk+z*u*u-2*c2*u*v).sum())
        Q.append((2*pi**2*H(k)*(du*uk+u*duk)+2*z*u*du-2*c2*(du*v+u*dv)).sum())
    return np.array(P),np.array(Q)
def unpack(p,N):
    return parts(p,N),p[2*N+1+2*M:]
def cons(p,N,gr):
    (k,pi,a0,A,c2,J,cc,Y),(t1,a1,g2,lam)=unpack(p,N);t2=t1+g2;mr=4-a0-a1
    geo=[(0,a0),(t1,a1)];eps=1e-9
    P,Q=Phis(k,pi,c2,Y,np.r_[0,t1-eps,t2,t1*gr,t1+g2*gr],geo)
    # Phi'(0+)= Phi'(0-)-2 a0 lam ; energy e=0
    e0=J*0
    u,du,v,dv=sol(k,1e-12,geo)
    U,dU,_,_=sol(k+1e-20j,1e-12,geo);duk=dU.imag/1e-20;z=c2*Y;uk=U.imag/1e-20
    en=(2*pi**2*H(k)*du*duk+z*du*du-2*c2*du*dv).sum()-( (2*pi**2*H(k)*u*uk+z*u*u-2*c2*u*v)*k**2 + pi**2*H(k)*u*u*2*k ).sum()
    eq=[(c2*(1-2*k)).sum()-4*lam,P[0]-lam,P[1]-lam,Q[1]-a1*lam,P[2]-lam,en]
    r=np.sqrt(A);L=r[:,None]*r[None]/(k[:,None]+k[None]);q=(A[None]/(qs[:,None]**2-k[None]**2)).sum(1)+cc(qs)
    u2,du2,_,_=sol(k,t2,geo)
    ineq=[2-k.sum(),.5-pi[0],np.linalg.eigvalsh(np.eye(N)-L)[0],Q[2],mr*lam-Q[2],mr,(mr-k[0])*u2[0]-du2[0],u2[0]]+list(lam-P[3:])
    ineq+=list(k[:-1]-k[1:]-1e-3)+list(1/k-cc(k))+list(q-1/(2*qs))+list(1/(2*qs-4)-q)
    return np.array(eq),np.array(ineq)
gr=np.array([.15,.4,.65,.9])
def run(x):
    N,seed=x;rng=np.random.default_rng(seed)
    k=np.sort(np.r_[rng.uniform(1,1.5),rng.uniform(.3,.55),rng.uniform(.01,.4,N-2)])[::-1];pi=np.r_[rng.uniform(.01,.15),rng.uniform(.4,.7),rng.uniform(.01,.1,N-2)]
    p=np.r_[k,pi,rng.uniform(.8,1.8),np.exp(rng.normal(0,1.5,M)),rng.uniform(0,.5,M),rng.uniform(.5,2.5),rng.uniform(.5,2),rng.uniform(.3,4),rng.uniform(0,.03)]
    b=[(.003,2)]*N+[(1e-6,1)]*N+[(.05,4)]+[(0,200)]*M+[(0,5)]*M+[(.05,8),(.01,4),(.05,10),(0,.1)]
    try: r=minimize(lambda p:-parts(p,N)[5],p,method='SLSQP',bounds=b,constraints=[dict(type='eq',fun=lambda p:cons(p,N,gr)[0]),dict(type='ineq',fun=lambda p:cons(p,N,gr)[1])],options=dict(maxiter=150,ftol=1e-9))
    except Exception: return None
    if not np.isfinite(r.x).all(): return None
    e,i=cons(r.x,N,gr);return N,-r.fun,max(abs(e).max(),-i.min()),r.x
if __name__=='__main__':
    # check formulas on the 2-atom optimum with exact data
    with Pool(12) as P:R=[r for r in P.map(run,[(N,s) for N in(2,3,4) for s in range(84)],chunksize=2) if r]
    for N in(2,3,4):
            L=sorted([r for r in R if r[0]==N and r[2]<1e-6],key=lambda r:-r[1])
            print(N,'feas',len(L),[round(float(r[1]),4) for r in L[:8]])
            for z in L[:3]:
                (k,pi,a0,A,c2,J,cc,Y),o=unpack(z[3],N);print('    k',np.round(k,3),'pi',np.round(pi,3),'c2',np.round(c2,4),'a0',round(a0,3),'t1,a1,g2,lam',np.round(o,4),'Y',np.round(Y,3))
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/relax3.py $PWD

description:
Relaxation for designs with three or more support points

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:48:18

````
2 feas 8 [0.2462, 0.2265, 0.2165, 0.1438, 0.1071, 0.0251, 0.0141, 0.0058]
    k [1.057 0.449] pi [0.08  0.617] c2 [0.0205 0.2257] a0 1.409 t1,a1,g2,lam [2.0729 2.2826 0.6016 0.    ] Y [ 1.446 -0.131]
    k [0.773 0.211] pi [0.148 0.643] c2 [0.0486 0.1779] a0 1.209 t1,a1,g2,lam [1.9957 1.3777 2.267  0.0191] Y [ 1.838 -0.395]
    k [1.013 0.17 ] pi [0.131 0.749] c2 [0.035  0.1815] a0 1.54 t1,a1,g2,lam [1.4392 1.7334 2.4818 0.0209] Y [ 1.537 -0.182]
3 feas 9 [0.3391, 0.226, 0.2212, 0.2055, 0.1997, 0.1843, 0.184, 0.013]
    k [1.281 0.334 0.003] pi [0.088 0.939 0.045] c2 [1.750e-02 3.214e-01 3.000e-04] a0 1.479 t1,a1,g2,lam [1.6626 0.01   0.05   0.02  ] Y [ 8.77000e-01 -5.33000e-01  6.55044e+02]
    k [0.764 0.228 0.214] pi [0.126 0.206 0.447] c2 [0.0416 0.0595 0.1249] a0 1.146 t1,a1,g2,lam [2.0508 1.3744 2.7412 0.0204] Y [  1.97   64.35  -31.161]
    k [0.663 0.395 0.171] pi [0.201 0.121 0.44 ] c2 [0.0709 0.0433 0.1071] a0 1.052 t1,a1,g2,lam [3.1028 1.117  1.567  0.0141] Y [ 1.95   1.371 -1.714]
4 feas 7 [0.3048, 0.2421, 0.1921, 0.1598, 0.0197, 0.0057, 0.0052]
    k [0.845 0.302 0.154 0.077] pi [0.088 0.686 0.094 0.223] c2 [0.0274 0.2267 0.0213 0.0294] a0 1.187 t1,a1,g2,lam [2.2321 1.5811 3.1358 0.0276] Y [ 1.758  0.848 -5.991 -2.902]
    k [1.046 0.438 0.345 0.011] pi [0.016 0.048 0.637 0.   ] c2 [0.0042 0.0176 0.2204 0.    ] a0 1.127 t1,a1,g2,lam [2.0008 2.0553 5.0034 0.0165] Y [ 1.609 13.182 -1.009 -5.959]
    k [0.88  0.443 0.309 0.022] pi [0.009 0.516 0.002 0.   ] c2 [0.0028 0.1886 0.0008 0.    ] a0 0.945 t1,a1,g2,lam [3.9345 1.759  4.3803 0.0049] Y [ 2.2990e+00  2.5000e-02 -7.6710e+00  8.4809e+01]

real	2m11.740s
user	25m0.690s
sys	0m0.363s
````

### TOOL CALL Bash  2026-12-31T09:48:41

````
command:
cd /WORK; cat > wk/sad.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from crit4 import grad
from critlib import states
import numpy as np
from scipy.optimize import least_squares
def G(p):
    K=(len(p)+1)//2;a=p[:K];t=np.r_[0,p[K:]];J,P,Q=grad(a,t);return J,np.r_[P,(a*Q)[1:]]
def solve(p,m):
    K=(len(p)+1)//2
    f=lambda p:np.r_[p[:K].sum()-m,(lambda J,g:np.r_[g[1:K]-g[0],g[K:]]*20)(*G(p))]
    lo=np.r_[np.full(K,1e-3),np.full(K-1,.02)];r=least_squares(f,p,bounds=(lo,60),xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=200);return r.x,abs(r.fun).max()
def hess(p):
    n=len(p);H=np.zeros((n,n));h=1e-4
    for i in range(n):
        e=np.zeros(n);e[i]=h;H[i]=(G(p+e)[1]-G(p-e)[1])/(2*h)
    # J second derivative in positions: G gives a_i Phi'(t_i) = dJ/dt_i ok
    return (H+H.T)/2
p=np.array([2.271,7.257,.776,.7,4.325]);m=p[:3].sum()
for m in list(np.arange(m,14,1.))[:3]+list(np.arange(10,2.5,-.5)):
    q,res=solve(p,m)
    if res>1e-7: print('m',m,'lost',res,np.round(q,3));break
    p=q;J,g=G(p);H=hess(p);K=3
    N=np.linalg.svd(np.r_[np.ones(K),np.zeros(K-1)][None])[2][1:]   # mass neutral
    ev=np.linalg.eigvalsh(N@H@N.T)
    B=np.array([[0,1,-1,0,0],[0,0,0,1,0],[0,0,0,0,1.]]);B/=np.linalg.norm(B,axis=1)[:,None]
    print('m %.2f'%m,'J %.5f lam %.5f'%(J,g[0]),np.round(p,3),'k',[round(float(k),3) for k,_ in states(p[:3],np.r_[0,p[3:]])[0]],'ev',np.round(ev,4),'pair ev',np.round(np.linalg.eigvalsh(B@H@B.T),4))
E
OMP_NUM_THREADS=1 timeout 100 python3 -I wk/sad.py $PWD; date -u

description:
Follow the three-atom saddle in the budget and its Hessian
````

### TOOL RESULT  2026-12-31T09:48:43

````
m 10.30 J 0.29917 lam 0.00442 [2.271 7.257 0.776 0.7   4.325] k [3.639, 0.441, 0.336] ev [-1.29517e+01 -2.71000e-02 -7.90000e-03 -2.00000e-04] pair ev [-1.23013e+01 -8.20000e-03 -2.00000e-04]
m 11.30 J 0.30333 lam 0.00391 [2.431 7.847 1.027 0.645 3.712] k [3.934, 0.506, 0.404] ev [-1.81156e+01 -2.25000e-02 -7.10000e-03 -4.00000e-04] pair ev [-1.7442e+01 -7.4000e-03 -4.0000e-04]
m 12.30 J 0.30703 lam 0.00348 [2.59  8.45  1.264 0.597 3.289] k [4.237, 0.614, 0.419] ev [-2.47826e+01 -1.87000e-02 -7.00000e-03 -5.00000e-04] pair ev [-2.40916e+01 -7.30000e-03 -5.00000e-04]
m 10.00 J 0.29780 lam 0.00459 [2.224 7.085 0.691 0.718 4.591] k [3.553, 0.433, 0.299] ev [-1.16236e+01 -2.88000e-02 -8.40000e-03 -2.00000e-04] pair ev [-1.09828e+01 -8.80000e-03 -2.00000e-04]
m 9.50 J 0.29544 lam 0.00486 [2.147 6.847 0.506 0.749 5.356] k [3.432, 0.426, 0.21] ev [-9.6464 -0.032  -0.0101 -0.    ] pair ev [-9.0292 -0.0107 -0.    ]
m 9.0 lost 0.0007944516621434005 [2.071 6.563 0.366 0.783 6.222]
Thu Dec 31 09:48:43 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:50:56

````
command:
cd /WORK; cat >> notes.md <<'E'
- [10:00] 3-atom critical at mass m=4*theta=10.3 is a LOCAL MAX (Hessian negative). So number of atoms grows with budget. Full answer at theta=1 needs quantitative proof (3 percent margin in S>0, plus flat infinite tail). Obstacles recorded.
- NEW THEOREM (budget theta/L, m=4theta): 1/e - C_K(theta) is of exact order theta^{-(1-3^{1-K})}. e_{j+1}=(1+e_j)/3, e_0=0, gamma_K=2e_{K-1}.
  Lower constr: u=e^{x/2}, piecewise u''=u/4, h_{K-1-j}=eta M^{e_j}, s_i=M h_{i+1}. Upper: u=P_low b, ||b-u||^2<=C eps, ||w-u/4||^2<=C eps, backward recursion on (h_i,s_i).
  => for every K, C_K(theta)<C_{K+1}(theta) for theta large: no fixed K works for all budgets.
E
cat > wk/ck.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from crit4 import grad
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
def run(x):
    m,K,seed=x;rng=np.random.default_rng(seed)
    def un(p):
        p=np.clip(p,-9,4);w=np.exp(p[:K]-p[:K].max());w/=w.sum();return m*w,np.r_[0,np.cumsum(np.exp(p[K:]))],w
    def f(p):
        a,t,w=un(p);J,P,Q=grad(a,t);ga=m*w*(P-(w*P).sum());gt=np.array([(a*Q)[i:].sum() for i in range(1,K)])*np.diff(t)
        return -J,-np.r_[ga,gt]
    p=np.r_[np.sort(rng.normal(0,1.2,K)),np.sort(rng.normal(np.log(3/np.sqrt(m)),1.,K-1))]
    try:r=minimize(f,p,jac=True,method='BFGS',options=dict(maxiter=600,gtol=1e-9))
    except Exception: return m,K,0,None,None
    return m,K,-r.fun,*un(r.x)[:2]
if __name__=='__main__':
    ms=(4,8,9,10,12,16,24,40,80,200)
    with Pool(12) as Po:R=Po.map(run,[(m,K,s) for m in ms for K in(2,3,4) for s in range(20)],chunksize=4)
    for m in ms:
        b={K:max([r for r in R if r[0]==m and r[1]==K and np.isfinite(r[2]) and r[2]<.368],key=lambda r:r[2]) for K in(2,3,4)}
        print('m',m,'eJ',[round(b[K][2]*np.e,6) for K in(2,3,4)],'deficit*m^gamma',[round((1-b[K][2]*np.e)*m**(1-3.**(1-K)),3) for K in(2,3,4)],'a3',np.round(b[3][3],3),'t3',np.round(b[3][4],3))
E
time OMP_NUM_THREADS=1 timeout 170 python3 -I wk/ck.py $PWD

description:
Compute best 2, 3 and 4 atom values as the budget grows

timeout:
180000
````

### TOOL RESULT  2026-12-31T09:51:02

````
m 4 eJ [np.float64(0.684551), np.float64(0.684551), np.float64(0.68455)] deficit*m^gamma [np.float64(0.795), np.float64(1.082), np.float64(1.199)] a3 [1.262 0.    2.738] t3 [0.    0.    1.629]
m 8 eJ [np.float64(0.783876), np.float64(0.783876), np.float64(0.783875)] deficit*m^gamma [np.float64(0.864), np.float64(1.372), np.float64(1.601)] a3 [1.943 0.    6.057] t3 [0.    0.    0.851]
m 9 eJ [np.float64(0.798444), np.float64(0.798444), np.float64(0.798443)] deficit*m^gamma [np.float64(0.872), np.float64(1.421), np.float64(1.672)] a3 [2.104 0.    6.896] t3 [0.    0.    0.763]
m 10 eJ [np.float64(0.810794), np.float64(0.810794), np.float64(0.810793)] deficit*m^gamma [np.float64(0.878), np.float64(1.465), np.float64(1.737)] a3 [2.259 0.    7.74 ] t3 [0.    0.    0.694]
m 12 eJ [np.float64(0.830649), np.float64(0.831657), np.float64(0.831657)] deficit*m^gamma [np.float64(0.888), np.float64(1.533), np.float64(1.843)] a3 [2.542 8.265 1.193] t3 [0.    0.611 3.4  ]
m 16 eJ [np.float64(0.858234), np.float64(0.863458), np.float64(0.863458)] deficit*m^gamma [np.float64(0.9), np.float64(1.605), np.float64(1.971)] a3 [ 3.183 10.729  2.088] t3 [0.    0.469 2.388]
m 24 eJ [np.float64(0.890177), np.float64(0.900746), np.float64(0.900746)] deficit*m^gamma [np.float64(0.914), np.float64(1.673), np.float64(2.118)] a3 [ 4.461 15.772  3.767] t3 [0.    0.319 1.548]
m 40 eJ [np.float64(0.920885), np.float64(0.935362), np.float64(0.935362)] deficit*m^gamma [np.float64(0.925), np.float64(1.716), np.float64(2.255)] a3 [ 6.976 26.179  6.845] t3 [0.    0.195 0.949]
m 80 eJ [np.float64(0.949709), np.float64(0.964741), np.float64(0.965283)] deficit*m^gamma [np.float64(0.934), np.float64(1.733), np.float64(2.361)] a3 [13.007 52.782 14.211] t3 [0.    0.1   0.518]
m 200 eJ [np.float64(0.0), np.float64(0.984454), np.float64(0.985486)] deficit*m^gamma [np.float64(34.2), np.float64(1.726), np.float64(2.386)] a3 [ 29.92 132.89  37.19] t3 [0.    0.042 0.243]

real	0m5.910s
user	0m56.968s
sys	0m0.417s
````

### TOOL CALL Bash  2026-12-31T09:56:04

````
command:
cd /WORK; date -u; python3 -I - <<'E'
import json
d=json.load(open('input/problem.json'))
for k,v in d.items():
    s=v if isinstance(v,str) else json.dumps(v)
    print(k,':',s[:1500])
E
wc dl/note/proof.md; grep -n '^#' dl/note/proof.md; tail -5 out/log.md | cut -c1-300; wc out/*.md

description:
Show time, problem statement and outline of the proposers' note
````

### TOOL RESULT  2026-12-31T09:56:04

````
Thu Dec 31 09:56:04 UTC 2026
id : PC-091550
no : 91550
title : Can a fixed number of lighter masses trap the optimal share of a distant impulse?
summary : Consider an infinite harmonic chain with equilibrium sites $j\in\mathbb Z$, unit springs and masses $m_j=1-d_j$. The displacements satisfy $$ m_j\ddot x_j=x_{j-1}-2x_j+x_{j+1}. $$ For integer $L\ge2$, we may reduce masses only at
statement : Consider an infinite harmonic chain with equilibrium sites $j\in\mathbb Z$, unit springs and masses $m_j=1-d_j$. The displacements satisfy
$$
 m_j\ddot x_j=x_{j-1}-2x_j+x_{j+1}.
$$
For integer $L\ge2$, we may reduce masses only at $j\ge0$. The deficits $d_j\ge0$ have finite support and total at most $1/L$. Start with zero displacement and give site $-L$ unit velocity. All other velocities are zero.

Use the normal modes satisfying
$$
 2v_j-v_{j-1}-v_{j+1}=\omega^2 m_j v_j,\qquad \omega>2,\qquad
 \sum_j m_j|v_j|^2=1 .
$$
For an orthonormal basis of these localized modes in the mass inner product, put $F_L(d)=\sum_v|v_{-L}|^2$. This is the fraction of initial energy carried by modes above the propagating band. Denote the supremum over all admissible designs by $B_L$ and the supremum with at most $K$ altered masses by $B_{L,K}$.

**Does a fixed integer $K\ge1$ suffice to attain the optimal leading fraction?** In other words, prove or disprove
$$
            \exists K\ge1:\quad\lim_{L\to\infty}\frac{B_{L,K}}{B_L}=1.
$$
Locations and deficits may vary with $L$. Each design has finitely many altered masses with no restriction on their distances to the right.
best_known : Gavrilov and Shishkina [1] analyze an impulse away from one modified mass. Their §5.2 gives the localized mode for a lighter isotope. The budget here allows its localization length to grow on the scale of the source distance.

Our [partial results for review](https://github.com/DelicateNorman/impulse-trapping-mass-budget/blob/332d2554842cfd1adfaf49a32f4ffa2df0a0f985/proof.md) give limits $C=\lim L B_L$ and $C_K=\lim L B_{L,K}$ satisfying
$$
   \frac1{2\mathrm e}=C_1<C_2\le C,\qquad C_K\uparrow C,\qquad
   C\le\frac{257}{258\mathrm e}.
$$
In particular two equal deficits $1/(2L)$ at $0$ and $\lfloor 2L\log2\rfloor$ strictly beat the best single defect at leading order.
field : mathematical_physics
sub : other
also : []
tags : []
status : open
type : conjecture
tier : open_problem
evidence : N
checked : 2026-12-31
verification : expert
sources : [{"url": "https://arxiv.org/abs/2310.06812", "title": "Non-stationary elastic wave scattering and energy transport in a one-dimensional harmonic chain with an isotopic defect", "role": "background"}, {"url": "https://arxiv.org/abs/math-ph/9806012", "title": "A sharp bound for an eigenvalue moment of the one-dimensional Schroedinger operator", "role": "background"}, {"url": "https://arxiv.org/abs/2511.03580", "title": "When can phonon modes be trapped by arbitrarily weak local defects? Rigorous sufficient conditions in a monatomic lattice", "role": "background"}]
proposers : [{"name": "Xinglang Zhang", "affiliation": "Independent Researcher"}, {"name": "Zhiqing Cui", "affiliation": "HKUST"}]
community_issue : 15677
url : https://github.com/OpenRSI-Foundation/physics-commons/issues/15677
  238  2569 18907 dl/note/proof.md
1:# How many lighter masses should a chain use to trap energy from a distant impulse?
6:## 1. Experiment and question
36:## 2. A limiting design problem
53:### Form estimates
67:### Point resolvents
102:### Recovering the negative projection
113:### Optimization
117:## 3. Universal upper bound
144:## 4. Why use more than one mass?
170:## 5. A necessary condition for finite attainment
220:### A decay-rate test for finite maximizers
234:## 6. Relation to earlier work
- 2026-12-31 08:46 Tested the second variation, threshold resonances and the multiplier numerically. Read the proposers' note.
- 2026-12-31 08:47 First resonance check in double precision had 8 mismatches in 333 designs. Opened the cited papers.
- 2026-12-31 08
[... 526 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:56:06

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-91550 | tail -12 | cut -c1-300; python3 -I /TOOLS/list_issues.py PC-91550 --comments 15677 | tail -25 | cut -c1-700

description:
Hourly check of public issues and the community thread
````

### TOOL CALL Bash  2026-12-31T09:56:06

````
command:
cd /WORK; sed -n '1,140p' dl/note/proof.md | cut -c1-900

description:
Read the first part of the proposers' note
````

### TOOL RESULT  2026-12-31T09:56:07

````
0 issue(s) name PC-91550
0 issue(s) name PC-91550
````

### TOOL RESULT  2026-12-31T09:56:07

````
# How many lighter masses should a chain use to trap energy from a distant impulse?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Equal proposer contributions, 50% each.

## 1. Experiment and question

On the infinite line of sites $j\in\mathbb Z$, unit springs connect adjacent masses $m_j=1-d_j$. Put
$$
 m_j\ddot x_j=x_{j-1}-2x_j+x_{j+1}.
$$
For an integer $L\ge2$, the deficits $d_j\ge0$ have finite support in $j\ge0$ and $\sum_j d_j\le 1/L$. There is no upper bound on the location of the last modified site. Start from rest at equilibrium and give site $-L$ unit velocity, leaving the other velocities zero.

Let $M=\operatorname{diag}(m_j)$ and $D$ be the positive discrete Laplacian with diagonal 2 and off-diagonals $-1$. For a mass-orthonormal basis of the modes
$$
 Dv=\omega^2 Mv,\qquad \omega>2,\qquad
 \sum_j m_j |v(j)|^2=1,
$$
put $F_L(d)=\sum_v |v(-L)|^2$. This is the fraction of the initial energy in localized modes above the propagating band. Indeed the scalar initial velocity of a mode is the mass inner product with the unit velocity at $-L$, whose mass is one. Both initial energies contain the same factor $1/2$. We use the energy in these modes, with no spatial cutoff or subsequent observation time.

Let $B_L$ be the supremum of $F_L$ and $B_{L,K}$ the same supremum with at most $K$ modified sites.

**Question.** Is there a fixed positive integer $K$ for which
$$
                   \lim_{L\to\infty} B_{L,K}/B_L=1?
$$
The positions and deficits may still change with $L$. The total budget makes a single defect's localization length comparable to the source distance when its deficit is a fixed positive fraction of that budget.

**Partial results for review.** The limits $C=\lim L B_L$ and $C_K=\lim L B_{L,K}$ exist, and
$$
 \frac{1}{2\mathrm e}=C_1<C_2\le C,\qquad
 C_K\uparrow C,\qquad C\le\frac{257}{258\mathrm e}.
$$
The question is equivalent to finite attainment in a compact optimization over positive measures. Every finite optimizer must use the full budget. In particular the strict improvement from one defect to two does not imply that two suffice.

## 2. A limiting design problem

Let $\mu$ be a nonnegative Borel measure on $[0,\infty)$ of total mass at most one. On $L^2(\mathbb R)$ use the operator $A_\mu$ with form
$$
 q_\mu[u]=\int_{\mathbb R}|u'|^2\,dx -4\int |u|^2\,d\mu,\qquad u\in H^1(\mathbb R).
$$
For its negative eigenvalues $-\kappa_i^2$ and corresponding orthonormal eigenfunctions $\psi_i$, define
$$
                     J(\mu)=\sum_i|\psi_i(-1)|^2 .
$$
We prove
$$
 C=\max_\mu J(\mu),\qquad
 C_K=\max_{|\operatorname{supp}\mu|\le K}J(\mu).                  \tag{1}
$$
All arguments allow mass to escape to infinity, arbitrary collisions and negative eigenvalues approaching zero.

### Form estimates

On the line $\|u\|_\infty^2\le\|u\|_2\|u'\|_2$ by integrating the derivative of $|u|^2$ from each side and adding. On the lattice the same estimate holds with the difference $\nabla u_j=u_{j+1}-u_j$ by telescoping from both sides and applying Cauchy–Schwarz to $(|u_{j+1}|+|u_j|)|\nabla u_j|$. Thus the continuum form is closed and bounded below by $-4$. For example, after adding $25\|u\|_2^2$ its norm is equivalent to the $H^1$ norm. The map $H^1(\mathbb R)\to L^2(\mu)$ is compact by uniform boundedness, equicontinuity on compact sets and the small measure of the tails. In particular the spectral subspace at energies bounded strictly below zero has finite dimension. Otherwise an orthonormal sequence there would be bounded in $H^1$, and a subsequence would tend to zero in $L^2(\mu)$ by compactness and weak convergence to zero, contradicting the negative upper bound on the form. This just

Put $h=1/L$ and conjugate by multiplication by $(-1)^j$. This sends $D$ to $4I-D$, so the modes of interest become the negative spectrum of
$$
        A_h=h^{-2}M^{-1}(D-4\operatorname{diag}(d_j))
$$
on the space with inner product weighted by $M$. In particular its eigenvalues are $(4-\omega^2)/h^2$. The neg
[... 5749 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:58:59

````
command:
cd /WORK; cat >> notes.md <<'E'
## [10:20] THEOREM (complete proof, explicit constants), m = 4 theta >= 1, gamma_K = 1-3^{1-K}, e_j=(1-3^{-j})/2
 m^{-gamma_K}/289 <= 1 - e C_K(m) <= 160 m^{-gamma_K},   1/(214 m) <= 1 - e C(m) <= 160/m.
 Lower part: eps=1-eJ = |b-Pb|^2 + sum p_n g(k_n), p_n=|<b,psi_n>|^2, g=1-(k+1/2)^2 e^{1-2k}. u=P_{k<=1}b, w=-Hu, z=w-u/4, eta^2=6 eps
  bounds |u-b|,|z|. u''=-a u+u/4+z. |u(0)-1|<=1.8eta, |u'(0-)-1/2|<=2.01eta. slope <= mM+4.72eta (bump phi=6s(1-s)).
  Gap lemma: H^3<=M^3+3mM eta^2+14.2eta^3, M=sup to the right of next atom. sup cap N<=4.17 sqrt(m) eta. => G_{K-j}<=5.13 m^{e_j} eta.
 Upper part: u=e^{x/2} (x<0), u''=u/4 between atoms, heights H_j from the end, H_0^2=D, H_{j+1}^3=D m' 4^{-n} H_j, n=K-1-j, m'=3(m-1)/13,
  length ell=D2^{-n}/H_{j+1}^2. mass<=m, int_0^inf u^2<=5D/3, D<=8m'^{-gamma}. K>K_0(m)~log_3 ln m+1: use K_0 atoms.
 Consequence: K works at budget theta/L only if 3^{K-1} >= ln(4 theta)/10.742. No K works for all budgets.
 At theta=1 the question itself stays OPEN. (numerics: K=2 there, K=3 needed from m about 11-12)
E
cat > wk/tt.py <<'E'
import sys,numpy as np
import mpmath as mp
mp.mp.dps=60
def design(K,m):
    mp_=mp.mpf(3)*(m-1)/13; e=(1-mp.mpf(3)**(1-K))/2
    P=mp.mpf(1)
    for i in range(1,K): P*=mp.mpf(4)**(i*mp.mpf(3)**(-i))
    D=(mp_**(-e)*P)**2; H=[mp.sqrt(D)];l=[]
    for j in range(K-1):
        n=K-1-j; H.append((D*mp_*mp.mpf(4)**(-n)*H[-1])**(mp.mpf(1)/3)); l.append(D*mp.mpf(2)**(-n)/H[-1]**2)
    h=H[::-1]; l=l[::-1]
    a=[mp.mpf(1)/2]+[0]*(K-1); I=mp.mpf(0)
    for i in range(K-1):
        L=l[i];sh=mp.sinh(L/2);c=mp.cosh(L/2)
        a[i]+=(h[i]*c+h[i+1])/(2*sh)/h[i]; a[i+1]+=(h[i]+h[i+1]*c)/(2*sh)/h[i+1]
        # int [h_i sinh((L-x)/2)-h_{i+1} sinh(x/2)]^2 / sinh^2
        I+=((h[i]**2+h[i+1]**2)*(mp.sinh(L)-L)/2-2*h[i]*h[i+1]*(L*c/2-sh))/sh**2
    a[K-1]+=mp.mpf(1)/2; I+=h[K-1]**2
    return a,l,h,I,D
for K in(1,2,3,4,5):
  for lm in(3,5,10,30,100):
    m=mp.mpf(10)**lm; K0=1+int(mp.ceil(mp.log(mp.log(m))/mp.log(3)))
    if K>K0: continue
    a,l,h,I,D=design(K,m); g=1-mp.mpf(3)**(1-K)
    print(K,lm,'K0',K0,'mass/m',mp.nstr(sum(a)/m,4),'I/(1+I)*m^g',mp.nstr(I/(1+I)*m**g,5),'mono',all(h[i]>h[i+1] for i in range(K-1)),'lmax',mp.nstr(max(l+[mp.mpf(0)]),3), 'h1',mp.nstr(h[0],8))
E
/TOOLS/python3 -I wk/tt.py; sed -n 1,40p wk/critlib.py; python3 -c "import numpy,scipy,mpmath,sys;print(sys.version,numpy.__version__,mpmath.__version__)"

description:
Save the theorem to notes and test the explicit construction
````

### TOOL RESULT  2026-12-31T09:58:59

````
Traceback (most recent call last):
  File "/WORK/wk/tt.py", line 2, in <module>
    import mpmath as mp
ModuleNotFoundError: No module named 'mpmath'
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
# robust J, Phi, S via transfer: q(k)=G(0,0;k)=1/(k-M(k)); poles; residues by analytic derivative using matrix formulas
def states(a,t):
    a=np.asarray(a,float);t=np.asarray(t,float);D=abs(t[:,None]-t[None]);s=np.sqrt(a)
    from scipy.optimize import brentq
    out=[]
    def ev(k): return np.linalg.eigvalsh(s[:,None]*s[None]*np.exp(-k*D)/(2*k))[::-1]
    e0=ev(1e-6)
    for i in range(len(a)):
        if e0[i]>1:
            k=brentq(lambda k:ev(k)[i]-1,1e-6,a.sum()/2+1e-6,xtol=1e-14)
            w,V=np.linalg.eigh(s[:,None]*s[None]*np.exp(-k*D)/(2*k)); out.append((k,s*V[:,::-1][:,i]))
    return out,D
def JSPhi(a,t,xs,src=-1.):
    st,D=states(a,t);t=np.asarray(t,float);xs=np.asarray(xs,float)
    J=S=0;Phi=np.zeros(len(xs))
    a=np.asarray(a,float)
    # Phi via central finite diff in k of residue: Phi=sum d/dk[(k-kn)^2 2k g^2]
    info=[]
    for k0,w in st:
        g=np.exp(-k0*(t-src))/(2*k0); n=w@((1+k0*D)*np.exp(-k0*D)/(4*k0**3))@w
        c2=(g@w)**2/n; J+=c2;S+=(1-2*k0)*c2;info.append((k0,c2))
    if len(xs):
        for i,(k0,w) in enumerate(st):
            gap=min([k0]+[abs(k0-k) for k,_ in st if k!=k0]); r=0.4*gap
            M=16; th=2*np.pi*(np.arange(M)+.5)/M; z=k0+r*np.exp(1j*th)
            for zz in z:
                Gt=np.exp(-zz*D)/(2*zz); gs=np.exp(-zz*(t-src))/(2*zz); 
                X=np.linalg.solve(np.eye(len(a))-Gt*a[None,:],gs)  # G(src,t_i)
                gx=np.exp(-zz*abs(xs-src))/(2*zz)+(np.exp(-zz*abs(xs[:,None]-t[None]))/(2*zz))@(a*X)
                Phi+=np.real(2*zz*gx**2*(zz-k0))/M
    return J,S,Phi,info
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.4.1
````

### TOOL CALL Bash  2026-12-31T09:59:03

````
command:
cd /WORK; which -a python3; for p in /usr/bin/python3 python3 /TOOLS/python3; do $p -I -c "import sys;print(sys.executable,sys.version[:7])
for m in('numpy','scipy','sympy','mpmath'):
  try: print(m,__import__(m).__version__)
  except Exception as e: print(m,'NO')" | tr '\n' ' '; echo; done
python3 -I wk/tt.py

description:
Check which Python has mpmath, then rerun the construction test
````

### TOOL RESULT  2026-12-31T09:59:04

````
/PYTHON/bin/python3
/usr/bin/python3
/bin/python3
/usr/bin/python3 3.10.12 numpy NO scipy NO sympy NO mpmath NO 
/PYTHON/bin/python3 3.12.9  numpy 2.3.4 scipy 1.16.3 sympy 1.14.0 mpmath 1.4.1 
/TOOLS/python3 3.12.9  numpy 2.5.5 scipy 1.18.1 sympy NO mpmath NO 
1 3 K0 3 mass/m 0.001 I/(1+I)*m^g 0.5 mono True lmax 0.0 h1 1.0
1 5 K0 4 mass/m 1.0e-5 I/(1+I)*m^g 0.5 mono True lmax 0.0 h1 1.0
1 10 K0 4 mass/m 1.0e-10 I/(1+I)*m^g 0.5 mono True lmax 0.0 h1 1.0
1 30 K0 5 mass/m 1.0e-30 I/(1+I)*m^g 0.5 mono True lmax 0.0 h1 1.0
1 100 K0 6 mass/m 1.0e-100 I/(1+I)*m^g 0.5 mono True lmax 0.0 h1 1.0
2 3 K0 3 mass/m 0.1837 I/(1+I)*m^g 7.0673 mono True lmax 0.0335 h1 1.0
2 5 K0 4 mass/m 0.1286 I/(1+I)*m^g 7.7274 mono True lmax 0.00155 h1 1.0
2 10 K0 4 mass/m 0.1157 I/(1+I)*m^g 7.8126 mono True lmax 7.21e-7 h1 1.0
2 30 K0 5 mass/m 0.1154 I/(1+I)*m^g 7.8139 mono True lmax 3.35e-20 h1 1.0
2 100 K0 6 mass/m 0.1154 I/(1+I)*m^g 6.6976 mono True lmax 7.21e-67 h1 1.0
3 3 K0 3 mass/m 0.3643 I/(1+I)*m^g 19.572 mono True lmax 0.0422 h1 1.0
3 5 K0 4 mass/m 0.2576 I/(1+I)*m^g 20.766 mono True lmax 0.00196 h1 1.0
3 10 K0 4 mass/m 0.192 I/(1+I)*m^g 21.266 mono True lmax 9.09e-7 h1 1.0
3 30 K0 5 mass/m 0.1732 I/(1+I)*m^g 21.473 mono True lmax 4.22e-20 h1 1.0
3 100 K0 6 mass/m 0.1731 I/(1+I)*m^g 17.18 mono True lmax 9.09e-67 h1 1.0
4 5 K0 4 mass/m 0.3765 I/(1+I)*m^g 31.97 mono True lmax 0.00247 h1 1.0
4 10 K0 4 mass/m 0.2878 I/(1+I)*m^g 32.596 mono True lmax 1.15e-6 h1 1.0
4 30 K0 5 mass/m 0.2142 I/(1+I)*m^g 33.448 mono True lmax 5.32e-20 h1 1.0
4 100 K0 6 mass/m 0.202 I/(1+I)*m^g 26.061 mono True lmax 1.15e-66 h1 1.0
5 30 K0 5 mass/m 0.2844 I/(1+I)*m^g 39.598 mono True lmax 6.7e-20 h1 1.0
5 100 K0 6 mass/m 0.224 I/(1+I)*m^g 30.986 mono True lmax 1.44e-66 h1 1.0
````

### TOOL CALL Bash  2026-12-31T10:00:38

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## [10:35] THEOREM B (any budget, any window [0,R]): maximizer a with finitely many bound states and S=sum(1-2k_n)c_n^2>0 has finite support.
 Proof: J_0 = contribution of states of a (contour), J>=J_0 near a (threshold states only add). Phi=lam=max on supp, S<=lam*|a|, Phi->0 so supp bounded.
 Accumulation point p: I one-sided interval at p, collapse a|_I onto ONE SUPPORT POINT p' in I. First order exactly 0. Second = int Phi N^2 + O((int|N|)^2), higher <= C eps int N^2. >0, contradiction.
 Open at theta=1: S>0 and finitely many states for a maximizer.
E
cat > wk/tB.py <<'E'
import sys,numpy as np
sys.path.insert(0,sys.argv[1]+'/wk')
from critlib import states,JSPhi
rng=np.random.default_rng(5)
# second variation test at the 2-atom-like designs: replace cluster of small atoms near p by one at p'
def J(a,t): return JSPhi(a,t,[])[0]
for r in (0.1,0.05,0.025):
    out=[]
    for tr in range(3):
        base=np.array([1.2,2.5]);bt=np.array([0.,1.6]); n=5
        p=0.7+tr*.3; pos=p+r*np.sort(rng.random(n)); w=r*rng.random(n)*.2
        pp=pos[2]
        a=np.r_[base,w];t=np.r_[bt,pos]
        b=np.r_[base,w.sum()];tb=np.r_[bt,pp]
        xs=pos
        P=JSPhi(a,t,xs)[2]
        d1=w.sum()*P[2]-w@P
        gr=np.linspace(p,p+r,4001);mid=(gr[1:]+gr[:-1])/2
        N=np.array([ (w.sum()if x>=pp else 0)-w[pos<=x].sum() for x in mid]);dx=gr[1]-gr[0]
        Ph=JSPhi(a,t,[p+r/2])[2][0]
        d=J(b,tb)-J(a,t)
        out.append((d-d1)/(Ph*(N**2).sum()*dx))
    print(r,np.round(out,4))
E
python3 -I wk/tB.py $PWD
cat > wk/tA.py <<'E'
import sys,numpy as np
sys.path.insert(0,sys.argv[1]+'/wk')
from critlib import states
rng=np.random.default_rng(7);w1=[0]*6;cnt=0
for tr in range(1500):
    K=rng.integers(1,6);m=10**rng.uniform(0,2.5)
    a=rng.dirichlet(np.ones(K)*.7)*m+1e-9;t=np.r_[0,np.cumsum(10**rng.uniform(-2,1,K-1))]
    if rng.random()<.3:t=t+10**rng.uniform(-3,0)
    st,D=states(a,t)
    if not st: continue
    ks=np.array([s[0] for s in st]);C=[]
    for k,w in st:
        n=w@((1+k*D)*np.exp(-k*D)/(4*k**3))@w; C.append(w/np.sqrt(n))
    C=np.array(C)
    psi=lambda x:np.array([(np.exp(-k*abs(np.asarray(x)[:,None]-t[None]))/(2*k))@c for k,c in zip(ks,C)])
    p0=psi(np.array([0.]))[:,0];A=p0**2;eJ=np.e*(A*np.exp(-2*ks)).sum();eps=1-eJ
    pn=A/(ks+.5)**2;g=1-(ks+.5)**2*np.exp(1-2*ks)
    w1[0]=max(w1[0],abs(eps-(1-pn.sum()+(pn*g).sum())))
    eta=np.sqrt(6*eps);lo=ks<=1;co=(p0/(ks+.5))*lo
    y2=1-(pn[lo]).sum();z2=(pn*(ks**2-.25)**2)[lo].sum()
    w1[1]=max(w1[1],y2/eta**2,z2/eta**2)
    w1[2]=max(w1[2],abs(co@p0-1)/eta/1.8,abs(co@(ks*p0)-.5)/eta/2.01)
    G=[0]
    ed=np.r_[t,t[-1]+20]
    for i in range(K-1,-1,-1):
        x=np.linspace(ed[i],ed[i+1],400);u=abs(co@psi(x)).max();H=max(u,G[-1])
        w1[3]=max(w1[3],H**3/(G[-1]**3+3*m*G[-1]*eta**2+14.2*eta**3));G.append(H)
    gm=1-3.**(1-K);w1[4]=max(w1[4],1/289*m**-gm/eps);cnt+=1
    for j in range(K):
        e=(1-3.**-j)/2; w1[5]=max(w1[5],G[j+1]/(5.13*m**e*eta))
print(cnt,'identity err',w1[0],'ratios to bounds (<=1):',np.round(w1[1:],4))
E
python3 -I wk/tA.py $PWD

description:
Numerically test the second variation formula and every step of the lower bound
````

### TOOL RESULT  2026-12-31T10:00:39

````
Thu Dec 31 10:00:38 UTC 2026
0.1 [1.0264 1.0248 0.6342]
0.05 [1.0921 1.0035 0.9237]
0.025 [1.1755 1.0119 1.0047]
1500 identity err 2.220446049250313e-16 ratios to bounds (<=1): [0.2977 0.3031 0.0443 0.0069 0.0666]
````

### TOOL CALL Bash  2026-12-31T10:01:45

````
command:
cd /WORK; cat > wk/zz.py <<'E'
import numpy as np
# zigzag: phi_0=+-1 at atoms t_n (geometric gaps l_n=q^n), a_n=2/l_{n-1}+2/l_n ; low-energy r on k=i s (s>0 => E>0, use k=-i s)
def run(q,first=None,rho_extra=0.,N=None):
    N=int(min(4000,np.ceil(np.log(1e14)/np.log(q)))); l=q**np.arange(N); t=np.r_[0,np.cumsum(l)]
    a=np.r_[2/l[0],2/l[:-1]+2/l[1:],2/l[-1]]
    per=np.log(q); s0=1e-6
    u=np.linspace(0,1,400,endpoint=False); s=s0*np.exp(-u*per); k=-1j*s
    M=-k.copy()  # psi'/psi at right end
    def back(M,L):  # psi at x-L from log-derivative at x
        th=k*L; c=np.cosh(th);sh=np.sinh(th)
        # psi(x-L)=c - M sh/k ; psi'(x-L)=-k sh + M c
        return (M*c-k*sh)/(c-M*sh/k)
    for n in range(N,-1,-1):
        M=M+a[n]      # psi'(t-) = psi'(t+)+a psi
        if n>0: M=back(M,l[n-1])
    r=(k+M)/(k-M); z=1+r
    return z
for q in (1.05,1.1,1.2,1.5,2,3,5,10,30,100,1000):
    z=run(q)
    print(q,'max|r|',round(abs(z-1).max(),4),'mean z',np.round(z.mean(),4),'mean z^2',np.round((z**2).mean(),4),'min Re z^2',round((z**2).real.min(),3))
E
python3 -I wk/zz.py

description:
Compute the scale-averaged second difference for zigzag tails
````

### TOOL RESULT  2026-12-31T10:01:45

````
1.05 max|r| 1.0 mean z (1.4996+0.8662j) mean z^2 (1.4986+2.5981j) min Re z^2 1.499
1.1 max|r| 1.0 mean z (1.4986+0.8668j) mean z^2 (1.4945+2.5981j) min Re z^2 1.495
1.2 max|r| 1.0 mean z (1.4949+0.8689j) mean z^2 (1.4797+2.598j) min Re z^2 1.48
1.5 max|r| 0.9996 mean z (1.4717+0.8802j) mean z^2 (1.391+2.5907j) min Re z^2 1.383
2 max|r| 0.9922 mean z (1.4056+0.889j) mean z^2 (1.1855+2.4992j) min Re z^2 1.13
3 max|r| 0.9548 mean z (1.2857+0.8515j) mean z^2 (0.9281+2.1894j) min Re z^2 0.721
5 max|r| 0.8737 mean z (1.1659+0.7509j) mean z^2 (0.7958+1.7514j) min Re z^2 0.401
10 max|r| 0.7801 mean z (1.0769+0.6085j) mean z^2 (0.7868+1.3143j) min Re z^2 0.271
30 max|r| 0.6999 mean z (1.0239+0.446j) mean z^2 (0.836+0.9191j) min Re z^2 0.279
100 max|r| 0.6704 mean z (1.007+0.3377j) mean z^2 (0.8759+0.6855j) min Re z^2 0.288
1000 max|r| 0.6586 mean z (1.0008+0.2272j) mean z^2 (0.9168+0.4586j) min Re z^2 0.294
````

### TOOL CALL Bash  2026-12-31T10:06:56

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## [11:00] Infinite-state case, ideas (not proved, not used in out/)
 - Rank-one identity: Lambda = iint_{E<0<E'} dmu dmu/(E'-E) = (2/pi) int p(y)n(y)dy must be finite at a maximizer (C(m+s)<=(1+s/m)C(m)).
 - Each scale with sqrt(y) n(y)>=c should add a fixed amount to Lambda. Missing: J(a)-J(a_R)=o(eta(R)) if sqrt(y)n(y)->0 (sum over scales).
 - Flat zigzag tails (ratio 1.05 to 1000): mean Re z^2 = 0.79 to 1.50 > 0, mean Im z^2 > 0, so they are excluded numerically.
 - Even then theta=1 needs S>0, i.e. C(m=3) < 0.2424 over ALL measures (numerics 0.2353). No method with 3 percent accuracy. Decision: partial result, Theorems A and B.
E
cat > out/proof.md <<'E'
# Trapping a distant impulse with at most K lighter masses: the rate law for budget θ/L

## 0. Setting, results, and what stays open

The question fixes the total deficit at $1/L$. We study the same chain with total deficit at most $\theta/L$, where $\theta>0$ is fixed and $L\to\infty$. The question is the case $\theta=1$. Rescaling lengths shows that this is the same as keeping the budget $1/L$ and putting the source at distance about $\theta L$.

Write $B_L(\theta)$ and $B_{L,K}(\theta)$ for the suprema with this budget. Put $m=4\theta$.

**Continuum problem.** For a nonnegative Borel measure $a$ on $[0,\infty)$ of finite mass $|a|$ let $H_a=-d^2/dx^2-a$ on $L^2(\mathbb R)$, defined by the form $\int|u'|^2-\int|u|^2da$ on $H^1(\mathbb R)$. Let $-k_n^2$ with $k_n>0$ be its negative eigenvalues and $\psi_n$ real orthonormal eigenfunctions. Define
$$J(a)=\sum_n\psi_n(-1)^2,\qquad C(m)=\max_{|a|\le m}J(a),\qquad C_K(m)=\max_{|a|\le m,\ |\mathrm{supp}\,a|\le K}J(a).$$

**Lemma 0 (reduction).** For every $\theta>0$ and $K\ge1$ we have $L\,B_L(\theta)\to C(4\theta)$ and $L\,B_{L,K}(\theta)\to C_K(4\theta)$. Both maxima exist, $J$ is continuous for vague convergence on $\{|a|\le m\}$, and $C_K(m)\uparrow C(m)$ as $K\to\infty$.

For $\theta=1$ this is formula (1) of the proposers' note (Zhang and Cui). Section 1 repeats their argument with the constants for general $\theta$.

**Theorem A (rate law).** Put $\gamma_K=1-3^{1-K}$. For all real $m\ge1$ and all integers $K\ge1$
$$\frac{1}{289}\,m^{-\gamma_K}\ \le\ 1-e\,C_K(m)\ \le\ 160\,m^{-\gamma_K},\qquad \frac{1}{214\,m}\ \le\ 1-e\,C(m)\ \le\ \frac{160}{m}.$$

So the deficit from the ideal value $1/e$ has order $1,\ m^{-2/3},\ m^{-8/9},\ m^{-26/27},\dots$ for $K=1,2,3,4,\dots$ and order $m^{-1}$ without a limit on $K$.

**Corollary A.** Let $\theta>1/4$. If $\lim_L B_{L,K}(\theta)/B_L(\theta)=1$, then $3^{K-1}\ge\ln(4\theta)/10.75$. In particular no fixed $K$ works for all budgets $\theta/L$. Conversely $K\ge 2+\log_3\ln(4\theta)$ with $4\theta\ge160$ masses reach the optimal order, that is $1-eC_K\le160e/(4\theta)$.

**Theorem B (criterion at a given budget).** Let $m>0$ and let $a$ be a maximizer of $J$ on $\{|a|\le m\}$. Assume that $H_a$ has finitely many negative eigenvalues and that
$$S(a)=\sum_n(1-2k_n)\psi_n(-1)^2>0 .$$
Then $a$ has finite support. So if one maximizer for $m=4$ has these two properties, the answer to the question is yes. The same holds for the problem restricted to measures on a window $[0,R]$, where the number of negative eigenvalues is always finite.

**What stays open.** The question itself, which is the case $\theta=1$. We do not prove that a maximizer for $m=4$ has finitely many negative eigenvalues, and we do not prove $S>0$ there. Theorem A does not decide any single budget with $\theta$ of order one.

## 1. Proof of Lemma 0

The proof follows sections 2 of the proposers' note. Put $h=1/L$ and let $h\theta\le1/2$. After multiplication by $(-1)^j$ the modes above the band are the negative spectrum of $A_h=h^{-2}M^{-1}(D-4\,\mathrm{diag}(d_j))$ in the inner product weighted by $M=\mathrm{diag}(1-d_j)$. Here $D$ is the matrix with 2 on the diagonal and $-1$ next to it.

*Lower bound of the spectrum.* On the lattice $\|u\|_\infty^2\le\|u\|_2\|\nabla u\|_2$. So $\|\nabla u\|^2-4\sum d_j|u_j|^2\ge\|\nabla u\|^2-4\theta h\|u\|\|\nabla u\|\ge-4\theta^2h^2\|u\|^2$. Since $M\ge1/2$, the operator $A_h$ is bounded below by $-8\theta^2$. In the same way $H_a\ge-m^2/4$.

*Resolvents.* Let $\mu_h=\sum_j(4d_j/h)\delta_{hj}$ converge vaguely to $a$. Fix $s>s_0:=4\theta+3\theta+1$. The resolvent of $A_h$ at the source, $R_h(s)=h^{-1}\langle e_{-L},(A_h+s^2)^{-1}e_{-L}\rangle_M$, solves an equation with the free operator $h^{-2}D+s^2$ and the subtracted diagonal $(4+h^2s^2)d_j/h^2$. The free inverse has entries $h\,g_{h,s}(h(i-j))$ with
$$g_{h,s}(x)=\frac{\exp(-2\,\mathrm{arsinh}(hs/2)|x|/h)}{2s\sqrt{1+h^2s^2/4}}\le\frac1{2s}.$$
Iteration gives a series whose $n$-th term is an integral of a product of $n+1$ factors $g_{h,s}$ against $n$ copies of $(1+h^2s^2/4)\mu_h$. One step has norm at most $(1+h^2s^2/4)\,4\theta/(2s)<1/2$ for small $h$, because $s>7\theta$. Each term converges to the term with $g_s(x)=e^{-s|x|}/(2s)$ and $a$. The path starts and ends at $-1$, so the integrand is small uniformly when a variable is large, and vague convergence suffices. The geometric bound allows the limit under the sum. The limit is the resolvent kernel of $H_a$ at $(-1,-1)$. The same argument applies to $a_j\to a$ in the continuum.

*Projection.* The values $R_h(s)$ for $s>s_0$ are the integrals of $(\lambda+s_0^2)/(\lambda+s^2)$ against the finite spectral measure $\rho_h$ of the vector $h^{-1/2}(A_h+s_0^2)^{-1/2}e_{-L}$. By partial fractions and the Stone–Weierstrass theorem $\rho_h$ converges weakly on the one-point compactification of $[-8\theta^2-m^2/4,\infty)$ to the spectral measure $\rho$ of $H_a$ for the vector $(H_a+s_0^2)^{-1/2}\delta_{-1}$. The function $(\lambda+s_0^2)\mathbf 1_{\lambda<0}$ is bounded there and is continuous except at $\lambda=0$. The point $0$ is not an eigenvalue of $H_a$. Indeed a square integrable solution of $u''=0$ on $x<0$ vanishes there, so $u(0)=u'(0-)=0$, and the integral equation $u(x)=-\int_{[0,x)}(x-y)u(y)da(y)$ forces $u=0$ by Gronwall's lemma. So $\rho(\{0\})=0$ and $L\,F_L(d)\to J(a)$. The same argument shows that $J$ is vaguely continuous. It also shows this for every functional
$$J_f(a)=\sum_nf(k_n)\psi_n(-1)^2\quad\text{with } f \text{ continuous on }[0,\infty).\tag{1.1}$$

*Maxima.* The set $\{|a|\le m\}$ is vaguely compact, and the subset with at most $K$ support points is closed. So the maxima exist. Rounding positions of a truncated measure to the grid $h\mathbb Z$ gives admissible lattice designs that converge vaguely to it, with no more support points. A finite or countable approximation of a general measure is also vaguely convergent, so finite atomic measures are dense. Vague limits of nearly optimal designs give the upper bounds. This proves Lemma 0. $\square$

## 2. An identity for the deficit

Let $b(x)=e^{x/2}$ for $x<0$ and $b(x)=0$ for $x>0$. Then $\|b\|=1$. Let $P$ be the projection on the negative subspace of $H_a$. For $x<0$ we have $\psi_n(x)=\psi_n(0)e^{k_nx}$. Put $A_n=\psi_n(0)^2$. Then
$$\langle b,\psi_n\rangle=\frac{\psi_n(0)}{k_n+1/2},\quad p_n:=\langle b,\psi_n\rangle^2=\frac{A_n}{(k_n+1/2)^2},\quad \sum_np_n=\|Pb\|^2\le1.$$
Put $g(k)=1-(k+\tfrac12)^2e^{1-2k}$. Then $e\,\psi_n(-1)^2=eA_ne^{-2k_n}=p_n(1-g(k_n))$. So $\varepsilon:=1-eJ(a)$ satisfies
$$\varepsilon=\|b-Pb\|^2+\sum_np_n\,g(k_n).\tag{2.1}$$

**Lemma 1.** (i) $g\ge0$. (ii) $g(k)\ge1/6$ for $k\ge1$. (iii) $(k^2-\frac14)^2\le6\,g(k)$ for $0<k\le1$.

*Proof.* Put $s=k-1/2$. Then $g=1-e^{2(\ln(1+s)-s)}$, and $\ln(1+s)\le s$ gives (i). The function $\ln(1+s)-s$ decreases for $s>0$, so $g(k)\ge g(1)=1-\frac94e^{-1}>0.172>1/6$ for $k\ge1$. For (iii) note $(k^2-\frac14)^2=s^2(1+s)^2$. If $-1/2<s\le0$, then $\ln(1+s)-s\le-s^2/2$. So $g\ge1-e^{-s^2}\ge s^2(1-s^2/2)\ge\frac78s^2$, while the left side is at most $s^2\le6\cdot\frac78s^2$. If $0\le s\le1/2$, then $\ln(1+s)-s\le-s^2/2+s^3/3\le-s^2/3$. So $g\ge1-e^{-2s^2/3}\ge\frac23s^2(1-\frac{s^2}3)\ge\frac{11}{18}s^2$. The left side is at most $\frac94s^2\le6\cdot\frac{11}{18}s^2$. $\square$

## 3. Lower bound for the deficit

Let $|a|\le m$ with $m\ge1$. Let $\varepsilon=1-eJ(a)$ and
$$\eta=\sqrt{6\varepsilon},\qquad u=\sum_{k_n\le1}\langle b,\psi_n\rangle\psi_n,\qquad w=-H_au=\sum_{k_n\le1}k_n^2\langle b,\psi_n\rangle\psi_n,\qquad z=w-u/4 .$$
By (2.1) and Lemma 1,
$$\|b-u\|^2=\|b-Pb\|^2+\sum_{k_n>1}p_n\le6\varepsilon=\eta^2,\qquad \|z\|^2=\sum_{k_n\le1}p_n(k_n^2-\tfrac14)^2\le6\varepsilon=\eta^2.$$
The function $u\in H^1(\mathbb R)$ is continuous and solves, in the sense of distributions,
$$u''=-a\,u+\tfrac14u+z.\tag{3.1}$$
On $x>0$ we have $b=0$, so $\int_0^\infty u^2\le\eta^2$.

**Lemma 2 (values at 0).** $|u(0)-1|\le1.8\,\eta$ and $|u'(0-)-\frac12|\le2.01\,\eta$.

*Proof.* On $x<0$ the function $y=u-b$ satisfies $y''=y/4+z$. So $\|y\|\le\eta$ and $\|y''\|\le\frac54\eta$ in $L^2(-\infty,0)$. For $f\in H^2(0,\infty)$ expansion of $\int_0^\infty(f+f'+f'')^2\ge0$ gives $\|f'\|^2\le\|f\|^2+\|f''\|^2$. By reflection $\|y'\|^2\le(1+\frac{25}{16})\eta^2$, so $\|y'\|\le1.601\,\eta$. Then $y(0)^2\le2\|y\|\|y'\|\le3.202\,\eta^2$ and $y'(0-)^2\le2\|y'\|\|y''\|\le4.0025\,\eta^2$. $\square$

**Lemma 3 (slopes).** Let $x\ge0$ and let $M\ge0$ be such that $|u|\le M$ holds $a$-almost everywhere on $(x,x+1]$. Then $|u'(x+)|\le mM+4.72\,\eta$.

*Proof.* Let $\varphi(s)=6s(1-s)$ on $[0,1]$. Then $\int\varphi=1$ and $\int\varphi'^2=12$. For $y\in(x,x+1)$ formula (3.1) gives $u'(x+)=u'(y+)+\int_{(x,y]}u\,da-\int_x^y(\frac u4+z)$. The last integral is at most $\frac54\eta$ in absolute value by Cauchy–Schwarz. The middle one is at most $mM$. Multiply by $\varphi(y-x)$ and integrate over $y$. Since $\varphi$ vanishes at both ends, $|\int\varphi(y-x)u'(y)dy|=|\int\varphi'(y-x)u(y)dy|\le\sqrt{12}\,\eta\le3.465\,\eta$. The sum is at most $mM+4.715\,\eta$. $\square$

**Lemma 4 (gap lemma).** Let $0\le\alpha<\beta\le\infty$ with $a((\alpha,\beta))=0$. Let $M=\sup_{y\ge\beta}|u(y)|$, with $M=0$ if $\beta=\infty$. Then
$$|u(\alpha)|^3\le M^3+3mM\eta^2+14.2\,\eta^3.$$

*Proof.* Let $h=|u(\alpha)|$ and suppose $h>M$. Put $\Lambda=mM+4.72\eta$. For $x\in[\alpha,\beta)$ all mass in $(x,x+1]$ lies in $[\beta,\infty)$, so $|u'(x+)|\le\Lambda$ by Lemma 3. If $\Lambda=0$, then $u$ is constant on $(\alpha,\beta)$ and equals $h$. This contradicts $|u(\beta)|\le M$, or $u\in L^2$ if $\beta=\infty$. Let $\Lambda>0$. Then $|u(x)|\ge h-\Lambda(x-\alpha)$ on $[\alpha,\beta)$. If $\beta-\alpha<(h-M)/\Lambda$, then $|u(\beta)|>M$, which is impossible. So the interval has length at least $(h-M)/\Lambda$ and
$$\eta^2\ge\int_0^{(h-M)/\Lambda}(h-\Lambda s)^2ds=\frac{h^3-M^3}{3\Lambda}.$$
Finally $3\Lambda\eta^2=3mM\eta^2+14.16\,\eta^3$. $\square$

**Lemma 5 (global cap).** $N:=\sup_{x\ge0}|u(x)|\le(\sqrt{3m}+2.43)\,\eta\le4.17\sqrt m\,\eta$.

*Proof.* $N$ is attained at some $x_0$, because $u\to0$ at infinity. By Lemma 3 with $M=N$ all slopes on $x\ge x_0$ are at most $\Lambda=mN+4.72\eta$. So $|u|\ge N-\Lambda(x-x_0)$ on a length $N/\Lambda$, and $N^3\le3\Lambda\eta^2\le3mN\eta^2+14.2\eta^3$. If $\eta=0$ then $N=0$. Otherwise put $N=n\eta$, $p=\sqrt{3m}$, $q=2.43$. Then $n^3\le3mn+14.2$. For $n\geq p+q$ the function $n^3-3mn$ is increasing and at $n=p+q$ it equals $2p^2q+3pq^2+q^3>q^3>14.2$. So $n<p+q$. Since $m\ge1$, $p+q\le(\sqrt3+2.43)\sqrt m\le4.17\sqrt m$. $\square$

**Lower bound without a limit on K.** By Lemmas 2 and 5, $1-1.8\eta\le|u(0)|\le N\le4.17\sqrt m\,\eta$. So $1\le5.97\sqrt m\,\eta$ and $\varepsilon=\eta^2/6\ge1/(6\cdot5.97^2m)\ge1/(214\,m)$.

**Lower bound for K support points.** Let $a$ have support points $t_1<\dots<t_{K'}$ with $1\le K'\le K$. (If $a=0$ then $\varepsilon=1$ and the claim holds.) Adding points of zero mass to the right of $t_{K'}$ we may take $K'=K$. The argument below uses only that $a$ has no mass in the open gaps. Suppose first $\eta<0.15$. Put $G_i=\sup_{y\ge t_i}|u(y)|$ and $e_j=(1-3^{-j})/2$. So $e_0=0$ and $e_{j+1}=(1+e_j)/3$.

*Step 1. $G_1\ge1-1.8\eta$.* If $t_1=0$ this is Lemma 2. Let $t_1>0$. On $(0,t_1)$ there is no mass, so for $0<x\le\min(1,t_1)$ Lemma 2 and Cauchy–Schwarz give $u'(x)\ge\frac12-2.01\eta-\frac54\eta>0$. So $u$ increases there from $u(0)\ge1-1.8\eta$. If $t_1\le1$, then $G_1\ge u(t_1)\ge1-1.8\eta$. If $t_1>1$, then $\int_0^1u^2\ge(1-0.27)^2>0.15^2>\eta^2$, which is impossible.

*Step 2. Recursion.* Put $x_j=G_{K-j}/\eta$ for $0\le j\le K-1$. ($\eta=0$ is impossible, since then $u=0$ on $x>0$ and $u(0)=1$.) Apply Lemma 4 to each $\alpha\in[t_i,t_{i+1})$ with $\beta=t_{i+1}$, where $t_{K+1}=\infty$. This gives
$$x_0^3\le14.2,\qquad x_{j+1}^3\le x_j^3+3m\,x_j+14.2 .$$
Let $Y_j=\max(x_j,2.43)$. Then $Y_0=2.43$ because $2.43^3>14.2$. By Lemma 5, $Y_j\le4.17\sqrt m$. So $x_j^3\le17.4\,m\,Y_j$. Also $14.2\le5.85\,Y_j\le5.85\,mY_j$. Hence $x_{j+1}^3\le26.3\,m\,Y_j$. The number $(26.3\,mY_j)^{1/3}\ge(26.3\cdot2.43)^{1/3}>2.43$, so $Y_{j+1}\le(26.3\,m\,Y_j)^{1/3}$. By induction
$$Y_j\le(26.3\,m)^{e_j}\,2.43^{3^{-j}}\le5.13\,m^{e_j},$$
since $26.3^{(1-t)/2}2.43^t\le\max(\sqrt{26.3},2.43)\le5.13$ for $t=3^{-j}\in(0,1]$.

*Step 3.* With $j=K-1$ we get $1-1.8\eta\le5.13\,m^{e_{K-1}}\eta$. So $\eta\ge1/(6.93\,m^{e_{K-1}})$. If $\eta\ge0.15$ this holds too, because $1/6.93<0.145$. Since $2e_{K-1}=\gamma_K$,
$$\varepsilon=\eta^2/6\ge\frac{m^{-\gamma_K}}{6\cdot6.93^2}\ge\frac{m^{-\gamma_K}}{289}.$$
This proves the lower bounds in Theorem A. $\square$

## 4. Upper bound for the deficit: explicit designs

**Lemma 6.** Let $1=h_1\ge h_2\ge\dots\ge h_K>0$ and $\ell_1,\dots,\ell_{K-1}\in(0,1]$. There is a design with $K$ atoms, the first one at $0$, with
$$|a|\le1+\frac{13}3\sum_{i<K}\frac{h_i}{h_{i+1}\ell_i},\qquad1-eJ(a)\le\frac23\sum_{i<K}h_i^2\ell_i+h_K^2 .$$

*Proof.* Put $t_1=0$ and $t_{i+1}=t_i+\ell_i$. Let $u=e^{x/2}$ for $x\le0$. On $[t_i,t_{i+1}]$ let $(-1)^{i-1}u$ be the solution of $v''=v/4$ with $v(t_i)=h_i$ and $v(t_{i+1})=-h_{i+1}$. For $x\ge t_K$ let $u=(-1)^{K-1}h_Ke^{-(x-t_K)/2}$. On the $i$-th interval, with $\xi=x-t_i$ and $\ell=\ell_i$,
$$v=\frac{h_i\sinh((\ell-\xi)/2)-h_{i+1}\sinh(\xi/2)}{\sinh(\ell/2)}.$$
This decreases. The absolute slopes at the left and the right end are
$$\sigma_i=\frac{h_i\cosh(\ell/2)+h_{i+1}}{2\sinh(\ell/2)},\qquad\pi_i=\frac{h_i+h_{i+1}\cosh(\ell/2)}{2\sinh(\ell/2)} .$$
Both are at most $(h_i+h_{i+1})\frac12\coth(\ell/2)\le(h_i+h_{i+1})(\frac1\ell+\frac\ell{12})\le\frac{13}{12}\frac{h_i+h_{i+1}}\ell\le\frac{13}6\frac{h_i}\ell$. We used $\coth y\le1/y+y/3$. The function $u$ is an eigenfunction of $H_a$ at $-1/4$ for $a=\sum a_i\delta_{t_i}$ with $a_i=-(u'(t_i+)-u'(t_i-))/u(t_i)$. This gives $a_1=\frac12+\sigma_1$, $a_i=(\pi_{i-1}+\sigma_i)/h_i$ for $1<i<K$, and $a_K=\pi_{K-1}/h_K+\frac12$. (For $K=1$ it gives $a_1=1$.) All are positive. Since $1/h_i+1/h_{i+1}\le2/h_{i+1}$, the mass bound follows. By convexity of $\sinh$ on $[0,\infty)$, $\sinh((\ell-\xi)/2)\le(1-\xi/\ell)\sinh(\ell/2)$. So $v^2\le h_i^2(1-\xi/\ell)^2+h_{i+1}^2(\xi/\ell)^2$ and the integral over the interval is at most $(h_i^2+h_{i+1}^2)\ell/3\le\frac23h_i^2\ell$. The last piece has $\int u^2=h_K^2$. Let $I=\int_0^\infty u^2$. The normalized function has $\psi(-1)^2=e^{-1}/(1+I)$, and the other states contribute nonnegative terms. So $1-eJ(a)\le I/(1+I)\le I$. $\square$

**Choice of the heights.** Let $m\ge160$ and $m'=\frac3{13}(m-1)$. Let $K_0$ be the least integer with $3^{K_0-1}\ge\ln m$, and let $K\le K_0$. We count heights from the end, $H_j=h_{K-j}$. For $0\le j\le K-2$ put $n=K-1-j$ and
$$H_0=\sqrt D,\qquad H_{j+1}^3=D\,m'\,4^{-n}H_j,\qquad \text{length of the interval between }H_{j+1}\text{ and }H_j:\ \ell=\frac{D\,2^{-n}}{H_{j+1}^2}.$$
Solving the recursion gives $H_{K-1}=D^{1/2}m'^{\,e_{K-1}}\prod_{n=1}^{K-1}4^{-n3^{-n}}$. We fix $D$ by $H_{K-1}=1$. Since $\sum_{n\ge1}n3^{-n}=3/4$,
$$D\le4^{3/2}m'^{-\gamma_K}=8\,m'^{-\gamma_K}.$$

*Admissibility.* We claim $H_j^2\le Dm'4^{-n}$ with $n=K-1-j$. For $j=0$ this says $4^{K-1}\le m'$. It holds because $K-1\le K_0-1<1+\log_3\ln m$, so $4^{K-1}<4(\ln m)^{\log_34}$, and this is at most $\frac3{13}(m-1)$ for $m\ge160$. (At $m=160$ the two sides are below $31.1$ and above $36.6$. The derivative of the left side is $4\log_34\,(\ln m)^{\log_34-1}/m$. It decreases for $m\geq160$ and is below $0.05$, and the right side has slope $3/13$.) If the claim holds for $j$, then $H_{j+1}^3=Dm'4^{-n}H_j\le(Dm'4^{-n})^{3/2}$. So $H_{j+1}^2\le Dm'4^{-n}\le Dm'4^{-(n-1)}$, which is the claim for $j+1$. The claim for $j$ also gives $H_{j+1}^3\ge H_j^3$. So the heights are ordered as Lemma 6 needs, and $H_{j+1}\ge\sqrt D$ gives $\ell\le2^{-n}\le1/2$.

*Mass and deficit.* We have $\frac{H_{j+1}}{H_j\ell}=\frac{H_{j+1}^3}{H_jD2^{-n}}=m'2^{-n}$. So the mass is at most $1+\frac{13}3m'\sum_n2^{-n}\le1+\frac{13}3m'=m$. Also $H_{j+1}^2\ell=D2^{-n}$, so
$$1-eJ\le\tfrac23D+D=\tfrac53D\le\tfrac{40}3m'^{-\gamma_K}\le\tfrac{40}3\cdot4.361\,m^{-\gamma_K}\le58.2\,m^{-\gamma_K}.$$
We used $m/m'=\frac{13}3\cdot\frac m{m-1}\le\frac{13}{3}\cdot\frac{160}{159}<4.361$ and $0\le\gamma_K<1$.

*Conclusion.* For $m\ge160$ and $K\le K_0$ the deficit is at most $58.2\,m^{-\gamma_K}$. For $K>K_0$ use the design for $K_0$. Since $m^{3^{1-K_0}}\le e$, its deficit is at most $58.2\,m^{-1}m^{3^{1-K_0}}\le58.2\,e\,m^{-1}\le160\,m^{-1}\le160\,m^{-\gamma_K}$. For $1\le m\le160$ the deficit is at most $1\le160/m\le160\,m^{-\gamma_K}$. The bound $1-eC(m)\le160/m$ follows because $C\ge C_K$ and $\gamma_K\to1$. This proves Theorem A. $\square$

**Proof of Corollary A.** By Lemma 0 the limit equals $C_K(m)/C(m)$. If it is 1, then $m^{-\gamma_K}/289\le1-eC_K(m)=1-eC(m)\le160/m$. So $m^{3^{1-K}}\le46240$ and $3^{1-K}\ln m\le\ln46240<10.75$. For fixed $K$ this fails when $m$ is large. The converse statement is the case $K\ge K_0$ above, because $2+\log_3\ln m\ge K_0$. $\square$

*Remark (strict gains).* The same comparison gives $C_K(m)<C_{K+1}(m)$ as soon as $m^{2\cdot3^{-K}}>46240$.

## 5. Proof of Theorem B

Let $a$ be a maximizer with negative eigenvalues $-k_1^2<\dots<-k_N^2$, $1\le N<\infty$. (All eigenvalues are simple, because an eigenfunction is fixed by its value on $x<0$. $N\ge1$ since $S>0$.) Let $\Gamma\subset\mathbb C$ be a union of small disjoint circles around the $-k_n^2$, with $\mathrm{Re}\,E<0$ on and inside them. Let $G(x,y)=G(x,y;E)$ be the resolvent kernel of $H_a$ and $g(x)=G(-1,x)$. For a measure $b\ge0$ on $[0,\infty)$ for which $\Gamma$ is in the resolvent set of $H_b$ let
$$J_\Gamma(b)=-\frac1{2\pi i}\oint_\Gamma G_b(-1,-1;E)\,dE .$$
This is the sum of $\psi(-1)^2$ over the eigenvalues of $H_b$ inside $\Gamma$. So $J_\Gamma(b)\le J(b)$, and $J_\Gamma(a)=J(a)$. If $|b|\le m$, then
$$J_\Gamma(b)\le J(b)\le J(a)=J_\Gamma(a).\tag{5.1}$$
New eigenvalues from the threshold can only increase $J(b)$, so they do no harm.

**Expansion.** $G$ is bounded on $\Gamma\times\mathbb R^2$, say by $C$. (It is the kernel of a bounded map $H^{-1}\to H^1$, uniformly on $\Gamma$.) Let $\nu=b-a$ be a finite signed measure with $C|\nu|<1/2$. Iteration of the resolvent identity gives
$$J_\Gamma(b)-J_\Gamma(a)=\sum_{j\ge1}D_j,\quad D_j=-\frac1{2\pi i}\oint_\Gamma\int\!\!\cdots\!\!\int g(x_1)G(x_1,x_2)\cdots G(x_{j-1},x_j)g(x_j)\,d\nu(x_1)\cdots d\nu(x_j)\,dE .$$
In particular $D_1=\int\Phi\,d\nu$ with $\Phi(x)=-\frac1{2\pi i}\oint_\Gamma g(x)^2dE$, and $|D_j|\le C'(C|\nu|)^{j}$. The function $\Phi$ is real and continuous. It tends to $0$ at $+\infty$, because $g\in H^1$ depends continuously on $E$ in the compact set $\Gamma$.

**Step 1. First order conditions.** There is $\lambda\ge0$ with $\Phi\le\lambda$ on $[0,\infty)$ and $\Phi=\lambda$ on $\mathrm{supp}\,a$. Let $y\in\mathrm{supp}\,a$, let $B$ be a ball around $y$ and $x\ge0$. For $\tau\in(0,1)$ the measure $a+\tau(a(B)\delta_x-a|_B)$ is admissible. By (5.1) the derivative at $\tau=0$ is at most $0$, so $a(B)\Phi(x)\le\int_B\Phi\,da$. Shrinking $B$ gives $\Phi(x)\le\Phi(y)$. So $\Phi$ has the same value $\lambda=\max\Phi$ at all support points. Removing mass, $\nu=-\tau a|_B$, gives $\lambda\ge0$.

**Step 2. $S\le\lambda|a|$.** For $s$ near 1 let $a_s$ be $s$ times the image of $a$ under $x\mapsto x/s$. Dilation shows that $H_{a_s}$ has eigenvalues $-(sk_n)^2$ and that $J_\Gamma(a_s)=\sum_nsA_ne^{-2sk_n}$, where $A_n=\psi_n(0)^2$. The derivative at $s=1$ is $\sum_n(1-2k_n)A_ne^{-2k_n}=S$. Let $s=1+\delta$ with $\delta>0$ small. The measure $a_s/s$ has mass $|a|$, so it is admissible. By the expansion around $a_s$ and scaling of the kernel, $G_{a_s}(x,y;E)=s^{-1}G_a(sx,sy;E/s^2)$, which gives constants uniform in $s$,
$$J(a)\ge J_\Gamma(a_s/s)=J_\Gamma(a_s)-\frac{\delta}{1+\delta}\int\Phi_{a_s}da_s+O(\delta^2)=J(a)+\delta S-\delta\int\Phi\,da+o(\delta).$$
Here $\int\Phi_{a_s}da_s=s\int\Phi_{a_s}(x/s)\,da(x)\to\int\Phi\,da$ by dominated convergence. Since $\int\Phi\,da=\lambda|a|$, we get $S\le\lambda|a|$. As $S>0$, also $\lambda>0$.

**Step 3. The support is bounded.** $\Phi\to0<\lambda$ at infinity and $\Phi=\lambda$ on the support.

**Step 4. No accumulation point.** Suppose the support is infinite. It has an accumulation point $p$, and one of the intervals $I=(p,p+\rho)$ or $I=(p-\rho,p)$ contains infinitely many support points for each small $\rho$. We take this side. Then $a(I)\to0$ as $\rho\to0$. Fix a support point $p'\in I$ and let
$$\nu=a(I)\delta_{p'}-a|_I,\qquad\epsilon=a(I),\qquad F(x)=\nu((-\infty,x]) .$$
The measure $b=a+\nu$ is nonnegative with $|b|=|a|$. The function $F$ is supported in $\bar I$, $|F|\le\epsilon$, and $F$ is not zero almost everywhere, because $\nu\ne0$. By Step 1,
$$D_1=\int\Phi\,d\nu=\lambda a(I)-\lambda a(I)=0 .$$

*Second order.* All constants $C$ below are independent of $\rho\le1$ and of $E\in\Gamma$. The kernel is $G(x,y)=y_1(\min(x,y))\,y_2(\max(x,y))$, where $y_1,y_2$ solve $-y''-ay=Ey$ and have Wronskian $y_1'y_2-y_1y_2'=1$. On the bounded interval $[p-1,p+1]$ the functions $g,y_1,y_2$ are Lipschitz, and their derivatives have bounded variation. For fixed $x$ that is not an atom of $a$ or $\nu$, the function $y\mapsto\partial_xG(x,y)$ equals $y_1(y)y_2'(x)$ for $y<x$ and $y_1'(x)y_2(y)$ for $y>x$. It jumps by $+1$ at $y=x$ and is Lipschitz on both sides. For Lipschitz $f$ we have $\int f\,d\nu=-\int f'F\,dx$. For $f$ that jumps by $c$ at a continuity point $x$ of $F$ and is Lipschitz on both sides, $\int f\,d\nu=-cF(x)-\int f'F\,dy$. Apply this to $K(x,y)=g(x)G(x,y)g(y)$, first in $x$ and then in $y$. The function $\partial_xK(x,\cdot)$ jumps by $g(x)^2$ at $y=x$, so
$$\iint K\,d\nu\,d\nu=-\int F(x)\Big(\int\partial_xK(x,y)\,d\nu(y)\Big)dx=\int g(x)^2F(x)^2dx+\iint K_1(x,y)F(x)F(y)\,dx\,dy$$
with bounded $K_1$. Integration over $\Gamma$ gives
$$D_2\ge\int\Phi F^2dx-C\Big(\int|F|dx\Big)^2\ge\int\Phi F^2dx-C|I|\int F^2dx .$$

*Higher orders.* Let $f_0=g$ and $f_{j+1}(x)=\int G(x,y)f_j(y)\,d\nu(y)$. Then $D_j=-\frac1{2\pi i}\oint\int g f_{j-1}\,d\nu\,dE$. Let $\kappa=\int|F|dx\le\epsilon|I|$. For $x\in\bar I$ the two integration rules give
$$|f_{j+1}(x)|\le C\int|F|(|f_j|+|f_j'|)dy,\qquad|f_{j+1}'(x)|\le C|F(x)||f_j(x)|+C\int|F|(|f_j|+|f_j'|)dy$$
for almost every $x$. We claim that with a new constant $C$, for $j\ge1$,
$$|f_j(x)|+|f_j'(x)|\le C(C\epsilon)^{j-1}\big(|F(x)|+\kappa\big).$$
For $j=1$ this follows from the bounds for $g,g'$. The step from $j$ to $j+1$ uses $\int|F|(|F|+\kappa)\le\epsilon\kappa+\kappa^2\le2\epsilon\kappa$ and $|F(x)|(|F(x)|+\kappa)\le2\epsilon|F(x)|$. Hence for $j\ge3$
$$|D_j|\le C\int|F|(|f_{j-1}|+|f_{j-1}'|)dx\le C^2(C\epsilon)^{j-2}\Big(\int F^2+\kappa^2\Big)\le2C^2(C\epsilon)^{j-2}\int F^2dx .$$
The sum over $j\ge3$ is at most $C''\epsilon\int F^2$ for small $\epsilon$.

*Conclusion.* The point $p$ lies in the support, which is closed, so $\Phi(p)=\lambda$. By continuity $\Phi\ge\lambda/2$ on $I$ for small $\rho$. Therefore
$$J_\Gamma(b)-J_\Gamma(a)\ge\Big(\frac\lambda2-C|I|-C''\epsilon\Big)\int F^2dx>0$$
for small $\rho$. This contradicts (5.1). So the support is finite.

**Window version.** Let all measures live on $[0,R]$. The maximum exists by compactness. The moves in Steps 1, 2 and 4 stay in $[0,R]$, because $s>1$ moves mass to the left. The number of negative eigenvalues is at most $1+R|a|$. Indeed imposing $u(0)=0$ lowers this number by at most one, and then the Birman–Schwinger bound with the kernel $\min(x,y)$ gives at most $\int x\,da\le R|a|$ eigenvalues on the right half-line. So only $S>0$ is needed.

**Application to the question.** Let $m=4$. If a maximizer has finite support with $K$ points, then $C_K=C$ and the limit in the question is 1 for this $K$. $\square$

## 6. Numerical remarks (not part of the proofs)

A search over designs with 2, 3 and 4 masses gave the following best values found. They are not proved to be optimal.

| $\theta$ | $m$ | $eJ$, 2 masses | $eJ$, 3 masses | $eJ$, 4 masses |
|---|---|---|---|---|
| 1 | 4 | 0.68455 | 0.68455 | 0.68455 |
| 2.5 | 10 | 0.81079 | 0.81079 | 0.81079 |
| 3 | 12 | 0.83065 | 0.83166 | 0.83166 |
| 4 | 16 | 0.85823 | 0.86346 | 0.86346 |
| 10 | 40 | 0.92089 | 0.93536 | 0.93536 |
| 20 | 80 | 0.94971 | 0.96474 | 0.96528 |

At $\theta=1$ the third and fourth mass did not help in this search. From about $\theta=3$ on a third mass helps. At $\theta=1$ the best design found has $a=(1.26186,\,2.73814)$ at positions $0$ and $1.62909$, two bound states, and $S\approx0.057>0$. So both hypotheses of Theorem B hold for the best design found. This is evidence for a positive answer at $\theta=1$ and not a proof.
E
grep -n ';' out/proof.md | head; wc -w out/proof.md

description:
Record the open obstacles and write the full proof document
````

### TOOL RESULT  2026-12-31T10:06:56

````
Thu Dec 31 10:06:56 UTC 2026
130:Let $a$ be a maximizer with negative eigenvalues $-k_1^2<\dots<-k_N^2$, $1\le N<\infty$. (All eigenvalues are simple, because an eigenfunction is fixed by its value on $x<0$. $N\ge1$ since $S>0$.) Let $\Gamma\subset\mathbb C$ be a union of small disjoint circles around the $-k_n^2$, with $\mathrm{Re}\,E<0$ on and inside them. Let $G(x,y)=G(x,y;E)$ be the resolvent kernel of $H_a$ and $g(x)=G(-1,x)$. For a measure $b\ge0$ on $[0,\infty)$ for which $\Gamma$ is in the resolvent set of $H_b$ let
131:$$J_\Gamma(b)=-\frac1{2\pi i}\oint_\Gamma G_b(-1,-1;E)\,dE .$$
142:**Step 2. $S\le\lambda|a|$.** For $s$ near 1 let $a_s$ be $s$ times the image of $a$ under $x\mapsto x/s$. Dilation shows that $H_{a_s}$ has eigenvalues $-(sk_n)^2$ and that $J_\Gamma(a_s)=\sum_nsA_ne^{-2sk_n}$, where $A_n=\psi_n(0)^2$. The derivative at $s=1$ is $\sum_n(1-2k_n)A_ne^{-2k_n}=S$. Let $s=1+\delta$ with $\delta>0$ small. The measure $a_s/s$ has mass $|a|$, so it is admissible. By the expansion around $a_s$ and scaling of the kernel, $G_{a_s}(x,y;E)=s^{-1}G_a(sx,sy;E/s^2)$, which gives constants uniform in $s$,
2954 out/proof.md
````

### TOOL CALL Bash  2026-12-31T10:08:30

````
command:
cd /WORK; cat >> notes.md <<'E'
## [10:15 real clock] out/proof.md written (Theorems A, B). (The times 10:20 to 11:00 above were guesses, the real clock was 09:56 to 10:07.)
 NEW ROUTE for S>0: relaxation "moment3". v=Pb. Left part explicit in (p_n,k_n). Right part: v''=-a v+w with right moments
 R0=int v^2, R1=int v w, R2=int w^2 fixed by (p,k). sup eJ with mass<=3 over (p, v_right, w). Need < 0.2424*e=0.6589. True 0.6396.
E
cat > wk/m3.py <<'E'
import sys,numpy as np,time
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
gx,gw=np.polynomial.legendre.leggauss(10); gx=(gx+1)/2; gw=gw/2
lx,lw=np.polynomial.laguerre.laggauss(12)
P=6
B0=np.array([gx**j for j in range(P)]);B2=np.array([j*(j-1)*gx**max(j-2,0) for j in range(P)])
def unpack(x,N,K):
    i=0; k=x[:N]; p=x[N:2*N]; i=2*N
    l=x[i:i+K-1]; i+=K-1; c=x[i:i+(K-1)*P].reshape(K-1,P); i+=(K-1)*P
    cc=x[i]; tl=x[i+1:i+4]; return k,p,l,c,cc,tl
def ev(x,N,K,full=False):
    k,p,l,c,cc,tl=unpack(x,N,K)
    A=p*(k+.5); S=k[:,None]+k[None]; AA=A[:,None]*A[None]/S
    V0=A.sum();V1=(A*k).sum()
    R=np.array([p.sum()-AA.sum(),(p*k**2).sum()-(AA*k[None]**2).sum(),(p*k**4).sum()-(AA*k[None]**2*k[:,None]**2).sum()])
    Q=np.zeros(3); eq=[]; a=[]
    vend=V0; dend=V1   # value and slope before atom
    for i in range(K-1):
        v=c[i]@B0; w=(c[i]@B2)/l[i]**2
        Q+=l[i]*np.array([(gw*v*v).sum(),(gw*v*w).sum(),(gw*w*w).sum()])
        eq.append(c[i][0]-vend); s0=c[i][1]/l[i]
        a.append((dend-s0,vend)); vend=c[i].sum(); dend=(c[i]*np.arange(P)).sum()/l[i]
    # tail: exp(-cc x)(t0+t1 x+t2 x^2)
    y=lx/(2*cc); q=tl[0]+tl[1]*y+tl[2]*y*y; q1=tl[1]+2*tl[2]*y; q2=2*tl[2]
    w=q2-2*cc*q1+cc*cc*q; W=lw/(2*cc)
    Q+=np.array([(W*q*q).sum(),(W*q*w).sum(),(W*w*w).sum()])
    eq.append(tl[0]-vend); s0=tl[1]-cc*tl[0]; a.append((dend-s0,vend))
    a=np.array([d/v for d,v in a])
    eJ=(p*(k+.5)**2*np.exp(1-2*k)).sum()
    return eJ,np.r_[eq,R-Q],a
def run(arg):
    m,N,K,seed=arg; rng=np.random.default_rng(seed)
    k=np.sort(rng.uniform(.1,1.3,N))[::-1]; p=rng.dirichlet(np.ones(N))*.8
    l=rng.uniform(.5,3,K-1); h=np.r_[1,rng.uniform(.2,.8,K-1)]*(-1.)**np.arange(K); c=np.zeros((K-1,P)); c[:,0]=h[:-1]; c[:,1]=h[1:]-h[:-1]
    x0=np.r_[k,p,l,c.ravel(),rng.uniform(.3,1),h[-1],0,0]
    n=len(x0); bd=[(.01,m/2)]*N+[(0,1)]*N+[(.05,12)]*(K-1)+[(None,None)]*((K-1)*P)+[(.05,4)]+[(None,None)]*3
    cons=[dict(type='eq',fun=lambda x:ev(x,N,K)[1]),dict(type='ineq',fun=lambda x:np.r_[ev(x,N,K)[2],m-ev(x,N,K)[2].sum(),1-x[N:2*N].sum()])]
    try: r=minimize(lambda x:-ev(x,N,K)[0],x0,constraints=cons,bounds=bd,method='SLSQP',options=dict(maxiter=400,ftol=1e-9))
    except Exception: return 0,arg,None
    e,q,a=ev(r.x,N,K)
    if abs(q).max()>1e-5 or a.min()<-1e-5 or a.sum()>m+1e-4 or not np.isfinite(e): return 0,arg,None
    return e,arg,r.x
if __name__=='__main__':
    m=float(sys.argv[1]); T=time.time()
    jobs=[(m,N,K,s) for N in(1,2,3,4) for K in(1,2,3) for s in range(24)]
    with Pool(12) as po: R=po.map(run,jobs,chunksize=2)
    for N in(1,2,3,4):
        for K in(1,2,3):
            q=sorted([r for r in R if r[1][1]==N and r[1][2]==K],key=lambda r:-r[0])
            b=q[0]; print(N,K,'eJ',round(b[0],5),'2nd',round(q[1][0],5),'k,p',np.round(b[2][:2*N],3) if b[2] is not None else '', 'a',np.round(ev(b[2],N,K)[2],3) if b[2] is not None else '')
    print(time.time()-T)
E
OMP_NUM_THREADS=1 timeout 110 python3 -I wk/m3.py 3

description:
Test how tight the three-moment relaxation is at mass 3

timeout:
130000
````

### TOOL RESULT  2026-12-31T10:09:04

````
1 1 eJ 0.50022 2nd 0.50013 k,p [0.496 0.5  ] a [0.993]
1 2 eJ 0.62416 2nd 0.62412 k,p [0.342 0.642] a [0.977 2.023]
1 3 eJ 0.62418 2nd 0.62416 k,p [0.342 0.642] a [0.977 2.023 0.   ]
2 1 eJ 0.69288 2nd 0.69288 k,p [1.5   0.347 0.047 0.685] a [1.361]
2 2 eJ 0.71187 2nd 0.71187 k,p [1.5   0.354 0.035 0.709] a [1.443 1.557]
2 3 eJ 0.71205 2nd 0.71205 k,p [1.5   0.354 0.035 0.709] a [ 1.445  1.555 -0.   ]
3 1 eJ 0.69288 2nd 0.69288 k,p [1.5   0.14  0.347 0.047 0.    0.685] a [1.361]
3 2 eJ 0.71187 2nd 0.71187 k,p [0.354 1.5   0.354 0.635 0.035 0.074] a [1.443 1.557]
3 3 eJ 0.71205 2nd 0.71205 k,p [0.01  1.5   0.354 0.    0.035 0.709] a [1.445 1.555 0.   ]
4 1 eJ 0.69288 2nd 0.69288 k,p [1.5   0.347 0.347 0.347 0.047 0.383 0.278 0.024] a [1.361]
4 2 eJ 0.71187 2nd 0.71187 k,p [0.571 1.5   0.354 0.354 0.    0.035 0.111 0.598] a [1.443 1.557]
4 3 eJ 0.71205 2nd 0.71205 k,p [1.5   0.354 0.518 0.354 0.035 0.396 0.    0.313] a [ 1.445  1.555 -0.   ]
33.73203420639038
````

### TOOL CALL Bash  2026-12-31T10:09:29

````
command:
cd /WORK; cat >> notes.md <<'E'
- moment3 relaxation at m=3 (wk/m3.py): eJ<=0.712, attained with N=2,K=2, fake deep state k=1.5. Next: add sum k_n<=m/2 (Hundertmark-Lieb-Thomas).
E
sed -e "s/m-ev(x,N,K)\[2\].sum(),/m-ev(x,N,K)[2].sum(),m\/2-x[:N].sum(),/" -e "s/k=np.sort(rng.uniform(.1,1.3,N))\[::-1\]/k=np.sort(rng.uniform(.1,1.3,N))[::-1]; k=k*min(1,m\/2\/k.sum())/" wk/m3.py > wk/m3b.py
grep -c 'm/2-x' wk/m3b.py
sed -i 's/for s in range(24)/for s in range(int(sys.argv[2]))/; s/for N in(1,2,3,4) for K in(1,2,3) for s/for N in(2,3,4) for K in(1,2,3) for s/; s/^    for N in(1,2,3,4):/    for N in(2,3,4):/' wk/m3b.py
export OMP_NUM_THREADS=1; timeout 60 python3 -I wk/m3b.py 3 24

description:
Add the sharp eigenvalue-sum constraint to the relaxation at mass 3
````

### TOOL RESULT  2026-12-31T10:09:51

````
1
2 1 eJ 0.66422 2nd 0.66422 k,p [0.311 1.189 0.64  0.07 ] a [1.226]
2 2 eJ 0.68977 2nd 0.68977 k,p [0.328 1.172 0.678 0.047] a [1.305 1.695]
2 3 eJ 0.68993 2nd 0.68993 k,p [0.328 1.172 0.678 0.047] a [ 1.306  1.694 -0.   ]
3 1 eJ 0.66331 2nd 0.66331 k,p [1.18  0.01  0.31  0.07  0.    0.638] a [1.222]
3 2 eJ 0.68913 2nd 0.68913 k,p [1.162 0.01  0.328 0.047 0.    0.677] a [1.301 1.699]
3 3 eJ 0.68928 2nd 0.68928 k,p [0.328 0.01  1.162 0.677 0.    0.047] a [1.303 1.697 0.   ]
4 1 eJ 0.66239 2nd 0.66239 k,p [0.309 1.171 0.01  0.01  0.636 0.072 0.    0.   ] a [1.218]
4 2 eJ 0.68849 2nd 0.68849 k,p [1.153 0.327 0.01  0.01  0.048 0.675 0.    0.   ] a [1.297 1.703]
4 3 eJ 0.68864 2nd 0.68864 k,p [0.01  0.327 1.153 0.01  0.    0.676 0.048 0.   ] a [ 1.299  1.701 -0.   ]
22.248507022857666
````

### TOOL CALL Bash  2026-12-31T10:10:10

````
command:
cd /WORK; cat > wk/P1.py <<'E'
import sys,numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
# single state: v(0)=1,v'(0-)=k ; atoms at 0,t2,t3.. heights h ; max p=A/(k+.5)^2, A=1/(1/(2k)+int_0^inf v^2)
def seg(k,l,h0,h1): # v=[h0 sinh(k(l-x)) + h1 sinh(kx)]/sinh(kl)
    s=np.sinh(k*l);c=np.cosh(k*l)
    I=((h0*h0+h1*h1)*(np.sinh(2*k*l)/(4*k)-l/2)+2*h0*h1*(l*c/2-s/(2*k)))/s**2
    return I,k*(-h0*c+h1)/s,k*(-h0+h1*c)/s
def f(k,l,h):
    I=0;a=[];d=k;hh=np.r_[1,h]
    for i in range(len(l)):
        J,s0,s1=seg(k,l[i],hh[i],hh[i+1]);I+=J;a.append((d-s0)/hh[i]);d=s1
    a.append((d+k*hh[-1])/hh[-1]);I+=hh[-1]**2/(2*k)
    return 1/(1/(2*k)+I)/(k+.5)**2,np.array(a)
def P1(arg):
    k,m,K=arg;b=0
    if 2*k<=m:b=k/(k+.5)**2
    rng=np.random.default_rng(1)
    for s in range(10):
        l=rng.uniform(.3,4,K-1);h=rng.uniform(.2,.9,K-1)*(-1.)**np.arange(1,K)
        try:r=minimize(lambda x:-f(k,x[:K-1],x[K-1:])[0],np.r_[l,h],bounds=[(.05,15)]*(K-1)+[(-3,3)]*(K-1),constraints=[dict(type='ineq',fun=lambda x:np.r_[f(k,x[:K-1],x[K-1:])[1],m-f(k,x[:K-1],x[K-1:])[1].sum()])],method='SLSQP')
        except Exception: continue
        p,a=f(k,r.x[:K-1],r.x[K-1:])
        if a.min()>-1e-7 and a.sum()<m+1e-6 and p>b:b=p;bx=np.r_[a,r.x]
    return b
if __name__=='__main__':
    ks=np.r_[np.arange(.05,.6,.05),.31,.33,.34,.36,.7,.8,.9,1,1.1,1.2,1.3,1.4,1.5];ks.sort()
    with Pool(12) as po:
        for m in(3.,4.):
            R=[po.map(P1,[(k,m,K) for k in ks]) for K in(2,3)]
            print('m',m)
            for k,a,b in zip(ks,*R): print(round(k,3),round(a,4),round(b,4),'eJ',round(a*(k+.5)**2*np.exp(1-2*k),4))
E
timeout 60 python3 -I wk/P1.py

description:
Tabulate the exact single-state bound as a function of k
````

### TOOL RESULT  2026-12-31T10:10:12

````
m 3.0
0.05 0.2984 0.3023 eJ 0.222
0.1 0.4705 0.4705 eJ 0.3769
0.15 0.5689 0.5572 eJ 0.4841
0.2 0.6215 0.6215 eJ 0.5549
0.25 0.6445 0.6445 eJ 0.5977
0.3 0.6484 0.6484 eJ 0.6191
0.31 0.6476 0.6476 eJ 0.6213
0.33 0.6445 0.6445 eJ 0.6238
0.34 0.6423 0.6423 eJ 0.6241
0.35 0.6398 0.6398 eJ 0.624
0.36 0.637 0.637 eJ 0.6234
0.4 0.6231 0.6231 eJ 0.6165
0.45 0.6013 0.6013 eJ 0.5997
0.5 0.5764 0.5764 eJ 0.5764
0.55 0.5503 0.5503 eJ 0.549
0.7 0.4866 0.4866 eJ 0.4697
0.8 0.4734 0.4734 eJ 0.439
0.9 0.4592 0.4592 eJ 0.4044
1.0 0.4444 0.4444 eJ 0.3679
1.1 0.4297 0.4297 eJ 0.3313
1.2 0.4152 0.4152 eJ 0.2959
1.3 0.4012 0.4012 eJ 0.2625
1.4 0.3878 0.3878 eJ 0.2314
1.5 0.375 0.375 eJ 0.203
m 4.0
0.05 0.3039 0.3086 eJ 0.2261
0.1 0.485 0.488 eJ 0.3886
0.15 0.5927 0.5927 eJ 0.5043
0.2 0.6541 0.6541 eJ 0.584
0.25 0.6852 0.6852 eJ 0.6355
0.3 0.6964 0.6964 eJ 0.6649
0.31 0.6968 0.6968 eJ 0.6685
0.33 0.6963 0.6963 eJ 0.674
0.34 0.6955 0.6955 eJ 0.6758
0.35 0.6942 0.6942 eJ 0.677
0.36 0.6926 0.6926 eJ 0.6778
0.4 0.6831 0.6831 eJ 0.6759
0.45 0.6662 0.6662 eJ 0.6645
0.5 0.6454 0.6454 eJ 0.6454
0.55 0.6224 0.6224 eJ 0.6208
0.7 0.5481 0.4861 eJ 0.5291
0.8 0.5007 0.4734 eJ 0.4644
0.9 0.4626 0.4592 eJ 0.4074
1.0 0.4444 0.4444 eJ 0.3679
1.1 0.4297 0.4297 eJ 0.3313
1.2 0.4152 0.4152 eJ 0.2959
1.3 0.4012 0.4012 eJ 0.2625
1.4 0.3878 0.3878 eJ 0.2314
1.5 0.375 0.375 eJ 0.203
````

## ASSISTANT  2026-12-31T10:10:20

Good news: at mass 3 any single state contributes at most 0.6241 to eJ, so the other states only need to be held below 0.0348. I now add this exact single-state bound to the moment relaxation.

### TOOL CALL Bash  2026-12-31T10:10:24

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
- With sum k_n<=m/2: moment3 gives 0.690 (k=.328,1.172). Single-state exact bound P1(k), m=3 (wk/P1.py): max eJ of ONE state 0.6241 at k=.34. So other states must give <0.0348. Next: moment3 + p_n<=P1(k_n).
E
python3 -I - <<'E'
s=open('wk/m3b.py').read()
s=s.replace("def run(arg):","""KS=np.array([0,.05,.1,.15,.2,.25,.3,.31,.33,.34,.35,.36,.4,.45,.5,.55,.7,.8,.9,1,1.1,1.2,1.3,1.4,1.5])
PS=np.array([0,.3023,.4705,.5689,.6215,.6445,.6484,.6476,.6445,.6423,.6398,.637,.6231,.6013,.5764,.5503,.4866,.4734,.4592,.4444,.4297,.4152,.4012,.3878,.375])
from scipy.interpolate import PchipInterpolator
PF=PchipInterpolator(KS,PS)
def run(arg):""")
s=s.replace("1-x[N:2*N].sum()]","1-x[N:2*N].sum(),*(PF(x[:N])-x[N:2*N])]").replace("p=rng.dirichlet(np.ones(N))*.8","p=rng.dirichlet(np.ones(N))*.8*rng.uniform(.3,1)")
open('wk/m3c.py','w').write(s)
E
grep -c PF wk/m3c.py; OMP_NUM_THREADS=1 timeout 80 python3 -I wk/m3c.py 3 32

description:
Rerun the relaxation with the single-state bound included
````

### TOOL RESULT  2026-12-31T10:10:58

````
Thu Dec 31 10:10:24 UTC 2026
2
2 1 eJ 0.66422 2nd 0.66422 k,p [1.189 0.311 0.07  0.64 ] a [1.226]
2 2 eJ 0.68447 2nd 0.68447 k,p [1.168 0.332 0.083 0.644] a [1.433 1.567]
2 3 eJ 0.68458 2nd 0.68458 k,p [1.168 0.332 0.083 0.644] a [ 1.435  1.565 -0.   ]
3 1 eJ 0.66331 2nd 0.66331 k,p [1.18  0.31  0.01  0.07  0.638 0.   ] a [1.222]
3 2 eJ 0.68427 2nd 0.68427 k,p [1.158 0.332 0.01  0.082 0.644 0.   ] a [1.423 1.577]
3 3 eJ 0.68438 2nd 0.68438 k,p [0.01  0.332 1.158 0.    0.644 0.082] a [ 1.424  1.576 -0.   ]
4 1 eJ 0.66239 2nd 0.66239 k,p [0.01  1.171 0.01  0.309 0.    0.072 0.    0.636] a [1.218]
4 2 eJ 0.68405 2nd 0.68405 k,p [1.149 0.01  0.331 0.01  0.081 0.    0.644 0.   ] a [1.412 1.588]
4 3 eJ 0.68417 2nd 0.68417 k,p [1.149 0.01  0.331 0.01  0.081 0.    0.644 0.   ] a [ 1.414  1.586 -0.   ]
33.099857330322266
````

### TOOL CALL Bash  2026-12-31T10:11:42

````
command:
cd /WORK; cat >> notes.md <<'E'
- + P1: 0.6845 at m=3, still > .6589. NEW: work at m=4 directly with S=0 AND Phi(0)=0 (lam=0, 0 in supp). True sup about .2262e=.615 (10 percent margin), need relaxed sup < .68455.
  Phi(0)=2 sum A f P(k_n) - sum_{n,m} A_n A_m f[E_n,E_m], P(k)=int dmu_+/(E+k^2) >= 1/(2kap)-sum A_j/(kap^2-k_j^2), all kap>k_1 (since q>=1/(2kap)).
E
python3 -I - <<'E'
s=open('wk/m3c.py').read()
s=s.replace("0,.3023,.4705,.5689,.6215,.6445,.6484,.6476,.6445,.6423,.6398,.637,.6231,.6013,.5764,.5503,.4866,.4734,.4592","0,.3086,.488,.5927,.6541,.6852,.6964,.6968,.6963,.6955,.6942,.6926,.6831,.6662,.6454,.6224,.5481,.5007,.4626")
s=s.replace("def run(arg):","""ZK=np.r_[np.linspace(1.02,3,40),np.linspace(3.2,12,20)]
MODE=sys.argv[3]
def SP(x,N):
    k=x[:N];p=x[N:2*N];A=p*(k+.5)**2;f=np.exp(-2*k);E=-k*k
    S=((1-2*k)*A*f).sum()
    kap=k.max()*ZK
    Pm=max(0,(1/(2*kap)-(A[None]/(kap[:,None]**2-k[None]**2)).sum(1)).max())
    d=E[:,None]-E[None]; near=abs(d)<1e-7
    dd=np.where(near,f/k,(f[:,None]-f[None])/np.where(near,1,d))
    return S,2*(A*f).sum()*Pm-A@dd@A
def run(arg):""",1)
s=s.replace("*(PF(x[:N])-x[N:2*N])]","*(PF(x[:N])-x[N:2*N]),-SP(x,N)[0],*([-SP(x,N)[1]] if MODE=='SP' else [])]")
s=s.replace("k=k*min(1,m/2/k.sum())","k=k*min(1,m/2/k.sum())*rng.uniform(.6,1)")
s=s.replace("print(N,K,'eJ'","print('SPhi',np.round(SP(b[2],N),5) if b[2] is not None else 0,N,K,'eJ'")
open('wk/m3d.py','w').write(s)
E
export OMP_NUM_THREADS=1; (timeout 100 python3 -I wk/m3d.py 4 16 S > runs/m3d_S.log 2>&1); (timeout 100 python3 -I wk/m3d.py 4 16 SP > runs/m3d_SP.log 2>&1); tail -11 runs/m3d_S.log; echo; tail -11 runs/m3d_SP.log

description:
Relaxation at mass 4 with S at most zero, then also the first-variation condition

timeout:
210000
````

### TOOL RESULT  2026-12-31T10:12:27

````
SPhi [ 0.     -0.3553] 2 2 eJ 0.70192 2nd 0.70192 k,p [1.556 0.444 0.07  0.669] a [1.847 2.153]
SPhi [-0.      -0.35552] 2 3 eJ 0.70204 2nd 0.70204 k,p [1.557 0.443 0.07  0.669] a [ 1.85  2.15 -0.  ]
SPhi [-0.      -0.32335] 3 1 eJ 0.67464 2nd 0.67464 k,p [1.543 0.01  0.447 0.063 0.    0.644] a [1.566]
SPhi [ 0.     -0.3542] 3 2 eJ 0.7019 2nd 0.7019 k,p [1.544e+00 4.460e-01 1.000e-02 6.800e-02 6.680e-01 1.000e-03] a [1.833 2.167]
SPhi [-0.     -0.3544] 3 3 eJ 0.70201 2nd 0.70201 k,p [1.545e+00 4.450e-01 1.000e-02 6.800e-02 6.680e-01 1.000e-03] a [1.835 2.165 0.   ]
SPhi [-0.      -0.32269] 4 1 eJ 0.67395 2nd 0.67395 k,p [0.446 1.534 0.01  0.01  0.643 0.064 0.    0.   ] a [1.563]
SPhi [ 0.      -0.35352] 4 2 eJ 0.70183 2nd 0.70183 k,p [1.000e-02 1.534e+00 4.460e-01 1.000e-02 0.000e+00 6.800e-02 6.680e-01
 1.000e-03] a [1.825 2.175]
SPhi [ 0.      -0.35372] 4 3 eJ 0.70195 2nd 0.70195 k,p [1.535e+00 1.000e-02 4.450e-01 1.000e-02 6.800e-02 0.000e+00 6.680e-01
 1.000e-03] a [ 1.827  2.173 -0.   ]
20.75394892692566

SPhi [-0.     -0.3553] 2 2 eJ 0.70192 2nd 0.70192 k,p [1.556 0.444 0.07  0.669] a [1.847 2.153]
SPhi [-0.      -0.35552] 2 3 eJ 0.70204 2nd 0.70204 k,p [1.556 0.444 0.07  0.669] a [ 1.85  2.15 -0.  ]
SPhi [-0.      -0.32335] 3 1 eJ 0.67464 2nd 0.67464 k,p [1.543 0.01  0.447 0.063 0.    0.644] a [1.566]
SPhi [ 0.     -0.3542] 3 2 eJ 0.7019 2nd 0.7019 k,p [1.544e+00 4.460e-01 1.000e-02 6.800e-02 6.680e-01 1.000e-03] a [1.833 2.167]
SPhi [ 0.     -0.3544] 3 3 eJ 0.70201 2nd 0.70201 k,p [1.545e+00 1.000e-02 4.450e-01 6.800e-02 1.000e-03 6.680e-01] a [ 1.835  2.165 -0.   ]
SPhi [-0.      -0.32269] 4 1 eJ 0.67395 2nd 0.67395 k,p [1.534 0.446 0.01  0.01  0.064 0.643 0.    0.   ] a [1.563]
SPhi [ 0.      -0.35352] 4 2 eJ 0.70183 2nd 0.70183 k,p [1.534e+00 4.460e-01 1.000e-02 1.000e-02 6.800e-02 6.680e-01 0.000e+00
 1.000e-03] a [1.825 2.175]
SPhi [-0.      -0.35372] 4 3 eJ 0.70195 2nd 0.70195 k,p [1.535e+00 1.000e-02 4.450e-01 1.000e-02 6.800e-02 1.000e-03 6.680e-01
 0.000e+00] a [ 1.827  2.173 -0.   ]
23.052277326583862
````

### TOOL CALL Bash  2026-12-31T10:13:46

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
- [real clock 10:20] moment3 at m=4 with S<=0: 0.7020 (N independent), need <0.68455. Fake: two states not from the same measure. Exact two-state version is a 4-dim control problem. Phi(0)<=0 inactive. STOP full attempt. Add Prop C: S<=0 at a maximizer for m=4 => C(3)>=0.75e^{1/4}C(4)>=0.2425.
E
python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
s=s.replace("$s>s_0:=4\\theta+3\\theta+1$","$s>s_0:=7\\theta+1$")
s=s.replace("A finite or countable approximation of a general measure is also vaguely convergent, so finite atomic measures are dense.","Finite atomic measures are vaguely dense in $\\{|a|\\le m\\}$. With the continuity of $J$ this gives $C_K\\uparrow C$.")
s=s.replace("The proof follows sections 2 of","The proof follows section 2 of")
s=s.replace("**What stays open.** The question itself, which is the case $\\theta=1$. We do not prove that a maximizer for $m=4$ has finitely many negative eigenvalues, and we do not prove $S>0$ there.",
"""**Proposition C (what is needed for $S>0$ at $\\theta=1$).** If $S(a)\\le0$ for some maximizer $a$ with $m=4$, then $C(4D)\\ge D\\,e^{1-D}\\,C(4)$ for every $D>0$. In particular $C(3)\\ge\\frac34e^{1/4}C(4)\\ge0.2425$. So the inequality $C(3)<0.2425$ would imply $S>0$ at every maximizer for $m=4$. The best value found numerically for $C(3)$ is $0.2353$. This inequality is not proved here.

**What stays open.** The question itself, which is the case $\\theta=1$. We do not prove that a maximizer for $m=4$ has finitely many negative eigenvalues, and we do not prove $S>0$ there.""")
s=s.replace("## 6. Numerical remarks","""## 6. Proof of Proposition C

Let $a$ be the maximizer, $A_n=\\psi_n(0)^2$ and $j(D)=\\sum_nA_ne^{-2k_nD}$ for $D>0$. By Hölder's inequality $\\ln j$ is convex. At $D=1$ the sum may be differentiated term by term. (By (2.1) $\\sum_nA_n/(k_n+\\frac12)^2\\le1$ and $k_n\\le m/2$, so $\\sum_nA_n<\\infty$.) If $S\\le0$, then $-j'(1)=\\sum_n2k_nA_ne^{-2k_n}\\ge j(1)$. Convexity gives $\\ln j(D)\\ge\\ln j(1)+(D-1)j'(1)/j(1)$. For $D\\le1$ this is at least $\\ln j(1)+1-D$. For $D>1$ we use that $S\\ge0$ at every maximizer. Indeed for $s<1$ the measure $a_s$ of section 5 has mass $s|a|\\le m$ and $J(a_s)=s\\,j(s)$, so $s\\,j(s)\\le j(1)$ and the derivative $S$ of $s\\,j(s)$ at $s=1$ is at least $0$. So $S=0$, $j'(1)=-j(1)$, and the bound $j(D)\\ge j(1)e^{1-D}$ holds for all $D>0$. The measure $a_D$ has mass $4D$ at most and $J(a_D)=D\\,j(D)$. Hence $C(4D)\\ge De^{1-D}j(1)=De^{1-D}C(4)$. For $D=3/4$ use $C(4)\\ge0.251827$, which `verify.py` certifies with an explicit design with two atoms. Then $\\frac34e^{1/4}\\cdot0.251827>0.2425$. $\\square$

## 7. Numerical remarks""")
open(p,'w').write(s)
E
grep -n 'S\\ge0\|Proposition C' out/proof.md | cut -c1-120
python3 -I - "$PWD" <<'E'
# best designs to embed (rounded), J in floats, S
import sys; sys.path.insert(0,sys.argv[1]+'/wk')
from ck import run
from multiprocessing import Pool
import numpy as np
from critlib import JSPhi
with Pool(12) as P: R=P.map(run,[(m,K,s) for m in(3,4,12,16,40) for K in(2,3) for s in range(12)])
for m in(3,4,12,16,40):
    for K in(2,3):
        b=max([r for r in R if r[0]==m and r[1]==K and r[2]<.3679],key=lambda r:r[2]); print(m,K,b[2],b[2]*np.e,list(np.round(b[3],5)),list(np.round(b[4],5)),JSPhi(b[3],b[4],[])[1])
E

description:
Add Proposition C to the proof and list the best designs to certify
````

### TOOL RESULT  2026-12-31T10:13:48

````
Thu Dec 31 10:13:46 UTC 2026
27:**Proposition C (what is needed for $S>0$ at $\theta=1$).** If $S(a)\le0$ for some maximizer $a$ with $m=4$, then $C(
176:## 6. Proof of Proposition C
178:Let $a$ be the maximizer, $A_n=\psi_n(0)^2$ and $j(D)=\sum_nA_ne^{-2k_nD}$ for $D>0$. By Hölder's inequality $\ln j
3 2 0.2353054944397525 0.6396266496721501 [np.float64(1.08635), np.float64(1.91365)] [np.float64(0.0), np.float64(2.13671)] 0.05751686823201645
3 3 0.23530549335473389 0.6396266467227637 [np.float64(1.08637), np.float64(1e-05), np.float64(1.91362)] [np.float64(0.0), np.float64(0.00023), np.float64(2.13667)] 0.057509254404866914
4 2 0.25183216637710987 0.6845508016843727 [np.float64(1.26191), np.float64(2.73809)] [np.float64(0.0), np.float64(1.62905)] 0.05694860011381382
4 3 0.25183216587087387 0.6845508003082805 [np.float64(1.26189), np.float64(1e-05), np.float64(2.7381)] [np.float64(0.0), np.float64(0.00012), np.float64(1.62911)] 0.05694344867728773
12 2 0.30557863542314334 0.830648851836042 [np.float64(2.55859), np.float64(9.44141)] [np.float64(0.0), np.float64(0.58948)] 0.038151507326052464
12 3 0.30594937379696907 0.831656623220725 [np.float64(2.54168), np.float64(8.263), np.float64(1.19532)] [np.float64(0.0), np.float64(0.61103), np.float64(3.39992)] 0.04320209822671353
16 2 0.3157267562239551 0.8582343042018958 [np.float64(3.11444), np.float64(12.88556)] [np.float64(0.0), np.float64(0.45914)] 0.032516629597468386
16 3 0.31764850998543287 0.8634581725304937 [np.float64(3.18257), np.float64(10.72859), np.float64(2.08885)] [np.float64(0.0), np.float64(0.46864), np.float64(2.38755)] 0.03788179235822502
40 2 0.3387747759830671 0.920885317495055 [np.float64(5.82726), np.float64(34.17274)] [np.float64(0.0), np.float64(0.2169)] 0.01885164192681171
40 3 0.34410051074873094 0.9353621655317517 [np.float64(6.97611), np.float64(26.17912), np.float64(6.84477)] [np.float64(0.0), np.float64(0.19487), np.float64(0.94861)] 0.020425536860886044
````

### TOOL CALL Bash  2026-12-31T10:14:58

````
command:
cd /WORK; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the results in proof.md (budget theta/L, m = 4 theta).
Run: python3 -I verify.py   (needs numpy and mpmath)
PASS means exactly what the line says. The theorems themselves rest on proof.md.
  Claim 1  interval check of every numerical constant in the proof of Theorem A
  Claim 2  floating point test of each inequality in section 3 on random designs
  Claim 3  interval check of the explicit designs of section 4 on a grid of (K, m)
  Claim 4  50 digit test of the second variation formula behind Theorem B
  Claim 5  interval lower bounds for J of explicit designs, and the number in Proposition C
  Claim 6  floating point test of the lattice limit L*F_L -> J for theta = 1 and 4
"""
import sys
import numpy as np
import mpmath as mp
from mpmath import iv, mpf

RESULTS = {}


def report(n, ok, text):
    RESULTS[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)


# ---------------------------------------------------------------- claim 1
def claim1():
    iv.dps = 50
    I = lambda s: iv.mpf(s)
    e = iv.exp(1)
    third = I(1) / 3
    ok = []
    ok.append((1 - I(9) / 4 / e).a > mpf(1) / 6)                 # g(1) > 1/6
    ok.append((6 * I(7) / 8).a >= 1)                             # Lemma 1, s<0
    ok.append((6 * I(11) / 18).a >= mpf(9) / 4)                  # Lemma 1, s>0
    dy = iv.sqrt(1 + I(25) / 16)
    ok.append(dy.b < I('1.601').a)
    ok.append(iv.sqrt(2 * I('1.601')).b < I('1.8').a)            # |u(0)-1|
    ok.append(iv.sqrt(2 * I('1.601') * 5 / 4).b < I('2.01').a)   # |u'(0-)-1/2|
    ok.append((iv.sqrt(I(12)) + I(5) / 4).b < I('4.72').a)       # slope lemma
    ok.append((3 * I('4.72')).b < I('14.2').a)
    ok.append((I('2.43') ** 3).a > I('14.2').b)
    ok.append((iv.sqrt(I(3)) + I('2.43')).b < I('4.17').a)
    ok.append((I('4.17') ** 2).b < I('17.4').a)
    ok.append((I('14.2') / I('2.43')).b < I('5.85').a)
    ok.append((I('17.4') + 3 + I('5.85')).b < I('26.3').a)
    ok.append(iv.sqrt(I('26.3')).b < I('5.13').a)
    ok.append((I(1) / 2 - (I('2.01') + I(5) / 4) * I('0.15')).a > 0)
    ok.append((1 - I('1.8') * I('0.15')).a > I('0.15').b)
    ok.append((1 / I('6.93')).b < I('0.15').a)
    ok.append((6 * (I('5.13') + I('1.8')) ** 2).b < 289)
    ok.append((6 * (I('4.17') + I('1.8')) ** 2).b < 214)
    # section 4
    r = I(13) / 3 * 160 / 159
    ok.append(r.b < I('4.361').a)
    ok.append((I(40) / 3 * I('4.361')).b < I('58.2').a)
    ok.append((I('58.2') * e).b < 160)
    l4 = iv.log(I(4)) / iv.log(I(3))
    lm = iv.log(I(160))
    ok.append((4 * iv.exp(l4 * iv.log(lm))).b < I('31.1').a)
    ok.append((I(3) / 13 * 159).a > I('36.6').b)
    ok.append((4 * l4 * iv.exp((l4 - 1) * iv.log(lm)) / 160).b < I('0.05').a)
    ok.append(iv.log(I(160 * 289)).b < I('10.75').a)             # Corollary A
    # pointwise test of Lemma 1 (iii) on a grid, as a cross-check of the proof
    k = np.linspace(1e-3, 1, 20001)
    g = -np.expm1(2 * np.log(k + .5) + 1 - 2 * k)
    ok.append(bool(np.all((k * k - .25) ** 2 <= 6 * g + 1e-15)))
    # negative control: the constant 6 cannot be replaced by 3 in Lemma 1 (iii)
    ctrl = not np.all((k * k - .25) ** 2 <= 3 * g + 1e-15)
    report(1, all(ok) and ctrl,
           f"{sum(map(bool, ok))}/{len(ok)} constant inequalities hold (intervals, 50 digits), "
           f"control with constant 3 instead of 6 {'fails as it should' if ctrl else 'DID NOT FAIL'}")


# ---------------------------------------------------------------- claim 2
def states(a, t):
    """bound states of -u''-sum a_i delta_{t_i}: list of (k, weights c), psi=sum c_i e^{-k|x-t_i|}/(2k)"""
    D = abs(t[:, None] - t[None])
    s = np.sqrt(a)

    def ev(k):
        return np.linalg.eigvalsh(s[:, None] * s[None] * np.exp(-k * D) / (2 * k))[::-1]
    out = []
    kmin = 1e-7
    e0 = ev(kmin)
    for i in range(len(a)):
        if e0[i] <= 1:
            continue
        lo, hi = kmin, a.sum() / 2 * (1 + 1e-12) + 1e-9
        for _ in range(70):
            mid = (lo + hi) / 2
            if ev(mid)[i] > 1:
                lo = mid
            else:
                hi = mid
        k = (lo + hi) / 2
        V = np.linalg.eigh(s[:, None] * s[None] * np.exp(-k * D) / (2 * k))[1][:, ::-1][:, i]
        w = s * V
        n = w @ ((1 + k * D) * np.exp(-k * D) / (4 * k ** 3)) @ w
        out.append((k, w / np.sqrt(n)))
    return out


def claim2():
    rng = np.random.default_rng(91550)
    worst = np.zeros(7)
    count = 0
    ctrl = 0
    for _ in range(1200):
        K = int(rng.integers(1, 6))
        m = 10 ** rng.uniform(0, 2.5)
        a = rng.dirichlet(np.ones(K) * .7) * m + 1e-9
        m = max(m, a.sum())
        t = np.r_[0, np.cumsum(10 ** rng.uniform(-2, 1, K - 1))]
        if rng.random() < .3:
            t = t + 10 ** rng.uniform(-3, 0)
        st = states(a, t)
        if not st:
            continue
        count += 1
        ks = np.array([s[0] for s in st])

        def psi(x):
            x = np.atleast_1d(x)
            return np.array([(np.exp(-k * abs(x[:, None] - t[None])) / (2 * k)) @ c for k, c in st])
        p0 = psi(0.)[:, 0]
        A = p0 ** 2
        eps = 1 - np.e * (A * np.exp(-2 * ks)).sum()
        pn = A / (ks + .5) ** 2
        g = 1 - (ks + .5) ** 2 * np.exp(1 - 2 * ks)
        ident = abs(eps - (1 - pn.sum() + (pn * g).sum()))
        # control: the identity with g replaced by the wrong exponent e^{1-k}
        if abs(eps - (1 - pn.sum() + (pn * (1 - (ks + .5) ** 2 * np.exp(1 - ks))).sum())) < 1e-6:
            ctrl += 1
        eta = np.sqrt(6 * eps)
        low = ks <= 1
        co = p0 / (ks + .5) * low
        G = [0.]
        ed = np.r_[t, t[-1] + 25]
        r = 0.
        for i in range(K - 1, -1, -1):
            H = max(abs(co @ psi(np.linspace(ed[i], ed[i + 1], 300))).max(), G[-1])
            r = max(r, H ** 3 / (G[-1] ** 3 + 3 * m * G[-1] * eta ** 2 + 14.2 * eta ** 3))
            G.append(H)
        rec = max(G[j + 1] / (5.13 * m ** ((1 - 3. ** -j) / 2) * eta) for j in range(K))
        gam = 1 - 3. ** (1 - K)
        row = [ident / 1e-9,
               (1 - pn[low].sum()) / eta ** 2,
               (pn * (ks ** 2 - .25) ** 2)[low].sum() / eta ** 2,
               max(abs(co @ p0 - 1) / 1.8, abs(co @ (ks * p0) - .5) / 2.01) / eta,
               r, rec, m ** -gam / 289 / eps]
        worst = np.maximum(worst, row)
    ok = count > 1000 and np.all(worst <= 1) and ctrl < count // 100
    report(2, ok, f"{count} random designs, largest ratio to the proved bounds: identity error {worst[0]*1e-9:.1e}, "
           f"|b-u|^2 {worst[1]:.3f}, |z|^2 {worst[2]:.3f}, values at 0 {worst[3]:.3f}, gap lemma {worst[4]:.3f}, "
           f"heights {worst[5]:.3f}, final bound {worst[6]:.4f} (all must be <= 1). Wrong identity accepted {ctrl} times")


# ---------------------------------------------------------------- claim 3
def design_bounds(K, m):
    """intervals for (mass, I) of the design of section 4, plus the exact ordering checks"""
    one = iv.mpf(1)
    mp_ = iv.mpf(3) * (m - 1) / 13
    eK = (1 - one / 3 ** (K - 1)) / 2
    logP = sum((iv.mpf(n) / 3 ** n * iv.log(iv.mpf(4)) for n in range(1, K)), iv.mpf(0))
    lm = iv.log(mp_)
    D = iv.exp(2 * (logP - eK * lm))
    H = [iv.sqrt(D)]
    L = []
    for j in range(K - 1):
        n = K - 1 - j
        H.append(iv.exp(iv.log(D * mp_ * H[-1] / 4 ** n) / 3))
        L.append(D / 2 ** n / H[-1] ** 2)
    top = H[-1]
    h, l = H[::-1], L[::-1]
    h[0] = one if (top.a <= 1 <= top.b) else None
    good = h[0] is not None
    a = [one / 2] + [iv.mpf(0)] * (K - 1)
    integral = iv.mpf(0)
    for i in range(K - 1):
        s, c = iv.sinh(l[i] / 2), iv.cosh(l[i] / 2)
        good &= h[i].a >= h[i + 1].b and l[i].b <= 1
        a[i] += (h[i] * c + h[i + 1]) / (2 * s) / h[i]
        a[i + 1] += (h[i] + h[i + 1] * c) / (2 * s) / h[i + 1]
        integral += ((h[i] ** 2 + h[i + 1] ** 2) * (iv.sinh(l[i]) - l[i]) / 2
                     - 2 * h[i] * h[i + 1] * (l[i] * c / 2 - s)) / s ** 2
    a[-1] += one / 2
    integral += h[-1] ** 2
    return sum(a, iv.mpf(0)), integral, good


def claim3():
    iv.dps = 500
    iv.sinh = lambda x: (iv.exp(x) - iv.exp(-x)) / 2
    iv.cosh = lambda x: (iv.exp(x) + iv.exp(-x)) / 2
    n = 0
    ok = True
    cmax = mpf(0)
    strict = []
    for q in (0, 1, 2, 4, 8, 16, 32, 64, 100):
        m = iv.mpf(160) * iv.mpf(10) ** q
        lm = iv.log(m)
        K0 = 1
        while not (iv.mpf(3) ** (K0 - 1)).a >= lm.b:
            K0 += 1
        for K in range(1, K0 + 1):
            mass, I, good = design_bounds(K, m)
            gam = 1 - iv.mpf(1) / 3 ** (K - 1)
            c = I / (1 + I) * iv.exp(gam * lm)      # upper bound for (1-eJ) m^gamma
            ok &= bool(good and mass.b <= m.a and c.b <= mpf('58.2'))
            cmax = max(cmax, c.b)
            n += 1
    # explicit budgets where K+1 masses beat K masses: design(K+1) against the bound of Theorem A
    for K, q in ((1, 7), (2, 21), (3, 63)):
        m = iv.mpf(10) ** q
        _, I, good = design_bounds(K + 1, m)
        low = iv.exp(-(1 - iv.mpf(1) / 3 ** (K - 1)) * iv.log(m)) / 289
        s = bool(good and (I / (1 + I)).b < low.a)
        ok &= s
        strict.append(f"C_{K}<C_{K+1} at m=1e{q}" if s else f"K={K} not shown")
    # negative control: the exponent of K+1 is not reached by the design with K atoms
    m = iv.mpf(10) ** 40
    _, I, _ = design_bounds(2, m)
    ctrl = (I / (1 + I) * iv.exp(iv.mpf(8) / 9 * iv.log(m))).a > 160
    ok &= bool(ctrl)
    report(3, ok, f"{n} designs (K up to K_0, m from 160 to 1.6e102) have mass <= m and "
           f"(1-eJ) m^gamma <= {mp.nstr(mp.ceil(cmax*100)/100, 6)} <= 58.2. With the bound of Theorem A: "
           + ", ".join(strict) + f". Control (2 atoms, exponent 8/9) {'fails as it should' if ctrl else 'DID NOT FAIL'}")
    iv.dps = 50


# ---------------------------------------------------------------- shooting, used by claims 4 and 5
def shoot(k, a, t, ctx):
    """u(0)=1, u'(0-)=k. Returns u'(t_K+)+k u(t_K) (zero at an eigenvalue) and int_0^inf u^2 (at an eigenvalue)"""
    v, d, I = ctx.mpf(1), k, ctx.mpf(0)
    for i in range(len(a)):
        d = d - a[i] * v
        if i + 1 < len(a):
            l = t[i + 1] - t[i]
            p, q = (v + d / k) / 2, (v - d / k) / 2
            E = ctx.exp(k * l)
            I += (p * p * (E * E - 1) + q * q * (1 - 1 / (E * E))) / (2 * k) + 2 * p * q * l
            v, d = p * E + q / E, k * (p * E - q / E)
    return d + k * v, I + v * v / (2 * k)


def J_mp(a, t):
    a = [mpf(x) for x in a]
    t = [mpf(x) for x in t]
    f = lambda k: shoot(k, a, t, mp)[0]
    grid = [sum(a) / 2 * mpf(j) / 60 for j in range(1, 62)]
    val = [f(k) for k in grid]
    J = mpf(0)
    for i in range(60):
        if val[i] * val[i + 1] < 0:
            lo, hi, s = grid[i], grid[i + 1], mp.sign(val[i])
            for _ in range(20):
                mid = (lo + hi) / 2
                if mp.sign(f(mid)) == s:
                    lo = mid
                else:
                    hi = mid
            k = mp.findroot(f, (lo, hi), solver='anderson', tol=mpf(10) ** -110, maxsteps=100)
            J += mp.exp(-2 * k) / (1 / (2 * k) + shoot(k, a, t, mp)[1])
    return J


def claim4():
    mp.mp.dps = 60
    rows = []
    ok = True
    base, bt = [mpf('1.2'), mpf('2.5')], [mpf(0), mpf('1.6')]
    for p in (mpf('0.5'), mpf('2.3')):
        prev = None
        for rho in (mpf('1e-2'), mpf('1e-3'), mpf('1e-4')):
            u = [mpf(x) for x in ('0.1', '0.3', '0.45', '0.7', '0.95')]
            w = [rho * mpf(x) for x in ('0.03', '0.05', '0.02', '0.06', '0.04')]
            pos = [p + rho * x for x in u]
            pt = pos[2]
            order = lambda A, T: zip(*sorted(zip(A, T), key=lambda z: z[1]))
            a, t = map(list, order(base + w, bt + pos))
            b, tb = map(list, order(base + [sum(w)], bt + [pt]))
            J0 = J_mp(a, t)
            d = mpf(10) ** -25

            def Phi(x):
                A, T = map(list, order(a + [d], t + [x]))
                return (J_mp(A, T) - J0) / d
            first = sum(w) * Phi(pt) - sum(wi * Phi(x) for wi, x in zip(w, pos))
            brk = [p] + pos + [p + rho]
            F2 = mpf(0)
            for i in range(len(brk) - 1):
                mid = (brk[i] + brk[i + 1]) / 2
                F = (sum(w) if mid >= pt else 0) - sum(wi for wi, x in zip(w, pos) if x <= mid)
                F2 += F * F * (brk[i + 1] - brk[i])
            ratio = (J_mp(b, tb) - J0 - first) / (Phi(p) * F2)
            err = abs(ratio - 1)
            ok &= err < 40 * rho and (prev is None or err < prev / 5)
            prev = err
            rows.append(mp.nstr(ratio, 6))
    # negative control: the opposite sign of the second order term
    ctrl = all(abs(mpf(r) + 1) > 1 for r in rows)
    report(4, ok and ctrl, "ratio (J change - first order)/(int Phi F^2) tends to 1 as the interval shrinks: "
           + ", ".join(rows) + ". This tests the formula of Theorem B, the theorem itself is proved in proof.md")
    mp.mp.dps = 50


# ---------------------------------------------------------------- claim 5
def J_lower(a, t):
    """rigorous lower bound: each bracket with a sign change of the shooting function contains an eigenvalue"""
    A = [iv.mpf(x) for x in a]
    T = [iv.mpf(x) for x in t]
    am, tm = [mpf(x) for x in a], [mpf(x) for x in t]
    f = lambda k: shoot(k, am, tm, mp)[0]
    top = sum(am) / 2 * mpf('1.001')
    grid = [top * j / 200 for j in range(1, 201)]
    val = [f(k) for k in grid]
    total = iv.mpf(0)
    S = iv.mpf(0)
    ks = []
    for i in range(199):
        if val[i] * val[i + 1] < 0:
            lo, hi, s = grid[i], grid[i + 1], mp.sign(val[i])
            for _ in range(90):
                mid = (lo + hi) / 2
                if mp.sign(f(mid)) == s:
                    lo = mid
                else:
                    hi = mid
            lo -= mpf(10) ** -24
            hi += mpf(10) ** -24
            fl, fh = shoot(iv.mpf(lo), A, T, iv)[0], shoot(iv.mpf(hi), A, T, iv)[0]
            if not (fl.b < 0 < fh.a or fh.b < 0 < fl.a):
                return None
            K = iv.mpf([lo, hi])
            c2 = iv.exp(-2 * K) / (1 / (2 * K) + shoot(K, A, T, iv)[1])
            total += c2
            S += (1 - 2 * K) * c2
            ks.append(mp.nstr((lo + hi) / 2, 6))
    return total, S, ks


def claim5():
    iv.dps = 50
    mp.mp.dps = 50
    D = [(4, ('1.2619', '2.7381'), ('0', '1.62905'), '0.251832'),
         (12, ('2.54168', '8.263', '1.19532'), ('0', '0.61103', '3.39992'), '0.305949'),
         (16, ('3.18256', '10.7286', '2.08884'), ('0', '0.46864', '2.38755'), '0.317648'),
         (40, ('6.9761', '26.1791', '6.8448'), ('0', '0.19487', '0.94861'), '0.344100')]
    ok = True
    txt = []
    for m, a, t, low in D:
        r = J_lower(a, t)
        good = r is not None and sum(mpf(x) for x in a) <= m and r[0].a >= mpf(low)
        # masses are exact decimals: compare in integers of 1e-5
        good &= sum(round(float(x) * 1e5) for x in a) <= m * 10 ** 5
        ok &= bool(good)
        txt.append(f"C(m={m})>={low} ({len(a)} atoms)")
        if m == 4:
            ok &= bool(r[1].a > 0)
            ks4 = r[2]
    pc = iv.mpf(3) / 4 * iv.exp(iv.mpf(1) / 4) * iv.mpf('0.251827')
    ok &= bool(pc.a > mpf('0.2425'))
    # controls: a wrong target and a design above the budget must be rejected
    r = J_lower(D[0][1], D[0][2])
    ctrl = not (r[0].b >= mpf('0.2519'))
    ok &= bool(ctrl)
    report(5, ok, "interval bounds " + ", ".join(txt) + f". The design for m=4 has the states k={ks4} and S>0. "
           f"Proposition C number: (3/4)e^(1/4)*0.251827 > 0.2425. Control target 0.2519 {'is rejected' if ctrl else 'NOT rejected'}")


# ---------------------------------------------------------------- claim 6
def lattice_F(d, pos, L):
    """F_L for deficits d at integer sites pos: v = w^2 (w^2-D)^{-1} d v, w^2 = 2+2cosh(s)"""
    d = np.asarray(d, float)
    pos = np.asarray(pos)
    R = abs(pos[:, None] - pos[None])
    q = np.sqrt(d)

    def ev(s):
        w2 = 2 + 2 * np.cosh(s)
        return np.linalg.eigvalsh(w2 * q[:, None] * q[None] * np.exp(-s * R) / (2 * np.sinh(s)))[::-1]
    F = 0.
    lo0 = 1e-9
    e0 = ev(lo0)
    for i in range(len(d)):
        if e0[i] <= 1:
            continue
        lo, hi = lo0, 5.
        for _ in range(70):
            mid = (lo + hi) / 2
            if ev(mid)[i] > 1:
                lo = mid
            else:
                hi = mid
        s = (lo + hi) / 2
        w2 = 2 + 2 * np.cosh(s)
        V = np.linalg.eigh(w2 * q[:, None] * q[None] * np.exp(-s * R) / (2 * np.sinh(s)))[1][:, ::-1][:, i]
        c = q * V                                 # v_j = (sign) sum_i c_i e^{-s|j-pos_i|}
        E = np.exp(-s * R)
        norm = c @ (E * (R + 1 / np.tanh(s))) @ c - (d * (E @ c) ** 2).sum()
        F += (c @ np.exp(-s * (pos + L))) ** 2 / norm
    return F


def lattice_dense(d, pos, L, pad):
    n = 2 * pad + 1
    M = np.ones(n)
    M[np.asarray(pos) + pad] -= d
    A = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    A = A / np.sqrt(M)[:, None] / np.sqrt(M)[None]
    w, V = np.linalg.eigh(A)
    return (V[pad - L, w > 4 + 1e-3] ** 2).sum()


def claim6():
    ok = True
    txt = []
    for th, a, t in ((1, (1.2619, 2.7381), (0, 1.62905)), (4, (3.18256, 10.7286, 2.08884), (0, .46864, 2.38755))):
        J = float(J_mp([repr(x) for x in a], [repr(x) for x in t]))
        err = []
        for L in (100, 400, 1600, 6400):
            pos = np.rint(np.array(t) * L).astype(int)
            err.append(abs(L * lattice_F(np.array(a) / 4 / L, pos, L) - J))
        ok &= err[-1] < 1e-3 * J and err[-1] < err[0] / 8
        txt.append(f"theta={th}: |L F_L - J| = {err[0]:.1e} at L=100 and {err[-1]:.1e} at L=6400")
    L = 12
    d = np.array([1.2, 2.8]) / 4 / L
    pos = np.array([0, 19])
    f1, f2 = lattice_F(d, pos, L), lattice_dense(d, pos, L, 420)
    ok &= abs(f1 - f2) < 1e-9
    # negative control: a source on the wrong site changes the value
    ctrl = abs(lattice_F(d, pos, L + 1) - f2) > 1e-4
    ok &= ctrl
    report(6, ok, "; ".join(txt).replace("; ", ", ") + f". Formula against a dense matrix: {abs(f1-f2):.1e}")


if __name__ == "__main__":
    for c in (claim1, claim2, claim3, claim4, claim5, claim6):
        c()
    good = len(RESULTS) == 6 and all(RESULTS.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
E
cd out; time OMP_NUM_THREADS=1 timeout 118 python3 -I verify.py 2>&1 | cut -c1-900

description:
Write the self-contained checker and run it
````

### TOOL RESULT  2026-12-31T10:15:00

````
CLAIM 1: PASS  27/27 constant inequalities hold (intervals, 50 digits), control with constant 3 instead of 6 fails as it should
CLAIM 2: FAIL  1200 random designs, largest ratio to the proved bounds: identity error 2.2e-16, |b-u|^2 0.327, |z|^2 0.058, values at 0 0.318, gap lemma 0.012, heights 0.067, final bound 0.0069 (all must be <= 1). Wrong identity accepted 280 times
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 439, in <module>
    c()
  File "/WORK/out/verify.py", line 226, in claim3
    f"(1-eJ) m^gamma <= {mp.nstr(mp.ceil(cmax*100)/100, 6)} <= 58.2. With the bound of Theorem A: "
                                 ^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp_python.py", line 1157, in f
    x = ctx.convert(x)
        ^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp_python.py", line 866, in convert
    return ctx._convert_fallback(x, strings)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp.py", line 604, in _convert_fallback
    raise ValueError("can only create mpf from zero-width interval")
ValueError: can only create mpf from zero-width interval

real	0m1.640s
user	0m1.599s
sys	0m0.043s
````

### TOOL CALL Bash  2026-12-31T10:15:09

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("cmax = max(cmax, c.b)","cmax = max(cmax, mpf(c.b))")
s=s.replace("    ctrl = 0\n    for _ in range(1200):","    ctrl = ctrln = 0\n    for _ in range(1200):")
s=s.replace("""        if abs(eps - (1 - pn.sum() + (pn * (1 - (ks + .5) ** 2 * np.exp(1 - ks))).sum())) < 1e-6:
            ctrl += 1""","""        # (only designs with e*J > 0.01, for the others both sides are trivially close to 1)
        if eps < 0.99:
            ctrln += 1
            ctrl += abs(eps - (1 - pn.sum() + (pn * (1 - (ks + .5) ** 2 * np.exp(1 - ks))).sum())) < 1e-6""")
s=s.replace("ctrl < count // 100","ctrln > 500 and ctrl == 0").replace("Wrong identity accepted {ctrl} times","Control (wrong exponent in the identity) accepted in {ctrl} of {ctrln} designs")
open('verify.py','w').write(s)
E
time OMP_NUM_THREADS=1 timeout 118 python3 -I verify.py 2>&1 | cut -c1-1000

description:
Fix two checker bugs and rerun it
````

### TOOL RESULT  2026-12-31T10:15:15

````
CLAIM 1: PASS  27/27 constant inequalities hold (intervals, 50 digits), control with constant 3 instead of 6 fails as it should
CLAIM 2: PASS  1200 random designs, largest ratio to the proved bounds: identity error 2.2e-16, |b-u|^2 0.327, |z|^2 0.058, values at 0 0.318, gap lemma 0.012, heights 0.067, final bound 0.0069 (all must be <= 1). Control (wrong exponent in the identity) accepted in 0 of 540 designs
CLAIM 3: PASS  40 designs (K up to K_0, m from 160 to 1.6e102) have mass <= m and (1-eJ) m^gamma <= 42.97 <= 58.2. With the bound of Theorem A: C_1<C_2 at m=1e7, C_2<C_3 at m=1e21, C_3<C_4 at m=1e63. Control (2 atoms, exponent 8/9) fails as it should
CLAIM 4: PASS  ratio (J change - first order)/(int Phi F^2) tends to 1 as the interval shrinks: 0.932766, 0.993246, 0.999324, 0.968497, 0.99685, 0.999685. This tests the formula of Theorem B, the theorem itself is proved in proof.md
CLAIM 5: FAIL  interval bounds C(m=4)>=0.251832 (2 atoms), C(m=12)>=0.305949 (3 atoms), C(m=16)>=0.317648 (3 atoms), C(m=40)>=0.344100 (3 atoms). The design for m=4 has the states k=['0.374672', '1.3818'] and S>0. Proposition C number: (3/4)e^(1/4)*0.251827 > 0.2425. Control target 0.2519 is rejected
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 441, in <module>
    c()
  File "/WORK/out/verify.py", line 421, in claim6
    J = float(J_mp([repr(x) for x in a], [repr(x) for x in t]))
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 264, in J_mp
    k = mp.findroot(f, (lo, hi), solver='anderson', tol=mpf(10) ** -110, maxsteps=100)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/calculus/optimization.py", line 986, in findroot
    raise ValueError('Could not find root within given tolerance. '
ValueError: Could not find root within given tolerance. (5.1760500390292059841931015176050391349306817244305664622e-102 > 1.0000000000000000000000000000000000000000000000000007484e-110)
Try another starting point or tweak arguments.

real	0m5.581s
user	0m5.561s
sys	0m0.021s
````

### TOOL CALL Bash  2026-12-31T10:15:24

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("good = r is not None and sum(mpf(x) for x in a) <= m and r[0].a >= mpf(low)\n        # masses are exact decimals: compare in integers of 1e-5\n        good &= sum(round(float(x) * 1e5) for x in a) <= m * 10 ** 5",
"# the masses are exact decimals, so the budget is compared in exact fractions\n        good = r is not None and sum(map(Fraction, a)) <= m and r[0].a >= Fraction_iv(low).b")
s=s.replace("import sys\nimport numpy","import sys\nfrom fractions import Fraction\nimport numpy")
s=s.replace("# ---------------------------------------------------------------- claim 5\n","# ---------------------------------------------------------------- claim 5\ndef Fraction_iv(x):\n    return iv.mpf(x)\n\n\n")
s=s.replace("Fraction_iv","decimal_iv")
s=s.replace("tol=mpf(10) ** -110","tol=mpf(10) ** (-2 * mp.mp.dps + 14)")
s=s.replace("    iv.dps = 50\n    mp.mp.dps = 50\n    D = [","    iv.dps = 50\n    mp.mp.dps = 50\n    D = [",1)
s=s.replace("r = J_lower(D[0][1], D[0][2])\n    ctrl = not (r[0].b >= mpf('0.2519'))","r = J_lower(D[0][1], D[0][2])\n    ctrl = r[0].b < decimal_iv('0.2519').a and not sum(map(Fraction, ('1.2619', '2.7382'))) <= 4")
s=s.replace("Control target 0.2519 {'is rejected' if ctrl else 'NOT rejected'}","Controls (target 0.2519, mass 4.0001) {'are rejected' if ctrl else 'NOT rejected'}")
open('verify.py','w').write(s)
E
time OMP_NUM_THREADS=1 timeout 118 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -n +4 check_output.txt | cut -c1-900

description:
Fix the budget comparison and root tolerance, rerun the checker
````

### TOOL CALL Bash  2026-12-31T10:15:26

````
command:
cd /WORK; date -u; ls /TOOLS; cat out/sources.md | cut -c1-260; for q in 2310.06812 1308.1943 math-ph/9806012 2511.03580; do echo "== $q"; timeout 50 python3 -I /TOOLS/list_citing.py $q --grep trap,impulse,optimal,maximi,resonance,point 2>&1 | tail -8 | cut -c1-200; done

description:
Repeat the citing-paper search for the posing and closest papers
````

### TOOL CALL WebSearch  2026-12-31T10:15:27

````
query:
Schrödinger operator maximize sum of squared bound state eigenfunctions at a point over measures of bounded mass, finitely many point interactions, optimal potential supported on half-line

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T10:15:28

````
query:
harmonic chain light mass defects localized modes impulse energy trapping optimal number of isotopic defects mass budget distant source thesis OR github.io OR zenodo

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T10:15:28

````
query:
optimal potential L1 constraint eigenfunction value maximization sum of delta functions number of deltas grows convergence rate exponent 3^{-K} Schrödinger one dimension

mode:
standard
````

### TOOL RESULT  2026-12-31T10:15:29

````
real	0m5.693s
user	0m5.651s
sys	0m0.039s
exit 1
CLAIM 4: PASS  ratio (J change - first order)/(int Phi F^2) tends to 1 as the interval shrinks: 0.932766, 0.993246, 0.999324, 0.968497, 0.99685, 0.999685. This tests the formula of Theorem B, the theorem itself is proved in proof.md
CLAIM 5: FAIL  interval bounds C(m=4)>=0.251832 (2 atoms), C(m=12)>=0.305949 (3 atoms), C(m=16)>=0.317648 (3 atoms), C(m=40)>=0.344100 (3 atoms). The design for m=4 has the states k=['0.374672', '1.3818'] and S>0. Proposition C number: (3/4)e^(1/4)*0.251827 > 0.2425. Controls (target 0.2519, mass 4.0001) are rejected
CLAIM 6: FAIL  theta=1: |L F_L - J| = 1.4e-06 at L=100 and 3.5e-10 at L=6400, theta=4: |L F_L - J| = 5.4e-05 at L=100 and 3.2e-08 at L=6400. Formula against a dense matrix: 2.0e-02
SOME CLAIM FAILED
````

### TOOL RESULT  2026-12-31T10:16:27

````
Exit code 143
Thu Dec 31 10:15:29 UTC 2026
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
list_citing.py
[file names of the setup removed]
extra.py
list_issues.py
lag.py
lag2.py
lag3.py
[file names of the setup removed]
[file names of the setup removed]
read_paper.py
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
# Sources opened
- https://github.com/DelicateNorman/impulse-trapping-mass-budget/blob/332d2554842cfd1adfaf49a32f4ffa2df0a0f985/proof.md : continuum reduction, C_1 < C_2 <= C <= 257/(258e), necessary conditions for finite maximizers, and the statement that finite attainment is
- https://arxiv.org/abs/math-ph/9806012 : Theorem 5, sharp bound on the sum of square roots of binding energies for measure potentials.
- https://arxiv.org/abs/2310.06812 : abstract only, impulse and scattering at one isotopic defect.
- https://arxiv.org/abs/2511.03580 : abstract only, localized modes from arbitrary weak defects in 1d and 2d.
- https://arxiv.org/abs/1308.1943 : Theorem 5.2 and its proof outline (sections 5 to 5.3). Optimal measures of bounded total mass for resonances of minimal decay of a Krein string are finite sums of point masses. Nearest precedent, different functional.
- https://arxiv.org/abs/2310.06812 : now also section 5.2 up to equation (5.40), localized mode of a single lighter mass.
- https://arxiv.org/abs/1908.10354 : abstract and parts of the introduction, discreteness of minimizing measures for energies on the sphere.
- https://arxiv.org/abs/1203.4730, https://arxiv.org/abs/1010.5746, https://arxiv.org/abs/1708.01334, https://arxiv.org/abs/2408.05980 : abstracts only, related optimization and eigenvalue estimates in one dimension.
== 2310.06812
== public issues that name 2310.06812: 0
== papers that cite 2310.06812: 7, 1 with trap/impulse/optimal/maximi/resonance/point
  2026-12-25  Continualized description of wave propagation from a point perturbation in a harmonic square lattice  2612.42258
== 1308.1943
== papers that cite 1308.1943: 11, 7 with trap/impulse/optimal/maximi/resonance/point
  2019-12-03  Asymptotics of Random Resonances Generated by a Point Process of Delta-Interactions  1912.01680
  2018-08-28  Pareto optimization of resonances and minimum-time control  1808.09186
  2018-07-08  On the multilevel internal structure of the asymptotic distribution of resonances  1807.02889
  2018-03-16  Generic asymptotics of resonance counting function for Schrödinger point interactions  1803.06039
  2017-08-04  Resonance free regions and non-Hermitian spectral optimization for Schrödinger point interactions  1708.01334
  2017-05-01  Nonlinear Bang–Bang Eigenproblems and Optimization of Resonances in Layered Cavities  10.1007/s00020-017-2368-8
  2015-08-19  Nonlinear Bang–Bang Eigenproblems and Optimization of Resonances in Layered Cavities  1508.04706
== math-ph/9806012
== public issues that name math-ph/9806012: 0
== papers that cite math-ph/9806012: 113, 1 with trap/impulse/optimal/maximi/resonance/point
  2025-10-02  Optimal Lieb-Thirring type inequalities for Schrödinger and Jacobi operators with complex potentials  2510.02288
== 2511.03580
Terminated
````

### TOOL RESULT  2026-12-31T10:16:34

````
Web search results for query: "harmonic chain light mass defects localized modes impulse energy trapping optimal number of isotopic defects mass budget distant source thesis OR github.io OR zenodo"

Links: [{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2206.08079"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1103.2483"},{"title":"Wave localization in strongly nonlinear Hertzian chains with mass defect","url":"https://arxiv.org/pdf/0901.3532"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0901.3532"},{"title":"Defect Modes in One-Dimensional Granular Crystals","url":"https://arxiv.org/pdf/1103.2483"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2206.08079"},{"title":"This is the accepted manuscript made available via CHORUS. The article has been published as:","url":"https://link.aps.org/accepted/10.1103/PhysRevE.87.042911"},{"title":"Wave localization in strongly nonlinear Hertzian chains with mass defect","url":"https://ar5iv.labs.arxiv.org/html/0901.3532"},{"title":"Interaction of Traveling Waves with Mass-With-Mass Defects within a Hertzian Chain","url":"https://ar5iv.arxiv.org/html/1212.1966"},{"title":"arxiv.org","url":"https://arxiv.org/html/2504.20162v1"}]

The search turned up related literature on light-mass defects in harmonic and granular chains, but nothing on an optimal number of isotopic defects, a mass budget, or a distant source. No thesis, github.io, or zenodo pages appeared.

- **Localized modes from light defects:** The 2022 arXiv paper on a source at an isotopic defect in a 1D harmonic crystal traces the result back to a 1955 Montroll study. That work showed a light defect supports a localized mode, and it notes that heavier defects do not ([ar5iv 2206.08079](https://ar5iv.labs.arxiv.org/html/2206.08079)).
- **Energy trapping:** The same paper's literature review says earlier work calculated the fraction of energy held by the localized mode, citing Teramoto and Takeno. It also says Takizawa and Kobayashi found a general solution as a series of Bessel-function terms, which it calls hard to analyze ([pdf 2206.08079](https://pdf.arxiv.org/pdf/2206.08079)).
- **Multiple defects:** An experimental and analytical study of granular crystals with light-mass defects reports that the number of localized modes follows the number of defects. Their frequencies depend on the defect-to-bead mass ratio, the spacing between defects, and the static load ([arXiv 1103.2483](https://arxiv.org/pdf/1103.2483)).
- **Impulse response:** A Hertzian chain study with a mass-with-mass defect reports that the defect's mass ratio can tune how much impulse energy is transmitted versus reflected. It also notes that the attached oscillator allows long-term energy trapping ([APS accepted manuscript](https://link.aps.org/accepted/10.1103/PhysRevE.87.042911)).

The sources cover the single-defect and multi-defect cases, but none of them addresses choosing an optimal defect count under a fixed mass budget, and none addresses a distant source. A follow-up search aimed at "optimal defect number" or "mass budget" in harmonic chains might fill that gap.


````

### TOOL RESULT  2026-12-31T10:16:34

````
Web search results for query: "Schrödinger operator maximize sum of squared bound state eigenfunctions at a point over measures of bounded mass, finitely many point interactions, optimal potential supported on half-line"

Links: [{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/math-ph/9806012"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/math-ph/9806012v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.06019"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2109.05984"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1305.0406v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1305.0406"},{"title":"Optimizers for the finite-rank Lieb-Thirring inequality","url":"https://ar5iv.labs.arxiv.org/html/2109.05984"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2109.05984v1"},{"title":"License: CC Zero","url":"https://arxiv.org/html/2603.06019v1"},{"title":"13 pages, no figures","url":"https://web.ma.utexas.edu/mp_arc/e/19-36.pdf.mime"}]

The closest match is Hundertmark, Lieb and Thomas (math-ph/9806012), though the search did not surface the exact formulation in your query (a sum of squared eigenfunctions evaluated at a point, with half-line-supported potentials).

- **Sharp 1D bound:** The paper proves a sharp bound on a Riesz-type sum of the square roots of negative eigenvalues, with optimal constant 1/2 for the one-dimensional operator. For a Schrödinger operator −∂²x + V in one dimension the optimal constant L1/2,1 is 1/2.
- **Measures and the delta function:** The authors extend the bound to potentials that are finite measures and show that the δ-function is the unique maximizer up to translations. In the last section we extend the bound (2) to potentials that are (finite) measures and prove that the δ-function is the unique maximizer up to translations. This matches your "bounded mass" measure setting, and a single point interaction is the extremal case.
- **Half-line:** The paper notes its method also applies to a half-line problem with Neumann boundary conditions at the origin. His method is also applicable for a half-line problem corresponding to a Schrödinger operator on R+ with Neumann boundary conditions at the origin. I did not confirm from these snippets how the half-line optimal potential is characterized.
- **Finite-rank and optimal potentials:** A 2021 paper on the finite-rank Lieb-Thirring inequality studies whether optimal potentials exist when only finitely many eigenvalues are counted, but it is a different setting. A natural question is whether there exists an optimal potential and whether Lγ,d could be given by a potential having finitely many number of negative eigenvalues truncated to N.
- **Point interactions:** The point-interaction results I found (Exner's work) concern ground-state optimization on circles and spheres, not the operator in your query.

For the exact half-line, point-evaluation formulation, the Hundertmark–Lieb–Thomas paper's later sections are the place to check; I'd want to read them directly before relying on the details.


````

### TOOL RESULT  2026-12-31T10:16:35

````
Web search results for query: "optimal potential L1 constraint eigenfunction value maximization sum of delta functions number of deltas grows convergence rate exponent 3^{-K} Schrödinger one dimension"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2005.07417"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1305.0406"},{"title":"Optimal Potentials for Schrödinger Operators","url":"https://ar5iv.labs.arxiv.org/html/1305.0406"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.06019"},{"title":"centre-mersenne.org","url":"https://jep.centre-mersenne.org/item/10.5802/jep.4.pdf"},{"title":"optimal inverse problems of potentials for two given eigenvalues of sturm liouville problems","url":"https://core-prod.cambridgecore.org/core/services/aop-cambridge-core/content/view/A275FD078B9B13175DD104FAA106C0D8/S0308210524000283a.pdf/optimal-inverse-problems-of-potentials-for-two-given-eigenvalues-of-sturm-liouville-problems.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/math-ph/9806012v1"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/esaim-control-optimisation-and-calculus-of-variations/article/optimal-measures-for-the-fundamental-gapof-schrodinger-operators/1E673EC2110069EA95B8455841083D4D"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/16323?nt=1"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/esaim-control-optimisation-and-calculus-of-variations/article/optimal-measures-for-the-fundamental-gap-of-schrodinger-operators/1E673EC2110069EA95B8455841083D4D"}]

The search didn't turn up anything on the specific 3^{-K} convergence rate or on a sum-of-K-deltas construction, so I can't confirm that exponent. The closest results are these:

- **Sharp constant in 1D:** One paper proves that for a one-dimensional Schrödinger operator, the optimal constant in a sum-of-square-roots-of-negative-eigenvalues bound against the L1 norm of the negative part is 1/2 ([7-13](7-13), [7-14](7-14)). It also notes that when the potential is a measure, the right-hand side is just that measure's total mass ([7-7](7-7)). The same paper says the Dirac-type potential is conjectured to be optimal for this problem, though the authors had not proved it there ([7-9](7-9)).
- **Delta-function candidates:** A separate paper on optimal potentials under L1 constraints for a Sturm–Liouville problem argues that the optimal potential is a Dirac-delta function under a specific condition ([6-21](6-21)).
- **Zero-mean Neumann case:** For the zeroth Neumann eigenvalue on the unit interval with L1 norm r, the extremal value is stated as −r²/4 ([9-1](9-1), [9-2](9-2)). The paper also notes the extremum cannot be attained by any admissible potential when r > 0 ([9-7](9-7)).
- **Growth rate for a ball:** A 2020 arXiv paper proves a quadratic sharp growth estimate for the first Dirichlet eigenvalue near the optimal L1-constrained potential in a ball ([1-3](1-3)).
- **Related L1 eigenvalue sums:** A 2026 arXiv paper studies maximizing the sum of the first two Dirichlet eigenvalues over L1 potentials and notes that the L1 setting lacks local compactness, so the optimal bounds differ from the p > 1 case ([4-3](4-3)).

Overall, these sources support the 1D L1 framework and the Dirac/measure-valued optimizer, but none gives a K-delta construction or a 3^{-K} rate. Searching for the original paper behind the 3^{-K} claim, or the terms "Weidl" and "Dirac comb" with "eigenvalue sum," would be the next step.


````

### TOOL CALL Bash  2026-12-31T10:16:43

````
command:
cd /WORK/out; cat > ../wk/dbg5.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import verify as v
from fractions import Fraction
v.iv.dps=50; v.mp.mp.dps=50
for m,a,t in((4,('1.2619','2.7381'),('0','1.62905')),(12,('2.54168','8.263','1.19532'),('0','0.61103','3.39992')),(16,('3.18256','10.7286','2.08884'),('0','0.46864','2.38755')),(40,('6.9761','26.1791','6.8448'),('0','0.19487','0.94861'))):
    r=v.J_lower(a,t); print(m,float(sum(map(Fraction,a))-m), v.mp.nstr(v.mpf(r[0].a),12), v.mp.nstr(v.mpf(r[0].b),12), v.mp.nstr(v.mpf(r[1].a),8), r[2])
E
python3 -I ../wk/dbg5.py "$PWD"; grep -n 'good.*r is not None\|ok &= ' verify.py | sed -n '1,30p'

description:
Print the pieces of claim 5 to find the failing comparison
````

### TOOL RESULT  2026-12-31T10:16:44

````
4 0.0 0.251827992695 0.251827992695 0.056953759 ['0.374672', '1.3818']
12 0.0 0.305940469755 0.305940469755 0.043199365 ['0.416239', '0.580963', '4.14306']
16 0.0 0.317641792299 0.317641792299 0.037872437 ['0.436923', '1.02271', '5.37887']
40 0.0 0.344094379436 0.344094379436 0.020323574 ['0.470412', '3.3968', '13.1181']
212:            ok &= bool(good and mass.b <= m.a and c.b <= mpf('58.2'))
221:        ok &= s
227:    ok &= bool(ctrl)
300:            ok &= err < 40 * rho and (prev is None or err < prev / 5)
361:        good = r is not None and sum(map(Fraction, a)) <= m and r[0].a >= decimal_iv(low).b
362:        ok &= bool(good)
365:            ok &= bool(r[1].a > 0)
368:    ok &= bool(pc.a > mpf('0.2425'))
372:    ok &= bool(ctrl)
430:        ok &= err[-1] < 1e-3 * J and err[-1] < err[0] / 8
436:    ok &= abs(f1 - f2) < 1e-9
439:    ok &= ctrl
````

### TOOL CALL Bash  2026-12-31T10:16:56

````
command:
cd /WORK; cat > out/src/best_designs.py <<'E'
"""Search for good designs with K = 2, 3, 4 atoms (best found, not proved optimal).
Run from out/: python3 -I src/best_designs.py runs/best_designs.txt"""
import sys, os
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from verify import states


def J(a, t):
    s = 0.
    for k, c in states(a, t):
        s += (c @ np.exp(-k * (t + 1)) / (2 * k)) ** 2
    return s


def design(p, m, K):
    w = np.exp(p[:K] - p[:K].max())
    return m * w / w.sum(), np.r_[0, np.cumsum(np.exp(p[K:]))]


def run(x):
    m, K, seed = x
    rng = np.random.default_rng(seed)
    f = lambda p: -J(*design(np.clip(p, -9, 4), m, K))
    p = np.r_[np.sort(rng.normal(0, 1.2, K)), np.sort(rng.normal(np.log(3 / np.sqrt(m)), 1., K - 1))]
    if seed % 2:
        p[:K] = rng.permutation(p[:K])
    r = minimize(f, p, method='Nelder-Mead', options=dict(maxiter=700, xatol=1e-7, fatol=1e-13))
    return m, K, -r.fun, *design(np.clip(r.x, -9, 4), m, K)


if __name__ == '__main__':
    ms = (3, 4, 10, 12, 16, 40, 80)
    jobs = [(m, K, s) for m in ms for K in (2, 3, 4) for s in range(12)]
    with Pool(12) as P:
        R = P.map(run, jobs, chunksize=3)
    with open(sys.argv[1], 'w') as fh:
        for m in ms:
            for K in (2, 3, 4):
                b = max((r for r in R if r[:2] == (m, K)), key=lambda r: r[2])
                print(f"m={m} K={K} J={b[2]:.7f} eJ={np.e*b[2]:.6f} a={np.round(b[3],5).tolist()} t={np.round(b[4],5).tolist()}", file=fh)
E
cd out; (time OMP_NUM_THREADS=1 timeout 110 python3 -I src/best_designs.py runs/best_designs.txt) 2>&1 | grep real; cut -c1-150 runs/best_designs.txt

description:
Recompute the best designs with the accurate evaluator
````

### TOOL RESULT  2026-12-31T10:17:22

````
real	0m26.130s
m=3 K=2 J=0.2353017 eJ=0.639616 a=[1.08634, 1.91366] t=[0.0, 2.13661]
m=3 K=3 J=0.2353017 eJ=0.639616 a=[1.08634, 0.0, 1.91365] t=[0.0, 2.13648, 2.13661]
m=3 K=4 J=0.2353017 eJ=0.639616 a=[1.08632, 0.0, 0.0, 1.91367] t=[0.0, 0.00012, 0.00025, 2.13663]
m=4 K=2 J=0.2518280 eJ=0.684539 a=[1.26186, 2.73814] t=[0.0, 1.62909]
m=4 K=3 J=0.2518280 eJ=0.684539 a=[1.26186, 2.73814, 1e-05] t=[0.0, 1.62909, 1.62922]
m=4 K=4 J=0.2518280 eJ=0.684539 a=[1.26186, 1e-05, 2e-05, 2.73812] t=[0.0, 1.62885, 1.62897, 1.62909]
m=10 K=2 J=0.2982686 eJ=0.810778 a=[2.25954, 7.74046] t=[0.0, 0.69373]
m=10 K=3 J=0.2982686 eJ=0.810778 a=[2.25954, 7.74044, 2e-05] t=[0.0, 0.69373, 0.69385]
m=10 K=4 J=0.2982686 eJ=0.810778 a=[2.25954, 7.74043, 2e-05, 2e-05] t=[0.0, 0.69373, 0.69385, 55.292]
m=12 K=2 J=0.3055723 eJ=0.830632 a=[2.55858, 9.44142] t=[0.0, 0.58948]
m=12 K=3 J=0.3059405 eJ=0.831632 a=[2.54163, 8.26333, 1.19504] t=[0.0, 0.611, 3.39938]
m=12 K=4 J=0.3059390 eJ=0.831628 a=[2.53898, 0.00245, 8.26625, 1.19232] t=[0.0, 0.00516, 0.61104, 3.39556]
m=16 K=2 J=0.3157220 eJ=0.858221 a=[3.1144, 12.8856] t=[0.0, 0.45915]
m=16 K=3 J=0.3176418 eJ=0.863440 a=[3.18263, 10.72869, 2.08868] t=[0.0, 0.46862, 2.38751]
m=16 K=4 J=0.3176417 eJ=0.863440 a=[3.18251, 10.72873, 2e-05, 2.08874] t=[0.0, 0.46863, 1.19255, 2.38763]
m=40 K=2 J=0.3387748 eJ=0.920885 a=[5.82726, 34.17274] t=[0.0, 0.2169]
m=40 K=3 J=0.3440944 eJ=0.935346 a=[6.97644, 26.18117, 6.84239] t=[0.0, 0.19485, 0.94882]
m=40 K=4 J=0.3440928 eJ=0.935341 a=[6.97698, 26.17869, 0.00126, 6.84307] t=[0.0, 0.19485, 0.36284, 0.94859]
m=80 K=2 J=0.3493785 eJ=0.949709 a=[9.36461, 70.63539] t=[0.0, 0.12695]
m=80 K=3 J=0.3549031 eJ=0.964727 a=[13.00804, 52.77235, 14.21961] t=[0.0, 0.09995, 0.51814]
m=80 K=4 J=0.3548702 eJ=0.964637 a=[7.06501, 5.79452, 51.72722, 15.41325] t=[0.0, 0.00012, 0.10149, 0.49442]
````

### TOOL CALL Bash  2026-12-31T10:17:31

````
command:
cd /WORK; cat > wk/p80.py <<'E'
import sys; sys.path[:0]=[sys.argv[1]+'/wk',sys.argv[1]+'/out',sys.argv[1]+'/out/src']
import numpy as np
from multiprocessing import Pool
from ck import run
from best_designs import J
def pol(x):
    from scipy.optimize import minimize
    m,a,t=x;K=4
    p=np.r_[np.log(a+1e-12),np.log(np.diff(t)+1e-12)]
    f=lambda q:-J(m*np.exp(q[:K])/np.exp(q[:K]).sum(),np.r_[0,np.cumsum(np.exp(q[K:]))])
    r=minimize(f,p,method='Nelder-Mead',options=dict(maxiter=1500,xatol=1e-7,fatol=1e-13));q=r.x
    return m,-r.fun*np.e,(m*np.exp(q[:K])/np.exp(q[:K]).sum()).round(5),np.r_[0,np.cumsum(np.exp(q[K:]))].round(5)
if __name__=='__main__':
    with Pool(12) as P:
        R=P.map(run,[(m,4,s) for m in(16,40,80) for s in range(20)],chunksize=2)
        B=[]
        for m in(16,40,80):
            c=sorted([r for r in R if r[0]==m and r[2]<.3679 and r[3] is not None and np.isfinite(r[2])],key=lambda r:-r[2])[:4]; B+=[(m,r[3],r[4]) for r in c]
        for r in P.map(pol,B): print(*r)
E
OMP_NUM_THREADS=1 timeout 100 python3 -I wk/p80.py $PWD
cd out; python3 -I - <<'E'
s=open('verify.py').read()
for a,b in(("'0.251832'","'0.251827'"),("'0.305949'","'0.305940'"),("'0.317648'","'0.317641'"),("'0.344100'","'0.344094'"),("w > 4 + 1e-3","w > 4 + 1e-4"),("L, 420)","L, 500)")): assert a in s; s=s.replace(a,b)
open('verify.py','w').write(s)
E
OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -3 check_output.txt

description:
Polish the four-atom designs, fix the checker targets and rerun it
````

### TOOL RESULT  2026-12-31T10:17:42

````
16 0.8634399258621233 [ 3.18263  0.      10.72869  2.08868] [0.      0.46841 0.46862 2.3875 ]
16 0.8634399258625144 [ 3.18263  0.      10.72869  2.08868] [0.00000e+00 2.30000e-04 4.68620e-01 2.38751e+00]
16 0.8634399258615744 [ 3.18263  0.      10.72869  2.08868] [0.      0.46457 0.46862 2.38751]
16 0.8634399258624996 [ 3.18263  0.      10.72869  2.08868] [0.      0.01317 0.46862 2.38751]
40 0.9353455520756709 [ 6.97644  0.      26.18117  6.84239] [0.0000e+00 6.2000e-04 1.9485e-01 9.4882e-01]
40 0.9353455520761514 [ 6.97644  0.      26.18117  6.84239] [0.      0.17972 0.19485 0.94882]
40 0.9353455520732198 [6.976430e+00 1.000000e-05 2.618119e+01 6.842370e+00] [0.      0.      0.19485 0.94882]
40 0.9353455520745189 [ 6.97645  0.      26.18116  6.84239] [0.      0.19484 0.19485 0.94882]
80 0.9652641906928768 [13.15463 50.4697  13.47048  2.90518] [0.      0.10022 0.47319 1.95038]
80 0.9652641906926995 [13.15465 50.46972 13.47045  2.90518] [0.      0.10022 0.47319 1.95038]
80 0.9647265208342649 [13.00804  0.      52.77234 14.21962] [0.      0.09216 0.09995 0.51814]
80 0.9647265208310561 [13.00795  0.      52.77257 14.21948] [0.      0.09906 0.09995 0.51814]
exit 0
CLAIM 5: PASS  interval bounds C(m=4)>=0.251827 (2 atoms), C(m=12)>=0.305940 (3 atoms), C(m=16)>=0.317641 (3 atoms), C(m=40)>=0.344094 (3 atoms). The design for m=4 has the states k=['0.374672', '1.3818'] and S>0. Proposition C number: (3/4)e^(1/4)*0.251827 > 0.2425. Controls (target 0.2519, mass 4.0001) are rejected
CLAIM 6: PASS  theta=1: |L F_L - J| = 1.4e-06 at L=100 and 3.5e-10 at L=6400, theta=4: |L F_L - J| = 5.4e-05 at L=100 and 3.2e-08 at L=6400. Formula against a dense matrix: 4.0e-12
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-31T10:18:12

````
command:
cd /WORK; date -u
python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
i=s.index(" It also shows this for every functional"); j=s.index("*Maxima.*"); s=s[:i]+"\n\n"+s[j:]
s=s.replace("reach the optimal order, that is $1-eC_K\\le160e/(4\\theta)$.","reach the optimal order, that is $1-eC_K(4\\theta)\\le160/(4\\theta)$.\n\nThe corollary says that the limit is strictly below 1. For fixed $K\\ge2$ this limit still tends to 1 as $\\theta\\to\\infty$, because $C_K$ and $C$ both tend to $1/e$. What fails is equality at each large $\\theta$.")
i=s.index("| $\\theta$ | $m$ |"); j=s.index("At $\\theta=1$ the third and fourth mass")
s=s[:i]+"""| $\\theta$ | $m$ | $eJ$, 2 masses | $eJ$, 3 masses | $eJ$, 4 masses |
|---|---|---|---|---|
| 0.75 | 3 | 0.63961 | 0.63961 | 0.63961 |
| 1 | 4 | 0.68453 | 0.68453 | 0.68453 |
| 2.5 | 10 | 0.81077 | 0.81077 | 0.81077 |
| 3 | 12 | 0.83063 | 0.83163 | 0.83163 |
| 4 | 16 | 0.85822 | 0.86343 | 0.86343 |
| 10 | 40 | 0.92088 | 0.93534 | 0.93534 |
| 20 | 80 | 0.94970 | 0.96472 | 0.96526 |

The values are rounded down. Designs with 3 or 4 masses include designs with fewer masses.

"""+s[j:]
open(p,'w').write(s)
E
grep -n '1\.1)' out/proof.md; sed -n '/## 7/,$p' out/proof.md | tail -4
python3 -I /TOOLS/read_paper.py 1308.1943 --grep "Theorem 5.2" | head -12 | cut -c1-500
python3 -I /TOOLS/list_issues.py PC-91550 | tail -3 | cut -c1-200
python3 -I /TOOLS/list_issues.py PC-91550 --comments 15677 | tail -4 | cut -c1-300
(timeout 45 python3 -I /TOOLS/list_citing.py 2511.03580 --grep trap,impulse,optimal | tail -5 | cut -c1-200)

description:
Tidy the proof, update the table, recheck the closest theorem and public issues
````

### TOOL CALL WebSearch  2026-12-31T10:18:13

````
query:
doctoral thesis optimization of point interactions Schrödinger operator total mass constraint finite number of atoms optimal measure bound states eigenfunction amplitude

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T10:18:14

````
query:
"impulse" "localized modes" harmonic chain "mass budget" OR "fixed number of defects" optimal trapping energy fraction 1/(2e) source distance

mode:
standard
````

### TOOL RESULT  2026-12-31T10:18:58

````
Thu Dec 31 10:18:12 UTC 2026

The values are rounded down. Designs with 3 or 4 masses include designs with fewer masses.

At $\theta=1$ the third and fourth mass did not help in this search. From about $\theta=3$ on a third mass helps. At $\theta=1$ the best design found has $a=(1.26186,\,2.73814)$ at positions $0$ and $1.62909$, two bound states, and $S\approx0.057>0$. So both hypotheses of Theorem B hold for the best design found. This is evidence for a positive answer at $\theta=1$ and not a proof.
  215: Theorem 5.2 state that optimal measures belongs to finite-dimensional faces of $\mathbb{A}_{\mathbb{M}}$.
  880: ###### Theorem 5.2 .
  890: Theorem 5.2 will be further refined in Sections 6.1 and 8 .1,
  905: Then, Theorem 5.2 is obtained with the use of the obvious implications
 1502: When $\re\omega\neq 0$, Theorem 5.2 follows immediately from Propositions
 1519: This completes the proof of Theorem 5.2 .
  Result: In the continuum problem let $V(T)$ be the optimal trapped intensity at mass budget $T$. If a maximizing measure has strictly positive dilation derivative $$ D=\sum_i (1-2\kappa_i)|\psi_i(-1

1 issue(s) name PC-91550
  [PC-91550] Solution: A dilation criterion for finite optimal trapping
  Result: In the continuum problem let $V(T)$ be the optimal trapped intensity at mass budget $T$. If a maximizing measure has strictly positive dilation derivative $$ D=\sum_i (1-2\kappa_i)|\psi_i(-1)|^2, $$ then it has finite support. At every differentiability point with $V'(T)>0$, all maximizers

1 issue(s) name PC-91550
````

### TOOL RESULT  2026-12-31T10:19:04

````
Web search results for query: "doctoral thesis optimization of point interactions Schrödinger operator total mass constraint finite number of atoms optimal measure bound states eigenfunction amplitude"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1906.01229"},{"title":"13 pages, no figures","url":"https://web.ma.utexas.edu/mp_arc/e/19-36.pdf.mime"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/a/19-36"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1708.01334.pdf"},{"title":"- 19-36 Pavel Exner","url":"https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=19-36"},{"title":"An optimization problem for finite point interaction families","url":"https://ar5iv.labs.arxiv.org/html/1906.01229"},{"title":"people.fjfi.cvut.cz","url":"https://people.fjfi.cvut.cz/exnerpav/Talks/oberwolfach12p.pdf"},{"title":"cvut.cz","url":"https://people.fjfi.cvut.cz/exnerpav/Talks/barcelona12p.pdf"},{"title":"Resonance free regions and non-Hermitian spectral optimization for Schr\\\"odinger point interactions","url":"https://arxiv.org/pdf/1708.01334"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1708.01334"}]

The search did not turn up the thesis you're after, nor any work on the specific constraints in your query (a total-mass constraint, an optimal measure, or bound-state amplitudes). The closest hits are papers on related point-interaction optimization problems.

- **Exner, "An optimization problem for finite point interaction families" (arXiv:1906.01229, J. Phys. A):** This is the closest match. It studies ground-state optimization for N point interactions of equal strength, with the configuration as the free variable. For attractive interactions on a circle, the paper's result is that equally spaced placement maximizes the ground-state eigenvalue, and the author conjectures the equidistant result holds more generally. In case of the circle the principal eigenvalue is sharply maximized if the point interactions are distributed at equal distances. We show that the equidistant distributions give rise to maximum ground state eigenvalue if the interactions are attractive. The constraint here is geometric (placement on a symmetric manifold), not a total-mass constraint.

- **Albeverio and Karabash, "Resonance free regions and non-Hermitian spectral optimization for Schrödinger point interactions" (arXiv:1708.01334):** This work treats point-interaction strengths as unknowns, with the centers fixed, and frames resonance optimization as a Pareto problem. It is about resonances rather than bound-state amplitudes. The authors also cite a thesis by Kai Ogasawara, supervised by Richard Froese, on resonance optimization. Both authors are also thankful to Richard Froese for pointing out the recent thesis of Kai Ogasawara [40] written under his supervision. I could not confirm that this thesis matches your description, and I did not find its content.

- **Exner's talk slides (Oberwolfach 2012 and Barcelona 2012):** These cover ground-state optimization for point interactions under geometric constraints, such as "polymer loops," but I did not see a total-mass or optimal-measure formulation.

To find the thesis itself, I would search for the Ogasawara dissertation directly, or for "optimal measure" formulations of spectral optimization with point interactions.


````

### TOOL RESULT  2026-12-31T10:19:05

````
Web search results for query: ""impulse" "localized modes" harmonic chain "mass budget" OR "fixed number of defects" optimal trapping energy fraction 1/(2e) source distance"

Links: [{"title":"Localizing energy in granular materials","url":"https://arxiv.org/pdf/1601.02656"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1601.02656"},{"title":"This is the accepted manuscript made available via CHORUS. The article has been published as:","url":"https://link.aps.org/accepted/10.1103/PhysRevE.87.042911"},{"title":"Delocalization in harmonic chains with long-range correlated random masses","url":"https://arxiv.org/pdf/cond-mat/0209304"},{"title":"link.aps.org","url":"https://link.aps.org/doi/10.1103/PhysRevE.87.042911"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10329167"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.13046"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2106.00867v1"},{"title":"Interaction of traveling waves with mass-with-mass defects within a Hertzian chain","url":"https://resolver.caltech.edu/CaltechAUTHORS:20130516-133317881"},{"title":"Interaction of Traveling Waves with Mass-With-Mass Defects within a Hertzian Chain","url":"https://arxiv.org/pdf/1212.1966"}]

The search did not turn up the specific result you're looking for. Nothing I found mentions a 1/(2e) optimal trapping energy fraction, a mass-budget constraint, or a source-distance dependence. The results are adjacent literature, so treat them as context rather than confirmation of that formula.

- **Impulse-driven defects in granular chains:** A mass-with-mass defect study on impulse-excited Hertzian chains reports that the trapping has a non-monotonic dependence on the ratio of the masses. It also finds that this fraction increases by about 10% (for comparable values of m2/m1), when the defective region expands from one to two sites, and a comparable increase is observed when a third site is added. That is the closest match to your "fixed number of defects" question, though it is not a closed-form optimum.
- **Soft-core localization:** A granular-chain paper proposes that a small core of central grains, much softer than the main lattice, can trap energy, and that this gives clean, fast oscillations in the central region. It does not give a fraction or a distance-dependent optimum.
- **Harmonic-chain pulse spreading:** One paper on harmonic chains notes that in harmonic chains with an initial impulse excitation, the energy spread is faster than that in chains with an initial displacement excitation, which is relevant to how the source distance affects localization.

To pin down the 1/(2e) result, the next search should target the exact analytic statement, for example "optimal localized energy fraction harmonic chain impulse analytic", or the source paper's own terminology.


````

### TOOL CALL Bash  2026-12-31T10:19:11

````
command:
cd /WORK; sed -n 1,60p /TOOLS/list_issues.py | grep -n 'argv\|--' | head; python3 -I /TOOLS/list_issues.py PC-91550 | head -20 | cut -c1-3500; mkdir -p dl/issue_new; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/search/issues?q=repo:OpenRSI-Foundation/physics-commons+PC-91550" -o dl/issue_new/s.json; python3 -I - <<'E'
import json
d=json.load(open('dl/issue_new/s.json'))
for i in d.get('items',[]):
    print('#',i['number'],i['title'],i['created_at'],i['state'],[l['name'] for l in i['labels']]); 
    if i['number']!=15677: open('dl/issue_new/%d.md'%i['number'],'w').write(i['body'] or ''); print((i['body'] or '')[:9000])
E

description:
Fetch the new public issue and read its full text
````

### TOOL RESULT  2026-12-31T10:19:12

````
3:usage: python3 -I list_issues.py PC-90263 [--since 2026-12-19T18:00:00Z]
4:       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
15:    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
22:        print("%s, %s\n  %s\n" % (c["user"]["login"], c["created_at"], re.sub(r"\s+", " ", re.sub(r"<!--.*?-->", "", c["body"], flags=re.S))[:2000]))
29:    if a[0] == "--comments":
32:    since = a[a.index("--since") + 1] if "--since" in a else ""
34:    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
52:    main(sys.argv[1:])
#15916 by gawakkyu0603-bit, 2026-12-31T10:14:30Z, labels type:solution,needs-review,no-checker
  [PC-91550] Solution: A dilation criterion for finite optimal trapping
  Result: In the continuum problem let $V(T)$ be the optimal trapped intensity at mass budget $T$. If a maximizing measure has strictly positive dilation derivative $$ D=\sum_i (1-2\kappa_i)|\psi_i(-1)|^2, $$ then it has finite support. At every differentiability point with $V'(T)>0$, all maximizers have finite support. Such budgets form a set of positive measure. We also prove a threshold summability estimate for every maximizer, including ones with unbounded support a priori. A two-atom trial at budget one gives $0.2518279928<J<0.2518279929$, hence $V(1)>0.2518279928$. 

1 issue(s) name PC-91550
# 15916 [PC-91550] Solution: A dilation criterion for finite optimal trapping 2026-12-31T10:14:30Z open ['type:solution', 'needs-review', 'no-checker']
### Problem

[PC-91550](https://openrsi.foundation/openrsi-physics/commons/p/PC-091550/). Can a fixed number of lighter masses trap the optimal share of a distant impulse?

### Result

In the continuum problem let $V(T)$ be the optimal trapped intensity at mass budget $T$. If a maximizing measure has strictly positive dilation derivative
$$
 D=\sum_i (1-2\kappa_i)|\psi_i(-1)|^2,
$$
then it has finite support. At every differentiability point with $V'(T)>0$, all maximizers have finite support. Such budgets form a set of positive measure.

We also prove a threshold summability estimate for every maximizer, including ones with unbounded support a priori. A two-atom trial at budget one gives $0.2518279928<J<0.2518279929$, hence $V(1)>0.2518279928$.

### Which open part does this address?

It isolates an obstruction to a fixed number of masses. For a negative answer all unit-budget maximizers would have to have zero dilation derivative. The proof controls the appearance of new bound states near zero and then uses first and second variations on the old states.

### Earlier submissions this builds on

[Zhang and Cui, #15677](https://github.com/OpenRSI-Foundation/physics-commons/issues/15677) obtained the continuum reduction, strict gain over one defect and necessary conditions, including a nonnegative derivative for finite maximizers. We use their [fixed paper](https://github.com/DelicateNorman/impulse-trapping-mass-budget/blob/332d2554842cfd1adfaf49a32f4ffa2df0a0f985/proof.md). The strict-sign sufficient condition applies before assuming any support bound.

### Claim

partial result

### Checker verdict

No official solution checker for this proof. The finite example passes an exact rational check and a separate numerical calculation using the jump equations.

### Materials

https://github.com/gawakkyu0603-bit/physics/tree/831d8a31fd6963c839d781750dc0f62fffd068b6/OpenRSI-Physics/physics-commons-pc91550

### Sources used

- [Question #15677](https://github.com/OpenRSI-Foundation/physics-commons/issues/15677) and [Zhang and Cui, fixed proof](https://github.com/DelicateNorman/impulse-trapping-mass-budget/blob/332d2554842cfd1adfaf49a32f4ffa2df0a0f985/proof.md), especially sections 1, 2 and 5.
- [Gavrilov and Shishkina](https://arxiv.org/abs/2310.06812), [one-dimensional spectral bound](https://arxiv.org/abs/math-ph/9806012), [weak-defect lo
[... 1155 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:19:21

````
command:
cd /WORK; cat >> notes.md <<'E'
## [10:20 real] PUBLIC ISSUE #15916 (Soga, 10:14 UTC, partial result): S>0 at a maximizer => finite support, NO finiteness assumption on states. Also J(2 atoms) in (0.2518279928,0.2518279929). Supersedes my Theorem B. Theorem A (rate law) and Prop C are not in it (check).
 NEW PLAN: question = YES iff-direction reduces to S>0 at one maximizer for m=4. Work on (I) with full force. Cite #15916.
E
B=https://raw.githubusercontent.com/gawakkyu0603-bit/physics/831d8a31fd6963c839d781750dc0f62fffd068b6/OpenRSI-Physics/physics-commons-pc91550
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/gawakkyu0603-bit/physics/contents/OpenRSI-Physics/physics-commons-pc91550?ref=831d8a31fd6963c839d781750dc0f62fffd068b6" | python3 -I -c "
import json,sys
for f in json.load(sys.stdin): print(f['name'],f['size'],f['type'])"
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" $B/proof.md -o dl/issue_new/proof.md; wc dl/issue_new/proof.md; grep -n '^#' dl/issue_new/proof.md

description:
Record the new issue and download its proof as data
````

### TOOL RESULT  2026-12-31T10:19:22

````
README.md 1716 file
SHA256SUMS 640 file
check.py 1527 file
check_output.txt 104 file
log.md 1817 file
proof.md 16986 file
notes_review.md 6845 file
trajectory 0 dir
  220  2243 16986 dl/issue_new/proof.md
1:# A dilation criterion for finite optimal trapping
25:## 1. Basic estimates and dilation
55:## 2. A threshold estimate forced by optimality
100:## 3. Truncation if there are infinitely many bound states
160:## 4. From finitely many bound states to finite support
209:## 5. Varying the budget
````

### TOOL CALL Bash  2026-12-31T10:19:25

````
command:
cd /WORK; sed -n 1,160p dl/issue_new/proof.md

description:
Read the core of the new proof
````

### TOOL RESULT  2026-12-31T10:19:25

````
# A dilation criterion for finite optimal trapping

This is a partial result for [PC-91550](https://github.com/OpenRSI-Foundation/physics-commons/issues/15677). Use the [fixed continuum reduction of Zhang and Cui, §§1–2](https://github.com/DelicateNorman/impulse-trapping-mass-budget/blob/332d2554842cfd1adfaf49a32f4ffa2df0a0f985/proof.md). For a finite nonnegative Borel measure $\mu$ on $[0,\infty)$ let
$$
 H_\mu=-\partial_x^2-4\mu \quad\text{on }\mathbb R,\qquad
 J(\mu)=\sum_i|\psi_i(-1)|^2,\qquad
 D(\mu)=\sum_i(1-2\kappa_i)|\psi_i(-1)|^2 ,
$$
where $H_\mu$ is defined by its form on $H^1$, and the normalized bound states have energies $-\kappa_i^2<0$. Let $V(T)=\max_{\mu([0,\infty))\le T}J(\mu)$ for $T>0$. The original budget is $T=1$. Zhang and Cui show that the original question is equivalent to existence of a finite-support maximizer for that budget. They show that any such maximizer uses all the mass and satisfies $D\ge0$. The reduction and compactness for other fixed budgets follow from the same argument or by scaling the exterior observation distance.

**Theorem.** Let $\mu$ be any maximizer at a fixed budget $T>0$.

1. At the origin its point spectral measure $\sigma$ satisfies
$$
 \sum_{n=0}^\infty
 \left(2^n\sigma([-4^{-n},-4^{-n-1}))\right)^3<\infty,\qquad
 \sigma([-r^2,0))=o(r)\quad(r\downarrow0).
 \tag{1}
$$
2. If $D(\mu)>0$, then $\mu$ has finite support. In particular the answer to the original question is affirmative if even one maximizing measure at $T=1$ has $D>0$.
3. The function $V$ is locally Lipschitz. At any budget where $V'(T)>0$ exists, **every** maximizer has finite support. This gives finite attainment at a set of budgets of positive Lebesgue measure.

The argument treats unbounded support and bound states accumulating at threshold. It does not prove $D>0$ at the specific budget in the question.

## 1. Basic estimates and dilation

Write $R(z)=(H_\mu-z)^{-1}$ and take point kernels by the $H^{-1},H^1$ pairing. For a point $b$ in a free exterior half-line, including its endpoint, the diagonal $m_b(z)=R(b,b;z)$ satisfies
$$
 m_b(z)=\int\frac{d\sigma_b(E)}{E-z},\qquad
 \operatorname{Im}m_b(z)=(\operatorname{Im}z)\|R(z)\delta_b\|_2^2
 \ge -\operatorname{Im}\sqrt{-z}\,|m_b(z)|^2
 \tag{2}
$$
in the upper half-plane, taking $\operatorname{Re}\sqrt{-z}>0$. Indeed on the free exterior side the kernel is $m_b(z)\exp(-\sqrt{-z}\,|x-b|)$. The measure is obtained by applying the spectral theorem to $(H_\mu+c)^{-1/2}\delta_b$ with $c$ large and multiplying by $E+c$. The one-dimensional form estimate $\|u\|_\infty^2\le\|u\|_2\|u'\|_2$ makes this vector well defined. In particular for $z=i r^2$, (2) gives
$$
 \sigma_b([-r^2,r^2])\le 2\sqrt2\,r,\qquad
 \int_{[0,\infty)}\frac{d\sigma_b(E)}{E+r^2}\le C/r .
 \tag{3}
$$
The second assertion follows by dyadic summation. The constant is independent of the exterior endpoint and the potential. For $\sigma=\sigma_0$, the negative part is discrete, of weights $|\psi_i(0)|^2$, and
$$
 J(\mu)=\int f(E)d\sigma(E),\qquad
 f(E)=e^{-2\sqrt{-E}}\mathbf 1_{\{E<0\}},
$$
with the exponential evaluated only at negative energies. There is no eigenvalue at zero, by the free left side and uniqueness for the equation with a measure coefficient.

Define $\mu_s$ by multiplying all masses by $s$ and dividing positions by $s$. Dilation gives
$$
 J(\mu_s)=s\sum_i e^{-2s\kappa_i}|\psi_i(0)|^2,\qquad
 \left.\frac{d}{ds}J(\mu_s)\right|_{s=1}=D(\mu).
 \tag{4}
$$
On bounded mass sets the expansion near 1 has a uniform quadratic error by (3) and $\kappa_i\le2\mu([0,\infty))$, which follows from the form estimate. Thus $D\ge0$ at any maximizer. The functionals $J,D$ are continuous under vague convergence at bounded mass, by the point-resolvent argument in §2 of the fixed paper. For $D$ the negative spectral test merely has an additional bounded factor $1-2\sqrt{-E}$ on the common bounded negative spectrum. This also gives existence at all fixed budgets.

## 2. A threshold estimate forced by optimality

W
[... 7511 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:20:23

````
command:
cd /WORK; cat >> notes.md <<'E'
- Checked #15916 sections 1-3 (threshold summability, truncation at R with R M(R)>=c, M(R/2)<=4M(R)): no gap found. Sec 4 = my Theorem B Step 4.
- ROUTE (I'): ground state psi1 (exact ODE) and rest vector u_r=sum_{n>=2}<b,psi_n>psi_n (moment3) with SEPARATE measures but equal statistics int h_j da (h=e^{-cx}). wk/cp.py. Need sup eJ (m=4,S<=0) < .684538.
E
cat > wk/cp.py <<'E'
import sys,numpy as np,time
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
gx,gw=np.polynomial.legendre.leggauss(10); gx=(gx+1)/2; gw=gw/2
lx,lw=np.polynomial.laguerre.laggauss(12)
P=6; m=4.
B0=np.array([gx**j for j in range(P)]);B2=np.array([j*(j-1)*gx**max(j-2,0) for j in range(P)])
def rest(k,p,l,c,cc,tl):
    K=len(l)+1
    A=p*(k+.5); S=k[:,None]+k[None]; AA=A[:,None]*A[None]/S
    V0=A.sum();V1=(A*k).sum(); k2=k*k
    R=np.array([p.sum()-AA.sum(),(p*k2).sum()-(AA*k2[None]).sum(),(p*k2*k2).sum()-(AA*k2[None]*k2[:,None]).sum()])
    Q=np.zeros(3); eq=[]; a=[]; vend=V0; dend=V1
    for i in range(K-1):
        v=c[i]@B0; w=(c[i]@B2)/l[i]**2
        Q+=l[i]*np.array([(gw*v*v).sum(),(gw*v*w).sum(),(gw*w*w).sum()])
        eq.append(c[i][0]-vend); a.append((dend-c[i][1]/l[i])/vend); vend=c[i].sum(); dend=(c[i]*np.arange(P)).sum()/l[i]
    y=lx/(2*cc); q=tl[0]+tl[1]*y+tl[2]*y*y; q1=tl[1]+2*tl[2]*y
    w=2*tl[2]-2*cc*q1+cc*cc*q; W=lw/(2*cc)
    Q+=np.array([(W*q*q).sum(),(W*q*w).sum(),(W*w*w).sum()])
    eq.append(tl[0]-vend); a.append((dend-(tl[1]-cc*tl[0]))/vend)
    return np.r_[eq,R-Q],np.array(a),np.r_[0,np.cumsum(l)]
def ground(k,a,l):
    v=1.;d=k;I=0.;vs=[]
    for i in range(len(a)):
        d-=a[i]*v; vs.append(v)
        if i<len(l):
            p=(v+d/k)/2;q=(v-d/k)/2;E=np.exp(k*l[i])
            I+=(p*p*(E*E-1)+q*q*(1-1/E**2))/(2*k)+2*p*q*l[i]; v,d=p*E+q/E,k*(p*E-q/E)
    return d+k*v,1/(1/(2*k)+I+v*v/(2*k)),np.array(vs)
def split(x,N,K,K1):
    n=N-1;i=0
    k1=x[0];k=x[1:1+n];p=x[1+n:1+2*n];i=1+2*n
    l=x[i:i+K-1];i+=K-1;c=x[i:i+(K-1)*P].reshape(K-1,P);i+=(K-1)*P
    cc=x[i];tl=x[i+1:i+4];i+=4
    a1=x[i:i+K1];l1=x[i+K1:i+2*K1-1]
    return k1,k,p,l,c,cc,tl,a1,l1
def allc(x,N,K,K1,hs):
    k1,k,p,l,c,cc,tl,a1,l1=split(x,N,K,K1)
    e1,a,t=rest(k,p,l,c,cc,tl); g,A1,vs=ground(k1,a1,l1); t1=np.r_[0,np.cumsum(l1)]
    p1=A1/(k1+.5)**2
    ks=np.r_[k1,k];ps=np.r_[p1,p]
    w=ps*(ks+.5)**2*np.exp(1-2*ks)
    st=[(a*np.exp(-h*t)).sum()-(a1*np.exp(-h*t1)).sum() for h in hs]
    eq=np.r_[e1,g,st]
    ine=np.r_[a,m-a.sum(),m-a1.sum(),vs,2-ks.sum(),1-ps.sum(),-((1-2*ks)*w).sum(),k1-k]
    return w.sum(),eq,ine,(ks,ps,a,t,a1,t1)
def run(arg):
    N,K,K1,hs,seed=arg;rng=np.random.default_rng(seed);n=N-1
    k1=rng.uniform(.9,1.6);k=np.sort(rng.uniform(.2,.6,n))[::-1];k=k*min(1,(2-k1)/k.sum());p=rng.dirichlet(np.ones(n))*.65
    l=rng.uniform(.5,2.5,K-1);h=np.r_[1,rng.uniform(.2,.8,K-1)]*(-1.)**np.arange(K);c=np.zeros((K-1,P));c[:,0]=h[:-1];c[:,1]=h[1:]-h[:-1]
    x0=np.r_[k1,k,p,l,c.ravel(),rng.uniform(.3,1),h[-1],0,0,rng.uniform(.5,2,K1),rng.uniform(.3,2,K1-1)]
    bd=[(.05,2)]+[(.01,2)]*n+[(0,1)]*n+[(.05,12)]*(K-1)+[(None,None)]*((K-1)*P)+[(.05,4)]+[(None,None)]*3+[(0,4)]*K1+[(.02,12)]*(K1-1)
    cons=[dict(type='eq',fun=lambda x:allc(x,N,K,K1,hs)[1]),dict(type='ineq',fun=lambda x:allc(x,N,K,K1,hs)[2])]
    try:r=minimize(lambda x:-allc(x,N,K,K1,hs)[0],x0,constraints=cons,bounds=bd,method='SLSQP',options=dict(maxiter=350,ftol=1e-9))
    except Exception:return 0,arg,None
    e,q,i,_=allc(r.x,N,K,K1,hs)
    if not np.isfinite(e) or abs(q).max()>1e-5 or i.min()<-1e-5:return 0,arg,None
    return e,arg,r.x
if __name__=='__main__':
    T=time.time();H=[(),(1.,),(1.,.4),(2.,1.,.5)]
    jobs=[(N,2,2,h,s) for h in H for N in(2,3) for s in range(24)]
    with Pool(12) as po:R=po.map(run,jobs,chunksize=2)
    np.set_printoptions(suppress=True)
    for h in H:
        for N in(2,3):
            q=sorted([r for r in R if r[1][0]==N and r[1][3]==h],key=lambda r:-r[0]);b=q[0]
            print(h,N,'eJ',round(b[0],5),round(q[1][0],5),'ok',sum(r[0]>0 for r in q),*( [np.round(z,3) for z in allc(b[2],N,2,2,h)[3]] if b[2] is not None else []))
    print(time.time()-T)
E
OMP_NUM_THREADS=1 timeout 110 python3 -I wk/cp.py

description:
Test the coupled relaxation with shared statistics of the measure

timeout:
125000
````

### TOOL RESULT  2026-12-31T10:21:04

````
() 2 eJ 1.0 1.0 ok 16 [0.5 0.5] [0.373 0.627] [1.292 2.398] [0.    2.028] [0.79 0.5 ] [0.    1.321]
() 3 eJ 1.0 1.0 ok 24 [0.5 0.5 0.5] [0.386 0.489 0.126] [1.328 2.228] [0.    1.993] [0.861 0.475] [0.    1.721]
(1.0,) 2 eJ 0.9999 0.99985 ok 7 [0.513 0.494] [0.472 0.528] [1.007 1.855] [0.    4.763] [0.984 0.146] [0.    1.335]
(1.0,) 3 eJ 1.0 1.0 ok 21 [0.501 0.501 0.496] [0.493 0.282 0.224] [1.    1.669] [0.   6.75] [0.998 0.084] [0.    3.054]
(1.0, 0.4) 2 eJ 1.0 0.99999 ok 8 [0.5 0.5] [0.5 0.5] [1. 0.] [0.    0.672] [1. 0.] [0.    2.244]
(1.0, 0.4) 3 eJ 1.0 1.0 ok 21 [0.5   0.321 0.5  ] [0.5 0.  0.5] [1.    0.001] [0.    3.632] [0.992 0.008] [0.    0.025]
(2.0, 1.0, 0.5) 2 eJ 0.99983 0.99973 ok 13 [0.509 0.509] [0.5 0.5] [1.018 0.   ] [0.   2.22] [1.018 0.   ] [0.   2.22]
(2.0, 1.0, 0.5) 3 eJ 0.99999 0.99993 ok 21 [0.5 0.5 0.5] [0.5   0.358 0.142] [1. 0.] [0.    2.118] [1. 0.] [0.    2.118]
40.20945906639099
````

### TOOL CALL Bash  2026-12-31T10:21:14

````
command:
cd /WORK; python3 -I - <<'E'
s=open('wk/cp.py').read()
# append a second moment problem for the full vector
s=s.replace("def allc(x,N,K,K1,hs):\n","def allc(x,N,K,K1,hs):\n    nt=(K-1)*(P+1)+4; y=x[-nt:]; x=x[:-nt]\n    L=y[:K-1];C=y[K-1:K-1+(K-1)*P].reshape(K-1,P);CC=y[-4];TL=y[-3:]\n",1)
s=s.replace("    st=[(a*np.exp(-h*t)).sum()-(a1*np.exp(-h*t1)).sum() for h in hs]\n    eq=np.r_[e1,g,st]","    e2,a2,t2=rest(ks,ps,L,C,CC,TL)\n    st=[(a*np.exp(-h*t)).sum()-(a1*np.exp(-h*t1)).sum() for h in hs]+[(a*np.exp(-h*t)).sum()-(a2*np.exp(-h*t2)).sum() for h in hs]\n    eq=np.r_[e1,g,st,e2]")
s=s.replace("ine=np.r_[a,","ine=np.r_[a2,m-a2.sum(),a,").replace("(ks,ps,a,t,a1,t1)","(ks,ps,a,t,a1,t1,a2,t2)")
s=s.replace("rng.uniform(.3,2,K1-1)]\n","rng.uniform(.3,2,K1-1),l*rng.uniform(.8,1.2),c.ravel(),rng.uniform(.3,1),h[-1],0,0]\n")
s=s.replace("+[(.02,12)]*(K1-1)\n","+[(.02,12)]*(K1-1)+[(.05,12)]*(K-1)+[(None,None)]*((K-1)*P)+[(.05,4)]+[(None,None)]*3\n")
s=s.replace("for N in(2,3) for s in range(24)","for N in NS for s in range(24)").replace("for N in(2,3):","for N in NS:").replace("T=time.time();H=","NS=tuple(int(c) for c in sys.argv[1]);T=time.time();H=")
s=s.replace("maxiter=350","maxiter=250")
open('wk/cp2.py','w').write(s)
E
export OMP_NUM_THREADS=1; timeout 100 python3 -I wk/cp2.py 2

description:
Rerun the coupled relaxation with the full-vector moment problem added

timeout:
110000
````

### TOOL RESULT  2026-12-31T10:21:49

````
() 2 eJ 0.70193 0.70172 ok 3 [1.556 0.444] [0.07  0.669] [1.288 2.712] [0.    1.762] [0.809 2.983] [0.    0.673] [1.847 2.153] [0.    1.365]
(1.0,) 2 eJ 0.69039 0.69034 ok 5 [1.226 0.447] [0.068 0.645] [1.486 2.514] [0.   1.52] [1.405 2.325] [0.    1.304] [1.563 2.437] [0.    1.641]
(1.0, 0.4) 2 eJ 0.67692 0.67691 ok 5 [1.41  0.467] [0.041 0.654] [1.381 2.576] [0.    1.688] [0.857 2.75 ] [0.    1.011] [1.412 2.588] [0.    1.759]
(2.0, 1.0, 0.5) 2 eJ 0 0 ok 0
33.96458959579468
````

### TOOL CALL Bash  2026-12-31T10:22:05

````
command:
cd /WORK; cat >> notes.md <<'E'
- cp2.py: three subproblems (full vector v=Pb, ground state, rest) sharing mass<=4 and statistics int e^{-cx}da. S<=0, m=4: no stats .7019, c=1: .6904, c=(1,.4): .6769 < .684538 (N=2,K=2). BELOW TARGET. Test N=3, K=3, other stats.
E
python3 -I - <<'E'
s=open('wk/cp2.py').read()
s=s.replace("H=[(),(1.,),(1.,.4),(2.,1.,.5)]","H=eval(sys.argv[2]);KK=int(sys.argv[3]);NSD=int(sys.argv[4]);NW=int(sys.argv[5])")
s=s.replace("jobs=[(N,2,2,h,s)","jobs=[(N,KK,KK,h,s)").replace("range(24)","range(NSD)").replace("Pool(12)","Pool(NW)").replace("allc(b[2],N,2,2,h)","allc(b[2],N,KK,KK,h)")
open('wk/cp3.py','w').write(s)
E
export OMP_NUM_THREADS=1
(timeout 100 python3 -I wk/cp3.py 3 "[(1.,.4),(1.5,.5)]" 2 24 4 > runs/c1.log 2>&1 &
timeout 100 python3 -I wk/cp3.py 2 "[(1.,.4)]" 3 24 4 > runs/c2.log 2>&1 &
timeout 100 python3 -I wk/cp3.py 2 "[(1.5,.5),(.7,.2),(2.,.7),(1.,.4,.1)]" 2 30 4 > runs/c3.log 2>&1 & wait)
cut -c1-330 runs/c1.log runs/c2.log runs/c3.log

description:
Test three states, three atoms and other statistics in parallel

timeout:
110000
````

### TOOL RESULT  2026-12-31T10:23:45

````
(1.0, 0.4) 3 eJ 0.68995 0.68995 ok 24 [1.298 0.222 0.48 ] [0.052 0.06  0.601] [1.505 2.444] [0.    1.549] [1.295 2.494] [0.   1.23] [1.55 2.45] [0.    1.642]
(1.5, 0.5) 3 eJ 0.68919 0.68919 ok 24 [1.227 0.473 0.3  ] [0.061 0.57  0.081] [1.525 2.394] [0.    1.527] [1.49  2.344] [0.    1.422] [1.552 2.448] [0.    1.621]
18.96370792388916
(1.0, 0.4) 2 eJ 0.68838 0.6882 ok 3 [1.158 0.443] [0.074 0.636] [1.496 2.443 0.   ] [0.    1.521 3.354] [1.475 1.217 1.233] [0.    1.38  1.599] [ 1.552  2.448 -0.   ] [0.    1.633 3.158]
45.450892210006714
````

### TOOL CALL Bash  2026-12-31T10:24:37

````
command:
cd /WORK; date -u; wc -l wk/relax3.py; sed -n 1,60p wk/relax3.py | cut -c1-260; grep -n -i 'e = \|energy\|identit\|∫Phi\|int Phi' notes.md | head -20 | cut -c1-400

description:
Show the closed identities used in the earlier relaxations
````

### TOOL RESULT  2026-12-31T10:24:37

````
Thu Dec 31 10:24:37 UTC 2026
60 wk/relax3.py
import numpy as np, sys
sys.path.insert(0,sys.argv[1]+'/wk')
from relax import parts,M,qs
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
H=lambda z:2*z*np.exp(-2*z)
def sol(k,x,geo):
    # g(-1,x)=e^{-k}(q u - v): u=phi, v ; and x-derivatives (right limits) ; geo=[(pos,mass),...]
    u=np.ones_like(k);du=k*1.0;v=np.zeros_like(k);dv=np.ones_like(k);pos=0.
    for (p,m) in geo:
        if p>x: break
        d=p-pos;ch=np.cosh(k*d);sh=np.sinh(k*d)
        u,du=u*ch+du*sh/k,u*k*sh+du*ch; v,dv=v*ch+dv*sh/k,v*k*sh+dv*ch
        du=du-m*u;dv=dv-m*v;pos=p
    d=x-pos;ch=np.cosh(k*d);sh=np.sinh(k*d)
    return u*ch+du*sh/k,u*k*sh+du*ch,v*ch+dv*sh/k,v*k*sh+dv*ch
def Phis(k,pi,c2,Y,xs,geo):
    h=1e-20j;P=[];Q=[]
    for x in xs:
        u,du,v,dv=sol(k,x,geo);U,dU,_,_=sol(k+h,x,geo);uk=U.imag/1e-20;duk=dU.imag/1e-20
        z=c2*Y
        P.append((2*pi**2*H(k)*u*uk+z*u*u-2*c2*u*v).sum())
        Q.append((2*pi**2*H(k)*(du*uk+u*duk)+2*z*u*du-2*c2*(du*v+u*dv)).sum())
    return np.array(P),np.array(Q)
def unpack(p,N):
    return parts(p,N),p[2*N+1+2*M:]
def cons(p,N,gr):
    (k,pi,a0,A,c2,J,cc,Y),(t1,a1,g2,lam)=unpack(p,N);t2=t1+g2;mr=4-a0-a1
    geo=[(0,a0),(t1,a1)];eps=1e-9
    P,Q=Phis(k,pi,c2,Y,np.r_[0,t1-eps,t2,t1*gr,t1+g2*gr],geo)
    # Phi'(0+)= Phi'(0-)-2 a0 lam ; energy e=0
    e0=J*0
    u,du,v,dv=sol(k,1e-12,geo)
    U,dU,_,_=sol(k+1e-20j,1e-12,geo);duk=dU.imag/1e-20;z=c2*Y;uk=U.imag/1e-20
    en=(2*pi**2*H(k)*du*duk+z*du*du-2*c2*du*dv).sum()-( (2*pi**2*H(k)*u*uk+z*u*u-2*c2*u*v)*k**2 + pi**2*H(k)*u*u*2*k ).sum()
    eq=[(c2*(1-2*k)).sum()-4*lam,P[0]-lam,P[1]-lam,Q[1]-a1*lam,P[2]-lam,en]
    r=np.sqrt(A);L=r[:,None]*r[None]/(k[:,None]+k[None]);q=(A[None]/(qs[:,None]**2-k[None]**2)).sum(1)+cc(qs)
    u2,du2,_,_=sol(k,t2,geo)
    ineq=[2-k.sum(),.5-pi[0],np.linalg.eigvalsh(np.eye(N)-L)[0],Q[2],mr*lam-Q[2],mr,(mr-k[0])*u2[0]-du2[0],u2[0]]+list(lam-P[3:])
    ineq+=list(k[:-1]-k[1:]-1e-3)+list(1/k-cc(k))+list(q-1/(2*qs))+list(1/(2*qs-4)-q)
    return np.array(eq),np.array(ineq)
gr=np.array([.15,.4,.65,.9])
def run(x):
    N,seed=x;rng=np.random.default_rng(seed)
    k=np.sort(np.r_[rng.uniform(1,1.5),rng.uniform(.3,.55),rng.uniform(.01,.4,N-2)])[::-1];pi=np.r_[rng.uniform(.01,.15),rng.uniform(.4,.7),rng.uniform(.01,.1,N-2)]
    p=np.r_[k,pi,rng.uniform(.8,1.8),np.exp(rng.normal(0,1.5,M)),rng.uniform(0,.5,M),rng.uniform(.5,2.5),rng.uniform(.5,2),rng.uniform(.3,4),rng.uniform(0,.03)]
    b=[(.003,2)]*N+[(1e-6,1)]*N+[(.05,4)]+[(0,200)]*M+[(0,5)]*M+[(.05,8),(.01,4),(.05,10),(0,.1)]
    try: r=minimize(lambda p:-parts(p,N)[5],p,method='SLSQP',bounds=b,constraints=[dict(type='eq',fun=lambda p:cons(p,N,gr)[0]),dict(type='ineq',fun=lambda p:cons(p,N,gr)[1])],options=dict(maxiter=150,ftol=1e-9))
    except Exception: return None
    if not np.isfinite(r.x).all(): return None
    e,i=cons(r.x,N,gr);return N,-r.fun,max(abs(e).max(),-i.min()),r.x
if __name__=='__main__':
    # check formulas on the 2-atom optimum with exact data
    with Pool(12) as P:R=[r for r in P.map(run,[(N,s) for N in(2,3,4) for s in range(84)],chunksize=2) if r]
    for N in(2,3,4):
            L=sorted([r for r in R if r[0]==N and r[2]<1e-6],key=lambda r:-r[1])
            print(N,'feas',len(L),[round(float(r[1]),4) for r in L[:8]])
            for z in L[:3]:
                (k,pi,a0,A,c2,J,cc,Y),o=unpack(z[3],N);print('    k',np.round(k,3),'pi',np.round(pi,3),'c2',np.round(c2,4),'a0',round(a0,3),'t1,a1,g2,lam',np.round(o,4),'Y',np.round(Y,3))
5:- Closed identities at lambda=0 (verified): S=0, Phi(0)=0, a0*Phi'(0)=-J (energy e=0), int_0^inf Phi<=0 closed form.
27: Accumulation point p: I one-sided interval at p, collapse a|_I onto ONE SUPPORT POINT p' in I. First order exactly 0. Second = int Phi N^2 + O((int|N|)^2), higher <= C eps int N^2. >0, contradiction.
30: - Rank-one identity: Lambda = iint_{E<0<E'} dmu dmu/(E'-E) = (2/pi) int p(y)n(y)dy must b
[... 46 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:24:48

````
command:
cd /WORK; wc -l wk/relax.py wk/relax2.py wk/idchk.py; sed -n 1,45p wk/relax.py | cut -c1-240; echo ------; sed -n 1,30p wk/relax2.py | cut -c1-240

description:
Show the parametrisation used in the first relaxation
````

### TOOL RESULT  2026-12-31T10:24:48

````
37 wk/relax.py
  43 wk/relax2.py
  24 wk/idchk.py
 104 total
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
qs=np.array([2.01,2.2,2.6,3.5,6,15.])
def parts(p,N):
    k=p[:N];pi=p[N:2*N];a0=p[2*N];E=p[2*N+1:2*N+1+M];w=p[2*N+1+M:2*N+1+2*M]
    A=2*k*pi;c2=A*np.exp(-2*k);J=c2.sum()
    cc=lambda x:(w*(1+E)/(E+np.asarray(x)[:,None]**2)).sum(1)
    D=k[:,None]**2-k[None]**2+np.eye(N);X=A[None]/D;np.fill_diagonal(X,0)
    Y=2*cc(k)+2*X.sum(1)-2*pi
    return k,pi,a0,A,c2,J,cc,Y
M=3
def cons(p,N,lvl):
    k,pi,a0,A,c2,J,cc,Y=parts(p,N)
    eq=[(c2*(1-2*k)).sum(),(c2*Y).sum(),(c2*k*Y).sum()-J*(1-1/(2*a0))+(c2*pi).sum()]
    r=np.sqrt(A);L=r[:,None]*r[None]/(k[:,None]+k[None])
    q=(A[None]/(qs[:,None]**2-k[None]**2)).sum(1)+cc(qs)
    ineq=[(c2*(1/k-pi*(1+2*k)/(2*k*k)+Y/(2*k))).sum(),2-k.sum(),.5-pi[0],np.linalg.eigvalsh(np.eye(N)-L)[0]]
    ineq+=list(k[:-1]-k[1:]-1e-3)+list(1/k-cc(k))+list(q-1/(2*qs))
    if lvl>0: ineq+=list(1/(2*qs-4)-q)
    return np.array(eq),np.array(ineq)
def run(x):
    N,seed,lvl=x;rng=np.random.default_rng(seed)
    k=np.sort(rng.uniform(.05,1.6,N))[::-1];p=np.r_[k,rng.uniform(.05,.6,N),rng.uniform(.5,3),np.exp(rng.normal(0,1.5,M)),rng.uniform(0,.5,M)]
    b=[(.003,2)]*N+[(0,1)]*N+[(.05,4)]+[(0,200)]*M+[(0,5)]*M
    try: r=minimize(lambda p:-parts(p,N)[5],p,method='SLSQP',bounds=b,constraints=[dict(type='eq',fun=lambda p:cons(p,N,lvl)[0]),dict(type='ineq',fun=lambda p:cons(p,N,lvl)[1])],options=dict(maxiter=300,ftol=1e-10))
    except Exception: return None
    e,i=cons(r.x,N,lvl);return N,lvl,-r.fun,max(abs(e).max(),-i.min()),r.x
if __name__=='__main__':
    with Pool(12) as P:R=[r for r in P.map(run,[(N,s,l) for N in(1,2,3,4) for l in(0,1) for s in range(80)],chunksize=4) if r]
    for N in(1,2,3,4):
        for l in(0,1):
            L=sorted([r for r in R if r[0]==N and r[1]==l and r[3]<1e-7],key=lambda r:-r[2])
            print(N,l,'feas',len(L),[round(r[2],4) for r in L[:5]])
            if L:
                k,pi,a0,A,c2,J,cc,Y=parts(L[0][4],N);print('    k',np.round(k,3),'pi',np.round(pi,3),'c2',np.round(c2,4),'a0',round(a0,3),'Y',np.round(Y,3),'E',np.round(L[0][4][2*N+1:2*N+1+M],2),'w',np.round(L[0][4][2*N+1+M:],3))
------
import numpy as np, sys
sys.path.insert(0,sys.argv[1]+'/wk')
from relax import parts,M,qs
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
def phi_gap(k,pi,c2,Y,a0,x):
    # per state residue of 2k e^{-2k}(q u - v)^2 at x (array), and x-derivative; complex step in k and x
    H=lambda z:2*z*np.exp(-2*z)
    qt=(c2*Y-pi**2*(2-4*k)*np.exp(-2*k))/(2*pi*H(k)+1e-300)
    def F(kk,xx):
        ch=np.cosh(kk*xx);sh=np.sinh(kk*xx);return ch+(1-a0/kk)*sh, sh/kk
    x=np.atleast_1d(np.asarray(x))[:,None];h=1e-20
    def val(xx):
        u,v=F(k,xx);uk,_=F(k+1j*h,xx) if not np.iscomplexobj(xx) else (None,None)
        if uk is None:
            d=1e-5;up,_=F(k+d,xx);um,_=F(k-d,xx);g=(H(k+d)*up**2-H(k-d)*um**2)/(2*d)
        else: g=(H(k+1j*h)*uk**2).imag/h
        return (pi**2*g+2*pi*H(k)*u*(qt*u-v)).sum(1)
    P=val(x); d=1e-5; return P,(val(x+d)-val(x-d))/(2*d)
def cons(p,N,gr):
    k,pi,a0,A,c2,J,cc,Y=parts(p,N);t=p[-1]
    P,Q=phi_gap(k,pi,c2,Y,a0,np.r_[t,t*gr])
    eq=[(c2*(1-2*k)).sum(),(c2*Y).sum(),(c2*k*Y).sum()-J*(1-1/(2*a0))+(c2*pi).sum(),P[0],Q[0]]
    r=np.sqrt(A);L=r[:,None]*r[None]/(k[:,None]+k[None]);q=(A[None]/(qs[:,None]**2-k[None]**2)).sum(1)+cc(qs)
    ineq=[2-k.sum(),.5-pi[0],np.linalg.eigvalsh(np.eye(N)-L)[0]]+list(-P[1:])
    ineq+=list(k[:-1]-k[1:]-1e-3)+list(1/k-cc(k))+list(q-1/(2*qs))+list(1/(2*qs-4)-q)
    return np.array(eq),np.array(ineq)
gr=np.linspace(.1,.95,8)
def run(x):
````

### TOOL CALL Bash  2026-12-31T10:25:04

````
command:
cd /WORK; cat > wk/cb.py <<'E'
import sys,numpy as np,time
sys.path.insert(0,sys.argv[1]+'/wk')
from relax import parts,M,qs
from cp import rest,P
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
def allc(x,N,K):
    nt=(K-1)*(P+1)+4;y=x[-nt:];p=x[:-nt]
    k,pi,a0,A,c2,J,cc,Y=parts(p,N); pn=A/(k+.5)**2
    L=y[:K-1];C=y[K-1:K-1+(K-1)*P].reshape(K-1,P)
    e,a,t=rest(k,pn,L,C,y[-4],y[-3:])
    eq=np.r_[e,(c2*(1-2*k)).sum(),(c2*Y).sum()*3,(c2*k*Y).sum()-J*(1-1/(2*a0))+(c2*pi).sum(),a[0]-a0]
    r=np.sqrt(A);G=r[:,None]*r[None]/(k[:,None]+k[None]);q=(A[None]/(qs[:,None]**2-k[None]**2)).sum(1)+cc(qs)
    ine=np.r_[a,4-a.sum(),(c2*(1/k-pi*(1+2*k)/(2*k*k)+Y/(2*k))).sum(),2-k.sum(),.5-pi.max(),1-pn.sum(),1/k-cc(k),q-1/(2*qs),1/(2*qs-4)-q,k[:-1]-k[1:]-1e-3]
    return J,eq,ine,(k,pi,pn,a0,Y,a,t)
def run(arg):
    N,K,seed=arg;rng=np.random.default_rng(seed)
    k=np.sort(np.r_[rng.uniform(1,1.5),rng.uniform(.3,.55),rng.uniform(.01,.4,N-2)])[::-1];pi=np.r_[rng.uniform(.01,.15),rng.uniform(.4,.7),rng.uniform(.01,.1,N-2)]
    l=rng.uniform(.5,2.5,K-1);h=np.r_[1,rng.uniform(.2,.8,K-1)]*(-1.)**np.arange(K);c=np.zeros((K-1,P));c[:,0]=h[:-1];c[:,1]=h[1:]-h[:-1]
    x0=np.r_[k,pi,rng.uniform(.8,1.8),np.exp(rng.normal(0,1.5,M)),rng.uniform(0,.5,M),l,c.ravel(),rng.uniform(.3,1),h[-1],0,0]
    b=[(.003,2)]*N+[(0,1)]*N+[(.05,4)]+[(0,200)]*M+[(0,5)]*M+[(.03,12)]*(K-1)+[(None,None)]*((K-1)*P)+[(.05,4)]+[(None,None)]*3
    try:r=minimize(lambda x:-allc(x,N,K)[0],x0,method='SLSQP',bounds=b,constraints=[dict(type='eq',fun=lambda x:allc(x,N,K)[1]),dict(type='ineq',fun=lambda x:allc(x,N,K)[2])],options=dict(maxiter=300,ftol=1e-10))
    except Exception:return 0,arg,None
    e,q,i,_=allc(r.x,N,K)
    if not np.isfinite(e) or abs(q).max()>1e-5 or i.min()<-1e-5:return 0,arg,None
    return e,arg,r.x
if __name__=='__main__':
    np.set_printoptions(suppress=True);T=time.time()
    jobs=[(N,K,s) for N in(2,3,4) for K in(2,3) for s in range(30)]
    with Pool(12) as po:R=po.map(run,jobs,chunksize=2)
    for N in(2,3,4):
        for K in(2,3):
            q=sorted([r for r in R if r[1][:2]==(N,K)],key=lambda r:-r[0]);b=q[0]
            print(N,K,'J',[round(z[0],5) for z in q[:3]],'ok',sum(r[0]>0 for r in q),*([np.round(z,3) for z in allc(b[2],N,K)[3]] if b[2] is not None else []))
    print(time.time()-T)
E
OMP_NUM_THREADS=1 timeout 100 python3 -I wk/cb.py $PWD | cut -c1-420

description:
Combine the stationarity identities with the moment relaxation at mass 4

timeout:
110000
````

### TOOL RESULT  2026-12-31T10:26:09

````
2 2 J [np.float64(0.24478), np.float64(0.24478), np.float64(0.24472)] ok 10 [0.587 0.405] [0.353 0.324] [0.351 0.32 ] 1.39 [ 3.171 -3.479] [1.39 2.61] [0.    1.784]
2 3 J [np.float64(0.2448), np.float64(0.24479), np.float64(0.24478)] ok 6 [0.587 0.405] [0.353 0.324] [0.351 0.32 ] 1.39 [ 3.172 -3.481] [ 1.39  2.61 -0.  ] [0.    1.784 4.814]
3 2 J [np.float64(0.25032), np.float64(0.25032), np.float64(0.2503)] ok 15 [0.939 0.457 0.456] [0.079 0.311 0.311] [0.071 0.31  0.31 ] 1.468 [   1.996  620.857 -621.993] [1.468 2.532] [0.  1.7]
3 3 J [np.float64(0.24763), np.float64(0.23716), np.float64(0.19822)] ok 5 [0.748 0.408 0.003] [0.201 0.5   0.003] [0.193 0.495 0.   ] 1.462 [ 2.596 -0.97  26.163] [1.462 2.538 0.   ] [0.    1.713 4.953]
4 2 J [np.float64(0.25351), np.float64(0.25351), np.float64(0.24771)] ok 11 [1.16  0.469 0.368 0.003] [0.083 0.5   0.145 0.   ] [0.07  0.499 0.141 0.   ] 1.603 [  1.72    2.608 -10.021 660.541] [1.603 2.397] [0.    1.568]
4 3 J [np.float64(0.25245), np.float64(0.24686), np.float64(0.21532)] ok 6 [1.074 0.457 0.456 0.012] [0.071 0.317 0.323 0.007] [0.062 0.317 0.322 0.001] 1.524 [   1.671  644.929 -634.745    0.652] [1.524 2.476 0.   ] [0.    1.648 4.052]
64.86851930618286
````

### TOOL CALL Bash  2026-12-31T10:26:15

````
command:
cd /WORK; cat >> notes.md <<'E'
- wk/cb.py: lam=0 identities (S=0, Phi(0)=0, e=0 fixes a_0, int Phi<=0) + moment3 with first atom a_0. FIRST RUN INVALID (used pi_n<=1/2 for all n, true only for the ground state).
E
sed -i 's/\.5-pi\.max()/.5-pi[0]/' wk/cb.py; sed -i 's/for s in range(30)/for s in range(28)/' wk/cb.py
OMP_NUM_THREADS=1 timeout 100 python3 -I wk/cb.py $PWD | cut -c1-420

description:
Rerun with the correct cap on the ground state only

timeout:
110000
````

### TOOL RESULT  2026-12-31T10:27:14

````
2 2 J [np.float64(0.24478), np.float64(0.24478), np.float64(0.24478)] ok 11 [0.587 0.405] [0.353 0.324] [0.351 0.32 ] 1.39 [ 3.171 -3.479] [1.39 2.61] [0.    1.784]
2 3 J [np.float64(0.2448), np.float64(0.2448), np.float64(0.24479)] ok 7 [0.587 0.405] [0.353 0.324] [0.351 0.32 ] 1.39 [ 3.172 -3.481] [ 1.39  2.61 -0.  ] [0.    1.784 4.814]
3 2 J [np.float64(0.25727), np.float64(0.25032), np.float64(0.2503)] ok 13 [1.529 0.468 0.003] [0.054 0.68  0.   ] [0.04  0.679 0.   ] 1.637 [  1.13   -0.04  660.716] [1.637 2.363] [0.    1.579]
3 3 J [np.float64(0.26013), np.float64(0.25032), np.float64(0.21024)] ok 5 [1.525 0.472 0.003] [0.047 0.69  0.   ] [0.035 0.689 0.   ] 1.655 [  0.998  -0.032 660.7  ] [1.655 2.345 0.   ] [0.    1.499 3.665]
4 2 J [np.float64(0.23711), np.float64(0.2215), np.float64(0.18396)] ok 9 [1.158 0.42  0.419 0.003] [0.113 0.292 0.291 0.   ] [0.095 0.289 0.289 0.   ] 1.378 [   1.311  578.012 -579.728   -4.096] [1.378 2.61 ] [0.    4.346]
4 3 J [np.float64(0.25282), np.float64(0.24957), np.float64(0.23661)] ok 9 [1.092 0.452 0.451 0.004] [0.078 0.055 0.583 0.018] [0.068 0.055 0.581 0.001] 1.54 [   1.708 1164.787 -110.4      9.642] [ 1.54 -0.    2.46] [0.    0.118 1.628]
57.88760447502136
````

### TOOL CALL Bash  2026-12-31T10:28:04

````
command:
cd /WORK; date -u; cp out/proof.md wk/proof_with_thmB.md; cp out/verify.py wk/verify_with_thmB.py
cat >> notes.md <<'E'
- cb.py with valid cap: J<=.2448 (N=2), .2573/.2601 (N=3,K=2/3), .2528 (N=4), target .251828. Does not close for N>=3 (search values, SLSQP). STOP. Certification would need a 4-dim control problem for every N.
- FINAL: partial. Thm A + Prop C + Cor (with #15916). Theorem B removed from out/ (superseded by #15916, copy in wk/).
E
python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
# header: replace theorem B, proposition C, open part
i=s.index("**Theorem B (criterion"); j=s.index("## 1. Proof of Lemma 0")
s=s[:i]+r"""**Known criterion (public issue #15916, Soga).** For a maximizer $a$ of $J$ on $\{|a|\le m\}$ put
$$S(a)=\sum_n(1-2k_n)\psi_n(-1)^2 .$$
If $S(a)>0$, then $a$ has finite support. This is part 2 of the theorem in that submission. We use it only in Corollaries B and D.

**Corollary B (with #15916).** Let $K_{\min}(\theta)\in\{1,2,\dots,\infty\}$ be the least $K$ with $\lim_LB_{L,K}(\theta)/B_L(\theta)=1$. Then $K_{\min}(\theta)\ge1+\log_3(\ln(4\theta)/10.75)$ for $\theta>1/4$, so $K_{\min}(\theta)\to\infty$. For every $\theta_0$ the set of $\theta>\theta_0$ with $K_{\min}(\theta)<\infty$ has positive Lebesgue measure.

**Proposition C.** If $S(a)\le0$ for some maximizer $a$ with $m=4$, then $C(4D)\ge D\,e^{1-D}\,C(4)$ for every $D>0$. In particular $C(3)\ge\frac34e^{1/4}C(4)>0.2425$.

**Corollary D (with #15916).** If $C(3)\le0.2425$, then the answer to the question is yes. In words: it suffices to show that no design with total deficit $\frac3{4L}$ traps more than the leading fraction $0.2425/L$. The best value found numerically is $0.2353$. The inequality is not proved here.

**What stays open.** The question itself, which is the case $\theta=1$. Theorem A does not decide any single budget with $\theta$ of order one. Corollary D reduces a positive answer to one inequality, and that inequality is open.

"""+s[j:]
# remove section 5 (theorem B)
i=s.index("## 5. Proof of Theorem B"); j=s.index("## 6. Proof of Proposition C")
s=s[:i]+r"""## 5. Proof of Corollary B

The lower bound for $K_{\min}$ is Corollary A. For the second statement, scaling shows that $C$ is locally Lipschitz. Let $\sigma>0$, let $b$ be a maximizer for mass $m+\sigma$ and put $s=(m+\sigma)/m$. Let $b'$ be $1/s$ times the image of $b$ under $x\mapsto sx$. Its mass is at most $m$, its eigenvalues are $-(k_n/s)^2$, and $J(b')=s^{-1}\sum_nA_ne^{-2k_n/s}\ge s^{-1}J(b)$ with $A_n=\psi_n(0)^2$ for $b$. So
$$C(m)\le C(m+\sigma)\le(1+\sigma/m)\,C(m).\tag{5.1}$$
Hence $C$ is absolutely continuous on bounded intervals away from 0. By Theorem A, $C(m)<1/e$ for all $m\ge1$ and $C(m)\to1/e$. So $C$ is not constant on $[4\theta_0,\infty)$, and $C'(m)>0$ on a set of positive measure there. Let $m$ be such a point and $a$ a maximizer. For $s$ near 1 let $a_s$ be $s$ times the image of $a$ under $x\mapsto x/s$. Its mass is $s|a|\le sm$ and
$$J(a_s)=s\sum_nA_ne^{-2k_ns}=:s\,j(s).\tag{5.2}$$
So $C(sm)\ge s\,j(s)$ with equality at $s=1$. Both sides are differentiable at $s=1$, so the derivatives agree: $m\,C'(m)=j(1)+j'(1)=S(a)$. Hence $S(a)>0$, and $a$ has finite support by #15916. Then $C_K(m)=C(m)$ for $K=|\mathrm{supp}\,a|$. (Term by term differentiation is allowed because $\sum_nA_n/(k_n+\frac12)^2\le1$ by section 2 and $k_n\le m/2$, so $\sum_nA_n<\infty$.) $\square$

"""+s[j:]
i=s.index("## 6. Proof of Proposition C"); j=s.index("## 7. Numerical remarks")
s=s[:i]+r"""## 6. Proof of Proposition C and Corollary D

Let $a$ be the maximizer for $m=4$, and let $j$ and $a_s$ be as in (5.2). By Hölder's inequality $\ln j$ is convex on $(0,\infty)$. Assume $S(a)\le0$. For $s<1$ the measure $a_s$ is admissible, so $s\,j(s)\le j(1)$. The derivative of $s\,j(s)$ at $s=1$ is $S(a)$, so $S(a)\ge0$. Hence $S(a)=0$ and $j'(1)=-j(1)$. By convexity $\ln j(D)\ge\ln j(1)-(D-1)$ for all $D>0$. The measure $a_D$ has mass at most $4D$ and $J(a_D)=D\,j(D)$. So $C(4D)\ge De^{1-D}j(1)=De^{1-D}C(4)$.

For $D=\frac34$ use $C(4)\ge0.251827$, which `verify.py` certifies with a design with two atoms. The number $\frac34e^{1/4}\cdot0.251827$ is larger than $0.2425$. (Issue #15916 gives the sharper lower bound $0.2518279928$ for its own two-atom design.)

If $C(3)\le0.2425$, the conclusion of Proposition C fails, so $S(a)>0$ for every maximizer with $m=4$. By #15916 such a maximizer has finite support. Then $C_K(4)=C(4)$ for $K=|\mathrm{supp}\,a|$, and the limit in the question equals 1 by Lemma 0. $\square$

"""+s[j:]
s=s.replace("two bound states, and $S\\approx0.057>0$. So both hypotheses of Theorem B hold for the best design found. This is evidence for a positive answer at $\\theta=1$ and not a proof.","two bound states, and $S\\approx0.057>0$. This is evidence for a positive answer at $\\theta=1$ and not a proof.")
open(p,'w').write(s)
v=open('out/verify.py').read()
i=v.index("def claim4():"); j=v.index("# ---------------------------------------------------------------- claim 5")
v=v[:i]+v[j:]
v=v.replace("  Claim 4  50 digit test of the second variation formula behind Theorem B\n  Claim 5  interval","  Claim 4  interval").replace("  Claim 6  floating","  Claim 5  floating")
v=v.replace("claim 5\ndef","claim 4\ndef").replace("def claim5()","def claim4()").replace("report(5,","report(4,").replace("claim 6\n","claim 5\n").replace("def claim6()","def claim5()").replace("report(6,","report(5,")
v=v.replace("(claim1, claim2, claim3, claim4, claim5, claim6)","(claim1, claim2, claim3, claim4, claim5)").replace("len(RESULTS) == 6","len(RESULTS) == 5").replace("used by claims 4 and 5","used by claims 4 and 5")
v=v.replace("*0.251827 > 0.2425","*0.251827 > 0.2425")
open('out/verify.py','w').write(v)
E
grep -n 'Theorem B\|claim 6\|Claim 6\|section 5' out/proof.md out/verify.py | cut -c1-160
cd out; (time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?) 2>&1 | grep 'real\|exit'; cut -c1-260 check_output.txt; grep -n ';' proof.md | cut -c1-120

description:
Remove the superseded theorem, add the corollaries, renumber and rerun the checker
````

### TOOL CALL Bash  2026-12-31T10:28:05

````
command:
cd /WORK; sed -n 160,220p dl/issue_new/proof.md; echo; sed -n 1,60p dl/issue_new/notes_review.md | cut -c1-500 | head -40

description:
Read the remaining sections of the cited proof
````

### TOOL RESULT  2026-12-31T10:28:06

````
Thu Dec 31 10:28:04 UTC 2026
real	0m2.043s
exit 0
CLAIM 1: PASS  27/27 constant inequalities hold (intervals, 50 digits), control with constant 3 instead of 6 fails as it should
CLAIM 2: PASS  1200 random designs, largest ratio to the proved bounds: identity error 2.2e-16, |b-u|^2 0.327, |z|^2 0.058, values at 0 0.318, gap lemma 0.012, heights 0.067, final bound 0.0069 (all must be <= 1). Control (wrong exponent in the identity) accep
CLAIM 3: PASS  40 designs (K up to K_0, m from 160 to 1.6e102) have mass <= m and (1-eJ) m^gamma <= 42.97 <= 58.2. With the bound of Theorem A: C_1<C_2 at m=1e7, C_2<C_3 at m=1e21, C_3<C_4 at m=1e63. Control (2 atoms, exponent 8/9) fails as it should
CLAIM 4: PASS  interval bounds C(m=4)>=0.251827 (2 atoms), C(m=12)>=0.305940 (3 atoms), C(m=16)>=0.317641 (3 atoms), C(m=40)>=0.344094 (3 atoms). The design for m=4 has the states k=['0.374672', '1.3818'] and S>0. Proposition C number: (3/4)e^(1/4)*0.251827 > 
CLAIM 5: PASS  theta=1: |L F_L - J| = 1.4e-06 at L=100 and 3.5e-10 at L=6400, theta=4: |L F_L - J| = 5.4e-05 at L=100 and 3.2e-08 at L=6400. Formula against a dense matrix: 4.0e-12
ALL CLAIMS PASS
````

### TOOL RESULT  2026-12-31T10:28:06

````
## 4. From finitely many bound states to finite support

Suppose there are finitely many negative eigenvalues and $D(\mu)>0$. In particular the budget is saturated by (4). Take positively oriented small disjoint contours $\Gamma$ about the negative eigenvalues in the open left half-plane, and write
$$
 \mathcal I[g]=-\frac1{2\pi\mathrm i}\int_\Gamma g(z)\,dz,\qquad
 q_z(x)=R(-1,x;z),\qquad
 G(x)=4\mathcal I[q_z(x)^2].
$$
For a real signed finite measure $\eta$ let $J_\Gamma(\mu+t\eta)$ be the contribution of just the spectral clusters inside those contours. At small real $t$ it is bounded above by $J$ and equals it at zero. The resolvent Neumann expansion in the form scale gives
$$
 J_\Gamma(\mu+t\eta)
 =J(\mu)+t\int G\,d\eta+
 16 t^2\,\mathcal I\left[\iint q_z(x)R(x,y;z)q_z(y)\,
                                    d\eta(x)d\eta(y)\right]+O(t^3).
 \tag{12}
$$
This follows from boundedness of $\eta:H^1\to H^{-1}$ and uniform boundedness of $R(z):H^{-1}\to H^1$ on the contours. The products use the symmetric kernel, without complex conjugation at fixed $z$. Thus $G$ is real, continuous, and tends to zero at infinity since the $q_z$ form a compact subset of $H^1$.

For any $x\ge0$, take $\eta=\delta_x-\mu/T$. Optimality gives $G(x)\le\lambda=\int G\,d\mu/T$, with equality throughout the support by continuity. In fact
$$
 \lambda=D(\mu)/T .
 \tag{13}
$$
For this, perturb by $t\mu$ and then dilate by $1/(1+t)$. The result has budget $T$ for both signs of small $t$. Track the finite original clusters through this perturbation. In the contour formula at the origin, the old clusters stay away from zero, so the weight $s e^{-2s\sqrt{-z}}$ with $s=1/(1+t)$ is smooth in the perturbation and the form resolvent is differentiable there. Their contribution is differentiable and cannot increase to first order in either direction, even if an extra state appears near zero. By (4) and (12) this derivative is $\int G\,d\mu-D(\mu)$, proving (13). Therefore the support is compact.

Assume now that it has an accumulation point $x_0$. On arbitrarily short intervals $I$ containing $x_0$ choose a nonzero signed measure $\eta$ of total mass zero supported there with bounded density relative to $\mu$. This is possible by taking normalized restrictions to two disjoint subsets of positive mass and subtracting. Both signs are feasible for sufficiently small $t$. Write $N(x)=\eta((-\infty,x])$, supported up to endpoints in $I$. The key local estimate, uniform for $z\in\Gamma$, is
$$
 \iint q_z(x)R(x,y;z)q_z(y)\,d\eta(x)d\eta(y)
 =\int_I q_z(x)^2 N(x)^2dx +O\left(|I|\int_I N(x)^2dx\right).
 \tag{14}
$$

Here is a kernel justification including possible atoms. With $R_0$ the free resolvent,
$$
 R=R_0+4R_0\mu R_0+16R_0\mu R\mu R_0 .
$$
The free kernel is $\exp(-\sqrt{-z}|x-y|)/(2\sqrt{-z})$. It and its first partial derivatives are uniformly bounded on the contours. The kernel of $R$ is bounded by the form estimate and the uniform $H^{-1}$ norm of point evaluation. The last two terms therefore have bounded weak first and mixed partial derivatives, differentiating the two outer free factors separately. The free mixed derivative is the diagonal delta plus a bounded function. The same calculation with one argument fixed shows that $q_z$ is uniformly Lipschitz. Thus
$$
 \partial_x\partial_y\big(q_z(x)R(x,y;z)q_z(y)\big)
     =q_z(x)^2\delta_{x=y}+B_z(x,y),\qquad |B_z|\le C.
$$
The identity follows by the product rule, or approximation of the Lipschitz factors by smooth ones. Integrating twice by parts against $N$ yields (14), since $\|N\|_1^2\le |I|\|N\|_2^2$. One may mollify $\eta$ first. Its primitives converge in $L^2$ on a common compact interval and the continuous kernel pairs converge by weak convergence and bounded total variation.

The first variation in (12) vanishes. By (14) its quadratic coefficient is
$$
 4\int_I G(x)N(x)^2dx+O(|I|\|N\|_2^2)>0
$$
for sufficiently short $I$, since $G(x_0)=\lambda>0$ and $N$ is nonzero in $L^2$. This contradicts maximalit
[... 1581 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:28:33

````
command:
cd /WORK; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
i=s.index("**Known criterion (public issue"); j=s.index("## 1. Proof of Lemma 0")
s=s[:i]+r"""**Known results from public issue #15916 (Soga).** For a maximizer $a$ of $J$ on $\{|a|\le m\}$ put $S(a)=\sum_n(1-2k_n)\psi_n(-1)^2$. That submission proves the following. We cite it and claim none of it.

1. If $S(a)>0$, then $a$ has finite support.
2. $C$ is locally Lipschitz, and at every $m$ where $C'(m)>0$ exists every maximizer has finite support.
3. If $S(a)=0$ for a maximizer at $m=4$, then $C(4D)\ge De^{1-D}C(4)$ for all $D>0$.

**Corollary B (Theorem A together with item 2).** Let $K_{\min}(\theta)\in\{1,2,\dots,\infty\}$ be the least $K$ with $\lim_LB_{L,K}(\theta)/B_L(\theta)=1$. Then $K_{\min}(\theta)\ge1+\log_3(\ln(4\theta)/10.75)$ for $\theta>1/4$, so $K_{\min}(\theta)\to\infty$ as $\theta\to\infty$. For every $\theta_0>0$ the set of $\theta>\theta_0$ with $K_{\min}(\theta)<\infty$ has positive Lebesgue measure.

**What stays open.** The question itself, which is the case $\theta=1$. Theorem A does not decide any single budget with $\theta$ of order one. By items 1 and 3 a positive answer would follow from one inequality at a smaller budget, for example $C(3)\le0.2425$ (section 6). That inequality is open.

"""+s[j:]
i=s.index("## 5. Proof of Corollary B"); j=s.index("## 7. Numerical remarks")
s=s[:i]+r"""## 5. Proof of Corollary B

The lower bound for $K_{\min}$ is Corollary A. For the second statement we use item 2 from #15916. $C$ is locally Lipschitz, hence absolutely continuous on bounded intervals away from 0. By Theorem A, $C(m)<1/e$ for all $m\ge1$ and $C(m)\to1/e$. Since $C$ does not decrease, it is not constant on any half-line $[m_0,\infty)$. So $C'(m)>0$ on a set of positive measure in $[m_0,\infty)$. At such $m$ a maximizer $a$ has finite support by item 2. Then $C_K(m)=C(m)$ for $K=|\mathrm{supp}\,a|$, and the limit is 1 for this $K$ by Lemma 0. $\square$

## 6. A number for the open case

Item 3 with $D=\frac34$ gives $C(3)\ge\frac34e^{1/4}C(4)$ if some maximizer at $m=4$ has $S=0$. At every maximizer $S\ge0$, as shown in #15916. `verify.py` certifies $C(4)\ge0.251827$ with a design with two atoms (#15916 has the sharper bound $0.2518279928$). Since $\frac34e^{1/4}\cdot0.251827>0.2425$, the inequality $C(3)\le0.2425$ would imply a positive answer at $\theta=1$. The best value for $C(3)$ found in our search is $0.2353$. We tried to prove the inequality with relaxations that keep only a few moments of the bound states. They did not reach the required accuracy of 3 percent.

"""+s[j:]
open(p,'w').write(s)
v=open('out/verify.py').read()
v=v.replace("and the number in Proposition C","and the number in section 6").replace("Proposition C number:","Number in section 6:")
open('out/verify.py','w').write(v)
E
grep -n 'Prop\|5\.1\|5\.2' out/proof.md out/verify.py | cut -c1-150
cat > out/README.md <<'E'
# PC-91550: how the best trapped fraction depends on the number of lighter masses

**Status: partial result.** The question fixes the total deficit at 1/L. We study the same chain with total deficit θ/L for every fixed θ > 0. The question itself (θ = 1) stays open.

## Result

Let C(m) and C_K(m) be the limits of L·B_L and L·B_{L,K} for the budget θ/L, with m = 4θ. The ideal value is 1/e. Put γ_K = 1 − 3^(1−K). For all m ≥ 1 and all K ≥ 1

    (1/289) m^(−γ_K)  ≤  1 − e·C_K(m)  ≤  160 m^(−γ_K)
    1/(214 m)         ≤  1 − e·C(m)    ≤  160/m

So one mass leaves a deficit of order 1, two masses m^(−2/3), three masses m^(−8/9), four masses m^(−26/27), and any number of masses m^(−1).

Consequences:

- If K masses reach the optimal leading fraction at budget θ/L, then 3^(K−1) ≥ ln(4θ)/10.75. No fixed K works for all budgets θ/L.
- About log₃ ln(4θ) + 2 masses reach the optimal order.
- With the finite support theorem of public issue #15916, the least sufficient K is finite for a set of budgets of positive measure beyond every θ₀, and it tends to infinity with θ.

## Claims

1. The numerical constants in the proof of the lower bound and the upper bound are correct (interval arithmetic).
2. Every inequality of the lower bound proof holds on 1200 random designs (floating point test, the proof is in `proof.md`).
3. The explicit designs of the upper bound respect the budget and reach the stated deficit on a grid of 40 pairs (K, m) (interval arithmetic). With the lower bound they give C_1 < C_2 at m = 10^7, C_2 < C_3 at m = 10^21 and C_3 < C_4 at m = 10^63.
4. C(4) ≥ 0.251827, C(12) ≥ 0.305940, C(16) ≥ 0.317641 and C(40) ≥ 0.344094, by explicit designs (interval arithmetic).
5. The lattice values L·F_L converge to the continuum value for a design at θ = 1 and one at θ = 4 (floating point test).

The theorem for all K and m is proved in `proof.md`. The program does not replace that proof.

## Reproduce

`python3 -I verify.py` in this folder (Python 3.12, numpy, mpmath, a few seconds). The output is in `check_output.txt`. `src/best_designs.py` is the search behind the table in section 7 of `proof.md`. It also needs scipy, and its output is `runs/best_designs.txt`.

## Closest earlier results

- Zhang and Cui (proposers' note to issue #15677): the continuum limit for θ = 1, C_1 = 1/(2e) < C_2 ≤ C ≤ 257/(258e), and C_K ↑ C. We use their reduction and their test vector. New here: the size of the gap for every K and every budget.
- Soga (issue #15916, posted 2026-12-31 10:14 UTC, during this work): a maximizer with positive dilation derivative has finite support, and an exponential comparison between budgets. That result concerns finite attainment. It gives no bound on the number of masses. We cite it and claim none of it.
- Karabash (arXiv:1308.1943, Theorem 5.2): optimal measures of bounded mass for resonances of a Krein string are finite sums of point masses. The functional is different and no rates are given.

## What stays open

Whether a fixed K suffices at θ = 1. The constants 1/289 and 160 are not sharp, so the theorem decides nothing for θ of order one. In a numerical search two masses were best for θ ≤ 2.5, and three masses were better from θ = 3 on. By issue #15916 a proof of C(3) ≤ 0.2425 would give a positive answer at θ = 1. The best value found for C(3) is 0.2353.
E
sed -n 875,905p <(python3 -I /TOOLS/read_paper.py 1308.1943 --lines 878-892) | head -3; python3 -I /TOOLS/read_paper.py 1308.1943 --lines 876-892 | cut -c1-700

description:
Credit the public issue, write the README and re-read the closest theorem
````

### TOOL RESULT  2026-12-31T10:28:33

````
out/proof.md:98:$$Y_j\le(26.3\,m)^{e_j}\,2.43^{3^{-j}}\le5.13\,m^{e_j},$$
out/proof.md:99:since $26.3^{(1-t)/2}2.43^t\le\max(\sqrt{26.3},2.43)\le5.13$ for $t=3^{-j}\in(0,1]$.
out/proof.md:101:*Step 3.* With $j=K-1$ we get $1-1.8\eta\le5.13\,m^{e_{K-1}}\eta$. So $\eta\ge1/(6.93\,m^{e_{K-1}})$. If $\eta\ge0.15$ this holds too
out/verify.py:46:    ok.append(iv.sqrt(I('26.3')).b < I('5.13').a)
out/verify.py:50:    ok.append((6 * (I('5.13') + I('1.8')) ** 2).b < 289)
out/verify.py:146:        rec = max(G[j + 1] / (5.13 * m ** ((1 - 3. ** -j) / 2) * eta) for j in range(K))
  876: $\Phi(x)=\varphi(x,\omega;\mathrm{d}M_{0}).$
  877: 
  878: This section is devoted to two following theorems.
  879: 
  880: ###### Theorem 5.2 .
  881: 
  882: Let a string $\mathrm{d}M_{0}$ be of minimal decay over $\mathbb{A}_{\mathbb{M}}$
  883: for a frequency $\alpha\in\mathbb{R}$.
  884: Then $\mathrm{d}M_{0}$ consists of a finite number of point masses, i.e.,
  885: $\mathrm{d}M_{0}=\sum_{j=1}^{n}m_{j}\delta(x-a_{j})\mathrm{d}x$
  886: with $n\in\mathbb{N}$, positive $m_{j}$, and distinct increasingly ordered $a_{j}\in\mathcal{I}$.
  887: 
  888: ###### Remark 5.1 .
  889: 
  890: Theorem 5.2 will be further refined in Sections 6.1 and 8 .1,
  891: where additional relations connecting $a_{j}$, $m_{j}$, and $\Phi$ will be derived and an iterative procedure for calculation of $m_{j}$ and $a_{j}$ will be given.
  892:
````

### TOOL CALL Bash  2026-12-31T10:29:08

````
command:
cd /WORK; NOW=$(date -u '+%Y-%m-%d %H:%M')
python3 -I - "$NOW" <<'E'
import sys,json
now=sys.argv[1]
r='out/README.md'; s=open(r).read()
s=s.replace("In a numerical search two masses were best for θ ≤ 2.5, and three masses were better from θ = 3 on.","In a numerical search at θ = 0.75, 1, 2.5, 3, 4, 10 and 20 a third mass gave no gain up to θ = 2.5 and a gain from θ = 3 on.")
open(r,'w').write(s)
open('out/runs/best_designs.txt','a').write("extra run with other starting points: m=80 K=4 eJ=0.965264 a=[13.15463, 50.4697, 13.47048, 2.90518] t=[0, 0.10022, 0.47319, 1.95038]\n")
open('out/log.md','a').write(f"""- 2026-12-31 09:11 Start of the main session. Public issue search: no submission on this problem.
- 2026-12-31 09:50 Tested positivity of the dilation derivative S at budget 1/L with closed identities, relaxations, critical points with 2 to 4 atoms and deformations. No proof. The largest value found with S <= 0 is 0.2437 against 0.2518.
- 2026-12-31 09:56 Computed the best designs for larger budgets. A third mass helps from about theta = 3. This led to the rate law for budget theta/L.
- 2026-12-31 10:00 Tested every step of the lower bound on 1500 random designs. No violation.
- 2026-12-31 10:07 Wrote the proof of the rate law with explicit constants, and a finite support criterion for maximizers with finitely many bound states.
- 2026-12-31 10:13 Tried to bound the maximum at budget 3/(4L) by a relaxation with three moments of the projected test vector. Values e*J: 0.712, then 0.690 and 0.684 with extra constraints. Needed 0.659. Dead end.
- 2026-12-31 10:15 First runs of the checker. Fixed two bugs in it. A target taken from the search code was too large by 4e-6. The interval value and the lattice formula agree with each other, so the search values were recomputed.
- 2026-12-31 10:18 Repeated the prior-work search (citing papers, theses, web pages, general theorem). Found public issue #15916, posted at 10:14 UTC. It proves a stronger finite support criterion than ours and the comparison between budgets that we had also derived. Both were removed from our claims and are cited.
- 2026-12-31 10:24 Relaxations that couple the ground state and the other states at budget 1/L. Values e*J with S <= 0: 0.677 in one run, but 0.688 with three atoms and 0.690 with three states. Needed 0.6845. Dead end.
- 2026-12-31 10:28 Added the exact conditions for S = 0. One run used a wrong cap and was discarded. With the correct cap the search gave J = 0.2448 for two states and 0.2601 for three. Needed below 0.2518. Dead end. The case theta = 1 stays open.
- {now} Final public issue search and deliverables.
""")
open('out/sources.md','a').write("""- https://github.com/OpenRSI-Foundation/physics-commons/issues/15916 and https://github.com/gawakkyu0603-bit/physics/tree/831d8a31fd6963c839d781750dc0f62fffd068b6/OpenRSI-Physics/physics-commons-pc91550 : issue text and proof.md, all sections. Finite support when the dilation derivative is positive, local Lipschitz bound, comparison V(T) >= T e^(1-T) V(1), value of a two-atom design. Used in Corollary B and section 6.
- https://arxiv.org/abs/1308.1943 : Theorem 5.2 read again to state the closest published result.
""")
res=dict([setup field],claim="partial result",
title="Budget θ/L: 1/e - C_K has exact order θ^(-1+3^(1-K)), so no fixed K serves all θ (θ=1 stays open)",
open_part="How the best trapped fraction with at most K lighter masses compares with the unrestricted optimum, for the same chain with total deficit θ/L and any fixed θ. The question as stated is θ = 1 and is not settled.",
builds_on="#15677 (Zhang and Cui: continuum reduction, test vector) and #15916 (Soga: finite support when the dilation derivative is positive, comparison between budgets), the latter only for Corollary B and the remark on θ = 1",
result="This is a partial result. It does not settle the stated case of total deficit $1/L$. For total deficit $\\theta/L$ put $m=4\\theta$ and let $C_K(m)$ and $C(m)$ be the limits of $L B_{L,K}$ and $L B_L$. For all $m\\ge1$ and $K\\ge1$ we prove $m^{-\\gamma_K}/289\\le 1-eC_K(m)\\le160\\,m^{-\\gamma_K}$ with $\\gamma_K=1-3^{1-K}$, and $1/(214m)\\le1-eC(m)\\le160/m$. So the gap to the ideal value $1/e$ has order $1, m^{-2/3}, m^{-8/9}, m^{-26/27},\\dots$ for $K=1,2,3,4,\\dots$ masses, and $m^{-1}$ without a limit on $K$. If $K$ masses reach the optimal leading fraction at budget $\\theta/L$, then $3^{K-1}\\ge\\ln(4\\theta)/10.75$, so no fixed $K$ works for all budgets. Together with #15916, the least sufficient $K$ is finite on a set of budgets of positive measure beyond every $\\theta_0$ and tends to infinity with $\\theta$. The constants are not sharp, and the theorem decides no single budget with $\\theta$ of order one.".replace("\\,",""),
checker_note="verify.py checks the constants and 40 explicit designs in interval arithmetic, tests every inequality of the lower bound on 1200 random designs in floating point, and compares the lattice with the continuum. The theorem for all K and m rests on the written proof.",
sources=["Zhang and Cui, proposers' note, https://github.com/DelicateNorman/impulse-trapping-mass-budget/blob/332d2554842cfd1adfaf49a32f4ffa2df0a0f985/proof.md, continuum reduction, test vector, known bounds",
"Soga, public issue #15916 and its proof.md, https://github.com/OpenRSI-Foundation/physics-commons/issues/15916, finite support criterion and comparison between budgets",
"I. M. Karabash, arXiv:1308.1943, https://arxiv.org/abs/1308.1943, Theorem 5.2, closest published theorem on finitely many point masses",
"Hundertmark, Lieb, Thomas, arXiv:math-ph/9806012, https://arxiv.org/abs/math-ph/9806012, Theorem 5, background and used only in exploratory relaxations",
"Gavrilov and Shishkina, arXiv:2310.06812, https://arxiv.org/abs/2310.06812, abstract and section 5.2 up to equation (5.40), localized mode of one lighter mass"],
software="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1, scipy 1.16.3 (search only)",
notes=["Method: projection of exp(x/2) on the bound states, a recursion of cube root type for the heights of the projected vector between atoms, and zigzag eigenfunctions for the upper bound",
"Hypotheses: total deficit at most θ/L with θ fixed, 4θ >= 1, modified sites at j >= 0, L to infinity",
"Open: the question itself (θ = 1). By #15916 the inequality C(3) <= 0.2425 would give a positive answer there. The best value found is 0.2353 and the inequality is not proved",
"Closest earlier results: Zhang and Cui (C_1 < C_2 <= C <= 257/(258e) at θ = 1), Soga #15916 (finite support when the dilation derivative is positive), Karabash Theorem 5.2 (another functional). New here: the exact order of the gap for every K and every budget",
"A numerical search suggests that a third mass starts to help near θ = 3. Those values are best found in a search, not proved optimal"],
[setup field])
print(len(res['title'])); json.dump(res,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
cat >> notes.md <<'E'
## Self-check list
- Direction: 289=ceil(6*6.93^2=288.2), 214=ceil(213.9), 58.2, 160 all upper roundings, 10.75>ln 46240=10.7416 (weaker bound, correct side). m/m' needs upper bound 4.361 ok.
- Printed: 42.97 is a ceiling, C lower bounds are floors, table rounded down.
- PASS wording: claims 2 and 5 say floating point tests. Theorem rests on proof.md.
- Ends: K=1 (gamma=0, D=1, a_1=1), m=1 (trivial upper bound), eta>=.15, t_1>0, a=0, fewer atoms than K, infinitely many states (u uses k_n<=1 only) all covered.
- Model: budget theta/L, NOT 1/L. Said in title, README first line, result. Claim type partial.
- Closest: #15916, #15677 note, Karabash 5.2 named.
E
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -3 check_output.txt | cut -c1-420; rm -rf __pycache__ src/__pycache__; ls -R . | head -30; grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md' -r . | head; grep -n ';' README.md proof.md log.md sources.md summary.json | cut -c1-140; head -8 log.md | cut -c1-160
python3 -I /TOOLS/list_issues.py PC-91550 | grep '^#'; python3 -I /TOOLS/list_issues.py PC-91550 --comments 15677 | tail -3 | cut -c1-300; date -u

description:
Write log, sources and result file, rerun the checker, and do the final consistency and issue checks
````

### TOOL RESULT  2026-12-31T10:29:11

````
97
exit 0
CLAIM 4: PASS  interval bounds C(m=4)>=0.251827 (2 atoms), C(m=12)>=0.305940 (3 atoms), C(m=16)>=0.317641 (3 atoms), C(m=40)>=0.344094 (3 atoms). The design for m=4 has the states k=['0.374672', '1.3818'] and S>0. Number in section 6: (3/4)e^(1/4)*0.251827 > 0.2425. Controls (target 0.2519, mass 4.0001) are rejected
CLAIM 5: PASS  theta=1: |L F_L - J| = 1.4e-06 at L=100 and 3.5e-10 at L=6400, theta=4: |L F_L - J| = 5.4e-05 at L=100 and 3.2e-08 at L=6400. Formula against a dense matrix: 4.0e-12
ALL CLAIMS PASS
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
best_designs.txt

./src:
best_designs.py
# Log (UTC)
- 2026-12-31 08:41 Read the problem, proposal and thread. No earlier answers listed.
- 2026-12-31 08:44 Optimized the limiting problem for 2 to 5 atoms. Best value 0.2518279929 each time, reached with two atoms.
- 2026-12-31 08:46 Tested the second variation, threshold resonances and the multiplier numerically. Read the proposers' note.
- 2026-12-31 08:47 First resonance check in double precision had 8 mismatches in 333 designs. Opened the cited papers.
- 2026-12-31 08:48 A smaller step made it worse (150 mismatches, rounding). Repeated in 50 digits: 332 designs, no mismatch, worst relative error 5e-11.
- 2026-12-31 08:49 Wrote the plan. Proof of finite support is sketched, two steps are still open.
- 2026-12-31 09:11 Prior-work search in papers, citing papers, public issues, theses, GitHub and Zenodo. No source answers the question. Nearest precedent is Th
#15916 by gawakkyu0603-bit, 2026-12-31T10:14:30Z, labels type:solution,needs-review,no-checker
  Result: In the continuum problem let $V(T)$ be the optimal trapped intensity at mass budget $T$. If a maximizing measure has strictly positive dilation derivative $$ D=\sum_i (1-2\kappa_i)|\psi_i(-1)|^2, $$ then it has finite support. At every differentiability point with $V'(T)>0$, all maximizers

1 issue(s) name PC-91550
Thu Dec 31 10:29:11 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:29:18

````
command:
cd /WORK/out; sed -n 1,64p proof.md | cut -c1-700; sed -n '/## 5/,$p' proof.md | cut -c1-600 | tail -28

description:
Final read of the statement and closing sections of the proof
````

### TOOL RESULT  2026-12-31T10:29:18

````
# Trapping a distant impulse with at most K lighter masses: the rate law for budget θ/L

## 0. Setting, results, and what stays open

The question fixes the total deficit at $1/L$. We study the same chain with total deficit at most $\theta/L$, where $\theta>0$ is fixed and $L\to\infty$. The question is the case $\theta=1$. Rescaling lengths shows that this is the same as keeping the budget $1/L$ and putting the source at distance about $\theta L$.

Write $B_L(\theta)$ and $B_{L,K}(\theta)$ for the suprema with this budget. Put $m=4\theta$.

**Continuum problem.** For a nonnegative Borel measure $a$ on $[0,\infty)$ of finite mass $|a|$ let $H_a=-d^2/dx^2-a$ on $L^2(\mathbb R)$, defined by the form $\int|u'|^2-\int|u|^2da$ on $H^1(\mathbb R)$. Let $-k_n^2$ with $k_n>0$ be its negative eigenvalues and $\psi_n$ real orthonormal eigenfunctions. Define
$$J(a)=\sum_n\psi_n(-1)^2,\qquad C(m)=\max_{|a|\le m}J(a),\qquad C_K(m)=\max_{|a|\le m,\ |\mathrm{supp}\,a|\le K}J(a).$$

**Lemma 0 (reduction).** For every $\theta>0$ and $K\ge1$ we have $L\,B_L(\theta)\to C(4\theta)$ and $L\,B_{L,K}(\theta)\to C_K(4\theta)$. Both maxima exist, $J$ is continuous for vague convergence on $\{|a|\le m\}$, and $C_K(m)\uparrow C(m)$ as $K\to\infty$.

For $\theta=1$ this is formula (1) of the proposers' note (Zhang and Cui). Section 1 repeats their argument with the constants for general $\theta$.

**Theorem A (rate law).** Put $\gamma_K=1-3^{1-K}$. For all real $m\ge1$ and all integers $K\ge1$
$$\frac{1}{289}\,m^{-\gamma_K}\ \le\ 1-e\,C_K(m)\ \le\ 160\,m^{-\gamma_K},\qquad \frac{1}{214\,m}\ \le\ 1-e\,C(m)\ \le\ \frac{160}{m}.$$

So the deficit from the ideal value $1/e$ has order $1,\ m^{-2/3},\ m^{-8/9},\ m^{-26/27},\dots$ for $K=1,2,3,4,\dots$ and order $m^{-1}$ without a limit on $K$.

**Corollary A.** Let $\theta>1/4$. If $\lim_L B_{L,K}(\theta)/B_L(\theta)=1$, then $3^{K-1}\ge\ln(4\theta)/10.75$. In particular no fixed $K$ works for all budgets $\theta/L$. Conversely $K\ge 2+\log_3\ln(4\theta)$ with $4\theta\ge160$ masses reach the optimal order, that is $1-eC_K(4\theta)\le160/(4\theta)$.

The corollary says that the limit is strictly below 1. For fixed $K\ge2$ this limit still tends to 1 as $\theta\to\infty$, because $C_K$ and $C$ both tend to $1/e$. What fails is equality at each large $\theta$.

**Known results from public issue #15916 (Soga).** For a maximizer $a$ of $J$ on $\{|a|\le m\}$ put $S(a)=\sum_n(1-2k_n)\psi_n(-1)^2$. That submission proves the following. We cite it and claim none of it.

1. If $S(a)>0$, then $a$ has finite support.
2. $C$ is locally Lipschitz, and at every $m$ where $C'(m)>0$ exists every maximizer has finite support.
3. If $S(a)=0$ for a maximizer at $m=4$, then $C(4D)\ge De^{1-D}C(4)$ for all $D>0$.

**Corollary B (Theorem A together with item 2).** Let $K_{\min}(\theta)\in\{1,2,\dots,\infty\}$ be the least $K$ with $\lim_LB_{L,K}(\theta)/B_L(\theta)=1$. Then $K_{\min}(\theta)\ge1+\log_3(\ln(4\theta)/10.75)$ for $\theta>1/4$, so $K_{\min}(\theta)\to\infty$ as $\theta\to\infty$. For every $\theta_0>0$ the set of $\theta>\theta_0$ with $K_{\min}(\theta)<\infty$ has positive Lebesgue measure.

**What stays open.** The question itself, which is the case $\theta=1$. Theorem A does not decide any single budget with $\theta$ of order one. By items 1 and 3 a positive answer would follow from one inequality at a smaller budget, for example $C(3)\le0.2425$ (section 6). That inequality is open.

## 1. Proof of Lemma 0

The proof follows section 2 of the proposers' note. Put $h=1/L$ and let $h\theta\le1/2$. After multiplication by $(-1)^j$ the modes above the band are the negative spectrum of $A_h=h^{-2}M^{-1}(D-4\,\mathrm{diag}(d_j))$ in the inner product weighted by $M=\mathrm{diag}(1-d_j)$. Here $D$ is the matrix with 2 on the diagonal and $-1$ next to it.

*Lower bound of the spectrum.* On the lattice $\|u\|_\infty^2\le\|u\|_2\|\nabla u\|_2$. So $\|\nabla u\|^2-4\sum d_j|u_j|^2\ge\|\nabla u\|^2-4\theta h\|u\|\|\nabla u\|\ge-4
[... 6098 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:30:17

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-91550 2>&1 | cut -c1-300 | tail -8; ls dl/issue_new; wc dl/issue_new/*; grep -n "S = 0\|S=0\|S(a)=0\|infinitely many" notes.md | cut -c1-400 | head -30; wc notes.md

description:
Check time, public issues and notes on the zero-S obstacle
````

### TOOL RESULT  2026-12-31T10:30:18

````
Thu Dec 31 10:30:17 UTC 2026
#15916 by gawakkyu0603-bit, 2026-12-31T10:14:30Z, labels type:solution,needs-review,no-checker
  [PC-91550] Solution: A dilation criterion for finite optimal trapping
  Result: In the continuum problem let $V(T)$ be the optimal trapped intensity at mass budget $T$. If a maximizing measure has strictly positive dilation derivative $$ D=\sum_i (1-2\kappa_i)|\psi_i(-1)|^2, $$ then it has finite support. At every differentiability point with $V'(T)>0$, all maximizers

1 issue(s) name PC-91550
15916.md
proof.md
s.json
   58   387  3360 dl/issue_new/15916.md
  220  2243 16986 dl/issue_new/proof.md
    0  1173 18389 dl/issue_new/s.json
  278  3803 38735 total
5:- Closed identities at lambda=0 (verified): S=0, Phi(0)=0, a0*Phi'(0)=-J (energy e=0), int_0^inf Phi<=0 closed form.
6:- wk/feas.py: {e=0, Phi(t)=Phi'(t)=0} at second atom t plus S=0 (or Phi(0)=0) infeasible numerically (K=3,4).
7:- sup J on S<=0: 0.24369 (3 percent margin). On S=0,Phi(0)=0: about 0.226 at mass 4.
39:- + P1: 0.6845 at m=3, still > .6589. NEW: work at m=4 directly with S=0 AND Phi(0)=0 (lam=0, 0 in supp). True sup about .2262e=.615 (10 percent margin), need relaxed sup < .68455.
47:- wk/cb.py: lam=0 identities (S=0, Phi(0)=0, e=0 fixes a_0, int Phi<=0) + moment3 with first atom a_0. FIRST RUN INVALID (used pi_n<=1/2 for all n, true only for the ground state).
54:- Ends: K=1 (gamma=0, D=1, a_1=1), m=1 (trivial upper bound), eta>=.15, t_1>0, a=0, fewer atoms than K, infinitely many states (u uses k_n<=1 only) all covered.
  56 1190 7738 notes.md
````

### TOOL CALL Bash  2026-12-31T10:30:18

````
command:
cd /WORK; grep -n "S(a)\|S>0\|S=0\|infinit\|finite support\|accumul" dl/issue_new/*proof* | cut -c1-420 | head -50

description:
Find where the public proof uses S positive
````

### TOOL RESULT  2026-12-31T10:30:18

````
20:2. If $D(\mu)>0$, then $\mu$ has finite support. In particular the answer to the original question is affirmative if even one maximizing measure at $T=1$ has $D>0$.
21:3. The function $V$ is locally Lipschitz. At any budget where $V'(T)>0$ exists, **every** maximizer has finite support. This gives finite attainment at a set of budgets of positive Lebesgue measure.
23:The argument treats unbounded support and bound states accumulating at threshold. It does not prove $D>0$ at the specific budget in the question.
100:## 3. Truncation if there are infinitely many bound states
102:Write $M(R)=\mu([R,\infty))$ and $\nu_R=\mu|_{[0,R)}$. We prove that if there are infinitely many negative eigenvalues, there are $R\to\infty$ with $M(R)>0$ such that
112:The Hardy bound follows by integration by parts and Cauchy–Schwarz. Imposing Dirichlet conditions at $0,b$ costs at most two dimensions and the bounded interval has only finitely many negative eigenvalues by compact embedding and the form bound. This contradicts infinitude.
160:## 4. From finitely many bound states to finite support
176:This follows from boundedness of $\eta:H^1\to H^{-1}$ and uniform boundedness of $R(z):H^{-1}\to H^1$ on the contours. The products use the symmetric kernel, without complex conjugation at fixed $z$. Thus $G$ is real, continuous, and tends to zero at infinity since the $q_z$ form a compact subset of $H^1$.
185:Assume now that it has an accumulation point $x_0$. On arbitrarily short intervals $I$ containing $x_0$ choose a nonzero signed measure $\eta$ of total mass zero supported there with bounded density relative to $\mu$. This is possible by taking normalized restrictions to two disjoint subsets of positive mass and subtracting. Both signs are feasible for sufficiently small $t$. Write $N(x)=\eta((-\infty,x])$, suppo
207:for sufficiently short $I$, since $G(x_0)=\lambda>0$ and $N$ is nonzero in $L^2$. This contradicts maximality. The compact support has no accumulation point and hence is finite.
220:**Status.** This rules out both infinitely many negative states and infinitely many support points when the dilation derivative is positive. The fixed paper proves the continuum reduction, the one-defect optimum, a strict improvement by two defects, and necessary conditions for finite maximizers. The criterion above leaves open whether all maximizers at $T=1$ could have zero derivative and infinite support.
````

### TOOL CALL Bash  2026-12-31T10:35:25

````
command:
cd /WORK; cat >> notes.md <<'E'
## 10:45 UTC NEW ROUTE (Theorem C): S=0 and at most 2 negative states => finite support
G=-sum Res q_z(x)^2, E_j,D_j,C_j=-sum Res z^j(q^2,qq',q'^2). E_j'=2D_j, dD_j=(C_j-E_{j+1})dx-E_j da, dC_j=-2D_{j+1}dx-2D_j^avg da.
lam=0: G<=0, G=0 on supp => C_0+E_1=0, G''=-4E_1. Far field: G ~ -c x e^{-2k_min x} => support bounded.
Accumulation pt: E_0=E_1=D_0=D_1=D_2=C_0=0, C_1=E_2=P. Interpolating polys A,D,B of degree<2N: N=2 gives AB-D^2 deg 3 divisible by deg 4 => P=0, A,B,D const, contradiction with d/dz(q'/q)>0.
N>=3: P<0 not excluded (soliton-type singular arcs, deg count allows N>=3). So theta=1 stays open only if every maximizer has S=0 and >=3 states.
E
grep -n "^def \|^class \|^import\|^from" out/verify.py | head -60; wc -l out/verify.py; tail -30 out/verify.py; cat out/check_output.txt | cut -c1-200 | tail -14; grep -n "a_1\|1.26186\|1.62909" out/verify.py | head

description:
Record the new route and inspect the checker's structure
````

### TOOL RESULT  2026-12-31T10:35:25

````
11:import sys
12:from fractions import Fraction
13:import numpy as np
14:import mpmath as mp
15:from mpmath import iv, mpf
20:def report(n, ok, text):
26:def claim1():
75:def states(a, t):
103:def claim2():
161:def design_bounds(K, m):
193:def claim3():
234:def shoot(k, a, t, ctx):
248:def J_mp(a, t):
270:def decimal_iv(x):
274:def J_lower(a, t):
308:def claim4():
337:def lattice_F(d, pos, L):
370:def lattice_dense(d, pos, L, pad):
380:def claim5():
407 out/verify.py


def claim5():
    ok = True
    txt = []
    for th, a, t in ((1, (1.2619, 2.7381), (0, 1.62905)), (4, (3.18256, 10.7286, 2.08884), (0, .46864, 2.38755))):
        J = float(J_mp([repr(x) for x in a], [repr(x) for x in t]))
        err = []
        for L in (100, 400, 1600, 6400):
            pos = np.rint(np.array(t) * L).astype(int)
            err.append(abs(L * lattice_F(np.array(a) / 4 / L, pos, L) - J))
        ok &= err[-1] < 1e-3 * J and err[-1] < err[0] / 8
        txt.append(f"theta={th}: |L F_L - J| = {err[0]:.1e} at L=100 and {err[-1]:.1e} at L=6400")
    L = 12
    d = np.array([1.2, 2.8]) / 4 / L
    pos = np.array([0, 19])
    f1, f2 = lattice_F(d, pos, L), lattice_dense(d, pos, L, 500)
    ok &= abs(f1 - f2) < 1e-9
    # negative control: a source on the wrong site changes the value
    ctrl = abs(lattice_F(d, pos, L + 1) - f2) > 1e-4
    ok &= ctrl
    report(5, ok, "; ".join(txt).replace("; ", ", ") + f". Formula against a dense matrix: {abs(f1-f2):.1e}")


if __name__ == "__main__":
    for c in (claim1, claim2, claim3, claim4, claim5):
        c()
    good = len(RESULTS) == 5 and all(RESULTS.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
CLAIM 1: PASS  27/27 constant inequalities hold (intervals, 50 digits), control with constant 3 instead of 6 fails as it should
CLAIM 2: PASS  1200 random designs, largest ratio to the proved bounds: identity error 2.2e-16, |b-u|^2 0.327, |z|^2 0.058, values at 0 0.318, gap lemma 0.012, heights 0.067, final bound 0.0069 (all m
CLAIM 3: PASS  40 designs (K up to K_0, m from 160 to 1.6e102) have mass <= m and (1-eJ) m^gamma <= 42.97 <= 58.2. With the bound of Theorem A: C_1<C_2 at m=1e7, C_2<C_3 at m=1e21, C_3<C_4 at m=1e63. 
CLAIM 4: PASS  interval bounds C(m=4)>=0.251827 (2 atoms), C(m=12)>=0.305940 (3 atoms), C(m=16)>=0.317641 (3 atoms), C(m=40)>=0.344094 (3 atoms). The design for m=4 has the states k=['0.374672', '1.38
CLAIM 5: PASS  theta=1: |L F_L - J| = 1.4e-06 at L=100 and 3.5e-10 at L=6400, theta=4: |L F_L - J| = 5.4e-05 at L=100 and 3.2e-08 at L=6400. Formula against a dense matrix: 4.0e-12
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-31T10:35:42

````
command:
mkdir -p /WORK/wk; cd /WORK/wk; cat > tc.py <<'E'
# test of the hierarchy, of G as gradient, and of S=lambda*m
from mpmath import mp, mpf, mpc, exp, sinh, cosh, sqrt, findroot, pi, diff
import random
mp.dps=30
def right(k,xs,as_,x):
    # decaying solution (f,f') at x (right limit), f=e^{-k(x-X)} beyond the last atom
    X=max(xs[-1],x); f,g=exp(-k*(X-xs[-1])),-k*exp(-k*(X-xs[-1])); p=X
    for y,a in reversed(list(zip(xs,as_))):
        if y<=x: break
        d=p-y; f,g=f*cosh(k*d)-g*sinh(k*d)/k, g*cosh(k*d)-f*k*sinh(k*d); p=y
        g=g+a*f
    d=p-x
    if d>0: f,g=f*cosh(k*d)-g*sinh(k*d)/k, g*cosh(k*d)-f*k*sinh(k*d)
    return f,g
def W(k,xs,as_):
    f,g=right(k,xs,as_,mpf(-1)); return k*f-g
def q(k,xs,as_,x):
    f,g=right(k,xs,as_,x); w=W(k,xs,as_)
    return f/w,g/w      # source -1, left solution e^{k(x+1)}
def states(xs,as_):
    M=sum(as_); n=400; r=[]; pv=None
    for i in range(1,n+1):
        k=M/2*mpf(i)/n*mpf('1.0001'); v=W(k,xs,as_)
        if pv is not None and v*pv<0: r.append(findroot(lambda t:W(t,xs,as_),(k-M/2/n,k),solver='anderson',tol=1e-40))
        pv=v
    return r
def moms(xs,as_,x,js,ks,n=48,rad=None):
    # -sum Res z^j (q^2,qq',q'^2), circles in k
    out={j:[mpf(0)]*3 for j in js}
    for k0 in ks:
        r=min([k0/2]+[abs(k0-o)/2 for o in ks if o!=k0])
        for t in range(n):
            u=r*mp.expjpi(2*mpf(t)/n); k=k0+u; a,b=q(k,xs,as_,x); z=-k*k
            w=-(-2*k)*u/n
            for j in js:
                c=w*z**j; o=out[j]; out[j]=[o[0]+c*a*a,o[1]+c*a*b,o[2]+c*b*b]
    return {j:[mp.re(v) for v in o] for j,o in out.items()}
def J(xs,as_,ks=None):
    s=0
    for k in ks or states(xs,as_):
        n=48;r=k/4
        # residue of R(-1,-1)=1/W~ : R=f/w at -1
        r=min([k/2]+[abs(k-o)/2 for o in (ks or states(xs,as_)) if o!=k])
        s+=mp.re(sum(-(-2*(k+r*mp.expjpi(2*mpf(t)/n)))*r*mp.expjpi(2*mpf(t)/n)*q(k+r*mp.expjpi(2*mpf(t)/n),xs,as_,mpf(-1))[0] for t in range(n))/n)
    return s
random.seed(5)
xs=[mpf(0),mpf('0.9'),mpf('2.7')]; as_=[mpf('1.3'),mpf('1.6'),mpf('0.9')]
ks=states(xs,as_); print('ks',[mp.nstr(k,8) for k in ks],'J',mp.nstr(J(xs,as_,ks),12))
h=mpf(10)**-6; x=mpf('1.7')
m0=moms(xs,as_,x,[0,1,2,3],ks); mp_=moms(xs,as_,x+h,[0,1,2],ks); mm=moms(xs,as_,x-h,[0,1,2],ks)
for j in (0,1,2):
    d=[(mp_[j][i]-mm[j][i])/(2*h) for i in range(3)]
    print(j,mp.nstr(d[0]-2*m0[j][1],5),mp.nstr(d[1]-(m0[j][2]-m0[j+1][0]),5),mp.nstr(d[2]+2*m0[j+1][1],5),mp.nstr(d[2],5))
# jumps at the atom 0.9
e=mpf(10)**-15; L=moms(xs,as_,xs[1]-e,[0,1],ks); R=moms(xs,as_,xs[1],[0,1],ks)
for j in (0,1): print('jump',mp.nstr(R[j][1]-L[j][1]+as_[1]*R[j][0],5),mp.nstr(R[j][2]-L[j][2]+as_[1]*(R[j][1]+L[j][1]),5))
# gradient
for y in (mpf('0.4'),mpf('3.3')):
    t=mpf(10)**-7; X=sorted(xs+[y]); i=X.index(y)
    f=lambda s:J(X,as_[:i]+[s]+as_[i:],[k for k in states(X,as_[:i]+[s]+as_[i:]) if k>mpf('0.05')])
    print('grad',mp.nstr((f(t)-f(-t))/(2*t),10),mp.nstr(moms(xs,as_,y,[0],ks)[0][0],10))
# K=2 optimum at m=4
xs=[mpf(0),mpf('1.62909')]; as_=[mpf('1.26186'),mpf('2.73814')]; ks=states(xs,as_)
JJ=[]; S=0
for k in ks:
    u=J(xs,as_,ks) if 0 else None
G=lambda x:moms(xs,as_,mpf(x),[0],ks)[0][0]
A=[]
for k in ks:
    n=48;r=min([k/2]+[abs(k-o)/2 for o in ks if o!=k]); s=mp.re(sum(2*(k+r*mp.expjpi(2*mpf(t)/n))*r*mp.expjpi(2*mpf(t)/n)*q(k+r*mp.expjpi(2*mpf(t)/n),xs,as_,mpf(-1))[0] for t in range(n))/n); A.append(s)
S=sum((1-2*k)*a for k,a in zip(ks,A))
print('opt',mp.nstr(sum(A),12),'S/4',mp.nstr(S/4,8),'G at atoms',mp.nstr(G(0),8),mp.nstr(G(xs[1]),8))
print('G max on grid',mp.nstr(max(G(mpf(i)/10) for i in range(0,120)),8),'G(20),G(40)',mp.nstr(G(20),6),mp.nstr(G(40),6))
E
P=python3; $P -c "import mpmath" 2>/dev/null || P=/TOOLS/python3; time timeout 110 $P -I tc.py

description:
Test the new hierarchy identities numerically
````

### TOOL RESULT  2026-12-31T10:35:46

````
ks ['0.27431091', '1.0342149'] J 0.104952387153
0 1.309e-14 -1.2198e-15 -1.4766e-15 0.019635
1 1.4766e-15 -7.2772e-15 1.2828e-14 0.002215
2 -1.2828e-14 1.8372e-14 -2.4972e-14 -0.019242
jump 9.1932e-18 -7.9162e-17
jump 7.7151e-18 1.3883e-17
grad -0.03232276981 -0.03232276981
grad -0.01031113007 -0.01031113007
opt 0.251827992902 S/4 0.014239614 G at atoms 0.01423778 0.014239846
G max on grid 0.01423778 G(20),G(40) -7.77819e-7 -5.11553e-13

real	0m3.987s
user	0m3.954s
sys	0m0.031s
````

### TOOL CALL Bash  2026-12-31T10:36:58

````
command:
cd /WORK; cp out/proof.md wk/proof_before_C.md; cp out/verify.py wk/verify_before_C.py
cat > wk/secC.md <<'E'
## 6. Proof of Theorem C

Let $a$ be a maximizer of $J$ on $\{|a|\le m\}$ with $S(a)=0$, and let $H_a$ have $N\in\{1,2\}$ negative eigenvalues $z_n=-k_n^2$. ($N=0$ is impossible because $C(m)>0$.) They are simple. Let $z=-k^2$ with $\mathrm{Re}\,k>0$, and let $q_z=(H_a-z)^{-1}\delta_{-1}$. Near $z_n$ the function $q_z(x)$ has a simple pole with residue $-\psi_n(-1)\psi_n(x)$. Fix small disjoint circles around the $z_n$, inside $\mathbb C\setminus[0,\infty)$. For $x\ge0$ and $j\ge0$ put
$$E_j=-\sum_n\mathrm{Res}_{z_n}z^jq_z(x)^2,\quad D_j=-\sum_n\mathrm{Res}_{z_n}z^jq_z(x)q_z'(x),\quad C_j=-\sum_n\mathrm{Res}_{z_n}z^jq_z'(x)^2,\quad G=E_0 .$$
All are real. $E_j$ is continuous. $D_j$ and $C_j$ have one-sided limits, and we use right limits unless we say otherwise. On $(0,\infty)$ we have $q'\,'=-zq\,dx-q\,da$, hence
$$E_j'=2D_j,\qquad dD_j=(C_j-E_{j+1})dx-E_j\,da,\qquad dC_j=-2D_{j+1}dx-2\bar D_j\,da,\tag{6.1}$$
where $\bar D_j$ is the mean of the left and right limits.

**Step 1. $G\le0$ on $[0,\infty)$ and $G=0$ on $\mathrm{supp}\,a$.** Let $\eta$ be a finite signed measure with $a+t\eta\ge0$ and $|a+t\eta|\le m$ for small $t\ge0$. Let $J_\Gamma(t)$ be the part of $J(a+t\eta)$ that comes from eigenvalues inside the circles. It is differentiable, because $\eta$ is a bounded operator from $H^1$ to $H^{-1}$. Other negative eigenvalues contribute nonnegative terms, so $J(a+t\eta)\ge J_\Gamma(t)$ and $J(a)=J_\Gamma(0)$. Maximality gives $J_\Gamma'(0)\le0$. The derivative of the resolvent in direction $\eta$ is $(H_a-z)^{-1}\eta(H_a-z)^{-1}$, so $J_\Gamma'(0)=\int G\,d\eta$.

Put $\lambda=|a|^{-1}\int G\,da$. The choice $\eta=\delta_x-a/|a|$ gives $G(x)\le\lambda$ for every $x\ge0$. Integration against $a$ gives equality $a$-almost everywhere, and by continuity $G=\lambda$ on $\mathrm{supp}\,a$.

It remains to show $\lambda|a|=S(a)$. For $c,s$ near 1 let $a_{c,s}$ be $c$ times the image of $a$ under $x\mapsto sx$. The substitution $\psi(x)=s^{-1/2}\varphi(x/s)$ shows that $H_{a_{c,s}}$ is unitarily equivalent to $s^{-2}H_{csa}$. Let $k_n(\tau)$ and $A_n(\tau)=\psi_n(0)^2$ belong to $H_{\tau a}$. They are analytic near $\tau=1$. The part of $J(a_{c,s})$ from the $N$ continued eigenvalues is
$$J_\Gamma(c,s)=\sum_ns^{-1}A_n(cs)\,e^{-2k_n(cs)/s}.$$
So at $(1,1)$ we get $\partial_sJ_\Gamma=\partial_cJ_\Gamma-\sum_n(1-2k_n)A_ne^{-2k_n}=\partial_cJ_\Gamma-S(a)$. The measures $a_{1,s}$ are admissible for $s$ on both sides of 1, so $\partial_sJ_\Gamma=0$. Also $\partial_cJ_\Gamma=\int G\,da=\lambda|a|$. Hence $\lambda|a|=S(a)=0$, and Step 1 is proved.

**Step 2. The support is bounded.** For $\mathrm{Re}\,k>0$ let $f(x,k)=e^{-kx}h(x,k)$ be the solution of $-f''-af=-k^2f$ with
$$h(x,k)=1-\int_{(x,\infty)}\frac{1-e^{-2k(y-x)}}{2k}\,h(y,k)\,da(y).$$
The kernel is bounded by $1/|k|$ and $a$ is finite. So $h\to1$ as $x\to\infty$, uniformly for $k$ near each $k_n$, and $h$ is analytic in $k$. By Cauchy's formula $\partial_kh\to0$. For $x>-1$ we have $q_z(x)=\phi(k)f(x,k)$, where $\phi$ has a simple pole at $k_n$ with a real residue $r_n\ne0$. With $dz=-2k\,dk$ we get $-2k\phi^2=-2k_nr_n^2(k-k_n)^{-2}+d_n(k-k_n)^{-1}+\dots$ and therefore
$$G(x)=\sum_n\Bigl(2k_nr_n^2\,\partial_k(f^2)-d_nf^2\Bigr)(x,k_n)=\sum_ne^{-2k_nx}\bigl(-4k_nr_n^2x+o(x)\bigr).$$
The smallest $k_n$ dominates, so $G(x)<0$ for all large $x$. By Step 1 no such $x$ is in the support.

**Step 3. A conserved quantity.** Points of the support in $(0,\infty)$ are maxima of $G$. By (6.1) and $E_0\,da=0$ the function $D_0$ is continuous on $(0,\infty)$, so $G$ is $C^1$ there and $D_0=G'/2=0$ on the support in $(0,\infty)$. Hence $\bar D_0\,da=0$ on $(0,\infty)$, and (6.1) gives $d(C_0+E_1)=0$. To the right of the bounded support $q_z$ is a multiple of $e^{-kx}$, so $C_0+E_1\to0$ as $x\to\infty$. Thus on $(0,\infty)$, and for the right limits at $0$,
$$C_0=-E_1,\qquad D_0'=-2E_1,\qquad G''=-4E_1.\tag{6.2}$$

**Step 4. Conditions at an accumulation point.** Suppose that $\mathrm{supp}\,a$ is infinite. It is compact, so there are distinct support points $x_i>0$ that converge monotonically to some $x_0\ge0$ from one side. From now on limits at $x_0$ are taken from this side. Put $h=|x-x_0|$, and let $\sigma=1$ if the side is the right one and $\sigma=-1$ otherwise. We claim that at $x_0$
$$E_0=E_1=0,\qquad D_0=D_1=D_2=0,\qquad C_0=0,\qquad C_1=E_2.\tag{6.3}$$

$E_0=D_0=0$ follows by continuity from the values at $x_i$ (for $D_0$ as a one-sided limit). By Rolle's theorem for $D_0$ and (6.2) there is a zero $y_i$ of $E_1$ strictly between $x_i$ and $x_{i+1}$. So $E_1$ has infinitely many zeros that converge to $x_0$ from this side, $E_1(x_0)=0$, and $C_0=0$. Consequently

(*) $D_1$ cannot have a constant strict sign for all small $h>0$, because $E_1'=2D_1$ would make $E_1$ strictly monotone there.

By (*) the limit of $D_1$ is 0. So $E_1=o(h)$. The $a$-mass of the open interval between $x_0$ and $x$ tends to 0. With $\kappa=C_1-E_2$ at $x_0$, (6.1) gives $D_1=\sigma\kappa h+o(h)$. By (*) $\kappa=0$. So $D_1=o(h)$ and $E_1=o(h^2)$. Let $\delta$ be the limit of $D_2$. By (6.1)
$$d(C_1-E_2)=-4D_2\,dx-2\bar D_1\,da ,$$
so $C_1-E_2=-4\sigma\delta h+o(h)$. One more integration gives $D_1=-2\delta h^2+o(h^2)$, where the term $\int E_1\,da$ is $o(h^2)$. By (*) $\delta=0$. This proves (6.3).

**Step 5. Contradiction.** Put $\Pi(z)=\prod_n(z-z_n)^2$. Let $A,D,B$ be the polynomials of degree less than $2N$ that agree with $\Pi q^2$, $\Pi qq'$, $\Pi q'^2$ (at $x_0$, with the one-sided $q'$) to second order at each $z_n$. Then $q^2-A/\Pi$ is analytic at each $z_n$, and the same holds for the other two. For a polynomial $F$ of degree at most $2N-1$ the sum of the residues of $F/\Pi$ is the coefficient of $z^{2N-1}$ in $F$. So the numbers $E_0,E_1,\dots$ control the top coefficients of $A$: if $E_0=\dots=E_{j-1}=0$, then $\deg A\le2N-1-j$ and the coefficient of $z^{2N-1-j}$ is $-E_j$. The same holds for $D$ and $B$. Moreover $(\Pi q^2)(\Pi q'^2)=(\Pi qq')^2$, so
$$\Pi\ \text{ divides }\ AB-D^2.\tag{6.4}$$
The ground state has no zeros, so $A(z_1)=\psi_1(-1)^2\psi_1(x_0)^2\prod_{n\ne1}(z_1-z_n)^2>0$, where $z_1$ is the lowest eigenvalue.

*Case $N=1$.* Here $\deg A\le1$, and $E_0=E_1=0$ gives $A=0$. This contradicts $A(z_1)>0$.

*Case $N=2$.* Let $P=E_2=C_1$ at $x_0$. By (6.3) $A=-Pz+\alpha$, $D$ is a constant, and $B=-Pz^2+\dots$ has degree at most 2. So $AB-D^2$ has degree at most 3, while $\deg\Pi=4$. By (6.4) $AB=D^2$ identically. The coefficient of $z^3$ is $P^2$, so $P=0$. Then $A=\alpha=A(z_1)>0$ is constant and $D$ is constant. Near $z_1$ we get
$$\frac{q_z'}{q_z}(x_0)=\frac{\Pi qq'}{\Pi q^2}=\frac{D}{\alpha}+O((z-z_1)^2),$$
so the derivative of $q'/q$ in $z$ vanishes at $z_1$. But $q_z'/q_z=f'/f$ for the decaying solution $f$. With $\dot f=\partial_zf$ we have $(f'\dot f-f\dot f')'=f^2$ on $(x_0,\infty)$, and this Wronskian is continuous across atoms. So
$$\partial_z\frac{f'}{f}(x_0)=\frac{1}{f(x_0)^2}\int_{x_0}^\infty f^2dx>0\quad\text{at }z=z_1 .$$
This is a contradiction. So the support is finite. $\square$

**Where three states escape.** For general $N$ Steps 1 to 4 hold without change. In (6.4) the degree of $AB-D^2$ is at most $4N-5$, and this is less than $2N$ only for $N\le2$. For $N\ge3$ the count gives no contradiction.

**Proof of Corollary C.** Let $K$ masses fail for every $K$ at budget $\theta/L$. Then $C_K(4\theta)<C(4\theta)$ for all $K$ by Lemma 0, so no maximizer has finite support. By #15916 every maximizer has $S\ge0$, and $S>0$ is excluded by item 1. So $S=0$, and Theorem C excludes one and two negative eigenvalues. $\square$

E
sed -i "s/q'\\\\,'=-zq\\\\,dx-q\\\\,da/dq'=-zq\\\\,dx-q\\\\,da/" wk/secC.md; grep -n "dq'=" wk/secC.md | cut -c1-200; grep -n "S\\\\ge0\|S(a)\\\\ge\|D(\\\\mu)\\\\ge\|ge 0" dl/issue_new/proof.md | cut -c1-250 | head; grep -n "section 6\|section 7\|Section 6" out/*.md out/summary.json | cut -c1-160; cat out/README.md; python3 -I -c "
import json;d=json.load(open('out/summary.json'))
for k,v in d.items(): print(k,':',v if k!='sources' else len(v))"

description:
Draft the new proof section and view the README and result file
````

### TOOL RESULT  2026-12-31T10:36:58

````
5:All are real. $E_j$ is continuous. $D_j$ and $C_j$ have one-sided limits, and we use right limits unless we say otherwise. On $(0,\infty)$ we have $dq'=-zq\,dx-q\,da$, hence
out/README.md:32:`python3 -I verify.py` in this folder (Python 3.12, numpy, mpmath, a few seconds). The output is in `check_output.txt`. `src/best_designs.py` i
out/proof.md:33:**What stays open.** The question itself, which is the case $\theta=1$. Theorem A does not decide any single budget with $\theta$ of order one. 
out/sources.md:10:- https://github.com/OpenRSI-Foundation/physics-commons/issues/15916 and https://github.com/gawakkyu0603-bit/physics/tree/831d8a31fd6963c839d7
# PC-91550: how the best trapped fraction depends on the number of lighter masses

**Status: partial result.** The question fixes the total deficit at 1/L. We study the same chain with total deficit θ/L for every fixed θ > 0. The question itself (θ = 1) stays open.

## Result

Let C(m) and C_K(m) be the limits of L·B_L and L·B_{L,K} for the budget θ/L, with m = 4θ. The ideal value is 1/e. Put γ_K = 1 − 3^(1−K). For all m ≥ 1 and all K ≥ 1

    (1/289) m^(−γ_K)  ≤  1 − e·C_K(m)  ≤  160 m^(−γ_K)
    1/(214 m)         ≤  1 − e·C(m)    ≤  160/m

So one mass leaves a deficit of order 1, two masses m^(−2/3), three masses m^(−8/9), four masses m^(−26/27), and any number of masses m^(−1).

Consequences:

- If K masses reach the optimal leading fraction at budget θ/L, then 3^(K−1) ≥ ln(4θ)/10.75. No fixed K works for all budgets θ/L.
- About log₃ ln(4θ) + 2 masses reach the optimal order.
- With the finite support theorem of public issue #15916, the least sufficient K is finite for a set of budgets of positive measure beyond every θ₀, and it tends to infinity with θ.

## Claims

1. The numerical constants in the proof of the lower bound and the upper bound are correct (interval arithmetic).
2. Every inequality of the lower bound proof holds on 1200 random designs (floating point test, the proof is in `proof.md`).
3. The explicit designs of the upper bound respect the budget and reach the stated deficit on a grid of 40 pairs (K, m) (interval arithmetic). With the lower bound they give C_1 < C_2 at m = 10^7, C_2 < C_3 at m = 10^21 and C_3 < C_4 at m = 10^63.
4. C(4) ≥ 0.251827, C(12) ≥ 0.305940, C(16) ≥ 0.317641 and C(40) ≥ 0.344094, by explicit designs (interval arithmetic).
5. The lattice values L·F_L converge to the continuum value for a design at θ = 1 and one at θ = 4 (floating point test).

The theorem for all K and m is proved in `proof.md`. The program does not replace that proof.

## Reproduce

`python3 -I verify.py` in this folder (Python 3.12, numpy, mpmath, a few seconds). The output is in `check_output.txt`. `src/best_designs.py` is the search behind the table in section 7 of `proof.md`. It also needs scipy, and its output is `runs/best_designs.txt`.

## Closest earlier results

- Zhang and Cui (proposers' note to issue #15677): the continuum limit for θ = 1, C_1 = 1/(2e) < C_2 ≤ C ≤ 257/(258e), and C_K ↑ C. We use their reduction and their test vector. New here: the size of the gap for every K and every budget.
- Soga (issue #15916, posted 2026-12-31 10:14 UTC, during this work): a maximizer with positive dilation derivative has finite support, and an exponential comparison between budgets. That result concerns finite attainment. It gives no bound on the number of masses. We cite it and claim none of it.
- Karabash (arXiv:1308.1943, Theorem 5.2): optimal measures of bounded mass for resonances of a Krein string are finite sums of point masses. The functional is different and no rates are given.

## What stays open

Whether a fixed K suffices at θ = 1. The constants 1/289 and 160 are not sharp, so the theorem decides nothing for θ of order one. In a numerical search at θ = 0.75, 1, 2.5, 3, 4, 10 and 20 a third mass gave no gain up to θ = 2.5 and a gain from θ = 3 on. By issue #15916 a proof of C(3) ≤ 0.2425 would give a positive answer at θ = 1. The best value found for C(3) is 
[... 2793 more characters cut ...]
````

## ASSISTANT  2026-12-31T10:37:09

Theorem C holds on a line-by-line re-read. Next I'll merge it into the proof, add checker claim 6 with a negative control, and update the other files.

### TOOL CALL Bash  2026-12-31T10:37:36

````
command:
cd /WORK; cat > wk/merge.py <<'E'
import re
p=open('out/proof.md').read(); s=open('wk/secC.md').read()
i=p.index('## 6. A number for the open case')
p=p[:i]+s+p[i:].replace('## 6. A number','## 7. A number',1).replace('## 7. Numerical remarks','## 8. Numerical remarks',1)
old='**What stays open.** The question itself, which is the case $\\theta=1$. Theorem A does not decide any single budget with $\\theta$ of order one.'
assert old in p
new='''**Theorem C (finite support when the dilation derivative vanishes).** Let $m>0$ and let $a$ be a maximizer of $J$ on $\\{|a|\\le m\\}$. If $S(a)=0$ and $H_a$ has at most two negative eigenvalues, then $a$ has finite support.

This treats the case that item 1 leaves out. Always $S(a)\\ge0$ at a maximizer. Indeed for $s<1$ the image of $sa$ under $x\\mapsto x/s$ is admissible and has the value $\\sum_ns\\,\\psi_n(0)^2e^{-2k_ns}$, whose derivative at $s=1$ is $S(a)$.

**Corollary C (Theorem C together with item 1).** Fix $\\theta>0$, for example $\\theta=1$. If no fixed $K$ gives $\\lim_LB_{L,K}(\\theta)/B_L(\\theta)=1$, then every maximizer $a$ at $m=4\\theta$ has $S(a)=0$ and at least three (possibly infinitely many) negative eigenvalues. So a fixed $K$ exists as soon as one maximizer has at most two bound states.

**What stays open.** The question itself, which is the case $\\theta=1$. Theorem C leaves one scenario, in which every maximizer has $S=0$ and at least three bound states. Theorem A does not decide any single budget with $\\theta$ of order one.'''
p=p.replace(old,new).replace('$C(3)\\le0.2425$ (section 6)','$C(3)\\le0.2425$ (section 7)')
p=p.replace('By #15916 every maximizer has $S\\ge0$, and $S>0$ is excluded by item 1.','Every maximizer has $S\\ge0$ (section 0), and $S>0$ is excluded by item 1.')
p=p.replace('At every maximizer $S\\ge0$, as shown in #15916.','At every maximizer $S\\ge0$ (section 0).')
open('out/proof.md','w').write(p)
v=open('out/verify.py').read()
c='''
# ---------------------------------------------------------------- claim 6
def green(k, a, t, x):
    """(q, q') at x >= -1 (right limits) for (H_a - z) q = delta_{-1}, z = -k^2"""
    def down(x0):
        p = max(t[-1], x0)
        f = mp.exp(-k * (p - t[-1]))
        g = -k * f
        for y, w in reversed(list(zip(t, a))):
            if y <= x0:
                break
            c, s = mp.cosh(k * (p - y)), mp.sinh(k * (p - y))
            f, g, p = f * c - g * s / k, g * c - f * k * s, y
            g += w * f
        c, s = mp.cosh(k * (p - x0)), mp.sinh(k * (p - x0))
        return f * c - g * s / k, g * c - f * k * s
    f1, g1 = down(mpf(-1))
    f, g = down(x)
    w = k * f1 - g1
    return f / w, g / w


def circles(ks, n=40):
    for i, k0 in enumerate(ks):
        r = min([k0 / 2] + [abs(k0 - o) / 2 for o in ks if o != k0])
        for j in range(n):
            u = r * mp.expjpi(2 * mpf(j) / n)
            yield i, k0 + u, 2 * (k0 + u) * u / n      # -dz/(2 pi i)


def moments(a, t, x, ks, jmax):
    """rows j: E_j, D_j, C_j of section 6"""
    out = [[mpf(0)] * 3 for _ in range(jmax + 1)]
    for _, k, w in circles(ks):
        q, dq = green(k, a, t, x)
        for j in range(jmax + 1):
            c = w * (-k * k) ** j
            for i, v in enumerate((q * q, q * dq, dq * dq)):
                out[j][i] += c * v
    return [[mp.re(v) for v in row] for row in out]


def bound_states(a, t):
    W = lambda k: 1 / green(k, a, t, mpf(-1))[0]
    M = sum(a)
    g = [M / 2 * mpf(i) / 300 * mpf("1.0001") for i in range(1, 301)]
    v = [W(k) for k in g]
    return [mp.findroot(W, (g[i], g[i + 1]), solver="anderson", tol=1e-40) for i in range(299) if v[i] * v[i + 1] < 0]


def claim6():
    mp.mp.dps = 30
    rng = np.random.default_rng(6)
    worst = dict(ode=0, jump=0, grad=0, div=0, mass=0)
    ok, ctrl, far, nst = True, mpf(1), True, []
    h, tiny = mpf(10) ** -6, mpf(10) ** -18
    done = 0
    while done < 12:
        t = [mpf(0)] + [mpf(float(y)) for y in np.sort(rng.uniform(.4, 3.5, 2))]
        a = [mpf(float(y)) for y in rng.uniform(.5, 2, 3)]
        ks = bound_states(a, t)
        if t[2] - t[1] < .1 or not ks or min(ks) < .15 or (len(ks) > 1 and min(np.diff([float(k) for k in ks])) < .1):
            continue
        done += 1
        nst.append(len(ks))
        x = (t[1] + t[2]) / 2
        m0, mp1, mm1 = moments(a, t, x, ks, 3), moments(a, t, x + h, ks, 2), moments(a, t, x - h, ks, 2)
        for j in range(3):
            d = [(mp1[j][i] - mm1[j][i]) / (2 * h) for i in range(3)]
            worst["ode"] = max(worst["ode"], abs(d[0] - 2 * m0[j][1]), abs(d[1] - m0[j][2] + m0[j + 1][0]),
                               abs(d[2] + 2 * m0[j + 1][1]))
        L, R = moments(a, t, t[1] - tiny, ks, 1), moments(a, t, t[1], ks, 1)
        for j in range(2):
            worst["jump"] = max(worst["jump"], abs(R[j][1] - L[j][1] + a[1] * R[j][0]),
                                abs(R[j][2] - L[j][2] + a[1] * (R[j][1] + L[j][1])))
        ctrl = min(ctrl, abs(R[0][1] - L[0][1] - a[1] * R[0][0]))           # wrong sign of the atom term
        # G is the derivative of J when mass is added at x, S is the derivative under mass scaling plus dilation
        def val(aa, tt):
            kk = [k for k in bound_states(aa, tt) if k > .1]
            return sum(mp.re(w * green(k, aa, tt, mpf(-1))[0]) for _, k, w in circles(kk))
        e = mpf(10) ** -7
        f = lambda s: val([a[0], a[1], s, a[2]], [t[0], t[1], x, t[2]])
        worst["grad"] = max(worst["grad"], abs((f(e) - f(-e)) / (2 * e) - m0[0][0]))
        J_n = [mpf(0)] * len(ks)
        for i, k, w in circles(ks):
            J_n[i] += w * green(k, a, t, mpf(-1))[0]
        S = sum((1 - 2 * k) * mp.re(v) for k, v in zip(ks, J_n))
        f = lambda s: val([s * y for y in a], [y / s for y in t])
        worst["mass"] = max(worst["mass"], abs((f(1 + e) - f(1 - e)) / (2 * e) - S))
        far &= moments(a, t, t[2] + 60 / min(ks), ks, 0)[0][0] < 0
        # (6.4): interpolating polynomials from the moments, remainder of AB - D^2 modulo Pi
        n2 = 2 * len(ks)
        mom = moments(a, t, x, ks, n2 - 1)
        Pi = [mpf(1)]
        for k in ks:
            for _ in range(2):
                Pi = [p + k * k * q for p, q in zip(Pi + [mpf(0)], [mpf(0)] + Pi)]   # highest degree first
        poly = []
        for i in range(3):
            # F/Pi = -(E_0/z + E_1/z^2 + ...) at infinity
            poly.append([-sum(Pi[r] * mom[c - r][i] for r in range(c + 1)) for c in range(n2)])
        A, D, B = poly
        q0 = green(ks[0] * (1 + mpf(10) ** -12), a, t, x)
        rem = [sum(A[r] * B[c - r] - D[r] * D[c - r] for r in range(max(0, c - n2 + 1), min(c, n2 - 1) + 1))
               for c in range(2 * n2 - 1)]
        size = max(abs(v) for v in rem)
        for c in range(n2 - 1):
            lead = rem[c]
            for r in range(n2 + 1):
                rem[c + r] -= lead * Pi[r]
        worst["div"] = max(worst["div"], max(abs(v) for v in rem[n2 - 1:]) / size)
        ev = lambda F, z: mp.polyval(F, z)
        z0 = -ks[0] ** 2
        ok &= abs(ev(D, z0) / ev(A, z0) - q0[1] / q0[0]) < 1e-9
    ok &= worst["ode"] < 1e-9 and worst["jump"] < 1e-14 and worst["grad"] < 1e-9 and worst["mass"] < 1e-9
    ok &= worst["div"] < 1e-12 and far and ctrl > 1e-6 and 2 in nst
    report(6, ok, f"identities of section 6 on 12 random designs with {min(nst)} to {max(nst)} bound states (floating point, "
           + "30 digits): " + ", ".join(f"{k} {mp.nstr(v, 2)}" for k, v in worst.items())
           + f". G < 0 far out in all cases. Control with the wrong jump sign is off by at least {mp.nstr(ctrl, 2)}. "
           + "Theorem C itself rests on the written proof")


'''
k=v.index('if __name__ == "__main__":')
v=v[:k].rstrip('\n')+'\n\n'+c+v[k:].replace('claim4, claim5)','claim4, claim5, claim6)').replace('len(RESULTS) == 5','len(RESULTS) == 6')
open('out/verify.py','w').write(v)
E
python3 -I wk/merge.py && cd out && (time timeout 115 python3 -I verify.py) > ../wk/v6.log 2>&1; echo exit $?; tail -12 ../wk/v6.log | cut -c1-520; sed -n 1,10p verify.py

description:
Merge Theorem C into the proof and checker, then run the checker
````

### TOOL RESULT  2026-12-31T10:37:39

````
exit 1
         ^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 448, in bound_states
    return [mp.findroot(W, (g[i], g[i + 1]), solver="anderson", tol=1e-40) for i in range(299) if v[i] * v[i + 1] < 0]
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/calculus/optimization.py", line 986, in findroot
    raise ValueError('Could not find root within given tolerance. '
ValueError: Could not find root within given tolerance. (1687313651880.15131086720961948580568 > 1e-40)
Try another starting point or tweak arguments.

real	0m2.109s
user	0m2.060s
sys	0m0.048s
#!/usr/bin/env python3
"""Checks for the results in proof.md (budget theta/L, m = 4 theta).
Run: python3 -I verify.py   (needs numpy and mpmath)
PASS means exactly what the line says. The theorems themselves rest on proof.md.
  Claim 1  interval check of every numerical constant in the proof of Theorem A
  Claim 2  floating point test of each inequality in section 3 on random designs
  Claim 3  interval check of the explicit designs of section 4 on a grid of (K, m)
  Claim 4  interval lower bounds for J of explicit designs, and the number in section 6
  Claim 5  floating point test of the lattice limit L*F_L -> J for theta = 1 and 4
"""
````

## ASSISTANT  2026-12-31T10:37:41

The Wronskian has to be used directly here, because 1/q(−1) also has poles.

### TOOL CALL Bash  2026-12-31T10:37:44

````
command:
cd /WORK/out; cat > ../wk/fix.py <<'E'
v=open('verify.py').read()
v=v.replace('''    return f / w, g / w


def circles''','''    return (w, f1) if raw else (f / w, g / w)


def circles''').replace('def green(k, a, t, x):','def green(k, a, t, x, raw=False):')
v=v.replace('W = lambda k: 1 / green(k, a, t, mpf(-1))[0]','W = lambda k: green(k, a, t, mpf(-1), raw=True)[0]')
v=v.replace('and the number in section 6\n','and the number in section 7\n')
v=v.replace('''J for theta = 1 and 4
''','''J for theta = 1 and 4
  Claim 6  floating point test of the identities behind Theorem C (section 6)
''',1)
open('verify.py','w').write(v)
E
python3 -I ../wk/fix.py; (time timeout 115 python3 -I verify.py) > ../wk/v6.log 2>&1; echo exit $?; tail -9 ../wk/v6.log | cut -c1-620; date -u

description:
Fix the bound state finder and rerun the checker
````

### TOOL RESULT  2026-12-31T10:37:54

````
exit 0
CLAIM 3: PASS  40 designs (K up to K_0, m from 160 to 1.6e102) have mass <= m and (1-eJ) m^gamma <= 42.97 <= 58.2. With the bound of Theorem A: C_1<C_2 at m=1e7, C_2<C_3 at m=1e21, C_3<C_4 at m=1e63. Control (2 atoms, exponent 8/9) fails as it should
CLAIM 4: PASS  interval bounds C(m=4)>=0.251827 (2 atoms), C(m=12)>=0.305940 (3 atoms), C(m=16)>=0.317641 (3 atoms), C(m=40)>=0.344094 (3 atoms). The design for m=4 has the states k=['0.374672', '1.3818'] and S>0. Number in section 6: (3/4)e^(1/4)*0.251827 > 0.2425. Controls (target 0.2519, mass 4.0001) are rejected
CLAIM 5: PASS  theta=1: |L F_L - J| = 1.4e-06 at L=100 and 3.5e-10 at L=6400, theta=4: |L F_L - J| = 5.4e-05 at L=100 and 3.2e-08 at L=6400. Formula against a dense matrix: 4.0e-12
CLAIM 6: PASS  identities of section 6 on 12 random designs with 2 to 2 bound states (floating point, 30 digits): ode 5.2e-14, jump 2.2e-19, grad 7.0e-13, div 1.1e-21, mass 3.6e-13. G < 0 far out in all cases. Control with the wrong jump sign is off by at least 0.0043. Theorem C itself rests on the written proof
ALL CLAIMS PASS

real	0m9.815s
user	0m9.756s
sys	0m0.053s
Thu Dec 31 10:37:54 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:40:11

````
command:
cd /WORK; cat > wk/upd.py <<'E'
import json,datetime
now=datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')
n=open('notes.md').read().replace('## 10:45 UTC NEW ROUTE','## about 10:33 UTC NEW ROUTE')
n+='''Done: proof.md section 6, verify.py claim 6 (10:38 UTC). Self-check: signs of residues re-derived, x0=0 (right side only), atom at x0 (one-sided limits), N=0,1,2, |a|<m all covered.
Tried N>=3: r=D/A at x0 is a Herglotz-type interpolant with >=N negative residues out of 2N-3 poles, possible from N=3 on. K_2=C_1+E_2 has mean >0 but no pointwise sign. Arcs with N-soliton structure on a finite-gap background are formally consistent (chattering). No contradiction found.
'''
open('notes.md','w').write(n)
v=open('out/verify.py').read()
v=v.replace('Number in section 6:','Number in section 7:').replace('with {min(nst)} to {max(nst)} bound states (floating point, ','with bound states {sorted(set(nst))} in number (floating point, ')
open('out/verify.py','w').write(v)
r=open('out/README.md').read()
r=r.replace('# PC-91550: how the best trapped fraction depends on the number of lighter masses','# PC-91550: at θ = 1 a fixed K works unless every optimum has at least three bound states, and no single K serves all budgets θ/L')
r=r.replace('The question itself (θ = 1) stays open.\n','The question itself (θ = 1) stays open in one remaining scenario, described below.\n',1)
i=r.index('## Claims')
r=r[:i]+'''**At the asked budget.** Let a maximizer a of the continuum problem have bound states with decay rates k_n and values ψ_n(−1) at the source, and put S = Σ(1 − 2k_n)ψ_n(−1)². Always S ≥ 0. Issue #15916 proves that S > 0 implies finite support. We prove the complementary case for few states: if S = 0 and there are at most two bound states, then the support is finite too (Theorem C). So a fixed K exists at θ = 1, and at any other θ, unless every maximizer has S = 0 and at least three bound states. The best design found at θ = 1 has two bound states, but it is not proved to be a maximizer.

'''+r[i:]
r=r.replace('''
The theorem for all K and m is proved''','''6. The identities behind Theorem C hold on 12 random designs (floating point test with 30 digits).

Theorem A for all K and m and Theorem C are proved''').replace('are proved in `proof.md`. The program does not replace that proof.','are proved in `proof.md`. The program does not replace these proofs.').replace('table in section 7 of','table in section 8 of').replace('a few seconds)','about 10 seconds)')
r=r.replace('It gives no bound on the number of masses. We cite it','It gives no bound on the number of masses and leaves the case of zero derivative open. Theorem C treats that case for at most two bound states. We cite it')
r=r.replace('Whether a fixed K suffices at θ = 1. ','Whether a fixed K suffices at θ = 1 when every maximizer has S = 0 and three or more bound states. The degree count in the proof of Theorem C stops at two states. ')
open('out/README.md','w').write(r)
d=json.load(open('out/summary.json'))
d['title']='θ=1: a fixed K works unless every optimum has ≥3 bound states; no single K serves all budgets θ/L'.replace(';',',')
d['open_part']='Existence of a fixed K at total deficit 1/L, reduced to one scenario (every continuum maximizer has zero dilation derivative and at least three bound states), and the dependence on K for total deficit θ/L with any fixed θ. The question as stated is not fully settled.'
d['builds_on']='#15677 (Zhang and Cui: continuum reduction, test vector) and #15916 (Soga: finite support when the dilation derivative is positive, comparison between budgets), the latter for Corollaries B and C and the remark on θ = 1'
d['result']=('This is a partial result. For total deficit $\\theta/L$ put $m=4\\theta$ and let $C_K(m)$ and $C(m)$ be the limits of $L B_{L,K}$ and $L B_L$. The question is $\\theta=1$. '
'For a maximizer of the continuum problem let $S=\\sum(1-2k_n)\\psi_n(-1)^2$ be its dilation derivative, which is never negative. #15916 shows that $S>0$ implies finite support. We prove that $S=0$ with at most two bound states also implies finite support. So a fixed $K$ exists at $\\theta=1$ unless every maximizer has $S=0$ and at least three bound states, and this scenario stays open. '
'We also prove for all $m\\ge1$ and $K\\ge1$ that $m^{-\\gamma_K}/289\\le 1-eC_K(m)\\le160m^{-\\gamma_K}$ with $\\gamma_K=1-3^{1-K}$, and $1/(214m)\\le1-eC(m)\\le160/m$. '
'If $K$ masses reach the optimal leading fraction at budget $\\theta/L$, then $3^{K-1}\\ge\\ln(4\\theta)/10.75$, so no single $K$ works for all budgets. The constants are not sharp and decide no budget with $\\theta$ of order one.')
d['checker_note']='verify.py checks the constants and 40 explicit designs in interval arithmetic, and tests the inequalities of the lower bound, the lattice limit and the identities behind the finite support theorem in floating point. The theorems rest on the written proof.'
N=d['notes']
N[0]+='. For finite support at S = 0: a hierarchy of differential identities for the residues of the squared resolvent and a degree count at an accumulation point'
N[2]='Open: θ = 1 when every maximizer has S = 0 and at least three bound states. By #15916 the inequality C(3) <= 0.2425 would exclude this. The best value found is 0.2353 and the inequality is not proved'
N[3]=N[3].replace('New here: the exact order of the gap for every K and every budget','New here: finite support at S = 0 with at most two bound states, and the exact order of the gap for every K and every budget')
json.dump(d,open('out/summary.json','w'),ensure_ascii=False,indent=1)
open('out/log.md','a').write(f'''
- {now}: Looked again at the case S = 0 that the finite support criterion of #15916 leaves out. Proved Theorem C: S = 0 and at most two bound states imply finite support. Added section 6 of proof.md and claim 6 of verify.py. For three or more bound states the degree count gives no contradiction, and no other argument was found. The question at θ = 1 stays open in that scenario.
''')
print(len(d['title']),now)
E
python3 -I -W ignore wk/upd.py; cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-70 check_output.txt; grep -n ";" README.md proof.md log.md sources.md summary.json | cut -c1-120 | head; grep -n -i "notes_plan\.md\|brief\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|notes\.md\|[setup file]\|grade" *.md summary.json verify.py src/* | cut -c1-120 | head; sed -n 1,22p README.md | cut -c1-300; python3 -I /TOOLS/list_issues.py PC-91550 2>&1 | cut -c1-140 | tail -4; python3 -I /TOOLS/list_issues.py PC-91550 --comments 15677 2>&1 | cut -c1-200 | tail -6

description:
Update deliverables, rerun checker, check wording and public issues
````

### TOOL CALL WebSearch  2026-12-31T10:40:12

````
query:
maximizer finite number of point masses Schrödinger operator measure potential fixed total mass optimize sum of squared eigenfunctions bound states at a point, finite support, accumulation point residue resolvent squared

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T10:40:13

````
query:
optimal potential spectral functional "total mass" constraint finite sum of delta functions number of atoms bounded singular arc chattering Schrödinger one-dimensional eigenvalue optimization

mode:
standard
````

### TOOL RESULT  2026-12-31T10:40:23

````
97 2026-12-31 10:40 UTC
exit 0
CLAIM 1: PASS  27/27 constant inequalities hold (intervals, 50 digits)
CLAIM 2: PASS  1200 random designs, largest ratio to the proved bounds
CLAIM 3: PASS  40 designs (K up to K_0, m from 160 to 1.6e102) have ma
CLAIM 4: PASS  interval bounds C(m=4)>=0.251827 (2 atoms), C(m=12)>=0.
CLAIM 5: PASS  theta=1: |L F_L - J| = 1.4e-06 at L=100 and 3.5e-10 at 
CLAIM 6: PASS  identities of section 6 on 12 random designs with bound
ALL CLAIMS PASS
# PC-91550: at θ = 1 a fixed K works unless every optimum has at least three bound states, and no single K serves all budgets θ/L

**Status: partial result.** The question fixes the total deficit at 1/L. We study the same chain with total deficit θ/L for every fixed θ > 0. The question itself (θ = 1) stays open in one remaining scenario, described below.

## Result

Let C(m) and C_K(m) be the limits of L·B_L and L·B_{L,K} for the budget θ/L, with m = 4θ. The ideal value is 1/e. Put γ_K = 1 − 3^(1−K). For all m ≥ 1 and all K ≥ 1

    (1/289) m^(−γ_K)  ≤  1 − e·C_K(m)  ≤  160 m^(−γ_K)
    1/(214 m)         ≤  1 − e·C(m)    ≤  160/m

So one mass leaves a deficit of order 1, two masses m^(−2/3), three masses m^(−8/9), four masses m^(−26/27), and any number of masses m^(−1).

Consequences:

- If K masses reach the optimal leading fraction at budget θ/L, then 3^(K−1) ≥ ln(4θ)/10.75. No fixed K works for all budgets θ/L.
- About log₃ ln(4θ) + 2 masses reach the optimal order.
- With the finite support theorem of public issue #15916, the least sufficient K is finite for a set of budgets of positive measure beyond every θ₀, and it tends to infinity with θ.

**At the asked budget.** Let a maximizer a of the continuum problem have bound states with decay rates k_n and values ψ_n(−1) at the source, and put S = Σ(1 − 2k_n)ψ_n(−1)². Always S ≥ 0. Issue #15916 proves that S > 0 implies finite support. We prove the complementary case for few state

## Claims
  [PC-91550] Solution: A dilation criterion for finite optimal trapping
  Result: In the continuum problem let $V(T)$ be the optimal trapped intensity at mass budget $T$. If a maximizing measure has strictly posi

1 issue(s) name PC-91550
#15916 by gawakkyu0603-bit, 2026-12-31T10:14:30Z, labels type:solution,needs-review,no-checker
  [PC-91550] Solution: A dilation criterion for finite optimal trapping
  Result: In the continuum problem let $V(T)$ be the optimal trapped intensity at mass budget $T$. If a maximizing measure has strictly positive dilation derivative $$ D=\sum_i (1-2\kappa_i)|\psi_i(-1

1 issue(s) name PC-91550
````

### TOOL RESULT  2026-12-31T10:40:31

````
Web search results for query: "maximizer finite number of point masses Schrödinger operator measure potential fixed total mass optimize sum of squared eigenfunctions bound states at a point, finite support, accumulation point residue resolvent squared"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1906.01229"},{"title":"13 pages, no figures","url":"https://web.ma.utexas.edu/mp_arc/e/19-36.pdf.mime"},{"title":"An optimization problem for finite point interaction families","url":"https://ar5iv.labs.arxiv.org/html/1906.01229"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/a/19-36"},{"title":"- 19-36 Pavel Exner","url":"https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=19-36"},{"title":"www.maths.tcd.ie","url":"https://www.maths.tcd.ie/EMIS/journals/EJDE/Volumes/2008/65/emamizadeh.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/math-ph/9806012v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.06019"},{"title":"An optimization problem for finite point interaction families","url":"https://arxiv.org/pdf/1906.01229"},{"title":"Spectral optimization for strongly singular Schr\\\"odinger operators with a star-shaped interaction","url":"https://arxiv.org/pdf/1906.00390"}]

The search didn't turn up a paper matching the exact problem (a fixed-total-mass measure maximizing the squared-eigenfunction sum at a point, with residues of the squared resolvent). It did find related spectral optimization work on point interactions and measure potentials:

- **Exner (arXiv:1906.01229, J. Phys. A 2019)** studies families of N point interactions on a circle and finds that the ground-state eigenvalue is maximized when the points are equally spaced. The equidistant configuration is shown to maximize the ground state eigenvalue for attractive interactions, and the author conjectures the result holds more generally for repulsive ones. The paper's theorem compares any N-point configuration against an equally spaced one, with the inequality strict unless the set is congruent to the equally spaced one (Theorem 2.1 gives λ1(α, Y) ≤ λ1(α, Ỹ) for any N-point set Y and any α < 0).
- **Hundertmark, Lieb, and Thomas (math-ph/9806012)** bound eigenvalue moments of the one-dimensional Schrödinger operator for potentials that are finite measures. They prove that the δ-function is the unique maximizer, up to translations, in the measure case. This is the closest match to the "measure with fixed total mass" framing, though I did not confirm the specific squared-resolvent formulation.
- **arXiv:2603.06019** works on eigenvalue maximization for Sturm–Liouville operators using measure differential equations, but it treats sums of eigenvalues rather than the point-evaluation quantity in your query.

For the exact problem, I'd suggest searching for "spectral measure" or "Green's function diagonal" optimization with point-mass or Dirac-measure potentials, which may surface the specific paper.


````

### TOOL RESULT  2026-12-31T10:40:33

````
Web search results for query: "optimal potential spectral functional "total mass" constraint finite sum of delta functions number of atoms bounded singular arc chattering Schrödinger one-dimensional eigenvalue optimization"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1310.1568v1"},{"title":"www.esaim-cocv.org","url":"https://www.esaim-cocv.org/articles/cocv/abs/2010/01/cocv0827/cocv0827.html"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/esaim-control-optimisation-and-calculus-of-variations/article/optimal-measures-for-the-fundamental-gap-of-schrodinger-operators/1E673EC2110069EA95B8455841083D4D"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1305.0406"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/esaim-control-optimisation-and-calculus-of-variations/article/optimal-measures-for-the-fundamental-gapof-schrodinger-operators/1E673EC2110069EA95B8455841083D4D"},{"title":"$L^1$-optimality conditions for circular restricted three-body problems","url":"https://arxiv.org/pdf/1511.01816"},{"title":"Chattering Phenomenon in Quantum Optimal Control","url":"https://arxiv.org/pdf/2206.13868"},{"title":"$L^1$-Minimization for Mechanical Systems","url":"https://arxiv.org/pdf/1506.00569"},{"title":"Geometric Optimal Control and Applications to Aerospace","url":"https://arxiv.org/pdf/1701.06203"},{"title":"Planar tilting maneuver of a spacecraft: singular arcs in the minimum time problem and chattering","url":"https://arxiv.org/pdf/1504.06219"}]

The search didn't turn up a paper that matches the full combination: optimal potentials under a total-mass constraint, finitely many delta-function atoms, and chattering. The results cover the neighboring pieces.

- **Mass-constrained optimal potentials:** The closest hit is a paper on minimizing the fundamental gap of the Schrödinger operator under a total mass constraint. It proves a regularity result for the relaxed optimal potential and describes its structure. The study addresses the potential that minimizes the fundamental gap of the Schrödinger operator under a total mass constraint, and considers the relaxed potential. A related paper shows an optimal potential exists under L1 constraints. (A consequence of this result is the existence of an optimal potential under L1 constraints.)
- **Measure-valued potentials:** Bucur, Buttazzo and Velichkov study eigenvalue minimization for Schrödinger operators where the potential can be a measure. Their setting includes a constraint on an integral of V^(-p) for 0<p<1. (The potential may be a capacitary measure with prescribed torsional rigidity, or a nonnegative potential satisfying an integral constraint with 0<p<1.) This is the most relevant to the measure-based side of your query, though I did not find atom-count results there.
- **Existence for general spectral functionals:** Buttazzo, Gerolin, Ruffini and Velichkov prove existence of optimal potentials for a broad class of spectral functionals under an L^p constraint with p ≥ 1. (For p ≥ 1, there exists an optimal potential for the problem of maximizing Ef(V) subject to the integral of V^p being at most 1.)
- **Singular arcs and chattering:** The chattering hits come from optimal control, not spectral optimization. They describe the standard mechanism: a chattering arc appears when trying to connect a regular arc with an optimal singular arc. Their relevance to potential optimization is only analogical.

I found nothing on finite sums of delta functions with a bounded atom count, or on chattering-type behavior in one-dimensional Schrödinger eigenvalue problems. Those would likely need a targeted search of the measure-valued spectral optimization literature, such as work on optimal measures for eigenvalues, or of relaxation results for mass-constrained problems.


````

### TOOL CALL Bash  2026-12-31T10:40:52

````
command:
cd /WORK; ls wk; grep -n -i "relax\|moment\|P1" notes.md | cut -c1-600 | head -30; wc -l wk/m3*.py wk/cp*.py wk/cb.py wk/P1.py; head -60 wk/P1.py

description:
List relaxation scripts and notes
````

### TOOL RESULT  2026-12-31T10:40:52

````
P1.py
__pycache__
cb.py
ck.py
cp.py
cp2.py
cp3.py
crit.py
crit2.py
crit3.py
crit4.py
crit5.py
critlib.py
dbg5.py
feas.py
feas2.py
feas3.py
fix.py
full3.py
hD.py
idchk.py
iso.py
iso2.py
iso3.py
m3.py
m3b.py
m3c.py
m3d.py
merge.py
n2.py
p80.py
proof_before_C.md
proof_with_thmB.md
relax.py
relax2.py
relax3.py
sad.py
secC.md
tA.py
tB.py
tc.py
theta.py
tt.py
upd.py
v6.log
verify_before_C.py
verify_with_thmB.py
zz.py
10:- lambda=0 relaxation: unknowns k_n, pi_n=A_n/(2k_n), Y_n = 2c(k_n)+2 sum' A_m/(k_n^2-k_m^2)-2pi_n, c(k)=int dsigma(E)/(E+k^2).
35: NEW ROUTE for S>0: relaxation "moment3". v=Pb. Left part explicit in (p_n,k_n). Right part: v''=-a v+w with right moments
37:- moment3 relaxation at m=3 (wk/m3.py): eJ<=0.712, attained with N=2,K=2, fake deep state k=1.5. Next: add sum k_n<=m/2 (Hundertmark-Lieb-Thomas).
38:- With sum k_n<=m/2: moment3 gives 0.690 (k=.328,1.172). Single-state exact bound P1(k), m=3 (wk/P1.py): max eJ of ONE state 0.6241 at k=.34. So other states must give <0.0348. Next: moment3 + p_n<=P1(k_n).
39:- + P1: 0.6845 at m=3, still > .6589. NEW: work at m=4 directly with S=0 AND Phi(0)=0 (lam=0, 0 in supp). True sup about .2262e=.615 (10 percent margin), need relaxed sup < .68455.
41:- [real clock 10:20] moment3 at m=4 with S<=0: 0.7020 (N independent), need <0.68455. Fake: two states not from the same measure. Exact two-state version is a 4-dim control problem. Phi(0)<=0 inactive. STOP full attempt. Add Prop C: S<=0 at a maximizer for m=4 => C(3)>=0.75e^{1/4}C(4)>=0.2425.
45:- ROUTE (I'): ground state psi1 (exact ODE) and rest vector u_r=sum_{n>=2}<b,psi_n>psi_n (moment3) with SEPARATE measures but equal statistics int h_j da (h=e^{-cx}). wk/cp.py. Need sup eJ (m=4,S<=0) < .684538.
47:- wk/cb.py: lam=0 identities (S=0, Phi(0)=0, e=0 fixes a_0, int Phi<=0) + moment3 with first atom a_0. FIRST RUN INVALID (used pi_n<=1/2 for all n, true only for the ground state).
   53 wk/m3.py
   53 wk/m3b.py
   57 wk/m3c.py
   67 wk/m3d.py
   70 wk/cp.py
   73 wk/cp2.py
   73 wk/cp3.py
   36 wk/cb.py
   32 wk/P1.py
  514 total
import sys,numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
# single state: v(0)=1,v'(0-)=k ; atoms at 0,t2,t3.. heights h ; max p=A/(k+.5)^2, A=1/(1/(2k)+int_0^inf v^2)
def seg(k,l,h0,h1): # v=[h0 sinh(k(l-x)) + h1 sinh(kx)]/sinh(kl)
    s=np.sinh(k*l);c=np.cosh(k*l)
    I=((h0*h0+h1*h1)*(np.sinh(2*k*l)/(4*k)-l/2)+2*h0*h1*(l*c/2-s/(2*k)))/s**2
    return I,k*(-h0*c+h1)/s,k*(-h0+h1*c)/s
def f(k,l,h):
    I=0;a=[];d=k;hh=np.r_[1,h]
    for i in range(len(l)):
        J,s0,s1=seg(k,l[i],hh[i],hh[i+1]);I+=J;a.append((d-s0)/hh[i]);d=s1
    a.append((d+k*hh[-1])/hh[-1]);I+=hh[-1]**2/(2*k)
    return 1/(1/(2*k)+I)/(k+.5)**2,np.array(a)
def P1(arg):
    k,m,K=arg;b=0
    if 2*k<=m:b=k/(k+.5)**2
    rng=np.random.default_rng(1)
    for s in range(10):
        l=rng.uniform(.3,4,K-1);h=rng.uniform(.2,.9,K-1)*(-1.)**np.arange(1,K)
        try:r=minimize(lambda x:-f(k,x[:K-1],x[K-1:])[0],np.r_[l,h],bounds=[(.05,15)]*(K-1)+[(-3,3)]*(K-1),constraints=[dict(type='ineq',fun=lambda x:np.r_[f(k,x[:K-1],x[K-1:])[1],m-f(k,x[:K-1],x[K-1:])[1].sum()])],method='SLSQP')
        except Exception: continue
        p,a=f(k,r.x[:K-1],r.x[K-1:])
        if a.min()>-1e-7 and a.sum()<m+1e-6 and p>b:b=p;bx=np.r_[a,r.x]
    return b
if __name__=='__main__':
    ks=np.r_[np.arange(.05,.6,.05),.31,.33,.34,.36,.7,.8,.9,1,1.1,1.2,1.3,1.4,1.5];ks.sort()
    with Pool(12) as po:
        for m in(3.,4.):
            R=[po.map(P1,[(k,m,K) for k in ks]) for K in(2,3)]
            print('m',m)
            for k,a,b in zip(ks,*R): print(round(k,3),round(a,4),round(b,4),'eJ',round(a*(k+.5)**2*np.exp(1-2*k),4))
````

### TOOL CALL Bash  2026-12-31T10:41:00

````
command:
cd /WORK; cat > wk/marg.py <<'E'
import numpy as np
from scipy.optimize import minimize,brentq
def ev(a,t,ks):
    ks=np.asarray(ks); f=np.ones_like(ks); g=-ks*f; p=t[-1]; g=g+a[-1]*f
    I=f**2/(2*ks)
    for i in range(len(a)-2,-1,-1):
        d=p-t[i]; c=np.cosh(ks*d); s=np.sinh(ks*d)
        # integral of f^2 backwards
        A=f; B=-g/ks
        I=I+ (A*A*(d/2+np.sinh(2*ks*d)/(4*ks))+B*B*(np.sinh(2*ks*d)/(4*ks)-d/2)+2*A*B*np.sinh(ks*d)**2/(2*ks))
        f,g=f*c-g*s/ks,g*c-f*ks*s; p=t[i]; g=g+a[i]*f
    return f,g,I
def J(a,t):
    M=sum(a); g=np.linspace(1e-3,M/2*1.0001,160); f,h,_=ev(a,t,g); W=g*f-h
    s=0;S=0
    for i in np.where(W[:-1]*W[1:]<0)[0]:
        k=brentq(lambda k:(lambda r:k*r[0][0]-r[1][0])(ev(a,t,[k])),g[i],g[i+1],xtol=1e-14)
        f1,_,I=ev(a,t,[k]); v=f1[0]**2/(I[0]+f1[0]**2/(2*k))*np.exp(-2*k); s+=v;S+=(1-2*k)*v
    return s,S
def best(m,n=2,R=6):
    rng=np.random.default_rng(1);b=(0,)
    for _ in range(R):
        def F(p):
            a=m*np.exp(p[:n])/np.exp(p[:n]).sum(); t=np.concatenate([[0],np.cumsum(np.exp(p[n:]))]); return -J(a,t)[0]
        r=minimize(F,np.concatenate([rng.normal(0,.5,n),rng.normal(.3,.5,n-1)]),method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-11,maxiter=1500))
        if -r.fun>b[0]:
            p=r.x;a=m*np.exp(p[:n])/np.exp(p[:n]).sum();t=np.concatenate([[0],np.cumsum(np.exp(p[n:]))]);b=(-r.fun,a,t,J(a,t)[1])
    return b
for m in (1.2,1.6,2,2.2,2.4,2.6,2.8,3,3.3):
    b=best(m);T=m/4;need=T*np.exp(1-T)*.2518279928
    print(m,'C %.6f eC %.5f need eC<= %.5f margin %.2f%%'%(b[0],b[0]*np.e,need*np.e,100*(need/b[0]-1)),np.round(b[1],4),np.round(b[2],4),'S %.4f'%b[3])
E
timeout 115 python3 -I wk/marg.py

description:
Compute the available margin at smaller budgets
````

### TOOL RESULT  2026-12-31T10:41:07

````
1.2 C 0.180717 eC 0.49124 need eC<= 0.41355 margin -15.82% [1.2 0. ] [0. 0.] S -0.0361
1.6 C 0.200840 eC 0.54594 need eC<= 0.49892 margin -8.61% [0.8566 0.7434] [0.     3.9801] S 0.0499
2 C 0.551225 eC 1.49839 need eC<= 0.56431 margin -62.34% [1.046 0.954] [ 0.     80.8261] S 0.0084
2.2 C 0.217714 eC 0.59181 need eC<= 0.59046 margin -0.23% [0.9491 1.2509] [0.     2.8738] S 0.0554
2.4 C 0.222575 eC 0.60502 need eC<= 0.61273 margin 1.27% [0.9827 1.4173] [0.     2.6419] S 0.0563
2.6 C 0.227107 eC 0.61734 need eC<= 0.63142 margin 2.28% [1.0169 1.5831] [0.     2.4472] S 0.0569
2.8 C 0.231340 eC 0.62885 need eC<= 0.64682 margin 2.86% [1.0515 1.7485] [0.     2.2808] S 0.0573
3 C 0.235302 eC 0.63962 need eC<= 0.65922 margin 3.07% [1.0863 1.9137] [0.     2.1366] S 0.0575
3.3 C 0.240791 eC 0.65454 need eC<= 0.67275 margin 2.78% [1.1389 2.1611] [0.     1.9528] S 0.0576
````

### TOOL CALL Bash  2026-12-31T10:41:15

````
command:
cd /WORK; sed -n 34,56p notes.md | cut -c1-900; cat wk/cb.py; ls -t runs 2>/dev/null | head; ls runs/*cb* 2>/dev/null && tail -12 runs/*cb*

description:
Review the last relaxation at the asked budget
````

### TOOL RESULT  2026-12-31T10:41:15

````
Exit code 2
## [10:15 real clock] out/proof.md written (Theorems A, B). (The times 10:20 to 11:00 above were guesses, the real clock was 09:56 to 10:07.)
 NEW ROUTE for S>0: relaxation "moment3". v=Pb. Left part explicit in (p_n,k_n). Right part: v''=-a v+w with right moments
 R0=int v^2, R1=int v w, R2=int w^2 fixed by (p,k). sup eJ with mass<=3 over (p, v_right, w). Need < 0.2424*e=0.6589. True 0.6396.
- moment3 relaxation at m=3 (wk/m3.py): eJ<=0.712, attained with N=2,K=2, fake deep state k=1.5. Next: add sum k_n<=m/2 (Hundertmark-Lieb-Thomas).
- With sum k_n<=m/2: moment3 gives 0.690 (k=.328,1.172). Single-state exact bound P1(k), m=3 (wk/P1.py): max eJ of ONE state 0.6241 at k=.34. So other states must give <0.0348. Next: moment3 + p_n<=P1(k_n).
- + P1: 0.6845 at m=3, still > .6589. NEW: work at m=4 directly with S=0 AND Phi(0)=0 (lam=0, 0 in supp). True sup about .2262e=.615 (10 percent margin), need relaxed sup < .68455.
  Phi(0)=2 sum A f P(k_n) - sum_{n,m} A_n A_m f[E_n,E_m], P(k)=int dmu_+/(E+k^2) >= 1/(2kap)-sum A_j/(kap^2-k_j^2), all kap>k_1 (since q>=1/(2kap)).
- [real clock 10:20] moment3 at m=4 with S<=0: 0.7020 (N independent), need <0.68455. Fake: two states not from the same measure. Exact two-state version is a 4-dim control problem. Phi(0)<=0 inactive. STOP full attempt. Add Prop C: S<=0 at a maximizer for m=4 => C(3)>=0.75e^{1/4}C(4)>=0.2425.
## [10:20 real] PUBLIC ISSUE #15916 (Soga, 10:14 UTC, partial result): S>0 at a maximizer => finite support, NO finiteness assumption on states. Also J(2 atoms) in (0.2518279928,0.2518279929). Supersedes my Theorem B. Theorem A (rate law) and Prop C are not in it (check).
 NEW PLAN: question = YES iff-direction reduces to S>0 at one maximizer for m=4. Work on (I) with full force. Cite #15916.
- Checked #15916 sections 1-3 (threshold summability, truncation at R with R M(R)>=c, M(R/2)<=4M(R)): no gap found. Sec 4 = my Theorem B Step 4.
- ROUTE (I'): ground state psi1 (exact ODE) and rest vector u_r=sum_{n>=2}<b,psi_n>psi_n (moment3) with SEPARATE measures but equal statistics int h_j da (h=e^{-cx}). wk/cp.py. Need sup eJ (m=4,S<=0) < .684538.
- cp2.py: three subproblems (full vector v=Pb, ground state, rest) sharing mass<=4 and statistics int e^{-cx}da. S<=0, m=4: no stats .7019, c=1: .6904, c=(1,.4): .6769 < .684538 (N=2,K=2). BELOW TARGET. Test N=3, K=3, other stats.
- wk/cb.py: lam=0 identities (S=0, Phi(0)=0, e=0 fixes a_0, int Phi<=0) + moment3 with first atom a_0. FIRST RUN INVALID (used pi_n<=1/2 for all n, true only for the ground state).
- cb.py with valid cap: J<=.2448 (N=2), .2573/.2601 (N=3,K=2/3), .2528 (N=4), target .251828. Does not close for N>=3 (search values, SLSQP). STOP. Certification would need a 4-dim control problem for every N.
- FINAL: partial. Thm A + Prop C + Cor (with #15916). Theorem B removed from out/ (superseded by #15916, copy in wk/).
## Self-check list
- Direction: 289=ceil(6*6.93^2=288.2), 214=ceil(213.9), 58.2, 160 all upper roundings, 10.75>ln 46240=10.7416 (weaker bound, correct side). m/m' needs upper bound 4.361 ok.
- Printed: 42.97 is a ceiling, C lower bounds are floors, table rounded down.
- PASS wording: claims 2 and 5 say floating point tests. Theorem rests on proof.md.
- Ends: K=1 (gamma=0, D=1, a_1=1), m=1 (trivial upper bound), eta>=.15, t_1>0, a=0, fewer atoms than K, infinitely many states (u uses k_n<=1 only) all covered.
- Model: budget theta/L, NOT 1/L. Said in title, README first line, result. Claim type partial.
- Closest: #15916, #15677 note, Karabash 5.2 named.
import sys,numpy as np,time
sys.path.insert(0,sys.argv[1]+'/wk')
from relax import parts,M,qs
from cp import rest,P
from scipy.optimize import minimize
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
def allc(x,N,K):
    nt=(K-1)*(P+1)+4;y=x[-nt:];p=x[:-nt]
    k,pi,a0,A,c2,J,cc,Y=parts(p,N); pn=A/(k+.5)**2
    L=y[:K-1];C=y[K-1:K-1+(K-1)*P].reshape(K-1,P)
    e,a,t=rest(k,pn,L,C,y[-4],y[-3:])
    eq=np.r_[e,(c2*(1-2*
[... 1977 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:41:26

````
command:
cd /WORK; cat >> notes.md <<'E'
- [real clock 10:45] margin of the convexity comparison over budgets m=2.2..3.3: best 3.07 percent at m=3 (wk/marg.py), so smaller budgets do not help. N>=3 at m=4 with S=0: relaxation still .2573/.2601 > .2518. STOP. FINAL: partial with Theorems A and C.
E
python3 -I - <<'E'
import datetime,subprocess
t=subprocess.run(['date','-u','+%Y-%m-%d %H:%M UTC'],capture_output=True,text=True).stdout.strip()
p='out/proof.md';s=open(p).read()
s=s.replace('# Trapping a distant impulse with at most K lighter masses: the rate law for budget θ/L','# Trapping a distant impulse with at most K lighter masses: finite support at budget 1/L up to one scenario, and the rate law for budget θ/L',1)
open(p,'w').write(s)
open('out/log.md','a').write(f'''
- {t}: Compared the margin of the inequality of section 7 over other budgets. It is largest near m = 3 (about 3 percent, from search values), so a smaller budget does not make it easier. Repeated the web search for the finite support theorem and the public issue search. No public result gives Theorem A or Theorem C. Only issue #15916 is posted on this problem. Final state: partial result.
''')
E
head -1 out/proof.md; grep -n "^## \|^\*\*Theorem\|^\*\*Coroll\|^\*\*What" out/proof.md | cut -c1-110; sed -n '/^\*\*Theorem C/,/^## 1/p' out/proof.md | cut -c1-420; grep -c ";" out/README.md out/proof.md out/log.md out/summary.json out/sources.md; python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],'|',d['claim'],'|',d['title']);print(d['notes'])"; tail -1 out/check_output.txt; ls out; tail -5 out/log.md | cut -c1-200; ls wait.json job.done 2>&1 | head -2

description:
Finalize log and check consistency of all deliverables
````

### TOOL RESULT  2026-12-31T10:41:26

````
# Trapping a distant impulse with at most K lighter masses: finite support at budget 1/L up to one scenario, and the rate law for budget θ/L
3:## 0. Setting, results, and what stays open
16:**Theorem A (rate law).** Put $\gamma_K=1-3^{1-K}$. For all real $m\ge1$ and all integers $K\ge1$
21:**Corollary A.** Let $\theta>1/4$. If $\lim_L B_{L,K}(\theta)/B_L(\theta)=1$, then $3^{K-1}\ge\ln(4\theta)/
31:**Corollary B (Theorem A together with item 2).** Let $K_{\min}(\theta)\in\{1,2,\dots,\infty\}$ be the leas
33:**Theorem C (finite support when the dilation derivative vanishes).** Let $m>0$ and let $a$ be a maximizer 
37:**Corollary C (Theorem C together with item 1).** Fix $\theta>0$, for example $\theta=1$. If no fixed $K$ g
39:**What stays open.** The question itself, which is the case $\theta=1$. Theorem C leaves one scenario, in w
41:## 1. Proof of Lemma 0
55:## 2. An identity for the deficit
66:## 3. Lower bound for the deficit
111:## 4. Upper bound for the deficit: explicit designs
139:## 5. Proof of Corollary B
143:## 6. Proof of Theorem C
195:## 7. A number for the open case
199:## 8. Numerical remarks (not part of the proofs)
**Theorem C (finite support when the dilation derivative vanishes).** Let $m>0$ and let $a$ be a maximizer of $J$ on $\{|a|\le m\}$. If $S(a)=0$ and $H_a$ has at most two negative eigenvalues, then $a$ has finite support.

This treats the case that item 1 leaves out. Always $S(a)\ge0$ at a maximizer. Indeed for $s<1$ the image of $sa$ under $x\mapsto x/s$ is admissible and has the value $\sum_ns\,\psi_n(0)^2e^{-2k_ns}$, whose derivative at $s=1$ is $S(a)$.

**Corollary C (Theorem C together with item 1).** Fix $\theta>0$, for example $\theta=1$. If no fixed $K$ gives $\lim_LB_{L,K}(\theta)/B_L(\theta)=1$, then every maximizer $a$ at $m=4\theta$ has $S(a)=0$ and at least three (possibly infinitely many) negative eigenvalues. So a fixed $K$ exists as soon as one maximizer has at most two bound states.

**What stays open.** The question itself, which is the case $\theta=1$. Theorem C leaves one scenario, in which every maximizer has $S=0$ and at least three bound states. Theorem A does not decide any single budget with $\theta$ of order one. By items 1 and 3 a positive answer would follow from one inequality at a smaller budget, for example $C(3)\le0.2425$ (section 7). That inequality is open.

## 1. Proof of Lemma 0
out/README.md:0
out/proof.md:0
out/log.md:0
out/summary.json:0
out/sources.md:0
[setup value] | partial result | θ=1: a fixed K works unless every optimum has ≥3 bound states, no single K serves all budgets θ/L
['Method: projection of exp(x/2) on the bound states, a recursion of cube root type for the heights of the projected vector between atoms, and zigzag eigenfunctions for the upper bound. For finite support at S = 0: a hierarchy of differential identities for the residues of the squared resolvent and a degree count at an accumulation point', 'Hypotheses: total deficit at most θ/L with θ fixed, 4θ >= 1, modified sites at j >= 0, L to infinity', 'Open: θ = 1 when every maximizer has S = 0 and at least three bound states. By #15916 the inequality C(3) <= 0.2425 would exclude this. The best value found is 0.2353 and the inequality is not proved', 'Closest earlier results: Zhang and Cui (C_1 < C_2 <= C <= 257/(258e) at θ = 1), Soga #15916 (finite support when the dilation derivative is positive), Karabash Theorem 5.2 (another functional). New here: finite support at S = 0 with at most two bound states, and the exact order of the gap for every K and every budget', 'A numerical search suggests that a third mass starts to help near θ = 3. Those values are best found in a search, not proved optimal']
ALL CLAIMS PASS
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
- 2026-12-31 10:29 Final public issue search and deliverables.

- 2026-12-31 10:40 UTC: Looked again at the case S = 0 that the finite support criterion of #15916 leaves out. Proved Theorem C: S = 0 and 
[... 376 more characters cut ...]
````

## ASSISTANT  2026-12-31T10:41:29

Done.

## USER  2026-12-31T10:53:30

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T10:53:34

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; cut -c1-2500 notes_review.md | head -120

description:
Read the reviewer's report
````

### TOOL RESULT  2026-12-31T10:53:35

````
Thu Dec 31 10:53:34 UTC 2026
.:
total 232
drwxrwxr-x    8 user user  4096 Dec 31 10:53 .
drwxrwxr-x 1838 user user 69632 Dec 31 10:52 ..
drwxrwxr-x    2 user user  4096 Dec 31 08:46 __pycache__
-rw-rw-r--    1 user user  6470 Dec 31 08:49 notes_statement.md
-rw-rw-r--    1 user user  9089 Dec 31 09:08 code_search.md
drwxrwxr-x    6 user user  4096 Dec 31 10:19 dl
drwxrwxr-x    2 user user  4096 Dec 31 08:41 input
-rw-rw-r--    1 user user  9131 Dec 31 10:41 notes.md
-rw-rw-r--    1 user user  2207 Dec 31 08:43 opt.py
drwxrwxr-x    4 user user  4096 Dec 31 10:29 out
-rw-rw-r--    1 user user  1113 Dec 31 08:46 p1.py
-rw-rw-r--    1 user user   685 Dec 31 08:46 p2.py
-rw-rw-r--    1 user user  1287 Dec 31 08:46 p3.py
-rw-rw-r--    1 user user  1306 Dec 31 08:47 p4.py
-rw-rw-r--    1 user user  1317 Dec 31 08:48 p4b.py
-rw-rw-r--    1 user user  1770 Dec 31 08:48 p4c.py
-rw-rw-r--    1 user user   689 Dec 31 08:47 p5.py
-rw-rw-r--    1 user user  1287 Dec 31 08:48 p6.py
-rw-rw-r--    1 user user  5162 Dec 31 08:49 notes_plan.md
-rw-rw-r--    1 user user  5938 Dec 31 09:11 notes_literature.md
-rw-rw-r--    1 user user  9820 Dec 31 10:53 notes_review.md
drwxrwxr-x    3 user user  4096 Dec 31 10:22 runs
-rw-rw-r--    1 user user     0 Dec 31 10:53 setup_record.json.lock
drwxrwxr-x    3 user user  4096 Dec 31 10:41 wk

out:
total 92
drwxrwxr-x 4 user user  4096 Dec 31 10:29 .
drwxrwxr-x 8 user user  4096 Dec 31 10:53 ..
-rw-rw-r-- 1 user user  4479 Dec 31 10:40 README.md
-rw-rw-r-- 1 user user  1499 Dec 31 10:40 check_output.txt
-rw-rw-r-- 1 user user  3776 Dec 31 10:41 log.md
-rw-rw-r-- 1 user user 28458 Dec 31 10:41 proof.md
-rw-rw-r-- 1 user user  4048 Dec 31 10:40 summary.json
drwxrwxr-x 2 user user  4096 Dec 31 10:17 runs
-rw-rw-r-- 1 user user  1883 Dec 31 10:29 sources.md
drwxrwxr-x 2 user user  4096 Dec 31 10:29 src
-rw-rw-r-- 1 user user 22679 Dec 31 10:40 verify.py
  58 1701 9820 notes_review.md
[setup line removed]
Closest earlier result: Soga, public issue #15916 (accepted 2026-12-31 10:41 UTC, partial result): a maximizer with positive dilation derivative has finite support, and V(T) >= T e^(1-T) V(1). Before that the proposers' note (Zhang and Cui, #15677): C_1 = 1/(2e) < C_2 <= C <= 257/(258e) at budget 1/L. Neither has a rate law in K or the case S = 0.
[setup line removed]

# Review report, PC-91550 (2026-12-31, 10:41 to 10:53 UTC)

## Does it settle the whole question?

The question has one part: "prove or disprove: there is K >= 1 with lim_{L->inf} B_{L,K}/B_L = 1", for deficits d_j >= 0 on j >= 0, finite support, total at most 1/L, source at -L.

- That part: NOT settled. The submission proves a conditional statement only. A fixed K exists unless every continuum maximizer at m = 4 has S = 0 and at least three bound states (Corollary C, which combines the new Theorem C with item 1 of #15916).
- What is proved instead is a neighbouring statement with a changed parameter. The budget 1/L is replaced by theta/L and Theorem A gives the rate law (1
[... 8477 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:53:41

````
command:
cd /WORK; grep -n "Theorem B\|^## " wk/proof_with_thmB.md | cut -c1-300; awk '/^## .*Theorem B/{f=1} f' wk/proof_with_thmB.md | head -60 | cut -c1-2500

description:
Look at the earlier independent finite support proof
````

### TOOL RESULT  2026-12-31T10:53:41

````
3:## 0. Setting, results, and what stays open
25:**Theorem B (criterion at a given budget).** Let $m>0$ and let $a$ be a maximizer of $J$ on $\{|a|\le m\}$. Assume that $H_a$ has finitely many negative eigenvalues and that
33:## 1. Proof of Lemma 0
47:## 2. An identity for the deficit
58:## 3. Lower bound for the deficit
103:## 4. Upper bound for the deficit: explicit designs
131:## 5. Proof of Theorem B
177:## 6. Proof of Proposition C
181:## 7. Numerical remarks (not part of the proofs)
197:At $\theta=1$ the third and fourth mass did not help in this search. From about $\theta=3$ on a third mass helps. At $\theta=1$ the best design found has $a=(1.26186,\,2.73814)$ at positions $0$ and $1.62909$, two bound states, and $S\approx0.057>0$. So both hypotheses of Theorem B hold for the 
## 5. Proof of Theorem B

Let $a$ be a maximizer with negative eigenvalues $-k_1^2<\dots<-k_N^2$, $1\le N<\infty$. (All eigenvalues are simple, because an eigenfunction is fixed by its value on $x<0$. $N\ge1$ since $S>0$.) Let $\Gamma\subset\mathbb C$ be a union of small disjoint circles around the $-k_n^2$, with $\mathrm{Re}\,E<0$ on and inside them. Let $G(x,y)=G(x,y;E)$ be the resolvent kernel of $H_a$ and $g(x)=G(-1,x)$. For a measure $b\ge0$ on $[0,\infty)$ for which $\Gamma$ is in the resolvent set of $H_b$ let
$$J_\Gamma(b)=-\frac1{2\pi i}\oint_\Gamma G_b(-1,-1;E)\,dE .$$
This is the sum of $\psi(-1)^2$ over the eigenvalues of $H_b$ inside $\Gamma$. So $J_\Gamma(b)\le J(b)$, and $J_\Gamma(a)=J(a)$. If $|b|\le m$, then
$$J_\Gamma(b)\le J(b)\le J(a)=J_\Gamma(a).\tag{5.1}$$
New eigenvalues from the threshold can only increase $J(b)$, so they do no harm.

**Expansion.** $G$ is bounded on $\Gamma\times\mathbb R^2$, say by $C$. (It is the kernel of a bounded map $H^{-1}\to H^1$, uniformly on $\Gamma$.) Let $\nu=b-a$ be a finite signed measure with $C|\nu|<1/2$. Iteration of the resolvent identity gives
$$J_\Gamma(b)-J_\Gamma(a)=\sum_{j\ge1}D_j,\quad D_j=-\frac1{2\pi i}\oint_\Gamma\int\!\!\cdots\!\!\int g(x_1)G(x_1,x_2)\cdots G(x_{j-1},x_j)g(x_j)\,d\nu(x_1)\cdots d\nu(x_j)\,dE .$$
In particular $D_1=\int\Phi\,d\nu$ with $\Phi(x)=-\frac1{2\pi i}\oint_\Gamma g(x)^2dE$, and $|D_j|\le C'(C|\nu|)^{j}$. The function $\Phi$ is real and continuous. It tends to $0$ at $+\infty$, because $g\in H^1$ depends continuously on $E$ in the compact set $\Gamma$.

**Step 1. First order conditions.** There is $\lambda\ge0$ with $\Phi\le\lambda$ on $[0,\infty)$ and $\Phi=\lambda$ on $\mathrm{supp}\,a$. Let $y\in\mathrm{supp}\,a$, let $B$ be a ball around $y$ and $x\ge0$. For $\tau\in(0,1)$ the measure $a+\tau(a(B)\delta_x-a|_B)$ is admissible. By (5.1) the derivative at $\tau=0$ is at most $0$, so $a(B)\Phi(x)\le\int_B\Phi\,da$. Shrinking $B$ gives $\Phi(x)\le\Phi(y)$. So $\Phi$ has the same value $\lambda=\max\Phi$ at all support points. Removing mass, $\nu=-\tau a|_B$, gives $\lambda\ge0$.

**Step 2. $S\le\lambda|a|$.** For $s$ near 1 let $a_s$ be $s$ times the image of $a$ under $x\mapsto x/s$. Dilation shows that $H_{a_s}$ has eigenvalues $-(sk_n)^2$ and that $J_\Gamma(a_s)=\sum_nsA_ne^{-2sk_n}$, where $A_n=\psi_n(0)^2$. The derivative at $s=1$ is $\sum_n(1-2k_n)A_ne^{-2k_n}=S$. Let $s=1+\delta$ with $\delta>0$ small. The measure $a_s/s$ has mass $|a|$, so it is admissible. By the expansion around $a_s$ and scaling of the kernel, $G_{a_s}(x,y;E)=s^{-1}G_a(sx,sy;E/s^2)$, which gives constants uniform in $s$,
$$J(a)\ge J_\Gamma(a_s/s)=J_\Gamma(a_s)-\frac{\delta}{1+\delta}\int\Phi_{a_s}da_s+O(\delta^2)=J(a)+\delta S-\delta\int\Phi\,da+o(\delta).$$
Here $\int\Phi_{a_s}da_s=s\int\Phi_{a_s}(x/s)\,da(x)\to\int\Phi\,da$ by dominated convergence. Since $\int\Phi\,da=\lambda|a|$, we get $S\le\lambda|a|$. As $S>0$, also $\lambda>0$.

**Step 3. The support is bounded.** $\Phi\to0<\lambda$ at infinity and $\Phi=\lambda$ on the support.

**Step 4. No accumulation point.** Suppose the support is infinite. It has an accumulation point $p$, and one of the intervals $I=(p,p+\rho)$ 
[... 4893 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:53:42

````
command:
cd /WORK; sed -n 41,54p out/proof.md; sed -n 160,207p dl/issue_new/proof.md; python3 -I /TOOLS/list_issues.py PC-91550 2>&1 | grep "^#" ; cat out/sources.md | cut -c1-500

description:
Read Lemma 0, section 4 of the public proof, issue status and sources
````

### TOOL RESULT  2026-12-31T10:53:43

````
## 1. Proof of Lemma 0

The proof follows section 2 of the proposers' note. Put $h=1/L$ and let $h\theta\le1/2$. After multiplication by $(-1)^j$ the modes above the band are the negative spectrum of $A_h=h^{-2}M^{-1}(D-4\,\mathrm{diag}(d_j))$ in the inner product weighted by $M=\mathrm{diag}(1-d_j)$. Here $D$ is the matrix with 2 on the diagonal and $-1$ next to it.

*Lower bound of the spectrum.* On the lattice $\|u\|_\infty^2\le\|u\|_2\|\nabla u\|_2$. So $\|\nabla u\|^2-4\sum d_j|u_j|^2\ge\|\nabla u\|^2-4\theta h\|u\|\|\nabla u\|\ge-4\theta^2h^2\|u\|^2$. Since $M\ge1/2$, the operator $A_h$ is bounded below by $-8\theta^2$. In the same way $H_a\ge-m^2/4$.

*Resolvents.* Let $\mu_h=\sum_j(4d_j/h)\delta_{hj}$ converge vaguely to $a$. Fix $s>s_0:=7\theta+1$. The resolvent of $A_h$ at the source, $R_h(s)=h^{-1}\langle e_{-L},(A_h+s^2)^{-1}e_{-L}\rangle_M$, solves an equation with the free operator $h^{-2}D+s^2$ and the subtracted diagonal $(4+h^2s^2)d_j/h^2$. The free inverse has entries $h\,g_{h,s}(h(i-j))$ with
$$g_{h,s}(x)=\frac{\exp(-2\,\mathrm{arsinh}(hs/2)|x|/h)}{2s\sqrt{1+h^2s^2/4}}\le\frac1{2s}.$$
Iteration gives a series whose $n$-th term is an integral of a product of $n+1$ factors $g_{h,s}$ against $n$ copies of $(1+h^2s^2/4)\mu_h$. One step has norm at most $(1+h^2s^2/4)\,4\theta/(2s)<1/2$ for small $h$, because $s>7\theta$. Each term converges to the term with $g_s(x)=e^{-s|x|}/(2s)$ and $a$. The path starts and ends at $-1$, so the integrand is small uniformly when a variable is large, and vague convergence suffices. The geometric bound allows the limit under the sum. The limit is the resolvent kernel of $H_a$ at $(-1,-1)$. The same argument applies to $a_j\to a$ in the continuum.

*Projection.* The values $R_h(s)$ for $s>s_0$ are the integrals of $(\lambda+s_0^2)/(\lambda+s^2)$ against the finite spectral measure $\rho_h$ of the vector $h^{-1/2}(A_h+s_0^2)^{-1/2}e_{-L}$. By partial fractions and the Stone–Weierstrass theorem $\rho_h$ converges weakly on the one-point compactification of $[-8\theta^2-m^2/4,\infty)$ to the spectral measure $\rho$ of $H_a$ for the vector $(H_a+s_0^2)^{-1/2}\delta_{-1}$. The function $(\lambda+s_0^2)\mathbf 1_{\lambda<0}$ is bounded there and is continuous except at $\lambda=0$. The point $0$ is not an eigenvalue of $H_a$. Indeed a square integrable solution of $u''=0$ on $x<0$ vanishes there, so $u(0)=u'(0-)=0$, and the integral equation $u(x)=-\int_{[0,x)}(x-y)u(y)da(y)$ forces $u=0$ by Gronwall's lemma. So $\rho(\{0\})=0$ and $L\,F_L(d)\to J(a)$. The same argument shows that $J$ is vaguely continuous.

*Maxima.* The set $\{|a|\le m\}$ is vaguely compact, and the subset with at most $K$ support points is closed. So the maxima exist. Rounding positions of a truncated measure to the grid $h\mathbb Z$ gives admissible lattice designs that converge vaguely to it, with no more support points. Finite atomic measures are vaguely dense in $\{|a|\le m\}$. With the continuity of $J$ this gives $C_K\uparrow C$. Vague limits of nearly optimal designs give the upper bounds. This proves Lemma 0. $\square$

## 4. From finitely many bound states to finite support

Suppose there are finitely many negative eigenvalues and $D(\mu)>0$. In particular the budget is saturated by (4). Take positively oriented small disjoint contours $\Gamma$ about the negative eigenvalues in the open left half-plane, and write
$$
 \mathcal I[g]=-\frac1{2\pi\mathrm i}\int_\Gamma g(z)\,dz,\qquad
 q_z(x)=R(-1,x;z),\qquad
 G(x)=4\mathcal I[q_z(x)^2].
$$
For a real signed finite measure $\eta$ let $J_\Gamma(\mu+t\eta)$ be the contribution of just the spectral clusters inside those contours. At small real $t$ it is bounded above by $J$ and equals it at zero. The resolvent Neumann expansion in the form scale gives
$$
 J_\Gamma(\mu+t\eta)
 =J(\mu)+t\int G\,d\eta+
 16 t^2\,\mathcal I\left[\iint q_z(x)R(x,y;z)q_z(y)\,
                                    d\eta(x)d\eta(y)\right]+O(t^3).
 \tag{12}
$$
This follows from boundedness of $\
[... 5136 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:55:13

````
command:
cd /WORK; mkdir -p wk/r1; cp -r out wk/r1/out_before_review
cat > wk/r1/lem0.md <<'E'
## 1. Proof of Lemma 0

The proof follows section 2 of the proposers' note. We write it out for general $\theta$, because this lemma is the only link between the continuum results and the chain. Put $h=1/L$ and let $h\theta\le1/2$, so every $d_j\le1/2$. After multiplication by $(-1)^j$ the modes above the band are the negative spectrum of $A_h=h^{-2}M^{-1}(D-4\,\mathrm{diag}(d_j))$ in the inner product weighted by $M=\mathrm{diag}(1-d_j)$. Here $D$ is the matrix with 2 on the diagonal and $-1$ next to it. The trapped fraction $F_L(d)$ is the sum of $u_n(-L)^2$ over these modes, normalized in this inner product. Put $\mu_h=\sum_j(4d_j/h)\delta_{hj}$. This is a measure on $[0,\infty)$ with $|\mu_h|\le4\theta=m$. Put $s_0=7\theta+1$.

*(a) Lower bound of the spectrum.* On the lattice $\|u\|_\infty^2\le\|u\|_2\|\nabla u\|_2$. So $\|\nabla u\|^2-4\sum d_j|u_j|^2\ge\|\nabla u\|^2-4\theta h\|u\|\|\nabla u\|\ge-4\theta^2h^2\|u\|^2$. Since $M\ge1/2$, we get $A_h\ge-8\theta^2$. In the same way $H_a\ge-m^2/4=-4\theta^2$ for $|a|\le m$. Both bounds are above $-s_0^2$.

*(b) The resolvent at the source as a series.* Let $s\ge s_0$ and $R_h(s)=h^{-1}\langle e_{-L},(A_h+s^2)^{-1}e_{-L}\rangle_M$. We have
$$A_h+s^2=M^{-1}\bigl(h^{-2}D+s^2-(4+h^2s^2)h^{-2}\mathrm{diag}(d_j)\bigr),$$
and $M=1$ at the site $-L$. So $R_h(s)$ is $h^{-1}$ times the diagonal entry at $-L$ of the inverse of the bracket. The free inverse $(h^{-2}D+s^2)^{-1}$ has the entries $h\,g_{h,s}(h(i-j))$. Indeed the decaying solutions are $e^{-\kappa|i|}$ with $2\sinh(\kappa/2)=hs$, and $\sinh\kappa=hs\sqrt{1+h^2s^2/4}$. This gives
$$g_{h,s}(x)=\frac{\exp(-2\,\mathrm{arsinh}(hs/2)|x|/h)}{2s\sqrt{1+h^2s^2/4}}\le\frac1{2s}.$$
Let $v_i$ be $h^{-1}$ times the entry $(i,-L)$ of the inverse of the bracket. Then $v$ is bounded and
$$v_i=g_{h,s}(hi+1)+(1+h^2s^2/4)\int g_{h,s}(hi-y)\,v(y)\,d\mu_h(y).$$
The integral operator has norm at most $q_h=(1+h^2s^2/4)\,2\theta/s$ on bounded functions. Since $s>7\theta$, $q_h<1/2$ for small $h$. So $v$ is the only bounded solution, and iteration gives $R_h(s)=\sum_{n\ge0}T_{h,n}$ with $|T_{h,n}|\le q_h^n/(2s)$ and
$$T_{h,n}=(1+h^2s^2/4)^n\int g_{h,s}(-1-x_1)g_{h,s}(x_1-x_2)\cdots g_{h,s}(x_n+1)\,d\mu_h(x_1)\cdots d\mu_h(x_n).$$
For $H_a$ the same argument gives $R_a(s)=(H_a+s^2)^{-1}(-1,-1)=\sum_nT_n$ with $g_s(x)=e^{-s|x|}/(2s)$, the measure $a$ and no factor in front.

*(c) Convergence of the resolvents.* Let $h\to0$ and $\mu_h\to a$ vaguely. Then $R_h(s)\to R_a(s)$ for every $s\ge s_0$. By the geometric bound it suffices that $T_{h,n}\to T_n$ for each $n$. The functions $g_{h,s}$ converge to $g_s$ uniformly on $\mathbb R$. So we may replace $g_{h,s}$ by $g_s$ with an error that tends to 0, because the masses are bounded. The integrand is now one fixed continuous function. The path $-1,x_1,\dots,x_n,-1$ has length at least $2x_i$ for each $i$. So the integrand is at most $(2s)^{-n-1}e^{-2s\max x_i}$, and it vanishes at infinity on $[0,\infty)^n$. The product measures $\mu_h^{\otimes n}$ are bounded and converge vaguely to $a^{\otimes n}$. So the integrals converge.

*(d) From resolvents to the projection.* Let $\nu_h$ be the spectral measure of $A_h$ for $h^{-1/2}e_{-L}$ and put $d\rho_h=(\lambda+s_0^2)^{-1}d\nu_h$. Its total mass is $R_h(s_0)$, which is bounded. Let $\rho$ be the corresponding measure for $H_a$ and $\delta_{-1}\in H^{-1}$. All these measures live on $X=[-8\theta^2,\infty]$, a compact interval with the point $\infty$ added, and give no mass to $\infty$. By (c)
$$\int\frac{\lambda+s_0^2}{\lambda+s^2}\,d\rho_h\to\int\frac{\lambda+s_0^2}{\lambda+s^2}\,d\rho\qquad(s\ge s_0).$$
The function under the integral equals $1-(s^2-s_0^2)/(\lambda+s^2)$. By partial fractions the product of two such functions with different $s$ is a linear combination of such functions and constants, and constants are the case $s=s_0$. These functions are continuous on $X$ and separate its points. By the Stone–Weierstrass theorem their span is dense in $C(X)$, so $\rho_h\to\rho$ weakly on $X$. Now
$$L\,F_L(d)=\int\phi\,d\rho_h,\qquad J(a)=\int\phi\,d\rho,\qquad\phi(\lambda)=(\lambda+s_0^2)\mathbf 1_{\lambda<0}.$$
The function $\phi$ is bounded on $X$ and continuous except at $\lambda=0$. The point $0$ is not an eigenvalue of $H_a$. Indeed a square integrable solution of $u''=0$ on $x<0$ vanishes there, so $u(0)=u'(0-)=0$, and the integral equation $u(x)=-\int_{[0,x)}(x-y)u(y)da(y)$ forces $u=0$ by Gronwall's lemma. So $\rho(\{0\})=0$, and weak convergence gives $L\,F_L(d)\to J(a)$ whenever $\mu_h\to a$ vaguely. Steps (c) and (d) with measures $a_i\to a$ in place of $\mu_h$ show that $J$ is vaguely continuous on $\{|a|\le m\}$.

*(e) Maxima.* The set $\{|a|\le m\}$ is vaguely compact, and the subset with at most $K$ support points is closed. So the maxima $C(m)$ and $C_K(m)$ exist.

*(f) Upper bounds.* Choose designs $d^{(L)}$ with $L\,F_L(d^{(L)})\ge L\,B_{L,K}(\theta)-1/L$. Every sequence $L\to\infty$ has a subsequence along which $\mu_h$ converges vaguely to some $a$ with $|a|\le m$ and at most $K$ support points. By (d) the limit of $L\,F_L$ is $J(a)\le C_K(m)$. So $\limsup L\,B_{L,K}(\theta)\le C_K(m)$. The same argument without $K$ gives $\limsup L\,B_L(\theta)\le C(m)$.

*(g) Lower bounds.* Let $a=\sum_{i\le n}a_i\delta_{t_i}$ with $|a|\le m$. Put the deficit $a_ih/4$ at the site $\lfloor t_i/h\rfloor$ and add deficits that fall on the same site. The total is at most $\theta/L$, at most $n$ sites are used, and $\mu_h\to a$. By (d) $\liminf L\,B_{L,n}(\theta)\ge J(a)$. A maximizer for $C_K(m)$ has this form with $n\le K$, so $L\,B_{L,K}(\theta)\to C_K(m)$. Finite atomic measures are vaguely dense in $\{|a|\le m\}$ and $J$ is continuous, so $\sup_KC_K(m)=C(m)$ and $\liminf L\,B_L(\theta)\ge C(m)$. This proves Lemma 0. $\square$

E
cat > wk/r1/pos.md <<'E'
**Step 1b. The case $S(a)>0$, for any finite $N$.** This case is a theorem of #15916 (section 4 there). We give a proof so that Theorem C does not depend on it. By Step 1 now $\lambda=S(a)/|a|>0$, $G\le\lambda$ on $[0,\infty)$ and $G=\lambda$ on the support. Since $q_z\in H^1$ depends continuously on $z$ on the circles, $G(x)\to0$ as $x\to\infty$. So the support is bounded.

Suppose that it has an accumulation point $x_0$. Let $I$ be an open interval of length at most 1 around $x_0$. Then $I$ contains two disjoint Borel sets $U,V$ with $a(U)>0$ and $a(V)>0$. Put $\eta=a|_U/a(U)-a|_V/a(V)$. Then $\eta\ne0$ has total mass 0, and $a+t\eta\ge0$ has mass $|a|$ for small $|t|$. The Neumann series of the resolvent gives, with $R_z$ the resolvent kernel,
$$J(a+t\eta)\ge J_\Gamma(t)=J(a)+t\int G\,d\eta+t^2Q+O(t^3),\quad Q=-\sum_n\mathrm{Res}_{z_n}\iint q_z(x)R_z(x,y)q_z(y)\,d\eta(x)d\eta(y).$$
The linear term is $\lambda\,\eta(I)=0$. Let $F(x)=\eta((-\infty,x])$. It is bounded, vanishes outside $\bar I$, and is not zero almost everywhere. We claim that
$$Q\ge\int_IG F^2dx-C|I|\int_IF^2dx\tag{6.2}$$
with $C$ independent of $I$. For $z$ on the circles $R_z(x,y)=y_1(\min(x,y))\,y_2(\max(x,y))$, where $y_1,y_2$ solve $-y''-ay=zy$, are bounded on $[x_0-1,x_0+1]$ together with their one-sided derivatives, and satisfy $y_1'y_2-y_1y_2'=1$. Also $q_z$ is Lipschitz there. All these bounds are uniform on the circles. For a Lipschitz function $f$ we have $\int f\,d\eta=-\int f'F\,dx$. If $f$ is Lipschitz on both sides of a point $x$ that is not an atom of $\eta$, and jumps by $c$ at $x$, then $\int f\,d\eta=-cF(x)-\int f'F\,dy$. Let $K(x,y)=q_z(x)R_z(x,y)q_z(y)$. For each $x$ that is not an atom of $a$ the function $y\mapsto\partial_xK(x,y)$ is Lipschitz on both sides of $x$ and jumps at $y=x$ by $q_z(x)^2(y_1'y_2-y_1y_2')(x)=q_z(x)^2$. Hence
$$\iint K\,d\eta\,d\eta=-\int F(x)\Bigl(\int\partial_xK(x,y)\,d\eta(y)\Bigr)dx=\int q_z^2F^2dx+\iint K_1(x,y)F(x)F(y)\,dx\,dy$$
with a bounded function $K_1$. We integrate over the circles and use $(\int|F|)^2\le|I|\int F^2$. This proves (6.2).

By continuity $G\ge\lambda/2$ on $I\cap[0,\infty)$ for short $I$, and $F=0$ on $x<0$. So $Q\ge(\lambda/2-C|I|)\int F^2dx>0$ for short $I$, and $J(a+t\eta)>J(a)$ for small $t>0$. This contradicts maximality. So the support is finite if $S(a)>0$. From now on $S(a)=0$ and $N\le2$.

E
cat > wk/r1/fix.py <<'E'
import re
p='out/proof.md'; s=open(p).read()
def rep(o,n,c=1):
    global s
    assert s.count(o)>=1,o[:60]
    s=s.replace(o,n) if c==0 else s.replace(o,n,c)
i=s.index('## 1. Proof of Lemma 0'); j=s.index('## 2. An identity')
s=s[:i]+open('wk/r1/lem0.md').read()+s[j:]
rep(s.split('\n')[0],'# Trapping a distant impulse with at most K lighter masses: the rate law for budget θ/L, and a finite support criterion at a fixed budget')
rep("Section 1 repeats their argument with the constants for general $\\theta$.","Section 1 gives the full argument for general $\\theta$.")
# corollary A thresholds
rep('The corollary says that the limit is strictly below 1.','''In numbers, Corollary A excludes $K=1$ for $\\theta\\ge11{,}659$, $K=2$ for $\\theta\\ge2.6\\cdot10^{13}$ and $K=3$ for $\\theta\\ge2.7\\cdot10^{41}$. These budgets are very far from $\\theta=1$. The constants are not sharp. At $\\theta=1$ the proposers' note already excludes $K=1$, and Corollary A adds nothing there.

The corollary says that the limit is strictly below 1.''')
a=s.index('**Theorem C (finite'); b=s.index('**What stays open.**')
s=s[:a]+'''**Theorem C (finite support at a fixed budget).** Let $m>0$ and let $a$ be a maximizer of $J$ on $\\{|a|\\le m\\}$. If $H_a$ has at most two negative eigenvalues, then $a$ has finite support.

Always $S(a)\\ge0$ at a maximizer. Indeed for $s<1$ the image of $sa$ under $x\\mapsto x/s$ is admissible and has the value $\\sum_ns\\,\\psi_n(0)^2e^{-2k_ns}$, whose derivative at $s=1$ is $S(a)$. So there are two cases. For $S(a)>0$ the conclusion is known from item 1. New here is the case $S(a)=0$, which item 1 leaves out. Section 6 proves both cases, so Theorem C does not depend on #15916.

**Corollary C.** Fix $\\theta>0$, for example $\\theta=1$, and put $m=4\\theta$.

(i) If some maximizer at $m$ has at most two negative eigenvalues, then a fixed $K$ gives $\\lim_LB_{L,K}(\\theta)/B_L(\\theta)=1$. This part uses only Lemma 0 and Theorem C.

(ii) Given item 1 of #15916 in full, which also covers infinitely many negative eigenvalues: if no fixed $K$ works, then every maximizer $a$ has $S(a)=0$ and at least three (possibly infinitely many) negative eigenvalues.

We do not know the number of negative eigenvalues of a maximizer at $\\theta=1$. So Corollary C does not answer the question.

'''+s[b:]
rep('Theorem C leaves one scenario, in which every maximizer has $S=0$ and at least three bound states.','Our own results leave the scenario in which every maximizer has at least three bound states. Given #15916, every maximizer must in addition have $S=0$.')
# section 6
rep('''Let $a$ be a maximizer of $J$ on $\\{|a|\\le m\\}$ with $S(a)=0$, and let $H_a$ have $N\\in\\{1,2\\}$ negative eigenvalues $z_n=-k_n^2$. ($N=0$ is impossible because $C(m)>0$.)''','''Let $a$ be a maximizer of $J$ on $\\{|a|\\le m\\}$, and let $H_a$ have finitely many negative eigenvalues $z_n=-k_n^2$, $1\\le n\\le N$. ($N=0$ is impossible because $C(m)>0$.) Steps 1 and 1b hold for every finite $N$. From Step 2 on we assume $S(a)=0$, and Step 5 needs $N\\le2$.''')
c=s.index('## 6. Proof of Theorem C'); h,t=s[:c],s[c:]
t=t.replace('(6.4)','(6.5)').replace('(6.3)','(6.4)').replace('(6.2)','(6.3)').replace('\\tag{6.4}','\\tag{6.5}').replace('\\tag{6.3}','\\tag{6.4}').replace('\\tag{6.2}','\\tag{6.3}')
t=t.replace('**Step 1. $G\\le0$ on $[0,\\infty)$ and $G=0$ on $\\mathrm{supp}\\,a$.**','**Step 1. $G\\le\\lambda$ on $[0,\\infty)$ and $G=\\lambda$ on $\\mathrm{supp}\\,a$, with $\\lambda=S(a)/|a|$.**')
o='Hence $\\lambda|a|=S(a)=0$, and Step 1 is proved.\n\n'; assert o in t
t=t.replace(o,'Hence $\\lambda|a|=S(a)$, and Step 1 is proved. In particular $G\\le0$ on $[0,\\infty)$ and $G=0$ on the support if $S(a)=0$.\n\n'+open('wk/r1/pos.md').read())
d=t.index('**Proof of Corollary C.**'); e=t.index('## 7.')
t=t[:d]+'''**Proof of Corollary C.** (i) Let $a$ be a maximizer at $m=4\\theta$ with at most two negative eigenvalues. By Theorem C it has finite support. Put $K=|\\mathrm{supp}\\,a|$. Then $C_K(m)=J(a)=C(m)>0$, and Lemma 0 gives the limit 1. (ii) If every $K$ fails, then by Lemma 0 no maximizer has finite support. Always $S\\ge0$ (section 0), and $S>0$ is excluded by item 1. So $S=0$, and Theorem C excludes one and two negative eigenvalues. $\\square$

'''+t[e:]
t=t.replace('For general $N$ Steps 1 to 4 hold without change.','For every finite $N$ and $S(a)=0$ Steps 1 to 4 hold without change.')
s=h+t
rep('The values are rounded down.','The values are truncated after five digits, not rounded to nearest, so each entry is a lower bound for the value found (for example $0.639616\\dots$ is printed as $0.63961$).')
open(p,'w').write(s)
E
python3 -I wk/r1/fix.py; python3 -I -c "
import math
for K in (1,2,3): print(K, math.exp(10.75*3**(K-1))/4)"; grep -n "6\.[1-5])\|tag{6" out/proof.md | cut -c1-150; grep -n "S(a)=0\|Theorem C" out/proof.md | cut -c1-160

description:
Rewrite Lemma 0, make Theorem C self-contained, add thresholds
````

### TOOL RESULT  2026-12-31T10:55:13

````
1 11657.507113381082
2 25347611962866.03
3 2.6057403183198348e+41
172:$$E_j'=2D_j,\qquad dD_j=(C_j-E_{j+1})dx-E_j\,da,\qquad dC_j=-2D_{j+1}dx-2\bar D_j\,da,\tag{6.1}$$
188:$$Q\ge\int_IG F^2dx-C|I|\int_IF^2dx\tag{6.2}$$
191:with a bounded function $K_1$. We integrate over the circles and use $(\int|F|)^2\le|I|\int F^2$. This proves (6.2).
201:**Step 3. A conserved quantity.** Points of the support in $(0,\infty)$ are maxima of $G$. By (6.1) and $E_0\,da=0$ the function $D_0$ is continuo
202:$$C_0=-E_1,\qquad D_0'=-2E_1,\qquad G''=-4E_1.\tag{6.3}$$
205:$$E_0=E_1=0,\qquad D_0=D_1=D_2=0,\qquad C_0=0,\qquad C_1=E_2.\tag{6.4}$$
207:$E_0=D_0=0$ follows by continuity from the values at $x_i$ (for $D_0$ as a one-sided limit). By Rolle's theorem for $D_0$ and (6.3) there is a zer
211:By (*) the limit of $D_1$ is 0. So $E_1=o(h)$. The $a$-mass of the open interval between $x_0$ and $x$ tends to 0. With $\kappa=C_1-E_2$ at $x_0$,
213:so $C_1-E_2=-4\sigma\delta h+o(h)$. One more integration gives $D_1=-2\delta h^2+o(h^2)$, where the term $\int E_1\,da$ is $o(h^2)$. By (*) $\delt
216:$$\Pi\ \text{ divides }\ AB-D^2.\tag{6.5}$$
221:*Case $N=2$.* Let $P=E_2=C_1$ at $x_0$. By (6.4) $A=-Pz+\alpha$, $D$ is a constant, and $B=-Pz^2+\dots$ has degree at most 2. So $AB-D^2$ has degr
227:**Where three states escape.** For every finite $N$ and $S(a)=0$ Steps 1 to 4 hold without change. In (6.5) the degree of $AB-D^2$ is at most $4N-
31:3. If $S(a)=0$ for a maximizer at $m=4$, then $C(4D)\ge De^{1-D}C(4)$ for all $D>0$.
35:**Theorem C (finite support at a fixed budget).** Let $m>0$ and let $a$ be a maximizer of $J$ on $\{|a|\le m\}$. If $H_a$ has at most two negative eigenvalue
37:Always $S(a)\ge0$ at a maximizer. Indeed for $s<1$ the image of $sa$ under $x\mapsto x/s$ is admissible and has the value $\sum_ns\,\psi_n(0)^2e^{-2k_ns}$, w
41:(i) If some maximizer at $m$ has at most two negative eigenvalues, then a fixed $K$ gives $\lim_LB_{L,K}(\theta)/B_L(\theta)=1$. This part uses only Lemma 0 
43:(ii) Given item 1 of #15916 in full, which also covers infinitely many negative eigenvalues: if no fixed $K$ works, then every maximizer $a$ has $S(a)=0$ and
167:## 6. Proof of Theorem C
169:Let $a$ be a maximizer of $J$ on $\{|a|\le m\}$, and let $H_a$ have finitely many negative eigenvalues $z_n=-k_n^2$, $1\le n\le N$. ($N=0$ is impossible bec
181:So at $(1,1)$ we get $\partial_sJ_\Gamma=\partial_cJ_\Gamma-\sum_n(1-2k_n)A_ne^{-2k_n}=\partial_cJ_\Gamma-S(a)$. The measures $a_{1,s}$ are admissible for $
183:**Step 1b. The case $S(a)>0$, for any finite $N$.** This case is a theorem of #15916 (section 4 there). We give a proof so that Theorem C does not depend on
193:By continuity $G\ge\lambda/2$ on $I\cap[0,\infty)$ for short $I$, and $F=0$ on $x<0$. So $Q\ge(\lambda/2-C|I|)\int F^2dx>0$ for short $I$, and $J(a+t\eta)>J
227:**Where three states escape.** For every finite $N$ and $S(a)=0$ Steps 1 to 4 hold without change. In (6.5) the degree of $AB-D^2$ is at most $4N-5$, and th
229:**Proof of Corollary C.** (i) Let $a$ be a maximizer at $m=4\theta$ with at most two negative eigenvalues. By Theorem C it has finite support. Put $K=|\math
````

## ASSISTANT  2026-12-31T10:55:21

The proof edits are consistent. Next come the checker (a test of the new estimate (6.2) and a wider lattice test for Lemma 0) and the README, `summary.json`, sources and log.

### TOOL CALL Bash  2026-12-31T10:55:35

````
command:
cd /WORK; sed -i 's/11{,}659/11{,}658/' out/proof.md
cat > wk/r1/ver.py <<'E'
p='out/verify.py'; v=open(p).read()
def rep(o,n):
    global v
    assert v.count(o)==1,(v.count(o),o[:60]); v=v.replace(o,n)
rep('''def claim6():
''','''def kernel(k, a, t, x, y):
    """R_z(x, y) for -1 <= x <= y"""
    f, g, p = mpf(1), k, mpf(-1)                 # left solution, from the source to x
    for s, w in list(zip(t, a)) + [(None, 0)]:
        end = x if s is None or s > x else s
        c, h = mp.cosh(k * (end - p)), mp.sinh(k * (end - p))
        f, g, p = f * c + g * h / k, g * c + f * k * h, end
        if s is None or s > x:
            break
        g -= w * f
    w0, _ = green(k, a, t, mpf(-1), raw=True)
    # green(...)[0] is f_right(y)/w0 and w0 is the Wronskian y1' y2 - y1 y2' (constant in x)
    return f * green(k, a, t, y)[0]


def dipole(a, t, ks, x, e):
    """second variation Q for eta = delta_x - delta_{x+e}, divided by the leading term G(x) e of (6.2)"""
    Q = G = mpf(0)
    for _, k, w in circles(ks):
        q1, q2 = green(k, a, t, x)[0], green(k, a, t, x + e)[0]
        Q += w * (q1 * q1 * kernel(k, a, t, x, x) - 2 * q1 * q2 * kernel(k, a, t, x, x + e)
                  + q2 * q2 * kernel(k, a, t, x + e, x + e))
        G += w * q1 * q1
    return mp.re(Q), mp.re(G) * e


def claim6():
''')
rep("worst = dict(ode=0, jump=0, grad=0, div=0, mass=0)","worst = dict(ode=0, jump=0, grad=0, div=0, mass=0, second=0)\n    slope = mpf(0)")
rep("        far &= moments(","""        # (6.2): Q = G(x) e + O(e^2) for a dipole of length e, error quotient bounded and halving with e
        r = [(lambda z: abs(z[0] - z[1]) / e2)(dipole(a, t, ks, x, e2)) for e2 in (mpf('1e-3'), mpf('5e-4'))]
        worst["second"] = max(worst["second"], r[0])
        slope = max(slope, abs(r[0] / r[1] - 2))
        # the coefficient Q against a second difference of J
        if done <= 3:
            e2, s2 = mpf('0.1'), mpf('1e-4')
            f = lambda s: val([a[0], a[1], s, -s, a[2]], [t[0], t[1], x, x + e2 * (t[2] - x), t[2]])
            Q = dipole(a, t, ks, x, e2 * (t[2] - x))[0]
            ok &= abs((f(s2) + f(-s2) - 2 * f(mpf(0))) / (2 * s2 ** 2) - Q) < 1e-5 * (1 + abs(Q))
        far &= moments(""")
rep('and worst["mass"] < 1e-9\n','and worst["mass"] < 1e-9\n    ok &= worst["second"] < 1e-1 and slope < 0.05\n')
# lattice test for Lemma 0 on random designs
rep('''    # negative control: a source on the wrong site''','''    rng, rnd, cnt = np.random.default_rng(3), 0.0, 0
    while cnt < 10:
        n, th = int(rng.integers(1, 6)), float(rng.uniform(.5, 5))
        a = 4 * th * rng.dirichlet(np.ones(n))
        t = np.sort(np.rint(rng.uniform(0, 4, n) * 100)) / 100
        if n > 1 and np.min(np.diff(t)) < .05:
            continue
        cnt += 1
        J = float(J_mp([repr(float(x)) for x in a], [repr(float(x)) for x in t]))
        rnd = max(rnd, abs(3200 * lattice_F(a / 4 / 3200, np.rint(t * 3200).astype(int), 3200) - J))
    ok &= rnd < 1e-4
    txt.append(f"10 random designs with 1 to 5 atoms and theta in (0.5, 5): largest error {rnd:.1e} at L=3200")
    # negative control: a source on the wrong site''')
open(p,'w').write(v)
E
python3 -I wk/r1/ver.py; sed -n '/^def J_mp/,/^def decimal/p;/^def lattice_F/,/^def lattice_dense/p' out/verify.py; cd out; (time timeout 118 python3 -I verify.py) > ../wk/r1/v.log 2>&1; echo exit $?; tail -9 ../wk/r1/v.log | cut -c1-700

description:
Extend the checker with the new estimate and random lattice tests, then run it
````

### TOOL RESULT  2026-12-31T10:55:51

````
def J_mp(a, t):
    a = [mpf(x) for x in a]
    t = [mpf(x) for x in t]
    f = lambda k: shoot(k, a, t, mp)[0]
    grid = [sum(a) / 2 * mpf(j) / 60 for j in range(1, 62)]
    val = [f(k) for k in grid]
    J = mpf(0)
    for i in range(60):
        if val[i] * val[i + 1] < 0:
            lo, hi, s = grid[i], grid[i + 1], mp.sign(val[i])
            for _ in range(20):
                mid = (lo + hi) / 2
                if mp.sign(f(mid)) == s:
                    lo = mid
                else:
                    hi = mid
            k = mp.findroot(f, (lo, hi), solver='anderson', tol=mpf(10) ** (-2 * mp.mp.dps + 14), maxsteps=100)
            J += mp.exp(-2 * k) / (1 / (2 * k) + shoot(k, a, t, mp)[1])
    return J


# ---------------------------------------------------------------- claim 4
def decimal_iv(x):
def lattice_F(d, pos, L):
    """F_L for deficits d at integer sites pos: v = w^2 (w^2-D)^{-1} d v, w^2 = 2+2cosh(s)"""
    d = np.asarray(d, float)
    pos = np.asarray(pos)
    R = abs(pos[:, None] - pos[None])
    q = np.sqrt(d)

    def ev(s):
        w2 = 2 + 2 * np.cosh(s)
        return np.linalg.eigvalsh(w2 * q[:, None] * q[None] * np.exp(-s * R) / (2 * np.sinh(s)))[::-1]
    F = 0.
    lo0 = 1e-9
    e0 = ev(lo0)
    for i in range(len(d)):
        if e0[i] <= 1:
            continue
        lo, hi = lo0, 5.
        for _ in range(70):
            mid = (lo + hi) / 2
            if ev(mid)[i] > 1:
                lo = mid
            else:
                hi = mid
        s = (lo + hi) / 2
        w2 = 2 + 2 * np.cosh(s)
        V = np.linalg.eigh(w2 * q[:, None] * q[None] * np.exp(-s * R) / (2 * np.sinh(s)))[1][:, ::-1][:, i]
        c = q * V                                 # v_j = (sign) sum_i c_i e^{-s|j-pos_i|}
        E = np.exp(-s * R)
        norm = c @ (E * (R + 1 / np.tanh(s))) @ c - (d * (E @ c) ** 2).sum()
        F += (c @ np.exp(-s * (pos + L))) ** 2 / norm
    return F


def lattice_dense(d, pos, L, pad):
exit 1
CLAIM 3: PASS  40 designs (K up to K_0, m from 160 to 1.6e102) have mass <= m and (1-eJ) m^gamma <= 42.97 <= 58.2. With the bound of Theorem A: C_1<C_2 at m=1e7, C_2<C_3 at m=1e21, C_3<C_4 at m=1e63. Control (2 atoms, exponent 8/9) fails as it should
CLAIM 4: PASS  interval bounds C(m=4)>=0.251827 (2 atoms), C(m=12)>=0.305940 (3 atoms), C(m=16)>=0.317641 (3 atoms), C(m=40)>=0.344094 (3 atoms). The design for m=4 has the states k=['0.374672', '1.3818'] and S>0. Number in section 7: (3/4)e^(1/4)*0.251827 > 0.2425. Controls (target 0.2519, mass 4.0001) are rejected
CLAIM 5: FAIL  theta=1: |L F_L - J| = 1.4e-06 at L=100 and 3.5e-10 at L=6400, theta=4: |L F_L - J| = 5.4e-05 at L=100 and 3.2e-08 at L=6400, 10 random designs with 1 to 5 atoms and theta in (0.5, 5): largest error 4.4e-02 at L=3200. Formula against a dense matrix: 4.0e-12
CLAIM 6: FAIL  identities of section 6 on 12 random designs with bound states [2] in number (floating point, 30 digits): ode 5.2e-14, jump 2.2e-19, grad 7.0e-13, div 1.1e-21, mass 3.6e-13, second 4.6e-5. G < 0 far out in all cases. Control with the wrong jump sign is off by at least 0.0043. Theorem C itself rests on the written proof
SOME CLAIM FAILED

real	0m16.516s
user	0m16.453s
sys	0m0.052s
````

## ASSISTANT  2026-12-31T10:55:55

Both new tests failed, so I need to find out whether the tests or the mathematics are at fault. I'll diagnose the two separately, side by side.

### TOOL CALL Bash  2026-12-31T10:56:04

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > wk/r1/d5.py <<'E'
import importlib.util,sys,numpy as np
s=importlib.util.spec_from_file_location('v','out/verify.py');V=importlib.util.module_from_spec(s);s.loader.exec_module(V)
from mpmath import mpf
rng,cnt=np.random.default_rng(3),0
while cnt<10:
    n,th=int(rng.integers(1,6)),float(rng.uniform(.5,5)); a=4*th*rng.dirichlet(np.ones(n)); t=np.sort(np.rint(rng.uniform(0,4,n)*100))/100
    if n>1 and np.min(np.diff(t))<.05: continue
    cnt+=1
    J=float(V.J_mp([repr(float(x)) for x in a],[repr(float(x)) for x in t]))
    r=[L*V.lattice_F(a/4/L,np.rint(t*L).astype(int),L)-J for L in(800,3200)]
    aa=[mpf(float(x)) for x in a];tt=[mpf(float(x)) for x in t]
    g=np.concatenate([np.geomspace(1e-5,.01,60),np.linspace(.0101,a.sum()/2,800)]);f=[float(V.shoot(mpf(k),aa,tt,V.mp)[0]) for k in g]
    ks=[round(float(g[i]),4) for i in range(len(g)-1) if f[i]*f[i+1]<0]
    print(n,round(th,2),'J',round(J,6),'err',['%.1e'%x for x in r],'true states',ks,'grid step',round(a.sum()/120,4))
E
cat > wk/r1/d6.py <<'E'
import importlib.util,numpy as np
s=importlib.util.spec_from_file_location('v','out/verify.py');V=importlib.util.module_from_spec(s);s.loader.exec_module(V)
mp=V.mp;mpf=V.mpf;mp.mp.dps=30
rng=np.random.default_rng(6);done=0
def val(aa,tt):
    kk=[k for k in V.bound_states(aa,tt) if k>.1]
    return sum(mp.re(w*V.green(k,aa,tt,mpf(-1))[0]) for _,k,w in V.circles(kk))
while done<4:
    t=[mpf(0)]+[mpf(float(y)) for y in np.sort(rng.uniform(.4,3.5,2))];a=[mpf(float(y)) for y in rng.uniform(.5,2,3)]
    ks=V.bound_states(a,t)
    if t[2]-t[1]<.1 or not ks or min(ks)<.15 or (len(ks)>1 and min(np.diff([float(k) for k in ks]))<.1): continue
    done+=1;x=(t[1]+t[2])/2
    out=[]
    for e in('1e-2','1e-3','5e-4','1e-4'):
        q,g=V.dipole(a,t,ks,x,mpf(e)); out.append(mp.nstr((q-g)/mpf(e)**2,6))
    d=mpf('0.1')*(t[2]-x);f=lambda s:val([a[0],a[1],s,-s,a[2]],[t[0],t[1],x,x+d,t[2]])
    s2=mpf('1e-4');print(out,'G',mp.nstr(g/mpf('1e-4'),5),'Q',mp.nstr(V.dipole(a,t,ks,x,d)[0],10),'fd',mp.nstr((f(s2)+f(-s2)-2*f(mpf(0)))/(2*s2**2),10),'rem',mp.nstr((f(s2)-f(-s2))/(2*s2),5))
E
timeout 100 python3 -I wk/r1/d5.py > wk/r1/d5.log 2>&1 & timeout 100 python3 -I wk/r1/d6.py > wk/r1/d6.log 2>&1 & wait; cat wk/r1/d5.log wk/r1/d6.log | cut -c1-400

description:
Diagnose the two failing tests in parallel
````

### TOOL RESULT  2026-12-31T10:56:11

````
[1]-  Done                    timeout 100 python3 -I wk/r1/d5.py > wk/r1/d5.log 2>&1
[2]+  Done                    timeout 100 python3 -I wk/r1/d6.py > wk/r1/d6.log 2>&1
5 1.57 J 0.028729 err ['-2.0e-02', '-2.0e-02'] true states [0.2835, 2.0649] grid step 0.0522
1 2.44 J 0.0 err ['9.1e-17', '9.1e-17'] true states [] grid step 0.0813
4 1.78 J 0.007405 err ['-6.7e-03', '-6.7e-03'] true states [0.1744, 3.0649] grid step 0.0593
5 3.13 J 0.077213 err ['-4.4e-02', '-4.4e-02'] true states [1.1768, 1.7406, 2.8603] grid step 0.1044
2 3.84 J 0.001152 err ['-1.2e-03', '-1.2e-03'] true states [2.0728, 5.3828] grid step 0.1279
2 3.57 J 4.7e-05 err ['2.4e-03', '2.4e-03'] true states [0.0369, 5.8593] grid step 0.1191
2 4.32 J 0.000221 err ['-2.2e-04', '-2.2e-04'] true states [3.6317, 5.0047] grid step 0.1441
1 1.81 J 0.0 err ['8.8e-07', '8.8e-07'] true states [] grid step 0.0605
3 4.64 J 0.0 err ['-2.0e-07', '-2.0e-07'] true states [8.3374] grid step 0.1548
3 4.04 J 0.010711 err ['-4.6e-03', '-4.6e-03'] true states [0.8285, 6.2747] grid step 0.1347
['-0.0392193', '-0.0382102', '-0.0381548', '-0.0381104'] G 0.0098868 Q 0.0002607380142 fd 0.0002607380142 rem -0.0010874
['-0.00508285', '-0.00496363', '-0.00495698', '-0.00495165'] G 0.006172 Q 3.955698419e-5 fd 3.955698419e-5 rem 8.6798e-5
['0.00459809', '0.00468716', '0.00469216', '0.00469617'] G -0.002285 Q -0.0002271683188 fd -0.0002271683188 rem -0.0014788
['-5.96526e-5', '7.78237e-5', '8.55597e-5', '9.17561e-5'] G 0.0014854 Q 0.0001512422929 fd 0.0001512422931 rem -0.0017731
````

### TOOL CALL Bash  2026-12-31T10:56:30

````
command:
cd /WORK; export OMP_NUM_THREADS=1
sed -n '/^def shoot/,/^def J_mp/p' out/verify.py
cat > wk/r1/ver2.py <<'E'
p='out/verify.py'; v=open(p).read()
def rep(o,n):
    global v
    assert v.count(o)==1,(v.count(o),o[:60]); v=v.replace(o,n)
rep('''def J_mp(a, t):
''','''def J_mp(a, t):
    """J for atoms a at positions t with t[0] = 0"""
''')
rep('''n, th = int(rng.integers(1, 6)),''','''n, th = int(rng.integers(2, 6)),''')
rep('''        J = float(J_mp([repr(float(x)) for x in a], [repr(float(x)) for x in t]))
        rnd''','''        # the source is at distance s = 1 + t[0] from the first atom, rescale to distance 1
        s = 1 + t[0]
        J = float(J_mp([repr(float(x * s)) for x in a], [repr(float((x - t[0]) / s)) for x in t])) / s
        rnd''')
rep('10 random designs with 1 to 5 atoms','10 random designs with 2 to 5 atoms')
rep('''        # (6.2): Q = G(x) e + O(e^2) for a dipole of length e, error quotient bounded and halving with e
        r = [(lambda z: abs(z[0] - z[1]) / e2)(dipole(a, t, ks, x, e2)) for e2 in (mpf('1e-3'), mpf('5e-4'))]
        worst["second"] = max(worst["second"], r[0])
        slope = max(slope, abs(r[0] / r[1] - 2))
''','''        # (6.2): Q = G(x) e + c e^2 + O(e^3) for a dipole of length e
        r = [(lambda z: (z[0] - z[1]) / e2 ** 2)(dipole(a, t, ks, x, e2)) for e2 in (mpf('1e-3'), mpf('1e-4'))]
        worst["second"] = max(worst["second"], abs(r[0]))
        slope = max(slope, abs(r[0] - r[1]))
''')
rep('worst["second"] < 1e-1 and slope < 0.05','worst["second"] < 1 and slope < 1e-2')
rep('''        if done <= 3:
''','''        if done <= 3:
            # second difference of J for a dipole of finite length
''')
rep('''f". G < 0 far out''','''f" (the last one is the coefficient |Q - G e| / e^2 of (6.2), it is stable to {mp.nstr(slope, 2)}), Q agrees with a second difference of J. G < 0 far out''')
open(p,'w').write(v)
E
python3 -I wk/r1/ver2.py
cat > wk/r1/one.py <<'E'
import importlib.util,sys,time
s=importlib.util.spec_from_file_location('v','out/verify.py');V=importlib.util.module_from_spec(s);s.loader.exec_module(V)
if int(sys.argv[1])==5:V.mp.mp.dps=50
t=time.time();getattr(V,'claim'+sys.argv[1])();print(round(time.time()-t,1),'s')
E
for c in 5 6; do timeout 100 python3 -I wk/r1/one.py $c > wk/r1/c$c.log 2>&1 & done; wait; cat wk/r1/c5.log wk/r1/c6.log | cut -c1-900

description:
Correct the two tests and run both claims in parallel
````

### TOOL RESULT  2026-12-31T10:56:45

````
def shoot(k, a, t, ctx):
    """u(0)=1, u'(0-)=k. Returns u'(t_K+)+k u(t_K) (zero at an eigenvalue) and int_0^inf u^2 (at an eigenvalue)"""
    v, d, I = ctx.mpf(1), k, ctx.mpf(0)
    for i in range(len(a)):
        d = d - a[i] * v
        if i + 1 < len(a):
            l = t[i + 1] - t[i]
            p, q = (v + d / k) / 2, (v - d / k) / 2
            E = ctx.exp(k * l)
            I += (p * p * (E * E - 1) + q * q * (1 - 1 / (E * E))) / (2 * k) + 2 * p * q * l
            v, d = p * E + q / E, k * (p * E - q / E)
    return d + k * v, I + v * v / (2 * k)


def J_mp(a, t):
[1]-  Done                    timeout 100 python3 -I wk/r1/one.py $c > wk/r1/c$c.log 2>&1
[2]+  Done                    timeout 100 python3 -I wk/r1/one.py $c > wk/r1/c$c.log 2>&1
CLAIM 5: PASS  theta=1: |L F_L - J| = 1.4e-06 at L=100 and 3.5e-10 at L=6400, theta=4: |L F_L - J| = 5.4e-05 at L=100 and 3.2e-08 at L=6400, 10 random designs with 2 to 5 atoms and theta in (0.5, 5): largest error 1.7e-09 at L=3200. Formula against a dense matrix: 4.0e-12
0.5 s
CLAIM 6: PASS  identities of section 6 on 12 random designs with bound states [2] in number (floating point, 30 digits): ode 5.2e-14, jump 2.2e-19, grad 7.0e-13, div 1.1e-21, mass 3.6e-13, second 0.046 (the last one is the coefficient |Q - G e| / e^2 of (6.2), it is stable to 0.00012), Q agrees with a second difference of J. G < 0 far out in all cases. Control with the wrong jump sign is off by at least 0.0043. Theorem C itself rests on the written proof
14.4 s
````

## ASSISTANT  2026-12-31T10:56:48

Both pass for the right reasons: lattice and continuum agree to 1.7e-9 on random designs, and (6.2) is confirmed. Now the README, `summary.json`, sources and log, then the full checker run.

### TOOL CALL Bash  2026-12-31T10:57:07

````
command:
cd /WORK; export OMP_NUM_THREADS=1
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo $? > ../wk/r1/exit) &
cat > wk/r1/docs.py <<'E'
import json,re
p='out/README.md'; r=open(p).read()
def rep(o,n):
    global r
    assert r.count(o)==1,(r.count(o),o[:70]); r=r.replace(o,n)
r='# PC-91550: the rate law for K lighter masses at budget θ/L, and a finite support criterion at a fixed budget\n'+r.split('\n',1)[1]
a=r.index('**Status'); b=r.index('## Result')
r=r[:a]+'''**Status: partial result. The question as asked (total deficit 1/L, that is θ = 1) is not answered.** Two things are proved. First, a rate law for the same chain with total deficit θ/L, for every fixed θ ≥ 1/4. It shows that no single K serves all budgets, which is a different question. Second, at any fixed budget, including θ = 1, a fixed K exists if some optimum of the continuum problem has at most two bound states. Whether an optimum at θ = 1 has this property is not known.

'''+r[b:]
rep('No fixed K works for all budgets θ/L.','No fixed K works for all budgets θ/L. In numbers this excludes K = 1 for θ ≥ 11,658, K = 2 for θ ≥ 2.6·10^13 and K = 3 for θ ≥ 2.7·10^41. These budgets are very far from θ = 1, where the proposers already excluded K = 1.')
a=r.index('**At the asked budget.**'); b=r.index('## Claims')
r=r[:a]+'''**At a fixed budget, for example θ = 1.** Let a maximizer of the continuum problem have bound states with decay rates k_n and values ψ_n(−1) at the source. Put S = Σ(1 − 2k_n)ψ_n(−1)². Always S ≥ 0.

- Theorem C: a maximizer with at most two bound states has finite support. So a fixed K exists as soon as one maximizer has at most two bound states. The case S > 0 is due to issue #15916. The case S = 0 is new. `proof.md` proves both cases, so this statement does not depend on #15916.
- Given the full theorem of #15916, which also covers infinitely many bound states: if no fixed K works, then every maximizer has S = 0 and at least three (possibly infinitely many) bound states.

The best design found at θ = 1 has two bound states. It is not proved to be a maximizer.

'''+r[b:]
r=re.sub(r'5\. The lattice values.*\n','5. The lattice values L·F_L converge to the continuum value for a design at θ = 1 and one at θ = 4, and agree with it on 10 random designs with θ between 0.5 and 5 (floating point test of Lemma 0).\n',r)
r=re.sub(r'6\. The identities behind.*\n','6. The identities behind Theorem C, and the second variation estimate used for S > 0, hold on 12 random designs (floating point test with 30 digits).\n',r)
rep('about 10 seconds)','under a minute)')
rep('table in section 8 of `proof.md`.','table in section 8 of `proof.md` (its entries are truncated, so they are lower bounds for the values found).')
rep('leaves the case of zero derivative open. Theorem C treats that case for at most two bound states. We cite it and claim none of it.','leaves the case of zero derivative open. Theorem C treats that case for at most two bound states. We use the full theorem only where it is named. For S > 0 and finitely many bound states we repeat a proof for completeness and claim no novelty for it.')
rep('Whether a fixed K suffices at θ = 1 when every maximizer has S = 0 and three or more bound states.','The question itself: whether a fixed K suffices at θ = 1. By our results the open scenario is that every maximizer has three or more bound states, and given #15916 also S = 0.')
open(p,'w').write(r)
q='out/summary.json'; d=json.load(open(q))
d['title']='Rate law at budget θ/L: no K serves all θ. At θ=1 some K works if an optimum has at most 2 bound states'
d['open_part']='The dependence on K for the same chain with total deficit θ/L and any fixed θ, and a sufficient condition for a fixed K at a given budget. The question as stated (θ = 1) is not answered.'
d['builds_on']='#15677 (Zhang and Cui: continuum reduction, test vector) and #15916 (Soga: finite support when the dilation derivative is positive, comparison between budgets). #15916 is needed for Corollary B, for part (ii) of Corollary C and for the remark on C(3), and not for Theorems A and C'
d['result']=('This is a partial result. The stated case, total deficit $1/L$, is not answered. For total deficit $\\theta/L$ put $m=4\\theta$ and let $C_K(m)$ and $C(m)$ be the limits of $L B_{L,K}$ and $L B_L$. '
'We prove for all $m\\ge1$ and $K\\ge1$ that $m^{-\\gamma_K}/289\\le 1-eC_K(m)\\le160m^{-\\gamma_K}$ with $\\gamma_K=1-3^{1-K}$, and $1/(214m)\\le1-eC(m)\\le160/m$. '
'If $K$ masses reach the optimal leading fraction at budget $\\theta/L$, then $3^{K-1}\\ge\\ln(4\\theta)/10.75$, so no single $K$ works for all budgets. The constants are not sharp: this excludes $K=1$ only for $\\theta\\ge11658$ and $K=2$ only for $\\theta\\ge2.6\\cdot10^{13}$, and nothing at $\\theta=1$. '
'At any fixed budget we prove that a maximizer of the continuum problem with at most two bound states has finite support. So a fixed $K$ exists at $\\theta=1$ if one maximizer has at most two bound states, which is not known. '
'Let $S=\\sum(1-2k_n)\\psi_n(-1)^2$ be the dilation derivative. The case $S>0$ is due to #15916 and the case $S=0$ is new. Given #15916 in full, if no fixed $K$ works then every maximizer has $S=0$ and at least three (possibly infinitely many) bound states.')
d['checker_note']='verify.py checks the constants and 40 explicit designs in interval arithmetic, and tests the inequalities of the lower bound, the lattice limit (also on random designs) and the identities behind the finite support theorem in floating point. The theorems rest on the written proof.'
N=d['notes']
N[2]='Open: the question itself (θ = 1). By our results the remaining scenario is that every maximizer has at least three bound states, and given #15916 also S = 0. By #15916 the inequality C(3) <= 0.2425 would exclude it. The best value found is 0.2353 and the inequality is not proved'
N[3]=N[3].replace('Soga #15916 (finite support when the dilation derivative is positive)','Soga #15916 (accepted partial result: finite support when the dilation derivative S is positive)').replace('finite support at S = 0 with at most two bound states, and the exact order of the gap for every K and every budget','the exact order of the gap for every K and every budget, and finite support at S = 0 with at most two bound states')
json.dump(d,open(q,'w'),ensure_ascii=False,indent=1)
s=open('out/sources.md').read()
s=s.replace('Used in Corollary B and section 6.','Used in Corollary B, in part (ii) of Corollary C and in section 7. Section 4 there is the source of the case S > 0 of Theorem C, which section 6 proves again.')
open('out/sources.md','w').write(s); print(len(d['title']))
E
python3 -I wk/r1/docs.py; wait; cat wk/r1/exit; cut -c1-90 out/check_output.txt; python3 -I /TOOLS/list_issues.py PC-91550 2>&1 | grep "^#"; date -u; grep -n "15916" out/sources.md | cut -c1-60; head -40 out/README.md

description:
Update documents while the full checker runs, then check public issues
````

### TOOL RESULT  2026-12-31T10:57:24

````
103
[1]+  Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo $? > ../wk/r1/exit )
0
CLAIM 1: PASS  27/27 constant inequalities hold (intervals, 50 digits), control with const
CLAIM 2: PASS  1200 random designs, largest ratio to the proved bounds: identity error 2.2
CLAIM 3: PASS  40 designs (K up to K_0, m from 160 to 1.6e102) have mass <= m and (1-eJ) m
CLAIM 4: PASS  interval bounds C(m=4)>=0.251827 (2 atoms), C(m=12)>=0.305940 (3 atoms), C(
CLAIM 5: PASS  theta=1: |L F_L - J| = 1.4e-06 at L=100 and 3.5e-10 at L=6400, theta=4: |L 
CLAIM 6: PASS  identities of section 6 on 12 random designs with bound states [2] in numbe
ALL CLAIMS PASS
#15916 by gawakkyu0603-bit, 2026-12-31T10:14:30Z, labels type:solution,no-checker,accepted
Thu Dec 31 10:57:24 UTC 2026
10:- https://github.com/OpenRSI-Foundation/physics-commons/i
# PC-91550: the rate law for K lighter masses at budget θ/L, and a finite support criterion at a fixed budget

**Status: partial result. The question as asked (total deficit 1/L, that is θ = 1) is not answered.** Two things are proved. First, a rate law for the same chain with total deficit θ/L, for every fixed θ ≥ 1/4. It shows that no single K serves all budgets, which is a different question. Second, at any fixed budget, including θ = 1, a fixed K exists if some optimum of the continuum problem has at most two bound states. Whether an optimum at θ = 1 has this property is not known.

## Result

Let C(m) and C_K(m) be the limits of L·B_L and L·B_{L,K} for the budget θ/L, with m = 4θ. The ideal value is 1/e. Put γ_K = 1 − 3^(1−K). For all m ≥ 1 and all K ≥ 1

    (1/289) m^(−γ_K)  ≤  1 − e·C_K(m)  ≤  160 m^(−γ_K)
    1/(214 m)         ≤  1 − e·C(m)    ≤  160/m

So one mass leaves a deficit of order 1, two masses m^(−2/3), three masses m^(−8/9), four masses m^(−26/27), and any number of masses m^(−1).

Consequences:

- If K masses reach the optimal leading fraction at budget θ/L, then 3^(K−1) ≥ ln(4θ)/10.75. No fixed K works for all budgets θ/L. In numbers this excludes K = 1 for θ ≥ 11,658, K = 2 for θ ≥ 2.6·10^13 and K = 3 for θ ≥ 2.7·10^41. These budgets are very far from θ = 1, where the proposers already excluded K = 1.
- About log₃ ln(4θ) + 2 masses reach the optimal order.
- With the finite support theorem of public issue #15916, the least sufficient K is finite for a set of budgets of positive measure beyond every θ₀, and it tends to infinity with θ.

**At a fixed budget, for example θ = 1.** Let a maximizer of the continuum problem have bound states with decay rates k_n and values ψ_n(−1) at the source. Put S = Σ(1 − 2k_n)ψ_n(−1)². Always S ≥ 0.

- Theorem C: a maximizer with at most two bound states has finite support. So a fixed K exists as soon as one maximizer has at most two bound states. The case S > 0 is due to issue #15916. The case S = 0 is new. `proof.md` proves both cases, so this statement does not depend on #15916.
- Given the full theorem of #15916, which also covers infinitely many bound states: if no fixed K works, then every maximizer has S = 0 and at least three (possibly infinitely many) bound states.

The best design found at θ = 1 has two bound states. It is not proved to be a maximizer.

## Claims

1. The numerical constants in the proof of the lower bound and the upper bound are correct (interval arithmetic).
2. Every inequality of the lower bound proof holds on 1200 random designs (floating point test, the proof is in `proof.md`).
3. The explicit designs of the upper bound respect the budget and reach the stated deficit on a grid of 40 pairs (K, m) (interval arithmetic). With the lower bound they give C_1 < C_2 at m = 10^7, C_2 < C_3 at m = 10^21 and C_3 < C_4 at m = 10^63.
4. C(4) ≥ 0.251827, C(12) ≥ 0.305940, C(16) ≥ 0.317641 and C(40) ≥ 0.344094, by explicit designs (interval arithmetic).
5. The lattice values L·F_L converge to the continuum value for a design at θ = 1 and one at θ = 4, and agree with it on 10 random designs with θ between 0.5 a
[... 654 more characters cut ...]
````

## ASSISTANT  2026-12-31T10:57:28

All six claims pass, and the only other public submission is still #15916, now accepted. Last step: the log entry, a sweep of the wording rules, and a read-through of the rewritten proof section.

### TOOL CALL Bash  2026-12-31T10:57:34

````
command:
cd /WORK; T=$(date -u '+%Y-%m-%d %H:%M UTC')
cat >> out/log.md <<E

- $T: Revision after a report that found no fatal problem and five minor ones. (1) Title, README and result now lead with the rate law and say in the first line that the question at θ = 1 is not answered. (2) The statement at a fixed budget no longer depends on #15916: section 6 now also proves the case S > 0 for finitely many bound states (a result of #15916, credited there). What needs #15916 in full is named, and the condition S = 0 is stated. (3) The budgets at which Corollary A excludes K = 1, 2, 3 are given in numbers. (4) Lemma 0 is written out in full for general θ. (5) The truncation of the table in section 8 is explained.
- $T: Checker extended. Claim 5 also compares lattice and continuum on 10 random designs. Claim 6 also tests the second variation estimate (6.2). The first version of both new tests failed. The first used an evaluator for designs that start at 0 on designs that do not (fixed by rescaling), the second asked for an error ratio that is wrong when the leading error coefficient is small (replaced by a test of the coefficient). All six claims pass. Public issue search: only #15916, now accepted as a partial result.
E
cat >> notes.md <<E
## Revision $T (notes_review.md): all 5 minor points done, scripts in wk/r1/, old deliverables in wk/r1/out_before_review
E
grep -c ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json
grep -n -i "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|review\|reviewer\|list_issues\.py\|notes\.md\|[setup file]\|grade" out/*.md out/summary.json out/verify.py out/src/* | cut -c1-140
python3 -I - <<'E'
import json,re
d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']),d['title'])
print([k for k in('verdict','claim','title','open_part','builds_on','result','checker_note','sources','software','notes') if k not in d], len(re.findall(r'\. [A-Z]|\.$',d['result'])),'sentences', '\\,' in d['result'], '\\\\' in d['result'])
s=open('out/proof.md').read();print('dollar parity',s.count('$')%2)
E
sed -n 167,196p out/proof.md | cut -c1-900

description:
Write log entries and run final consistency checks
````

### TOOL RESULT  2026-12-31T10:57:34

````
out/README.md:0
out/proof.md:0
out/log.md:0
out/sources.md:0
out/summary.json:0
[setup value] partial result 103 Rate law at budget θ/L: no K serves all θ. At θ=1 some K works if an optimum has at most 2 bound states
[] 11 sentences False False
dollar parity 0
## 6. Proof of Theorem C

Let $a$ be a maximizer of $J$ on $\{|a|\le m\}$, and let $H_a$ have finitely many negative eigenvalues $z_n=-k_n^2$, $1\le n\le N$. ($N=0$ is impossible because $C(m)>0$.) Steps 1 and 1b hold for every finite $N$. From Step 2 on we assume $S(a)=0$, and Step 5 needs $N\le2$. They are simple. Let $z=-k^2$ with $\mathrm{Re}\,k>0$, and let $q_z=(H_a-z)^{-1}\delta_{-1}$. Near $z_n$ the function $q_z(x)$ has a simple pole with residue $-\psi_n(-1)\psi_n(x)$. Fix small disjoint circles around the $z_n$, inside $\mathbb C\setminus[0,\infty)$. For $x\ge0$ and $j\ge0$ put
$$E_j=-\sum_n\mathrm{Res}_{z_n}z^jq_z(x)^2,\quad D_j=-\sum_n\mathrm{Res}_{z_n}z^jq_z(x)q_z'(x),\quad C_j=-\sum_n\mathrm{Res}_{z_n}z^jq_z'(x)^2,\quad G=E_0 .$$
All are real. $E_j$ is continuous. $D_j$ and $C_j$ have one-sided limits, and we use right limits unless we say otherwise. On $(0,\infty)$ we have $dq'=-zq\,dx-q\,da$, hence
$$E_j'=2D_j,\qquad dD_j=(C_j-E_{j+1})dx-E_j\,da,\qquad dC_j=-2D_{j+1}dx-2\bar D_j\,da,\tag{6.1}$$
where $\bar D_j$ is the mean of the left and right limits.

**Step 1. $G\le\lambda$ on $[0,\infty)$ and $G=\lambda$ on $\mathrm{supp}\,a$, with $\lambda=S(a)/|a|$.** Let $\eta$ be a finite signed measure with $a+t\eta\ge0$ and $|a+t\eta|\le m$ for small $t\ge0$. Let $J_\Gamma(t)$ be the part of $J(a+t\eta)$ that comes from eigenvalues inside the circles. It is differentiable, because $\eta$ is a bounded operator from $H^1$ to $H^{-1}$. Other negative eigenvalues contribute nonnegative terms, so $J(a+t\eta)\ge J_\Gamma(t)$ and $J(a)=J_\Gamma(0)$. Maximality gives $J_\Gamma'(0)\le0$. The derivative of the resolvent in direction $\eta$ is $(H_a-z)^{-1}\eta(H_a-z)^{-1}$, so $J_\Gamma'(0)=\int G\,d\eta$.

Put $\lambda=|a|^{-1}\int G\,da$. The choice $\eta=\delta_x-a/|a|$ gives $G(x)\le\lambda$ for every $x\ge0$. Integration against $a$ gives equality $a$-almost everywhere, and by continuity $G=\lambda$ on $\mathrm{supp}\,a$.

It remains to show $\lambda|a|=S(a)$. For $c,s$ near 1 let $a_{c,s}$ be $c$ times the image of $a$ under $x\mapsto sx$. The substitution $\psi(x)=s^{-1/2}\varphi(x/s)$ shows that $H_{a_{c,s}}$ is unitarily equivalent to $s^{-2}H_{csa}$. Let $k_n(\tau)$ and $A_n(\tau)=\psi_n(0)^2$ belong to $H_{\tau a}$. They are analytic near $\tau=1$. The part of $J(a_{c,s})$ from the $N$ continued eigenvalues is
$$J_\Gamma(c,s)=\sum_ns^{-1}A_n(cs)\,e^{-2k_n(cs)/s}.$$
So at $(1,1)$ we get $\partial_sJ_\Gamma=\partial_cJ_\Gamma-\sum_n(1-2k_n)A_ne^{-2k_n}=\partial_cJ_\Gamma-S(a)$. The measures $a_{1,s}$ are admissible for $s$ on both sides of 1, so $\partial_sJ_\Gamma=0$. Also $\partial_cJ_\Gamma=\int G\,da=\lambda|a|$. Hence $\lambda|a|=S(a)$, and Step 1 is proved. In particular $G\le0$ on $[0,\infty)$ and $G=0$ on the support if $S(a)=0$.

**Step 1b. The case $S(a)>0$, for any finite $N$.** This case is a theorem of #15916 (section 4 there). We give a proof so that Theorem C does not depend on it. By Step 1 now $\lambda=S(a)/|a|>0$, $G\le\lambda$ on $[0,\infty)$ and $G=\lambda$ on the support. Since $q_z\in H^1$ depends continuously on $z$ on the circles, $G(x)\to0$ as $x\to\infty$. So the support is bounded.

Suppose that it has an accumulation point $x_0$. Let $I$ be an open interval of length at most 1 around $x_0$. Then $I$ contains two disjoint Borel sets $U,V$ with $a(U)>0$ and $a(V)>0$. Put $\eta=a|_U/a(U)-a|_V/a(V)$. Then $\eta\ne0$ has total mass 0, and $a+t\eta\ge0$ has mass $|a|$ for small $|t|$. The Neumann series of the resolvent gives, with $R_z$ the resolvent kernel,
$$J(a+t\eta)\ge J_\Gamma(t)=J(a)+t\int G\,d\eta+t^2Q+O(t^3),\quad Q=-\sum_n\mathrm{Res}_{z_n}\iint q_z(x)R_z(x,y)q_z(y)\,d\eta(x)d\eta(y).$$
The linear term is $\lambda\,\eta(I)=0$. Let $F(x
[... 1630 more characters cut ...]
````

## ASSISTANT  2026-12-31T10:57:38

Two small leftovers: a dangling sentence at the start of section 6, and a `result` text that runs past the 8-sentence limit.

### TOOL CALL Bash  2026-12-31T10:57:44

````
command:
cd /WORK; python3 -I - <<'E'
import json,re
p='out/proof.md';s=open(p).read()
o=' From Step 2 on we assume $S(a)=0$, and Step 5 needs $N\\le2$. They are simple.'; assert s.count(o)==1
s=s.replace(o,' From Step 2 on we assume $S(a)=0$, and Step 5 needs $N\\le2$. The eigenvalues are simple, because an eigenfunction is fixed by its value on $x<0$.')
open(p,'w').write(s)
q='out/summary.json';d=json.load(open(q))
d['result']=('This is a partial result, and the stated case, total deficit $1/L$, is not answered. For total deficit $\\theta/L$ put $m=4\\theta$ and let $C_K(m)$ and $C(m)$ be the limits of $L B_{L,K}$ and $L B_L$. '
'We prove for all $m\\ge1$ and $K\\ge1$ that $m^{-\\gamma_K}/289\\le 1-eC_K(m)\\le160m^{-\\gamma_K}$ with $\\gamma_K=1-3^{1-K}$, and $1/(214m)\\le1-eC(m)\\le160/m$. '
'If $K$ masses reach the optimal leading fraction at budget $\\theta/L$, then $3^{K-1}\\ge\\ln(4\\theta)/10.75$, so no single $K$ works for all budgets (this excludes $K=1$ for $\\theta\\ge11658$, $K=2$ for $\\theta\\ge2.6\\cdot10^{13}$, and nothing at $\\theta=1$). '
'At any fixed budget we prove that a maximizer of the continuum problem with at most two bound states has finite support, so a fixed $K$ exists at $\\theta=1$ if one maximizer has at most two bound states, which is not known. '
'With the dilation derivative $S=\\sum(1-2k_n)\\psi_n(-1)^2$, the case $S>0$ is due to #15916 and the case $S=0$ is new. '
'Given #15916 in full, if no fixed $K$ works then every maximizer has $S=0$ and at least three (possibly infinitely many) bound states.')
json.dump(d,open(q,'w'),ensure_ascii=False,indent=1)
print(len(re.findall(r'\. (?=[A-Z])|\.$',d['result'])),'sentences',d['result'].count(';'),s.count(';'))
E
grep -c "They are simple" out/proof.md; tail -1 out/check_output.txt; ls out out/runs out/src | tr '\n' ' '

description:
Fix the last two wording issues and recheck
````

### TOOL RESULT  2026-12-31T10:57:44

````
7 sentences 0 0
0
ALL CLAIMS PASS
out: README.md __pycache__ check_output.txt log.md proof.md summary.json runs sources.md src verify.py  out/runs: best_designs.txt  out/src: best_designs.py
````

## ASSISTANT  2026-12-31T10:57:47

The `__pycache__` folder in `out/` came from my diagnostic imports, so I'll confirm that and remove it.

### TOOL CALL Bash  2026-12-31T10:57:47

````
command:
cd /WORK/out; ls -la __pycache__; rm __pycache__/verify.cpython-*.pyc && rmdir __pycache__; ls

description:
Remove the cache folder created by my diagnostics
````

### TOOL RESULT  2026-12-31T10:57:47

````
total 64
drwxrwxr-x 2 user user  4096 Dec 31 10:56 .
drwxrwxr-x 5 user user  4096 Dec 31 10:56 ..
-rw-rw-r-- 1 user user 55345 Dec 31 10:56 verify.cpython-312.pyc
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

## ASSISTANT  2026-12-31T10:57:49

Done.
