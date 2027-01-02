# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91733. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T11:57:23 to 2027-01-01T12:30:24.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T11:57:23

[Instruction text removed. It starts the work on PC-91733 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T11:57:26

````
command:
cd /WORK/PC-9017952; date -u; ls -la . input out 2>&1 | head -50; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-9017952 | head -40

description:
List folder contents and check public issues
````

### TOOL RESULT  2027-01-01T11:57:27

````
Fri Jan  1 11:57:26 UTC 2027
.:
total 148
drwxrwxr-x    6 user user  4096 Jan  1 11:57 .
drwxrwxr-x 2108 user user 69632 Jan  1 11:57 ..
-rw-rw-r--    1 user user  6150 Jan  1 11:57 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  1 11:52 dl
drwxrwxr-x    2 user user  4096 Jan  1 11:52 input
drwxrwxr-x    2 user user  4096 Jan  1 11:57 out
-rw-rw-r--    1 user user  4649 Jan  1 11:57 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  1 11:57 notes_literature.md
-rw-rw-r--    1 user user  3655 Jan  1 11:55 probe_k1.py
-rw-rw-r--    1 user user  1158 Jan  1 11:55 probe_zeros.py
drwxrwxr-x    2 user user  4096 Jan  1 11:55 runs
-rw-rw-r--    1 user user     0 Jan  1 11:57 setup_record.json.lock

input:
total 32
drwxrwxr-x 2 user user 4096 Jan  1 11:52 .
drwxrwxr-x 6 user user 4096 Jan  1 11:57 ..
-rw-rw-r-- 1 user user    2 Jan  1 11:52 accepted_results.json
-rw-rw-r-- 1 user user 3538 Jan  1 11:52 problem.json
-rw-rw-r-- 1 user user 1028 Jan  1 11:52 proposal_comments.md
-rw-rw-r-- 1 user user 3208 Jan  1 11:52 proposal_issue.md
-rw-rw-r-- 1 user user   70 Jan  1 11:52 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 11:52 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 11:57 .
drwxrwxr-x 6 user user 4096 Jan  1 11:57 ..
-rw-rw-r-- 1 user user  835 Jan  1 11:57 log.md
-rw-rw-r-- 1 user user  853 Jan  1 11:57 sources.md
   73   953  6150 notes_statement.md
   63   783  4649 notes_plan.md
    5   105   547 notes_literature.md
    0     1     2 input/accepted_results.json
    8   467  3538 input/problem.json
   16   173  1028 input/proposal_comments.md
   53   468  3208 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  381  5491 34472 total
0 issue(s) name PC-9017952
````

### TOOL CALL Bash  2027-01-01T11:57:27

````
command:
cd /WORK/PC-9017952; cat notes_plan.md; echo; echo =====; cat notes_statement.md

description:
Read the plan and brief
````

### TOOL RESULT  2027-01-01T11:57:27

````
[setup line removed]

## Main target
Answer: NO. Theorem to write up. Let d=4, q=(w,x,y,z) and
V = w^4 + x^2y^2 + y^2z^2 + z^2x^2 - 4wxyz + (1/20)(x^4+y^4+z^4) - (1/2)(w^2+x^2+y^2+z^2).
V is bounded below and H = p^2/2 + V has discrete spectrum. At k=1 and the first admissible level K=2 (D=4=2K), for every
real E there are feasible L_T, T large, with L_T(p_j^2) = (E+T)/3 for every j. So no finite C(H,E,1) exists.
Second target, to make the answer robust: for every k>=1 give an H for which C(H,E,k) is infinite (route B). Third, if cheap: the
positive statement under a sum-of-squares hypothesis, mostly known (Zhou-Keren Lemma III.1).

## What counts as settled
The issue asks whether a finite C(H,E,k) exists for each k, for every H in the class. One H, E, K, k with feasible L and a diverging
moment settles it negatively (the issue says so under "How an answer can be checked"). Needed: proof that H is in the class, all
matrix inequalities for all large T (not only sampled T), all linear constraints as identities in T and E.

## Routes
A. k=1, explicit quartic in d=4 (best route).
 1. V coercive, H self-adjoint with compact resolvent. Routine (AM-GM plus standard theorem for V -> infinity).
 2. Positive functional on the Weyl algebra from a classical pseudo-moment functional through squeezed coherent states. Routine, short proof in brief.
 3. Pseudo-moments with the prescribed values, strictly positive for large T. Routine, 5x5 and 2x2 blocks.
 4. Constraints (deg O <= 2 in the commutator, O=1 in the energy row). Verified exactly, by-hand proof routine.
 No open step.
B. Every k: F_k = Robinson sextic composed with a degree-k Chebyshev-type map, D=6k, d=3, K=4k-1. Leading form perturbed to be positive
 definite, V = F_(k,eps) - c|q|^2/2.
 1. Zeros of F_k lie on no form of degree K=4k-1. Flat pullback argument (routine), rank checked numerically for k=2,3,4.
 2. No low-degree syzygies of the gradient. Plausible through a Tjurina number bound (du Plessis-Wall, from memory, not opened).
 3. Solve all lower-order constraints (virial-type combinations) inside the interior. OPEN, one real step, idea in brief.
C. Fallback for B: k=2 only, D=6, d=3, K=4, by semidefinite search plus rational rounding. Open but finite.

## Probe
- probe_k1.py, runs/k1.log: exact rational arithmetic with the Moyal product. E in {0,3,-5}, T in {20,100,10^4,10^8}. All 45 commutator
  rows vanish, L(H)=E exactly, the complex 45x45 moment matrix is positive definite in all 12 cases, L(p_j^2)=(E+T)/3.
  This already is a counterexample at the sampled values. The all-T proof is not written yet.
- probe_zeros.py, runs/zeros.log: the 10 zeros of the Robinson sextic have full rank on cubics (10 of 10). Pullbacks have full rank on degree
  4k-1 for k=2,3,4 (36, 78, 136). Floating point, small singular values (1e-6 to 1e-10), so evidence only.
- Route B steps 2 and 3 were not tested.

## The bar
- Keren, arXiv 2608.07047, Conjecture 1 and Proposition 1 (cache lines 688-769): bound proved for d=2, quartic V, K=3, k<=2.
- Zhou and Keren, arXiv 2610.07775, Lemma III.1 (cache lines 392-406): L(p_j^(2n)) <= D_j^n (n!)^2 for n <= K-r+1 (deg V = 2r), under three
  sum-of-squares hypotheses (III.1)-(III.3). Our V must and does violate them. This paper is NOT mentioned in the proposal.
- No counterexample to the momentum bound found in three searches.

## Open statement
Keren, Sec. VII: "We therefore conjecture:" followed by Conjecture 1: "There are constants C(E,k) such that every m in F_K^SE(E) satisfies
<p_j^2k> <= C(E,k) for k <= K - deg V/2 + 1". After the proof of Proposition 1: "The obstruction to proving Conjecture 1 as stated is thus the
same gap the conjecture would close."

## Risks
- A reader may call k=1 at 2K=D a degenerate corner (the paper says the budget "vanishes" there). It is inside the stated range of both the issue
  and the conjecture. Route B or C removes this objection, so spend the remaining time the
[... 6778 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:57:28

````
command:
cd /WORK/PC-9017952; cat notes_literature.md; ls [agent-state path redacted] 2>/dev/null

description:
Read the prior-work notes
````

### TOOL RESULT  2027-01-01T11:57:28

````
The search for earlier work is still running (started 2027-01-01 11:57 UTC).
````

### TOOL CALL Bash  2027-01-01T11:57:32

````
command:
cd /WORK/PC-9017952; python3 -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:2500])"; cat input/proposal_comments.md; cat out/log.md out/sources.md; cat probe_k1.py; tail -20 runs/k1.log; which python3; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; /TOOLS/python3 -c "
import sys;print(sys.version)
for m in ['numpy','scipy','sympy','mpmath','cvxpy','mosek','clarabel','scs','picos','cvxopt']:
  try: print(m,__import__(m).__version__)
  except Exception as e: print(m,'no')"

description:
Read the problem, logs, probe and software versions
````

### TOOL RESULT  2027-01-01T11:57:33

````
no : 9017952
id : PC-9017952
title : [New problem] Do truncated eigenstate equations bound all momentum moments within their degree budget?
type : pending proposal
proposal_issue : 17952
note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
statement : ### Field

Quantum mechanics and the moment bootstrap

### Statement

Consider $H=\frac12\sum_{j=1}^d p_j^2+V(q)$ on $L^2(\mathbb R^d)$ with a real polynomial potential of degree $D\ge2$, bounded below, and a self-adjoint Hamiltonian with discrete spectrum. Use the canonical commutation relations $[q_i,p_j]=i\delta_{ij}$, with all positions commuting and all momenta commuting.

Fix $H$ and real $E$. At integer level $K$ with $2K\ge D$, take any Hermitian linear functional $L$ on polynomials of total degree at most $2K$ modulo these relations. Require $L(1)=1$, $L(A^\dagger A)\ge0$ for $\deg A\le K$, and
$$
L([H,O])=0\quad(\deg O\le2K-D+2),\qquad
L(OH)=E L(O)\quad(\deg O\le2K-D).
$$
For each integer $k\ge1$, does a finite $C(H,E,k)$ exist such that
$$
L(p_j^{2k})\le C(H,E,k)
$$
for every $j$, every level with $2k-2\le2K-D$, and every feasible $L$? Positivity is imposed only on the indicated squares. No underlying wavefunction is assumed.

### Best known result

Keren [1, September 2026] poses this momentum bound in Conjecture 1. Proposition 1 derives a fourth-moment estimate in two dimensions at level three for quartic potentials with an attained minimum, via a sum of squares and a second-derivative correction. The stationary relaxation alone can admit unphysical moments. The second claim of Conjecture 1 concerning the position moment cone is outside this question.

### Why it matters

Positivity and stationarity can admit spurious spectra in a quantum bootstrap. A bound of this kind would quantify how the eigenstate equations restrict high-momentum tails even in the relaxed problem [1].

### How an answer can be checked

For each $k$ it suffices to work at the first admissible level, since restriction preserves feasibility. A proof may supply polynomial identities and positive moment-matrix multipliers. A disproof could fix $H,E,K$ and exhibit feasible functionals with a diverging moment, certifying all matrix inequalities and the spectral hypotheses on $H$.

### Sources

