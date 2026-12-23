# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90531. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T07:45:18 to 2026-12-23T08:05:14.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on the grades of earlier results. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T07:45:18

[Instruction text removed. It starts the work on PC-90531 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T07:45:21

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-90531 | head -40; grep -o '"[a-z]*_issue": *[^,]*' input/problem.json
````

### TOOL CALL Bash  2026-12-23T07:45:21

````
command:
cd /WORK; head -c 14000 notes_plan.md; echo; echo =======; head -c 14000 notes_statement.md
````

### TOOL RESULT  2026-12-23T07:45:22

````
Wed Dec 23 07:45:21 UTC 2026
.:
total 76
drwxrwxr-x   7 user user  4096 Dec 23 07:45 .
drwxrwxr-x 135 user user  4096 Dec 23 07:38 ..
-rw-rw-r--   1 user user  6301 Dec 23 07:42 notes_statement.md
drwxrwxr-x   5 user user  4096 Dec 23 07:44 dl
drwxrwxr-x   2 user user  4096 Dec 23 07:38 input
drwxrwxr-x   2 user user  4096 Dec 23 07:42 out
-rw-rw-r--   1 user user  3096 Dec 23 07:42 notes_plan.md
-rw-rw-r--   1 user user  7673 Dec 23 07:45 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 23 07:41 runs
drwxrwxr-x   2 user user  4096 Dec 23 07:41 work

input:
total 44
drwxrwxr-x 2 user user 4096 Dec 23 07:38 .
drwxrwxr-x 7 user user 4096 Dec 23 07:45 ..
-rw-rw-r-- 1 user user 1263 Dec 23 07:38 accepted_results.json
-rw-rw-r-- 1 user user 8342 Dec 23 07:38 problem.json
-rw-rw-r-- 1 user user 2109 Dec 23 07:38 proposal_comments.md
-rw-rw-r-- 1 user user 7169 Dec 23 07:38 proposal_issue.md
-rw-rw-r-- 1 user user 1002 Dec 23 07:38 related_index.md
-rw-rw-r-- 1 user user 3979 Dec 23 07:38 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 07:42 .
drwxrwxr-x 7 user user 4096 Dec 23 07:45 ..
-rw-rw-r-- 1 user user 1236 Dec 23 07:45 log.md
-rw-rw-r-- 1 user user 1962 Dec 23 07:45 sources.md
   43   555  3096 notes_plan.md
   70  1065  6301 notes_statement.md
   94  1277  7673 notes_literature.md
  207  2897 17070 total
#4722 by QingyunQian, 2026-12-21T15:38:00Z, labels type:solution,no-checker,accepted
  [PC-90531] Solution: Quantitative MI–NH gap for a two-parameter ladder and persistence via invariant sectors
  Result: Use $W=I$, $S=I_6/6$, and $D_1+iD_2=B/6$ with $B$ the upper shift of weights $(1,2,6,2,1)$. We obtain $C_{\rm NH}^{(1)}=6/7$ and, for every odd $M$, $$4/C_{\rm NH}^{(M)}-4/C_{\rm MI}^{(M)}\ge 6^{1-M}/69984.$$ For the fixed faithful model $S_\theta'=pS_\theta\oplus(1-p)$ with any $0<p<1$, the same difference is at least $M p(1-p)^{M-1}/69984$ for **every** $M\ge1$. Under quarter-turn and reflection symmetry, the reciprocal quantity $4/C$ is the supremum of twice the sensitivity trace minus the cost over unconstrained moments, additive across reducing sectors. At one copy the NH optimum follows 

1 issue(s) name PC-90531
"community_issue": 3778
````

### TOOL RESULT  2026-12-23T07:45:22

````
[setup line removed]

## Main target
One faithful model, point and cost with C_MI(1) > C_NH(1) and C_MI(2) = C_NH(2), with an exact proof of the equality.
This settles the question in the negative. If the search shows that the mechanism cannot work, try to turn the obstruction into a proof.

[section on alternative targets removed]

## The bar
- arXiv:2208.07386v4: persistence for MI-Holevo, NH-Holevo and MI-SLD at full rank. MI-NH closes at two copies for a rank-deficient state (Corollary 21).
- Issue #4722 (accepted): two explicit families. Six-level ladder at all odd M. Flagged ladder at all M.
- arXiv:2611.19814: certified MI-NH gaps for specific finite-copy qubit and qutrit models (abstract, and the grading report for the N values).
- Two quick web searches found no newer answer.

## Open statement
arXiv:2208.07386v4, Table 2, cell for MI against NH: "GPT does not hold in general (Corollary 21 ). $S\succ 0$ remains open".

## Route
1. Write both bounds through the multiplier a (brief, section "Fixed-multiplier form"). A one-copy gap needs a deficit only at the
   one-copy optimum a1. Closure at M=2 needs zero deficit only at the two-copy optimum a2. These can differ when no symmetry fixes a.
2. Take S = p A + (1-p) K with K classical. Search small A (d = 3 or 4, two parameters) for a region of a with zero deficit
   for both A and A tensor A, and another region where A has a gap. This existence question is the crux and is untested.
3. If found, tune p, the classical Fisher matrix of K and W so that a1 has a gap and a2 has none. Then make the numbers exact.
   If every tested A has a gap for A tensor A at almost all a, switch to fallback 1 within 30 minutes.

## Risks
- The no-gap region may be only a lower-dimensional set, or A tensor A may have a gap wherever it matters.
- Equality at M=2 needs an exact measurement and a matching dual, not numerics.
- No SDP package was looked for here. The solver may have to be written by hand (dimension 9 or 16 with symmetry is small).
- Fallback 1 at even M needs a matrix-valued ladder argument that is not worked out.

## Problem faults
None that blocks work. Minor: the `summary` field is cut off in the middle of a sentence, and all sources carry the role "background".

=======
# Brief for PC-90531

## Exact statement
Finite-dimensional differentiable model at a point, faithful S, p>=2 real parameters, linearly independent tangents, real W>0.
rho = S^{⊗M}, D_j = d_j(S_θ^{⊗M}) at θ0.
- C_MI(M): infimum of the weighted covariance trace over joint POVMs and locally unbiased real estimators on the M copies.
  Outcomes centred at the reference parameter. Total covariance, no extra factor M.
- C_NH(M): minimise sum_ij W_ij Tr(rho L_ij) over Hermitian X_i with Tr(rho X_i)=0, Tr(D_j X_i)=δ_ij, and blocks
  L_ij = L_ji = L_ij^† for all i,j with [L_ij] - [X_i X_j] >= 0. The symmetry L_ij = L_ji is essential. Without it one gets SLD.
- Question: does C_MI(1) > C_NH(1) imply C_MI(M) > C_NH(M) for every integer M>=2 (same model, point, cost)?
- Success (proposal): a proof for every model and M, or one faithful model with a rigorous strict one-copy gap and exact equalit
[... 5380 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T07:45:22

````
command:
cd /WORK; head -c 14000 notes_literature.md
````

### TOOL RESULT  2026-12-23T07:45:22

````
[setup line removed]
Closest earlier result: arXiv:2208.07386v4, Corollary 21 (MI-NH gap closes at two copies, but only for a rank-deficient state). Table 2 of the same paper says "$S\succ 0$ remains open".

The verdict line is for the main target. Fallback 1 is PARTLY KNOWN and fallback 2 is mostly an extension of issue #4722.
"No hit" below means no hit in these searches. It is not a proof that nothing exists.

## Main target: a faithful counterexample at two copies

**Abstract statement.** Let S > 0 and let D_1..D_p be linearly independent traceless Hermitian matrices. Compare two values of
the same linear objective: over first and second moments of a POVM with real vector outcomes (separable cone), and over the relaxation
[[1, X], [X, L]] >= 0 with L_ij = L_ji Hermitian. There is an instance where the two values differ, but agree exactly for S⊗S and
D_j⊗S + S⊗D_j.

**Verdict: CLEAR. No public source found that gives it, or that proves the opposite.**

What was found:
- arXiv:2208.07386v4 (cache lines 758-776, 1202-1243, Appendix E.5). The example is a three-parameter rank-three model with vanishing support
  blocks of the SLDs. One copy: C_MI > C_S = 54/25. Two copies: C_MI(2) = C_S(2) = 27/25. Its criterion is separability of a Gram
  matrix built from support-kernel blocks. There is no kernel at full rank, so the construction does not carry over as it stands.
- The same paper settles the neighbouring full-rank pairs (MI-SLD in Theorem 19, and MI-Holevo and NH-Holevo). A counterexample therefore needs
  C_MI(1) > C_NH(1), with C_NH(2) still strictly above the Holevo value and above the SLD value at two copies.
- arXiv:2609.36874 (Theorem 1, cache lines 158-175). Full-rank persistence against the Holevo bound for all n. Its two-copy closure uses a rank-two state.
  It does not treat MI against NH.
- arXiv:2611.19814 (Secs. 7.2-7.4, cache lines 1240-1400). Certified MI-NH gaps for full-rank qubit models at N = 4, 5, 6 (SLD weight) and at N = 2
  (two general weights). For N = 2, 3 with SLD weight the paper says its certificates establish neither a gap nor equality.
  No case of a gap that closes is reported.
- arXiv:2610.38299 (abstract, Sec. 3 headings, Sec. 5.1). Exact Schur-Weyl reduction of both bounds at full rank. Useful as a tool. A word search found no persistence theorem.
- arXiv:2209.05218 (Sec. 7, cache lines 2415-2446). Numerical evidence that random two-parameter derivative pairs very often have a gap, for dimensions 4 to 17.
  This is a warning for the plan: zero deficit at two copies may be rare.
- arXiv:2404.01520 (Corollary 1, cache lines 323-332). C_MI > C_NH is possible for two parameters. One copy only.
- Issue #4722 and its README. Persistence for symmetric models only. It says the general implication remains open.
- Mathematics side (degree-two matrix-valued truncated moment problem, separable against relaxed cones under tensor powers). Only adjacent papers appeared
  in the result lists, none with this statement. Those papers were not opened. This side was covered by two queries, so it is the weakest part of the search.

Still new: everything in the target. A proof of persistence for all faithful models would also be new.

## Fallback 1: ladder models at every M

**Abstract statement.** Let B be a weighted shift and S a positive diagonal matrix. (a) Give the relaxed value in closed form. (b) Say exactly when no
POVM attains it. (c) Show that a gap at M = 1 forces a gap for every tensor power.

**Verdict: PARTLY KNOWN.**

- Issue #4722 has weights (1,2,6,2,1), S = I/6: C_NH(1) = 6/7, a gap for all odd M. The README (Sec. 4) also extends the flag argument to any strictly
  separated two-parameter model with the same symmetries. So every flagged symmetric ladder is already covered at all M.
- Zenodo 23489570 ("Bayesian Weak Commutativity Does Not Guarantee Attainability of the Nagaoka-Hayashi Bound"), TeX source opened:
  - Four-level ladder 1:2:3 with diagonal S, and a gap above 1/32. Exact optimum over all POVMs.
  - A ladde
[... 3663 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T07:47:51

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py --comments 3778 | cut -c1-1500 | head -40; cat out/log.md out/sources.md; P=/TOOLS/python3; for q in python3 $P; do $q -I -c "import sys,numpy,scipy,sympy,mpmath;print(sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; $q -I -c "import cvxpy" ; $q -I -c "import flint"; done 2>&1 | grep -v Trace
````

### TOOL RESULT  2026-12-23T07:47:52

````
Schuture, 2026-12-19T14:53:16Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

Schuture, 2026-12-20T23:17:43Z
  Thank you for your submission. Please address the following points, then comment with `/recheck`: 1. Please correct the displayed NH optimization by requiring L_ij=L_ji=L_ij† for every pair of indices and specifying Hermitian centered locally unbiased operators X_i with Tr(S^{⊗M} X_i)=0 and Tr((∂_j S_θ^{⊗M}|_{θ_0}) X_i)=δ_ij. The currently displayed constraint admits L=XX† and reduces the centered optimization to the SLD bound, whose full-rank gap persistence is already established in Theorem 19 of arXiv:2208.07386v4. The proper NH constraints appear in Eq. (5) of arXiv:2008.02612 and Eqs. (20) and (22) of arXiv:2209.05218. 2. Please remove the assertion that a faithful single-copy MI–NH gap requires p≥3, since the qubit exactness result restricts the physical dimension and Hayashi and Ouyang report two-parameter gap evidence at full-rank maximally mixed states in Sec. 7 and Figs. 5–6 of arXiv:2209.05218. An exact rational four-dimensional, two-parameter certificate also establishes C_NH≤0.291991<0.296413≤C_MI. 

Schuture, 2026-12-21T12:52:10Z
  Thank you for proposing this problem. It has been accepted as PC-90531 and will be listed in Physics Commons with proposer credit. 

3 comment(s) on #3778
# Log

## 2026-12-23 07:42 UTC
- Read the problem, its proposal thread and the earlier accepted result. The full question is open according to arXiv:2208.07386v4, Table 2.
- Two web searches found no newer answer.
- Ladder models: derived a one-copy NH formula by hand and compared it with a grid estimate of the MI value. Weights (1,2,6) show a gap (23 against about 22.80).
- SU(3) generator models: a first formula suggested a gap for the adjoint representation. It violated the block symmetry. The corrected linear program shows no gap for dimensions 3, 6, 8 and 27. Dead end for counterexamples.
- Decision: attempt a counterexample with an anisotropic multiplier, with ladder models at all copy numbers as the fallback.

## 2026-12-23 07:45 UTC
- Prior-work search finished. No public proof or counterexample found for MI-NH persistence at full rank.
- One-copy ladder gaps and an attainability criterion are already public (Zenodo 23489570, issue #4722). A ladder result would need even copy numbers without a flag to be new.
- The persistence argument with a flag already covers all two-parameter models with the symmetries of issue #4722.
- One cited paper (arXiv:2609.35975) could not be opened because a PDF tool is missing.
# Sources opened

- https://arxiv.org/abs/2208.07386 (v4): abstract, Table 2, Section VII, Corollary 21. States that MI-NH persistence for S > 0 "remains open".
- https://arxiv.org/abs/2611.19814: abstract and section list. Certified gaps above the NH bound for specific models.
- https://arxiv.org/abs/2612.19789: abstract and section list. Attainability of the NH bound for spin factor models.
- https://arxiv.org/abs/2609.36874: selected passages found by word search. Two-copy closure of a gap to the Holevo bound at rank two.
- https://arxiv.org/abs/2610.38299: selected passages found by word search. Schur-Weyl reduction of finite-copy bounds.

## Added by the prior-work search
- https://
[... 1718 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T07:48:05

````
command:
cd /WORK; mkdir -p work out/src out/runs
cat > work/fns.py <<'E'
import numpy as np
from scipy.optimize import minimize, linprog
def syms(d):
    B=[]
    for i in range(d):
        for j in range(i,d):
            M=np.zeros((d,d)); M[i,j]=M[j,i]=1; B.append(M)
    return np.array(B)
def f_nh(T1,T2,R,eps=(1e-2,1e-3,1e-4,1e-5,1e-6)):
    """real symmetric data: max 2TrT1X1+2TrT2X2-TrR(X1^2+X2^2)-||R^.5[X1,X2]R^.5||_1"""
    d=len(R); B=syms(d); n=len(B); w,U=np.linalg.eigh(R); s=(U*np.sqrt(w))@U.T
    def obj(v,e):
        X=np.tensordot(v[:n],B,1); Y=np.tensordot(v[n:],B,1)
        K=s@(X@Y-Y@X)@s
        l,V=np.linalg.eigh(1j*K); q=np.sqrt(l*l+e*e)
        val=2*np.sum(T1*X)+2*np.sum(T2*Y)-np.sum(R*(X@X+Y@Y))-np.sum(q-0*e)
        Z=((V*(l/q))@V.conj().T); H=np.real(1j*(s@Z@s))   # d sum q = Tr Z i dK 
        # Re Tr(Z i s dC s)=Tr(H dC), dC=dX Y - Y dX + X dY - dY X
        gX=2*T1-(R@X+X@R)-(Y@H-H@Y).T; gY=2*T2-(R@Y+Y@R)-(H@X-X@H).T
        gX=(gX+gX.T)/2; gY=(gY+gY.T)/2
        return -val,-np.concatenate([np.tensordot(B,gX,2),np.tensordot(B,gY,2)])
    v=np.random.randn(2*n)*.1
    for e in eps:
        r=minimize(obj,v,args=(e,),jac=True,method='BFGS',options=dict(gtol=1e-9,maxiter=3000)); v=r.x
    val=-obj(v,0.)[0]
    return val,np.tensordot(v[:n],B,1),np.tensordot(v[n:],B,1)
def f_mi(T1,T2,R,iters=25,N=400,rng=np.random.default_rng(0),tol=1e-7):
    """column generation, returns lower value, upper bound on f_mi, Y"""
    d=len(R); iu=[(i,j) for i in range(d) for j in range(i,d)]
    P=rng.normal(size=(N,d)); 
    for M in (T1,T2,T1+T2,T1-T2): P=np.vstack([P,np.linalg.eigh(M)[1].T])
    P/=np.linalg.norm(P,axis=1)[:,None]
    w0=np.linalg.eigvalsh(R)[0]
    for it in range(iters):
        g=(np.einsum('ni,ij,nj->n',P,T1,P)**2+np.einsum('ni,ij,nj->n',P,T2,P)**2)/np.einsum('ni,ij,nj->n',P,R,P)
        A=np.array([P[:,i]*P[:,j] for i,j in iu]); b=[1. if i==j else 0. for i,j in iu]
        r=linprog(-g,A_eq=A,b_eq=b,method='highs')
        y=-r.eqlin.marginals; Y=np.zeros((d,d))
        for (i,j),t in zip(iu,y):
            Y[i,j]+=t/2; Y[j,i]+=t/2
        lam=lambda x:np.linalg.eigh(Y-2*x[0]*T1-2*x[1]*T2+(x@x)*R)
        act=P[r.x>1e-9]; new=[]; worst=0
        X0=[np.array([p@T1@p,p@T2@p])/(p@R@p) for p in act]
        sc=max(np.linalg.norm(x) for x in X0)
        X0+=list(rng.normal(size=(12,2))*sc*.7)
        for x in X0:
            def h(x):
                l,V=lam(x); p=V[:,0]; return l[0],np.array([-2*p@T1@p+2*x[0]*(p@R@p),-2*p@T2@p+2*x[1]*(p@R@p)])
            q=minimize(h,x,jac=True,method='BFGS'); l,V=lam(q.x); new.append(V[:,0]); worst=min(worst,l[0])
            if l[1]-l[0]<1e-3: new.append(V[:,1])
        ub=np.trace(Y)-worst*d
        if ub+r.fun<tol: break
        P=np.vstack([act,P[-300:],new])
    return -r.fun,ub,Y
E
cat > work/s1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from fns import *
rng=np.random.default_rng(int(sys.argv[2])); d=int(sys.argv[3])
for t in range(int(sys.argv[4])):
    R=np.diag(rng.dirichlet(np.ones(d)*3)) if t%2 else np.eye(d)/d
    T=[]
    for k in range(2):
        M=rng.integers(-3,4,size=(d,d)).astype(float); M=M+M.T; M-=np.trace(M)/d*np.eye(d); T.append(M/10)
    a,_,_=f_nh(*T,R); lo,ub,Y=f_mi(*T,R)
    print(t,'nh %.6f mi [%.6f,%.6f] rel gap %.2e'%(a,lo,ub,1-ub/a),flush=True)
E
export OMP_NUM_THREADS=1
P=/TOOLS/python3
time timeout 300 $P -I work/s1.py work 1 2 3; time timeout 300 $P -I work/s1.py work 1 3 14
````

### TOOL RESULT  2026-12-23T07:48:11

````
0 nh 1.834400 mi [1.834400,1.834400] rel gap -2.20e-07
1 nh 1.195131 mi [1.195131,1.195131] rel gap -3.46e-07
2 nh 1.025964 mi [1.025964,1.025964] rel gap -2.03e-07

real	0m0.922s
user	0m1.317s
sys	0m0.095s
/WORK/work/fns.py:17: RuntimeWarning: invalid value encountered in divide
  Z=((V*(l/q))@V.conj().T); H=np.real(1j*(s@Z@s))   # d sum q = Tr Z i dK
0 nh 2.756900 mi [2.756901,2.756901] rel gap -2.11e-07
1 nh 8.232878 mi [8.232878,8.232878] rel gap -7.34e-08
/WORK/work/fns.py:17: RuntimeWarning: invalid value encountered in divide
  Z=((V*(l/q))@V.conj().T); H=np.real(1j*(s@Z@s))   # d sum q = Tr Z i dK
2 nh 3.289690 mi [3.289690,3.289690] rel gap -1.81e-07
3 nh 3.500513 mi [3.500513,3.500513] rel gap -1.84e-07
4 nh 4.419049 mi [4.419050,4.419050] rel gap -1.40e-07
5 nh 6.198138 mi [6.198138,6.198138] rel gap -9.27e-08
6 nh 5.468683 mi [5.468684,5.468684] rel gap -7.66e-08
7 nh 2.908439 mi [2.908440,2.908440] rel gap -2.17e-07
8 nh 2.603094 mi [2.603095,2.603095] rel gap -2.34e-07
9 nh 7.165973 mi [7.165974,7.165974] rel gap -6.13e-08
10 nh 2.911058 mi [2.911059,2.911059] rel gap -2.12e-07
11 nh 5.310711 mi [5.310711,5.310711] rel gap -1.06e-07
12 nh 1.839574 mi [1.839574,1.839574] rel gap -2.66e-07
13 nh 7.280664 mi [7.280665,7.280665] rel gap -8.27e-08

real	0m5.123s
user	0m5.562s
sys	0m0.154s
````

### TOOL CALL Bash  2026-12-23T07:48:18

````
command:
cd /WORK; export OMP_NUM_THREADS=1
P=/TOOLS/python3
for s in 1 2; do timeout 280 $P -I -W ignore work/s1.py work $s 3 150 > runs/r3_$s.log & done; for s in 1 2; do timeout 280 $P -I -W ignore work/s1.py work $s 4 60 > runs/r4_$s.log & done; wait
for f in 3 4; do cat runs/r${f}_*.log | wc -l; cat runs/r${f}_*.log | sort -g -k9 | tail -4; done
````

### TOOL RESULT  2026-12-23T07:49:10

````
[1]   Done                    timeout 280 $P -I -W ignore work/s1.py work $s 3 150 > runs/r3_$s.log
[2]   Done                    timeout 280 $P -I -W ignore work/s1.py work $s 3 150 > runs/r3_$s.log
[3]-  Done                    timeout 280 $P -I -W ignore work/s1.py work $s 4 60 > runs/r4_$s.log
[4]+  Done                    timeout 280 $P -I -W ignore work/s1.py work $s 4 60 > runs/r4_$s.log
300
98 nh 4.452466 mi [4.452467,4.452467] rel gap -1.20e-07
98 nh 5.492490 mi [5.492491,5.492491] rel gap -1.10e-07
99 nh 2.391545 mi [2.391545,2.391545] rel gap -3.72e-08
99 nh 3.546601 mi [3.546602,3.546602] rel gap -1.74e-07
120
8 nh 5.295780 mi [5.295779,5.295789] rel gap -1.61e-06
8 nh 8.327904 mi [8.327903,8.327910] rel gap -6.40e-07
9 nh 16.080785 mi [16.080775,16.080825] rel gap -2.49e-06
9 nh 16.836752 mi [16.836747,16.836758] rel gap -3.60e-07
````

### TOOL CALL Bash  2026-12-23T07:49:14

````
command:
cd /WORK; for f in 3 4; do cat runs/r${f}_*.log | sort -g -k8 | tail -4;  cat runs/r${f}_*.log | awk '$8>1e-6'|wc -l; done; nproc; uptime
````

### TOOL RESULT  2026-12-23T07:49:14

````
86 nh 1.760000 mi [1.760000,1.760000] rel gap -6.63e-09
29 nh 1.589418 mi [1.589418,1.589418] rel gap -5.63e-09
25 nh 5.552741 mi [5.552741,5.552741] rel gap -4.38e-09
96 nh 3.800070 mi [3.800070,3.800070] rel gap -4.82e-10
0
55 nh 10.555231 mi [10.504599,10.504614] rel gap 4.80e-03
54 nh 5.523960 mi [5.473479,5.473480] rel gap 9.14e-03
7 nh 7.847154 mi [7.766348,7.766350] rel gap 1.03e-02
43 nh 12.679408 mi [12.433499,12.433523] rel gap 1.94e-02
15
1
 07:49:14 up 22 days,  8:59,  4 users,  load average: 195.32, 194.90, 191.86
````

### TOOL CALL Bash  2026-12-23T07:50:06

````
command:
cd /WORK; export OMP_NUM_THREADS=1
P=/TOOLS/python3
cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M') UTC
- Public issue search: only #4722 names the problem. Proposal thread #3778 unchanged in substance.
- Exactness criterion derived: if commuting X1, X2 and antisymmetric N solve T1 = R.X1 + [N,X2]/2, T2 = R.X2 - [N,X1]/2 with [[R,N],[-N,R]] >= 0, then a projective measurement attains NH in that sector.
- This holds near every one-parameter (rank-one) multiplier with simple score spectrum. Route: flagged sum of a qubit B (pins the one-copy multiplier in the gap region of A) and a small weight of a gap model A. At two copies the multiplier moves close to rank one, where nothing has a gap.
- Random search, real two-parameter models: no gap in 300 qutrit samples, gaps up to 2 percent in 15 of 120 four-level samples.
E
cat > work/two.py <<'E'
import numpy as np
from scipy.sparse.linalg import gmres
def bas(n):
    S=[];A=[]
    for i in range(n):
        for j in range(i,n):
            M=np.zeros((n,n)); M[i,j]=M[j,i]=1; S.append(M)
            if j>i:
                M=np.zeros((n,n)); M[i,j]=1; M[j,i]=-1; A.append(M)
    return np.array(S),np.array(A).reshape(-1,n,n)
_c={}
def solve(T1,T2,R,x0=None,steps=12):
    """Newton for the exactness system. returns ok,X1,X2,N"""
    n=len(R)
    if n not in _c: _c[n]=bas(n)
    S,A=_c[n]; ns,na=len(S),len(A); iu=np.triu_indices(n); ia=np.triu_indices(n,1)
    if x0 is None:
        # eps=0 point: SLD
        K=np.kron(R,np.eye(n))+np.kron(np.eye(n),R)
        X1=np.linalg.solve(K,2*T1.ravel()).reshape(n,n); X1=(X1+X1.T)/2
        l,V=np.linalg.eigh(X1); r=V.T@R@V; t=V.T@T2@V; x2=np.diag(t)/np.diag(r)
        X2=(V*x2)@V.T; rem=t-(r*x2+(r*x2).T)/2
        # rem = -1/2 [N,X1]= -1/2 N_kl (l_l-l_k)
        d=l[None]-l[:,None]; np.fill_diagonal(d,1); N=-2*rem/d; np.fill_diagonal(N,0); N=V@N@V.T
        x0=(X1,X2,N)
    X1,X2,N=x0
    com=lambda a,b:a@b-b@a
    for k in range(steps):
        E1=(R@X1+X1@R+com(N,X2))/2-T1; E2=(R@X2+X2@R-com(N,X1))/2-T2; E3=com(X1,X2)
        res=max(abs(E1).max(),abs(E2).max(),abs(E3).max())
        if res<1e-13: break
        e=np.concatenate([E1[iu],E2[iu],E3[ia]])
        f=lambda a,b,c:np.concatenate([a[:,iu[0],iu[1]],b[:,iu[0],iu[1]],c[:,ia[0],ia[1]]],1)
        rs=(R@S+S@R)/2
        J=np.vstack([f(rs,-(N@S-S@N)/2,S@X2-X2@S),f((N@S-S@N)/2,rs,X1@S-S@X1),f((A@X2-X2@A)/2,-(A@X1-X1@A)/2,0*A)]).T
        dx=np.linalg.solve(J,-e); 
        X1=X1+np.tensordot(dx[:ns],S,1);X2=X2+np.tensordot(dx[ns:2*ns],S,1);N=N+np.tensordot(dx[2*ns:],A,1)
    M=np.block([[R,N],[-N,R]]); m=np.linalg.eigvalsh(M)[0]/np.linalg.eigvalsh(R)[0]
    return res<1e-10 and m>0,m,(X1,X2,N)
def symanti(d):
    P=[];Q=[]
    for i in range(d):
        for j in range(i,d):
            v=np.zeros((d,d)); v[i,j]=v[j,i]=1; P.append(v.ravel()/np.linalg.norm(v))
            if j>i: w=np.zeros((d,d)); w[i,j]=1;w[j,i]=-1; Q.append(w.ravel()/np.sqrt(2))
    return np.array(P),np.array(Q)
def pair(m1,m2):
    k=np.kron; return k(m1[0],m2[0]),k(m1[1],m2[0])+k(m1[0],m2[1]),k(m1[2],m2[0])+k(m1[0],m2[2])
def res(V,m): return tuple(V@x@V.T for x in m)
def sectors2(B,A):
    """unweighted two-copy sectors [(name,power of (1-p),power of p,mult,(R,D1,D2))]"""
    sB,aB=symanti(2); sA,aA=symanti(4); BB=pair(B,B); AA=pair(A,A)
    return [('BBs',2,0,1,res(sB,BB)),('BBa',2,0,1,res(aB,BB)),('BA',1,1,2,pair(B,A)),('AAs',0,2,1,res(sA,AA)),('AAa',0,2,1,res(aA,AA))]
sx=np.array([[0,1.],[1,0]]); sz=np.diag([1.,-1]); I=np.eye(2)
B0=((I+.8*sx)/2,sz/2,.3*sx)
E
cat > work/s2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from fns import *; from two import *
# regenerate gap models, R=I/4 only, isotropic multiplier; report eps0 per sector as function of rotation
cands=[]
for seed in (1,2):
    rng=np.random.default_rng(seed); d=4
    for t in range(60):
        R=np.diag(rng.dirichlet(np.ones(d)*3)) if t%2 else np.eye(d)/d
        T=[]
        for k in range(2):
            M=rng.integers(-3,4,size=(d,d)).astype(float); M=M+M.T; M-=np.trace(M)/d*np.eye(d); T.append(M/10)
        if t%2==0: cands.append((seed,t,R,T))
def eps0(A,name=None):
    out={}
    for nm,a,b,m,(r,d1,d2) in sectors2(B0,A):
        if nm[0:2]=='BB' and name!='BB': continue
        last=0; x=None
        for e in np.arange(.02,1.01,.04):
            if x is not None: x=(x[0],x[1]*e/last,x[2]*e/last)
            try: ok,mm,x=solve(d1,e*d2,r,x)
            except np.linalg.LinAlgError: ok=False
            if not ok: break
            last=e
        out[nm]=round(last,2)
    return out
print('BB',eps0((np.eye(4)/4,np.zeros((4,4)),np.zeros((4,4))),'BB'))
for seed,t,R,T in cands:
    nh=f_nh(*T,R)[0]; ub=f_mi(*T,R,iters=8,tol=1e-4)[1]; g=1-ub/nh
    if g<1e-3: continue
    print(seed,t,'gap %.4f nh %.3f'%(g,nh),flush=True)
    for th in np.arange(0,np.pi,np.pi/6):
        c,s=np.cos(th),np.sin(th)
        k=1/np.sqrt(nh)
        A=(R,k*(c*T[0]+s*T[1]),k*(-s*T[0]+c*T[1])); print('   th %.2f'%th,eps0(A))
E
timeout 200 $P -I -W ignore work/s2.py work
````

### TOOL RESULT  2026-12-23T07:50:19

````
BB {'BBs': np.float64(0.98), 'BBa': np.float64(0.98), 'BA': 0, 'AAs': 0, 'AAa': 0}
1 54 gap 0.0088 nh 5.524
   th 0.00 {'BA': np.float64(0.06), 'AAs': np.float64(0.3), 'AAa': np.float64(0.62)}
   th 0.52 {'BA': np.float64(0.06), 'AAs': np.float64(0.26), 'AAa': np.float64(0.66)}
   th 1.05 {'BA': np.float64(0.06), 'AAs': np.float64(0.26), 'AAa': np.float64(0.54)}
   th 1.57 {'BA': np.float64(0.02), 'AAs': np.float64(0.22), 'AAa': np.float64(0.54)}
   th 2.09 {'BA': 0, 'AAs': np.float64(0.38), 'AAa': np.float64(0.7)}
   th 2.62 {'BA': np.float64(0.02), 'AAs': np.float64(0.26), 'AAa': np.float64(0.46)}
````

### TOOL CALL Bash  2026-12-23T07:50:31

````
command:
cd /WORK; export OMP_NUM_THREADS=1
P=/TOOLS/python3
cat > work/s3.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1])
import numpy as np
from fns import *; from two import *
t0=time.time(); rng=np.random.default_rng(100+int(sys.argv[2])); d=4; R=np.eye(4)/4
def e0(sec):
    nm,a,b,m,(r,d1,d2)=sec; last=0;x=None
    for e in (.05,.1,.15,.2,.25,.3,.35,.4,.5,.6):
        if x is not None: x=(x[0],x[1]*e/last,x[2]*e/last)
        try: ok,mm,x=solve(d1,e*d2,r,x)
        except np.linalg.LinAlgError: ok=False
        if not ok: break
        last=e
    return last
n=0
while time.time()-t0<55:
    n+=1; T=[]
    for k in range(2):
        M=rng.integers(-2,3,size=(d,d)).astype(float); M=np.triu(M)+np.triu(M,1).T; M-=np.trace(M)/d*np.eye(d); T.append(M)
    nh=f_nh(*T,R,eps=(1e-1,1e-3,1e-5))[0]; ub=f_mi(*T,R,iters=6,tol=1e-3*nh)[1]; g=1-ub/nh
    if g<6e-3: continue
    best=(0,)
    for c,s in ((1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(2,-1),(1,-2)):
        h=1/np.hypot(c,s)/np.sqrt(nh)
        for kap in (.5,1,2):
            A=(R,h*kap*(c*T[0]+s*T[1]),h*kap*(-s*T[0]+c*T[1])); S=sectors2(B0,A)
            q=e0(S[3])
            if q<.15: break
            q=min(q,e0(S[4]))
            if q<=best[0]: break
            v=min(q,e0(S[2]))
            if v>best[0]: best=(v,q,c,s,kap)
    print('%.4f'%(g*best[0]),'gap %.4f nh %.3f'%(g,nh),best,[(4*x).astype(int)[np.triu_indices(4)].tolist() for x in T],flush=True)
print('# n',n)
E
for s in 1 2 3 4; do timeout 90 $P -I -W ignore work/s3.py work $s > runs/s3_$s.log 2>&1 & done; wait; grep -h '#' runs/s3_*; cat runs/s3_*.log|sort -gr|head -12
````

### TOOL RESULT  2026-12-23T07:51:27

````
[1]   Done                    timeout 90 $P -I -W ignore work/s3.py work $s > runs/s3_$s.log 2>&1
[2]   Done                    timeout 90 $P -I -W ignore work/s3.py work $s > runs/s3_$s.log 2>&1
[3]-  Done                    timeout 90 $P -I -W ignore work/s3.py work $s > runs/s3_$s.log 2>&1
[4]+  Done                    timeout 90 $P -I -W ignore work/s3.py work $s > runs/s3_$s.log 2>&1
# n 340
# n 340
# n 342
# n 340
0.0003 gap 0.0066 nh 184.389 (0.05, 0.15, 2, 1, 0.5) [[2, -8, 4, 4, -2, 4, -4, -2, -8, 2], [-4, -4, 4, -8, 8, -8, -8, 4, 4, -8]]
# n 342
# n 340
# n 340
# n 340
````

### TOOL CALL Bash  2026-12-23T07:51:39

````
command:
cd /WORK; export OMP_NUM_THREADS=1
P=/TOOLS/python3
grep -H -E "rel gap [1-9]\.[0-9]+e-0[23]" runs/r4_*.log
cat > work/s4.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from fns import *; from two import *
def e0(sec):
    nm,a,b,m,(r,d1,d2)=sec; last=0;x=None
    for e in (.03,.06,.1,.15,.2,.25,.3,.35,.4,.5,.6):
        if x is not None: x=(x[0],x[1]*e/last,x[2]*e/last)
        try: ok,mm,x=solve(d1,e*d2,r,x)
        except np.linalg.LinAlgError: ok=False
        if not ok: break
        last=e
    return last
seed,t0=map(int,sys.argv[2:4]); rng=np.random.default_rng(seed); d=4
for t in range(t0+1):
    R=np.diag(rng.dirichlet(np.ones(d)*3)) if t%2 else np.eye(d)/d
    T=[]
    for k in range(2):
        M=rng.integers(-3,4,size=(d,d)).astype(float); M=M+M.T; M-=np.trace(M)/d*np.eye(d); T.append(M/10)
q=np.round(np.diag(R)*20); q[np.argmax(q)]+=20-q.sum(); R=np.diag(q/20)
nh=f_nh(*T,R)[0]; ub=f_mi(*T,R,iters=8,tol=1e-3*nh)[1]
print(seed,t0,'R*20',q,'nh %.3f gap %.4f'%(nh,1-ub/nh),[(40*x).round().astype(int)[np.triu_indices(4)].tolist() for x in T])
for c,s in ((1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(2,-1),(1,-2)):
    h=1/np.hypot(c,s)/np.sqrt(nh); row=[]
    for kap in (.35,.6,1,1.6,2.5):
        S=sectors2(B0,(R,h*kap*(c*T[0]+s*T[1]),h*kap*(-s*T[0]+c*T[1])))
        if not row: row=[e0(S[3]),e0(S[4]),'|']
        row.append(e0(S[2]))
    print((c,s),*row)
E
for a in $(grep -H -E "rel gap [1-9]\.[0-9]+e-0[23]" runs/r4_*.log | sed 's/.*r4_\(.\).log:\([0-9]*\) .*/\1,\2/'); do timeout 100 $P -I -W ignore work/s4.py work ${a%,*} ${a#*,} > runs/s4_$a.log 2>&1 & done; wait; cat runs/s4_*
````

### TOOL RESULT  2026-12-23T07:51:40

````
runs/r4_1.log:19 nh 11.317244 mi [11.304991,11.305018] rel gap 1.08e-03
runs/r4_1.log:27 nh 8.162002 mi [8.153624,8.153633] rel gap 1.03e-03
runs/r4_1.log:43 nh 12.679408 mi [12.433499,12.433523] rel gap 1.94e-02
runs/r4_1.log:54 nh 5.523960 mi [5.473479,5.473480] rel gap 9.14e-03
runs/r4_1.log:55 nh 10.555231 mi [10.504599,10.504614] rel gap 4.80e-03
runs/r4_2.log:7 nh 7.847154 mi [7.766348,7.766350] rel gap 1.03e-02
[1]   Done                    timeout 100 $P -I -W ignore work/s4.py work ${a%,*} ${a#*,} > runs/s4_$a.log 2>&1
[4]   Done                    timeout 100 $P -I -W ignore work/s4.py work ${a%,*} ${a#*,} > runs/s4_$a.log 2>&1
[5]-  Done                    timeout 100 $P -I -W ignore work/s4.py work ${a%,*} ${a#*,} > runs/s4_$a.log 2>&1
[2]   Done                    timeout 100 $P -I -W ignore work/s4.py work ${a%,*} ${a#*,} > runs/s4_$a.log 2>&1
[6]+  Done                    timeout 100 $P -I -W ignore work/s4.py work ${a%,*} ${a#*,} > runs/s4_$a.log 2>&1
[3]+  Done                    timeout 100 $P -I -W ignore work/s4.py work ${a%,*} ${a#*,} > runs/s4_$a.log 2>&1
1 19 R*20 [5. 2. 9. 4.] nh 11.799 gap -0.0011 [[16, 8, -12, 8, -16, 4, -16, -24, 12, 24], [6, -16, 0, -16, -2, -12, 12, -10, 0, 6]]
(1, 0) 0.25 0.6 | 0.1 0.1 0.15 0.1 0.1
(0, 1) 0.15 0.35 | 0.06 0.06 0.06 0.03 0
(1, 1) 0.1 0.15 | 0.06 0.06 0 0.03 0.03
(1, -1) 0.2 0.5 | 0.1 0.06 0.06 0.1 0.06
(2, 1) 0.15 0.2 | 0.06 0.06 0.03 0.06 0.03
(1, 2) 0.2 0.35 | 0.06 0.06 0.03 0 0.1
(2, -1) 0.25 0.6 | 0.1 0.06 0.1 0.1 0.15
(1, -2) 0.1 0.4 | 0.03 0.03 0.03 0.03 0.03
1 27 R*20 [ 3.  5.  2. 10.] nh 8.350 gap -0.0012 [[0, 20, 4, 0, -16, 16, -20, 0, 8, 16], [-2, -8, 4, -4, 6, 0, -20, 6, -12, -10]]
(1, 0) 0.2 0.6 | 0.1 0.1 0.06 0.03 0
(0, 1) 0.03 0.35 | 0 0 0 0 0
(1, 1) 0.25 0.6 | 0.1 0.1 0.06 0.03 0.06
(1, -1) 0.2 0.3 | 0.06 0.06 0.06 0 0
(2, 1) 0.3 0.6 | 0.1 0.1 0.06 0.06 0.03
(1, 2) 0.03 0.1 | 0.06 0.06 0.03 0.03 0
(2, -1) 0.1 0.3 | 0.06 0.06 0.06 0 0
(1, -2) 0.35 0.4 | 0.1 0.1 0.1 0.06 0
1 43 R*20 [8. 9. 2. 1.] nh 11.671 gap 0.0203 [[-28, -16, 20, 12, 20, -4, -12, 20, 4, -12], [6, 16, 20, 4, -10, 16, -8, -2, -8, 6]]
(1, 0) 0.15 0.6 | 0.1 0.06 0.06 0.03 0.25
(0, 1) 0.06 0.06 | 0.06 0.03 0.03 0 0.03
(1, 1) 0.15 0.15 | 0.1 0.06 0 0.03 0.03
(1, -1) 0.15 0.5 | 0.1 0.06 0.03 0.06 0.1
(2, 1) 0.1 0.25 | 0.06 0.03 0 0 0.15
(1, 2) 0 0.1 | 0.03 0.03 0 0 0
(2, -1) 0.25 0.4 | 0.1 0.06 0.1 0.1 0.15
(1, -2) 0.15 0.4 | 0.06 0.03 0.03 0.03 0
1 54 R*20 [5. 5. 5. 5.] nh 5.524 gap 0.0087 [[-6, -8, -12, -16, 10, 0, 12, 10, 4, -14], [-12, 8, 4, -12, -4, 4, 4, -12, 8, 28]]
(1, 0) 0.3 0.6 | 0.1 0.06 0.06 0.1 0
(0, 1) 0.2 0.5 | 0.06 0.06 0.03 0 0.03
(1, 1) 0.1 0.2 | 0.03 0.03 0.03 0 0.03
(1, -1) 0.3 0.5 | 0.1 0.06 0 0.06 0.15
(2, 1) 0.3 0.6 | 0.1 0.06 0.06 0.06 0.1
(1, 2) 0.25 0.5 | 0.06 0.06 0.06 0 0.06
(2, -1) 0.25 0.4 | 0.1 0.06 0.03 0.06 0
(1, -2) 0.35 0.6 | 0.1 0.1 0 0.1 0.35
1 55 R*20 [4. 3. 4. 9.] nh 10.835 gap 0.0048 [[-2, 16, -4, 4, 14, -12, 0, -26, 12, 14], [24, 0, -16, 8, -8, -16, -16, 0, 12, -16]]
(1, 0) 0.2 0.5 | 0.06 0.06 0.03 0.06 0
(0, 1) 0.1 0.2 | 0.06 0.03 0.03 0.03 0.03
(1, 1) 0.3 0.6 | 0.1 0.06 0.03 0.1 0.25
(1, -1) 0.06 0.3 | 0.06 0.06 0.03 0.03 0
(2, 1) 0.2 0.4 | 0.06 0.06 0.03 0.06 0.03
(1, 2) 0.2 0.6 | 0.1 0.06 0.03 0.1 0.06
(2, -1) 0.1 0.15 | 0.03 0.03 0 0.03 0
(1, -2) 0.15 0.4 | 0.06 0.06 0.03 0.03 0
2 7 R*20 [4. 5. 7. 4.] nh 7.851 gap 0.0074 [[-2, -8, -20, 4, 14, 12, -20, -18, 12, 6], [6, 0, 4, 0, -26, 12, 4, -2, 0, 22]]
(1, 0) 0.25 0.6 | 0.1 0.1 0.06 0.06 0
(0, 1) 0.3 0.5 | 0.06 0.06 0 0.03 0.03
(1, 1) 0.2 0.25 | 0.06 0.06 0 0.03 0
(1, -1) 0.3 0.5 | 0.1 0.1 0.03 0.06 0.06
(2, 1) 0.2 0.35 | 0.06 0.06 0.06 0.06 0
(1, 2) 0.3 0.35 | 0.1 0.06 0 0.03 0.03
(2, -1) 0.3 0.6 | 0.1 0.1 0.03 0.06 0.03
(1, -2) 0.1 0.2 | 0.03 0.03 0.03 0.03 0.03
````

### TOOL CALL Bash  2026-12-23T07:52:03

````
command:
cd /WORK; export OMP_NUM_THREADS=1
P=/TOOLS/python3
cat > work/model.py <<'E'
import numpy as np
from two import *
def tri(v):
    M=np.zeros((4,4)); M[np.triu_indices(4)]=v; return M+np.triu(M,1).T
U=tri([-6,-8,-12,-16,10,0,12,10,4,-14]); V=tri([-12,8,4,-12,-4,4,4,-12,8,28])
U-=np.trace(U)/4*np.eye(4); V-=np.trace(V)/4*np.eye(4)
def modelA(kinv): return (np.eye(4)/4,(U-2*V)/kinv,(2*U+V)/kinv)
def two_copy(A,p,w,a0=None,B=B0):
    S=sectors2(B,A); S=[(nm,m*(1-p)**i*p**j,s) for nm,i,j,m,s in S]; sw=np.array([1,np.sqrt(w)]); st={}
    def F(a,st):
        r=-np.diag(sw); mn=9; new={}
        for nm,c,(R,D1,D2) in S:
            x=st.get(nm)
            if x is None:
                x=None
                for e in np.linspace(.2,1,5):
                    prev=x; x=solve(a[0,0]*D1+a[0,1]*D2,e*(a[1,0]*D1+a[1,1]*D2),R,None if x is None else (x[0],x[1]*e/(e-.2),x[2]*e/(e-.2)))[2]
            ok,m,x=solve(a[0,0]*D1+a[0,1]*D2,a[1,0]*D1+a[1,1]*D2,R,x); new[nm]=x; mn=min(mn,m)
            r=r+c*np.array([[np.sum(D1*x[0]),np.sum(D2*x[0])],[np.sum(D1*x[1]),np.sum(D2*x[1])]])
        return r,mn,new
    a=np.diag(sw/np.array([2,.78])) if a0 is None else a0
    for k in range(12):
        r,mn,st=F(a,st)
        if abs(r).max()<1e-12: break
        J=np.zeros((4,4))
        for q in range(4):
            h=np.zeros(4); h[q]=1e-6; J[:,q]=(F(a+h.reshape(2,2),st)[0]-r).ravel()/1e-6
        a=a-np.linalg.solve(J,r.ravel()).reshape(2,2)
    ms={nm:solve(a[0,0]*D1+a[0,1]*D2,a[1,0]*D1+a[1,1]*D2,R,st[nm])[:2] for nm,c,(R,D1,D2) in S}
    return abs(r).max(),a,np.trace([email redacted](sw)),ms,st
E
cat > work/s5.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from fns import *; from model import *
from scipy.optimize import minimize
def one_nh(A,p,w,B=B0):
    secs=[(1-p,B),(p,A)]; sw=np.array([1,np.sqrt(w)])
    def val(al,full=False):
        t=2*np.sum(np.diag(al)*sw); 
        t-=(1-p)*np.linalg.eigvalsh(al@al.T)[1]
        T=(al[0,0]*A[1]+al[0,1]*A[2],al[1,0]*A[1]+al[1,1]*A[2])
        fa=f_nh(*T,A[0],eps=(1e-1,1e-3,1e-5)); return t-p*fa[0],T,fa
    return val
for kinv in (12,16,20,28,40):
    A=modelA(kinv); n=f_nh(A[1],A[2],A[0])[0]; u=f_mi(A[1],A[2],A[0],iters=8,tol=1e-4*n)[1]
    print('kinv',kinv,'fA(I) %.3f gap %.4f'%(n,1-u/n),end=' ')
    if kinv==12: print('B check',f_nh(B0[1],B0[2],B0[0])[0],f_nh(B0[1]*.7+.2*B0[2],B0[2]*.3,B0[0])[0],np.linalg.eigvalsh(np.array([[.7,.2],[0,.3]])@np.array([[.7,.2],[0,.3]]).T)[1])
    print()
    for p in (.01,.03):
        for w in (.0025,.005,.01,.02,.04):
            try: r,a,C,ms,_=two_copy(A,p,w)
            except Exception as e: print(p,w,'fail',e); continue
            print('  p',p,'w',w,'res %.0e C2 %.5f'%(r,C),'a',a.round(4).ravel().tolist(),{k:(int(v[0]),round(float(v[1]),2)) for k,v in ms.items()})
E
timeout 100 $P -I -W ignore work/s5.py work
````

### TOOL RESULT  2026-12-23T07:52:14

````
kinv 12 fA(I) 306.887 gap 0.0082 B check 1.0000000000000007 0.5380345680832468 0.5380350850198274

  p 0.01 w 0.0025 res 1e-15 C2 0.14311 a [0.1409, -0.0053, -0.0003, 0.045] {'BBs': (1, 0.77), 'BBa': (1, 1.0), 'BA': (1, 0.37), 'AAs': (1, 0.15), 'AAa': (1, 0.48)}
  p 0.01 w 0.005 res 1e-13 C2 0.14531 a [0.141, -0.0058, -0.0004, 0.0608] {'BBs': (1, 0.6), 'BBa': (1, 1.0), 'BA': (0, -0.04), 'AAs': (0, -0.14), 'AAa': (1, 0.31)}
  p 0.01 w 0.01 res 6e-15 C2 0.14943 a [0.1415, -0.0065, -0.0007, 0.0792] {'BBs': (1, 0.4), 'BBa': (1, 1.0), 'BA': (0, -0.67), 'AAs': (0, -0.46), 'AAa': (1, 0.12)}
  p 0.01 w 0.02 res 7e+00 C2 0.15512 a [0.1381, -0.0132, -0.0005, 0.1204] {'BBs': (1, 0.05), 'BBa': (1, 1.0), 'BA': (0, -68.41), 'AAs': (0, -1.48), 'AAa': (0, -0.24)}
  p 0.01 w 0.04 res 2e+01 C2 0.17141 a [0.1435, -0.0098, -0.004, 0.1398] {'BBs': (0, -0.05), 'BBa': (1, 1.0), 'BA': (0, -39.27), 'AAs': (0, -39.26), 'AAa': (0, -7.61)}
  p 0.03 w 0.0025 res 2e-15 C2 0.05924 a [0.0579, -0.0031, -0.0002, 0.0265] {'BBs': (1, 0.56), 'BBa': (1, 1.0), 'BA': (0, -0.17), 'AAs': (0, -0.21), 'AAa': (1, 0.26)}
  p 0.03 w 0.005 res 3e-15 C2 0.06048 a [0.0581, -0.0034, -0.0002, 0.0333] {'BBs': (1, 0.38), 'BBa': (1, 1.0), 'BA': (0, -0.77), 'AAs': (0, -0.5), 'AAa': (1, 0.09)}
  p 0.03 w 0.01 res 3e+00 C2 0.06341 a [0.058, -0.0039, -0.0018, 0.0542] {'BBs': (0, -0.05), 'BBa': (1, 1.0), 'BA': (0, -49.37), 'AAs': (0, -112.96), 'AAa': (0, -9.15)}
  p 0.03 w 0.02 res 2e+03 C2 0.06966 a [0.06, -0.0055, -0.0039, 0.0684] {'BBs': (1, 0.02), 'BBa': (1, 1.0), 'BA': (0, -476.12), 'AAs': (0, -74.99), 'AAa': (0, -5.58)}
  p 0.03 w 0.04 res 5e+02 C2 0.07462 a [0.0595, -0.0063, -0.003, 0.0754] {'BBs': (1, 0.05), 'BBa': (1, 1.0), 'BA': (0, -28.84), 'AAs': (0, -35.35), 'AAa': (0, -3.93)}
kinv 16 fA(I) 172.624 gap 0.0085 
  p 0.01 w 0.0025 res 8e-17 C2 0.20834 a [0.2057, -0.006, -0.0003, 0.0523] {'BBs': (1, 0.85), 'BBa': (1, 1.0), 'BA': (1, 0.55), 'AAs': (1, 0.33), 'AAa': (1, 0.59)}
  p 0.01 w 0.005 res 4e-16 C2 0.21092 a [0.2058, -0.0064, -0.0005, 0.0723] {'BBs': (1, 0.72), 'BBa': (1, 1.0), 'BA': (1, 0.26), 'AAs': (1, 0.07), 'AAa': (1, 0.43)}
  p 0.01 w 0.01 res 6e-14 C2 0.21592 a [0.2062, -0.0071, -0.0007, 0.0976] {'BBs': (1, 0.54), 'BBa': (1, 1.0), 'BA': (0, -0.23), 'AAs': (0, -0.24), 'AAa': (1, 0.25)}
  p 0.01 w 0.02 res 2e-15 C2 0.22527 a [0.2073, -0.0081, -0.0011, 0.1268] {'BBs': (1, 0.32), 'BBa': (1, 1.0), 'BA': (0, -0.96), 'AAs': (0, -0.59), 'AAa': (1, 0.06)}
  p 0.01 w 0.04 res 1e-02 C2 0.24182 a [0.2101, -0.0099, -0.002, 0.1587] {'BBs': (1, 0.14), 'BBa': (1, 1.0), 'BA': (0, -23.5), 'AAs': (0, -1.03), 'AAa': (0, -0.12)}
  p 0.03 w 0.0025 res 2e-13 C2 0.09645 a [0.0946, -0.0043, -0.0002, 0.037] {'BBs': (1, 0.67), 'BBa': (1, 1.0), 'BA': (1, 0.09), 'AAs': (0, -0.04), 'AAa': (1, 0.36)}
  p 0.03 w 0.005 res 9e-15 C2 0.09823 a [0.0948, -0.0048, -0.0003, 0.0483] {'BBs': (1, 0.48), 'BBa': (1, 1.0), 'BA': (0, -0.45), 'AAs': (0, -0.34), 'AAa': (1, 0.18)}
  p 0.03 w 0.01 res 6e+01 C2 0.10203 a [0.0947, -0.0054, -0.002, 0.0733] {'BBs': (1, 0.12), 'BBa': (1, 1.0), 'BA': (0, -43.2), 'AAs': (0, -1.08), 'AAa': (0, -0.16)}
  p 0.03 w 0.02 res 1e+01 C2 0.10875 a [0.0954, -0.0069, -0.0029, 0.0943] {'BBs': (0, -0.06), 'BBa': (1, 1.0), 'BA': (0, -85.88), 'AAs': (0, -3.24), 'AAa': (0, -1.41)}
  p 0.03 w 0.04 res 2e+03 C2 0.28224 a [0.2827, 0.1774, -0.2641, -0.0025] {'BBs': (0, -316.91), 'BBa': (1, 1.0), 'BA': (0, -64.6), 'AAs': (0, -12.37), 'AAa': (0, -8.06)}
kinv 20 fA(I) 110.479 gap 0.0083 
  p 0.01 w 0.0025 res 7e-13 C2 0.26430 a [0.2615, -0.006, -0.0003, 0.0564] {'BBs': (1, 0.89), 'BBa': (1, 1.0), 'BA': (1, 0.63), 'AAs': (1, 0.43), 'AAa': (1, 0.65)}
  p 0.01 w 0.005 res 2e-17 C2 0.26710 a [0.2615, -0.0063, -0.0004, 0.0787] {'BBs': (1, 0.79), 'BBa': (1, 1.0), 'BA': (1, 0.41), 'AAs': (1, 0.21), 'AAa': (1, 0.51)}
  p 0.01 w 0.01 res 4e-16 C2 0.27258 a [0.2618, -0.0068, -0.0007, 0.1081] {'BBs': (1, 0.63), 'BBa': (1, 1.0), 'BA': (1, 0.02), 'AAs': (0, -0.08), 'AAa': (1, 0.34)}
  p 0.01 w 0.02 res 2e
[... 4477 more characters cut ...]
````

## ASSISTANT  2026-12-23T07:52:19

The two-copy side works: with a small weight on the four-level part, all sectors are exactly tight with a margin. Next is the size of the one-copy gap at the same parameters.

### TOOL CALL Bash  2026-12-23T07:52:32

````
command:
cd /WORK; export OMP_NUM_THREADS=1
P=/TOOLS/python3
cat > work/one.py <<'E'
import numpy as np
from scipy.optimize import minimize
from fns import *; from model import *
def one_copy(A,p,w,B=B0,eps=(1e-2,1e-3,1e-4,1e-5,1e-6,1e-7)):
    """primal NH: min sum_i TrR Xi^2 + ||[X1,X2]|| s.t. sum c Tr D_j Xi = sqrt(Wi) delta. returns value, alpha, Xs"""
    secs=[((1-p)*B[0],(1-p)*B[1],(1-p)*B[2]),tuple(p*x for x in A)]; sw=np.array([1,np.sqrt(w)])
    dat=[]; n0=0
    for R,D1,D2 in secs:
        S=bas(len(R))[0]; l,U=np.linalg.eigh(R); dat.append((R,S,(U*np.sqrt(l))@U.T,n0,len(S))); n0+=len(S)
    c=np.array([np.concatenate([np.tensordot(d[1],s[k],2) for d,s in zip(dat,secs)]) for k in (1,2)])
    # variables: X1 coeffs, X2 coeffs; constraint c x_i = sw_i e_i
    M=np.linalg.pinv(c); Nn=np.linalg.svd(c)[2][2:].T; x0=np.concatenate([[email redacted]([1,0])*sw[0],[email redacted]([0,1])*sw[1]])
    # whiten by diag of quadratic
    def full(v,e):
        val=0; g=np.zeros(2*n0)
        for R,S,s,o,n in dat:
            X=np.tensordot(v[o:o+n],S,1); Y=np.tensordot(v[n0+o:n0+o+n],S,1); K=s@(X@Y-Y@X)@s
            l,V=np.linalg.eigh(1j*K); q=np.sqrt(l*l+e*e); val+=np.sum(R*(X@X+Y@Y))+np.sum(q)
            q=np.where(q==0,1,q); H=np.real(1j*(s@((V*(l/q))@V.conj().T)@s))
            gX=(R@X+X@R)+(Y@H-H@Y).T; gY=(R@Y+Y@R)+(H@X-X@H).T
            g[o:o+n]=np.tensordot(S,(gX+gX.T)/2,2); g[n0+o:n0+o+n]=np.tensordot(S,(gY+gY.T)/2,2)
        return val,g
    k=Nn.shape[1]; h=np.zeros((n0,n0))
    for R,S,s,o,n in dat: h[o:o+n,o:o+n]=2*np.einsum('aij,jk,bki->ab',S,R,S)
    L=np.linalg.inv(np.linalg.cholesky(Nn.T@h@Nn)).T; Z=Nn@L; Z2=np.block([[Z,0*Z],[0*Z,Z]])
    u=np.zeros(2*k)
    for e in eps:
        r=minimize(lambda u:(lambda f:(f[0],Z2.T@f[1]))(full(x0+Z2@u,e)),u,jac=True,method='BFGS',options=dict(gtol=1e-10,maxiter=2000)); u=r.x
    v=x0+Z2@u; val,g=full(v,eps[-1]); val0=full(v,0.)[0]
    al=np.array([np.linalg.lstsq(c.T,g[:n0]/2,rcond=None)[0],np.linalg.lstsq(c.T,g[n0:]/2,rcond=None)[0]])
    return val0,al,v
def mi_lower(al,A,p,w,B=B0,tol=1e-9):
    f=lambda m,t:f_mi(al[0,0]*m[1]+al[0,1]*m[2],al[1,0]*m[1]+al[1,1]*m[2],m[0],iters=20,tol=t,N=100)
    b=f(B,tol)[1]; a=f(A,tol)
    return 2*(al[0,0]+al[1,1]*np.sqrt(w))-(1-p)*b-p*a[1],a
E
cat > work/s6.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from one import *
for kinv in map(int,sys.argv[2].split(',')):
  A=modelA(kinv)
  for p in (.0005,.001,.002,.004,.01):
    for w in (.0025,.005,.01):
        r,a,C2,ms,_=two_copy(A,p,w); mm=min(float(v[1]) for v in ms.values())
        if mm<.03: continue
        C1,al,_=one_copy(A,p,w); lo,_=mi_lower(al,A,p,w)
        print(kinv,p,w,'margin2 %.2f NH1 %.7f MIlow-NH1 %.2e'%(mm,C1,lo-C1),'al/',(al/al[0,0]).round(3).ravel().tolist(),flush=True)
E
for k in 16 20 28 40; do timeout 100 $P -I -W ignore work/s6.py work $k > runs/s6_$k.log 2>&1 & done; wait; cat runs/s6_*
````

### TOOL RESULT  2026-12-23T07:52:43

````
[1]   Done                    timeout 100 $P -I -W ignore work/s6.py work $k > runs/s6_$k.log 2>&1
[2]   Done                    timeout 100 $P -I -W ignore work/s6.py work $k > runs/s6_$k.log 2>&1
[3]-  Done                    timeout 100 $P -I -W ignore work/s6.py work $k > runs/s6_$k.log 2>&1
[4]+  Done                    timeout 100 $P -I -W ignore work/s6.py work $k > runs/s6_$k.log 2>&1
16 0.0005 0.0025 margin2 0.65 NH1 1.0153693 MIlow-NH1 7.38e-04 al/ [1.0, -0.0, 0.0, 1.0]
16 0.0005 0.005 margin2 0.50 NH1 1.0558195 MIlow-NH1 7.66e-04 al/ [1.0, -0.0, 0.0, 1.0]
16 0.0005 0.01 margin2 0.30 NH1 1.1143735 MIlow-NH1 8.07e-04 al/ [1.0, -0.0, 0.0, 1.0]
16 0.001 0.0025 margin2 0.63 NH1 0.9415365 MIlow-NH1 1.34e-03 al/ [1.0, -0.002, -0.0, 0.946]
16 0.001 0.005 margin2 0.47 NH1 0.9784893 MIlow-NH1 1.32e-03 al/ [1.0, 0.0, -0.0, 1.0]
16 0.001 0.01 margin2 0.27 NH1 1.0327548 MIlow-NH1 1.39e-03 al/ [1.0, -0.0, 0.0, 1.0]
16 0.002 0.0025 margin2 0.59 NH1 0.8283260 MIlow-NH1 9.22e-04 al/ [1.0, -0.009, -0.0, 0.827]
16 0.002 0.005 margin2 0.42 NH1 0.8568023 MIlow-NH1 2.02e-03 al/ [1.0, -0.006, -0.0, 0.889]
16 0.002 0.01 margin2 0.19 NH1 0.9011201 MIlow-NH1 2.21e-03 al/ [1.0, -0.002, -0.0, 0.968]
16 0.004 0.0025 margin2 0.51 NH1 0.6715531 MIlow-NH1 8.46e-05 al/ [1.0, -0.019, -0.001, 0.763]
16 0.004 0.005 margin2 0.32 NH1 0.6926965 MIlow-NH1 6.69e-04 al/ [1.0, -0.017, -0.001, 0.804]
16 0.004 0.01 margin2 0.06 NH1 0.7248709 MIlow-NH1 2.12e-03 al/ [1.0, -0.013, -0.001, 0.856]
16 0.01 0.0025 margin2 0.33 NH1 0.4301016 MIlow-NH1 -1.98e-05 al/ [1.0, -0.036, -0.002, 0.689]
16 0.01 0.005 margin2 0.07 NH1 0.4426841 MIlow-NH1 8.59e-06 al/ [1.0, -0.036, -0.003, 0.752]
20 0.0005 0.0025 margin2 0.65 NH1 1.0452817 MIlow-NH1 5.00e-04 al/ [1.0, 0.0, -0.0, 1.0]
20 0.0005 0.005 margin2 0.51 NH1 1.0869236 MIlow-NH1 5.20e-04 al/ [1.0, -0.0, 0.0, 1.0]
20 0.0005 0.01 margin2 0.32 NH1 1.1472026 MIlow-NH1 5.46e-04 al/ [1.0, 0.0, -0.0, 1.0]
20 0.001 0.0025 margin2 0.64 NH1 0.9937095 MIlow-NH1 9.04e-04 al/ [1.0, -0.0, 0.0, 1.0]
20 0.001 0.005 margin2 0.49 NH1 1.0332968 MIlow-NH1 9.40e-04 al/ [1.0, -0.0, 0.0, 1.0]
20 0.001 0.01 margin2 0.29 NH1 1.0906018 MIlow-NH1 9.92e-04 al/ [1.0, -0.0, 0.0, 1.0]
20 0.002 0.0025 margin2 0.61 NH1 0.9066908 MIlow-NH1 1.54e-03 al/ [1.0, -0.004, -0.0, 0.895]
20 0.002 0.005 margin2 0.46 NH1 0.9406148 MIlow-NH1 1.60e-03 al/ [1.0, -0.001, -0.0, 0.977]
20 0.002 0.01 margin2 0.24 NH1 0.9926508 MIlow-NH1 1.64e-03 al/ [1.0, -0.0, 0.0, 1.0]
20 0.004 0.0025 margin2 0.56 NH1 0.7780128 MIlow-NH1 5.00e-04 al/ [1.0, -0.012, -0.001, 0.8]
20 0.004 0.005 margin2 0.39 NH1 0.8037840 MIlow-NH1 1.67e-03 al/ [1.0, -0.009, -0.001, 0.852]
20 0.004 0.01 margin2 0.15 NH1 0.8435477 MIlow-NH1 2.57e-03 al/ [1.0, -0.005, -0.001, 0.921]
20 0.01 0.0025 margin2 0.43 NH1 0.5491267 MIlow-NH1 -3.19e-06 al/ [1.0, -0.027, -0.001, 0.732]
20 0.01 0.005 margin2 0.21 NH1 0.5657843 MIlow-NH1 1.51e-04 al/ [1.0, -0.027, -0.002, 0.771]
28 0.0005 0.0025 margin2 0.66 NH1 1.0728011 MIlow-NH1 2.69e-04 al/ [1.0, -0.0, 0.0, 1.0]
28 0.0005 0.005 margin2 0.52 NH1 1.1155394 MIlow-NH1 2.79e-04 al/ [1.0, 0.0, -0.0, 1.0]
28 0.0005 0.01 margin2 0.33 NH1 1.1774053 MIlow-NH1 2.94e-04 al/ [1.0, 0.0, -0.0, 1.0]
28 0.001 0.0025 margin2 0.65 NH1 1.0446604 MIlow-NH1 5.09e-04 al/ [1.0, -0.0, 0.0, 1.0]
28 0.001 0.005 margin2 0.51 NH1 1.0862775 MIlow-NH1 5.30e-04 al/ [1.0, -0.0, 0.0, 1.0]
28 0.001 0.01 margin2 0.32 NH1 1.1465207 MIlow-NH1 5.59e-04 al/ [1.0, -0.0, 0.0, 1.0]
28 0.002 0.0025 margin2 0.64 NH1 0.9925870 MIlow-NH1 9.19e-04 al/ [1.0, -0.0, 0.0, 1.0]
28 0.002 0.005 margin2 0.49 NH1 1.0321296 MIlow-NH1 9.56e-04 al/ [1.0, -0.0, 0.0, 1.0]
28 0.002 0.01 margin2 0.29 NH1 1.0893699 MIlow-NH1 1.01e-03 al/ [1.0, -0.0, 0.0, 1.0]
28 0.004 0.0025 margin2 0.61 NH1 0.9050405 MIlow-NH1 1.54e-03 al/ [1.0, -0.004, -0.0, 0.891]
28 0.004 0.005 margin2 0.46 NH1 0.9387431 MIlow-NH1 1.64e-03 al/ [1.0, -0.001, -0.0, 0.972]
28 0.004 0.01 margin2 0.24 NH1 0.9906115 MIlow-NH1 1.67e-03 al/ [1.0, -0.0, 0.0, 1.0]
28 0.01
[... 1585 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T07:55:11

````
command:
cd /WORK; export OMP_NUM_THREADS=1
P=/TOOLS/python3
cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M') UTC
- Main target reached numerically. Model: 0.99 (qubit B) + 0.01 (four-level A), direct sum, dimension six. One copy: MI lower bound exceeds the NH value by about 1.4e-3. Two copies: all swap sectors satisfy the exactness criterion with margin about 0.6.
- Larger weight on A or larger second cost destroys one side or the other (scan of 60 parameter choices).
- Next: exact certificates (rational for one copy, interval Newton for two copies).
E
cat > out/verify.py <<'E'
"""Checks every claim of proof.md. Run: python3 -I verify.py  (numpy needed, about one minute).
One copy: exact rational arithmetic.  Two copies: Newton-Kantorovich test with rigorous rounding bounds."""
import json, os, sys, time
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
U0 = 2.0 ** -53
T0 = time.time()

# ---------------------------------------------------------------- the model (exact)
def tri(v):
    M = [[Fr(0)] * 4 for _ in range(4)]; k = 0
    for i in range(4):
        for j in range(i, 4):
            M[i][j] = M[j][i] = Fr(v[k]); k += 1
    return M
GU = tri([-6, -8, -12, -16, 10, 0, 12, 10, 4, -14])
GV = tri([-12, 8, 4, -12, -4, 4, 4, -12, 8, 28])
P_A = Fr(1, 100)
B = ([[Fr(1, 2), Fr(2, 5)], [Fr(2, 5), Fr(1, 2)]], [[Fr(1, 2), Fr(0)], [Fr(0), Fr(-1, 2)]], [[Fr(0), Fr(6)], [Fr(6), Fr(0)]])
A = ([[Fr(int(i == j), 4) for j in range(4)] for i in range(4)],
     [[(GU[i][j] - 2 * GV[i][j]) / 40 for j in range(4)] for i in range(4)],
     [[(2 * GU[i][j] + GV[i][j]) / 2 for j in range(4)] for i in range(4)])
def dsum(b, a):
    M = [[Fr(0)] * 6 for _ in range(6)]
    for i in range(2):
        for j in range(2): M[i][j] = (1 - P_A) * b[i][j]
    for i in range(4):
        for j in range(4): M[2 + i][2 + j] = P_A * a[i][j]
    return M
S, D1, D2 = (dsum(B[k], A[k]) for k in range(3))

# ---------------------------------------------------------------- exact helpers
def mul(X, Y): return [[sum((x * y for x, y in zip(r, c) if x and y), Fr(0)) for c in zip(*Y)] for r in X]
def add(X, Y, s=1): return [[x + s * y for x, y in zip(r, q)] for r, q in zip(X, Y)]
def scal(c, X): return [[c * x for x in r] for r in X]
def tr2(X, Y): return sum((x * y for r, q in zip(X, zip(*Y)) for x, y in zip(r, q)), Fr(0))
def tr(X): return sum(X[i][i] for i in range(len(X)))
def is_sym(X): return all(X[i][j] == X[j][i] for i in range(len(X)) for j in range(i))
def pd(X):
    """exact test: symmetric X is positive definite (all pivots of Gaussian elimination positive)"""
    if not is_sym(X): return False
    X = [list(r) for r in X]; n = len(X)
    for k in range(n):
        if X[k][k] <= 0: return False
        for i in range(k + 1, n):
            if X[i][k]:
                f = X[i][k] / X[k][k]
                for j in range(i, n): X[i][j] -= f * X[k][j]
                # keep the upper part, and mirror what later columns need
        for i in range(k + 1, n):
            for j in range(i, n): X[j][i] = X[i][j]
    return True
def rat(M): return [[Fr(x) for x in r] for r in M]

# ---------------------------------------------------------------- one copy
def nh_upper(c):
    """exact value of an NH-feasible point (X1, X2, L), or None"""
    X = [rat(c['X1']), rat(c['X2'])]; De = rat(c['Delta'])
    if not all(map(is_sym, X)): return None
    for i in range(2):
        if tr2(S, X[i]) != 0: return None
        for j, D in enumerate((D1, D2)):
            if tr2(D, X[i]) != (1 if i == j else 0): return None
    C = add(mul(X[0], X[1]), mul(X[1], X[0]), -1); n = 6; h = Fr(1, 2)
    big = [[De[i][j] for j in range(n)] + [-h * C[i][j] for j in range(n)] for i in range(n)]
    big += [[h * C[i][j] for j in range(n)] + [De[i][j] for j in range(n)] for i in range(n)]
    if not pd(big): return None
    return sum(tr2(S, add(mul(x, x), De)) for x in X)

def cover(Y, T1, T2, R, lamR, limit=200000):
    """exact proof that Y - 2 x1 T1 - 2 x2 T2 + |x|^2 R > 0 for all real x. lamR: a rational with R >= lamR.
    returns number of squares used, or 0 if the proof fails"""
    n = len(Y)
    if not pd(Y) or not pd(add(R, [[(lamR - Fr(1, 10**9)) * (i == j) for j in range(n)] for i in range(n)], -1)): return 0
    lam = lamR - Fr(1, 10**9)
    t2 = tr2(T1, T1) + tr2(T2, T2)
    r = 1
    while (lam * r / 2) ** 2 < t2: r *= 2        # |x| >= r  =>  |x|^2 lam >= 2|x| sqrt(t2)
    stack = [(Fr(0), Fr(0), Fr(r))]; used = 0
    fl = lambda M: np.array([[float(x) for x in q] for q in M]); fY, f1, f2, fR = map(fl, (Y, T1, T2, R))
    while stack:
        a, b, h = stack.pop(); used += 1
        if used > limit: return 0
        fa, fb, fh = float(a), float(b), float(h)
        # affine part at the four corners. A float test only decides when the exact test is worth trying.
        P = fY - 2 * fa * f1 - 2 * fb * f2 + (fa * fa + fb * fb) * fR
        ok = min(np.linalg.eigvalsh(P - 2 * fh * (s * (f1 - fa * fR) + t * (f2 - fb * fR)))[0] for s in (1, -1) for t in (1, -1)) > 1e-9
        if ok:
            P = add(add(add(Y, scal(2 * a, T1), -1), scal(2 * b, T2), -1), scal(a * a + b * b, R))
            G1 = add(T1, scal(a, R), -1); G2 = add(T2, scal(b, R), -1)
            ok = all(pd(add(add(P, scal(2 * h * s, G1), -1), scal(2 * h * t, G2), -1)) for s in (1, -1) for t in (1, -1))
        if not ok:
            if h < Fr(1, 2**14): return 0
            k = h / 2; stack += [(a + s * k, b + t * k, k) for s in (1, -1) for t in (1, -1)]
    return used

def mi_lower(c, YA=None):
    """exact lower bound on C_MI(1) from multiplier a and matrices Y_B, Y_A, or None"""
    a = rat(c['a']); tot = 2 * (a[0][0] + a[1][1]); cells = []
    for (R, d1, d2), Y, w, lam in ((B, rat(c['YB']), 1 - P_A, Fr(1, 10)), (A, YA or rat(c['YA']), P_A, Fr(1, 4))):
        T = [add(scal(a[i][0], d1), scal(a[i][1], d2)) for i in range(2)]
        k = cover(Y, T[0], T[1], R, lam)
        if not k: return None, cells
        cells.append(k); tot -= w * tr(Y)
    return tot, cells

# ---------------------------------------------------------------- two copies: matrices with error bounds (mid, rad)
# For float products |fl(XY) - XY| <= g(n) |X||Y| with g(n) = n u/(1 - n u), whatever the summation order.
# Bounds themselves are multiplied by UP to absorb their own rounding. No underflow occurs at these magnitudes, TINY covers it.
UP = 1 + 1e-9; TINY = 1e-290
def g(n): return (n + 4) * U0 / (1 - (n + 4) * U0)
def two_copy_sectors():
    f = lambda M: np.array([[float(x) for x in r] for r in M])   # correctly rounded, relative error <= u
    s, d1, d2 = f(S), f(D1), f(D2); n = 6
    def ops(V, W):   # V: list of (i, j, sign) basis vectors (e_ij + sign e_ji)/norm
        out = []
        for terms in ([(s, s)], [(d1, s), (s, d1)], [(d2, s), (s, d2)]):
            M = np.zeros((len(V), len(V))); Ab = M.copy()
            for x, (i, j, e) in enumerate(V):
                for y, (k, l, e2) in enumerate(W):
                    c = (0.5 if i == j else np.sqrt(0.5)) * (0.5 if k == l else np.sqrt(0.5))
                    for p, q in terms:
                        for v in (p[i, k] * q[j, l], e2 * p[i, l] * q[j, k], e * p[j, k] * q[i, l], e * e2 * p[j, l] * q[i, k]):
                            M[x, y] += c * v; Ab[x, y] += c * abs(v)
            out.append((M, UP * 20 * U0 * Ab + TINY * 0))
        return out
    sy = [(i, j, 1) for i in range(n) for j in range(i, n)]; an = [(i, j, -1) for i in range(n) for j in range(i + 1, n)]
    return [ops(sy, sy), ops(an, an)]

def bases(n):
    iu = np.triu_indices(n); ia = np.triu_indices(n, 1)
    Sb = np.zeros((len(iu[0]), n, n)); Ab = np.zeros((len(ia[0]), n, n)); k = np.arange(len(iu[0])); q = np.arange(len(ia[0]))
    Sb[k, iu[0], iu[1]] = 1; Sb[k, iu[1], iu[0]] = 1; Ab[q, ia[0], ia[1]] = 1; Ab[q, ia[1], ia[0]] = -1
    return iu, ia, Sb, Ab

def two_copy_check(c, verbose=False):
    """Kantorovich test for the square quadratic system of proof.md, Section 4. returns dict or None"""
    a = np.array(c['a']); secs = two_copy_sectors(); data = []; off = 4
    for (R, d1, d2), z in zip(secs, c['sectors']):
        n = len(R[0]); iu, ia, Sb, Ab = bases(n); ns, na = len(Sb), len(Ab)
        X1 = np.zeros((n, n)); X2 = X1.copy(); N = X1.copy()
        for M, v in ((X1, z['X1']), (X2, z['X2'])): M[iu] = v; M.T[iu] = v
        N[ia] = z['N']; N.T[ia] = -np.array(z['N'])
        data.append((R, d1, d2, n, iu, ia, Sb, Ab, ns, na, X1, X2, N, off)); off += 2 * ns + na
    n_all = off; J = np.zeros((n_all, n_all)); Jr = J.copy(); F = np.zeros(n_all); Fa = F.copy(); d = np.ones(n_all); q = np.zeros(n_all)
    F[[0, 3]] = -1; Fa[[0, 3]] = 1; tsz = 0
    for R, d1, d2, n, iu, ia, Sb, Ab, ns, na, X1, X2, N, o in data:
        o1, o2, o3 = o, o + ns, o + 2 * ns
        s1, s2, s3 = slice(o1, o1 + ns), slice(o2, o2 + ns), slice(o3, o3 + na)
        up = lambda M: M[..., iu[0], iu[1]]; ua = lambda M: M[..., ia[0], ia[1]]
        aS, aA = abs(Sb), abs(Ab); ab = abs; gn = UP * g(2 * n + 8)
        # residuals and their absolute versions
        for (sl, Xi, Xo, sg, i) in ((s1, X1, X2, 1, 0), (s2, X2, X1, -1, 1)):
            F[sl] = up((R[0] @ Xi + Xi @ R[0]) / 2 + sg * (N @ Xo - Xo @ N) / 2 - a[i, 0] * d1[0] - a[i, 1] * d2[0])
            m = (ab(R[0]) @ ab(Xi) + ab(Xi) @ ab(R[0])) / 2 + (ab(N) @ ab(Xo) + ab(Xo) @ ab(N)) / 2 + ab(a[i, 0] * d1[0]) + ab(a[i, 1] * d2[0])
            e = (R[1] @ ab(Xi) + ab(Xi) @ R[1]) / 2 + ab(a[i, 0]) * d1[1] + ab(a[i, 1]) * d2[1]
            Fa[sl] = up(m) + up(e) / gn
            # Jacobian
            for (tl, L, sgn, aL, eL) in ((sl, R[0], 1, ab(R[0]), R[1]), (s2 if i == 0 else s1, sg * N, -1, ab(N), 0 * N)):
                J[sl, tl] = up((L @ Sb + sgn * (Sb @ L)) / 2).T
                Jr[sl, tl] = up(gn * (aL @ aS + aS @ aL) + (eL @ aS + aS @ eL)).T
            J[sl, s3] = up(sg * (Ab @ Xo - Xo @ Ab) / 2).T; Jr[sl, s3] = up(gn * (aA @ ab(Xo) + ab(Xo) @ aA)).T
            for j, D in enumerate((d1, d2)):
                J[sl, 2 * i + j] = -up(D[0]); Jr[sl, 2 * i + j] = up(D[1])
                w = np.where(iu[0] == iu[1], 1., 2.)
                J[2 * i + j, sl] = w * up(D[0]); Jr[2 * i + j, sl] = w * up(D[1])
                F[2 * i + j] += np.sum(w * up(D[0]) * up(Xi)); Fa[2 * i + j] += np.sum(w * up(ab(D[0])) * up(ab(Xi))) + np.sum(w * up(D[1]) * up(ab(Xi))) / (UP * g(600))
        F[s3] = ua(X1 @ X2 - X2 @ X1); Fa[s3] = ua(ab(X1) @ ab(X2) + ab(X2) @ ab(X1))
        J[s3, s1] = ua(Sb @ X2 - X2 @ Sb).T; Jr[s3, s1] = 2 * ua(gn * (aS @ ab(X2) + ab(X2) @ aS)).T
        J[s3, s2] = ua(X1 @ Sb - Sb @ X1).T; Jr[s3, s2] = 2 * ua(gn * (aS @ ab(X1) + ab(X1) @ aS)).T
        # scales of the unknowns: 1 for a, X. sqrt(R_kk R_ll) for N_kl
        sr = np.sqrt(np.diag(R[0])); dN = np.outer(sr, sr); np.fill_diagonal(dN, 0); d[s3] = ua(dN)
        O = np.ones((n, n)); q[s1] = q[s2] = up((dN @ O + O @ dN) / 2) * UP; q[s3] = 2 * n * UP
    Frad = UP * g(600) * Fa + TINY
    # equilibrate rows, then approximate inverse (its accuracy is tested, not assumed)
    rs = 1 / np.max(abs(J) * d, axis=1); Ai = d[:, None] * np.linalg.inv(rs[:, None] * J * d) * rs
    aA_ = abs(Ai); E = Ai @ J; E[np.diag_indices(n_all)] -= 1
    Er = UP * (g(n_all) * (aA_ @ abs(J)) + aA_ @ Jr) + 4 * U0 * (1 + abs(E)) * np.eye(n_all)
    alpha = float(np.max((abs(E) + Er) @ d / d)) * UP
    eta = float(np.max((abs(Ai @ F) + UP * g(n_all) * (aA_ @ abs(F)) + aA_ @ Frad) / d)) * UP
    kappa = float(np.max(aA_ @ q / d)) * UP
    if verbose: print('   unknowns %d  alpha %.2e  eta %.2e  kappa %.2e' % (n_all, alpha, eta, kappa))
    if not (alpha < .5 and np.isfinite(eta)): return None
    r = 4 * eta
    if not (Fr(eta) + Fr(alpha) * Fr(r) + Fr(kappa) * Fr(r) ** 2 <= Fr(r) and Fr(alpha) + 2 * Fr(kappa) * Fr(r) < 1): return None
    # dual feasibility for every N in the ball: [[R, N], [-N, R]] > 0, exact elimination after subtracting the row sums of the radii
    for R, d1, d2, n, iu, ia, Sb, Ab, ns, na, X1, X2, N, o in data:
        sr = np.sqrt(np.diag(R[0])); rad = R[1] + r * np.outer(sr, sr) * UP
        M = [[Fr(x) for x in row] for row in np.block([[R[0], N], [-N, R[0]]])]
        for i in range(2 * n):
            M[i][i] -= Fr(float(2 * UP * np.sum(rad[i % n])))
            for j in range(i): M[i][j] = M[j][i]
        if not pd(M): return None
    gap = min(np.min(np.diff(np.linalg.eigvalsh(t[10]))) for t in data)
    return dict(r=r, lo=Fr(a[0, 0]) + Fr(a[1, 1]) - 2 * Fr(r), hi=Fr(a[0, 0]) + Fr(a[1, 1]) + 2 * Fr(r), n=n_all, alpha=alpha, spec=gap)

# ---------------------------------------------------------------- claims
def out(x, up, k=7):
    q = x * 10**k; v = -((-q.numerator) // q.denominator) if up else q.numerator // q.denominator
    return '%.*f' % (k, v / 10**k)
def main():
    res = []
    def say(n, ok, txt): res.append(ok); print('CLAIM %s: %s  %s  [%.0fs]' % (n, 'PASS' if ok else 'FAIL', txt, time.time() - T0), flush=True)
    c1 = json.load(open(os.path.join(HERE, 'cert_one_copy.json'))); c2 = json.load(open(os.path.join(HERE, 'cert_two_copies.json')))
    ok = pd(S) and tr(S) == 1 and all(is_sym(D) and tr(D) == 0 for D in (D1, D2)) and tr2(D1, D1) * tr2(D2, D2) > tr2(D1, D2) ** 2
    say(1, ok, 'dimension 6, S > 0, Tr S = 1, D1 and D2 traceless, Hermitian and linearly independent (exact)')
    hi = nh_upper(c1); say(2, hi is not None, 'C_NH(1) <= %s (exact feasible point)' % (out(hi, True) if hi is not None else 'none'))
    lo, cells = mi_lower(c1); ok = lo is not None and hi is not None and lo > hi
    say(3, ok, 'C_MI(1) >= %s, gap >= %s (exact, squares used %s)' % (out(lo, False), out(lo - hi, False), cells) if ok else 'no strict gap proved')
    t = two_copy_check(c2, True)
    say(4, t is not None, 'C_MI(2) = C_NH(2), common value in [%s, %s], root radius %.1e' % (out(t['lo'], False, 10), out(t['hi'], True, 10), t['r']) if t else 'no exact root proved')
    say(5, t is not None and ok, 'the Jacobian of the %s-dimensional system is invertible (defect %.1e < 1) and all inequalities are strict, so an open set of real six-level models behaves the same' % ((t['n'], t['alpha']) if t else (0, 9)))
    # negative controls: wrong inputs that must be refused
    ya = rat(c1['YA']); bad = mi_lower(c1, [[x * Fr(99, 100) if i == j else x for j, x in enumerate(r)] for i, r in enumerate(ya)])[0]
    n1 = bad is None
    cc = json.loads(json.dumps(c2)); cc['sectors'][0]['X1'][5] += 1e-2; n2 = two_copy_check(cc) is None
    c3 = json.load(open(os.path.join(HERE, 'control_two_copies.json'))); global D2
    keep = D2; D2 = scal(Fr(1, 4), D2); n3 = two_copy_check(c3, True) is None; D2 = keep
    cx = json.loads(json.dumps(c1)); cx['Delta'] = [[str(Fr(x) * Fr(99, 100)) for x in r] for r in cx['Delta']]; n4 = nh_upper(cx) is None
    print('NEGATIVE CONTROL: %s  lowered Y refused %s, perturbed root refused %s, model with D2/4 refused %s, lowered L refused %s' % ('PASS' if n1 and n2 and n3 and n4 else 'FAIL', n1, n2, n3, n4))
    ok = all(res) and len(res) == 5 and n1 and n2 and n3 and n4
    print('ALL PASS' if ok else 'SOME CHECK FAILED', '[%.0fs]' % (time.time() - T0)); return 0 if ok else 1
if __name__ == '__main__': sys.exit(main())
E
cat > work/gen.py <<'E'
import sys,json,os; sys.path.insert(0,sys.argv[1]); outd=sys.argv[2]; sys.path.insert(0,outd)
from one import *; import verify as v; from fractions import Fraction as Fr
fl=lambda M:np.array([[float(x) for x in r] for r in M])
Bf=tuple(map(fl,v.B)); Af=tuple(map(fl,v.A)); p=.01
# two copies, solve in flag sectors then assemble in sym / antisym of C^6
def twocert(sc):
    B_=(Bf[0],Bf[1],Bf[2]*sc); A_=(Af[0],Af[1],Af[2]*sc); k=1/(20*sc)
    # w-scaled solver: D2 = Dhat2/sqrt(w)
    h=lambda m:(m[0],m[1],m[2]*k)
    r,a,C,ms,st=two_copy(h(A_),p,k*k,B=h(B_)); print('C2',C,r,{x:float(y[1]) for x,y in ms.items()},a)
    al=[email redacted]([1,k])   # T_i = a_i1 D1 + a_i2 Dhat2 = a_i1 D1 + a_i2 k D2
    # full operators on C^6 x C^6
    e=np.eye(6); IB=e[:2]; IA=e[2:]; sB,aB=symanti(2); sA,aA=symanti(4); K=np.kron
    X=[np.zeros((36,36)) for _ in range(3)]
    sw=np.eye(36).reshape(6,6,36).transpose(1,0,2).reshape(36,36)
    for nm,V,wt in (('BBs',sB@K(IB,IB),(1-p)**2),('BBa',aB@K(IB,IB),(1-p)**2),('BA',K(IB,IA),p*(1-p)),('BA',K(IB,IA)@sw,p*(1-p)),('AAs',sA@K(IA,IA),p*p),('AAa',aA@K(IA,IA),p*p)):
        for q in range(3): X[q]+=V.T@st[nm][q]@V*(wt if q==2 else 1)
    secs=[]
    for sg in (1,-1):
        V=[]
        for i in range(6):
            for j in range(i,6):
                if i==j and sg<0: continue
                M=np.zeros((6,6)); M[i,j]+=1; M[j,i]+=sg; V.append(M.ravel()/np.linalg.norm(M))
        V=np.array(V); n=len(V); iu=np.triu_indices(n); ia=np.triu_indices(n,1)
        Y=[V@x@V.T for x in X]; Y[2][abs(Y[2])<1e-17]=0
        secs.append(dict(X1=Y[0][iu].tolist(),X2=Y[1][iu].tolist(),N=Y[2][ia].tolist()))
    return dict(a=al.tolist(),sectors=secs)
json.dump(twocert(1.),open(outd+'/cert_two_copies.json','w'))
json.dump(twocert(.25),open(outd+'/control_two_copies.json','w'))
# one copy
h=lambda m:(m[0],m[1],m[2]/20)
C1,al,x=one_copy(h(Af),p,1/400,B=h(Bf)); print('C1',C1,al)
S,D1,D2=map(fl,(v.S,v.D1,v.D2)); X=[]
for i in range(2):
    c=x[13*i:13*i+13]; M=np.zeros((6,6)); M[:2,:2]=np.tensordot(c[:3],bas(2)[0],1); M[2:,2:]=np.tensordot(c[3:],bas(4)[0],1); X.append(M)
# X_i -> physical: constraint Tr Dhat_j X_i = sw_i delta, W=(1,1/400).  D2 = 20 Dhat2, X2_phys(W=I)= X2
Q=10**10
Xr=[[[Fr(round(float(t)*Q),Q) for t in r] for r in M] for M in X]
Ds=(v.D1,v.D2,v.S)
G=np.array([[float(v.tr2(a_,b_)) for b_ in Ds] for a_ in Ds])
import itertools
def solve3(G,b):
    G=[list(r)+[t] for r,t in zip(G,b)]
    for k in range(3):
        G[k]=[t/G[k][k] for t in G[k]]
        for i in range(3):
            if i!=k: G[i]=[s-G[i][k]*t for s,t in zip(G[i],G[k])]
    return [r[3] for r in G]
Gx=[[v.tr2(a_,b_) for b_ in Ds] for a_ in Ds]
for i in range(2):
    b=[Fr(int(i==j))-v.tr2(D,Xr[i]) for j,D in enumerate(Ds)]; print('defect',[float(t) for t in b])
    for t,D in zip(solve3(Gx,b),Ds): Xr[i]=v.add(Xr[i],v.scal(t,D))
Xf=[fl(M) for M in Xr]; w,U=np.linalg.eigh(S); s=(U*np.sqrt(w))@U.T; si=(U/np.sqrt(w))@U.T
K=1j*s@(Xf[0]@Xf[1]-Xf[1]@Xf[0])@s; l,V=np.linalg.eigh(K); De=np.real(si@((V*abs(l))@V.conj().T)@si)/2
De=(De+De.T)/2+2e-6*np.eye(6); De=[[Fr(round(float(t)*10**9),10**9) for t in r] for r in De]
a=[email redacted]([1,1/20]); a=[[Fr(round(float(t)*10**8),10**8) for t in r] for r in a]; af=fl(a)
Ys={}
for nm,m,sl in (('YB',Bf,1e-5),('YA',Af,2e-3)):
    T=[af[i,0]*m[1]+af[i,1]*m[2] for i in range(2)]; lo,ub,Y=f_mi(T[0],T[1],m[0],iters=40,tol=1e-8); n=len(Y)
    Y=Y+((ub-np.trace(Y))/n+sl)*np.eye(n); print(nm,lo,ub,np.trace(Y)); Ys[nm]=[[str(Fr(round(float(t)*10**8),10**8)) for t in r] for r in Y]
st=lambda M:[[str(t) for t in r] for r in M]
json.dump(dict(X1=st(Xr[0]),X2=st(Xr[1]),Delta=st(De),a=st(a),**Ys),open(outd+'/cert_one_copy.json','w'),indent=0)
E
cd out; timeout 110 $P -I -B -W ignore ../work/gen.py ../work . 2>&1 | tail -30; timeout 110 python3 -I -B verify.py 2>&1 | tail -20; date -u
````

### TOOL RESULT  2026-12-23T07:55:11

````
Traceback (most recent call last):
  File "/WORK/out/../work/gen.py", line 2, in <module>
    from one import *; import verify as v; from fractions import Fraction as Fr
                       ^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 218
    c3 = json.load(open(os.path.join(HERE, 'control_two_copies.json'))); global D2
                                                                         ^^^^^^^^^
SyntaxError: name 'D2' is used prior to global declaration
  File "/WORK/out/verify.py", line 218
    c3 = json.load(open(os.path.join(HERE, 'control_two_copies.json'))); global D2
                                                                         ^^^^^^^^^
SyntaxError: name 'D2' is used prior to global declaration
Wed Dec 23 07:55:11 UTC 2026
````

### TOOL CALL Bash  2026-12-23T07:55:16

````
command:
cd /WORK/out; export OMP_NUM_THREADS=1
P=/TOOLS/python3
sed -i 's/; global D2$//; s/^def main():$/def main():\n    global D2/' verify.py
timeout 110 $P -I -B -W ignore ../work/gen.py ../work . 2>&1 | tail -30; time timeout 110 python3 -I -B verify.py 2>&1 | tail -20
````

### TOOL RESULT  2026-12-23T07:55:19

````
C2 0.41273857008767745 9.993201538082037e-16 {'BBs': 0.9429719731813092, 'BBa': 1.0, 'BA': 0.6018058131762236, 'AAs': 0.5987262326211126, 'AAa': 0.7535193255923163} [[ 4.09601438e-01 -3.40693696e-03]
 [-1.70346848e-04  6.27426486e-02]]
C2 0.4579566815903053 2.6647317707441387e-16 {'BBs': 0.3959261986143534, 'BBa': 1.0, 'BA': -0.9040316477840618, 'AAs': -0.45361637943796, 'AAa': 0.14559038055470883} [[ 0.41170295 -0.00432956]
 [-0.00086591  0.23126864]]
C1 0.8754485039080244 [[ 8.39491988e-01 -5.14552276e-03]
 [-2.57274645e-04  7.19129272e-01]]
defect [1.1e-11, -4.8e-10, 0.0]
defect [-1.02e-11, 1.76e-10, 3.96e-11]
YB 0.704854982847969 0.704854990581346 0.7048749905813461
YA 17.627601723534013 17.62760173186312 17.63560173186312
CLAIM 1: PASS  dimension 6, S > 0, Tr S = 1, D1 and D2 traceless, Hermitian and linearly independent (exact)  [0s]
CLAIM 2: PASS  C_NH(1) <= 0.8754526 (exact feasible point)  [0s]
CLAIM 3: PASS  C_MI(1) >= 0.8767146, gap >= 0.0012621 (exact, squares used [809, 833])  [1s]
   unknowns 1021  alpha 7.44e-09  eta 3.89e-12  kappa 2.36e+05
CLAIM 4: PASS  C_MI(2) = C_NH(2), common value in [0.4127385700, 0.4127385702], root radius 1.6e-11  [1s]
CLAIM 5: PASS  the Jacobian of the 1021-dimensional system is invertible (defect 7.4e-09 < 1) and all inequalities are strict, so an open set of real six-level models behaves the same  [1s]
   unknowns 1021  alpha 2.29e-09  eta 9.43e-12  kappa 4.26e+04
NEGATIVE CONTROL: PASS  lowered Y refused True, perturbed root refused True, model with D2/4 refused True, lowered L refused True
ALL PASS [2s]

real	0m2.075s
user	0m1.854s
sys	0m0.116s
````

### TOOL CALL Bash  2026-12-23T07:56:02

````
command:
cd /WORK; export OMP_NUM_THREADS=1
P=/TOOLS/python3
cp work/{fns,two,model,one,gen}.py out/src/; cp work/s6.py out/src/scan_weights.py; cp work/s1.py out/src/random_gap_search.py; cat runs/s6_*.log > out/runs/scan_weights.txt; cat runs/r3_*.log > out/runs/random_real_qutrits.txt; cat runs/r4_*.log > out/runs/random_real_four_level.txt
cat > out/src/crosscheck.py <<'E'
"""Independent floating-point check on the full 36-dimensional two-copy space. usage: crosscheck.py SRC_DIR OUT_DIR"""
import sys, json; sys.path[:0]=[sys.argv[1],sys.argv[2]]
import numpy as np, verify as v
from fns import f_nh
fl=lambda M:np.array([[float(x) for x in r] for r in M]); S,D1,D2=map(fl,(v.S,v.D1,v.D2)); K=np.kron
c=json.load(open(sys.argv[2]+'/cert_two_copies.json')); X=[np.zeros((36,36)) for _ in range(2)]; nh=0; a=np.array(c['a'])
R2=K(S,S); G=[K(D,S)+K(S,D) for D in (D1,D2)]
for sg,z in zip((1,-1),c['sectors']):
    V=[]
    for i in range(6):
        for j in range(i,6):
            if i==j and sg<0: continue
            M=np.zeros((6,6)); M[i,j]+=1; M[j,i]+=sg; V.append(M.ravel()/np.linalg.norm(M))
    V=np.array(V); n=len(V)
    for k in range(2):
        M=np.zeros((n,n)); M[np.triu_indices(n)]=z['X%d'%(k+1)]; X[k]+=V.T@(M+np.triu(M,1).T)@V
w,U=np.linalg.eigh(X[0]+.37*X[1]); x=np.array([np.einsum('ik,ij,jk->k',U,M,U) for M in X])
print('min spectral spacing',np.diff(w).min(),'joint diagonal defect',max(abs(U.T@[email redacted](q)).max() for M,q in zip(X,x)))
pr=np.einsum('ik,ij,jk->k',U,R2,U); dp=np.array([np.einsum('ik,ij,jk->k',U,M,U) for M in G])
print('min prob',pr.min(),'sum',pr.sum(),'mean',x@pr,'bias matrix',(x@dp.T).round(12).tolist())
print('trace of covariance of the projective measurement',np.sum(pr*x**2),' trace of its inverse Fisher matrix',np.trace(np.linalg.inv((dp/pr)@dp.T)),' a11+a22',np.trace(a))
o=np.kron(S,np.eye(6))+np.kron(np.eye(6),S); L=[np.linalg.solve(o,2*D.ravel()).reshape(6,6) for D in (D1,D2)]
F=np.array([[np.sum(S*(p@q+q@p))/2 for q in L] for p in L]); print('SLD bound, one and two copies',np.trace(np.linalg.inv(F)),np.trace(np.linalg.inv(F))/2)
# NH side by smooth maximisation of the concave Nagaoka function at the multiplier a, no use of the certificate
import itertools
idxB,idxA=[0,1],[2,3,4,5]; tot=0
def sec(vecs):
    V=np.array(vecs); r,t1,t2=(V@M@V.T for M in (R2,G[0],G[1])); return f_nh(a[0,0]*t1+a[0,1]*t2,a[1,0]*t1+a[1,1]*t2,r,eps=(1e-3,1e-5,1e-7,1e-9))[0]
e=np.eye(6); np.random.seed(0)
tot+=2*sec([K(e[i],e[j]) for i in idxB for j in idxA])
for I in (idxB,idxA):
    tot+=sec([(K(e[i],e[j])+K(e[j],e[i]))/(2 if i==j else 2**.5) for i in I for j in I if i<=j]); tot+=sec([(K(e[i],e[j])-K(e[j],e[i]))/2**.5 for i in I for j in I if i<j])
print('NH value from direct maximisation: 2 tr a - f(a) =',2*np.trace(a)-tot)
E
cp -r out/src /tmp/pc_src_$$; timeout 100 $P -I -B -W ignore out/src/crosscheck.py out/src out | tee out/runs/crosscheck.txt
sed -n '/^E$/q;p' /dev/null; python3 -I /TOOLS/list_issues.py PC-90531 | cut -c1-160; python3 -I /TOOLS/list_issues.py --comments 3778 | grep -c Schuture
python3 -I /TOOLS/read_paper.py 2208.07386 --grep "remains open" | cut -c1-600 | head; python3 -I /TOOLS/read_paper.py 2208.07386 --grep "Corollary 21" | cut -c1-600|head -8; python3 -I /TOOLS/read_paper.py 2209.05218 --grep "Nagaoka" | cut -c1-250|head -12; ls out out/src
````

### TOOL CALL WebSearch  2026-12-23T07:56:03

````
query:
Nagaoka-Hayashi bound most informative bound gap closes two copies full-rank state counterexample "gap persistence" multiparameter quantum estimation

mode:
extended
````

### TOOL CALL WebSearch  2026-12-23T07:56:04

````
query:
tight Cramér-Rao bound equals Nagaoka-Hayashi bound on two copies but not one copy faithful state finite-copy collective measurement 2026 arXiv

mode:
standard
````

### TOOL RESULT  2026-12-23T07:56:05

````
min spectral spacing 3.3306690738754696e-16 joint diagonal defect 2.2980736512706305e-15
min prob 6.249999999999991e-06 sum 0.9999999999999999 mean [3.05311332e-16 1.38777878e-17] bias matrix [[1.0, 0.0], [0.0, 1.0]]
trace of covariance of the projective measurement 0.41273857008767734  trace of its inverse Fisher matrix 0.4127385700876775  a11+a22 0.41273857008767745
SLD bound, one and two copies 0.8212966546862039 0.41064832734310197
NH value from direct maximisation: 2 tr a - f(a) = 0.41273857497706035
#4722 by QingyunQian, 2026-12-21T15:38:00Z, labels type:solution,no-checker,accepted
  [PC-90531] Solution: Quantitative MI–NH gap for a two-parameter ladder and persistence via invariant sectors
  Result: Use $W=I$, $S=I_6/6$, and $D_1+iD_2=B/6$ with $B$ the upper shift of weights $(1,2,6,2,1)$. We obtain $C_{\rm NH}^{(1)}=6/7$ and, for every odd $M$, $

1 issue(s) name PC-90531
3
  678: We first examine the attainability of the SLDCRB in the single-copy setting, which has recently been recognised as one of five open problems in quantum information theory [ 68 ] . Partial solutions to this problem have been given by Pezze et al. [104] , Yang et al. [134] and Chen et al. [24] , Chen 
 1220: GPT does not hold in general (Corollary 21 ). $S\succ 0$ remains open
  770: ###### Corollary 21 .
 1220: GPT does not hold in general (Corollary 21 ). $S\succ 0$ remains open
   71: the Holevo-Nagaoka ( HN ) bound [ 3 , 4 , 5 , 8 , 9 ] is efficient to compute
   74: it is called Holevo-Nagaoka bound in this paper and its reason is explained later.
   80: The Nagaoka-Hayashi ( NH ) [ 4 , 10 , 11 , 12 ] bound
  255: Holevo-Nagaoka (HN) bound
  258: Nagaoka bound
  261: Nagaoka-Hayashi (NH) bound
  271: There is a plethora of upper bounds to the tight bound $C[G]$, given by the SLD CR bound, $C^{S}[G]$, the Holevo-Nagaoka (HN) bound $C^{HN}[G]$,
  272: the Nagaoka bound $C^{N}[G]$ and the Nagaoka-Hayashi (NH) bound $C^{HN}[G]$.
  511: The Holevo-Nagaoka ( HN ) bound [ 3 , 4 ]
  512: (Nagaoka [ 4 ] derived this bound by using
  516: and cited Nagaoka [ 4 ] as its formulation.
  518: It should be called Holevo-Nagaoka CR bound.
out:
cert_one_copy.json
cert_two_copies.json
control_two_copies.json
log.md
runs
sources.md
src
verify.py

out/src:
crosscheck.py
fns.py
gen.py
model.py
one.py
random_gap_search.py
scan_weights.py
two.py
````

### TOOL RESULT  2026-12-23T07:56:10

````
Web search results for query: "Nagaoka-Hayashi bound most informative bound gap closes two copies full-rank state counterexample "gap persistence" multiparameter quantum estimation"

Links: [{"title":"The gap persistence theorem for quantum multiparameter estimation","url":"https://arxiv.org/pdf/2208.07386"},{"title":"The gap persistence theorem for quantum multiparameter estimation","url":"https://arxiv.org/html/2208.07386"},{"title":"Efficient computation of the Nagaoka–Hayashi bound for multiparameter estimation with separable measurements","url":"https://www.nature.com/articles/s41534-021-00414-1"},{"title":"Saturating the Bayesian Nagaoka-Hayashi bound within numerical precision for the depolarization SU(2) rotation channel","url":"https://arxiv.org/html/2607.15398"},{"title":"(PDF) Efficient computation of the Nagaoka–Hayashi bound for multiparameter estimation with separable measurements","url":"https://www.researchgate.net/publication/353267201_Efficient_computation_of_the_Nagaoka-Hayashi_bound_for_multiparameter_estimation_with_separable_measurements"},{"title":"Bayesian Nagaoka-Hayashi Bound for Multiparameter Quantum-State Estimation Problem","url":"https://globals.ieice.org/en_transactions/fundamentals/10.1587/transfun.2023TAP0014/_p"},{"title":"ARTICLE OPEN Efﬁcient computation of the Nagaoka–Hayashi bound for","url":"https://www.nature.com/articles/s41534-021-00414-1.pdf"},{"title":"Efficient computation of the Nagaoka—Hayashi bound for multi-parameter estimation with separable measurements","url":"https://opg.optica.org/abstract.cfm?uri=qim-2021-W2A.2"},{"title":"[2008.02612] Efficient computation of the Nagaoka--Hayashi bound for multi-parameter estimation with separable measurements","url":"https://arxiv.org/abs/2008.02612"}]

The search turned up the core papers on this topic but nothing about a two-copy, full-rank counterexample, so I can't confirm that claim.

- **Gap persistence paper (arXiv 2208.07386):** This paper proves gap persistence results for the Holevo bound (HCRB) and the Nagaoka–Hayashi bound (NHCRB). For full-rank probe states, its results indicate that a gap persists between the most informative bound and the HCRB, and that the NHCRB approaches the HCRB as the number of copies grows. It also reports a separate result for rank-deficient states, where a gap persistence theorem holds between the NHCRB and the SLD bound.
- **Original Nagaoka–Hayashi paper (arXiv 2008.02612 / npj Quantum Information):** This work generalises the two-parameter Nagaoka bound to more parameters, computes it as a semidefinite program, and shows that the gap between the Holevo and Nagaoka–Hayashi bounds shrinks as the number of probe copies increases.

Neither search result mentions a two-copy counterexample. If you need that specific claim checked, the next step is to read the full gap persistence paper directly, particularly its sections on full-rank states and any examples it gives.


````

### TOOL RESULT  2026-12-23T07:56:12

````
Web search results for query: "tight Cramér-Rao bound equals Nagaoka-Hayashi bound on two copies but not one copy faithful state finite-copy collective measurement 2026 arXiv"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2008.02612"},{"title":"Closing a single-copy gap to the Holevo bound with two-copy measurements","url":"https://arxiv.org/pdf/2609.36874"},{"title":"Beating three-parameter precision trade-offs with entangling collective measurements","url":"https://arxiv.org/pdf/2604.08871"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2205.15358v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2208.07386v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2208.07386"},{"title":"Saturating the Quantum Cramér–Rao Bound in Prioritised Parameter Estimation","url":"https://arxiv.org/html/2511.06704v1"},{"title":"Multiparameter Estimation with Two-Qubit Probes in Noisy Channels","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10453296/"},{"title":"Comparison of estimation limits for quantum two-parameter estimation","url":"https://arxiv.org/pdf/2407.12466"},{"title":"$100\\pm\\Delta t$ Years of Quantum Uncertainty: From Origins to Modern Insights","url":"https://arxiv.org/pdf/2606.07747"}]

The search turned up one paper that matches your query closely, but none of the results states your exact claim (Cramér-Rao bound equal to Nagaoka-Hayashi on two copies, not one, for a faithful state), so I can't confirm that result from these snippets.

- **Closest match:** A paper titled "Closing a single-copy gap to the Holevo bound with two-copy measurements" (arXiv 2609.36874) describes a single-copy obstruction that two-copy measurements remove. It also defines the Nagaoka–Hayashi bound on n copies treated as one probe. The snippets don't show the faithful-state condition or a full equality statement. We now demonstrate that two copies remove this obstruction.
- **Background on the gap:** An earlier paper (arXiv 2208.07386) proves a "gap persistence" theorem. If a single-copy measurement cannot saturate a bound, no finite-copy measurement can, for the Holevo and Nagaoka bounds. If a single-copy of the probe state, then these two bounds can never be saturated by any measurement on finite copies of the probe state, i.e. the gap persists.
- **Nagaoka–Hayashi definition:** The Nagaoka bound was generalised to estimating more than two parameters, and this generalised bound is called the Nagaoka–Hayashi bound. A later paper (arXiv 2407.12466) notes it was recently demonstrated to not be tight in general, which is relevant to any claim of equality.

I'd recommend opening arXiv 2609.36874 directly to check whether its theorem covers the "faithful" condition and the exact two-copy versus one-copy statement.


````

### TOOL CALL Bash  2026-12-23T07:56:21

````
command:
cd /WORK; rm -r /tmp/pc_src_*; X="python3 -I /TOOLS/read_paper.py"
$X 2208.07386v1 | head -12 | cut -c1-1600; echo ----; $X 2208.07386 | head -8 | cut -c1-1500; $X 2208.07386 --lines 768-776 | cut -c1-900; $X 2609.36874 | head -8 | cut -c1-1300; ls out/__pycache__ 2>/dev/null
python3 -I - <<'E'
import json
c=json.load(open('out/cert_one_copy.json'));print(c['a'],c['YB'])
E
````

### TOOL RESULT  2026-12-23T07:56:23

````
cache file: /PAPERS/2208.07386v1.txt (1552 lines)
# The gap persistence theorem for quantum multiparameter estimation

arXiv:2208.07386v1 (fetched 2026-12-23)

## Abstract

One key aspect of quantum metrology, measurement incompatibility, is evident only through the simultaneous estimation of multiple parameters. The symmetric logarithmic derivative Cramér-Rao bound (SLDCRB), gives the attainable precision if the optimal measurements for estimating each individual parameter commute with one another. As such, when the optimal measurements do not commute, the SLDCRB is not necessarily attainable. In this regard, the Holevo Cramér-Rao bound (HCRB) plays a fundamental role, providing the ultimate attainable precisions when one allows simultaneous measurements on infinitely many copies of a quantum state. For practical purposes, the Nagaoka Cramér-Rao bound (NCRB) is more relevant, applying when restricted to measuring quantum states individually. In this work we investigate the interplay between these bounds. We first consider two parameter estimation and prove that if the HCRB cannot be saturated with a single copy of the probe state, then it cannot be saturated for any finite number of copies of the probe state. As an application of this result, we show that it is impossible to saturate the HCRB for several physically motivated problems, including the simultaneous estimation of phase and phase diffusion. For estimating any number of parameters, we provide a necessary and sufficient condition for the attainability of the SLDCRB with separable measurements. This provides a complete solution to one of five open problems in quantum information, recently introduced by [ this http URL et al, PRX Quantum 3 (2022)]. We further prove that if the SLDCR

Full text source: arxiv html

section headings:
----
cache file: /PAPERS/2208.07386.txt (4880 lines)
# The gap persistence theorem for quantum multiparameter estimation

arXiv:2208.07386 (fetched 2026-12-23)

## Abstract

One key aspect of quantum metrology, measurement incompatibility, is evident only through the simultaneous estimation of multiple parameters. The symmetric logarithmic derivative Cramer-Rao bound (SLDCRB), gives the attainable precision, if the optimal measurements for estimating each individual parameter commute with one another. As such, when the optimal measurements do not commute, the SLDCRB is not necessarily attainable. In this regard, the Holevo Cramer-Rao bound (HCRB) plays a fundamental role, providing the ultimate attainable precisions when one allows simultaneous measurements on infinitely many copies of a quantum state. For practical purposes, the Nagaoka Cramer-Rao bound (NCRB), or Nagaoka--Hayashi Cramer-Rao bound (NHCRB), is more relevant, as a lower bound when restricted to measuring quantum states individually. The interplay between these three bounds dictates how rapidly the ultimate metrological precisions can be approached through collective measurements on finite copies of the probe state. In this work we investigate this interplay. For full rank probe states, we prove that if the SLDCRB or HCRB cannot be saturated with measurements on a single copy of the probe state, then they cannot be saturated for any finite number of copies of the probe state. We demonstrate that these results do not necessarily hold for rank deficient states. As an application of this result, we show that it is impossible to saturate the HCRB for several physically motivated proble
  768: The example in appendix E.5 also gives the following corollary
  769: 
  770: ###### Corollary 21 .
  771: 
  772: For general rank deficient states a strong gap persistence theorem does not hold between the most informative bound and the NHCRB. Specifically, we can find an example, such that $\Delta_{\text{MI}-\text{NH}}\neq 0$, but $\Delta_{\text{MI}-\text{NH}}(2)=0$ .
  773: 
  774: ###### Proof (Corollary. 21 ) .
  775: 
  776: The example in appendix E.5 
[... 1782 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T07:57:47

````
command:
cd /WORK/out
cat > proof.md <<'E'
# A faithful model whose MI-NH gap closes at two copies

## 1. Setting

All spaces are finite dimensional. A model at a point is a density matrix `S > 0` with two linearly independent traceless Hermitian tangents `D_1, D_2`. The cost matrix is `W = I`. For `M` copies put `rho = S^{⊗M}` and let `D_j^{(M)}` be the sum over positions of `D_j` in one factor and `S` in the others. No extra factor `M` is included anywhere.

- `C_MI(M)`: infimum of the trace of the covariance matrix over all joint POVMs and all locally unbiased estimators. With outcomes `x` in `R^2` centred at the reference point, the POVM `E(dx)` satisfies `∫ x_i Tr(E(dx) rho) = 0` and `∫ x_i Tr(E(dx) D_j^{(M)}) = δ_ij`. The cost is `∫ |x|^2 Tr(E(dx) rho)`.
- `C_NH(M)`: infimum of `Tr rho(L_11 + L_22)` over Hermitian `X_1, X_2` with `Tr rho X_i = 0`, `Tr D_j^{(M)} X_i = δ_ij`, and blocks `L_ij = L_ji = L_ij^†` with `[L_ij] - [X_i X_j] >= 0`.

Always `C_NH(M) <= C_MI(M)`: take `X_i = ∫ x_i E(dx)` and `L_ij = ∫ x_i x_j E(dx)`.

**The model.** Dimension six, `S = 0.99 S_B ⊕ 0.01 S_A` and `D_j = 0.99 B_j ⊕ 0.01 A_j`, where

- `S_B = (I + 0.8 σ_x)/2`, `B_1 = σ_z/2`, `B_2 = 6 σ_x` (a qubit),
- `S_A = I_4/4`, `A_1 = (U - 2V)/40`, `A_2 = (2U + V)/2` (four levels),

```
      [ -6  -8 -12 -16 ]          [ -12   8   4 -12 ]
U  =  [ -8  10   0  12 ]     V =  [   8  -4   4   4 ]
      [-12   0  10   4 ]          [   4   4 -12   8 ]
      [-16  12   4 -14 ]          [ -12   4   8  28 ]
```

`S_θ = S + θ_1 D_1 + θ_2 D_2` is a state for small `θ`, since `S > 0`. All entries are real and rational.

**Theorem.** For this model and `W = I`:

1. `S > 0`, `Tr S = 1`, and `D_1, D_2` are traceless, Hermitian and linearly independent.
2. `C_NH(1) <= 0.8754526`.
3. `C_MI(1) >= 0.8767146`. So `C_MI(1) - C_NH(1) >= 0.0012621 > 0`.
4. `C_MI(2) = C_NH(2)`, exactly. The common value lies in `[0.4127385700, 0.4127385702]`, and a projective measurement on the two copies attains it.
5. The same two facts (strict gap at one copy, equality at two copies) hold for every real symmetric model `(S', D_1', D_2')` in a neighbourhood of this one, and for every real cost matrix `W'` close to `I`.

So `C_MI(1) > C_NH(1)` does not imply `C_MI(M) > C_NH(M)` for all `M >= 2`, even for faithful `S`.

Claim 1 is a direct exact check (`verify.py`). The other claims are reduced below to finite checks, which `verify.py` carries out.

## 2. One copy, upper bound on NH (claim 2)

**Lemma 1.** Let `X_1, X_2` be real symmetric with `Tr S X_i = 0` and `Tr D_j X_i = δ_ij`. Let `C = X_1X_2 - X_2X_1`, and let `Δ` be real symmetric with `[[Δ, -C/2], [C/2, Δ]] >= 0`. Then `C_NH(1) <= Tr S(X_1^2 + X_2^2 + 2Δ)`.

*Proof.* Put `L_ii = X_i^2 + Δ` and `L_12 = L_21 = (X_1X_2 + X_2X_1)/2`. These are Hermitian. The `(1,2)` block of `[L_ij] - [X_iX_j]` is `(X_1X_2 + X_2X_1)/2 - X_1X_2 = -C/2`, and the `(2,1)` block is `C/2`. The diagonal blocks are `Δ`. So the point is feasible and has the stated value. ∎

`cert_one_copy.json` stores rational `X_1, X_2, Δ`. The program checks all hypotheses with fractions (positive definiteness by Gaussian elimination with positive pivots) and evaluates the bound.

## 3. One copy, lower bound on MI (claim 3)

**Lemma 2.** Let `a` be a real `2x2` matrix, `T_i = a_i1 D_1 + a_i2 D_2`, and let `Y` be Hermitian with `P(x) = Y - 2x_1T_1 - 2x_2T_2 + |x|^2 S >= 0` for every `x` in `R^2`. Then `C_MI(1) >= 2(a_11 + a_22) - Tr Y`.

*Proof.* Take a locally unbiased POVM with finite cost (otherwise there is nothing to prove). Since `S > 0`, finite cost makes all first and second operator moments finite. Integrate `Tr(E(dx)P(x)) >= 0`. The terms are `Tr Y`, then `-2 Σ_i Σ_j a_ij ∫ x_i Tr(E(dx)D_j) = -2(a_11 + a_22)`, then the cost. ∎

**Block form.** `S, D_1, D_2` are block diagonal. With `Y = 0.99 Y_B ⊕ 0.01 Y_A`, `P(x)` is the direct sum of `0.99 P_B(x)` and `0.01 P_A(x)`, built from `(S_B, B_j, Y_B)` and `(S_A, A_j, Y_A)`. So it suffices to show `P_B(x) > 0` and `P_A(x) > 0` for all `x`.

**Lemma 3 (finite check).** Let `R > λI` with `λ > 0`, let `Y > 0`, and let `t^2 = ||T_1||_F^2 + ||T_2||_F^2`.

- (a) If `|x| >= 2t/λ` then `Y - 2x_1T_1 - 2x_2T_2 + |x|^2R > 0`.
- (b) Let `x` be in the square with centre `c` and half side `h`. If `P(c) - 2u_1(T_1 - c_1R) - 2u_2(T_2 - c_2R) > 0` at the four points `u = (±h, ±h)`, then `P(x) > 0`.

*Proof.* (a) By Cauchy-Schwarz `||x_1T_1 + x_2T_2|| <= |x| t`. So the matrix is at least `Y + (|x|^2 λ - 2|x|t) I`, which is positive definite. (b) With `x = c + u`, `P(x) = P(c) - 2u_1(T_1 - c_1R) - 2u_2(T_2 - c_2R) + |u|^2R`. The part without `|u|^2R` is affine in `u`. It is positive definite at the corners, hence on their convex hull, and `|u|^2R >= 0`. ∎

The program starts from a square that contains the disc of (a) and subdivides until (b) holds, with exact fractions (809 squares for the qubit block and 833 for the four-level block). Since `P(x)` is a real symmetric matrix, its positivity on real vectors gives positivity on complex vectors. So complex POVMs are covered. The values used for `λ` are `1/10 - 10^-9` and `1/4 - 10^-9`.

## 4. Two copies: exact equality (claim 4)

**Sectors.** `R = S⊗S` and `G_j = D_j⊗S + S⊗D_j` commute with the swap. They split into the symmetric sector (dimension 21) and the antisymmetric sector (dimension 15). Write `R_s, G_{j,s}` for the restrictions, `s` in `{+, -}`.

**Lemma 4 (exactness criterion).** Suppose there are a real `2x2` matrix `a` and, for each sector, real symmetric `X_{1,s}, X_{2,s}` and a real antisymmetric `N_s` with

```
(E1)  (R X_1 + X_1 R)/2 + (N X_2 - X_2 N)/2 = a_11 G_1 + a_12 G_2
(E2)  (R X_2 + X_2 R)/2 - (N X_1 - X_1 N)/2 = a_21 G_1 + a_22 G_2
(E3)  X_1 X_2 = X_2 X_1
(E4)  Σ_s Tr G_{j,s} X_{i,s} = δ_ij
(E5)  K_s = [[R, N], [-N, R]] >= 0
```

(sector index suppressed in E1, E2, E3 and E5). Then `C_MI(2) = C_NH(2) = a_11 + a_22`, attained by the joint spectral measurement of `X_1 = ⊕X_{1,s}` and `X_2 = ⊕X_{2,s}`.

*Proof.* **Upper bound.** The trace of (E1), summed over sectors, gives `Tr R X_1 = 0`, since commutators and `G_j` have trace zero (`Tr G_j = 0` on the full space). The same holds for `X_2`. By (E3) there is a joint spectral measurement with projectors `E_k` and real outcomes `x_k`, with `X_i = Σ_k x_{k,i}E_k`. By (E4) it is locally unbiased. Its cost is `v = Tr R(X_1^2 + X_2^2)`. Multiply (E1) by `X_1` and (E2) by `X_2`, take traces, and add over sectors. The right sides give `a_11 + a_22` by (E4). On the left the commutator terms are `½Tr(NX_2X_1 - X_2NX_1) - ½Tr(NX_1X_2 - X_1NX_2)`, which equals `Tr N(X_2X_1 - X_1X_2) = 0`. So `v = a_11 + a_22` and `C_MI(2) <= v`.

**Lower bound.** Let `(X', L')` be any NH-feasible point for two copies, possibly complex. In each sector compress `X_i'` and `L_ij'` by the sector projector. The matrix `Γ' = [[1, X_1', X_2'], [X_1', L_11', L_12'], [X_2', L_12', L_22']]` is positive semidefinite by the Schur complement, and stays so after compression. Hermiticity and `L_12' = L_21'` also survive. All traces against `R` and `G_j` are sums over the sectors. In a sector let `Z = (X_1, X_2)^T` be the block column with entries `X_1, X_2`, and set

`Q = [ -Z^T ; I ] K_s [ -Z , I ]`, that is `Q = [[Z^T K_s Z, -Z^T K_s], [-K_s Z, K_s]] >= 0`.

Then `Tr QΓ' >= 0`. Evaluate its three parts.

- `Z^T K_s Z = X_1RX_1 + X_1NX_2 - X_2NX_1 + X_2RX_2`. Its trace is `Tr R(X_1^2 + X_2^2) + Tr N(X_2X_1 - X_1X_2) = Tr R(X_1^2 + X_2^2)` by (E3).
- `Tr K_s[L'] = Tr R(L_11' + L_22') + Tr(N L_12') - Tr(N L_12') = Tr R(L_11' + L_22')`. This uses `L_12' = L_21'`.
- `K_sZ` has blocks `RX_1 + NX_2` and `RX_2 - NX_1`. Their contribution is `-2 Re Tr[(RX_1 + NX_2)X_1' + (RX_2 - NX_1)X_2']`. Since `X_i'` is Hermitian, only the Hermitian parts of `RX_1 + NX_2` and `RX_2 - NX_1` count. The transpose of `NX_2` is `-X_2N`, so these parts are exactly the left sides of (E1) and (E2). The contribution is `-2 Σ_i Σ_j a_ij Tr G_jX_i'`.

Sum over the sectors and use `Tr G_jX_i' = δ_ij` on the full space. The result is `Tr R(L_11' + L_22') >= 2(a_11 + a_22) - v = a_11 + a_22`. So `C_NH(2) >= a_11 + a_22 >= C_MI(2) >= C_NH(2)`. ∎

**Existence of an exact solution.** The unknowns are the four entries of `a`, the upper triangles of `X_{1,s}, X_{2,s}` and the strict upper triangles of `N_s`. That is `4 + (231 + 231 + 210) + (120 + 120 + 105) = 1021` unknowns. The equations (E1), (E2) (symmetric), (E3) (antisymmetric) and (E4) are also `4 + 672 + 345 = 1021` in number. So `F(z) = 0` is a square quadratic system.

**Lemma 5 (Newton-Kantorovich).** Let `F: R^n -> R^n` be quadratic, `F(z_0 + h) = F(z_0) + Jh + q(h,h)`. Let `A` be an `n x n` matrix and `||h|| = max_j |h_j|/d_j` with `d_j > 0`. Suppose `||AF(z_0)|| <= η`, `||I - AJ|| <= α`, `||Aq(h,h)|| <= κ||h||^2`, and `||A(q(h,k) + q(k,h))|| <= 2κ||h|| ||k||`. If `r > 0` satisfies `η + αr + κr^2 <= r` and `α + 2κr < 1`, then `F` has exactly one zero with `||z - z_0|| <= r`, and the Jacobian of `F` is invertible at that zero.

*Proof.* The map `T(h) = h - AF(z_0 + h) = -AF(z_0) + (I - AJ)h - Aq(h,h)` sends the ball of radius `r` to itself by the first inequality. Its derivative has norm at most `α + 2κr < 1` on the ball, so `T` is a contraction with one fixed point. Since `α < 1`, `AJ` is invertible, so the square matrix `A` is invertible, and fixed points of `T` are zeros of `F`. At the zero, `I - A F'(z)` has norm below 1, so `F'(z)` is invertible. ∎

`cert_two_copies.json` stores `z_0`. The program encloses `F(z_0)`, `J` and all matrix products with standard rounding bounds (`|fl(XY) - XY| <= γ_n|X||Y|`, valid for any summation order). The irrational entries of `R_s, G_{j,s}` (multiples of `√2`) are enclosed in the same way. The scale is `d = 1` for `a` and `X`, and `d = (R_kkR_ll)^{1/2}` for `N_kl`. The bound for `q` is entrywise: for `||h|| <= 1` the commutator terms in (E1) and (E2) are at most `(d_NO + Od_N)/2` with `O` the all-ones matrix, and (E3) gives at most `2n`. The polar form has twice these bounds. The approximate inverse `A` is computed in floating point, and only the test of `||I - AJ||` matters. The run gives `α < 10^-8`, `η < 4·10^-12`, `κ < 2.4·10^5`, `r < 1.7·10^-11`.

**Dual inequality (E5).** The program subtracts from the diagonal of the stored `K_s` the row sums of all entry radii (rounding radii of `R`, and `r d` for `N`), and proves by exact elimination that the result is positive definite. By diagonal dominance `K_s > 0` for the exact solution. So Lemma 4 applies and the equality is exact. The interval for the common value is `a_11 + a_22 ± 2r`. ∎

## 5. An open set of examples (claim 5)

Let `(S', D_1', D_2')` be real symmetric, with traces 1, 0 and 0, close to `(S, D_1, D_2)`.

- *NH at one copy.* Correct `X_i` by a small combination of `S', D_1', D_2'` so that the constraints hold again. This is possible because the Gram matrix of `S, D_1, D_2` is invertible (`D_1, D_2` are independent and `Tr S = 1` separates `S` from them). The matrix inequality of Lemma 1 was checked as strict, so it survives. The bound changes continuously.
- *MI at one copy.* Keep `a` and `Y`. By `S > 0`, by `P(x) > 0` for all `x`, and by compactness of the plane with its circle at infinity, `P(x) >= c(1 + |x|^2)I` with some `c > 0`. A small change of `(S, D_j)` changes `P(x)` by at most `ε(1 + |x|^2)`. So `P'(x) > 0` for all `x` and the bound of Lemma 2 is unchanged.
- *Two copies.* The swap still splits the model into sectors of dimension 21 and 15. The Jacobian at the solution is invertible (Lemma 5). By the implicit function theorem the system has a solution near the old one, and `K_s > 0` survives. Lemma 4 gives equality.

For a cost matrix `W'` near `I`, pass to the parameters `W'^{1/2}θ`. The new tangents are `Σ_k (W'^{-1/2})_{kj}D_k`, both bounds are unchanged, and the cost becomes `I`. So the previous case applies. ∎

## 6. Why it works (explanation, not used in the proof)

Both bounds are maxima over a multiplier `a`. In a direct sum the MI-NH deficit at a fixed `a` is a sum of nonnegative sector deficits, so only the deficit at the optimal `a` matters, and this `a` depends on the copy number.

- At one copy a qubit alone forces `a^T a` to be proportional to the inverse of its SLD Fisher matrix, whatever the cost. Here that is `a_1 : a_2 = 1 : 1` in normalised units (D_2 divided by 20). A small weight of the four-level block, which has a relative gap of about 0.7 percent there, then shows up as a strict gap.
- At two copies the qubit part has more freedom, because `S_B` is not diagonal in the eigenbasis of the first score. The very unequal precision scales of the two parameters now push `a` to about `1 : 0.15`. Close to a single-parameter multiplier the system (E1) to (E3) has a solution with small `N`, so no sector has a deficit.

## 7. What stays open

- The copy numbers `M >= 3` for this model. Nothing is claimed about whether the gap comes back.
- The smallest dimension of a faithful counterexample. Six is not claimed to be minimal.
- Openness under complex perturbations (claim 5 is stated for real symmetric models).
E
cat > README.md <<'E'
# PC-90531: the MI-NH gap of a faithful model can close at two copies

**Result.** The answer to the question is no. An explicit faithful two-parameter model in dimension six (rational entries, cost `W = I`) has

- one copy: `C_NH(1) <= 0.8754526 < 0.8767146 <= C_MI(1)`,
- two copies: `C_MI(2) = C_NH(2)` exactly, with common value in `[0.4127385700, 0.4127385702]`.

The model is a direct sum, `0.99` times a qubit block plus `0.01` times a four-level block. `C(M)` is the bound for the full `M`-copy state with no extra factor `M`, and NH uses `L_ij = L_ji = L_ij^†`. Full definitions are in `proof.md`, Section 1.

## Claims

1. The model is valid: `S > 0`, `Tr S = 1`, `D_1, D_2` traceless, Hermitian, linearly independent.
2. `C_NH(1) <= 0.8754526` (exact feasible point).
3. `C_MI(1) >= 0.8767146`, so the one-copy gap is at least `0.0012621` (exact dual certificate, all POVMs).
4. `C_MI(2) = C_NH(2)`, attained by a projective measurement (exactness criterion, Lemma 4, with a Newton-Kantorovich proof that an exact solution exists).
5. The effect is not fine tuned. It holds on an open set of real symmetric six-level models and cost matrices.

## Reproduce

`python3 -I verify.py` (needs numpy, takes a few seconds, exits 0 only if all claims pass). It reads the certificates and does not repeat any search. The output is in `check_output.txt`. The negative controls are a lowered dual matrix, a perturbed two-copy solution, a lowered `L`, and the related model with `D_2/4`, whose solution violates the dual inequality.

Files: `cert_one_copy.json`, `cert_two_copies.json`, `control_two_copies.json` (certificates), `src/gen.py` (made them, run `python3 -I src/gen.py src .` with numpy and scipy), `src/crosscheck.py` (separate floating-point test on the full 36-dimensional space, output in `runs/crosscheck.txt`), `src/scan_weights.py` and `src/random_gap_search.py` (exploration, outputs in `runs/`).

## Relation to earlier results

- arXiv:2208.07386v4, Table 2, says for MI against NH: "GPT does not hold in general (Corollary 21 ). $S\succ 0$ remains open". Its Corollary 21 closes the gap at two copies for a rank-deficient state. New here: the same for a faithful state, with the NH bound at two copies strictly above the SLD bound (numerically 0.41274 against 0.41065).
- Public issue #4722 proves persistence for two symmetric families of faithful models and leaves the general implication open. The present example shows that the general implication is false. It has no such symmetry.
- arXiv:2609.36874 closes a gap to the Holevo bound at two copies with a rank-two state and proves persistence for that bound at full rank. It does not treat MI against NH.

## Open

Copy numbers `M >= 3` for this model, the smallest dimension of a faithful counterexample, and complex perturbations in claim 5.
E
cat >> sources.md <<'E'

## Opened again for the final comparison
- https://arxiv.org/abs/2208.07386: v4 abstract, Corollary 21 and Table 2, and the v1 abstract. The quoted open statement was checked in the text.
- https://arxiv.org/abs/2609.36874: abstract. Rank-two model with two-copy closure of the gap to the Holevo bound, and persistence at full rank for that bound.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/3778: proposal thread with the reviewer's correction of the NH constraint.
E
cat >> log.md <<E

## $(date -u '+%Y-%m-%d %H:%M') UTC
- Certificates written and checked. One-copy gap at least 0.0012621 in exact fractions. Two-copy system with 1021 unknowns has a proved exact solution, and the dual inequality is strict.
- Cross-check on the full 36-dimensional space: the projective measurement has cost 0.41273857, equal to the NH value found by a separate maximisation up to 5e-9.
- Public issue search repeated (halfway and final): only #4722, no new comments in #3778. Two fresh web searches found no faithful two-copy closure of the MI-NH gap.
- Result: full solution (negative answer).
E
python3 -I -B verify.py > check_output.txt; echo exit $?; cat check_output.txt; mkdir -p /tmp/genchk && P=/TOOLS/python3
python3 -I - <<'E'
import json
r=dict([setup field],claim="full solution",
title="No: a faithful six-level model has an MI-NH gap at one copy and exact equality at two copies",
open_part="The whole question: does a strict one-copy gap between the most informative and the Nagaoka-Hayashi bound persist for every M >= 2 when S is faithful? arXiv:2208.07386v4, Table 2, lists the case S > 0 as open. The answer is no.",
builds_on="None",
result="The implication is false. Take $W=I$ and the six-level model $S=0.99\\,S_B\\oplus 0.01\\,I_4/4$, $D_j=0.99\\,B_j\\oplus 0.01\\,A_j$ with $S_B=(I+0.8\\sigma_x)/2$, $B_1=\\sigma_z/2$, $B_2=6\\sigma_x$, $A_1=(U-2V)/40$, $A_2=(2U+V)/2$, where $U,V$ are explicit integer symmetric $4\\times4$ matrices given in the proof. The state is faithful and all entries are rational. At one copy $C_{NH}(1)\\le 0.8754526$ and $C_{MI}(1)\\ge 0.8767146$, so the gap is at least $0.0012621$. At two copies $C_{MI}(2)=C_{NH}(2)$ exactly, with common value in $[0.4127385700, 0.4127385702]$, attained by a projective measurement on the two copies. Here $C(M)$ is the bound for the full $M$-copy state without an extra factor $M$, and the NH blocks satisfy $L_{ij}=L_{ji}=L_{ij}^\\dagger$. The effect is not fine tuned: it holds on an open set of real symmetric six-level models and cost matrices. The mechanism is that the optimal Lagrange multiplier depends on the copy number, and at two copies it moves to a region where no sector has a gap.".replace("\\,",""),
checker_note="One copy is checked in exact fractions (a feasible NH point and a dual matrix polynomial that is positive on the whole plane). Two copies use an exactness lemma whose square quadratic system (1021 unknowns) has a solution proved by a Newton-Kantorovich test with rigorous rounding bounds, and four negative controls must fail.",
sources=["Conlon et al., The gap persistence theorem for quantum multiparameter estimation, arXiv:2208.07386v4, https://arxiv.org/abs/2208.07386, open statement in Table 2 and Corollary 21",
"Closing a single-copy gap to the Holevo bound with two-copy measurements, arXiv:2609.36874, https://arxiv.org/abs/2609.36874, abstract and Theorem 1 (rank-two closure, full-rank persistence for the Holevo bound)",
"arXiv:2611.19814, https://arxiv.org/abs/2611.19814, Sections 7.2 to 7.4 (certified finite-copy MI-NH gaps)",
"arXiv:2612.19789, https://arxiv.org/abs/2612.19789, Appendix B (two-parameter NH formula)",
"arXiv:2610.38299, https://arxiv.org/abs/2610.38299, abstract and Section 5.1 (Schur-Weyl reduction of both bounds)",
"arXiv:2209.05218, https://arxiv.org/abs/2209.05218, Section 7 (numerical evidence for two-parameter gaps)",
"arXiv:2404.01520, https://arxiv.org/abs/2404.01520, Corollary 1 (two-parameter one-copy gaps)",
"Zenodo record 23489570, https://zenodo.org/records/23489570, main text (single-copy four-level gaps, Bayesian setting)",
"Physics Commons issue #4722, https://github.com/OpenRSI-Foundation/physics-commons/issues/4722, persistence for two symmetric families",
"Physics Commons issue #3778, https://github.com/OpenRSI-Foundation/physics-commons/issues/3778, definition of the bounds"],
software="",
notes=["Method: direct sum of a qubit that fixes the one-copy multiplier and a small four-level block with a gap, plus an exactness criterion for projective measurements at two copies",
"Hypotheses: two parameters, finite dimension six, S > 0, W = I (and W near I)",
"Open: M >= 3 for this model, the minimal dimension, complex perturbations in the open-set claim",
"Closest earlier result: Corollary 21 of arXiv:2208.07386v4, the same closure for a rank-deficient state. New: a faithful state, which that paper lists as open",
"Issue #4722 proves persistence for symmetric families. The example here has no such symmetry and shows that the general implication fails",
"The two-copy NH value is strictly above the two-copy SLD value (numerically 0.41274 against 0.41065), consistent with the known full-rank theorems"],
[setup field])
import sys,platform
r['software']='Python 3.12.9, numpy 2.3.4, scipy 1.16.3'
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False); print(len(r['title']))
E
rmdir /tmp/genchk; $P -I -c "import sys,numpy;print(sys.version.split()[0],numpy.__version__)"; python3 -I -c "import sys,numpy;print(sys.version.split()[0],numpy.__version__)"
grep -n ';' README.md proof.md log.md sources.md summary.json check_output.txt | cut -c1-160; grep -rnE 'notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user' . | cut -c1-160; $X 2>/dev/null; python3 -I /TOOLS/read_paper.py 2208.07386 --grep "Conlon" | head -5 | cut -c1-200; du -sh .
````

### TOOL RESULT  2026-12-23T07:57:50

````
exit 0
CLAIM 1: PASS  dimension 6, S > 0, Tr S = 1, D1 and D2 traceless, Hermitian and linearly independent (exact)  [0s]
CLAIM 2: PASS  C_NH(1) <= 0.8754526 (exact feasible point)  [0s]
CLAIM 3: PASS  C_MI(1) >= 0.8767146, gap >= 0.0012621 (exact, squares used [809, 833])  [1s]
   unknowns 1021  alpha 7.44e-09  eta 3.89e-12  kappa 2.36e+05
CLAIM 4: PASS  C_MI(2) = C_NH(2), common value in [0.4127385700, 0.4127385702], root radius 1.6e-11  [1s]
CLAIM 5: PASS  the Jacobian of the 1021-dimensional system is invertible (defect 7.4e-09 < 1) and all inequalities are strict, so an open set of real six-level models behaves the same  [1s]
   unknowns 1021  alpha 2.29e-09  eta 9.43e-12  kappa 4.26e+04
NEGATIVE CONTROL: PASS  lowered Y refused True, perturbed root refused True, model with D2/4 refused True, lowered L refused True
ALL PASS [2s]
92
3.12.9 2.5.5
3.12.9 2.3.4
proof.md:83:`Q = [ -Z^T ; I ] K_s [ -Z , I ]`, that is `Q = [[Z^T K_s Z, -Z^T K_s], [-K_s Z, K_s]] >= 0`.
   13: Lorcán O. Conlon
   15: Email: [email redacted]
 3594: M. Bradshaw, L. O. Conlon, S. Tserkis, M. Gu, P. K. Lam, and S. M. Assad (2021)
 3695: L. O. Conlon, F. Eilenberger, P. K. Lam, and S. M. Assad (2023)
 3706: L. O. Conlon, J. M. Koh, B. Shajilal, J. Sidhu, P. K. Lam, and S. M. Assad (2025)
168K	.
````

### TOOL CALL Bash  2026-12-23T07:58:08

````
command:
cd /WORK/out; export OMP_NUM_THREADS=1
P=/TOOLS/python3
python3 -I - <<'E'
s=open('proof.md').read()
a='`Q = [ -Z^T ; I ] K_s [ -Z , I ]`, that is `Q = [[Z^T K_s Z, -Z^T K_s], [-K_s Z, K_s]] >= 0`.'
assert a in s; s=s.replace(a,'`Q = B^T K_s B` with `B = [ -Z , I ]`, that is `Q = [[Z^T K_s Z, -Z^T K_s], [-K_s Z, K_s]] >= 0`.')
a='Here that is `a_1 : a_2 = 1 : 1` in normalised units (D_2 divided by 20). A small weight of the four-level block, which has a relative gap of about 0.7 percent there, then shows up as a strict gap.'
assert a in s; s=s.replace(a,'In normalised units (`D_2` divided by 20) the qubit alone would give a ratio of the two diagonal entries of `1 : 1`. With the four-level block included the ratio is about `1 : 0.86` numerically. The four-level block has a gap at such multipliers (about 0.7 percent at `1 : 1`), and this shows up as a strict gap of the full model.')
open('proof.md','w').write(s)
E
t=$(mktemp -d); cp -r src verify.py $t; (cd $t; timeout 100 $P -I -B -W ignore src/gen.py src . >gen.log 2>&1; python3 -I -B verify.py | grep -cE 'PASS'; for f in cert_one_copy.json cert_two_copies.json; do cmp $f $OLDPWD/$f && echo same $f; done); rm -r "$t"
SV=$($P -I -c "import numpy,scipy;print('numpy',numpy.__version__,'and scipy',scipy.__version__)"); echo $SV
sed -i "s/Python 3.12.9, numpy 2.3.4, scipy 1.16.3/Python 3.12.9, numpy 2.3.4 (verification), $SV (certificate search)/" summary.json
python3 -I -c "import json;r=json.load(open('summary.json'));print(r['software'],r['result'])"; grep -c ';' proof.md summary.json README.md log.md sources.md; ls
````

### TOOL RESULT  2026-12-23T07:58:11

````
7
same cert_one_copy.json
same cert_two_copies.json
numpy 2.5.5 and scipy 1.18.1
Python 3.12.9, numpy 2.3.4 (verification), numpy 2.5.5 and scipy 1.18.1 (certificate search) The implication is false. Take $W=I$ and the six-level model $S=0.99S_B\oplus 0.01I_4/4$, $D_j=0.99B_j\oplus 0.01A_j$ with $S_B=(I+0.8\sigma_x)/2$, $B_1=\sigma_z/2$, $B_2=6\sigma_x$, $A_1=(U-2V)/40$, $A_2=(2U+V)/2$, where $U,V$ are explicit integer symmetric $4\times4$ matrices given in the proof. The state is faithful and all entries are rational. At one copy $C_{NH}(1)\le 0.8754526$ and $C_{MI}(1)\ge 0.8767146$, so the gap is at least $0.0012621$. At two copies $C_{MI}(2)=C_{NH}(2)$ exactly, with common value in $[0.4127385700, 0.4127385702]$, attained by a projective measurement on the two copies. Here $C(M)$ is the bound for the full $M$-copy state without an extra factor $M$, and the NH blocks satisfy $L_{ij}=L_{ji}=L_{ij}^\dagger$. The effect is not fine tuned: it holds on an open set of real symmetric six-level models and cost matrices. The mechanism is that the optimal Lagrange multiplier depends on the copy number, and at two copies it moves to a region where no sector has a gap.
proof.md:0
summary.json:0
README.md:0
log.md:0
sources.md:0
README.md
cert_one_copy.json
cert_two_copies.json
check_output.txt
control_two_copies.json
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

### TOOL CALL Bash  2026-12-23T07:58:15

````
command:
cd /WORK/out; sed -i 's/0\.99S_B/0.99 S_B/; s/0\.01I_4/0.01 I_4/; s/0\.99B_j/0.99 B_j/; s/0\.01A_j/0.01 A_j/' summary.json; python3 -I -c "import json;json.load(open('summary.json'))" && echo ok; python3 -I /TOOLS/list_issues.py PC-90531 | tail -1
````

### TOOL RESULT  2026-12-23T07:58:47

````
ok
1 issue(s) name PC-90531
````

## ASSISTANT  2026-12-23T07:58:49

Done.

## USER  2026-12-23T08:03:45

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T08:03:49

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md out/notes_review.md 2>/dev/null; head -c 15000 notes_review.md
````

### TOOL RESULT  2026-12-23T08:03:49

````
Wed Dec 23 08:03:49 UTC 2026
.:
total 88
drwxrwxr-x   7 user user  4096 Dec 23 08:03 .
drwxrwxr-x 137 user user  4096 Dec 23 08:00 ..
-rw-rw-r--   1 user user  6301 Dec 23 07:42 notes_statement.md
drwxrwxr-x   5 user user  4096 Dec 23 07:44 dl
drwxrwxr-x   2 user user  4096 Dec 23 07:38 input
drwxrwxr-x   4 user user  4096 Dec 23 07:58 out
-rw-rw-r--   1 user user  3096 Dec 23 07:42 notes_plan.md
-rw-rw-r--   1 user user  7673 Dec 23 07:45 notes_literature.md
-rw-rw-r--   1 user user  6293 Dec 23 08:03 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 23 07:52 runs
drwxrwxr-x   3 user user  4096 Dec 23 07:55 work

out:
total 104
drwxrwxr-x 4 user user  4096 Dec 23 07:58 .
drwxrwxr-x 7 user user  4096 Dec 23 08:03 ..
-rw-rw-r-- 1 user user  2823 Dec 23 07:57 README.md
-rw-rw-r-- 1 user user  3536 Dec 23 07:55 cert_one_copy.json
-rw-rw-r-- 1 user user 12370 Dec 23 07:55 cert_two_copies.json
-rw-rw-r-- 1 user user   839 Dec 23 07:57 check_output.txt
-rw-rw-r-- 1 user user 12245 Dec 23 07:55 control_two_copies.json
-rw-rw-r-- 1 user user  3046 Dec 23 07:57 log.md
-rw-rw-r-- 1 user user 13273 Dec 23 07:58 proof.md
-rw-rw-r-- 1 user user  4125 Dec 23 07:58 summary.json
drwxrwxr-x 2 user user  4096 Dec 23 07:56 runs
-rw-rw-r-- 1 user user  2449 Dec 23 07:57 sources.md
drwxrwxr-x 2 user user  4096 Dec 23 07:56 src
-rw-rw-r-- 1 user user 14611 Dec 23 07:55 verify.py
  48 1033 6293 notes_review.md
  48 1033 6293 total
[setup line removed]
Closest earlier result: arXiv:2208.07386v4, Corollary 21 and Table 2 (MI-NH gap closes at two copies for a rank-deficient state, "$S\succ 0$ remains open"). Public issue #4722 proves persistence only for two symmetric faithful families.
[setup line removed]

## Summary

The submission answers the stated question in the negative with one explicit faithful model (dimension six, two parameters, W = I). It has a certified strict gap at one copy and exact equality at two copies. I found no fatal problem. The checker passes when I run it. My own code reproduces every key number. I found no public result that settles the full-rank case.

## What I checked and how

1. Statement. Same model class, same quantities and same conventions as the problem: faithful S (my smallest eigenvalue 0.0025), p = 2, independent traceless tangents, W = I, tangents of the M-copy state D⊗S + S⊗D, total covariance with no factor M, NH with L_ij = L_ji = L_ij^†. A counterexample at M = 2 is a full answer ("no"). The claim type "full solution" is right.

2. Proof, read line by line.
   - Lemma 1 (NH feasible point): correct. The block matrix is symmetric because the commutator is real antisymmetric.
   - Lemma 2 (dual bound for all POVMs): correct, signs and the factor 2 checked by hand.
   - Lemma 3 (finite cover): correct.
   - Lemma 4 (exactness criterion): I rederived all three trace terms by hand. The symmetric parts of RX_1 + NX_2 and RX_2 - NX_1 are the left sides of (E1) and (E2). The N terms cancel through L_12 = L_21 and through (E3). The argument is the standard optimality condition of the NH program at a commuting optimum. Correct.
   - Lemma 5 (Newton-Kantorovich for a quadratic map): correct. The count 1021 unknowns and 1021 equations is right.
   - Section 5 (open set) is a continuity and implicit-function argument. It is short but sound for real s
[... 4393 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:04:20

````
command:
cd /WORK/out; cp verify.py /tmp/verify_old_$$.py
python3 -I - <<'E'
s=open('verify.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep('(numpy needed, about one minute)','(numpy needed, a few seconds)')
rep('def two_copy_check(c, verbose=False):','def two_copy_check(c, verbose=False, step=False):')
rep("""    if verbose: print('   unknowns""","""    if step: return -(Ai @ F)
    if verbose: print('   unknowns""")
rep("""# ---------------------------------------------------------------- claims
""","""def refine(c, times=3):
    \"\"\"floating-point Newton steps on a stored point. Nothing is assumed about the result, it is tested afterwards\"\"\"
    c = json.loads(json.dumps(c))
    for _ in range(times):
        h = two_copy_check(c, step=True); c['a'] = (np.array(c['a']) + h[:4].reshape(2, 2)).tolist(); o = 4
        for z in c['sectors']:
            for k in ('X1', 'X2', 'N'): z[k] = (np.array(z[k]) + h[o:o + len(z[k])]).tolist(); o += len(z[k])
    return c

# ---------------------------------------------------------------- a nearby model that is not a direct sum (supports claim 5)
def solve(G, b):
    G = [list(r) + [t] for r, t in zip(G, b)]; n = len(G)
    for k in range(n):
        G[k] = [t / G[k][k] for t in G[k]]
        for i in range(n):
            if i != k: G[i] = [x - G[i][k] * t for x, t in zip(G[i], G[k])]
    return [r[n] for r in G]
def nearby(c1, c2, delta=Fr(1, 10**8)):
    \"\"\"add delta times full real symmetric integer matrices to S, D1, D2 and certify the new model from scratch\"\"\"
    global S, D1, D2
    keep = S, D1, D2
    E = []
    for k in range(3):
        M = [[Fr((3 * min(i, j) + 5 * max(i, j) + (k + 2) * i * j + k) % 7 - 3) for j in range(6)] for i in range(6)]
        t = tr(M) / 6; E.append([[M[i][j] - t * (i == j) for j in range(6)] for i in range(6)])
    try:
        S, D1, D2 = (add(m, scal(delta, e)) for m, e in zip(keep, E)); full = all(any(M[i][j] for i in range(2) for j in range(2, 6)) for M in (S, D1, D2))
        X = [rat(c1['X1']), rat(c1['X2'])]; Ds = (D1, D2, S); G = [[tr2(p, q) for q in Ds] for p in Ds]
        for i in range(2):
            for t, D in zip(solve(G, [Fr(int(i == j)) - tr2(D, X[i]) for j, D in enumerate(Ds)]), Ds): X[i] = add(X[i], scal(t, D))
        hi = nh_upper(dict(X1=X[0], X2=X[1], Delta=c1['Delta']))
        a = rat(c1['a']); Y = dsum(rat(c1['YB']), rat(c1['YA'])); T = [add(scal(a[i][0], D1), scal(a[i][1], D2)) for i in range(2)]
        cells = cover(Y, T[0], T[1], S, Fr(24, 10000)); lo = 2 * (a[0][0] + a[1][1]) - tr(Y) if cells else None
        t = two_copy_check(refine(c2))
        ok = full and pd(S) and tr(S) == 1 and tr(D1) == tr(D2) == 0 and hi is not None and lo is not None and lo > hi and t is not None
        return ok, hi, lo, t, cells
    finally: S, D1, D2 = keep

# ---------------------------------------------------------------- claims
""")
rep("    global D2\n","    global D2, U0\n")
rep("""    say(5, t is not None and ok, '""","""    keep = U0; U0 = 1000 * keep; ts = two_copy_check(c2, True); U0 = keep
    print('ROUNDING STRESS TEST: %s  claim 4 also passes with every rounding constant multiplied by 1000' % ('PASS' if ts else 'FAIL'), flush=True)
    nb = nearby(c1, c2)
    print('NEARBY MODEL: %s  S, D1, D2 changed by 1e-8 times full matrices, no block structure left. ' % ('PASS' if nb[0] else 'FAIL') +
          ('C_NH(1) <= %s < %s <= C_MI(1) (squares %d), C_MI(2) = C_NH(2) in [%s, %s]' % (out(nb[1], True), out(nb[2], False), nb[4], out(nb[3]['lo'], False, 10), out(nb[3]['hi'], True, 10)) if nb[0] else str(nb[1:])), flush=True)
    say(5, t is not None and ok and ts is not None and nb[0], '""")
rep("so an open set of real six-level models behaves the same'","so an open set of real six-level models behaves the same (argument in proof.md, Section 5)'")
open('verify.py','w').write(s)
E
export OMP_NUM_THREADS=1; time timeout 110 python3 -I -B verify.py; echo exit $?
python3 -I /TOOLS/read_paper.py 2609.36874 --grep "resolve persistence" | cut -c1-900
python3 -I /TOOLS/read_paper.py 2208.07386 --grep "Theorem 19" | cut -c1-500 | head -5
python3 -I /TOOLS/list_issues.py PC-90531 | tail -1
````

### TOOL RESULT  2026-12-23T08:04:28

````
CLAIM 1: PASS  dimension 6, S > 0, Tr S = 1, D1 and D2 traceless, Hermitian and linearly independent (exact)  [0s]
CLAIM 2: PASS  C_NH(1) <= 0.8754526 (exact feasible point)  [0s]
CLAIM 3: PASS  C_MI(1) >= 0.8767146, gap >= 0.0012621 (exact, squares used [809, 833])  [1s]
   unknowns 1021  alpha 7.44e-09  eta 3.89e-12  kappa 2.36e+05
CLAIM 4: PASS  C_MI(2) = C_NH(2), common value in [0.4127385700, 0.4127385702], root radius 1.6e-11  [1s]
   unknowns 1021  alpha 7.42e-06  eta 3.89e-09  kappa 2.36e+05
ROUNDING STRESS TEST: PASS  claim 4 also passes with every rounding constant multiplied by 1000
NEARBY MODEL: PASS  S, D1, D2 changed by 1e-8 times full matrices, no block structure left. C_NH(1) <= 0.8754539 < 0.8767146 <= C_MI(1) (squares 1581), C_MI(2) = C_NH(2) in [0.4127392659, 0.4127392660]
CLAIM 5: PASS  the Jacobian of the 1021-dimensional system is invertible (defect 7.4e-09 < 1) and all inequalities are strict, so an open set of real six-level models behaves the same (argument in proof.md, Section 5)  [6s]
   unknowns 1021  alpha 2.29e-09  eta 9.43e-12  kappa 4.26e+04
NEGATIVE CONTROL: PASS  lowered Y refused True, perturbed root refused True, model with D2/4 refused True, lowered L refused True
ALL PASS [6s]

real	0m6.468s
user	0m6.222s
sys	0m0.223s
exit 0
  188: Discussion . For our three-parameter model, both the most informative and Nagaoka–Hayashi bounds have a strict single-copy gap above the Holevo bound. Their exact closure at two copies establishes that finite-copy gap persistence is not universal in multiparameter quantum estimation [ 8 ] . The most
  756: ###### Theorem 19 .
 1224: GPT holds when $S\succ 0$ (Theorem 19 ). GPT does not hold in general when $S\succeq 0$ (Theorem 20 )
 2509: ### E.4 Proof of Theorem 19
 2513: ###### Proof (Theorem 19 ) .
 2675: Theorem 19 .
1 issue(s) name PC-90531
````

## ASSISTANT  2026-12-23T08:04:35

The nearby model passes. I want "not a direct sum" proved rather than inferred from nonzero entries, so I am adding an exact commutant rank test, then updating the texts.

### TOOL CALL Bash  2026-12-23T08:04:57

````
command:
cd /WORK/out; export OMP_NUM_THREADS=1
python3 -I /TOOLS/read_paper.py 2609.36874 --lines 188-188 | grep -o "[^.]*coincide at both[^.]*\."
python3 -I - <<'E'
def edit(f,ps):
    s=open(f).read()
    for a,b in ps:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,b)
    open(f,'w').write(s)
edit('verify.py',[
("def nearby(c1, c2,","""def commutant_dim(Ms):
    \"\"\"exact dimension of the space of matrices commuting with every matrix in Ms (1 means irreducible)\"\"\"
    n = len(Ms[0]); rows = []
    for M in Ms:                      # entry (i, j) of ZM - MZ, unknown Z_kl has index k n + l
        for i in range(n):
            for j in range(n):
                r = [Fr(0)] * (n * n)
                for k in range(n): r[i * n + k] += M[k][j]; r[k * n + j] -= M[i][k]
                rows.append(r)
    rank = 0
    for c in range(n * n):
        p = next((i for i in range(rank, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[rank], rows[p] = rows[p], rows[rank]; q = rows[rank]
        for i in range(rank + 1, len(rows)):
            if rows[i][c]:
                f = rows[i][c] / q[c]; rows[i] = [x - f * y if y else x for x, y in zip(rows[i], q)]
        rank += 1
    return n * n - rank
def nearby(c1, c2,"""),
("; full = all(any(M[i][j] for i in range(2) for j in range(2, 6)) for M in (S, D1, D2))","; full = commutant_dim([S, D1, D2]) == 1"),
("no block structure left. ","irreducible (exact commutant dimension 1). ")])
edit('proof.md',[
("## 4. Two copies: exact equality (claim 4)\n","""## 4. Two copies: exact equality (claim 4)

Lemma 4 below is the standard optimality (complementary slackness) argument for the NH program, applied at a point where `X_1` and `X_2` commute. It is written out in full because the certificate relies on its exact form.
"""),
("The interval for the common value is `a_11 + a_22 ± 2r`. ∎","""The interval for the common value is `a_11 + a_22 ± 2r`. ∎

**Margins.** The rounding constants are not critical. The program repeats the whole test of claim 4 with the unit roundoff `2^-53` replaced by a value 1000 times larger, which multiplies the rounding allowances by at least about 1000. The test still passes, with `α < 10^-5` and `η < 4·10^-9`.

**Position relative to the Holevo and SLD bounds.** The model is real, so its SLD operators are real symmetric and `Tr S[L_1, L_2] = 0`. Hence the Holevo and SLD bounds coincide for this model at every copy number. Numerically they are `0.82130` at one copy and `0.41065` at two copies. The two-copy value `0.41274` lies strictly above, as the known full-rank persistence results for those bounds require (arXiv:2208.07386v4, Theorem 19)."""),
("So the previous case applies. ∎\n","""So the previous case applies. ∎

**A certified nearby model that is not a direct sum.** The proof above is an argument, not a computation. As a concrete instance the program adds `10^-8` times full integer matrices (made traceless) to `S, D_1, D_2` and certifies the new model from scratch with Lemmas 1 to 5. It obtains `C_NH(1) <= 0.8754539 < 0.8767146 <= C_MI(1)` and exact equality at two copies, with common value in `[0.4127392659, 0.4127392660]`. An exact rank computation shows that only multiples of the identity commute with the new `S, D_1, D_2`. So this model is irreducible, and the closure of the gap does not need a direct sum.
"""),
("  `C_MI(1) >= 0.8767146`","  `C_MI(1) >= 0.8767146`") if False else ("So `C_MI(1) - C_NH(1) >= 0.0012621 > 0`.","So `C_MI(1) - C_NH(1) >= 0.0012621 > 0`. The gap is small (about 0.14 percent of the bound) but it is proved in exact arithmetic.")])
edit('README.md',[
("so the one-copy gap is at least `0.0012621` (exact dual certificate, all POVMs)","so the one-copy gap is at least `0.0012621` (about 0.14 percent, exact dual certificate, all POVMs)"),
("5. The effect is not fine tuned. It holds on an open set of real symmetric six-level models and cost matrices.","5. The effect is not fine tuned. It holds on an open set of real symmetric six-level models and cost matrices. This is proved by an argument (`proof.md`, Section 5). The program checks its inputs, an invertible Jacobian and strict inequalities, and also certifies one nearby model that is irreducible, so not a direct sum."),
("The negative controls are","A stress test repeats claim 4 with rounding allowances 1000 times larger. The negative controls are"),
("strictly above the SLD bound (numerically 0.41274 against 0.41065).","strictly above the SLD bound. The model is real, so its Holevo and SLD bounds coincide, numerically 0.82130 at one copy and 0.41065 at two, against 0.41274 for MI and NH at two copies."),
("It does not treat MI against NH.","It leaves persistence of an MI-NH gap unresolved."),])
import json
r=json.load(open('summary.json'))
r['checker_note']="One copy is checked in exact fractions, and two copies by an exactness lemma whose 1021-dimensional quadratic system has a solution proved by a Newton-Kantorovich test with rounding bounds. That test also passes with rounding allowances 1000 times larger, a nearby irreducible model is certified in the same way, and four negative controls fail as they should."
a="so the gap is at least $0.0012621$."; assert a in r['result']
r['result']=r['result'].replace(a,"so the gap is at least $0.0012621$ (about 0.14 percent).")
a="it holds on an open set of real symmetric six-level models and cost matrices."; assert a in r['result']
r['result']=r['result'].replace(a,"it holds on an open set of real symmetric six-level models and cost matrices, including a certified model that is not a direct sum.")
r['notes'][-1]="The model is real, so its Holevo and SLD bounds coincide (numerically 0.82130 at one copy, 0.41065 at two). The two-copy MI and NH value 0.41274 is strictly above, consistent with the known full-rank theorems"
r['notes'].append("The exactness lemma is the standard optimality condition of the NH program at commuting X_1, X_2. The new part is the faithful model and its certificates")
r['notes'].append("The open-set claim is proved by an argument for real symmetric perturbations. The program checks its inputs and one explicit nearby irreducible model")
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I -B verify.py > check_output.txt; echo exit $?; cat check_output.txt
cat >> log.md <<E

## $(date -u '+%Y-%m-%d %H:%M') UTC
- Revision after an independent report. It found no error in the proof or the numbers, only small points.
- Corrected the stated run time in the checker. Said that Lemma 4 is a standard optimality argument. Added that the Holevo and SLD bounds coincide for this real model, with values. Stated the relative size of the one-copy gap.
- Added a stress test (claim 4 with rounding allowances 1000 times larger) and a certified nearby model that is irreducible, which supports claim 5 and shows that a direct sum is not needed.
- Reran the checker: all claims pass. Public issue search repeated: only #4722 names the problem.
E
cat >> sources.md <<'E'

## Opened for the revision
- https://arxiv.org/abs/2609.36874: Discussion. It says that its own example does not resolve persistence of a gap between the MI and NH bounds.
- https://arxiv.org/abs/2208.07386 (v4): Table 2, entry for Theorem 19 (persistence at full rank for the MI-SLD pair).
E
sed -n 1220,1226p ..//PAPERS/2208.07386.txt 2>/dev/null | cut -c1-200; sed -n 1202,1219p ..//PAPERS/2208.07386.txt | cut -c1-160
grep -c ';' *.md summary.json check_output.txt; grep -rnE 'notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user' . | head; rm /tmp/verify_old_*.py; ls
````

### TOOL RESULT  2026-12-23T08:05:04

````
The most informative and Nagaoka–Hayashi bounds coincide at both one and two copies, so this example does not resolve persistence of a gap between them.
exit 0
CLAIM 1: PASS  dimension 6, S > 0, Tr S = 1, D1 and D2 traceless, Hermitian and linearly independent (exact)  [0s]
CLAIM 2: PASS  C_NH(1) <= 0.8754526 (exact feasible point)  [0s]
CLAIM 3: PASS  C_MI(1) >= 0.8767146, gap >= 0.0012621 (exact, squares used [809, 833])  [1s]
   unknowns 1021  alpha 7.44e-09  eta 3.89e-12  kappa 2.36e+05
CLAIM 4: PASS  C_MI(2) = C_NH(2), common value in [0.4127385700, 0.4127385702], root radius 1.6e-11  [1s]
   unknowns 1021  alpha 7.42e-06  eta 3.89e-09  kappa 2.36e+05
ROUNDING STRESS TEST: PASS  claim 4 also passes with every rounding constant multiplied by 1000
NEARBY MODEL: PASS  S, D1, D2 changed by 1e-8 times full matrices, irreducible (exact commutant dimension 1). C_NH(1) <= 0.8754539 < 0.8767146 <= C_MI(1) (squares 1581), C_MI(2) = C_NH(2) in [0.4127392659, 0.4127392660]
CLAIM 5: PASS  the Jacobian of the 1021-dimensional system is invertible (defect 7.4e-09 < 1) and all inequalities are strict, so an open set of real six-level models behaves the same (argument in proof.md, Section 5)  [6s]
   unknowns 1021  alpha 2.29e-09  eta 9.43e-12  kappa 4.26e+04
NEGATIVE CONTROL: PASS  lowered Y refused True, perturbed root refused True, model with D2/4 refused True, lowered L refused True
ALL PASS [6s]
GPT does not hold in general (Corollary 21 ). $S\succ 0$ remains open

GPT holds when $S\succ 0$ (Corollary 25 ). GPT does not hold in the general case when $S\succeq 0$ (Theorem 14 )

GPT holds when $S\succ 0$ (Theorem 19 ). GPT does not hold in general when $S\succeq 0$ (Theorem 20 )

$\mathcal{C}_{\text{NH}}$
## VII Open problems and conjectures

Before concluding, we present some important questions that our work opens up.

### VII.1 Does the gap persistence theorem hold in other areas of quantum information?

Next, we look more broadly and ask whether we can expect similar results to hold in other areas of quantum information where collective measurements are importa

Even within quantum metrology, the gap persistence theorem may find use in slightly different settings. Recently, it was shown that many entangled states obtain

$\mathcal{C}_{\text{NH}}$

$\mathcal{C}_{\text{H}}$

$\mathcal{C}_{\text{S}}$

$\mathcal{C}_{\text{MI}}$

README.md:0
log.md:0
proof.md:0
sources.md:0
summary.json:0
check_output.txt:0
README.md
cert_one_copy.json
cert_two_copies.json
check_output.txt
control_two_copies.json
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

### TOOL CALL Bash  2026-12-23T08:05:10

````
command:
cd /WORK/out; sed -i 's/as the known full-rank persistence results for those bounds require (arXiv:2208.07386v4, Theorem 19)/as full-rank persistence for the MI-SLD pair requires (arXiv:2208.07386v4, Theorem 19)/' proof.md; grep -c "MI-SLD pair requires" proof.md; python3 -I -c "import json;r=json.load(open('summary.json'));print(r['setup field'],len(r['title']),len(r['notes']))"
````

### TOOL RESULT  2026-12-23T08:05:10

````
1
[setup value] 92 8
````

## ASSISTANT  2026-12-23T08:05:11

Done.
