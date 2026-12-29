# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91316. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T14:13:38 to 2026-12-28T14:44:15.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T14:13:38

[Instruction text removed. It starts the work on PC-91316 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T14:13:41

````
command:
cd /WORK/PC-9012129; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-9012129 | head -30
````

### TOOL CALL Bash  2026-12-28T14:13:42

````
command:
cd /WORK/PC-9012129; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-28T14:13:42

````
Mon Dec 28 14:13:42 UTC 2026
.:
total 132
drwxrwxr-x    7 user user  4096 Dec 28 14:13 .
drwxrwxr-x 1134 user user 40960 Dec 28 14:12 ..
-rw-rw-r--    1 user user  4975 Dec 28 14:04 notes_statement.md
-rw-rw-r--    1 user user  9196 Dec 28 14:08 code_search.md
drwxrwxr-x    7 user user  4096 Dec 28 14:12 dl
drwxrwxr-x    2 user user  4096 Dec 28 13:58 input
drwxrwxr-x    2 user user  4096 Dec 28 14:04 out
-rw-rw-r--    1 user user  3701 Dec 28 14:04 notes_plan.md
-rw-rw-r--    1 user user  5409 Dec 28 14:13 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 28 14:11 probe
drwxrwxr-x    2 user user  4096 Dec 28 14:12 runs

input:
total 44
drwxrwxr-x 2 user user 4096 Dec 28 13:58 .
drwxrwxr-x 7 user user 4096 Dec 28 14:13 ..
-rw-rw-r-- 1 user user    2 Dec 28 13:58 accepted_results.json
-rw-rw-r-- 1 user user 6572 Dec 28 13:58 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 13:58 proposal_comments.md
-rw-rw-r-- 1 user user 9804 Dec 28 13:58 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 13:58 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 13:58 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 14:04 .
drwxrwxr-x 7 user user 4096 Dec 28 14:13 ..
-rw-rw-r-- 1 user user  953 Dec 28 14:13 log.md
-rw-rw-r-- 1 user user 2041 Dec 28 14:13 sources.md
   53   620  3701 notes_plan.md
   59   838  4975 notes_statement.md
   43   848  5409 notes_literature.md
  155  2306 14085 total
[setup line removed]

## Main target
Theorem (computer-assisted). For the 16 SIC vectors v_k in C^4 of the proposal, every unit psi has
H(psi) = -sum p_k ln p_k >= 2.3795273174 nats, with p_k = |<v_k|psi>|^2/(4(5+sqrt5)).
With the known state psi_* this gives 0.39306140 <= W, and W <= ln16 - 2.3795273174 (0.56706 bits).

## What counts as settled
A rigorous cover of the whole pure state space (outward rounding, published code), including a local argument
around the 48 known minimisers. The proposal accepts exactly this form. A state with smaller H would also settle it.

## Routes
A. Branch and bound with a second-order minorant (best route, zero open steps after the probe).
 1. Symmetry reduction to the chart y=(1,c1,c2,c3), |c_j|<=1, Re c1>=0, Im c1>=0, Re c2>=0. Routine, finite check.
 2. On a ball around psi0, -|z|^2 ln|z|^2 has an explicit lower Hessian bound. This bounds H below by a quadratic form. Routine calculus.
 3. Minimum of the quadratic on the ball by a multiplier and a positive-semidefinite check. Known (weak duality, S-lemma).
 4. The same bound at psi_* covers a ball of radius 0.015, although the slack is only 3.1e-11. Tested in floating point.
 5. Cells cover the rest. Tested in floating point, it terminates.
 6. Rigorous rounding for steps 2 to 5. Routine, still to do.
B. Interpolation: a_k + b_k p + c p^2 <= -p ln p with a common c, since sum p^2 = 1/10, then a smallest eigenvalue,
   branching on intervals of p_k. Steps known or routine. Convergence near the minimisers open. Not tested.
C. Exact polynomial minorant plus sum of squares, as in dimensions 3 and 8. Existence of a tight certificate open. Not tested.

## Probe
- 400 local minimisations gave the four values of the proposal (2.379527, 2.401857, 2.402066, 2.414210). No counterexample.
- Hessian at psi_* has smallest eigenvalue 0.268.
- Route A in double precision closes the whole reduced domain: 681,143 cells tested, 337,691 accepted by the bound, 494 inside
  the local ba
[... 1697 more characters cut ...]
````

### TOOL RESULT  2026-12-28T14:13:42

````
# Brief: PC-9012129 (proposal issue 12129)

## Exact statement
x = sqrt(2+sqrt5), N = 5+sqrt5. The 16 vectors v_k in C^4:
(x,1,1,1) (x,1,-1,-1) (x,-1,1,-1) (x,-1,-1,1)
(i,x,1,-i) (i,x,-1,i) (-i,x,1,i) (-i,x,-1,-i)
(i,i,x,-1) (i,-i,x,1) (-i,i,x,1) (-i,-i,x,-1)
(i,1,-i,x) (i,-1,i,x) (-i,1,i,x) (-i,-1,-i,x)
p_k(psi) = |<v_k|psi>|^2/(4N), sum p_k = 1. H = -sum p_k ln p_k.
"Does every unit vector psi in C^4 satisfy H(psi) >= 2.3795273174 nats? Prove it, or give a state with smaller entropy."
Informational power W = ln16 - min H. Accepted proof forms include "a rigorous branch-and-bound over the six real parameters
of a pure state, with outward rounding and published code". Real vectors only, or a weaker bound on W, do not settle it.

## The bar
- psi_* prop. to (60207792, 39006652, -65044214, 24955025), H = 2.37952731743..., slack over the threshold 3.1e-11 (proposal, "Best known result").
- W < ln(8/5) (proposal). Numerical minimum 3.433 bits, unproved (arXiv:1402.0602, cache lines 809 to 826).
- No dimension 4 proof found in four searches. The proposer's directory listing shows only proposal files.

## Method that closes in floating point (probe/ball2.py, probe/bnb.py)
Put z_k = <v_k|psi>/sqrt(4N), p_k = |z_k|^2, sum |z_k|^2 = |psi|^2, and each functional has norm 1/2.
F(z) = -|z|^2 ln|z|^2 on R^2. With rho=|z|: gradient (-4 rho ln rho - 2 rho) radial.
Hessian = (-4 ln rho - 6) I + 4 n n^T, n the tangential unit vector.
1. Fix unit psi0 and choose the phase of psi with <psi0|psi> real and >= 0. delta = psi - psi0, |delta| <= R = 2 sin(theta/2),
   theta the angle between the rays. Then |dz_k| <= e = R/2, and delta_0 = Re<psi0|delta> = -|delta|^2/2 exactly.
2. Taylor with integral remainder, weight 2(1-s), a=|z_k(psi0)|, t=e/a:
   ln|z(s)| <= ln a + ln(1+s t). Its average is ln a + J(t), J(t) = [(1+t)^2 ln(1+t) - t(1+3t/2)]/t^2.
   n n^T >= n0 n0^T - sin(phi) I with sin(phi) <= s t, average t/3. Used when t<1. Otherwise drop n n^T >= 0.
   So the remainder is >= (1/2)[(-4(ln a+J)-6-4t/3)|dz|^2 + 4 (tangential dz)^2] for t<1, and
   (1/2)(-4(ln a+J)-6)|dz|^2 for t>=1. At a=0 use ln e in place of ln(a+s e) (or the exact average ln e - 3/2).
3. Sum over k: H >= H0 + g.delta + (1/2) delta^T A delta. Replace g_0 delta_0 by -g_0|delta|^2/2 (A -> A - g_0 I).
4. Since |delta_0| <= R|delta|/2, add K(delta_0^2 - R^2|delta|^2/4) <= 0, with K = 1/R. ESSENTIAL: without it the ball at psi_* fails.
5. Minimise over |delta| <= R by weak duality: any mu >= 0 with A+mu I > 0 gives
   H >= H0 - (1/2) g^T (A+mu I)^{-1} g - mu R^2/2. Any float mu is a valid certificate once checked rigorously.
6. Cells: y=(1,c1,c2,c3), boxes in R^6. For box centre c and point c': sin(theta) <= |c-c'|/|y'| (wedge identity),
   |y'| >= minimum norm over the box. Bisect the longest side. Discard boxes with some |c_j|>1 throughout.
7. Accept a cell when the bound at its centre is >= threshold, or when angle(centre, psi_*-orbit) + theta <= 2 arcsin(0.015/2).
Domain reduction: the 96 monomial symmetries (permutation, phases in {1,i,-1,-i}, optional conjugation) move any coordinate
to position 0. diag(1,-1,1,-1), diag(1,1,-1,-1) and conjugation give Re c1>=0, Re c2>=0, Im c1>=0.

## Results so far (all double precision, not rigorous)
- `runs/bnb.log`: 681,143 cells tested, 0 remaining, 13 s on one core in numpy.
- Ball at psi_*: bound - threshold = 3.1e-11 for R <= 0.015, negative at R = 0.02 (`probe/loc.py`).
- `probe/check.py`: J formula agrees with quadrature. Bound never violated from 240 near-zero states.
- Raised thresholds 2.3796 and 2.385 do not close in 25 s, as they should not (time-limited runs).
- Local minima 2.379527, 2.401857, 2.402066, 2.414210. Hessian at psi_*: 0.268, 0.563, 1.86, 2.07, 2.83, 4.34.

## What is left
1. Write the proof of steps 1 to 7 cleanly.
2. Rigorous code, for example C++ with interval arithmetic. Work with delta in R^8 and a further multiplier for (Im<psi0|delta>)^2,
   which removes the need for an orthonormal basis. Check positive def
[... 6392 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T14:13:44

````
command:
cd /WORK/PC-9012129; cat input/proposal_issue.md; cat input/proposal_comments.md; cat out/log.md out/sources.md; ls -la probe runs dl; wc -l probe/*.py
````

### TOOL RESULT  2026-12-28T14:13:44

````
# [New problem] Is 0.567 bits the most information a four-dimensional SIC measurement can reveal?

### Field

Quantum measurement — informational power of symmetric informationally complete (SIC) measurements.

### Statement

Let $x=\sqrt{2+\sqrt5}$ and $`\mathcal N=5+\sqrt5`$. Take these 16 vectors in $\mathbb C^4$:

```math
\begin{array}{llll}
(x,1,1,1) & (x,1,-1,-1) & (x,-1,1,-1) & (x,-1,-1,1)\\
(i,x,1,-i) & (i,x,-1,i) & (-i,x,1,i) & (-i,x,-1,-i)\\
(i,i,x,-1) & (i,-i,x,1) & (-i,i,x,1) & (-i,-i,x,-1)\\
(i,1,-i,x) & (i,-1,i,x) & (-i,1,i,x) & (-i,-1,-i,x)
\end{array}
```

Call them $`v_1,\dots,v_{16}`$. The normalized states $`v_k/\sqrt{\mathcal N}`$ have pairwise overlaps $\frac15$. They form a SIC measurement with outcome probabilities

```math
p_k(\psi)=\frac{|\langle v_k|\psi\rangle|^2}{4\thinspace\mathcal N},\qquad \sum_{k=1}^{16}p_k(\psi)=1 .
```

Let $`H(\psi)=-\sum_kp_k(\psi)\ln p_k(\psi)`$ be the Shannon entropy of the outcomes.

**Does every unit vector $\psi\in\mathbb C^4$ satisfy**

```math
H(\psi)\ \ge\ 2.3795273174\ \text{nats}\thinspace ?
```

Prove it, or give a state with smaller entropy.

**Meaning.** The *informational power* $W$ of a measurement is the largest mutual information between an input ensemble and the outcomes. The maximum is over all ensembles. For this SIC,

```math
W=\ln16-\min_\psi H(\psi).
```

This holds because a $`\mathbb Z_4\times\mathbb Z_4`$ symmetry acts transitively on the 16 outcomes. The orbit of a minimizing state has average $I/4$, so all outcomes are then equally likely.

The number $2.3795273174$ is the best known entropy, rounded down in the tenth decimal. A "yes" fixes $W=0.39306140\ldots$ nats $=0.56706\ldots$ bits, to within $10^{-10}$ nats. A "no" shows that the SIC reveals more.

### Best known result

```math
0.3930614048\ \le\ W\ <\ \ln\tfrac85=0.4700036\ldots\ \text{nats}.
```

**Lower bound.** Take the real vector

```math
\psi_*\propto(60207792,\ 39006652,\ -65044214,\ 24955025).
```

Its entropy is $`2.37952731743\ldots`$ nats. The verifier certifies this with rational interval arithmetic.

**Agreement with the literature.** Dall'Arno, Buscemi and Ozawa [1] (2014) searched numerically over input states for the 16 $`\mathbb Z_4\times\mathbb Z_4`$ covariant SICs in dimension 4. They used more than 1000 starting states. For each SIC they found a minimum of about 3.433 bits. The state $`\psi_*`$ has 3.43293 bits. They give no proof that this is the global minimum.

**Upper bound.** For every SIC in dimension $d$ and every pure state, $`\sum_kp_k^2=\frac{2}{d(d+1)}`$. This gives $H\ge\ln\frac{d(d+1)}2$ and $W\le\ln\frac{2d}{d+1}$ [1,2]. Equality needs $\frac{d(d-1)}2$ outcomes of probability zero.

**Strict inequality here (elementary, checked exactly for this proposal).** Equality in $d=4$ would need six zero outcomes. But any four of the 16 vectors are linearly independent. So at most three outcomes can have probability zero, and $`W<\ln\frac85`$.

**Solved dimensions.** The bound $\ln\frac{d(d+1)}2$ is reached in dimension 2, by the covariant SICs in dimension 3 [1,3], and by the Hoggar SIC in dimension 8 [2]. In dimension 4 it is not reached, so a new argument is needed.

**New numerical evidence (not a proof).** I ran 54,206 local minimizations from random complex starts. They ended at four entropy values:

| Local minimum (nats) | Share of runs |
| --- | --- |
| 2.3795273 | 90.6 % |
| 2.4018566 | 3.5 % |
| 2.4020655 | 3.9 % |
| 2.4142098 | 2.0 % |

At the lowest value I found 48 distinct states. They match one orbit of the 96 unitary and antiunitary symmetries of the SIC. Each is fixed by an antiunitary symmetry. The Hessian at $`\psi_*`$ is positive in all six directions.

### Why it matters

SIC measurements are a standard tool for state tomography. The informational power says how much classical information one use of the measurement can extract. It also fixes the best input ensemble for that task.

The published upper bound is exact in dimensions 2, 3 and 8. Di
[... 14084 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T14:13:45

````
command:
cd /WORK/PC-9012129; cat probe/ball2.py probe/bnb.py probe/loc.py | head -330; python3 -I -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; gcc --version | head -1
````

### TOOL RESULT  2026-12-28T14:13:46

````
import sys;sys.path.insert(0,sys.argv[1])
from sic import *
# z_k = <v_k|psi>/sqrt(4N), p=|z|^2, F(z)=-|z|^2 ln|z|^2. Second-order minorant on |psi-psi0|<=R (real 8-vectors).
W=V.conj()/np.sqrt(4*N)           # z=W psi
THR=2.3795273174
KF=(1.0,4.0)
def bound(psi,R):
    out=None
    for kf in KF:
        b,H0=bound1(psi,R,kf/R); out=b if out is None else np.maximum(out,b)
    return out,H0
def bound1(psi,R,K):
    """certified-style (float) lower bound of H on ball |delta|<=R, gauge Im<psi0|delta>=0. psi (n,4), R (n,)"""
    n=len(psi);psi=psi/np.linalg.norm(psi,axis=1)[:,None]
    # orthonormal basis: psi, then complex complement
    X=np.concatenate([psi[:,:,None],np.random.default_rng(1).normal(size=(n,4,3))+0j],2)
    Q=np.linalg.qr(X)[0]; Q[:,:,0]=psi
    B=np.concatenate([Q,1j*Q[:,:,1:]],2)       # n,4,7   delta=B d
    z0=psi@W.T; a=np.abs(z0); e=R[:,None]/2    # |dz_k|<=R/2
    L=np.einsum('ka,nab->nkb',W,B)             # dz_k = L d (complex)
    ph=np.conj(z0)/np.maximum(a,1e-300); L=L*ph[:,:,None]  # rotate so z0 real positive: radial=Re, tangential=Im
    Lr,Li=L.real,L.imag
    la=np.log(np.maximum(a,1e-300))
    H0=(-2*a*a*la).sum(1); gz=-4*a*la-2*a      # dF/dradial
    g=np.einsum('nk,nkb->nb',gz,Lr)
    # Hess = (-4 ln rho-6) I + 4 n n^T ; averaged over path with weight 2(1-t)
    t=e/np.maximum(a,1e-300)
    # int_0^1 2(1-s) ln(1+s t) ds , exact
    J=np.where(t<1e-3,t/3,((1+t)**2*np.log1p(t)-t*(1+1.5*t))/np.maximum(t*t,1e-300))
    base=-4*(la+J)-6
    # nn^T >= n0n0^T - sin(phi) I, sin<=s*t ; averaged: t/3 (if t<1).  Alternative: drop it (0)
    use=t/3<0.5
    ti=np.where((t<1)&use,4.0,0.0); ba=base-np.where((t<1)&use,4*t/3,0)
    A=np.einsum('nk,nkb,nkc->nbc',ba,Lr,Lr)+np.einsum('nk,nkb,nkc->nbc',ba+ti,Li,Li)
    g0=g[:,0].copy(); g[:,0]=0; A-=g0[:,None,None]*np.eye(7)
    A[:,0,0]+=2*K; A-=(K*R*R/2)[:,None,None]*np.eye(7)
    lam,U=np.linalg.eigh(A); c=np.einsum('nab,na->nb',U,g)**2
    lo=np.maximum(0,-lam[:,0])+1e-12; hi=lo+np.sqrt(c.sum(1))/R+1e-9
    for _ in range(50):
        m=(lo+hi)/2; big=(c/(lam+m[:,None])**2).sum(1)>R*R
        lo=np.where(big,m,lo);hi=np.where(big,hi,m)
    m=hi
    return H0-0.5*(c/(lam+m[:,None])).sum(1)-0.5*m*R*R, H0
def maxR(psi):
    n=len(psi);lo=np.full(n,1e-4);hi=np.full(n,1.0)
    for _ in range(18):
        m=np.sqrt(lo*hi);ok=bound(psi,m)[0]>=THR;lo=np.where(ok,m,lo);hi=np.where(ok,hi,m)
    return lo
if __name__=='__main__':
    rng=np.random.default_rng(5)
    # validity test of the minorant
    psi=rng.normal(size=(300,4))+1j*rng.normal(size=(300,4));psi/=np.linalg.norm(psi,axis=1)[:,None]
    for R in (.03,.1,.3):
        b,H0=bound(psi,np.full(300,R));worst=9
        for j in range(300):
            w=rng.normal(size=(200,4))+1j*rng.normal(size=(200,4));w-=(w@psi[j].conj())[:,None]*psi[j]
            w/=np.linalg.norm(w,axis=1)[:,None];th=2*np.arcsin(R/2)
            y=np.cos(th)*psi[j]+np.sin(th)*w;q=np.abs(y@W.T)**2
            worst=min(worst,(-(q*np.log(q)).sum(1)).min()-b[j])
        print('R',R,'min(sampled H - bound)',worst,'mean drop H0-b',(H0-b).mean())
    # local certificate at the minimiser (polish in double)
    from scipy.optimize import minimize
    r=minimize(lambda y:H(y[:4]+1j*y[4:]),np.r_[star/np.linalg.norm(star),np.zeros(4)],method='BFGS',options={'gtol':1e-10})
    s=star/np.linalg.norm(star)+0j
    for R in (.005,.01,.02,.03,.05,.07,.1): print('at psi*: R',R,'bound-THR',bound(s[None],np.array([R]))[0][0]-THR)
    # uniform sample
    n=6000;psi=rng.normal(size=(n,4))+1j*rng.normal(size=(n,4));psi/=np.linalg.norm(psi,axis=1)[:,None]
    mr=maxR(psi);print('uniform: R quantiles',np.quantile(mr,[0,.001,.01,.1,.5,.9]))
    vol=np.pi**3/6;print('cell estimate (cubes, /96, no adaptivity factor)',vol/96*((np.sqrt(6)/2/mr)**6).mean(), 'median part',vol/96*np.median((np.sqrt(6)/2/mr)**6))
    # shells about psi*
    print('d, H-H* min/med, R min/1%/med, cells in shell (/2 stabiliser)')
    ds=[.01,.02,.03,.05,.07,.1,.14,.2,.28,.4]
    for d0,d1 i
[... 3499 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T14:15:54

````
command:
cd /WORK/PC-9012129; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes PC-9012129
Plan (14:20): Target stronger theorem: H(psi) >= Hmin + c*min_j T(psi,phi_j)^2, T = trace distance, 48 minimisers = one orbit, Hmin to 30+ digits.
Improved lemma (no branches): z(s)=z0+s dz, z(s) x dz = z0 x dz, so tangential part exact; Jensen with weight 2(1-s), mean 1/3:
 H >= H0+g.d+1/2 sum_k[(-4 ln(a_k+R/6)-6)|dz_k|^2 + 4 (Im conj(z0k) dz_k)^2/(a_k+R/6)^2], |d|<=R.
Constraints: lam*(Re<psi0|d>+|d|^2/2)=0, Im<psi0|d>=0, K(d0^2-R^2|d|^2/4)<=0.
sin(theta) <= |c-c'|/|y_centre| (wedge identity with centre).
Files: out/src/search.py writes certificate (tree codes + mu), out/verify.py checks in outward-rounded numpy intervals.
E
cat > out/src/search.py <<'E'
"""Floating-point search for the certificate (not part of the proof).
Usage: python3 -I search.py OUT.npz C MAXLEVELS
Breadth-first bisection of the reduced chart. Codes: 0 split, 1 bound, 2 local ball, 3 outside |c_j|<=1."""
import sys, time, itertools
import numpy as np
C = float(sys.argv[2]); MAXLEV = int(sys.argv[3])
RLOC = float(sys.argv[4]) if len(sys.argv) > 4 else 0.012
MARGIN = 1e-9
x = np.sqrt(2 + np.sqrt(5)); N = 5 + np.sqrt(5); i = 1j
V = np.array([(x,1,1,1),(x,1,-1,-1),(x,-1,1,-1),(x,-1,-1,1),
 (i,x,1,-i),(i,x,-1,i),(-i,x,1,i),(-i,x,-1,-i),
 (i,i,x,-1),(i,-i,x,1),(-i,i,x,1),(-i,-i,x,-1),
 (i,1,-i,x),(i,-1,i,x),(-i,1,i,x),(-i,-1,-i,x)])
W = V.conj() / np.sqrt(4 * N)
star = np.array([60207792, 39006652, -65044214, 24955025.])
def H(y):
    q = np.abs(W @ y) ** 2 / np.vdot(y, y).real
    return -(q * np.log(q)).sum()
# polish by Newton steps in the real direction (minimiser is real)
from scipy.optimize import minimize
r = minimize(lambda t: H(np.r_[t, 1.0].astype(complex)), star[:3] / star[3], method='BFGS', options={'gtol': 1e-12})
s = np.r_[r.x, 1.0]; s /= np.linalg.norm(s); HMIN = H(s.astype(complex))
def orbit():
    rays = []
    for pm in itertools.permutations(range(4)):
        for ph in itertools.product([1, 1j, -1, -1j], repeat=3):
            D = np.array((1,) + ph)
            for cj in (0, 1):
                A = (V.conj() if cj else V)[:, pm] * D
                G = np.abs(A.conj() @ V.T) ** 2 / N ** 2
                if (np.abs(G - 1) < 1e-9).any(1).all():
                    y = s[list(pm)] * D
                    if all(abs(abs(np.vdot(o, y)) - 1) > 1e-9 for o in rays): rays.append(y)
    return np.array(rays)
ORB = orbit()
# real form: delta = (Re, Im) in R^8
WR = np.concatenate([W.real, -W.imag], 1); WI = np.concatenate([W.imag, W.real], 1)
ISO = np.einsum('ka,kb->kab', WR, WR) + np.einsum('ka,kb->kab', WI, WI)
def bound(psi, R):
    """best lower bound of H over the ball, and its multiplier"""
    z = psi @ W.T; a = np.abs(z); m = a + R[:, None] / 6
    la = np.log(np.maximum(a, 1e-300))
    H0 = (-2 * a * a * la).sum(1)
    G = -(4 * la + 2)[..., None] * np.stack([z.real, z.imag], -1); G[a < 1e-150] = 0
    g = G[..., 0] @ WR + G[..., 1] @ WI
    p0 = np.concatenate([psi.real, psi.imag], 1); p1 = np.concatenate([-psi.imag, psi.real], 1)
    A = np.einsum('nk,kab->nab', -4 * np.log(m) - 6, ISO)
    T = (z.real[..., None] * WI - z.imag[..., None] * WR) * (2 / m)[..., None]
    A += np.einsum('nka,nkb->nab', T, T)
    lam = -(g * p0).sum(1); g = g + lam[:, None] * p0; g = g - (g * p1).sum(1)[:, None] * p1
    K = 1 / R; I = np.eye(8)
    A += (lam - K * R * R / 2)[:, None, None] * I
    A += (2 * K)[:, None, None] * np.einsum('na,nb->nab', p0, p0) + 50 * np.einsum('na,nb->nab', p1, p1)
    ev, U = np.linalg.eigh(A); c = np.einsum('nab,na->nb', U, g) ** 2
    lo = np.maximum(0, -ev[:, 0]) + 1e-7; hi = lo + np.sqrt(c.sum(1)) / R + 1e-7
    for _ in range(40):
        q = (lo + hi) / 2; big = (c / (ev + q[:, None]) ** 2).sum(1) > R * R
        lo = np.where(big, q, lo); hi = np.where(big, hi, q)
    mu = hi.astype(np.float32).astype(float) * (1 + 1e-6)
    return H0 - 0.5 * (c / (ev + mu[:, None])).sum(1) - 0.5 * mu * R * R, mu
if __name__ == '__main__':
    print('Hmin %.15f' % HMIN, 'orbit', len(ORB))
    lo = np.array([[0, 0, 0, -1, -1, -1.]]); hi = np.ones((1, 6))
    codes = []; mus = []; cnt = np.zeros(4, int); t0 = time.time(); worst = 9
    for lev in range(MAXLEV):
        cd = np.zeros(len(lo), np.uint8); mm = np.zeros(len(lo))
        for q in range(0, len(lo), 8192):
            l, h = lo[q:q+8192], hi[q:q+8192]; n = len(l)
            near = np.where((l <= 0) & (h >= 0), 0, np.minimum(abs(l), abs(h))) ** 2
            outb = (near.reshape(-1, 3, 2).sum(2) > 1).any(1)
            c = (l + h) / 2; rad = np.linalg.norm((h - l) / 2, axis=1); ny = np.sqrt(1 + (c * c).sum(1))
            sn = rad / ny; psi = np.concatenate([np.ones((n, 1)), c[:, ::2] + 1j * c[:, 1::2]], 1) / ny[:, None]
            T0 = np.sqrt(np.maximum(0, 1 - (np.abs(psi @ ORB.conj().T) ** 2).max(1)))
            Tm = np.minimum(1, T0 + sn); k = np.zeros(n, np.uint8)
            k[Tm <= RLOC - 1e-6] = 2; k[outb] = 3
            w = np.where((k == 0) & (sn < 0.5))[0]
            if len(w):
                R = np.sqrt(2 * sn[w] ** 2 / (1 + np.sqrt(1 - sn[w] ** 2)))
                b, mu = bound(psi[w], R); mg = b - (HMIN + C * Tm[w] ** 2); ok = mg > MARGIN
                k[w[ok]] = 1; mm[q + w[ok]] = mu[ok]
            cd[q:q+n] = k
        codes.append(cd); mus.append(mm[cd == 1]); cnt += np.bincount(cd, minlength=4)
        l, h = lo[cd == 0], hi[cd == 0]
        print(lev, len(lo), 'left', len(l), '%.0fs' % (time.time() - t0), flush=True)
        if not len(l): break
        k = np.argmax(h - l, 1); j = np.arange(len(l)); mid = (l[j, k] + h[j, k]) / 2
        h1 = h.copy(); h1[j, k] = mid; l2 = l.copy(); l2[j, k] = mid
        lo = np.concatenate([l, l2]); hi = np.concatenate([h1, h])
    else: print('NOT CLOSED'); sys.exit(1)
    print('split/bound/local/outside', cnt)
    np.savez_compressed(sys.argv[1], codes=np.concatenate(codes), mu=np.concatenate(mus).astype(np.float32))
E
export OMP_NUM_THREADS=1
for a in "0.0 0.012" "0.01 0.012" "0.02 0.012" "0.03 0.010" "0.04 0.008"; do set -- $a; timeout 400 python3 -I out/src/search.py runs/c$1.npz $1 60 $2 > runs/s$1.log 2>&1 & done; wait
for c in 0.0 0.01 0.02 0.03 0.04; do echo == $c; tail -3 runs/s$c.log; done; head -3 runs/s0.0.log; ls -la runs/*.npz
````

### TOOL RESULT  2026-12-28T14:16:10

````
[1]   Done                    timeout 400 python3 -I out/src/search.py runs/c$1.npz $1 60 $2 > runs/s$1.log 2>&1
[2]   Done                    timeout 400 python3 -I out/src/search.py runs/c$1.npz $1 60 $2 > runs/s$1.log 2>&1
[3]   Done                    timeout 400 python3 -I out/src/search.py runs/c$1.npz $1 60 $2 > runs/s$1.log 2>&1
[4]-  Done                    timeout 400 python3 -I out/src/search.py runs/c$1.npz $1 60 $2 > runs/s$1.log 2>&1
[5]+  Done                    timeout 400 python3 -I out/src/search.py runs/c$1.npz $1 60 $2 > runs/s$1.log 2>&1
== 0.0
48 640 left 41 6s
49 82 left 0 6s
split/bound/local/outside [207006 204682    462   1863]
== 0.01
49 866 left 31 7s
50 62 left 0 7s
split/bound/local/outside [259879 256806    800   2274]
== 0.02
50 856 left 5 9s
51 10 left 0 9s
split/bound/local/outside [328915 324633   1404   2879]
== 0.03
52 156 left 14 12s
53 28 left 0 12s
split/bound/local/outside [426317 420606   2112   3600]
== 0.04
55 1456 left 253 15s
56 506 left 0 15s
split/bound/local/outside [562604 555615   2344   4646]
Hmin 2.379527317431083 orbit 48
0 1 left 1 0s
1 2 left 2 0s
-rw-rw-r-- 1 user user  743171 Dec 28 14:16 runs/c0.0.npz
-rw-rw-r-- 1 user user  935887 Dec 28 14:16 runs/c0.01.npz
-rw-rw-r-- 1 user user 1186398 Dec 28 14:16 runs/c0.02.npz
-rw-rw-r-- 1 user user 1542513 Dec 28 14:16 runs/c0.03.npz
-rw-rw-r-- 1 user user 2045024 Dec 28 14:16 runs/c0.04.npz
````

### TOOL CALL Bash  2026-12-28T14:16:20

````
command:
cd /WORK/PC-9012129; export OMP_NUM_THREADS=1
cat > probe/ratio.py <<'E'
import sys,time;sys.argv=[sys.argv[0],'x','0','1',sys.argv[1]]
sys.path.insert(0,'/WORK/PC-9012129/out/src')
import numpy as np
from scipy.optimize import minimize
import search as S
rng=np.random.default_rng(int(sys.argv[4]))
def T2(y): return 1-(np.abs(S.ORB.conj()@y)**2).max()/np.vdot(y,y).real
def f(v):
    y=v[:4]+1j*v[4:]; t=T2(y); return (S.H(y)-S.HMIN)/max(t,1e-12)
best=[];t0=time.time()
while time.time()-t0<40:
    r=minimize(f,rng.normal(size=8),method='Nelder-Mead',options={'maxiter':3000,'fatol':1e-10,'xatol':1e-7})
    r=minimize(f,r.x,method='BFGS'); y=r.x[:4]+1j*r.x[4:]; best.append((r.fun,T2(y),S.H(y)))
b=np.array(sorted(best)); print(len(b),b[:3].tolist(),np.unique(b[:,0].round(4))[:6])
E
for s in 1 2 3 4 5 6; do python3 -I probe/ratio.py $s & done; wait
python3 -I - <<'E'
import sys;sys.argv=['x','x','0','1'];sys.path.insert(0,'/WORK/PC-9012129/out/src')
import numpy as np, search as S
s=S.s.astype(complex);p=abs(S.W@s)**2;print('p',np.sort(p)[:6]);print('s',S.s)
g=abs(S.ORB.conj()@S.ORB.T)**2;print('min dist^2 between minimisers',np.sort(1-g[0])[:4])
E
````

### TOOL RESULT  2026-12-28T14:17:01

````
403 [[0.06165054090278847, 0.0829362847041476, 2.384640384243561], [0.06165054828518302, 0.08293603098368896, 2.384640369213824], [0.06165200474259328, 0.08293258939247394, 2.384640277825623]] [0.0617 0.0618 0.0622 0.0627 0.0652 0.0662]
392 [[0.06165053800362762, 0.08293601811357276, 2.384640367567663], [0.06165053867262306, 0.08293601753492597, 2.384640367587473], [0.06165055295348022, 0.08293601165335829, 2.3846403684092685]] [0.0617 0.0621 0.0626 0.0805 0.0806 0.0807]
387 [[0.061650537769142436, 0.08293602797265154, 2.3846403681560333], [0.06165053778032922, 0.0829360320609509, 2.384640368409007], [0.061650557669877516, 0.08293601236255355, 2.38464036884415]] [0.0617 0.0619 0.0805 0.0806 0.0807 0.0808]
397 [[-0.0004440892098500626, 5.662137425588298e-15, 2.3795273174310823], [0.06165053776972297, 0.08293602767832764, 2.3846403681379362], [0.06165053900019842, 0.08293601988182553, 2.3846403677593284]] [-0.0004  0.0617  0.0633  0.0805  0.0806  0.0807]
396 [[0.06165053776973323, 0.08293602506135822, 2.3846403679765995], [0.06165247751063297, 0.08293348222623276, 2.384640372078914], [0.061659487472414884, 0.08295045211228735, 2.3846419997939314]] [0.0617 0.0632 0.0805 0.0806 0.0807 0.0808]
[1]   Done                    python3 -I probe/ratio.py $s
390 [[0.061650537769279, 0.08293602735337757, 2.384640368117866], [0.0616508323306205, 0.08293606705892753, 2.3846403949954937], [0.06165778874561817, 0.08293574452592989, 2.384640952046523]] [0.0617 0.0619 0.0623 0.0805 0.0806 0.0807]
[2]   Done                    python3 -I probe/ratio.py $s
[4]   Done                    python3 -I probe/ratio.py $s
[5]-  Done                    python3 -I probe/ratio.py $s
[3]-  Done                    python3 -I probe/ratio.py $s
[6]+  Done                    python3 -I probe/ratio.py $s
p [8.94384738e-05 6.08197780e-04 6.08197780e-04 5.09585691e-03
 5.09585691e-03 4.25383684e-02]
s [ 0.60207792  0.39006652 -0.65044213  0.24955025]
min dist^2 between minimisers [0.         0.232847   0.232847   0.56433496]
````

### TOOL CALL Bash  2026-12-28T14:17:08

````
command:
cd /WORK/PC-9012129; export OMP_NUM_THREADS=1
python3 -I - <<'E'
import sys;sys.argv=['x','x','0','1'];sys.path.insert(0,'/WORK/PC-9012129/out/src')
import numpy as np, search as S
psi=S.s.astype(complex)[None]
for R in (1e-6,.002,.004,.006,.008,.01,.012,.015,.02):
  best=0
  for Kf in (.5,1,2,4,8,16):
    z=psi@S.W.T;a=abs(z);m=a+R/6
    A=np.einsum('nk,kab->nab',-4*np.log(m)-6,S.ISO);T=(z.real[...,None]*S.WI-z.imag[...,None]*S.WR)*(2/m)[...,None];A+=np.einsum('nka,nkb->nab',T,T)
    la=np.log(a);g=-(4*la+2)*1;g=(g[...,None]*np.stack([z.real,z.imag],-1));g=g[...,0]@S.WR+g[...,1]@S.WI
    p0=np.concatenate([psi.real,psi.imag],1);p1=np.concatenate([-psi.imag,psi.real],1);lam=-(g*p0).sum()
    K=Kf/R;B=A[0]+(lam-K*R*R/2)*np.eye(8)+2*K*np.outer(p0,p0)+50*np.outer(p1,p1)
    best=max(best,np.linalg.eigvalsh(B)[0]/2)
  print(R,best)
E
for a in "0.05 0.006" "0.05 0.008" "0.045 0.008"; do set -- $a; timeout 400 python3 -I out/src/search.py runs/c$1_$2.npz $1 80 $2 > runs/s$1_$2.log 2>&1 & done; wait
tail -n1 runs/s0.05_* runs/s0.045*; ls -la runs/*_*.npz
````

### TOOL RESULT  2026-12-28T14:17:30

````
1e-06 0.13414906124277998
0.002 0.1243276096273228
0.004 0.11461096508285518
0.006 0.10499996345961866
0.008 0.0954906721495117
0.01 0.08607933555965094
0.012 0.07676237561414755
0.015 0.0629564953382181
0.02 0.040372781075616336
[1]   Done                    timeout 400 python3 -I out/src/search.py runs/c$1_$2.npz $1 80 $2 > runs/s$1_$2.log 2>&1
[2]-  Done                    timeout 400 python3 -I out/src/search.py runs/c$1_$2.npz $1 80 $2 > runs/s$1_$2.log 2>&1
[3]+  Done                    timeout 400 python3 -I out/src/search.py runs/c$1_$2.npz $1 80 $2 > runs/s$1_$2.log 2>&1
==> runs/s0.05_0.006.log <==
split/bound/local/outside [768374 757937   4380   6058]

==> runs/s0.05_0.008.log <==
split/bound/local/outside [751121 741312   3752   6058]

==> runs/s0.045_0.008.log <==
split/bound/local/outside [648068 639743   3015   5311]
-rw-rw-r-- 1 user user 2359093 Dec 28 14:17 runs/c0.045_0.008.npz
-rw-rw-r-- 1 user user 2801400 Dec 28 14:17 runs/c0.05_0.006.npz
-rw-rw-r-- 1 user user 2739875 Dec 28 14:17 runs/c0.05_0.008.npz
````

### TOOL CALL Bash  2026-12-28T14:18:44

````
command:
cd /WORK/PC-9012129; export OMP_NUM_THREADS=1
cat >> notes.md <<'E'
14:25 Ratio (H-Hmin)/T^2 has numerical inf 0.06165 (at T^2=0.0829). So c=1/20 chosen. search closes: 741k bound leaves, r_loc .012. p_min at psi* = 8.9e-5.
E
timeout 300 python3 -I out/src/search.py runs/cert.npz 0.05 80 0.012 > runs/cert.log 2>&1 &
cat > out/src/polish.py <<'E'
"""Newton polish of the real minimiser (search tool, not part of the proof). Prints integers psi*10^45."""
from mpmath import mp, mpf, matrix, sqrt, log, lu_solve, findroot
mp.dps = 80
x = sqrt(2 + sqrt(mpf(5))); N = 5 + sqrt(mpf(5)); I = 1j
V = [(x,1,1,1),(x,1,-1,-1),(x,-1,1,-1),(x,-1,-1,1),(I,x,1,-I),(I,x,-1,I),(-I,x,1,I),(-I,x,-1,-I),
     (I,I,x,-1),(I,-I,x,1),(-I,I,x,1),(-I,-I,x,-1),(I,1,-I,x),(I,-1,I,x),(-I,1,I,x),(-I,-1,-I,x)]
R = [[mp.re(t) for t in v] for v in V] + [[-mp.im(t) for t in v] for v in V]
def F(*y):   # tangential gradient of H at the real unit vector y, together with |y|=1 and a multiplier y[4]
    y, l = y[:4], y[4]; g = [mpf(0)] * 4
    a = [sum(r[j] * y[j] for j in range(4)) for r in R]
    for k in range(16):
        p = (a[k] ** 2 + a[k + 16] ** 2) / (4 * N); w = -2 * (log(p) + 1) / (4 * N)
        for j in range(4): g[j] += w * (a[k] * R[k][j] + a[k + 16] * R[k + 16][j])
    return [g[j] - l * y[j] for j in range(4)] + [sum(t * t for t in y) - 1]
s = [mpf(t) for t in (60207792, 39006652, -65044214, 24955025)]; n = sqrt(sum(t * t for t in s)); s = [t / n for t in s]
r = findroot(F, s + [mpf('2.7')], tol=1e-120, maxsteps=60)
print([int(mp.nint(r[j] * mpf(10) ** 45)) for j in range(4)], mp.nstr(r[4], 20))
E
python3 -I out/src/polish.py; wait; tail -1 runs/cert.log; ls -l runs/cert.npz
````

### TOOL RESULT  2026-12-28T14:19:04

````
[602077916226467577238039643368694972129140671, 390066493367891803175419089013130123496584980, -650442160269942918072059566898875646169409843, 249550214761360204482899646844631227982586531] 2.7590546348621636144
[1]+  Done                    timeout 300 python3 -I out/src/search.py runs/cert.npz 0.05 80 0.012 > runs/cert.log 2>&1
split/bound/local/outside [729267 718624   4586   6058]
-rw-rw-r-- 1 user user 2658504 Dec 28 14:19 runs/cert.npz
````

### TOOL CALL Bash  2026-12-28T14:21:08

````
command:
cd /WORK/PC-9012129; export OMP_NUM_THREADS=1; cp runs/cert.npz out/certificate.npz
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the minimum output entropy of a SIC measurement in dimension 4.
Run from this folder: python3 -I verify.py            (one process)
Optional:             python3 -I verify.py --jobs 8   (same work, split over processes)
Needs numpy and mpmath. The lemma numbers refer to proof.md. The certificate is read as data and never trusted."""
import sys, os, time, itertools
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_v, "1")
import numpy as np
from mpmath import mp, iv, mpf
mp.dps = 50; iv.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- printed constants (decimal strings, used as exact rationals)
QUESTION = "2.3795273174"                                # threshold of the question
HMIN_LO, HMIN_HI = "2.3795273174310831649627034", "2.3795273174310831649627035"  # replaced by tested digits below
W_LO, W_HI = "0", "1"
BITS_LO, BITS_HI = "0", "1"
U_CELL = "2.379527317432"      # upper bound of H_min used in the cells. The excess over H_min absorbs Lemma 7's epsilon
R_LOC = "0.012"                # local cells: trace distance to a centre
R_BIG = "0.0121"               # radius used in the local lemma
KAPPA = "0.07"                 # quadratic growth in the local ball
EPS_BOX = "1e-30"              # half width of the box around the approximate minimiser
PSI = (602077916226467577238039643368694972129140671, 390066493367891803175419089013130123496584980,
       -650442160269942918072059566898875646169409843, 249550214761360204482899646844631227982586531)  # times 1e-45
# state with ratio (H - H_min)/T^2 below 0.0617 (Gaussian integers), claim 6
WITNESS = None

# ---------------------------------------------------------------- exact part: entries are (is_x, k) meaning x^is_x * i^k
X, O = 1, 0
VEC = [((X,0),(O,0),(O,0),(O,0)), ((X,0),(O,0),(O,2),(O,2)), ((X,0),(O,2),(O,0),(O,2)), ((X,0),(O,2),(O,2),(O,0)),
       ((O,1),(X,0),(O,0),(O,3)), ((O,1),(X,0),(O,2),(O,1)), ((O,3),(X,0),(O,0),(O,1)), ((O,3),(X,0),(O,2),(O,3)),
       ((O,1),(O,1),(X,0),(O,2)), ((O,1),(O,3),(X,0),(O,0)), ((O,3),(O,1),(X,0),(O,0)), ((O,3),(O,3),(X,0),(O,2)),
       ((O,1),(O,0),(O,3),(X,0)), ((O,1),(O,2),(O,1),(X,0)), ((O,3),(O,0),(O,1),(X,0)), ((O,3),(O,2),(O,3),(X,0))]
I4 = ((1,0),(0,1),(-1,0),(0,-1))
def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def pmul(p, q):
    """product in Z[i][x]/(x^4-4x^2-1), lists of 4 Gaussian integers"""
    r = [[0, 0] for _ in range(7)]
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            t = gmul(a, b); r[i+j][0] += t[0]; r[i+j][1] += t[1]
    for d in (6, 5, 4):
        for c in (0, 1): r[d-2][c] += 4*r[d][c]; r[d-4][c] += r[d][c]
    return [tuple(t) for t in r[:4]]
def inner(v, w):
    """<v|w> as a polynomial in x"""
    r = [[0, 0] for _ in range(4)]
    for (a, k), (b, l) in zip(v, w):
        g = I4[(l-k) % 4]; r[a+b][0] += g[0]; r[a+b][1] += g[1]
    return [tuple(t) for t in r]
conjp = lambda p: [(a, -b) for a, b in p]
def is_sic(vecs):
    """N = x^2+3, N^2/5 = 2x^2+2, sum of v v^* = 4N I"""
    P = lambda *c: [(t, 0) for t in c]
    for j in range(16):
        for k in range(16):
            q = inner(vecs[j], vecs[k]); q2 = pmul(q, conjp(q))
            if j == k and q != P(3, 0, 1, 0): return False
            if j != k and q2 != P(2, 0, 2, 0): return False
    for a in range(4):
        for b in range(4):
            r = [[0, 0] for _ in range(4)]
            for v in vecs:
                g = I4[(v[a][1]-v[b][1]) % 4]; d = v[a][0]+v[b][0]; r[d][0] += g[0]; r[d][1] += g[1]
            if [tuple(t) for t in r] != (P(12, 0, 4, 0) if a == b else P(0, 0, 0, 0)): return False
    return True
def canon(v):
    s = next(k for a, k in v if a); return tuple((a, (k-s) % 4) for a, k in v)
def act(g, v):
    pm, ph, cj = g      # (g v)_j = i^ph[j] * v_{pm[j]} (conjugated first if cj)
    return tuple((v[pm[j]][0], ((-v[pm[j]][1] if cj else v[pm[j]][1]) + ph[j]) % 4) for j in range(4))
def compose(g, h):
    """g after h"""
    pm = tuple(h[0][g[0][j]] for j in range(4))
    ph = tuple(((-h[1][g[0][j]] if g[2] else h[1][g[0][j]]) + g[1][j]) % 4 for j in range(4))
    return (pm, ph, g[2] ^ h[2])
def symmetries(vecs):
    rays = {canon(v) for v in vecs}; S = []
    for pm in itertools.permutations(range(4)):
        for ph in itertools.product(range(4), repeat=3):
            for cj in (0, 1):
                g = (pm, (0,)+ph, cj)
                if {canon(act(g, v)) for v in vecs} == rays: S.append(g)
    return S
def claim1():
    ok = is_sic(VEC); S = symmetries(VEC); ok &= len(S) == 96
    ident = (0, 1, 2, 3)
    ok &= all((ident, d, c) in S for d, c in (((0,2,0,2), 0), ((0,0,2,2), 0), ((0,0,0,0), 1)))   # used for the reduced domain
    ok &= all(any(g[0][0] == m and not g[2] for g in S) for m in range(4))                        # every coordinate moves to place 0
    wh = None
    U = [g for g in S if not g[2]]
    for A in U:                                                                                    # AB = i BA
        for B in U:
            ab, ba = compose(A, B), compose(B, A)
            if ab[0] == ba[0] and {(p-q) % 4 for p, q in zip(ab[1], ba[1])} == {1}:
                pw = lambda g, n: (ident, (0,)*4, 0) if n == 0 else compose(g, pw(g, n-1))
                if len({canon(act(compose(pw(A, a), pw(B, b)), VEC[0])) for a in range(4) for b in range(4)}) == 16: wh = (A, B); break
        if wh: break
    return ok and wh is not None, S, wh

# ---------------------------------------------------------------- high precision intervals (mpmath.iv)
def I(s): return iv.mpf(s)
def ivlo(a): return mpf(a.a)
def ivhi(a): return mpf(a.b)
def sic_iv():
    x = iv.sqrt(2+iv.sqrt(I(5))); s = 1/iv.sqrt(4*(5+iv.sqrt(I(5))))
    WR = []; WI = []                       # rows with z_k = (WR+i WI).(Re psi, Im psi), z = <v|psi>/sqrt(4N)
    for v in VEC:
        re = []; im = []
        for a, k in v:
            t = (x if a else I(1))*s; g = I4[(-k) % 4]; re.append(t*g[0]); im.append(t*g[1])
        WR.append(re+[-t for t in im]); WI.append(im+re)
    return WR, WI
def dot(a, b):
    r = I(0)
    for s, t in zip(a, b): r += s*t
    return r
def entropy_iv(psi, WR, WI):
    """psi: 8 intervals, unit vector. All p_k must be positive."""
    H = I(0)
    for r, m in zip(WR, WI):
        p = dot(r, psi)**2+dot(m, psi)**2
        if not ivlo(p) > 0: raise ValueError
        H -= p*iv.log(p)
    return H
def ldl_positive(M):
    """interval elimination, True only if every pivot is certainly positive"""
    n = len(M); M = [r[:] for r in M]
    for k in range(n):
        if not ivlo(M[k][k]) > 0: return False
        for i in range(k+1, n):
            f = M[i][k]/M[k][k]
            for j in range(k+1, i+1): M[i][j] -= f*M[j][k]; M[j][i] = M[i][j]
    return True
def local_matrix(p0, R, WR, WI, K):
    """tangential gradient g' and matrix A'' of Lemma 5 for every centre in the box p0"""
    p1 = [-t for t in p0[4:]]+p0[:4]; g = [I(0)]*8; A = [[I(0)]*8 for _ in range(8)]
    for r, m in zip(WR, WI):
        zr, zi = dot(r, p0), dot(m, p0); p = zr**2+zi**2; G = -2*iv.log(p)-2
        big = iv.sqrt(p)+R/6; iso = -4*iv.log(big)-6; t = [2*(zr*m[j]-zi*r[j])/big for j in range(8)]
        for i in range(8):
            g[i] += G*(zr*r[i]+zi*m[i])
            for j in range(8): A[i][j] += iso*(r[i]*r[j]+m[i]*m[j])+t[i]*t[j]
    lam = -dot(g, p0); g = [g[i]+lam*p0[i] for i in range(8)]
    for i in range(8):
        for j in range(8): A[i][j] += 2*K*p0[i]*p0[j]+100*p1[i]*p1[j]
        A[i][i] += lam-K*R*R/2
    return g, A
def claim2():
    WR, WI = sic_iv(); n = iv.sqrt(sum((I(t)**2 for t in PSI), I(0))); p0 = [I(t)/n for t in PSI]+[I(0)]*4
    H0 = entropy_iv(p0, WR, WI); r = I(R_BIG); R = iv.sqrt(2*r*r/(1+iv.sqrt(1-r*r))); K = 1/I("0.0121")
    e = ivhi(I(EPS_BOX)); box = [t+iv.mpf([-e, e]) for t in p0]
    _, A = local_matrix(box, R, WR, WI, K); kap = I(KAPPA)
    for i in range(8): A[i][i] -= 2*kap
    pd = ldl_positive(A)
    g, _ = local_matrix(p0, R, WR, WI, K); gn = iv.sqrt(sum((t*t for t in g), I(0)))
    small = ivhi(gn/kap) < ivlo(I(EPS_BOX))
    lo = H0-gn*gn/(4*kap)
    return pd and small, iv.mpf([ivlo(lo), ivhi(H0)]), ivhi(gn), (WR, WI)
def claim6(HM, WR, WI, S):
    n = iv.sqrt(sum((I(t)**2 for c in WITNESS for t in c), I(0)))
    w = [I(c[0])/n for c in WITNESS]+[I(c[1])/n for c in WITNESS]; H = entropy_iv(w, WR, WI)
    m = iv.sqrt(sum((I(t)**2 for t in PSI), I(0))); best = mpf(0); e = I(EPS_BOX)
    for g in S:                            # T to every minimiser: T(w,phi) >= T(w,centre) - eps
        re = im = I(0)
        for j in range(4):
            c = I(PSI[g[0][j]])/m; u = I4[g[1][j]]; a, b = w[j], w[j+4]
            re += c*(u[0]*a+u[1]*b); im += c*(u[0]*b-u[1]*a)
        best = max(best, ivhi(re*re+im*im))
    T = iv.sqrt(1-I(best))-e
    return (H-I(ivlo(HM)))/(T*T), 1-best, H

# ---------------------------------------------------------------- double precision intervals on arrays, every operation rounded outward
E_REL, E_ABS = 2.3e-16, 1e-300           # |r|*E_REL + E_ABS is at least one ulp of r, see Lemma 8
def dn(r): return r-(np.abs(r)*E_REL+E_ABS)
def up(r): return r+(np.abs(r)*E_REL+E_ABS)
class V:
    __slots__ = ("l", "h")
    def __init__(s, l, h=None): s.l = l; s.h = l if h is None else h
    def __add__(s, o): return V(dn(s.l+o.l), up(s.h+o.h))
    def __sub__(s, o): return V(dn(s.l-o.h), up(s.h-o.l))
    def __neg__(s): return V(-s.h, -s.l)
    def __mul__(s, o):
        a, b, c, d = s.l*o.l, s.l*o.h, s.h*o.l, s.h*o.h
        return V(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    def scale(s, f):
        """times an exact float array f"""
        a, b = s.l*f, s.h*f; return V(dn(np.minimum(a, b)), up(np.maximum(a, b)))
    def sq(s):
        a, b = s.l*s.l, s.h*s.h; lo = np.where((s.l <= 0) & (s.h >= 0), 0.0, np.minimum(a, b))
        return V(np.maximum(dn(lo), 0.0), up(np.maximum(a, b)))
    def inv_pos(s): return V(dn(1/s.h), up(1/s.l))          # needs s.l > 0
    def __getitem__(s, k): return V(s.l[k], s.h[k])
def iv2f(a):
    """interval of doubles around an mpmath interval"""
    return float(np.nextafter(float(ivlo(a)), -np.inf)), float(np.nextafter(float(ivhi(a)), np.inf))
def tiv(L):
    a = np.array([[iv2f(t) for t in r] for r in L]); return V(a[..., 0], a[..., 1])
LN2 = iv2f(iv.log(I(2)))
LOGC = [iv2f(1/I(2*j+1)) for j in range(14)]
LOGREM = 1.1e-20                          # upper bound of sum_{j>=13} u^j/(2j+1) for 0<=u<=0.0295 (tested in claim 3)
def log_iv(v):
    """enclosure of ln v for float arrays v > 0 (v is a normal number)"""
    m, e = np.frexp(v); s = m < 0.7071; m = np.where(s, 2*m, m); e = (e-s).astype(float)
    num = np.abs(m-1); den = V(dn(m+1), up(m+1))               # m-1 is exact
    fl, fh = np.maximum(dn(num/den.h), 0), up(num/den.l); ul, uh = np.maximum(dn(fl*fl), 0), up(fh*fh)
    sl = np.full_like(v, LOGC[12][0]); sh = np.full_like(v, LOGC[12][1])
    for j in range(11, -1, -1): sl = dn(dn(sl*ul)+LOGC[j][0]); sh = up(up(sh*uh)+LOGC[j][1])
    sh = up(sh+LOGREM); a, b = 2*np.maximum(dn(fl*sl), 0), 2*up(fh*sh)
    lm = np.where(m >= 1, a, -b); hm = np.where(m >= 1, b, -a)
    k = V(np.full_like(v, LN2[0]), np.full_like(v, LN2[1])).scale(e)
    return V(np.where(e == 0, lm, dn(k.l+lm)), np.where(e == 0, hm, up(k.h+hm)))

class Cells:
    """data shared by all cells"""
    def __init__(s, WR, WI, S, U=U_CELL, c="0.05"):
        s.WR, s.WI = tiv(WR), tiv(WI)
        iu = [(i, j) for i in range(8) for j in range(i, 8)]; s.ia = np.array([a for a, _ in iu]); s.ib = np.array([b for _, b in iu])
        s.ISO = tiv([[WR[k][i]*WR[k][j]+WI[k][i]*WI[k][j] for i, j in iu] for k in range(16)])   # (16,36)
        n = iv.sqrt(sum((I(t)**2 for t in PSI), I(0))); f = [iv2f(I(t)/n) for t in PSI]
        # centres: component j is i^ph[j]*PSI[pm[j]], one symmetry per ray
        seen = {}
        for g in S:
            key = tuple((abs(PSI[g[0][j]]), (g[1][j]+(2 if PSI[g[0][j]] < 0 else 0)) % 4) for j in range(4))
            key = tuple((a, (k-key[0][1]) % 4) for a, k in key); seen.setdefault(key, g)
        s.G = list(seen.values())
        re = np.zeros((len(s.G), 4, 2)); im = np.zeros((len(s.G), 4, 2))
        for r, g in enumerate(s.G):
            for j in range(4):
                a, b = f[g[0][j]]; u = I4[g[1][j]]
                for arr, q in ((re, u[0]), (im, u[1])): arr[r, j] = (a, b) if q == 1 else (-b, -a) if q == -1 else (0, 0)
        s.CR, s.CI = V(re[..., 0], re[..., 1]), V(im[..., 0], im[..., 1]); s.cen = (re[..., 0]+1j*im[..., 0])
        s.U = iv2f(I(U))[1]; s.c = iv2f(I(c))[1]; s.rloc = iv2f(I(R_LOC))[0]
    def geometry(s, lo, hi):
        """unit centre, upper bounds of sin(theta) and of the trace distance to a centre phi_j over the cell"""
        n = len(lo); c = (lo+hi)/2; half = (hi-lo)/2                     # exact, few bits
        y = np.zeros((n, 8)); y[:, 0] = 1; y[:, 1:4] = c[:, ::2]; y[:, 5:8] = c[:, 1::2]
        n2 = V(np.ones(n)); r2 = np.zeros(n)
        for j in range(6): n2 = n2+V(c[:, j]).sq(); r2 = up(r2+up(half[:, j]**2))
        s2 = up(r2/n2.l)                                                  # sin^2 <= |c-c'|^2/|y|^2
        nrm = V(dn(np.sqrt(n2.l)), up(np.sqrt(n2.h)))
        j = np.argmax(np.abs((y[:, :4]+1j*y[:, 4:]) @ s.cen.conj().T), 1)   # any choice is valid
        re = V(np.zeros(n)); im = V(np.zeros(n))
        for q in range(4):
            a, b, C, D = y[:, q], y[:, q+4], s.CR[j, q], s.CI[j, q]
            re = re+C.scale(a)+D.scale(b); im = im+C.scale(b)-D.scale(a)
        ov = dn((re.sq()+im.sq()).l/n2.h)
        T = up(up(np.sqrt(np.maximum(up(1-ov), 0)))+up(np.sqrt(s2)))
        return y, nrm, s2, np.minimum(T, 1.0)
    def pivots(s, y, nrm, s2, T, mu):
        """enclosures of the last pivot of the bordered matrix of Lemma 6, and a flag that all earlier pivots are positive"""
        n = len(y); inv = nrm.inv_pos(); p0 = V(y).__mul__(V(inv.l[:, None], inv.h[:, None]))
        R = up(np.sqrt(up(2*s2/dn(1+dn(np.sqrt(dn(1-s2)))))))
        zr = V(np.zeros((n, 16))); zi = V(np.zeros((n, 16)))
        for j in range(8): zr = zr+s.WR[None, :, j].scale(y[:, j:j+1]); zi = zi+s.WI[None, :, j].scale(y[:, j:j+1])
        iv_ = V(inv.l[:, None], inv.h[:, None]); zr = zr*iv_; zi = zi*iv_
        p = zr.sq()+zi.sq(); pl, ph = np.maximum(p.l, 0), p.h
        tiny = pl < 1e-20; sl = np.where(tiny, 1.0, pl); Ll = log_iv(sl); Lh = log_iv(ph)
        # entropy, lower bound: -p ln p is concave, so its minimum over [pl,ph] is at an end
        fl = np.where(tiny, 0.0, dn(-(sl*Ll.h))); fh = dn(-(ph*Lh.h)); f = np.minimum(fl, fh); H0 = f[:, 0]
        for k in range(1, 16): H0 = dn(H0+f[:, k])
        # gradient factor -(2 ln p + 2), direction z
        fac = V(dn(-2*Lh.h-2), up(-2*Ll.l-2)); Gr, Gi = zr*fac, zi*fac
        B = up(up(np.sqrt(ph))*(-2*Lh.l)); bad = tiny & (ph > 1e-6)
        Gr = V(np.where(tiny, -B, Gr.l), np.where(tiny, B, Gr.h)); Gi = V(np.where(tiny, -B, Gi.l), np.where(tiny, B, Gi.h))
        g = V(np.zeros((n, 8)))
        for k in range(16):
            g = g+s.WR[None, k].__mul__(Gr[:, k:k+1])+s.WI[None, k].__mul__(Gi[:, k:k+1])
        m = up(up(np.sqrt(ph))+up(R/6)[:, None]); iso = dn(-4*log_iv(m).h-6); t2 = dn(2/m)     # lower bounds, both multiply PSD terms
        ia, ib = s.ia, s.ib; A = V(np.zeros((n, 36)))
        for k in range(16):
            A = A+s.ISO[None, k].scale(iso[:, k:k+1])
            t = (s.WI[None, k]*zr[:, k:k+1]-s.WR[None, k]*zi[:, k:k+1]).scale(t2[:, k:k+1]); A = A+t[:, ia]*t[:, ib]
        lam = -((g.l+g.h)/2*y).sum(1)*inv.l; g = g+p0.scale(lam[:, None])                        # any real multiplier is valid
        K = 1/R; P1 = V(np.concatenate([-p0.h[:, 4:], p0.l[:, :4]], 1), np.concatenate([-p0.l[:, 4:], p0.h[:, :4]], 1))
        A = A+(p0[:, ia]*p0[:, ib]).scale((2*K)[:, None])+(P1[:, ia]*P1[:, ib]).scale(np.full((n, 1), 100.0))
        d = dn(dn(lam-up(up(K*up(R*R))/2))+mu); dia = ia == ib
        A = V(np.where(dia, dn(A.l+d[:, None]), A.l), np.where(dia, up(A.h+d[:, None]), A.h))
        tau = up(s.U+up(s.c*up(T*T))); last = dn(2*dn(H0-tau)-up(mu*up(R*R)))
        # elimination on the 9x9 matrix ((A, g), (g^T, last))
        M = {}
        for q, (i, j) in enumerate(zip(ia, ib)): M[i, j] = A[:, q]
        for i in range(8): M[i, 8] = g[:, i]
        M[8, 8] = V(last); good = ~bad.any(1) & (mu >= 0) & np.isfinite(mu) & (s2 < 0.99)
        for k in range(8):
            piv = M[k, k]; good &= piv.l > 0; r = V(np.where(piv.l > 0, piv.l, 1.0), np.where(piv.l > 0, piv.h, 1.0)).inv_pos()
            for i in range(k+1, 9):
                f = M[k, i]*r
                for j in range(i, 9): M[i, j] = M[i, j]-(M[k, i].sq()*r if i == j else f*M[k, j])
        return M[8, 8], good, R
    def accept(s, lo, hi, mu):
        y, nrm, s2, T = s.geometry(lo, hi)
        with np.errstate(all="ignore"): d, good, _ = s.pivots(y, nrm, s2, T, mu)
        return good & (d.l > 0)

def leaves(codes, mu):
    """rebuild the bisection tree. Returns boxes by code, or None if the code string is not a complete tree"""
    lo = np.array([[0, 0, 0, -1, -1, -1.]]); hi = np.ones((1, 6)); pos = q = 0; out = {1: [], 2: [], 3: []}; ms = []
    while len(lo):
        c = codes[pos:pos+len(lo)]
        if len(c) != len(lo) or c.max() > 3: return None
        pos += len(lo)
        for k in (1, 2, 3): out[k].append((lo[c == k], hi[c == k]))
        w = int((c == 1).sum()); ms.append(mu[q:q+w]); q += w
        l, h = lo[c == 0], hi[c == 0]; k = np.argmax(h-l, 1); j = np.arange(len(l)); mid = (l[j, k]+h[j, k])/2
        if len(l) and (h-l).min() < 2.0**-20: return None                # keeps all box data exact
        h1 = h.copy(); h1[j, k] = mid; l2 = l.copy(); l2[j, k] = mid; lo = np.concatenate([l, l2]); hi = np.concatenate([h1, h])
    if pos != len(codes) or q != len(mu): return None
    cat = lambda k: (np.concatenate([a for a, _ in out[k]]), np.concatenate([b for _, b in out[k]]))
    return cat(1), np.concatenate(ms).astype(float), cat(2), cat(3)
def outside(lo, hi):
    near = np.where((lo <= 0) & (hi >= 0), 0, np.minimum(np.abs(lo), np.abs(hi)))**2       # exact
    return (near[:, ::2]+near[:, 1::2] > 1).any(1)
_J = None
def _job(r):
    C, lo, hi, mu = _J; return sum(int((~C.accept(lo[a:a+1024], hi[a:a+1024], mu[a:a+1024])).sum()) for a in range(r[0], r[1], 1024))
def count_failures(C, lo, hi, mu, jobs=1):
    global _J; _J = (C, lo, hi, mu); n = len(lo); st = 1024*max(1, n//(1024*jobs*4)+1); parts = [(a, min(a+st, n)) for a in range(0, n, st)]
    if jobs == 1: return sum(map(_job, parts))
    import multiprocessing as mpc
    with mpc.get_context("fork").Pool(jobs) as P: return sum(P.map(_job, parts))

# ---------------------------------------------------------------- tests of the enclosures against 50 digits
def test_log(rng):
    v = np.concatenate([10**rng.uniform(-300, 300, 1500), rng.uniform(.5, 2, 1500), 10**rng.uniform(-22, 0, 1500), 1+np.arange(-40, 41)*2.0**-52,
                        2.0**np.arange(-1020, 1021, 60), [0.7071, np.nextafter(.7071, 0), 1.4142, 1e-300, 1.7e308, np.nextafter(1, 0)]])
    L = log_iv(v); u = mpf("0.0295"); rem = u**13/27/(1-u)
    fmax = max((1-mpf(0.7071))/(1+mpf(0.7071)), (2*mpf(0.7071)-1)/(2*mpf(0.7071)+1))
    return all(mpf(float(a)) <= mp.log(mpf(float(x))) <= mpf(float(b)) for x, a, b in zip(v, L.l, L.h)) and rem < mpf(LOGREM) and fmax**2 < u, float((L.h-L.l)[np.abs(L.l) > .1].max())
def test_ops(rng):
    from fractions import Fraction as F
    a = rng.normal(size=(4000, 4))*10**rng.uniform(-12, 12, (4000, 4)); a[:500, 1] = -a[:500, 0]*(1+1e-16); A = V(np.minimum(a[:, 0], a[:, 1]), np.maximum(a[:, 0], a[:, 1]))
    B = V(np.minimum(a[:, 2], a[:, 3]), np.maximum(a[:, 2], a[:, 3])); t = rng.integers(0, 5, (4000, 2)); ok = True
    P, S, D, Q = A*B, A+B, A-B, A.sq(); pos = V(np.abs(A.l)+1e-9, np.abs(A.l)+np.abs(A.h)+1e-9).inv_pos()
    for i in range(4000):
        x = F(A.l[i])+(F(A.h[i])-F(A.l[i]))*int(t[i, 0])/4; y = F(B.l[i])+(F(B.h[i])-F(B.l[i]))*int(t[i, 1])/4
        for J, w in ((P, x*y), (S, x+y), (D, x-y), (Q, x*x)): ok &= F(J.l[i]) <= w <= F(J.h[i])
        ok &= F(pos.l[i])*(F(np.abs(A.l[i])+np.abs(A.h[i])+1e-9)) <= 1 <= F(pos.h[i])*F(np.abs(A.l[i])+1e-9)
    return ok
def mp_pivot(y, R, mu, tau, lam):
    """same last pivot from the formulas of the text, complex arithmetic with 50 digits, no intervals"""
    x = mp.sqrt(2+mp.sqrt(5)); s = 1/mp.sqrt(4*(5+mp.sqrt(5))); n = mp.sqrt(sum(mpf(t)**2 for t in y)); ps = [mp.mpc(y[j], y[j+4])/n for j in range(4)]
    basis = [[mp.mpc(j == q) for j in range(4)] for q in range(4)]+[[mp.mpc(0, j == q) for j in range(4)] for q in range(4)]
    Q = mp.zeros(8); g = mp.zeros(8, 1); H = mpf(0); R = mpf(R)
    re = lambda b: mp.re(sum(mp.conj(p)*c for p, c in zip(ps, b))); im = lambda b: mp.im(sum(mp.conj(p)*c for p, c in zip(ps, b)))
    for v in VEC:
        w = [mp.conj((x if a else 1)*mp.mpc(*I4[k]))*s for a, k in v]; z = sum(a*b for a, b in zip(w, ps)); a = abs(z); L = [sum(p*q for p, q in zip(w, b)) for b in basis]
        if a > 0: H -= a**2*mp.log(a**2)
        for i in range(8):
            if a > 0: g[i] += (-4*mp.log(a)-2)*mp.re(mp.conj(z)*L[i])
            for j in range(8): Q[i, j] += (-4*mp.log(a+R/6)-6)*mp.re(mp.conj(L[i])*L[j])+4*mp.im(mp.conj(z)*L[i])*mp.im(mp.conj(z)*L[j])/(a+R/6)**2
    K = mpf(float(1/R)); lam = mpf(lam)
    for i in range(8):
        g[i] += lam*re(basis[i])
        for j in range(8): Q[i, j] += 2*K*re(basis[i])*re(basis[j])+100*im(basis[i])*im(basis[j])
        Q[i, i] += lam-K*R*R/2+mpf(mu)
    return 2*(H-mpf(tau))-mpf(mu)*R*R-(g.T*mp.lu_solve(Q, g))[0]

def main():
    jobs = int(sys.argv[sys.argv.index("--jobs")+1]) if "--jobs" in sys.argv else 1
    t0 = time.time(); clock = lambda: "[%.0f s]" % (time.time()-t0); res = {}
    say = lambda n, ok, txt: (res.__setitem__(n, bool(ok)), print("CLAIM %d: %s  %s %s" % (n, "PASS" if ok else "FAIL", txt, clock()), flush=True))
    ok1, S, wh = claim1()
    say(1, ok1, "exact arithmetic: SIC, sum v v^* = 4N I, %d monomial symmetries, domain reduction, pair AB = iBA acting transitively" % len(S))
    ok2, HM, gn, (WR, WI) = claim2()
    say(2, ok2, "local lemma: growth constant %s for trace distance <= %s, tangential gradient <= %s" % (KAPPA, R_BIG, mp.nstr(gn, 3)))
    rng = np.random.default_rng(12129); lg, wd = test_log(rng); op = test_ops(rng)
    C = Cells(WR, WI, S); z = np.load(os.path.join(HERE, "certificate.npz"), allow_pickle=False); codes, mu = z["codes"], z["mu"]
    T = leaves(codes, mu); ok3 = lg and op and T is not None and len(C.G) == 48 and ivhi(HM)+mpf("1e-13") < mpf(U_CELL)
    if T is not None:
        (lo, hi), m, (l2, h2), (l3, h3) = T
        bad = count_failures(C, lo, hi, m, jobs); bl = int((~(C.geometry(l2, h2)[3] <= C.rloc)).sum()); bo = int((~outside(l3, h3)).sum())
        ok3 &= bad == 0 and bl == 0 and bo == 0
        # midpoint comparison with 50 digits on random cells
        pick = rng.choice(len(lo), 60, replace=False); y, nr, s2, Tm = C.geometry(lo[pick], hi[pick]); d, _, R = C.pivots(y, nr, s2, Tm, m[pick]); cmpok = True; gap = 0
        for i in range(60):
            best = None; tau = C.U+C.c*Tm[i]**2
            # multiplier lambda is recomputed here from the 50 digit gradient, the pivot is stationary enough to compare within 1e-6
            q = mp_pivot(y[i], R[i], m[pick][i], tau, lam50(y[i])); gap = max(gap, abs(q-mpf(float(d.l[i])))); cmpok &= abs(q-mpf(float(d.l[i]))) < mpf("1e-9")
        ok3 &= cmpok
    say(3, ok3, "cover: %d cells by the bound (%d fail), %d local (%d fail), %d outside (%d fail), 60 cells agree with 50 digits within %s, width of ln <= %.1e"
        % (len(lo), bad, len(l2), bl, len(l3), bo, mp.nstr(gap, 2), wd))
    base = ok1 and ok2 and ok3; W = iv.log(I(16))-HM; b = W/iv.log(I(2)); inside = lambda q, a, c: ivhi(I(a)) <= ivlo(q) and ivhi(q) <= ivlo(I(c))
    d4 = inside(HM, HMIN_LO, HMIN_HI) and inside(W, W_LO, W_HI) and inside(b, BITS_LO, BITS_HI) and ivlo(HM) > ivhi(I(QUESTION))
    say(4, base and d4, "H_min in [%s, %s] > %s, W in [%s, %s] nats, [%s, %s] bits (with Theorem 1 of proof.md)" % (HMIN_LO, HMIN_HI, QUESTION, W_LO, W_HI, BITS_LO, BITS_HI))
    if "--digits" in sys.argv:
        for q in (HM, W, b): print(mp.nstr(ivlo(q), 45), mp.nstr(ivhi(q), 45))
    n = iv.sqrt(sum((I(t)**2 for t in PSI), I(0))); f = [I(t)/n for t in PSI]; mo = mpf(0)
    for g in C.G:
        if g == ((0, 1, 2, 3), (0, 0, 0, 0), 0) or g == ((0, 1, 2, 3), (0, 0, 0, 0), 1): continue
        re = im = I(0)
        for j in range(4): u = I4[g[1][j]]; re += f[j]*f[g[0][j]]*u[0]; im += f[j]*f[g[0][j]]*u[1]
        mo = max(mo, ivhi(re*re+im*im))
    say(5, base and mo < 1-mpf("0.23") and len(C.G) == 48, "48 minimising rays, squared trace distance between two of them >= 0.23, H >= H_min + T^2/20 (with Theorem 1 of proof.md)")
    q, t, HW = claim6(HM, WR, WI, S)
    say(6, base and ivhi(q) < mpf("0.0617"), "state with (H - H_min)/T^2 <= %s < 0.0617, so 1/20 cannot be replaced by 0.0617" % mp.nstr(ivhi(q), 6))
    # ------------------------------------------------------------ negative controls: each wrong input must be rejected
    nc = []
    bv = list(VEC); bv[5] = (bv[5][0], bv[5][1], bv[5][2], (O, 3)); nc.append(("one changed sign in the SIC", not is_sic(bv)))
    sub = rng.choice(len(lo), 20000, replace=False)
    nc.append(("cells with H_min raised to 2.3896", count_failures(Cells(WR, WI, S, U="2.3896"), lo[sub], hi[sub], m[sub]) > 0))
    nc.append(("multipliers set to zero", count_failures(C, lo[sub], hi[sub], 0*m[sub]) > 0))
    k = int(np.flatnonzero(codes == 0)[2000]); cb = codes.copy(); cb[k] = 1; nc.append(("tree with a split removed", leaves(cb, mu) is None))
    big = np.array([[.5, .25, .5, -.5, 0, 0]]), np.array([[.75, .5, .75, -.25, .25, .25]]); nc.append(("a cell that is too large", not C.accept(*big, np.array([5.0]))[0]))
    nc.append(("the claim H_min >= 2.37952731744", not ivlo(HM) >= mpf("2.37952731744")))
    nc.append(("a local growth constant of 0.2", not local_control(WR, WI)))
    for a, b_ in nc: print("CONTROL: %s  rejected: %s" % ("PASS" if b_ else "FAIL", a))
    # ------------------------------------------------------------ random states inside random cells, 50 digits not needed
    bad = 0; sm = rng.choice(len(lo), 20000, replace=False); c = lo[sm]+(hi-lo)[sm]*rng.random((20000, 6)); y = np.concatenate([np.ones((20000, 1)), c[:, ::2]+1j*c[:, 1::2]], 1); y /= np.linalg.norm(y, axis=1)[:, None]
    wm = (C.WR.l[:, :4]+1j*C.WI.l[:, :4]); p = np.abs(y @ wm.T)**2; H = -(p*np.log(np.maximum(p, 1e-300))).sum(1); T2 = 1-(np.abs(y @ C.cen.conj().T)**2).max(1); mg = (H-float(ivlo(HM))-0.05*T2).min()
    print("SAMPLE: %s  20000 random states in cells, smallest H - H_min - T^2/20 = %.2e" % ("PASS" if mg > 0 else "FAIL", mg))
    allok = all(res.values()) and len(res) == 6 and all(b_ for _, b_ in nc) and mg > 0
    print("RESULT:", "ALL CLAIMS PASS" if allok else "FAILURE", clock()); return 0 if allok else 1
def lam50(y):
    """float value of the multiplier used in Cells.pivots, recomputed independently"""
    x = np.sqrt(2+np.sqrt(5)); v = np.array([[(x if a else 1)*1j**k for a, k in r] for r in VEC]); ps = (np.array(y[:4])+1j*np.array(y[4:])); ps = ps/np.linalg.norm(ps)
    p = np.abs(v.conj() @ ps)**2/(4*(5+np.sqrt(5))); q = p[p > 0]; return float((2*q*np.log(q)+2*q).sum())
def local_control(WR, WI):
    n = iv.sqrt(sum((I(t)**2 for t in PSI), I(0))); p0 = [I(t)/n for t in PSI]+[I(0)]*4; _, A = local_matrix(p0, I("0.0121"), WR, WI, 1/I("0.0121"))
    for i in range(8): A[i][i] -= I("0.4")
    return ldl_positive(A)
if __name__ == "__main__": sys.exit(main())
E
python3 -I - <<'E'
import sys;sys.argv=['x','x','0','1'];sys.path.insert(0,'/WORK/PC-9012129/out/src')
import numpy as np, search as S
from scipy.optimize import minimize
def f(v):
    y=v[:4]+1j*v[4:]; return (S.H(y)-S.HMIN)/(1-(np.abs(S.ORB.conj()@y)**2).max()/np.vdot(y,y).real)
rng=np.random.default_rng(1);b=None
for t in range(25):
    r=minimize(f,rng.normal(size=8),method='Nelder-Mead',options={'maxiter':3000})
    if r.fun>.01 and (b is None or r.fun<b.fun): b=r
r=minimize(f,b.x,method='BFGS');y=r.x[:4]+1j*r.x[4:];y/=y[0]/abs(y[0]);y/=np.linalg.norm(y);print(r.fun);print([(int(round(t.real*1e5)),int(round(t.imag*1e5))) for t in y])
E
````

### TOOL RESULT  2026-12-28T14:21:09

````
0.08047005380675074
[(55888, 0), (-1, -25086), (-1, -55890), (-55888, 0)]
````

### TOOL CALL Bash  2026-12-28T14:21:16

````
command:
cd /WORK/PC-9012129; export OMP_NUM_THREADS=1
cat > out/src/witness.py <<'E'
"""Search for a state with small (H-H_min)/T^2 (search tool, not part of the proof). Usage: python3 -I witness.py SEED"""
import sys, os, time; seed = int(sys.argv[1]); d = os.path.dirname(os.path.abspath(__file__)); sys.argv = ['x', 'x', '0', '1']; sys.path.insert(0, d)
import numpy as np, search as S
from scipy.optimize import minimize
def f(v):
    y = v[:4]+1j*v[4:]; return (S.H(y)-S.HMIN)/max(1e-6, 1-(np.abs(S.ORB.conj()@y)**2).max()/np.vdot(y, y).real)
rng = np.random.default_rng(seed); b = None; t0 = time.time()
while time.time()-t0 < 20:
    r = minimize(f, rng.normal(size=8), method='BFGS'); r = minimize(f, r.x, method='Nelder-Mead', options={'maxiter': 2500})
    if r.fun > .01 and (b is None or r.fun < b.fun): b = r
y = b.x[:4]+1j*b.x[4:]; k = np.argmax(abs(y)); y *= abs(y[k])/y[k]; y /= np.linalg.norm(y)
print(b.fun, [(int(round(t.real*1e6)), int(round(t.imag*1e6))) for t in y])
E
for s in 1 2 3 4 5 6 7 8; do python3 -I out/src/witness.py $s & done; wait
````

### TOOL RESULT  2026-12-28T14:21:36

````
0.061653433800284846 [(-492, 443779), (443780, -375), (-15, 443780), (639671, 0)]
0.061651327937022424 [(639707, 0), (443762, 179), (443763, 98), (-443762, -17)]
0.061650545526623544 [(639616, 0), (-443806, -13), (-443806, -13), (-443806, 10)]
0.06165056674991609 [(-49, -443804), (-32, 443804), (639620, 0), (-443804, 15)]
0.061650749974651864 [(-13, -443819), (639588, 0), (-443819, 137), (-69, 443819)]
0.06165072808950736 [(639604, 0), (443812, 128), (443812, -34), (-443812, -37)]
0.06165059360323777 [(49, -443794), (-17, 443794), (639641, 0), (-443794, 28)]
0.061650929655612294 [(639614, 0), (-443807, -131), (-443807, 197), (-443807, -43)]
[1]   Done                    python3 -I out/src/witness.py $s
[4]   Done                    python3 -I out/src/witness.py $s
[8]+  Done                    python3 -I out/src/witness.py $s
[2]   Done                    python3 -I out/src/witness.py $s
[3]   Done                    python3 -I out/src/witness.py $s
[5]   Done                    python3 -I out/src/witness.py $s
[6]-  Done                    python3 -I out/src/witness.py $s
[7]+  Done                    python3 -I out/src/witness.py $s
````

### TOOL CALL Bash  2026-12-28T14:21:39

````
command:
cd /WORK/PC-9012129/out
sed -i 's/^WITNESS = None/WITNESS = ((639616, 0), (-443806, 0), (-443806, 0), (-443806, 0))/' verify.py
time python3 -I verify.py --jobs 8 --digits > ../runs/v1.log 2>&1; cut -c1-330 ../runs/v1.log | tail -40
````

### TOOL RESULT  2026-12-28T14:21:49

````
real	0m9.334s
user	0m33.918s
sys	0m0.511s
CLAIM 1: PASS  exact arithmetic: SIC, sum v v^* = 4N I, 96 monomial symmetries, domain reduction, pair AB = iBA acting transitively [0 s]
CLAIM 2: PASS  local lemma: growth constant 0.07 for trace distance <= 0.0121, tangential gradient <= 7.98e-46 [0 s]
CLAIM 3: PASS  cover: 718624 cells by the bound (0 fail), 4586 local (0 fail), 6058 outside (0 fail), 60 cells agree with 50 digits within 3.8e-13, width of ln <= 8.0e-13 [7 s]
CLAIM 4: FAIL  H_min in [2.3795273174310831649627034, 2.3795273174310831649627035] > 2.3795273174, W in [0, 1] nats, [0, 1] bits (with Theorem 1 of proof.md) [7 s]
2.37952731743108180722345144372667950830501045 2.37952731743108180722345144372667950830501045
0.39306140480869943044547704210602676399699009 0.39306140480869943044547704210602676399699009
0.567067739482360022874934848747933500339542774 0.567067739482360022874934848747933500339542774
CLAIM 5: PASS  48 minimising rays, squared trace distance between two of them >= 0.23, H >= H_min + T^2/20 (with Theorem 1 of proof.md) [7 s]
CLAIM 6: PASS  state with (H - H_min)/T^2 <= 0.0616505 < 0.0617, so 1/20 cannot be replaced by 0.0617 [7 s]
CONTROL: PASS  rejected: one changed sign in the SIC
CONTROL: PASS  rejected: cells with H_min raised to 2.3896
CONTROL: PASS  rejected: multipliers set to zero
CONTROL: PASS  rejected: tree with a split removed
CONTROL: PASS  rejected: a cell that is too large
CONTROL: PASS  rejected: the claim H_min >= 2.37952731744
CONTROL: PASS  rejected: a local growth constant of 0.2
SAMPLE: PASS  20000 random states in cells, smallest H - H_min - T^2/20 = 1.15e-05
RESULT: FAILURE [9 s]
````

### TOOL CALL Bash  2026-12-28T14:22:49

````
command:
cd /WORK/PC-9012129; export OMP_NUM_THREADS=1
cat > runs/patch.py <<'E'
p='out/verify.py';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('HMIN_LO, HMIN_HI = "2.3795273174310831649627034", "2.3795273174310831649627035"  # replaced by tested digits below','HMIN_LO, HMIN_HI = "2.3795273174310818072234514437266795", "2.3795273174310818072234514437266796"')
r('W_LO, W_HI = "0", "1"','W_LO, W_HI = "0.3930614048086994304454770421060267", "0.3930614048086994304454770421060268"')
r('BITS_LO, BITS_HI = "0", "1"','BITS_LO, BITS_HI = "0.5670677394823600228749348487479335", "0.5670677394823600228749348487479336"')
r('return M[8, 8], good, R','return M[8, 8], good, R, lam')
r('d, good, _ = s.pivots','d, good, _, _ = s.pivots')
r('d, _, R = C.pivots','d, _, R, lam = C.pivots')
r('q = mp_pivot(y[i], R[i], m[pick][i], tau, lam50(y[i])); gap = max(gap, abs(q-mpf(float(d.l[i])))); cmpok &= abs(q-mpf(float(d.l[i]))) < mpf("1e-9")',
  'q = mp_pivot(y[i], R[i], m[pick][i], tau, lam[i])-mpf(float(d.l[i])); gap = max(gap, q); cmpok &= 0 <= q < mpf("1e-9")')
r('best = None; tau = C.U+C.c*Tm[i]**2','tau = mpf(float(C.U))+mpf(float(C.c))*mpf(float(Tm[i]))**2')
r('            # multiplier lambda is recomputed here from the 50 digit gradient, the pivot is stationary enough to compare within 1e-6\n','            # the 50 digit pivot must lie above the certified lower bound, and close to it\n')
i=s.index('def lam50(y):');j=s.index('def local_control');s=s[:i]+s[j:]
r('float((L.h-L.l)[np.abs(L.l) > .1].max())','float((L.h-L.l)[(v > 1e-22) & (v < 1)].max())')
r('60 cells agree with 50 digits within %s, width of ln <= %.1e','60 random cells: 50 digit pivot above the certified one by at most %s, width of ln on [1e-22,1] <= %.1e')
r('"cells with H_min raised to 2.3896"','"cells with H_min raised to 2.3796"');r('U="2.3896"','U="2.3796"')
open(p,'w').write(s)
E
python3 -I runs/patch.py
cat > out/src/test_lemmas.py <<'E'
"""Random tests of the lemmas and of the whole statement. Shares no code with verify.py. Not part of the proof.
Usage: python3 -I test_lemmas.py CERTIFICATE SEED"""
import sys, itertools
import numpy as np
rng = np.random.default_rng(int(sys.argv[2])); s5 = np.sqrt(5); x = np.sqrt(2+s5); N = 5+s5; i = 1j
fam = [[(x,1,1,1),(x,1,-1,-1),(x,-1,1,-1),(x,-1,-1,1)],[(i,x,1,-i),(i,x,-1,i),(-i,x,1,i),(-i,x,-1,-i)],[(i,i,x,-1),(i,-i,x,1),(-i,i,x,1),(-i,-i,x,-1)],[(i,1,-i,x),(i,-1,i,x),(-i,1,i,x),(-i,-1,-i,x)]]
W = np.array(sum(fam, [])).conj()/np.sqrt(4*N); HM = 2.3795273174310818
def ent(y):
    p = np.abs(y @ W.T)**2/(np.abs(y)**2).sum(-1)[..., None]; return -(p*np.log(np.where(p > 0, p, 1))).sum(-1)
def minorant(c, d, R):
    """Lemma 3 in complex form"""
    z = W @ c; a = np.abs(z); dz = d @ W.T; la = np.log(np.where(a > 1e-15, a, 1)); H0 = (-2*a*a*la).sum()
    return H0+((-4*la-2)*(z.conj()*dz).real).sum(1)+.5*((-4*np.log(a+R/6)-6)*np.abs(dz)**2+4*(z.conj()*dz).imag**2/(a+R/6)**2).sum(1)
unit = lambda y: y/np.linalg.norm(y, axis=-1, keepdims=True); cg = lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)
worst = 9; wj = 9
for t in range(3000):
    c = unit(cg(4))
    if t % 3 == 0:                                  # centre with one, two or three probabilities equal to zero
        k = rng.choice(16, 1+t//3 % 3, replace=False); _, _, Vh = np.linalg.svd(W[k]); c = unit(Vh[len(k):].conj().T @ cg(4-len(k)))
    R = 10**rng.uniform(-3, .1); d = unit(cg(60, 4)); d *= R*rng.random((60, 1))**.2; y = unit(c+d); ph = y @ c.conj(); y *= (abs(ph)/ph)[:, None]
    d = y-c; ok = np.linalg.norm(d, axis=1) <= R; worst = min(worst, (ent(y)-minorant(c, d, R))[ok].min(initial=9))
    dl = (d @ c.conj()); assert np.abs(dl.real+np.linalg.norm(d, axis=1)**2/2).max() < 1e-12 and np.abs(dl.imag).max() < 1e-12
    assert np.abs(np.abs(d @ W.T)**2).max()/((np.abs(d)**2).sum(1).max()) <= .25+1e-12
print('Lemma 3: smallest H - minorant over 180000 pairs', worst)
# whole statement: random states -> reduced domain -> cell of the certificate -> stated inequality
G = []; key = lambda A: (np.abs(np.abs(A.conj() @ np.array(sum(fam, [])).T)**2/N**2-1) < 1e-9).any(1).all(); VV = np.array(sum(fam, []))
for pm in itertools.permutations(range(4)):
    for ph in itertools.product([1, 1j, -1, -1j], repeat=3):
        D = np.array((1,)+ph)
        for cj in (0, 1):
            if key((VV.conj() if cj else VV)[:, pm]*D): G.append((list(pm), D, cj))
star = unit(np.array([602077916226467577., 390066493367891803., -650442160269942918., 249550214761360204.])); O = np.array([star[p]*D for p, D, _ in G])
z = np.load(sys.argv[1]); codes = z['codes']; lo = np.array([[0,0,0,-1,-1,-1.]]); hi = np.ones((1, 6)); pos = 0; L = []; H = []; K = []
Y = np.concatenate([cg(3000, 4), star+cg(2000, 4)*10**rng.uniform(-4, 0, (2000, 1)), cg(500, 4)*(rng.random((500, 4)) < .6)+1e-9]); C6 = []
for y in Y:
    for p, D, cj in G:
        w = (y.conj() if cj else y)[p]*D
        if abs(w[0]) < abs(w).max()*(1-1e-15): continue
        c = w[1:]/w[0]
        if c[0].real >= 0 and c[0].imag >= 0 and c[1].real >= 0: C6.append([c[0].real, c[0].imag, c[1].real, c[1].imag, c[2].real, c[2].imag]); break
    else: raise SystemExit('state not reduced')
C6 = np.array(C6); own = np.zeros(len(C6), int); done = np.full(len(C6), -1)
while len(lo):                                      # follow the points through the tree
    cd = codes[pos:pos+len(lo)]; pos += len(lo); act = done < 0; done[act & (cd[own] > 0)] = cd[own][act & (cd[own] > 0)]
    new = np.cumsum(cd == 0)-1; w = cd == 0; l, h = lo[w], hi[w]; n = len(l); k = np.argmax(h-l, 1); j = np.arange(n); mid = (l[j, k]+h[j, k])/2
    act = done < 0; o = new[own[act]]; up = C6[act, k[o]] > mid[o]; own[act] = o+n*up; own[~act] = 0
    h1 = h.copy(); h1[j, k] = mid; l2 = l.copy(); l2[j, k] = mid; lo = np.concatenate([l, l2]); hi = np.concatenate([h1, h])
print('states by code of their cell (1 bound, 2 local, 3 outside):', np.bincount(done, minlength=4)[1:])
U = unit(Y); T2 = 1-(np.abs(U @ O.conj().T)**2).max(1); print('smallest (H - H_min)/T^2 for T > 1e-3:', ((ent(Y)-HM)/T2)[T2 > 1e-6].min(), ' smallest H - H_min - T^2/20:', (ent(Y)-HM-T2/20).min())
E
P=/TOOLS
(cd out; time python3 -I verify.py > check_output.txt 2>&1; echo exit $?) > runs/time.log 2>&1 &
for s in 1 2 3; do python3 -I out/src/test_lemmas.py out/certificate.npz $s > runs/tl$s.log 2>&1 & done
python3 -I $P/list_issues.py PC-9012129 | head -5
python3 -I $P/list_issues.py PC-9012129 --comments 12129 | tail -15 | cut -c1-600
python3 -I $P/read_paper.py 1402.0602 --lines 800-842
python3 -I $P/read_paper.py 0910.5784 --grep "dimension 4" | head -20
wait; cat runs/time.log; cut -c1-420 out/check_output.txt; tail -n 5 runs/tl?.log
````

### TOOL CALL WebSearch  2026-12-28T14:22:50

````
query:
minimum entropy SIC-POVM dimension 4 informational power global minimum proof 48 states computer-assisted

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T14:22:51

````
query:
informational power SIC measurement dimension four rigorous interval branch and bound Zenodo OR github.io OR github 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T14:22:52

````
query:
doctoral thesis entropy minimizers symmetric POVM SIC dimension 4 Wehrl entropy maximally informative ensembles stability global minimizer

mode:
standard
````

### TOOL RESULT  2026-12-28T14:23:22

````
0 issue(s) name PC-9012129
0 issue(s) name PC-9012129
  800: Holevo-Yuen-Ozawa bound [ 16 , 22 ] and the
  801: subentropy bound [ 23 ] ). For any POVM $\mathcal{P}=\{\Pi_{x}\}$, the subentropy of the ensemble $\mathcal{E}=\{\rho^{1/2}\Pi_{x}\rho^{1/2}\}$, for any normalized state
  802: $\rho$, is a lower bound on the informational power of
  803: $\mathcal{P}$, as it follows immediately from
  804: Lemma 1 (see also Refs. [ 24 , 25 ] ). Unfortunately, a general method to maximize over
  805: $\rho$, thus making such bound tighter, is not known.
  806: 
  807: We conclude our work by adding a few items to the long list
  808: of conjectures related to SIC ensembles and SIC POVMs. We
  809: start by noticing that in dimension $d\geq 4$ it is not
  810: clear whether the upper bounds in Theorem 2
  811: are tight or not. Nonetheless, some light can be shed by
  812: numerical optimization. Indeed, from the proof of
  813: Theorem 2 it follows that necessary
  814: condition for the upper bound in
  815: Eq. ( 5 ) to be tight is that the
  816: bound $H(Y|X{=}x)\geq\log(d(d+1)/2)$ is tight. Then, for
  817: the $16$ $Z_{4}\times Z_{4}$ covariant $4$-dimensional SIC
  818: POVMs listed in Ref. [ 31 ] , we numerically searched
  819: for the state $\rho_{x}$ minimizing the entropy
  820: $H(Y|X{=}x)$. We employed a steepest descent algorithm
  821: similar to that proposed in Ref. [ 24 ] for several
  822: ($>1000$) seed states chosen with uniform distribution. For
  823: any considered POVMs, the optimal state we found has
  824: $H(Y|X=x)\sim 3.433$, so the bound $H(Y|X=x)\geq\log 10\sim 3.322$ is not saturated. If a state saturating such
  825: bound does not exist, then the upper bound in
  826: Eq. ( 4 ) is not tight for $Z_{4}\times Z_{4}$ $4$-dimensional SIC POVM.
  827: 
  828: This rises another intriguing question: is the informational
  829: power the same for any SIC POVM in fixed dimension? And
  830: also: for any SIC POVM in arbitrary dimension, does there
  831: exist a maximally informative ensemble with average state
  832: $d^{-1}\openone$? Of course, the answer to this question
  833: would be affirmative if all SIC POVMs were proved to be
  834: covariant under the action of some discrete group. Moreover,
  835: if true, due to Lemmas 1
  836: and 2 , this would also imply an affirmative
  837: answer to the following question: is the informational power
  838: of any SIC POVM $\mathcal{P}=\{\Pi_{x}\}$ equal to the
  839: accessible information of the corresponding SIC ensemble
  840: $\mathcal{E}=\{d^{-1}\Pi_{x}\}$? We believe that these
  841: tantalizing open problems well deserve future investigation.
  842: 
[2]   Done                    python3 -I out/src/test_lemmas.py out/certificate.npz $s > runs/tl$s.log 2>&1
[3]-  Done                    python3 -I out/src/test_lemmas.py out/certificate.npz $s > runs/tl$s.log 2>&1
[4]+  Done                    python3 -I out/src/test_lemmas.py out/certificate.npz $s > runs/tl$s.log 2>&1
[1]+  Done                    ( cd out; time python3 -I verify.py > check_output.txt 2>&1; echo exit $? ) > runs/time.log 2>&1

real	0m33.071s
user	0m32.770s
sys	0m0.192s
exit 0
CLAIM 1: PASS  exact arithmetic: SIC, sum v v^* = 4N I, 96 monomial symmetries, domain reduction, pair AB = iBA acting transitively [0 s]
CLAIM 2: PASS  local lemma: growth constant 0.07 for trace distance <= 0.0121, tangential gradient <= 7.98e-46 [0 s]
CLAIM 3: PASS  cover: 718624 cells by the bound (0 fail), 4586 local (0 fail), 6058 outside (0 fail), 60 random cells: 50 digit pivot above the certified one by at most 3.8e-13, width of ln on [1e-22,1] <= 7.8e-14 [31 s]
CLAIM 4: PASS  H_min in [2.3795273174310818072234514437266795, 2.3795273174310818072234514437266796] > 2.3795273174, W in [0.3930614048086994304454770421060267, 0.3930614048086994304454770421060268] nats, [0.5670677394823600228749348487479335, 0.5670677394823600228749348487479336] bits (with Theorem 1 of proof.md) [31 s]
CLAIM 5: PASS  48 min
[... 1562 more characters cut ...]
````

### TOOL RESULT  2026-12-28T14:23:28

````
Web search results for query: "minimum entropy SIC-POVM dimension 4 informational power global minimum proof 48 states computer-assisted"

Links: [{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1402.0375"},{"title":"Highly symmetric POVMs and their informational power","url":"https://ar5iv.arxiv.org/html/1402.0375"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1701.01139.pdf"},{"title":"s11128 015 1157 z","url":"https://link.springer.com/doi/10.1007/s11128-015-1157-z"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1701.01139v1"},{"title":"# Highly symmetric POVMs and their informational power","url":"https://core.ac.uk/download/191512065.pdf"},{"title":"Maximally informative ensembles for SIC-POVMs in dimension 3","url":"https://ar5iv.labs.arxiv.org/html/1405.0052"},{"title":"Informational power of the Hoggar SIC-POVM","url":"https://arxiv.org/pdf/1512.01735"},{"title":"Maximally informative ensembles for SIC-POVMs in dimension 3","url":"https://arxiv.org/pdf/1405.0052"},{"title":"Informational power of quantum measurements","url":"https://arxiv.org/pdf/1103.1972"}]

The search didn't turn up a proof for the dimension-4 case, so I can't confirm whether a computer-assisted minimum-entropy result with 48 states exists. What it did return is the surrounding literature.

- **Known cases:** Informational power of SIC-POVMs has been worked out analytically for dimension two and dimension three, plus the Hoggar SIC-POVM in dimension eight. One source lists these as the main solved cases for all highly symmetric POVMs in dimension two, seven sporadic measurements, including the 'tetrahedral' SIC-POVM, and one infinite series, the SIC-POVMs in dimension three, and the POVMs consisting of four MUBs, again in dimension three.
- **Dimension three method:** The dimension-three minimization used a Hermite interpolation technique on the Shannon entropy function. Its authors state that the same method works also for a POVM consisting of four MUBs, again in dimension three, as well as for the 64 Hoggar lines HS SIC-POVM in dimension eight.
- **Dimension four:** None of the results I found addresses dimension four, and none mentions 48 states or a computer-assisted proof.
- **Related general result:** For pure pre-measurement states, the maximum value of H for pure pre-measurement states is equal to ((d-1)/d)ln(d+1) for an arbitrary SIC-POVM. This concerns the maximum rather than the minimum entropy.

To settle the dimension-4 question, a search on the specific claim (for example, the source paper's title or authors) would be needed.


````

### TOOL RESULT  2026-12-28T14:23:28

````
Web search results for query: "informational power SIC measurement dimension four rigorous interval branch and bound Zenodo OR github.io OR github 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1402.0602v1"},{"title":"Tight Bounds on Accessible Information and Informational Power","url":"https://ar5iv.arxiv.org/html/1402.0602"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1402.0602"},{"title":"Elicitation of the parameters of a multi-criteria sorting model","url":"https://arxiv.org/pdf/2611.13062"},{"title":"Certified Global Minima for a Benchmark of Difficult Optimization Problems","url":"https://arxiv.org/pdf/2003.09867"},{"title":"Efficient method of identifying non-solution or non-optimal regions of the domain of a function","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7076516"},{"title":"Hybridization of interval methods and evolutionary algorithms for solving difficult optimization problems","url":"https://arxiv.org/pdf/2001.11465"},{"title":"Pseudo-random interval arithmetic sampling techniques in computer graphics","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8952977"},{"title":"# Adaptive use of extended systems for the efficient verified solution of nonlinear systems","url":"https://elekpub.bib.uni-wuppertal.de/ubwhsmig/download/pdf/3554083"},{"title":"Counterexamples to the Markovity Conjecture for the Two-Receiver Broadcast Channel","url":"https://arxiv.org/pdf/2608.13170"}]

The search found background on SIC informational power, but nothing on a rigorous interval branch-and-bound computation for dimension four, and no Zenodo, github.io, or GitHub 2026 results.

- **Closest match:** Dall'Arno, Buscemi and Ozawa's 2014 paper "Tight Bounds on Accessible Information and Informational Power" (arXiv:1402.0602). It gives upper and lower bounds on informational power that depend only on the system dimension. In the case of symmetric informationally complete (SIC) ensembles and measurements, stronger bounds are provided and their tightness proved for qubits and qutrits. Dimension four is not covered there.
- **Interval branch-and-bound background:** Several results describe the general method. One explains that these algorithms split the initial search-space into subspaces (branching) on which an interval extension is evaluated (bounding). A 2026 arXiv paper on counterexamples for a broadcast channel uses interval branch-and-bound to certify a bound, but it is unrelated to SIC measurements.
- **Gap:** I did not find the dimension-four computation you asked about. A search restricted to Zenodo, github.io, or GitHub, or one using the exact title or author names, may surface it.


````

### TOOL RESULT  2026-12-28T14:23:29

````
Web search results for query: "doctoral thesis entropy minimizers symmetric POVM SIC dimension 4 Wehrl entropy maximally informative ensembles stability global minimizer"

Links: [{"title":"Highly symmetric POVMs and their informational power","url":"https://ar5iv.arxiv.org/html/1402.0375"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1402.0375"},{"title":"s11128 015 1157 z","url":"https://link.springer.com/doi/10.1007/s11128-015-1157-z"},{"title":"s11128 015 1157 z","url":"https://link.springer.com/article/10.1007/s11128-015-1157-z"},{"title":"# Highly symmetric POVMs and their informational power","url":"https://core.ac.uk/download/191512065.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1701.01139v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1701.01139.pdf"},{"title":"Pure states of maximum uncertainty with respect to a given POVM","url":"https://arxiv.org/pdf/1701.01139"},{"title":"Highly symmetric POVMs and their informational power","url":"https://arxiv.org/pdf/1402.0375"},{"title":"Studies of symmetries that give special quantum states the \"right to exist\"","url":"https://arxiv.org/pdf/1508.02703"}]

The search didn't turn up a doctoral thesis on dimension-4 SIC-POVMs. The closest material is work by Słomczyński and Szymusiak on entropy minimization for symmetric POVMs, which covers dimensions 2 and 3 and some higher cases but not dimension 4 specifically.

- **Qubit classification and minimizers:** The 2014 arXiv paper on highly symmetric POVMs classifies the dimension-two cases and finds that the entropy is minimal, and relative entropy maximal, when the input state is orthogonal to one of the POVM's states. Their Bloch sphere representations must be one of the five Platonic solids, the two quasiregular Archimedean solids, or an infinite series of regular polygons. For these POVMs, the entropy is minimal only when the input state is orthogonal to one of the POVM states.
- **Global minimality method:** The authors identify inert states orthogonal to the POVM elements as local minima of the entropy. To prove these minima are indeed global, they look for a simpler polynomial Sym(S)-invariant function. The method relies on invariant polynomials for finite groups, which is well known for d=2.
- **Higher dimensions:** The authors say the method is not confined to qubits and works in higher dimensions for some important cases, though for dimension 3 or larger it is harder to apply. A related paper states that the same approach also works for four MUBs in dimension three and for the 64 Hoggar lines HS SIC-POVM in dimension eight. Their earlier work used the technique to find the minimum of the entropy for group covariant SIC-POVMs in dimension 3, including the Hesse HS SIC-POVM.
- **Wehrl link:** The relative entropy of a symmetric POVM is tied to the Wehrl entropy. Wehrl defined this quantity for harmonic oscillator coherent states, and Lieb later proved that the minimum Wehrl entropy is attained at the coherent states themselves.
- **Related SIC results:** A later paper by Szymusiak treats the opposite problem, maximizing entropy over pure states. It solves this for all highly symmetric POVMs in dimension 2 and, quite surprisingly, for all SIC-POVMs in any dimension, assuming they exist.

The main sources for the dimension-4 question are likely the Słomczyński–Szymusiak papers and their follow-up literature, but I couldn't confirm a dimension-4 result or a thesis. A targeted search for the thesis title or the dimension-4 SIC entropy results would be the next step.


````

### TOOL CALL Bash  2026-12-28T14:23:38

````
command:
cd /WORK/PC-9012129; P=/TOOLS
for g in "256" "exhaustive" "Zauner" ; do echo "== 0910.5784 $g"; python3 -I $P/read_paper.py 0910.5784 --grep "$g" | cut -c1-300 | head -14; done
for g in "256" "16 SIC" "d=4" "single orbit"; do echo "== 0412001 $g"; python3 -I $P/read_paper.py quant-ph/0412001 --grep "$g" | cut -c1-300 | head -12; done
echo == 1402.0602 ref; python3 -I $P/read_paper.py 1402.0602 --grep "31" | cut -c1-300 | tail -5
echo; ls -la dl/sic4; for a in 1402.0602 1405.0052 1512.01735; do echo "== $a"; python3 -I $P/list_citing.py $a --grep entropy,informational,dimension,SIC | cut -c1-160 | head -22; done
````

### TOOL CALL WebSearch  2026-12-28T14:23:39

````
query:
Weyl-Heisenberg covariant SIC dimension 4 exactly 256 fiducial vectors 16 SICs single orbit extended Clifford group complete classification proof

mode:
standard
````

### TOOL RESULT  2026-12-28T14:24:57

````
== 0910.5784 256
 1059: +.25929045256771852078026485102389005924e-1-.61818565358725028054369718839861773256e+0i
 1070: -.73257376345202406703328501070945226290e-1-.10603759291025605066417926940588166460e+0i
 1107: -.13778046188880458687003514835506392599e+0-.97159892597566843432251025631408585475e-1i
 1110: -.22319637693847097272339394416978714002e+0+.97159892597566843432251025631408585475e-1i
 1133: +.23853605695729570773167018546354663503e+0+.24876881139569911111619017146256733837e+0i
 1144: -.17785864708786376233917898425680391093e+0-.43230729645018202253349656633624568819e+0i
 1146: +.22272569869300873446158985546071031827e+0-.40414392797843934123873120336192273728e-1i
 1195: +.12729286810836174924775467256338911821e+0+.10200767160340875591417375804944366989e+0i
 1196: +.25804156341186805696931919231881993370e+0+.20681556803470142563561849426277833470e+0i
 1212: -.12009654077713819134143876592561012423e+0-.13351599494899912500473954857353447658e+0i
 1224: -.62680678139087422514554165111377203973e-1+.25682065102239382300287086808336349232e+0i
 1239: -.21964847414473355427657487400807669790e+0-.21590125426820968275223542565111189767e+0i
 1241: -.26740872033155542297022179898225407837e+0-.39482901259123915637425392566118196787e+0i
 1261: -.11035884449093360442099289256206699718e-1+.69546913483062721989545072470777862392e-1i
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 70, in main
    print("%5d: %s" % (i, l[:300]))
BrokenPipeError: [Errno 32] Broken pipe
== 0910.5784 exhaustive
  389: Those listed in the appendix generate unique orbits. Moreover, we are confident that this list is complete for $d\leq 50$, where the computer search was exhaustive. 3
== 0910.5784 Zauner
   41: Interest in sets of equiangular lines began at least 60 years ago [ 1 , 2 , 3 , 4 , 5 ] and continues to this day [ 6 ] . In this article we report on a new computer study of what has now become one of the most urgent unanswered questions: Do there exist $d^{2}$ equiangular lines, the maximum
  142: To bolster this conjecture, such Weyl-Heisenberg covariant SIC-POVMs were found with high numerical precision in all dimensions $d\leq 45$. Unbeknownst to the authors of ref. [ 7 ] , however, a stronger conjecture had already been put forward by Gerhard Zauner in his doctoral dissertation [ 3
  149: ###### Conjecture III.1 (Zauner [ 31 ] ) .
  265: fulfill the decomposition $F=F_{1}F_{2}$. In odd dimensions, eq. ( 27 ) is equivalent to eq. ( 22 ). In all dimensions, now choosing $\xi=0$ in eq. ( 13 ), Zauner’s matrix is ${Z}=C_{{({{F_{z}}}\mspace{1mu}|\mspace{1mu}{0})}}$, where
  425: In agreement with Appleby’s analysis [ 9 ] of the previous solutions [ 7 ] , in dimensions $d>3$ each stabiliser of the new solutions is a cyclic group of order a multiple of 3, and the vast majority, up to group conjugacy, have the symmetry described by Zauner’s order-3 unitary ${[{{F_{z
  444: ${\operatorname{tr}}(F)=-1{\>(\operatorname{mod}\,d)}$ and $F\neq I$. Note that Zauner’s unitary
  469: stabilises the solutions indicated. As with Zauner’s symmetry, the reason for these extra symmetries is unknown, but their existence assists the discovery of new analytical solutions.
  471: In table we list the total number of fiducial vectors stabilised by Zauner’s unitary matrix ${Z}\in{[{{F_{z}}}\mspace{1mu}|\mspace{1mu}{0}]}$ in terms of fiducial-vector orbits. The number of fiducial vectors contained in each ${Z}$-eigenspace is also given ($\mathcal{Z}_{k}$ is as defined 
  525: by Zauner [ 31 ] for dimensions $d=2,3,4,5$, together with a
  536: an eigenspace of a prescribed symmetry, for example, the Zauner matrix
  718: the Zauner matrix, and they are defined over the same number field
  760: Zauner [ 31 ] , that maximal sets of $d^{2}$ equiangular lines
  764: SIC-POVMs [ 7 ] , Zauner’s conjecture remains open to this
  771: confirm Zauner’s conjecture in all such di
[... 4018 more characters cut ...]
````

### TOOL RESULT  2026-12-28T14:25:04

````
Web search results for query: "Weyl-Heisenberg covariant SIC dimension 4 exactly 256 fiducial vectors 16 SICs single orbit extended Clifford group complete classification proof"

Links: [{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2401.11026v1"},{"title":"research.sabanciuniv.edu","url":"https://research.sabanciuniv.edu/id/eprint/49628/"},{"title":"Group Theoretical Classification of SIC-POVMs","url":"https://arxiv.org/pdf/2401.11026"},{"title":"Generating Ray Class Fields of Real Quadratic Fields","url":"https://ar5iv.arxiv.org/html/1604.06098"},{"title":"digital.wpi.edu","url":"https://digital.wpi.edu/downloads/n870zs08q?locale=en"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1703.03993"},{"title":"STATES THAT ARE FAR FROM","url":"https://ar5iv.labs.arxiv.org/html/1412.8181"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2407.08048v4"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1703.03993"},{"title":"On discrete structures in finite Hilbert spaces","url":"https://arxiv.org/pdf/1701.07902"}]

The search didn't surface any source confirming the specific claims in your query (256 fiducial vectors, 16 SICs in a single orbit, or a complete proof for dimension 4). What it does show is that the dimension-4 classification rests on numerical evidence rather than a proof.

- **Completeness is numerical, not proven.** One paper says the completeness of the dimension-4 classification depends on the numerical work of Scott and Grassl, who identified the Weyl-Heisenberg covariant SICs with high probability. The completeness of the classification hinges on the numerical work of Scott and Grassl [27], who have with high probability identified all the (Weyl-Heisenberg covariant) SICs in these dimensions.
- **Dimension 3 is the proven case.** In the case of dimension 3, it has been proven that all SIC-POVMs are Weyl-Heisenberg group covariant. A separate paper credits Hughston with analytically proving equivalence of all solutions in dimension 3.
- **Dimensions 4 to 6 form one class of Gram matrices.** A 2024 paper by Samuel and Gedik (Journal of Physics A) reports that in dimensions 4-6, All constructed solutions belonged to a single equivalence class of Gram matrices whereas in dimension 7, we find two distinct families of SIC-POVMs. This is a numerical finding, not a completeness proof.
- **Scott and Grassl's list.** Their putative complete list covers dimensions up to 50, and they state the list is therefore believed complete in these dimensions for Weyl-Heisenberg covariant SICs with the known principal symmetries. Their wording is "believed" and "putative," so this is not a proof.
- **Fiducial vector orbits.** Each fiducial vector generates an orbit of related fiducial vectors under the extended Clifford group, and the known orbits are tabulated by dimension (the source does not give the dimension-4 count).

For a precise count of fiducial vectors or SICs in dimension 4, I'd need a more targeted search of the Scott–Grassl paper (arXiv 0910.5796, "SIC-POVMs: A new computer study") or the Appleby, Flammia, McConnell and Yard work on SICs and the extended Clifford group.


````

### TOOL CALL Bash  2026-12-28T14:25:08

````
command:
cd /WORK/PC-9012129; P=/TOOLS
python3 -I $P/read_paper.py quant-ph/0412001 --lines 2478-2498; python3 -I $P/read_paper.py 0910.5784 --lines 385-392 | cut -c1-500
grep -n -i "theorem\|abstract" dl/sic4/sic4.tex | head -20
````

### TOOL RESULT  2026-12-28T14:25:08

````
2478: $[A_{4},\boldsymbol{\chi}_{4}]^{2}=\left[\begin{pmatrix}0&1\\
 2479: -1&3\end{pmatrix},\begin{pmatrix}0\\
 2480: 2\end{pmatrix}\right]=\left[\begin{pmatrix}0&1\\
 2481: -1&-1\end{pmatrix},\begin{pmatrix}0\\
 2482: 0\end{pmatrix}\right]$
 2483: 
 2484: (153)
 2485: 
 2486: is canonical order $3$ (where we used
 2487: Eq. ( 81 ) to obtain the last expression on the right hand
 2488: side).
 2489: 
 2490: It follows from Lemmas 5 and 6 that
 2491: the group $\EC(4)/\Cc(4)$ is of order $1536$. So the orbit generated by
 2492: $|\psi_{4}\rangle$ contains $1536\div 6=256$ fiducial vectors, constituting $256\div 16=16$ SIC-POVMs. It was shown by RBSC that there are only $16$
 2493: SIC-POVMs in dimension $4$. We conclude that the fiducial vectors all
 2494: lie on a single orbit of the extended Clifford group.
 2495: 
 2496: ### Dimension 5
 2497: 
 2498: Let $|\psi_{5}\rangle$ be RBSC’s numerical vector in
  385: $\displaystyle:$ $\textstyle:$ $\scriptstyle:$ $\scriptscriptstyle:$ $\displaystyle\mathrel{\mathchoice{\vbox{\hbox{$ $}}}{\vbox{\hbox{$ $}}}{\vbox{\hbox{$ $}}}{\vbox{\hbox{$ $}}}{=}}\{U{|\phi\rangle\langle\phi|}U^{{\dagger}}\}_{U\in{\operatorname{EC}}(d)}\>.$
  386: 
  387: (45)
  388: 
  389: Those listed in the appendix generate unique orbits. Moreover, we are confident that this list is complete for $d\leq 50$, where the computer search was exhaustive. 3
  390: 
  391: In table we list the total number of unique Weyl-Heisenberg SIC-POVMs in each dimension in terms of orbits of fiducial vectors. Note that the length of each orbit will be $|{\operatorname{PEC}}(d)|$, unless there is a symmetry present in $\phi$, described by its stabiliser
  392: 
22:\newtheorem{theorem}{Theorem}[section]
23:\newtheorem{lemma}[theorem]{Lemma}
24:\newtheorem{proposition}[theorem]{Proposition}
25:\newtheorem{corollary}[theorem]{Corollary}
26:\newtheorem{certificate}[theorem]{Certificate}
53:\begin{abstract}
66:\end{abstract}
77:\begin{theorem}\label{thm:main}
86:\end{theorem}
129:samples all matched the known solution. Theorem~\ref{thm:main}
149:SIC up to a unitary transformation \cite[Theorem~3]{aff}. See also
150:the complete-graph case of Chien and Waldron \cite[Theorem~2.2]{chien}.
187:Under the hypotheses of Theorem~\ref{thm:main}, $c=1/5$, $G^2=4G$,
662:\begin{proof}[Proof of Theorem~\ref{thm:main} given Lemma~\ref{lem:gram}]
692:of Theorem~\ref{thm:main}, using $U^\dagger XU$ and $U^\dagger YU$
1065:Theorem~\ref{thm:main}.
1071:\src{Sic4/Example}{Sic4.standard}. Theorem~\ref{thm:main} is
````

### TOOL CALL WebSearch  2026-12-28T14:25:08

````
query:
Szymusiak "Pure states of minimum and maximum uncertainty for SIC-POVMs"

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T14:25:09

````
query:
entropy of SIC measurement lower bound stability minimizers "dimension 4" OR "ququart" SIC-POVM accessible information 0.567 bits OR 3.433 bits

mode:
extended
````

### TOOL RESULT  2026-12-28T14:25:13

````
Web search results for query: "Szymusiak "Pure states of minimum and maximum uncertainty for SIC-POVMs""

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1701.01139v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1701.01139.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1701.01139v1"},{"title":"Pure states of maximum uncertainty with respect to a given POVM","url":"https://arxiv.org/pdf/1701.01139"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1701.01139v1"},{"title":"Highly symmetric POVMs and their informational power","url":"https://ar5iv.arxiv.org/html/1402.0375"},{"title":"Maximally informative ensembles for SIC-POVMs in dimension 3","url":"https://arxiv.org/pdf/1405.0052"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1402.0375"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/0707.2071"},{"title":"42 Szymusiak","url":"https://qipconference.org/2015/posters/42-Szymusiak.pdf"}]

I found the poster by that title, plus a closely related paper by the same author.

- **The exact title:** A QIP 2015 poster titled "Pure states of minimum and maximum uncertainty for SIC-POVMs" by Anna Szymusiak (Jagiellonian University). It addresses which pure states give the least and most uncertain measurement outcomes, and presents a solution for 3-dimensional group-covariant (Weyl-Heisenberg) SIC-POVMs. The poster shows that the minimum relative entropy, and therefore the maximum entropy, over pure states of a SIC-POVM is always attained in its main result. The poster is a short abstract, so I could not confirm the full argument from it.
- **Related paper:** "Pure states of maximum uncertainty with respect to a given POVM" (arXiv:1701.01139, v1 2017, v2 2018). Its abstract says the author finds these maximizers for all highly symmetric POVMs in dimension 2, and for all SIC-POVMs in any dimension.
- **Earlier paper:** "Maximally informative ensembles for SIC-POVMs in dimension 3" (arXiv:1405.0052) treats the minimizers of Shannon entropy for the same class of 3-dimensional SIC-POVMs, giving a characterization of such ensembles in both geometric and algebraic terms.

Search results did not include the poster's full text, so details beyond these abstracts are unverified.


````

### TOOL RESULT  2026-12-28T14:25:15

````
Web search results for query: "entropy of SIC measurement lower bound stability minimizers "dimension 4" OR "ququart" SIC-POVM accessible information 0.567 bits OR 3.433 bits"

Links: [{"title":"(PDF) Maximally informative ensembles for SIC-POVMs in dimension 3","url":"https://www.researchgate.net/publication/262029811_Maximally_informative_ensembles_for_SIC-POVMs_in_dimension_3"},{"title":"Maximally informative ensembles for SIC-POVMs in dimension 3","url":"https://arxiv.org/html/1405.0052.pdf"},{"title":"Notes on general SIC-POVMs","url":"https://arxiv.org/html/1307.2334"},{"title":"(PDF) Notes on general SIC-POVMs","url":"https://www.academia.edu/80570470/Notes_on_general_SIC_POVMs"},{"title":"Uncertainty relations for MUBs and SIC-POVMs in terms of generalized entropies","url":"https://arxiv.org/pdf/1303.4467"},{"title":"Notes on general SIC-POVMs - Science Explorer Abstract","url":"https://ui.adsabs.harvard.edu/abs/2014PhyS...89h5101R/abstract"},{"title":"Maximally informative ensembles for SIC-POVMs in dimension 3","url":"https://arxiv.org/pdf/1405.0052"},{"title":"Notes on general SIC-POVMs","url":"https://www.arxiv-vanity.com/papers/1307.2334/"},{"title":"arXiv:1701.01139v2 [quant-ph] 16 Jan 2018 Pure states of maximum uncertainty","url":"https://arxiv.org/pdf/1701.01139"}]

The search didn't turn up anything specific to dimension 4 (ququarts) or to the 0.567 or 3.433 bit figures. The results cover dimension 3 and general-dimension bounds.

- **Dimension 3 minimizers:** A paper on maximally informative SIC-POVMs in dimension 3 shows the entropy's lower bound is ln 6 and that some three out of nine vectors are linearly dependent in the Theorem 1 setting. It also states that all global minimizers (resp. maximizers) are of this form.
- **General dimension:** A separate paper reports that the minimum relative entropy (and so maximum entropy) of a SIC-POVM is always attained at the states constituting this SIC-POVM. It adds that the minimal configurations can be nicely described for any dimension, while the maximal ones show no visible pattern.
- **General lower bounds:** Other results give state-dependent lower bounds on Rényi and Tsallis entropies of SIC-POVM outcome distributions, plus a min-entropy bound, but none is tied to the specific numbers in your query.

No source in these results addresses the d=4 case or the 0.567/3.433 bit values, so those would need a different search, such as the original Renes-style SIC entropy papers or the dimension-4 SIC literature.


````

### TOOL CALL Bash  2026-12-28T14:27:05

````
command:
cd /WORK/PC-9012129; date -u
cat > out/proof.md <<'E'
# The minimum output entropy of a SIC measurement in dimension 4

## 1. Setting and result

Let $x=\sqrt{2+\sqrt5}$ and $N=5+\sqrt5=x^2+3$. Let $v_1,\dots,v_{16}\in\mathbb C^4$ be the vectors of the question. For a unit vector $\psi$ put
$z_k=\langle v_k|\psi\rangle/\sqrt{4N}$, $p_k=|z_k|^2$ and $H(\psi)=-\sum_k p_k\ln p_k$ with $0\ln0=0$.
For two rays let $T(\psi,\phi)=\sqrt{1-|\langle\psi|\phi\rangle|^2}$. This is the trace distance of the two pure states, so it is a metric.
It equals $\sin\theta$, where $\theta\in[0,\pi/2]$ is the angle between the rays.

Let $\hat\psi$ be the normalized real vector with entries proportional to the four integers `PSI` in `verify.py`. It is close to (0.602077916, 0.390066493, -0.650442160, 0.249550215).

**Theorem 1.**

(a) $H_{\min}=\min_\psi H(\psi)$ lies in $[2.3795273174310818072234514437266795,\ 2.3795273174310818072234514437266796]$ nats. In particular every unit vector satisfies $H(\psi)\ge2.3795273174$. The answer to the question is yes.

(b) The minimum is attained at exactly 48 rays $\phi_1,\dots,\phi_{48}$. They form one orbit of the 96 symmetries of Lemma 2. One of them is a real vector $\phi$ with $|\phi-\hat\psi|<10^{-30}$. Each of the 48 rays is fixed by an antiunitary symmetry. Two different ones satisfy $T^2\ge0.23$.

(c) For every unit vector $\psi$, $\ H(\psi)\ \ge\ H_{\min}+\frac1{20}\min_jT(\psi,\phi_j)^2$.

(d) The constant $\frac1{20}$ in (c) cannot be replaced by $0.0617$.

(e) The informational power is $W=\ln16-H_{\min}\in[0.3930614048086994304454770421060267,\ 0.3930614048086994304454770421060268]$ nats, which is between $0.5670677394823600228749348487479335$ and $0.5670677394823600228749348487479336$ bits.

The proof is computer-assisted. Sections 2 to 6 contain the mathematics. The finite computations are done by `verify.py` with exact or outward-rounded arithmetic. Section 7 lists what is computed and where.

## 2. Exact facts

**Lemma 1.** $\langle v_k|v_k\rangle=N$, $|\langle v_j|v_k\rangle|^2=N^2/5$ for $j\ne k$, and $\sum_k|v_k\rangle\langle v_k|=4N\,I$. Hence for every $\delta\in\mathbb C^4$ the numbers $w_k=\langle v_k|\delta\rangle/\sqrt{4N}$ satisfy $\sum_k|w_k|^2=|\delta|^2$ and $|w_k|\le|\delta|/2$.

*Proof.* Since $\sqrt5=x^2-2$, we have $x^4=9+4\sqrt5=4x^2+1$, $N=x^2+3$ and $N^2/5=(30+10\sqrt5)/5=6+2\sqrt5=2x^2+2$. All inner products are polynomials in $x$ with Gaussian integer coefficients. Claim 1 reduces them modulo $x^4-4x^2-1$ and compares coefficients. Equality of the coefficients implies equality of the numbers. The two consequences follow from the frame identity and from the Cauchy-Schwarz inequality with $|v_k|/\sqrt{4N}=1/2$. ∎

**Lemma 2.** Consider the maps $(g\psi)_j=i^{a_j}\psi_{\pi(j)}$, or the same with $\psi$ conjugated first, where $\pi$ is a permutation and $a_0=0$. Exactly 96 of them permute the 16 rays $\mathbb Cv_k$. They include $\mathrm{diag}(1,-1,1,-1)$, $\mathrm{diag}(1,1,-1,-1)$ and complex conjugation, and for each $m$ a unitary one with $(g\psi)_0=\psi_m$. There are two unitary ones $A,B$ with $AB=iBA$ such that the 16 products $A^aB^b$, $0\le a,b\le3$, map $v_1$ to all 16 rays. For every such $g$, $H(g\psi)=H(\psi)$ and $T(g\psi,g\phi)=T(\psi,\phi)$.

*Proof.* Claim 1 enumerates all $24\cdot64\cdot2$ maps exactly, with entries stored as $x^ei^k$. The two invariances hold because $g$ is unitary or antiunitary, so it preserves $|\langle\cdot|\cdot\rangle|$, and it permutes the rays of the $v_k$, which all have the same norm. ∎

**Lemma 3 (reduced domain).** Every ray has an image under the 96 symmetries of the form $(1,c_1,c_2,c_3)$ with $|c_j|\le1$, $\mathrm{Re}\,c_1\ge0$, $\mathrm{Im}\,c_1\ge0$, $\mathrm{Re}\,c_2\ge0$.

*Proof.* Move a coordinate of largest modulus to position 0 and divide by it. Then $|c_j|\le1$. The map $\mathrm{diag}(1,1,-1,-1)$ changes the signs of $c_2,c_3$ and keeps $c_1$. The map $\mathrm{diag}(1,-1,1,-1)$ changes the signs of $c_1,c_3$ and keeps $c_2$. Conjugation changes the signs of the imaginary parts and keeps the real parts. So first make $\mathrm{Re}\,c_1\ge0$ with the second map, then $\mathrm{Re}\,c_2\ge0$ with the first, then $\mathrm{Im}\,c_1\ge0$ with conjugation. Each step keeps what was reached before. ∎

**Lemma 4 (informational power).** $W=\ln16-H_{\min}$.

*Proof.* Let an ensemble have weights $q_i$ and states $\rho_i$. The mutual information is $H(Y)-\sum_iq_iH(Y|i)$. Here $H(Y)\le\ln16$. The entropy of the outcomes is concave in the state, so $H(Y|i)\ge H_{\min}$. This gives $W\le\ln16-H_{\min}$. For the converse take a minimizer $\phi$ and the 16 states $A^aB^b\phi$ with equal weights. Each has entropy $H_{\min}$. Let $\bar\rho$ be their average. The powers $A^4$ and $B^4$ commute with $A$ and $B$, because $i^4=1$. The pair $A,B$ is irreducible on $\mathbb C^4$: on an invariant subspace, $B$ maps an eigenvector of $A$ with eigenvalue $\alpha$ to one with eigenvalue $i\alpha$, so $A$ has at least four different eigenvalues there. By Schur's lemma $A^4$ and $B^4$ are scalars, so conjugation by $A$ or $B$ permutes the 16 states and $\bar\rho$ commutes with $A$ and $B$. Hence $\bar\rho=I/4$. All outcome probabilities are then $|v_k|^2/(4\cdot4N)=1/16$, and $H(Y)=\ln16$. ∎

## 3. A quadratic lower bound on a ball

For $z\in\mathbb C=\mathbb R^2$ put $F(z)=-|z|^2\ln|z|^2$ and $F(0)=0$. Then $H(\psi)=\sum_kF(z_k)$.

**Lemma 5.** Let $\psi_0$ be a unit vector, $z_k$ its amplitudes and $a_k=|z_k|$. Let $R>0$ and $|\delta|\le R$, such that $\psi_0+\delta$ is a unit vector. Put $w_k=\langle v_k|\delta\rangle/\sqrt{4N}$. Then
$$H(\psi_0+\delta)\ \ge\ H(\psi_0)+\sum_k(-4\ln a_k-2)\,\mathrm{Re}(\bar z_kw_k)+\frac12\sum_k\Big[\big(-4\ln(a_k+\tfrac R6)-6\big)|w_k|^2+\frac{4\,(\mathrm{Im}\,\bar z_kw_k)^2}{(a_k+R/6)^2}\Big].$$
Terms of the first sum with $a_k=0$ are zero.

*Proof.* Fix $k$ and drop the index. If $w=0$ there is nothing to show. Let $\rho=|z|$, so $F=-2\rho^2\ln\rho$. As a function of $\rho$ its derivatives are $f'=-4\rho\ln\rho-2\rho$ and $f''=-4\ln\rho-6$. For $z\ne0$ the Hessian in $\mathbb R^2$ is $f''rr^T+(f'/\rho)nn^T$ with the radial unit vector $r$ and the tangential unit vector $n$. This equals $(-4\ln\rho-6)I+4nn^T$. The gradient is $(-4\ln\rho-2)z$, and it extends continuously by $0$ to $z=0$, so $F$ is $C^1$.

Let $h(s)=F(z+sw)$ for $0\le s\le1$. The segment meets $0$ for at most one $s$. Away from it $h$ is smooth, and near it $|h''|$ is at most a constant times $1+|\ln|s-s_*||$, which is integrable. So $h'$ is absolutely continuous and Taylor's formula holds with integral remainder, $h(1)=h(0)+h'(0)+\frac12\int_0^12(1-s)h''(s)\,ds$.

Put $e=R/2$. By Lemma 1, $|w|\le e$, so $\rho(s)=|z+sw|\le a+se$. The tangential component of $w$ at $z+sw$ has the square $(\mathrm{Im}\,\overline{(z+sw)}w)^2/\rho(s)^2=(\mathrm{Im}\,\bar zw)^2/\rho(s)^2$, because $\mathrm{Im}(s\bar ww)=0$. So
$$h''(s)\ \ge\ \big(-4\ln(a+se)-6\big)|w|^2+4(\mathrm{Im}\,\bar zw)^2/(a+se)^2 .$$
For $a=0$ the last term is zero. The weight $2(1-s)$ is a probability density on $[0,1]$ with mean $1/3$. The function $\ln(a+se)$ is concave in $s$ and $(a+se)^{-2}$ is convex in $s$. Jensen's inequality bounds the average of the first by $\ln(a+e/3)$ from above and the average of the second by $(a+e/3)^{-2}$ from below. Finally $e/3=R/6$. Sum over $k$. ∎

**Constraints on $\delta$.** Let $\psi$ be a unit vector with angle $\theta$ to $\psi_0$. Choose its phase so that $\langle\psi_0|\psi\rangle=\cos\theta\ge0$, and put $\delta=\psi-\psi_0$. Then
$$\mathrm{Im}\langle\psi_0|\delta\rangle=0,\qquad\mathrm{Re}\langle\psi_0|\delta\rangle=\cos\theta-1=-\tfrac12|\delta|^2,\qquad|\delta|^2=2(1-\cos\theta)=\frac{2\sin^2\theta}{1+\sqrt{1-\sin^2\theta}} .\tag{1}$$
The last expression increases with $\sin\theta$. If $|\delta|\le R$, then also $(\mathrm{Re}\langle\psi_0|\delta\rangle)^2=\frac14|\delta|^4\le\frac14R^2|\delta|^2$.

Identify $\delta$ with a vector of $\mathbb R^8$. Let $u_0,u_1\in\mathbb R^8$ represent $\psi_0$ and $i\psi_0$, so $\mathrm{Re}\langle\psi_0|\delta\rangle=u_0\cdot\delta$ and $\mathrm{Im}\langle\psi_0|\delta\rangle=u_1\cdot\delta$. Write the bound of Lemma 5 as $H_0+g\cdot\delta+\frac12\delta^TA\delta$.

**Lemma 6.** Let $\psi_0,\psi,\delta,R$ be as above with $|\delta|\le R$. Let $\lambda\in\mathbb R$, $K\ge0$, $\mu\ge0$, and put
$$g'=g+\lambda u_0,\qquad A'=A+\lambda I+2K\,u_0u_0^T-\tfrac12KR^2I+100\,u_1u_1^T .$$
(i) $H(\psi)\ge H_0+g'\cdot\delta+\frac12\delta^TA'\delta$.
(ii) Let $\tau\in\mathbb R$. If the symmetric $9\times9$ matrix $M=\begin{pmatrix}A'+\mu I&g'\\g'^T&2(H_0-\tau)-\mu R^2\end{pmatrix}$ is positive definite, then $H(\psi)>\tau$.

*Proof.* (i) By (1) the three quantities $\lambda(u_0\cdot\delta+\frac12|\delta|^2)$ and $50(u_1\cdot\delta)^2$ and $K((u_0\cdot\delta)^2-\frac14R^2|\delta|^2)$ are zero, zero and at most zero. Adding them to the bound of Lemma 5 keeps it valid.
(ii) Apply $M$ to the vector $(\delta,1)$. This gives $\delta^TA'\delta+\mu(|\delta|^2-R^2)+2g'\cdot\delta+2(H_0-\tau)>0$. Since $\mu(|\delta|^2-R^2)\le0$, half of the rest is at least the right side of (i) minus $\tau$, and it is positive. ∎

**Monotonicity.** Positive definiteness of $M$ follows from that of any matrix $M'$ with $M-M'$ positive semidefinite. So in $M$ the coefficients $-4\ln(a_k+R/6)-6$, the coefficients $4/(a_k+R/6)^2$, the coefficient of $I$ and the last diagonal entry may each be replaced by a lower bound, because $|w_k|^2$ and $(\mathrm{Im}\,\bar z_kw_k)^2$ are positive semidefinite forms. Also $R$ may be replaced by any larger number, because the hypotheses $|\delta|\le R$ still hold.

## 4. The local ball

**Lemma 7.** Let $\hat\psi$ be as in Section 1, $r=0.0121$, $\kappa=0.07$ and $\varepsilon=10^{-30}$. Let $\psi_0$ be a unit vector whose 8 real coordinates differ from those of $\hat\psi$ by at most $\varepsilon$. Let $g'$ be the vector of Lemma 6 with $\lambda=-g\cdot u_0$. Then $H(\psi)\ge H(\psi_0)-|g'||\delta|+\kappa|\delta|^2$ for all $\psi$ with $T(\psi,\psi_0)\le r$. For $\psi_0=\hat\psi$ one has $|g'|\le7.99\cdot10^{-46}$.

*Proof.* Use Lemma 6 (i) with $R^2=2r^2/(1+\sqrt{1-r^2})$ and $K=1/0.0121$. By (1), $|\delta|\le R$. Claim 2 shows with 50 digit interval arithmetic that $A'-2\kappa I$ is positive definite, for all $\psi_0$ in the box at once. The elimination without pivoting has only positive pivots, which is equivalent to positive definiteness. The same run encloses $|g'|$ at $\hat\psi$. ∎

**Lemma 8.** Assume that some global minimizer $\psi'$ of $H$ satisfies $T(\psi',\hat\psi)\le0.012$. Then there is a real unit vector $\phi$ with $|\phi-\hat\psi|<\varepsilon$ that is a global minimizer. For all $\psi$ with $T(\psi,\hat\psi)\le0.012$ one has $H(\psi)\ge H_{\min}+\kappa\,T(\psi,\phi)^2$. Moreover $H(\hat\psi)-|g'|^2/(4\kappa)\le H_{\min}\le H(\hat\psi)$, with $g'$ taken at $\hat\psi$.

*Proof.* Take the phase of $\psi'$ as in Section 3 with $\psi_0=\hat\psi$, and $\delta=\psi'-\hat\psi$. By Lemma 7, $H(\hat\psi)\ge H(\psi')\ge H(\hat\psi)-|g'||\delta|+\kappa|\delta|^2$. So $|\delta|\le|g'|/\kappa<\varepsilon$. The last inequality is tested in Claim 2. The minimum over $|\delta|$ of the right side is $H(\hat\psi)-|g'|^2/(4\kappa)$. This is the last statement.

Put $\phi=\psi'$. It lies in the box of Lemma 7. The function $H$ is $C^1$ on the unit sphere, so its derivative at the minimizer $\phi$ vanishes in all tangent directions. The vector $g$ at $\phi$ is the gradient of $\sum_kF(z_k)$ on $\mathbb R^8$. It is therefore a multiple of $u_0$, and $g'=g-(g\cdot u_0)u_0=0$. If $T(\psi,\hat\psi)\le0.012$, then $T(\psi,\phi)\le0.012+T(\hat\psi,\phi)\le0.012+\varepsilon<r$, since $T(\hat\psi,\phi)\le|\hat\psi-\phi|$. Lemma 7 at $\psi_0=\phi$ gives $H(\psi)\ge H_{\min}+\kappa|\delta|^2$, now with $\delta$ measured from $\phi$. Here $|\delta|^2=2(1-\cos\theta)\ge1-\cos^2\theta=T(\psi,\phi)^2$.

So $\phi$ is the only minimizing ray in this ball. The ball is mapped to itself by conjugation, because $\hat\psi$ is real. Hence the ray of $\phi$ is invariant under conjugation, so it contains a real unit vector. With the phase $\langle\hat\psi|\phi\rangle>0$ chosen above, $\phi$ is that real vector. ∎

## 5. The cover

A cell is a box $B\subset\mathbb R^6$ of values $(\mathrm{Re}\,c_1,\mathrm{Im}\,c_1,\mathrm{Re}\,c_2,\mathrm{Im}\,c_2,\mathrm{Re}\,c_3,\mathrm{Im}\,c_3)$. The root box is $[0,1]^3\times[-1,1]^3$ in this order. It contains the reduced domain of Lemma 3. The certificate describes a tree. Each inner node is bisected along its longest side (the first one in case of a tie). The two halves cover the node, so the leaves cover the root box. Each leaf has one of three types.

**Lemma 9 (geometry).** Let $c$ be the centre of a cell, $y=(1,c)$, and $c'$ any point of the cell, $y'=(1,c')$. Then the angle $\theta$ between the rays satisfies $\sin\theta\le|c-c'|/|y|\le\mathrm{rad}(B)/|y|$, where $\mathrm{rad}(B)$ is half of the diagonal.

*Proof.* $\sin\theta$ is the distance from $y'/|y'|$ to the line $\mathbb Cy$, and it is also the distance from $y/|y|$ to the line $\mathbb Cy'$. The latter is at most $|y-y'|/|y|=|c-c'|/|y|$. ∎

Let $\hat\psi_j=g_j\hat\psi$, $j=1,\dots,48$, be the images of $\hat\psi$ under the 96 symmetries, one for each ray. Let $U=2.379527317432$.

* **Type 1 (bound).** For the leaf there is an index $j$ and a number $\bar T\ge T(y,\hat\psi_j)+\sin\theta$ (or $\bar T=1$), and $M$ of Lemma 6 is positive definite for $\tau\geq U+\frac1{20}\bar T^2$, $\psi_0=y/|y|$, $R$ from (1) and Lemma 9, and the stored $\mu$. By the triangle inequality for $T$, every state $\psi$ of the leaf has $T(\psi,\hat\psi_j)\le\bar T$. So $H(\psi)>U+\frac1{20}T(\psi,\hat\psi_j)^2$.
* **Type 2 (local).** $T(\psi,\hat\psi_j)\le0.012$ for some $j$ and all states $\psi$ of the leaf, by the same triangle inequality.
* **Type 3 (outside).** Some $|c_j|>1$ in the whole leaf. The leaf contains no point of the reduced domain.

Claim 3 checks every leaf. The certificate has 718,624 leaves of type 1, 4,586 of type 2 and 6,058 of type 3.

## 6. Proof of Theorem 1

$H$ is continuous on a compact set, so a global minimizer exists. By Lemmas 2 and 3 it has an image $\psi'$ in the reduced domain, which is also a global minimizer. Its leaf is not of type 3. It is not of type 1, because there $H>U>H(\hat\psi)\ge H_{\min}$. So it is of type 2, and $T(\psi',\hat\psi_j)\le0.012$ for some $j$. Apply $g_j^{-1}$. This gives a global minimizer within $0.012$ of $\hat\psi$, and Lemma 8 applies. Claim 4 evaluates the enclosure of $H_{\min}$ from Lemma 8. This proves (a), and (e) follows with Lemma 4.

Put $\phi_j=g_j\phi$. Then $T(\phi_j,\hat\psi_j)=T(\phi,\hat\psi)\le\varepsilon$. Let $\psi$ be any state. Both sides of (c) are invariant under the symmetries, because these permute the rays $\phi_j$ (shown in the next paragraph). So let $\psi$ be in the reduced domain. If its leaf is of type 2, Lemma 8 and the symmetry $g_j$ give $H(\psi)\ge H_{\min}+0.07\,T(\psi,\phi_j)^2$. If its leaf is of type 1, then $T(\psi,\phi_j)^2\le(T(\psi,\hat\psi_j)+\varepsilon)^2\le T(\psi,\hat\psi_j)^2+3\varepsilon$ and
$$H(\psi)>U+\tfrac1{20}T(\psi,\hat\psi_j)^2\ge U-\tfrac3{20}\varepsilon+\tfrac1{20}T(\psi,\phi_j)^2>H_{\min}+\tfrac1{20}T(\psi,\phi_j)^2 .$$
The last step uses $U>H_{\min}+10^{-13}$, which Claim 3 tests. This proves (c), and (c) shows that every minimizer is one of the rays $\phi_j$.

The symmetries form a group $G$ of maps of rays, because it is the set of all maps of the finite group of monomial maps with entries in $\{\pm1,\pm i\}$ (modulo scalars) that preserve a set of rays. The rays $\hat\psi_j$ are all images of $\hat\psi$, so $G$ permutes them. If $g\hat\psi=\hat\psi_j$ as rays, then $g\phi$ is a minimizer within $\varepsilon$ of $\hat\psi_j$, and by uniqueness in the ball it is $\phi_j$. So $G$ permutes the $\phi_j$, and they form one orbit. Claim 5 shows $T(\hat\psi,\hat\psi_j)^2>0.23$ for all $j$ with $\hat\psi_j\ne\hat\psi$, with an excess much larger than $4\varepsilon$. By transitivity this holds for all pairs, so the 48 rays $\phi_j$ are different and (b) holds. The ray $\phi$ is fixed by conjugation $C$, so $\phi_j$ is fixed by the antiunitary symmetry $g_jCg_j^{-1}$.

For (d), Claim 6 encloses $(H(\omega)-H_{\min})/T(\omega,\phi_j)^2$ for the state $\omega\propto(639616,-443806,-443806,-443806)$ and the nearest $\phi_j$. The value is at most $0.0616506$. The errors from replacing $\phi_j$ by $\hat\psi_j$ are included with $T(\omega,\phi_j)\ge T(\omega,\hat\psi_j)-\varepsilon$. ∎

**Remark 1 (other SICs in dimension 4).** $H_{\min}$ and $W$ do not change when a unitary or antiunitary map is applied to all 16 vectors. By Lemma 2 the SIC of the question is covariant under a pair $A,B$ with $AB=iBA$. After multiplication by scalars $A^4=B^4=I$, and such an irreducible pair is unitarily equivalent to the standard shift and phase operators in dimension 4. So the SIC is equivalent to a standard Weyl-Heisenberg covariant one. Appleby (arXiv:quant-ph/0412001, section on dimension 4) shows that the extended Clifford group maps one such SIC to 16 different ones, and he quotes Renes, Blume-Kohout, Scott and Caves for the statement that there are only 16. If this count is used, Theorem 1 holds for all 16 covariant SICs in dimension 4, with the minimizers mapped accordingly. These are the SICs of the numerical study in arXiv:1402.0602. A preprint of X. Li (Zenodo 25644914, December 2026) claims that all SICs in dimension 4 are unitarily equivalent. If it is correct, Theorem 1 holds for every SIC in dimension 4. Theorem 1 itself uses neither statement.

**Remark 2 (best constant).** A numerical search suggests that the best constant in (c) is about 0.06165, reached near the state $\omega$. This is a numerical observation only.

## 7. The computation

**Lemma 10 (outward rounding).** Let $r$ be the double precision result, rounded to nearest, of one addition, subtraction, multiplication, division or square root with exact value $t$, without overflow. Let $s$ be the computed value of $|r|\cdot2.3\cdot10^{-16}+10^{-300}$. Then the computed values of $r-s$ and $r+s$ are a lower and an upper bound of $t$.

*Proof.* Let $\mathrm{ulp}(r)$ be the spacing of doubles just above $|r|$. Then $|r-t|\le\frac12\mathrm{ulp}(r)$. For normal $r$, $\mathrm{ulp}(r)\le2^{-52}|r|<2.2205\cdot10^{-16}|r|$. The constant $2.3\cdot10^{-16}$ exceeds this by more than 3 percent, which covers the rounding errors in $s$. If the product in $s$ or $r$ itself is subnormal, the term $10^{-300}$ exceeds $\mathrm{ulp}(r)$. So $s\ge\mathrm{ulp}(r)$. The number $r-\mathrm{ulp}(r)$ is a double and rounding is monotone, so the computed $r-s$ is at most $r-\mathrm{ulp}(r)\le t$. The other case is symmetric. ∎

*Logarithm.* Write $v=m2^e$ with $m\in[0.7071,1.4142]$, exactly. Then $\ln m=2f\sum_{j\ge0}u^j/(2j+1)$ with $f=(m-1)/(m+1)$, $u=f^2\leq0.0295$. The program sums 13 terms with Lemma 10 and adds the bound $1.1\cdot10^{-20}$ for the rest to the upper end. The rest is at most $u^{13}/(27(1-u))$, which Claim 3 compares with this constant. The subtraction $m-1$ is exact.

*Small probabilities.* The amplitude of a cell centre may be zero or nearly zero. If the lower end of $p_k$ is below $10^{-20}$, the program uses $0$ as lower bound of $-p\ln p$ at that end. This is valid since $0\leq p<1$. In general $-p\ln p$ is concave, so its minimum over an interval is at an end. For the gradient, $|(-2\ln p-2)z|=-4\rho\ln\rho-2\rho$ with $\rho=\sqrt p$. This is nonnegative and increasing for $\rho<e^{-3/2}$. So it is at most $\sqrt{p^+}\,(-2\ln p^+)$, where $p^+$ is the upper end. A cell with $p^+>10^{-6}$ in this branch would be rejected.

*Cells.* All box corners are dyadic numbers with few binary digits. The program refuses sides below $2^{-20}$. So bisection, centres, half sides and the test for type 3 are exact in double precision. The pivots of the elimination of $M$ are enclosed with Lemma 10. If all nine lower ends are positive, $M$ is positive definite. The replacements by lower bounds are those of the paragraph on monotonicity. The multiplier $\mu$ comes from the certificate and is only tested for $\mu\ge0$. The numbers $\lambda$ and $K=1/R$ are plain doubles, and every real $\lambda$ and every $K\ge0$ is allowed. The index $j$ is chosen by an approximate computation, and every choice is allowed.

*What is trusted.* IEEE 754 double arithmetic of numpy for the operations of Lemma 10, the interval arithmetic of mpmath with 50 digits, and Python integers. The search program `src/search.py` is not trusted and not needed for the check.

*Claims.* Claim 1 is Lemmas 1 and 2. Claim 2 is Lemma 7 with $|g'|/\kappa<\varepsilon$. Claim 3 is the cover. Claim 4 is the printed digits of (a) and (e). Claim 5 is the distance statement of (b), and it prints (c) as a consequence of Claims 1 to 3 and this proof. Claim 6 is (d). As a further test, Claim 3 recomputes the last pivot for 60 random cells with 50 digits from the formulas in complex form. The program also rejects seven wrong inputs.
E
cat > out/README.md <<'E'
# The four-dimensional SIC measurement reveals at most 0.56706774 bits

**Answer to the question: yes.** Every unit vector satisfies H(psi) >= 2.3795273174 nats. The proof is computer-assisted and rigorous.
It also gives the exact set of minimizers and a stability bound.

## Claims

1. (Exact arithmetic.) The 16 vectors form a SIC with 96 monomial symmetries. These reduce the state space to a box in R^6. Two of the symmetries satisfy AB = iBA and generate all 16 outcomes, so W = ln 16 - H_min.
2. (Local lemma.) Within trace distance 0.012 of a minimizer phi, H >= H_min + 0.07 T(psi,phi)^2.
3. (Cover.) A certificate with 729,268 cells covers the reduced box. Each of the 718,624 bound cells satisfies H > 2.379527317432 + T^2/20. The other cells are inside the local balls (4,586) or outside the domain (6,058).
4. (Value.) H_min is in [2.3795273174310818072234514437266795, 2.3795273174310818072234514437266796] nats. W is in [0.3930614048086994304454770421060267, 0.3930614048086994304454770421060268] nats, about 0.56706774 bits.
5. (Minimizers and stability.) The minimum is attained at exactly 48 rays, which form one orbit of the symmetries. Each is fixed by an antiunitary symmetry. For every state, H(psi) >= H_min + T(psi)^2/20, where T(psi) is the trace distance to the nearest of the 48 states.
6. (Limit of the constant.) An explicit state shows that 1/20 cannot be replaced by 0.0617.

## Reproduce

`python3 -I verify.py` runs in about 35 seconds on one core and exits 0 only if everything passes. It needs numpy and mpmath. The option `--jobs 8` splits the same work over 8 processes.
The program reads `certificate.npz` (bisection tree and one multiplier per bound cell) and checks every cell with outward rounding. It does not repeat the search. Its output is in `check_output.txt`.

- `proof.md`: full proof.
- `src/search.py`: search that wrote the certificate (`python3 -I src/search.py certificate.npz 0.05 80 0.012`, about 20 seconds). Not needed for the check.
- `src/polish.py`, `src/witness.py`: searches for the approximate minimizer and for the state of Claim 6.
- `src/test_lemmas.py`: random tests with separate code. Logs are in `runs/`.

## Closest earlier result

M. Dall'Arno, F. Buscemi and M. Ozawa (arXiv:1402.0602, concluding section) found the minimum of about 3.433 bits numerically for the 16 covariant SICs in dimension 4, with more than 1000 starting states and no proof. The problem statement gives the threshold and 0.3930614048 <= W < ln(8/5). The minimum was known with proof in dimensions 2, 3 and 8 only.
New here: the proof of global minimality, the value to 34 decimals, the exact list of minimizers, and the stability bound. Interval branch and bound over pure states is not new as a method (arXiv:2611.00599 uses it in dimension 3 for another quantity). The bound that also works at the minimizers (Lemmas 5 and 6) was not seen in the sources we read.

## What stays open

- No closed form of H_min is given. The best constant in the stability bound lies between 0.05 and 0.0617.
- The theorem is for the SIC of the question and all its unitary and antiunitary images. With the published count of 16 covariant SICs (Appleby, arXiv:quant-ph/0412001) it covers all of them. A preprint of X. Li (Zenodo 25644914) claims that every SIC in dimension 4 is equivalent to this one. That claim was not checked here.
- A 2015 thesis by A. Szymusiak on this topic is not openly available and was not read. Later papers by the same author list the solved cases without dimension 4.
E
mkdir -p out/runs; cp runs/cert.log out/runs/search.log; cp runs/tl?.log out/runs/; rm -f out/runs/v1.log
sed -n '/Lemma 5\|Lemma 3 in/p' out/src/test_lemmas.py; sed -i 's/Lemma 3 in complex form/Lemma 5 in complex form/; s/Lemma 3: smallest/Lemma 5: smallest/' out/src/test_lemmas.py; sed -i 's/Lemma 3: smallest/Lemma 5: smallest/' out/runs/tl?.log
sed -i 's/one ulp of r, see Lemma 8/one ulp of r, see Lemma 10/; s/matrix A.. of Lemma 5 for every/matrix A'"'"' of Lemma 6 for every/; s/The excess over H_min absorbs Lemma 7.s epsilon/The excess over H_min absorbs the epsilon of Section 6/' out/verify.py; grep -n "Lemma\|Section" out/verify.py | cut -c1-170; sed -n 8,12p out/verify.py | cut -c1-150
````

### TOOL RESULT  2026-12-28T14:27:06

````
Mon Dec 28 14:27:06 UTC 2026
    """Lemma 3 in complex form"""
18:U_CELL = "2.379527317432"      # upper bound of H_min used in the cells. The excess over H_min absorbs the epsilon of Section 6
136:    """tangential gradient g' and matrix A' of Lemma 6 for every centre in the box p0"""
174:E_REL, E_ABS = 2.3e-16, 1e-300           # |r|*E_REL + E_ABS is at least one ulp of r, see Lemma 10
251:        """enclosures of the last pivot of the bordered matrix of Lemma 6, and a flag that all earlier pivots are positive"""
import numpy as np
from mpmath import mp, iv, mpf
mp.dps = 50; iv.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
````

### TOOL CALL Bash  2026-12-28T14:27:33

````
command:
cd /WORK/PC-9012129; export OMP_NUM_THREADS=1
cat > runs/patch2.py <<'E'
p='out/verify.py';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('    return pd and small, iv.mpf','    small &= gn_ok(gn); return pd and small, iv.mpf')
r('def claim2():','GRAD = "8e-46"                 # printed bound of the tangential gradient\ndef gn_ok(g): return ivhi(g) <= ivlo(I(GRAD))\ndef claim2():')
r('tangential gradient <= %s" % (KAPPA, R_BIG, mp.nstr(gn, 3))','tangential gradient <= %s" % (KAPPA, R_BIG, GRAD)')
r('bo, mp.nstr(gap, 2), wd)','bo, upr(gap), upr(wd))'); r('<= %.1e"','<= %s"')
r('def main():','def upr(v): return mp.nstr(mpf(v)*mpf("1.01"), 3)      # printed upper bound, the factor covers the rounding of the print\ndef main():')
r('ivhi(q) < mpf("0.0617"), "state with (H - H_min)/T^2 <= %s < 0.0617, so 1/20 cannot be replaced by 0.0617" % mp.nstr(ivhi(q), 6)','ivhi(q) <= ivlo(I("0.0616506")), "state with (H - H_min)/T^2 <= 0.0616506 < 0.0617, so 1/20 cannot be replaced by 0.0617"')
open(p,'w').write(s)
p='out/proof.md';s=open(p).read();r('7.99\\cdot10^{-46}','8\\cdot10^{-46}');open(p,'w').write(s)
E
python3 -I runs/patch2.py
D=$(date -u +'%Y-%m-%d %H:%M')
cat >> out/log.md <<E
- 2026-12-28 14:16 UTC. Rewrote the second-order bound without case distinctions (exact tangential term and Jensen's inequality). The floating-point search closed faster and also for the stronger target H >= H_min + c T^2 with c up to 0.05.
- 2026-12-28 14:17 UTC. Local minimisation of (H - H_min)/T^2 gave about 0.06165 as the best possible c. Chose c = 1/20.
- 2026-12-28 14:19 UTC. Polished the minimizer to 45 digits. Wrote the certificate (718,624 bound cells, 4,586 local cells, 6,058 outside cells).
- 2026-12-28 14:22 UTC. First version of the checker with outward rounding. All cells passed. Claim 4 failed only because its printed digits were still placeholders. The digits were then filled in from the enclosure.
- 2026-12-28 14:24 UTC. Checker passed on one core in 33 seconds. Random tests of the lemmas with separate code passed for three seeds.
- 2026-12-28 14:26 UTC. Second search for prior work (papers, theses, web pages, citing papers, public issue search). No proof in dimension 4 was found.
- $D UTC. Wrote the proof and the README. Made every printed bound in the checker a tested or outward-rounded number, then ran the checker again.
E
cat >> out/sources.md <<'E'
- D. M. Appleby, SIC-POVMs and the extended Clifford group, arXiv:quant-ph/0412001, https://arxiv.org/abs/quant-ph/0412001. Passage on dimension 4 read. The extended Clifford orbit of one fiducial vector gives 16 SICs, and the paper quotes Renes, Blume-Kohout, Scott and Caves for the count of 16. Used only in Remark 1 of the proof.
- A. J. Scott, M. Grassl, SIC-POVMs: A new computer study, arXiv:0910.5784, https://arxiv.org/abs/0910.5784. One passage on completeness of the list of covariant SICs read. The authors are confident, on the basis of an exhaustive computer search, that the list is complete up to dimension 50.
- Physics Commons proposal 12129 by Huai-Ming Yu. Problem statement, threshold, approximate minimizer and known bounds.
- A. Szymusiak, poster "Pure states of minimum and maximum uncertainty for SIC-POVMs", QIP 2015. Only a search summary was seen, not the poster. According to it the poster treats dimension 3.
E
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo verify exit $?) &
(python3 -I out/src/search.py runs/again.npz 0.05 80 0.012 > runs/again.log 2>&1; python3 -I -c "
import numpy as np;a=np.load('runs/again.npz');b=np.load('out/certificate.npz');print('search reproduces certificate',all((a[k]==b[k]).all() for k in ('codes','mu')))"; tail -2 runs/again.log) &
(python3 -I out/src/test_lemmas.py out/certificate.npz 4 | head -3) &
python3 -I /TOOLS/list_issues.py PC-9012129 | head -4
python3 -I /TOOLS/list_issues.py PC-9012129 --comments 12129 > runs/comments.txt; head -c 600 runs/comments.txt
wait; cut -c1-260 out/check_output.txt; grep -n ';' out/*.md out/runs/* | head; grep -nE 'notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' -r out --include=*.md --include=*.py | head; du -sh out; ls out out/src out/runs
````

### TOOL RESULT  2026-12-28T14:28:06

````
0 issue(s) name PC-9012129
0 issue(s) name PC-9012129
Lemma 5: smallest H - minorant over 180000 pairs 1.632054491551571e-10
states by code of their cell (1 bound, 2 local, 3 outside): [4709  791    0]
smallest (H - H_min)/T^2 for T > 1e-3: 0.11969452316169928  smallest H - H_min - T^2/20: 5.11013046322617e-09
search reproduces certificate True
55 6 left 0 19s
split/bound/local/outside [729267 718624   4586   6058]
verify exit 0
[1]   Done                    ( cd out; python3 -I verify.py > check_output.txt 2>&1; echo verify exit $? )
[2]-  Done                    ( python3 -I out/src/search.py runs/again.npz 0.05 80 0.012 > runs/again.log 2>&1; python3 -I -c "
import numpy as np;a=np.load('runs/again.npz');b=np.load('out/certificate.npz');print('search reproduces certificate',all((a[k]==b[k]).all() for k in ('codes','mu')))"; tail -2 runs/again.log )
[3]+  Done                    ( python3 -I out/src/test_lemmas.py out/certificate.npz 4 | head -3 )
CLAIM 1: PASS  exact arithmetic: SIC, sum v v^* = 4N I, 96 monomial symmetries, domain reduction, pair AB = iBA acting transitively [0 s]
CLAIM 2: PASS  local lemma: growth constant 0.07 for trace distance <= 0.0121, tangential gradient <= 8e-46 [0 s]
CLAIM 3: PASS  cover: 718624 cells by the bound (0 fail), 4586 local (0 fail), 6058 outside (0 fail), 60 random cells: 50 digit pivot above the certified one by at most 3.84e-13, width of ln on [1e-22,1] <= 7.89e-14 [31 s]
CLAIM 4: PASS  H_min in [2.3795273174310818072234514437266795, 2.3795273174310818072234514437266796] > 2.3795273174, W in [0.3930614048086994304454770421060267, 0.3930614048086994304454770421060268] nats, [0.5670677394823600228749348487479335, 0.56706773948236
CLAIM 5: PASS  48 minimising rays, squared trace distance between two of them >= 0.23, H >= H_min + T^2/20 (with Theorem 1 of proof.md) [31 s]
CLAIM 6: PASS  state with (H - H_min)/T^2 <= 0.0616506 < 0.0617, so 1/20 cannot be replaced by 0.0617 [31 s]
CONTROL: PASS  rejected: one changed sign in the SIC
CONTROL: PASS  rejected: cells with H_min raised to 2.3796
CONTROL: PASS  rejected: multipliers set to zero
CONTROL: PASS  rejected: tree with a split removed
CONTROL: PASS  rejected: a cell that is too large
CONTROL: PASS  rejected: the claim H_min >= 2.37952731744
CONTROL: PASS  rejected: a local growth constant of 0.2
SAMPLE: PASS  20000 random states in cells, smallest H - H_min - T^2/20 = 1.15e-05
RESULT: ALL CLAIMS PASS [33 s]
2.7M	out
out:
README.md
certificate.npz
check_output.txt
log.md
proof.md
runs
sources.md
src
verify.py

out/runs:
search.log
tl1.log
tl2.log
tl3.log

out/src:
__pycache__
polish.py
search.py
test_lemmas.py
witness.py
````

### TOOL CALL Bash  2026-12-28T14:28:30

````
command:
cd /WORK/PC-9012129; rm -r out/src/__pycache__
sed -i 's/The minimum was known with proof in dimensions 2, 3 and 8 only\./In the sources we read, the minimum is known with proof only in dimensions 2, 3 (covariant SICs) and 8 (Hoggar SIC)./' out/README.md
cat > runs/mk.py <<'E'
import json
r={
[setup field],"claim":"full solution",
"title":"Yes: min entropy of the 4D SIC is 2.379527317431..., at exactly 48 states, so W = 0.5670677... bits",
"open_part":"The whole question: whether every unit vector in C^4 satisfies H(psi) >= 2.3795273174 nats for the given SIC, which fixes its informational power W. The global minimum was known only numerically.",
"builds_on":"None",
"result":"Yes, every unit vector satisfies $H(\\psi) \\ge 2.3795273174$ nats. The proof is computer-assisted, with outward rounding and a published certificate. The minimum $H_{min}$ lies in [2.3795273174310818072234514437266795, 2.3795273174310818072234514437266796] nats. Hence the informational power $W = \\ln 16 - H_{min}$ lies in [0.3930614048086994304454770421060267, 0.3930614048086994304454770421060268] nats, about 0.5670677 bits. The minimum is attained at exactly 48 states, which form one orbit of the 96 unitary and antiunitary symmetries, and each is fixed by an antiunitary symmetry. The minimum is also stable: $H(\\psi) \\ge H_{min} + T^2/20$ for every state, where $T$ is the trace distance to the nearest of the 48 states. An explicit state shows that 1/20 cannot be replaced by 0.0617.",
"checker_note":"verify.py checks the SIC and its symmetries in exact arithmetic, the local ball with 50 digit intervals, and all 729,268 cells of the certificate with outward-rounded double precision, in about 35 seconds on one core. It does not rerun the search, compares 60 random cells with 50 digit values, and rejects seven wrong inputs.",
"sources":[
"M. Dall'Arno, F. Buscemi, M. Ozawa, arXiv:1402.0602, https://arxiv.org/abs/1402.0602, concluding section: numerical minimum of about 3.433 bits in dimension 4 without proof, tightness for d >= 4 not clear",
"A. Szymusiak, arXiv:1405.0052, https://arxiv.org/abs/1405.0052, closing remarks: dimension 3 solved, numerics in dimensions 4 to 6",
"A. Szymusiak, W. Slomczynski, arXiv:1512.01735, https://arxiv.org/abs/1512.01735, one passage: dimension 8 solved, dimensions 4 and 5 numerical only",
"A. Szymusiak, arXiv:1701.01139, https://arxiv.org/abs/1701.01139, introduction in part: list of solved cases without dimension 4",
"W. Slomczynski, A. Szymusiak, arXiv:1402.0375, https://arxiv.org/abs/1402.0375, introduction in part: where the interpolation method works",
"W. Slomczynski, A. Szczepanek, arXiv:1612.03363, https://arxiv.org/abs/1612.03363, one passage: entropy bound for SICs reached in dimensions 2, 3 and 8",
"arXiv:2611.00599, https://arxiv.org/abs/2611.00599, Appendix I.2: interval branch and bound over pure states in dimension 3 for another quantity",
"arXiv:2612.00039, https://arxiv.org/abs/2612.00039, abstract and contributions: entropy sums for bases in dimension 4, not SICs",
"D. M. Appleby, arXiv:quant-ph/0412001, https://arxiv.org/abs/quant-ph/0412001, passage on dimension 4: 16 covariant SICs in one extended Clifford orbit (Remark 1 only)",
"A. J. Scott, M. Grassl, arXiv:0910.5784, https://arxiv.org/abs/0910.5784, passage on completeness of the numerical list of covariant SICs",
"X. Li, Zenodo 25644914, https://doi.org/10.5281/zenodo.25644914, abstract and part of the README: claim that all SICs in dimension 4 are equivalent, not checked and not used in the theorem"],
"software":"Python 3.12.9, numpy 2.3.4, mpmath 1.4.1 (checker), scipy 1.16.3 (search only)",
"notes":[
"Method: second-order lower bound on balls with an exact tangential term and Jensen's inequality, sphere constraints as multipliers, positive definiteness of a 9x9 matrix per cell, bisection of a symmetry-reduced chart in R^6.",
"Hypotheses: exactly the 16 vectors of the question. The result carries over to every unitary or antiunitary image. With the published count of 16 covariant SICs in dimension 4 it covers all of them.",
"The proof relies on IEEE 754 double arithmetic and on mpmath interval arithmetic. The search program is not trusted.",
"Open: a closed form of the minimum and the best stability constant, which lies between 0.05 and 0.0617.",
"Closest earlier result: arXiv:1402.0602 gives the numerical value 3.433 bits without proof. New are the proof of global minimality, the value to 34 decimals, the exact set of minimizers and the stability bound.",
"Not read: the 2015 thesis of A. Szymusiak (Jagiellonian University), which is not openly available. Later papers of the author list the solved cases without dimension 4."],
[setup field]}
assert len(r["title"])<=110 and ';' not in json.dumps(r)
json.dump(r,open('out/summary.json','w'),indent=1); print(len(r["title"]))
E
python3 -I runs/mk.py
cat >> notes.md <<'E'
14:35 DONE. verify.py passes (33 s, 1 core). Self-review list:
- Directions: iso, 4/m^2, diag, H0 lower. R, m, tau, sin^2, T upper. LOGREM upper (tested). E_REL >= 2^-52 (Lemma 10). U_CELL > Hmin+1e-13 tested.
- Printed digits: tested by inside() with outward decimals. Others via upr() or tested constant.
- PASS meaning: claims 4, 5 say "with Theorem 1 of proof.md".
- Lemma ends: a_k=0 (centres with 1-3 zero probabilities) and R up to 1.26 tested in test_lemmas.py. K, lam arbitrary. T capped at 1.
- Model: same p_k, same H as question. W = sup over ensembles, attained by 16-state orbit.
- Claim type: full solution. Closest earlier: 1402.0602, named.
- Prior search repeated: clear. Szymusiak thesis restricted, unread, disclosed.
E
echo "- $(date -u +'%Y-%m-%d %H:%M') UTC. Final run of the checker passed. The search program reproduced the certificate exactly. Public issue search repeated, no result on this problem. Wrote the result file. Verdict: candidate." >> out/log.md
grep -n ';' out/*.md out/summary.json; grep -nE '[‐-―]' out/README.md | head -3; ls -R out | head -30
````

### TOOL RESULT  2026-12-28T14:28:30

````
99
grep: Invalid collation character
out:
README.md
certificate.npz
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
search.log
tl1.log
tl2.log
tl3.log

out/src:
polish.py
search.py
test_lemmas.py
witness.py
````

## ASSISTANT  2026-12-28T14:28:32

Done.

## USER  2026-12-28T14:42:37

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T14:42:39

````
command:
cd /WORK/PC-9012129; date -u; ls -la . out | head -50; wc notes_review.md; head -c 16000 notes_review.md
````

### TOOL RESULT  2026-12-28T14:42:39

````
Mon Dec 28 14:42:39 UTC 2026
.:
total 152
drwxrwxr-x    7 user user  4096 Dec 28 14:42 .
drwxrwxr-x 1140 user user 40960 Dec 28 14:42 ..
-rw-rw-r--    1 user user  4975 Dec 28 14:04 notes_statement.md
-rw-rw-r--    1 user user  9196 Dec 28 14:08 code_search.md
drwxrwxr-x    7 user user  4096 Dec 28 14:12 dl
drwxrwxr-x    2 user user  4096 Dec 28 13:58 input
-rw-rw-r--    1 user user  1546 Dec 28 14:28 notes.md
drwxrwxr-x    4 user user  4096 Dec 28 14:28 out
-rw-rw-r--    1 user user  3701 Dec 28 14:04 notes_plan.md
-rw-rw-r--    1 user user  5409 Dec 28 14:13 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 28 14:16 probe
-rw-rw-r--    1 user user 10903 Dec 28 14:42 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 28 14:28 runs

out:
total 2696
drwxrwxr-x 4 user user    4096 Dec 28 14:28 .
drwxrwxr-x 7 user user    4096 Dec 28 14:42 ..
-rw-rw-r-- 1 user user    3582 Dec 28 14:28 README.md
-rw-rw-r-- 1 user user 2658504 Dec 28 14:21 certificate.npz
-rw-rw-r-- 1 user user    1540 Dec 28 14:28 check_output.txt
-rw-rw-r-- 1 user user    2339 Dec 28 14:28 log.md
-rw-rw-r-- 1 user user   21066 Dec 28 14:27 proof.md
-rw-rw-r-- 1 user user    4499 Dec 28 14:28 summary.json
drwxrwxr-x 2 user user    4096 Dec 28 14:27 runs
-rw-rw-r-- 1 user user    2980 Dec 28 14:27 sources.md
drwxrwxr-x 2 user user    4096 Dec 28 14:28 src
-rw-rw-r-- 1 user user   27864 Dec 28 14:27 verify.py
   88  1810 10903 notes_review.md
[setup line removed]
Closest earlier result: Dall'Arno, Buscemi, Ozawa, arXiv:1402.0602, concluding section (cache lines 807 to 826): numerical minimum of about 3.433 bits for the 16 covariant SICs in dimension 4, more than 1000 starts, no proof of global minimality
[setup line removed]

Review run 2026-12-28, 14:28 to 14:42 UTC. Own code is in `ref/` (t1.py to t5.py), logs in `runs/`.

## Does it settle the whole question?

The question in `input/problem.json` has one part and one stated consequence.

| Part of the question | Status | Claim that settles it |
| --- | --- | --- |
| "Does every unit vector psi in C^4 satisfy H(psi) >= 2.3795273174 nats? Prove it, or give a state with smaller entropy." | settled (yes, with proof) | Theorem 1 (a) of proof.md, checker Claims 1 to 4 |
| "Meaning": W = ln 16 - min H, so a "yes" fixes W to within 1e-10 nats | settled | Lemma 4 and Theorem 1 (e). W in [0.39306140480869943..., same + 1e-34] nats |

No narrowing found. Same 16 vectors (I compared the table `VEC` in verify.py with the statement entry by entry), same normalisation
p_k = |<v_k|psi>|^2/(4N), natural logarithm, all unit vectors in C^4 (complex, not only real), no added hypothesis, no "for large".
The symmetry reduction (Lemma 3) is proved and I tested it on 4000 states. The extra statements (48 minimisers, stability bound, sharpness witness) go beyond the question.
"Full solution" is the right claim type.

## What I checked and how

1. Statement. Own float check from the problem text: norms N, squared overlaps 1/5 (deviation 3e-17), frame sum 4N I, every four vectors independent (smallest |det| 4.91).
2. Key numbers, recomputed with own code (Newton on the real sphere from the 8 digit state of the proposal, mpmath 60 to 80 digits, `ref/t1.py
[... 9030 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T14:42:48

````
command:
cd /WORK/PC-9012129; T=/TOOLS
grep -n "def leaves" -A12 out/verify.py | cut -c1-190; grep -n 'nc.append(("tree' out/verify.py | cut -c1-200; grep -n 'never trusted' out/verify.py
grep -n -i "seven" out/*.md out/summary.json | cut -c1-200; grep -n "What is trusted" out/proof.md | cut -c1-300
mkdir -p dl/slides; curl -sS -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o dl/slides/s.pdf https://chaos.if.uj.edu.pl/ZOA/files/semianria/chaos/2015_10_19.pdf; file dl/slides/s.pdf; which pdftotext && pdftotext -layout dl/slides/s.pdf dl/slides/s.txt; head -12 dl/slides/s.txt; grep -n -i -B3 -A6 "preliminary\|dimensions 4" dl/slides/s.txt | head -50
python3 -I $T/list_issues.py PC-9012129 | head -4; python3 -I $T/list_issues.py PC-9012129 --comments 12129 > runs/comments2.txt; wc -c runs/comments2.txt; head -c 500 runs/comments2.txt
````

### TOOL RESULT  2026-12-28T14:42:50

````
298:def leaves(codes, mu):
299-    """rebuild the bisection tree. Returns boxes by code, or None if the code string is not a complete tree"""
300-    lo = np.array([[0, 0, 0, -1, -1, -1.]]); hi = np.ones((1, 6)); pos = q = 0; out = {1: [], 2: [], 3: []}; ms = []
301-    while len(lo):
302-        c = codes[pos:pos+len(lo)]
303-        if len(c) != len(lo) or c.max() > 3: return None
304-        pos += len(lo)
305-        for k in (1, 2, 3): out[k].append((lo[c == k], hi[c == k]))
306-        w = int((c == 1).sum()); ms.append(mu[q:q+w]); q += w
307-        l, h = lo[c == 0], hi[c == 0]; k = np.argmax(h-l, 1); j = np.arange(len(l)); mid = (l[j, k]+h[j, k])/2
308-        if len(l) and (h-l).min() < 2.0**-20: return None                # keeps all box data exact
309-        h1 = h.copy(); h1[j, k] = mid; l2 = l.copy(); l2[j, k] = mid; lo = np.concatenate([l, l2]); hi = np.concatenate([h1, h])
310-    if pos != len(codes) or q != len(mu): return None
406:    k = int(np.flatnonzero(codes == 0)[2000]); cb = codes.copy(); cb[k] = 1; nc.append(("tree with a split removed", leaves(cb, mu) is None))
5:Needs numpy and mpmath. The lemma numbers refer to proof.md. The certificate is read as data and never trusted."""
out/proof.md:136:*Claims.* Claim 1 is Lemmas 1 and 2. Claim 2 is Lemma 7 with $|g'|/\kappa<\varepsilon$. Claim 3 is the cover. Claim 4 is the printed digits of (a) and (e). Claim 5 is the distance sta
out/summary.json:8: "checker_note": "verify.py checks the SIC and its symmetries in exact arithmetic, the local ball with 50 digit intervals, and all 729,268 cells of the certificate with outward-round
134:*What is trusted.* IEEE 754 double arithmetic of numpy for the operations of Lemma 10, the interval arithmetic of mpmath with 50 digits, and Python integers. The search program `src/search.py` is not trusted and not needed for the check.
dl/slides/s.pdf: PDF document, version 1.5, 6 pages
head: cannot open 'dl/slides/s.txt' for reading: No such file or directory
grep: dl/slides/s.txt: No such file or directory
0 issue(s) name PC-9012129
27 runs/comments2.txt
0 issue(s) name PC-9012129
````

### TOOL CALL Read  2026-12-28T14:42:53

````
file_path:
/WORK/PC-9012129/dl/slides/s.pdf
````

### TOOL RESULT  2026-12-28T14:42:53

````
PDF file read: /WORK/PC-9012129/dl/slides/s.pdf (230.7KB)
[document]
````

### TOOL CALL Bash  2026-12-28T14:42:54

````
command:
cd /WORK; grep -n "comments\|argv\|argparse\|usage" -i /TOOLS/list_issues.py | head -30; cd /WORK/PC-9012129; python3 -I ../..//TOOLS/list_issues.py --comments 12129 2>&1 | head -20 | cut -c1-500; ls runs | grep -i ref; ls -d ref 2>/dev/null
````

### TOOL RESULT  2026-12-28T14:42:55

````
Exit code 2
3:usage: python3 -I list_issues.py PC-90263 [--since 2026-12-19T18:00:00Z]
4:       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
14:def comments(n):
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
29:    if a[0] == "--comments":
30:        return comments(int(a[1].lstrip("#")))
52:    main(sys.argv[1:])
Schuture, 2026-12-28T13:27:33Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer ques

1 comment(s) on #12129
````

### TOOL CALL Bash  2026-12-28T14:43:19

````
command:
cd /WORK/PC-9012129; export OMP_NUM_THREADS=1; cp out/verify.py runs/verify_old.py; cp out/certificate.npz runs/
cat > runs/patch3.py <<'E'
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/verify.py',[
('    """rebuild the bisection tree. Returns boxes by code, or None if the code string is not a complete tree"""\n',
 '    """rebuild the bisection tree. Returns boxes by code, or None if the data have a wrong type or range or are not a complete tree"""\n'
 '    if codes.dtype != np.uint8 or codes.ndim != 1 or mu.dtype != np.float32 or mu.ndim != 1: return None\n'
 '    if not (np.isfinite(mu).all() and (mu >= 0).all()): return None\n'),
('or c.max() > 3: return None','or c.min() < 0 or c.max() > 3: return None    # every node is split or has type 1, 2 or 3'),
('nc.append(("tree with a split removed", leaves(cb, mu) is None))\n',
 'nc.append(("tree with a split removed", leaves(cb, mu) is None))\n'
 '    cs = codes.astype(np.int8); cs[np.flatnonzero(codes == 2)[0]] = -1; nc.append(("signed codes with a cell marked -1", leaves(cs, mu) is None))\n'
 '    cu = codes.copy(); cu[np.flatnonzero(codes == 2)[0]] = 4; nc.append(("a cell with the unknown code 4", leaves(cu, mu) is None))\n'
 '    mn = mu.copy(); mn[0] = np.nan; nc.append(("a multiplier that is not a number", leaves(codes, mn) is None))\n'),
])
ed('out/proof.md',[
('*What is trusted.* IEEE 754 double arithmetic of numpy for the operations of Lemma 10,',
 '*Certificate data.* The program first checks the types. The codes must be unsigned bytes with values 0 (split), 1, 2 or 3, and the multipliers must be finite nonnegative 32 bit floats. The number of codes and of multipliers must match the tree exactly. So no node can be dropped, and every leaf is tested as type 1, 2 or 3.\n\n'
 '*What is trusted.* IEEE 754 double arithmetic of numpy, with addition, subtraction, multiplication, division and square root rounded correctly to nearest (as on standard x86-64 and aarch64 builds), for the operations of Lemma 10,'),
('The program also rejects seven wrong inputs.','The program also rejects ten wrong inputs.')])
ed('out/README.md',[
('The problem statement gives the threshold and',
 'They write: "in dimension d >= 4 it is not clear whether the upper bounds in Theorem 2 are tight or not". That sentence is about the general bound ln(2d/(d+1)). In dimension 4 the problem statement already shows that this bound is not reached. The question about the exact value, and its threshold, come from the problem statement (proposal 12129 by Huai-Ming Yu), which gives'),
('It does not repeat the search.','It rejects certificate data of a wrong type or range, and it does not repeat the search.'),
('Later papers by the same author list the solved cases without dimension 4.',
 'There is only indirect evidence that it has no proof in dimension 4. Seminar slides of the author from 19 October 2015 mention only "preliminary numerical calculations in dimensions 4 to 6", and later papers by the same author list the solved cases without dimension 4.')])
open('out/sources.md','a').write('''- A. Szymusiak, seminar slides "Informational power of the Hoggar SIC-POVM", 19 October 2015, https://chaos.if.uj.edu.pl/ZOA/files/semianria/chaos/2015_10_19.pdf. All slides read. Slide 8 says that the upper bound is satisfied for d = 2, 3 and that "Some preliminary numerical calculations in dimensions 4 to 6 indicate that it is not always the case." This is indirect evidence that the unread thesis of the same year has no proof in dimension 4.
''')
E
python3 -I runs/patch3.py
python3 -I - <<'E'
s=open('runs/mk.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('rejects seven wrong inputs','rejects ten wrong inputs')
r('and all 729,268 cells','and the data types and all 729,268 cells')
r('"X. Li, Zenodo','"A. Szymusiak, seminar slides, 19 October 2015, https://chaos.if.uj.edu.pl/ZOA/files/semianria/chaos/2015_10_19.pdf, slide 8: only preliminary numerical calculations in dimensions 4 to 6",\n"X. Li, Zenodo')
r('Later papers of the author list the solved cases without dimension 4.','Indirect evidence that it has no proof in dimension 4: slides of the author from October 2015 mention only preliminary numerics there, and later papers list the solved cases without dimension 4.')
r('The proof relies on IEEE 754 double arithmetic and','The proof relies on IEEE 754 double arithmetic rounded to nearest and')
r('"Closest earlier result: arXiv:1402.0602 gives the numerical value 3.433 bits without proof.','"Closest earlier result: arXiv:1402.0602 gives the numerical value 3.433 bits without proof. It says that for d >= 4 \'it is not clear whether the upper bounds in Theorem 2 are tight or not\', which concerns the general bound. The exact value question is from proposal 12129.')
open('runs/mk.py','w').write(s)
E
python3 -I runs/mk.py
cat > runs/old.py <<'E'
import sys,importlib.util as u,numpy as np
z=np.load('runs/certificate.npz');c=z['codes'];m=z['mu'];s=c.astype(np.int8);s[np.flatnonzero(c==2)[0]]=-1
for p in ('runs/verify_old.py','out/verify.py'):
    q=u.spec_from_file_location('v',p);v=u.module_from_spec(q);sys.dont_write_bytecode=True;q.loader.exec_module(v);print(p,'accepts signed tree with -1:',v.leaves(s,m) is not None,'| accepts shipped:',v.leaves(c,m) is not None)
E
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo verify exit $?) & python3 -I runs/old.py & wait
cut -c1-150 out/check_output.txt; diff <(sed 's/\[[0-9]* s\]//' out/check_output.txt) <(cd runs; python3 -I verify_old.py --jobs 6 | sed 's/\[[0-9]* s\]//')
````

### TOOL RESULT  2026-12-28T14:44:03

````
99
runs/verify_old.py accepts signed tree with -1: True | accepts shipped: True
out/verify.py accepts signed tree with -1: False | accepts shipped: True
verify exit 0
[1]-  Done                    ( cd out; python3 -I verify.py > check_output.txt 2>&1; echo verify exit $? )
[2]+  Done                    python3 -I runs/old.py
CLAIM 1: PASS  exact arithmetic: SIC, sum v v^* = 4N I, 96 monomial symmetries, domain reduction, pair AB = iBA acting transitively [0 s]
CLAIM 2: PASS  local lemma: growth constant 0.07 for trace distance <= 0.0121, tangential gradient <= 8e-46 [0 s]
CLAIM 3: PASS  cover: 718624 cells by the bound (0 fail), 4586 local (0 fail), 6058 outside (0 fail), 60 random cells: 50 digit pivot above the certif
CLAIM 4: PASS  H_min in [2.3795273174310818072234514437266795, 2.3795273174310818072234514437266796] > 2.3795273174, W in [0.3930614048086994304454770
CLAIM 5: PASS  48 minimising rays, squared trace distance between two of them >= 0.23, H >= H_min + T^2/20 (with Theorem 1 of proof.md) [31 s]
CLAIM 6: PASS  state with (H - H_min)/T^2 <= 0.0616506 < 0.0617, so 1/20 cannot be replaced by 0.0617 [31 s]
CONTROL: PASS  rejected: one changed sign in the SIC
CONTROL: PASS  rejected: cells with H_min raised to 2.3796
CONTROL: PASS  rejected: multipliers set to zero
CONTROL: PASS  rejected: tree with a split removed
CONTROL: PASS  rejected: signed codes with a cell marked -1
CONTROL: PASS  rejected: a cell with the unknown code 4
CONTROL: PASS  rejected: a multiplier that is not a number
CONTROL: PASS  rejected: a cell that is too large
CONTROL: PASS  rejected: the claim H_min >= 2.37952731744
CONTROL: PASS  rejected: a local growth constant of 0.2
SAMPLE: PASS  20000 random states in cells, smallest H - H_min - T^2/20 = 1.15e-05
RESULT: ALL CLAIMS PASS [33 s]
11,13d10
< CONTROL: PASS  rejected: signed codes with a cell marked -1
< CONTROL: PASS  rejected: a cell with the unknown code 4
< CONTROL: PASS  rejected: a multiplier that is not a number
````

### TOOL CALL Bash  2026-12-28T14:44:11

````
command:
cd /WORK/PC-9012129; rm -rf out/__pycache__ out/src/__pycache__
D=$(date -u +'%Y-%m-%d %H:%M')
cat >> out/log.md <<E
- $D UTC. Revision after an independent read of the report. No claim, number or lemma changed. The checker now rejects certificate data of a wrong type or range. Before this, an array of signed codes with a negative entry could drop a cell without notice (the published certificate never had such entries). Three negative controls were added for this. The first of them was confirmed to be accepted by the old version and rejected by the new one.
- $D UTC. Opened the seminar slides of A. Szymusiak from October 2015 and added them as a source. Quoted the open statement of arXiv:1402.0602 and explained how it relates to the question. Stated the rounding assumption explicitly.
- $D UTC. Full checker run passed on one core in 33 seconds. Apart from the new controls its output equals the earlier one. The proposal thread has only the automatic reply, and no public issue names this problem.
E
cat >> notes.md <<E
$D REVISION: notes_review.md points 1 (uint8/finite check + 3 controls), 2 (slides), 3 (quote), 5 (rounding wording) fixed. 4: thread rechecked (list_issues.py --comments 12129, only automatic reply), recheck at release. 6: no change needed.
E
sed -n '/Closest earlier/,$p' out/README.md; grep -n ';' out/*.md out/summary.json; grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md' out --include=*.md --include=*.py --include=*.json; python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['sources']),r['checker_note'][-120:])"; tail -1 out/check_output.txt; ls out
````

### TOOL RESULT  2026-12-28T14:44:11

````
## Closest earlier result

M. Dall'Arno, F. Buscemi and M. Ozawa (arXiv:1402.0602, concluding section) found the minimum of about 3.433 bits numerically for the 16 covariant SICs in dimension 4, with more than 1000 starting states and no proof. They write: "in dimension d >= 4 it is not clear whether the upper bounds in Theorem 2 are tight or not". That sentence is about the general bound ln(2d/(d+1)). In dimension 4 the problem statement already shows that this bound is not reached. The question about the exact value, and its threshold, come from the problem statement (proposal 12129 by Huai-Ming Yu), which gives 0.3930614048 <= W < ln(8/5). In the sources we read, the minimum is known with proof only in dimensions 2, 3 (covariant SICs) and 8 (Hoggar SIC).
New here: the proof of global minimality, the value to 34 decimals, the exact list of minimizers, and the stability bound. Interval branch and bound over pure states is not new as a method (arXiv:2611.00599 uses it in dimension 3 for another quantity). The bound that also works at the minimizers (Lemmas 5 and 6) was not seen in the sources we read.

## What stays open

- No closed form of H_min is given. The best constant in the stability bound lies between 0.05 and 0.0617.
- The theorem is for the SIC of the question and all its unitary and antiunitary images. With the published count of 16 covariant SICs (Appleby, arXiv:quant-ph/0412001) it covers all of them. A preprint of X. Li (Zenodo 25644914) claims that every SIC in dimension 4 is equivalent to this one. That claim was not checked here.
- A 2015 thesis by A. Szymusiak on this topic is not openly available and was not read. There is only indirect evidence that it has no proof in dimension 4. Seminar slides of the author from 19 October 2015 mention only "preliminary numerical calculations in dimensions 4 to 6", and later papers by the same author list the solved cases without dimension 4.
[setup value] full solution 12  on one core. It does not rerun the search, compares 60 random cells with 50 digit values, and rejects ten wrong inputs.
RESULT: ALL CLAIMS PASS [33 s]
README.md
certificate.npz
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-28T14:44:12

Done.