1. D. Keren, [Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone](https://arxiv.org/abs/2608.07047v3), 2026. See Eqs. (4)–(5), [Conjecture 1 and Proposition 1](https://arxiv.org/pdf/2608.07047v3#page=6).

### Tools used

OpenAI Codex with GPT-6 assisted with literature searches, source checks, catalogue comparisons, formulation and editing.

### Contributors

Xiaotian Li | Peking University | | vxtL | proposer

### Confirmation

- [x] The sta
# Comments on proposal #17952 (1)

## Schuture, 2027-01-01T11:38:30Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for grade A results. You can add a link or a path in the materials.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>
# Log

- 2027-01-01 11:52 UTC. Read the problem statement and the discussion. No earlier solution is listed.
- 2027-01-01 11:55 UTC. Read th
[... 6516 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:57:33

````
command:
cd /WORK/PC-9017952; sed -n 1,53p input/proposal_issue.md | cut -c1-1500; sed -n 680,775p /PAPERS/2608.07047.txt

description:
Read the proposal and the source conjecture
````

### TOOL RESULT  2027-01-01T11:57:33

````
# [New problem] Do truncated eigenstate equations bound all momentum moments within their degree budget?

### Field

Quantum mechanics and the moment bootstrap

### Statement

Consider $H=\frac12\sum_{j=1}^d p_j^2+V(q)$ on $L^2(\mathbb R^d)$ with a real polynomial potential of degree $D\ge2$, bounded below, and a self-adjoint Hamiltonian with discrete spectrum. Use the canonical commutation relations $[q_i,p_j]=i\delta_{ij}$, with all positions commuting and all momenta commuting.

Fix $H$ and real $E$. At integer level $K$ with $2K\ge D$, take any Hermitian linear functional $L$ on polynomials of total degree at most $2K$ modulo these relations. Require $L(1)=1$, $L(A^\dagger A)\ge0$ for $\deg A\le K$, and
$$
L([H,O])=0\quad(\deg O\le2K-D+2),\qquad
L(OH)=E L(O)\quad(\deg O\le2K-D).
$$
For each integer $k\ge1$, does a finite $C(H,E,k)$ exist such that
$$
L(p_j^{2k})\le C(H,E,k)
$$
for every $j$, every level with $2k-2\le2K-D$, and every feasible $L$? Positivity is imposed only on the indicated squares. No underlying wavefunction is assumed.

### Best known result

Keren [1, September 2026] poses this momentum bound in Conjecture 1. Proposition 1 derives a fourth-moment estimate in two dimensions at level three for quartic potentials with an attained minimum, via a sum of squares and a second-derivative correction. The stationary relaxation alone can admit unphysical moments. The second claim of Conjecture 1 concerning the position moment cone is outside this question.

### Why it matters

Positivity and stationarity can admit spurious spectra in a quantum bootstrap. A bound of this kind would quantify how the eigenstate equations restrict high-momentum tails even in the relaxed problem [1].

### How an answer can be checked

For each $k$ it suffices to work at the first admissible level, since restriction preserves feasibility. A proof may supply polynomial identities and positive moment-matrix multipliers. A disproof could fix $H,E,K$ and exhibit feasible functionals with a diverging moment, certifying all matrix inequalities and the spectral hypotheses on $H$.

### Sources

1. D. Keren, [Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone](https://arxiv.org/abs/2608.07047v3), 2026. See Eqs. (4)–(5), [Conjecture 1 and Proposition 1](https://arxiv.org/pdf/2608.07047v3#page=6).

### Tools used

OpenAI Codex with GPT-6 assisted with literature searches, source checks, catalogue comparisons, formulation and editing.

### Contributors

Xiaotian Li | Peking University | | vxtL | proposer

### Confirmation

- [x] The statement is written in my own words (or quotes are marked and attributed), and every source is real.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
Table 2 shows the eigenstate constraints converting an unbounded
momentum direction into a bounded one. A bound of the form
$\langle p^{2k}\rangle\leq C(E,k)$ is an Archimedean-type statement – a boundedness
condition of the kind that convergence proofs require – and its absence in the
Weyl algebra is exactly what places this problem outside the existing
theory [ 2 , 32 ] .
We therefore conjecture:

###### Conjecture 1 .

Let $H$ be as in ( 4 ), bounded below with discrete spectrum. There are
constants $C(E,k)$ such that every $m\in\mathcal{F}_{K}^{\mathrm{SE}}(E)$
satisfies $\langle p_{j}^{2k}\rangle\leq C(E,k)$ for $k\leq K-\tfrac{1}{2}\deg V+1$, the case $k=2$, $K=3$,
$d=2$ with quartic $V$ being Proposition 1 below; and for all sufficiently
large $K$ the positional moments of every
$m\in\mathcal{F}_{K}^{\mathrm{SE}}(E)$ lie in the moment cone
[... 4672 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:02:41

````
command:
cd /WORK/PC-9017952; date -u; cat > notes.md <<'E'
# notes PC-9017952 (session start 11:57 UTC)
## MAIN THEOREM (all k), proof found 12:0x UTC
d=3,D=6k,K=4k-1 (first admissible level: 2K-D=2k-2). R=Robinson sextic = Schur in squares (>=0), 10 zeros on no cubic.
phi=B(z^kT_k(x/z), z^kT_k(y/z), z^k), B linear s.t. zeros have |a/c|,|b/c|<1. F0=R(phi). V4=P(phi), P=xy(x^2-y^2) (vanishes at the 10 zeros), degree e=4k.
V=F0+eps|q|^6k+V4, eps small. Then for EVERY E, sup L(p_j^2)=inf at level K (so all L(p_j^{2n}), n<=K, by Jensen/Hankel).
Proof: X=Hermitian elements deg<=2K, S=cone of sums A^dag A, U=span{i[H,O2], {H,O1}/2-E O1}. 
 - if every nonzero time-reversal-even u in U has leading symbol of degree>=3 that is NOT a sum of squares => S cap U=0 => strictly feasible L exists,
   S+U closed, and bounded p_j^2 would give C-p_j^2 in S+U: contradiction by leading symbol.
 - leading symbol of u = grad F_eps . v + V4 h, (v,h)!=0. (Euler relation x.gradF=DF cancels exactly in Weyl calculus: O2=G(x,x.y), O1=mu(d_t)G, mu=-alpha_D/beta_D,
   alpha_n(s)=i[(1+is/2)^n-(1-is/2)^n], beta_n=half sum.) what is left is V4*(D-e)G_t, degree e+r-2 > kinetic degree r.
 - eps=0: leading symbol vanishes at zeros of F0; SOS of degree<=2K vanishing there is 0 (zeros on no form of degree 4k-1, by freeness of R[x] over R[phi]);
   map (v,h) injective: freeness reduces to R: no syzygy of grad R of degree<=2, P*linear not in span dR. Compactness => same for small eps.
d>=3: tensor with oscillator ground states.
One single H for all k: open (needs annihilator of eigenstate); y-degree argument suggests gl_d.F cap SOS=0 is enough.
E
sed -n 1,80p notes_literature.md | cut -c1-900

description:
Save notes and check the prior-work report
````

### TOOL RESULT  2027-01-01T12:02:41

````
Fri Jan  1 12:02:41 UTC 2027
The search for earlier work is still running (started 2027-01-01 11:57 UTC).
````

### TOOL CALL Bash  2027-01-01T12:03:22

````
command:
cd /WORK/PC-9017952; mkdir -p out/src out/runs runs; cat > out/src/explore_k1_d3.py <<'E'
# Float exploration: d=3, V=R+eps|q|^6+P, K=3, k=1. Product ansatz l(q) x Gaussian(p). Find rational-friendly parameters.
import numpy as np, itertools, sys
from math import factorial
d=3
def exps(n): return [t for t in itertools.product(range(n+1),repeat=3) if sum(t)==n]
def mul(A,B):
    o={}
    for a,x in A.items():
        for b,y in B.items():
            k=tuple(i+j for i,j in zip(a,b)); o[k]=o.get(k,0)+x*y
    return o
def dif(A,j):
    o={}
    for a,x in A.items():
        if a[j]: k=list(a); k[j]-=1; o[tuple(k)]=o.get(tuple(k),0)+x*a[j]
    return o
def add(*L):
    o={}
    for c,A in L:
        for k,x in A.items(): o[k]=o.get(k,0)+c*x
    return o
R={(6,0,0):1,(0,6,0):1,(0,0,6):1,(2,2,2):3}
for t in [(4,2,0),(2,4,0),(4,0,2),(2,0,4),(0,4,2),(0,2,4)]: R[t]=-1
P={(3,1,0):1,(1,3,0):-1}
r2={(2,0,0):1,(0,2,0):1,(0,0,2):1}; r6=mul(r2,mul(r2,r2))
Z=[(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
def x_(j): e=[0]*3; e[j]=1; return {tuple(e):1}
def gm(a): # gaussian moments
    r=1
    for n in a:
        if n%2: return 0
        r*=factorial(n)//(2**(n//2)*factorial(n//2))
    return r
def run(eps,kap,S,T,E,verbose=1):
    F=add((1,R),(eps,r6)); V=add((1,F),(1,P))
    e6=exps(6);e4=exps(4)
    l={}
    for e in exps(2): l[e]=T*gm(e)
    l4={e:10*T*T*gm(e) for e in e4}
    c=(3*E-6*T)/2
    l4[(3,1,0)]=c; l4[(1,3,0)]=-c
    l.update(l4)
    ev=lambda A:sum(x*l.get(k,0) for k,x in A.items())
    n0=np.array([S*(sum(np.prod([z[i]**e[i] for i in range(3)]) for z in Z)+kap*gm(e)) for e in e6],float)
    rows=[];rhs=[]
    for i in range(3):
        for j in range(3):
            A=mul(x_(i),dif(F,j)); rows.append([A.get(e,0) for e in e6]); rhs.append((T if i==j else 0)-ev(mul(x_(i),dif(P,j))))
    rows=np.array(rows,float); rhs=np.array(rhs)
    dl=np.linalg.lstsq(rows,rhs-rows@n0,rcond=None)[0]
    n=n0+dl
    for e,x in zip(e6,n): l[e]=x
    l[(0,0,0)]=1
    en=1.5*T+sum(x*l.get(k,0) for k,x in V.items())
    s2=1/(4*T)
    def lp(a): # exp(-s2 Lap/2)
        r=0
        for t in itertools.product(*[range(x//2+1) for x in a]):
            co=1
            for x,y in zip(a,t): co*=factorial(x)/(factorial(x-2*y)*factorial(y))*(-s2/2)**y
            r+=co*l.get(tuple(x-2*y for x,y in zip(a,t)),0)
        return r
    B=[e for m in range(4) for e in exps(m)]
    M=np.array([[lp(tuple(i+j for i,j in zip(a,b))) for b in B] for a in B],float)
    D=1/np.sqrt(np.abs(np.diag(M))); 
    return en, np.linalg.eigvalsh(D[:,None]*M*D)[:3], np.abs(dl).max()/S
for eps in (1e-1,3e-2,1e-2,3e-3,1e-3):
    for kap in (0.1,0.03,0.01,0.003,0.001):
        for ST in (1e2,1e4):
            T=100.;r=run(eps,kap,ST*T**3,T,1.0); print(eps,kap,ST,"E=",round(r[0],6),r[1],"%.2g"%r[2])
E
python3 -I out/src/explore_k1_d3.py | awk '$5!=""' | sort -t[ -k2 | head -60

description:
Explore an explicit three-dimensional example for k=1
````

### TOOL RESULT  2027-01-01T12:03:22

````
0.03 0.1 10000.0 E= 1.000038 [-0.03289092 -0.03289092 -0.03289091] 1.4
0.03 0.03 10000.0 E= 1.000023 [-0.03794742 -0.03794742 -0.0379474 ] 0.99
0.03 0.01 10000.0 E= 0.999992 [-0.04025209 -0.04025209 -0.04025207] 0.87
0.03 0.003 10000.0 E= 0.999992 [-0.0411652  -0.0411652  -0.04116519] 0.83
0.03 0.001 10000.0 E= 1.0 [-0.04143677 -0.04143677 -0.04143675] 0.82
0.001 0.1 100.0 E= 1.000001 [-0.17167794 -0.17167794 -0.17167625] 0.53
0.003 0.1 100.0 E= 1.000001 [-0.17591613 -0.17591613 -0.17591445] 0.59
0.01 0.1 100.0 E= 1.0 [-0.19094833 -0.19094833 -0.1909467 ] 0.79
0.001 0.03 100.0 E= 1.0 [-0.21576178 -0.21576178 -0.21576005] 0.18
0.003 0.03 100.0 E= 1.0 [-0.21999869 -0.21999869 -0.21999697] 0.23
0.001 0.01 100.0 E= 1.0 [-0.23038149 -0.23038149 -0.23037974] 0.076
0.003 0.01 100.0 E= 1.0 [-0.23462911 -0.23462911 -0.23462737] 0.13
0.01 0.03 100.0 E= 1.0 [-0.23503224 -0.23503224 -0.23503056] 0.42
0.03 0.1 100.0 E= 1.000001 [-0.23541146 -0.23541146 -0.23540991] 1.4
0.001 0.003 100.0 E= 1.0 [-0.23573782 -0.23573782 -0.23573606] 0.041
0.001 0.001 100.0 E= 1.0 [-0.23729187 -0.23729187 -0.23729011] 0.031
0.003 0.003 100.0 E= 1.0 [-0.23999053 -0.23999053 -0.23998878] 0.094
0.003 0.001 100.0 E= 1.0 [-0.24154617 -0.24154617 -0.24154443] 0.083
0.01 0.01 100.0 E= 1.0 [-0.24970252 -0.24970252 -0.24970083] 0.32
0.01 0.003 100.0 E= 1.0 [-0.25508271 -0.25508271 -0.25508101] 0.28
0.01 0.001 100.0 E= 1.0 [-0.2566442 -0.2566442 -0.2566425] 0.27
0.1 0.1 10000.0 E= 0.999878 [-0.25933317 -0.25933317 -0.25933316] 3.6
0.1 0.03 10000.0 E= 0.999954 [-0.26934915 -0.26934915 -0.26934914] 3.1
0.1 0.01 10000.0 E= 1.000008 [-0.27346249 -0.27346249 -0.27346248] 3
0.1 0.003 10000.0 E= 0.999977 [-0.27505707 -0.27505707 -0.27505706] 2.9
0.1 0.001 10000.0 E= 0.999947 [-0.2755282  -0.2755282  -0.27552819] 2.9
0.03 0.03 100.0 E= 1.0 [-0.27954983 -0.27954983 -0.27954824] 0.99
0.03 0.01 100.0 E= 1.000001 [-0.29435471 -0.29435471 -0.29435312] 0.87
0.03 0.003 100.0 E= 1.000001 [-0.2997966 -0.2997966 -0.299795 ] 0.83
0.03 0.001 100.0 E= 1.0 [-0.30137718 -0.30137718 -0.30137558] 0.82
0.1 0.1 100.0 E= 0.999999 [-0.40110288 -0.40110288 -0.40110153] 3.6
0.1 0.03 100.0 E= 0.999999 [-0.44588786 -0.44588786 -0.44588648] 3.1
0.1 0.01 100.0 E= 1.0 [-0.46135987 -0.46135987 -0.46135848] 3
0.1 0.003 100.0 E= 1.0 [-0.46709528 -0.46709528 -0.46709389] 2.9
0.1 0.001 100.0 E= 1.0 [-0.46876574 -0.46876574 -0.46876435] 2.9
0.01 0.001 10000.0 E= 1.0 [0.02721287 0.02721287 0.02721289] 0.27
0.01 0.003 10000.0 E= 1.000046 [0.02742813 0.02742813 0.02742815] 0.28
0.01 0.01 10000.0 E= 0.999939 [0.02814849 0.02814849 0.0281485 ] 0.32
0.01 0.03 10000.0 E= 0.999924 [0.02993757 0.02993757 0.02993759] 0.42
0.01 0.1 10000.0 E= 1.000069 [0.03354004 0.03354004 0.03354006] 0.79
0.003 0.001 10000.0 E= 0.999977 [0.05124724 0.05124724 0.05124726] 0.083
0.003 0.003 10000.0 E= 1.000053 [0.05144325 0.05144325 0.05144326] 0.094
0.003 0.01 10000.0 E= 0.999977 [0.05209765 0.05209765 0.05209766] 0.13
0.003 0.03 10000.0 E= 1.000114 [0.05371006 0.05371006 0.05371007] 0.23
0.003 0.1 10000.0 E= 1.000114 [0.0568117  0.0568117  0.05681171] 0.59
0.001 0.001 10000.0 E= 0.999969 [0.05810915 0.05810915 0.05810917] 0.031
0.001 0.003 10000.0 E= 1.000046 [0.05829971 0.05829971 0.05829972] 0.041
0.001 0.01 10000.0 E= 1.000015 [0.05893544 0.05893544 0.05893546] 0.076
0.001 0.03 10000.0 E= 1.000015 [0.06049783 0.06049783 0.06049785] 0.18
0.001 0.1 10000.0 E= 1.000076 [0.06345748 0.06345748 0.06345749] 0.53
````

### TOOL CALL Bash  2027-01-01T12:03:59

````
command:
cd /WORK/PC-9017952; head -5 notes_literature.md | cut -c1-600; cat > out/src/search_B.py <<'E'
# Search small-integer C=B^{-1} with |c1.z|,|c2.z|<|c3.z| on the ten zeros and good conditioning of degree 4k-1 forms at the 10k^2 points.
import numpy as np, itertools, sys
from math import factorial
k=int(sys.argv[1]); rng=np.random.default_rng(1)
Z=np.array([(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)])
n=4*k-1
E=[t for t in itertools.product(range(n+1),repeat=3) if sum(t)==n]
w=np.array([np.sqrt(factorial(n)/np.prod([factorial(a) for a in t])) for t in E]); E=np.array(E)
def score(C):
    Y=Z@C.T; c=Y[:,2]
    if np.any(c==0): return 0
    a,b=Y[:,0]/c,Y[:,1]/c
    if max(abs(a).max(),abs(b).max())>=0.9999: return 0
    pts=[]
    for u,v in zip(a,b):
        s=[np.cos((np.arccos(u)+2*np.pi*j)/k) for j in range(k)]; t=[np.cos((np.arccos(v)+2*np.pi*j)/k) for j in range(k)]
        pts+=[(x,y,1) for x in s for y in t]
    p=np.array(pts); p/=np.linalg.norm(p,axis=1)[:,None]
    A=np.prod(p[:,None,:]**E[None],axis=2)*w
    return np.linalg.svd(A,compute_uv=False)[-1]/np.sqrt(len(pts))
C0=np.array([[1,0,0],[0,1,0],[2,4,8]]); print("simple",score(C0))
best=[]
for _ in range(40000):
    C=rng.integers(-4,5,(3,3))
    if abs(np.linalg.det(C))<.5: continue
    s=score(C)
    if s>0: best.append((s,C.tolist()))
best.sort(key=lambda t:-t[0]); print(len(best)); [print(b) for b in best[:4]]
E
for k in 1 2 3; do OMP_NUM_THREADS=1 python3 -I out/src/search_B.py $k; done

description:
Search well-conditioned admissible linear maps
````

### TOOL RESULT  2027-01-01T12:04:01

````
[setup line removed]
Closest earlier result: D. Keren, J. Phys. A 2026 (doi 10.1088/1751-8121/aec8d7, arXiv 2608.07047), Conjecture 1 and Proposition 1: poses the bound, proves it for d=2 quartics at K=3, and names the non-SOS case as the obstruction without giving a counterexample. Next: Zhou-Keren 2610.07775, Lemma III.1 (bound under sum-of-squares hypotheses).

- Papers: about 12 web searches (bootstrap, Weyl algebra, pseudo-moments, gradient ideal). No counterexample to the momentum bound, no proof without SOS.
- Citing papers: 2608.07047 is cited by 2610.07775, 2610.03362 (listed twice) and 2612.25631 (Feynman integrals, title only). INSPIRE shows no other bootstrap paper by Keren or by Zhou.
simple 0.0002053808868430851
0
simple 1.8955212934213677e-06
0
simple 3.524014559091964e-08
0
````

### TOOL CALL Bash  2027-01-01T12:04:06

````
command:
cd /WORK/PC-9017952; sed -n 5,30p notes_literature.md | cut -c1-700; sed -i 's/C=rng.integers(-4,5,(3,3))/C=np.vstack([rng.integers(-4,5,(2,3)),rng.integers(-12,13,(1,3))])/; s/range(40000)/range(60000)/' out/src/search_B.py
for k in 1 2 3; do OMP_NUM_THREADS=1 python3 -I out/src/search_B.py $k & done; wait

description:
Read rest of prior report and rerun the search
````

### TOOL RESULT  2027-01-01T12:04:08

````
- Citing papers: 2608.07047 is cited by 2610.07775, 2610.03362 (listed twice) and 2612.25631 (Feynman integrals, title only). INSPIRE shows no other bootstrap paper by Keren or by Zhou.
- Public issues: none names PC-9017952, 2608.07047, 2610.07775 or 2610.03362. The thread of proposal 17952 has only the automatic intake message (read 2027-01-01).
- Theses: three thesis queries plus one web search. Two theses converted to text and searched by keyword (Hulsey 2024, "Positivstellensaetze for the Weyl algebra", Leipzig). Nothing on this. NOT READ: Harvard thesis "The Discrete Bootstrap for Quantum Thermodynamics" (the download returned a 7 kB stub). Titles only for "Supersymmetric quantum mechanics, from the path integral to the bootstrap" (2024) and "Bootstrap method in theoretical physics" (2023).
- GitHub: the code_search.md hits look unrelated by repository and file name, and none was opened. Repository searches gave only the two Xue repositories. JuryBu/swarm_math (718 folders of AI answers to recent arXiv questions) was checked by folder name and README: it answers Keren 2610.12490 (trace-positive polynomials, folder 436), not this conjecture. WATCH IT: it works through Keren's open questions.
- Zenodo and personal pages: ten API queries. The quoted ones returned 0 and the unquoted ones were mostly noise, so this search is weak. OpenAlex and a title query gave two records by J. Xue (2026-11-23). No personal page found.

## Target 1 (main): k=1, K=2, quartic V in d=4
Abstract statement: there is a coercive quartic V in 4 variables, with leading form positive definite but not a sum of squares, and functionals on
Weyl-algebra elements of degree <= 4, nonnegative on squares, with L([H,O])=0 for deg O<=2 and L(H)=E, for which L(p_j^2) is unbounded.

Opened:
- 2608.07047, cache lines 449-598, 600-671, 672-806.
  - Prop. 1 gives L(p_j^2) <= 2(E-V*) when V-V* is SOS. After the proof: "The obstruction to proving Conjecture 1 as stated is thus the same gap the
    conjecture would close." So the failure mechanism is hinted at, not shown.
  - Table 1 has a K=2, d=5 Horn-ring violation (-0.968). It concerns a position witness, not an unbounded momentum moment.
  - At deg V=2K: "no bound of this form can survive", with Ye Zhou's example q^(2r), k>=2. Those k are outside the admissible range (only k=1 is inside).
    For that V the k=1 bound holds, because V is a square. So the example does not give target 1.
- Published version (IOP page, second part, read through a page-summary tool). Conjecture 1 there has the explicit hypothesis deg V>=4 and K >= (1/2) deg V, with
  k <= K-(1/2)deg V+1. Hence K=2, D=4, k=1 is inside the stated conjecture. This answers the "degenerate corner" risk. It also cites the SOS result of Zhou-Keren.
  Check the wording on the page before quoting it.
- 2610.07775, lines 323-406, 895-912, 1013-1030. Lemma III.1: L(p_j^(2n)) <= D_j^n (n!)^2 for n<=K-r+1 under (III.1)-(III.3). Theorem IV.2 uses the Robinson
  sextic for nonphysical POSITION moments at each K>=3. No diverging momentum moment inside the budget.
- 2610.03362, lines 69-93, 632-700. The TOP-degree momentum moments are free at every level. They lie outside the budget 2k-2<=2K-D, so this is not the target.
- 1203.3777 (Navascues et al., the bosonic SDP "paradox"), lines 225-327. Without eigenstate rows the hierarchy stops improving at the first step (Lemma 2). Example: 1D double well.
  Nothing on non-SOS potentials in several variables or on momentum moments. Worth citing as background.
- Xue, Zenodo 24453868, "Nonattainment and Sharp Moment Blow-Up in a Truncated Matrix Bootstrap" (abstract, introduction). The minimum feasible EIGHTH moment grows as C/delta near the
simple 0.0002053808868430851
551
(np.float64(0.004841711443464805), [[-2, 0, 0], [0, 0, 2], [-3, -6, 0]])
(np.float64(0.0033774001775340096), [[-1, -1, 3], [4, 1, 0], [6, 11, 1]])
(np.float64(0.0033073286073129703), [[3, 0, 0], [0, 0, -3], [6, 10, 0]])
(np.float64(0.0029696246947651704), [
[... 949 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:04:11

````
command:
cd /WORK/PC-9017952; sed -n 31,120p notes_literature.md | cut -c1-1100

description:
Read the remainder of the prior-work report
````

### TOOL RESULT  2027-01-01T12:04:11

````
end of the radius interval in a planar two-matrix model. Different object: a minimum, not a supremum, and not a fixed polynomial Schroedinger operator. Cite it, since the title sounds close.

Still new: the explicit potential, the proof that it is admissible, the diverging feasible family, and so the negative answer to the first half of Conjecture 1.
Ingredients that are known: the Choi-Lam form, the SOS gap, coherent-state lifting of classical functionals. Say so in the report.

## Target 2: for every k an H with C(H,E,k) infinite
Abstract statement: for each k there are a form F and a functional, strictly positive on squares of degree <= K=k-1+deg(F)/2, that kills the Jacobian ideal of F up to
degree 2K and extends to lower-order perturbations of the eigenstate rows with L(p_1^(2k)) unbounded.
Searched: gradient ideal, Robinson form, Chebyshev composition, truncated moment problem. Found by title and snippet only (not opened): Nie-Demmel-Sturmfels
math/0411342 (a nonnegative f is SOS modulo its gradient ideal if that ideal is radical). That may restrict route B, so read it before using the Jacobian-ideal step.
No source states the target. All of it would be new. It is still open in the plan as well.

## Target 3: positive statement under an SOS hypothesis
Abstract statement: if V-v and the derivative combinations are SOS, all momentum moments inside the budget are bounded.
KNOWN: Zhou-Keren Lemma III.1, in the same range n<=K-r+1, and Keren Prop. 1 for d=2. Only weaker hypotheses would be new. Cite it, do not claim it.

## Advice
Target 1 is worth the work and should be finished first. Target 2 is worth it afterwards, as it removes the objection about k=1. Drop target 3.
Repeat the issue, GitHub (JuryBu/swarm_math) and arXiv checks just before release, because the question is recent and active.
````

## ASSISTANT  2027-01-01T12:04:37

The prior-work report says clear, and names exactly this "every k" statement as new and open. Now the full k=2 numerical construction, which is the hard test of the new proof.

### TOOL CALL Bash  2027-01-01T12:05:08

````
command:
cd /WORK/PC-9017952; cat > out/src/numeric_k2.py <<'E'
# Floating-point test of the main theorem at k=2: d=3, D=12, K=7, full 1716-dimensional moment matrix (Weyl-ordered basis).
# L = sum_m s_m N_m, s_m = lam^(m^2), N_m = (point evaluations at the 40 zeros) x (Gaussian in p) + corrections that solve all rows.
import numpy as np, itertools, sys, time
from fractions import Fraction as Fr
from math import factorial, comb
k=2; D=6*k; K=4*k-1; e=4*k
eps=Fr(sys.argv[1]); lam=Fr(sys.argv[2]); E=Fr(sys.argv[3]); ce=Fr(sys.argv[4]) if len(sys.argv)>4 else Fr(1)
def mul(A,B):
    o={}
    for a,x in A.items():
        for b,y in B.items():
            q=tuple(i+j for i,j in zip(a,b)); o[q]=o.get(q,0)+x*y
    return {a:x for a,x in o.items() if x}
def add(*L):
    o={}
    for c,A in L:
        for a,x in A.items(): o[a]=o.get(a,0)+c*x
    return {a:x for a,x in o.items() if x}
def pw(A,n):
    r={(0,)*len(next(iter(A))):Fr(1)}
    for _ in range(n): r=mul(r,A)
    return r
X=[{tuple(int(i==j) for i in range(3)):Fr(1)} for j in range(3)]
Ta=add((2,mul(X[0],X[0])),(-1,mul(X[2],X[2]))); Tb=add((2,mul(X[1],X[1])),(-1,mul(X[2],X[2]))); Tc=mul(X[2],X[2])
ph=[add((Fr(1,2),Ta)),add((Fr(1,6),Tc),(Fr(-1,4),Ta)),add((Fr(1,2),Tb))]
def R(a,b,c):
    a2,b2,c2=[mul(t,t) for t in (a,b,c)]
    S=lambda u,v,w: mul(u,mul(add((1,u),(-1,v)),add((1,u),(-1,w))))
    return add((1,S(a2,b2,c2)),(1,S(b2,a2,c2)),(1,S(c2,a2,b2)))
sc=Fr(6)**6
F0=add((sc,R(*ph)))
r2=add(*[(1,mul(x,x)) for x in X])
F=add((1,F0),(eps,pw(r2,3*k)))
P=mul(mul(ph[0],ph[1]),add((1,mul(ph[0],ph[0])),(-1,mul(ph[1],ph[1]))))
Ve=add((ce*6**4,P))
lift=lambda A:{a+(0,0,0):x for a,x in A.items()}
V=add((1,lift(F)),(1,lift(Ve)))
kin={(0,0,0)+tuple(2*int(i==j) for i in range(3)):Fr(1,2) for j in range(3)}
H=add((1,V),(1,kin))
def ff(n,j):
    r=1
    for i in range(j): r*=n-i
    return r
def moyal(A,B):  # returns (even part: real, odd part: coefficient of i)
    re,im={},{}
    for a,x in A.items():
        for b,y in B.items():
            for t in itertools.product(*[range(min(a[j],b[j+3])+1) for j in range(3)],*[range(min(a[j+3],b[j])+1) for j in range(3)]):
                n=sum(t); u,v=t[:3],t[3:]
                c=x*y*Fr((-1)**sum(v),2**n)
                for j in range(3): c*=Fr(ff(a[j],u[j])*ff(b[j+3],u[j])*ff(a[j+3],v[j])*ff(b[j],v[j]),factorial(u[j])*factorial(v[j]))
                q=tuple(a[j]+b[j]-u[j]-v[j] for j in range(3))+tuple(a[j+3]+b[j+3]-u[j]-v[j] for j in range(3))
                s=[1,1,-1,-1][n%4]; o=re if n%2==0 else im
                o[q]=o.get(q,0)+s*c
    return re,im
def urow(O1,O2):  # i[H,O2] + (HO1+O1H)/2 - E O1, as a real symbol
    u={}
    if O2: u=add((-2,moyal(H,O2)[1]))
    if O1: u=add((1,u),(1,moyal(H,O1)[0]),(-E,O1))
    return u
def mono(x,y): return {tuple(x)+tuple(y):Fr(1)}
def ex(n): return [t for t in itertools.product(range(n+1),repeat=3) if sum(t)==n]
t={(1,0,0,1,0,0):Fr(1),(0,1,0,0,1,0):Fr(1),(0,0,1,0,0,1):Fr(1)}
t0=time.time()
rows={8:[],10:[],12:[],14:[]}
rows[8].append(urow({(0,)*6:Fr(D)},t))
for a in ex(2): g=mono(a,(0,0,0)); rows[10].append(urow(add((D,g)),mul(g,t)))
for a in ex(1):
    for b in ex(1): rows[12].append(urow(None,mono(a,b)))
for (i,j) in ((3,1),(1,3)):
    for a in ex(i):
        for b in ex(j): rows[14].append(urow(None,mono(a,b)))
for b in ex(2): rows[14].append(urow(mono((0,0,0),b),None))
deg=lambda u:max(sum(a) for a in u)
for M in rows: assert all(deg(u)==M for u in rows[M]),(M,[deg(u) for u in rows[M]])
print("rows",{M:len(r) for M,r in rows.items()},"top degrees as predicted, %.0fs"%(time.time()-t0),flush=True)
# zeros
Z=[(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
pts=[]
for x,y,z in Z:
    c=3*x+6*y; A,B=2*x/c,2*z/c
    for s in (1,-1):
        for q in (1,-1): pts.append((s*np.sqrt((1+A)/2),q*np.sqrt((1+B)/2),1.0))
pts=np.array(pts); pts/=np.linalg.norm(pts,axis=1)[:,None]
def gm(b): return float(np.prod([factorial(n)/(2**(n//2)*factorial(n//2)) for n in b])) if all(n%2==0 for n in b) else 0.0
ell={}   # scaled moments by total degree
wgt={}
ex6=lambda n:[a+b for i in range(n+1) for a in ex(i) for b in ex(n-i)]
for m in range(0,K+1):
    for a in ex6(2*m):
        if sum(a[3:])%2: continue
        g=gm(a[3:])*float(3.0**(-sum(a[3:])/2)) if True else 0
        ell[a]=float(np.mean(np.prod(pts**np.array(a[:3]),axis=1)))*g
        wgt[a]=np.prod([np.sqrt(gm((2*n,))) for n in a])*3.0**(-m)
ls=float(np.log(float(lam)))
S=lambda m:lam**(m*m)
maxc=0
for it in range(3):
  for M in (8,10,12,14):
    idx=[a for a in ex6(M) if a in ell]; pos={a:i for i,a in enumerate(idx)}
    A=np.zeros((len(rows[M]),len(idx))); rhs=np.zeros(len(rows[M]))
    for r,u in enumerate(rows[M]):
        res=Fr(0)
        for a,x in u.items():
            if a in ell: res+=x*Fr(ell[a])*S(sum(a)//2)
            if a in pos: A[r,pos[a]]=float(x)
        rhs[r]=-float(res/S(M//2))
    W=np.array([wgt[a] for a in idx]); sol=np.linalg.lstsq(A*W,rhs,rcond=None)[0]
    sv=np.linalg.svd(A*W,compute_uv=False)
    print("it",it,"M",M,"rel residual before %.2e"%np.abs(rhs).max(),"correction %.2e"%np.abs(sol).max(),"rank",(sv>1e-9*sv[0]).sum(),"of",len(rhs),"sv ratio %.1e"%(sv[-1]/sv[0]),flush=True)
    for a,i in pos.items(): ell[a]=Fr(ell[a])+Fr(float(sol[i]*W[i]))
fl={a:float(x) for a,x in ell.items()}
# moment matrices
n1=2*K+1; tab=np.zeros((n1,)*6)
for a,x in fl.items(): tab[a]=x
def coef(a,b,c,dd,n): # (q^a p^b)*(q^c p^d), contraction order n, without i^n
    s=0.0
    for u in range(n+1):
        v=n-u
        if u<=min(a,dd) and v<=min(b,c): s+=(-1)**v*ff(a,u)*ff(dd,u)*ff(b,v)*ff(c,v)/factorial(u)/factorial(v)
    return s/2**n
ct=np.zeros((K+1,)*5)
for a in range(K+1):
    for b in range(K+1-a):
        for c in range(K+1):
            for dd in range(K+1-c):
                for n in range(K+1): ct[a,b,c,dd,n]=coef(a,b,c,dd,n)
out=[]
for par in (0,1):
    B=np.array([a for m in range(par,K+1,2) for a in ex6(m)]); N=len(B); dg=B.sum(1); yb=B[:,3:].sum(1)
    M=np.zeros((N,N))
    I,J=np.meshgrid(np.arange(N),np.arange(N),indexing='ij')
    for n in itertools.product(range(K+1),repeat=3):
        nt=sum(n)
        if nt>K: continue
        c=np.ones((N,N))
        for j in range(3): c*=ct[B[I,j],B[I,j+3],B[J,j],B[J,j+3],n[j]]
        ok=c!=0
        if not ok.any(): continue
        ii,jj=I[ok],J[ok]; q=B[ii]+B[jj]; q[:,:3]-=n; q[:,3:]-=n
        val=tab[tuple(q.T)]; yy=yb[jj]-yb[ii]+nt   # basis i^{|b|} x^a y^b
        ph_=np.where(yy%4==0,1,np.where(yy%4==2,-1,0))
        sexp=(-(dg[ii]-dg[jj])**2/4-nt*(dg[ii]+dg[jj])/2*2/2+nt*nt-0*nt)*ls
        # exponent: ((|a|+|b|)/2-n)^2-(|a|^2+|b|^2)/2
        sexp=(((dg[ii]+dg[jj])/2-nt)**2-(dg[ii]**2+dg[jj]**2)/2)*ls
        M[ii,jj]+=c[ok]*val*ph_*np.exp(sexp)
    asym=np.abs(M-M.T).max(); Dg=1/np.sqrt(np.diag(M)); Mn=Dg[:,None]*M*Dg
    w=np.linalg.eigvalsh((Mn+Mn.T)/2); print("parity",par,"size",N,"asym %.1e"%asym,"min diag>0",np.diag(M).min()>0,"eig min",w[:3],"max %.2f"%w[-1],flush=True)
P2=[fl[(0,0,0)+tuple(2*int(i==j) for i in range(3))]*float(lam) for j in range(3)]
print("L(p_j^2)=",P2,"L(H)-E=",float(sum(x*Fr(ell[a])*S(sum(a)//2) for a,x in H.items() if a in ell)-E), "normalised L(1)=",fl[(0,)*6])
E
(OMP_NUM_THREADS=8 timeout 1500 /PYTHON/bin/python3 -I out/src/numeric_k2.py 1/1000000000000 1000000 1 > runs/k2_a.log 2>&1; cat runs/k2_a.log | tail -25)

description:
Run the full k=2 numerical test

timeout:
600000
````

### TOOL RESULT  2027-01-01T12:05:17

````
rows {8: 1, 10: 6, 12: 9, 14: 66} top degrees as predicted, 0s
it 0 M 8 rel residual before 8.85e-15 correction 2.38e-19 rank 1 of 1 sv ratio 1.0e+00
it 0 M 10 rel residual before 2.03e-15 correction 9.49e-20 rank 6 of 6 sv ratio 6.7e-02
it 0 M 12 rel residual before 6.25e-12 correction 1.51e-19 rank 9 of 9 sv ratio 1.7e-02
it 0 M 14 rel residual before 6.25e-12 correction 1.45e-19 rank 66 of 66 sv ratio 1.3e-04
it 1 M 8 rel residual before 1.30e-31 correction 3.50e-36 rank 1 of 1 sv ratio 1.0e+00
it 1 M 10 rel residual before 9.89e-31 correction 2.10e-35 rank 6 of 6 sv ratio 6.7e-02
it 1 M 12 rel residual before 3.46e-27 correction 3.84e-35 rank 9 of 9 sv ratio 1.7e-02
it 1 M 14 rel residual before 6.76e-26 correction 4.86e-34 rank 66 of 66 sv ratio 1.3e-04
it 2 M 8 rel residual before 2.57e-47 correction 6.91e-52 rank 1 of 1 sv ratio 1.0e+00
it 2 M 10 rel residual before 4.74e-46 correction 5.05e-51 rank 6 of 6 sv ratio 6.7e-02
it 2 M 12 rel residual before 3.68e-43 correction 1.52e-50 rank 9 of 9 sv ratio 1.7e-02
it 2 M 14 rel residual before 8.08e-40 correction 1.01e-47 rank 66 of 66 sv ratio 1.3e-04
parity 0 size 610 asym 0.0e+00 min diag>0 True eig min [1.20333860e-06 1.88205254e-06 2.73007237e-04] max 19.95
parity 1 size 1106 asym 0.0e+00 min diag>0 True eig min [1.04662133e-06 1.16210699e-06 1.20333252e-06] max 22.49
L(p_j^2)= [333333.3333333333, 333333.3333333333, 333333.3333333333] L(H)-E= -2.4966149006480555e+157 normalised L(1)= 1.0
````

### TOOL CALL Bash  2027-01-01T12:05:31

````
command:
cd /WORK/PC-9017952; cat >> notes.md <<'E'
12:2x UTC: k=1,d=3 explicit V=R+|q|^6/100+xy(x^2-y^2) works in float (out/src/explore_k1_d3.py). k=2 FULL numeric test (out/src/numeric_k2.py, runs/k2_a.log) works:
82 rows solved, 1716x1716 matrix min eig 1e-6 (unit diagonal), eps=1e-12. Use C: a=2x,b=2z,c=3x+6y i.e. phi=(Ta/2, z^k/6-Ta/4, Tb/2). Prior report: CLEAR.
E
/PYTHON/bin/python3 - <<'E'
p='out/src/numeric_k2.py'; s=open(p).read()
s=s.replace("for it in range(3):","NIT=22\nPI={}\nfor it in range(NIT):")
a=s.index("    W=np.array([wgt[a] for a in idx]); sol="); b=s.index("    for a,i in pos.items(): ell[a]=")
s=s[:a]+'''    W=np.array([wgt[a] for a in idx])
    if M not in PI:
        sv=np.linalg.svd(A*W,compute_uv=False); PI[M]=np.linalg.pinv(A*W)
        print("M",M,"rank",(sv>1e-9*sv[0]).sum(),"of",len(rhs),"sv ratio %.1e"%(sv[-1]/sv[0]),"rel residual before correction %.2e"%np.abs(rhs).max())
    sol=PI[M]@rhs
    if it==NIT-1: print("last iteration M",M,"absolute residual before it %.2e"%float(abs(Fr(float(np.abs(rhs).max()))*S(M//2))),flush=True)
'''+s[b:]
open(p,'w').write(s)
E
for a in "1/1000000000000 1000000 1" "1/100000000 1000000 1" "1/10000000 1000000 1" "1/1000000 1000000 1" "1/1000000000000 1000000000 -7"; do n=$(echo $a|tr '/ ' '__'); (OMP_NUM_THREADS=2 timeout 1500 /PYTHON/bin/python3 -I out/src/numeric_k2.py $a > runs/k2_$n.log 2>&1)& done; wait; for f in runs/k2_1_*.log; do echo "== $f"; grep -v "^M" $f | cut -c1-170; done; date -u

description:
Rerun k=2 test with refinement for several parameters

timeout:
600000
````

### TOOL RESULT  2027-01-01T12:05:41

````
[1]   Done                    ( OMP_NUM_THREADS=2 timeout 1500 /PYTHON/bin/python3 -I out/src/numeric_k2.py $a > runs/k2_$n.log 2>&1 )
[2]   Done                    ( OMP_NUM_THREADS=2 timeout 1500 /PYTHON/bin/python3 -I out/src/numeric_k2.py $a > runs/k2_$n.log 2>&1 )
[4]-  Done                    ( OMP_NUM_THREADS=2 timeout 1500 /PYTHON/bin/python3 -I out/src/numeric_k2.py $a > runs/k2_$n.log 2>&1 )
[5]+  Done                    ( OMP_NUM_THREADS=2 timeout 1500 /PYTHON/bin/python3 -I out/src/numeric_k2.py $a > runs/k2_$n.log 2>&1 )
[3]+  Done                    ( OMP_NUM_THREADS=2 timeout 1500 /PYTHON/bin/python3 -I out/src/numeric_k2.py $a > runs/k2_$n.log 2>&1 )
== runs/k2_1_1000000000000_1000000000_-7.log
rows {8: 1, 10: 6, 12: 9, 14: 66} top degrees as predicted, 0s
last iteration M 8 absolute residual before it 1.82e-176
last iteration M 10 absolute residual before it 3.42e-94
last iteration M 12 absolute residual before it 4.73e+08
last iteration M 14 absolute residual before it 3.67e+136
parity 0 size 610 asym 0.0e+00 min diag>0 True eig min [1.20333859e-06 1.88205254e-06 2.73007237e-04] max 19.95
parity 1 size 1106 asym 0.0e+00 min diag>0 True eig min [1.04662133e-06 1.16210699e-06 1.20333252e-06] max 22.49
L(p_j^2)= [333333333.3333333, 333333333.3333333, 333333333.3333333] L(H)-E= -38050081.913154095 normalised L(1)= 1.0
== runs/k2_1_1000000000000_1000000_1.log
rows {8: 1, 10: 6, 12: 9, 14: 66} top degrees as predicted, 0s
last iteration M 8 absolute residual before it 1.66e-224
last iteration M 10 absolute residual before it 2.37e-169
last iteration M 12 absolute residual before it 1.54e-100
last iteration M 14 absolute residual before it 3.32e-11
parity 0 size 610 asym 0.0e+00 min diag>0 True eig min [1.20333859e-06 1.88205254e-06 2.73007237e-04] max 19.95
parity 1 size 1106 asym 0.0e+00 min diag>0 True eig min [1.04662133e-06 1.16210699e-06 1.20333252e-06] max 22.49
L(p_j^2)= [333333.3333333333, 333333.3333333333, 333333.3333333333] L(H)-E= -3.1290081610051384e-102 normalised L(1)= 1.0
== runs/k2_1_100000000_1000000_1.log
rows {8: 1, 10: 6, 12: 9, 14: 66} top degrees as predicted, 0s
last iteration M 8 absolute residual before it 1.66e-224
last iteration M 10 absolute residual before it 2.37e-169
last iteration M 12 absolute residual before it 1.08e-99
last iteration M 14 absolute residual before it 1.30e+00
parity 0 size 610 asym 0.0e+00 min diag>0 True eig min [1.20331510e-06 1.88203558e-06 2.73007238e-04] max 19.95
parity 1 size 1106 asym 0.0e+00 min diag>0 True eig min [1.04667681e-06 1.16211250e-06 1.20329971e-06] max 22.49
L(p_j^2)= [333333.3333333333, 333333.3333333333, 333333.3333333333] L(H)-E= 1.158227957765691e-100 normalised L(1)= 1.0
== runs/k2_1_10000000_1000000_1.log
rows {8: 1, 10: 6, 12: 9, 14: 66} top degrees as predicted, 0s
last iteration M 8 absolute residual before it 1.66e-224
last iteration M 10 absolute residual before it 2.37e-169
last iteration M 12 absolute residual before it 1.50e-99
last iteration M 14 absolute residual before it 4.34e-04
parity 0 size 610 asym 0.0e+00 min diag>0 True eig min [1.20310366e-06 1.88188297e-06 2.73007249e-04] max 19.95
parity 1 size 1106 asym 0.0e+00 min diag>0 True eig min [1.04717619e-06 1.16216159e-06 1.20300438e-06] max 22.49
L(p_j^2)= [333333.3333333333, 333333.3333333333, 333333.3333333333] L(H)-E= 3.696989847296341e-101 normalised L(1)= 1.0
== runs/k2_1_1000000_1000000_1.log
rows {8: 1, 10: 6, 12: 9, 14: 66} top degrees as predicted, 0s
last iteration M 8 absolute residual before it 1.66e-224
last iteration M 10 absolute residual before it 2.37e-169
last iteration M 12 absolute residual before it 7.44e-100
last iteration M 14 absolute residual before it 2.37e-01
parity 0 size 610 asym 0.0e+00 min diag>0 True eig min [1.20098920e-06 1.88035687e-06 2.73007353e-04] max 19.95
parity 1 size 1106 asym 0.0e+00 min diag>0 True eig min [1.05216678e-06 1.16260060e-06 1.20005072e-06] max 2
[... 154 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:07:10

````
command:
cd /WORK/PC-9017952; cat >> notes.md <<'E'
Simplification: v-type leading degree >=6k-1, h-type <=6k-2, never mix. So P only needs to vanish at zeros (no condition P*l notin span dR). Use phi=(3Ta, z^k-(3/2)Ta, 3Tb)
(same as numeric_k2 scaling 6^6,6^4). alpha = 2 z1/(3(z1+2z2)), beta=2 z3/(3(z1+2z2)), |.|<=2/3.
Deliverable plan: verify.py claims 1 main thm ingredients k=1..4 (mod p ranks), 2 leading symbols exact k=1,2, 3 quartic d=4 all T (proof constants+exact samples), 4 exact sextic d=3 k=1 samples.
E
cat > out/src/find_primes.py <<'E'
# For k find a prime p for which T_k(s)=a splits into k distinct linear factors mod p for all needed a.
from fractions import Fraction as Fr
Z=[(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
al={Fr(2*z[i],3*(z[0]+2*z[1])) for z in Z for i in (0,2)}
print(sorted(al))
def T(k,s,p):
    a,b=1,s
    for _ in range(k-1): a,b=b,(2*s*b-a)%p
    return b if k else 1
def isp(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
from collections import Counter
for k in (1,2,3,4,5):
    p=5
    while True:
        p+=2
        if not isp(p) or p%3==0: continue
        A=[a.numerator*pow(a.denominator,-1,p)%p for a in al]
        if len(set(A))<len(A): continue
        if k%2==0 and any(pow((1+a)*pow(2,-1,p),(p-1)//2,p)==p-1 for a in A): continue
        c=Counter(T(k,s,p) for s in range(p))
        if all(c[a]==k for a in A): print(k,p,flush=True); break
        if p>400000: print(k,"none"); break
E
timeout 900 python3 -I out/src/find_primes.py

description:
Record notes and find splitting primes

timeout:
900000
````

### TOOL RESULT  2027-01-01T12:07:43

````
[Fraction(-2, 3), Fraction(-1, 3), Fraction(-2, 9), Fraction(0, 1), Fraction(2, 9), Fraction(1, 3), Fraction(2, 3)]
1 7
2 479
3 3529
4 5569
5 41519
````

### TOOL CALL Bash  2027-01-01T12:09:09

````
command:
cd /WORK/PC-9017952; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: momentum moments in the truncated eigenstate bootstrap are not bounded by the degree budget.
Standard library only, exact arithmetic (integers, fractions, residues modulo a prime). Run: python3 -I verify.py
Operators are handled through real Weyl symbols and the Moyal product. Nothing here uses floating point for a decision."""
from fractions import Fraction as Fr
from itertools import product
from math import factorial, comb
import sys, time
T0 = time.time()
ok_all = {}
def report(n, ok, text):
    ok_all[n] = bool(ok)
    print(("CLAIM %d: " % n if isinstance(n, int) else n + ": ") + ("PASS" if ok else "FAIL") + "  " + text, flush=True)
def info(s): print("   " + s, flush=True)

# ---------- polynomials: dict exponent tuple -> Fraction ----------
def mul(A, B):
    o = {}
    for a, x in A.items():
        for b, y in B.items():
            q = tuple(i + j for i, j in zip(a, b)); o[q] = o.get(q, 0) + x * y
    return {a: x for a, x in o.items() if x}
def add(*L):
    o = {}
    for c, A in L:
        for a, x in A.items(): o[a] = o.get(a, 0) + c * x
    return {a: x for a, x in o.items() if x}
def pw(A, n):
    r = {(0,) * len(next(iter(A))): Fr(1)}
    for _ in range(n): r = mul(r, A)
    return r
def dif(A, j, times=1):
    for _ in range(times):
        o = {}
        for a, x in A.items():
            if a[j]:
                b = list(a); b[j] -= 1; o[tuple(b)] = o.get(tuple(b), 0) + x * a[j]
        A = o
    return A
def deg(A): return max((sum(a) for a in A), default=-1)
def part(A, n): return {a: x for a, x in A.items() if sum(a) == n}
def unit(n, j): return tuple(int(i == j) for i in range(n))
def exps(d, n):
    if d == 1: return [(n,)]
    return [(i,) + r for i in range(n, -1, -1) for r in exps(d - 1, n - i)]
def ff(n, j):
    r = 1
    for i in range(j): r *= n - i
    return r
def rank_mod(rows, p):
    rows = [[x % p for x in r] for r in rows]; rk = 0; nc = len(rows[0])
    for c in range(nc):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = pow(rows[rk][c], -1, p); R = [x * iv % p for x in rows[rk]]; rows[rk] = R
        for i in range(rk + 1, len(rows)):
            f = rows[i][c]
            if f: rows[i] = [(x - f * y) % p for x, y in zip(rows[i], R)]
        rk += 1
        if rk == len(rows): break
    return rk
def modp(x, p): x = Fr(x); return x.numerator * pow(x.denominator, -1, p) % p
def poly_rank_mod(polys, p):
    keys = sorted({a for A in polys for a in A})
    return rank_mod([[modp(A.get(a, 0), p) for a in keys] for A in polys], p)
def pd_exact(M):
    """Exact Gaussian elimination. True exactly when the symmetric rational matrix is positive definite."""
    M = [r[:] for r in M]; n = len(M)
    for i in range(n):
        for j in range(i):
            if M[i][j] != M[j][i]: return False
    for k in range(n):
        if M[k][k] <= 0: return False
        nz = [j for j in range(k + 1, n) if M[k][j] != 0]
        for i in nz:
            f = M[i][k] / M[k][k]
            for j in nz: M[i][j] -= f * M[k][j]
    return True

# ---------- Moyal product of real symbols in (q_1..q_d,p_1..p_d) ----------
def moyal(A, B, d):
    """returns (re, im) with A*B = re + i im, for symbols with real coefficients, [q,p]=i"""
    re, im = {}, {}
    for a, x in A.items():
        for b, y in B.items():
            for t in product(*[range(min(a[j], b[j + d]) + 1) for j in range(d)], *[range(min(a[j + d], b[j]) + 1) for j in range(d)]):
                u, v = t[:d], t[d:]; n = sum(t); c = x * y * Fr((-1) ** sum(v), 2 ** n)
                for j in range(d):
                    if u[j] or v[j]:
                        c *= Fr(ff(a[j], u[j]) * ff(b[j + d], u[j]) * ff(a[j + d], v[j]) * ff(b[j], v[j]), factorial(u[j]) * factorial(v[j]))
                q = tuple(a[j] + b[j] - u[j] - v[j] for j in range(d)) + tuple(a[j + d] + b[j + d] - u[j] - v[j] for j in range(d))
                o = im if n % 2 else re
                o[q] = o.get(q, 0) + (1, 1, -1, -1)[n % 4] * c
    return {a: x for a, x in re.items() if x}, {a: x for a, x in im.items() if x}
def lift(A, d): return {a + (0,) * d: x for a, x in A.items()}
def hamiltonian(V, d):
    return add((1, lift(V, d)), *[(Fr(1, 2), {(0,) * d + tuple(2 * i for i in unit(d, j)): Fr(1)}) for j in range(d)])
def urow(H, O1, O2, E, d):
    """symbol of i[H,O2] + (H O1 + O1 H)/2 - E O1"""
    u = {}
    if O2: u = add((-2, moyal(H, O2, d)[1]))
    if O1: u = add((1, u), (1, moyal(H, O1, d)[0]), (-E, O1))
    return u

# ---------- the forms of the main theorem ----------
ZER = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1), (1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]
X3 = [{unit(3, j): Fr(1)} for j in range(3)]
ONE3 = {(0, 0, 0): Fr(1)}
def robinson(a, b, c):
    a2, b2, c2 = mul(a, a), mul(b, b), mul(c, c)
    o = add((1, pw(a2, 3)), (1, pw(b2, 3)), (1, pw(c2, 3)), (3, mul(a2, mul(b2, c2))))
    for u, v in ((a2, b2), (b2, c2), (a2, c2)): o = add((1, o), (-1, mul(mul(u, u), v)), (-1, mul(u, mul(v, v))))
    return o
def quartic(a, b): return mul(mul(a, b), add((1, mul(a, a)), (-1, mul(b, b))))
def cheb(k, s, z):
    a, b = ONE3, s
    for _ in range(k - 1): a, b = b, add((2, mul(s, b)), (-1, mul(mul(z, z), a)))
    return b
def phi(k):
    A, B, C = cheb(k, X3[0], X3[2]), cheb(k, X3[1], X3[2]), pw(X3[2], k)
    return add((3, A)), add((1, C), (Fr(-3, 2), A)), add((3, B))
def forms(k):
    f = phi(k); return robinson(*f), quartic(f[0], f[1])
R2 = add(*[(1, mul(x, x)) for x in X3])
ev = lambda A, z: sum(x * z[0] ** a[0] * z[1] ** a[1] * z[2] ** a[2] for a, x in A.items())
PR = (1 << 61) - 1

# ========== CLAIM 1 ==========
def claim1():
    good = True
    R = robinson(*X3); P = quartic(X3[0], X3[1])
    S = lambda u, v, w: mul(u, mul(add((1, u), (-1, v)), add((1, u), (-1, w))))
    sq = [mul(x, x) for x in X3]
    a = R == add((1, S(sq[0], sq[1], sq[2])), (1, S(sq[1], sq[0], sq[2])), (1, S(sq[2], sq[0], sq[1])))
    b = all(ev(R, z) == 0 == ev(P, z) for z in ZER) and all(ev(dif(R, j), z) == 0 for j in range(3) for z in ZER)
    c = rank_mod([[z[0] ** e[0] * z[1] ** e[1] * z[2] ** e[2] for e in exps(3, 3)] for z in ZER], PR) == 10
    d = poly_rank_mod([mul({e: Fr(1)}, dif(R, j)) for j in range(3) for e in exps(3, 2)], PR) == 18
    good &= a and b and c and d
    info("Robinson form: Schur identity %s, ten zeros %s, zeros on no cubic %s, no Jacobian syzygy of degree 2 %s" % (a, b, c, d))
    primes = {1: 7, 2: 479, 3: 3529, 4: 5569}
    al = [(Fr(2 * z[0], 3 * (z[0] + 2 * z[1])), Fr(2 * z[2], 3 * (z[0] + 2 * z[1]))) for z in ZER]
    good &= all(abs(x) < 1 and abs(y) < 1 for x, y in al)
    for k in (1, 2, 3, 4):
        p = primes[k]; F0, Ve = forms(k); K = 4 * k - 1
        good &= deg(F0) == 6 * k and deg(Ve) == 4 * k and all(sum(x) == 6 * k for x in F0) and all(sum(x) == 4 * k for x in Ve)
        def Tk(s):
            u, v = 1, s
            for _ in range(k - 1): u, v = v, (2 * s * v - u) % p
            return v
        fib = {}
        for s in range(p): fib.setdefault(Tk(s), []).append(s)
        pts = []; spl = True
        for x, y in al:
            fx, fy = fib.get(modp(x, p), []), fib.get(modp(y, p), [])
            spl &= len(fx) == k and len(fy) == k
            pts += [(s, t, 1) for s in fx for t in fy]
        F0p = {e: modp(x, p) for e, x in F0.items()}; Vep = {e: modp(x, p) for e, x in Ve.items()}
        def evp(A, z):
            pwz = [[pow(c, n, p) for n in range(6 * k + 1)] for c in z]
            return sum(x * pwz[0][a[0]] * pwz[1][a[1]] * pwz[2][a[2]] for a, x in A.items()) % p
        van = all(evp(F0p, z) == 0 == evp(Vep, z) for z in pts)
        mon = exps(3, K)
        rk = rank_mod([[pow(s, e[0], p) * pow(t, e[1], p) % p for e in mon] for s, t, _ in pts], p)
        gr = [dif(F0, j) for j in range(3)]
        syz = [mul({e: Fr(1)}, g) for g in gr for e in exps(3, 2 * k - 1)]
        rs = poly_rank_mod(syz, PR)
        good &= spl and van and len(set(pts)) == 10 * k * k and rk == len(mon) and rs == len(syz)
        info("k=%d: D=%d, K=%d, %d zeros, rank on forms of degree K: %d of %d, rank of v -> grad F0.v for deg v=%d: %d of %d"
             % (k, 6 * k, K, len(pts), rk, len(mon), 2 * k - 1, rs, len(syz)))
    report(1, good, "main theorem: its finite algebraic inputs (all facts on the Robinson form, and Lemmas 5 and 6 for k=1,2,3,4) hold exactly. The theorem for every k rests on proof.md.")

# ========== CLAIM 2 ==========
def series(n, s_pow):
    """coefficients up to s^s_pow of alpha_n(s)=i[(1+is/2)^n-(1-is/2)^n] and beta_n(s)=[(1+is/2)^n+(1-is/2)^n]/2"""
    al, be = [Fr(0)] * (s_pow + 1), [Fr(0)] * (s_pow + 1)
    for j in range(min(n, s_pow) + 1):
        c = Fr(comb(n, j), 2 ** j)
        if j % 2: al[j] = -2 * c * (-1) ** ((j - 1) // 2)
        else: be[j] = c * (-1) ** (j // 2)
    return al, be
def mu_series(D, N):
    al, be = series(D, N); m = [Fr(0)] * (N + 1)
    for j in range(N + 1): m[j] = -al[j] - sum(be[i] * m[j - i] for i in range(1, j + 1))
    return m
def tpow(j):
    t = {(1, 0, 0, 1, 0, 0): Fr(1), (0, 1, 0, 0, 1, 0): Fr(1), (0, 0, 1, 0, 0, 1): Fr(1)}
    return pw(t, j)
def euler_pair(g, j, D):
    """G = g(x) t^j, returns O1 = mu(d_t) G, O2 = G, and dG/dt"""
    m = mu_series(D, j); G = lift(g, 3)
    O1 = add(*[(m[i] * ff(j, i), mul(G, tpow(j - i))) for i in range(1, j + 1)])
    return O1, mul(G, tpow(j)), add((j, mul(G, tpow(j - 1))))
def claim2():
    good = True; eps = Fr(1, 10 ** 6)
    for k in (1, 2):
        D = 6 * k; F0, Ve = forms(k); F = add((1, F0), (eps, pw(R2, 3 * k))); V = add((1, F), (1, Ve)); H = hamiltonian(V, 3)
        gr = [lift(dif(F, j), 3) for j in range(3)]; npairs = neul = 0
        for r in range(1, 2 * k + 1):
            lead = []
            pairs = [(None, {a + b: Fr(1)}) for i in range(1, r + 1, 2) for a in exps(3, r - i) for b in exps(3, i)]
            pairs += [({a + b: Fr(1)}, None) for i in range(0, r - 1, 2) for a in exps(3, r - 2 - i) for b in exps(3, i)]
            for O1, O2 in pairs:
                u = urow(H, O1, O2, Fr(7, 3), 3)
                pred = mul(lift(F, 3), O1) if O1 else add(*[(-1, mul(gr[j], dif(O2, j + 3))) for j in range(3)])
                good &= deg(u) <= D + r - 2 and part(u, D + r - 2) == pred
                lead.append(pred)
            eul = [(g, j) for j in range(1, r // 2 + 1, 2) for g in exps(3, r - 2 * j)]
            for g, j in eul:
                O1, O2, Gt = euler_pair({g: Fr(1)}, j, D); u = urow(H, O1, O2, Fr(7, 3), 3)
                good &= deg(u) == 4 * k + r - 2 and part(u, deg(u)) == add((2 * k, mul(lift(Ve, 3), Gt)))
            rk = poly_rank_mod(lead, PR); good &= rk == len(pairs) - len(eul)
            npairs += len(pairs); neul += len(eul)
        info("k=%d, eps=1e-6, E=7/3: %d pairs (O1,O2) in the budget, leading symbols exact, kernel is exactly the %d Euler pairs, their symbols have leading part 2k*Ve*dG/dt" % (k, npairs, neul))
    # higher powers of t, where the quantum corrections mu_3, mu_5 enter (any homogeneous F, here k=1)
    F0, Ve = forms(1); H = hamiltonian(add((1, F0), (Fr(1, 7), pw(R2, 3)), (1, Ve)), 3)
    for g, j in (((0, 0, 0), 3), ((1, 0, 0), 3), ((0, 0, 0), 5)):
        O1, O2, Gt = euler_pair({g: Fr(1)}, j, 6); u = urow(H, O1, O2, Fr(-2), 3); r = sum(g) + 2 * j
        h = deg(u) == 4 + r - 2 and part(u, deg(u)) == add((2, mul(lift(Ve, 3), Gt))); good &= h
        O1c = add((6, Gt)); hc = deg(urow(H, O1c, O2, Fr(-2), 3)); good &= hc >= r
        info("G=x^%s t^%d: corrected pair has leading degree %d as stated: %s" % (g, j, deg(u), h))
    report(2, good, "leading symbols of the constraint operators (Lemmas 3 and 4) checked exactly for every pair at k=1,2, and for t^3, t^5. All k: proof.md.")

# ---------- feasibility test for a product functional l(q) x Gaussian(p), full moment matrix ----------
def gm(a):
    r = 1
    for n in a:
        if n % 2: return 0
        r *= factorial(n) // (2 ** (n // 2) * factorial(n // 2))
    return r
def test_functional(H, l, var, K, D, E, d):
    """returns (all linear constraints hold, moment matrix of size dim W_{<=K} positive definite, size)"""
    def L(A):
        s = Fr(0)
        for a, x in A.items():
            g = gm(a[d:])
            if g:
                m = l.get(a[:d], 0)
                if m:
                    for n, v in zip(a[d:], var): g *= v ** (n // 2)
                    s += x * m * g
        return s
    lin = L({(0,) * (2 * d): Fr(1)}) == 1
    for n in range(0, 2 * K - D + 3):
        for o in exps(2 * d, n):
            re, im = moyal(H, {o: Fr(1)}, d)          # [H,O] = 2i im
            lin &= L(im) == 0
            if n <= 2 * K - D: lin &= L(add((1, re), (-E, {o: Fr(1)}))) == 0
    pd = True; size = 0
    cls = {}
    for n in range(K + 1):
        for o in exps(2 * d, n): cls.setdefault(tuple((o[j] + o[j + d]) % 2 for j in range(d)) if d == 0 else n % 2, []).append(o)
    for B in cls.values():
        size += len(B); M = [[Fr(0)] * len(B) for _ in B]
        for i, a in enumerate(B):
            for j, b in enumerate(B):
                if j < i: continue
                re, im = moyal({a: Fr(1)}, {b: Fr(1)}, d)
                # basis i^{|b|} q^a p^b makes the matrix real for a functional that is even in p
                y = (sum(b[d:]) - sum(a[d:])) % 4; r, s = L(re), L(im)
                z = [(r, s), (-s, r), (-r, -s), (s, -r)][y]
                if z[1] != 0: pd = False
                M[i][j] = z[0]; M[j][i] = z[0]
        pd = pd and pd_exact(M)
    # entries between the two parity classes vanish: odd total degree means an odd moment of q or p
    pd = pd and all(sum(a) % 2 == 0 for a, x in l.items() if x)
    return lin, pd, size

# ========== CLAIM 3 ==========
def quartic_V():
    V = {(4, 0, 0, 0): Fr(1), (0, 2, 2, 0): Fr(1), (0, 0, 2, 2): Fr(1), (0, 2, 0, 2): Fr(1), (1, 1, 1, 1): Fr(-4)}
    for j in range(4):
        if j: V[tuple(4 * i for i in unit(4, j))] = Fr(1, 20)
        V[tuple(2 * i for i in unit(4, j))] = Fr(-1, 2)
    return V
def quartic_l(E, T, bfac=Fr(47, 20)):
    P = (E + T) / 3; dl = (P + T) / 4; S = 20 * T * T; m = Fr(3, 2) * S
    l = {(0,) * 4: Fr(1), (1, 1, 1, 1): m}
    for i in range(4):
        l[tuple(2 * x for x in unit(4, i))] = T
        l[tuple(4 * x for x in unit(4, i))] = 10 * S if i else m + dl
        for j in range(i): l[tuple(2 * (x + y) for x, y in zip(unit(4, i), unit(4, j)))] = bfac * S if j == 0 else S + dl
    return l, P
def claim3():
    good = True
    # (i) inequalities of the proof for all T >= 20 + 2|E|, in units of S = 20 T^2 >= 8000
    q = Fr(1, 8000); vmax = Fr(1, 20); vmin = Fr(1, 20) * (1 - Fr(3, 800)) ** 2
    a = Fr(3, 2) - 9 * q - vmax; g = 10 - 9 * q - vmax; h = 1 - 3 * q - vmax; b = Fr(47, 20) - vmin; hu = 1 + Fr(3, 3200) - vmin
    i1 = a * (g + 2 * h) > 3 * b * b and g > hu and b > 0 and h > 0
    i2 = (Fr(47, 20) - 3 * q) * (1 - 3 * q) > Fr(9, 4)
    good &= i1 and i2
    info("inequalities for all T >= 20+2|E|: %s %s  (%.4f > %.4f, %.4f > 2.25)" % (i1, i2, a * (g + 2 * h), 3 * b * b, (Fr(47, 20) - 3 * q) * (1 - 3 * q)))
    # (ii) full exact feasibility at sample points
    H = hamiltonian(quartic_V(), 4)
    for E, T in ((Fr(0), Fr(20)), (Fr(-5), Fr(30)), (Fr(3), Fr(10 ** 4)), (Fr(17, 3), Fr(10 ** 9))):
        l, P = quartic_l(E, T); lin, pd, n = test_functional(H, l, [P] * 4, 2, 4, E, 4); good &= lin and pd and P == (E + T) / 3
        info("E=%s T=%s: constraints %s, %dx%d moment matrix positive definite %s, L(p_j^2)=%s" % (E, T, lin, n, n, pd, P))
    report(3, good, "explicit quartic in d=4, K=2, k=1: inequalities of the proof for all T >= 20+2|E| and full exact feasibility at 4 sampled (E,T).")
    l, P = quartic_l(Fr(0), Fr(20), Fr(11, 5)); c1 = test_functional(H, l, [P] * 4, 2, 4, Fr(0), 4)
    l, P = quartic_l(Fr(0), Fr(20)); c2 = test_functional(H, l, [P + 1] * 4, 2, 4, Fr(0), 4)
    return (c1[0] and not c1[1]), (not c2[0])

# ========== CLAIM 4 ==========
def solve(A, b):
    n = len(A); M = [r[:] + [y] for r, y in zip(A, b)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0); M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0: f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [r[-1] for r in M]
def claim4():
    good = True
    F = add((1, robinson(*X3)), (Fr(1, 100), pw(R2, 3))); Ve = quartic(X3[0], X3[1]); V = add((1, F), (1, Ve)); H = hamiltonian(V, 3)
    e6 = exps(3, 6); A = []; 
    for i in range(3):
        for j in range(3): A.append((i, j, mul(X3[i], dif(F, j)), mul(X3[i], dif(Ve, j))))
    mat = [[x[2].get(e, Fr(0)) for e in e6] for x in A]
    gram = [[sum(x * y for x, y in zip(r, s)) for s in mat] for r in mat]
    for E, T in ((Fr(0), Fr(10)), (Fr(-3), Fr(100)), (Fr(5), Fr(10 ** 6))):
        S = 10 ** 4 * T ** 3; c = (3 * E - 6 * T) / 2
        l = {(0, 0, 0): Fr(1)}
        for e in exps(3, 2): l[e] = T * gm(e)
        for e in exps(3, 4): l[e] = 10 * T * T * gm(e)
        l[(3, 1, 0)] = c; l[(1, 3, 0)] = -c
        for e in e6: l[e] = S * (sum(z[0] ** e[0] * z[1] ** e[1] * z[2] ** e[2] for z in ZER) + Fr(gm(e), 10))
        res = [(T if i == j else 0) - sum(x * l.get(a, 0) for a, x in P4.items()) - sum(x * l[a] for a, x in P6.items()) for i, j, P6, P4 in A]
        w = solve(gram, res)
        for n, e in enumerate(e6): l[e] += sum(w[r] * mat[r][n] for r in range(9))
        lin, pd, n = test_functional(H, l, [T] * 3, 3, 6, E, 3); good &= lin and pd
        info("E=%s T=%s: constraints %s, %dx%d moment matrix positive definite %s, L(p_j^2)=%s" % (E, T, lin, n, n, pd, T))
    report(4, good, "explicit sextic in d=3, K=3, k=1: exact feasible functionals with L(p_j^2)=T at 3 sampled (E,T). No statement for other T is tested.")

def controls(c):
    a = rank_mod([[z[0] ** e[0] * z[1] ** e[1] * z[2] ** e[2] for e in exps(3, 4)] for z in ZER], PR) < 15
    f = add((1, pw(X3[0], 6)), (1, pw(X3[1], 6))); s = [mul({e: Fr(1)}, dif(f, j)) for j in range(3) for e in exps(3, 1)]
    b = poly_rank_mod(s, PR) < len(s)
    report("CONTROLS", a and b and c[0] and c[1],
           "wrong inputs are rejected: quartics through the ten zeros exist (%s), a degenerate form has syzygies (%s), a smaller mixed moment breaks positivity (%s), a wrong momentum variance breaks the constraints (%s)" % (a, b, c[0], c[1]))

claim1(); claim2(); c = claim3(); claim4(); controls(c)
print("time %.0f s" % (time.time() - T0), file=sys.stderr)
print("ALL PASS" if all(ok_all.values()) else "SOME CHECK FAILED")
sys.exit(0 if all(ok_all.values()) else 1)
E
cd out && time timeout 590 python3 -I verify.py > ../runs/verify1.log 2>&1; tail -50 ../runs/verify1.log | cut -c1-260

description:
Write and run the exact checker

timeout:
600000
````

### TOOL RESULT  2027-01-01T12:09:10

````
real	0m0.858s
user	0m0.842s
sys	0m0.015s
   Robinson form: Schur identity True, ten zeros True, zeros on no cubic True, no Jacobian syzygy of degree 2 True
   k=1: D=6, K=3, 10 zeros, rank on forms of degree K: 10 of 10, rank of v -> grad F0.v for deg v=1: 9 of 9
   k=2: D=12, K=7, 40 zeros, rank on forms of degree K: 36 of 36, rank of v -> grad F0.v for deg v=3: 30 of 30
   k=3: D=18, K=11, 90 zeros, rank on forms of degree K: 78 of 78, rank of v -> grad F0.v for deg v=5: 63 of 63
   k=4: D=24, K=15, 160 zeros, rank on forms of degree K: 136 of 136, rank of v -> grad F0.v for deg v=7: 108 of 108
CLAIM 1: PASS  main theorem: its finite algebraic inputs (all facts on the Robinson form, and Lemmas 5 and 6 for k=1,2,3,4) hold exactly. The theorem for every k rests on proof.md.
   k=1, eps=1e-6, E=7/3: 13 pairs (O1,O2) in the budget, leading symbols exact, kernel is exactly the 1 Euler pairs, their symbols have leading part 2k*Ve*dG/dt
   k=2, eps=1e-6, E=7/3: 116 pairs (O1,O2) in the budget, leading symbols exact, kernel is exactly the 10 Euler pairs, their symbols have leading part 2k*Ve*dG/dt
   G=x^(0, 0, 0) t^3: corrected pair has leading degree 8 as stated: True
   G=x^(1, 0, 0) t^3: corrected pair has leading degree 9 as stated: True
   G=x^(0, 0, 0) t^5: corrected pair has leading degree 12 as stated: True
CLAIM 2: PASS  leading symbols of the constraint operators (Lemmas 3 and 4) checked exactly for every pair at k=1,2, and for t^3, t^5. All k: proof.md.
   inequalities for all T >= 20+2|E|: True True  (17.1665 > 15.8752, 2.3487 > 2.25)
   E=0 T=20: constraints True, 45x45 moment matrix positive definite True, L(p_j^2)=20/3
   E=-5 T=30: constraints True, 45x45 moment matrix positive definite True, L(p_j^2)=25/3
   E=3 T=10000: constraints True, 45x45 moment matrix positive definite True, L(p_j^2)=10003/3
   E=17/3 T=1000000000: constraints True, 45x45 moment matrix positive definite True, L(p_j^2)=3000000017/9
CLAIM 3: PASS  explicit quartic in d=4, K=2, k=1: inequalities of the proof for all T >= 20+2|E| and full exact feasibility at 4 sampled (E,T).
   E=0 T=10: constraints True, 84x84 moment matrix positive definite True, L(p_j^2)=10
   E=-3 T=100: constraints True, 84x84 moment matrix positive definite True, L(p_j^2)=100
   E=5 T=1000000: constraints True, 84x84 moment matrix positive definite True, L(p_j^2)=1000000
CLAIM 4: PASS  explicit sextic in d=3, K=3, k=1: exact feasible functionals with L(p_j^2)=T at 3 sampled (E,T). No statement for other T is tested.
CONTROLS: PASS  wrong inputs are rejected: quartics through the ten zeros exist (True), a degenerate form has syzygies (True), a smaller mixed moment breaks positivity (True), a wrong momentum variance breaks the constraints (True)
time 1 s
ALL PASS
````

## ASSISTANT  2027-01-01T12:09:20

All checks pass exactly. Now the final prior-work repeat, in parallel, before writing up.

### TOOL CALL Bash  2027-01-01T12:09:23

````
command:
cd /WORK/PC-9017952; T=/TOOLS; date -u
(python3 -I $T/list_issues.py PC-9017952 | head -12; python3 -I $T/list_issues.py PC-9017952 --comments 17952 | tail -12 | cut -c1-300) > runs/s1.log 2>&1 &
(python3 -I $T/list_citing.py 2608.07047 --grep momentum,bootstrap,conjecture | head -30 | cut -c1-260) > runs/s2.log 2>&1 &
(python3 -I $T/list_citing.py 2610.07775 --grep momentum,bootstrap,conjecture | head -30 | cut -c1-260) > runs/s3.log 2>&1 &
(python3 -I $T/read_paper.py 2610.07775 --lines 323-406 | cut -c1-900) > runs/s4.log 2>&1 &
wait; cat runs/s1.log; echo ==; cat runs/s2.log; echo ==; cat runs/s3.log; echo ==; head -c 7000 runs/s4.log

description:
Repeat issue and citation checks, reread the closest lemma
````

### TOOL CALL WebSearch  2027-01-01T12:09:24

````
query:
quantum mechanical bootstrap eigenstate constraints unbounded momentum moments counterexample nonnegative polynomial not sum of squares potential Keren conjecture

mode:
extended
````

### TOOL CALL WebSearch  2027-01-01T12:09:25

````
query:
doctoral thesis bootstrap quantum mechanics moment hierarchy Weyl algebra positivity convergence momentum moments bounded

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T12:09:26

````
query:
github.io OR zenodo "bootstrap" Schrödinger operator truncated moment relaxation Weyl algebra sum of squares Robinson form Jacobian ideal momentum bound

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T12:09:26

````
query:
noncommutative Positivstellensatz Weyl algebra failure Archimedean truncated quadratic module closed leading symbol not sum of squares unbounded pseudo-moments Schmüdgen

mode:
standard
````

### TOOL RESULT  2027-01-01T12:09:37

````
Fri Jan  1 12:09:23 UTC 2027
[1]   Done                    ( python3 -I $T/list_issues.py PC-9017952 | head -12; python3 -I $T/list_issues.py PC-9017952 --comments 17952 | tail -12 | cut -c1-300 ) > runs/s1.log 2>&1
[4]+  Done                    ( python3 -I $T/read_paper.py 2610.07775 --lines 323-406 | cut -c1-900 ) > runs/s4.log 2>&1
[2]-  Done                    ( python3 -I $T/list_citing.py 2608.07047 --grep momentum,bootstrap,conjecture | head -30 | cut -c1-260 ) > runs/s2.log 2>&1
[3]+  Done                    ( python3 -I $T/list_citing.py 2610.07775 --grep momentum,bootstrap,conjecture | head -30 | cut -c1-260 ) > runs/s3.log 2>&1
0 issue(s) name PC-9017952
0 issue(s) name PC-9017952
==
== public issues that name 2608.07047: 0
== papers that cite 2608.07047: 4, 4 with momentum/bootstrap/conjecture
  None  Strict non-tightness of the level-3 quantum bootstrap for a natural three-dimensional Hamiltonian, at an excited level  
  2026-12-15  An all-orders obstruction to boundary-free positivity bootstraps of Feynman integrals  2612.25631
  2026-10-06  Convergence Without Finite Exactness in the Eigenstate Quantum Bootstrap  2610.07775
  2026-10-02  Strict non-tightness of the level-3 quantum bootstrap for a coupled three-dimensional double well, at an excited eigenstate  2610.03362
==
== public issues that name 2610.07775: 0
== papers that cite 2610.07775: 2, 2 with momentum/bootstrap/conjecture
  None  Strict non-tightness of the level-3 quantum bootstrap for a natural three-dimensional Hamiltonian, at an excited level  
  2026-10-02  Strict non-tightness of the level-3 quantum bootstrap for a coupled three-dimensional double well, at an excited eigenstate  2610.03362
==
  323: ### III.1 Polynomial hypotheses
  324: 
  325: Consider $H_{V}$ and $\mathcal{F}_{K}^{V}(E)$ from Section II.1 , with $V\in\mathbb{R}[q_{1},\ldots,q_{d}]$ of degree $2r$. Assume that $H_{V}$ is essentially self-adjoint on $C_{c}^{\infty}(\mathbb{R}^{d})$, and write $\partial_{j}=\partial/\partial q_{j}$. Let $\Sigma_{2r}$ be the cone of real sums of squares $\sum_{s}g_{s}(q)^{2}$ with $\deg g_{s}\leq r$.
  326: 
  327: We assume that there are real constants $v_{p},v_{q}$ (not necessarily equal), nonnegative constants $a_{j\ell},b_{j\ell}$ for $1\leq j\leq d$ and $1\leq\ell\leq r$, positive constants $\epsilon_{j}$, and integers $1\leq r_{j}\leq r$ such that
  328: 
  329: $\displaystyle V-v_{p}$
  330: $\displaystyle\in\Sigma_{2r},$
  331: 
  332: (III.1)
  333: 
  334: $\displaystyle a_{j\ell}(V-v_{p})+b_{j\ell}-(-1)^{\ell+1}\partial_{j}^{2\ell}V$
  335: $\displaystyle\in\Sigma_{2r},\qquad 1\leq\ell\leq r,$
  336: 
  337: (III.2)
  338: 
  339: $\displaystyle V-v_{q}-\sum_{j=1}^{d}\epsilon_{j}q_{j}^{2r_{j}}$
  340: $\displaystyle\in\Sigma_{2r}.$
  341: 
  342: (III.3)
  343: 
  344: Each condition is a fixed polynomial identity that can be checked by a standard
  345: semidefinite program. Its role here is that, being a sum of squares, it is
  346: evaluated nonnegatively by every truncated positive functional, so the
  347: resulting inequalities hold on the whole feasible set and not only for
  348: physical states, as in moment–SOS hierarchies [ 30 , 32 ] .
  349: 
  350: A simple coupled example is
  351: 
  352: $V(x,y)=x^{4}+y^{4}+x^{2}y^{2}.$
  353: 
  354: (III.4)
  355: 
  356: This potential is a sum of squares, and
  357: 
  358: $\displaystyle V-x^{4}-y^{4}$
  359: $\displaystyle=(xy)^{2},$
  360: 
  361: $\displaystyle V+37-\partial_{x}^{2}V$
  362: $\displaystyle=(x^{2}-6)^{2}+(y^{2}-1)^{2}+(xy)^{2}.$
  363: 
  364: The second identity also holds with $x$ and $y$ interchanged. Since $\partial_{x}^{4}V=\partial_{y}^{4}V=24$, the hypotheses hold with
  365: 
  366: $v_{p}=v_{q}=0,\qquad r=r_{x}=r_{y}=2,\qquad\epsilon_{x}=\epsilon_{y}=1,$
  367: 
  368: and $(a_{j1},b_{j1})=(1,37)$, $(a_{j2},b_{j2})=(0,0)$ for $j=x,y$. The smooth nonnegative potential also gives essential self-adjointness [ 40 ] .
  369: 
  370: Navascués et al. reconstruct a Schrödinger stat
[... 2201 more characters cut ...]
````

### TOOL RESULT  2027-01-01T12:09:43

````
Web search results for query: "github.io OR zenodo "bootstrap" Schrödinger operator truncated moment relaxation Weyl algebra sum of squares Robinson form Jacobian ideal momentum bound"

Links: [{"title":"Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone","url":"https://arxiv.org/pdf/2608.07047"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2209.14332"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2209.14332"},{"title":"Strict non-tightness of the level-3 quantum bootstrap for a coupled three-dimensional double well, at an excited eigenstate","url":"https://arxiv.org/pdf/2610.03362"},{"title":"Nullspace-guided Adaptive Bootstrap of Quantum Many-body Systems","url":"https://arxiv.org/pdf/2609.25834"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2108.08757"},{"title":"Bootstrapping Bloch bands","url":"https://ar5iv.labs.arxiv.org/html/2109.06600"},{"title":"institutetext: Dept. of Physics, University of California, Santa Barbara","url":"https://ar5iv.labs.arxiv.org/html/2108.08757"},{"title":"arxiv.org","url":"https://arxiv.org/html/2512.09041v1"},{"title":"Anomalous Bootstrap on the half line","url":"https://arxiv.org/pdf/2206.01765"}]

I ran one search. It found quantum-mechanical bootstrap papers on arXiv, but nothing from github.io or Zenodo, and nothing on the Robinson form, Jacobian ideal, or momentum bound.

- **Weyl algebra vs. sums of squares:** A 2026 arXiv paper argues that the Weyl algebra has no finite-dimensional representation, so positivity there is not equivalent to being a sum of squares. It says the gap persists at every relaxation order in the position block, though Navascués et al. show that nonnegative Weyl-algebra elements are limits of sums of squares For the Weyl algebra no such representation exists, positivity is not equivalent to being a sum of squares, and the classical gap in the position block survives at every order. [22] prove that every element of the Weyl algebra nonnegative in the Schrödinger representation is a limit of sums of squares.
- **Truncated moment relaxation:** A 2026 arXiv paper on a three-dimensional double well uses a moment matrix indexed by monomials up to a fixed degree, and calls a feasible functional "spurious" if no density operator represents it. A sufficient condition is L(f) < 0 for some f that is nonnegative as an operator; such an f is called a witness.
- **Schrödinger eigenvalue SDP:** A 2022 arXiv paper (2209.14332) presents a semidefinite program for finding Schrödinger eigenvalues in the bootstrap approach. For any operator O, the expectation value of the positive operator ⟨O†O⟩ ≥ 0 must hold beyond one dimension.
- **Foundational reference:** The 2021 Berens–Hulsey bootstrap paper (arXiv 2108.08757) covers the moment recursion and the truncated moment problem, which is the basis for most of the above.

Next step: the specific terms (Robinson form, Jacobian ideal, momentum bound) and the github.io/Zenodo sources would need separate searches.


````

### TOOL RESULT  2027-01-01T12:09:43

````
Web search results for query: "noncommutative Positivstellensatz Weyl algebra failure Archimedean truncated quadratic module closed leading symbol not sum of squares unbounded pseudo-moments Schmüdgen"

Links: [{"title":"NONCOMMUTATIVE REAL ALGEBRAIC GEOMETRY -","url":"https://ar5iv.labs.arxiv.org/html/0709.3170"},{"title":"Non-commutative Real Algebraic Geometry - Some Basic Concepts and First Ideas","url":"https://arxiv.org/pdf/0709.3170"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2303.05790v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0403076"},{"title":"Positivstellensätze for Algebras of Matrices","url":"https://ar5iv.arxiv.org/html/1004.1529"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1004.1529"},{"title":"Noncommutative Positivstellens\\\"atze for pairs representation-vector","url":"https://arxiv.org/pdf/1011.4927"},{"title":"Noncommutative Rational Positivstellens\\\"atze with Operator Coefficients","url":"https://arxiv.org/pdf/2611.17493"},{"title":"Symmetry Reduction of States II: A non-commutative Positivstellensatz for CPn","url":"https://arxiv.org/pdf/2110.03437"},{"title":"Causality and realizability of local operations in quantum field theory","url":"https://arxiv.org/pdf/2607.12976"}]

The search didn't turn up a source that directly addresses the specific claim in your query, which is that a truncated quadratic module fails to give a Positivstellensatz for the Weyl algebra because of leading-symbol or unbounded pseudo-moment issues. What it did return is related background.

- **Schmüdgen's Weyl algebra result:** A 2004 paper, published in Math. Annalen in 2005, gives a strict Positivstellensatz for the Weyl algebra. It concerns an element of the Weyl algebra W(d) given by a strictly positive operator in the Schrödinger representation. Under some conditions, there exist elements b_1,...,b_d in W(d) such that b_1 c b_1^* + ... + b_d c b_d^* is a finite sum of squares.
- **Archimedean orderings in noncommutative settings:** Schmüdgen's survey on noncommutative real algebraic geometry says that quadratic modules, positivity by representations, and Archimedean orderings are more or less clear and accepted. It also says that possible formulations of Artin's theorem in the noncommutative case are at a preliminary stage. A later section covers *-algebras with Archimedean quadratic modules.
- **Weyl algebra as a test case:** A paper on positivity for matrix algebras uses the Weyl algebra as a running example. It shows that the Weyl algebra C⟨a, a*|aa* − a*a = 1⟩ acts on finite sequence spaces. It also says there are positive elements of a cyclic *-algebra for which a Positivstellensatz of type II is not valid, which is a different algebra from the one in your query.

For the specific failure mode you describe, I'd suggest a follow-up search on Schmüdgen's book or survey on the noncommutative moment problem, or on Klep and Schweighofer's work on Archimedean modules and unbounded pseudo-moments.


````

### TOOL RESULT  2027-01-01T12:09:44

````
Web search results for query: "quantum mechanical bootstrap eigenstate constraints unbounded momentum moments counterexample nonnegative polynomial not sum of squares potential Keren conjecture"

Links: [{"title":"Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone","url":"https://arxiv.org/pdf/2608.07047"},{"title":"Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone","url":"https://arxiv.org/html/2608.07047"},{"title":"[2608.07047] Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone","url":"https://arxiv.org/abs/2608.07047"},{"title":"Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone - INSPIRE","url":"https://inspirehep.net/literature/3188747"},{"title":"Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone","url":"https://arxiv.org/html/2608.07047v1"},{"title":"Strict non-tightness of the level-3 quantum bootstrap for a coupled three-dimensional double well, at an excited eigenstate","url":"https://arxiv.org/pdf/2610.03362"},{"title":"Abstract","url":"https://arxiv.org/html/2610.03362"},{"title":"Convergence Without Finite Exactness in the Eigenstate Quantum Bootstrap","url":"https://arxiv.org/pdf/2610.07775"},{"title":"University of California Santa Barbara Semidefinite and bootstrap methods in","url":"https://escholarship.org/content/qt9c17m919/qt9c17m919_noSplash_1075f137592cb627279dc7a842e06416.pdf"},{"title":"A Semidefinite Programming algorithm for the Quantum Mechanical Bootstrap","url":"https://arxiv.org/pdf/2209.14332"}]

The search turned up a cluster of recent arXiv preprints on this topic, but none of them mention a "Keren conjecture" by name, so I couldn't confirm that link.

- **Main paper (arXiv 2608.07047, "Stationarity is not enough"):** The authors argue that the numerical quantum bootstrap only tests positivity against sums of squares, while physical states must be nonnegative on all pointwise nonnegative polynomials. For the eigenstate bootstrap, which additionally imposes <OH> = E<O>, the same search finds no violation in five tested settings. The one exception is a truncation so low that only one eigenstate constraint survives. The authors trace the mechanism to high momentum moments: the eigenstate constraints bound the high momentum moments, otherwise unbounded on the feasible set. They also conjecture that the eigenstate constraints imply an Archimedean-type bound on the momentum moments.

- **Counterexample-style result:** The paper notes that a momentum sextic cannot be a sum of squares, because its monomials would be covered by the moment matrix constraints. It also reports that a nonnegative polynomial that is not itself a sum of squares needs a multiplier, with a multiplier of degree one sufficing in their example.

- **Follow-up (arXiv 2610.03362):** This paper gives a level-3 example for a coupled three-dimensional double well at an excited eigenstate. It finds that a nonnegative momentum sextic that is not a sum of squares separates the resulting point, so the spurious point is realized by no quantum state.

- **Related work (arXiv 2610.07775):** This paper reports that every finite relaxation built from polynomial Gram tests and visible eigenstate-annihilator relations admits values on both sides of the physical value at certain energies, and it proves convergence under explicit polynomial hypotheses.

Overall, the eigenstate constraints appear to close the gap in the tested cases, while the unbounded-momentum issue remains a live open question. All of these are preprints, so I'd treat them as unrefereed. If you need the Keren conjecture specifically, a search on that name alone would be the next step.


````

### TOOL RESULT  2027-01-01T12:09:44

````
Web search results for query: "doctoral thesis bootstrap quantum mechanics moment hierarchy Weyl algebra positivity convergence momentum moments bounded"

Links: [{"title":"escholarship.org","url":"https://escholarship.org/content/qt9c17m919/qt9c17m919.pdf?t=smfao3"},{"title":"dash.harvard.edu","url":"https://dash.harvard.edu/server/api/core/bitstreams/[id]/content"},{"title":"institutetext: Dept. of Physics, University of California, Santa Barbara","url":"https://ar5iv.labs.arxiv.org/html/2108.08757"},{"title":"70360316 e5f7 4ce9 8761 f4699238a008","url":"https://dash.harvard.edu/entities/publication/[id]"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2108.08757"},{"title":"escholarship.org","url":"https://escholarship.org/uc/item/9c17m919"},{"title":"Quantum mechanical bootstrap on the interval: obtaining the exact spectrum","url":"https://arxiv.org/pdf/2402.03434"},{"title":"Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone","url":"https://arxiv.org/pdf/2608.07047"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2209.14332"},{"title":"Anomalous Bootstrap on the half line","url":"https://arxiv.org/pdf/2206.01765"}]

The search turned up several relevant theses and papers, though none matched every part of your query. Nothing I found addresses Weyl algebra or bounded momentum moments directly.

**Theses**
- George Hulsey's UCSB dissertation, *Semidefinite and bootstrap methods in one-dimensional quantum systems*, covers how Schrödinger quantum mechanics can be solved numerically by bootstrap, and extends the approach to domains with boundaries and to scattering problems. It also includes a mathematical background and a review of related work across high-energy theory, condensed matter, and mathematical optimization.
- Joshua Sandor's Harvard dissertation, *The Discrete Bootstrap for Quantum Thermodynamics* (2025), applies positivity to matrix quantum mechanics. Its abstract says positivity of expectation values, combined with constraint equations and semidefinite optimization, bounds correlation functions. It also bounds the energy as a function of temperature in a large-rank limit (Positivity of expectation values combined with sets of non-trivial constraint equations and semidefinite optimization rigorously and precisely bound correlation functions. Further positivity constraints and simplifications arising in a large rank limit are implemented to bound the energy expectation value as a function of temperature in Matrix Quantum Mechanics.).

**Method background**
- The moment recursion comes from commutation relations with the Hamiltonian. Given a Hamiltonian, one computes moment sequences tied to its eigenvectors, then checks whether those sequences are consistent with general positivity.
- Validity of a finite moment sequence is checked with the classical moment problems. The three classical problems are those of Hamburger, Stieltjes, and Hausdorff, on the real line, the half-line, and [0,1] respectively. The half-line case matters for radial problems such as hydrogen.
- Berenstein and Hulsey's semidefinite programming formulation combines nonlinear constraints on expectation values in an energy eigenstate with positivity (unitarity) constraints.

**Convergence and limits**
- The Berenstein–Hulsey convergence study reports that the spectrum of the Coulomb and harmonic potentials converges exponentially fast.
- A 2026 preprint (Keren) argues that positivity tested only against sums of squares can be insufficient. It gives a two-dimensional quartic double-well example where a moment vector satisfies the stationary constraints and has a positive-definite moment matrix, yet is still not the moment sequence of any state. This bears directly on whether moment positivity is a complete test.


````

### TOOL CALL Bash  2027-01-01T12:09:54

````
command:
cd /WORK/PC-9017952; T=/TOOLS
(python3 -I $T/read_paper.py 0707.2156 --grep Robinson,Choi | cut -c1-420 | head -24) > runs/p1.log 2>&1 &
(python3 -I $T/read_paper.py 1203.3777 | cut -c1-200 | head -14) > runs/p2.log 2>&1 &
(python3 -I $T/read_paper.py 2610.07775 --grep Robinson | cut -c1-420 | head -14) > runs/p3.log 2>&1 &
(python3 -I $T/read_paper.py 2608.07047 --grep "copositive,sum of squares" | cut -c1-260 | head -14) > runs/p4.log 2>&1 &
wait; for i in 1 2 3 4; do echo "== $i"; cat runs/p$i.log; done; grep -n "⪰\|eq. (4)\|self-adjoint\|bounded below" /PAPERS/2608.07047.txt | head; gcc --version | head -1

description:
Check sources for the two known forms
````

### TOOL RESULT  2027-01-01T12:09:55

````
[1]   Done                    ( python3 -I $T/read_paper.py 0707.2156 --grep Robinson,Choi | cut -c1-420 | head -24 ) > runs/p1.log 2>&1
[2]   Done                    ( python3 -I $T/read_paper.py 1203.3777 | cut -c1-200 | head -14 ) > runs/p2.log 2>&1
[3]-  Done                    ( python3 -I $T/read_paper.py 2610.07775 --grep Robinson | cut -c1-420 | head -14 ) > runs/p3.log 2>&1
[4]+  Done                    ( python3 -I $T/read_paper.py 2608.07047 --grep "copositive,sum of squares" | cut -c1-260 | head -14 ) > runs/p4.log 2>&1
== 1
== 2
cache file: /PAPERS/1203.3777.txt (970 lines)
# A paradox in bosonic energy computations via semidefinite programming relaxations

arXiv:1203.3777 (fetched 2027-01-01)

## Abstract

We show that the recent hierarchy of semidefinite programming relaxations based on non-commutative polynomial optimization and reduced density matrix variational methods exhibits an interesting parado

Full text source: arxiv html

section headings:
   11: # A paradox in bosonic energy computations via semidefinite programming relaxations
   33: ###### Abstract
== 3
  899: We begin with the Robinson sextic
 1211: The four-mode example distinguishes this persistent obstruction from a removable one. Its Robinson tail produces position moments with no positive representing measure, but a single localizing inequality excludes the constructed point. The fixed-observable deformation survives such finite tests. Bot
 1631: R. M. Robinson (1973)
== 4
135:with $V$ a polynomial for which $H$ is bounded below with a discrete spectrum,
283:$20(q_{1}^{4}+q_{2}^{4})-q_{1}^{2}q_{2}^{2}$ is positive definite, so $H$ is bounded below
522:positive definite; the corresponding Hamiltonians are unbounded below and have
530:verify that $H$ is bounded below with discrete spectrum . A
534:thermal states of a matrix model whose potential is unbounded below, and uses
690:Let $H$ be as in ( 4 ), bounded below with discrete spectrum. There are
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

### TOOL CALL Bash  2027-01-01T12:09:59

````
command:
cd /WORK/PC-9017952; T=/TOOLS
python3 -I $T/read_paper.py 0707.2156 | head -30 | cut -c1-200; grep -n -i "robinson" /PAPERS/0707.2156.txt | head -12 | cut -c1-300; grep -n -i "choi" /PAPERS/0707.2156.txt | head -12 | cut -c1-300; sed -n 895,935p /PAPERS/2610.07775.txt | cut -c1-500; sed -n 125,150p /PAPERS/2608.07047.txt | cut -c1-500

description:
Read the passages on the Robinson and Choi-Lam forms
````

### TOOL RESULT  2027-01-01T12:09:59

````
cache file: /PAPERS/0707.2156.txt (2118 lines)
# On Hilbert's construction of positive polynomials

arXiv:0707.2156 (fetched 2027-01-01)

## Abstract

In 1888, Hilbert described how to find real polynomials in more than one variable which take only non-negative values but are not a sum of squares of polynomials. His construction was so restrictive t

Full text source: arxiv html

section headings:
   11: # On Hilbert’s construction of positive polynomials Thanks: This material is based in part upon work of the author,
   26: ###### Abstract.
   34: ###### 1991 Mathematics Subject Classification
   37: ## 1. History and Overview
  224: ###### Example 1.1 .
  330: ## 2. Preliminaries
  471: ###### Lemma 2.1 .
  476: ###### Proof.
  487: ###### Proposition 2.2 .
  526: ###### Proof.
  552: ###### Lemma 2.3 .
  558: ###### Proof.
  588: ###### Lemma 2.4 .
  594: ###### Lemma 2.5 .
  601: ###### Proof.
  646: ###### Lemma 2.6 .
  652: ###### Proof.
  679: ## 3. Hilbert’s Method
145:R. M. Robinson [ 22 , p.264] wrote that he
152:Robinson observed that the cubics $f_{1}(x,y)=x^{3}-x$ and
158:Robinson showed that
167:homogenizing, Robinson showed that
178:The papers of Motzkin and Robinson renewed interest in these
206:In Robinson’s work, the set of cubics vanishing
218:words, Robinson’s “astonishing simplification” always works.)
284:We conclude the section by returning to a subject brought up by Robinson:
311:Robinson’s example, after homogenization and this change in
931:In this section we show that Robinson’s simplification of Hilbert’s
1013:This happens in Robinson’s example: $f_{1}=x(x^{2}-1)$, $f_{2}=y(y^{2}-1)$ and $g=(x^{2}-1)(y^{2}-1)(1-x^{2}-y^{2})$.
1097:In the special case of Robinson’s example, we are able to give a much
180:of $M$ were presented by Choi and Lam [ 4 , 5 ] :
312:variables, gives a new derivation of the Choi-Lam example.
829:for some $c>0$ and both choices of sign.
952:there exists $0\neq g\in I_{2,6}(A)\smallsetminus I_{1,3}^{2}(A)$. If we can show that $g(\pi_{9})\neq 0$, then $\pm g(\pi_{9})>0$ for some choice of sign, and
958:$\pi_{9}$. Since the choice of basis for $I_{1,3}(A)$ was arbitrary, we
1251:$\Phi[c_{1},c_{2},c_{3},1]=R_{t}+\alpha(t^{3}F_{1}\pm F_{2})^{2}$ (for suitable $t,\alpha$ and choice of sign).
1621:In 1980, Choi, Lam and the author [ 6 ] studied
1982:Choi, M. D. and T. Y. Lam, An old question of
1988:Choi, M. D. and T. Y. Lam, Extremal positive
1992:Choi, M. D., T. Y. Lam and B. Reznick, Real
1997:Choi, M. D., T. Y. Lam and B. Reznick, Even
2002:Choi, M. D., T. Y. Lam and B. Reznick, Sums of
### IV.3 Position moments without a representing measure

We now construct feasible moments whose position restriction cannot be represented by a positive Borel measure on $\mathbb{R}^{4}$. Unlike the fixed-observable deformation, this construction changes only moments at the highest retained degree.

We begin with the Robinson sextic

$R(X,Y,Z)=X^{6}+Y^{6}+Z^{6}-X^{4}Y^{2}-X^{4}Z^{2}-Y^{4}X^{2}-Y^{4}Z^{2}-Z^{4}X^{2}-Z^{4}Y^{2}+3X^{2}Y^{2}Z^{2},$

(IV.13)

a standard example of a nonnegative polynomial that is not a sum of polynomial squares [ 35 , 33 ] . Its nonnegativity follows directly by setting $a=X^{2}$, $b=Y^{2}$, $c=Z^{2}$ and, by symmetry, assuming $a\geq b\geq c\geq 0$:

$R=(a-b)^{2}(a+b-c)+c(a-c)(b-c)\geq 0.$

(IV.14)

On the homogeneous sextics define a real linear functional $\lambda$ by permutation symmetry, by setting every monomial with an odd exponent to zero, and by

$\lambda(X^{6})=\frac{37}{20},\qquad\lambda(X^{4}Y^{2})=1,\qquad\lambda(X^{2}Y^{2}Z^{2})=\frac{1}{10}.$

(IV.15)

On homogeneous cubics the quadratic form $Q\mapsto\lambda(Q^{2})$ decomposes according to exponent parity. For example, on the ordered basis $\{X^{3},XY^{2},XZ^{2}\}$ the block is

$\begin{pmatrix}37/20&1&1\\
1&1&1/10\\
1&1/10&1\end{pmatrix}.$

The bases $\{Y^{3},YX^{2},YZ^{2}\}$ and $\{Z^{3},ZX^{2},ZY^{2}\}$ give the same block by permutation symmetry, while $XYZ$ gives the scalar block
[... 1439 more characters cut ...]
````

## ASSISTANT  2027-01-01T12:10:29

The literature check is still clear. Writing the proof and the other deliverables.

### TOOL CALL Bash  2027-01-01T12:12:28

````
command:
cd /WORK/PC-9017952/out; cat > proof.md <<'E'
# Momentum moments are not bounded by the degree budget

## 0. Setting and results

$H=\frac12\sum_{j=1}^d p_j^2+V(q)$, with $V$ a real polynomial of degree $D$. $W_{\le n}$ is the space of Weyl algebra elements of total degree at most $n$.
A functional $L$ on $W_{\le 2K}$ is *feasible* at level $K$ and energy $E$ if it is linear and Hermitian, $L(1)=1$, $L(A^\dagger A)\ge0$ for $\deg A\le K$,
$L([H,O])=0$ for $\deg O\le 2K-D+2$, and $L(OH)=E\,L(O)$ for $\deg O\le 2K-D$. This is exactly the relaxation of the question.
The question asks whether, for each $k\ge1$, all feasible $L$ at all levels with $2k-2\le 2K-D$ obey $L(p_j^{2k})\le C(H,E,k)<\infty$.

Let
$$R(X)=X_1^6+X_2^6+X_3^6-\sum_{i\ne j}X_i^4X_j^2+3X_1^2X_2^2X_3^2,\qquad P(X)=X_1X_2(X_1^2-X_2^2).$$
$R$ is Robinson's form. Let $T_k$ be the Chebyshev polynomial, $c_k(s,z)=z^kT_k(s/z)$ (a form of degree $k$), and
$$\varphi_k(x)=\big(3c_k(x_1,x_3),\ x_3^k-\tfrac32c_k(x_1,x_3),\ 3c_k(x_2,x_3)\big).$$
Put $F_0=R\circ\varphi_k$ (degree $6k$), $V_e=P\circ\varphi_k$ (degree $4k$), and for $\varepsilon>0$
$$F_\varepsilon=F_0+\varepsilon|q|^{6k},\qquad V_{k,\varepsilon}=F_\varepsilon+V_e .$$

**Theorem 1.** Let $k\ge1$ and $d=3$. There is $\varepsilon_k>0$ such that for every $0<\varepsilon<\varepsilon_k$ the operator $H=\frac12p^2+V_{k,\varepsilon}$ has these properties.
1. $V_{k,\varepsilon}$ has degree $D=6k$ and is bounded below. $H$ is self-adjoint with discrete spectrum.
2. Let $K=4k-1$. This is the first level with $2k-2\le 2K-D$. For every real $E$ feasible functionals exist at level $K$, and
   $\sup_L L(p_j^{2n})=\infty$ for every $j\in\{1,2,3\}$ and every $1\le n\le K$. The case $n=k$ shows that no finite $C(H,E,k)$ exists.
3. For the same $H$, no finite $C(H,E,k')$ exists for any $1\le k'\le k$ and any real $E$.

**Corollary 2.** For every $k\ge1$ and every $d\ge3$ there is such an $H$ on $L^2(\mathbb R^d)$, for every real $E$.

So the answer to the question is No for every $k$. Theorem 1 gives existence of $\varepsilon_k$ by compactness and no numerical value of it.
For $k=1$ there is also a fully explicit example with explicit functionals.

**Theorem 3.** Let $d=4$, $q=(w,x,y,z)$ and
$$V=w^4+x^2y^2+y^2z^2+z^2x^2-4wxyz+\tfrac1{20}(x^4+y^4+z^4)-\tfrac12(w^2+x^2+y^2+z^2).$$
$H=\frac12p^2+V$ is in the class. At $K=2$, for every real $E$ and every real $T\ge20+2|E|$ there is an explicit feasible $L_T$ with $L_T(p_j^2)=(E+T)/3$ for $j=1,\dots,4$.

**Conventions.** Operators are written through Weyl symbols $a(x,y)$, with $x$ for $q$ and $y$ for $p$. Hermitian elements have real symbols. The product is
$a\star b=\sum_n\frac1{n!}(\frac i2)^n(\partial_x^a\cdot\partial_y^b-\partial_y^a\cdot\partial_x^b)^n\,a\,b$, where the superscripts show on which factor a derivative acts. The $n$-th term has degree at most $\deg a+\deg b-2n$.
The *leading symbol* of $A\ne0$ is the top-degree homogeneous part of its symbol. It is multiplicative, and $A^\dagger$ has the complex conjugate symbol.
So $A^\dagger A$ has leading symbol $|a|^2=(\mathrm{Re}\,a)^2+(\mathrm{Im}\,a)^2$ with $a$ the leading symbol of $A$.
For even $M$, $\Sigma_M$ is the cone of finite sums of squares of real forms of degree $M/2$ in $(x,y)$. For odd $M$ put $\Sigma_M=\{0\}$.

## 1. The spectral hypotheses

**Lemma 1.** If $V$ is a real polynomial with $V(q)\to\infty$ as $|q|\to\infty$, then $H$ is bounded below, essentially self-adjoint on $C_c^\infty$, and has compact resolvent, hence discrete spectrum.

*Proof.* $V$ is continuous and bounded below. Essential self-adjointness for such potentials is Kato's theorem (Reed and Simon, vol. II, Theorem X.28), and compactness of the resolvent for
$V\to\infty$ is a standard theorem (Reed and Simon, vol. IV, Theorem XIII.67). $\square$

These are textbook theorems and are quoted, not proved.
For $V_{k,\varepsilon}$: $F_0\ge0$ by Lemma 5, so $V_{k,\varepsilon}\ge\varepsilon|q|^{6k}-C|q|^{4k}\to\infty$. This is part 1 of Theorem 1. The degree is exactly $6k$ because $F_\varepsilon\ge\varepsilon|q|^{6k}$ is not zero.

## 2. Duality

Fix $K$ and $H$ with $D\le 2K$. Let $X$ be the finite-dimensional real space of Hermitian elements of $W_{\le2K}$. Let $\Sigma\subset X$ be the cone of finite sums $\sum_iA_i^\dagger A_i$ with $\deg A_i\le K$. Let
$$U=\Big\{\,i[H,O_2]+\tfrac12(HO_1+O_1H)-E\,O_1\ :\ O_1,O_2\ \text{Hermitian},\ \deg O_1\le2K-D,\ \deg O_2\le2K-D+2\Big\}.$$
$U$ is a real subspace of $X$.

A Hermitian linear $L$ is the same thing as a real linear functional on $X$. It satisfies all linear constraints exactly when $L=0$ on $U$. Indeed it is enough to test Hermitian $O$, because the Hermitian and anti-Hermitian parts of $O$ have degree at most $\deg O$.
For Hermitian $O$ we have $OH=\frac12(HO+OH)-\frac12[H,O]$. So $L(OH)=E\,L(O)$ for $\deg O\le2K-D$ holds if and only if $L(\frac12(HO+OH)-EO)=0$ and $L(i[H,O])=0$, and the second condition is part of the commutator constraint.

**Lemma 2.** (a) No finite sum $\sum_iA_i^\dagger A_i$ with some $A_i\ne0$ is zero. $\Sigma$ is closed.
(b) If $\Sigma\cap U=\{0\}$, then $\Sigma+U$ is closed, and there is a feasible functional $L_*$.
(c) If $\Sigma\cap U=\{0\}$, $B\in X$, and $L(B)\le C$ for every feasible $L$, then $C\cdot1-B\in\Sigma+U$.

*Proof.* (a) Let $m$ be the largest degree of the $A_i$. The part of degree $2m$ of the symbol of the sum is $\sum|a_i|^2$ over the $A_i$ of degree $m$, which is not zero. By Carathéodory's theorem $N=\dim X$ summands are enough.
On the unit sphere of $(W_{\le K})^N$ the continuous function $(A_i)\mapsto\|\sum A_i^\dagger A_i\|$ is positive, hence at least some $c>0$. So $\sum\|A_i\|^2\le\|\sigma\|/c$ for $\sigma=\sum A_i^\dagger A_i$.
If $\sigma_n\to\sigma$ with $\sigma_n\in\Sigma$, the corresponding $N$-tuples are bounded, a subsequence converges, and $\sigma\in\Sigma$.

(b) Let $\sigma_n+u_n\to b$. If $\|\sigma_n\|$ is bounded along a subsequence, then along a further subsequence $\sigma_n\to\sigma\in\Sigma$ and $u_n\to b-\sigma\in U$, so $b\in\Sigma+U$.
Otherwise $\|\sigma_n\|\to\infty$, and along a subsequence $\sigma_n/\|\sigma_n\|\to\sigma$ with $\sigma\in\Sigma$ and $\|\sigma\|=1$, while $-u_n/\|\sigma_n\|\to\sigma$. So $0\ne\sigma\in\Sigma\cap U$, a contradiction.
For the functional, let $S$ be the convex hull of the compact set $\{A^\dagger A:\|A\|=1,\deg A\le K\}$. It is compact and convex, it lies in $\Sigma$, and $0\notin S$ by (a). So $S\cap U=\emptyset$.
Strict separation of the compact convex set $S$ from the closed convex set $U$ gives a linear $\ell$ and a number $c$ with $\ell\ge c$ on $S$ and $\ell<c$ on $U$. As $U$ is a subspace, $\ell=0$ on $U$, so $c>0$. Then $\ell(A^\dagger A)>0$ for all $A\ne0$, in particular $\ell(1)>0$. Put $L_*=\ell/\ell(1)$.

(c) Suppose $C-B\notin\Sigma+U$. This set is a closed convex cone, so there is a linear $\ell$ with $\ell\ge0$ on $\Sigma+U$ and $\ell(C-B)<0$. Then $\ell=0$ on $U$ and $\ell(1)\ge0$.
If $\ell(1)>0$, then $\ell/\ell(1)$ is feasible and has value larger than $C$ on $B$. If $\ell(1)=0$, then $\ell(B)>0$, and $L_*+t\ell$ is feasible for all $t\ge0$ with $(L_*+t\ell)(B)\to\infty$. Both contradict the assumption. $\square$

**Time reversal.** Let $\tau$ be the antilinear map that acts on symbols by $a(x,y)\mapsto\overline{a(x,-y)}$. It satisfies $\tau(AB)=\tau(A)\tau(B)$, commutes with $\dagger$, preserves degrees and fixes $H$. So $\tau\Sigma=\Sigma$.
Also $\tau(i[H,O_2])=i[H,-\tau O_2]$, so $\tau U=U$. Let $U^+$ be the set of elements of $U$ that have a representation with $O_1$ even in $y$ and $O_2$ odd in $y$. For $u\in U$ we have $\frac12(u+\tau u)\in U^+$.

## 3. The Euler relation in the Weyl calculus

Let $d=3$ (only $d\ge2$ is used in this section and the next one). Put $t=x\cdot y$. For a polynomial $G(x,t)$ let $\partial_tG$ be the derivative in the second argument.
For an integer $n\ge0$ define the real polynomials
$$\alpha_n(s)=i\big[(1+\tfrac{is}2)^n-(1-\tfrac{is}2)^n\big]=-ns+O(s^3),\qquad \beta_n(s)=\tfrac12\big[(1+\tfrac{is}2)^n+(1-\tfrac{is}2)^n\big]=1+O(s^2),$$
and the real formal power series $\mu(s)=-\alpha_D(s)/\beta_D(s)=Ds+O(s^3)$, which is odd in $s$.

**Lemma 3.** Let $f(x)$ be a form of degree $n$, and let $O_2=G(x,t)$ and $O_1=G_1(x,t)$ be polynomials. Then
$i[f,O_2]=f\,\alpha_n(\partial_t)G$ and $\frac12(fO_1+O_1f)=f\,\beta_n(\partial_t)G_1$ as symbols.
In particular, for $n=D$ and $O_1=\mu(\partial_t)G$ the sum $i[f,O_2]+\frac12(fO_1+O_1f)$ is zero. For $n=e$ and the same $O_1$ it equals $f\cdot\big((D-e)\partial_tG+\sum_{j\ge3\text{ odd}}c_j\partial_t^jG\big)$ with real constants $c_j$.

*Proof.* $f$ does not depend on $y$, so $f\star O=\sum_j\frac1{j!}(\frac i2)^j\sum_{i_1..i_j}\partial_{x_{i_1}}\!\cdots\partial_{x_{i_j}}f\ \partial_{y_{i_1}}\!\cdots\partial_{y_{i_j}}O$, and $O\star f$ is the same with $-\frac i2$.
For $O=G(x,x\cdot y)$ the $y$ derivatives give $x_{i_1}\cdots x_{i_j}\partial_t^jG$. By Euler's relation $\sum x_{i_1}\cdots x_{i_j}\partial_{i_1}\cdots\partial_{i_j}f=n(n-1)\cdots(n-j+1)f$.
So $f\star O=f\,(1+\frac i2\partial_t)^nG$ and $O\star f=f\,(1-\frac i2\partial_t)^nG$. This gives both formulas.
The operator $\partial_t$ is nilpotent on polynomials, so $\mu(\partial_t)G$ is a polynomial. For $n=D$ we get $f(\alpha_D+\beta_D\mu)(\partial_t)G=0$.
For $n=e$ the series $\alpha_e+\beta_e\mu$ is odd with linear coefficient $D-e$. $\square$

Give $x$ the degree 1 and $t$ the degree 2. If $G$ is homogeneous of degree $r$, then $\mu(\partial_t)G=D\partial_tG+(\text{terms of degree}\le r-6)$.

**Lemma 4.** Let $V=F+V_e$ with forms $F$ of degree $D$ and $V_e$ of degree $e$, where $2<e<D$. Let $2K-D=2k-2$. Let $0\ne u\in U^+$. Then the leading symbol of $u$ is of the form
$$\nabla F\cdot v+(D-e)V_e\,h,$$
where $v=(v_1,v_2,v_3)$ is a triple of forms in $(x,y)$ of one degree, at most $2k-1$, where $h$ is a form in $(x,y)$ of degree at most $2k-2$, and $(v,h)\ne(0,0)$. This holds provided that this expression is not zero for any nonzero $(v,h)$ with these degrees and with both terms of equal degree.
The degree of the leading symbol is then at least $\min(D-1,e)$.

*Proof.* Let $u$ come from $(O_1,O_2)$ with $O_1$ even and $O_2$ odd in $y$. Let $Q_r$ be the space of pairs of forms $(O_1,O_2)$ of degrees $(r-2,r)$ with these parities, $1\le r\le2k$, with $O_1=0$ for $r=1$. For $r=0$ there is nothing, since $O_2$ is odd in $y$.
Define $\lambda_r(O_1,O_2)=\frac xDO_1-\partial_yO_2$, a triple of forms of degree $r-1$.

*Kernel of $\lambda_r$.* Suppose $x_iO_1=D\,\partial_{y_i}O_2$ for all $i$. Let $O_1^{(j-1)}$ and $O_2^{(j)}$ be the parts of degree $j-1$ and $j$ in $y$. Multiply by $y_i$ and sum. This gives $tO_1^{(j-1)}=Dj\,O_2^{(j)}$.
Insert this into the relation. The result is $t\,\partial_{y_i}O_1^{(j-1)}=(j-1)x_iO_1^{(j-1)}$.
We claim $O_1^{(j-1)}=c(x)t^{j-1}$ for a polynomial $c$. Suppose that $g$ has degree $m$ in $y$ and $t\,\partial_{y_i}g=m\,x_ig$ for all $i$. If $m=0$ there is nothing to prove. If $m\ge1$, then $t$ divides $x_ig$. Since $t$ is irreducible for $d\ge2$ and does not divide $x_i$, $g=tg'$.
Then $t x_ig'+t^2\partial_{y_i}g'=m\,x_itg'$, so $t\partial_{y_i}g'=(m-1)x_ig'$, and induction on $m$ applies.
So $O_2=G(x,t)$ with $G=\sum_jc_jt^j/(Dj)$ and $O_1=D\,\partial_tG$, where $G$ is a polynomial, homogeneous of degree $r$, and odd in $t$ because $O_2$ is odd in $y$.

*Decomposition.* Choose a complement $C_r$ of $\ker\lambda_r$ in $Q_r$. For $G$ as above put $\mathcal E(G)=(\mu(\partial_t)G,\,G)$. Its part of degree $(r-2,r)$ is $(D\partial_tG,G)$, and its remaining part has lower degree and the same parities.
Working down from the top degree, every admissible pair is $\sum_r(\mathcal E(G_r)+c_r)$ with $c_r\in C_r$ and $G_r$ as above. Since $u\ne0$, some $G_r$ or $c_r$ is not zero.

*Contribution of $c_r=(O_1,O_2)\ne0$.* The term of first order in $\partial_y$ of $i[F,O_2]$ is $-\nabla F\cdot\partial_yO_2$, and the term of order zero of $\frac12(FO_1+O_1F)$ is $FO_1=\frac1D(x\cdot\nabla F)O_1$. Their sum is $\nabla F\cdot v$ with $v=\lambda_r(c_r)\ne0$. Its degree is $D+r-2$.
All other terms have lower degree. The higher terms with $F$ have degree at most $D+r-6$. Those with $V_e$ have degree at most $e+r-2$. Those with $\frac12y^2$ have degree at most $r$. The term $EO_1$ has degree $r-2$.

*Contribution of $\mathcal E(G_r)$ with $G_r\ne0$.* By Lemma 3 the terms with $F$ cancel exactly. The terms with $V_e$ give $(D-e)V_e\,\partial_tG_r$ of degree $e+r-2$ and terms of degree at most $e+r-6$.
The terms with $\frac12y^2$ have degree at most $r<e+r-2$, and $EO_1$ has degree at most $r-2$. Here $h=\partial_tG_r\ne0$, because $G_r\ne0$ is odd in $t$. Its degree is $r-2\le2k-2$.

Let $M$ be the largest of the numbers $D+r-2$ with $c_r\ne0$ and $e+r-2$ with $G_r\ne0$. The part of degree $M$ of $u$ is $\nabla F\cdot v+(D-e)V_eh$ with $(v,h)\ne(0,0)$, where $v$ comes from $r=M-D+2$ and $h$ from $r=M-e+2$.
By the proviso it is not zero, so it is the leading symbol. A nonzero $v$ needs $r\ge1$, so $M\ge D-1$. A nonzero $h$ needs $r\ge2$, so $M\ge e$. $\square$

**Remark (degrees do not mix).** For $D=6k$ and $e=4k$ a nonzero $v$ has $M\ge6k-1$ and a nonzero $h$ has $M\le e+2k-2=6k-2$. So the leading symbol is either $\nabla F\cdot v$ with $v\ne0$ or $2kV_eh$ with $h\ne0$.

## 4. Robinson's form

Let $Z$ be the set of the ten points $(1,\pm1,\pm1)$, $(-1,1,1)$ (with $(1,-1,-1)$ left out, as it is the negative of $(-1,1,1)$), $(1,\pm1,0)$, $(1,0,\pm1)$, $(0,1,\pm1)$.

**Lemma 5.** (a) $R\ge0$, and $R=P=0$ on $Z$. (b) A form of degree at most 3 that vanishes on $Z$ is zero.
(c) If $w_1,w_2,w_3$ are forms of one degree at most 2 with $\sum w_i\partial_iR=0$, then all $w_i=0$.

*Proof.* (a) With $a=X_1^2$, $b=X_2^2$, $c=X_3^2$ we have $R=a(a-b)(a-c)+b(b-a)(b-c)+c(c-a)(c-b)$. This is symmetric. For $a\ge b\ge c\ge0$ it equals
$(a-b)\,[a(a-c)-b(b-c)]+c(a-c)(b-c)\ge0$. It vanishes when $a=b=c$, and when two of the numbers are equal and the third is zero. $P$ vanishes when $X_1X_2=0$ or $X_1^2=X_2^2$.

(b) Multiplying by a power of $X_1$, of $X_2$ and of $X_3$ shows that it is enough to treat degree 3. Up to signs, $Z$ is invariant under all changes of signs of coordinates. So for a cubic $h$ vanishing on $Z$, each component of $h$ of fixed parity in each variable vanishes on $Z$.
The component $cX_1X_2X_3$ has $c=0$ by the point $(1,1,1)$. The component $X_1(\alpha X_1^2+\beta X_2^2+\gamma X_3^2)$ at $(1,1,0)$, $(1,0,1)$, $(1,1,1)$ gives $\alpha+\beta=0$, $\alpha+\gamma=0$, $\alpha+\beta+\gamma=0$, so all three are zero. The other two components follow by symmetry.

(c) It is enough to treat degree 2, by multiplying with powers of $X_1$. We have $\partial_iR=2X_iq_i$ with $q_1=3a^2-2a(b+c)-b^2-c^2+3bc$ and $q_2,q_3$ by symmetry. Put $g_i=X_iw_i$, a cubic divisible by $X_i$. Then $\sum g_iq_i=0$.
The $q_i$ are even in each variable, so the relation holds for each parity component of $(g_1,g_2,g_3)$.
Parity of $X_1X_2X_3$: $g_i=c_iX_1X_2X_3$ and $\sum c_iq_i=0$. The coefficients of $a^2,b^2,c^2$ give $4c_i-(c_1+c_2+c_3)=0$ for each $i$. Summing gives $c_1+c_2+c_3=0$, so $c_i=0$.
Parity of $X_1$: $g_1=X_1(\alpha_0a+\alpha_1b+\alpha_2c)$, and divisibility gives $g_2=X_1\beta b$ and $g_3=X_1\gamma c$. So $(\alpha_0a+\alpha_1b+\alpha_2c)q_1+\beta bq_2+\gamma cq_3=0$.
The coefficient of $a^3$ is $3\alpha_0$, so $\alpha_0=0$. The coefficient of $a^2b$ is $3\alpha_1-\beta$ and the coefficient of $b^3$ is $-\alpha_1+3\beta$, so $\alpha_1=\beta=0$. In the same way $\alpha_2=\gamma=0$. The other two parities follow by symmetry. $\square$

## 5. Pullback by the Chebyshev map

**Freeness.** Let $\hat\varphi=(c_k(x_1,x_3),c_k(x_2,x_3),x_3^k)$. As a polynomial in $x_1$, $c_k(x_1,x_3)$ has degree $k$ and the constant leading coefficient $2^{k-1}$.
Repeated division with remainder shows that every polynomial in $x_1$ over $\mathbb R[x_2,x_3]$ is in a unique way $\sum_{0\le a<k}\sum_jb_{aj}c_k(x_1,x_3)^jx_1^a$ with $b_{aj}\in\mathbb R[x_2,x_3]$.
The same in $x_2$ over $\mathbb R[x_3]$, and sorting the powers of $x_3$ modulo $k$, show that every $f\in\mathbb R[x]$ is in a unique way
$$f=\sum_{a\in\{0,\dots,k-1\}^3}g_a(\hat\varphi)\,x^a,\qquad g_a\in\mathbb R[Y_1,Y_2,Y_3].$$
$\varphi_k$ is an invertible linear image of $\hat\varphi$, so the same holds with $\varphi=\varphi_k$ in place of $\hat\varphi$. The entries of $\varphi$ are forms of degree $k$. By uniqueness, if $f$ is a form of degree $n$, then $g_a$ is a form of degree $(n-|a|)/k$, and $g_a=0$ when this is not a nonnegative integer.

**The points.** For $\zeta\in Z$ the number $\lambda=\zeta_1+2\zeta_2$ is one of $\pm1,2,3$, so $|\lambda|\ge1$. Put $\alpha=\frac{2\zeta_1}{3\lambda}$ and $\beta=\frac{2\zeta_3}{3\lambda}$. Then $|\alpha|,|\beta|\le\frac23<1$, so $T_k(s)=\alpha$ has $k$ distinct real solutions $s$ and $T_k(s')=\beta$ has $k$ distinct real solutions $s'$.
For each pair, $\varphi(s,s',1)=(3\alpha,1-\tfrac32\alpha,3\beta)=\frac2\lambda\zeta$. Let $Z_k$ be the set of all these points $(s,s',1)$. Since $R$ and $P$ are forms, $F_0=V_e=0$ on $Z_k$. Since $F_0\ge0$, also $\nabla F_0=0$ on $Z_k$.

**Lemma 6.** A form $h\in\mathbb R[x]$ of degree $n\le4k-1$ that vanishes on $Z_k$ is zero.

*Proof.* Write $h=\sum_ag_a(\varphi)x^a$. For given $a_1,a_2$ at most one $a_3\in\{0,\dots,k-1\}$ has $n-|a|$ divisible by $k$. Call the corresponding form $g_{a_1a_2}$ (zero if its degree would be negative). Its degree is at most $(4k-1)/k<4$, so at most 3.
For $\zeta\in Z$ and the $k^2$ points above it, $0=h(s,s',1)=\sum_{a_1,a_2<k}g_{a_1a_2}(\tfrac2\lambda\zeta)\,s^{a_1}s'^{a_2}$. This polynomial in $(s,s')$ has degree below $k$ in each variable and vanishes on a $k\times k$ grid, so all its coefficients are zero. Hence $g_{a_1a_2}(\zeta)=0$ for all $\zeta\in Z$, and $g_{a_1a_2}=0$ by Lemma 5(b). $\square$

**Lemma 7.** If $v=(v_1,v_2,v_3)$ is a triple of forms in $\mathbb R[x]$ of one degree at most $2k-1$ and $\nabla F_0\cdot v=0$, then $v=0$.

*Proof.* By the chain rule $\nabla F_0\cdot v=\sum_i(\partial_iR)(\varphi)\,w_i$ with $w=(D\varphi)v$, where $D\varphi$ is the Jacobian matrix. The $w_i$ are forms of one degree at most $3k-2$. Write $w_i=\sum_aw_{i,a}(\varphi)x^a$. The degree of $w_{i,a}$ is at most $(3k-2)/k<3$, so at most 2.
By uniqueness of the expansion $\sum_i\partial_iR\cdot w_{i,a}=0$ in $\mathbb R[Y]$ for each $a$, so $w_{i,a}=0$ by Lemma 5(c), and $w=0$.
The determinant of $D\varphi$ is a nonzero constant times $\partial_{x_1}c_k(x_1,x_3)\,\partial_{x_2}c_k(x_2,x_3)\,x_3^{k-1}$, which is not the zero polynomial. So $v=0$. $\square$

**Lemma 8.** There is $\varepsilon_k>0$ such that for $0\le\varepsilon<\varepsilon_k$ the following hold.
(a) If $v\ne0$ is a triple of forms in $(x,y)$ of one degree at most $2k-1$, then $\nabla F_\varepsilon\cdot v$ is not in $\Sigma_M$, $M$ its formal degree. In particular it is not zero.
(b) If $h\ne0$ is a form in $(x,y)$ of degree at most $2k-2$, then $V_eh\notin\Sigma_M$, $M=4k+\deg h$. In particular it is not zero.

*Proof.* Let $K=4k-1$. First a general remark. Let $M\le2K$ be even and let $g=\sum_ia_i^2\in\Sigma_M$ satisfy $g(z,y)=0$ for all $z\in Z_k$ and $y\in\mathbb R^3$. Then $a_i(z,y)=0$ for these $(z,y)$. Each coefficient of $a_i$ as a polynomial in $y$ is a form in $x$ of degree at most $M/2\le K$ that vanishes on $Z_k$. By Lemma 6 it is zero. So $g=0$.

(b) $V_eh$ vanishes at $(z,y)$ for $z\in Z_k$, and $M\le6k-2\le2K$. If $V_eh\in\Sigma_M$, then $V_eh=0$ (for odd $M$ by definition of $\Sigma_M$). But $V_e=P\circ\varphi\ne0$, because $P\ne0$ and the entries of $\varphi$ are algebraically independent (freeness). So $h=0$.

(a) Let $n=\deg v\in\{0,\dots,2k-1\}$ and $M=6k-1+n\le8k-2=2K$. First let $\varepsilon=0$. $\nabla F_0\cdot v$ vanishes at $(z,y)$ for $z\in Z_k$. If it is in $\Sigma_M$, it is zero. Comparing coefficients of monomials in $y$ and using Lemma 7 for each of them gives $v=0$.
Now suppose that for some $n$ there are $\varepsilon_m\to0$ and $v_m$ with $\|v_m\|=1$ and $\nabla F_{\varepsilon_m}\cdot v_m\in\Sigma_M$. Along a subsequence $v_m\to v$ with $\|v\|=1$. $\Sigma_M$ is closed (the proof of Lemma 2(a) applies word for word), so $\nabla F_0\cdot v\in\Sigma_M$, which contradicts the case $\varepsilon=0$.
So each of the $2k$ values of $n$ has a positive threshold. Let $\varepsilon_k$ be the smallest one. $\square$

## 6. Proof of Theorem 1

Part 1 was shown in Section 1. Let $0<\varepsilon<\varepsilon_k$, $D=6k$, $e=4k$, $K=4k-1$. Then $2K-D=2k-2$ and $2K-D+2=2k$. A level with $2k-2\le2K'-6k$ has $K'\ge4k-1$, so $K$ is the first one. Let $E$ be real.

*Key statement.* Every nonzero $u\in U^+$ has a leading symbol of degree at least 4 that is not in any $\Sigma_M$. Indeed Lemma 8 and the remark after Lemma 4 show that the proviso of Lemma 4 holds. So the leading symbol is $\nabla F_\varepsilon\cdot v$ with $v\ne0$ or $2kV_eh$ with $h\ne0$, and neither is in $\Sigma_M$ by Lemma 8. Its degree is at least $\min(6k-1,4k)\ge4$.

*$\Sigma\cap U=\{0\}$.* Let $\sigma\in\Sigma\cap U$. Then $\bar\sigma=\frac12(\sigma+\tau\sigma)\in\Sigma\cap U^+$. The leading symbol of a nonzero element of $\Sigma$ is in some $\Sigma_M$, by the proof of Lemma 2(a). So $\bar\sigma=0$, hence $\sigma+\tau\sigma=0$ with both terms in $\Sigma$, and $\sigma=0$ by Lemma 2(a).
By Lemma 2(b) feasible functionals exist.

*Unboundedness for $n=1$.* Suppose $L(p_j^2)\le C$ for all feasible $L$. By Lemma 2(c), $C-p_j^2=\sigma-u$ with $\sigma\in\Sigma$ and $u\in U$. Apply $\frac12(1+\tau)$. This gives $\bar\sigma=C-p_j^2+\bar u$ with $\bar\sigma\in\Sigma$ and $\bar u\in U^+$.
If $\bar u\ne0$, its degree is at least 4, so $\bar\sigma$ is not zero and has the leading symbol of $\bar u$, which is in no $\Sigma_M$. This is a contradiction. If $\bar u=0$, the leading symbol of $\bar\sigma$ is $-y_j^2$, which is not a sum of squares. This is a contradiction too.

*Higher moments.* Put $s_n=L(p_j^{2n})$ for $0\le n\le K$. For $1\le n\le K-1$ the Cauchy-Schwarz inequality for the positive form $(A,B)\mapsto L(A^\dagger B)$ on $W_{\le K}$ gives $s_n^2=L(p_j^{n-1}p_j^{n+1})^2\le s_{n-1}s_{n+1}$. With $s_0=1$ this gives $s_n\ge s_1^n$ by induction
(if $s_1>0$, then all $s_n>0$ and the ratios $s_{n+1}/s_n$ do not decrease, starting from $s_1$). So $\sup_LL(p_j^{2n})=\infty$ for $1\le n\le K$. As $k\le4k-1$, this contains $n=k$.

*Part 3.* Let $1\le k'\le k$ and $K'=3k+k'-1\le K$. This is the first level with $2k'-2\le2K'-D$. The restriction of a feasible $L$ from $W_{\le2K}$ to $W_{\le2K'}$ is feasible at level $K'$, because the constraints at level $K'$ are among those at level $K$. Since $k'\le K'$, the restricted functionals have unbounded $L(p_j^{2k'})$. $\square$

*Proof of Corollary 2.* Let $d>3$, $H_3$ as in Theorem 1, $h=\frac12\sum_{j=4}^d(p_j^2+q_j^2)$ and $H=H_3+h$. The potential has degree $6k$ and tends to infinity, so Lemma 1 applies. Let $L'$ be the expectation in the ground state of $h$, with energy $e_0=(d-3)/2$.
Let $L_3$ be feasible for $H_3$ at level $K=4k-1$ and energy $E-e_0$. Define $L$ on $W_{\le2K}$ by $L(BC)=L_3(B)L'(C)$, where $B$ is in the first three and $C$ in the other degrees of freedom. $L$ is Hermitian and $L(1)=1$.
*Positivity.* Write $A=\sum_\nu B_\nu C_\nu$ with $\deg A\le K$ and $C_\nu$ distinct Weyl-ordered monomials. Then $\deg B_\nu\le K$. The matrix $L'(C_\nu^\dagger C_\kappa)$ is positive semidefinite, so it is $\sum_r\overline{g_{r\nu}}g_{r\kappa}$, and $L(A^\dagger A)=\sum_rL_3\big((\sum_\nu g_{r\nu}B_\nu)^\dagger(\sum_\kappa g_{r\kappa}B_\kappa)\big)\ge0$.
*Constraints.* For $O=BC$ with $\deg O\le2k$, $L([H,O])=L_3([H_3,B])L'(C)+L_3(B)L'([h,C])=0$. For $\deg O\le2k-2$, $L(OH)=L_3(BH_3)L'(C)+L_3(B)L'(Ch)=(E-e_0+e_0)L(O)$.
So $L$ is feasible for $H$ at energy $E$, and $L(p_1^{2k})=L_3(p_1^{2k})$ is unbounded by Theorem 1. $\square$

## 7. Proof of Theorem 3

**The class.** By the inequality of arithmetic and geometric means $w^4+x^2y^2+y^2z^2+z^2x^2\ge4|wxyz|$. So the quartic part $F$ of $V$ is at least $\frac1{20}(x^4+y^4+z^4)$. If $F=0$, then $x=y=z=0$, and then $w=0$. So $F\ge\kappa|q|^4$ with $\kappa>0$, $V\to\infty$, and Lemma 1 applies.

**The functional.** Put $P=(E+T)/3$, $\delta=(P+T)/4$, $S=20T^2$, $m=\frac32S$. Let $\ell$ be the linear functional on polynomials in $q$ of degree at most 4 that is zero on all monomials except
$\ell(1)=1$, $\ell(q_j^2)=T$, $\ell(w^4)=m+\delta$, $\ell(x^4)=\ell(y^4)=\ell(z^4)=10S$, $\ell(w^2x^2)=\ell(w^2y^2)=\ell(w^2z^2)=\frac{47}{20}S$, $\ell(x^2y^2)=\ell(y^2z^2)=\ell(z^2x^2)=S+\delta$, $\ell(wxyz)=m$.
On Weyl symbols of degree at most 4 let $L=\ell\otimes\gamma_P$, where $\gamma_P$ is the expectation over independent centred Gaussian $y_j$ with variance $P$. $L$ is Hermitian, $L(1)=1$ and $L(p_j^2)=P=(E+T)/3$.

**Linear constraints.** $K=2$ and $D=4$, so $\deg O\le2$ in the commutator and $O$ is constant in the energy constraint. For $\deg O\le2$ the symbol of $i[H,O]$ is $y\cdot\partial_xO-\nabla V\cdot\partial_yO$, without corrections, since these contain third derivatives of $O$.
- $O=q_j$, $p_ip_j$, $q_iq_j$: the symbols $y_j$, $-(\partial_iV)y_j-(\partial_jV)y_i$, $x_iy_j+x_jy_i$ are odd in $y$, so $L=0$. $O=p_j$: the symbol $-\partial_jV$ is odd in $q$, so $L=0$.
- $O=q_ip_j$ (symmetrised): the symbol is $y_iy_j-q_i\partial_jV$. For $i\ne j$, each monomial of $q_i\partial_jV$ is either odd in exactly the variables $i$ and $j$, or has the exponents $2,0,1,1$. On all of these $\ell=0$, and $\gamma_P(y_iy_j)=0$.
  For $i=j$ and the variable $w$: $\ell(w\partial_wV)=4\ell(w^4)-4m-T=4\delta-T=P$. For $x$: $\ell(x\partial_xV)=4(S+\delta)-4m+\frac15\cdot10S-T=4\delta-T=P$. The same holds for $y$ and $z$.
- Energy: $L(H)=2P+(m+\delta)+3(S+\delta)-4m+\frac3{20}10S-2T=2P+4\delta-2T=3P-T=E$.

**Reduction of positivity to $q$.** Let $T\ge20+2|E|$. Then $|E|<T/2$, so $T/6\le P\le T/2$. Put $\sigma^2=1/(4P)$. For $r\in\mathbb R^4$ let $\psi_r$ be the product Gaussian state centred at $r$ with position variance $\sigma^2$ and zero mean momentum. It is a pure state with momentum variance $1/(4\sigma^2)=P$.
For an element $A$ with symbol $a$, $\langle\psi_r,A\psi_r\rangle$ is the average of $a(r+\sigma g,\sqrt Pg')$ over independent standard Gaussian $g,g'$. Define $\ell'(f)=\ell(e^{-\sigma^2\Delta/2}f)$ for $\deg f\le4$. Since $f\mapsto\mathbb E f(\cdot+\sigma g)$ is $e^{\sigma^2\Delta/2}$, we get $L(A)=\ell'\big(r\mapsto\langle\psi_r,A\psi_r\rangle\big)$ for all $A\in W_{\le4}$.
Let $\deg A\le2$. We have $p_j\psi_r=\frac{i(q_j-r_j)}{2\sigma^2}\psi_r$ and $q_j=r_j+(q_j-r_j)$. So $A\psi_r=\sum_\nu c_\nu(r)\phi^{(r)}_\nu$, a finite sum, where $\phi_\nu^{(r)}$ is the Hermite orthonormal basis translated to $r$ and $c_\nu$ is a complex polynomial of degree at most 2. Hence $L(A^\dagger A)=\sum_\nu\ell'(|c_\nu|^2)$.
So it is enough that $\ell'(f^2)\ge0$ for real $f$ with $\deg f\le2$.

**Positivity of $\ell'$.** We have $\ell'(1)=1$, $\ell'(q_j^2)=T-\sigma^2$, $\ell'(q_j^4)=\ell(q_j^4)-6\sigma^2T+3\sigma^4$, $\ell'(q_i^2q_j^2)=\ell(q_i^2q_j^2)-2\sigma^2T+\sigma^4$ for $i\neq j$, $\ell'(wxyz)=m$, and $\ell'=0$ on all other monomials.
The bounds on $P$ give $\frac12\le\sigma^2T\le\frac32$ and $\delta\le\frac38T$. Also $S\ge8000$ and $T/S=1/(20T)\le1/400$. Since $\sigma^2\le\frac3{40}$, $-2\sigma^2T+\sigma^4<0$.
The moment matrix of $\ell'$ on monomials of degree at most 2 splits into these blocks.
1. The entries $\ell'(q_j^2)=T-\sigma^2>0$.
2. The pairs $(wx,yz)$, $(wy,xz)$, $(wz,xy)$. The diagonal entries are at least $S(\frac{47}{20}-\frac3{8000})$ and $S(1-\frac3{8000})$, and the off-diagonal entry is $\frac32S$. The product of the first two is larger than $2.348\,S^2>\frac94S^2$. So the blocks are positive definite.
3. The block on $(1,w^2,x^2,y^2,z^2)$. Subtract the contribution of the first row. Each entry of the remaining $4\times4$ block loses $\theta S$ with $\theta=(T-\sigma^2)^2/S=\frac1{20}(1-\sigma^2/T)^2$. As $\sigma^2/T\le\frac3{2T^2}\le\frac3{800}$, $\theta_0\le\theta\le\frac1{20}$ with $\theta_0=\frac1{20}(1-\frac3{800})^2$.
   In units of $S$ the block has the entry $a$ for $w^2$, the entries $b$ between $w^2$ and the others, $g$ on the other diagonal places and $h$ on the other off-diagonal places, with
   $a\ge\frac32-\frac9{8000}-\frac1{20}$, $0<b\le\frac{47}{20}-\theta_0$, $g\ge10-\frac9{8000}-\frac1{20}$, $1-\frac3{8000}-\frac1{20}\le h\le1+\frac3{3200}-\theta_0$.
   On vectors $(0,\xi)$ with $\sum\xi_i=0$ the block acts as $g-h>0$. On the span of $w^2$ and $(x^2+y^2+z^2)/\sqrt3$ it is the matrix with diagonal $a$, $g+2h$ and off-diagonal $\sqrt3\,b$. It is positive definite because $a(g+2h)>17.16>15.88>3b^2$.

So $\ell'(f^2)>0$ for all real $f\ne0$ with $\deg f\le2$, and $L=L_T$ is feasible. $\square$

Since $L_T(p_j^2)=(E+T)/3\to\infty$, no finite $C(H,E,1)$ exists for this $H$.

## 8. What was checked by computer

- `verify.py` checks in exact arithmetic: the identities and rank statements of Lemma 5, Lemmas 6 and 7 for $k=1,2,3,4$ (ranks modulo a prime, which are lower bounds for the true ranks), Lemmas 3 and 4 for all operator pairs in the budget at $k=1,2$ and for $G$ with $t^3$ and $t^5$,
  the inequalities at the end of Section 7, and the complete feasibility of $L_T$ at four pairs $(E,T)$ with the full $45\times45$ moment matrix.
- It also checks an explicit sextic at $k=1$, $d=3$, $K=3$: $V=R(q)+\frac1{100}|q|^6+P(q)$. Exact rational functionals at three pairs $(E,T)$ satisfy all constraints, have a positive definite $84\times84$ moment matrix, and have $L(p_j^2)=T$. This shows feasible points with large moments, not a statement for all $T$.
- `src/numeric_k2.py` is a floating-point test at $k=2$ ($D=12$, $K=7$, $\varepsilon|q|^{12}$ with $\varepsilon$ from $10^{-12}$ to $10^{-6}$). It builds functionals that solve the constraint rows that are even under $(q,p)\to(-q,-p)$ and under time reversal (the others vanish by symmetry). The full moment matrix of size 1716, scaled to unit diagonal, has smallest eigenvalue about $10^{-6}$, and $L(p_j^2)\approx3.3\cdot10^5$.
  This is evidence only. The proof does not use it.

## 9. Relation to earlier work and limits

- Keren (arXiv 2608.07047) states the bound as the first half of Conjecture 1 and proves the case $d=2$, $V$ quartic, $K=3$, $k=2$ (Proposition 1) from a sum-of-squares decomposition of $V-\min V$. Zhou and Keren (arXiv 2610.07775, Lemma III.1) prove the bound in the whole range $k\le K-D/2+1$ under three sum-of-squares hypotheses.
  Theorems 1 and 3 do not contradict these results. If the hypothesis (III.1) of that lemma held for our potentials, $\langle H\rangle=E$ alone would bound $L(p_j^2)$. So it fails for them. The sum-of-squares hypothesis cannot simply be dropped.
- Known ingredients: Robinson's form and its ten zeros, the quartic form of Choi and Lam behind Theorem 3 (see Reznick, arXiv 0707.2156, Section 1), separation arguments for cones of sums of squares, and Gaussian states.
- The potential depends on $k$. We do not give one $H$ for which the bound fails for all $k$ at once. Part 3 gives one $H$ for all $k'\le k$.
- Dimensions 1 and 2 are not treated.
E
grep -n ";" proof.md | head; date -u

description:
Write the full proof document
````

### TOOL RESULT  2027-01-01T12:12:28

````
Fri Jan  1 12:12:28 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:13:13

````
command:
cd /WORK/PC-9017952/out; /PYTHON/bin/python3 - <<'E'
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
sub('proof.md',[
("Let $Z$ be the set of the ten points $(1,\\pm1,\\pm1)$, $(-1,1,1)$ (with $(1,-1,-1)$ left out, as it is the negative of $(-1,1,1)$), $(1,\\pm1,0)$, $(1,0,\\pm1)$, $(0,1,\\pm1)$.",
 "Let $Z$ be the set of the ten points $(1,\\pm1,\\pm1)$, $(1,\\pm1,0)$, $(1,0,\\pm1)$, $(0,1,\\pm1)$. (The checker uses $(-1,1,1)$ in place of its negative $(1,-1,-1)$.)"),
("Multiplying by a power of $X_1$, of $X_2$ and of $X_3$ shows that it is enough to treat degree 3.","Multiplying by a power of $X_1$ shows that it is enough to treat degree 3."),
("is one of $\\pm1,2,3$","is one of $-1,1,2,3$"),
])
sub('verify.py',[
("(all facts on the Robinson form, and Lemmas 5 and 6 for k=1,2,3,4)","(Lemma 5 on the Robinson form, and Lemmas 6 and 7 for k=1,2,3,4)"),
("cls.setdefault(tuple((o[j] + o[j + d]) % 2 for j in range(d)) if d == 0 else n % 2, []).append(o)","cls.setdefault(n % 2, []).append(o)"),
("kernel is exactly the %d Euler pairs, their","kernel dimension equals the number %d of Euler pairs, their"),
])
E
cp ../runs/k2_1_1000000_1000000_1.log runs/numeric_k2_eps1e-6.log; cp ../runs/k2_1_1000000000000_1000000_1.log runs/numeric_k2_eps1e-12.log
mv src/search_B.py ../runs/; rm -f runs/job.log
cat > README.md <<'E'
# No: for every k the eigenstate equations fail to bound the momentum moments within their degree budget

**Result.** For every integer $k\ge1$ (and every dimension $d\ge3$) there is a Hamiltonian $H=\frac12p^2+V$ with polynomial $V\to\infty$, hence bounded below with discrete spectrum, such that for every real $E$ the feasible functionals at the
first admissible level $K=D/2+k-1$ have unbounded $L(p_1^{2k})$. In $d=3$ even $L(p_j^2)$ is unbounded there, for each $j$. So no finite $C(H,E,k)$ exists, and the first half of Conjecture 1 of Keren (arXiv 2608.07047) is false as stated, for every $k$.

The potential in $d=3$ is $V=R(\varphi_k)+\varepsilon|q|^{6k}+P(\varphi_k)$. Here $R$ is Robinson's nonnegative sextic, $\varphi_k$ is a map built from the Chebyshev polynomial $T_k$, $P=X_1X_2(X_1^2-X_2^2)$, and $\varepsilon>0$ is small. $D=6k$ and $K=4k-1$.

**Why it happens.** If the bound held, duality would give an identity $C-p_j^2=\sum A^\dagger A-(\text{constraints})$. The leading symbol of every constraint operator is $\nabla F\cdot v$ or $V_eh$. Both vanish at the zeros of $R(\varphi_k)$ when $\varepsilon=0$.
These zeros lie on no form of degree $K$, so such a symbol is never a sum of squares, and this persists for small $\varepsilon$.

## Claims

1. **Main theorem.** The statement above, for all $k\ge1$, all $d\ge3$ and all real $E$. The same $H$ also fails for all $k'\le k$. Proved in `proof.md` (Theorem 1, Corollary 2). The checker tests the finite algebraic inputs for $k=1,2,3,4$.
2. **Leading symbols.** The Euler relation $q\cdot\nabla F=DF$ lifts to an exact cancellation in the Weyl algebra, and the remaining leading symbols are as stated. Proved in `proof.md` (Lemmas 3 and 4). Checked exactly for all operator pairs at $k=1,2$.
3. **Explicit quartic.** $d=4$, $K=2$, $k=1$, $V=w^4+x^2y^2+y^2z^2+z^2x^2-4wxyz+\frac1{20}(x^4+y^4+z^4)-\frac12|q|^2$. For every real $E$ and every $T\ge20+2|E|$ there is an explicit feasible $L_T$ with $L_T(p_j^2)=(E+T)/3$. Proved in `proof.md` (Theorem 3). The full feasibility is also checked exactly at four pairs $(E,T)$.
4. **Explicit sextic.** $d=3$, $K=3$, $k=1$, $V=R+\frac1{100}|q|^6+P$. Exact feasible functionals with $L(p_j^2)=T$ at three pairs $(E,T)$, up to $T=10^6$. Checked exactly, for these pairs only.

## Reproduce

`python3 -I verify.py` from this folder. Standard library only, exact arithmetic, about one second. The output is in `check_output.txt`. It includes wrong inputs that must fail.
`src/numeric_k2.py` (numpy, floating point, evidence only) builds full functionals at $k=2$, $D=12$, $K=7$ with a moment matrix of size 1716. Its output for two values of $\varepsilon$ is in `runs/`. `src/find_primes.py` found the primes used in the checker. `src/explore_k1_d3.py` found the parameters of claim 4.

## Closest earlier results and what is new

- Keren, arXiv 2608.07047, poses the bound (Conjecture 1) and proves it for $d=2$, quartic $V$, $K=3$, $k=2$ (Proposition 1), using a sum-of-squares decomposition of $V-\min V$. The paper names the missing decomposition as the obstruction and gives no counterexample.
- Zhou and Keren, arXiv 2610.07775, Lemma III.1, prove the bound in the whole range under three sum-of-squares hypotheses. Our potentials violate the first of them, so there is no conflict.
- New here: counterexamples for every $k$, with proof, and explicit ones for $k=1$. Known and only used here: Robinson's form, the form of Choi and Lam, separation of cones.

## What stays open

- $\varepsilon_k$ comes from a compactness argument, and no value is given. For $k=1$ claims 3 and 4 have explicit numbers.
- The potential depends on $k$. One single $H$ that fails for all $k$ at once is not given.
- Dimensions 1 and 2 are not treated, and we do not say which weaker hypothesis on $V$ would restore the bound.
E
cat > sources.md <<'E'
# Sources opened

- D. Keren, "Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone", https://arxiv.org/abs/2608.07047.
  Read: abstract, Sec. II (Eqs. 4 and 5), Sec. V, Sec. VI, Sec. VII. Taken: the definition of the constraints, Conjecture 1, Proposition 1 and its sum-of-squares hypothesis.
- Zhou and Keren, "Convergence Without Finite Exactness in the Eigenstate Quantum Bootstrap", https://arxiv.org/abs/2610.07775.
  Read: abstract, Sec. III.1, start of Sec. III.2 with Lemma III.1, start of Sec. IV.3. Taken: hypotheses (III.1) to (III.3), the uniform moment bounds, and the Robinson sextic as used there for position moments.
- "Strict non-tightness of the level-3 quantum bootstrap for a coupled three-dimensional double well, at an excited eigenstate", https://arxiv.org/abs/2610.03362.
  Read: abstract and parts of the text during the prior-work search. Taken: it concerns tightness at level three. Top-degree momentum moments are free there, which is outside the budget of the question.
- B. Reznick, "On Hilbert's construction of positive polynomials", https://arxiv.org/abs/0707.2156.
  Read: passages of Sec. 1 on Robinson's form and on the form of Choi and Lam. Taken: attribution of the two forms. All properties used are proved in proof.md.
- Navascues et al., "A paradox in bosonic energy computations via semidefinite programming relaxations", https://arxiv.org/abs/1203.3777.
  Read: abstract and one section during the prior-work search. Background only: relaxations without eigenstate equations can stop improving.
- The problem statement (proposal 17952) and its thread. Read on 2027-01-01.

Quoted from textbooks as standard theorems, not opened in this session: Reed and Simon, Methods of Modern Mathematical Physics, Theorem X.28 (essential self-adjointness) and Theorem XIII.67 (compact resolvent).
E
python3 -I verify.py > check_output.txt 2>/dev/null; echo exit $?; grep -c PASS check_output.txt; tail -2 check_output.txt; cut -c1-90 runs/numeric_k2_eps1e-6.log | tail -5; sed -n 160,200p ..//PAPERS/0707.2156.txt | cut -c1-200; python3 --version; grep -n ";" *.md | head

description:
Fix labels, write README and sources, rerun the checker
````

### TOOL RESULT  2027-01-01T12:13:14

````
exit 0
6
CONTROLS: PASS  wrong inputs are rejected: quartics through the ten zeros exist (True), a degenerate form has syzygies (True), a smaller mixed moment breaks positivity (True), a wrong momentum variance breaks the constraints (True)
ALL PASS
last iteration M 12 absolute residual before it 7.44e-100
last iteration M 14 absolute residual before it 2.37e-01
parity 0 size 610 asym 0.0e+00 min diag>0 True eig min [1.20098920e-06 1.88035687e-06 2.73
parity 1 size 1106 asym 0.0e+00 min diag>0 True eig min [1.05216678e-06 1.16260060e-06 1.2
L(p_j^2)= [333333.3333333333, 333333.3333333333, 333333.3333333333] L(H)-E= -6.23711447191
(1.2)

$R(x,y,z)=x^{6}+y^{6}+z^{6}-x^{4}y^{2}-x^{2}y^{4}-x^{4}z^{2}-y^{4}z^{2}-x^{2}z^{4}-y^{2}z^{4}+3x^{2}y^{2}z^{2}$

is in $\Delta_{3,6}$. Similarly, by taking the three quadratics $x^{2}-x$,
$y^{2}-y$ and $z^{2}-z$, whose common zeros are $\{0,1\}^{3}$,
choosing $(1,1,1)$ as the eighth point, and then
homogenizing, Robinson showed that

(1.3)

$\tilde{R}(x,y,z,w)=x^{2}(x-w)^{2}+y^{2}(y-w)^{2}+z^{2}(z-w)^{2}+2xyz(x+y+z-2w)$

is in $\Delta_{4,4}$. (The only other published implementation of
Hilbert’s Method known to the author is a 1979 sextic studied by Schmüdgen
[ 25 ] using $\{-2,0,2\}^{2}$, with ninth
point $(2,0)$.)

The papers of Motzkin and Robinson renewed interest in these
polynomials, and two more examples in the style
of $M$ were presented by Choi and Lam [ 4 , 5 ] :

(1.4)

$S(x,y,z)=x^{4}y^{2}+y^{4}z^{2}+z^{4}x^{2}-3x^{2}y^{2}z^{2}\in\Delta_{3,6},\\
$

(1.5)

$Q(x,y,z,w)=x^{2}y^{2}+x^{2}z^{2}+y^{2}z^{2}+w^{4}-4wxyz\in\Delta_{4,4}.$

Here is an overview of the rest of the paper.

In section two, we
present some preliminary material, mainly from curve theory; it is important
to consider reducible (as well as irreducible) polynomials.

In section three, we present our version of Hilbert’s Method (see
Theorem 3.4), based on more general perturbations and contradictions.
There is a class of perturbations of a given positive polynomial with
fixed zeros by a polynomial which is singular at these zeros, in which
Python 3.12.9
````

### TOOL CALL Bash  2027-01-01T12:13:42

````
command:
cd /WORK/PC-9017952; T=/TOOLS; mkdir -p dl/swarm
(curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/JuryBu/swarm_math/git/trees/HEAD?recursive=1" -o dl/swarm/tree.json; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1])); P=[t['path'] for t in d.get('tree',[])]; print(len(P),'truncated',d.get('truncated'),d.get('message','')[:80])
k=[p for p in P if any(w in p.lower() for w in ('2608.07047','2608_07047','260807047','bootstrap','momentum','2610.07775','weyl'))]; print(len(k)); print('\n'.join(k[:15]))" dl/swarm/tree.json) > runs/f1.log 2>&1 &
(python3 -I $T/list_issues.py PC-9017952 | head -5; python3 -I $T/list_citing.py 2608.07047 --grep momentum | head -3) > runs/f2.log 2>&1 &
wait; cat runs/f1.log runs/f2.log; date -u
cat > out/summary.json <<'E'
{
  [setup field],
  "claim": "negative result",
  "title": "No: for every k there is an H whose feasible functionals have unbounded p^(2k) inside the degree budget",
  "open_part": "The whole question: whether for each k a finite C(H,E,k) bounds L(p_j^{2k}) over all feasible functionals at all levels with 2k-2 <= 2K-D. The answer is negative for every k, which refutes the momentum half of Conjecture 1 of arXiv 2608.07047 as stated.",
  "builds_on": "None",
  "result": "No finite bound exists in general, for any k. For every integer $k\\ge1$ and every $d\\ge3$ there is a polynomial $V$ of degree $D=6k$ with $V\\to\\infty$, so that $H=p^2/2+V$ is bounded below with discrete spectrum, and for every real $E$ the feasible functionals at the first admissible level $K=4k-1$ have unbounded $L(p_1^{2k})$. In $d=3$ one can take $V=R(\\varphi_k)+\\varepsilon|q|^{6k}+P(\\varphi_k)$ with Robinson's sextic $R$, a map $\\varphi_k$ built from the Chebyshev polynomial $T_k$, $P=X_1X_2(X_1^2-X_2^2)$, and all sufficiently small $\\varepsilon>0$. There $L(p_j^{2n})$ is unbounded for each $j$ and all $1\\le n\\le K$, and the same $H$ also violates the bound for every smaller $k$. The proof is by duality: a bound would give a sum-of-squares identity whose leading symbol vanishes, in the limit of small $\\varepsilon$, on real zeros that lie on no form of degree $K$. For $k=1$ there is a fully explicit example in $d=4$, $K=2$: $V=w^4+x^2y^2+y^2z^2+z^2x^2-4wxyz+(x^4+y^4+z^4)/20-|q|^2/2$. For every real $E$ and every $T\\ge20+2|E|$ it has an explicit feasible functional with $L(p_j^2)=(E+T)/3$.",
  "checker_note": "verify.py (exact arithmetic, standard library, about one second) checks the finite algebraic inputs of the proof for k=1,2,3,4, the leading symbols of all constraint operators for k=1,2, and the complete feasibility (all linear constraints and full positive definite moment matrices) of explicit k=1 functionals at sampled (E,T). The theorem for all k rests on the written proof in proof.md.",
  "sources": [
    "D. Keren, Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone, https://arxiv.org/abs/2608.07047, the constraints, Conjecture 1 and Proposition 1",
    "Zhou and Keren, Convergence Without Finite Exactness in the Eigenstate Quantum Bootstrap, https://arxiv.org/abs/2610.07775, hypotheses (III.1)-(III.3), Lemma III.1, and the Robinson sextic in Sec. IV.3",
    "Strict non-tightness of the level-3 quantum bootstrap for a coupled three-dimensional double well, at an excited eigenstate, https://arxiv.org/abs/2610.03362, comparison only",
    "B. Reznick, On Hilbert's construction of positive polynomials, https://arxiv.org/abs/0707.2156, attribution of the Robinson form and of the Choi-Lam quartic (Sec. 1)",
    "Navascues et al., A paradox in bosonic energy computations via semidefinite programming relaxations, https://arxiv.org/abs/1203.3777, background only"
  ],
  "software": "Python 3.12.9 (standard library) for verify.py, numpy 2.3.4 for the floating-point test at k=2",
  "notes": [
    "Method: conic duality in the truncated Weyl algebra, exact lift of the Euler relation, and zeros of Robinson's form pulled back by a Chebyshev map.",
    "Hypotheses: d at least 3, potential depending on k, any real E. Essential self-adjointness and compact resolvent are quoted textbook theorems for V tending to infinity.",
    "The size of epsilon in the general theorem comes from compactness and has no stated value. The k=1 examples are fully explicit.",
    "A floating-point construction at k=2 (D=12, K=7, moment matrix of size 1716) agrees with the theorem. It is evidence only.",
    "Closest earlier results: Keren, arXiv 2608.07047, Proposition 1 (bound for d=2 quartics at K=3), and Zhou and Keren, arXiv 2610.07775, Lemma III.1 (bound under sum-of-squares hypotheses). Neither contains a counterexample. New here: counterexamples for every k.",
    "Open: one single H that fails for all k at once, dimensions 1 and 2, and the weakest hypothesis on V that restores the bound."
  ]
,
  [setup field]
}
E
python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(len(d['title']),list(d)); print(any(';' in str(v) for v in d.values()), '\\\\,' in d['result'])"
cat >> out/log.md <<E
- 2027-01-01 12:02 UTC. Found a proof for every k: duality plus leading symbols, with the Robinson form pulled back by a Chebyshev map and a lower term that vanishes at the same zeros.
- 2027-01-01 12:03 UTC. Explicit sextic in d=3 at k=1 tested in floating point. Dead end for eps=0.03 and larger with the product ansatz. eps=0.01 works.
- 2027-01-01 12:05 UTC. Full floating-point construction at k=2 (D=12, K=7, matrix size 1716). Constraints solved, smallest eigenvalue about 1e-6 at unit diagonal, for eps from 1e-12 to 1e-6.
- 2027-01-01 12:08 UTC. Simplification: the two kinds of leading symbols never have the same degree, so one planned hypothesis on the lower term was dropped.
- 2027-01-01 12:09 UTC. Exact checker passes all claims and controls. Repeated the search for prior work (citing papers, public issues, theses, web pages). No counterexample found elsewhere.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Wrote the proof, README, sources and result. Final public issue search: nothing on this problem.
E
cat >> notes.md <<'E'
## Attack list (answers)
- Direction of bounds: only numeric bounds are in Thm 3, all exact Fractions in claim3: a,g,h lower, b,hu upper (vmin lower for theta). m exact. ok
- Printed numbers: 17.16<17.1665, 15.88>15.8752, 2.348<2.3487 outward. ok. L values exact fractions.
- PASS: claim 1 says inputs only, theorem rests on proof. Claim 4 samples only. ok
- Lemma ends: k=1 (phi linear, h const, deg v<=1), n<|a| coefficient zero, r=1 (O1=0), odd M (Sigma_M={0}). ok
- Model: same L, same degrees as the issue, K first level. ok
- Claim type: negative result for every k, H depends on k. eps nonquantified. stated.
- Closest earlier: Keren Prop 1, Zhou-Keren Lemma III.1, named.
E
grep -n "notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]\|;" out/*.md | head; du -sh out; ls -R out | head -30

description:
Final public checks, write summary.json, log and notes
````

### TOOL RESULT  2027-01-01T12:13:44

````
[1]-  Done                    ( curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/JuryBu/swarm_math/git/trees/HEAD?recursive=1" -o dl/swarm/tree.json; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1])); P=[t['path'] for t in d.get('tree',[])]; print(len(P),'truncated',d.get('truncated'),d.get('message','')[:80])
k=[p for p in P if any(w in p.lower() for w in ('2608.07047','2608_07047','260807047','bootstrap','momentum','2610.07775','weyl'))]; print(len(k)); print('\n'.join(k[:15]))" dl/swarm/tree.json ) > runs/f1.log 2>&1
[2]+  Done                    ( python3 -I $T/list_issues.py PC-9017952 | head -5; python3 -I $T/list_citing.py 2608.07047 --grep momentum | head -3 ) > runs/f2.log 2>&1
3095 truncated False 
10
results/307_zakharov_zhu_zhukovskii_q61_hypercube_path_bootstrap_percolation
results/307_zakharov_zhu_zhukovskii_q61_hypercube_path_bootstrap_percolation/README.md
results/307_zakharov_zhu_zhukovskii_q61_hypercube_path_bootstrap_percolation/verify_zzz_q61_hypercube_path_percolation.py
results/32_erdos889_three_branch_closure_and_a777_supports/verify_erdos889_a777_74_supports_bootstrap.py
results/460_dudek_tralle_2607_17210_compact_homogeneous_weyl_null_pencil
results/460_dudek_tralle_2607_17210_compact_homogeneous_weyl_null_pencil/CERT.json
results/460_dudek_tralle_2607_17210_compact_homogeneous_weyl_null_pencil/Dir460Lean4.tar.gz
results/460_dudek_tralle_2607_17210_compact_homogeneous_weyl_null_pencil/README.md
results/460_dudek_tralle_2607_17210_compact_homogeneous_weyl_null_pencil/verify_dudek_tralle_2607_17210_[rest of the name removed].py
results/460_dudek_tralle_2607_17210_compact_homogeneous_weyl_null_pencil/verify_dudek_tralle_2607_17210_weyl_null_pencil.py
0 issue(s) name PC-9017952
== public issues that name 2608.07047: 0
== papers that cite 2608.07047: 4, 0 with momentum
Fri Jan  1 12:13:44 UTC 2027
103 ['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes']
False False
112K	out
out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
numeric_k2_eps1e-12.log
numeric_k2_eps1e-6.log

out/src:
explore_k1_d3.py
find_primes.py
numeric_k2.py
````

### TOOL CALL Bash  2027-01-01T12:13:52

````
command:
cd /WORK/PC-9017952/out; sed -i 's/^- 2027-01-01 12:03 UTC\. Explicit/- 2027-01-01, between 12:02 and 12:05 UTC. Explicit/; s/^- 2027-01-01 12:08 UTC\. Simpl/- 2027-01-01, between 12:05 and 12:09 UTC. Simpl/' log.md
sed -i 's|^`src/numeric_k2.py` (numpy, floating point, evidence only) builds|`src/numeric_k2.py` (numpy, floating point, evidence only, run for example as `python3 -I src/numeric_k2.py 1/1000000 1000000 1` for $\\varepsilon$, a scale and $E$) builds|' README.md
grep -n "numeric_k2" README.md | cut -c1-160; tail -7 log.md | cut -c1-110; python3 -I verify.py 2>/dev/null | diff - check_output.txt && echo same; date -u

description:
Correct log times, add run command, confirm checker output
````

### TOOL RESULT  2027-01-01T12:13:53

````
21:`src/numeric_k2.py` (numpy, floating point, evidence only, run for example as `python3 -I src/numeric_k2.py 1/1000000 1000000 1` for $\varepsilon$, a scale a
- 2027-01-01 11:57 UTC. Wrote the plan. Larger k has one open step and was not tested further.
- 2027-01-01 12:02 UTC. Found a proof for every k: duality plus leading symbols, with the Robinson form pulled
- 2027-01-01, between 12:02 and 12:05 UTC. Explicit sextic in d=3 at k=1 tested in floating point. Dead end fo
- 2027-01-01 12:05 UTC. Full floating-point construction at k=2 (D=12, K=7, matrix size 1716). Constraints sol
- 2027-01-01, between 12:05 and 12:09 UTC. Simplification: the two kinds of leading symbols never have the sam
- 2027-01-01 12:09 UTC. Exact checker passes all claims and controls. Repeated the search for prior work (citi
- 2027-01-01 12:13 UTC. Wrote the proof, README, sources and result. Final public issue search: nothing on thi
same
Fri Jan  1 12:13:53 UTC 2027
````

## ASSISTANT  2027-01-01T12:13:54

Done.

## USER  2027-01-01T12:24:07

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T12:24:13

````
command:
cd /WORK/PC-9017952; date -u; wc notes_review.md; cat notes_review.md; ls -la . out

description:
Read the review
````

### TOOL RESULT  2027-01-01T12:24:13

````
Fri Jan  1 12:24:13 UTC 2027
  60 1512 9086 notes_review.md
[setup line removed]
Closest earlier result: Zhou and Keren, arXiv 2610.07775, Lemma III.1 (bound L(p_j^(2n)) <= D_j^n (n!)^2 for n <= K-r+1 under sum-of-squares hypotheses III.1 to III.3). Keren, arXiv 2608.07047, Conjecture 1 and Proposition 1 (d=2, quartic, K=3), plus the Sec. VII remark with Ye Zhou's example at deg V = 2K (unbounded p^(2k) only for k>=2, outside the budget). No public counterexample inside the budget found.
[setup line removed]

# Review report, PC-9017952 (proposal 17952)

## Does it settle the whole question?

Question, part by part (from input/problem.json):

1. "For each integer k>=1, does a finite C(H,E,k) exist such that L(p_j^{2k}) <= C(H,E,k)". Settled, answer No. Theorem 1 gives for every k an H (d=3, D=6k) with sup L(p_j^(2n)) infinite for all 1<=n<=K at K=4k-1, for every real E. Corollary 2 extends to d>=3.
2. "for every j". Settled. In d=3 the bound fails for each j. In d>3 it fails for j=1,2,3, which is enough for a No.
3. "every level with 2k-2 <= 2K-D". Settled. The failure is at the first admissible level K=D/2+k-1, which is inside the range.
4. "every feasible L", positivity only on squares of degree <= K, no wavefunction. Settled. The set U and cone Sigma of Section 2 are exactly the stated relaxation (same degree limits 2K-D+2 and 2K-D, Hermitian functional on degree <= 2K). I compared with Keren Sec. II, Eqs. (4) and (5), cache lines 127-169. Same model.
5. Class of H (real polynomial V of degree D>=2, bounded below, self-adjoint, discrete spectrum). Settled through V -> infinity and two quoted textbook theorems.

No word was narrowed. E is any real number. The question is universal in H, so one H per k is a full negative answer. "Full solution (negative)" is the right type.

## What I checked and how

Statement. Matches the issue and Keren's Conjecture 1 (cache lines 688-695, "k <= K - deg V/2 + 1"). The claim "first half of Conjecture 1 is false as stated" is justified: the conjecture is stated for every H as in (4) that is bounded below with discrete spectrum.

Proof, line by line.
- Lemma 2 (closedness, separation, duality). Correct. Case l(1)=0 is handled with the strictly positive L_*.
- Time reversal symmetrisation. Correct (tau is an antilinear automorphism of the star product, fixes H, maps U to U and Sigma to Sigma).
- Lemma 3 (exact Euler cancellation). Rederived by hand. Own sympy Moyal product in `ref/`: for D=6 and D=12, G in {x1 t^3, (x2^2-x1x3) t, t^5+x2 t^3, x1x2 t}, random integer forms f, the F-terms cancel exactly, the V_e-terms are real with leading part (D-e) V_e dG/dt, the kinetic terms have degree r. My mu coefficients: D=6 gives 6, 35/2, 483/8. D=12 gives 12, 143, 8151/4. (runs/lemma3.log)
- Lemma 4 (leading symbol of every nonzero u in U+). Kernel computation and degree bookkeeping rederived by hand. With D=6k, e=4k the two types never share a degree (>= 6k-1 against <= 6k-2). Correct.
- Lemma 5. Own exact check: R, P and grad R vanish on the ten points, cubics have rank 10 of 10 on them, the maps w -> sum w_i d_iR have full rank 3, 9, 18 for degrees 0, 1, 2. (runs/lemmas.log)
- Lemma 6. Proof read (free module argument plus k by k grid). Own check with mpmath at 40 digits on the true irrational points: k=1: 10 points, 10 forms, smallest singular value 0.0151. k=2: 40 points, 36 forms, 0.00158. k=3: 90 points, 78 forms, 5.85e-5 (largest 16.0). F_0, V_e and grad F_0 vanish on the points to 1e-33.
- Lemma 7. Own exact rank over Q: k=1: 3, 9 of 3, 9. k=2: 3, 9, 18, 30 of 3, 9, 18, 30.
- Lemma 8 and Section 6. The compactness step is valid (Sigma_M closed, finitely many degrees). The final contradiction (leading symbol of sigma-bar mu
[... 7130 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:25:16

````
command:
cd /WORK/PC-9017952; T=/TOOLS
cat >> notes.md <<'E'
## REVISION (12:24 UTC on), notes_review.md 7 points
Ideas: (i) Lemma 8 reduces to x only: top y-degree part of SOS = gradF.v is SOS, so need only: gradF_eps.v(x) SOS => v=0, v forms in x deg n<=2k-1. Certificate nu on R[x]_{6k-1+n}, n odd,
PD on squares, kills gradF_eps.v => explicit eps for k=2,3.. (exact check). (ii) claim 4 for all T: scale q=sqrt(T)xi, u=1/T, e=E/T, M(u,e)=M0+pert, row-sum bound. (iii) prove Lemma 1 (self-adjoint, compact resolvent).
E
cat > runs/eps_test.py <<'E'
import sys,time; sys.argv=[sys.argv[0]]+sys.argv[1:]
src=open('out/verify.py').read().split('\nclaim1(); claim2()')[0]; exec(src)
from math import cos,acos,pi
def cert(k,eps,nd=30):
    import mpmath as mp; mp.mp.dps=50
    pts=[]
    for z in ZER:
        lam=z[0]+2*z[1]; a=mp.mpf(2*z[0])/(3*lam); b=mp.mpf(2*z[2])/(3*lam)
        for i in range(k):
            for j in range(k):
                s=mp.cos((mp.acos(a)+2*mp.pi*i)/k); t=mp.cos((mp.acos(b)+2*mp.pi*j)/k)
                pts.append((Fr(int(mp.nint(s*10**nd)),10**nd),Fr(int(mp.nint(t*10**nd)),10**nd)))
    F=add((1,forms(k)[0]),(eps,pw(R2,3*k))); g=[dif(F,j) for j in range(3)]
    res=[]
    for n in range(1,2*k,2):
        t0=time.time(); M=6*k-1+n; E=exps(3,M)
        nu={e:mp.mpf(0) for e in E}
        N0=[sum((s**e[0]*t**e[1] for s,t in pts),Fr(0)) for e in E]
        rows=[mul({e:Fr(1)},gg) for gg in g for e in exps(3,n)]
        w=[mp.mpf(1)*factorial(M)//(factorial(e[0])*factorial(e[1])*factorial(e[2])) for e in E]
        A=mp.matrix(len(rows),len(E)); b=mp.matrix(len(rows),1)
        for i,r in enumerate(rows):
            nrm=max(abs(x) for x in r.values())
            for j,e in enumerate(E):
                x=r.get(e,0)
                if x: A[i,j]=mp.mpf(x.numerator)/x.denominator/mp.mpf(nrm.numerator)*nrm.denominator
            b[i]=-sum(A[i,j]*mp.mpf(N0[j].numerator)/N0[j].denominator for j in range(len(E)) if A[i,j]!=0)
        W=mp.diag([1/x for x in w]); G=A*W*A.T; y=mp.lu_solve(G,b); d=W*A.T*y
        nu={e:mp.mpf(N0[j].numerator)/N0[j].denominator+d[j] for j,e in enumerate(E)}
        B=exps(3,M//2); Mx=mp.matrix(len(B),len(B))
        for i,p in enumerate(B):
            for j,q in enumerate(B): Mx[i,j]=nu[tuple(x+y for x,y in zip(p,q))]
        D=[1/mp.sqrt(abs(Mx[i,i])) for i in range(len(B))]
        import numpy as np
        X=np.array([[float(Mx[i,j]*D[i]*D[j]) for j in range(len(B))] for i in range(len(B))])
        res.append((M,len(B),'%.3e'%np.linalg.eigvalsh(X)[0],'%.0fs'%(time.time()-t0)))
    print(k,eps,res,flush=True)
k=int(sys.argv[1])
for m in map(int,sys.argv[2].split(',')): cert(k,Fr(1,10**m))
E
PY=/PYTHON/bin/python3
timeout 300 $PY -I runs/eps_test.py 1 0,1,2 & timeout 300 $PY -I runs/eps_test.py 2 0,1,2,3,4,5 & for m in 2 4 6 8; do timeout 500 $PY -I runs/eps_test.py 3 $m & done
(python3 -I $T/read_paper.py 0807.4403 | head -30 | cut -c1-1200) > runs/n1.log 2>&1 & wait; cat runs/n1.log

description:
Test explicit epsilon certificates and open the stability paper

timeout:
600000
````

### TOOL CALL WebSearch  2027-01-01T12:25:16

````
query:
Powers Scheiderer "The moment problem for non-compact semialgebraic sets" stable quadratic module leading forms closed arXiv

mode:
standard
````

### TOOL RESULT  2027-01-01T12:25:18

````
1 1 [(6, 10, '-2.706e-01', '0s')]
1 1/10 [(6, 10, '-2.285e-02', '0s')]
1 1/100 [(6, 10, '-1.741e-03', '0s')]
[1]   Done                    timeout 300 $PY -I runs/eps_test.py 1 0,1,2
[7]+  Done                    ( python3 -I $T/read_paper.py 0807.4403 | head -30 | cut -c1-1200 ) > runs/n1.log 2>&1
2 1 [(12, 28, '-2.527e-03', '0s'), (14, 36, '-5.800e-02', '0s')]
2 1/10 [(12, 28, '-2.479e-04', '0s'), (14, 36, '-2.607e-03', '0s')]
2 1/100 [(12, 28, '-2.376e-05', '0s'), (14, 36, '-1.249e-04', '0s')]
2 1/1000 [(12, 28, '-1.456e-06', '0s'), (14, 36, '-9.530e-06', '0s')]
2 1/10000 [(12, 28, '7.720e-07', '0s'), (14, 36, '-1.365e-07', '0s')]
2 1/100000 [(12, 28, '9.947e-07', '0s'), (14, 36, '6.956e-07', '0s')]
[2]   Done                    timeout 300 $PY -I runs/eps_test.py 2 0,1,2,3,4,5
3 1/10000 [(18, 55, '-2.083e-08', '0s'), (20, 66, '-8.620e-08', '1s'), (22, 78, '-2.570e-06', '1s')]
3 1/100000000 [(18, 55, '5.147e-09', '0s'), (20, 66, '2.982e-09', '1s'), (22, 78, '2.972e-10', '1s')]
3 1/1000000 [(18, 55, '4.891e-09', '0s'), (20, 66, '2.963e-09', '1s'), (22, 78, '-4.122e-09', '1s')]
3 1/100 [(18, 55, '-2.730e-06', '0s'), (20, 66, '-4.955e-05', '1s'), (22, 78, '-2.314e-03', '1s')]
[3]   Done                    timeout 500 $PY -I runs/eps_test.py 3 $m
[4]   Done                    timeout 500 $PY -I runs/eps_test.py 3 $m
[5]-  Done                    timeout 500 $PY -I runs/eps_test.py 3 $m
[6]+  Done                    timeout 500 $PY -I runs/eps_test.py 3 $m
cache file: /PAPERS/0807.4403.txt (1247 lines)
# Stability of Quadratic Modules

arXiv:0807.4403 (fetched 2027-01-01)

## Abstract

A finitely generated quadratic module or preordering in the real polynomial ring is called stable, if it admits a certain degree bound on the sums of squares in the representation of polynomials. Stability, first defined explicitly by Powers and Scheiderer, is a very useful property. It often implies that the quadratic module is closed; furthermore it helps settling the Moment Problem, solves the Membership Problem for quadratic modules and allows applications of methods from optimization to represent nonnegative polynomials.

We provide sufficient conditions for finitely generated quadratic modules in real polynomial rings of several variables to be stable. These conditions can be checked easily. For a certain class of semi-algebraic sets, we obtain that the nonexistence of bounded polynomials implies stability of every corresponding quadratic module. As stability often implies the non-solvability of the Moment Problem, this complements Schmuedgen's result which uses bounded polynomials to check the solvability of the Moment Problem by dimensional induction.

We also use stability to generalize a result on the Invariant Moment Problem by Cimpric, Kuhlmann and Scheiderer.

Full text source: arxiv html

section headings:
   15: # STABILITY OF QUADRATIC MODULES
   25: ###### Abstract.
   50: ###### Key words and phrases:
   53: ###### 1991 Mathematics Subject Classification
   56: ## 1. Introduction
  171: ## 2. Notations and Preliminaries
  205: ###### Proposition 2.1 .
  212: ###### Proof.
  236: ###### Definition 2.2 .
  249: ###### Theorem 2.3 (Powers, Scheiderer [ PS ] ) .
  255: ###### Theorem 2.4 (Scheiderer [ S1 ] ) .
  267: ###### Definition 2.5 .
  283: ###### Definition 2.6 .
  326: ## 3. Definitions of Stability
````

### TOOL RESULT  2027-01-01T12:25:23

````
Web search results for query: "Powers Scheiderer "The moment problem for non-compact semialgebraic sets" stable quadratic module leading forms closed arXiv"

Links: [{"title":"emis.univie.ac.at","url":"https://emis.univie.ac.at/journals/AG/1-1/1_071.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0203207"},{"title":"Positivity, sums of squares and the multi-dimensional moment problem","url":"https://www.ams.org/journals/tran/2002-354-11/S0002-9947-02-03075-1"},{"title":"The moment problem for non-compact semialgebraic sets","url":"https://portal.mardi4nfdi.de/wiki/Publication:2725176"},{"title":"Truncated K-moment problems in several variables","url":"https://arxiv.org/pdf/math/0507067"},{"title":"The 𝐊𝐊\\mathbf{K}-moment problem for continuous linear functionals","url":"https://ar5iv.arxiv.org/html/1102.5763"},{"title":"kops.uni-konstanz.de","url":"https://kops.uni-konstanz.de/server/api/core/bitstreams/[id]/content"},{"title":"How fast do polynomials grow on semialgebraic sets?","url":"https://arxiv.org/pdf/1305.1215"},{"title":"Positivstellensätze for Semirings","url":"https://ar5iv.labs.arxiv.org/html/2207.02748"},{"title":"The moment problem on curves with bumps","url":"https://arxiv.org/pdf/1910.05251"}]

I ran one search. It found the paper itself in the journal version, but no arXiv preprint for it and nothing on stable quadratic modules or leading forms specifically.

- **Publication:** Powers and Scheiderer, "The moment problem for non-compact semialgebraic sets," is in Adv. Geom. 1 (2001), 71–88, and the full PDF is hosted by EMIS. The paper's goal is to study the non-compact case.
- **Correction:** A later paper cites a separate note, Correction to the paper "The moment problem for non-compact semialgebraic sets", to appear, Advances in Geometry. I didn't find that correction online, so check it if you rely on the 2001 results.
- **Main question:** The paper asks given a basic closed semialgebraic set K, when does there exist some finite set of polynomials which solves the moment problem for K? It reports many cases where the answer is negative, including cases where dim(K) = 1.
- **Related work:** Schmüdgen's 2002 arXiv paper (math/0203207) cites the Powers–Scheiderer result for tube sets around certain real algebraic curves. Another paper notes that Powers and Scheiderer characterized the non-compact semi-algebraic sets for which a generalized Schmüdgen-type theorem is valid.

I did not find any source confirming an arXiv version, or the specific terms "stable quadratic module" or "leading forms." A targeted search on arXiv or zbMATH would be needed for those.


````

## ASSISTANT  2027-01-01T12:25:47

Both work numerically. k=2 is certified at ε=1e-5 and k=3 at ε=1e-8, with matrices no larger than 78. Next: try k=4, read the stability papers, and prototype the all-T statement for the sextic.

### TOOL CALL Bash  2027-01-01T12:26:00

````
command:
cd /WORK/PC-9017952; PY=/PYTHON/bin/python3
for m in 11 12; do timeout 550 $PY -I runs/eps_test.py 4 $m > runs/eps4_$m.log 2>&1 & done
(cd out; timeout 550 $PY -I src/numeric_k2.py 1/100000 1000000 1 > runs/numeric_k2_eps1e-5.log 2>&1) &
cat > runs/allT.py <<'E'
src=open('out/verify.py').read().split('\nclaim1(); claim2()')[0]; exec(src)
# polynomials in u=1/T, e=E/T as dicts
def pa(*L):
    o={}
    for c,A in L:
        for a,x in A.items(): o[a]=o.get(a,0)+c*x
    return {a:x for a,x in o.items() if x}
C=lambda x:{(0,0):Fr(x)}; U={(1,0):Fr(1)}; E_={(0,1):Fr(1)}
F=add((1,robinson(*X3)),(Fr(1,100),pw(R2,3))); Ve=quartic(X3[0],X3[1]); e6=exps(3,6)
rowsF=[];rowsV=[];dl=[]
for i in range(3):
    for j in range(3): rowsF.append(mul(X3[i],dif(F,j))); rowsV.append(mul(X3[i],dif(Ve,j))); dl.append(int(i==j))
mat=[[r.get(e,Fr(0)) for e in e6] for r in rowsF]; gram=[[sum(x*y for x,y in zip(r,s)) for s in mat] for r in mat]
# scaled functional lam(a)=l(a)/T^{|a|/2}
c=pa((Fr(3,2),mul(E_,U)),(-3,U)); lam={(0,0,0):C(1)}
for e in exps(3,2): lam[e]=C(gm(e))
for e in exps(3,4): lam[e]=C(10*gm(e))
lam[(3,1,0)]=c; lam[(1,3,0)]=pa((-1,c))
S=10**4; N0={e:S*(sum(z[0]**e[0]*z[1]**e[1]*z[2]**e[2] for z in ZER)+Fr(gm(e),10)) for e in e6}
ev=lambda A:pa(*[(x,lam[a]) for a,x in A.items()])
rhs=[pa((dl[r],mul(U,U)),(-1,mul(U,ev(rowsV[r]))),(-1,C(sum(x*N0[a] for a,x in rowsF[r].items())))) for r in range(9)]
keys=sorted({k for r in rhs for k in r}); sol={k:solve(gram,[r.get(k,Fr(0)) for r in rhs]) for k in keys}
for n,e in enumerate(e6): lam[e]=pa((1,C(N0[e])),*[(1,{k:sum(sol[k][r]*mat[r][n] for r in range(9))}) for k in keys])
# deconvolution exp(-s2 Lap/2), s2 = 1/(4T) -> scaled u^2/4
def lp(a):
    L=[]
    for t in product(*[range(x//2+1) for x in a]):
        co=Fr(1)
        for x,y in zip(a,t): co*=Fr(factorial(x),factorial(x-2*y)*factorial(y))*Fr(-1,8)**y
        L.append((co,mul({(2*sum(t),0):Fr(1)},lam[tuple(x-2*y for x,y in zip(a,t))])))
    return pa(*L)
from math import isqrt
for T0 in (10,20,50,100):
  um=Fr(1,T0); em=Fr(1,2)
  for par in (0,1):
    B=[e for m in range(par,4,2) for e in exps(3,m)]; n=len(B)
    M=[[lp(tuple(x+y for x,y in zip(a,b))) for b in B] for a in B]
    M0=[[m.get((0,0),Fr(0)) for m in r] for r in M]
    P=[[sum(abs(x)*um**k[0]*em**k[1] for k,x in m.items() if k!=(0,0)) for m in r] for r in M]
    w=[Fr(1000,isqrt(int(M0[i][i]*10**6))) for i in range(n)]
    Q=[[M0[i][j]-(sum(P[i][l]*w[l] for l in range(n))/w[i] if i==j else 0) for j in range(n)] for i in range(n)]
    import numpy as np
    X=np.array([[float(Q[i][j]*w[i]*w[j]) for j in range(n)] for i in range(n)])
    print(T0,par,n,pd_exact(Q),np.linalg.eigvalsh(X)[:2], float(max(sum(P[i][l]*w[l] for l in range(n))*w[i] for i in range(n))))
E
$PY -I runs/allT.py; T=/TOOLS
sed -n 236,282p /PAPERS/0807.4403.txt | cut -c1-500; grep -n -i "leading\|highest degree\|cancel" /PAPERS/0807.4403.txt | head -12 | cut -c1-250; grep -n "\[ PS \]\|Powers, V" /PAPERS/0807.4403.txt | head -5 | cut -c1-200
wait; cat runs/eps4_*.log; tail -3 out/runs/numeric_k2_eps1e-5.log

description:
Prototype all-T sextic, k=4 certificate and read stability paper

timeout:
600000
````

### TOOL CALL WebFetch  2027-01-01T12:26:02

````
url:
https://emis.univie.ac.at/journals/AG/1-1/1_071.pdf

prompt:
Give the exact title, authors, journal data, and quote every definition and theorem about "stable" finitely generated quadratic modules or preorderings, closedness of the cone, and any statement on leading forms not cancelling.
````

### TOOL RESULT  2027-01-01T12:26:13

````
10 0 7 True [0.64377726 0.65806389] 0.043807569024128856
10 1 13 True [0.03244397 0.03244397] 0.0052874404308757205
20 0 7 True [0.65557234 0.66275292] 0.021778489072685273
20 1 13 True [0.03300634 0.03300634] 0.001996566760809959
50 0 7 True [0.6623393  0.66522047] 0.008681375732580284
50 1 13 True [0.03333005 0.03333005] 0.000643318894093974
100 0 7 True [0.66454334 0.66598541] 0.0043356865505591
100 1 13 True [0.03343568 0.03343568] 0.0002957751656902476
###### Definition 2.2 .

$M=\QM(f_{1},\ldots,f_{s})$ is called
stable , if for every finite dimensional subspace $U$ of
$A$ there is another finite dimensional subspace $W$ of $A$ such
that

$M\cap U\subseteq\sum(W;f_{1},\ldots,f_{s})$

holds.

The following two results show the importance of the notion:

###### Theorem 2.3 (Powers, Scheiderer [ PS ] ) .

If $M$ is stable and $\mathcal{S}(M)$ is Zariski-dense in $\mathbb{R}^{n}$, then $M$
is closed, i.e. $M=M^{\vee\vee}$ holds, where $M^{\vee\vee}$ denotes the
double dual cone of $M$.

###### Theorem 2.4 (Scheiderer [ S1 ] ) .

If $M$ is stable and $\mathcal{S}(M)\subseteq\mathbb{R}^{n}$
has dimension at least two, then $M$ does not have the Strong
Moment Property. In particular, $M$ does not contain all
polynomials that are nonnegative on $\mathcal{S}(M)$.

For our approach towards stability, we need the notions of
filtrations and gradings. So let $(\Gamma,\leq)$ be an ordered
Abelian group, i.e. an Abelian group $\Gamma$ with a linear
ordering, such that $\alpha\leq\beta\Rightarrow\alpha+\gamma\leq\beta+\gamma$ holds for any $\alpha,\beta,\gamma\in\Gamma$.

###### Definition 2.5 .

A filtration of $A$ is a family
$\{U_{\gamma}\}_{\gamma\in\Gamma}$ of linear $\mathbb{R}$-subspaces of
$A$, such that for all $\gamma,\gamma^{\prime}\in\Gamma$

$\gamma\leq\gamma^{\prime}\Rightarrow U_{\gamma}\subseteq U_{\gamma^{\prime}},$

$U_{\gamma}\cdot U_{\gamma^{\prime}}\subseteq U_{\gamma+\gamma^{\prime}},$

$\bigcup_{\gamma\in\Gamma}U_{\gamma}=A\mbox{ and }$

$1\in U_{0}$

holds.

544:the highest degree parts of $g$ and $h$ cannot cancel out, due to
573:Conversely, for any sum of squares $\sigma_{j}$, the highest degree
575:when adding elements of the form $\sigma_{i}f_{i}$, the highest degree
576:parts cannot cancel out, if
818:$T_{K,z}$. Then all the highest degree parts of the $f_{i}$ must
973:degree of $f$ is $\gamma_{t}$ then, and the highest degree part is
979:$2\mathbb{Z}^{n}$. The highest degree parts of the generators are then
31:in [ PS ] , is a very useful property. It often implies that the
102:explicitly in [ PS ] . In the polynomial ring, stability means
106:[ PS ] give a strong geometric criterion for quadratic modules
110:[ P1 , P2 ] , where the geometric result from [ PS ] is applied
114:First, as shown in [ PS ] , stable quadratic modules are often
[1]   Done                    timeout 550 $PY -I runs/eps_test.py 4 $m > runs/eps4_$m.log 2>&1
[2]-  Done                    timeout 550 $PY -I runs/eps_test.py 4 $m > runs/eps4_$m.log 2>&1
[3]+  Done                    ( cd out; timeout 550 $PY -I src/numeric_k2.py 1/100000 1000000 1 > runs/numeric_k2_eps1e-5.log 2>&1 )
4 1/100000000000 [(24, 91, '3.007e-11', '1s'), (26, 105, '1.666e-11', '2s'), (28, 120, '1.950e-12', '3s'), (30, 136, '3.529e-13', '7s')]
4 1/1000000000000 [(24, 91, '3.007e-11', '1s'), (26, 105, '1.666e-11', '2s'), (28, 120, '1.945e-12', '3s'), (30, 136, '3.535e-13', '7s')]
parity 0 size 610 asym 0.0e+00 min diag>0 True eig min [1.17983910e-06 1.86510087e-06 2.73008396e-04] max 19.95
parity 1 size 1106 asym 0.0e+00 min diag>0 True eig min [1.10172492e-06 1.16121078e-06 1.17048060e-06] max 22.49
L(p_j^2)= [333333.3333333333, 333333.3333333333, 333333.3333333333] L(H)-E= 1.157584336465148e-100 normalised L(1)= 1.0
````

### TOOL RESULT  2027-01-01T12:26:14

````
The server returned HTTP 503 Service Unavailable.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

## ASSISTANT  2027-01-01T12:26:38

All three strengthenings hold: explicit ε for k=1,2,3,4, and claim 4 for every T ≥ 10+2|E|. Now building the certificate file and extending the checker.

### TOOL CALL Bash  2027-01-01T12:27:19

````
command:
cd /WORK/PC-9017952/out; cat > src/make_cert.py <<'E'
# Writes cert_eps.json: for k=1..4 and an explicit eps, functionals nu_M on forms in x of degree M=6k-1+n (n odd, n<=2k-1)
# that vanish on grad F_eps . v for deg v = n and are positive definite on squares. numpy and mpmath, no search.
# Stored: the values on the non-pivot monomials, as integers over 10^40, and the pivot monomials. The checker solves for the pivot values exactly.
import json, sys, os
import numpy as np, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 70
here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here, '..', 'verify.py')).read().split('\n# MAIN\n')[0])
EPS = {1: 10 ** 3, 2: 10 ** 5, 3: 10 ** 8, 4: 10 ** 11}
q = lambda x: mp.mpf(Fr(x).numerator) / Fr(x).denominator
out = []
for k, inv in EPS.items():
    pts = []
    for z in ZER:
        lam = z[0] + 2 * z[1]; a = mp.mpf(2 * z[0]) / (3 * lam); b = mp.mpf(2 * z[2]) / (3 * lam)
        pts += [(mp.cos((mp.acos(a) + 2 * mp.pi * i) / k), mp.cos((mp.acos(b) + 2 * mp.pi * j) / k)) for i in range(k) for j in range(k)]
    F = add((1, forms(k)[0]), (Fr(1, inv), pw(R2, 3 * k))); gr = [dif(F, j) for j in range(3)]
    for n in range(1, 2 * k, 2):
        M = 6 * k - 1 + n; E = exps(3, M); N0 = [mp.fsum(s ** e[0] * t ** e[1] for s, t in pts) for e in E]
        rows = [mul({e: Fr(1)}, g) for g in gr for e in exps(3, n)]
        W = [q(Fr(factorial(e[0]) * factorial(e[1]) * factorial(e[2]), factorial(M))) for e in E]
        A = mp.matrix(len(rows), len(E))
        for i, r in enumerate(rows):
            m = max(abs(x) for x in r.values())
            for j, e in enumerate(E):
                if e in r: A[i, j] = q(r[e] / m)
        b = -A * mp.matrix(N0); AW = A.copy()
        for j in range(len(E)):
            for i in range(len(rows)): AW[i, j] = A[i, j] * W[j]
        d = AW.T * mp.lu_solve(AW * A.T, b); nu = [N0[j] + d[j] for j in range(len(E))]
        X = np.array([[float(A[i, j] * mp.sqrt(W[j])) for j in range(len(E))] for i in range(len(rows))]); piv = []
        for _ in rows:   # greedy column pivoting
            c = int(np.argmax((X ** 2).sum(0))); piv.append(c); u = X[:, c] / np.linalg.norm(X[:, c]); X = X - np.outer(u, u @ X)
        out.append({"k": k, "eps_inverse": inv, "M": M, "pivots": sorted(piv), "nu": [None if j in piv else str(int(mp.nint(nu[j] * mp.mpf(10) ** 40))) for j in range(len(E))]})
        print(k, M, len(E), len(piv), flush=True)
json.dump(out, open(os.path.join(here, '..', 'cert_eps.json'), 'w'), separators=(',', ':'))
E
/PYTHON/bin/python3 - <<'E'
s=open('verify.py').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(a[:60],s.count(a)); s=s.replace(a,b)
r("import sys, time\n","from math import isqrt\nimport json, os, sys, time\n")
r("def info(s):","""def dn(x, n=4):
    \"\"\"decimal string, rounded down\"\"\"
    v = (Fr(x) * 10 ** n).__floor__(); return "%d.%0*d" % (v // 10 ** n, n, v % 10 ** n)
def up(x, n=4):
    \"\"\"decimal string, rounded up\"\"\"
    v = (Fr(x) * 10 ** n).__ceil__(); return "%d.%0*d" % (v // 10 ** n, n, v % 10 ** n)
def info(s):""")
r("""(%.4f > %.4f, %.4f > 2.25)" % (i1, i2, a * (g + 2 * h), 3 * b * b, (Fr(47, 20) - 3 * q) * (1 - 3 * q)))""",
  """(lower bound %s, upper bound %s, and lower bound %s against 2.25, rounded outward)" % (i1, i2, dn(a * (g + 2 * h)), up(3 * b * b), dn((Fr(47, 20) - 3 * q) * (1 - 3 * q))))""")
r("def moyal(A, B, d):","def moyal(A, B, d):")
# new claim 4
a=s.index("def claim4():"); b=s.index("def controls(c):")
new='''def padd(*L): return add(*L)          # polynomials in u=1/T and e=E/T use the same dictionaries
def claim4():
    good = True; d = 3
    F = add((1, robinson(*X3)), (Fr(1, 100), pw(R2, 3))); Ve = quartic(X3[0], X3[1]); V = add((1, F), (1, Ve)); H = hamiltonian(V, 3)
    e6 = exps(3, 6); const = lambda x: {(0, 0): Fr(x)} if x else {}
    rF = [mul(X3[i], dif(F, j)) for i in range(3) for j in range(3)]; rV = [mul(X3[i], dif(Ve, j)) for i in range(3) for j in range(3)]
    dl = [int(i == j) for i in range(3) for j in range(3)]
    mat = [[r.get(e, Fr(0)) for e in e6] for r in rF]; gram = [[sum(x * y for x, y in zip(r, t)) for t in mat] for r in mat]
    # scaled functional lam(a) = l(a) / T^(|a|/2), polynomial in u and e
    lam = {(0, 0, 0): const(1)}
    for e in exps(3, 2): lam[e] = const(gm(e))
    for e in exps(3, 4): lam[e] = const(10 * gm(e))
    c = {(1, 1): Fr(3, 2), (1, 0): Fr(-3)}; lam[(3, 1, 0)] = c; lam[(1, 3, 0)] = add((-1, c))
    N0 = {e: 10 ** 4 * (sum(z[0] ** e[0] * z[1] ** e[1] * z[2] ** e[2] for z in ZER) + Fr(gm(e), 10)) for e in e6}
    at = lambda A: add(*[(x, lam[k]) for k, x in A.items()])
    u1, u2 = {(1, 0): Fr(1)}, {(2, 0): Fr(1)}
    rhs = [add((dl[r], u2), (-1, mul(u1, at(rV[r]))), (-1, const(sum(x * N0[k] for k, x in rF[r].items())))) for r in range(9)]
    keys = sorted({k for r in rhs for k in r}); sol = {k: solve(gram, [r.get(k, Fr(0)) for r in rhs]) for k in keys}
    for n, e in enumerate(e6): lam[e] = add((1, const(N0[e])), (1, {k: sum(sol[k][r] * mat[r][n] for r in range(9)) for k in keys}))
    rows = all(add((1, at(rF[r])), (1, mul(u1, at(rV[r]))), (-dl[r], u2)) == {} for r in range(9))
    energy = add((1, at(F)), (1, mul(u1, at(Ve))), (Fr(3, 2), u2), (-1, {(2, 1): Fr(1)})) == {}
    def lp(a):                      # exp(-s^2 Laplacian/2) with s^2 = 1/(4T)
        L = []
        for t in product(*[range(x // 2 + 1) for x in a]):
            co = Fr(1)
            for x, y in zip(a, t): co *= Fr(factorial(x), factorial(x - 2 * y) * factorial(y)) * Fr(-1, 8) ** y
            L.append((co, mul({(2 * sum(t), 0): Fr(1)}, lam[tuple(x - 2 * y for x, y in zip(a, t))])))
        return add(*L)
    um, em = Fr(1, 10), Fr(1, 2); pos = True
    for par in (0, 1):
        B = [e for m in range(par, 4, 2) for e in exps(3, m)]; n = len(B)
        M = [[lp(tuple(x + y for x, y in zip(a, b))) for b in B] for a in B]
        M0 = [[m.get((0, 0), Fr(0)) for m in r] for r in M]
        bd = [[sum(abs(x) * um ** k[0] * em ** k[1] for k, x in m.items() if k != (0, 0)) for m in r] for r in M]
        w = [Fr(1000, isqrt(int(M0[i][i] * 10 ** 6))) for i in range(n)]
        pos &= pd_exact([[M0[i][j] - (sum(bd[i][l] * w[l] for l in range(n)) / w[i] if i == j else 0) for j in range(n)] for i in range(n)])
    good &= rows and energy and pos
    info("all T >= 10+2|E|: nine virial rows %s, energy row %s, position matrices positive definite on the whole range of (1/T, E/T) %s" % (rows, energy, pos))
    for E, T in ((Fr(0), Fr(10)), (Fr(-3), Fr(100)), (Fr(5), Fr(10 ** 6)), (Fr(-40), Fr(5000))):
        l = {k: sum(x * T ** (sum(k) // 2 - i[0]) * (E / T) ** i[1] for i, x in p.items()) for k, p in lam.items()}
        lin, pd, n = test_functional(H, l, [T] * 3, 3, 6, E, 3); good &= lin and pd
        info("E=%s T=%s: constraints %s, %dx%d moment matrix positive definite %s, L(p_j^2)=%s" % (E, T, lin, n, n, pd, T))
    report(4, good, "explicit sextic in d=3, K=3, k=1, L(p_j^2)=T: linear rows and positivity of the position matrices for all T >= 10+2|E| (the reduction to them is in proof.md), and full exact feasibility at 4 sampled (E,T).")

# ========== CLAIM 5 ==========
def bareiss_solve(A, b):
    """exact solution of a square integer system, None if singular"""
    n = len(A); M = [r[:] + [y] for r, y in zip(A, b)]; prev = 1
    for k in range(n):
        p = next((i for i in range(k, n) if M[i][k]), None)
        if p is None: return None
        M[k], M[p] = M[p], M[k]
        for i in range(k + 1, n):
            f = M[i][k]; g = M[k][k]
            M[i] = [0] * (k + 1) + [(g * M[i][j] - f * M[k][j]) // prev for j in range(k + 1, n + 1)]
        prev = M[k][k]
    x = [Fr(0)] * n
    for i in range(n - 1, -1, -1): x[i] = Fr(M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x
def pd_integer(A):
    """symmetric integer matrix, fraction-free elimination, True exactly when all leading principal minors are positive"""
    M = [r[:] for r in A]; n = len(M); prev = 1
    for k in range(n):
        g = M[k][k]
        if g <= 0: return False
        for i in range(k + 1, n):
            f = M[k][i]
            for j in range(i, n): M[i][j] = (g * M[i][j] - f * M[k][j]) // prev
        prev = g
    return True
def check_cert(c, eps):
    k, M = c["k"], c["M"]; n = M - 6 * k + 1; E = exps(3, M); piv = c["pivots"]; free = [j for j in range(len(E)) if j not in set(piv)]
    F = add((1, forms(k)[0]), (eps, pw(R2, 3 * k)))
    rows = [mul({e: Fr(1)}, dif(F, j)) for j in range(3) for e in exps(3, n)]
    if len(piv) != len(rows) or any(c["nu"][j] is None for j in free): return False
    den = 1
    for x in F.values(): den = den * x.denominator // gcd(den, x.denominator)
    R = [[int(r.get(e, 0) * den) for e in E] for r in rows]; nu = [None if x is None else int(x) for x in c["nu"]]
    x = bareiss_solve([[r[j] for j in piv] for r in R], [-sum(r[j] * nu[j] for j in free) for r in R])
    if x is None: return False
    for j, y in zip(piv, x): nu[j] = y
    if any(sum(a * y for a, y in zip(r, nu) if a) != 0 for r in R): return False      # nu kills grad F_eps . v exactly
    val = {e: Fr(y) for e, y in zip(E, nu)}; B = exps(3, M // 2); N = len(B); dg = [val[tuple(2 * i for i in b)] for b in B]
    if any(x <= 0 for x in dg): return False
    s = [Fr(10 ** 15, isqrt(int(x)) + 1) for x in dg]     # any positive scaling is allowed
    # entries times 10^(-5) scale: A = nearest integers, error at most 1/2 each, so (true matrix) >= A - (N/2) I
    sc = Fr(1); A = [[0] * N for _ in B]
    for i in range(N):
        for j in range(i, N): A[i][j] = A[j][i] = round(val[tuple(p + q for p, q in zip(B[i], B[j]))] * s[i] * s[j] * sc)
    for i in range(N): A[i][i] -= N
    return pd_integer(A)
def claim5():
    good = True; C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cert_eps.json")))
    for k, inv in ((1, 10 ** 3), (2, 10 ** 5), (3, 10 ** 8), (4, 10 ** 11)):
        cs = [c for c in C if c["k"] == k]; need = [6 * k - 1 + n for n in range(1, 2 * k, 2)]
        a = [c["M"] for c in cs] == need and all(check_cert(c, Fr(1, inv)) for c in cs)
        F = add((1, forms(k)[0]), (Fr(1, inv), pw(R2, 3 * k))); S = [mul({e: Fr(1)}, dif(F, j)) for j in range(3) for e in exps(3, 2 * k - 1)]
        b = poly_rank_mod(S, PR) == len(S); good &= a and b
        info("k=%d, eps=1/%d: functionals in degrees %s kill grad F_eps.v and are positive definite on squares %s, v -> grad F_eps.v injective %s" % (k, inv, need, a, b))
    report(5, good, "explicit potentials: eps = 10^-3, 10^-5, 10^-8, 10^-11 is admissible for k = 1, 2, 3, 4 (Lemma 8(ii)). With Theorem 1, proved in proof.md, the bound fails for these H.")
    return not check_cert([c for c in C if c["k"] == 2][0], Fr(1))

'''
s=s[:a]+new+s[b:]
r("def padd(*L): return add(*L)          # polynomials in u=1/T and e=E/T use the same dictionaries\n","")
r("from math import factorial, comb\n","from math import factorial, comb, gcd\n")
r("def controls(c):","def controls(c, c5):"); r("a and b and c[0] and c[1],","a and b and c[0] and c[1] and c5,")
r("a wrong momentum variance breaks the constraints (%s)\" % (a, b, c[0], c[1]))","a wrong momentum variance breaks the constraints (%s), the certificate for k=2 fails for eps=1 (%s)\" % (a, b, c[0], c[1], c5))")
r("\nclaim1(); claim2(); c = claim3(); claim4(); controls(c)","\n# MAIN\nclaim1(); claim2(); c = claim3(); claim4(); c5 = claim5(); controls(c, c5)")
r("    sc = Fr(1); A = [[0]","    A = [[0]"); r("* s[i] * s[j] * sc)","* s[i] * s[j])")
r("    # entries times 10^(-5) scale: A = nearest integers, error","    # after scaling the diagonal is near 10^30. A = nearest integers, error")
open('verify.py','w').write(s)
E
time /PYTHON/bin/python3 -I src/make_cert.py && ls -la cert_eps.json && (time python3 -I verify.py) > ../runs/v2.log 2>&1; cut -c1-230 ../runs/v2.log | tail -32

description:
Build epsilon certificates, extend and run the checker

timeout:
600000
````

### TOOL RESULT  2027-01-01T12:27:35

````
1 6 28 9
2 12 91 9
2 14 120 30
3 18 190 9
3 20 231 30
3 22 276 63
4 24 325 9
4 26 378 30
4 28 435 63
4 30 496 108

real	0m6.282s
user	0m6.255s
sys	0m0.024s
-rw-rw-r-- 1 user user 42585 Jan  1 12:27 cert_eps.json
   k=4: D=24, K=15, 160 zeros, rank on forms of degree K: 136 of 136, rank of v -> grad F0.v for deg v=7: 108 of 108
CLAIM 1: PASS  main theorem: its finite algebraic inputs (Lemma 5 on the Robinson form, and Lemmas 6 and 7 for k=1,2,3,4) hold exactly. The theorem for every k rests on proof.md.
   k=1, eps=1e-6, E=7/3: 13 pairs (O1,O2) in the budget, leading symbols exact, kernel dimension equals the number 1 of Euler pairs, their symbols have leading part 2k*Ve*dG/dt
   k=2, eps=1e-6, E=7/3: 116 pairs (O1,O2) in the budget, leading symbols exact, kernel dimension equals the number 10 of Euler pairs, their symbols have leading part 2k*Ve*dG/dt
   G=x^(0, 0, 0) t^3: corrected pair has leading degree 8 as stated: True
   G=x^(1, 0, 0) t^3: corrected pair has leading degree 9 as stated: True
   G=x^(0, 0, 0) t^5: corrected pair has leading degree 12 as stated: True
CLAIM 2: PASS  leading symbols of the constraint operators (Lemmas 3 and 4) checked exactly for every pair at k=1,2, and for t^3, t^5. All k: proof.md.
   inequalities for all T >= 20+2|E|: True True  (lower bound 17.1664, upper bound 15.8752, and lower bound 2.3487 against 2.25, rounded outward)
   E=0 T=20: constraints True, 45x45 moment matrix positive definite True, L(p_j^2)=20/3
   E=-5 T=30: constraints True, 45x45 moment matrix positive definite True, L(p_j^2)=25/3
   E=3 T=10000: constraints True, 45x45 moment matrix positive definite True, L(p_j^2)=10003/3
   E=17/3 T=1000000000: constraints True, 45x45 moment matrix positive definite True, L(p_j^2)=3000000017/9
CLAIM 3: PASS  explicit quartic in d=4, K=2, k=1: inequalities of the proof for all T >= 20+2|E| and full exact feasibility at 4 sampled (E,T).
   all T >= 10+2|E|: nine virial rows True, energy row True, position matrices positive definite on the whole range of (1/T, E/T) True
   E=0 T=10: constraints True, 84x84 moment matrix positive definite True, L(p_j^2)=10
   E=-3 T=100: constraints True, 84x84 moment matrix positive definite True, L(p_j^2)=100
   E=5 T=1000000: constraints True, 84x84 moment matrix positive definite True, L(p_j^2)=1000000
   E=-40 T=5000: constraints True, 84x84 moment matrix positive definite True, L(p_j^2)=5000
CLAIM 4: PASS  explicit sextic in d=3, K=3, k=1, L(p_j^2)=T: linear rows and positivity of the position matrices for all T >= 10+2|E| (the reduction to them is in proof.md), and full exact feasibility at 4 sampled (E,T).
   k=1, eps=1/1000: functionals in degrees [6] kill grad F_eps.v and are positive definite on squares True, v -> grad F_eps.v injective True
   k=2, eps=1/100000: functionals in degrees [12, 14] kill grad F_eps.v and are positive definite on squares True, v -> grad F_eps.v injective True
   k=3, eps=1/100000000: functionals in degrees [18, 20, 22] kill grad F_eps.v and are positive definite on squares True, v -> grad F_eps.v injective True
   k=4, eps=1/100000000000: functionals in degrees [24, 26, 28, 30] kill grad F_eps.v and are positive definite on squares True, v -> grad F_eps.v injective True
CLAIM 5: PASS  explicit potentials: eps = 10^-3, 10^-5, 10^-8, 10^-11 is admissible for k = 1, 2, 3, 4 (Lemma 8(ii)). With Theorem 1, proved in proof.md, the bound fails for these H.
CONTROLS: PASS  wrong inputs are rejected: quartics through the ten zeros exist (True), a degenerate form has syzygies (True), a smaller mixed moment breaks positivity (True), a wrong momentum variance breaks the constraints (True
time 10 s
ALL PASS

real	0m10.006s
user	0m9.982s
sys	0m0.020s
````

## ASSISTANT  2027-01-01T12:27:41

The checker passes with the new claims in 10 s. Now the proof, README, sources, result and log.

### TOOL CALL Bash  2027-01-01T12:28:38

````
command:
cd /WORK/PC-9017952/out; sed -n 56,120p ..//PAPERS/0807.4403.txt | cut -c1-300 | head -40; sed -n 566,582p ..//PAPERS/0807.4403.txt; /PYTHON/bin/python3 - <<'E'
s=open('proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1 and s.count(b)==1,(a[:50],s.count(a),s.count(b)); i=s.index(a); j=s.index(b); assert i<j; s=s[:i]+new+s[j:]
r("**Theorem 1.** Let $k\\ge1$ and $d=3$. There is $\\varepsilon_k>0$ such that for every $0<\\varepsilon<\\varepsilon_k$ the operator $H=\\frac12p^2+V_{k,\\varepsilon}$ has these properties.",
"""Call $\\varepsilon>0$ *admissible for $k$* if this holds: whenever $v=(v_1,v_2,v_3)$ is a triple of forms in $\\mathbb R[x]$ of one degree $n\\le2k-1$ and $\\nabla F_\\varepsilon\\cdot v$ is zero or a sum of squares of real forms in $x$, then $v=0$.
Lemma 8 shows that all sufficiently small $\\varepsilon$ are admissible for $k$, and that $10^{-3},10^{-5},10^{-8},10^{-11}$ are admissible for $k=1,2,3,4$.

**Theorem 1.** Let $k\\ge1$, $d=3$, and let $\\varepsilon>0$ be admissible for $k$. Then $H=\\frac12p^2+V_{k,\\varepsilon}$ has these properties.""")
r("So the answer to the question is No for every $k$. Theorem 1 gives existence of $\\varepsilon_k$ by compactness and no numerical value of it.\nFor $k=1$ there is also a fully explicit example with explicit functionals.",
"""So the answer to the question is: No, for every $k$ there is an $H$ for which no finite $C(H,E,k)$ exists. For $k\\le4$ the potential is explicit. For $k\\ge5$ Lemma 8 gives admissible $\\varepsilon$ by compactness, without a numerical value.
In Theorem 1 the functionals come from a separation argument. For $k=1$ there are also two examples with explicit functionals.""")
r("\n**Conventions.** Operators","""
**Theorem 4.** Let $d=3$ and $V=R(q)+\\frac1{100}|q|^6+P(q)$. $H=\\frac12p^2+V$ is in the class. At $K=3$, for every real $E$ and every real $T\\ge10+2|E|$ there is an explicit feasible $L_T$ with $L_T(p_j^2)=T$ for $j=1,2,3$. The positivity part of the proof is an exact computer check of two rational matrices.

**Where these levels sit.** Theorems 3 and 4 are at $2K=D$. There the energy constraint is only $L(H)=E$. Keren (arXiv 2608.07047, Sec. VII) says about this case: "When $\\deg V=2K$ the budget vanishes, (E) retains only $\\langle H\\rangle=E$, and no bound of this form can survive".
The example given there, due to Ye Zhou, is $H=\\frac12p^2+q^{2r}$ at $K=r$, with $\\langle p^{2k}\\rangle$ unbounded for $k\\ge2$. Those $k$ violate $2k-2\\le2K-D=0$, so they are outside the question. For $k=1$ the bound holds in that example, because $q^{2r}$ is a square and $L(H)=E$ gives $L(p^2)\\le2E$.
The case $k=1$ at $2K=D$ is inside the stated range, both in the question and in Conjecture 1 (which has $k\\le K-\\frac12\\deg V+1$), and Theorems 3 and 4 show that the bound fails there.
Theorem 1 for $k\\ge2$ is not in this corner. It has $2K-D=2k-2\\ge2$, so the constraints $L(OH)=E\\,L(O)$ are active for all $O$ of degree up to $2k-2$, and $L(p_j^2)$ is unbounded all the same.

**Conventions.** Operators""")
cut("*Proof.* $V$ is continuous and bounded below. Essential","For $V_{k,\\varepsilon}$: $F_0\\ge0$","""*Proof.* Put $W=V-\\inf V+1\\ge1$ and $A=-\\frac12\\Delta+W$ on $C_c^\\infty(\\mathbb R^d)$. $A$ is symmetric and $A\\ge1$. So $A$ is essentially self-adjoint if $\\ker A^*=\\{0\\}$.
Let $u\\in L^2$ with $A^*u=0$, that is $-\\frac12\\Delta u+Wu=0$ in the sense of distributions. Since $W$ is smooth, $u$ is smooth by elliptic regularity. $W$ is real, so we may take $u$ real. Let $\\eta\\in C_c^\\infty$ with $0\\le\\eta\\le1$ and $\\eta=1$ near 0, and $\\eta_R(q)=\\eta(q/R)$.
Since $\\nabla u\\cdot\\nabla(\\eta_R^2u)=|\\nabla(\\eta_Ru)|^2-|\\nabla\\eta_R|^2u^2$, multiplying the equation by $\\eta_R^2u$ and integrating gives
$$\\tfrac12\\int|\\nabla(\\eta_Ru)|^2+\\int W\\eta_R^2u^2=\\tfrac12\\int|\\nabla\\eta_R|^2u^2\\le\\tfrac1{2R^2}\\|\\nabla\\eta\\|_\\infty^2\\|u\\|^2 .$$
The left side is at least $\\int\\eta_R^2u^2$. Let $R\\to\\infty$. Then $u=0$.
Let $\\bar A\\ge1$ be the closure and $\\|\\bar A\\psi\\|\\le1$. Then $\\|\\psi\\|\\le1$, and $\\frac12\\|\\nabla\\psi\\|^2+\\int W|\\psi|^2\\le1$, first for $\\psi\\in C_c^\\infty$ in the form $\\frac12\\|\\nabla\\psi\\|^2+\\int W|\\psi|^2=\\langle\\psi,A\\psi\\rangle$ and then by approximation in the graph norm and Fatou's lemma.
So these $\\psi$ are bounded in $H^1$, and $\\int_{|q|>R}|\\psi|^2\\le1/\\inf_{|q|>R}W\\to0$ uniformly. By Rellich's theorem on balls the set of these $\\psi$ is precompact in $L^2$. So $\\bar A^{-1}$ is compact. $H$ differs from $A$ by a constant. $\\square$

""")
i=s.index("**Lemma 8.** There is $\\varepsilon_k>0$"); j=s.index("## 6. Proof of Theorem 1")
s=s[:i]+"""**Lemma 8.** (i) For every $k$ there is $\\varepsilon_k>0$ such that every $0<\\varepsilon<\\varepsilon_k$ is admissible for $k$.
(ii) $\\varepsilon=10^{-3},10^{-5},10^{-8},10^{-11}$ is admissible for $k=1,2,3,4$ respectively (computer-assisted, in exact arithmetic).

*Proof.* For even $M$ let $\\Sigma^x_M\\subset\\mathbb R[x]$ be the cone of sums of squares of real forms in $x$ of degree $M/2$, and $\\Sigma^x_M=\\{0\\}$ for odd $M$. These cones are closed (the proof of Lemma 2(a) applies word for word). For $\\deg v=n\\le2k-1$ put $M=6k-1+n\\le8k-2=2(4k-1)$.

(i) First let $\\varepsilon=0$ and $\\nabla F_0\\cdot v\\in\\Sigma^x_M$. If $M$ is even, $\\nabla F_0\\cdot v=\\sum a_i^2$ vanishes on $Z_k$, so each $a_i$ vanishes on $Z_k$. Its degree is $M/2\\le4k-1$, so $a_i=0$ by Lemma 6. So in all cases $\\nabla F_0\\cdot v=0$, and $v=0$ by Lemma 7.
Now suppose that for some $n$ there are $\\varepsilon_m\\to0$ and $v_m\\ne0$ of degree $n$ with $\\nabla F_{\\varepsilon_m}\\cdot v_m\\in\\Sigma^x_M$. Scale by a positive factor to $\\|v_m\\|=1$. Along a subsequence $v_m\\to v$ with $\\|v\\|=1$, and $\\nabla F_0\\cdot v\\in\\Sigma^x_M$ because the cone is closed. This contradicts the case $\\varepsilon=0$.
So each of the $2k$ values of $n$ has a positive threshold. Let $\\varepsilon_k$ be the smallest one.

(ii) Two exact checks are enough. First, $v\\mapsto\\nabla F_\\varepsilon\\cdot v$ is injective on triples of degree $2k-1$, and then, after multiplication by a power of $x_1$, also on triples of lower degree. This settles odd $M$, that is even $n$.
Second, for each odd $n\\le2k-1$ there is a linear functional $\\nu_M$ on the forms of degree $M$ in $x$ with $\\nu_M(\\nabla F_\\varepsilon\\cdot v)=0$ for all $v$ of degree $n$ and $\\nu_M(a^2)>0$ for all real forms $a\\ne0$ of degree $M/2$.
If $\\nabla F_\\varepsilon\\cdot v=\\sum a_i^2$, then $\\sum\\nu_M(a_i^2)=0$, so all $a_i=0$, $\\nabla F_\\varepsilon\\cdot v=0$ and $v=0$.
The file `cert_eps.json` contains such $\\nu_M$ for $k\\le4$, ten functionals in all. It stores the values on all but $3\\binom{n+2}2$ monomials, and the checker computes the remaining values exactly from the equations $\\nu_M(\\nabla F_\\varepsilon\\cdot v)=0$.
Positivity: the matrix $(\\nu_M(x^{\\alpha+\\beta}))$ of size $N$ is scaled by a positive diagonal matrix on both sides and rounded to an integer matrix $B$. The rounding changes each entry by at most $\\frac12$, so the scaled matrix is at least $B-\\frac N2$ times the identity. The checker shows with integer elimination that $B-N$ times the identity is positive definite. $\\square$

**Lemma 9.** Let $\\varepsilon$ be admissible for $k$.
(a) If $v\\ne0$ is a triple of forms in $(x,y)$ of one degree at most $2k-1$, then $\\nabla F_\\varepsilon\\cdot v\\notin\\Sigma_M$, with $M=6k-1+\\deg v$. In particular it is not zero.
(b) If $h\\ne0$ is a form in $(x,y)$ of degree at most $2k-2$, then $V_eh\\notin\\Sigma_M$, with $M=4k+\\deg h$. In particular it is not zero.

*Proof.* (a) Let $v^{[q]}\\ne0$ be the part of $v$ of highest degree $q$ in $y$. The coefficients of $v^{[q]}$ as a polynomial in $y$ are triples of forms in $x$ of degree $\\deg v-q$. By admissibility (the case where $\\nabla F_\\varepsilon\\cdot v$ is zero) $\\nabla F_\\varepsilon\\cdot v^{[q]}\\ne0$, and this is the part of highest degree in $y$ of $\\nabla F_\\varepsilon\\cdot v$. So $\\nabla F_\\varepsilon\\cdot v\\neq0$, which settles odd $M$.
Suppose $M$ is even and $\\nabla F_\\varepsilon\\cdot v=\\sum a_i^2$. Let $q'$ be the highest degree in $y$ of the $a_i$ and $b_i$ the part of $a_i$ of degree $q'$ in $y$. Then $\\sum b_i^2\\ne0$ is the part of highest degree in $y$, so $\\nabla F_\\varepsilon\\cdot v^{[q]}=\\sum b_i^2$.
For each fixed $y=\\eta\\in\\mathbb R^3$ the $b_i(\\cdot,\\eta)$ are forms in $x$ of degree $\\frac M2-q'$. By admissibility $v^{[q]}(\\cdot,\\eta)=0$. This holds for all $\\eta$, so $v^{[q]}=0$, a contradiction.

(b) $V_e=P\\circ\\varphi\\ne0$, because $P\\ne0$ and the entries of $\\varphi$ are algebraically independent (freeness). So $V_eh\\ne0$, which settles odd $M$. Suppose $M$ is even and $V_eh=\\sum a_i^2$ with real forms $a_i$ of degree $M/2\\le3k-1$. For $z\\in Z_k$ and $y\\in\\mathbb R^3$ the left side is zero at $(z,y)$, so $a_i(z,y)=0$.
Each coefficient of $a_i$ as a polynomial in $y$ is a form in $x$ of degree at most $3k-1\\le4k-1$ that vanishes on $Z_k$. By Lemma 6 it is zero. So $V_eh=0$, a contradiction. $\\square$

"""+s[j:]
r("Part 1 was shown in Section 1. Let $0<\\varepsilon<\\varepsilon_k$, $D=6k$","Part 1 was shown in Section 1. Let $\\varepsilon$ be admissible for $k$, $D=6k$")
r("Indeed Lemma 8 and the remark after Lemma 4 show","Indeed Lemma 9 and the remark after Lemma 4 show")
r("and neither is in $\\Sigma_M$ by Lemma 8.","and neither is in $\\Sigma_M$ by Lemma 9.")
r("$H_3$ as in Theorem 1,","$H_3$ as in Theorem 1 (an admissible $\\varepsilon$ exists by Lemma 8),")
i=s.index("## 8. What was checked by computer")
s=s[:i]+"""## 8. Proof of Theorem 4

**The class.** $R\\ge0$, so $V\\ge\\frac1{100}|q|^6-C|q|^4\\to\\infty$, and Lemma 1 applies. Put $F=R+\\frac1{100}|q|^6$.

**The functional.** For a multi-index $\\alpha$ let $g(\\alpha)$ be the moment of three independent standard Gaussian variables. Let $c=\\frac12(3E-6T)$. Define $\\ell$ on polynomials in $q$ of degree at most 6 as follows. It is zero on odd degrees, $\\ell(1)=1$, $\\ell(q^\\alpha)=T\\,g(\\alpha)$ for $|\\alpha|=2$, and
$\\ell(q^\\alpha)=10T^2g(\\alpha)$ for $|\\alpha|=4$ except $\\ell(q_1^3q_2)=c$ and $\\ell(q_1q_2^3)=-c$. For $|\\alpha|=6$
$$\\ell(q^\\alpha)=10^4T^3\\Big(\\sum_{\\zeta\\in Z}\\zeta^\\alpha+\\tfrac1{10}g(\\alpha)\\Big)+\\sum_{i,j=1}^3w_{ij}\\,[q^\\alpha](q_i\\partial_jF),$$
where $[q^\\alpha]f$ is the coefficient of $q^\\alpha$ in $f$. The numbers $w_{ij}$ are fixed by the nine linear equations $\\ell(q_i\\partial_jV)=T\\delta_{ij}$. Their matrix is the Gram matrix of the coefficient vectors of the nine forms $q_i\\partial_jF$. It is invertible (exact check), so $w$ exists and is unique.
Let $L_T=\\ell\\otimes\\gamma_T$, with independent centred Gaussian $y_j$ of variance $T$. Then $L_T(1)=1$ and $L_T(p_j^2)=T$.

**Linear constraints.** $K=3$ and $D=6$, so again $\\deg O\\le2$ in the commutator and $O$ is constant in the energy constraint. As in Section 7 the symbols for $O=q_j$, $q_iq_j$, $p_ip_j$ are odd in $y$, the symbol for $O=p_j$ is odd in $q$, and $O=q_ip_j$ gives $T\\delta_{ij}-\\ell(q_i\\partial_jV)=0$.
Energy: summing the equations for $i=j$ and using Euler's relation gives $6\\ell(F)+4\\ell(P)=3T$. Since $\\ell(P)=2c=3E-6T$, $\\ell(F)=\\frac92T-2E$ and $\\ell(V)=E-\\frac32T$. So $L_T(H)=\\frac32T+\\ell(V)=E$.

**Positivity.** The reduction in Section 7 works for every $d$ and $K$ when $\\ell'$ is defined on polynomials of degree at most $2K$. Here $\\sigma^2=1/(4T)$, and it is enough that $\\ell'(f^2)\\ge0$ for real $f$ with $\\deg f\\le3$, where $\\ell'(f)=\\ell(e^{-\\sigma^2\\Delta/2}f)$.
Put $u=1/T$ and $e=E/T$. For $T\\ge10+2|E|$ we have $0<u\\le\\frac1{10}$ and $|e|\\le\\frac12$. The numbers $\\ell'(q^\\alpha)/T^{|\\alpha|/2}$ are polynomials in $u$ and $e$ with rational coefficients, because $c/T^2=\\frac32eu-3u$, $\\sigma^2/T=u^2/4$, and the equations for $w_{ij}/T^3$ have right-hand sides that are polynomials in $u$ and $e$.
So the moment matrix of $\\ell'$ on monomials of degree at most 3, scaled by powers of $\\sqrt T$, is $M(u,e)=M_0+M_1(u,e)$, where $M_0$ is constant and $M_1$ contains all nonconstant terms. It splits into the block of degrees 0 and 2 (size 7) and the block of degrees 1 and 3 (size 13).
Let $B_{ij}$ be the sum of the absolute values of the terms of $(M_1)_{ij}$ at $u=\\frac1{10}$, $e=\\frac12$. Then $|(M_1)_{ij}|\\le B_{ij}$ on the whole range. For any weights $\\omega_i>0$ we have $2|(M_1)_{ij}\\xi_i\\xi_j|\\le B_{ij}(\\xi_i^2\\omega_j/\\omega_i+\\xi_j^2\\omega_i/\\omega_j)$, so $M(u,e)\\ge M_0-\\mathrm{diag}\\big(\\sum_jB_{ij}\\omega_j/\\omega_i\\big)$.
The checker forms the matrix on the right with rational weights for both blocks and shows by exact elimination that it is positive definite. $\\square$

## 9. What was checked by computer

The proofs of Lemma 8(ii) and Theorem 4 use exact computer checks, as stated there. Nothing else in the proofs depends on a computation. `verify.py` does the following in exact arithmetic.
- The identities and rank statements of Lemma 5, and Lemmas 6 and 7 for $k=1,2,3,4$ (ranks modulo a prime, which are lower bounds for the true ranks).
- Lemmas 3 and 4 for all operator pairs in the budget at $k=1,2$, and for $G$ with $t^3$ and $t^5$.
- The inequalities at the end of Section 7, and the complete feasibility of the functional of Theorem 3 at four pairs $(E,T)$ with the full $45\\times45$ moment matrix.
- The linear rows and the matrix inequality of Section 8 for all $T\\ge10+2|E|$, and the complete feasibility of the functional of Theorem 4 at four pairs $(E,T)$ with the full $84\\times84$ moment matrix.
- The ten functionals and the injectivity in Lemma 8(ii).

`src/numeric_k2.py` is a floating-point test at $k=2$ ($D=12$, $K=7$), among others at the admissible value $\\varepsilon=10^{-5}$. It builds functionals that solve the constraint rows that are even under $(q,p)\\to(-q,-p)$ and under time reversal (the others vanish by symmetry).
The full moment matrix of size 1716, scaled to unit diagonal, has smallest eigenvalue about $10^{-6}$, and $L(p_j^2)\\approx3.3\\cdot10^5$. This eigenvalue is small because forms of degree 7 are poorly separated by the 40 zeros. It is far above double-precision rounding (about $10^{-14}$ for a matrix of this size and norm), but no rigorous error bound was computed. This is evidence only. The proof does not use it.

## 10. Relation to earlier work and limits

- Keren (arXiv 2608.07047) states the bound as the first half of Conjecture 1 and proves the case $d=2$, $V$ quartic, $K=3$, $k=2$ (Proposition 1) from a sum-of-squares decomposition of $V-\\min V$. The remark in Sec. VII on $\\deg V=2K$ is compared with our results in Section 0.
- Zhou and Keren (arXiv 2610.07775, Lemma III.1) prove the bound in the whole range $k\\le K-D/2+1$ under three sum-of-squares hypotheses.
  There is no conflict. If the hypothesis (III.1) of that lemma held for our potentials, $\\langle H\\rangle=E$ alone would bound $L(p_j^2)$. So it fails for them. The sum-of-squares hypothesis cannot simply be dropped.
- Origin of the method. The step "leading forms cannot cancel, so the cone is closed and contains few elements" is the stability technique for quadratic modules in commutative polynomial rings. Netzer (arXiv 0807.4403, Definition 2.2, Theorem 2.3) credits the notion and the closedness theorem to Powers and Scheiderer, and gives degree conditions of this kind.
  What is added here is the version for the truncated Weyl algebra with the constraint space $U$: the exact lift of the Euler relation (Lemma 3), the lower term $V_e$, and forms with enough real zeros for every $k$.
- Other known ingredients: Robinson's form and its ten zeros, the quartic form of Choi and Lam behind Theorem 3 (see Reznick, arXiv 0707.2156, Section 1), and Gaussian states.
- The potential depends on $k$. We do not give one $H$ for which the bound fails for all $k$ at once. Part 3 gives one $H$ for all $k'\\le k$.
- For $k\\ge2$ the unbounded functionals are shown to exist but are not written down. For $k\\ge5$ no value of $\\varepsilon$ is given.
- Dimensions 1 and 2 are not treated.
"""
open('proof.md','w').write(s)
E
grep -n ";" proof.md | head -3; grep -n "Lemma 8\|varepsilon_k\|Reed" proof.md | cut -c1-140

description:
Revise the proof document
````

### TOOL RESULT  2027-01-01T12:28:38

````
## 1. Introduction

Preorderings and quadratic modules in the real polynomial ring are of great importance in real algebraic geometry.
They correspond to semi-algebraic sets in a similar way as ideals correspond to algebraic sets. However, it is much more difficult to deal with preorderings
and quadratic modules than with ideals in general. Nevertheless, substantial progress has been made in this field in the last fifteen years.
The basic setup is the following. We take finitely many real polynomials $f_{1},\ldots,f_{s}\in\mathbb{R}[\underline{X}]=\mathbb{R}[X_{1},\ldots,X_{n}]$ and consider the basic closed
semi-algebraic set

$\mathcal{S}=\mathcal{S}(f_{1},\ldots,f_{s}):=\left\{x\in\mathbb{R}^{n}\mid f_{1}(x)\geq 0,\ldots,f_{s}(x)\geq 0\right\},$

as well as the corresponding preordering

$\PO(f_{1},\ldots,f_{s}):=\left\{\sum_{e\in\{0,1\}^{s}}\sigma_{e}f_{1}^{e_{1}}\cdots f_{s}^{e_{s}}\mid\sigma_{e}\in\mathbb{R}[\underline{X}]^{2}\right\}$

and the smaller quadratic module

$\QM(f_{1},\ldots,f_{s})=\left\{\sigma_{0}+\sigma_{1}f_{1}+\cdots+\sigma_{s}f_{s}\mid\sigma_{i}\in\sum\mathbb{R}[\underline{X}]^{2}\right\},$

where $\sum\mathbb{R}[\underline{X}]^{2}$
denotes the set of sums of squares of polynomials. Elements from the preordering are obviously nonnegative as polynomial functions on the semi-algebraic set.
Now one can ask if the preordering or quadratic module contains all such nonnegative polynomials. Although this is not true in general, several Positivstellensätze give
representations of nonnegative polynomials. For example, if the semi-algebraic set is compact, the preordering at least contains all strictly positive polynomials,
by [ Sch2 ] . For quadratic modules or noncompact sets, this result fails in general. See for example [ M1 , PD ] for an extensive exposure of the field.

Another question concerns the Moment Problem. We say that the
preordering/ quadratic module $M$ has the Strong Moment
Property , if every linear functional on $\mathbb{R}[\underline{X}]$ which
is nonnegative on $M$ is integration with respect to a measure on
the corresponding semi-algebraic set. The result from [ Sch2 ]
implies that every preordering describing a compact semi-algebraic
set has the Strong Moment Property, and [ Sch3 ] gives a
criterion for the case of a noncompact set, see also [ M1 , N ] .

If one already knows that a polynomial belongs to the preordering
or quadratic module, it is another problem how to find an
explicit sums of squares representation. In general, the degree of
the sums of squares used in the representation of some $f$ can not
be bounded by a function that only depends on the degree of $f$.
For example, in the case of a compact set $\mathcal{S},$ one has to take
into account the degree, the size of the coefficients and the
$\displaystyle=\deg\left(\sum_{i=0}^{s}\sigma_{i}(f_{i}-f_{i}^{\max})\right)$

$\displaystyle\leq\max_{i}\left\{\deg(\sigma_{i}(f_{i}-f_{i}^{\max})\right\}$

$\displaystyle<\max_{i}\left\{\deg(\sigma_{i}f_{i})\right\},$

so $M$ is not totally stable.
Conversely, for any sum of squares $\sigma_{j}$, the highest degree
part of $\sigma_{j}f_{j}$ lies in $\QM(f_{1}^{\max},\ldots,f_{s}^{\max}).$ So
when adding elements of the form $\sigma_{i}f_{i}$, the highest degree
parts cannot cancel out, if
$\supp\left(\QM(f_{1}^{\max},\ldots,f_{s}^{\max})\right)=\{0\}$. So
$M$ is totally stable.∎

The good thing about Proposition 4.2 is, that it allows to
link total stability to a geometric condition, via Proposition
2.1 :
18:Lemma 8 shows that all sufficiently small $\varepsilon$ are admissible for $k$, and that $10^{-3},10^{-5},10^{-8},10^{-11}$ are admissibl
28:So the answer to the question is: No, for every $k$ there is an $H$ for which no finite $C(H,E,k)$ exists. For $k\le4$ the potential is e
178:**Lemma 8.** (i) For every $k$ there is $\varepsilon_k>0$ such that every $0<\varepsilon<\varepsilon_k$ is admissible for $k$.
185:So each of the $2k$ values of $n$ has a positive threshold. Let $\varepsi
[... 371 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:29:20

````
command:
cd /WORK/PC-9017952/out; cat > README.md <<'E'
# No: for every k there is an H for which the eigenstate equations do not bound p^(2k) within the degree budget

**Result.** For every integer $k\ge1$ (and every dimension $d\ge3$) there is a Hamiltonian $H=\frac12p^2+V$ with polynomial $V\to\infty$, hence bounded below and self-adjoint with discrete spectrum, such that for every real $E$ the feasible functionals at the
first admissible level $K=D/2+k-1$ have unbounded $L(p_1^{2k})$. In $d=3$ even $L(p_j^2)$ is unbounded there, for each $j$. So no finite $C(H,E,k)$ exists for this $H$, and the first half of Conjecture 1 of Keren (arXiv 2608.07047), which is stated for all $H$ of this class, is false for every $k$.
This does not say that the bound fails for every $H$. It is known to hold under sum-of-squares hypotheses (see below).

The potential in $d=3$ is $V=R(\varphi_k)+\varepsilon|q|^{6k}+P(\varphi_k)$. Here $R$ is Robinson's nonnegative sextic, $\varphi_k$ is a map built from the Chebyshev polynomial $T_k$, $P=X_1X_2(X_1^2-X_2^2)$, and $\varepsilon>0$ is small. $D=6k$ and $K=4k-1$.
The values $\varepsilon=10^{-3},10^{-5},10^{-8},10^{-11}$ work for $k=1,2,3,4$. For larger $k$ every sufficiently small $\varepsilon$ works.

**Why it happens.** If the bound held, duality would give an identity $C-p_j^2=\sum A^\dagger A-(\text{constraints})$. The leading symbol of every constraint operator is $\nabla F\cdot v$ or $V_eh$. Both vanish at the zeros of $R(\varphi_k)$ when $\varepsilon=0$.
These zeros lie on no form of degree $K$, so such a symbol is never a sum of squares, and this persists for small $\varepsilon$.

## Claims

1. **Main theorem.** The statement above, for all $k\ge1$, all $d\ge3$ and all real $E$. The same $H$ also fails for all $k'\le k$. Proved in `proof.md` (Theorem 1, Corollary 2). The checker tests the finite algebraic inputs for $k=1,2,3,4$.
2. **Leading symbols.** The Euler relation $q\cdot\nabla F=DF$ lifts to an exact cancellation in the Weyl algebra, and the remaining leading symbols are as stated. Proved in `proof.md` (Lemmas 3 and 4). Checked exactly for all operator pairs at $k=1,2$.
3. **Explicit quartic.** $d=4$, $K=2$, $k=1$, $V=w^4+x^2y^2+y^2z^2+z^2x^2-4wxyz+\frac1{20}(x^4+y^4+z^4)-\frac12|q|^2$. For every real $E$ and every $T\ge20+2|E|$ there is an explicit feasible $L_T$ with $L_T(p_j^2)=(E+T)/3$. Proved in `proof.md` (Theorem 3). The full feasibility is also checked exactly at four pairs $(E,T)$.
4. **Explicit sextic.** $d=3$, $K=3$, $k=1$, $V=R+\frac1{100}|q|^6+P$. For every real $E$ and every $T\ge10+2|E|$ there is an explicit feasible $L_T$ with $L_T(p_j^2)=T$. Proved in `proof.md` (Theorem 4), where the positivity of two matrices for the whole range of $T$ is an exact computer check. The full feasibility is also checked exactly at four pairs $(E,T)$.
5. **Explicit potentials for $k\le4$.** The four values of $\varepsilon$ above satisfy the hypothesis of Theorem 1. Shown by ten exact functionals in `cert_eps.json` (Lemma 8(ii)), which the checker completes and tests in exact arithmetic.

## Where these examples sit in the budget

Keren writes in Sec. VII: "When $\deg V=2K$ the budget vanishes, (E) retains only $\langle H\rangle=E$, and no bound of this form can survive". The example there, due to Ye Zhou, is $q^{2r}$ at $K=r$, with unbounded $\langle p^{2k}\rangle$ for $k\ge2$. Those $k$ are outside the range $2k-2\le2K-D$, and for $k=1$ the bound holds in that example. So it does not answer the question.

- Claims 3 and 4 are at $2K=D$ with $k=1$. This case is inside the stated range of the question and of Conjecture 1, although the budget is zero there. The bound fails.
- Claim 1 for $k\ge2$ has $2K-D=2k-2\ge2$. The equations $L(OH)=E\,L(O)$ are active for all $O$ up to degree $2k-2$, and $L(p_j^2)$ is still unbounded. Claim 5 makes $H$ explicit there for $k=2,3,4$.

## Reproduce

`python3 -I verify.py` from this folder. Standard library only, exact arithmetic, about ten seconds. It reads `cert_eps.json`. The output is in `check_output.txt`. It includes wrong inputs that must fail.
`src/make_cert.py` (numpy, mpmath) writes `cert_eps.json`. `src/find_primes.py` found the primes used in claim 1. `src/explore_k1_d3.py` found the parameters of claim 4.
`src/numeric_k2.py` (numpy, floating point, evidence only, run for example as `python3 -I src/numeric_k2.py 1/100000 1000000 1` for $\varepsilon$, a scale and $E$) builds full functionals at $k=2$, $D=12$, $K=7$ with a moment matrix of size 1716. Its smallest eigenvalue at unit diagonal is about $10^{-6}$, with no rigorous error bound. The output for three values of $\varepsilon$ is in `runs/`.

## Closest earlier results and what is new

- Zhou and Keren, arXiv 2610.07775, Lemma III.1, prove the bound in the whole range under three sum-of-squares hypotheses. Our potentials violate the first of them, so there is no conflict.
- Keren, arXiv 2608.07047, poses the bound (Conjecture 1) and proves it for $d=2$, quartic $V$, $K=3$, $k=2$ (Proposition 1), using a sum-of-squares decomposition of $V-\min V$. The paper names the missing decomposition as the obstruction and gives no counterexample inside the budget.
- The argument with leading forms that cannot cancel comes from the theory of stable quadratic modules (Powers and Scheiderer, as credited by Netzer, arXiv 0807.4403). That theory is for commutative polynomials and does not contain this result.
- New here: counterexamples for every $k$, with proof, explicit potentials for $k\le4$, and explicit functionals for $k=1$. Also known and only used here: Robinson's form and the form of Choi and Lam.

## What stays open

- For $k\ge5$ no value of $\varepsilon$ is given. For $k\ge2$ the unbounded functionals are proved to exist but are not written down.
- The potential depends on $k$. One single $H$ that fails for all $k$ at once is not given.
- Dimensions 1 and 2 are not treated, and we do not say which weaker hypothesis on $V$ would restore the bound.
E
/PYTHON/bin/python3 - <<'E'
import json
s=open('sources.md').read()
i=s.index("Quoted from textbooks")
s=s[:i]+"""Not opened: the paper of Powers and Scheiderer on stability (a download was tried on 2027-01-01 and failed). It is mentioned only through the credit given by Netzer.
Lemma 1 (self-adjointness and compact resolvent) is now proved in proof.md. It uses only elliptic regularity and Rellich's theorem as textbook facts.
"""
a="- Navascues et al."
assert s.count(a)==1
s=s.replace(a,"""- T. Netzer, "Stability of Quadratic Modules", https://arxiv.org/abs/0807.4403.
  Read: abstract, Sec. 1 in part, Definition 2.2, Theorems 2.3 and 2.4, and the passage of Sec. 4 on highest degree parts that cannot cancel. Taken: origin of the leading-form method and its credit to Powers and Scheiderer.
"""+a)
a="Taken: the definition of the constraints, Conjecture 1, Proposition 1 and its sum-of-squares hypothesis."
assert s.count(a)==1
s=s.replace(a,a[:-1]+", and the remark of Sec. VII on deg V = 2K with Ye Zhou's example.")
open('sources.md','w').write(s)
d=json.load(open('summary.json'))
d["open_part"]="The whole question: whether for each k a finite C(H,E,k) bounds L(p_j^{2k}) over all feasible functionals at all levels with 2k-2 <= 2K-D. The answer is negative: for every k there is an H for which no such bound exists. This refutes the momentum half of Conjecture 1 of arXiv 2608.07047, which is stated for all H of the class."
d["result"]=("No: for every integer $k\\ge1$ and every $d\\ge3$ there is an $H$ for which no finite bound exists. $V$ is a polynomial of degree $D=6k$ with $V\\to\\infty$, so $H=p^2/2+V$ is bounded below and self-adjoint with discrete spectrum, and for every real $E$ the feasible functionals at the first admissible level $K=4k-1$ have unbounded $L(p_1^{2k})$. "
"In $d=3$ one can take $V=R(\\varphi_k)+\\varepsilon|q|^{6k}+P(\\varphi_k)$ with Robinson's sextic $R$, a map $\\varphi_k$ built from the Chebyshev polynomial $T_k$, $P=X_1X_2(X_1^2-X_2^2)$, and every sufficiently small $\\varepsilon>0$. The values $\\varepsilon=10^{-3},10^{-5},10^{-8},10^{-11}$ are certified for $k=1,2,3,4$. "
"There $L(p_j^{2n})$ is unbounded for each $j$ and all $1\\le n\\le K$, and the same $H$ violates the bound for every smaller $k$. For $k\\ge2$ this is at $2K-D=2k-2\\ge2$, so the eigenstate equations are active and still do not help. "
"The proof is by duality: a bound would give a sum-of-squares identity whose leading symbol cannot be a sum of squares, because in the limit of small $\\varepsilon$ it vanishes on real zeros that lie on no form of degree $K$. "
"For $k=1$ there are explicit functionals: for $V=w^4+x^2y^2+y^2z^2+z^2x^2-4wxyz+(x^4+y^4+z^4)/20-|q|^2/2$ ($d=4$, $K=2$) with $L(p_j^2)=(E+T)/3$ for all $T\\ge20+2|E|$, and for $V=R+|q|^6/100+P$ ($d=3$, $K=3$) with $L(p_j^2)=T$ for all $T\\ge10+2|E|$.")
d["checker_note"]="verify.py (exact arithmetic, standard library, about ten seconds) checks the finite algebraic inputs of the proof for k=1,2,3,4, the leading symbols of all constraint operators for k=1,2, exact certificates for the stated epsilon at k=1,2,3,4, and the explicit k=1 functionals (matrix inequalities for all T in the stated range, full moment matrices at sampled (E,T)). The theorem for all k rests on the written proof in proof.md."
d["sources"].insert(4,"T. Netzer, Stability of Quadratic Modules, https://arxiv.org/abs/0807.4403, origin of the leading-form method (Definition 2.2, Theorem 2.3) and its credit to Powers and Scheiderer")
d["sources"][0]="D. Keren, Stationarity is not enough: tightness of the quantum mechanical bootstrap and the copositive cone, https://arxiv.org/abs/2608.07047, the constraints, Conjecture 1, Proposition 1, and the remark of Sec. VII on deg V = 2K"
import mpmath,numpy
d["software"]="Python 3.12.9 (standard library) for verify.py, numpy %s and mpmath %s for writing the certificate and for the floating-point test at k=2"%(numpy.__version__,mpmath.__version__)
d["notes"]=[
"Method: conic duality in the truncated Weyl algebra, exact lift of the Euler relation, and zeros of Robinson's form pulled back by a Chebyshev map. The leading-form argument comes from the stability theory of quadratic modules (Powers and Scheiderer, Netzer arXiv 0807.4403).",
"Hypotheses: d at least 3, potential depending on k, any real E. Self-adjointness and compact resolvent are proved.",
"Explicit epsilon for k=1,2,3,4 by exact certificates. For k at least 5 epsilon comes from compactness and has no stated value. For k at least 2 the functionals are proved to exist but are not written down.",
"The explicit k=1 examples are at 2K=D, inside the stated range although the budget is zero. Keren's remark on deg V=2K and Ye Zhou's example there concern k at least 2 at that level, which is outside the range. Theorem 1 for k at least 2 has 2K-D=2k-2, at least 2.",
"A floating-point construction at k=2 (D=12, K=7, moment matrix of size 1716, smallest eigenvalue about 1e-6 at unit diagonal) agrees with the theorem. It is evidence only.",
"Closest earlier results: Zhou and Keren, arXiv 2610.07775, Lemma III.1 (bound under sum-of-squares hypotheses), and Keren, arXiv 2608.07047, Proposition 1 (bound for d=2 quartics at K=3). Neither contains a counterexample inside the budget. New here: counterexamples for every k.",
"Open: one single H that fails for all k at once, dimensions 1 and 2, and the weakest hypothesis on V that restores the bound."]
json.dump(d,open('summary.json','w'),indent=2,ensure_ascii=False)
print(any(';' in str(v) for v in d.values()),'\\\\' in d['result'], len(d['title']))
E
sed -i 's/^# Float exploration/# Float exploration, used only to find parameters/' src/explore_k1_d3.py
T=/TOOLS
(python3 -I $T/list_issues.py PC-9017952 | head -5; python3 -I $T/list_issues.py PC-9017952 --comments 17952 | tail -8 | cut -c1-200; python3 -I $T/list_citing.py 2608.07047 --grep momentum | head -2) > ../runs/f3.log 2>&1 &
(mkdir -p ../dl/t && cp verify.py cert_eps.json ../dl/t/ && cd ../dl/t && sed 's/"1/"2/' cert_eps.json > c2 && mv c2 cert_eps.json; python3 -I verify.py 2>/dev/null | grep "^CLAIM 5\|SOME\|ALL" | cut -c1-60) > ../runs/tamper.log 2>&1 &
python3 -I verify.py > check_output.txt 2>/dev/null; echo exit $?; wait; cat ../runs/f3.log ../runs/tamper.log; grep "^CLAIM\|^CONT\|^ALL" check_output.txt | cut -c1-70; date -u

description:
Rewrite README, sources and result, rerun checker, tamper test, public checks
````

### TOOL RESULT  2027-01-01T12:30:05

````
False False 103
exit 0
[1]-  Done                    ( python3 -I $T/list_issues.py PC-9017952 | head -5; python3 -I $T/list_issues.py PC-9017952 --comments 17952 | tail -8 | cut -c1-200; python3 -I $T/list_citing.py 2608.07047 --grep momentum | head -2 ) > ../runs/f3.log 2>&1
[2]+  Done                    ( mkdir -p ../dl/t && cp verify.py cert_eps.json ../dl/t/ && cd ../dl/t && sed 's/"1/"2/' cert_eps.json > c2 && mv c2 cert_eps.json; python3 -I verify.py 2> /dev/null | grep "^CLAIM 5\|SOME\|ALL" | cut -c1-60 ) > ../runs/tamper.log 2>&1
0 issue(s) name PC-9017952
0 issue(s) name PC-9017952
== public issues that name 2608.07047: 0
== papers that cite 2608.07047 (INSPIRE only, the list can be incomplete, so add a web search for the title): 4, 0 with momentum
CLAIM 5: FAIL  explicit potentials: eps = 10^-3, 10^-5, 10^-
SOME CHECK FAILED
CLAIM 1: PASS  main theorem: its finite algebraic inputs (Lemma 5 on t
CLAIM 2: PASS  leading symbols of the constraint operators (Lemmas 3 a
CLAIM 3: PASS  explicit quartic in d=4, K=2, k=1: inequalities of the 
CLAIM 4: PASS  explicit sextic in d=3, K=3, k=1, L(p_j^2)=T: linear ro
CLAIM 5: PASS  explicit potentials: eps = 10^-3, 10^-5, 10^-8, 10^-11 
CONTROLS: PASS  wrong inputs are rejected: quartics through the ten ze
ALL PASS
Fri Jan  1 12:30:05 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:30:15

````
command:
cd /WORK/PC-9017952; rm -r dl/t
cat >> out/log.md <<E
- 2027-01-01 12:24 UTC. Started a revision after a review report with seven minor points and no error in the proof.
- 2027-01-01, between 12:24 and 12:27 UTC. Reduced the smallness condition on eps to forms in q alone. Exact certificates then give explicit eps for k=1,2,3,4. Larger values (10^-4 at k=2, 10^-6 at k=3) failed with the same construction, which does not show that they are not admissible.
- 2027-01-01, between 12:24 and 12:27 UTC. Extended the explicit sextic at k=1 from sampled T to all T >= 10+2|E|, by an exact bound over the whole range of (1/T, E/T).
- 2027-01-01 12:27 UTC. Checker extended by claim 5 and the all-T part of claim 4. Printed bounds are now rounded outward (17.1664 instead of 17.1665). All claims pass in about ten seconds.
- 2027-01-01, between 12:27 and 12:30 UTC. Proof: self-adjointness and compact resolvent are now proved instead of quoted. Added the comparison with Keren's remark on deg V = 2K, and the origin of the leading-form method (Netzer, Powers and Scheiderer). README title now says "there is an H".
- 2027-01-01 12:30 UTC. A changed certificate file makes the checker fail, as it should. Public issue search repeated, nothing on this problem.
E
cat >> notes.md <<'E'
Revision done: 1 Keren remark (proof Sec 0, README section, result notes). 2 title. 3 explicit eps k<=4 (Lemma 8(ii), cert_eps.json, claim 5) + claim 4 all T (Theorem 4). 4 Netzer cited (opened), P-S not opened.
5 dn/up directed printing. 6 explained in proof Sec 9 (evidence only). 7 Lemma 1 proved.
E
grep -n "notes_plan.md\|brief\|notes_literature.md\|notes_review.md\|list_issues.py\|[setup file]" -r out | head; grep -n ";" out/*.md | head -3; python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d))"; du -sh out; ls out out/runs out/src; sed -n 24,48p out/proof.md | cut -c1-220

description:
Finish the log and run final consistency checks
````

### TOOL RESULT  2027-01-01T12:30:15

````
[setup value] negative result 11
184K	out
out:
README.md
cert_eps.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
numeric_k2_eps1e-12.log
numeric_k2_eps1e-5.log
numeric_k2_eps1e-6.log

out/src:
explore_k1_d3.py
find_primes.py
make_cert.py
numeric_k2.py
3. For the same $H$, no finite $C(H,E,k')$ exists for any $1\le k'\le k$ and any real $E$.

**Corollary 2.** For every $k\ge1$ and every $d\ge3$ there is such an $H$ on $L^2(\mathbb R^d)$, for every real $E$.

So the answer to the question is: No, for every $k$ there is an $H$ for which no finite $C(H,E,k)$ exists. For $k\le4$ the potential is explicit. For $k\ge5$ Lemma 8 gives admissible $\varepsilon$ by compactness, without
In Theorem 1 the functionals come from a separation argument. For $k=1$ there are also two examples with explicit functionals.

**Theorem 3.** Let $d=4$, $q=(w,x,y,z)$ and
$$V=w^4+x^2y^2+y^2z^2+z^2x^2-4wxyz+\tfrac1{20}(x^4+y^4+z^4)-\tfrac12(w^2+x^2+y^2+z^2).$$
$H=\frac12p^2+V$ is in the class. At $K=2$, for every real $E$ and every real $T\ge20+2|E|$ there is an explicit feasible $L_T$ with $L_T(p_j^2)=(E+T)/3$ for $j=1,\dots,4$.

**Theorem 4.** Let $d=3$ and $V=R(q)+\frac1{100}|q|^6+P(q)$. $H=\frac12p^2+V$ is in the class. At $K=3$, for every real $E$ and every real $T\ge10+2|E|$ there is an explicit feasible $L_T$ with $L_T(p_j^2)=T$ for $j=1,2,

**Where these levels sit.** Theorems 3 and 4 are at $2K=D$. There the energy constraint is only $L(H)=E$. Keren (arXiv 2608.07047, Sec. VII) says about this case: "When $\deg V=2K$ the budget vanishes, (E) retains only $
The example given there, due to Ye Zhou, is $H=\frac12p^2+q^{2r}$ at $K=r$, with $\langle p^{2k}\rangle$ unbounded for $k\ge2$. Those $k$ violate $2k-2\le2K-D=0$, so they are outside the question. For $k=1$ the bound hol
The case $k=1$ at $2K=D$ is inside the stated range, both in the question and in Conjecture 1 (which has $k\le K-\frac12\deg V+1$), and Theorems 3 and 4 show that the bound fails there.
Theorem 1 for $k\ge2$ is not in this corner. It has $2K-D=2k-2\ge2$, so the constraints $L(OH)=E\,L(O)$ are active for all $O$ of degree up to $2k-2$, and $L(p_j^2)$ is unbounded all the same.

**Conventions.** Operators are written through Weyl symbols $a(x,y)$, with $x$ for $q$ and $y$ for $p$. Hermitian elements have real symbols. The product is
$a\star b=\sum_n\frac1{n!}(\frac i2)^n(\partial_x^a\cdot\partial_y^b-\partial_y^a\cdot\partial_x^b)^n\,a\,b$, where the superscripts show on which factor a derivative acts. The $n$-th term has degree at most $\deg a+\deg
The *leading symbol* of $A\ne0$ is the top-degree homogeneous part of its symbol. It is multiplicative, and $A^\dagger$ has the complex conjugate symbol.
So $A^\dagger A$ has leading symbol $|a|^2=(\mathrm{Re}\,a)^2+(\mathrm{Im}\,a)^2$ with $a$ the leading symbol of $A$.
For even $M$, $\Sigma_M$ is the cone of finite sums of squares of real forms of degree $M/2$ in $(x,y)$. For odd $M$ put $\Sigma_M=\{0\}$.

## 1. The spectral hypotheses
````

## ASSISTANT  2027-01-01T12:30:22

All seven points in `notes_review.md` are fixed, and the full checker passes in about ten seconds. The answer is unchanged: for every k there is an H for which no finite bound exists.

1. **Keren's remark at deg V = 2K:** it is now quoted and compared in `README.md` and `proof.md`. The explicit k=1 examples sit at 2K = D, which is inside the stated range. For k ≥ 2 the eigenstate equations are active, and L(p_j²) is still unbounded.
2. **README title:** it now says "for every k there is an H".
3. **Explicitness:**
   - The potential is now fully explicit for k = 1, 2, 3, 4, with ε = 10⁻³, 10⁻⁵, 10⁻⁸, 10⁻¹¹. New exact certificates in `cert_eps.json` back this (new claim 5).
   - The k=1 sextic (claim 4) is now proved for all T ≥ 10+2|E|, not just sampled values.
4. **Origin of the method:** Netzer (arXiv 0807.4403) is opened and cited. The Powers and Scheiderer paper could not be downloaded, so it is credited only through Netzer, and `sources.md` says so.
5. **Rounding:** printed bounds in the checker are now rounded outward (17.1664 instead of 17.1665).
6. **k=2 floating-point run:** it was repeated at the certified ε = 10⁻⁵ and is still labelled as evidence only.
7. **Quoted theorems:** self-adjointness and discrete spectrum are now proved in `proof.md` instead of quoted from Reed and Simon.

A deliberately altered certificate file makes the checker fail, as it should. The public issue search still shows nothing on this problem.

**Still open, and stated in the files:**
- For k ≥ 5 there is no numerical value of ε.
- For k ≥ 2 the unbounded functionals are proved to exist but not written down.
- H depends on k.
- Dimensions 1 and 2 are not treated.

Done.
