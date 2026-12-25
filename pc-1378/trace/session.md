# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-1378. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T17:51:45 to 2026-12-25T19:24:30.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T17:51:45

[Instruction text removed. It starts the work on PC-1378 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T17:51:48

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-1378 | head -30

description:
List the folder, read the plan, and check public issues
````

### TOOL CALL Bash  2026-12-25T17:51:48

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 10000 notes_literature.md

description:
Read the brief and the prior-work search
````

### TOOL RESULT  2026-12-25T17:51:52

````
Fri Dec 25 17:51:48 UTC 2026
.:
total 104
drwxrwxr-x   7 user user  4096 Dec 25 17:51 .
drwxrwxr-x 551 user user 24576 Dec 25 17:50 ..
-rw-rw-r--   1 user user  7563 Dec 25 03:41 notes_statement.md
drwxrwxr-x   2 user user  4096 Dec 25 02:57 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
drwxrwxr-x   2 user user  4096 Dec 25 03:41 out
-rw-rw-r--   1 user user  6255 Dec 25 03:41 notes_plan.md
-rw-rw-r--   1 user user  6169 Dec 25 17:51 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 25 17:51 runs
drwxrwxr-x   3 user user  4096 Dec 25 03:36 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 7 user user 4096 Dec 25 17:51 ..
-rw-rw-r-- 1 user user    2 Dec 25 12:57 accepted_results.json
-rw-rw-r-- 1 user user 3695 Dec 25 12:57 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 12:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 12:57 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 03:41 .
drwxrwxr-x 7 user user 4096 Dec 25 17:51 ..
-rw-rw-r-- 1 user user 1453 Dec 25 17:51 log.md
-rw-rw-r-- 1 user user 2071 Dec 25 17:51 sources.md
   67  1141  6255 notes_plan.md
   79  1385  7563 notes_statement.md
   66   981  6169 notes_literature.md
  212  3507 19987 total
[setup line removed]

## Main target
Theorem (computer assisted). For the short stable period-three PXP orbit through (theta_1, theta_2, theta_3) = (0.835595 pi, 0, 0.192329 pi), the limit f_T = lim -log F_L / L exists over L in 3N, and f_T <= (int_0^T gamma dt)^2.
Prove it for the physical period P = 3.5532216 (the state itself returns). Then prove it for the angle period 2P = 7.1064432 (the angles return modulo 2 pi), so that no reading of "period" is left open.

| T | f_T (rings up to L = 27) | (int gamma)^2 | ratio |
|---|---|---|---|
| P | 0.003248 | 0.039255 | 12 |
| 2P | 0.00564 | 0.157020 | 28 |

The inequality is true with a wide margin. The work is to control L to infinity rigorously.

## What counts as settled
- Existence of the limit and the inequality, with every numerical input certified by error bounds.
- Certified existence of the periodic orbit near the stated point, with enclosures of T and of the leakage integral.
- P alone settles the question if T is the return time of the state. P and 2P together settle it under every reading.

## Routes
### Route A (best): compact operator on single-site trajectories
1. Write <psi|exp(-iHT)|psi> * norm = Tr K^(L/3). K acts on L^2 of one-site trajectories on [0,T] (finite measure, mass 2 e^T). Its kernel is bounded, so K is Hilbert-Schmidt. Routine (Dyson series. The PXP constraint and the state weights are both nearest neighbour).
2. With A = K^m, the numbers Tr A^2, N2 = Tr A^dag A and N4 = Tr (A^dag A)^2 are finite matrix-exponential elements on rings of 6m, 6m and 12m sites. Routine.
3. Weyl: sum_{i<j} |l_i l_j|^2 <= e2 := (N2^2 - N4)/2. With Z = |Tr A^2| this gives |l_1|^2 >= Z - 2 e2/Z, and all other eigenvalues together satisfy sum |l_i|^2 <= 2 e2/Z. Known theorem plus three lines of algebra.
4. If the first number exceeds the second, l_1 is simple and strictly dominant. The limit then exists and f_T = -(1/(3m)) log |l_1|^2. Routine.
5. Evaluate for P with m = 3 (rings of 18 and 36 sites). Done in floating point, and it passes (see Probe). Certified error bounds are still to do. Routine.
6. Orbit existence, period and leakage integral with interval arithmetic. The quarter-period symmetry reduce
[... 4039 more characters cut ...]
````

### TOOL RESULT  2026-12-25T17:51:52

````
# Brief: PC-1378, fidelity density bound for the period-three PXP orbit

## Exact statement (from input/problem.json)
H_L = sum_i P_(i-1) X_i P_(i+1) on a periodic ring, L a multiple of three, P projects on the unexcited state.
Normalized period-three bond-dimension-two MPS, A^up = [[0, i exp(-i phi_j)],[0,0]], A^down = [[cos theta_j, 0],[sin theta_j, 0]].
TDVP on the full angle manifold, then the invariant slice phi_j = 0. Short stable orbit crossing theta_2 = 0 near (theta_1, theta_3) = (0.8356 pi, 0.1923 pi), period T.
F_L = |<psi_L(0)|exp(-i H_L T)|psi_L(0)>|^2, f_T = lim -log F_L / L.
gamma(t) = lim L^(-1/2) ||(d/dt + iH_L)|psi_L(t)>|| in the TDVP phase convention.
Task: "establish or refute f_T <= (integral_0^T gamma(t)dt)^2 for this orbit, including control of the thermodynamic limit."
Success: a proof with certified numerics. Do P and also 2P if possible.

## Numbers (floating point, not yet certified)
- theta_1/pi = 0.83559547, theta_2 = 0, theta_3/pi = 0.19232942 (15 digits in runs/orbit.txt, last entry is P).
- Quarter q = 1.7766108027. P = 2q = 3.5532216055. 2P = 7.1064432109.
- Quarter map: (theta_1, 0, theta_3) goes to (pi - theta_1, 0, -theta_3). This is the root problem that fixes the orbit.
- After P the angles are (theta_1 - pi, theta_2 - pi, -theta_3) modulo 2 pi. The ring state is the same (overlap 1.00000 in ED).
- Leakage integral per quarter g = 0.0990644947. (2g)^2 = 0.0392550965, (4g)^2 = 0.157020386.
- gamma vanishes at theta_2 = 0. There the state is a product over three-site cells and site 1 is down.
- f_P = 0.003248, f_2P = 0.00564 (ED, L up to 27).

## Equations of motion on the slice (checked against the tangent space to 5e-9)
With a, b, c = theta_1, theta_2, theta_3, S = sin, C = cos, dtheta_i/dt = - r_i / M_i:
- r1 = 2 S(a) S(2b) (-2 C(a)^2 C(2c) + C(2a) - 3) - 2 (3 C(2b) + 5) C(c) + 4 S(b)^2 C(3c)
- r2 = -4 S(2c) ((C(2a)+7) S(b) - 2 S(a)^2 S(3b)) - 8 C(a) (4 C(a)^2 C(2c) + 5) + 8 C(3a)
- r3 = -2 S(b)^2 S(2a) S(3c) + S(2a) (C(2b)+7) S(c) + 8 C(2a) C(b)^3 + 10 C(b) - 2 C(3b)
- M1 = -4 (3 + C(2b) - 2 C(2c) S(b)^2), M2 = -64 (C(c)^2 + S(a)^2 S(c)^2), M3 = 16 (1 - C(b)^2 S(a)^2)
Source: arXiv:1905.08564, Eqs. (44) and (45) at mu_3 = 0. The minus sign is the time direction for the tensors above with exp(-iHt).
The cached text has S(c)^2 in M1. That version disagrees with the tangent space.
No closed form for gamma^2 was derived. scripts/tdvp.py computes it from connected two-point sums. A closed form (or a certified lower bound) is needed.

## The proof mechanism
1. State weights. For phi = 0 the MPS amplitude is a product of nearest-neighbour weights w_j(s_(j-1), s_j), with w_j(0,0) = cos theta_j, w_j(1,0) = sin theta_j, w_j(0,1) = i, w_j(1,1) = 0 (1 = up). The matrices are left canonical. The ring norm tends to 1 exponentially fast.
2. Trajectories. Expand exp(-iHT) in flips. A site trajectory is a piecewise constant map [0,T] -> {0,1}. The measure is Lebesgue on ordered flip times, total mass 2 e^T. Each flip carries -i. Neighbouring trajectories are never both up, and a site flips only while both neighbours are down. That is a pairwise 0/1 constraint.
3. So the unnormalized amplitude is Z_(3n) = Tr K^n, with K a product of three bounded kernels. K is Hilbert-Schmidt.
4. A = K^m, cut at a site of type a. The phase -i per flip of the cut site is split between both sides, so at a fold the phases cancel.
   - Tr A^2 = Z_(6m), ring of 6m sites.
   - N2 = Tr A^dag A, folded ring of 6m sites. Half carries rate -i and weights w, half carries +i and conj(w). The two fold sites flip with rate 1.
   - N4 = Tr (A^dag A)^2, ring of 12m sites with four fold sites.
   Each is <bra| exp(T G) |ket> with a finite sparse G on blockade configurations.
5. Let l_i be the eigenvalues of A, ordered by modulus, a = |l_1|^2, b = sum_(i>=2) |l_i|^2, e2 = (N2^2 - N4)/2.
   - Weyl's inequality for the second exterior power: sum_(i<j) |l_i l_j|^2 <= e2.
   - a + b >= Z := |Tr A^2|.
   - (a+b)^2 <= a(a+b) + 2 e2, so b <= 2 e2
[... 9740 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:51:55

````
command:
cd /WORK; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',v)"; ls -la scripts runs; wc -l scripts/*; cat out/log.md out/sources.md | cut -c1-600; python3 -I -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__)"; nproc; free -g|head -2

description:
Show the problem statement and existing scripts
````

### TOOL RESULT  2026-12-25T17:51:56

````
id : PC-001378
no : 1378
title : Thermodynamic-limit fidelity bound for the period-three PXP variational orbit
summary : For a variational periodic orbit in the Rydberg-blockade chain, does accumulated leakage from the variational manifold bound revival fidelity loss per site?
statement : Let H_L=sum_i P_(i-1) X_i P_(i+1) on a periodic PXP ring with L a multiple of three, where P projects onto the unexcited state. Use normalized period-three bond-dimension-two matrix product states with site-type tensors A^up=[[0,i exp(-i phi_j)],[0,0]] and A^down=[[cos(theta_j),0],[sin(theta_j),0]]. Project the dynamics with the time-dependent variational principle on the full angle manifold, then use its invariant phi_j=0 slice. Consider the short stable orbit crossing theta_2=0 near (theta_1,theta_3)=(0.8356π,0.1923π), as in Michailidis et al., and denote its period by T. Define F_L=|<psi_L(0)|exp(-iH_L T)|psi_L(0)>|^2 and f_T=lim_{L→∞} -log F_L/L. With gamma(t)=lim_{L→∞} L^(-1/2)|| (d/dt+iH_L)|psi_L(t)> || in the TDVP phase convention, establish or refute f_T ≤ (integral_0^T gamma(t)dt)^2 for this orbit, including control of the thermodynamic limit.
field : quantum_physics
sub : quantum-thermodynamics
also : ['statistical', 'nonlinear_dynamics', 'condensed_matter']
tags : ['time-dependent variational principle', 'matrix product states', 'KAM theorem', 'mixed phase space', 'quantum leakage', 'quantum many-body scars']
type : conjecture
status : open
recently_solved : False
year : 2020
evidence : E2
tier : research_frontier
checked : 2026-11-30
sources : [{'venue': 'arXiv preprint, published in Physical Review X (2020)', 'year': 2019, 'url': 'https://arxiv.org/abs/1905.08564', 'role': 'posed'}, {'venue': 'Nature Physics', 'year': 2021, 'url': 'https://arxiv.org/abs/2011.09486', 'role': 'posed'}, {'title': 'ScarFinder: a detector of optimal scar trajectories in quantum many-body dynamics', 'venue': 'PRX Quantum 6, 040332 (2025)', 'year': 2025, 'url': 'https://arxiv.org/abs/2504.12383', 'role': 'progress'}, {'title': 'Quantum many-body mixed phase space revealed by hybrid feedback control', 'venue': 'Nature Physics (2026)', 'year': 2026, 'url': 'https://arxiv.org/abs/2607.14223', 'role': 'progress'}, {'venue': 'Reports on Progress in Physics', 'year': 2022, 'url': 'https://arxiv.org/abs/2109.00548', 'role': 'restated as open'}]
verification : expert
settled : [{'text': 'Introduces the ScarFinder evolution-projection algorithm to locate centers of KAM tori in mixed-phase-space variational manifolds by iteratively suppressing quantum leakage, without proving a quantum KAM theorem or thermodynamic-limit fidelity bound.', 'url': 'https://arxiv.org/abs/2504.12383', 'locator': 'Abstract'}, {'text': 'Demonstrates experimental observation and hybrid feedback stabilization of TDVP mixed-phase-space orbits on a superconducting processor by iteratively suppressing variational leakage, while noting that theoretical understanding of mixed-phase-space scarring remains incomplete.', 'url': 'https://arxiv.org/abs/2607.14223', 'locator': 'Conclusions and Outlook'}]
difficulty : 2
importance : 1
entry_point : Compute both sides numerically for the period-three orbit with infinite-system matrix product state methods to test whether the inequality holds.
importance_why : Would rigorously connect variational leakage to many-body revival fidelity in PXP scars, putting a common heuristic on firm footing.
runs:
total 572
drwxrwxr-x 2 user user   4096 Dec 25 17:51 .
drwxrwxr-x 7 user user   4096 Dec 25 17:51 ..
-rw-rw-r-- 1 user user     89 Dec 25 03:36 E_3.55_2_0.log
-rw-rw-r-- 1 user user     89 Dec 25 03:36 E_3.55_2_1.log
-rw-rw-r-- 1 user user     89 Dec 25 03:36 E_3.55_2_2.log
-rw-rw-r-- 1 user user     90 Dec 25 03:36 E_3.55_3_0.log
-rw-rw-r-- 1 user user     90 Dec 25 03:36 E_3.55_3_1.log
-rw-rw-r-- 1 user user     90 Dec 25 03:36 E_3.55_3_2.log
-rw-rw-r-- 1 user user     92 Dec 25 03:36 E_3.55_4_0.log
-rw-rw-r-- 1 user sul
[... 9251 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:51:56

````
command:
cd /WORK; cat scripts/fold.cpp scripts/tdvp.py; cat runs/orbit.txt; tail -5 runs/orbit2.log; for f in runs/final*.log; do echo $f; tail -4 $f; done

description:
Read the folded-ring code and tangent-space code
````

### TOOL RESULT  2026-12-25T17:51:56

````
// Tr(A^dag A)^{folds/2} on folded ring, A=K^m. usage: fold m a T folds th1 th2 th3
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <cstdint>
typedef std::complex<double> C; typedef int64_t I;
int main(int c,char**v){int m=atoi(v[1]),a=atoi(v[2]);double T=atof(v[3]);int fo=atoi(v[4]);double th[3];for(int i=0;i<3;i++)th[i]=atof(v[5+i])*M_PI;
 int seg=3*m; int L=fo?fo*seg:2*seg; std::vector<int>pos(L),sg(L),fd(L);
 for(int i=0;i<L;i++){int s=i/seg,r=i%seg; if(!fo){pos[i]=(a+i)%3;sg[i]=1;fd[i]=0;continue;}
  sg[i]=(s%2)?-1:1; pos[i]=(s%2)?(((a-r)%3)+3)%3:(a+r)%3; fd[i]=r==0;}
 std::vector<I>F(L+2);F[0]=1;F[1]=2;for(int i=2;i<L+2;i++)F[i]=F[i-1]+F[i-2]; I n=F[L]; // open-chain states of L sites
 // rank = sum s_i F[i]
 std::vector<uint64_t>B(n);B[0]=0;{I cnt=1;for(int i=0;i<L;i++){I b=i==0?1:F[i-1];for(I k=0;k<b;k++)B[cnt+k]=B[k]|(1ull<<i);cnt+=b;}
  if(cnt!=n){printf("count mismatch\n");return 1;}}
 std::vector<C>x(n),y(n),t(n),u(n); uint64_t wrap=1ull|(1ull<<(L-1));
 C W[36+99][2][2];for(int i=0;i<L;i++){int j=(i+1)%L;int tb=sg[i]>0?pos[j]:pos[i];double co=cos(th[tb]),si=sin(th[tb]);
  C w[2][2]={{co,C(0,1)},{si,0}};for(int p=0;p<2;p++)for(int q=0;q<2;q++)W[i][p][q]=sg[i]>0?w[p][q]:std::conj(w[q][p]);}
 #pragma omp parallel for
 for(I k=0;k<n;k++){uint64_t s=B[k];if((s&wrap)==wrap){x[k]=u[k]=0;continue;}C z=1;for(int i=0;i<L;i++)z*=W[i][s>>i&1][s>>((i+1)%L)&1];x[k]=z;u[k]=std::conj(z);}
 std::vector<C>rate(L);for(int i=0;i<L;i++)rate[i]=fd[i]?C(1,0):C(0,-sg[i]);
 std::vector<uint64_t>nb(L);for(int i=0;i<L;i++)nb[i]=(1ull<<((i+1)%L))|(1ull<<((i+L-1)%L));
 int K=(int)ceil(T*L/14.);double dt=T/K;int mv=0;
 for(int st=0;st<K;st++){t=x;for(int q=1;q<80;q++){double nt=0,no=0;
  #pragma omp parallel for schedule(static) reduction(+:nt,no)
  for(I k=0;k<n;k++){uint64_t s=B[k];if((s&wrap)==wrap){y[k]=0;continue;}double re=0,im=0;
   for(int i=0;i<L;i++){if(s&nb[i])continue;I o=(s>>i&1)?k-F[i]:k+F[i];double p=t[o].real(),r=t[o].imag();
    if(fd[i]){re+=p;im+=r;}else if(sg[i]>0){re+=r;im-=p;}else{re-=r;im+=p;}}
   y[k]=C(re,im)*(dt/q);x[k]+=y[k];nt+=std::norm(y[k]);no+=std::norm(x[k]);}
  std::swap(t,y);mv++;if(nt<1e-32*no)break;}}
 double re=0,im=0;
 #pragma omp parallel for reduction(+:re,im)
 for(I k=0;k<n;k++){C z=u[k]*x[k];re+=z.real();im+=z.imag();}
 printf("m=%d a=%d T=%.5f folds=%d L=%d n=%ld matvec=%d  re=%.12g im=%.3g abs=%.12g\n",m,a,T,fo,L,(long)n,mv,re,im,hypot(re,im));}
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
def As(th):
    c,s=np.cos(th),np.sin(th)
    A=np.zeros((2,2,2),complex); A[1]=[[0,1j],[0,0]]; A[0]=[[c,0],[s,0]]; return A   # index 1=up
def dth(th):
    c,s=np.cos(th),np.sin(th); A=np.zeros((2,2,2),complex); A[0]=[[-s,0],[c,0]]; return A
def dph(th):
    A=np.zeros((2,2,2),complex); A[1]=[[0,1.0],[0,0]]; return A
def blk(a,b,c): return np.einsum('sij,tjk,ukl->stuil',a,b,c)
def pxp(B):
    C=np.zeros_like(B); C[0,0,0]=B[0,1,0]; C[0,1,0]=B[0,0,0]; return C
def T1(L,A,B): # left vec L[abar,a]
    return np.einsum('ab,sac,sbd->cd',L,A.conj(),B)
def gram(th,R=16):
    """per-cell connected Gram of [dth1..3,dph1..3,H] zero-momentum vectors, plus overlaps"""
    A=[As(t) for t in th]
    # insertion list: (center j, 3-site tensor on j-1,j,j+1)
    ins=[]
    for f in (dth,dph):
        for j in range(3): ins.append([(j,blk(A[j-1],f(th[j]),A[(j+1)%3]))])
    ins.append([(j,pxp(blk(A[j-1],A[j],A[(j+1)%3]))) for j in range(3)])
    # right fixed points: rho before site j (right env), left env = identity (left canonical)
    r=np.eye(2,dtype=complex)/2; rr={}
    for k in range(200*3-1,-1,-1):
        r=np.einsum('sac,cd,sbd->ab',A[k%3],r,A[k%3].conj()); 
        r/=np.trace(r); rr[k%3]=r.copy()
    # rr[j]: right env to the right of bond left-of-site j ; index [ket,bra]
    N=len(ins); G=np.zeros((N,N),complex); ov=np.zeros(N,complex)
    # flat list
    fl=[(a,j,t) for a in range(N) for (j,t) in ins[a]]
    M=len(fl)
    d
[... 3283 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:53:56

````
command:
mkdir -p /WORK/w && cd /WORK/w
cat > fr.py <<'E'
# real folded rings, cut at site type 1 (index 0), g-weights on fold sites
import numpy as np, scipy.sparse as sp, sys
from functools import lru_cache
th=np.array([0.835595469969144,0,0.192329424923978])*np.pi; P=3.55322160546472
@lru_cache(None)
def basis(L):
    B=np.zeros(1,np.int64); prev=np.zeros(1,np.int64) # open chain blockade
    A=[np.zeros(1,np.int64)]; 
    for i in range(L):
        a=A[-1]; b=A[-2] if i>=1 else np.zeros(1,np.int64)
        A.append(np.concatenate([a,b|(1<<i)]))
    B=A[-1]; B=B[~(((B&1)==1)&((B>>(L-1))&1==1))]
    return np.sort(B)
def build(L,seg,folds):
    B=basis(L);n=len(B)
    def nb(i): return (1<<((i+1)%L))|(1<<((i-1)%L))
    fl=[k*seg for k in range(folds)] if folds else []
    r=[];c=[];d=[];F=[]
    for i in range(L):
        ok=((B&nb(i))==0)&((B>>i&1)==0); lo=np.nonzero(ok)[0]; hi=np.searchsorted(B,B[lo]|(1<<i))
        if i in fl:
            o=np.ones(len(lo)); F.append((sp.csr_matrix((np.r_[o,o],(np.r_[lo,hi],np.r_[hi,lo])),(n,n)),((B>>i)&1).astype(float)))
        else:
            o=np.ones(len(lo)); r+=[lo,hi];c+=[hi,lo];d+=[o,-o]
    H=sp.csr_matrix((np.concatenate(d),(np.concatenate(r),np.concatenate(c))),(n,n))
    # state weights
    x=np.ones(n)
    for i in range(L):
        s=0 if not folds else (i//seg)%2; rr=i%seg
        pos=lambda k:(k%3) if not folds else ((k%seg)%3 if (k//seg)%2==0 else (-(k%seg))%3)
        p=pos(i); q=pos((i+1)%L); si=B>>i&1; sj=B>>((i+1)%L)&1
        # bond between i,i+1 : forward segment -> weight type q with (si,sj); backward -> type p with (sj,si)
        t,a,b=(q,si,sj) if s==0 else (p,sj,si)
        x*=np.where(b==1,1.0,np.where(a==1,np.sin(th[t]),np.cos(th[t])))
        x*=np.where((a==1)&(b==1),0,1)
    return H,F,x
@lru_cache(None)
def built(L,seg,folds): return build(L,seg,folds)
def expv(G,x,t):
    nrm=abs(G).sum(1).max()*t; K=max(1,int(np.ceil(nrm/4))); 
    for _ in range(K):
        y=x.copy()
        for q in range(1,60):
            y=G@y*(t/K/q); x=x+y
            if abs(y).max()<1e-15*abs(x).max(): break
    return x
def val(m,folds,T,rho,beta):
    """rho,beta: piecewise-constant lists over [0,T]; L-fold gets rho,beta ; R-fold 1/rho,-beta"""
    seg=3*m; L=(folds or 2)*seg; H,F,x0=built(L,seg,folds); x=x0.copy(); n=len(x)
    for r,b in zip(rho,beta):
        G=H
        for k,(X,N) in enumerate(F):
            e=1 if k%2==0 else -1
            G=G+X*(r**e)+sp.diags(N*b*e)
        x=expv(G.tocsr(),x,T/len(rho))
    return x0@x
if __name__=="__main__":
    for m in (1,2):
        print(m,val(m,0,P,[1],[0]),val(m,2,P,[1],[0]),val(m,4,P,[1],[0]))
E
cat > opt.py <<'E'
import sys; from fr import *; from scipy.optimize import minimize
T=P*int(sys.argv[1]); m=int(sys.argv[2]); ns=int(sys.argv[3])
def f(p,m=m,out=False):
    # symmetric in time?  use free
    r=np.exp(p[:ns]);b=p[ns:]
    N2=val(m,2,T,r,b);N4=val(m,4,T,r,b);e=(N2**2-N4)
    if out: print("m",m,"N2",N2,"N4",N4,"2e2",e,flush=True)
    return np.log(max(e,1e-12))
p0=np.zeros(2*ns); f(p0,out=True)
R=minimize(f,p0,method='Powell',options=dict(maxiter=6,xtol=1e-2,ftol=1e-3)); print(R.x.round(3),np.exp(R.fun)); f(R.x,out=True)
for mm in (m+1,):
  if mm<=2: f(R.x,mm,out=True)
E
P=/usr/bin/python3; export OMP_NUM_THREADS=1; time $P -I -c "import sys;sys.path.insert(0,'.');sys.argv=['fr'];exec(open('fr.py').read())"
for t in 1 2; do for n in 1 3 5; do timeout 300 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1 & done; done; wait; tail -n 5 o_*.log

description:
Prototype weighted folded rings and optimise the weights
````

### TOOL RESULT  2026-12-25T17:53:56

````
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "<string>", line 2, in <module>
ModuleNotFoundError: No module named 'numpy'

real	0m0.067s
user	0m0.051s
sys	0m0.016s
[1]   Exit 1                  timeout 300 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
[4]   Exit 1                  timeout 300 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
[6]+  Exit 1                  timeout 300 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
[2]   Exit 1                  timeout 300 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
[3]-  Exit 1                  timeout 300 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
[5]+  Exit 1                  timeout 300 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
==> o_1_1.log <==
  File "/WORK/w/opt.py", line 1, in <module>
    import sys; from fr import *; from scipy.optimize import minimize
  File "/WORK/w/fr.py", line 2, in <module>
    import numpy as np, scipy.sparse as sp, sys
ModuleNotFoundError: No module named 'numpy'

==> o_1_3.log <==
  File "/WORK/w/opt.py", line 1, in <module>
    import sys; from fr import *; from scipy.optimize import minimize
  File "/WORK/w/fr.py", line 2, in <module>
    import numpy as np, scipy.sparse as sp, sys
ModuleNotFoundError: No module named 'numpy'

==> o_1_5.log <==
  File "/WORK/w/opt.py", line 1, in <module>
    import sys; from fr import *; from scipy.optimize import minimize
  File "/WORK/w/fr.py", line 2, in <module>
    import numpy as np, scipy.sparse as sp, sys
ModuleNotFoundError: No module named 'numpy'

==> o_2_1.log <==
  File "/WORK/w/opt.py", line 1, in <module>
    import sys; from fr import *; from scipy.optimize import minimize
  File "/WORK/w/fr.py", line 2, in <module>
    import numpy as np, scipy.sparse as sp, sys
ModuleNotFoundError: No module named 'numpy'

==> o_2_3.log <==
  File "/WORK/w/opt.py", line 1, in <module>
    import sys; from fr import *; from scipy.optimize import minimize
  File "/WORK/w/fr.py", line 2, in <module>
    import numpy as np, scipy.sparse as sp, sys
ModuleNotFoundError: No module named 'numpy'

==> o_2_5.log <==
  File "/WORK/w/opt.py", line 1, in <module>
    import sys; from fr import *; from scipy.optimize import minimize
  File "/WORK/w/fr.py", line 2, in <module>
    import numpy as np, scipy.sparse as sp, sys
ModuleNotFoundError: No module named 'numpy'
````

### TOOL CALL Bash  2026-12-25T17:54:00

````
command:
cd /WORK/w; cat > ~/.pyx 2>/dev/null <<'E'
E
rm -f ~/.pyx; P=/TOOLS/python3; export OMP_NUM_THREADS=1; time $P fr.py
for t in 1 2; do for n in 1 3 5; do timeout 400 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1 & done; done; wait; tail -n 5 o_*.log

description:
Rerun with the numpy environment

timeout:
500000
````

### TOOL RESULT  2026-12-25T17:54:04

````
1 0.9858118330011699 129.52294389936242 12195.438259813987
2 0.9806636172290066 83.75701314851163 6991.858172886278

real	0m0.592s
user	0m0.523s
sys	0m0.068s
[1]   Done                    timeout 400 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
[2]   Done                    timeout 400 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
[4]   Done                    timeout 400 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
[3]   Done                    timeout 400 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
[5]-  Done                    timeout 400 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
[6]+  Done                    timeout 400 $P opt.py $t 1 $n > o_${t}_$n.log 2>&1
==> o_1_1.log <==
m 1 N2 129.52294389936242 N4 12195.438259813987 2e2 4580.754736543398
[-0.047  0.489] 3608.6760360808494
m 1 N2 103.21664578855386 N4 7044.999931758942 2e2 3608.676036080852
m 2 N2 67.77343753329544 N4 4573.430573857638 2e2 19.808261221860448

==> o_1_3.log <==
m 1 N2 129.52294389936242 N4 12195.438259813985 2e2 4580.7547365434
[-0.119 -0.044 -0.027  1.512 -0.417  0.48 ] 2683.1554998807214
m 1 N2 95.84579180753816 N4 6503.2603073332275 2e2 2683.1554998807214
m 2 N2 61.7417494732154 N4 3796.5605564888124 2e2 15.483071524481602

==> o_1_5.log <==
m 1 N2 129.5229438993623 N4 12195.438259813995 2e2 4580.754736543358
[-1.300e-01 -1.460e-01 -2.000e-03  1.370e-01 -1.520e-01  3.021e+00
 -7.210e-01  1.310e-01 -2.510e-01  1.019e+00] 1803.1474211002217
m 1 N2 77.03910604509348 N4 4131.876439126937 2e2 1803.1474211002214
m 2 N2 52.20044604165755 N4 2712.9843997703065 2e2 11.902167177694992

==> o_2_1.log <==
m 1 N2 33635.457223545054 N4 387730542.0057192 2e2 743613440.6312101
[-0.011  0.209] 633828294.7607658
m 1 N2 31059.286458424525 N4 330850980.5457075 2e2 633828294.7607656
m 2 N2 7064.119042767083 N4 23657210.38634848 2e2 26244567.464036047

==> o_2_3.log <==
m 1 N2 33635.45722354505 N4 387730542.005719 2e2 743613440.6312096
[-0.077 -0.014  0.031  0.354 -0.165  0.498] 515941505.2994336
m 1 N2 27285.001671539856 N4 228529810.91649887 2e2 515941505.2994338
m 2 N2 6367.994006398972 N4 19011317.86692876 2e2 21540029.798604462

==> o_2_5.log <==
m 1 N2 33635.457223545076 N4 387730542.0057185 2e2 743613440.6312122
[-0.125 -0.014  0.008 -0.012  0.04   1.047 -0.484 -0.022  0.23   0.57 ] 413402030.080567
m 1 N2 24505.37609162905 N4 187111427.31161818 2e2 413402030.0805664
m 2 N2 5782.441988201244 N4 15897865.834724732 2e2 17538769.51218803
````

### TOOL CALL Bash  2026-12-25T17:55:12

````
command:
cd /WORK/w; cat > ch.py <<'E'
# general words: segments list of signed cell counts. closed ring, or open chain with both ends frozen down.
import numpy as np, scipy.sparse as sp
from functools import lru_cache
th=np.array([0.835595469969144,0,0.192329424923978])*np.pi; P=3.55322160546472
def layout(word,ring):
    """sites: list of (type, sign, isfold); type0 sites are cut-type. returns list of live sites"""
    S=[]
    k=len(word)
    for a,w in enumerate(word):
        prev=word[a-1] if (a>0 or ring) else None
        fold=(prev is not None and (prev>0)!=(w>0))
        S.append((0,fold))
        n=3*abs(w)
        for r in range(1,n): S.append(((r%3) if w>0 else (-r)%3,False))
    if not ring: S=S[1:]      # left end frozen; right end is implicit frozen
    return S
def basis(L,ring):
    A=[np.zeros(1,np.int64)]
    for i in range(L):
        A.append(np.concatenate([A[-1],(A[-2] if i else np.zeros(1,np.int64))|(1<<i)]))
    B=A[-1]
    if ring: B=B[~(((B&1)==1)&((B>>(L-1))&1==1))]
    return B if not ring else B
def system(word,ring):
    S=layout(word,ring);L=len(S);B=basis(L,ring);n=len(B)
    r=[];c=[];d=[];x=np.ones(n);x0=x
    for i,(t,f) in enumerate(S):
        nb=0
        if ring or i<L-1: nb|=1<<((i+1)%L)
        if ring or i>0: nb|=1<<((i-1)%L)
        lo=np.nonzero(((B&nb)==0)&((B>>i&1)==0))[0]
        hi=np.searchsorted(B,B[lo]|(1<<i)); o=np.ones(len(lo))
        r+=[lo,hi];c+=[hi,lo];d+=[o,o if f else -o]
    G=sp.csr_matrix((np.concatenate(d),(np.concatenate(r),np.concatenate(c))),(n,n))
    c1,s1,c3,s3=np.cos(th[0]),np.sin(th[0]),np.cos(th[2]),np.sin(th[2])
    D=np.ones(n)
    for i,(t,f) in enumerate(S):
        b=B>>i&1
        if t==0: x=x*(1-b)
        # cell amplitudes: (type1,type2)=(0,0):c3c1 ; (1,0): s3 c1 ; (0,1): s1
        if t==1:
            j=i+1 if (i+1<L and S[i+1][0]==2) else i-1
            if L>2 and not(0<=j<L and S[j][0]==2): raise Exception
            b2=B>>j&1
            x=x*np.where(b==1,s3*c1,np.where(b2==1,s1,c3*c1))
        if not f: D=D*(1-2*b)
    return G,x,D
def expv(G,x,t):
    nrm=abs(G).sum(1).max()*t;K=max(1,int(np.ceil(nrm/5)))
    for _ in range(K):
        y=x.copy()
        for q in range(1,60):
            y=G@y*(t/K/q);x=x+y
            if abs(y).max()<1e-16*abs(x).max():break
    return x
@lru_cache(None)
def val(word,ring,T):
    if not word or sum(map(abs,word))==0: return 1.0
    G,x,D=system(word,ring)
    return float((D*expv(G,D*x,T/2))@expv(G,x,T/2))
E
cat > t1.py <<'E'
from ch import *; import sys,time
print(val((2,),True,P),val((1,-1),True,P),val((2,-2),True,P),val((1,-1,1,-1),True,P))
import scipy.linalg as sl
for T in (P,2*P):
    J=5
    def g(i,j): 
        w=tuple(z for z in (-i,j) if z); return val(w,False,T)
    G=np.array([[g(i,j) for j in range(J)] for i in range(J)])   # (phi_i|phi_j)
    Gc=np.array([[g(-i,-j) for j in range(J)] for i in range(J)])
    print("G\n",G.round(4),"\nGchi\n",Gc.round(4)); 
    Z=[val((n,),False,T) for n in range(1,9)]; print("(p|K^n|p)",np.array(Z),np.array(Z[1:])/np.array(Z[:-1]))
    for J1 in range(1,J):
      for GG in (G,Gc):
        # minimise ||(K-k)q||^2/||q||^2 over q in span phi_0..phi_{J1-1}
        H=lambda k: GG[1:J1+1,1:J1+1]-k*(GG[1:J1+1,:J1]+GG[:J1,1:J1+1])+k*k*GG[:J1,:J1]
        best=min((sl.eigh(H(k),GG[:J1,:J1])[0][0],k) for k in np.linspace(.9,1.02,121)); print(J1,"resid^2",best)
E
time /TOOLS/python3 t1.py

description:
Test Krylov residuals from the frozen-down trajectory
````

### TOOL RESULT  2026-12-25T17:55:16

````
0.9858118330011699 23.53992181555205 17.419342126297135 419.54201653215455
G
 [[1.     0.6454 0.8341 0.82   0.8154]
 [0.6454 4.2789 3.7216 3.6861 3.6754]
 [0.8341 3.7216 3.5052 3.461  3.4495]
 [0.82   3.6861 3.461  3.4191 3.4077]
 [0.8154 3.6754 3.4495 3.4077 3.3964]] 
Gchi
 [[1.     0.6454 0.8341 0.82   0.8154]
 [0.6454 4.2798 3.7227 3.6872 3.6765]
 [0.8341 3.7227 3.5064 3.4622 3.4507]
 [0.82   3.6872 3.4622 3.4203 3.4089]
 [0.8154 3.6765 3.4507 3.4089 3.3976]]
(p|K^n|p) [0.64541422 0.83408166 0.81998618 0.81544999 0.81176108 0.80779796
 0.80386564 0.79995432] [1.29231992 0.9831006  0.99446797 0.99547623 0.99511787 0.99513205
 0.99513435]
1 resid^2 (np.float64(3.927111408201321), np.float64(0.9))
1 resid^2 (np.float64(3.9280962363259238), np.float64(0.9))
2 resid^2 (np.float64(0.04267131417751957), np.float64(1.02))
2 resid^2 (np.float64(0.042649848044112315), np.float64(1.02))
3 resid^2 (np.float64(0.0003330414863472636), np.float64(0.994))
3 resid^2 (np.float64(0.0003332418384292965), np.float64(0.994))
4 resid^2 (np.float64(8.309378718621393e-07), np.float64(0.995))
4 resid^2 (np.float64(8.311730310582143e-07), np.float64(0.995))
G
 [[1.00000e+00 7.27000e-02 5.70800e-01 7.28600e-01 7.03300e-01]
 [7.27000e-02 7.54301e+01 5.03869e+01 3.94305e+01 3.93249e+01]
 [5.70800e-01 5.03869e+01 4.42018e+01 3.37626e+01 3.32377e+01]
 [7.28600e-01 3.94305e+01 3.37626e+01 2.78757e+01 2.74080e+01]
 [7.03300e-01 3.93249e+01 3.32377e+01 2.74080e+01 2.69867e+01]] 
Gchi
 [[1.00000e+00 7.27000e-02 5.70800e-01 7.28600e-01 7.03300e-01]
 [7.27000e-02 7.54375e+01 5.04048e+01 3.94526e+01 3.93456e+01]
 [5.70800e-01 5.04048e+01 4.42247e+01 3.37864e+01 3.32607e+01]
 [7.28600e-01 3.94526e+01 3.37864e+01 2.78985e+01 2.74299e+01]
 [7.03300e-01 3.93456e+01 3.32607e+01 2.74299e+01 2.70079e+01]]
(p|K^n|p) [0.07271731 0.57078718 0.72858375 0.70330191 0.68571913 0.68030558
 0.67506055 0.66954655] [7.84939914 1.2764543  0.96530003 0.97499967 0.99210529 0.99229018
 0.99183185]
1 resid^2 (np.float64(76.10920368543938), np.float64(0.9))
1 resid^2 (np.float64(76.11660524441486), np.float64(0.9))
2 resid^2 (np.float64(0.1361904733666055), np.float64(1.02))
2 resid^2 (np.float64(0.1362085855311302), np.float64(1.02))
3 resid^2 (np.float64(0.01952204781609232), np.float64(1.02))
3 resid^2 (np.float64(0.019514346196407364), np.float64(1.02))
4 resid^2 (np.float64(0.0005776430162866189), np.float64(1.02))
4 resid^2 (np.float64(0.0005777039822629276), np.float64(1.02))

real	0m3.772s
user	0m3.612s
sys	0m0.156s
````

### TOOL CALL Bash  2026-12-25T17:55:32

````
command:
cd /WORK/w; cat > t2.py <<'E'
from ch import *; import fr
from scipy.linalg import expm
G,x,D=system((1,-1),True); A=G.toarray(); y=expm(P*A)@x; print("full",x@y,(D*(expm(P/2*A)@(D*x)))@(expm(P/2*A)@x), abs(A.T-D[:,None]*A*D[None]).max(), len(x))
H,F,x0=fr.built(6,3,2); H=(H+F[0][0]+F[1][0]).toarray(); print(abs(H-A).max(),abs(x0-x).max()); print(x0@expm(P*H)@x0)
print(np.c_[x,x0][:10])
E
/TOOLS/python3 t2.py

description:
Debug the discrepancy between the two prototypes
````

### TOOL RESULT  2026-12-25T17:55:32

````
full 23.53992181555211 23.539921815552105 0.0 18
0.0 0.677238603608645
129.52294389936262
[[ 0.51207984  0.51207984]
 [ 0.          0.        ]
 [ 0.35351481  0.35351481]
 [-0.35338556 -0.35338556]
 [-0.         -0.        ]
 [ 0.          0.6772386 ]
 [ 0.          0.        ]
 [ 0.          0.46753233]
 [-0.35338556 -0.35338556]
 [-0.         -0.        ]]
````

### TOOL CALL Bash  2026-12-25T17:55:49

````
command:
cd /WORK/w; cat > t3.py <<'E'
from ch import *; import sys,scipy.linalg as sl
T=P*int(sys.argv[1]); J=int(sys.argv[2])
def V(*w): return val(tuple(z for z in w if z),False,T)
G=np.array([[V(-i,j) for j in range(J)] for i in range(J)])
X=np.array([[V(i,-j) for j in range(J)] for i in range(J)])
Lg=np.linalg.cholesky(G); Lx=np.linalg.cholesky(X)
for m in (1,2,3,4):
    N2=val((m,-m),True,T)
    if m<3: N4=val((m,-m,m,-m),True,T); print("m",m,"N2",N2,"N4",N4,"2e2",N2**2-N4,flush=True)
    else: print("m",m,"N2",N2,flush=True)
    for j in range(2,J+1):
        if 3*(2*(j-1)+m)>30: continue
        c=np.array([[V(-a,m,-b) for b in range(j)] for a in range(j)])
        M=sl.solve_triangular(Lg[:j,:j],c,lower=True); M=sl.solve_triangular(Lx[:j,:j],M.T,lower=True).T
        s=np.linalg.svd(M)[1]; print("  J",j,"sv",s.round(4),"E2 rank1",N2-s[0]**2,"rank2",N2-(s[:2]**2).sum(),"rankJ",N2-(s**2).sum(),flush=True)
E
Y=/TOOLS/python3
(timeout 3000 $Y t3.py 1 5 > t3_1.log 2>&1 &) ; timeout 580 $Y t3.py 2 5 > t3_2.log 2>&1; cat t3_1.log t3_2.log

description:
Compute norms and best low-rank errors for both periods

timeout:
600000
````

### TOOL RESULT  2026-12-25T17:56:42

````
m 1 N2 23.53992181555205 N4 419.54201653215455 2e2 134.58590255014872
  J 2 sv [4.0977 0.4735] E2 rank1 6.749138171524127 rank2 6.524928351433012 rankJ 6.524928351433012
  J 3 sv [4.4845 1.6371 0.0331] E2 rank1 3.428966646580296 rank2 0.7489441133071466 rankJ 0.747847523115297
  J 4 sv [4.4867 1.6412 0.1412 0.0461] E2 rank1 3.409454051646083 rank2 0.7159265415787424 rankJ 0.6938714262944394
  J 5 sv [4.4867e+00 1.6431e+00 2.7770e-01 2.5350e-01 2.5000e-03] E2 rank1 3.409006555985883 rank2 0.7092459648453442 rankJ 0.5678512489507064
m 2 N2 17.419342126297135 N4 302.4481516077649 2e2 0.985328505225084
  J 2 sv [3.9537 0.0071] E2 rank1 1.787533590749229 rank2 1.7874830448638122 rankJ 1.7874830448638122
  J 3 sv [4.1676 0.041  0.0093] E2 rank1 0.05055959267245669 rank2 0.04887946407993837 rankJ 0.048792233746628
  J 4 sv [4.1702e+00 1.2690e-01 1.0780e-01 2.3000e-03] E2 rank1 0.028455463078362442 rank2 0.012363672086767252 rankJ 0.0007444266152774048
  J 5 sv [4.1703e+00 1.2690e-01 1.0780e-01 1.6600e-02 4.0000e-04] E2 rank1 0.028350005080408636 rank2 0.012257964346833461 rankJ 0.00035653444142269564
m 3 N2 17.519207711567834
  J 2 sv [3.9859 0.0048] E2 rank1 1.6319951890929207 rank2 1.6319722799873198 rankJ 1.6319722799873198
  J 3 sv [4.184e+00 9.000e-03 8.000e-04] E2 rank1 0.01335556347191158 rank2 0.01327499140313293 rankJ 0.013274291319241627
  J 4 sv [4.1856e+00 9.3000e-03 7.8000e-03 5.0000e-04] E2 rank1 0.00025082237463536217 rank2 0.00016390547302336245 rankJ 0.0001032911023948202
m 4 N2 17.338093689608865
  J 2 sv [3.9621e+00 7.0000e-04] E2 rank1 1.6398241148403123 rank2 1.6398236281344278 rankJ 1.6398236281344278
  J 3 sv [4.1624e+00 2.4000e-03 0.0000e+00] E2 rank1 0.012130689166589548 rank2 0.012124704286836874 rankJ 0.012124702499086482
  J 4 sv [4.1639e+00 2.5000e-03 3.0000e-04 1.0000e-04] E2 rank1 3.749525099649986e-05 rank2 3.136687056226606e-05 rankJ 3.1266308688771005e-05
m 1 N2 6117.301225717836 N4 14187657.445167575 2e2 23233716.841001365
  J 2 sv [31.6229  2.318 ] E2 rank1 5117.2953434359815 rank2 5111.922070651249 rankJ 5111.922070651249
  J 3 sv [40.0198  4.7775  3.8577] E2 rank1 4515.7139241766745 rank2 4492.889440300412 rankJ 4478.007326066952
  J 4 sv [49.9837 19.1072  9.2951  0.1344] E2 rank1 3618.9312797343796 rank2 3253.8472758864764 rankJ 3167.4303026147495
  J 5 sv [50.1375 20.5428  9.7742  4.5668  0.1881] E2 rank1 3603.5287533320593 rank2 3181.5222037924864 rankJ 3065.09562064225
m 2 N2 1537.2937669735454 N4 1458380.5466404713 2e2 904891.5793352418
  J 2 sv [20.488  1.117] E2 rank1 1117.536971957668 rank2 1116.2893436990078 rankJ 1116.2893436990078
  J 3 sv [26.4575  1.1315  1.0172] E2 rank1 837.2944735605435 rank2 836.0142803208092 rankJ 834.9796119681482
  J 4 sv [33.7929 16.7588  1.0983  0.181 ] E2 rank1 395.33173643439363 rank2 114.47467975259292 rankJ 113.23574412147696
  J 5 sv [3.41230e+01 1.67656e+01 3.42730e+00 2.86940e+00 4.90000e-03] E2 rank1 372.9138230870476 rank2 91.82749547483832 rankJ 71.8472863068423
m 3 N2 1631.8187079315592
  J 2 sv [32.6052  0.0833] E2 rank1 568.7228111058846 rank2 568.7158680123971 rankJ 568.7158680123971
  J 3 sv [37.5727  0.6691  0.1864] E2 rank1 220.1099120188128 rank2 219.66226166549336 rankJ 219.6275310112528
  J 4 sv [4.02245e+01 1.41150e+00 9.92200e-01 1.05000e-02] E2 rank1 13.810968065186444 rank2 11.818638835808088 rankJ 10.834157303407437
m 4 N2 1675.1103714543904
  J 2 sv [32.5676  0.0612] E2 rank1 614.4614976353987 rank2 614.4577502629977 rankJ 614.4577502629977
  J 3 sv [38.8115  0.3308  0.0672] E2 rank1 168.7803672691557 rank2 168.67093523606104 rankJ 168.6664243283899
  J 4 sv [4.08921e+01 5.99700e-01 5.72500e-01 1.70000e-03] E2 rank1 2.944647203394652 rank2 2.5850515857098344 rankJ 2.257240382350119
````

### TOOL CALL Bash  2026-12-25T17:58:04

````
command:
cd /WORK/w; cat > cv.cpp <<'E'
// reads lines "T ring word" from stdin; word chars 0,1,2 (types, rotation), F (type 0 fold). prints value
#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdint>
#include <cstring>
#include <algorithm>
typedef int64_t I; typedef std::vector<double> V;
double t1=0.835595469969144*M_PI,t3=0.192329424923978*M_PI;
static void expv(int L,const std::vector<int>&fd,bool ring,const std::vector<I>&F,const std::vector<uint64_t>&B,V&x,double T){
 I n=B.size();std::vector<uint64_t>nb(L);uint64_t wrap=ring?(1ull|(1ull<<(L-1))):0;
 for(int i=0;i<L;i++){nb[i]=0;if(ring||i<L-1)nb[i]|=1ull<<((i+1)%L);if(ring||i>0)nb[i]|=1ull<<((i+L-1)%L);}
 uint64_t fm=0;for(int i=0;i<L;i++)if(fd[i])fm|=1ull<<i;
 int K=std::max(1,(int)ceil(T*L/12.));double dt=T/K;V y(n),t(n);
 for(int st=0;st<K;st++){t=x;for(int q=1;q<80;q++){double nt=0,no=0;
  #pragma omp parallel for schedule(static) reduction(+:nt,no)
  for(I k=0;k<n;k++){uint64_t s=B[k];if(ring&&L>1&&(s&wrap)==wrap){y[k]=0;continue;}double a=0;
   for(int i=0;i<L;i++){if(s&nb[i])continue;bool up=s>>i&1;double p=t[up?k-F[i]:k+F[i]];a+=(up&&!(fm>>i&1))?-p:p;}
   y[k]=a*(dt/q);x[k]+=y[k];nt+=y[k]*y[k];no+=x[k]*x[k];}
  std::swap(t,y);if(nt<1e-34*no)break;}}}
int main(){double T;int ring;char w[200];double c1=cos(t1),s1=sin(t1),c3=cos(t3),s3=sin(t3);
 while(scanf("%lf %d %199s",&T,&ring,w)==3){int L=strlen(w);if(w[0]=='-'){printf("%.17g %d %s 1\n",T,ring,w);continue;}
 std::vector<int>ty(L),fd(L);for(int i=0;i<L;i++){fd[i]=w[i]=='F';ty[i]=fd[i]?0:w[i]-'0';}
 std::vector<I>F(L+2);F[0]=1;F[1]=2;for(int i=2;i<L+2;i++)F[i]=F[i-1]+F[i-2];I n=F[L];
 std::vector<uint64_t>B(n);B[0]=0;I cnt=1;for(int i=0;i<L;i++){I b=i==0?1:F[i-1];for(I k=0;k<b;k++)B[cnt+k]=B[k]|(1ull<<i);cnt+=b;}
 uint64_t z=0,rot=0;std::vector<std::pair<int,int>>pr;
 for(int i=0;i<L;i++){if(ty[i]==0)z|=1ull<<i;if(!fd[i])rot|=1ull<<i;}
 for(int i=0;i<L;i++){int j=i+1; if(ty[i]==0)continue; if(j<L&&ty[j]!=0){pr.push_back(ty[i]==1?std::make_pair(i,j):std::make_pair(j,i));i++;}
  else pr.push_back(ty[i]==1?std::make_pair(i,-1):std::make_pair(-1,i));}
 V x(n),u(n);
 #pragma omp parallel for
 for(I k=0;k<n;k++){uint64_t s=B[k];double a=1;if(s&z)a=0;for(auto&p:pr){bool b1=p.first>=0&&(s>>p.first&1),b2=p.second>=0&&(s>>p.second&1);a*=b1?s3*c1:(b2?s1:c3*c1);}
  x[k]=a;u[k]=__builtin_parityll(s&rot)?-a:a;}
 expv(L,fd,ring,F,B,x,T/2);expv(L,fd,ring,F,B,u,T/2);double r=0;
 #pragma omp parallel for reduction(+:r)
 for(I k=0;k<n;k++)r+=x[k]*u[k]*(__builtin_parityll(B[k]&rot)?-1:1);
 printf("%.17g %d %s %.17g\n",T,ring,w,r);fflush(stdout);}}
E
g++ -O3 -march=native -fopenmp cv.cpp -o cv
cat > words.py <<'E'
import subprocess,os,json
P=3.55322160546472
def phi(n): return None if n<0 else ''.join('120'[k%3] for k in range(n))   # sites to right of fold, natural order
def chi(n): return None if n<0 else ''.join('210'[k%3] for k in range(n))
def A(m): return '12'+'012'*(m-1)
def join(l,mid,r):
    pass
def gram(kind,n,k):
    f=phi if kind=='phi' else chi
    a,b=f(n),f(k)
    if a is None and b is None: return '-'
    if a is None: return b or '-1'
    if b is None: return a or '-1'
    return a[::-1]+'F'+b
def cross(n,m,k): # (phi_n|K^m|chi_k)
    a,b=phi(n),chi(k); return ('' if a is None else a[::-1]+'F')+A(m)+('' if b is None else 'F'+b)
def chAchi(n,m,k):   # (chi_n|K^m|chi_k)
    a,b=chi(n),chi(k); return ('' if a is None else a[::-1]+'0')+A(m)+('' if b is None else 'F'+b)
def phAph(n,m,k):   # (phi_n|K^m|phi_k)
    a,b=phi(n),phi(k); return ('' if a is None else a[::-1]+'F')+A(m)+('' if b is None else '0'+b)
def ringNN(m): return 'F'+A(m)+'F'+A(m)[::-1]
def ringZ(n): return '012'*n
DB='vals.json'; db=json.load(open(DB)) if os.path.exists(DB) else {}
def evalall(T,items,nproc=30,big=31):
    """items: list of (ring,word)"""
    todo=sorted({(r,w) for r,w in items if f"{T:.12f} {r} {w}" not in db and w[0]!='-'},key=lambda q:-len(q[1]))
    B=[q for q in todo if len(q[1])>=big]; S=[q for q in todo if len(q[1])<big]
    procs=[]
    if S:
        np_=min(nproc,len(S)); 
        for a in range(np_):
            p=subprocess.Popen(['./cv'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=dict(os.environ,OMP_NUM_THREADS='1')); procs.append((p,S[a::np_]))
        import threading; outs=[None]*np_
        def go(i): outs[i]=procs[i][0].communicate(''.join(f"{T!r} {r} {w}\n" for r,w in procs[i][1]))[0]
        th=[threading.Thread(target=go,args=(i,)) for i in range(np_)]; [t.start() for t in th]; [t.join() for t in th]
    else: outs=[]
    if B: outs.append(subprocess.run(['./cv'],input=''.join(f"{T!r} {r} {w}\n" for r,w in B),capture_output=True,text=True,env=dict(os.environ,OMP_NUM_THREADS=str(nproc))).stdout)
    for o in outs:
        for l in o.splitlines():
            t,r,w,v=l.split(); db[f"{T:.12f} {r} {w}"]=float(v)
    json.dump(db,open(DB,'w'))
def get(T,r,w): return 1.0 if w[0]=='-' else db[f"{T:.12f} {r} {w}"]
E
cat > e1.py <<'E'
from words import *; import numpy as np, scipy.linalg as sl, sys, time
N=int(sys.argv[1])
for T in (P,2*P):
    t=time.time(); ns=list(range(-1,N+4))
    it=[(0,gram(k,a,b)) for k in('phi','chi') for a in ns for b in ns if a<=b]
    evalall(T,it); 
    for k in ('phi','chi'):
        G=np.array([[get(T,0,gram(k,min(a,b),max(a,b))) for a in ns] for b in ns])
        for n in range(2,N+3): # span first n seeds (index -1..n-2), K shifts by 3
            g00=G[:n,:n];g11=G[3:n+3,3:n+3];g01=G[:n,3:n+3]
            best=None
            for kk in (.985,.99,.992,.995,.998):
                Q=g11-kk*(g01+g01.T)+kk*kk*g00; w=sl.eigh(Q,g00+0*np.eye(n))[0][0] if np.linalg.eigvalsh(g00)[0]>1e-13 else np.nan
                if best is None or w<best[0]: best=(w,kk)
            print(k,n,best, "min eig G",np.linalg.eigvalsh(g00)[0])
    print(time.time()-t)
E
time /TOOLS/python3 e1.py 8

description:
Write a fast evaluator and test richer trial spaces

timeout:
300000
````

### TOOL RESULT  2026-12-25T17:58:09

````
phi 2 (np.float64(0.9237473315934154), 0.985) min eig G 0.9395317736314804
phi 3 (np.float64(0.06118525216644084), 0.985) min eig G 0.6747997891954707
phi 4 (np.float64(0.008512707164756309), 0.998) min eig G 0.18859215445600241
phi 5 (np.float64(0.00809703215297707), 0.998) min eig G 0.02126630355446277
phi 6 (np.float64(3.3411367282937674e-05), 0.995) min eig G 0.01286045192687824
phi 7 (np.float64(2.146816323782044e-06), 0.995) min eig G 0.0001902185935892947
phi 8 (np.float64(1.302422633584848e-06), 0.995) min eig G 5.625920125907498e-06
phi 9 (np.float64(5.047649457520456e-09), 0.995) min eig G 1.7165280874074478e-06
phi 10 (np.float64(3.4535423060942866e-09), 0.995) min eig G 1.0159332615100742e-08
chi 2 (np.float64(0.9236737426737186), 0.985) min eig G 0.9395317736314804
chi 3 (np.float64(0.06119674231236401), 0.985) min eig G 0.6747594500140235
chi 4 (np.float64(0.008508432894418563), 0.998) min eig G 0.1885631084105667
chi 5 (np.float64(0.008093653262284896), 0.998) min eig G 0.021253509884870837
chi 6 (np.float64(3.343930215524998e-05), 0.995) min eig G 0.012853927758108672
chi 7 (np.float64(2.146436055829682e-06), 0.995) min eig G 0.00019027625967705839
chi 8 (np.float64(1.3024628482549674e-06), 0.995) min eig G 5.612817841700394e-06
chi 9 (np.float64(5.046930425509461e-09), 0.995) min eig G 1.715649429918247e-06
chi 10 (np.float64(3.4525444263267815e-09), 0.995) min eig G 1.0166378681990619e-08
1.2196602821350098
phi 2 (np.float64(0.989938355667547), 0.985) min eig G 0.9983577014174209
phi 3 (np.float64(0.40476291064132003), 0.985) min eig G 0.9885701680341393
phi 4 (np.float64(0.07104892724854778), 0.998) min eig G 0.98492703078957
phi 5 (np.float64(0.0673758049968847), 0.998) min eig G 0.9823542962014932
phi 6 (np.float64(0.05425879240680166), 0.985) min eig G 0.8574766654922636
phi 7 (np.float64(0.001839422209300262), 0.998) min eig G 0.8468955298135457
phi 8 (np.float64(0.0017615988890874153), 0.998) min eig G 0.033477322368147024
phi 9 (np.float64(0.0009993919817992115), 0.998) min eig G 0.022037611383904934
phi 10 (np.float64(1.8755718187930986e-05), 0.995) min eig G 0.016519949311727948
chi 2 (np.float64(0.9899382048877992), 0.985) min eig G 0.9983577014174209
chi 3 (np.float64(0.40482467304011543), 0.985) min eig G 0.9885712844014386
chi 4 (np.float64(0.07105315777477564), 0.998) min eig G 0.9849276060386295
chi 5 (np.float64(0.06737796789070072), 0.998) min eig G 0.9823577898106357
chi 6 (np.float64(0.054271280214239784), 0.985) min eig G 0.8575202619480211
chi 7 (np.float64(0.0018398052894937375), 0.998) min eig G 0.8469331804584757
chi 8 (np.float64(0.0017617274913840103), 0.998) min eig G 0.03349467255729556
chi 9 (np.float64(0.0010005956132518193), 0.998) min eig G 0.022039973671804953
chi 10 (np.float64(1.87466103649774e-05), 0.995) min eig G 0.016525862638357525
2.2690227031707764

real	0m3.664s
user	0m22.099s
sys	0m0.306s
````

### TOOL CALL Bash  2026-12-25T17:58:18

````
command:
cd /WORK/w; cat > e2.py <<'E'
from words import *; import numpy as np, scipy.linalg as sl, sys, time
for T,cases in ((P,((1,8),(2,8))),(2*P,((3,8),(4,8),(5,7)))):
  for m,N in cases:
    t=time.time(); ns=list(range(-1,N+1)); n=len(ns)
    evalall(T,[(1,ringNN(m))]+[(0,gram(k,min(a,b),max(a,b))) for k in('phi','chi') for a in ns for b in ns]+[(0,cross(a,m,b)) for a in ns for b in ns])
    N2=get(T,1,ringNN(m))
    G=[np.array([[get(T,0,gram(k,min(a,b),max(a,b))) for a in ns] for b in ns]) for k in('phi','chi')]
    C=np.array([[get(T,0,cross(a,m,b)) for b in ns] for a in ns])
    print("T",round(T,3),"m",m,"N2",N2,end=' : ')
    for q in range(4,n+1):
        L0=np.linalg.cholesky(G[0][:q,:q]);L1=np.linalg.cholesky(G[1][:q,:q])
        M=sl.solve_triangular(L0,C[:q,:q],lower=True);M=sl.solve_triangular(L1,M.T,lower=True).T
        s=np.linalg.svd(M)[1];print(q,"%.3g/%.3g"%(N2-s[0]**2,N2-(s**2).sum()),end='  ')
    print(round(time.time()-t,1),flush=True)
E
time timeout 500 /TOOLS/python3 e2.py

description:
Rank-one error norms with the richer trial spaces

timeout:
520000
````

### TOOL RESULT  2026-12-25T18:00:47

````
T 3.553 m 1 N2 23.539921815552056 : 4 3.38/0.865  5 3.38/0.715  6 3.26/0.127  7 3.26/0.109  8 3.26/0.092  9 3.26/0.0615  10 3.26/0.028  0.2
T 3.553 m 2 N2 17.419342126297153 : 4 0.436/0.422  5 0.405/0.387  6 0.0292/0.00333  7 0.0283/0.000284  8 0.0283/8.66e-05  9 0.0283/2.02e-05  10 0.0283/9.29e-06  1.2
T 7.106 m 3 N2 1631.818707931561 : 4 320/319  5 234/232  6 104/102  7 19.7/15.3  8 19.3/14.9  9 12.6/7.84  10 10.8/1.51  10.6
T 7.106 m 4 N2 1675.110371454378 : 4 328/328  5 242/242  6 133/133  7 8.92/8.14  8 8.29/7.42  9 3.66/2.68  10 1.56/0.425  52.0
T 7.106 m 5 N2 1609.9117761488114 : 4 330/330  5 241/241  6 126/126  7 7.51/7.5  8 6.89/6.88  9 2.41/2.39  85.3

real	2m29.488s
user	15m42.306s
sys	0m1.619s
````

### TOOL CALL Bash  2026-12-25T18:02:00

````
command:
cd /WORK/w; sed -e 's/int ring;char w\[200\];/int ring;char w[200];double rl,rr;/' -e 's/scanf("%lf %d %199s",&T,&ring,w)==3/scanf("%lf %d %199s %lf %lf",\&T,\&ring,w,\&rl,\&rr)==5/' -e 's/static void expv(int L,/static double RL=1,RR=1;static void expv(int L,/' -e 's/double p=t\[up?k-F\[i\]:k+F\[i\]\];/double p=t[up?k-F[i]:k+F[i]];if(i==0)p*=RL;if(i==L-1)p*=RR;/' -e 's/int L=strlen(w);if/int L=strlen(w);RL=rl;RR=rr;if/' -e 's/printf("%.17g %d %s %.17g\\n",T,ring,w,r)/printf("%.17g %d %s %.17g %.17g %.17g\\n",T,ring,w,rl,rr,r)/' cv.cpp > cw.cpp; g++ -O3 -march=native -fopenmp cw.cpp -o cw && echo "3.55322160546472 0 12F21 1 1
3.55322160546472 0 12F21 0.5 1" | ./cw
cat > wr.py <<'E'
import subprocess,os,json,threading
from words import phi,chi,A,gram,cross,chAchi,phAph,ringNN,ringZ,P
DB='valw.json'; db=json.load(open(DB)) if os.path.exists(DB) else {}
key=lambda T,q:f"{T:.12f} {q[0]} {q[1]} {q[2]:.6f} {q[3]:.6f}"
def evalall(T,items,nproc=30,big=30):
    todo=sorted({q for q in items if key(T,q) not in db and q[1]!='-'},key=lambda q:-len(q[1]))
    B=[q for q in todo if len(q[1])>=big];S=[q for q in todo if len(q[1])<big]
    line=lambda q:f"{T!r} {q[0]} {q[1]} {q[2]!r} {q[3]!r}\n"
    outs=[]; lock=threading.Lock(); it=iter(S)
    def go():
        p=subprocess.Popen(['./cw'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=dict(os.environ,OMP_NUM_THREADS='1'))
        while True:
            with lock: q=next(it,None)
            if q is None: break
            p.stdin.write(line(q));p.stdin.flush();outs.append((q,p.stdout.readline()))
        p.stdin.close();p.wait()
    th=[threading.Thread(target=go) for _ in range(min(nproc,len(S)))];[t.start() for t in th];[t.join() for t in th]
    if B:
        o=subprocess.run(['./cw'],input=''.join(map(line,B)),capture_output=True,text=True,env=dict(os.environ,OMP_NUM_THREADS=str(nproc))).stdout.splitlines()
        outs+=list(zip(B,o))
    for q,l in outs: db[key(T,q)]=float(l.split()[-1])
    json.dump(db,open(DB,'w'))
def get(T,q): return 1.0 if q[1]=='-' else db[key(T,q)]
# seeds: (n,r); n=-1 frozen
def ln(kind,s): return (phi if kind=='phi' else chi)(s[0])
def qgram(kind,s,t):
    if (t[0],t[1])<(s[0],s[1]): s,t=t,s
    w=gram(kind,s[0],t[0])
    if s[0]<0 and t[0]<0: return (0,'-',1.,1.)
    if s[0]==-1 and t[0]==0: return (0,'-',1.,1.)
    # end site of side s is site n-1 (if n>=1) else the fold site
    return (0,w,ends(s) if s[0]>=0 else 1., ends(t))
def ends(s): return s[1] if s[0]>=0 else 1.
def qcross(s,m,t): return (0,cross(s[0],m,t[0]),ends(s),ends(t))
E
cat > e3.py <<'E'
from wr import *; import numpy as np, scipy.linalg as sl, sys, time
T=2*P; m=int(sys.argv[1]);N=int(sys.argv[2]); r=float(sys.argv[3]); N0=int(sys.argv[4])
base=[(n,1.) for n in range(-1,N+1)]; ext=[(n,r) for n in range(N0,N+1)]
S=base+ext
evalall(T,[(1,ringNN(m),1.,1.)]+[qgram(k,a,b) for k in('phi','chi') for a in S for b in S]+[qcross(a,m,b) for a in S for b in S])
N2=get(T,(1,ringNN(m),1.,1.))
def rep(S):
    G=[np.array([[get(T,qgram(k,a,b)) for a in S] for b in S]) for k in('phi','chi')]
    C=np.array([[get(T,qcross(a,m,b)) for b in S] for a in S])
    def wh(G):
        w,U=np.linalg.eigh(G);k=w>1e-10;return U[:,k]/np.sqrt(w[k]),w[0]
    W0,e0=wh(G[0]);W1,e1=wh(G[1]);s=np.linalg.svd(W0.T@C@W1)[1]
    return N2-s[0]**2,N2-(s**2).sum(),e0
print(m,N,r,N2,"base",rep(base),"ext",rep(S))
E
Y=/TOOLS/python3
for r in 0.5 0.7 1.3; do time timeout 100 $Y e3.py 4 4 $r 1; done 2>&1 | grep -v -e user -e sys

description:
Test seeds with a modified end-site flip rate

timeout:
330000
````

### TOOL RESULT  2026-12-25T18:02:07

````
3.5532216054647199 0 12F21 1 1 4.279841838058033
3.5532216054647199 0 12F21 0.5 1 0.75863474441979928
4 4 0.5 1675.110371454378 base (np.float64(133.4720316053747), np.float64(132.95237069049153), np.float64(0.8574766654922779)) ext (np.float64(14.858512960334792), np.float64(13.598886937359339), np.float64(0.4313956586714206))

real	0m4.034s
4 4 0.7 1675.110371454378 base (np.float64(133.4720316053747), np.float64(132.95237069049153), np.float64(0.8574766654922779)) ext (np.float64(3.3323276190587876), np.float64(2.14378222741675), np.float64(0.18244883622491836))

real	0m1.061s
4 4 1.3 1675.110371454378 base (np.float64(133.4720316053747), np.float64(132.95237069049153), np.float64(0.8574766654922779)) ext (np.float64(36.21885094223603), np.float64(35.26781577226416), np.float64(0.45159773703455863))

real	0m1.096s
````

### TOOL CALL Bash  2026-12-25T18:02:17

````
command:
cd /WORK/w; cat > e4.py <<'E'
from wr import *; import numpy as np, sys, time
T=2*P; m=int(sys.argv[1]);N=int(sys.argv[2]); N0=int(sys.argv[3]); rs=[float(a) for a in sys.argv[4].split(',')]; hi=int(sys.argv[5]) if len(sys.argv)>5 else 99
# all seeds (n,r) with n<=N; only pairs with total length<=hi (else drop)
S=[(-1,1.)]+[(0,1.)]+[(n,r) for n in range(1,N+1) for r in rs if n>=N0 or r==1.]
t=time.time()
evalall(T,[(1,ringNN(m),1.,1.)]+[qgram(k,a,b) for k in('phi','chi') for a in S for b in S]+[qcross(a,m,b) for a in S for b in S])
N2=get(T,(1,ringNN(m),1.,1.))
def rep(S):
    G=[np.array([[get(T,qgram(k,a,b)) for a in S] for b in S]) for k in('phi','chi')]
    C=np.array([[get(T,qcross(a,m,b)) for b in S] for a in S])
    def wh(G):
        w,U=np.linalg.eigh(G);k=w>1e-9;return U[:,k]/np.sqrt(w[k]),w[0]
    W0,e0=wh(G[0]);W1,e1=wh(G[1]);s=np.linalg.svd(W0.T@C@W1)[1]
    return "%.4g/%.4g mineig %.2g"%(N2-s[0]**2,N2-(s**2).sum(),e0)
print("m",m,"N",N,"N0",N0,"rs",rs,"dim",len(S),"N2",N2,rep(S),round(time.time()-t,1),flush=True)
E
Y=/TOOLS/python3
for r in 0.7 0.8 0.9 1.0 0.8,1.0 0.7,1.0 0.6,0.9 0.6,0.8,1.0 0.8,1.2 0.75,0.85; do timeout 50 $Y e4.py 4 4 1 $r;done
for r in 0.8 0.85 0.9 0.8,1.0 0.7,1.0 0.75,0.85; do timeout 60 $Y e4.py 4 6 3 $r;done

description:
Scan end-site rates for the trial spaces

timeout:
400000
````

### TOOL RESULT  2026-12-25T18:03:11

````
m 4 N 4 N0 1 rs [0.7] dim 6 N2 1675.110371454378 8.049/7.45 mineig 0.94 0.0
m 4 N 4 N0 1 rs [0.8] dim 6 N2 1675.110371454378 23.19/22.63 mineig 0.75 0.9
m 4 N 4 N0 1 rs [0.9] dim 6 N2 1675.110371454378 55.79/55.25 mineig 0.55 0.9
m 4 N 4 N0 1 rs [1.0] dim 6 N2 1675.110371454378 133.5/133 mineig 0.86 0.0
m 4 N 4 N0 1 rs [0.8, 1.0] dim 10 N2 1675.110371454378 10.09/9.048 mineig 0.077 0.9
m 4 N 4 N0 1 rs [0.7, 1.0] dim 10 N2 1675.110371454378 3.332/2.144 mineig 0.18 0.0
m 4 N 4 N0 1 rs [0.6, 0.9] dim 10 N2 1675.110371454378 4.187/2.96 mineig 0.28 0.9
m 4 N 4 N0 1 rs [0.6, 0.8, 1.0] dim 14 N2 1675.110371454378 3.081/1.774 mineig 0.017 0.9
m 4 N 4 N0 1 rs [0.8, 1.2] dim 10 N2 1675.110371454378 17/16.25 mineig 0.37 0.9
m 4 N 4 N0 1 rs [0.75, 0.85] dim 10 N2 1675.110371454378 5.426/4.196 mineig 0.041 0.9
m 4 N 6 N0 3 rs [0.8] dim 6 N2 1675.110371454378 5.143/4.223 mineig 0.16 7.7
m 4 N 6 N0 3 rs [0.85] dim 6 N2 1675.110371454378 4.582/3.809 mineig 0.13 7.7
m 4 N 6 N0 3 rs [0.9] dim 6 N2 1675.110371454378 7.241/6.448 mineig 0.098 7.8
m 4 N 6 N0 3 rs [0.8, 1.0] dim 12 N2 1675.110371454378 2.686/1.337 mineig 0.0045 7.9
m 4 N 6 N0 3 rs [0.7, 1.0] dim 12 N2 1675.110371454378 2.372/1.029 mineig 0.0062 7.8
m 4 N 6 N0 3 rs [0.75, 0.85] dim 10 N2 1675.110371454378 2.342/1.01 mineig 0.0025 7.8
````

### TOOL CALL Bash  2026-12-25T18:03:50

````
command:
cd /WORK/w; cat > cx.cpp <<'E'
// line: nq ring word p  rl_1..rl_p ql  rr_1..rr_p qr ; nq = number of quarters; rates symmetric in each quarter over 2p subintervals; q multiplies up amplitude of end site
#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdint>
#include <cstring>
#include <algorithm>
typedef int64_t I; typedef std::vector<double> V;
double t1=0.835595469969144*M_PI,t3=0.192329424923978*M_PI,Q=3.55322160546472/2;
int main(){int nq,ring,p;char w[200];double c1=cos(t1),s1=sin(t1),c3=cos(t3),s3=sin(t3);
 while(scanf("%d %d %199s %d",&nq,&ring,w,&p)==4){V rl(p),rr(p);double ql,qr;for(auto&a:rl)if(!scanf("%lf",&a))return 1;if(!scanf("%lf",&ql))return 1;for(auto&a:rr)if(!scanf("%lf",&a))return 1;if(!scanf("%lf",&qr))return 1;
 int L=strlen(w);std::vector<int>ty(L);uint64_t z=0,rot=0;for(int i=0;i<L;i++){ty[i]=w[i]=='F'?0:w[i]-'0';if(!ty[i])z|=1ull<<i;if(w[i]!='F')rot|=1ull<<i;}
 std::vector<I>F(L+2);F[0]=1;F[1]=2;for(int i=2;i<L+2;i++)F[i]=F[i-1]+F[i-2];I n=F[L];
 std::vector<uint64_t>B(n);B[0]=0;I cnt=1;for(int i=0;i<L;i++){I b=i==0?1:F[i-1];for(I k=0;k<b;k++)B[cnt+k]=B[k]|(1ull<<i);cnt+=b;}
 std::vector<std::pair<int,int>>pr;
 for(int i=0;i<L;i++){int j=i+1;if(!ty[i])continue;if(j<L&&ty[j]){pr.push_back(ty[i]==1?std::make_pair(i,j):std::make_pair(j,i));i++;}else pr.push_back(ty[i]==1?std::make_pair(i,-1):std::make_pair(-1,i));}
 V X[2]={V(n),V(n)},y(n),t(n);
 #pragma omp parallel for
 for(I k=0;k<n;k++){uint64_t s=B[k];double a=1;if(s&z)a=0;for(auto&e:pr){bool b1=e.first>=0&&(s>>e.first&1),b2=e.second>=0&&(s>>e.second&1);a*=b1?s3*c1:(b2?s1:c3*c1);}
  if(s&1)a*=ql;if(s>>(L-1)&1)a*=qr;
  X[0][k]=a;X[1][k]=__builtin_parityll(s&rot)?-a:a;}
 std::vector<uint64_t>nb(L);uint64_t wrap=ring?(1ull|(1ull<<(L-1))):0;
 for(int i=0;i<L;i++){nb[i]=0;if(ring||i<L-1)nb[i]|=1ull<<((i+1)%L);if(ring||i>0)nb[i]|=1ull<<((i+L-1)%L);}
 for(int v=0;v<2;v++){V&x=X[v];
 // half of the time = nq/2 quarters = nq*p subintervals of length Q/(2p)
 for(int g=0;g<nq*p;g++){int h=g%(2*p);if(h>=p)h=2*p-1-h;double RL=rl[h],RR=rr[h];
  double len=Q/(2*p);int K=std::max(1,(int)ceil(len*L/12.));double dt=len/K;
  for(int st=0;st<K;st++){t=x;for(int q=1;q<80;q++){double nt=0,no=0;
  #pragma omp parallel for schedule(static) reduction(+:nt,no) if(n>20000)
  for(I k=0;k<n;k++){uint64_t s=B[k];if(ring&&L>1&&(s&wrap)==wrap){y[k]=0;continue;}double a=0;
   for(int i=0;i<L;i++){if(s&nb[i])continue;bool up=s>>i&1;double c=t[up?k-F[i]:k+F[i]];if(i==0)c*=RL;if(i==L-1)c*=RR;a+=(up&&(rot>>i&1))?-c:c;}
   y[k]=a*(dt/q);x[k]+=y[k];nt+=y[k]*y[k];no+=x[k]*x[k];}
  std::swap(t,y);if(nt<1e-33*no)break;}}}}
 double r=0;
 #pragma omp parallel for reduction(+:r) if(n>20000)
 for(I k=0;k<n;k++)r+=X[0][k]*X[1][k]*(__builtin_parityll(B[k]&rot)?-1:1);
 printf("%.17g\n",r);fflush(stdout);}}
E
g++ -O3 -march=native -fopenmp cx.cpp -o cx
cat > o1.py <<'E'
import subprocess,os,sys,numpy as np
from words import phi,chi,A,gram,cross,ringNN
from scipy.optimize import minimize
n=int(sys.argv[1]);k=int(sys.argv[2]);m=int(sys.argv[3]);p=int(sys.argv[4]);nq=int(sys.argv[5])
pr=subprocess.Popen(['./cx'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=dict(os.environ,OMP_NUM_THREADS='1'))
def ev(ring,w,l,r):
    pr.stdin.write(f"{nq} {ring} {w} {p} "+' '.join(repr(float(a)) for a in list(l)+list(r))+"\n");pr.stdin.flush();return float(pr.stdout.readline())
one=[1.]*(p+1); N2=ev(1,ringNN(m),one,one)
def f(x):
    l,r=x[:p+1],x[p+1:]
    a=ev(0,gram('phi',n,n),l,l);b=ev(0,gram('chi',k,k),r,r);c=ev(0,cross(n,m,k),l,r); return N2-c*c/a/b
best=None
for x0 in ([.7]*(2*p+2),):
    s=f(np.array(x0));R=minimize(f,x0,method='BFGS',options=dict(maxiter=60,gtol=1e-4))
    print("n",n,k,"m",m,"p",p,"nq",nq,"N2 %.6g start %.4g opt %.5g"%(N2,s,R.fun),"phi",R.x[:p+1].round(3).tolist(),"chi",R.x[p+1:].round(3).tolist(),R.nfev,flush=True)
E
Y=/TOOLS/python3
for a in "1 1 4 1" "2 2 4 1" "3 3 4 1" "4 4 4 1" "1 1 4 3" "2 2 4 3" "3 3 4 3" "2 2 3 4" "3 3 3 4"; do OPENBLAS_NUM_THREADS=1 timeout 75 $Y o1.py $a 4 & done; wait

description:
Optimise time-dependent end-site rates for single trial vectors

timeout:
120000
````

### TOOL RESULT  2026-12-25T18:05:05

````
n 2 2 m 3 p 4 nq 4 N2 1631.82 start 1631 opt 1381.9 phi [-0.276, 0.399, 0.781, 1.114, 0.354] chi [-0.277, 0.4, 0.781, 1.114, 0.354] 396
n 1 1 m 4 p 1 nq 4 N2 1675.11 start 1081 opt 572.07 phi [0.802, 1.261] chi [0.802, 1.261] 225
[1]   Done                    OPENBLAS_NUM_THREADS=1 timeout 75 $Y o1.py $a 4
[8]-  Done                    OPENBLAS_NUM_THREADS=1 timeout 75 $Y o1.py $a 4
n 1 1 m 4 p 3 nq 4 N2 1675.11 start 1081 opt 570.7 phi [0.783, 0.746, 0.877, 1.264] chi [0.783, 0.746, 0.877, 1.264] 919
n 3 3 m 3 p 4 nq 4 N2 1631.82 start 1632 opt 360.93 phi [3.913, -3.646, -1.246, 2.304, 0.7] chi [3.914, -3.648, -1.246, 2.304, 0.7] 1716
[2]   Exit 124                OPENBLAS_NUM_THREADS=1 timeout 75 $Y o1.py $a 4
[5]   Done                    OPENBLAS_NUM_THREADS=1 timeout 75 $Y o1.py $a 4
[9]+  Done                    OPENBLAS_NUM_THREADS=1 timeout 75 $Y o1.py $a 4
[3]   Exit 124                OPENBLAS_NUM_THREADS=1 timeout 75 $Y o1.py $a 4
[7]+  Exit 124                OPENBLAS_NUM_THREADS=1 timeout 75 $Y o1.py $a 4
[4]-  Exit 124                OPENBLAS_NUM_THREADS=1 timeout 75 $Y o1.py $a 4
[6]+  Exit 124                OPENBLAS_NUM_THREADS=1 timeout 75 $Y o1.py $a 4
````

### TOOL CALL Bash  2026-12-25T18:05:41

````
command:
cd /WORK/w; cat > e5.py <<'E'
from wr import *; import numpy as np, sys, time
T=2*P; N=int(sys.argv[1]); rs=[float(a) for a in sys.argv[2].split(',')]; ms=[int(a) for a in sys.argv[3].split(',')]
S=[(-1,1.),(0,1.)]+[(n,r) for n in range(1,N+1) for r in rs]
sh=lambda s,j:(s[0]+3*j,s[1])
t=time.time()
al=sorted({sh(s,j) for s in S for j in (0,1,2)})
# only needed pairs: (s+j, t+j') with j,j' in {0,1},{0,2}
it=[]
for k in('phi','chi'):
    for a in S:
        for b in S:
            for (i,j) in ((0,0),(0,1),(1,1),(0,2),(2,2)): it.append(qgram(k,sh(a,i),sh(b,j)))
for m in ms: it+=[(1,ringNN(m),1.,1.)]+[qcross(a,m,b) for a in S for b in S]
evalall(T,it,big=29); print("dim",len(S),"eval",round(time.time()-t,1),flush=True)
def M(k,S,i,j): return np.array([[get(T,qgram(k,sh(a,i),sh(b,j))) for b in S] for a in S])
def wh(G,c=1e-9):
    w,U=np.linalg.eigh(G);k=w>c;return U[:,k]/np.sqrt(w[k])
for n1 in range(2,N+1):
    s=[q for q in S if q[0]<=n1]; out=[]
    for k in('phi','chi'):
        W=wh(M(k,s,0,0));
        for j in (1,2):
            g1=M(k,s,0,j);g2=M(k,s,j,j); out.append(min((np.linalg.eigvalsh(W.T@(g2-kk*(g1+g1.T)+kk*kk*M(k,s,0,0))@W)[0],kk) for kk in np.linspace(.975,1.,26)))
    fl=[]
    for m in ms:
        C=np.array([[get(T,qcross(a,m,b)) for b in s] for a in s]);sv=np.linalg.svd(wh(M('phi',s,0,0)).T@C@wh(M('chi',s,0,0)))[1];N2=get(T,(1,ringNN(m),1.,1.));fl.append("m%d %.3g/%.3g"%(m,N2-sv[0]**2,N2-(sv**2).sum()))
    print("n<=",n1,"dim",len(s),"r1^2 %.2g r2^2 %.2g | chi %.2g %.2g"%(out[0][0],out[1][0],out[2][0],out[3][0]),fl,flush=True)
E
Y=/TOOLS/python3
(timeout 100 $Y e5.py 5 0.6,0.8,1.0 4); (timeout 100 $Y e5.py 5 0.7,1.0 4)

description:
Measure one-step and two-step residuals with enriched seeds

timeout:
210000
````

### TOOL RESULT  2026-12-25T18:05:50

````
dim 17 eval 6.1
n<= 2 dim 8 r1^2 0.044 r2^2 0.058 | chi 0.044 0.058 ['m4 198/198']
n<= 3 dim 11 r1^2 0.015 r2^2 0.018 | chi 0.015 0.018 ['m4 63.1/62.2']
n<= 4 dim 14 r1^2 0.00062 r2^2 0.00051 | chi 0.00062 0.00051 ['m4 3.08/1.77']
n<= 5 dim 17 r1^2 6.2e-05 r2^2 5.8e-05 | chi 6.2e-05 5.8e-05 ['m4 1.59/0.224']
dim 12 eval 2.7
n<= 2 dim 6 r1^2 0.055 r2^2 0.08 | chi 0.055 0.08 ['m4 271/271']
n<= 3 dim 8 r1^2 0.052 r2^2 0.049 | chi 0.052 0.049 ['m4 147/146']
n<= 4 dim 10 r1^2 0.00072 r2^2 0.00058 | chi 0.00072 0.00058 ['m4 3.33/2.14']
n<= 5 dim 12 r1^2 0.00044 r2^2 0.00045 | chi 0.00044 0.00045 ['m4 2.77/1.43']
````

### TOOL CALL Bash  2026-12-25T18:06:05

````
command:
cd /WORK/w; Y=/TOOLS/python3
(time timeout 110 $Y e5.py 6 0.6,0.8,1.0 5) 2>&1 | grep -v -e user -e sys

description:
Residuals and rank-one error at five cells, seeds up to six sites

timeout:
120000
````

### TOOL CALL Bash  2026-12-25T18:06:10

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes (PC-1378)
Work files in w/. Python env: /TOOLS/python3
- KEY 1: gauge psi = i^{#up} chi makes everything real. Generator per site: up' = -down, down' = +up (rotation). Fold sites: symmetric flip rate +1.
- KEY 2: restrict cut-site trajectories to down at t=0 and T (K = Pi K, trace unchanged). N2 drops 5x. At P: m=2, N2=17.42, 2e2=0.985.
- KEY 3: closed form gamma^2 = (1/3) sum_j sin^2 th_j sin^2 th_{j+1} n_{j+1}(1-n_{j+1})/(1-n_j), n_{j-1}=(1-n_j) sin^2 th_j (martingale argument, H psi/psi). TO CHECK numerically.
- KEY 4: rank-one R=|u)(v| with u,v in spans of truncated chains (n live sites beyond the cut, end site flip rate r in {.6,.8,1}).
  eps^2 = N2 - (u|A|v)^2/|u|^2|v|^2. At P m=2, n<=4 r=1: eps^2=0.029. At 2P: m=4 gives 1.36 limit, m=5 needed.
- Criterion: A=K^m, E=A-c|u)(v|, eigenvalues |z|>||E|| solve c(v|(z-E)^{-1}|u)=1.
E

description:
Save working notes
````

### TOOL RESULT  2026-12-25T18:07:23

````
dim 20 eval 76.8
n<= 2 dim 8 r1^2 0.044 r2^2 0.058 | chi 0.044 0.058 ['m5 200/200']
n<= 3 dim 11 r1^2 0.015 r2^2 0.018 | chi 0.015 0.018 ['m5 61.8/61.8']
n<= 4 dim 14 r1^2 0.00062 r2^2 0.00051 | chi 0.00062 0.00051 ['m5 1.76/1.73']
n<= 5 dim 17 r1^2 6.2e-05 r2^2 5.8e-05 | chi 6.2e-05 5.8e-05 ['m5 0.228/0.197']
n<= 6 dim 20 r1^2 3e-05 r2^2 2.9e-05 | chi 3e-05 2.9e-05 ['m5 0.13/0.095']

real	1m17.168s
````

### TOOL RESULT  2026-12-25T18:07:23

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-25T18:09:11

````
command:
cd /WORK; cat >> notes.md <<'E'
- KEY 5: closed-form flow (martingale argument): dtheta_j/dt = -[cos th_{j-1} + sin th_j sin th_{j+1} cos th_{j+1} (1-n_{j+1})/(1-n_j)].
- Symmetries: g_j: (th_j+pi, -th_{j+1}) state unchanged. Reversor R: th -> -th. R1=R g1 fixes (pi/2,b,0). R g2 fixes (0 or pi, +-pi/2, c).
- KEY 6: at 2P use m=5, seeds n<=5 (or 6), r in {.6,.8,1}: eps^2=.228 (.13). Need |Eu| bound: Eu = K^2 rho3 + kap^3 rho2 + (kap^5-mu)u,
  rho_j=(K^j-kap^j)u, bound K^2 rho3 with Galerkin split of K^2. Then c|E'v||Eu| is small.
E
cat > w/orb.py <<'E'
import sys; sys.path[:0]=['w','scripts']
import numpy as np, tdvp
from scipy.integrate import solve_ivp
def nn(th):
    s=np.sin(th)**2 # n_{j-1}=(1-n_j)s_j
    # n1=(1-n2)s2, n2=(1-n3)s3, n3=(1-n1)s1  (1-based)
    s1,s2,s3=s; n1=s2*(1-s3*(1-s1))/(1+s1*s2*s3) if 0 else None
    M=np.array([[1,s2,0],[0,1,s3],[s1,0,1.]]); return np.linalg.solve(M,np.array([s2,s3,s1]))
def flow(t,th):
    n=nn(th);s,c=np.sin(th),np.cos(th);j1=[1,2,0];jm=[2,0,1]
    return -(c[jm]+s*s[j1]*c[j1]*(1-n[j1])/(1-n))
def gam2(th):
    n=nn(th);s=np.sin(th)**2;j1=[1,2,0]; return (s*s[j1]*n[j1]*(1-n[j1])/(1-n)).sum()/3
rng=np.random.default_rng(1)
for _ in range(3):
    th=rng.uniform(-1.3,1.3,3); x,g2,ov=tdvp.tdvp(th,20); print(np.abs(x-flow(0,th)).max(),g2,gam2(th))
th0=np.array([0.835595469969144,0,0.192329424923978])*np.pi;P=3.55322160546472
s=solve_ivp(lambda t,y:np.r_[flow(t,y[:3]),np.sqrt(gam2(y[:3]))],(0,2*P),np.r_[th0,0],rtol=1e-12,atol=1e-13,dense_output=True)
for k in range(0,17): t=2*P*k/16;y=s.sol(t);print("%.4f"%(t/P),(y[:3]/np.pi).round(9),"I %.9f g %.5f"%(y[3],np.sqrt(abs(gam2(y[:3])))))
E
/TOOLS/python3 w/orb.py

description:
Check the closed-form flow and leakage against the tangent-space code, then integrate the orbit

timeout:
120000
````

### TOOL RESULT  2026-12-25T18:09:11

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/w/orb.py", line 16, in <module>
    th=rng.uniform(-1.3,1.3,3); x,g2,ov=tdvp.tdvp(th,20); print(np.abs(x-flow(0,th)).max(),g2,gam2(th))
                                                                       ~^~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (6,) (3,)
````

### TOOL CALL Bash  2026-12-25T18:09:15

````
command:
cd /WORK; sed -i 's/np.abs(x-flow(0,th)).max()/np.abs(x[:3]-flow(0,th)).max(),abs(x[3:]).max()/' w/orb.py
/TOOLS/python3 w/orb.py

description:
Rerun the flow and leakage check

timeout:
120000
````

### TOOL RESULT  2026-12-25T18:09:17

````
3.608224830031759e-16 0.0 0.00045735660239071274 0.0004573566023906711
1.6653345369377348e-16 0.0 0.00725512803535792 0.007255128035357994
4.440892098500626e-16 0.0 0.0005039738458109492 0.0005039738458108453
0.0000 [0.83559547 0.         0.19232942] I 0.000000000 g 0.00000
0.1250 [0.69381762 0.09976012 0.10445482] I 0.020231068 g 0.08182
0.2500 [ 0.5         0.14034358 -0.        ] I 0.049532247 g 0.00000
0.3750 [ 0.30618238  0.09976012 -0.10445482] I 0.078833427 g 0.08182
0.5000 [ 0.16440453 -0.         -0.19232942] I 0.099064495 g 0.00000
0.6250 [ 0.06753247 -0.16104    -0.2943054 ] I 0.119292251 g 0.08180
0.7500 [-3.2463000e-05 -5.0015686e-01 -3.5970142e-01] I 0.148564992 g 0.00012
0.8750 [-0.06760873 -0.83911304 -0.29424064] I 0.177887811 g 0.08179
1.0000 [-0.16450234 -1.00008258 -0.19227639] I 0.198095231 g 0.00007
1.1250 [-0.3063128  -1.09980574 -0.10442087] I 0.218353944 g 0.08186
1.2500 [-5.0015027e-01 -1.1403322e+00  5.1535000e-05] I 0.247649231 g 0.00009
1.3750 [-0.69393778 -1.09969308  0.10448734] I 0.276954573 g 0.08176
1.5000 [-0.83567888 -0.99989656  0.19237756] I 0.297151227 g 0.00008
1.6250 [-0.93252869 -0.83878377  0.29435944] I 0.317407954 g 0.08182
1.7500 [-1.00008715 -0.49952827  0.3596815 ] I 0.346643548 g 0.00032
1.8750 [-1.06768206 -0.16075296  0.29415748] I 0.376006526 g 0.08178
2.0000 [-1.16460097e+00  1.49559000e-04  1.92203699e-01] I 0.396196868 g 0.00012
````

## ASSISTANT  2026-12-25T18:10:23

The closed forms for the flow and the leakage match the tangent-space code to 1e-15. I also have a rigorous dominance criterion. Next I'm evaluating it at the doubled period.

### TOOL CALL Bash  2026-12-25T18:10:42

````
command:
cd /WORK; cat >> notes.md <<'E'
- Flow and gamma closed forms verified vs tangent space (1e-15). Orbit: p0=(pi/2,b,0) in Fix(R1), flows in time q=P/2 to (0,-pi/2,c) in Fix(R g2). So P=2q. x0 = R1 x(tau) with th2(tau)=0.
  b/pi=0.14034358. Integral of gamma over [p0,p1] = 0.0990645.
- Lemma B: z eigenvalue of A, |z|>eps <=> z - mu - c e1/z - c(E'v|(z-E)^-1 Eu)/z = 0, mu=c(v|u), e1=(v|E|u). Rouche at |z|=rho0 gives one simple eigenvalue if rho0+eta(rho0)<|mu|.
- (K^5-kap^5)u = K^3 rho2 + kap^2 rho3. K^3 rho2 bounded by Galerkin split of K^3 (S_3 ~1.2).
E
cd w; cat > e6.py <<'E'
from wr import *; import numpy as np, sys, time, scipy.linalg as sl
def run(T,m,S,refined,show=True,Kp=None):
    t0=time.time(); sh=lambda s,j:(s[0]+3*j,s[1]); d=len(S); one=(1.,1.)
    it=[(1,ringNN(m))+one]; mm=[m]+([m-2] if refined else [])
    js=(0,2,3) if refined else (0,)
    for k in('phi','chi'): it+=[qgram(k,sh(a,i),sh(b,j)) for a in S for b in S for i in js for j in js]
    def qov(s,t): # (chi_s|phi_t) no fold
        a,b=chi(s[0]),phi(t[0]); 
        w=(('' if a is None else a[::-1])+'0'+('' if b is None else b)) if a is not None and b is not None else ((a or '')[::-1]+(b or ''))
        if (s[0]<0 and t[0]<=0) or (t[0]<0 and s[0]<=0): return (0,'-',1.,1.)
        return (0,w,ends(s),ends(t))
    for a in S:
        for b in S:
            it+=[qcross(a,i,b) for i in mm]+[qov(a,sh(b,m)),qov(a,b)]
            if refined: it+=[qov(a,sh(b,j)) for j in (2,)]+[qov(sh(a,2),b)]
    if refined: it.append((1,ringNN(m-2))+one)
    evalall(T,it,big=29); t1=time.time()
    M=lambda f:np.array([[get(T,f(a,b)) for b in S] for a in S])
    G=[M(lambda a,b:qgram(k,a,b)) for k in('phi','chi')]
    O=M(qov); OA=M(lambda a,b:qov(a,sh(b,m))); C=M(lambda a,b:qcross(a,m,b)); N2=get(T,it[0])
    def nrm(M_,x): return np.sqrt(max(x@M_@x,0))
    if refined:
        GG=[{(i,j):M(lambda a,b:qgram(k,sh(a,i),sh(b,j))) for i in js for j in js} for k in('phi','chi')]
        def pick(k,kap):
            g=GG[k];q=lambda j:g[j,j]-kap**j*(g[0,j]+g[0,j].T)+kap**(2*j)*g[0,0]
            w,U=sl.eigh(q(3)+q(2),g[0,0]); x=U[:,0]; return x,nrm(q(2),x),nrm(q(3),x)
        best=min(((pick(0,kk)[1]+pick(0,kk)[2],kk) for kk in np.linspace(.98,1.,21))); kap=best[1] if Kp is None else Kp
        a,r2,r3=pick(0,kap);b,s2,s3=pick(1,kap)
    else:
        L0=np.linalg.cholesky(G[0]);L1=np.linalg.cholesky(G[1]);MM=np.linalg.solve(L1,np.linalg.solve(L0,C).T).T
        U,s,Vt=np.linalg.svd(MM);a=np.linalg.solve(L0.T,U[:,0]);b=np.linalg.solve(L1.T,Vt[0])
    a/=nrm(G[0],a);b/=nrm(G[1],b)
    if b@O@a<0:b=-b
    c=a@C@b; eps=np.sqrt(N2-c*c); mu=c*(b@O@a); e1=b@OA@a-c*(b@O@a)**2
    Ea=Eb=eps
    if refined:
        C3=M(lambda x,y:qcross(x,m-2,y)); N3=get(T,it[-1])
        X=np.linalg.solve(G[0],C3); Mg=np.linalg.solve(G[1],X.T).T  # K^3 ~ Phi Mg Chi^T
        eS=np.sqrt(N3-np.trace(Mg@G[1]@Mg.T@G[0]))
        # K^3 rho2: Chi^T rho2
        x=(M(lambda s,t:qov(s,sh(t,2)))-kap**2*O)@a; pr=nrm(G[0],Mg@x)
        y=(M(lambda s,t:qov(sh(s,2),t)).T-kap**2*O.T)@b; pl=nrm(G[1],Mg.T@y)
        Ea=eS*r2+pr+kap**2*r3+abs(kap**m-mu); Eb=eS*s2+pl+kap**2*s3+abs(kap**m-mu)
        if show: print("kap",kap,"r2 r3",r2,r3,s2,s3,"S3",eS,"proj",pr,pl,"kap^m-mu",kap**m-mu)
    eta=lambda r:abs(c)*(abs(e1)/r+min(Ea,eps)*min(Eb,eps)/(r*(r-eps)))
    rr=np.linspace(eps+1e-3,1,2000); marg=max((abs(mu)-r-eta(r),r) for r in rr); 
    good=[r for r in rr if abs(mu)-r-eta(r)>0]; low=abs(mu)-eta(max(good)) if good else float('nan')
    print("T %.3f m %d dim %d N2 %.6f c %.5f eps^2 %.4g mu %.8f e1 %.2e a %.4g b %.4g |coef| %.1f %.1f margin %.3f at %.3f lam>= %.5f f<= %.5f  t=%.0f"%(T,m,d,N2,c,eps**2,mu,e1,Ea,Eb,abs(a).sum(),abs(b).sum(),marg[0],marg[1],low,-2/3/m*np.log(low),t1-t0),flush=True)
def seeds(N,rs,full=True): return [(-1,1.),(0,1.)]+[(n,r) for n in range(1,N+1) for r in rs]
if __name__=="__main__":
    run(P,3,seeds(3,[1.]),False); run(P,3,seeds(4,[1.]),False); run(P,2,seeds(4,[.7,1.]),False)
    run(2*P,5,seeds(5,[.6,.8,1.]),True)
E
timeout 115 /TOOLS/python3 e6.py

description:
Evaluate the dominance criterion at both periods

timeout:
120000
````

### TOOL RESULT  2026-12-25T18:12:37

````
Exit code 124
T 3.553 m 3 dim 5 N2 17.519208 c 4.14599 eps^2 0.33 mu 1.01177814 e1 -4.39e-03 a 0.5744 b 0.5744 |coef| 0.8 0.8 margin -3.221 at 1.000 lam>= nan f<= nan  t=0
T 3.553 m 3 dim 6 N2 17.519208 c 4.18544 eps^2 0.001278 mu 0.98701811 e1 -3.64e-04 a 0.03575 b 0.03575 |coef| 0.8 0.8 margin 0.632 at 0.241 lam>= 0.97968 f<= 0.00456  t=0
T 3.553 m 2 dim 10 N2 17.419342 c 4.17024 eps^2 0.02841 mu 0.99893659 e1 -2.08e-03 a 0.1686 b 0.1686 |coef| 0.9 0.9 margin -0.031 at 0.714 lam>= nan f<= nan  t=0
````

## ASSISTANT  2026-12-25T18:12:41

P is essentially settled: m = 3 cells, rings of at most 18 sites, giving f_P ≤ 0.0046 against 0.0393 in floating point. The heavier evaluation at 2P now runs in the background.

### TOOL CALL Bash  2026-12-25T18:12:43

````
command:
cd /WORK/w; sed -i 's/^    run(P,3,seeds(3.*$/    N=int(sys.argv[1]);rs=[float(x) for x in sys.argv[2].split(",")]/; s/^    run(2\*P,5,seeds(5.*$/    run(2*P,5,seeds(N,rs),True)/' e6.py; tail -3 e6.py; timeout 1500 /TOOLS/python3 e6.py 5 0.6,0.8,1.0 > e6_a.log 2>&1; cat e6_a.log

description:
Evaluate the criterion at the doubled period in the background

run_in_background:
True
````

### TOOL RESULT  2026-12-25T18:12:43

````
Command running in background with ID: bucjvjs1p. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-25T18:12:55

````
command:
cd /WORK; echo "- P DONE in float: run(P,3,seeds n<=4 r=1): eps^2=.00128, lam>=.9797, f_P<=.00456 (max ring 18). 2P: w/e6.py, m=5 refined." >> notes.md
cat > w/orbmp.py <<'E'
import mpmath as mp, time
mp.mp.dps=40
def coeffs(th0,N,f=mp.mpf):
    # Taylor coefficients of flow; order N
    a=[[x] for x in th0]; s=[[mp.sin(x)] for x in th0]; c=[[mp.cos(x)] for x in th0]
    conv=lambda x,y,k: mp.fsum(x[i]*y[k-i] for i in range(k+1))
    S=[[] for _ in range(3)];M=[[] for _ in range(3)];R=[[] for _ in range(3)];P2=[[] for _ in range(3)];Q=[[] for _ in range(3)]
    for k in range(N):
        for j in range(3): S[j].append(conv(s[j],s[j],k))
        for j in range(3): # m_j = 1 - S_{j+1} + S_{j+1} S_{j+2}
            M[j].append((1 if k==0 else 0)-S[(j+1)%3][k]+conv(S[(j+1)%3],S[(j+2)%3],k))
        for j in range(3): # R_j = m_{j+1}/m_j
            R[j].append((M[(j+1)%3][k]-mp.fsum(M[j][i]*R[j][k-i] for i in range(1,k+1)))/M[j][0])
            P2[j].append(conv(s[(j+1)%3],c[(j+1)%3],k))
        for j in range(3): Q[j].append(conv(s[j],P2[j],k))
        for j in range(3):
            v=-(c[(j+2)%3][k]+conv(Q[j],R[j],k)); a[j].append(v/(k+1))
        for j in range(3):
            s[j].append(mp.fsum(i*a[j][i]*c[j][k+1-i] for i in range(1,k+2))/(k+1))
            c[j].append(-mp.fsum(i*a[j][i]*s[j][k+1-i] for i in range(1,k+2))/(k+1))
    return a
def flow(x,t,n=16,N=30):
    h=t/n
    for _ in range(n):
        a=coeffs(x,N); x=[mp.polyval(q[::-1],h) for q in a]
    return x
if __name__=="__main__":
    t0=time.time(); b=mp.mpf('0.14034358')*mp.pi; q=mp.mpf('1.7766108027'); z=mp.mpf(0)
    F=lambda b,q:flow([mp.pi/2,b,z],q)
    print([mp.nstr(v/mp.pi,12) for v in F(b,q)],time.time()-t0)
    tg=[mp.mpf(0),-mp.pi/2]
    for it in range(6):
        x=F(b,q);d=mp.mpf(10)**-15;xb=F(b+d,q);a1=coeffs(x,2);e=[x[0]-tg[0],x[1]-tg[1]]
        J=mp.matrix([[(xb[0]-x[0])/d,a1[0][1]],[(xb[1]-x[1])/d,a1[1][1]]]);dl=mp.lu_solve(J,mp.matrix(e));b-=dl[0];q-=dl[1];print(it,mp.nstr(mp.norm(dl),5),mp.nstr(mp.det(J),5))
        if mp.norm(dl)<1e-36:break
    print("b/pi",b/mp.pi,"\nb",b,"\nq",q,"\nP",2*q, "c/pi",F(b,q)[2]/mp.pi)
    tau=q/2
    for it in range(8):
        x=F(b,tau);v=coeffs(x,2)[1][1];tau-=x[1]/v
    print("tau",tau,"tau-q/2",mp.nstr(tau-q/2,5)); x=F(b,tau);print("x0/pi",(mp.pi-x[0])/mp.pi,-x[2]/mp.pi, "tan+sin",mp.nstr(mp.tan(mp.pi-x[0])+mp.sin(-x[2]),5),mp.nstr(mp.sin(mp.pi-x[0])+mp.sin(-x[2])*mp.cos(mp.pi-x[0]),5),time.time()-t0)
    for n,N in ((16,30),(24,34)): print(n,mp.nstr(flow([mp.pi/2,b,z],q,n,N)[0],5))
E
timeout 110 /TOOLS/python3 w/orbmp.py

description:
High-precision shooting for the symmetric periodic orbit

timeout:
120000
````

### TOOL RESULT  2026-12-25T18:12:55

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/w/orbmp.py", line 1, in <module>
    import mpmath as mp, time
ModuleNotFoundError: No module named 'mpmath'
````

### TOOL CALL Bash  2026-12-25T18:12:59

````
command:
cd /WORK; Y=/TOOLS/python3; $Y --version; for p in $Y python3 /usr/bin/python3 $(which -a python3 python); do echo "$p: $($p -I -c 'import sys;o=[]
for m in ("numpy","scipy","sympy","mpmath","gmpy2","flint"):
    try: o.append(m+__import__(m).__version__)
    except Exception as e: o.append("no "+m)
print(o)' 2>&1)"; done

description:
Check which Python installs have which packages
````

### TOOL RESULT  2026-12-25T18:13:00

````
Python 3.12.9
/TOOLS/python3: ['numpy2.5.5', 'scipy1.18.1', 'no sympy', 'no mpmath', 'no gmpy2', 'no flint']
python3: ['numpy2.3.4', 'scipy1.16.3', 'sympy1.14.0', 'mpmath1.4.1', 'gmpy22.3.1', 'no flint']
/usr/bin/python3: ['no numpy', 'no scipy', 'no sympy', 'no mpmath', 'no gmpy2', 'no flint']
/PYTHON/bin/python3: ['numpy2.3.4', 'scipy1.16.3', 'sympy1.14.0', 'mpmath1.4.1', 'gmpy22.3.1', 'no flint']
/usr/bin/python3: ['no numpy', 'no scipy', 'no sympy', 'no mpmath', 'no gmpy2', 'no flint']
/bin/python3: ['no numpy', 'no scipy', 'no sympy', 'no mpmath', 'no gmpy2', 'no flint']
/PYTHON/bin/python: ['numpy2.3.4', 'scipy1.16.3', 'sympy1.14.0', 'mpmath1.4.1', 'gmpy22.3.1', 'no flint']
````

### TOOL CALL Bash  2026-12-25T18:13:05

````
command:
cd /WORK; echo "- Use /PYTHON/bin/python3 (numpy2.3.4 scipy1.16.3 mpmath), other-env lacks mpmath." >> notes.md; timeout 110 python3 w/orbmp.py; cat w/e6_a.log

description:
Rerun the high-precision shooting

timeout:
120000
````

### TOOL RESULT  2026-12-25T18:13:11

````
['-3.24642997504e-5', '-0.500156860087', '-0.359701421701'] 0.26537466049194336
0 0.00017622 1.43
1 4.1751e-8 1.4306
2 2.2854e-15 1.4306
3 8.5852e-30 1.4306
4 3.21e-41 1.4306
b/pi 0.1403195600830997235306025117241470475678 
b 0.4408268991120176886711369225310823137844 
q 1.776451558268494033415836515872310252905 
P 3.552903116536988066831673031744620505811 c/pi -0.3596804399169002778509598297618750989272
tau 0.8882257791342470186430628698943425342771 tau-q/2 1.9351e-18
x0/pi 0.835559394053463618193423740427075117408 0.1923070610080600836007998490080874337615 tan+sin 5.4326e-18 -4.7236e-18 5.540752649307251
16 -2.8699e-42
24 -1.016e-18
````

### TOOL CALL Bash  2026-12-25T18:13:31

````
command:
cd /WORK; cat >> notes.md <<'E'
- !! brief's orbit (P=3.5532216) is NOT closed (its quarter-map condition holds on a 1-parameter family). True: b/pi=0.14031956008309972353, q=1.776451558268494033, P=3.552903116536988,
  x0/pi=(0.835559394053463618, 0, 0.192307061008060084). There s3c1=-s1 (mirror antisymmetry), so chi-Gram = phi-Gram, cross symmetric, v has same coefs as u.
E
ps -o pid,ppid,etime,cmd -u $USER | grep -E "e6.py|\./cw" | grep -v grep | head -5
pkill -P $(pgrep -f "e6.py 5 0.6" | head -1) ; pgrep -af "e6.py 5" ; cat w/e6_a.log
cat > w/check_x0.py <<'E'
import sys; sys.path.insert(0,'w'); from orbmp import *
b=mp.mpf('0.4408268991120176886711369225310823137844');q=mp.mpf('1.776451558268494033415836515872310252905')
F=lambda b,q,n=24:flow([mp.pi/2,b,mp.mpf(0)],q,n,34)
for it in range(3):
    x=F(b,q);d=mp.mpf(10)**-15;xb=F(b+d,q);a1=coeffs(x,2);e=[x[0],x[1]+mp.pi/2]
    J=mp.matrix([[(xb[0]-x[0])/d,a1[0][1]],[(xb[1]-x[1])/d,a1[1][1]]]);dl=mp.lu_solve(J,mp.matrix(e));b-=dl[0];q-=dl[1];print(it,mp.nstr(mp.norm(dl),5))
print("b",b,"q",q)
x=F(b,q/2,12);t1=mp.pi-x[0];t3=-x[2];print("th2 at q/2",mp.nstr(x[1],5),"t1",t1,"t3",t3,"asym",mp.nstr(mp.sin(t1)+mp.sin(t3)*mp.cos(t1),5)); print("float",float(t1/mp.pi),float(t3/mp.pi),float(2*q))
E
python3 w/check_x0.py

description:
Stop my outdated background job and refine the orbit constants
````

### TOOL RESULT  2026-12-25T18:13:34

````
[a process line showing the harness shell wrapper was removed]
1993682 1993678       00:48 timeout 1500 /TOOLS/python3 e6.py 5 0.6,0.8,1.0
1993683 1993682       00:48 /TOOLS/python3 e6.py 5 0.6,0.8,1.0
1993687 1993683       00:48 ./cw
1993689 1993683       00:48 ./cw
0 1.9951e-18
1 4.4345e-34
2 1.0578e-40
b 0.4408268991120176866978621894355166803394 q 1.776451558268494033121531133199386481403
th2 at q/2 2.8127e-26 t1 2.624987253996300470101950760132048977452 t3 0.6041504500963657348766210286190496968564 asym -2.3734e-26
float 0.8355593940534636 0.19230706100806008 3.552903116536988
````

### TOOL CALL Bash  2026-12-25T18:14:01

````
command:
cd /WORK/w; sed -e 's/^double t1=.*$/double t1=2.624987253996300470101950760132048977452,t3=0.6041504500963657348766210286190496968564;/' cw.cpp > cz.cpp; grep -c 2.62498725 cz.cpp; g++ -O3 -march=native -fopenmp cz.cpp -o cz
cat > s6.py <<'E'
import subprocess,os,json,threading,sys,time
import numpy as np, scipy.linalg as sl
P=3.552903116536988
phi=lambda n:''.join('120'[k%3] for k in range(n)); chi=lambda n:''.join('210'[k%3] for k in range(n)); A=lambda m:'12'+'012'*(m-1)
DB='valz.json'; db=json.load(open(DB)) if os.path.exists(DB) else {}
key=lambda T,q:f"{T:.12f} {q[0]} {q[1]} {q[2]:.6f} {q[3]:.6f}"
def evalall(T,items,nproc=30,big=29):
    todo=sorted({q for q in items if key(T,q) not in db and q[1]!='-'},key=lambda q:-len(q[1]))
    B=[q for q in todo if len(q[1])>=big];S=[q for q in todo if len(q[1])<big]
    line=lambda q:f"{T!r} {q[0]} {q[1]} {q[2]!r} {q[3]!r}\n"; outs=[];lock=threading.Lock();it=iter(S)
    def go():
        p=subprocess.Popen(['./cz'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=dict(os.environ,OMP_NUM_THREADS='1'))
        while True:
            with lock:q=next(it,None)
            if q is None:break
            p.stdin.write(line(q));p.stdin.flush();outs.append((q,p.stdout.readline()))
        p.stdin.close();p.wait()
    th=[threading.Thread(target=go) for _ in range(min(nproc,len(S)))];[t.start() for t in th];[t.join() for t in th]
    for q in B:
        o=subprocess.run(['./cz'],input=line(q),capture_output=True,text=True,env=dict(os.environ,OMP_NUM_THREADS=str(nproc))).stdout; outs.append((q,o))
    for q,l in outs: db[key(T,q)]=float(l.split()[-1])
    if outs: json.dump(db,open(DB,'w'))
def get(T,q): return 1.0 if q[1]=='-' else db[key(T,q)]
one=(1.,1.)
# seeds: (n,r), n>=0 live sites beyond a live fold site; (-1,1): fold site frozen
def join(a,mid,b):   # a: left n, b: right word n ; words given as strings or None
    return mid
def W(ls,midl,midr,core,rs,lf,rf):
    pass
e=lambda s:s[1] if s[0]>=0 else 1.
def qG(s,t):
    if (t[0],t[1])<(s[0],s[1]): s,t=t,s
    if s[0]<0: w=phi(t[0]) if t[0]>=0 else ''   # frozen fold site
    else: w=phi(s[0])[::-1]+'F'+phi(t[0])
    return (0,w or '-',e(s) if s[0]>=0 else 1.,e(t)) if w else (0,'-',1.,1.)
def qO(s,t): # (chi_s|phi_t)
    if s[0]<0 and t[0]<0: return (0,'-',1.,1.)
    if s[0]<0: w=phi(t[0])
    elif t[0]<0: w=chi(s[0])[::-1]
    else: w=chi(s[0])[::-1]+'0'+phi(t[0])
    return (0,w,e(s) if s[0]>=0 and t[0]>=0 or t[0]<0 else 1.,e(t) if t[0]>=0 else 1.) if w else (0,'-',1.,1.)
def qC(s,m,t): # (phi_s|K^m|chi_t), symmetric under exchange
    if (t[0],t[1])<(s[0],s[1]): s,t=t,s
    w=(phi(s[0])[::-1]+'F' if s[0]>=0 else '')+A(m)+('F'+chi(t[0]) if t[0]>=0 else '')
    return (0,w,e(s),e(t))
ring=lambda m:(1,'F'+A(m)+'F'+A(m)[::-1])+one
sh=lambda s,j:(s[0]+3*j,s[1])
def words(m,S,refined):
    it=[ring(m)]+[qC(a,m,b) for a in S for b in S]+[qO(a,sh(b,j)) for a in S for b in S for j in ((0,2,m) if refined else (0,m))]
    js=(0,2,3) if refined else (0,)
    it+=[qG(sh(a,i),sh(b,j)) for a in S for b in S for i in js for j in js]
    if refined: it+=[ring(m-2)]+[qC(a,m-2,b) for a in S for b in S]
    return it
def crit(T,m,S,refined,show=True):
    M=lambda f:np.array([[get(T,f(a,b)) for b in S] for a in S]); nrm=lambda M_,x:np.sqrt(max(x@M_@x,0))
    G=M(qG);O=M(qO);OA=M(lambda a,b:qO(a,sh(b,m)));C=M(lambda a,b:qC(a,m,b));N2=get(T,ring(m))
    if refined:
        js=(0,2,3);g={(i,j):M(lambda a,b:qG(sh(a,i),sh(b,j))) for i in js for j in js}
        q=lambda j,k:g[j,j]-k**j*(g[0,j]+g[0,j].T)+k**(2*j)*g[0,0]
        best=None
        for kap in np.linspace(.985,.997,13):
            w,U=sl.eigh(q(3,kap)+1.5*q(2,kap),g[0,0]);x=U[:,0]
            if best is None or w[0]<best[0]:best=(w[0],kap,x)
        kap,a=best[1:]
    else:
        L=np.linalg.cholesky(G);MM=np.linalg.solve(L,np.linalg.solve(L,C).T);MM=(MM+MM.T)/2;w,U=np.linalg.eigh(MM);a=np.linalg.solve(L.T,U[:,np.argmax(abs(w))])
    a=a/nrm(G,a);sg=1. if a@O@a>0 else -1.
    c=a@C@a;mu=c*(a@O@a);e1=a@OA@a-c*(a@O@a)**2;eps=np.sqrt(N2-c*c);Ea=eps;info=''
    if refined:
        C3=M(lambda x,y:qC(x,m-2,y));N3=get(T,ring(m-2));Mg=np.linalg.solve(G,np.linalg.solve(G,C3).T).T
        eS=np.sqrt(N3-np.trace(Mg@G@Mg.T@G));x=(M(lambda s,t:qO(s,sh(t,2)))-kap**2*O)@a;pr=nrm(G,Mg@x);r2=nrm(q(2,kap),a);r3=nrm(q(3,kap),a)
        Ea=eS*r2+pr+kap**2*r3+abs(kap**m-mu);info="kap %.4f r2 %.4g r3 %.4g S3 %.3g proj %.3g kap^m-mu %.2g"%(kap,r2,r3,eS,pr,kap**m-mu)
    a0=min(Ea,eps);eta=lambda r:abs(c)*(abs(e1)/r+a0*a0/(r*(r-eps)))
    good=[r for r in np.linspace(eps+1e-3,1,4000) if abs(mu)-r-eta(r)>0];low=abs(mu)-eta(max(good)) if good else float('nan')
    marg=max((abs(mu)-r-eta(r),r) for r in np.linspace(eps+1e-3,1,4000)) if eps<.99 else (np.nan,)*2
    if show:print("T %.3f m %d dim %d N2 %.6f c %.4f eps^2 %.4g mu %.7f e1 %.1e a %.4g |coef| %.1f mineig %.1e margin %.3f at %.3f lam>= %.5f f<= %.5f"%(T,m,len(S),N2,c,eps**2,mu,e1,Ea,abs(a).sum(),np.linalg.eigvalsh(G)[0],marg[0],marg[1],low,-2/3/m*np.log(low)),info,flush=True)
    return marg[0]
seeds=lambda N,rs:[(-1,1.),(0,1.)]+[(n,r) for n in range(1,N+1) for r in rs]
if __name__=="__main__":
    t=time.time()
    for m,N in ((3,4),(3,5)): S=seeds(N,[1.]);evalall(P,words(m,S,False));crit(P,m,S,False)
    N=int(sys.argv[1]);rs=[float(x) for x in sys.argv[2].split(',')];m=int(sys.argv[3]);S=seeds(N,rs);evalall(2*P,words(m,S,True));print(round(time.time()-t));crit(2*P,m,S,True)
E
timeout 1500 python3 s6.py 3 0.6,1.0 4; (timeout 900 python3 s6.py 5 0.6,0.8,1.0 5 > s6_a.log 2>&1 &) ; sleep 100; cat s6_a.log

description:
Rewrite the criterion with correct orbit data and the mirror symmetry

timeout:
240000
````

### TOOL RESULT  2026-12-25T18:15:50

````
1
T 3.553 m 3 dim 6 N2 17.512646 c 4.1847 eps^2 0.001276 mu 0.9870440 e1 -3.6e-04 a 0.03572 |coef| 0.8 mineig 1.3e-02 margin 0.632 at 0.241 lam>= 0.97972 f<= 0.00455 
T 3.553 m 3 dim 7 N2 17.512646 c 4.1848 eps^2 0.0002815 mu 0.9861291 e1 -1.5e-04 a 0.01678 |coef| 0.7 mineig 1.9e-04 margin 0.774 at 0.143 lam>= 0.98426 f<= 0.00353 
9
T 7.106 m 4 dim 8 N2 1676.223907 c 38.4512 eps^2 197.7 mu 0.8913792 e1 1.1e-03 a 4.922 |coef| 0.3 mineig 9.2e-01 margin nan at nan lam>= 29240.19312 f<= -1.71388 kap 0.9850 r2 0.2446 r3 0.2372 S3 18.4 proj 0.149 kap^m-mu 0.05
T 3.553 m 3 dim 6 N2 17.512646 c 4.1847 eps^2 0.001276 mu 0.9870440 e1 -3.6e-04 a 0.03572 |coef| 0.8 mineig 1.3e-02 margin 0.632 at 0.241 lam>= 0.97972 f<= 0.00455 
T 3.553 m 3 dim 7 N2 17.512646 c 4.1848 eps^2 0.0002815 mu 0.9861291 e1 -1.5e-04 a 0.01678 |coef| 0.7 mineig 1.9e-04 margin 0.774 at 0.143 lam>= 0.98426 f<= 0.00353 
97
T 7.106 m 5 dim 17 N2 1611.093643 c 40.1350 eps^2 0.2781 mu 0.9641622 e1 -1.3e-04 a 0.02274 |coef| 0.8 mineig 1.9e-03 margin 0.087 at 0.720 lam>= 0.89511 f<= 0.01477 kap 0.9920 r2 0.007613 r3 0.007626 S3 1.43 proj 0.000857 kap^m-mu -0.0035
````

## ASSISTANT  2026-12-25T18:15:58

The doubled period passes too: f_2P ≤ 0.0148 against 0.157 in floating point. Now I'm trimming the trial space so the standalone checker can certify it on one core.

### TOOL CALL Bash  2026-12-25T18:16:04

````
command:
cd /WORK; cat >> notes.md <<'E'
- 2P PASSES (float, correct orbit): w/s6.py, m=5, seeds n<=5 r in {.6,.8,1} (17): eps^2=.278, a=|Eu|<=.0228, margin .087 at rho=.72, lam>=.895, f_2P<=.0148 (<.157). P: m=3, seeds n<=4 r=1: lam>=.9797.
- Next: trim seeds for one-core verify.py, rigorous error bounds, interval orbit, proof.
E
cd w; cat > trim.py <<'E'
from s6 import *
import math
T=2*P;m=5;S=seeds(5,[.6,.8,1.])
fib=lambda L:((1+5**.5)/2)**(L+2)/5**.5
def need(S):
    it=[ring(5),ring(3)]
    for a in S:
        for b in S:
            it+=[qC(a,5,b),qC(a,3,b)]+[qO(a,sh(b,j)) for j in (0,2,5)]+[qG(sh(a,i),sh(b,j)) for i,j in((0,0),(0,2),(0,3),(2,2),(3,3))]
    return {q for q in it if q[1]!='-'}
cost=lambda S:sum(fib(len(q[1]))*len(q[1])**2 for q in need(S))
def best(S):
    return crit(T,m,S,True,False)
u=fib(29)*29**2
print("full",best(S),cost(S)/u)
while len(S)>6:
    c=[]
    for s in S:
        R=[x for x in S if x!=s]
        try:g=best(R)
        except Exception:continue
        c.append((g if g==g else -9,s,R))
    g,s,S=max(c,key=lambda q:q[0]);print("drop",s,"dim",len(S),"margin %.3f cost %.1f"%(g,cost(S)/u),flush=True)
    if g<-.3:break
print(S)
E
timeout 100 python3 trim.py

description:
Backward elimination of trial seeds with a cost model
````

### TOOL RESULT  2026-12-25T18:16:05

````
full 0.08705631290069868 39.15135546671375
drop (1, 1.0) dim 16 margin 0.083 cost 38.3
drop (3, 0.6) dim 15 margin 0.069 cost 34.8
drop (3, 1.0) dim 14 margin 0.061 cost 31.7
drop (1, 0.8) dim 13 margin 0.026 cost 30.9
drop (1, 0.6) dim 12 margin 0.015 cost 30.2
drop (4, 0.6) dim 11 margin -0.006 cost 24.9
drop (-1, 1.0) dim 10 margin -0.032 cost 24.7
drop (4, 1.0) dim 9 margin -0.169 cost 20.0
drop (2, 0.6) dim 8 margin -0.309 cost 18.9
[(0, 1.0), (2, 0.8), (2, 1.0), (3, 0.8), (4, 0.8), (5, 0.6), (5, 0.8), (5, 1.0)]
````

### TOOL CALL Bash  2026-12-25T18:16:22

````
command:
cd /WORK/w; cat > crit2.py <<'E'
from s6 import *
def crit2(T,m,S,ws=(0,.0003,.001,.002,.004,.008),kaps=np.linspace(.989,.995,13),show=False):
    M=lambda f:np.array([[get(T,f(a,b)) for b in S] for a in S]); nrm=lambda M_,x:np.sqrt(max(x@M_@x,0))
    G=M(qG);O=M(qO);O2=M(lambda s,t:qO(s,sh(t,2)));OA=M(lambda a,b:qO(a,sh(b,m)));C=M(lambda a,b:qC(a,m,b));N2=get(T,ring(m))
    g={j:(M(lambda a,b:qG(sh(a,j),sh(b,j))),(lambda X:X+X.T)(M(lambda a,b:qG(a,sh(b,j))))) for j in (2,3)}
    q=lambda j,k:g[j][0]-k**j*g[j][1]+k**(2*j)*G
    C3=M(lambda x,y:qC(x,m-2,y));N3=get(T,ring(m-2));Mg=np.linalg.solve(G,np.linalg.solve(G,C3).T).T
    eS=np.sqrt(N3-np.trace(Mg@G@Mg.T@G)); best=None
    for w in ws:
      for kap in kaps:
        l,U=sl.eigh(q(3,kap)+eS*q(2,kap)-w*C/40,G);a=U[:,0];a=a/nrm(G,a)
        c=a@C@a;ov=a@O@a;mu=c*ov;e1=a@OA@a-c*ov**2;eps=np.sqrt(N2-c*c)
        x=(O2-kap**2*O)@a;pr=nrm(G,Mg@x);r2=nrm(q(2,kap),a);r3=nrm(q(3,kap),a);Ea=eS*r2+pr+kap**2*r3+abs(kap**m-mu)
        if eps>.95: continue
        r=np.linspace(eps+1e-2,.95,300);et=abs(c)*(abs(e1)/r+Ea**2/(r*(r-eps)));mg=(abs(mu)-r-et).max();i=(abs(mu)-r-et).argmax()
        if best is None or mg>best[0]: best=(mg,r[i],w,kap,eps**2,Ea,eS,mu,c,a)
    if show:print("margin %.4f rho %.3f w %.4g kap %.4f eps2 %.4f a %.4f S3 %.3f mu %.6f c %.4f"%best[:9])
    return best
if __name__=="__main__":
    T=2*P;S=seeds(5,[.6,.8,1.]);crit2(T,5,S,show=True)
    S=[s for s in S if s not in ((1,1.),(3,.6),(3,1.),(1,.8))];crit2(T,5,S,show=True);S.remove((1,.6));crit2(T,5,S,show=True);S.remove((4,.6));crit2(T,5,S,show=True)
E
python3 crit2.py
cat > tm.py <<'E'
import sys,time; sys.path.insert(0,'.')
import ch
ch.th[:]=[2.624987253996300470,0,0.60415045009610]
for w in (24,27):
    t=time.time();
    import numpy as np
    word=[]
    G,x,D=None,None,None
    t=time.time();G,x,D=ch.system(( -(w+1)//6,(w+1)//6) ,False);print(len(x),G.nnz,"build",time.time()-t)
    t=time.time();
    for _ in range(20):y=G@x
    print("matvec",(time.time()-t)/20)
E
OMP_NUM_THREADS=1 python3 tm.py

description:
Optimise trial vector weights and time single-core matvecs
````

### TOOL RESULT  2026-12-25T18:16:23

````
margin 0.0904 rho 0.718 w 0.008 kap 0.9915 eps2 0.2796 a 0.0225 S3 1.426 mu 0.962153 c 40.1349
margin 0.0273 rho 0.767 w 0.008 kap 0.9915 eps2 0.3118 a 0.0255 S3 1.572 mu 0.962743 c 40.1345
margin 0.0161 rho 0.777 w 0.008 kap 0.9915 eps2 0.3183 a 0.0260 S3 1.628 mu 0.962273 c 40.1345
margin -0.0057 rho 0.793 w 0.008 kap 0.9915 eps2 0.3296 a 0.0271 S3 1.654 mu 0.962583 c 40.1343
317811 4664836 build 0.20566678047180176
matvec 0.0023070931434631347
317811 4664836 build 0.16249561309814453
matvec 0.002385365962982178
````

### TOOL CALL Bash  2026-12-25T18:16:42

````
command:
cd /WORK/w; cat > tr.py <<'E'
from crit2 import *
import trim_need as tn
T=2*P
for rs in sys.argv[1:]:
    t=time.time();S=seeds(5,[float(x) for x in rs.split(',')]);evalall(T,sorted(tn.need(S)));print(rs,"cost %.1f"%tn.cost(S),"t",round(time.time()-t),end=' ');crit2(T,5,S,show=True);sys.stdout.flush()
E
cat > trim_need.py <<'E'
from s6 import *
fib=lambda L:((1+5**.5)/2)**(L+2)/5**.5
def need(S):
    it=[ring(5),ring(3)]
    for a in S:
        for b in S: it+=[qC(a,5,b),qC(a,3,b)]+[qO(a,sh(b,j)) for j in (0,2,5)]+[qG(sh(a,i),sh(b,j)) for i,j in((0,0),(0,2),(0,3),(2,2),(3,3))]
    return {q for q in it if q[1]!='-'}
cost=lambda S:sum(fib(len(q[1]))*len(q[1])**2 for q in need(S))/(fib(29)*29**2)
E
timeout 500 python3 tr.py .65,.95 .6,.9 .7,1.05

description:
Test two-rate seed families

timeout:
520000
````

### TOOL RESULT  2026-12-25T18:17:31

````
Exit code 1
.65,.95 cost 19.3 t 49 Traceback (most recent call last):
  File "/WORK/w/tr.py", line 5, in <module>
    t=time.time();S=seeds(5,[float(x) for x in rs.split(',')]);evalall(T,sorted(tn.need(S)));print(rs,"cost %.1f"%tn.cost(S),"t",round(time.time()-t),end=' ');crit2(T,5,S,show=True);sys.stdout.flush()
                                                                                                                                                               ^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/w/crit2.py", line 17, in crit2
    if show:print("margin %.4f rho %.3f w %.4g kap %.4f eps2 %.4f a %.4f S3 %.3f mu %.6f c %.4f"%best[:9])
                                                                                                 ~~~~^^^^
TypeError: 'NoneType' object is not subscriptable
````

### TOOL CALL Bash  2026-12-25T18:21:03

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
- STRUCTURE (for proof.md):
  * d_j=1-n_j=m_j/(1+Pi), m_j=1-S_{j+1}+S_{j+1}S_{j+2}, n_j=S_{j+1}d_{j+1}, S=sin^2. gamma^2=(1/3) n1n2n3 sum 1/d_j^2.
  * t_j=s_{j+1}/(c_j c_{j+1}); pL_j=c_j^2, pR_j=c_{j+1}^2 d_{j+1}/d_j. dt_j/dt = -1 - t_j^2[1-(1-pL_j)(1-pR_j)] - t_j(t_{j-1}pL_{j-1}+t_{j+1}pR_{j+1}). Even and reflection symmetric,
    so S: t -> -t with sites 2<->3 swapped, time reversed. Fix(S): th2=0, tan th1=-sin th3 (t3=-t2,t1=0). R1: (pi-a,b,-c), time reversed.
  * Shooting: x0=(pi-atan sin c,0,c) at 0, reach (pi/2,b,0) at tau. Period P=4 tau. Leakage integral = 4 x int_0^tau (P), 8x (2P).
  * K=s k, k^T = J k J (J time reversal of trajectories), U=sJ, K^T=UKU, KU symmetric. chi=U phi. v=U u, ||E^T v||=||E u||.
- verify.py plan: float matvec with running 2-norm error bound (row sums<=L), Fractions balls for quadratics, integer fixed-point intervals for orbit.
E
mkdir -p out/src out/runs; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: fidelity density bound f_T <= (int gamma)^2 on the period-three PXP orbit.
Run: python3 -I verify.py      (numpy, scipy, mpmath; one core, a few minutes)
All inequalities used in the proof are checked with outward rounded bounds."""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "1"
import sys, time, math
from fractions import Fraction as Fr
import numpy as np, scipy.sparse as sp, scipy.linalg as sl
import mpmath as mp
from scipy.sparse import _sparsetools
T00 = time.time()
RESULT = {}
def report(n, ok, text):
    RESULT.setdefault(n, []).append(bool(ok))
    print(("  part ok   : " if ok else "  part FAIL : ") + text, flush=True)

# ---------------------------------------------------------------- 1. interval arithmetic
# numbers are integer pairs (lo, hi) in units of 2^-BITS, every operation rounds outward
BITS = 200
ONE = 1 << BITS
mp.mp.prec = BITS + 60
class I:
    __slots__ = ("a", "b")
    def __init__(s, a, b): s.a = a; s.b = b
    def __add__(s, o): return I(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return I(s.a - o.b, s.b - o.a)
    def __neg__(s): return I(-s.b, -s.a)
    def __mul__(s, o):
        p = (s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b)
        return I(min(p) >> BITS, -((-max(p)) >> BITS))
    def inv(s):
        assert s.a > 0 or s.b < 0, "division by an interval containing zero"
        n = 1 << (2 * BITS)
        return I(n // s.b, -((-n) // s.a))
    def __truediv__(s, o): return s * o.inv()
    def divint(s, k): return I(s.a // k, -((-s.b) // k))
    def timesint(s, k): return I(s.a * k, s.b * k) if k >= 0 else I(s.b * k, s.a * k)
    def hull(s, o): return I(min(s.a, o.a), max(s.b, o.b))
    def inside(s, o): return o.a < s.a and s.b < o.b
    def widen(s, w): return I(s.a - w, s.b + w)
    def lo(s): return Fr(s.a, ONE)
    def hi(s): return Fr(s.b, ONE)
    def mid(s): return (s.a + s.b) >> 1
    def width(s): return float(Fr(s.b - s.a, ONE))
    def sqrtlo(s): return Fr(math.isqrt(max(s.a, 0) << BITS), ONE)     # lower bound of sqrt
ZERO = I(0, 0); UNIT = I(ONE, ONE)
def mpf_to_I(x):                                  # x computed with 60 guard bits
    k = int(mp.floor(x * mp.mpf(2) ** BITS)); return I(k - 4, k + 5)
def I_sincos(x):                                  # sin and cos have Lipschitz constant 1
    m = x.mid(); r = max(x.b - m, m - x.a); z = mp.mpf(m) / mp.mpf(2) ** BITS
    return mpf_to_I(mp.sin(z)).widen(r), mpf_to_I(mp.cos(z)).widen(r)
def I_atan(x):
    m = x.mid(); r = max(x.b - m, m - x.a)
    return mpf_to_I(mp.atan(mp.mpf(m) / mp.mpf(2) ** BITS)).widen(r)
PI = mpf_to_I(+mp.pi)

class J:                                          # value and derivative with respect to c
    __slots__ = ("v", "d")
    def __init__(s, v, d): s.v = v; s.d = d
    def __add__(s, o): return J(s.v + o.v, s.d + o.d)
    def __sub__(s, o): return J(s.v - o.v, s.d - o.d)
    def __neg__(s): return J(-s.v, -s.d)
    def __mul__(s, o): return J(s.v * o.v, s.v * o.d + s.d * o.v)
    def __truediv__(s, o):
        q = s.v / o.v; return J(q, (s.d - q * o.d) / o.v)
    def divint(s, k): return J(s.v.divint(k), s.d.divint(k))
    def timesint(s, k): return J(s.v.timesint(k), s.d.timesint(k))
    def hull(s, o): return J(s.v.hull(o.v), s.d.hull(o.d))
    def inside(s, o): return s.v.inside(o.v) and s.d.inside(o.d)
    def widen(s, w): return J(s.v.widen(w), s.d.widen(w))
    def scale(s, t): return J(s.v * t, s.d * t)
def J_sincos(x):
    s, c = I_sincos(x.v); return J(s, c * x.d), J(c, -(s * x.d))
JONE = J(UNIT, ZERO)

def conv(x, y, k):
    r = x[0] * y[k]
    for i in range(1, k + 1): r = r + x[i] * y[k - i]
    return r
def taylor(th, N):
    """coefficients 0..N of the flow  th_j' = -[cos th_(j-1) + sin th_j sin th_(j+1) cos th_(j+1) m_(j+1)/m_j],
       m_j = 1 - S_(j+1) + S_(j+1) S_(j+2),  S = sin^2"""
    a = [[x] for x in th]; s = []; c = []
    for x in th:
        u, v = J_sincos(x); s.append([u]); c.append([v])
    S = [[], [], []]; M = [[], [], []]; R = [[], [], []]; E = [[], [], []]; Q = [[], [], []]
    for k in range(N):
        for j in range(3):
            S[j].append(conv(s[j], s[j], k)); E[j].append(conv(s[j], c[j], k))
        for j in range(3):
            z = conv(S[(j + 1) % 3], S[(j + 2) % 3], k) - S[(j + 1) % 3][k]
            M[j].append(z + JONE if k == 0 else z)
        for j in range(3):
            z = M[(j + 1) % 3][k]
            for i in range(1, k + 1): z = z - M[j][i] * R[j][k - i]
            R[j].append(z / M[j][0]); Q[j].append(conv(s[j], E[(j + 1) % 3], k))
        for j in range(3):
            a[j].append((-(c[(j + 2) % 3][k] + conv(Q[j], R[j], k))).divint(k + 1))
        for j in range(3):
            u = a[j][1] * c[j][k]; w = a[j][1] * s[j][k]
            for i in range(2, k + 2):
                g = a[j][i].timesint(i); u = u + g * c[j][k + 1 - i]; w = w + g * s[j][k + 1 - i]
            s[j].append(u.divint(k + 1)); c[j].append(-(w.divint(k + 1)))
    return a
NT = 26
def horner(co, rem, t):                           # sum co_k t^k + rem t^NT, t an interval in [0,h]
    r = rem
    for x in reversed(co): r = r.scale(t) + x
    return r
def step(x, h):
    """validated step of length h (Fraction): returns end point and the polynomial with remainder"""
    H = I(0, -((-h.numerator * ONE) // h.denominator)); hh = I(h.numerator * ONE // h.denominator, H.b)
    B = [y.widen(ONE >> 6) for y in x]
    for _ in range(40):                           # a-priori enclosure by Picard iteration
        f = taylor(B, 1); P = [x[j] + f[j][1].scale(H) for j in range(3)]
        if all(P[j].inside(B[j]) for j in range(3)): break
        B = [P[j].hull(x[j]).widen(ONE >> 7) for j in range(3)]
    else: raise RuntimeError("no a-priori enclosure")
    co = taylor(x, NT - 1); rem = [y[NT] for y in taylor(B, NT)]
    return [horner(co[j][:NT], rem[j], hh) for j in range(3)], (co, rem, H)
def gamma2(th):                                   # interval enclosure of gamma^2
    S = []
    for x in th:
        s, _ = I_sincos(x); q = s * s; S.append(I(max(q.a, 0), min(q.b, ONE)))
    m = [UNIT - S[(j + 1) % 3] + S[(j + 1) % 3] * S[(j + 2) % 3] for j in range(3)]
    p = UNIT + S[0] * S[1] * S[2]; d = [z / p for z in m]; n = [S[(j + 1) % 3] * d[(j + 1) % 3] for j in range(3)]
    t = ZERO
    for z in d: t = t + (z * z).inv()
    return (n[0] * n[1] * n[2] * t).divint(3)
def start(c):                                     # (pi - atan(sin c), 0, c), a J with derivative in c
    s, co = I_sincos(c); th1 = PI - I_atan(s); d1 = -(co / (UNIT + s * s))
    return [J(th1, d1), J(ZERO, ZERO), J(c, UNIT)]
NSTEP = 10
def shoot(c, tau, leak=False):
    """flow start(c) for time tau (Fraction). Optionally a lower bound of int gamma"""
    x = start(c); h = tau / NSTEP; low = Fr(0); sub = 24
    for _ in range(NSTEP):
        x, (co, rem, H) = step(x, h)
        if leak:
            for i in range(sub):
                t = I(H.b * i // sub, -((-H.b * (i + 1)) // sub))
                box = [horner(co[j][:NT], rem[j], t).v for j in range(3)]
                low += gamma2(box).sqrtlo() * h / sub
    return x, low

def orbit():
    c0 = mp.mpf("0.6041504500963657348766210286190496968564"); t0 = mp.mpf("0.8882257791342470165607655665996932407015")
    toFr = lambda z: Fr(int(mp.floor(z * mp.mpf(2) ** 160)), 1 << 160)
    c0, t0 = toFr(c0), toFr(t0); rad = Fr(1, 10 ** 22)
    pt = lambda q: I(q.numerator * ONE // q.denominator, -((-q.numerator * ONE) // q.denominator))
    xc, low = shoot(pt(c0), t0, True)
    F = (xc[0].v - PI.divint(2), xc[2].v)
    # Jacobian on the box: d/dc from the variational equation, d/dtau from the vector field.
    cb = pt(c0).widen(int(rad * ONE) + 1); xb, _ = shoot(cb, t0 - rad)
    xb, (co, rem, H) = step(xb, 2 * rad)           # all times in [tau-rad, tau+rad]
    full = [horner(co[j][:NT], rem[j], H) for j in range(3)]; f = taylor(full, 1)
    a, b, c, d = full[0].d, f[0][1].v, full[2].d, f[2][1].v
    det = a * d - b * c; n1 = (d * F[0] - b * F[1]) / det; n2 = (a * F[1] - c * F[0]) / det
    ok = max(abs(n1.lo()), abs(n1.hi()), abs(n2.lo()), abs(n2.hi())) < rad
    b0 = full[1].v
    return ok, c0, t0, rad, F, det, b0, low

# ---------------------------------------------------------------- 2. matrix elements with error bounds
EPS = 2.0 ** -53
UP = 1.0 + 1e-9                                    # absorbs rounding in the evaluation of the bounds themselves
class Chain:
    """blockade configurations of L sites (open chain or ring) and all allowed single flips"""
    def __init__(s, L, ring):
        s.L = L; A = [np.zeros(1, np.int64)]
        for i in range(L): A.append(np.concatenate([A[-1], (A[-2] if i else np.zeros(1, np.int64)) | (1 << i)]))
        B = A[-1]
        if ring: B = B[~(((B & 1) == 1) & ((B >> (L - 1)) & 1 == 1))]
        s.B = B; n = s.n = len(B)
        # row pointers: number of flippable sites of each configuration
        cnt = np.zeros(n, np.int32); free = []
        for i in range(L):
            nb = 0
            if ring or i < L - 1: nb |= 1 << ((i + 1) % L)
            if ring or i > 0: nb |= 1 << ((i - 1) % L)
            ok = (B & nb) == 0; free.append(ok); cnt += ok
        s.ptr = np.concatenate([[0], np.cumsum(cnt)]).astype(np.int32); s.ind = np.empty(s.ptr[-1], np.int32); s.code = np.empty(s.ptr[-1], np.int8)
        pos = s.ptr[:-1].copy()
        for i in range(L):
            k = np.nonzero(free[i])[0]; up = (B[k] >> i) & 1
            s.ind[pos[k]] = np.searchsorted(B, B[k] ^ (1 << i)); s.code[pos[k]] = 2 * i + up; pos[k] += 1
        s.maxrow = int(cnt.max())
def initial(ch, word, amp):
    """product over cells of amplitudes (p, -s, s) for (type1,type2) = (0,0),(1,0),(0,1). Type 0 sites are down.
       A site whose partner is missing sees the partner down."""
    p, s = amp; B = ch.B; L = ch.L; x = np.ones(ch.n); rot = 0; i = 0; cells = 0
    for i, w in enumerate(word):
        if w != "F": rot |= 1 << i
        if w in "0F": x[(B >> i) & 1 == 1] = 0.0
    i = 0
    while i < L:
        if word[i] in "0F": i += 1; continue
        pair = i + 1 < L and word[i + 1] in "12"; b = (B >> i) & 1; sg = -s if word[i] == "1" else s; f = np.where(b == 1, sg, p)
        if pair: f = np.where((B >> (i + 1)) & 1 == 1, -sg, f)
        x *= f; cells += 1; i += 2 if pair else 1
    par = np.zeros(ch.n, np.int64); z = B & rot
    for i in range(L): par ^= (z >> i) & 1
    return x, 1.0 - 2.0 * par, cells
def nrm(v): return math.sqrt(float(v @ v)) * UP
def element(ch, word, ends, T, amp, dT, damp):
    """x0^T exp(T G) x0 as (value, error bound). ends = flip rates of the first and last site.
       |T* - T| <= dT, amplitudes of one cell are known up to damp in 2-norm."""
    L = ch.L; lut = np.ones(2 * L)
    for i, w in enumerate(word):
        if w != "F": lut[2 * i + 1] = -1.0
    lut[0:2] *= ends[0]; lut[2 * L - 2:] *= ends[1]
    data = lut[ch.code]; x0, D, cells = initial(ch, word, amp)
    X = np.empty((ch.n, 2)); X[:, 0] = x0; X[:, 1] = D * x0
    fold = word.count("F"); R = float(ch.maxrow); half = T / 2; K = max(1, math.ceil(half * R / 6.0)); h = half / K
    gam = (R + 8) * EPS * 1.01; e0 = (cells * (damp + 8 * EPS)) * 1.01
    err = [e0, e0]; growth = math.exp(h * fold) * UP
    Y = np.empty_like(X); hR = h * R * UP
    for _ in range(K):
        t = X.copy(); X = X.copy(); tn = [nrm(t[:, 0]), nrm(t[:, 1])]; xn = tn[:]; te = [0.0, 0.0]; loc = [0.0, 0.0]; q = 0
        while True:
            q += 1; Y[:] = 0.0
            _sparsetools.csr_matvecs(ch.n, ch.n, 2, ch.ptr, ch.ind, data, t.ravel(), Y.ravel())
            Y *= h / q; t, Y = Y, t; X += t; done = True
            for v in (0, 1):
                te[v] = (hR / q) * (te[v] + gam * tn[v]) * UP      # error of the computed term q
                tn[v] = nrm(t[:, v]); xn[v] = nrm(X[:, v]); loc[v] = (loc[v] + te[v] + 2 * EPS * xn[v]) * UP
                if q + 1 <= 1.5 * hR or (tn[v] + te[v]) * hR / (q + 1) * 3 > 1e-14 * xn[v] + 1e-300: done = False
            if done: break
        for v in (0, 1):
            ratio = hR / (q + 1); tail = (tn[v] + te[v]) * ratio / (1 - ratio)
            err[v] = (growth * err[v] + loc[v] + tail) * UP
    val = float((X[:, 0] * D) @ X[:, 1]); a, b = nrm(X[:, 0]), nrm(X[:, 1])
    # true half time differs by at most dT/2 + rounding of K*h
    dt = (dT / 2 + 4 * EPS * half) * 1.01; g = math.expm1(dt * R) * UP
    ea = err[0] + g * (a + err[0]); eb = err[1] + g * (b + err[1])
    return val, (a * eb + b * ea + ea * eb + (ch.n + 4) * EPS * 1.01 * a * b) * UP

phi = lambda n: "".join("120"[k % 3] for k in range(n))
chi = lambda n: "".join("210"[k % 3] for k in range(n))
Aw = lambda m: "12" + "012" * (m - 1)
end = lambda s: s[1] if s[0] >= 0 else 1.0
shift = lambda s, j: (s[0] + 3 * j, s[1])
def wG(s, t):                                      # (phi_s | phi_t)
    if t < s: s, t = t, s
    if s[0] < 0: return (0, phi(max(t[0], 0)), 1.0, end(t)) if t[0] > 0 else None
    return (0, phi(s[0])[::-1] + "F" + phi(t[0]), end(s), end(t))
def wO(s, t):                                      # (phi_s | U phi_t)
    if s[0] <= 0 and t[0] <= 0 and min(s[0], t[0]) < 0: return None
    if s[0] < 0: return (0, phi(t[0]), 1.0, end(t))
    if t[0] < 0: return (0, chi(s[0])[::-1], end(s), 1.0)
    return (0, chi(s[0])[::-1] + "0" + phi(t[0]), end(s), end(t))
def wC(s, m, t):                                   # (phi_s | K^m U phi_t)
    if t < s: s, t = t, s
    return (0, (phi(s[0])[::-1] + "F" if s[0] >= 0 else "") + Aw(m) + ("F" + chi(t[0]) if t[0] >= 0 else ""), end(s), end(t))
def wR(m): return (1, "F" + Aw(m) + "F" + Aw(m)[::-1], 1.0, 1.0)   # ||K^m||_HS^2
def evaluate(words, T, amp, dT, damp):
    db = {None: (1.0, 0.0)}; words = [w for w in set(words) if w is not None]
    for key in sorted({(w[0], len(w[1])) for w in words}):
        ch = Chain(key[1], key[0] == 1)
        for w in words:
            if (w[0], len(w[1])) == key: db[w] = element(ch, w[1], w[2:], T, amp, dT, damp)
        del ch
    return db

# ---------------------------------------------------------------- 3. exact ball arithmetic on small matrices
class Bq:                                          # |x - m| <= r with rational m, r
    __slots__ = ("m", "r")
    def __init__(s, m, r=0): s.m = Fr(m); s.r = Fr(r)
    def __add__(s, o): return Bq(s.m + o.m, s.r + o.r)
    def __sub__(s, o): return Bq(s.m - o.m, s.r + o.r)
    def __mul__(s, o): return Bq(s.m * o.m, abs(s.m) * o.r + abs(o.m) * s.r + s.r * o.r)
    def up(s): return s.m + s.r
    def lo(s): return s.m - s.r
    def mag(s): return abs(s.m) + s.r
def Mat(M): return [[Bq(x) for x in r] for r in np.asarray(M).tolist()]
def mul(A, B): 
    BT = list(zip(*B)); return [[sum((x * y for x, y in zip(r, c)), Bq(0)) for c in BT] for r in A]
def quad(a, M, b): return sum((Bq(x) * sum((m * Bq(y) for m, y in zip(r, b)), Bq(0)) for x, r in zip(a, M)), Bq(0))
def sqrt_up(q):
    q = max(q, Fr(0)); n = 1 << 120; return Fr(math.isqrt(q.numerator * n * n // q.denominator + 1) + 1, n)
def table(db, f, S): return [[Bq(*db[f(a, b)]) for b in S] for a in S]
def mids(M): return np.array([[float(x.m) for x in r] for r in M])
def lin(*pairs):                                   # linear combination of ball matrices with exact coefficients
    d = len(pairs[0][1]); return [[sum((Bq(c) * M[i][j] for c, M in pairs), Bq(0)) for j in range(d)] for i in range(d)]
def tr(M): return list(map(list, zip(*M)))

def certify(name, T, m, S, refined, amp, dT, damp, verbose=True):
    """returns an upper bound for f_T (float) or None when the criterion fails"""
    t0 = time.time(); words = [wR(m)]; js = (0, 2, 3) if refined else (0,)
    for a in S:
        for b in S:
            words += [wC(a, m, b), wO(a, b), wO(a, shift(b, m)), wG(a, b)]
            if refined: words += [wC(a, m - 2, b), wO(a, shift(b, 2))] + [wG(shift(a, i), shift(b, j)) for i, j in ((0, 2), (0, 3), (2, 2), (3, 3))]
    if refined: words.append(wR(m - 2))
    db = evaluate(words, T, amp, dT, damp); worst = max(e for _, e in db.values()); big = max(len(w[1]) for w in db if w)
    G = table(db, wG, S); O = table(db, wO, S); OA = table(db, lambda a, b: wO(a, shift(b, m)), S); C = table(db, lambda a, b: wC(a, m, b), S)
    N2 = Bq(*db[wR(m)]); fG, fC = mids(G), mids(C); kap = None
    # choice of the trial vector (floating point, any choice is allowed)
    if refined:
        g = {j: (table(db, lambda a, b: wG(shift(a, j), shift(b, j)), S), table(db, lambda a, b: wG(a, shift(b, j)), S)) for j in (2, 3)}
        res = lambda j, k: lin((1, g[j][0]), (-k ** j, g[j][1]), (-k ** j, tr(g[j][1])), (k ** (2 * j), G)); fg = {j: (mids(g[j][0]), mids(g[j][1])) for j in g}
        kap = Fr(9915, 10000); k = float(kap); Q = sum(w * (fg[j][0] - k ** j * (fg[j][1] + fg[j][1].T) + k ** (2 * j) * fG) for j, w in ((3, 1.0), (2, 1.5))) - 0.0002 * fC
        a = sl.eigh(Q, fG)[1][:, 0]
    else:
        L = np.linalg.cholesky(fG); X = np.linalg.solve(L, np.linalg.solve(L, fC).T); w, V = np.linalg.eigh((X + X.T) / 2)
        a = np.linalg.solve(L.T, V[:, np.argmax(np.abs(w))])
    a = [Fr(float(x)) for x in a]
    uu = quad(a, G, a); uCu = quad(a, C, a); vu = quad(a, O, a); vAu = quad(a, OA, a)
    c = Fr(float(uCu.m / (uu.m * uu.m))); cb = Bq(c)
    eps = sqrt_up((N2 - Bq(2) * cb * uCu + cb * cb * uu * uu).up())
    mu = cb * vu; e1 = vAu - cb * vu * vu; nu = sqrt_up(uu.up())
    Eu = eps * nu; extra = ""
    if refined:
        C3 = table(db, lambda x, y: wC(x, m - 2, y), S); N3 = Bq(*db[wR(m - 2)]); f3 = mids(C3)
        Mg = Mat(np.linalg.solve(fG, np.linalg.solve(fG, f3).T).T)      # any matrix is allowed here
        GM = mul(G, Mg); MG = mul(Mg, G); d = len(S)
        cross = sum((Mg[i][j] * C3[i][j] for i in range(d) for j in range(d)), Bq(0))
        sq = sum((GM[i][j] * MG[i][j] for i in range(d) for j in range(d)), Bq(0))
        s3 = sqrt_up((N3 - Bq(2) * cross + sq).up())
        W = lin((1, table(db, lambda x, y: wO(x, shift(y, 2)), S)), (-kap ** 2, O))
        z = [sum((W[i][j] * Bq(a[j]) for j in range(d)), Bq(0)) for i in range(d)]
        y = [sum((Mg[i][j] * z[j] for j in range(d)), Bq(0)) for i in range(d)]
        proj = sqrt_up(sum((y[i] * G[i][j] * y[j] for i in range(d) for j in range(d)), Bq(0)).up())
        r2 = sqrt_up(quad(a, res(2, kap), a).up()); r3 = sqrt_up(quad(a, res(3, kap), a).up())
        Eu = min(Eu, s3 * r2 + proj + kap ** 2 * r3 + (Bq(kap ** m) - mu).mag() * nu)
        extra = " |S|<=%.4f r2<=%.5f r3<=%.5f" % (float(s3), float(r2 / nu), float(r3 / nu))
    if eps >= 1: return None
    eta = lambda r: c * (e1.mag() / r + Eu * Eu / (r * (r - eps))) if c > 0 else None
    grid = [Fr(i, 400) for i in range(1, 400) if Fr(i, 400) > eps]
    good = [r for r in grid if r + eta(r) < mu.lo()]
    if verbose: print("  %s: m=%d, %d trial vectors, %d matrix elements, longest chain %d sites, largest error bound %.1e, %.0f s" % (name, m, len(S), len(db) - 1, big, worst, time.time() - t0))
    if not good:
        if verbose: print("  %s: criterion fails, eps^2<=%.4g" % (name, float(eps) ** 2))
        return None
    r0 = max(good); lam = mu.lo() - eta(r0); rb = max(good, key=lambda r: mu.lo() - r - eta(r)); f = mp.mpf(-2) / (3 * m) * mp.log(mp.mpf(lam.numerator) / lam.denominator)
    if verbose: print("  %s: N2=%.9f c|u|^2=%.6f eps^2<=%.6f mu=%.8f |Eu|/|u|<=%.5f%s\n  %s: one eigenvalue outside radius %.4f (margin %.4f at radius %.4f), lambda >= %.6f, f <= %.6f"
        % (name, float(N2.m), float(c * uu.m), float(eps) ** 2 + 5e-7, float(mu.m), float(Eu / nu) + 5e-6, extra, name, float(min(good)), float(mu.lo() - rb - eta(rb)), float(rb), float(lam) - 5e-7, float(f) + 5e-7), flush=True)
    return float(f) + 1e-9
def seeds(N, rates): return [(-1, 1.0), (0, 1.0)] + [(n, r) for n in range(1, N + 1) for r in rates]

# ---------------------------------------------------------------- 4. independent checks from the definitions
def ring_states(L):
    B = np.array([s for s in range(1 << L) if not (s & (s >> 1)) and not ((s & 1) and (s >> (L - 1)) & 1)], np.int64); return B
def ring_H(B, L):
    r = []; c = []
    for i in range(L):
        nb = (1 << ((i + 1) % L)) | (1 << ((i - 1) % L)); k = np.nonzero((B & nb) == 0)[0]; r.append(k); c.append(np.searchsorted(B, B[k] ^ (1 << i)))
    r = np.concatenate(r); c = np.concatenate(c); return sp.csr_matrix((np.ones(len(r)), (r, c)), (len(B), len(B)))
def mps_ring(B, L, th, ph=(0, 0, 0)):
    """amplitudes tr(A_1 A_2 ... A_L) straight from the tensors of the problem"""
    out = np.zeros((len(B), 2, 2), complex); out[:] = np.eye(2)
    for i in range(L):
        t, f = th[i % 3], ph[i % 3]; Au = np.array([[0, 1j * np.exp(-1j * f)], [0, 0]]); Ad = np.array([[np.cos(t), 0], [np.sin(t), 0]])
        b = (B >> i) & 1; out = np.where(b[:, None, None] == 1, out @ Au, out @ Ad)
    return out[:, 0, 0] + out[:, 1, 1]
def flow_float(th):
    s, c = np.sin(th), np.cos(th); S = s * s; m = [1 - S[(j + 1) % 3] + S[(j + 1) % 3] * S[(j + 2) % 3] for j in range(3)]
    p = 1 + S[0] * S[1] * S[2]; d = [x / p for x in m]; n = [1 - x for x in d]
    v = np.array([-(c[(j + 2) % 3] + s[j] * s[(j + 1) % 3] * c[(j + 1) % 3] * m[(j + 1) % 3] / m[j]) for j in range(3)])
    return v, n[0] * n[1] * n[2] * sum(1 / x ** 2 for x in d) / 3
def tdvp_check():
    """brute force projection on the six tangent vectors of the full angle manifold, ring of 18 sites"""
    L = 18; B = ring_states(L); H = ring_H(B, L); rng = np.random.default_rng(7); worst = [0, 0, 0]
    for _ in range(4):
        th = rng.uniform(-0.9, 0.9, 3) + np.array([0, 0, np.pi]) * rng.integers(0, 2)
        psi = mps_ring(B, L, th); e = 1e-5; V = []
        for k in range(6):
            q = [np.zeros(3), np.zeros(3)]; q[k // 3][k % 3] = e
            V.append((mps_ring(B, L, th + q[0], q[1]) - mps_ring(B, L, th - q[0], -q[1])) / (2 * e))
        nn_ = np.vdot(psi, psi).real; P = lambda x: x - psi * (np.vdot(psi, x) / nn_)
        V = np.array([P(x) for x in V]).T; w = P(-1j * (H @ psi)); R = lambda M: np.vstack([M.real, M.imag]) if M.ndim == 2 else np.concatenate([M.real, M.imag])
        x, *_ = np.linalg.lstsq(R(V), R(w), rcond=1e-12); g2 = np.linalg.norm(w - V @ x) ** 2 / nn_ / L; v, g = flow_float(th)
        worst = [max(worst[0], np.abs(x[:3] - v).max()), max(worst[1], np.abs(x[3:]).max()), max(worst[2], abs(g2 - g))]
    return worst
def ring_fidelity(L, T, th):
    from scipy.sparse.linalg import expm_multiply
    B = ring_states(L); H = ring_H(B, L); psi = mps_ring(B, L, th); return np.vdot(psi, expm_multiply(-1j * T * H, psi)), np.vdot(psi, psi).real

def main():
    print("numpy", np.__version__, "scipy", sp.__name__ and __import__("scipy").__version__, "mpmath", mp.__version__, "python", sys.version.split()[0])
    print("\n[1] flow and leakage formulas against the definitions")
    w = tdvp_check(); report(1, w[0] < 1e-6 and w[1] < 1e-6 and w[2] < 1e-7, "TDVP on an 18-site ring from the tensors: velocity error %.1e, phi velocity %.1e, gamma^2 error %.1e" % tuple(w))
    print("\n[2] periodic orbit and leakage integral (interval arithmetic)")
    t = time.time(); ok, c0, t0, rad, F, det, b0, low = orbit()
    report(2, ok and det.a * det.b > 0, "interval Newton: unique zero within 1e-22 of theta_3=%.16f, tau=%.16f (%.0f s)" % (float(c0), float(t0), time.time() - t))
    th3 = float(c0); th1 = math.pi - math.atan(math.sin(th3)); P = 4 * float(t0)
    print("  theta_1/pi=%.12f theta_3/pi=%.12f  theta_2(tau)/pi=%.10f  P=4 tau=%.13f" % (th1 / math.pi, th3 / math.pi, float(b0.lo()) / math.pi, P))
    low -= 2 * rad                                  # gamma<1 on the orbit, the certified tau differs by at most rad (see proof)
    IP, I2P = 4 * low, 8 * low; GP, G2P = float(IP * IP) * (1 - 1e-12), float(I2P * I2P) * (1 - 1e-12)
    report(2, abs(th1 / math.pi - .8356) < 1e-4 and abs(th3 / math.pi - .1923) < 1e-4, "the crossing agrees with the stated point (0.8356 pi, 0.1923 pi)")
    print("  certified lower bounds: (int_0^P gamma)^2 >= %.6f, (int_0^2P gamma)^2 >= %.6f" % (GP - 5e-7, G2P - 5e-7))
    # amplitudes of one cell: p = cos th3 cos th1, sin th3 cos th1 = -s, sin th1 = s, with tan th1 = -sin th3
    s3 = math.sin(th3); s = s3 / math.hypot(1, s3); p = -math.cos(th3) / math.hypot(1, s3)
    damp = 1e-15 + 4 * float(rad); dP = 4e-15
    ps = (mp.sin(mp.mpf(c0.numerator) / c0.denominator)); chk = max(abs(mp.mpf(s) - ps / mp.sqrt(1 + ps ** 2)), abs(mp.mpf(p) + mp.sqrt(1 - ps ** 2) / mp.sqrt(1 + ps ** 2)))
    report(2, chk < 3e-16 and abs(Fr(P) - 4 * t0) < Fr(1, 10 ** 15), "stored doubles agree with the certified orbit data")
    amp = (p, s)
    print("\n[3] mirror symmetry and trace formula, tested on small instances")
    ang = np.array([th1, 0.0, th3]); worst = 0
    for L in (6, 9, 12):
        z, nn_ = ring_fidelity(L, P, ang); ch = Chain(L, True); v, e = element(ch, "012" * (L // 3), (1.0, 1.0), P, amp, dP, damp); worst = max(worst, abs(z - v) , abs(nn_ - 1))
    report(3, worst < 1e-9, "ring amplitudes from the tensors and complex exp(-iHT) equal Tr K^n, largest difference %.1e" % worst)
    a, b = (4, 0.6), (3, 0.8); chichi = lambda s_, t_: (0, chi(s_[0])[::-1] + "F" + chi(t_[0]), s_[1], t_[1])
    d1 = evaluate([wG(b, a), chichi(b, a), wO(a, b), wO(b, a), wO(a, shift(b, 1)), wO(b, shift(a, 1))], 2 * P, amp, dP, damp)
    cr = lambda s_, t_: (0, phi(s_[0])[::-1] + "F" + Aw(2) + "F" + chi(t_[0]), s_[1], t_[1])
    d2 = evaluate([cr(a, b), cr(b, a)], 2 * P, amp, dP, damp)
    diff = max(abs(d1[wG(b, a)][0] - d1[chichi(b, a)][0]), abs(d1[wO(a, b)][0] - d1[wO(b, a)][0]), abs(d1[wO(a, shift(b, 1))][0] - d1[wO(b, shift(a, 1))][0]), abs(d2[cr(a, b)][0] - d2[cr(b, a)][0]))
    report(3, diff < 1e-9, "K^T = U K U on four pairs of matrix elements, largest difference %.1e" % diff)
    print("\n[4] physical period P")
    fP = certify("T=P", P, 3, seeds(4, (1.0,)), False, amp, dP, damp)
    report(4, fP is not None and fP < GP, "f_P <= %s < %.6f <= (int gamma)^2" % ("%.6f" % (fP + 5e-7) if fP else None, GP - 5e-7))
    print("\n[5] angle period 2P")
    S = [x for x in seeds(5, (0.6, 0.8, 1.0)) if x != (1, 1.0)]
    f2 = certify("T=2P", 2 * P, 5, S, True, amp, 2 * dP, damp)
    report(5, f2 is not None and f2 < G2P, "f_2P <= %s < %.6f <= (int gamma)^2" % ("%.6f" % (f2 + 5e-7) if f2 else None, G2P - 5e-7))
    print("\n[6] controls and consistency")
    prev = {}
    for T, fb, nm in ((P, fP, "P"), (2 * P, f2, "2P")):
        vals = []
        for L in (15, 18):
            ch = Chain(L, True); v, _ = element(ch, "012" * (L // 3), (1.0, 1.0), T, amp, dP, damp); vals.append(-2 * math.log(abs(v)) / L)
        est = vals[1]
        report(6, fb is not None and est < fb, "exact ring of 18 sites at T=%s: -log F_L / L = %.6f, below the certified bound" % (nm, est))
    bad = certify("control", 2 * P, 3, seeds(2, (1.0,)), False, amp, dP, damp, False); report(6, bad is None, "negative control: a poor trial space at T=2P is rejected")
    bad = certify("control", P / 2, 3, seeds(4, (1.0,)), False, amp, dP, damp, False); tgt = float((2 * low) ** 2)
    report(6, bad is None or bad > tgt, "negative control: at T=P/2, where the state does not return, the inequality is not certified")
    x, _ = shoot(start_c(0.192329424923978), Fr(3.5532216054647208) / 4); miss = x[0].v - PI.divint(2)
    report(6, miss.a > 0 or miss.b < 0, "negative control: the nearby point 0.1923294 pi with period 3.5532216 does not close, miss %.1e" % abs(float(miss.lo())))
    names = {1: "closed forms of the TDVP flow and of gamma", 2: "periodic orbit exists near the stated point, leakage integral bounded below", 3: "trace formula and mirror symmetry of the transfer operator",
             4: "limit f_P exists and f_P <= (int_0^P gamma)^2", 5: "limit f_2P exists and f_2P <= (int_0^2P gamma)^2", 6: "consistency with exact rings and negative controls"}
    print(); allok = True
    for k in sorted(names):
        ok = all(RESULT.get(k, [False])); allok &= ok; print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", names[k]))
    print("total time %.0f s" % (time.time() - T00)); return 0 if allok else 1
def start_c(x):
    q = mp.mpf(x) * mp.pi; return mpf_to_I(q)
if __name__ == "__main__": sys.exit(main())
E
cd out; sed 's/^    S = \[x for x in seeds(5.*$/    S = seeds(2, (0.6, 1.0))/' verify.py > ../w/vtest.py; cd ../w; timeout 170 python3 -I vtest.py

description:
Write the certified checker and test it with a small doubled-period space

timeout:
180000
````

### TOOL RESULT  2026-12-25T18:21:05

````
Exit code 1
Fri Dec 25 18:21:03 UTC 2026
numpy 2.3.4 scipy 1.16.3 mpmath 1.4.1 python 3.12.9

[1] flow and leakage formulas against the definitions
  part ok   : TDVP on an 18-site ring from the tensors: velocity error 2.1e-08, phi velocity 4.2e-16, gamma^2 error 3.5e-09

[2] periodic orbit and leakage integral (interval arithmetic)
Traceback (most recent call last):
  File "/WORK/w/vtest.py", line 438, in <module>
    if __name__ == "__main__": sys.exit(main())
                                        ^^^^^^
  File "/WORK/w/vtest.py", line 385, in main
    t = time.time(); ok, c0, t0, rad, F, det, b0, low = orbit()
                                                        ^^^^^^^
  File "/WORK/w/vtest.py", line 153, in orbit
    xc, low = shoot(pt(c0), t0, True)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/w/vtest.py", line 140, in shoot
    x, (co, rem, H) = step(x, h)
                      ^^^^^^^^^^
  File "/WORK/w/vtest.py", line 117, in step
    f = taylor(B, 1); P = [x[j] + f[j][1].scale(H) for j in range(3)]
        ^^^^^^^^^^^^
  File "/WORK/w/vtest.py", line 98, in taylor
    R[j].append(z / M[j][0]); Q[j].append(conv(s[j], E[(j + 1) % 3], k))
                ~~^~~~~~~~~
  File "/WORK/w/vtest.py", line 67, in __truediv__
    q = s.v / o.v; return J(q, (s.d - q * o.d) / o.v)
        ~~~~^~~~~
  File "/WORK/w/vtest.py", line 37, in __truediv__
    def __truediv__(s, o): return s * o.inv()
                                      ^^^^^^^
  File "/WORK/w/vtest.py", line 34, in inv
    assert s.a > 0 or s.b < 0, "division by an interval containing zero"
           ^^^^^^^^^^^^^^^^^^
AssertionError: division by an interval containing zero
````

### TOOL CALL Bash  2026-12-25T18:21:17

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("""            z = conv(S[(j + 1) % 3], S[(j + 2) % 3], k) - S[(j + 1) % 3][k]
            M[j].append(z + JONE if k == 0 else z)""","""            M[j].append(conv(c[(j + 1) % 3], c[(j + 1) % 3], k) + conv(S[(j + 1) % 3], S[(j + 2) % 3], k))""")
s=s.replace("m_j = 1 - S_(j+1) + S_(j+1) S_(j+2),  S = sin^2\"\"\"","m_j = cos^2 th_(j+1) + S_(j+1) S_(j+2),  S = sin^2\"\"\"")
s=s.replace("""    S = []
    for x in th:
        s, _ = I_sincos(x); q = s * s; S.append(I(max(q.a, 0), min(q.b, ONE)))
    m = [UNIT - S[(j + 1) % 3] + S[(j + 1) % 3] * S[(j + 2) % 3] for j in range(3)]""","""    S = []; C = []
    for x in th:
        for q, z in zip(I_sincos(x), (S, C)): q = q * q; z.append(I(max(q.a, 0), min(q.b, ONE)))
    m = [C[(j + 1) % 3] + S[(j + 1) % 3] * S[(j + 2) % 3] for j in range(3)]""")
s=s.replace("NSTEP = 10","NSTEP = 20").replace("sub = 24","sub = 12").replace("JONE = J(UNIT, ZERO)\n","")
open('verify.py','w').write(s)
E
grep -n JONE verify.py; sed 's/^    S = \[x for x in seeds(5.*$/    S = seeds(2, (0.6, 1.0))/' verify.py > ../w/vtest.py; cd ../w; timeout 170 python3 -I vtest.py

description:
Tighten the denominators and rerun the reduced checker

timeout:
180000
````

### TOOL RESULT  2026-12-25T18:22:00

````
Exit code 1
numpy 2.3.4 scipy 1.16.3 mpmath 1.4.1 python 3.12.9

[1] flow and leakage formulas against the definitions
  part ok   : TDVP on an 18-site ring from the tensors: velocity error 2.1e-08, phi velocity 4.2e-16, gamma^2 error 3.5e-09

[2] periodic orbit and leakage integral (interval arithmetic)
  part FAIL : interval Newton: unique zero within 1e-22 of theta_3=0.6041504500963657, tau=0.8882257791342471 (3 s)
  theta_1/pi=0.835559394053 theta_3/pi=0.192307061008  theta_2(tau)/pi=0.1403195601  P=4 tau=3.5529031165370
  part ok   : the crossing agrees with the stated point (0.8356 pi, 0.1923 pi)
  certified lower bounds: (int_0^P gamma)^2 >= 0.037072, (int_0^2P gamma)^2 >= 0.148289
  part ok   : stored doubles agree with the certified orbit data

[3] mirror symmetry and trace formula, tested on small instances
  part ok   : ring amplitudes from the tensors and complex exp(-iHT) equal Tr K^n, largest difference 1.2e-15
  part ok   : K^T = U K U on four pairs of matrix elements, largest difference 5.0e-13

[4] physical period P
  T=P: m=3, 6 trial vectors, 87 matrix elements, longest chain 18 sites, largest error bound 4.7e-10, 0 s
  T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), lambda >= 0.979688, f <= 0.004561
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2

[5] angle period 2P
  part FAIL : f_2P <= None < 0.148289 <= (int gamma)^2

[6] controls and consistency
  part ok   : exact ring of 18 sites at T=P: -log F_L / L = 0.003245, below the certified bound
  part FAIL : exact ring of 18 sites at T=2P: -log F_L / L = 0.005646, below the certified bound
  part ok   : negative control: a poor trial space at T=2P is rejected
  part ok   : negative control: at T=P/2, where the state does not return, the inequality is not certified
  part ok   : negative control: the nearby point 0.1923294 pi with period 3.5532216 does not close, miss 1.2e-04

CLAIM 1: PASS  closed forms of the TDVP flow and of gamma
CLAIM 2: FAIL  periodic orbit exists near the stated point, leakage integral bounded below
CLAIM 3: PASS  trace formula and mirror symmetry of the transfer operator
CLAIM 4: PASS  limit f_P exists and f_P <= (int_0^P gamma)^2
CLAIM 5: FAIL  limit f_2P exists and f_2P <= (int_0^2P gamma)^2
CLAIM 6: FAIL  consistency with exact rings and negative controls
total time 42 s
````

## ASSISTANT  2026-12-25T18:22:04

The full pipeline works. P is certified in about a second. Next I'm debugging the interval Newton radius and starting the full doubled-period run in parallel.

### TOOL CALL Bash  2026-12-25T18:22:06

````
command:
cd /WORK/out; (setsid nohup python3 -I verify.py > ../runs/verify_full1.log 2>&1 &)
cat > ../w/dbg.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import verify as v
from fractions import Fraction as Fr
ok,c0,t0,rad,F,det,b0,low=v.orbit()
print(ok,[float(x.lo()) for x in F],[x.width() for x in F],float(det.lo()),float(det.hi()))
E
python3 ../w/dbg.py $PWD; rm -rf __pycache__

description:
Start the full checker and print Newton diagnostics
````

### TOOL RESULT  2026-12-25T18:22:09

````
False [-6.877219777118019e-17, -1.6620026285707793e-16] [1.3754446082997685e-16, 3.324041901213888e-16] 3.545683048085801 3.545683048085848
````

### TOOL CALL Bash  2026-12-25T18:22:14

````
command:
cd /WORK/out; sed 's/^NT = 26/NT = 42/' verify.py > ../w/vnew.py; mkdir -p ../w/d2; cp ../w/vnew.py ../w/d2/verify.py; time python3 ../w/dbg.py ../w/d2; tail -4 ../runs/verify_full1.log

description:
Raise the Taylor order and recheck the Newton step
````

### TOOL CALL Bash  2026-12-25T18:22:15

````
command:
cd /WORK; P=..//PAPERS/1905.08564.txt; [ -f $P ] || P=$(ls /PAPERS/1905.08564.txt); sed -n '225,250p' $P | cut -c1-1500; grep -n -i "period" $P | cut -c1-260 | head -40

description:
Read the posing paper's statement of the bound and its period convention
````

### TOOL RESULT  2026-12-25T18:22:21

````
True [-1.1636675616159765e-25, -2.5840502033985386e-25] [2.371558400666569e-25, 5.953367508877994e-25] 3.5456830480858246 3.5456830480858246

real	0m7.062s
user	0m6.998s
sys	0m0.060s
  T=P: m=3, 6 trial vectors, 87 matrix elements, longest chain 18 sites, largest error bound 4.7e-10, 0 s
  T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), lambda >= 0.979688, f <= 0.004561
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
````

### TOOL RESULT  2026-12-25T18:22:21

````
## IV Characterizing trajectories by leakage

Variational dynamics of the PXP model and its deformations, studied above, revealed mixed phase space with multiple stable orbits. The Lyapunov exponent, which is often used to quantify chaos in TDVP [ 39 ] and semiclassical [ 50 ] dynamics, vanishes for all these orbits and thus cannot be used to distinguish them. In this section we show that quantum leakage can be used instead as a heuristic for distinguishing trajectories that give rise to revivals in exact quantum dynamics.

### IV.1 Rate of leaving the variational manifold

TDVP approach accurately approximates short-time quantum evolution of initial states in the chosen MPS manifold, but at long times the errors will grow because exact quantum dynamics generally brings the system out of the variational manifold. Intuitively, the TDVP error for a given initial state is linked to the rate of entanglement growth for that state, since MPS with low bond dimension can only represent weakly entangled states. When the entanglement grows significantly, the state requires an MPS description with a larger bond dimension that lies outside the variational manifold. Making this connection mathematically precise is challenging and is beyond the scope of this work. Instead, here we characterize the error by quantum leakage defined as the instantaneous rate at which the exact quantum wave function leaves the variational manifold [ 35 , 13 ] :

$\gamma^{2}(\{x_{a}\})=\lim_{L\to\infty}\frac{1}{L}||(iH+\dot{x}_{b}\partial_{x_{b}})\ket{\psi(\{x_{a}\})}||^{2}.$

(11)

In Appendix C we discuss the computation of this quantity in the TDVP framework. This calculation involves the square of the Hamiltonian operator, thus effectively it contains information that goes beyond the TDVP equations of motion. The normalization factor is chosen such that $\gamma$ assumes a finite value in the thermodynamic limit.

In the previous section we demonstrated that TDVP equations of motion may have periodic trajectories, ${x}_{a}(t)={x}^{(0)}_{a}(t)$, with a period $T$. If the quantum system were following the TDVP dynamics exactly, that would imply persistent oscillations in local observables and perfect revivals of the many-body quantum fidelity, i.e., $F(t=nT)=1$ in Eq. ( 6 ), where the initial state can be any MPS wave function that belongs to the periodic trajectory, $|\Psi\rangle=|\psi({x}^{(0)}_{a}(t))\rangle$. The disagreement between quantum dynamics and TDVP will generally preclude such perfect revivals (except for models with perfect scars [ 51 ] ). However, we conjecture that one can obtain a lower bound on the many-body fidelity revival using quantum leakage.

Assuming an extensive scaling of the fidelity, $F(T)=e^{-f_{T}L}$ at some fixed short time and $L\to\infty$ limit, and using the large system size limit of Eq. ( 11 ), we posit the following upper bound on $f_{T}$,

$f_{T}\leq\Gamma_{T},\quad\text{with}\quad\Gamma_{T}=\left[\int_{0}^{T}dt\,\gamma(\{x^{(0)}_{a}(t)\})\right]^{2},$

(12)

that translates to a lower bound on the fidelity. This bound can be justified in the limit of small leakage for a finite size system, see Appendix C . However, its extension to the thermodynamic limit is non-trivial and at present it remains a conjecture. Below we present a specific example which demonstrates the usefulness of quantum leakage and provides a test of the bound.

### IV.2 Leakage and revivals criterion

7:Relaxation of few-body quantum systems can strongly depend on the initial state when the system's semiclassical phase space is mixed, i.e., regions of chaotic motion coexist with regular islands. In recent years, there has been much effort to understand the 
27:Time-dependent variational principle (TDVP) allows to systematically derive an effective classical (nonlinear) dynamical system by projecting unitary many-body dynamics onto a manifold of weakly-entangled variational states. We demonstrate that such dynamic
34:Progress towards extending quantum
[... 9631 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:22:34

````
command:
cd /WORK; cp w/vnew.py out/verify.py; rm -f runs/tmp; date -u; sleep 45; tail -5 runs/verify_full1.log; sed -n '940,986p' /PAPERS/1905.08564.txt | cut -c1-900; grep -n -i "3\.55\|7\.1\|period.*T *=\|T.*approx" /PAPERS/1905.08564.txt | cut -c1-300 | head; sed -n '121,126p' /PAPERS/1905.08564.txt | cut -c1-1800

description:
Install the updated checker, follow the full run, and read the appendix and orbit text
````

### TOOL RESULT  2026-12-25T18:23:19

````
Fri Dec 25 18:22:34 UTC 2026
[4] physical period P
  T=P: m=3, 6 trial vectors, 87 matrix elements, longest chain 18 sites, largest error bound 4.7e-10, 0 s
  T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), lambda >= 0.979688, f <= 0.004561
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
where $\|\varphi\|=\sqrt{\langle\varphi|\varphi\rangle}$ is the norm of the error vector. Using this notation, we obtain an upper bound on the rate of increase of the norm of $\ket{\varphi}$,

$\left|\partial_{t}\|\varphi\|\right|\leq\Lambda(t)=\|\left(\partial_{t}+iH\right)\ket{\psi(\{x_{a}(t)\})}\|,$

(79)

where the quantity $\Lambda(t)$ is the instantaneous geometric error that was already defined in Eq. ( 60 ).
Now, the triangle inequality can be used to bound the norm of the error vector accumulated during evolution over the finite period of time $t$,

$\|\varphi(t)\|\leq\int_{0}^{t}\mathrm{d}\tau\,\Lambda(\tau)=I_{t}$

(80)

by the integrated geometric error $I_{t}$.

The Fubini-Study metric or quantum angle can be defined as

$\gamma(a,b)=\arccos\frac{|\langle a|b\rangle|}{\|a\|\,\|b\|}\text{.}$

(81)

It is a natural metric on projective space, where pure states are represented by lines through the origin of Hilbert space, reflecting the fact that global phases are not physically meaningful. It is a quotient of the standard Euclidean metric restricted to the unit sphere. The distance $\gamma$ can be visualized as an angle between the two lines.

The three vectors $\ket{\Psi(t)}$, $\ket{\psi(\{x_{a}(t)\})}$ and $\ket{\varphi(t)}$ form sides of a triangle with the angle between the exact quantum wave function and its TDVP approximation equal to the Fubini-Study distance between those two states. Using the law of cosines,

$\gamma(\psi(\{x_{a}(t)\}),\Psi)\leq\begin{cases}\frac{\pi}{2}&\text{if }I_{t}>\sqrt{2}\text{,}\\
\arccos\left(1-{I_{t}^{2}}/{2}\right)&\text{otherwise.}\end{cases}$

(82)

Assuming that we initialized the system on the periodic TDVP trajectory, and taking the time $t=T$ to be the period of this trajectory, we arrive at the following bound on fidelity,

$\sqrt{F_{\Psi}}\geq 1-\frac{I_{T}^{2}}{2},$

(83)

where $F_{\Psi}=|\langle\psi(\{x_{a}(T)\})|\Psi(t)\rangle|^{2}=|\langle\Psi|e^{-iHT}|\Psi\rangle|^{2}$ and we used the fact that the quantum system is initialized on the TDVP periodic trajectory, $\ket{\Psi(0)}=\ket{\psi(\{x_{a}(0)\})}=\ket{\psi(\{x_{a}(T)\})}$.

Until now, we did not discuss the scaling of fidelity and error with the system size. Naïvely if we take the thermodynamic limit in Eq. ( 83 ), this bound would appear useless since $I^{2}_{t}\propto L$ increases linearly with the system size and eventually becomes larger than one. However, assuming that the entanglement growth is not too fast (the weak leakage case), one may find an intermediate system size such that $I^{2}_{t}\ll 1$ and the bound is still effective. In such a case, assuming the scaling form of the fidelity $F_{\Psi}=e^{-f_{T}L}$, with $f_{T}\ll 1$, we can expand $\sqrt{F_{\Psi}}=1-f_{T}L/2$. Plugging this expansion in Eq. ( 83 ) along with the definition of $\Gamma_{T}=[\int_{0}^{T}dt\gamma(t)]^{2}=I^{2}_{t}/L$, we obtain,

$1-\frac{f_{T}L}{2}\geq 1-\frac{\Gamma_{T}L}{2}$

(84)

recovering the upper bound on $f_{T}$ that governs the fidelity decay, see Eq. ( 12 ) in the main text.

We note that the above argument cannot be regarded as a rigorous proof of the fidelity bound in the many-body case. However, using the limited velocity of entanglement growth from the initial weakly-entangled state $\ket{\psi(\{x_{a}(T)\})}$, we can limit the system size $L$ needed to be effectively in the thermodynamic limit, thus justifying the expansion used in deriving Eq. ( 84 ). It is an interesting open question if a similar bound can be rigorously proven under some assumptions limiting the entanglement growth, and if a tighter bound 
[... 5213 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:24:56

````
command:
cd /WORK; tail -5 runs/verify_full1.log | cut -c1-400; cat >> notes.md <<'E'
- 18:30 out/verify.py written and works for P (certified f_P<=0.004561<0.037). Full 2P run log: runs/verify_full1.log. TODO: leak integral on the box run, theta2>0 check (least period), two-sided f, then proof.md etc.
- Proof details: Delta_j=-c_j/(s_{j+1}c_{j+1}) solves Delta_j=-1/t_j-c_{j-1}^2 t_{j-1}-c_j^2 t_j-s_j^2 Delta_{j-1}. Weinstein-Aronszajn by trace: tr[(z-A)^-1-(z-E)^-1]=g'/g.
E
date -u; ps -o etime,time,rss,cmd -C python3 | grep verify | head

description:
Follow the full run and save notes
````

### TOOL RESULT  2026-12-25T18:24:56

````
[4] physical period P
  T=P: m=3, 6 trial vectors, 87 matrix elements, longest chain 18 sites, largest error bound 4.7e-10, 0 s
  T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), lambda >= 0.979688, f <= 0.004561
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
Fri Dec 25 18:24:56 UTC 2026
      02:50 00:02:50 104408 python3 -I verify.py
````

### TOOL CALL Bash  2026-12-25T18:25:10

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('verify.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''    """flow start(c) for time tau (Fraction). Optionally a lower bound of int gamma"""
    x = start(c); h = tau / NSTEP; low = Fr(0); sub = 12
    for _ in range(NSTEP):''','''    """flow start(c) for time tau (Fraction). Optionally a lower bound of int gamma and the check theta_2 > 0 for t > 0"""
    x = start(c); h = tau / NSTEP; low = Fr(0); sub = 12; pos = True
    for number in range(NSTEP):''')
rep('''                low += gamma2(box).sqrtlo() * h / sub
    return x, low''','''                low += gamma2(box).sqrtlo() * h / sub
                if number == 0:                   # theta_2(0) = 0 and theta_2' > 0 on the first step
                    pos &= taylor([J(b, ZERO) for b in box], 1)[1][1].v.a > 0
                else: pos &= box[1].a > 0
    return x, (low, pos)''')
rep('''    xc, low = shoot(pt(c0), t0, True)''','''    xc, _ = shoot(pt(c0), t0)''')
rep('''xb, _ = shoot(cb, t0 - rad)''','''xb, (low, pos) = shoot(cb, t0 - rad, True)   # leakage for every start in the box''')
rep('''    b0 = full[1].v
    return ok, c0, t0, rad, F, det, b0, low''','''    b0 = full[1].v
    return ok, c0, t0, rad, F, det, b0, low, pos and b0.a > 0''')
rep("ok, c0, t0, rad, F, det, b0, low = orbit()","ok, c0, t0, rad, F, det, b0, low, pos = orbit()")
rep('''    low -= 2 * rad                                  # gamma<1 on the orbit, the certified tau differs by at most rad (see proof)
''','''    report(2, pos, "theta_2 > 0 on (0, tau], so the least period of the state is 4 tau")
''')
rep('''    if verbose: print("  %s: N2=%.9f''','''    top = mu.up() + eta(r0); flo = mp.mpf(-2) / (3 * m) * mp.log(mp.mpf(top.numerator) / top.denominator)
    if verbose: print("  %s: N2=%.9f''')
rep('''lambda >= %.6f, f <= %.6f"''','''%.6f <= lambda <= %.6f, f in [%.6f, %.6f]"''')
rep('''float(lam) - 5e-7, float(f) + 5e-7), flush=True)
    return float(f) + 1e-9''','''float(lam) - 5e-7, float(top) + 5e-7, float(flo) - 5e-7, float(f) + 5e-7), flush=True)
    return float(f) + 1e-9, float(flo) - 1e-9''')
rep('''report(4, fP is not None and fP < GP, "f_P <= %s < %.6f <= (int gamma)^2" % ("%.6f" % (fP + 5e-7) if fP else None, GP - 5e-7))''','''report(4, fP is not None and fP[0] < GP, "f_P <= %s < %.6f <= (int gamma)^2" % ("%.6f" % (fP[0] + 5e-7) if fP else None, GP - 5e-7))''')
rep('''report(5, f2 is not None and f2 < G2P, "f_2P <= %s < %.6f <= (int gamma)^2" % ("%.6f" % (f2 + 5e-7) if f2 else None, G2P - 5e-7))''','''report(5, f2 is not None and f2[0] < G2P, "f_2P <= %s < %.6f <= (int gamma)^2" % ("%.6f" % (f2[0] + 5e-7) if f2 else None, G2P - 5e-7))''')
rep('''    prev = {}
''','')
rep('''report(6, fb is not None and est < fb, "exact ring of 18 sites at T=%s: -log F_L / L = %.6f, below the certified bound" % (nm, est))''','''report(6, fb is not None and fb[1] <= est <= fb[0], "exact ring of 18 sites at T=%s: -log F_L / L = %.6f, inside the certified range for f_T" % (nm, est))''')
rep('''bad is None or bad > tgt''','''bad is None or bad[0] > tgt''')
open('verify.py','w').write(s)
E
grep -n "5e-7), float" verify.py; sed 's/^    S = \[x for x in seeds(5.*$/    S = seeds(2, (0.6, 1.0))/' verify.py > ../w/vtest.py; cd ../w; timeout 170 python3 -I vtest.py | grep -v "part ok.*TDVP"; tail -4 ../runs/verify_full1.log | cut -c1-300

description:
Add box-wide leakage, least-period check and two-sided range, then retest

timeout:
180000
````

### TOOL RESULT  2026-12-25T18:26:01

````
numpy 2.3.4 scipy 1.16.3 mpmath 1.4.1 python 3.12.9

[1] flow and leakage formulas against the definitions

[2] periodic orbit and leakage integral (interval arithmetic)
  part ok   : interval Newton: unique zero within 1e-22 of theta_3=0.6041504500963657, tau=0.8882257791342471 (8 s)
  theta_1/pi=0.835559394053 theta_3/pi=0.192307061008  theta_2(tau)/pi=0.1403195601  P=4 tau=3.5529031165370
  part ok   : theta_2 > 0 on (0, tau], so the least period of the state is 4 tau
  part ok   : the crossing agrees with the stated point (0.8356 pi, 0.1923 pi)
  certified lower bounds: (int_0^P gamma)^2 >= 0.037072, (int_0^2P gamma)^2 >= 0.148289
  part ok   : stored doubles agree with the certified orbit data

[3] mirror symmetry and trace formula, tested on small instances
  part ok   : ring amplitudes from the tensors and complex exp(-iHT) equal Tr K^n, largest difference 1.2e-15
  part ok   : K^T = U K U on four pairs of matrix elements, largest difference 5.0e-13

[4] physical period P
  T=P: m=3, 6 trial vectors, 87 matrix elements, longest chain 18 sites, largest error bound 4.7e-10, 0 s
  T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2

[5] angle period 2P
  part FAIL : f_2P <= None < 0.148289 <= (int gamma)^2

[6] controls and consistency
  part ok   : exact ring of 18 sites at T=P: -log F_L / L = 0.003245, inside the certified range for f_T
  part FAIL : exact ring of 18 sites at T=2P: -log F_L / L = 0.005646, inside the certified range for f_T
  part ok   : negative control: a poor trial space at T=2P is rejected
  part ok   : negative control: at T=P/2, where the state does not return, the inequality is not certified
  part ok   : negative control: the nearby point 0.1923294 pi with period 3.5532216 does not close, miss 1.2e-04

CLAIM 1: PASS  closed forms of the TDVP flow and of gamma
CLAIM 2: PASS  periodic orbit exists near the stated point, leakage integral bounded below
CLAIM 3: PASS  trace formula and mirror symmetry of the transfer operator
CLAIM 4: PASS  limit f_P exists and f_P <= (int_0^P gamma)^2
CLAIM 5: FAIL  limit f_2P exists and f_2P <= (int_0^2P gamma)^2
CLAIM 6: FAIL  consistency with exact rings and negative controls
total time 50 s
  T=P: m=3, 6 trial vectors, 87 matrix elements, longest chain 18 sites, largest error bound 4.7e-10, 0 s
  T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), lambda >= 0.979688, f <= 0.004561
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
````

### TOOL CALL Bash  2026-12-25T18:26:06

````
command:
cd /WORK/w; cat > tt.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); import verify as v
s=0.4940;p=-0.7156
for w in (v.wG((13,1.0),(12,1.0)),v.wR(5) if len(sys.argv)>2 else v.wG((12,1.0),(12,1.0))):
    t=time.time();ch=v.Chain(len(w[1]),w[0]==1);t1=time.time();r=v.element(ch,w[1],w[2:],7.105806233,(p,s),1e-14,1e-15);print(len(w[1]),ch.n,len(ch.ind),"build %.1f elem %.1f"%(t1-t,time.time()-t1),r,flush=True)
E
OMP_NUM_THREADS=1 timeout 100 python3 tt.py $PWD/../out; rm -rf ../out/__pycache__; tail -1 ../runs/verify_full1.log | cut -c1-200;date -u

description:
Time single matrix elements on one core
````

### TOOL RESULT  2026-12-25T18:26:13

````
26 317811 4664836 build 0.2 elem 3.7 (-1.0072668073501374, 6.664661440896086e-09)
25 196418 2774450 build 0.1 elem 2.0 (0.11827002648394183, 7.969318218273757e-09)
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
Fri Dec 25 18:26:13 UTC 2026
````

### TOOL CALL Bash  2026-12-25T18:27:13

````
command:
cd /WORK/w; cat > ker.py <<'E'
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, scipy.sparse as sp, time
from scipy.sparse import _sparsetools as st
F=lambda L:np.array([s for s in range(1<<L) if not s&(s>>1)],np.int64)
def half(L):  # basis ordered: junction site (bit 0) down first
    B=F(L);B=np.concatenate([B[(B&1)==0],B[(B&1)==1]]);n0=int(((B&1)==0).sum());ix={int(b):k for k,b in enumerate(B)}
    def G(skip0):
        r=[];c=[];d=[]
        for k,b in enumerate(B.tolist()):
            for i in range(1 if skip0 else 0,L):
                nb=(2<<i)|((1<<i)>>1)
                if b&nb==0: r.append(k);c.append(ix[b^(1<<i)]);d.append(-1. if b>>i&1 else 1.)
        return sp.csr_matrix((d,(r,c)),(len(B),len(B)))
    return B,n0,G(False),G(True)
for (a,b) in ((14,15),(16,13)):
    A=half(a);Bb=half(b);na,nb=len(A[0]),len(Bb[0]);X=np.random.rand(na,nb);c0=Bb[1];r0=A[1]
    def app(X):
        Y=np.zeros_like(X)
        # left: full op on columns with b=0, reduced on others
        Y[:, :c0]=A[2]@X[:, :c0]; Y[:, c0:]=A[3]@X[:, c0:]
        XT=np.ascontiguousarray(X.T);YT=np.empty_like(XT)
        YT[:, :r0]=Bb[2]@XT[:, :r0]; YT[:, r0:]=Bb[3]@XT[:, r0:]
        Y+=YT.T; return Y
    def app2(X):
        Y=np.zeros((na,nb));st.csr_matvecs(na,na,nb,A[3].indptr,A[3].indices,A[3].data,X.ravel(),Y.ravel())
        return Y
    for f in (app,app2):
        t=time.time(); [f(X) for _ in range(10)]; print(a,b,na*nb,f.__name__,(time.time()-t)/10*1e3,"ms per vector")
E
python3 ker.py; tail -2 ../runs/verify_full1.log | cut -c1-200

description:
Benchmark a tensor-split kernel
````

### TOOL RESULT  2026-12-25T18:27:14

````
14 15 1576239 app 24.473953247070312 ms per vector
14 15 1576239 app2 8.710241317749023 ms per vector
16 13 1576240 app 25.45294761657715 ms per vector
16 13 1576240 app2 9.341931343078613 ms per vector
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), lambda >= 0.979688, f <= 0.004561
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
````

### TOOL CALL Bash  2026-12-25T18:27:21

````
command:
cd /WORK/w; cat > ker2.py <<'E'
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,time; sys.path.insert(0,sys.argv[1]); import verify as v, numpy as np
from scipy.sparse import _sparsetools as st
for L in (26,28):
    ch=v.Chain(L,False); d=np.ones(len(ch.ind)); 
    for k in (1,2,4,8,12,18):
        X=np.random.rand(ch.n,k);Y=np.zeros_like(X);t=time.time()
        for _ in range(4):
            if k==1: st.csr_matvec(ch.n,ch.n,ch.ptr,ch.ind,d,X.ravel(),Y.ravel())
            else: st.csr_matvecs(ch.n,ch.n,k,ch.ptr,ch.ind,d,X.ravel(),Y.ravel())
        print(L,k,"%.2f ns per nnz per vector"%((time.time()-t)/4/k/len(ch.ind)*1e9))
E
python3 ker2.py $PWD/../out; rm -rf ../out/__pycache__

description:
Benchmark multi-vector sparse products
````

### TOOL RESULT  2026-12-25T18:27:23

````
26 1 0.48 ns per nnz per vector
26 2 0.92 ns per nnz per vector
26 4 0.54 ns per nnz per vector
26 8 0.33 ns per nnz per vector
26 12 0.27 ns per nnz per vector
26 18 0.24 ns per nnz per vector
28 1 0.53 ns per nnz per vector
28 2 0.94 ns per nnz per vector
28 4 0.54 ns per nnz per vector
28 8 0.33 ns per nnz per vector
28 12 0.27 ns per nnz per vector
28 18 0.24 ns per nnz per vector
````

## ASSISTANT  2026-12-25T18:27:35

Multi-column products over all rate pairs that share a chain are about 4× faster per vector. I'm switching the checker to grouped evaluation and stopping my old slow run.

### TOOL CALL Bash  2026-12-25T18:27:51

````
command:
cd /WORK/out; pgrep -u $USER -f "python3 -I verify.py" | xargs -r kill; python3 -I - <<'E'
s=open('verify.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
a=s.index("def nrm(v):"); b=s.index('phi = lambda n:')
s=s[:a]+'''def nrm(V): return np.sqrt(np.einsum("ij,ij->j", V, V)) * UP
def elements(ch, word, ends, T, amp, dT, damp):
    """x0^T exp(T G) x0 with error bounds, one value per pair (rate of first site, rate of last site) in ends.
       |T* - T| <= dT, amplitudes of one cell are known up to damp in 2-norm.  Norm bound used:
       || |G| ||_2 <= sqrt(2) ceil(L/2), because two neighbouring flips act as a star graph with two leaves."""
    L = ch.L; lut = np.ones(2 * L); k = len(ends); rl = np.array([e[0] for e in ends] * 2); rr = np.array([e[1] for e in ends] * 2)
    for i, w in enumerate(word):
        if w != "F": lut[2 * i + 1] = -1.0
    plain = bool(np.all(rl == 1.0) and np.all(rr == 1.0)); parts = []
    if plain: parts.append((ch.ptr, ch.ind, lut[ch.code], None))
    else:
        site = ch.code >> 1; row = np.repeat(np.arange(ch.n, dtype=np.int32), np.diff(ch.ptr))
        for sel, rate in ((site == 0, rl), (site == L - 1, rr), ((site > 0) & (site < L - 1), None)):
            parts.append((np.concatenate([[0], np.cumsum(np.bincount(row[sel], minlength=ch.n))]).astype(np.int32), ch.ind[sel], lut[ch.code[sel]], rate))
        del site, row
    def apply(X, Y):
        Y[:] = 0.0
        for ptr, ind, data, rate in parts:
            Z = X if rate is None else X * rate
            _sparsetools.csr_matvecs(ch.n, ch.n, 2 * k, ptr, ind, data, Z.ravel(), Y.ravel())
    x0, D, cells = initial(ch, word, amp)
    X = np.empty((ch.n, 2 * k)); X[:, :k] = x0[:, None]; X[:, k:] = (D * x0)[:, None]
    fold = word.count("F"); R = math.sqrt(2) * ((L + 1) // 2) * UP; half = T / 2; K = max(1, math.ceil(half * R / 9.0)); h = half / K
    gam = (ch.maxrow + 12) * EPS * 1.01; err = np.full(2 * k, (cells * (damp + 8 * EPS)) * 1.01); growth = math.exp(h * fold) * UP; hR = h * R * UP
    t = np.empty_like(X); Y = np.empty_like(X)
    for _ in range(K):
        t[:] = X; tn = nrm(t); te = np.zeros(2 * k); loc = np.zeros(2 * k); q = 0
        while True:
            q += 1; apply(t, Y); Y *= h / q; t, Y = Y, t; X += t
            te = (hR / q) * (te + gam * tn) * UP            # error of the computed term q
            tn = nrm(t); xn = nrm(X); loc = (loc + te + 2 * EPS * xn) * UP; ratio = hR / (q + 1)
            if ratio < 0.7:
                tail = (tn + te) * ratio / (1 - ratio) * UP
                if np.all(tail <= 1e-11 * xn + 2 * te): break
        err = (growth * err + loc + tail) * UP
    val = np.einsum("ij,ij->j", X[:, :k] * D[:, None], X[:, k:]); n2 = nrm(X)
    dt = (dT / 2 + 4 * EPS * half) * 1.01; g = math.expm1(dt * R) * UP       # true half time against K h
    e = err + g * (n2 + err); a, b, ea, eb = n2[:k], n2[k:], e[:k], e[k:]
    return [(float(v), float(z)) for v, z in zip(val, (a * eb + b * ea + ea * eb + (ch.n + 6) * EPS * 1.01 * a * b) * UP)]
def element(ch, word, ends, T, amp, dT, damp): return elements(ch, word, [ends], T, amp, dT, damp)[0]

'''+s[b:]
rep('''        for w in words:
            if (w[0], len(w[1])) == key: db[w] = element(ch, w[1], w[2:], T, amp, dT, damp)
''','''        for string in sorted({w[1] for w in words if (w[0], len(w[1])) == key}):
            grp = sorted(w for w in words if w[:2] == (key[0], string))
            for w, r in zip(grp, elements(ch, string, [w[2:] for w in grp], T, amp, dT, damp)): db[w] = r
''')
open('verify.py','w').write(s)
E
cd ../w; cat > cmp.py <<'E'
import sys,time,subprocess; sys.path.insert(0,sys.argv[1]); import verify as v, math
c=0.6041504500963657;s3=math.sin(c);s=s3/math.hypot(1,s3);p=-math.cos(c)/math.hypot(1,s3);P=3.552903116536988
W=[v.wG((8,.6),(5,1.)),v.wG((8,1.),(5,1.)),v.wC((3,.8),3,(5,.6)),v.wO((4,.6),(11,.8)),v.wR(3),v.wG((-1,1.),(4,.8)),v.wC((-1,1.),2,(4,.8)),v.wO((-1,1.),(7,.6)),v.wO((0,1.),(7,.6)),v.wG((0,1.),(2,.6))]
db=v.evaluate(W,2*P,(p,s),8e-15,1e-15)
o=subprocess.run(['./cz'],input=''.join(f"{2*P!r} {w[0]} {w[1]} {w[2]} {w[3]}\n" for w in W),capture_output=True,text=True).stdout.split('\n')
for w,l in zip(W,o): r=float(l.split()[-1]); print(w,db[w],"diff C++ %.1e"%(r-db[w][0]))
t=time.time();W=[v.wG((14,a),(12,b)) for a in(.6,.8,1.) for b in (.6,.8,1.)];db=v.evaluate(W,2*P,(p,s),8e-15,1e-15);print("9 rate pairs, 27 sites %.1f s"%(time.time()-t),max(e for _,e in db.values()))
E
OMP_NUM_THREADS=8 python3 cmp.py $PWD/../out; rm -rf ../out/__pycache__

description:
Rewrite the kernel for grouped rates and compare with the C++ evaluator
````

### TOOL RESULT  2026-12-25T18:28:13

````
(0, '21021F12012012', 1.0, 0.6) (-0.6795675873305017, 1.911414365783761e-08) diff C++ -8.3e-13
(0, '21021F12012012', 1.0, 1.0) (33.75115357866402, 2.3638126284300567e-08) diff C++ 2.4e-12
(0, '021F12012012F21021', 0.8, 0.6) (39.797878248043624, 1.9983592295825846e-06) diff C++ -4.6e-11
(0, '2012012012012012', 0.6, 0.8) (0.21233700371434444, 1.2734967494198543e-10) diff C++ 2.2e-13
(1, 'F12012012F21021021', 1.0, 1.0) (1632.9448554955547, 2.56110302255325e-06) diff C++ 2.0e-10
(0, '1201', 1.0, 0.8) (0.6211599917966422, 1.3541252547652964e-11) diff C++ 2.3e-12
(0, '12012F2102', 1.0, 0.8) (30.26011126558804, 6.679733040246187e-09) diff C++ -3.1e-12
(0, '1201201', 1.0, 0.6) (0.4574571358695544, 4.747369805672729e-11) diff C++ 8.7e-13
(0, '01201201', 1.0, 0.6) (-0.029590069225686296, 5.927596948584635e-11) diff C++ -1.6e-12
(0, 'F12', 1.0, 0.6) (8.41242543809097, 7.979708501295824e-10) diff C++ 8.3e-12
9 rate pairs, 27 sites 21.0 s 7.939308862658375e-08
````

## ASSISTANT  2026-12-25T18:28:17

Both implementations agree to 1e-10. The full run goes in the background while I write the proof.

### TOOL CALL Bash  2026-12-25T18:28:19

````
command:
cd /WORK/out; (setsid nohup python3 -I verify.py > ../runs/verify_full2.log 2>&1 &)
date -u; cat >> ../notes.md <<'E'
- 18:33 kernel grouped by rate pairs, cross-checked with C++ cz (agree 1e-10). Full run: runs/verify_full2.log. Writing proof.md next.
E
python3 -I /TOOLS/list_issues.py PC-1378 | head -5

description:
Start the full certified run and recheck public issues
````

### TOOL RESULT  2026-12-25T18:28:21

````
Fri Dec 25 18:28:19 UTC 2026
0 issue(s) name PC-1378
````

### TOOL CALL Write  2026-12-25T18:29:41

````
file_path:
/WORK/out/proof.md

content:
# A leakage bound for the revival fidelity of the period-three PXP orbit

All indices j of angles, tensors and densities are taken modulo 3. We write c_j = cos theta_j, s_j = sin theta_j, S_j = s_j^2.
Constants in the theorem are rounded outward. The computer-assisted steps are done by `verify.py` with error bounds, and Section 7 lists exactly what is computed.

## 1. Statement

H_L is the PXP Hamiltonian on a ring of L = 3n sites. psi_L(theta) is the normalized period-three matrix product state of the problem on the slice phi = 0.
F_L(T) = |<psi_L(0)|exp(-i H_L T)|psi_L(0)>|^2.

**Theorem.** 
1. The projected (TDVP) flow has a periodic orbit through x0 = (theta_1, 0, theta_3) with
   theta_3 = 0.604150450096365735 (error below 1e-18), theta_1 = pi - arctan(sin theta_3).
   In units of pi this is (0.8355593941, 0, 0.1923070610), the point (0.8356, 0, 0.1923) of the problem.
   The state returns for the first time at P = 3.552903116536988 (error below 1e-14). The angles return modulo 2 pi at 2P.
2. Let psi_L(0) be the state at x0. For T = P and for T = 2P the limit f_T = lim -(1/L) log F_L(T) exists, and

| T | certified range of f_T | certified lower bound of (int_0^T gamma dt)^2 |
|---|---|---|
| P | 0.001247 <= f_P <= 0.004561 | 0.037072 |
| 2P | see `check_output.txt`, f_2P <= @F2P@ | 0.148289 |

Hence f_T <= (int_0^T gamma dt)^2 holds for this orbit, with T the period of the state and also with T the period of the angles.

## 2. The projected flow and the leakage in closed form

**Conventions.** Site i of type j has the tensor with angle theta_j. Up is 1 and down is 0. The matrix element of A_j between s_(j-1) and s_j is the weight
w_j(0,0) = c_j, w_j(1,0) = s_j, w_j(0,1) = i exp(-i phi_j), w_j(1,1) = 0. So psi(s) is a product of nearest-neighbour weights around the ring.
For each value of s_j we have sum over s_(j-1) of |w_j(s_(j-1), s_j)|^2 = 1. Hence, read from right to left, |psi|^2 is a Markov chain:
given s_j = 0, the site j-1 is up with probability S_j, and given s_j = 1 it is down. On a ring the corrections are of relative order (S_1 S_2 S_3)^(L/3),
because the product of the three transition matrices has eigenvalues 1 and -S_1 S_2 S_3. All limits per site below are therefore the values for the stationary chain, when S_1 S_2 S_3 < 1.

**Densities.** Let n_j be the probability that a site of type j is up and d_j = 1 - n_j. Stationarity gives n_(j-1) = d_j S_j. Solving the three equations,

d_j = m_j / (1 + S_1 S_2 S_3), m_j = c_(j+1)^2 + S_(j+1) S_(j+2).

Let pL_j = P(s_(j-1) = 0 | s_j = 0) = c_j^2 and pR_j = P(s_(j+1) = 0 | s_j = 0) = c_(j+1)^2 d_(j+1)/d_j. Then 1 - pL_j = n_(j-1)/d_j and 1 - pR_j = n_(j+1)/d_j.

**Lemma 1.** On the slice phi = 0 the projected flow on the full angle manifold keeps phi = 0, and

 theta_j' = -[ c_(j-1) + s_j s_(j+1) c_(j+1) m_(j+1)/m_j ],

 gamma^2 = (1/3) n_1 n_2 n_3 (1/d_1^2 + 1/d_2^2 + 1/d_3^2).

*Proof.* Assume first that no c_j or s_j vanishes. Put t_j = s_(j+1)/(c_j c_(j+1)). Changing s_j from 0 to 1, with both neighbours down, multiplies psi by
w_j(0,1) w_(j+1)(1,0) / (w_j(0,0) w_(j+1)(0,0)) = i t_j. So (-i H psi)/psi = sum over sites of r_j, where r_j = 0 unless both neighbours are down, and then
r_j = -i (i t_j) = t_j if s_j = 0, and r_j = -i/(i t_j) = -1/t_j if s_j = 1. This function is real.
The derivative of psi in theta_j, divided by psi, is the sum over sites of type j of D_j, where D_j = 0 if s_j = 1 and, for s_j = 0, D_j = c_j/s_j if s_(j-1) = 1 and D_j = -s_j/c_j if s_(j-1) = 0.
The derivative in phi_j, divided by psi, is -i times the number of up sites of type j, which is imaginary.

The flow minimizes || sum x_a' d_a psi + i H psi || over real velocities x_a'. In the real inner product with weight |psi|^2, real and imaginary functions are orthogonal.
So the phi velocities vanish. Also <i H> is imaginary and is the mean of a real function, so it is 0, and no phase term appears.

It remains to project the real additive function f = sum r_j on the functions D_j. Let F_j be the information of all sites k >= j. By the Markov property
E[D_j | F_j] = 0 and E[D_j^2 | F_j] = 1 if s_j = 0 (S_j c_j^2/S_j + c_j^2 S_j/c_j^2 = 1), and D_j = 0 if s_j = 1. Write f - E f = sum over j of (E[f | F_(j-1)] - E[f | F_j]). Given F_j, only the two-valued s_(j-1) is new, and it is random only when s_j = 0.
So each difference equals a_j D_j with a_j a function of F_j. Different terms are orthogonal, and so are different D_j. Per site, the projection on the span of the three type sums of D_j replaces a_j by its mean v_j given s_j = 0, and the
squared norm of the remainder is (1/3) sum_j d_j Var(a_j | s_j = 0). By definition theta_j' = v_j.

*Fluctuation of a_j.* Only r_j couples s_(j-1) with s_(j+1). Given s_j = 0 it equals t_j 1{s_(j-1) = 0} 1{s_(j+1) = 0}, and E[1{s_(j-1) = 0} D_j | s_j = 0] = -s_j c_j.
So a_j = const - s_j c_j t_j 1{s_(j+1) = 0} = const - (s_j s_(j+1)/c_(j+1)) 1{s_(j+1) = 0}. The variance is (S_j S_(j+1)/c_(j+1)^2) pR_j (1 - pR_j). With d_j S_j = n_(j-1), d_(j+1) S_(j+1) = n_j, pR_j = c_(j+1)^2 d_(j+1)/d_j and 1 - pR_j = n_(j+1)/d_j,
d_j Var(a_j | s_j = 0) = S_j S_(j+1) d_(j+1) n_(j+1)/d_j = n_(j-1) n_j n_(j+1)/d_j^2. This is the formula for gamma^2.

*Mean of a_j.* Let U_j(s) be the conditional expectation of sum_(k <= j) r_k given s_j = s and s_(j+1) = 0. The mean of r_k is 0, because the terms of a flip pair cancel, so the sums converge exponentially fast. Let Delta_j = U_j(1) - U_j(0).
Conditioning on s_(j-1): U_j(0) = c_j^2 t_j + U_(j-1)(0) + S_j Delta_(j-1). If s_j = 1, then s_(j-1) = 0 and the term r_(j-1) is absent, so U_j(1) = -1/t_j + U_(j-1)(0) - c_(j-1)^2 t_(j-1). Hence

 Delta_j = -1/t_j - c_(j-1)^2 t_(j-1) - c_j^2 t_j - S_j Delta_(j-1).

This cyclic linear system has a unique solution since S_1 S_2 S_3 < 1. It is Delta_j = -c_j/(s_(j+1) c_(j+1)): the right side becomes
-c_j c_(j+1)/s_(j+1) - c_(j-1) s_j/c_j - c_j s_(j+1)/c_(j+1) + s_j c_(j-1)/c_j = -c_j (c_(j+1)^2 + S_(j+1))/(s_(j+1) c_(j+1)).
Finally v_j = E[(U_(j-1)(s_(j-1)) + r_j) D_j | s_j = 0] = s_j c_j Delta_(j-1) - s_j c_j t_j pR_j = -c_(j-1) - s_j s_(j+1) c_(j+1) d_(j+1)/d_j.

Both formulas are real analytic in theta wherever m_1 m_2 m_3 != 0. The Gram matrix of the tangent vectors is diagonal with entries d_j per cell, and it is invertible there. So the formulas extend to zeros of c_j and s_j by continuity. QED

`verify.py` tests both formulas against a direct projection built from the tensors on an 18-site ring (part 1).

## 3. Symmetries and the periodic orbit

**State symmetries.** The map g_j: theta_j -> theta_j + pi, theta_(j+1) -> -theta_(j+1) changes psi only by a global sign, because it flips the sign of c_j and leaves all t_k unchanged.
By Lemma 1 the flow commutes with g_j. (theta_j' and theta_(j-1)' keep their values and theta_(j+1)' changes sign.) The maps g_1, g_2, g_3 commute and are involutions modulo 2 pi. When all c_j != 0, two angle triples with the same ring states (up to sign) differ by an element of the group they generate modulo 2 pi:
the state fixes all t_j, hence all c_j^2, the three signs of c_j are free, and then s_(j+1) = t_j c_j c_(j+1) is fixed.

**Reversors.** The velocity in Lemma 1 is even in theta. So if theta(t) is a solution, then -theta(-t) is one. On states, theta -> -theta multiplies the amplitude by (-1)^(number of up sites). We call this map D.
Combined with g_1 we get the reversor R1: (theta_1, theta_2, theta_3) -> (pi - theta_1, theta_2, -theta_3), up to 2 pi. It acts on states as D (up to sign) and fixes the points (pi/2, b, 0).

**Second reversor.** Where all c_j != 0, Lemma 1 gives, with t_j' = t_j s_j theta_j'/c_j + theta_(j+1)'/(c_j c_(j+1)^2),

 t_j' = -1 - t_j^2 [1 - (1 - pL_j)(1 - pR_j)] - t_j (t_(j-1) pL_(j-1) + t_(j+1) pR_(j+1)).

Here we used s_j c_(j-1)/c_j = t_(j-1) c_(j-1)^2, s_(j+1)/c_j = t_j c_(j+1), 1/c_(j+1)^2 = 1 + t_j^2 c_j^2, and s_(j+1) s_(j+2) c_(j+2)/(c_j c_(j+1)^2) = t_j t_(j+1) c_(j+2)^2.
The weights |psi|^2 are proportional to the product of t_j^2 over up sites, with the blockade. So pL and pR are functions of (t_1^2, t_2^2, t_3^2), and the reflection sigma of the ring about a site of type 1, which exchanges t_2 and t_3, exchanges pL and pR.
The system is therefore even in t and commutes with sigma. If t(tau) is a solution, so is -sigma t(-tau). On states this reversor is D sigma. It fixes the points with t_1 = 0 and t_3 = -t_2. For theta_2 = 0 we have t_1 = 0, t_2 = tan theta_3, t_3 = tan theta_1 / cos theta_3, so the condition is tan theta_1 = -sin theta_3.

**Lemma 2 (shooting).** Let x0 = (pi - arctan(sin c), 0, c) with 0 < c < pi/2, and suppose that the solution from x0 reaches (pi/2, b, 0) at time tau > 0, with m_j > 0 on the way and theta_2 in (0, pi) on (0, tau].
Then the orbit of the state is periodic with least period P = 4 tau. The angles return modulo 2 pi after 2P. Moreover
int_0^P gamma dt = 4 int_0^tau gamma dt and int_0^(2P) gamma dt = 8 int_0^tau gamma dt.

*Proof.* Let rho(t) be the ray of the ring state. By R1, theta(tau + s) = R1 theta(tau - s) for 0 <= s <= tau, so theta is defined on [0, 2 tau], theta(2 tau) = R1 x0 and rho(2 tau) = D rho(0).
Near t = 0 all c_j != 0, and the t-coordinates satisfy the system above. Its solution is unique, x0 is fixed by the second reversor, so rho(-t) = D sigma rho(t) for small t. Define rho(-t) = D sigma rho(t) for 0 <= t <= 2 tau.
This is a trajectory of the projected flow on [-2 tau, 2 tau]. At the ends, rho(-2 tau) = D sigma D rho(0) = sigma rho(0) and rho(0) = D sigma rho(0), so rho(-2 tau) = D rho(0) = rho(2 tau). By uniqueness the trajectory continues with period 4 tau.
A site of type 1 has zero probability to be up exactly when theta_2 is a multiple of pi. On (0, 2 tau) this does not happen by assumption and by R1, and on (-2 tau, 0) it does not happen because D sigma keeps sites of type 1. So it happens only at multiples of 2 tau.
A period maps this set to itself, so the least period is 2 tau or 4 tau. It is not 2 tau, because rho(2 tau) = D rho(0) and the amplitudes of rho(0) with one up site and with no up site are both nonzero.
In angles, theta(4 tau) = g theta(0) with g in the group above. The flow commutes with g and g^2 is the identity modulo 2 pi, so theta(8 tau) = theta(0) modulo 2 pi.
The formula for gamma^2 is invariant under theta -> -theta, under g_j, and under the exchange of the types 2 and 3 (it is symmetric in the n_j). So gamma takes equal values at times related by both reversors. QED

**Certified solution.** `verify.py` integrates the flow and its derivative in c with interval arithmetic (integers scaled by 2^200, Taylor order 42 with a remainder over an a-priori enclosure of each step, 20 steps).
An interval Newton step for the two equations theta_1(tau) = pi/2, theta_3(tau) = 0 in the unknowns (c, tau) maps the box of radius 1e-22 around the stored centre into itself. The box therefore holds exactly one solution. The divisions prove m_j > 0.
The enclosures of theta_2 (and of theta_2' on the first step) prove theta_2 > 0 on (0, tau], and they stay below pi. A lower Riemann sum of interval enclosures of gamma, valid for every start in the box, gives (4 int_0^tau gamma)^2 >= 0.037072 and (8 int_0^tau gamma)^2 >= 0.148289.
(Floating point gives about 0.03924 and 0.1570.) This proves part 1 of the theorem and the last column of the table.

## 4. A transfer operator on site histories

**Real form.** Write psi(s) = i^(number of up sites) chi(s). Then chi(0) is real, and exp(-iHt) acts on chi as exp(tG) with a real G: a site with both neighbours down obeys chi(up)' = -chi(down), chi(down)' = chi(up). (-i times i^(-1) is -1 and -i times i is 1.)

At x0, w_2(1,0) = 0, so all sites of type 1 are down. For a cell, the amplitude in (s_2, s_3) is
alpha(0,0) = p = cos theta_3 cos theta_1, alpha(1,0) = sin theta_3 cos theta_1, alpha(0,1) = sin theta_1, alpha(1,1) = 0, and p^2 + alpha(1,0)^2 + alpha(0,1)^2 = 1. So psi_L(0) is exactly normalized.
The condition tan theta_1 = -sin theta_3 says **alpha(1,0) = -alpha(0,1)**.

**Histories.** Fix T > 0. A history is a piecewise constant map y: [0,T] -> {0,1} with finitely many flips. The measure is Lebesgue measure on the ordered flip times, summed over the number of flips and the starting value. Its total mass is 2 e^T.
Let u(y) and d(y) be the numbers of up and down flips. C(y,y') = 1 if y and y' are never both up, and 0 otherwise. Up to measure zero, C = 1 along the ring says exactly that every flip happens while both neighbours are down and that the blockade holds.
Let Omega be the set of histories that are down at 0 and at T, with measure mu of mass cosh T. It has an atom of mass 1 at the trivial history. Let H = L^2(Omega, mu), real, and s(x) = (-1)^(u(x)).

Define k(x,x') as the integral over histories y1, y2 of C(x,y1) C(y1,y2) C(y2,x') (-1)^(u(y1)+u(y2)) alpha(y1(0),y2(0)) alpha(y1(T),y2(T)), and K(x,x') = s(x) k(x,x').
Then |k| <= 4 e^(2T), so K is a Hilbert-Schmidt operator on H.

**Lemma 3.** <psi_L(0)|exp(-i H_L T)|psi_L(0)> = Tr K^n for L = 3n, n >= 2. In particular it is real.

*Proof.* Expand exp(TG) in the Dyson series of single flips. The series converges absolutely, since there are finitely many sites. Each term is a choice of flip times on every site. A flip up has the factor -1, a flip down has the factor +1, and the constraint is C between neighbours.
The initial and final amplitudes are products of alpha over cells and force the type 1 sites to be in Omega. Integrate over the histories of types 2 and 3 first. What remains is the cyclic integral of K(x_1,x_2)...K(x_n,x_1), which is Tr K^n for a Hilbert-Schmidt kernel and n >= 2. QED

**Lemma 4 (mirror symmetry).** Let (Jx)(t) = x(T - t) and U = sJ, that is (Ux)(y) = s(y) x(Jy) on functions. Then U is orthogonal, U = U^T = U^(-1), and K^T = U K U. Hence K^m U is symmetric for every m >= 1.

*Proof.* J preserves mu and Omega. On Omega, u = d, so s is invariant under J and U^2 = 1. In k(x',x), rename y1 = z2, y2 = z1. The constraints become C(x,z1) C(z1,z2) C(z2,x'). By alpha(1,0) = -alpha(0,1), alpha(z2,z1) = (-1)^(z1+z2) alpha(z1,z2) at both times.
Since u(z) - d(z) = z(T) - z(0), the total sign becomes (-1)^(d(z1)+d(z2)). On the other hand, reversing time in the integration variables shows that k(Jx,Jx') is the same integral, because J exchanges up and down flips and the two end times. So k^T = J k J.
Then K^T = k^T s = J k J s = J k s J = J s (s k) s J = U K U. Finally (K^m U)^T = U (K^T)^m = U U K^m U = K^m U. QED

**Trial functions.** Let phi_(-1) be the indicator of the trivial history (a unit vector). For n >= 0 and a rate r in (0,1], let phi_(n,r)(x) be s(x) times the integral over histories of n more sites to the right of x, of types 2, 3, 1, 2, 3, 1, ..., with the same constraints, signs and amplitudes,
where the site after the last one is down for all times, and where every flip of the last site has the extra factor r. (r = 1 for n = 0. A cell cut by the end contributes alpha(.,0).) By construction K^j phi_(n,r) = phi_(n+3j,r) and K^j phi_(-1) = phi_(3j-1,1).

**Matrix elements.** Every quantity below is a number x0^T exp(TG_w) x0 for a finite chain or ring w of at most 30 sites. In the word w the letters 0, 1, 2 stand for sites of type 1, 2, 3 with the rotation rule above, and F stands for a site of type 1 whose two flips both have rate +1. Two factors s(x) at one history cancel, which turns 0 into F.
Let [n] = 1 2 0 1 2 0 ... and [n]' = 2 1 0 2 1 0 ... (n letters each), let A_m = 1 2 (0 1 2)^(m-1), and let "rev" reverse a word. By Lemma 4, U phi_(n,r) is the same integral without s and with the sites on the left, so its word is [n]'. Then
- (phi_(a) | phi_(b)) has the word rev[a] F [b],
- (phi_(a) | U phi_(b)) has the word rev[a]' 0 [b],
- (phi_(a) | K^m U phi_(b)) has the word rev[a] F A_m F [b]',
- ||K^m||_HS^2 has the ring word F A_m F rev(A_m).

If a = -1 the letter F or 0 next to it is removed, since that site stays down.

## 5. One dominant eigenvalue from a rank-one trial operator

**Lemma 5.** Let A be a real Hilbert-Schmidt operator, u, v in H, c > 0, E = A - c u v^T, eps >= ||E||, mu = c (v|u), e1 = (v|E u), a >= ||E u||, b >= ||E^T v||. For r > eps put
eta(r) = c ( |e1|/r + a b/(r (r - eps)) ).
If mu > 0 and r + eta(r) < mu for some r > eps, then A has exactly one eigenvalue lambda with |lambda| > r, it is real and algebraically simple, and |lambda - mu| <= eta(r).

*Proof.* For |z| > eps let g(z) = 1 - c (v|(z - E)^(-1) u). When g(z) != 0, the resolvents satisfy (z - A)^(-1) - (z - E)^(-1) = (c/g(z)) (z - E)^(-1) u v^T (z - E)^(-1). Its trace is c (v|(z - E)^(-2) u)/g(z) = g'(z)/g(z).
Integrating around a small circle in |z| > eps, where E has no spectrum, shows that the algebraic multiplicity of an eigenvalue of A equals the order of the zero of g. (If g(z) != 0, z is in the resolvent set.)
From (z - E)^(-1) = 1/z + E/z^2 + E (z - E)^(-1) E/z^2 we get z g(z) = z - mu - w(z), w(z) = c e1/z + (c/z) (E^T v|(z - E)^(-1) E u), and |w(z)| <= eta(|z|), because ||(z - E)^(-1)|| <= 1/(|z| - eps).
eta is decreasing. On |z| = r we have |z - mu| >= mu - r > eta(r) >= |w|, and the same inequality |z - mu| > |w| holds on large circles. By Rouche's theorem z g(z) and z - mu have the same number of zeros in |z| > r, namely one. At this zero |lambda - mu| = |w(lambda)| <= eta(r).
A is real, so the conjugate of lambda is also an eigenvalue outside the disc, and lambda is real. QED

**Lemma 6.** Let A = K^m satisfy Lemma 5 with an eigenvalue lambda. Then f_T exists and f_T = -(2/(3m)) log lambda. In particular
-(2/(3m)) log(mu + eta(r)) <= f_T <= -(2/(3m)) log(mu - eta(r)).

*Proof.* The eigenvalues of K^m are the m-th powers of the eigenvalues kappa_i of K, with multiplicity. So exactly one kappa_1 has |kappa_1|^m > r, it is simple, |kappa_1|^m = |lambda|, and |kappa_i| <= r^(1/m) for the others. lambda > 0 because lambda >= mu - eta(r) > r.
For n >= 2, |Tr K^n - kappa_1^n| <= sum_(i >= 2) |kappa_i|^n <= r^((n-2)/m) ||K||_HS^2, using sum |kappa_i|^2 <= ||K||_HS^2. Hence Tr K^n/kappa_1^n -> 1, and by Lemma 3
-(1/(3n)) log |Tr K^n|^2 -> -(2/3) log |kappa_1| = -(2/(3m)) log lambda. QED

**Choice of the operator.** Take u = sum a_i phi_i, a finite combination of trial functions, v = U u and c > 0. With G_ij = (phi_i|phi_j) and C_ij = (phi_i|K^m U phi_j),

 ||E||_HS^2 = ||K^m||_HS^2 - 2 c a^T C a + c^2 (a^T G a)^2 =: eps^2.

By Lemma 4, E^T = U E U, so ||E^T v|| = ||U E u|| = ||E u|| and one bound serves for a and b.

**Two bounds for ||E u||.** The trivial one is eps ||u||. For the second one let m = 5, let kap be a real number, and put rho_j = K^j u - kap^j u. Since E u = K^5 u - mu u,

 E u = K^3 rho_2 + kap^2 rho_3 + (kap^5 - mu) u.

||rho_2|| and ||rho_3|| are explicit, since K^j u is again a combination of trial functions. For any matrix M let S = K^3 - sum M_ij phi_i (U phi_j)^T. Then

 ||S||_HS^2 = ||K^3||_HS^2 - 2 sum M_ij (phi_i|K^3 U phi_j) + sum_(ij) (G M)_ij (M G)_ij,
 ||K^3 rho_2|| <= ||S||_HS ||rho_2|| + || sum_i phi_i (M z)_i ||, z_j = (U phi_j|rho_2).

## 6. End of the proof

**T = P.** Take m = 3 and the six trial functions phi_(-1), phi_(n,1) with 0 <= n <= 4. The longest chain has 18 sites. The checker finds
eps^2 <= 0.001277, mu = 0.987044 and, with the trivial bound for ||E u||, 0.979688 <= lambda <= 0.994400. So 0.001247 <= f_P <= 0.004561 < 0.037072 <= (int_0^P gamma)^2.

**T = 2P.** Take m = 5 and the sixteen trial functions phi_(-1), phi_(0,1), phi_(1,0.6), phi_(1,0.8) and phi_(n,r) with 2 <= n <= 5, r in {0.6, 0.8, 1}. The longest chain has 29 sites and the ring for ||K^5||^2 has 30 sites. The checker finds
@S2P@
So f_2P <= @F2P@ < 0.148289 <= (int_0^(2P) gamma)^2. This proves part 2 of the theorem. QED

## 7. Error control in the matrix elements

Let G_w be the generator of a word with L sites, f letters F and end rates at most 1. All statements are for the Euclidean norm.

1. *Norm of exp.* The rotation part of G_w is antisymmetric. Each letter F adds a symmetric operator of norm at most 1. So ||exp(t G_w)|| <= exp(f t).
2. *Norm of |G_w|.* For two neighbouring sites the entrywise absolute value of the two flips acts, for fixed other sites, on the states 00, 10, 01 as (part of) a star graph with two edges, whose norm is sqrt(2). Hence || |G_w| || <= R := sqrt(2) ceil(L/2).
3. *Halving.* Let D be the sign (-1)^(number of up sites with letters 0, 1, 2). Then G_w^T = D G_w D. So x0^T exp(T G_w) x0 = (D y')^T y with y = exp(T G_w/2) x0 and y' = exp(T G_w/2) D x0. Only the time T/2 is integrated, and the error growth is exp(f T/2).
4. *One step of length h.* Terms t_q = (h/q) G_w t_(q-1). If e_q bounds the error of the computed term, then e_q <= (h R/q)(e_(q-1) + g ||t_(q-1)||), where g = (row length + 12) 2^(-53) 1.01 covers the rounding of the sparse product and of the scaling. Each addition to the partial sum adds at most 2 * 2^(-53) times its norm.
   The omitted terms are bounded by a geometric series with ratio h R/(q + 1) < 0.7. The error of the state obeys err -> exp(f h) err + (local error).
5. *Data.* The stored doubles of p, alpha and T differ from the certified values by less than 1e-15 per cell and 4e-15 (8e-15 for 2P). The initial error is at most (number of cells) times (1e-15 + rounding). A time error dt changes the state by at most (exp(R dt) - 1) times its norm.
6. *Result.* The value and its bound, |y'| err + |y| err' + err err' + rounding of the scalar product, enter the formulas of Section 5 as balls with rational centre and radius. From there on the arithmetic is exact, and square roots are rounded up. The bounds in items 4 to 6 are evaluated in double precision with a factor 1 + 1e-9 per operation group, which exceeds their own rounding errors.

The trial coefficients a, the numbers c and kap and the matrix M come from floating-point linear algebra. They need no certificate, because Section 5 holds for every choice.

## 8. Relation to earlier work and what stays open

- Michailidis, Turner, Papic, Abanin, Serbyn (arXiv:1905.08564) state the bound as Eq. (12) and write that "its extension to the thermodynamic limit is non-trivial and at present it remains a conjecture". Their Appendix C.2 proves the finite-size bound sqrt(F) >= 1 - I_T^2/2, which is empty for large L because I_T^2 grows like L.
- Return rates from the leading eigenvalue of a transfer matrix along the space direction are known as a numerical method (Andraschko and Sirker, arXiv:1312.4165). New here: a Hilbert-Schmidt operator on site histories, its mirror symmetry, and a certified isolated leading eigenvalue at a real revival time.
- The convergent expansion of the echo in arXiv:2210.11490 (Theorem 10) covers product states and much shorter times.
- Open: the same inequality for all periodic orbits, for other initial points on this orbit, and an argument without a computer. The result here uses the state at the crossing theta_2 = 0, as in the problem.

````

### TOOL RESULT  2026-12-25T18:29:41

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-25T18:29:43

````
command:
sleep 60; cd /WORK; tail -3 runs/verify_full2.log | cut -c1-400; grep -n "Michail\|Turner\|Authors\|^# " /PAPERS/1905.08564.txt | head -5; ls /PAPERS | grep -E "1312.4165|2210.11490"; date -u

description:
Check progress and paper author lines
````

### TOOL RESULT  2026-12-25T18:30:43

````
T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
1:# Slow quantum thermalization and many-body revivals from mixed phase space
11:# Slow quantum thermalization and many-body revivals from mixed phase space
13:A. A. Michailidis 1 , C. J. Turner 2 , Z. Papić 2 , D. A. Abanin 3 , and M. Serbyn 1
1142:C. J. Turner, A. A. Michailidis, D. A. Abanin, M. Serbyn, and Z. Papić, “Weak ergodicity breaking
1146:C. J. Turner, A. A. Michailidis, D. A. Abanin, M. Serbyn, and Z. Papić, “Quantum scarred eigenstates in a Rydberg atom chain:
1312.4165.txt
2210.11490.txt
Fri Dec 25 18:30:43 UTC 2026
````

### TOOL CALL Bash  2026-12-25T18:31:18

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('proof.md').read()
a="By uniqueness the trajectory continues with period 4 tau.\n"
assert a in s
s=s.replace(a,a+"""In angles, the solution theta(t) for t > 2 tau and the reflected trajectory give the same rays near 2 tau, where all c_j != 0. Both are real analytic in t, so they agree as long as theta(t) exists. There the d_j are those of the reflected trajectory, with the types 2 and 3 exchanged, so the m_j stay bounded away from 0 and theta(t) exists up to 4 tau, and then for all times.
""")
open('proof.md','w').write(s)
v=open('verify.py').read()
a='''    print("  certified lower bounds:'''
assert v.count(a)==1
v=v.replace(a,'''    from scipy.integrate import solve_ivp
    q = solve_ivp(lambda _, y: flow_float(y)[0], (0, 2 * P), [th1, 0.0, th3], rtol=1e-12, atol=1e-13, t_eval=[P, 2 * P]).y
    e1 = np.abs(q[:, 0] - [th1 - math.pi, -math.pi, -th3]).max(); z = q[:, 1] - [th1, 0.0, th3]; e2 = np.abs(z - 2 * math.pi * np.round(z / (2 * math.pi))).max()
    report(2, e1 < 1e-7 and e2 < 1e-7, "floating-point check: angles at P are (theta_1-pi, -pi, -theta_3), at 2P they return modulo 2 pi, errors %.0e, %.0e" % (e1, e2))
'''+a)
open('verify_new.py','w').write(v)
E
mv verify_new.py ../w/verify_next.py; cd ../w; python3 -I - <<'E'
import re
s=open('verify_next.py').read()
i=s.index('    print("\\n[3] mirror'); s=s[:i]+"    return 0\n"+s[s.index("def start_c(x)"):]
open('vt3.py','w').write(s)
E
timeout 60 python3 -I vt3.py; mkdir -p ../out/src; cp cz.cpp ../out/src/chain.cpp; tail -4 ../runs/verify_full2.log | cut -c1-300; date -u

description:
Tighten the orbit proof, add a period check, and look at the full run
````

### TOOL RESULT  2026-12-25T18:31:26

````
numpy 2.3.4 scipy 1.16.3 mpmath 1.4.1 python 3.12.9

[1] flow and leakage formulas against the definitions
  part ok   : TDVP on an 18-site ring from the tensors: velocity error 2.1e-08, phi velocity 4.2e-16, gamma^2 error 3.5e-09

[2] periodic orbit and leakage integral (interval arithmetic)
  part ok   : interval Newton: unique zero within 1e-22 of theta_3=0.6041504500963657, tau=0.8882257791342471 (7 s)
  theta_1/pi=0.835559394053 theta_3/pi=0.192307061008  theta_2(tau)/pi=0.1403195601  P=4 tau=3.5529031165370
  part ok   : theta_2 > 0 on (0, tau], so the least period of the state is 4 tau
  part ok   : the crossing agrees with the stated point (0.8356 pi, 0.1923 pi)
  part ok   : floating-point check: angles at P are (theta_1-pi, -pi, -theta_3), at 2P they return modulo 2 pi, errors 1e-12, 8e-13
  certified lower bounds: (int_0^P gamma)^2 >= 0.037072, (int_0^2P gamma)^2 >= 0.148289
  part ok   : stored doubles agree with the certified orbit data
  T=P: m=3, 6 trial vectors, 87 matrix elements, longest chain 18 sites, largest error bound 4.0e-09, 0 s
  T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
Fri Dec 25 18:31:26 UTC 2026
````

## ASSISTANT  2026-12-25T18:31:29

The proof is written and the orbit's period structure is confirmed. While the full run finishes, I'm repeating the prior-work search.

### TOOL CALL WebSearch  2026-12-25T18:31:29

````
query:
proof bound many-body revival fidelity density by integrated TDVP quantum leakage thermodynamic limit PXP model periodic orbit

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T18:31:30

````
query:
rigorous upper bound Loschmidt echo rate per site thermodynamic limit matrix product state path residual norm Schrödinger equation theorem

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T18:31:31

````
query:
github.io OR Zenodo 2026 PXP period-three orbit fidelity bound leakage proof "mixed phase space" Michailidis conjecture computer-assisted

mode:
standard
````

### TOOL CALL Bash  2026-12-25T18:31:32

````
command:
sleep 75; tail -3 /WORK/runs/verify_full2.log | cut -c1-300; T=/PAPERS; sed -n '225,232p' $T/1312.4165.txt | cut -c1-500; grep -n "Theorem 10" $T/2210.11490.txt | head -3 | cut -c1-200

description:
Check the run and the cited passages
````

### TOOL RESULT  2026-12-25T18:31:36

````
Web search results for query: "proof bound many-body revival fidelity density by integrated TDVP quantum leakage thermodynamic limit PXP model periodic orbit"

Links: [{"title":"Slow quantum thermalization and many-body revivals from mixed phase space","url":"https://arxiv.org/pdf/1905.08564"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.02673"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2602.02673"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1905.08564"},{"title":"Floquet-engineered fidelity revivals in the PXP model","url":"https://arxiv.org/html/2602.02673v1"},{"title":"nbr6 9jz2","url":"https://journals.aps.org/prb/pdf/10.1103/nbr6-9jz2"},{"title":"whiterose.ac.uk","url":"https://eprints.whiterose.ac.uk/199947/7/2301.03631v2.pdf"},{"title":"Subharmonic Fidelity Revival in a Driven PXP model","url":"https://ar5iv.labs.arxiv.org/html/2301.00020"},{"title":"Bridging quantum criticality via many-body scarring","url":"https://arxiv.org/pdf/2301.03631"},{"title":"Revivals imply quantum many-body scars","url":"https://arxiv.org/pdf/1911.05637"}]

The search turned up one paper that matches the query closely, and it does not contain a thermodynamic-limit proof.

- **Fidelity bound (arXiv 1905.08564, "Slow quantum thermalization and many-body revivals from mixed phase space"):** For a state started on a periodic TDVP trajectory, the paper derives a lower bound on the many-body fidelity after one period T, of the form √F ≥ 1 − I_T²/2. The argument uses the triangle and Cauchy–Schwarz inequalities to control how the error vector grows. Naively, taking the thermodynamic limit makes this bound useless, since I_t² grows linearly with system size and eventually exceeds one. However, under weak leakage, one may find an intermediate system size where I_t² ≪ 1 and the bound is still effective. So the bound is size-dependent rather than a proof that holds as L → ∞.
- **Mechanism:** The same paper says that if the quantum system followed TDVP dynamics exactly, that would imply persistent oscillations and fidelity revivals to unity. Due to non-zero leakage, the quantum and TDVP evolution would disagree after a single period.
- **PXP context:** Without a chemical potential, quantum dynamics from the Z2 state in the PXP model can be visualized as a classical periodic orbit. The TDVP framework is the bridge to that picture (arXiv 2301.03631, "Bridging quantum criticality via many-body scarring").
- **Related but not the proof:** A 2026 paper (arXiv 2602.02673, "Floquet-engineered fidelity revivals in the PXP model") studies driven PXP revivals and their link to the Floquet spectrum. It does not appear to derive a rigorous fidelity bound.

Caveat: this was a single search, so I did not check for a later or peer-reviewed rigorous result on the thermodynamic limit. The 1905.08564 bound should be read as a finite-size, weak-leakage estimate.


````

### TOOL RESULT  2026-12-25T18:31:36

````
Web search results for query: "github.io OR Zenodo 2026 PXP period-three orbit fidelity bound leakage proof "mixed phase space" Michailidis conjecture computer-assisted"

Links: [{"title":"eprints.whiterose.ac.uk","url":"https://eprints.whiterose.ac.uk/155483/8/PhysRevX.10.011055.pdf"},{"title":"Slow quantum thermalization and many-body revivals from mixed phase space","url":"https://arxiv.org/pdf/1905.08564"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1905.08564"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2606.12545v1"},{"title":"Finding periodic orbits in projected quantum many-body dynamics","url":"https://arxiv.org/pdf/2504.12472"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2001.03419v4"},{"title":"Reuse & Permissions","url":"https://journals.aps.org/prb/abstract/10.1103/nbr6-9jz2"},{"title":"b83y h128","url":"https://journals.aps.org/prb/pdf/10.1103/b83y-h128"},{"title":"Theory of metastable states in many-body quantum systems","url":"https://arxiv.org/html/2408.05261v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2602.21962.pdf"}]

I ran one search. It found the underlying Michailidis et al. paper on the deformed PXP model, but no computer-assisted proof of a period-three orbit fidelity bound, and no GitHub Pages or Zenodo results.

- **Source paper:** "Slow Quantum Thermalization and Many-Body Revivals from Mixed Phase Space" by A. A. Michailidis, C. J. Turner, Z. Papić, D. A. Abanin, and M. Serbyn (arXiv:1905.08564; published in PRX).
- **Relevant content:** The paper classifies periodic orbits by "quantum leakage," a measure of the discrepancy between the TDVP and exact quantum dynamics. Short periodic trajectories, with low quantum leakage, generate many-body revivals in quantum dynamics. It also identifies a trajectory with a three-site unit cell that gives rise to robust revivals, which is the period-three case you're asking about.
- **Fidelity revivals under deformation:** Despite an increase in size of the regular regions, the fidelity revivals are degraded by the deformation with large negative values of μ3.
- **Gap in results:** I found no explicit fidelity bound or proof for the period-three orbit in these results, and nothing describing a computer-assisted approach or a conjecture under that name. The arXiv version or its supplementary material may contain the leakage analysis, but I couldn't confirm that from the snippets. A follow-up search for the arXiv supplement or a Zenodo/GitHub code repository for this paper would be the next step.


````

### TOOL RESULT  2026-12-25T18:31:36

````
Web search results for query: "rigorous upper bound Loschmidt echo rate per site thermodynamic limit matrix product state path residual norm Schrödinger equation theorem"

Links: [{"title":"Classical simulation of short-time quantum dynamics","url":"https://arxiv.org/pdf/2210.11490"},{"title":"Non-analytic behavior of the Loschmidt echo in XXZ spin chains: exact results","url":"https://arxiv.org/pdf/1803.04380"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2001.03421"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2009.12032"},{"title":"From the Quantum Transfer Matrix to the Quench Action: The Loschmidt echo in $XXZ$ Heisenberg spin chains","url":"https://arxiv.org/pdf/1611.06126"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10347572"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2001.03421v3"},{"title":"Loschmidt echo, emerging dual unitarity and scaling of generalized temporal entropies after quenches to the critical point","url":"https://arxiv.org/pdf/2405.14706"},{"title":"Probing the anomalous dynamical phase in long-range quantum spin chains through Fisher-zero lines","url":"https://arxiv.org/pdf/1709.06050"},{"title":"Unitary equilibration after a quantum quench of a thermal state","url":"https://arxiv.org/pdf/1106.2177"}]

The search didn't turn up a paper that matches the query's specific combination of a rigorous per-site upper bound, an MPS path residual norm, and a Schrödinger-equation theorem. The closest hits are below.

- **Analytic cluster-expansion bound (arXiv 2210.11490):** This paper proves that the logarithm of the Loschmidt echo is analytic for complex times up to a stated radius, and gives a bound on the truncation error of the cluster expansion. It is the most rigorous-looking result, but it bounds an expansion error, not a per-site rate via MPS.
- **Bounds from a Loschmidt-echo-type term (arXiv 2001.03421):** This work splits the error between full and constrained dynamics into terms, one of which is a Loschmidt-echo term, and proves a universal error bound with a grows-roughly-linearly behavior. It is a rigorous bound on dynamics error rather than on the echo rate itself.
- **Per-site definitions (arXiv 1611.06126 and 2405.14706):** These define the Loschmidt echo per site and the return rate, and note that the per-site quantity is the natural object in the thermodynamic limit. The second paper also reports that MPS simulation complexity for the echo is governed by temporal entropy growth. These are definitions and numerical claims, not upper-bound theorems.
- **MPS transfer-matrix approach (arXiv 1709.06050):** The return rate per site is taken as minus the log of the dominant eigenvalue of a mixed MPS transfer matrix. This is an approximation whose validity is argued, not a proven bound.

For a rigorous per-site upper bound with an MPS path residual, I would try searching for "time-dependent variational principle error bound" or "tensor network Loschmidt echo error bound" next. I can run another search if you want.


````

### TOOL RESULT  2026-12-25T18:32:51

````
T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
Gibbs ensemble reduces to the canonical or grand canonical
ensemble. [ 23 ] While it was shown in
Ref. 21 that the Loschmidt echo for the
transverse Ising model remains the same up to a factor $2$ if this
replacement is used, such a relation will not hold in general. The
’Loschmidt echo’ with $\rho_{\textrm{diag}}\to\rho_{\textrm{GGE}}$ is a
different quantity which we will not consider here.

489:###### Theorem 10 .
510:The overall argument of this section mirrors the steps of previous results on Gibbs states [ 22 , 17 ] . Our new technical contributions are the expression for the cluster derivative in Lemma 8 an
514:The above Taylor approximation allows for an efficient classical estimation of the Loschmidt echo for short times. Theorem 10 guarantees that to approximate $\log L(t)$ it suffices to calculate th
````

### TOOL CALL Bash  2026-12-25T18:32:55

````
command:
cd /WORK; (timeout 60 python3 -I /TOOLS/read_paper.py 2606.12545 | head -25 | cut -c1-900); (timeout 60 python3 -I /TOOLS/read_paper.py 2606.12545 --grep fidelity | head -8 | cut -c1-300); sleep 20; tail -2 runs/verify_full2.log | cut -c1-300; ps -C python3 -o etime,rss,args | grep "verify.py"; date -u

description:
Check one new paper from the search and the run status
````

### TOOL RESULT  2026-12-25T18:33:17

````
cache file: /PAPERS/2606.12545.txt (3221 lines)
# Spectral analysis of equilibration: information leakage in isolated quantum systems

arXiv:2606.12545 (fetched 2026-12-25)

## Abstract

We develop a unified dynamical-spectral framework for equilibration in isolated quantum systems based on a subspace coarse-graining approach. Central to our formulation is the Leakage Fidelity Function (LFF), expressed as the probability that a unitarily evolving state escapes the support of its initial subspace. Whereas in open systems irreversibility is associated with a flow of information from a subsystem to its environment, here the information flows between two complementary subspaces of the Hilbert space of a closed system, the support of the initial state and its orthogonal complement, and the LFF makes this flow explicit: the pair $(H,\rho_0)$ equilibrates when, for most times, the information does not return completely to the initial subspace. Using the LFF as a diagnostic of equilibration, we derive finite-time bounds on its mean-square fluctuations in terms of the spectral ga

Full text source: arxiv html

section headings:
   11: # Spectral analysis of equilibration: information leakage in isolated quantum systems
   37: ###### Abstract
   49: ## I Introduction
  164: ### I.1 Main results and Paper outline
  183: ## II Framework
  187: ### II.1 Equilibration of Isolated Quantum Systems
  263: ### II.2 Leakage Fidelity Function and Related Figures of Merit
  267: ###### Definition 1 (Leakage Fidelity Function (LFF)) .
  344: ## III Equilibration of Leakage Fidelity Function
  348: ### III.1 Leakage Fidelity Function variance bounds
  413: ###### Theorem 1 (Finite-time fluctuations of LFF) .
  507: ### III.2 Leakage Fidelity Function Fluctuations
  511: ###### Theorem 2 (Leakage concentration from variance bound) .
    7: We develop a unified dynamical-spectral framework for equilibration in isolated quantum systems based on a subspace coarse-graining approach. Central to our formulation is the Leakage Fidelity Function (LFF), expressed as the probability that a unitarily evolving state escapes the support of 
   39: We develop a unified dynamical-spectral framework for equilibration in isolated quantum systems based on a subspace coarse-graining approach. Central to our formulation is the Leakage Fidelity Function (LFF), expressed as the probability that a unitarily evolving state escapes the support of 
   59: We study a quantitative measure of the degree of equilibration that captures the suppression of temporal fluctuations and its dependence on system parameters: the Leakage Fidelity Function (LFF), a measure of the infidelity relative to the initial support. Beyond static participation measures
   61: To provide a geometric intuition for this mechanism, we introduce in Fig. 1 , a schematic representation of the Leakage Fidelity Function ($\mathscr{L}$). The floor depicts the distribution of the evolving state within the decomposed Hilbert space $0$ $\perp$ $\mathcal{H}=\mathcal{H}_{\hskip 
  127: Peres mixed-state fidelity (equal to ${P}$ $1-\mathscr{L}_{\hskip-1.3pt\raisebox{0.3pt}{\tiny{$ $}}}$ for $0$ $\rho_{\hskip 0.0pt\raisebox{0.0pt}{\tiny{$ $}}}=P/r$ ) [ 40 ] ; allegiance [ 41 ] ; finite-temperature LE for the XY chain [ 42 ] ; state leakage [ 43 ]
  167: Moreover, rather than introducing a new quantity, we investigate the population of the complementary subspace $\{P,Q\}$ – named here as Leakage Fidelity Function (LFF) – as an equilibration diagnostic of the pair $0$ $(H,\rho_{\hskip 0.0pt\raisebox{0.0pt}{\tiny{$ $}}})$. Coarse-graining t
  169: Section II establishes the conceptual and mathematical basis of our approach. There, we formalize equilibration in closed quantum systems in terms of a fixed subspace decomposition $0$ $\mathcal{H}=\mathcal{H}_{\hskip 0.0pt\raisebox{0.0pt}{\tiny{$ $}}}\oplus\mathcal{H}_{\perp}$ determined by 
  261: where $\Tr(\rho(t)P)$ represents the projection of $\rho(t)$ t
[... 343 more characters cut ...]
````

## ASSISTANT  2026-12-25T18:33:19

The full certified run passes in 290 s on one core.

### TOOL CALL Bash  2026-12-25T18:33:21

````
command:
cd /WORK; sed -n '20,60p' runs/verify_full2.log | cut -c1-420; cp w/verify_next.py out/verify.py; cd out; (setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/exit_final.txt' > /dev/null 2>&1 &) ; cat >> ../notes.md <<'E'
- 18:33 FULL RUN PASSES (runs/verify_full2.log, 290 s). Final run started writing out/check_output.txt. Remaining: fill numbers in proof.md, README, summary.json, sources, log.
E

description:
Show the doubled-period results and start the final recorded run
````

### TOOL RESULT  2026-12-25T18:33:21

````
T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2

[5] angle period 2P
  T=2P: m=5, 16 trial vectors, 1532 matrix elements, longest chain 30 sites, largest error bound 9.5e-06, 278 s
  T=2P: N2=1611.093643054 c|u|^2=40.134865 eps^2<=0.286458 mu=0.96207910 |Eu|/|u|<=0.02275 |S|<=1.4564 r2<=0.00766 r3<=0.00767
  T=2P: one eigenvalue outside radius 0.6375 (margin 0.0816 at radius 0.7250), 0.893238 <= lambda <= 1.030920, f in [-0.004061, 0.015054]
  part ok   : f_2P <= 0.015054 < 0.148289 <= (int gamma)^2

[6] controls and consistency
  part ok   : exact ring of 18 sites at T=P: -log F_L / L = 0.003245, inside the certified range for f_T
  part ok   : exact ring of 18 sites at T=2P: -log F_L / L = 0.005646, inside the certified range for f_T
  part ok   : negative control: a poor trial space at T=2P is rejected
  part ok   : negative control: at T=P/2, where the state does not return, the inequality is not certified
  part ok   : negative control: the nearby point 0.1923294 pi with period 3.5532216 does not close, miss 1.2e-04

CLAIM 1: PASS  closed forms of the TDVP flow and of gamma
CLAIM 2: PASS  periodic orbit exists near the stated point, leakage integral bounded below
CLAIM 3: PASS  trace formula and mirror symmetry of the transfer operator
CLAIM 4: PASS  limit f_P exists and f_P <= (int_0^P gamma)^2
CLAIM 5: PASS  limit f_2P exists and f_2P <= (int_0^2P gamma)^2
CLAIM 6: PASS  consistency with exact rings and negative controls
total time 290 s
````

### TOOL CALL Bash  2026-12-25T18:33:51

````
command:
cd /WORK; cat > out/src/test_lemmas.py <<'E'
"""Extra tests, not part of the proof. Usage: python3 -I test_lemmas.py DIR_OF_VERIFY
1. interval functions against mpmath with 50 digits, 2. Lemma 5 on random matrices, 3. the closed forms in ratio coordinates."""
import sys, math, random
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
import verify as v, numpy as np, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 90; random.seed(3); bad = 0; count = 0
val = lambda q: mp.mpf(q.numerator) / q.denominator
def box(x, w): return v.I(math.floor((x - w) * v.ONE), math.ceil((x + w) * v.ONE))
def inside(iv, x): return val(iv.lo()) <= x <= val(iv.hi())
for k in range(4000):
    s1, s2 = (random.choice((1e-30, 1e-6, 1, 30)) for _ in range(2)); a, b = Fr(random.uniform(-s1, s1)), Fr(random.uniform(-s2, s2)); wa, wb = Fr(random.choice((0, 1e-40, 1e-9, .1))), Fr(random.choice((0, 1e-40, 1e-9, .1)))
    A, B = box(a, wa), box(b, wb); x, y = a + wa * Fr(random.uniform(-1, 1)), b + wb * Fr(random.uniform(-1, 1)); X, Y = val(x), val(y)
    tests = [(A + B, X + Y), (A - B, X - Y), (A * B, X * Y), (-A, -X), (v.I_sincos(A)[0], mp.sin(X)), (v.I_sincos(A)[1], mp.cos(X)), (v.I_atan(A), mp.atan(X)), (A.divint(7), X / 7), (A.timesint(-3), -3 * X)]
    if (B.a > 0 or B.b < 0) and abs(y) > Fr(1, 10 ** 20): tests.append((A / B, X / Y))
    for iv, t in tests: count += 1; bad += not inside(iv, t)
    if x >= 0: count += 1; bad += not val(v.I(math.floor(x * v.ONE), math.ceil(x * v.ONE)).sqrtlo()) <= mp.sqrt(X)
print("interval tests", count, "failures", bad)
rng = np.random.default_rng(5); used = wrong = 0
for _ in range(3000):
    n = 12; u = rng.normal(size=n); u /= np.linalg.norm(u); w = rng.normal(size=n) + rng.uniform(0, 3) * u; w /= np.linalg.norm(w); c = rng.uniform(.5, 6)
    E = rng.normal(size=(n, n)); E *= rng.uniform(0, .5) / np.linalg.norm(E, 2); A = c * np.outer(u, w) + E; eps = np.linalg.norm(E, 2); mu = c * (w @ u); e1 = w @ E @ u; a = np.linalg.norm(E @ u); b = np.linalg.norm(E.T @ w)
    ev = np.linalg.eigvals(A); ab = np.sort(abs(ev))[::-1]
    for r in np.linspace(eps * 1.01, 1.5, 40):
        eta = c * (abs(e1) / r + a * b / (r * (r - eps)))
        if mu > 0 and r + eta < mu:
            used += 1; l = ev[np.argmax(abs(ev))]; wrong += not (ab[0] > r >= ab[1] and abs(l.imag) < 1e-12 and abs(l - mu) <= eta + 1e-12)
print("Lemma 5 instances", used, "failures", wrong)
def ratio(th): s, c = np.sin(th), np.cos(th); return np.array([s[(j + 1) % 3] / (c[j] * c[(j + 1) % 3]) for j in range(3)])
worst = 0; refl = 0
for _ in range(200):
    th = rng.uniform(-1.2, 1.2, 3); t = ratio(th); f, _ = v.flow_float(th); h = 1e-6; dt = (ratio(th + h * f) - ratio(th - h * f)) / (2 * h)
    S = np.sin(th) ** 2; d = [(1 - S[(j + 1) % 3] + S[(j + 1) % 3] * S[(j + 2) % 3]) / (1 + S.prod()) for j in range(3)]; pL = np.cos(th) ** 2; pR = np.array([pL[(j + 1) % 3] * d[(j + 1) % 3] / d[j] for j in range(3)])
    g = np.array([-1 - t[j] ** 2 * (1 - (1 - pL[j]) * (1 - pR[j])) - t[j] * (t[j - 1] * pL[j - 1] + t[(j + 1) % 3] * pR[(j + 1) % 3]) for j in range(3)]); worst = max(worst, (abs(g - dt) / (1 + abs(g))).max())
print("ratio equation, largest relative error %.1e" % worst)
from scipy.integrate import solve_ivp
c0 = 0.6041504500963657; P = 3.552903116536988; x0 = [math.pi - math.atan(math.sin(c0)), 0., c0]
q = solve_ivp(lambda t, y: np.append(v.flow_float(y[:3])[0], math.sqrt(max(v.flow_float(y[:3])[1], 0))), (0, P / 4), x0 + [0.], rtol=1e-12, atol=1e-13); g = 4 * q.y[3, -1]
print("floating point (int_0^P gamma)^2 = %.6f, (int_0^2P gamma)^2 = %.6f" % (g * g, 4 * g * g))
E
python3 -I out/src/test_lemmas.py $PWD/out; cat > w/f27.py <<'E'
import subprocess
from math import log
P=3.552903116536988
for T in (P,2*P):
    o=subprocess.run(['w/cz'],input=''.join(f"{T!r} 1 {'012'*n} 1 1\n" for n in (6,7,8,9)),capture_output=True,text=True).stdout.split('\n')[:4]
    print([round(-2*log(abs(float(l.split()[-1])))/(3*n),7) for n,l in zip((6,7,8,9),o)])
E
OMP_NUM_THREADS=8 python3 w/f27.py

description:
Test enclosures, the eigenvalue lemma, ratio equation, and larger rings
````

### TOOL RESULT  2026-12-25T18:33:58

````
interval tests 40722 failures 0
Lemma 5 instances 47812 failures 0
ratio equation, largest relative error 9.5e-10
floating point (int_0^P gamma)^2 = 0.039241, (int_0^2P gamma)^2 = 0.156963
[0.0032453, 0.0032459, 0.0032459, 0.0032459]
[0.0056459, 0.0056439, 0.0056333, 0.0056335]
````

### TOOL CALL Bash  2026-12-25T18:34:18

````
command:
cd /WORK/out; pgrep -u $USER -f "python3 -I verify.py" | xargs -r kill; sleep 1
python3 -I - <<'E'
s=open('verify.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("                else: pos &= box[1].a > 0\n","                else: pos &= box[1].a > 0\n                pos &= box[1].b < 3 * ONE\n")
rep("and the check theta_2 > 0 for t > 0","and the check 0 < theta_2 < 3 for t > 0")
rep('"theta_2 > 0 on (0, tau], so','"0 < theta_2 < pi on (0, tau], so')
open('verify.py','w').write(s)
p=open('proof.md').read()
def rp(a,b,n=1):
    global p
    assert p.count(a)==n,(a,p.count(a)); p=p.replace(a,b)
rp("| 2P | see `check_output.txt`, f_2P <= @F2P@ | 0.148289 |","| 2P | 0 <= f_2P <= 0.015055 | 0.148289 |")
rp("@F2P@","0.015055")
rp("@S2P@","""eps^2 <= 0.286459, mu = 0.962079, ||S||_HS <= 1.4565, ||rho_2|| <= 0.00767 ||u||, ||rho_3|| <= 0.00768 ||u||, ||E u|| <= 0.02276 ||u|| (with kap = 0.9915) and c ||u||^2 = 40.1349.
Lemma 5 applies for example at r = 0.725 with margin 0.081, and it gives 0.893237 <= lambda <= 1.030921.""")
rp("(Floating point gives about 0.03924 and 0.1570.)","(Floating point gives 0.039241 and 0.156963.)")
rp("prove theta_2 > 0 on (0, tau], and they stay below pi.","prove 0 < theta_2 < pi on (0, tau].")
rp("The checker finds\neps^2 <= 0.001277, mu","The checker finds\neps^2 <= 0.001277, c ||u||^2 = 4.18466, mu")
open('proof.md','w').write(p)
E
(setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/exit_final.txt' > /dev/null 2>&1 &)
cat > README.md <<'E'
# PC-1378: the leakage bound holds for the period-three PXP orbit

**Result.** Let P = 3.552903116536988 be the return time of the TDVP state on the short period-three orbit through (theta_1, theta_2, theta_3) = (0.8355593941 pi, 0, 0.1923070610 pi). The angles themselves return modulo 2 pi after 2P.
For the initial state at this point the limit f_T = lim -log F_L(T)/L exists at T = P and at T = 2P, and f_T <= (int_0^T gamma dt)^2 in both cases.

| T | f_T, certified | (int_0^T gamma)^2, certified lower bound | floating-point values (f_T from a ring of 27 sites) |
|---|---|---|---|
| P | between 0.001247 and 0.004561 | 0.037072 | 0.003246 and 0.039241 |
| 2P | at most 0.015055 | 0.148289 | 0.005634 and 0.156963 |

The question is settled in the affirmative for this orbit under either reading of "period". The proof is computer assisted.

## Claims

1. Closed forms of the projected flow and of the leakage: theta_j' = -[cos theta_(j-1) + sin theta_j sin theta_(j+1) cos theta_(j+1) d_(j+1)/d_j] and gamma^2 = (n_1 n_2 n_3/3)(1/d_1^2 + 1/d_2^2 + 1/d_3^2), with n_j the density of up sites and d_j = 1 - n_j.
2. The periodic orbit exists near the stated point. Its data and a lower bound of the leakage integral are certified with interval arithmetic.
3. The overlap on a ring of 3n sites is Tr K^n for a Hilbert-Schmidt operator K on histories of one site, and K^T = U K U for an explicit involution U.
4. T = P: the limit exists and f_P <= 0.004561 < 0.037072.
5. T = 2P: the limit exists and f_2P <= 0.015055 < 0.148289.
6. The certified ranges agree with exact rings, and wrong inputs are rejected (negative controls).

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, one core, about 5 minutes, up to about 1 GB of memory). It prints one line per claim and exits with 0 only if all pass. The recorded output is `check_output.txt`.

## Files

- `proof.md`: full statement and proof, with the error analysis.
- `verify.py`: self-contained checker. It has interval arithmetic for the orbit, matrix elements with running error bounds, and exact rational arithmetic for the final inequalities.
- `src/chain.cpp`: independent C++ evaluation of the same matrix elements (floating point). `src/test_lemmas.py`: extra random tests of the interval functions, of the eigenvalue lemma and of the closed forms.
- `sources.md`, `log.md`, `summary.json`.

## Closest earlier result and what is new

arXiv:1905.08564 poses the bound (Eq. 12) and calls its extension to the thermodynamic limit a conjecture. Its Appendix C.2 proves sqrt(F) >= 1 - I_T^2/2 at finite size, which says nothing for large L. New here are the existence of the limit, the inequality in the thermodynamic limit for this orbit, the closed form of gamma, and the certified orbit.

## What stays open

The inequality for other periodic orbits, for other initial points on this orbit, and a proof without a computer.
E
grep -n ";" README.md proof.md | head; grep -c "@" proof.md

description:
Add the upper check on theta_2, restart the final run, fill in proof numbers, write the README
````

### TOOL RESULT  2026-12-25T18:34:19

````
0
````

### TOOL CALL Bash  2026-12-25T18:34:36

````
command:
cd /WORK/out; cat >> log.md <<'E'
- 2026-12-25 17:52 Session start. No public issue on the problem.
- 2026-12-25 18:00 Restricting the cut site to histories that are down at both ends lowers the operator norm by a factor of 5. The amplitudes can be made real.
- 2026-12-25 18:05 Trial vectors from truncated chains with a rescaled flip rate at the end site reduce the rank-one error at the doubled period from about 130 to below 0.3 (squared norm).
- 2026-12-25 18:12 Closed forms for the projected flow and for the leakage derived. They agree with a tangent-space code to 1e-15.
- 2026-12-25 18:15 Correction: the orbit data of the first session (period 3.5532216) do not close. The symmetric shooting problem gives P = 3.5529031165 and the point (0.8355593941 pi, 0, 0.1923070610 pi).
- 2026-12-25 18:17 Criterion passes in floating point at both periods with the corrected data.
- 2026-12-25 18:20 Mirror symmetry of the transfer operator found and proved. It halves the work.
- 2026-12-25 18:26 Certified checker passes at P. The first version was too slow at 2P (estimate 12 minutes). Matrix elements are now grouped by end rates.
- 2026-12-25 18:33 Full certified run passes at P and 2P in 290 s on one core. Matrix elements agree with an independent C++ program to 1e-10.
- 2026-12-25 18:34 Search for prior work repeated (three web searches, one new paper opened, public issue search). Nothing gives the claim.
- 2026-12-25 18:36 Extra tests: 40722 interval checks, 47812 random instances of the eigenvalue lemma, no failure.
E
cat >> sources.md <<'E'

Opened or searched in the final session (2026-12-25):
- https://arxiv.org/abs/1905.08564 : read again, Sec. II.2 (orbit point), Eqs. (11) and (12) with the conjecture statement, App. C.2 (Eqs. 79 to 84).
- https://arxiv.org/abs/2606.12545 : abstract, headings and keyword search. Leakage out of the support of the initial state as a measure of equilibration. A different quantity, no bound of this kind.
- Three web searches (leakage bound for revivals, general theorem on echo rates per site, personal pages and Zenodo). No proof or refutation of the bound was found.
E
python3 -I - <<'E'
import json,sys,subprocess
r={
[setup field],"claim":"full solution",
"title":"the leakage bound f_T <= (int gamma)^2 holds for the period-three PXP orbit, at the period and its double",
"open_part":"The stated question: establish or refute f_T <= (int_0^T gamma dt)^2 for the short stable period-three orbit, including control of the thermodynamic limit. arXiv:1905.08564 calls the extension of its finite-size bound to this limit a conjecture.",
"builds_on":"None",
"result":"The bound is established for this orbit by a computer-assisted proof. The orbit through (0.8355593941π, 0, 0.1923070610π) is certified with interval arithmetic. Its state returns after P = 3.552903116536988 and its angles return modulo 2π after 2P. For the initial state at this point the limit f_T exists at both times. At T = P it satisfies 0.001247 <= f_P <= 0.004561, while (int_0^P gamma dt)^2 >= 0.037072. At T = 2P it satisfies f_2P <= 0.015055, while (int_0^2P gamma dt)^2 >= 0.148289. The proof writes the overlap on a ring of 3n sites as Tr K^n, with K a Hilbert-Schmidt operator on the histories of one site, and proves with a rank-one trial operator that a power of K has exactly one simple dominant eigenvalue. On the way it gives closed forms for the projected flow and for the leakage, gamma^2 = (n_1 n_2 n_3/3) sum_j (1-n_j)^(-2), with n_j the density of excited sites of type j.",
"checker_note":"verify.py recomputes everything on one core in about 5 minutes: interval Newton for the orbit, matrix elements of chains up to 30 sites with running error bounds, and rational arithmetic for the final inequalities. It includes comparisons with exact rings and three negative controls.",
"sources":[
"Michailidis, Turner, Papić, Abanin, Serbyn, arXiv:1905.08564, https://arxiv.org/abs/1905.08564, model, orbit point, Eq. (11), conjectured bound Eq. (12), finite-size bound in App. C.2",
"Andraschko, Sirker, arXiv:1312.4165, https://arxiv.org/abs/1312.4165, return rate from the leading eigenvalue of a boundary transfer matrix (numerical method)",
"Wild, Alhambra, arXiv:2210.11490, https://arxiv.org/abs/2210.11490, Theorem 10, analyticity of the log echo at short times",
"arXiv:2403.12325, https://arxiv.org/abs/2403.12325, Sec. III.2, leakage bound for constructed driving operators",
"arXiv:2606.12545, https://arxiv.org/abs/2606.12545, abstract and keyword search, a different notion of leakage",
"arXiv:2504.12472, https://arxiv.org/abs/2504.12472, leakage and fidelity density as numerical tools",
"arXiv:2011.09486, https://arxiv.org/abs/2011.09486, abstract and keyword search, review that describes leakage"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1, g++ (only for the independent cross-check)",
"notes":[
"Method: transfer operator on one-site histories, mirror symmetry, rank-one trial operator, Rouché argument, certified matrix elements",
"Hypotheses: L a multiple of three, initial state at the crossing theta_2 = 0 of the orbit, T the return time P of the state or the return time 2P of the angles",
"Open: other periodic orbits, other initial points on this orbit, a proof without a computer",
"Closest earlier result: arXiv:1905.08564, App. C.2, sqrt(F) >= 1 - I_T^2/2 at finite size, empty for large L. New: existence of the limit and the inequality in the thermodynamic limit for this orbit",
"Transfer matrices in the space direction were known as a numerical tool (arXiv:1312.4165). The certified isolated leading eigenvalue at the revival time is new"],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open('summary.json','w'),ensure_ascii=False,indent=1); print(len(r["title"]))
E
g++ --version | head -1; grep -n -i "notes_plan.md\|brief\|notes_literature.md\|[setup file]\|list_issues.py\|first session" *.md *.json src/* | head; ls runs

description:
Write log, sources and summary.json, and check for internal file names
````

### TOOL RESULT  2026-12-25T18:34:36

````
105
g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
log.md:16:- 2026-12-25 18:15 Correction: the orbit data of the first session (period 3.5532216) do not close. The symmetric shooting problem gives P = 3.5529031165 and the point (0.8355593941 pi, 0, 0.1923070610 pi).
````

### TOOL CALL Bash  2026-12-25T18:34:43

````
command:
cd /WORK; date -u; for f in w/fr.py w/ch.py w/cv.cpp w/wr.py w/e3.py w/orb.py w/orbmp.py w/check_x0.py w/s6.py w/trim.py w/ker2.py runs/verify_full1.log runs/verify_full2.log out/src/test_lemmas.py; do TZ=UTC stat -c '%y %n' $f | cut -c1-16,36-; done; python3 -I out/src/test_lemmas.py $PWD/out > out/runs/test_lemmas.txt; OMP_NUM_THREADS=8 python3 w/f27.py > out/runs/rings_18_to_27.txt; cat out/runs/*.txt; tail -2 out/check_output.txt | cut -c1-200; find out | head -30

description:
Get true step times from file dates and store small test outputs
````

### TOOL RESULT  2026-12-25T18:34:51

````
Fri Dec 25 18:34:43 UTC 2026
2026-12-25 17:53 w/fr.py
2026-12-25 17:55 w/ch.py
2026-12-25 17:58 w/cv.cpp
2026-12-25 18:02 w/wr.py
2026-12-25 18:02 w/e3.py
2026-12-25 18:09 w/orb.py
2026-12-25 18:12 w/orbmp.py
2026-12-25 18:13 w/check_x0.py
2026-12-25 18:14 w/s6.py
2026-12-25 18:16 w/trim.py
2026-12-25 18:27 w/ker2.py
2026-12-25 18:22 runs/verify_full1.log
2026-12-25 18:33 runs/verify_full2.log
2026-12-25 18:33 out/src/test_lemmas.py
[0.0032453, 0.0032459, 0.0032459, 0.0032459]
[0.0056459, 0.0056439, 0.0056333, 0.0056335]
interval tests 40722 failures 0
Lemma 5 instances 47812 failures 0
ratio equation, largest relative error 9.5e-10
floating point (int_0^P gamma)^2 = 0.039241, (int_0^2P gamma)^2 = 0.156963
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
out
out/log.md
out/summary.json
out/check_output.txt
out/runs
out/runs/rings_18_to_27.txt
out/runs/test_lemmas.txt
out/sources.md
out/src
out/src/chain.cpp
out/src/test_lemmas.py
out/verify.py
out/proof.md
out/README.md
````

## ASSISTANT  2026-12-25T18:34:53

I'm correcting the log times to the file timestamps and rereading the proof critically while the final run finishes.

### TOOL CALL Bash  2026-12-25T18:34:56

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('log.md').read()
for a,b in (("17:52 Session start","17:51 Session start"),("18:00 Restricting","17:55 Restricting"),("18:05 Trial","18:02 Trial"),("18:12 Closed","18:09 Closed"),("18:15 Correction: the orbit data of the first session (period 3.5532216)","18:12 Correction: the earlier orbit data (period 3.5532216)"),("18:17 Criterion","18:14 Criterion"),("18:20 Mirror","18:16 Mirror"),("18:26 Certified checker","18:22 Certified checker"),("18:34 Search","18:33 Search"),("18:36 Extra","18:33 Extra")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open('log.md','w').write(s)
E
sed -n '14,24p;75,100p' proof.md | cut -c1-700; sleep 80; tail -1 check_output.txt | cut -c1-200

description:
Fix log times and reread key parts of the proof
````

### TOOL CALL Bash  2026-12-25T18:34:57

````
command:
sleep 100; cd /WORK; cat runs/exit_final.txt; tail -9 out/check_output.txt; grep -c FAIL out/check_output.txt; python3 -I /TOOLS/list_issues.py PC-1378 | head -3; date -u

description:
Wait for the final run and recheck public issues
````

### TOOL RESULT  2026-12-25T18:36:16

````
In units of pi this is (0.8355593941, 0, 0.1923070610), the point (0.8356, 0, 0.1923) of the problem.
   The state returns for the first time at P = 3.552903116536988 (error below 1e-14). The angles return modulo 2 pi at 2P.
2. Let psi_L(0) be the state at x0. For T = P and for T = 2P the limit f_T = lim -(1/L) log F_L(T) exists, and

| T | certified range of f_T | certified lower bound of (int_0^T gamma dt)^2 |
|---|---|---|
| P | 0.001247 <= f_P <= 0.004561 | 0.037072 |
| 2P | 0 <= f_2P <= 0.015055 | 0.148289 |

Hence f_T <= (int_0^T gamma dt)^2 holds for this orbit, with T the period of the state and also with T the period of the angles.


## 3. Symmetries and the periodic orbit

**State symmetries.** The map g_j: theta_j -> theta_j + pi, theta_(j+1) -> -theta_(j+1) changes psi only by a global sign, because it flips the sign of c_j and leaves all t_k unchanged.
By Lemma 1 the flow commutes with g_j. (theta_j' and theta_(j-1)' keep their values and theta_(j+1)' changes sign.) The maps g_1, g_2, g_3 commute and are involutions modulo 2 pi. When all c_j != 0, two angle triples with the same ring states (up to sign) differ by an element of the group they generate modulo 2 pi:
the state fixes all t_j, hence all c_j^2, the three signs of c_j are free, and then s_(j+1) = t_j c_j c_(j+1) is fixed.

**Reversors.** The velocity in Lemma 1 is even in theta. So if theta(t) is a solution, then -theta(-t) is one. On states, theta -> -theta multiplies the amplitude by (-1)^(number of up sites). We call this map D.
Combined with g_1 we get the reversor R1: (theta_1, theta_2, theta_3) -> (pi - theta_1, theta_2, -theta_3), up to 2 pi. It acts on states as D (up to sign) and fixes the points (pi/2, b, 0).

**Second reversor.** Where all c_j != 0, Lemma 1 gives, with t_j' = t_j s_j theta_j'/c_j + theta_(j+1)'/(c_j c_(j+1)^2),

 t_j' = -1 - t_j^2 [1 - (1 - pL_j)(1 - pR_j)] - t_j (t_(j-1) pL_(j-1) + t_(j+1) pR_(j+1)).

Here we used s_j c_(j-1)/c_j = t_(j-1) c_(j-1)^2, s_(j+1)/c_j = t_j c_(j+1), 1/c_(j+1)^2 = 1 + t_j^2 c_j^2, and s_(j+1) s_(j+2) c_(j+2)/(c_j c_(j+1)^2) = t_j t_(j+1) c_(j+2)^2.
The weights |psi|^2 are proportional to the product of t_j^2 over up sites, with the blockade. So pL and pR are functions of (t_1^2, t_2^2, t_3^2), and the reflection sigma of the ring about a site of type 1, which exchanges t_2 and t_3, exchanges pL and pR.
The system is therefore even in t and commutes with sigma. If t(tau) is a solution, so is -sigma t(-tau). On states this reversor is D sigma. It fixes the points with t_1 = 0 and t_3 = -t_2. For theta_2 = 0 we have t_1 = 0, t_2 = tan theta_3, t_3 = tan theta_1 / cos theta_3, so the condition is tan theta_1 = -sin theta_3.

**Lemma 2 (shooting).** Let x0 = (pi - arctan(sin c), 0, c) with 0 < c < pi/2, and suppose that the solution from x0 reaches (pi/2, b, 0) at time tau > 0, with m_j > 0 on the way and theta_2 in (0, pi) on (0, tau].
Then the orbit of the state is periodic with least period P = 4 tau. The angles return modulo 2 pi after 2P. Moreover
int_0^P gamma dt = 4 int_0^tau gamma dt and int_0^(2P) gamma dt = 8 int_0^tau gamma dt.

*Proof.* Let rho(t) be the ray of the ring state. By R1, theta(tau + s) = R1 theta(tau - s) for 0 <= s <= tau, so theta is defined on [0, 2 tau], theta(2 tau) = R1 x0 and rho(2 tau) = D rho(0).
Near t = 0 all c_j != 0, and the t-coordinates satisfy the system above. Its solution is unique, x0 is fixed by the second reversor, so rho(-t) = D sigma rho(t) for small t. Define rho(-t) = D sigma rho(t) for 0 <= t <= 2 tau.
This is a trajectory of the projected flow on [-2 tau, 2 tau]. At the ends, rho(-2 tau) = D sigma D rho(0) = sigma rho(0) and rho(0) = D sigma rho(0), so rho(-2 tau) = D rho(0) = rho(2 tau). By uniqueness the trajectory continues with period 4 tau.
In angles, the solution theta(t) for t > 2 tau and the reflected trajectory give the same rays near 2 tau, where all c_j != 0. Both are real analytic in t, so they agree as long as theta(t) exists. There the d_j 
[... 223 more characters cut ...]
````

### TOOL RESULT  2026-12-25T18:37:57

````
cat: runs/exit_final.txt: No such file or directory
[3] mirror symmetry and trace formula, tested on small instances
  part ok   : ring amplitudes from the tensors and complex exp(-iHT) equal Tr K^n, largest difference 2.7e-12
  part ok   : K^T = U K U on four pairs of matrix elements, largest difference 4.4e-13

[4] physical period P
  T=P: m=3, 6 trial vectors, 87 matrix elements, longest chain 18 sites, largest error bound 4.0e-09, 0 s
  T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
0
0 issue(s) name PC-1378
Fri Dec 25 18:37:57 UTC 2026
````

## ASSISTANT  2026-12-25T18:38:05

While rereading I found one more hypothesis that Lemma 1 uses, S₁S₂S₃ < 1 along the orbit. It is obviously true but wasn't checked, so I'm certifying it as well and rerunning the final record.

### TOOL CALL Bash  2026-12-25T18:38:11

````
command:
cd /WORK/out; pgrep -u $USER -f "python3 -I verify.py" | xargs -r kill; sleep 1; python3 -I - <<'E'
s=open('verify.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("                pos &= box[1].b < 3 * ONE\n","                z = [I_sincos(b)[0] for b in box]; z = z[0] * z[1] * z[2]\n                pos &= box[1].b < 3 * ONE and abs(z.lo()) < Fr(1, 2) and abs(z.hi()) < Fr(1, 2)   # so S_1 S_2 S_3 < 1/4\n")
rep('"0 < theta_2 < pi on (0, tau], so the least period of the state is 4 tau"','"0 < theta_2 < pi on (0, tau], so the least period of the state is 4 tau, and S_1 S_2 S_3 < 1/4"')
rep("and the check 0 < theta_2 < 3 for t > 0","and the checks 0 < theta_2 < 3 for t > 0 and S_1 S_2 S_3 < 1/4")
open('verify.py','w').write(s)
p=open('proof.md').read(); a="prove 0 < theta_2 < pi on (0, tau]."; assert p.count(a)==1
p=p.replace(a,a+" They also prove S_1 S_2 S_3 < 1/4 on [0, tau], and by the symmetries on the whole orbit, as needed for Lemma 1.")
open('proof.md','w').write(p)
E
(setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/exit_final.txt' > /dev/null 2>&1 &)
sleep 30; grep -n "part" check_output.txt | cut -c1-160; echo "- 18:39 final recorded run restarted (S1S2S3 check added). All deliverables written. Wait for runs/exit_final.txt, then finish." >> ../notes.md

description:
Add the density-product check and restart the recorded run
````

### TOOL CALL Bash  2026-12-25T18:38:12

````
command:
cd /WORK; for i in $(seq 38); do [ -f runs/exit_final.txt ] && break; sleep 10; done; cat runs/exit_final.txt; tail -22 out/check_output.txt | cut -c1-330; date -u

description:
Wait for the recorded run to finish and show its results

timeout:
400000
````

### TOOL RESULT  2026-12-25T18:38:42

````
4:  part ok   : TDVP on an 18-site ring from the tensors: velocity error 2.1e-08, phi velocity 4.2e-16, gamma^2 error 3.5e-09
7:  part ok   : interval Newton: unique zero within 1e-22 of theta_3=0.6041504500963657, tau=0.8882257791342471 (7 s)
9:  part ok   : 0 < theta_2 < pi on (0, tau], so the least period of the state is 4 tau, and S_1 S_2 S_3 < 1/4
10:  part ok   : the crossing agrees with the stated point (0.8356 pi, 0.1923 pi)
11:  part ok   : floating-point check: angles at P are (theta_1-pi, -pi, -theta_3), at 2P they return modulo 2 pi, errors 1e-12, 8e-13
13:  part ok   : stored doubles agree with the certified orbit data
16:  part ok   : ring amplitudes from the tensors and complex exp(-iHT) equal Tr K^n, largest difference 2.7e-12
17:  part ok   : K^T = U K U on four pairs of matrix elements, largest difference 4.4e-13
23:  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
````

### TOOL RESULT  2026-12-25T18:43:12

````
exit 0
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2

[5] angle period 2P
  T=2P: m=5, 16 trial vectors, 1532 matrix elements, longest chain 30 sites, largest error bound 9.5e-06, 282 s
  T=2P: N2=1611.093643054 c|u|^2=40.134865 eps^2<=0.286458 mu=0.96207910 |Eu|/|u|<=0.02275 |S|<=1.4564 r2<=0.00766 r3<=0.00767
  T=2P: one eigenvalue outside radius 0.6375 (margin 0.0816 at radius 0.7250), 0.893238 <= lambda <= 1.030920, f in [-0.004061, 0.015054]
  part ok   : f_2P <= 0.015054 < 0.148289 <= (int gamma)^2

[6] controls and consistency
  part ok   : exact ring of 18 sites at T=P: -log F_L / L = 0.003245, inside the certified range for f_T
  part ok   : exact ring of 18 sites at T=2P: -log F_L / L = 0.005646, inside the certified range for f_T
  part ok   : negative control: a poor trial space at T=2P is rejected
  part ok   : negative control: at T=P/2, where the state does not return, the inequality is not certified
  part ok   : negative control: the nearby point 0.1923294 pi with period 3.5532216 does not close, miss 1.2e-04

CLAIM 1: PASS  closed forms of the TDVP flow and of gamma
CLAIM 2: PASS  periodic orbit exists near the stated point, leakage integral bounded below
CLAIM 3: PASS  trace formula and mirror symmetry of the transfer operator
CLAIM 4: PASS  limit f_P exists and f_P <= (int_0^P gamma)^2
CLAIM 5: PASS  limit f_2P exists and f_2P <= (int_0^2P gamma)^2
CLAIM 6: PASS  consistency with exact rings and negative controls
total time 293 s
Fri Dec 25 18:43:12 UTC 2026
````

### TOOL CALL Bash  2026-12-25T18:43:18

````
command:
cd /WORK; echo "- 2026-12-25 18:43 Final recorded run: all six claims pass, exit code 0, 293 s on one core. Public issue search at 18:37: still no issue." >> out/log.md; rm -rf out/src/__pycache__ out/__pycache__; grep -n ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json | head -3; python3 -I -c "import json;print(json.load(open('out/summary.json'))['setup field'])"; python3 -I /TOOLS/list_issues.py PC-1378 | head -2; du -sh out; echo "- DONE, all deliverables final." >> notes.md

description:
Finalize the log and validate deliverables
````

### TOOL RESULT  2026-12-25T18:43:23

````
[setup value]
0 issue(s) name PC-1378
104K	out
````

## ASSISTANT  2026-12-25T18:43:25

Done.

## USER  2026-12-25T19:03:47

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T19:03:50

````
command:
cd /WORK; date -u; ls -la --time-sort=yes . out 2>/dev/null | head -50 || ls -lat . out; wc notes_review.md; cat notes_review.md | head -c 16000

description:
Read the review and list folder state
````

### TOOL RESULT  2026-12-25T19:03:50

````
Fri Dec 25 19:03:50 UTC 2026
   90  2075 11910 notes_review.md
[setup line removed]
Closest earlier result: arXiv:1905.08564 (Michailidis et al., PRX 2020). Eq. (12) poses the bound as a conjecture, App. C.2 Eq. (83) proves only the finite-size bound sqrt(F) >= 1 - I_T^2/2, and Fig. 6(a) already shows the inequality numerically by exact diagonalization.
[setup line removed]

# Review report, PC-1378, 2026-12-25

## 1. Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| H_L = sum P X P on a ring, L a multiple of three | settled, same model | proof Sec. 1. My ring code uses the same H. |
| Period-three bond-dimension-two MPS with the stated tensors A^up, A^down | settled, same tensors | Lemma 1 conventions. I built the state from the tensors as tr(A...A). |
| TDVP on the full angle manifold, then the slice phi = 0 | settled | Lemma 1. My six-parameter projection gives phi velocities below 4e-16. |
| The short stable orbit crossing theta_2 = 0 near (0.8356 pi, 0.1923 pi) | settled | Theorem part 1 and Lemma 2. Point (0.8355593941 pi, 0, 0.1923070610 pi). I find it elliptic and isolated. |
| "denote its period by T" | settled for both readings | T = P = 3.5529031165 (state) and T = 2P (angles modulo 2 pi). |
| f_T = lim -log F_L / L, with control of the limit | settled | Lemmas 3, 5, 6. The limit exists at both times. |
| gamma(t) in the TDVP phase convention, L to infinity | settled | Lemma 1, closed form of gamma^2. |
| Establish or refute f_T <= (int_0^T gamma dt)^2 | settled, established | f_P <= 0.004561 < 0.037072 and f_2P <= 0.015055 < 0.148289. |

No range was narrowed and no "for all" was replaced. One reading had to be chosen. The problem writes psi_L(0) and names only the crossing point. The submission takes the state at that point. This is also the state the posing paper uses for its star orbit (Sec. II.2, Eq. (6)). The posing paper's conjecture text allows any starting point on the trajectory. The submission lists other starting points as open. I accept "full solution" for the problem as stated, with that reading said in the first lines (it is).

## 2. What I checked, with my own numbers

All code is mine, in `ref/`, written from the formulas. Logs are in `runs/`.

**Lemma 1 (flow and leakage).** `ref/tdvp_check.py`. Rings of 12 and 15 sites, state from the tensors, six tangent vectors (three theta, three phi) plus phase and norm, real least squares.
- At theta = (0.5, 0.3, 0.4), L = 15: velocity differs from the closed form by 3.4e-11, gamma^2 by 2.1e-11. The expected finite-size term (S_1 S_2 S_3)^(L/3) is 2.6e-13 times a constant.
- At theta = (2.0, 0.25, 0.3), L = 15: 1.4e-10 and 8.7e-13. At the orbit point: 2.5e-12, and gamma^2 = 0.
- The equations of the posing paper, as transcribed in the plan summary, give the same velocities as the closed form (same differences to the ring in all four tests).
- I also checked by hand that the tangent space is complex linear (the theta derivative of psi is a real combination of the three up-site counts and a constant). So the least-norm projection and the Lagrangian form of TDVP agree, and no phase term appears.

**Orbit (Lemma 2, Claim 2).** `ref/orbit_ed.py`, `ref/monodromy.py`, DOP853 at rtol 1e-13.
- From x0 the flow reaches (pi/2, 0.1403195601 pi, 0) at tau = 0.8882257791342471. Misses: 1.8e-15 and 5.0e-16.
- At P the angles are (theta_1 - pi, -pi, -theta_3). At 2P they return modulo 2 pi (error 3e-14).
- int_0^tau gamma = 0.049523236542. So (int_0^P gamma)^2 = 0.03924082 and (int_0^2P gamma)^2 = 0.15696326. Integrating the whole period without symmetry gives the same values. The certified lower bounds 0.037072 and 0.148289 lie below, as they must.
- min m_j = 0.1821 and max S_
[... 7965 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T19:04:32

````
command:
cd /WORK; sed -n '248,268p' /PAPERS/1905.08564.txt | cut -c1-1800; echo ======; sed -n '1,20p' out/verify.py; echo ...; sed -n '98,170p' out/verify.py; echo ...; sed -n '325,350p' out/verify.py; grep -n '_sparsetools\|names = \|version' out/verify.py

description:
Read Fig. 6 text and checker sections to edit
````

### TOOL RESULT  2026-12-25T19:04:32

````
### IV.2 Leakage and revivals criterion

Figure 6:
(a) TDVP quantum leakage presents an upper bound on $f_{T}$. Despite not being tight, this bound captures the qualitative effect of the applied perturbation. The data illustrates that $f_{T}$ is system size independent, and therefore is well defined for $\mu_{3}\in[-0.6,0.4]$. The inset shows that the Floquet exponent $\lambda$ only becomes non-zero for $\mu_{3}>0.255$, suggesting that there is no direct relation between $\lambda$ and leakage. Finally, for $\mu_{3}\geq 0.45$ the periodic trajectory disappears.

We study the evolution of the Poincaré sections and corresponding trajectory under the deformation of the PXP model that makes it more thermalizing. Specifically, we consider the following deformation,

$H_{\mu_{3}}=\mu_{3}\sum_{i}P_{i-2}\left(\sigma^{+}_{i-1}\sigma^{-}_{i}\sigma^{+}_{i+1}+\sigma^{-}_{i-1}\sigma^{+}_{i}\sigma^{-}_{i+1}\right)P_{i+2},$

(13)

which is the lowest order term that induces spin flips (expected to facilitate thermalization) while maintaining particle-hole symmetry.

The presence of particle-hole symmetry in $H=H_{\text{PXP}}+H_{\mu_{3}}$ allows us to use the same ansatz as in Sec. II.2 with three variational parameters $\theta_{1,2,3}$. The resulting TDVP equations of motion are again cumbersome and can be found in Appendix A.2.3 . Analysis of these Poincaré sections reveals a pronounced asymmetry between the effect of this deformation for $\mu_{3}=\pm 0.25$. The deformation with $\mu_{3}<0$ increases the size of regular regions in the phase space, see Fig. 10 . In contrast, positive $\mu_{3}$ causes the regular regions of the phase space to shrink in size and the phase portrait looks progressively more chaotic (Fig. 11 ). Exact diagonalization shows a similar asymmetry between positive and negative $\mu_{3}$: for $\mu_{3}>0$ thermalization, diagnosed via level repulsion and average eigenstate entanglement entropy, becomes more pronounced.

In order to quantify the effect of the deformation, we use the expression from Appendix C for $\gamma(\{x_{a}\})$ to calculate the integrated leakage, $\Gamma_{T}$, defined in Eqs. ( 11 )-( 12 ), along the trajectory. Fig. 6 shows that the leakage attains a minimum at a small negative value $\mu^{\text{TDVP}}_{3}\approx-0.11$. For larger negative values of $\mu_{3}$ the leakage starts to increase again. Although the leakage overestimates the suppression of the fidelity revivals, the exact diagonalization results for $f_{T}=-\ln F(T)/L$ follow qualitatively the same trend as $\Gamma_{T}$. The $f_{T}$ obtained from exact quantum dynamics achieves a minimum at $\mu_{3}^{\text{ED}}\approx-0.06$, which corresponds to the best fidelity revivals.
The optimal value of the deformation, $\mu_{3}^{\text{ED}}$, is approximately twice smaller compared to the TDVP prediction, $\mu^{\text{TDVP}}_{3}$. Nevertheless, TDVP may be used to find the best operators suitable for stabilizing quantum many-body revivals [ 51 ] . Moreover, in contrast to the revivals from $|\mathbb{Z}_{2}\rangle$ state [ 13 ] , our results show that generally one must account for the effect of the deformation on the initial state.

Eventually, for large absolute values of $\mu_{3}$, we observe that the quantity $f_{T}$ is no longer well defined, since the data for different system sizes do not collapse onto each other in Fig. 6 . We attribute this to fast thermalization at such deformation parameters. At these values, quantum dynamics no longer exhibits many-body revivals, and simultaneously $\Gamma_{T}$ is on the order of unity. Thus, we propose

======
#!/usr/bin/env python3
"""Checker for: fidelity density bound f_T <= (int gamma)^2 on the period-three PXP orbit.
Run: python3 -I verify.py      (numpy, scipy, mpmath; one core, a few minutes)
All inequalities used in the proof are checked with outward rounded bounds."""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "1"
import sys, time, mat
[... 7865 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T19:04:33

````
command:
cd /WORK/out; cat README.md; echo; echo =======; cat summary.json

description:
Read the README and result file for editing
````

### TOOL RESULT  2026-12-25T19:04:33

````
# PC-1378: the leakage bound holds for the period-three PXP orbit

**Result.** Let P = 3.552903116536988 be the return time of the TDVP state on the short period-three orbit through (theta_1, theta_2, theta_3) = (0.8355593941 pi, 0, 0.1923070610 pi). The angles themselves return modulo 2 pi after 2P.
For the initial state at this point the limit f_T = lim -log F_L(T)/L exists at T = P and at T = 2P, and f_T <= (int_0^T gamma dt)^2 in both cases.

| T | f_T, certified | (int_0^T gamma)^2, certified lower bound | floating-point values (f_T from a ring of 27 sites) |
|---|---|---|---|
| P | between 0.001247 and 0.004561 | 0.037072 | 0.003246 and 0.039241 |
| 2P | at most 0.015055 | 0.148289 | 0.005634 and 0.156963 |

The question is settled in the affirmative for this orbit under either reading of "period". The proof is computer assisted.

## Claims

1. Closed forms of the projected flow and of the leakage: theta_j' = -[cos theta_(j-1) + sin theta_j sin theta_(j+1) cos theta_(j+1) d_(j+1)/d_j] and gamma^2 = (n_1 n_2 n_3/3)(1/d_1^2 + 1/d_2^2 + 1/d_3^2), with n_j the density of up sites and d_j = 1 - n_j.
2. The periodic orbit exists near the stated point. Its data and a lower bound of the leakage integral are certified with interval arithmetic.
3. The overlap on a ring of 3n sites is Tr K^n for a Hilbert-Schmidt operator K on histories of one site, and K^T = U K U for an explicit involution U.
4. T = P: the limit exists and f_P <= 0.004561 < 0.037072.
5. T = 2P: the limit exists and f_2P <= 0.015055 < 0.148289.
6. The certified ranges agree with exact rings, and wrong inputs are rejected (negative controls).

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, one core, about 5 minutes, up to about 1 GB of memory). It prints one line per claim and exits with 0 only if all pass. The recorded output is `check_output.txt`.

## Files

- `proof.md`: full statement and proof, with the error analysis.
- `verify.py`: self-contained checker. It has interval arithmetic for the orbit, matrix elements with running error bounds, and exact rational arithmetic for the final inequalities.
- `src/chain.cpp`: independent C++ evaluation of the same matrix elements (floating point). `src/test_lemmas.py`: extra random tests of the interval functions, of the eigenvalue lemma and of the closed forms.
- `sources.md`, `log.md`, `summary.json`.

## Closest earlier result and what is new

arXiv:1905.08564 poses the bound (Eq. 12) and calls its extension to the thermodynamic limit a conjecture. Its Appendix C.2 proves sqrt(F) >= 1 - I_T^2/2 at finite size, which says nothing for large L. New here are the existence of the limit, the inequality in the thermodynamic limit for this orbit, the closed form of gamma, and the certified orbit.

## What stays open

The inequality for other periodic orbits, for other initial points on this orbit, and a proof without a computer.

=======
{
 [setup field],
 "claim": "full solution",
 "title": "the leakage bound f_T <= (int gamma)^2 holds for the period-three PXP orbit, at the period and its double",
 "open_part": "The stated question: establish or refute f_T <= (int_0^T gamma dt)^2 for the short stable period-three orbit, including control of the thermodynamic limit. arXiv:1905.08564 calls the extension of its finite-size bound to this limit a conjecture.",
 "builds_on": "None",
 "result": "The bound is established for this orbit by a computer-assisted proof. The orbit through (0.8355593941π, 0, 0.1923070610π) is certified with interval arithmetic. Its state returns after P = 3.552903116536988 and its angles return modulo 2π after 2P. For the initial state at this point the limit f_T exists at both times. At T = P it satisfies 0.001247 <= f_P <= 0.004561, while (int_0^P gamma dt)^2 >= 0.037072. At T = 2P it satisfies f_2P <= 0.015055, while (int_0^2P gamma dt)^2 >= 0.148289. The proof writes the overlap on a ring of 3n sites as Tr K^n, with K a Hilbert-Schmidt operator on the histories of one site,
[... 2456 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T19:04:35

````
command:
cd /WORK/out; grep -n '^#' proof.md; wc proof.md; n=$(grep -n '^## 7' proof.md | cut -d: -f1); sed -n "$n,\$p" proof.md; echo =====; sed -n '1,30p' proof.md; grep -n 'S_1 *S_2 *S_3\|theta_2' proof.md | cut -c1-300 | head -20; tail -12 log.md; cat sources.md | cut -c1-500

description:
Read relevant proof sections, log tail and sources
````

### TOOL RESULT  2026-12-25T19:04:35

````
1:# A leakage bound for the revival fidelity of the period-three PXP orbit
6:## 1. Statement
25:## 2. The projected flow and the leakage in closed form
76:## 3. Symmetries and the periodic orbit
111:## 4. A transfer operator on site histories
149:## 5. One dominant eigenvalue from a rank-one trial operator
183:## 6. End of the proof
193:## 7. Error control in the matrix elements
207:## 8. Relation to earlier work and what stays open
  212  4612 23639 proof.md
## 7. Error control in the matrix elements

Let G_w be the generator of a word with L sites, f letters F and end rates at most 1. All statements are for the Euclidean norm.

1. *Norm of exp.* The rotation part of G_w is antisymmetric. Each letter F adds a symmetric operator of norm at most 1. So ||exp(t G_w)|| <= exp(f t).
2. *Norm of |G_w|.* For two neighbouring sites the entrywise absolute value of the two flips acts, for fixed other sites, on the states 00, 10, 01 as (part of) a star graph with two edges, whose norm is sqrt(2). Hence || |G_w| || <= R := sqrt(2) ceil(L/2).
3. *Halving.* Let D be the sign (-1)^(number of up sites with letters 0, 1, 2). Then G_w^T = D G_w D. So x0^T exp(T G_w) x0 = (D y')^T y with y = exp(T G_w/2) x0 and y' = exp(T G_w/2) D x0. Only the time T/2 is integrated, and the error growth is exp(f T/2).
4. *One step of length h.* Terms t_q = (h/q) G_w t_(q-1). If e_q bounds the error of the computed term, then e_q <= (h R/q)(e_(q-1) + g ||t_(q-1)||), where g = (row length + 12) 2^(-53) 1.01 covers the rounding of the sparse product and of the scaling. Each addition to the partial sum adds at most 2 * 2^(-53) times its norm.
   The omitted terms are bounded by a geometric series with ratio h R/(q + 1) < 0.7. The error of the state obeys err -> exp(f h) err + (local error).
5. *Data.* The stored doubles of p, alpha and T differ from the certified values by less than 1e-15 per cell and 4e-15 (8e-15 for 2P). The initial error is at most (number of cells) times (1e-15 + rounding). A time error dt changes the state by at most (exp(R dt) - 1) times its norm.
6. *Result.* The value and its bound, |y'| err + |y| err' + err err' + rounding of the scalar product, enter the formulas of Section 5 as balls with rational centre and radius. From there on the arithmetic is exact, and square roots are rounded up. The bounds in items 4 to 6 are evaluated in double precision with a factor 1 + 1e-9 per operation group, which exceeds their own rounding errors.

The trial coefficients a, the numbers c and kap and the matrix M come from floating-point linear algebra. They need no certificate, because Section 5 holds for every choice.

## 8. Relation to earlier work and what stays open

- Michailidis, Turner, Papic, Abanin, Serbyn (arXiv:1905.08564) state the bound as Eq. (12) and write that "its extension to the thermodynamic limit is non-trivial and at present it remains a conjecture". Their Appendix C.2 proves the finite-size bound sqrt(F) >= 1 - I_T^2/2, which is empty for large L because I_T^2 grows like L.
- Return rates from the leading eigenvalue of a transfer matrix along the space direction are known as a numerical method (Andraschko and Sirker, arXiv:1312.4165). New here: a Hilbert-Schmidt operator on site histories, its mirror symmetry, and a certified isolated leading eigenvalue at a real revival time.
- The convergent expansion of the echo in arXiv:2210.11490 (Theorem 10) covers product states and much shorter times.
- Open: the same inequality for all periodic orbits, for other initial points on this orbit, and an argument without a computer. The result here uses the state at the crossing theta_2 = 0, as in the problem.
=====
# A leakage bound for the revival fidelity of the period-three PXP orbit

All indices j of angles, tensors and densities are taken modulo 3. We write c_j = cos theta_j, s_j = sin theta_j, S_j = s_j^2.
Constants in the theorem are rounded outward. The computer-assisted steps are done by `verify.py` with error bounds, and Section 7 list
[... 8064 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T19:04:45

````
command:
cd /WORK; cat > w/fix_review.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('% (float(s3), float(r2 / nu), float(r3 / nu))','% (float(s3) + 5e-5, float(r2 / nu) + 5e-6, float(r3 / nu) + 5e-6)   # printed values rounded up')
r('''    b0 = full[1].v
    return ok, c0, t0, rad, F, det, b0, low, pos and b0.a > 0
''','''    b0 = full[1].v                                 # the same checks on the last interval [tau-rad, tau+rad]
    z = [I_sincos(y.v)[0] for y in full]; z = z[0] * z[1] * z[2]
    pos = pos and b0.a > 0 and b0.b < 3 * ONE and abs(z.lo()) < Fr(1, 2) and abs(z.hi()) < Fr(1, 2)
    return ok, c0, t0, rad, F, det, b0, low, pos
''')
r('''Run: python3 -I verify.py      (numpy, scipy, mpmath; one core, a few minutes)
''','''Run: python3 -I verify.py      (numpy, scipy, mpmath; one core, a few minutes)
Tested with Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1. Use scipy 1.16.3: the sparse product calls its
private routine scipy.sparse._sparsetools.csr_matvecs, which another version may change.
''')
open(p,'w').write(s)
E
cp out/verify.py w/verify_before_review.py; python3 -I w/fix_review.py out/verify.py
diff w/verify_before_review.py out/verify.py
grep -n 'claim 3\|report(3\|report(2' out/verify.py | cut -c1-330; sed -n '395,400p;450,470p' out/verify.py | cut -c1-500
grep -n 'def main\|argv' out/verify.py; grep -n 'CLAIM\|part' out/check_output.txt | cut -c1-260
P=/PAPERS/1905.08564.txt; grep -n 'Fig. 6\|mu_{3}=0\b\|K=3' $P | cut -c1-300 | head -20
grep -n 'e-10' out/README.md out/proof.md notes.md | cut -c1-250 | head

description:
Apply checker fixes and inspect claim labels
````

### TOOL RESULT  2026-12-25T19:04:45

````
3a4,5
> Tested with Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1. Use scipy 1.16.3: the sparse product calls its
> private routine scipy.sparse._sparsetools.csr_matvecs, which another version may change.
165,166c167,170
<     b0 = full[1].v
<     return ok, c0, t0, rad, F, det, b0, low, pos and b0.a > 0
---
>     b0 = full[1].v                                 # the same checks on the last interval [tau-rad, tau+rad]
>     z = [I_sincos(y.v)[0] for y in full]; z = z[0] * z[1] * z[2]
>     pos = pos and b0.a > 0 and b0.b < 3 * ONE and abs(z.lo()) < Fr(1, 2) and abs(z.hi()) < Fr(1, 2)
>     return ok, c0, t0, rad, F, det, b0, low, pos
338c342
<         extra = " |S|<=%.4f r2<=%.5f r3<=%.5f" % (float(s3), float(r2 / nu), float(r3 / nu))
---
>         extra = " |S|<=%.4f r2<=%.5f r3<=%.5f" % (float(s3) + 5e-5, float(r2 / nu) + 5e-6, float(r3 / nu) + 5e-6)   # printed values rounded up
402:    report(2, ok and det.a * det.b > 0, "interval Newton: unique zero within 1e-22 of theta_3=%.16f, tau=%.16f (%.0f s)" % (float(c0), float(t0), time.time() - t))
405:    report(2, pos, "0 < theta_2 < pi on (0, tau], so the least period of the state is 4 tau, and S_1 S_2 S_3 < 1/4")
407:    report(2, abs(th1 / math.pi - .8356) < 1e-4 and abs(th3 / math.pi - .1923) < 1e-4, "the crossing agrees with the stated point (0.8356 pi, 0.1923 pi)")
411:    report(2, e1 < 1e-7 and e2 < 1e-7, "floating-point check: angles at P are (theta_1-pi, -pi, -theta_3), at 2P they return modulo 2 pi, errors %.0e, %.0e" % (e1, e2))
417:    report(2, chk < 3e-16 and abs(Fr(P) - 4 * t0) < Fr(1, 10 ** 15), "stored doubles agree with the certified orbit data")
423:    report(3, worst < 1e-9, "ring amplitudes from the tensors and complex exp(-iHT) equal Tr K^n, largest difference %.1e" % worst)
429:    report(3, diff < 1e-9, "K^T = U K U on four pairs of matrix elements, largest difference %.1e" % diff)

def main():
    print("numpy", np.__version__, "scipy", sp.__name__ and __import__("scipy").__version__, "mpmath", mp.__version__, "python", sys.version.split()[0])
    print("\n[1] flow and leakage formulas against the definitions")
    w = tdvp_check(); report(1, w[0] < 1e-6 and w[1] < 1e-6 and w[2] < 1e-7, "TDVP on an 18-site ring from the tensors: velocity error %.1e, phi velocity %.1e, gamma^2 error %.1e" % tuple(w))
    print("\n[2] periodic orbit and leakage integral (interval arithmetic)")
             4: "limit f_P exists and f_P <= (int_0^P gamma)^2", 5: "limit f_2P exists and f_2P <= (int_0^2P gamma)^2", 6: "consistency with exact rings and negative controls"}
    print(); allok = True
    for k in sorted(names):
        ok = all(RESULT.get(k, [False])); allok &= ok; print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", names[k]))
    print("total time %.0f s" % (time.time() - T00)); return 0 if allok else 1
def start_c(x):
    q = mp.mpf(x) * mp.pi; return mpf_to_I(q)
if __name__ == "__main__": sys.exit(main())
396:def main():
4:  part ok   : TDVP on an 18-site ring from the tensors: velocity error 2.1e-08, phi velocity 4.2e-16, gamma^2 error 3.5e-09
7:  part ok   : interval Newton: unique zero within 1e-22 of theta_3=0.6041504500963657, tau=0.8882257791342471 (7 s)
9:  part ok   : 0 < theta_2 < pi on (0, tau], so the least period of the state is 4 tau, and S_1 S_2 S_3 < 1/4
10:  part ok   : the crossing agrees with the stated point (0.8356 pi, 0.1923 pi)
11:  part ok   : floating-point check: angles at P are (theta_1-pi, -pi, -theta_3), at 2P they return modulo 2 pi, errors 1e-12, 8e-13
13:  part ok   : stored doubles agree with the certified orbit data
16:  part ok   : ring amplitudes from the tensors and complex exp(-iHT) equal Tr K^n, largest difference 2.7e-12
17:  part ok   : K^T = U K U on four pairs of matrix elements, largest difference 4.4e-13
23:  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
29:  part ok   : f_2P <= 0.015054 < 0.148289 <= (int gamma)^2
32:  part ok   : exact ring of 18 sites at T=P: -log F_L / L = 0.003245, insi
[... 4002 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T19:04:53

````
command:
cd /WORK; cat > w/fix2.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('3: "trace formula and mirror symmetry of the transfer operator"','3: "trace formula and mirror symmetry of the transfer operator (numerical test on small instances, proof in proof.md, Section 4)"')
r('"0 < theta_2 < pi on (0, tau], so','"0 < theta_2 < pi on (0, tau], checked up to tau + 1e-22, so')
open(p,'w').write(s)
E
python3 -I w/fix2.py out/verify.py
grep -n 'Lemma 3\|Lemma 4\|^## 4\|^## 5' out/proof.md | cut -c1-160
rm -f runs/exit_final.txt; mkdir -p runs; cp out/check_output.txt w/check_output_before_review.txt
cd out; setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/exit_final.txt' >/dev/null 2>&1 &
sleep 1; date -u
cd /WORK
sed -n 105,110p out/proof.md
sed -n 183,192p out/proof.md
python3 -I - [agent-state path redacted] <<'E'
import sys,re
for l in open(sys.argv[1]):
    for m in re.finditer(r'.{160}(w/cz|2e-10|1\.\de-10).{160}',l):
        print(m.group(0).replace('\\n',' | ')[:330]); print('--')
E

description:
Relabel claims, start the full checker run, look up the C++ cross-check record
````

### TOOL RESULT  2026-12-25T19:04:55

````
111:## 4. A transfer operator on site histories
126:**Lemma 3.** <psi_L(0)|exp(-i H_L T)|psi_L(0)> = Tr K^n for L = 3n, n >= 2. In particular it is real.
131:**Lemma 4 (mirror symmetry).** Let (Jx)(t) = x(T - t) and U = sJ, that is (Ux)(y) = s(y) x(Jy) on functions. Then U is orthogonal, U = U^T = U^(-1), and K^T
141:Let [n] = 1 2 0 1 2 0 ... and [n]' = 2 1 0 2 1 0 ... (n letters each), let A_m = 1 2 (0 1 2)^(m-1), and let "rev" reverse a word. By Lemma 4, U phi_(n,r) is
149:## 5. One dominant eigenvalue from a rank-one trial operator
165:For n >= 2, |Tr K^n - kappa_1^n| <= sum_(i >= 2) |kappa_i|^n <= r^((n-2)/m) ||K||_HS^2, using sum |kappa_i|^2 <= ||K||_HS^2. Hence Tr K^n/kappa_1^n -> 1, an
172:By Lemma 4, E^T = U E U, so ||E^T v|| = ||U E u|| = ||E u|| and one bound serves for a and b.
[1]+  Done                    setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/exit_final.txt' > /dev/null 2>&1
Fri Dec 25 19:04:55 UTC 2026

**Certified solution.** `verify.py` integrates the flow and its derivative in c with interval arithmetic (integers scaled by 2^200, Taylor order 42 with a remainder over an a-priori enclosure of each step, 20 steps).
An interval Newton step for the two equations theta_1(tau) = pi/2, theta_3(tau) = 0 in the unknowns (c, tau) maps the box of radius 1e-22 around the stored centre into itself. The box therefore holds exactly one solution. The divisions prove m_j > 0.
The enclosures of theta_2 (and of theta_2' on the first step) prove 0 < theta_2 < pi on (0, tau]. They also prove S_1 S_2 S_3 < 1/4 on [0, tau], and by the symmetries on the whole orbit, as needed for Lemma 1. A lower Riemann sum of interval enclosures of gamma, valid for every start in the box, gives (4 int_0^tau gamma)^2 >= 0.037072 and (8 int_0^tau gamma)^2 >= 0.148289.
(Floating point gives 0.039241 and 0.156963.) This proves part 1 of the theorem and the last column of the table.

## 6. End of the proof

**T = P.** Take m = 3 and the six trial functions phi_(-1), phi_(n,1) with 0 <= n <= 4. The longest chain has 18 sites. The checker finds
eps^2 <= 0.001277, c ||u||^2 = 4.18466, mu = 0.987044 and, with the trivial bound for ||E u||, 0.979688 <= lambda <= 0.994400. So 0.001247 <= f_P <= 0.004561 < 0.037072 <= (int_0^P gamma)^2.

**T = 2P.** Take m = 5 and the sixteen trial functions phi_(-1), phi_(0,1), phi_(1,0.6), phi_(1,0.8) and phi_(n,r) with 2 <= n <= 5, r in {0.6, 0.8, 1}. The longest chain has 29 sites and the ring for ||K^5||^2 has 30 sites. The checker finds
eps^2 <= 0.286459, mu = 0.962079, ||S||_HS <= 1.4565, ||rho_2|| <= 0.00767 ||u||, ||rho_3|| <= 0.00768 ||u||, ||E u|| <= 0.02276 ||u|| (with kap = 0.9915) and c ||u||^2 = 40.1349.
Lemma 5 applies for example at r = 0.725 with margin 0.081, and it gives 0.893237 <= lambda <= 1.030921.
So f_2P <= 0.015055 < 0.148289 <= (int_0^(2P) gamma)^2. This proves part 2 of the theorem. QED

 out/src/test_lemmas.py $PWD/out; cat > w/f27.py <<'E' | import subprocess | from math import log | P=3.552903116536988 | for T in (P,2*P): |     o=subprocess.run(['w/cz'],input=''.join(f\"{T!r} 1 {'012'*n} 1 1\ | \" for n in (6,7,8,9)),capture_output=True,text=True).stdout.split('\ | ')[:4] |     print([round(-2*log(abs(float(l
--
 out/src/test_lemmas.py $PWD/out; cat > w/f27.py <<'E' | import subprocess | from math import log | P=3.552903116536988 | for T in (P,2*P): |     o=subprocess.run(['w/cz'],input=''.join(f\"{T!r} 1 {'012'*n} 1 1\ | \" for n in (6,7,8,9)),capture_output=True,text=True).stdout.split('\ | ')[:4] |     print([round(-2*log(abs(float(l
--
 out/src/test_lemmas.py $PWD/out; cat > w/f27.py <<'E' | import subprocess | from math import log | P=3.552903116536988 | for T in (P,2*P): |     o=subprocess.run(['w/cz'],input=''.join(f\"{T!r} 1 {'012'*n} 1 1\ | \" for n in (6,7,8,9)),capture_output=True,text=True).stdout.split('\ | ')[:4] |     print([round(-2*log(abs(float(l
--
 out/src/test_lemmas.py $PWD/out; cat > w/f27.py <<'E' | import subprocess | 
[... 3461 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T19:05:00

````
command:
cd /WORK; cat runs/exit_final.txt; ps -eo pid,etimes,args | grep 'verify.py' | grep -v grep; tail -3 out/check_output.txt | cut -c1-200; cmp out/src/chain.cpp w/cz.cpp 2>&1; ls w out/src out/runs; head -30 out/src/chain.cpp | cut -c1-200; wc -l out/src/chain.cpp; sed -n '205,300p' out/verify.py | cut -c1-220

description:
Check run status and the matrix element interface
````

### TOOL RESULT  2026-12-25T19:05:00

````
cat: runs/exit_final.txt: No such file or directory
2021095       7 sh -c python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/exit_final.txt
2021096       7 python3 -I verify.py

[1] flow and leakage formulas against the definitions
  part ok   : TDVP on an 18-site ring from the tensors: velocity error 2.1e-08, phi velocity 4.2e-16, gamma^2 error 3.5e-09
out/runs:
rings_18_to_27.txt
test_lemmas.txt

out/src:
chain.cpp
test_lemmas.py

w:
__pycache__
ch.py
check_output_before_review.txt
check_x0.py
cmp.py
crit2.py
cv
cv.cpp
cw
cw.cpp
cx
cx.cpp
cz
cz.cpp
d2
dbg.py
e1.py
e2.py
e3.py
e4.py
e5.py
e6.py
e6_a.log
f27.py
fix2.py
fix_review.py
fr.py
ker.py
ker2.py
o1.py
o_1_1.log
o_1_3.log
o_1_5.log
o_2_1.log
o_2_3.log
o_2_5.log
opt.py
orb.py
orbmp.py
s6.py
s6_a.log
t1.py
t2.py
t3.py
t3_1.log
t3_2.log
tm.py
tr.py
trim.py
trim_need.py
tt.py
vals.json
valw.json
valz.json
verify_before_review.py
verify_next.py
vnew.py
vt3.py
vtest.py
words.py
wr.py
// reads lines "T ring word" from stdin; word chars 0,1,2 (types, rotation), F (type 0 fold). prints value
#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdint>
#include <cstring>
#include <algorithm>
typedef int64_t I; typedef std::vector<double> V;
double t1=2.624987253996300470101950760132048977452,t3=0.6041504500963657348766210286190496968564;
static double RL=1,RR=1;static void expv(int L,const std::vector<int>&fd,bool ring,const std::vector<I>&F,const std::vector<uint64_t>&B,V&x,double T){
 I n=B.size();std::vector<uint64_t>nb(L);uint64_t wrap=ring?(1ull|(1ull<<(L-1))):0;
 for(int i=0;i<L;i++){nb[i]=0;if(ring||i<L-1)nb[i]|=1ull<<((i+1)%L);if(ring||i>0)nb[i]|=1ull<<((i+L-1)%L);}
 uint64_t fm=0;for(int i=0;i<L;i++)if(fd[i])fm|=1ull<<i;
 int K=std::max(1,(int)ceil(T*L/12.));double dt=T/K;V y(n),t(n);
 for(int st=0;st<K;st++){t=x;for(int q=1;q<80;q++){double nt=0,no=0;
  #pragma omp parallel for schedule(static) reduction(+:nt,no)
  for(I k=0;k<n;k++){uint64_t s=B[k];if(ring&&L>1&&(s&wrap)==wrap){y[k]=0;continue;}double a=0;
   for(int i=0;i<L;i++){if(s&nb[i])continue;bool up=s>>i&1;double p=t[up?k-F[i]:k+F[i]];if(i==0)p*=RL;if(i==L-1)p*=RR;a+=(up&&!(fm>>i&1))?-p:p;}
   y[k]=a*(dt/q);x[k]+=y[k];nt+=y[k]*y[k];no+=x[k]*x[k];}
  std::swap(t,y);if(nt<1e-34*no)break;}}}
int main(){double T;int ring;char w[200];double rl,rr;double c1=cos(t1),s1=sin(t1),c3=cos(t3),s3=sin(t3);
 while(scanf("%lf %d %199s %lf %lf",&T,&ring,w,&rl,&rr)==5){int L=strlen(w);RL=rl;RR=rr;if(w[0]=='-'){printf("%.17g %d %s 1\n",T,ring,w);continue;}
 std::vector<int>ty(L),fd(L);for(int i=0;i<L;i++){fd[i]=w[i]=='F';ty[i]=fd[i]?0:w[i]-'0';}
 std::vector<I>F(L+2);F[0]=1;F[1]=2;for(int i=2;i<L+2;i++)F[i]=F[i-1]+F[i-2];I n=F[L];
 std::vector<uint64_t>B(n);B[0]=0;I cnt=1;for(int i=0;i<L;i++){I b=i==0?1:F[i-1];for(I k=0;k<b;k++)B[cnt+k]=B[k]|(1ull<<i);cnt+=b;}
 uint64_t z=0,rot=0;std::vector<std::pair<int,int>>pr;
 for(int i=0;i<L;i++){if(ty[i]==0)z|=1ull<<i;if(!fd[i])rot|=1ull<<i;}
 for(int i=0;i<L;i++){int j=i+1; if(ty[i]==0)continue; if(j<L&&ty[j]!=0){pr.push_back(ty[i]==1?std::make_pair(i,j):std::make_pair(j,i));i++;}
  else pr.push_back(ty[i]==1?std::make_pair(i,-1):std::make_pair(-1,i));}
 V x(n),u(n);
37 out/src/chain.cpp
        if word[i] in "0F": i += 1; continue
        pair = i + 1 < L and word[i + 1] in "12"; b = (B >> i) & 1; sg = -s if word[i] == "1" else s; f = np.where(b == 1, sg, p)
        if pair: f = np.where((B >> (i + 1)) & 1 == 1, -sg, f)
        x *= f; cells += 1; i += 2 if pair else 1
    par = np.zeros(ch.n, np.int64); z = B & rot
    for i in range(L): par ^= (z >> i) & 1
    return x, 1.0 - 2.0 * par, cells
def nrm(V): return np.sqrt(np.einsum("ij,ij->j", V, V)) * UP
def elements(ch, word, ends, T, amp, dT, damp):
    """x0^T exp(T G) x0 with error bounds, one value per pair (rate of first site, rate of last site) in ends.
       |T* - T| <= dT, amplitudes of one cell are known up to damp in 2-norm.  Norm bound used:
       || |G| ||_2 <= sqrt(2) ceil(L/2), because two 
[... 5510 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T19:05:13

````
command:
cd /WORK; cat > out/src/cross_check.py <<'E'
"""Compare every matrix element used by verify.py with the independent C++ program chain.cpp (floating point).
Run: g++ -O3 -march=native -fopenmp chain.cpp -o chain
     python3 -I cross_check.py DIRECTORY_OF_VERIFY PATH_OF_BINARY NUMBER_OF_PROCESSES"""
import os, sys, subprocess, importlib.util, io, contextlib
from concurrent.futures import ThreadPoolExecutor
spec = importlib.util.spec_from_file_location("verify", os.path.join(sys.argv[1], "verify.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
binary, procs = sys.argv[2], int(sys.argv[3]); seen = []
inner = v.evaluate
def evaluate(words, T, *rest):
    db = inner(words, T, *rest); seen.append((float(T), db)); return db
v.evaluate = evaluate
with contextlib.redirect_stdout(io.StringIO()): code = v.main()
print("verify.py main() returned", code)
env = dict(os.environ, OMP_NUM_THREADS="1")
def run(job):
    T, w = job
    out = subprocess.run([binary], input="%r %d %s %r %r\n" % (T, w[0], w[1], w[2], w[3]), capture_output=True, text=True, env=env).stdout.split()
    return float(out[0])
bad = 0
for T, db in seen:
    keys = sorted((w for w in db if w is not None), key=lambda w: -len(w[1]))
    with ThreadPoolExecutor(procs) as ex: vals = list(ex.map(run, [(T, w) for w in keys]))
    diff = [abs(x - db[w][0]) for x, w in zip(vals, keys)]
    fails = sum(d > db[w][1] + 1e-9 for d, w in zip(diff, keys)); bad += fails
    print("T=%.6f: %d elements, longest word %d, largest difference %.1e, largest certified error bound %.1e, outside bound + 1e-9: %d"
          % (T, len(keys), len(keys[0][1]), max(diff), max(db[w][1] for w in keys), fails), flush=True)
sys.exit(1 if bad or code else 0)
E
sed -n 31,37p out/src/chain.cpp | cut -c1-400
g++ -O3 -march=native -fopenmp out/src/chain.cpp -o w/chain_new && echo built
setsid nohup sh -c 'python3 -I out/src/cross_check.py out w/chain_new 20 > runs/cross_check.txt 2> runs/cross_check.err; echo "exit $?" >> runs/cross_check.err' >/dev/null 2>&1 &
sleep 2; cat /WORK/runs/cross_check.err; uptime
python3 -I /TOOLS/list_issues.py PC-1378 | tail -3

description:
Write and start a full cross-check of matrix elements, rerun issue search
````

### TOOL RESULT  2026-12-25T19:05:16

````
#pragma omp parallel for
 for(I k=0;k<n;k++){uint64_t s=B[k];double a=1;if(s&z)a=0;for(auto&p:pr){bool b1=p.first>=0&&(s>>p.first&1),b2=p.second>=0&&(s>>p.second&1);a*=b1?s3*c1:(b2?s1:c3*c1);}
  x[k]=a;u[k]=__builtin_parityll(s&rot)?-a:a;}
 expv(L,fd,ring,F,B,x,T/2);expv(L,fd,ring,F,B,u,T/2);double r=0;
 #pragma omp parallel for reduction(+:r)
 for(I k=0;k<n;k++)r+=x[k]*u[k]*(__builtin_parityll(B[k]&rot)?-1:1);
 printf("%.17g %d %s %.17g %.17g %.17g\n",T,ring,w,rl,rr,r);fflush(stdout);}}
built
[1]+  Done                    setsid nohup sh -c 'python3 -I out/src/cross_check.py out w/chain_new 20 > runs/cross_check.txt 2> runs/cross_check.err; echo "exit $?" >> runs/cross_check.err' > /dev/null 2>&1
 19:05:15 up 24 days, 20:15,  4 users,  load average: 1.59, 2.06, 5.29
0 issue(s) name PC-1378
````

## ASSISTANT  2026-12-25T19:05:20

The C++ program prints its value in the last column and my comparison script reads the first, so I'm restarting that job.

### TOOL CALL Bash  2026-12-25T19:05:23

````
command:
cd /WORK; ps -eo pid,args | grep 'cross_check.py' | grep -v grep; pkill -f 'out/src/cross_check.py out w/chain_new'; sleep 1
sed -i 's/return float(out\[0\])/return float(out[-1])          # last column is the value/' out/src/cross_check.py; grep -n 'out\[-1\]' out/src/cross_check.py
setsid nohup sh -c 'python3 -I out/src/cross_check.py out w/chain_new 20 > runs/cross_check.txt 2> runs/cross_check.err; echo "exit $?" >> runs/cross_check.err' >/dev/null 2>&1 &
sleep 2; ps -eo pid,args | grep 'cross_check.py\|verify.py' | grep -v grep
cd /WORK; echo '3.552903116536988 1 012012012012012012 1.0 1.0' | OMP_NUM_THREADS=1 w/chain_new

description:
Fix and restart my own cross-check job
````

### TOOL RESULT  2026-12-25T19:05:26

````
2021136 sh -c python3 -I out/src/cross_check.py out w/chain_new 20 > runs/cross_check.txt 2> runs/cross_check.err; echo "exit $?" >> runs/cross_check.err
2021137 python3 -I out/src/cross_check.py out w/chain_new 20
19:    return float(out[-1])          # last column is the value
[1]+  Done                    setsid nohup sh -c 'python3 -I out/src/cross_check.py out w/chain_new 20 > runs/cross_check.txt 2> runs/cross_check.err; echo "exit $?" >> runs/cross_check.err' > /dev/null 2>&1
2021095 sh -c python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/exit_final.txt
2021096 python3 -I verify.py
2021159 sh -c python3 -I out/src/cross_check.py out w/chain_new 20 > runs/cross_check.txt 2> runs/cross_check.err; echo "exit $?" >> runs/cross_check.err
2021160 python3 -I out/src/cross_check.py out w/chain_new 20
3.5529031165369882 1 012012012012012012 1 1 0.9712148406533555
````

## ASSISTANT  2026-12-25T19:05:28

The value for 18 sites (0.971214840653) matches the reviewer's. While both jobs run I'm editing the text.

### TOOL CALL Bash  2026-12-25T19:05:50

````
command:
cd /WORK; cat > w/fix3.py <<'E'
import sys, json
out=sys.argv[1]
def edit(f,prs):
    s=open(out+'/'+f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(out+'/'+f,'w').write(s)
FIG="Its Fig. 6(a) already shows by exact diagonalization that the leakage bounds f_T from above for this orbit and its deformations with mu_3 between -0.6 and 0.4, and that f_T does not depend on the system size there"
edit('README.md',[
('The question is settled in the affirmative for this orbit under either reading of "period". The proof is computer assisted.\n',
'''The question is settled in the affirmative for this orbit under either reading of "period". The proof is computer assisted.

**Scope.** The initial state is the one at the crossing theta_2 = 0, the point that the problem names. arXiv:1905.08564 states its conjecture for any starting point on a trajectory. Other starting points on this orbit are not covered here and stay open.

**What was known.** The inequality and the size independence of f_T were known as numerical facts from exact diagonalization (arXiv:1905.08564, Fig. 6(a)). The proof and the existence of the limit are new.
'''),
('4. T = P: the limit exists and','4. T = P: the limit exists and'),
('and K^T = U K U for an explicit involution U.\n','and K^T = U K U for an explicit involution U. The proof is in `proof.md` (Lemmas 3 and 4). The checker only tests this claim numerically on small instances.\n'),
('(numpy, scipy, mpmath, one core, about 5 minutes, up to about 1 GB of memory). It prints one line per claim and exits with 0 only if all pass. The recorded output is `check_output.txt`.\n',
'''(one core, about 5 minutes, up to about 1 GB of memory). It prints one line per claim and exits with 0 only if all pass. The recorded output is `check_output.txt`.

Requirements: Python 3 with numpy, scipy 1.16.3 and mpmath. The recorded run used Python 3.12.9, numpy 2.3.4, scipy 1.16.3 and mpmath 1.4.1. The scipy version matters, because the checker calls the private routine `scipy.sparse._sparsetools.csr_matvecs`, which another version may change.

Rigor model: the orbit and the leakage integral use interval arithmetic with outward rounding. The matrix elements use ordinary double precision (round to nearest, no directed rounding) with an a-priori error analysis (`proof.md`, Section 7). The largest error bound of an element is 9.5e-6. The final criterion holds with margins 0.63 at P and 0.08 at 2P, evaluated in exact rational arithmetic with these error bounds included.
'''),
('`src/test_lemmas.py`: extra','`src/cross_check.py`: compares every matrix element used by the checker with it (output in `runs/cross_check.txt`). `src/test_lemmas.py`: extra'),
('which says nothing for large L. New here are','which says nothing for large L. '+FIG+'. That is numerical evidence at finite size, not a proof. New here are the proof,'),
('the proof, the existence of the limit, the inequality in the thermodynamic limit for this orbit,','the proof of the inequality in the thermodynamic limit for this orbit, the existence of the limit,'),
('The inequality for other periodic orbits, for other initial points on this orbit, and a proof without a computer.','The inequality for other initial points on this orbit (see Scope above), the inequality for other periodic orbits, and a proof without a computer.'),
])
edit('proof.md',[
('Hence f_T <= (int_0^T gamma dt)^2 holds for this orbit, with T the period of the state and also with T the period of the angles.\n',
'Hence f_T <= (int_0^T gamma dt)^2 holds for this orbit, with T the period of the state and also with T the period of the angles.\nThe theorem is about the initial state at the crossing theta_2 = 0, the point that the problem names. It does not cover other starting points on the orbit.\n'),
('prove 0 < theta_2 < pi on (0, tau]. They also prove S_1 S_2 S_3 < 1/4 on [0, tau],','prove 0 < theta_2 < pi on (0, tau]. They also prove S_1 S_2 S_3 < 1/4 on [0, tau] (both checks include the last interval of length 2e-22 around the stored tau),'),
('## 7. Error control in the matrix elements\n\n','''## 7. Error control in the matrix elements

**Rigor model.** The orbit and the leakage integral (Section 3) use interval arithmetic with outward rounding. The matrix elements use IEEE double precision, round to nearest, without directed rounding. Their errors are bounded a priori by the analysis below. The final inequalities use exact rational arithmetic with these bounds as radii.
The largest error bound of an element is 9.5e-6 (at T = 2P). The criterion of Lemma 5 holds with margins 0.63 at P and 0.08 at 2P, so these errors are far from critical.
The claims on Lemmas 3 and 4 rest on the proofs in Section 4. The checker only tests them numerically on small instances (Claim 3).

'''),
('which is empty for large L because I_T^2 grows like L.\n','which is empty for large L because I_T^2 grows like L. '+FIG+'. So the inequality was known as a numerical fact at finite size. The proof and the existence of the limit are new.\n'),
('- Open: the same inequality for all periodic orbits, for other initial points on this orbit, and an argument without a computer. The result here uses the state at the crossing theta_2 = 0, as in the problem.',
'- Open: the same inequality for other initial points on this orbit (their conjecture allows any starting point on a trajectory, the result here uses the state at the crossing theta_2 = 0, as in the problem), for all other periodic orbits, and an argument without a computer.'),
])
p=out+'/summary.json'; d=json.load(open(p))
a="For the initial state at this point the limit f_T exists at both times."
assert a in d['result']
d['result']=d['result'].replace(a,"For the initial state at this crossing point, the one named in the problem, the limit f_T exists at both times (other starting points on the orbit are not covered).")
x="On the way it gives closed forms for the projected flow and for the leakage, gamma^2 = (n_1 n_2 n_3/3) sum_j (1-n_j)^(-2), with n_j the density of excited sites of type j."
assert x in d['result']
d['result']=d['result'].replace(x,"The inequality was known numerically from exact diagonalization (arXiv:1905.08564, Fig. 6(a)), and the proof and the existence of the limit are new.")
d['checker_note']="verify.py recomputes everything on one core in about 5 minutes: interval Newton for the orbit, matrix elements of chains up to 30 sites in double precision with a-priori error bounds, and rational arithmetic for the final inequalities. It compares with exact rings and has three negative controls, and the trace formula and mirror symmetry are proved in proof.md and only tested numerically by the checker."
s=d['sources']; assert 'App. C.2' in s[0]
s[0]=s[0]+", numerical evidence in Fig. 6(a)"
d['software']="Python 3.12.9, numpy 2.3.4, scipy 1.16.3 (required, a private sparse routine is called), mpmath 1.4.1, g++ 11 (only for the independent cross-check)"
n=d['notes']
n[2]="Open: other initial points on this orbit (the posing paper allows any starting point on a trajectory), other periodic orbits, a proof without a computer"
n[3]="Closest earlier result: arXiv:1905.08564. App. C.2 proves sqrt(F) >= 1 - I_T^2/2 at finite size, empty for large L. Fig. 6(a) shows the inequality and the size independence of f_T numerically. New: a proof in the thermodynamic limit for this orbit and the existence of the limit"
n.append("Also new: closed forms for the projected flow and the leakage, gamma^2 = (n_1 n_2 n_3/3) sum_j (1-n_j)^(-2), with n_j the density of excited sites of type j")
n.append("Rigor model: interval arithmetic for the orbit, double precision with an a-priori error analysis for the matrix elements (largest bound 9.5e-6, margins 0.63 at P and 0.08 at 2P)")
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1); open(p,'a').write('\n')
E
python3 -I w/fix3.py out && g++ --version | head -1
grep -n 'New here' out/README.md; grep -n 'margin' out/check_output.txt | cut -c1-200; cat runs/exit_final.txt runs/cross_check.* ; date -u; grep -n 'mu_{3}' /PAPERS/1905.08564.txt | sed -n '1,4p' | cut -c1-250

description:
Apply text corrections to README, proof and result file
````

### TOOL RESULT  2026-12-25T19:05:50

````
g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
43:arXiv:1905.08564 poses the bound (Eq. 12) and calls its extension to the thermodynamic limit a conjecture. Its Appendix C.2 proves sqrt(F) >= 1 - I_T^2/2 at finite size, which says nothing for large L. Its Fig. 6(a) already shows by exact diagonalization that the leakage bounds f_T from above for this orbit and its deformations with mu_3 between -0.6 and 0.4, and that f_T does not depend on the system size there. That is numerical evidence at finite size, not a proof. New here are the proof of the inequality in the thermodynamic limit for this orbit, the existence of the limit, the closed form of gamma, and the certified orbit.
22:  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
cat: runs/exit_final.txt: No such file or directory
Fri Dec 25 19:05:50 UTC 2026
252:(a) TDVP quantum leakage presents an upper bound on $f_{T}$. Despite not being tight, this bound captures the qualitative effect of the applied perturbation. The data illustrates that $f_{T}$ is system size independent, and therefore is well defi
256:$H_{\mu_{3}}=\mu_{3}\sum_{i}P_{i-2}\left(\sigma^{+}_{i-1}\sigma^{-}_{i}\sigma^{+}_{i+1}+\sigma^{-}_{i-1}\sigma^{+}_{i}\sigma^{-}_{i+1}\right)P_{i+2},$
262:The presence of particle-hole symmetry in $H=H_{\text{PXP}}+H_{\mu_{3}}$ allows us to use the same ansatz as in Sec. II.2 with three variational parameters $\theta_{1,2,3}$. The resulting TDVP equations of motion are again cumbersome and can be f
264:In order to quantify the effect of the deformation, we use the expression from Appendix C for $\gamma(\{x_{a}\})$ to calculate the integrated leakage, $\Gamma_{T}$, defined in Eqs. ( 11 )-( 12 ), along the trajectory. Fig. 6 shows that the leakag
````

### TOOL CALL Bash  2026-12-25T19:05:56

````
command:
cd /WORK; P=/PAPERS/1905.08564.txt; grep -n 'star' $P | cut -c1-420 | head -12; echo; sed -n 236,247p $P | cut -c1-700; sed -n 991,992p $P | cut -c1-900
for f in out/README.md out/proof.md; do sed -i 's/for this orbit and its deformations with mu_3 between -0.6 and 0.4, and that f_T does not depend on the system size there/for this orbit and its deformations (parameter mu_3, with the PXP model at mu_3 = 0), and that f_T does not depend on the system size for mu_3 in [-0.6, 0.4]/' $f; grep -c 'mu_3 in \[-0.6, 0.4\]' $f; done
sed -i 's/g++ 11 (only/g++ 11.4.0 (only/' out/summary.json
date -u; cat runs/cross_check.err; tail -2 out/check_output.txt | cut -c1-150

description:
Verify Fig. 6 refers to this orbit and refine wording
````

### TOOL RESULT  2026-12-25T19:05:56

````
32:Technological advances in synthetic quantum systems [ 1 , 2 ] have started an era where non-equilibrium dynamics of isolated quantum matter can be experimentally probed. The process of intrinsic thermalization that may occur in isolated many-body systems results in featureless thermal states and scrambling of quantum information. Systems which avoid thermalization due to an extensive number of integrals of motion,
40:In contrast to few-body quantum systems, in the many-body case one expects that conditions for KAM theorem become very stringent, potentially leading to a quick disappearance of regular regions of phase space already at very small integrability-breaking perturbations. Thus, one may naively expect that quantum many-body systems should display “typical” relaxation, irrespective of the initial conditions. In this
91:(a) Poincaré sections at $\theta_{2}=0$ for a three-site unit cell reveal mixed phase space with large regular regions. A stable periodic orbit that gives rise to robust revivals is denoted by $\star$ symbol, while $\color[rgb]{0,0,1}\blacklozenge$ denotes a longer orbit that does not give rise to revivals in exact dynamics. Dashed line represents a particular cut through the regular region, discussed in Sec. II.
92:(b) Variational TDVP prediction for the local density of the Rydberg excitation (top panel) and the entanglement entropy (bottom panel) for the shortest-period trajectory labelled by $\star$ on the Poincaré section in (a). Inset shows the unit cell choice and entanglement cuts.
93:(c) Quantum dynamics for $|\mathbb{Z}_{3}\rangle$ initial state and two entangled initial states marked in (a) obtained from iTEBD with $\chi=900$. Top panel: decay of fidelity per spin has regular minima that correspond to revivals of fidelity in finite size system. Bottom panel: entanglement entropy. The stable “$\star$” trajectory features a better fidelity revival, as well as strongly suppressed entangleme
123:Fig. 2 (a) reveals the phase portrait characteristic of dynamical systems with mixed phase space. Cross-sections of at least four large stable KAM tori are evident, surrounded by a number of smaller tori and chaotic regions. The analysis of periodic orbits reveals a stable shortest-period orbit denoted by $\star$ in Fig. 2 (a) and located at $(\theta_{1},\theta_{2},\theta_{3})=(0.8356\pi,0,0.1923\pi)$. Other larg
125:Next, we analyze the local observables and entanglement entropy of the $\star$ periodic orbit from Fig. 2 (a). Fig. 2 (b) shows the time evolution of the entanglement entropy for the variational solution, which indicates that the dynamics on this orbit never passes through a product state. To see this, note that when the entanglement for one cut, say $S_{12}$, vanishes, the entanglement for a different cut is non
155:We start by introducing a constrained model on the square lattice, inspired by the 1D PXP model:
218:A key question concerns the correspondence between regular variational dynamics and exact quantum dynamics. Fig. 5 (b) shows this comparison for local observables $\langle\sigma_{i}^{x,z}\rangle$, for the system initialized on the periodic trajectory (indicated by $\star$ in Fig. 5 ). It demonstrates that the classical periodic trajectory gives rise to pronounced quantum revivals; moreover, the exact quantum dyna
264:In order to quantify the effect of the deformation, we use the expression from Appendix C for $\gamma(\{x_{a}\})$ to calculate the integrated leakage, $\Gamma_{T}$, defined in Eqs. ( 11 )-( 12 ), along the trajectory. Fig. 6 shows that the leakage attains a minimum at a small negative value $\mu^{\text{TDVP}}_{3}\approx-0.11$. For larger negative values of $\mu_{3}$ the leakage starts to increase again. Although 
324:Bipartite entanglement dynamics for different MPS initial states shows strong dependence of entanglement growth on the initial state. The inset reveals that the amount of entanglement at time $t_{\text{f}}=5$ is correlated with the MPS leakage averaged o
[... 3361 more characters cut ...]
````

## ASSISTANT  2026-12-25T19:05:59

Fig. 6 does follow this trajectory under deformation, so the new comparison text is accurate. Next I'm updating the sources and log while the two runs finish.

### TOOL CALL Bash  2026-12-25T19:06:02

````
command:
cd /WORK; cat >> out/sources.md <<'E'

Opened after the report (2026-12-25):
- https://arxiv.org/abs/1905.08564 : Sec. IV.1 (the conjecture allows any initial state on the trajectory) and Sec. IV.2 with the caption of Fig. 6(a) (exact diagonalization, the leakage is an upper bound on f_T, f_T does not depend on the size for mu_3 in [-0.6, 0.4]).
E
grep -n '^### IV.1\|^### IV' /PAPERS/1905.08564.txt; for i in $(seq 1 28); do [ -s runs/exit_final.txt ] && break; sleep 10; done; date -u; cat runs/exit_final.txt runs/cross_check.txt runs/cross_check.err; tail -9 out/check_output.txt | cut -c1-200

description:
Append source entry and wait for the checker

timeout:
320000
````

### TOOL RESULT  2026-12-25T19:10:22

````
229:### IV.1 Rate of leaving the variational manifold
249:### IV.2 Leakage and revivals criterion
275:### IV.3 Floquet exponents and quantum leakage
Fri Dec 25 19:10:22 UTC 2026
exit 0
  part ok   : negative control: the nearby point 0.1923294 pi with period 3.5532216 does not close, miss 1.2e-04

CLAIM 1: PASS  closed forms of the TDVP flow and of gamma
CLAIM 2: PASS  periodic orbit exists near the stated point, leakage integral bounded below
CLAIM 3: PASS  trace formula and mirror symmetry of the transfer operator (numerical test on small instances, proof in proof.md, Section 4)
CLAIM 4: PASS  limit f_P exists and f_P <= (int_0^P gamma)^2
CLAIM 5: PASS  limit f_2P exists and f_2P <= (int_0^2P gamma)^2
CLAIM 6: PASS  consistency with exact rings and negative controls
total time 325 s
````

## ASSISTANT  2026-12-25T19:10:24

The checker passes with exit code 0 and all six claims PASS. Now I'm comparing its output with the earlier run and checking the text.

### TOOL CALL Bash  2026-12-25T19:10:27

````
command:
cd /WORK; diff w/check_output_before_review.txt out/check_output.txt | cut -c1-330
echo ---; cat runs/cross_check.txt runs/cross_check.err; ps -eo pid,etimes,args | grep 'cross_check\|chain_new' | grep -v grep | wc -l
python3 -I - out <<'E'
import json,re,sys
d=json.load(open(sys.argv[1]+'/summary.json')); print(len(d['title']),len(re.split(r'(?<=[.!?])\s+(?=[A-Z])',d['result'])),list(d)); print(d['result'])
for f in ('README.md','proof.md','summary.json','sources.md','log.md'):
    t=open(sys.argv[1]+'/'+f).read(); print(f,'semicolons',t.count(';'),'names',re.findall(r'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|PC-1378/(?!out)',t))
E
grep -n 'three negative\|293\|290 s' out/*.md out/summary.json | cut -c1-160

description:
Diff checker outputs and lint the deliverables
````

### TOOL RESULT  2026-12-25T19:10:27

````
7c7
<   part ok   : interval Newton: unique zero within 1e-22 of theta_3=0.6041504500963657, tau=0.8882257791342471 (7 s)
---
>   part ok   : interval Newton: unique zero within 1e-22 of theta_3=0.6041504500963657, tau=0.8882257791342471 (8 s)
9c9
<   part ok   : 0 < theta_2 < pi on (0, tau], so the least period of the state is 4 tau, and S_1 S_2 S_3 < 1/4
---
>   part ok   : 0 < theta_2 < pi on (0, tau], checked up to tau + 1e-22, so the least period of the state is 4 tau, and S_1 S_2 S_3 < 1/4
26c26
<   T=2P: m=5, 16 trial vectors, 1532 matrix elements, longest chain 30 sites, largest error bound 9.5e-06, 282 s
---
>   T=2P: m=5, 16 trial vectors, 1532 matrix elements, longest chain 30 sites, largest error bound 9.5e-06, 313 s
40c40
< CLAIM 3: PASS  trace formula and mirror symmetry of the transfer operator
---
> CLAIM 3: PASS  trace formula and mirror symmetry of the transfer operator (numerical test on small instances, proof in proof.md, Section 4)
44c44
< total time 293 s
---
> total time 325 s
---
2
105 8 ['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes']
The bound is established for this orbit by a computer-assisted proof. The orbit through (0.8355593941π, 0, 0.1923070610π) is certified with interval arithmetic. Its state returns after P = 3.552903116536988 and its angles return modulo 2π after 2P. For the initial state at this crossing point, the one named in the problem, the limit f_T exists at both times (other starting points on the orbit are not covered). At T = P it satisfies 0.001247 <= f_P <= 0.004561, while (int_0^P gamma dt)^2 >= 0.037072. At T = 2P it satisfies f_2P <= 0.015055, while (int_0^2P gamma dt)^2 >= 0.148289. The proof writes the overlap on a ring of 3n sites as Tr K^n, with K a Hilbert-Schmidt operator on the histories of one site, and proves with a rank-one trial operator that a power of K has exactly one simple dominant eigenvalue. The inequality was known numerically from exact diagonalization (arXiv:1905.08564, Fig. 6(a)), and the proof and the existence of the limit are new.
README.md semicolons 0 names []
proof.md semicolons 0 names []
summary.json semicolons 0 names []
sources.md semicolons 0 names []
log.md semicolons 0 names []
out/log.md:20:- 2026-12-25 18:33 Full certified run passes at P and 2P in 290 s on one core. Matrix elements agree with an independent C++ program to 1e-10.
out/log.md:23:- 2026-12-25 18:43 Final recorded run: all six claims pass, exit code 0, 293 s on one core. Public issue search at 18:37: still no issue.
out/summary.json:8: "checker_note": "verify.py recomputes everything on one core in about 5 minutes: interval Newton for the orbit, matrix elements of chains up
````

## ASSISTANT  2026-12-25T19:10:30

The print fix for `|S|`, `r2` and `r3` doesn't show up in the diff, so I'm checking that line.

### TOOL CALL Bash  2026-12-25T19:10:32

````
command:
cd /WORK; for f in w/check_output_before_review.txt out/check_output.txt; do grep -no '|S|<=.*' $f; grep -no '|Eu|/|u|<=[0-9.]*' $f; done; grep -n 'extra' out/verify.py | cut -c1-260; ls -l --time-style=full-iso out/verify.py out/check_output.txt | cut -c20-; date -u; cat runs/cross_check.txt

description:
Compare the printed bounds between runs
````

### TOOL RESULT  2026-12-25T19:10:32

````
27:|S|<=1.4564 r2<=0.00766 r3<=0.00767
21:|Eu|/|u|<=0.03573
27:|Eu|/|u|<=0.02275
27:|S|<=1.4564 r2<=0.00766 r3<=0.00767
21:|Eu|/|u|<=0.03573
27:|Eu|/|u|<=0.02275
328:    Eu = eps * nu; extra = ""
342:        extra = " |S|<=%.4f r2<=%.5f r3<=%.5f" % (float(s3) + 5e-5, float(r2 / nu) + 5e-6, float(r3 / nu) + 5e-6)   # printed values rounded up
354:        % (name, float(N2.m), float(c * uu.m), float(eps) ** 2 + 5e-7, float(mu.m), float(Eu / nu) + 5e-6, extra, name, float(min(good)), float(mu.lo() - rb - eta(rb)), float(rb), float(lam) - 5e-7, float(top) + 5e-7, float(flo) - 5e-7, float(f) + 5e-7), f
 user  3179 2026-12-25 19:10:19.687976335 +0000 out/check_output.txt
 user 30973 2026-12-25 19:04:53.988129040 +0000 out/verify.py
Fri Dec 25 19:10:32 UTC 2026
````

### TOOL CALL Bash  2026-12-25T19:10:39

````
command:
cd /WORK; for i in $(seq 1 10); do grep -q exit runs/cross_check.err && break; sleep 10; done; date -u; cat runs/cross_check.txt runs/cross_check.err; ps -eo pid,etimes,args | grep 'w/chain_new$' | grep -v grep | wc -l; uptime

description:
Wait briefly for the matrix element comparison
````

### TOOL RESULT  2026-12-25T19:12:19

````
Fri Dec 25 19:12:19 UTC 2026
verify.py main() returned 0
T=7.105806: 6 elements, longest word 11, largest difference 4.5e-12, largest certified error bound 2.6e-09, outside bound + 1e-9: 0
T=7.105806: 2 elements, longest word 14, largest difference 2.5e-11, largest certified error bound 1.5e-06, outside bound + 1e-9: 0
T=3.552903: 87 elements, longest word 18, largest difference 3.2e-11, largest certified error bound 4.0e-09, outside bound + 1e-9: 0
20
 19:12:19 up 24 days, 20:22,  4 users,  load average: 19.69, 8.40, 6.46
````

## ASSISTANT  2026-12-25T19:12:20

The first three groups agree. The 1532 elements at 2P are running in parallel on 20 processes. While that runs, I'm reading the edited sections once more.

### TOOL CALL Bash  2026-12-25T19:12:22

````
command:
cd /WORK; sed -n 1,20p out/README.md; echo ...; sed -n 32,50p out/README.md; echo; echo =====; n=$(grep -n '^## 7' out/proof.md | cut -d: -f1); sed -n "$n,$((n+7))p" out/proof.md; tail -5 out/proof.md | cut -c1-900; date -u; cat runs/cross_check.txt | tail -2; ps -eo etimes,args | grep 'w/chain_new$' | grep -v grep | head -3

description:
Proofread edited sections and check progress
````

### TOOL RESULT  2026-12-25T19:12:22

````
# PC-1378: the leakage bound holds for the period-three PXP orbit

**Result.** Let P = 3.552903116536988 be the return time of the TDVP state on the short period-three orbit through (theta_1, theta_2, theta_3) = (0.8355593941 pi, 0, 0.1923070610 pi). The angles themselves return modulo 2 pi after 2P.
For the initial state at this point the limit f_T = lim -log F_L(T)/L exists at T = P and at T = 2P, and f_T <= (int_0^T gamma dt)^2 in both cases.

| T | f_T, certified | (int_0^T gamma)^2, certified lower bound | floating-point values (f_T from a ring of 27 sites) |
|---|---|---|---|
| P | between 0.001247 and 0.004561 | 0.037072 | 0.003246 and 0.039241 |
| 2P | at most 0.015055 | 0.148289 | 0.005634 and 0.156963 |

The question is settled in the affirmative for this orbit under either reading of "period". The proof is computer assisted.

**Scope.** The initial state is the one at the crossing theta_2 = 0, the point that the problem names. arXiv:1905.08564 states its conjecture for any starting point on a trajectory. Other starting points on this orbit are not covered here and stay open.

**What was known.** The inequality and the size independence of f_T were known as numerical facts from exact diagonalization (arXiv:1905.08564, Fig. 6(a)). The proof and the existence of the limit are new.

## Claims

1. Closed forms of the projected flow and of the leakage: theta_j' = -[cos theta_(j-1) + sin theta_j sin theta_(j+1) cos theta_(j+1) d_(j+1)/d_j] and gamma^2 = (n_1 n_2 n_3/3)(1/d_1^2 + 1/d_2^2 + 1/d_3^2), with n_j the density of up sites and d_j = 1 - n_j.
2. The periodic orbit exists near the stated point. Its data and a lower bound of the leakage integral are certified with interval arithmetic.
...
Rigor model: the orbit and the leakage integral use interval arithmetic with outward rounding. The matrix elements use ordinary double precision (round to nearest, no directed rounding) with an a-priori error analysis (`proof.md`, Section 7). The largest error bound of an element is 9.5e-6. The final criterion holds with margins 0.63 at P and 0.08 at 2P, evaluated in exact rational arithmetic with these error bounds included.

## Files

- `proof.md`: full statement and proof, with the error analysis.
- `verify.py`: self-contained checker. It has interval arithmetic for the orbit, matrix elements with running error bounds, and exact rational arithmetic for the final inequalities.
- `src/chain.cpp`: independent C++ evaluation of the same matrix elements (floating point). `src/cross_check.py`: compares every matrix element used by the checker with it (output in `runs/cross_check.txt`). `src/test_lemmas.py`: extra random tests of the interval functions, of the eigenvalue lemma and of the closed forms.
- `sources.md`, `log.md`, `summary.json`.

## Closest earlier result and what is new

arXiv:1905.08564 poses the bound (Eq. 12) and calls its extension to the thermodynamic limit a conjecture. Its Appendix C.2 proves sqrt(F) >= 1 - I_T^2/2 at finite size, which says nothing for large L. Its Fig. 6(a) already shows by exact diagonalization that the leakage bounds f_T from above for this orbit and its deformations (parameter mu_3, with the PXP model at mu_3 = 0), and that f_T does not depend on the system size for mu_3 in [-0.6, 0.4]. That is numerical evidence at finite size, not a proof. New here are the proof of the inequality in the thermodynamic limit for this orbit, the existence of the limit, the closed form of gamma, and the certified orbit.

## What stays open

The inequality for other initial points on this orbit (see Scope above), the inequality for other periodic orbits, and a proof without a computer.

=====
## 7. Error control in the matrix elements

**Rigor model.** The orbit and the leakage integral (Section 3) use interval arithmetic with outward rounding. The matrix elements use IEEE double precision, round to nearest, without directed rounding. Their errors are bounded a priori by the analysis below. The final inequalities u
[... 2243 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T19:12:28

````
command:
cd /WORK; sed -i 's/ Its Fig\. 6(a) already/ Fig. 6(a) of that paper already/' out/proof.md out/README.md
sed -i 's/The largest error bound of an element is 9\.5e-6 (at T = 2P)/The largest error bound of an element is below 1e-5 (at T = 2P)/' out/proof.md
sed -i 's/The largest error bound of an element is 9\.5e-6\./The largest error bound of an element is below 1e-5./' out/README.md; sed -i 's/largest bound 9\.5e-6/largest bound below 1e-5/' out/summary.json
grep -c 'below 1e-5' out/README.md out/proof.md out/summary.json; python3 -I -c "import json;json.load(open('out/summary.json'))"
for i in $(seq 1 5); do grep -q exit runs/cross_check.err && break; sleep 10; done; date -u; tail -1 runs/cross_check.txt; cat runs/cross_check.err; ps -eo args | grep 'w/chain_new$' | grep -vc grep

description:
Polish wording and check progress
````

### TOOL RESULT  2026-12-25T19:13:08

````
out/README.md:1
out/proof.md:1
out/summary.json:1
Fri Dec 25 19:13:08 UTC 2026
T=1.776452: 87 elements, longest word 18, largest difference 6.5e-12, largest certified error bound 1.4e-10, outside bound + 1e-9: 0
exit 1
0
[This command modified 1 file you've previously read: out/proof.md. Call Read before editing.]
````

## ASSISTANT  2026-12-25T19:13:10

The cross-check exited with 1, so I'm finding out why.

### TOOL CALL Bash  2026-12-25T19:13:10

````
command:
cd /WORK; cat runs/cross_check.txt; cat runs/cross_check.err; grep -n 'evaluate(' out/verify.py | cut -c1-200

description:
Show the full cross-check result
````

### TOOL RESULT  2026-12-25T19:13:11

````
verify.py main() returned 0
T=7.105806: 6 elements, longest word 11, largest difference 4.5e-12, largest certified error bound 2.6e-09, outside bound + 1e-9: 0
T=7.105806: 2 elements, longest word 14, largest difference 2.5e-11, largest certified error bound 1.5e-06, outside bound + 1e-9: 0
T=3.552903: 87 elements, longest word 18, largest difference 3.2e-11, largest certified error bound 4.0e-09, outside bound + 1e-9: 0
T=7.105806: 1532 elements, longest word 30, largest difference 6.0e-01, largest certified error bound 9.5e-06, outside bound + 1e-9: 4
T=7.105806: 43 elements, longest word 18, largest difference 1.4e-09, largest certified error bound 2.6e-06, outside bound + 1e-9: 0
T=1.776452: 87 elements, longest word 18, largest difference 6.5e-12, largest certified error bound 1.4e-10, outside bound + 1e-9: 0
exit 1
271:def evaluate(words, T, amp, dT, damp):
311:    db = evaluate(words, T, amp, dT, damp); worst = max(e for _, e in db.values()); big = max(len(w[1]) for w in db if w)
425:    d1 = evaluate([wG(b, a), chichi(b, a), wO(a, b), wO(b, a), wO(a, shift(b, 1)), wO(b, shift(a, 1))], 2 * P, amp, dP, damp)
427:    d2 = evaluate([cr(a, b), cr(b, a)], 2 * P, amp, dP, damp)
````

### TOOL CALL Bash  2026-12-25T19:13:23

````
command:
cd /WORK; free -g | sed -n 2p; cat > w/find4.py <<'E'
import os,sys,subprocess,importlib.util,json,time
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
spec=importlib.util.spec_from_file_location("verify","out/verify.py"); v=importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
def grp(a):
    key,string,ws,rest=a; ch=v.Chain(key[1],key[0]==1)
    return list(zip(ws,v.elements(ch,string,[w[2:] for w in ws],*rest)))
def cpp(job):
    T,w=job
    o=subprocess.run(["w/chain_new"],input="%r %d %s %r %r\n"%(T,w[0],w[1],w[2],w[3]),capture_output=True,text=True,env=dict(os.environ,OMP_NUM_THREADS="1")).stdout.split()
    return float(o[-1])
class Stop(Exception): pass
def main():
    cap=[]; inner=v.evaluate
    def ev(words,T,*r):
        ws=sorted({w for w in words if w is not None},key=str)
        if len(ws)>1000: cap.append((ws,T,r)); raise Stop
        return inner(words,T,*r)
    v.evaluate=ev
    import io,contextlib
    v_cert=v.certify
    def cert(*a,**k):
        # skip T=P, only the 2P call is wanted
        return v_cert(*a,**k)
    v.certify=cert
    with contextlib.redirect_stdout(io.StringIO()):
        try: v.main()
        except Stop: pass
    ws,T,r=cap[0]; t=time.time(); groups={}
    for w in ws: groups.setdefault((w[0],len(w[1]),w[1]),[]).append(w)
    jobs=[((k[0],k[1]),k[2],sorted(g),(T,)+tuple(r)) for k,g in groups.items()]; jobs.sort(key=lambda j:-j[0][1])
    print(len(jobs),"groups",flush=True); py={}
    with ProcessPoolExecutor(20) as ex:
        for l in ex.map(grp,jobs):
            for w,x in l: py[w]=x
    print("py",round(time.time()-t),flush=True)
    with ThreadPoolExecutor(20) as ex: cc=list(ex.map(cpp,[(float(T),w) for w in ws]))
    json.dump([[list(w),py[w][0],py[w][1],c] for w,c in zip(ws,cc)],open("runs/all_elements_2P.json","w"))
    for w,c in zip(ws,cc):
        if abs(c-py[w][0])>py[w][1]+1e-9: print(w,py[w],c,flush=True)
    print("done",round(time.time()-t))
if __name__=="__main__": main()
E
(timeout 900 python3 -I w/find4.py > runs/find4.log 2>&1 &) ; for i in $(seq 1 10); do sleep 10; grep -q 'done\|Error' runs/find4.log && break; done; tail -15 runs/find4.log | cut -c1-250

description:
Recompute all 2P elements in parallel and list mismatches
````

### TOOL RESULT  2026-12-25T19:15:03

````
Mem:            1007          26         545           0         435         974
245 groups
py 47
````

### TOOL CALL Bash  2026-12-25T19:15:06

````
command:
cd /WORK; sleep 5; tail -15 runs/find4.log | cut -c1-250; ps -eo pid,etimes,args | grep 'w/chain_new$' | grep -v grep | head; sed -n 9,24p out/src/chain.cpp >/dev/null; sed -n 170,204p out/verify.py | cut -c1-200

description:
Show the mismatching elements and the checker's chain code
````

### TOOL RESULT  2026-12-25T19:15:11

````
245 groups
py 47
2028618      23 w/chain_new
2028619      23 w/chain_new
2028620      23 w/chain_new
2028621      23 w/chain_new
2028622      23 w/chain_new
2028623      23 w/chain_new
2028624      23 w/chain_new
2028625      22 w/chain_new
2028626      22 w/chain_new
2028684       7 w/chain_new
    return ok, c0, t0, rad, F, det, b0, low, pos

# ---------------------------------------------------------------- 2. matrix elements with error bounds
EPS = 2.0 ** -53
UP = 1.0 + 1e-9                                    # absorbs rounding in the evaluation of the bounds themselves
class Chain:
    """blockade configurations of L sites (open chain or ring) and all allowed single flips"""
    def __init__(s, L, ring):
        s.L = L; A = [np.zeros(1, np.int64)]
        for i in range(L): A.append(np.concatenate([A[-1], (A[-2] if i else np.zeros(1, np.int64)) | (1 << i)]))
        B = A[-1]
        if ring: B = B[~(((B & 1) == 1) & ((B >> (L - 1)) & 1 == 1))]
        s.B = B; n = s.n = len(B)
        # row pointers: number of flippable sites of each configuration
        cnt = np.zeros(n, np.int32); free = []
        for i in range(L):
            nb = 0
            if ring or i < L - 1: nb |= 1 << ((i + 1) % L)
            if ring or i > 0: nb |= 1 << ((i - 1) % L)
            ok = (B & nb) == 0; free.append(ok); cnt += ok
        s.ptr = np.concatenate([[0], np.cumsum(cnt)]).astype(np.int32); s.ind = np.empty(s.ptr[-1], np.int32); s.code = np.empty(s.ptr[-1], np.int8)
        pos = s.ptr[:-1].copy()
        for i in range(L):
            k = np.nonzero(free[i])[0]; up = (B[k] >> i) & 1
            s.ind[pos[k]] = np.searchsorted(B, B[k] ^ (1 << i)); s.code[pos[k]] = 2 * i + up; pos[k] += 1
        s.maxrow = int(cnt.max())
def initial(ch, word, amp):
    """product over cells of amplitudes (p, -s, s) for (type1,type2) = (0,0),(1,0),(0,1). Type 0 sites are down.
       A site whose partner is missing sees the partner down."""
    p, s = amp; B = ch.B; L = ch.L; x = np.ones(ch.n); rot = 0; i = 0; cells = 0
    for i, w in enumerate(word):
        if w != "F": rot |= 1 << i
        if w in "0F": x[(B >> i) & 1 == 1] = 0.0
    i = 0
    while i < L:
````

### TOOL CALL Bash  2026-12-25T19:15:15

````
command:
cd /WORK; for i in $(seq 1 10); do grep -q 'done\|Error' runs/find4.log && break; sleep 5; done; tail -8 runs/find4.log | cut -c1-250; python3 -I - <<'E'
import json,os
if os.path.exists('runs/all_elements_2P.json'):
    d=json.load(open('runs/all_elements_2P.json')); d.sort(key=lambda r:-abs(r[1]-r[3]))
    for r in d[:8]: print(r[0],r[1],r[2],r[3],'diff %.1e'%abs(r[1]-r[3]))
E

description:
Get the list of mismatches
````

### TOOL RESULT  2026-12-25T19:16:05

````
245 groups
py 47
````

### TOOL CALL Bash  2026-12-25T19:16:10

````
command:
cd /WORK; for i in $(seq 1 8); do grep -q 'done\|Error' runs/find4.log && break; sleep 5; done; tail -8 runs/find4.log | cut -c1-250; ps -eo args | grep 'w/chain_new$' | grep -vc grep; date -u

description:
Check whether the mismatch search is finished
````

### TOOL RESULT  2026-12-25T19:16:50

````
245 groups
py 47
7
Fri Dec 25 19:16:50 UTC 2026
````

### TOOL CALL Bash  2026-12-25T19:16:52

````
command:
cd /WORK; for i in $(seq 1 9); do grep -q 'done\|Error' runs/find4.log && break; sleep 5; done; tail -8 runs/find4.log | cut -c1-250; ps -eo pid,etimes,args | grep 'chain_new\|find4' | grep -v grep | head; date -u

description:
Check for the mismatch list
````

### TOOL RESULT  2026-12-25T19:17:37

````
245 groups
py 47
2026566     254 timeout 900 python3 -I w/find4.py
2026568     254 python3 -I w/find4.py
2029879      78 w/chain_new
Fri Dec 25 19:17:37 UTC 2026
````

### TOOL CALL Bash  2026-12-25T19:17:41

````
command:
cd /WORK; for i in $(seq 1 9); do grep -q 'done\|Error' runs/find4.log && break; sleep 5; done; tail -8 runs/find4.log | cut -c1-250; date -u; ls -la runs/all_elements_2P.json

description:
Read the mismatch list
````

### TOOL RESULT  2026-12-25T19:17:56

````
245 groups
py 47
(0, '1', 1.0, 0.6) (0.27600994106086335, 2.7233613685268184e-12) -0.32810229895757415
(0, '1', 1.0, 0.8) (0.7371301020870016, 1.5614299723195995e-11) 0.6246024168548175
(0, '2', 0.6, 1.0) (0.27600994106086335, 2.7233613685268184e-12) -0.3281022989575741
(0, '2', 0.8, 1.0) (0.7371301020870016, 1.5614299723195995e-11) 0.6246024168548175
done 262
Fri Dec 25 19:17:56 UTC 2026
-rw-rw-r-- 1 user user 154260 Dec 25 19:17 runs/all_elements_2P.json
````

### TOOL CALL Bash  2026-12-25T19:18:19

````
command:
cd /WORK; date -u; cat > w/fix4.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''    L = ch.L; lut = np.ones(2 * L); k = len(ends); rl = np.array([e[0] for e in ends] * 2); rr = np.array([e[1] for e in ends] * 2)
''','''    L = ch.L; lut = np.ones(2 * L); k = len(ends); rl = np.array([e[0] for e in ends] * 2); rr = np.array([e[1] for e in ends] * 2)
    if L == 1: rl = rl * rr; rr = None             # one site is both ends: its rate is the product, applied once
''')
r('plain = bool(np.all(rl == 1.0) and np.all(rr == 1.0))','plain = bool(np.all(rl == 1.0) and (rr is None or np.all(rr == 1.0)))')
r('''        for sel, rate in ((site == 0, rl), (site == L - 1, rr), ((site > 0) & (site < L - 1), None)):
''','''        for sel, rate in ((site == 0, rl), (site == L - 1, rr), ((site > 0) & (site < L - 1), None))[:1 if L == 1 else 3]:
''')
r('''def main():
''','''def dense_check(T, amp, dT, damp):
    """elements() against a dense exponential built directly from the definition, short words with end rates"""
    p, s = amp; worst = 0.0; count = 0
    for word in ("1", "2", "12", "21", "F", "1F", "F2", "1F1", "2F2", "10", "120", "102", "1201", "021F1", "12F12"):
        L = len(word); conf = [b for b in range(1 << L) if not b & (b >> 1)]; at = {b: i for i, b in enumerate(conf)}; ch = Chain(L, False)
        for rates in ((1.0, 1.0), (1.0, 0.6), (0.8, 1.0), (0.6, 0.8)):
            G = np.zeros((len(conf),) * 2); x = np.ones(len(conf))
            for b in conf:
                for i in range(L):
                    if b ^ (1 << i) in at:
                        rate = (rates[0] if i == 0 else 1.0) * (rates[1] if i == L - 1 else 1.0)
                        G[at[b], at[b ^ (1 << i)]] = -rate if (b >> i) & 1 and word[i] != "F" else rate
                bit = [(b >> i) & 1 for i in range(L)]; i = 0
                while i < L:
                    if word[i] in "0F": x[at[b]] *= 1 - bit[i]; i += 1; continue
                    pair = i + 1 < L and word[i + 1] in "12"; q = {word[i]: bit[i]}
                    if pair: q[word[i + 1]] = bit[i + 1]
                    x[at[b]] *= -s if q.get("1", 0) else s if q.get("2", 0) else p; i += 2 if pair else 1
            v, e = element(ch, word, rates, T, amp, dT, damp); d = abs(v - x @ sl.expm(T * G) @ x); worst = max(worst, d - e); count += 1
    return worst, count
def main():
''')
r('''    report(3, diff < 1e-9, "K^T = U K U''','''    gap, cnt = dense_check(2 * P, amp, dP, damp)
    report(3, gap < 1e-9, "%d matrix elements of short words with end rates agree with dense exponentials within their error bounds + 1e-9 (excess %.1e)" % (cnt, gap))
    report(3, diff < 1e-9, "K^T = U K U''')
open(p,'w').write(s)
E
cp out/verify.py w/verify_with_bug.py; python3 -I w/fix4.py out/verify.py; n=$(grep -n '^def main' out/verify.py | cut -d: -f1); sed -n "$((n+18)),$((n+66))p" out/verify.py | cut -c1-260; grep -n '^def certify' out/verify.py

description:
Fix the one-site rate bug and add a dense regression test
````

### TOOL RESULT  2026-12-25T19:18:19

````
Fri Dec 25 19:18:19 UTC 2026
    s3 = math.sin(th3); s = s3 / math.hypot(1, s3); p = -math.cos(th3) / math.hypot(1, s3)
    damp = 1e-15 + 4 * float(rad); dP = 4e-15
    ps = (mp.sin(mp.mpf(c0.numerator) / c0.denominator)); chk = max(abs(mp.mpf(s) - ps / mp.sqrt(1 + ps ** 2)), abs(mp.mpf(p) + mp.sqrt(1 - ps ** 2) / mp.sqrt(1 + ps ** 2)))
    report(2, chk < 3e-16 and abs(Fr(P) - 4 * t0) < Fr(1, 10 ** 15), "stored doubles agree with the certified orbit data")
    amp = (p, s)
    print("\n[3] mirror symmetry and trace formula, tested on small instances")
    ang = np.array([th1, 0.0, th3]); worst = 0
    for L in (6, 9, 12):
        z, nn_ = ring_fidelity(L, P, ang); ch = Chain(L, True); v, e = element(ch, "012" * (L // 3), (1.0, 1.0), P, amp, dP, damp); worst = max(worst, abs(z - v) , abs(nn_ - 1))
    report(3, worst < 1e-9, "ring amplitudes from the tensors and complex exp(-iHT) equal Tr K^n, largest difference %.1e" % worst)
    a, b = (4, 0.6), (3, 0.8); chichi = lambda s_, t_: (0, chi(s_[0])[::-1] + "F" + chi(t_[0]), s_[1], t_[1])
    d1 = evaluate([wG(b, a), chichi(b, a), wO(a, b), wO(b, a), wO(a, shift(b, 1)), wO(b, shift(a, 1))], 2 * P, amp, dP, damp)
    cr = lambda s_, t_: (0, phi(s_[0])[::-1] + "F" + Aw(2) + "F" + chi(t_[0]), s_[1], t_[1])
    d2 = evaluate([cr(a, b), cr(b, a)], 2 * P, amp, dP, damp)
    diff = max(abs(d1[wG(b, a)][0] - d1[chichi(b, a)][0]), abs(d1[wO(a, b)][0] - d1[wO(b, a)][0]), abs(d1[wO(a, shift(b, 1))][0] - d1[wO(b, shift(a, 1))][0]), abs(d2[cr(a, b)][0] - d2[cr(b, a)][0]))
    gap, cnt = dense_check(2 * P, amp, dP, damp)
    report(3, gap < 1e-9, "%d matrix elements of short words with end rates agree with dense exponentials within their error bounds + 1e-9 (excess %.1e)" % (cnt, gap))
    report(3, diff < 1e-9, "K^T = U K U on four pairs of matrix elements, largest difference %.1e" % diff)
    print("\n[4] physical period P")
    fP = certify("T=P", P, 3, seeds(4, (1.0,)), False, amp, dP, damp)
    report(4, fP is not None and fP[0] < GP, "f_P <= %s < %.6f <= (int gamma)^2" % ("%.6f" % (fP[0] + 5e-7) if fP else None, GP - 5e-7))
    print("\n[5] angle period 2P")
    S = [x for x in seeds(5, (0.6, 0.8, 1.0)) if x != (1, 1.0)]
    f2 = certify("T=2P", 2 * P, 5, S, True, amp, 2 * dP, damp)
    report(5, f2 is not None and f2[0] < G2P, "f_2P <= %s < %.6f <= (int gamma)^2" % ("%.6f" % (f2[0] + 5e-7) if f2 else None, G2P - 5e-7))
    print("\n[6] controls and consistency")
    for T, fb, nm in ((P, fP, "P"), (2 * P, f2, "2P")):
        vals = []
        for L in (15, 18):
            ch = Chain(L, True); v, _ = element(ch, "012" * (L // 3), (1.0, 1.0), T, amp, dP, damp); vals.append(-2 * math.log(abs(v)) / L)
        est = vals[1]
        report(6, fb is not None and fb[1] <= est <= fb[0], "exact ring of 18 sites at T=%s: -log F_L / L = %.6f, inside the certified range for f_T" % (nm, est))
    bad = certify("control", 2 * P, 3, seeds(2, (1.0,)), False, amp, dP, damp, False); report(6, bad is None, "negative control: a poor trial space at T=2P is rejected")
    bad = certify("control", P / 2, 3, seeds(4, (1.0,)), False, amp, dP, damp, False); tgt = float((2 * low) ** 2)
    report(6, bad is None or bad[0] > tgt, "negative control: at T=P/2, where the state does not return, the inequality is not certified")
    x, _ = shoot(start_c(0.192329424923978), Fr(3.5532216054647208) / 4); miss = x[0].v - PI.divint(2)
    report(6, miss.a > 0 or miss.b < 0, "negative control: the nearby point 0.1923294 pi with period 3.5532216 does not close, miss %.1e" % abs(float(miss.lo())))
    names = {1: "closed forms of the TDVP flow and of gamma", 2: "periodic orbit exists near the stated point, leakage integral bounded below", 3: "trace formula and mirror symmetry of the transfer operator (numerical test on small instances, proof in proof.md
             4: "limit f_P exists and f_P <= (int_0^P gamma)^2", 5: "limit f_2P exists and f_2P <= (int_0^2P gamma)^2", 6: "consistency with exact rings and negative controls"}

[... 431 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T19:18:29

````
command:
cd /WORK; cat > w/quick2p.py <<'E'
import sys,importlib.util,json,math
def load(f,n):
    s=importlib.util.spec_from_file_location(n,f); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
new=load("out/verify.py","vn"); old=load("w/verify_with_bug.py","vo")
P=3.552903116536988; th3=0.6041504500963657; s3=math.sin(th3); s=s3/math.hypot(1,s3); p=-math.cos(th3)/math.hypot(1,s3)
damp=1e-15+4e-22; dP=4e-15; amp=(p,s)
import types
print("dense check, fixed code:",new.dense_check(2*P,amp,dP,damp))
f=types.FunctionType(new.dense_check.__code__,dict(old.__dict__,dense_check=None)); print("dense check, old code:",f(2*P,amp,dP,damp))
db={tuple(r[0]):(r[1],r[2]) for r in json.load(open("runs/all_elements_2P.json"))}; ref={tuple(r[0]):r[3] for r in json.load(open("runs/all_elements_2P.json"))}
S=[x for x in new.seeds(5,(.6,.8,1.)) if x!=(1,1.0)]
def run(m,fixed):
    d=dict(db)
    if fixed:
        for w in d:
            if len(w[1])==1: d[w]=m.element(m.Chain(1,False),w[1],w[2:],2*P,amp,2*dP,damp)
        print("largest difference to C++ now %.1e, outside bound+1e-9: %d"%(max(abs(d[w][0]-ref[w]) for w in d),sum(abs(d[w][0]-ref[w])>d[w][1]+1e-9 for w in d)))
    d[None]=(1.0,0.0); m.evaluate=lambda *a:d
    return m.certify("T=2P",2*P,5,S,True,amp,2*dP,damp)
print("OLD",run(old,False)); print("NEW",run(new,True))
E
time timeout 300 python3 -I w/quick2p.py 2>&1 | cut -c1-420

description:
Test the fix and recertify 2P from saved elements
````

### TOOL RESULT  2026-12-25T19:18:30

````
dense check, fixed code: (0.0, 60)
dense check, old code: (np.float64(179240.4294392121), 60)
  T=2P: m=5, 16 trial vectors, 1532 matrix elements, longest chain 30 sites, largest error bound 9.5e-06, 0 s
  T=2P: N2=1611.093643054 c|u|^2=40.134865 eps^2<=0.286458 mu=0.96207910 |Eu|/|u|<=0.02275 |S|<=1.4564 r2<=0.00766 r3<=0.00767
  T=2P: one eigenvalue outside radius 0.6375 (margin 0.0816 at radius 0.7250), 0.893238 <= lambda <= 1.030920, f in [-0.004061, 0.015054]
OLD (0.015053577464283258, -0.00406019688445542)
largest difference to C++ now 6.7e-09, outside bound+1e-9: 0
  T=2P: m=5, 16 trial vectors, 1532 matrix elements, longest chain 30 sites, largest error bound 9.5e-06, 0 s
  T=2P: N2=1611.093643054 c|u|^2=40.134934 eps^2<=0.280953 mu=0.96211950 |Eu|/|u|<=0.02269 |S|<=1.4562 r2<=0.00763 r3<=0.00764
  T=2P: one eigenvalue outside radius 0.6325 (margin 0.0864 at radius 0.7200), 0.895127 <= lambda <= 1.029112, f in [-0.003827, 0.014772]
NEW (0.014771826295580123, -0.0038260610408638912)

real	0m0.665s
user	0m0.620s
sys	0m0.048s
````

### TOOL CALL Bash  2026-12-25T19:18:50

````
command:
cd /WORK; rm -f runs/exit_final.txt
(cd out; setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/exit_final.txt' >/dev/null 2>&1 &)
cat > out/src/cross_check.py <<'E'
"""Compare every matrix element used by verify.py with the independent C++ program chain.cpp (floating point).
Run: g++ -O3 -march=native -fopenmp chain.cpp -o chain
     python3 -I cross_check.py DIRECTORY_OF_VERIFY PATH_OF_BINARY NUMBER_OF_PROCESSES
Both sides run in parallel. The checker itself does the same work on one core."""
import os, sys, subprocess, importlib.util, io, contextlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
spec = importlib.util.spec_from_file_location("verify", os.path.join(sys.argv[1], "verify.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
binary, procs = sys.argv[2], int(sys.argv[3]); seen = []

def group(job):
    kind, string, words, rest = job
    return list(zip(words, v.elements(v.Chain(len(string), kind == 1), string, [w[2:] for w in words], *rest)))

def evaluate(words, *rest):                        # same result as verify.evaluate, groups of words in parallel
    groups = {}
    for w in set(words) - {None}: groups.setdefault(w[:2], []).append(w)
    jobs = sorted(((k[0], k[1], sorted(g), rest) for k, g in groups.items()), key=lambda j: -len(j[1])); db = {}
    with ProcessPoolExecutor(procs) as ex:
        for part in ex.map(group, jobs): db.update(part)
    seen.append((float(rest[0]), dict(db))); db[None] = (1.0, 0.0); return db

def cpp(T, w, threads):
    out = subprocess.run([binary], input="%r %d %s %r %r\n" % (T, w[0], w[1], w[2], w[3]), capture_output=True, text=True,
                         env=dict(os.environ, OMP_NUM_THREADS=str(threads))).stdout.split()
    return float(out[-1])                          # last column is the value

if __name__ == "__main__":
    v.evaluate = evaluate; text = io.StringIO()
    with contextlib.redirect_stdout(text): code = v.main()
    print("verify.py main() with parallel evaluation returned", code, flush=True); bad = 0
    for T, db in seen:
        big = [w for w in db if len(w[1]) > 26]; small = sorted((w for w in db if len(w[1]) <= 26), key=lambda w: -len(w[1]))
        val = {w: cpp(T, w, procs) for w in big}
        with ThreadPoolExecutor(procs) as ex: val.update(zip(small, ex.map(lambda w: cpp(T, w, 1), small)))
        diff = {w: abs(val[w] - db[w][0]) for w in db}; fails = [w for w in db if diff[w] > db[w][1] + 1e-8]; bad += len(fails)
        print("T=%.6f: %d elements, longest word %d, largest difference %.1e, largest certified error bound %.1e, outside bound + 1e-8: %d"
              % (T, len(db), max(len(w[1]) for w in db), max(diff.values()), max(e for _, e in db.values()), len(fails)), flush=True)
        for w in fails[:5]: print("   ", w, db[w], val[w], flush=True)
    sys.exit(1 if bad or code else 0)
E
(setsid nohup sh -c 'python3 -I out/src/cross_check.py out w/chain_new 20 > runs/cross_check.txt 2> runs/cross_check.err; echo "exit $?" >> runs/cross_check.err' >/dev/null 2>&1 &)
date -u; grep -rn '015055\|0\.015053\|286459\|962079\|1\.4565\|00767\|00768\|02276\|893237\|1\.030921\|0\.725\|0\.081\|1e-10' out/README.md out/proof.md out/summary.json out/runs/*.txt out/src/*.py notes.md | cut -c1-170; grep -n 'element' out/src/test_lemmas.py | head -5

description:
Start full checker and parallel cross-check, list numbers to update
````

### TOOL RESULT  2026-12-25T19:18:50

````
Fri Dec 25 19:18:50 UTC 2026
out/README.md:9:| 2P | at most 0.015055 | 0.148289 | 0.005634 and 0.156963 |
out/README.md:23:5. T = 2P: the limit exists and f_2P <= 0.015055 < 0.148289.
out/proof.md:21:| 2P | 0 <= f_2P <= 0.015055 | 0.148289 |
out/proof.md:190:eps^2 <= 0.286459, mu = 0.962079, ||S||_HS <= 1.4565, ||rho_2|| <= 0.00767 ||u||, ||rho_3|| <= 0.00768 ||u||, ||E u|| <= 0.02276 ||u|| (with kap = 0.9915
out/proof.md:191:Lemma 5 applies for example at r = 0.725 with margin 0.081, and it gives 0.893237 <= lambda <= 1.030921.
out/proof.md:192:So f_2P <= 0.015055 < 0.148289 <= (int_0^(2P) gamma)^2. This proves part 2 of the theorem. QED
out/summary.json:7: "result": "The bound is established for this orbit by a computer-assisted proof. The orbit through (0.8355593941π, 0, 0.1923070610π) is certified wit
notes.md:32:- 18:33 kernel grouped by rate pairs, cross-checked with C++ cz (agree 1e-10). Full run: runs/verify_full2.log. Writing proof.md next.
````

### TOOL CALL Bash  2026-12-25T19:19:00

````
command:
cd /WORK; pkill -f 'out/src/cross_check.py out w/chain_new'; sleep 1; sed -i 's/1e-8/1e-9/g' out/src/cross_check.py; grep -c '1e-9' out/src/cross_check.py
(setsid nohup sh -c 'python3 -I out/src/cross_check.py out w/chain_new 20 > runs/cross_check.txt 2> runs/cross_check.err; echo "exit $?" >> runs/cross_check.err' >/dev/null 2>&1 &)
cat > w/fix5.py <<'E'
import json
def edit(f,prs):
    s=open('out/'+f).read()
    for a,b in prs:
        assert a in s,(f,a); s=s.replace(a,b)
    open('out/'+f,'w').write(s)
edit('README.md',[('0.015055','0.014772')])
edit('summary.json',[('0.015055','0.014772')])
edit('proof.md',[('0.015055','0.014772'),('eps^2 <= 0.286459, mu = 0.962079, ||S||_HS <= 1.4565, ||rho_2|| <= 0.00767 ||u||, ||rho_3|| <= 0.00768 ||u||, ||E u|| <= 0.02276 ||u||',
 'eps^2 <= 0.280954, mu = 0.962120, ||S||_HS <= 1.4563, ||rho_2|| <= 0.00764 ||u||, ||rho_3|| <= 0.00765 ||u||, ||E u|| <= 0.02270 ||u||'),
 ('at r = 0.725 with margin 0.081, and it gives 0.893237 <= lambda <= 1.030921','at r = 0.72 with margin 0.086, and it gives 0.895126 <= lambda <= 1.029113')])
p='out/summary.json'; d=json.load(open(p))
d['checker_note']="verify.py recomputes everything on one core in about 5 minutes: interval Newton for the orbit, matrix elements in double precision with a-priori error bounds, rational arithmetic for the final inequalities, and three negative controls. All matrix elements used for the final bounds also agree with an independent C++ program, and the trace formula and mirror symmetry are proved in proof.md and only tested numerically by the checker."
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1); open(p,'a').write('\n')
E
python3 -I w/fix5.py; grep -n 'end rate\|flip rate\|phi_(n,r)' out/proof.md | cut -c1-330; for i in $(seq 1 6); do grep -q exit runs/cross_check.err && break; sleep 8; done; cat runs/cross_check.txt runs/cross_check.err; tail -2 out/check_output.txt|cut -c1-200; date -u

description:
Update the numbers in all texts and watch the cross-check
````

### TOOL RESULT  2026-12-25T19:19:49

````
2
138:**Trial functions.** Let phi_(-1) be the indicator of the trivial history (a unit vector). For n >= 0 and a rate r in (0,1], let phi_(n,r)(x) be s(x) times the integral over histories of n more sites to the right of x, of types 2, 3, 1, 2, 3, 1, ..., with the same constraints, signs and amplitudes,
139:where the site after the last one is down for all times, and where every flip of the last site has the extra factor r. (r = 1 for n = 0. A cell cut by the end contributes alpha(.,0).) By construction K^j phi_(n,r) = phi_(n+3j,r) and K^j phi_(-1) = phi_(3j-1,1).
142:Let [n] = 1 2 0 1 2 0 ... and [n]' = 2 1 0 2 1 0 ... (n letters each), let A_m = 1 2 (0 1 2)^(m-1), and let "rev" reverse a word. By Lemma 4, U phi_(n,r) is the same integral without s and with the sites on the left, so its word is [n]'. Then
189:**T = 2P.** Take m = 5 and the sixteen trial functions phi_(-1), phi_(0,1), phi_(1,0.6), phi_(1,0.8) and phi_(n,r) with 2 <= n <= 5, r in {0.6, 0.8, 1}. The longest chain has 29 sites and the ring for ||K^5||^2 has 30 sites. The checker finds
200:Let G_w be the generator of a word with L sites, f letters F and end rates at most 1. All statements are for the Euclidean norm.
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
Fri Dec 25 19:19:49 UTC 2026
[This command modified 1 file you've previously read: out/proof.md. Call Read before editing.]
````

## ASSISTANT  2026-12-25T19:19:52

All texts now carry the corrected 2P numbers. While the runs finish, I'm repeating the independent lemma tests and writing the log, including the bug.

### TOOL CALL Bash  2026-12-25T19:19:55

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/proof.md').read(); a="with L sites, f letters F and end rates at most 1."
assert s.count(a)==1
s=s.replace(a,a+" The end rates are the extra factors r of the first and of the last site. If L = 1 the two rates multiply, because the single site is both ends.")
open('out/proof.md','w').write(s)
E
(time timeout 110 python3 -I out/src/test_lemmas.py $PWD/out) > runs/test_lemmas_new.txt 2>&1; tail -8 runs/test_lemmas_new.txt | cut -c1-200; diff <(grep -v real runs/test_lemmas_new.txt) out/runs/test_lemmas.txt | head -8; cat runs/cross_check.txt runs/cross_check.err; date -u
sed -i 's/Matrix elements agree with an independent C++ program to 1e-10\./A sample of matrix elements agrees with an independent C++ program to about 1e-10. (The full comparison at 19:17 found four wrong elements, see below.)/' out/log.md; grep -c 'four wrong' out/log.md

description:
Rerun lemma tests, note the one-site rule, amend the log
````

### TOOL RESULT  2026-12-25T19:19:57

````
interval tests 40722 failures 0
Lemma 5 instances 47812 failures 0
ratio equation, largest relative error 9.5e-10
floating point (int_0^P gamma)^2 = 0.039241, (int_0^2P gamma)^2 = 0.156963

real	0m1.742s
user	0m1.677s
sys	0m0.064s
5,7d4
< 
< user	0m1.677s
< sys	0m0.064s
Fri Dec 25 19:19:57 UTC 2026
1
[This command modified 1 file you've previously read: out/proof.md. Call Read before editing.]
````

### TOOL CALL Bash  2026-12-25T19:20:00

````
command:
cd /WORK; for i in $(seq 1 10); do grep -q exit runs/cross_check.err && break; sleep 5; done; date -u; cat runs/cross_check.txt runs/cross_check.err; tail -1 out/check_output.txt | cut -c1-200; python3 -I /TOOLS/list_issues.py PC-1378 | tail -2

description:
Check the cross-check and the public issue search
````

### TOOL CALL WebSearch  2026-12-25T19:20:01

````
query:
proof TDVP quantum leakage bound fidelity density thermodynamic limit PXP periodic orbit revival f_T ≤ (∫γ dt)^2 conjecture

mode:
standard
````

### TOOL RESULT  2026-12-25T19:20:51

````
Fri Dec 25 19:20:50 UTC 2026
verify.py main() with parallel evaluation returned 0
T=7.105806: 6 elements, longest word 11, largest difference 4.5e-12, largest certified error bound 2.6e-09, outside bound + 1e-9: 0
T=7.105806: 2 elements, longest word 14, largest difference 2.5e-11, largest certified error bound 1.5e-06, outside bound + 1e-9: 0
T=3.552903: 87 elements, longest word 18, largest difference 3.2e-11, largest certified error bound 4.0e-09, outside bound + 1e-9: 0
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
0 issue(s) name PC-1378
````

### TOOL RESULT  2026-12-25T19:20:58

````
Web search results for query: "proof TDVP quantum leakage bound fidelity density thermodynamic limit PXP periodic orbit revival f_T ≤ (∫γ dt)^2 conjecture"

Links: [{"title":"eprints.whiterose.ac.uk","url":"https://eprints.whiterose.ac.uk/155483/8/PhysRevX.10.011055.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1905.08564"},{"title":"whiterose.ac.uk","url":"https://eprints.whiterose.ac.uk/199947/7/2301.03631v2.pdf"},{"title":"Slow quantum thermalization and many-body revivals from mixed phase space","url":"https://arxiv.org/pdf/1905.08564"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.02673"},{"title":"Bridging quantum criticality via many-body scarring","url":"https://arxiv.org/pdf/2301.03631"},{"title":"Floquet-engineered fidelity revivals in the PXP model","url":"https://arxiv.org/html/2602.02673v1"},{"title":"Variational method for $\\mathbb{Z}_K$ wavefunctions in spin-$J$ PXP model","url":"https://arxiv.org/pdf/2501.09301"},{"title":"Embedding semiclassical periodic orbits into chaotic many-body Hamiltonians","url":"https://arxiv.org/pdf/2303.01359"},{"title":"Variational manifolds for ground states and scarred dynamics of blockade-constrained spin models on two and three dimensional lattices","url":"https://arxiv.org/pdf/2311.08965"}]

The search turned up the source of the conjecture, but no proof of it in the thermodynamic limit.

The conjecture is in arXiv:1905.08564, "Slow quantum thermalization and many-body revivals from mixed phase space." The authors assume the fidelity decays extensively, writing F(T) = e^(−f_T L), and posit f_T ≤ Γ_T, where Γ_T is the square of the time integral of the leakage rate γ along the TDVP trajectory. That gives a lower bound on the fidelity. The paper says the bound can be justified for a finite-size system when leakage is small (its Appendix C), but extending it to the thermodynamic limit is non-trivial and at present it remains a conjecture.

The physical motivation is that exact revivals require the quantum dynamics to follow the TDVP orbit. The paper notes that the disagreement between quantum dynamics and TDVP will generally preclude such perfect revivals (except for models with perfect scars). Leakage is defined as the instantaneous rate at which the exact quantum wave function leaves the variational manifold. Periodic orbits with low leakage are the ones that produce revivals, since short periodic trajectories, with low quantum leakage, generate many-body revivals in quantum dynamics.

Related work supports the picture but does not prove the bound. A 2019 follow-up on a 3D-generalized PXP-type model reports integrated leakage values of roughly 0.13 to 0.17 on periodic orbits, and notes that the periodic paths lie within regions of low leakage, thus giving validity to the results. A separate SSH-model study states that for a generic trajectory the fidelity density is expected to approach log(d) in the thermodynamic limit, which is a different quantity from the bound above.

If you need an actual proof, I did not find one in these results. The primary source to check for the appendix argument and any later progress on the thermodynamic-limit extension is arXiv:1905.08564 itself.


````

## ASSISTANT  2026-12-25T19:21:00

The parallel cross-check passes for the first three groups, and nothing new is public. I'm waiting on the 2P group and the official single-core run, which should end around 19:24.

### TOOL CALL Bash  2026-12-25T19:21:01

````
command:
cd /WORK; for i in $(seq 1 11); do grep -q exit runs/cross_check.err && break; sleep 5; done; date -u; tail -4 runs/cross_check.txt; cat runs/cross_check.err runs/exit_final.txt

description:
Check progress of both runs
````

### TOOL CALL Bash  2026-12-25T19:21:03

````
command:
cd /WORK; cat >> notes.md <<'E'
- 19:18 (second request) BUG found in verify.py by comparing all 1532 elements at 2P with C++: one-site words applied rate rl+rr instead of rl*rr (4 elements, words "1","2" with r=0.6,0.8). T=P unaffected. Fixed, dense_check regression test added. New f_2P<=0.014772 (was 0.015055). Old checker copy: w/verify_with_bug.py.
E
sed -n 1,16p out/README.md | grep -n '2P'; ls out out/runs out/src

description:
Record the bug in working notes and list deliverables
````

### TOOL RESULT  2026-12-25T19:21:56

````
Exit code 1
Fri Dec 25 19:21:56 UTC 2026
verify.py main() with parallel evaluation returned 0
T=7.105806: 6 elements, longest word 11, largest difference 4.5e-12, largest certified error bound 2.6e-09, outside bound + 1e-9: 0
T=7.105806: 2 elements, longest word 14, largest difference 2.5e-11, largest certified error bound 1.5e-06, outside bound + 1e-9: 0
T=3.552903: 87 elements, longest word 18, largest difference 3.2e-11, largest certified error bound 4.0e-09, outside bound + 1e-9: 0
cat: runs/exit_final.txt: No such file or directory
````

### TOOL RESULT  2026-12-25T19:21:56

````
3:**Result.** Let P = 3.552903116536988 be the return time of the TDVP state on the short period-three orbit through (theta_1, theta_2, theta_3) = (0.8355593941 pi, 0, 0.1923070610 pi). The angles themselves return modulo 2 pi after 2P.
4:For the initial state at this point the limit f_T = lim -log F_L(T)/L exists at T = P and at T = 2P, and f_T <= (int_0^T gamma dt)^2 in both cases.
9:| 2P | at most 0.014772 | 0.148289 | 0.005634 and 0.156963 |
out:
README.md
__pycache__
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
rings_18_to_27.txt
test_lemmas.txt

out/src:
chain.cpp
cross_check.py
test_lemmas.py
````

### TOOL CALL Bash  2026-12-25T19:21:58

````
command:
cd /WORK; for i in $(seq 1 11); do grep -q exit runs/cross_check.err && break; sleep 5; done; date -u; tail -n +5 runs/cross_check.txt; cat runs/cross_check.err; tail -2 out/check_output.txt | cut -c1-200

description:
Check the 2P comparison result
````

### TOOL RESULT  2026-12-25T19:22:33

````
Fri Dec 25 19:22:33 UTC 2026
T=7.105806: 1532 elements, longest word 30, largest difference 6.7e-09, largest certified error bound 9.5e-06, outside bound + 1e-9: 0
T=7.105806: 43 elements, longest word 18, largest difference 1.4e-09, largest certified error bound 2.6e-06, outside bound + 1e-9: 0
T=1.776452: 87 elements, longest word 18, largest difference 6.5e-12, largest certified error bound 1.4e-10, outside bound + 1e-9: 0
exit 0
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2
````

## ASSISTANT  2026-12-25T19:22:34

The full cross-check now passes: all 1757 matrix elements the checker uses match the independent C++ program within their error bounds. I'm writing this up while the official run finishes.

### TOOL CALL Bash  2026-12-25T19:22:43

````
command:
cd /WORK; cp runs/cross_check.txt out/runs/cross_check.txt; grep -o ': [0-9]* elements' out/runs/cross_check.txt | awk '{s+=$2}END{print s}'
cat >> out/log.md <<'E'
- 2026-12-25 19:03 The report on the first version arrived (eight minor points, no fatal problem). All points are handled below.
- 2026-12-25 19:04 Checker: printed bounds of |S|, r2, r3 are rounded up. The checks theta_2 < pi and S_1 S_2 S_3 < 1/4 now also cover the last interval of length 2e-22 around tau. The scipy version is stated as a requirement. Claim 3 is labelled as a numerical test.
- 2026-12-25 19:06 Text: scope of the starting point moved next to the result, the numerical evidence of Fig. 6(a) of arXiv:1905.08564 stated, rigor model stated plainly.
- 2026-12-25 19:13 The report noted that the matrix elements at 2P had not been recomputed independently. A comparison of all of them with the C++ program found a bug in the checker. For words with one site the two end rates were added instead of multiplied, so 4 of the 1532 elements at 2P were wrong (the overlaps of phi_(-1) with phi_(1,0.6) and phi_(1,0.8), in two versions each). The elements at P were not affected. The earlier certificate for 2P (f_2P <= 0.015055) was therefore not valid as recorded.
- 2026-12-25 19:18 Bug fixed. With the correct elements the criterion still holds, with margin 0.086 instead of 0.081, and gives f_2P <= 0.014772. New regression test in the checker: 60 elements of short words with end rates against dense exponentials. It passes with the fixed code and fails with the old code.
- 2026-12-25 19:22 Full comparison repeated: all 1757 elements used by the checker agree with the C++ program within their error bounds plus 1e-9. Extra random tests repeated, no failure.
- 2026-12-25 19:20 Public issue search and one web search repeated. No issue on the problem, no proof or refutation found.
E
python3 -I - <<'E'
s=open('out/log.md').read().split('\n'); i=[k for k,l in enumerate(s) if ' 19:20 ' in l][0]; j=[k for k,l in enumerate(s) if ' 19:22 ' in l][0]
s.insert(j,s.pop(i)); open('out/log.md','w').write('\n'.join(s))
p='out/sources.md'; t=open(p).read()+"- One more web search on a proof of the bound in the thermodynamic limit. Nothing beyond arXiv:1905.08564 was found.\n"; open(p,'w').write(t)
E
python3 -I - <<'E'
import json; d={tuple(r[0]) for r in json.load(open('runs/all_elements_2P.json')) if len(r[0][1])==1}; print(d)
E
for i in $(seq 1 6); do [ -s runs/exit_final.txt ] && break; sleep 5; done; date -u; cat runs/exit_final.txt; tail -4 out/log.md | cut -c1-60

description:
Write log and source entries, save cross-check output
````

### TOOL RESULT  2026-12-25T19:23:13

````
1757
{(0, '0', 1.0, 1.0), (0, '1', 1.0, 0.6), (0, '2', 0.8, 1.0), (0, '2', 0.6, 1.0), (0, 'F', 1.0, 1.0), (0, '1', 1.0, 0.8)}
Fri Dec 25 19:23:13 UTC 2026
cat: runs/exit_final.txt: No such file or directory
- 2026-12-25 19:13 The report noted that the matrix elements
- 2026-12-25 19:18 Bug fixed. With the correct elements the 
- 2026-12-25 19:20 Public issue search and one web search re
- 2026-12-25 19:22 Full comparison repeated: all 1757 elemen
````

### TOOL CALL Bash  2026-12-25T19:23:17

````
command:
cd /WORK; python3 -I - <<'E'
import json
p='out/summary.json'; d=json.load(open(p))
d['notes'].append("Independent cross-check: all 1757 matrix elements used by the checker agree with a separate C++ program within their error bounds plus 1e-9. A bug in 4 elements at 2P that this comparison found was fixed before the recorded run (see log.md)")
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1); open(p,'a').write('\n')
p='out/README.md'; s=open(p).read(); a="with these error bounds included.\n"; assert s.count(a)==1
s=s.replace(a,a+"\nIndependent check: all 1757 matrix elements used by the checker agree with a separate C++ program within their error bounds plus 1e-9 (`runs/cross_check.txt`).\n"); open(p,'w').write(s)
E
for i in $(seq 1 10); do [ -s runs/exit_final.txt ] && break; sleep 5; done; date -u; cat runs/exit_final.txt

description:
Add cross-check note and wait for the official run
````

### TOOL CALL Bash  2026-12-25T19:23:18

````
command:
cd /WORK; for i in $(seq 1 11); do [ -s runs/exit_final.txt ] && break; sleep 5; done; date -u; cat runs/exit_final.txt; sed -n 14,50p out/check_output.txt | cut -c1-330

description:
Read the official run output
````

### TOOL RESULT  2026-12-25T19:23:47

````
Fri Dec 25 19:23:47 UTC 2026
exit 0
````

### TOOL RESULT  2026-12-25T19:23:47

````
Fri Dec 25 19:23:47 UTC 2026
exit 0

[3] mirror symmetry and trace formula, tested on small instances
  part ok   : ring amplitudes from the tensors and complex exp(-iHT) equal Tr K^n, largest difference 2.7e-12
  part ok   : 60 matrix elements of short words with end rates agree with dense exponentials within their error bounds + 1e-9 (excess 0.0e+00)
  part ok   : K^T = U K U on four pairs of matrix elements, largest difference 4.4e-13

[4] physical period P
  T=P: m=3, 6 trial vectors, 87 matrix elements, longest chain 18 sites, largest error bound 4.0e-09, 0 s
  T=P: N2=17.512646410 c|u|^2=4.184659 eps^2<=0.001277 mu=0.98704400 |Eu|/|u|<=0.03573
  T=P: one eigenvalue outside radius 0.1000 (margin 0.6318 at radius 0.2400), 0.979688 <= lambda <= 0.994400, f in [0.001247, 0.004561]
  part ok   : f_P <= 0.004561 < 0.037072 <= (int gamma)^2

[5] angle period 2P
  T=2P: m=5, 16 trial vectors, 1532 matrix elements, longest chain 30 sites, largest error bound 9.5e-06, 285 s
  T=2P: N2=1611.093643054 c|u|^2=40.134934 eps^2<=0.280953 mu=0.96211950 |Eu|/|u|<=0.02269 |S|<=1.4562 r2<=0.00763 r3<=0.00764
  T=2P: one eigenvalue outside radius 0.6325 (margin 0.0864 at radius 0.7200), 0.895127 <= lambda <= 1.029112, f in [-0.003827, 0.014772]
  part ok   : f_2P <= 0.014772 < 0.148289 <= (int gamma)^2

[6] controls and consistency
  part ok   : exact ring of 18 sites at T=P: -log F_L / L = 0.003245, inside the certified range for f_T
  part ok   : exact ring of 18 sites at T=2P: -log F_L / L = 0.005646, inside the certified range for f_T
  part ok   : negative control: a poor trial space at T=2P is rejected
  part ok   : negative control: at T=P/2, where the state does not return, the inequality is not certified
  part ok   : negative control: the nearby point 0.1923294 pi with period 3.5532216 does not close, miss 1.2e-04

CLAIM 1: PASS  closed forms of the TDVP flow and of gamma
CLAIM 2: PASS  periodic orbit exists near the stated point, leakage integral bounded below
CLAIM 3: PASS  trace formula and mirror symmetry of the transfer operator (numerical test on small instances, proof in proof.md, Section 4)
CLAIM 4: PASS  limit f_P exists and f_P <= (int_0^P gamma)^2
CLAIM 5: PASS  limit f_2P exists and f_2P <= (int_0^2P gamma)^2
CLAIM 6: PASS  consistency with exact rings and negative controls
total time 297 s
````

## ASSISTANT  2026-12-25T19:23:49

The official run passes with exit code 0 and all six claims PASS on the fixed checker. Last step is checking the text and cleaning up.

### TOOL CALL Bash  2026-12-25T19:23:53

````
command:
cd /WORK; echo "- $(date -u '+%Y-%m-%d %H:%M') Final recorded run of the fixed checker: all six claims pass, exit code 0, 297 s on one core. All deliverables updated." >> out/log.md
ls out/__pycache__ out/src/__pycache__ 2>/dev/null; rm -rf out/__pycache__
python3 -I - <<'E'
import json,re,os
d=json.load(open('out/summary.json')); print(d['setup field'],d['claim'],len(d['title']),len(d['notes']),repr(d['setup field']))
for r,_,fs in os.walk('out'):
    for f in fs:
        t=open(os.path.join(r,f)).read(); bad=re.findall(r'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|user|/lvm',t)
        print(os.path.join(r,f),'names',bad,'semicolons',t.count(';') if f.endswith(('md','json')) else '-','old' if re.search(r'0\.015055|0\.286459|1\.030921',t) else '')
E
grep -n '015055' out/*.md | cut -c1-90; tail -2 out/log.md | cut -c1-120; python3 -I /TOOLS/list_issues.py PC-1378 | tail -1; ps -eo args | grep 'cross_check\|chain_new\|verify.py' | grep -vc grep

description:
Final lint, cleanup and issue search
````

### TOOL RESULT  2026-12-25T19:24:26

````
out/__pycache__:
verify.cpython-312.pyc
[setup value] full solution 105 8 ''
out/log.md names [] semicolons 0 old
out/summary.json names [] semicolons 0 
out/check_output.txt names [] semicolons - 
out/sources.md names [] semicolons 0 
out/verify.py names [] semicolons - 
out/proof.md names [] semicolons 0 
out/README.md names [] semicolons 0 
out/runs/rings_18_to_27.txt names [] semicolons - 
out/runs/cross_check.txt names [] semicolons - 
out/runs/test_lemmas.txt names [] semicolons - 
out/src/chain.cpp names [] semicolons - 
out/src/cross_check.py names [] semicolons - 
out/src/test_lemmas.py names [] semicolons - 
out/log.md:27:- 2026-12-25 19:13 The report noted that the matrix elements at 2P had not b
- 2026-12-25 19:22 Full comparison repeated: all 1757 elements used by the checker agree with the C++ program within the
- 2026-12-25 19:23 Final recorded run of the fixed checker: all six claims pass, exit code 0, 297 s on one core. All del
0 issue(s) name PC-1378
0
````

## ASSISTANT  2026-12-25T19:24:27

Done.
