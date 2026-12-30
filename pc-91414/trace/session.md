# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91414. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T18:28:54 to 2026-12-29T19:10:44.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T18:28:54

[Instruction text removed. It starts the work on PC-91414 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T18:28:57

````
command:
cd /WORK/PC-9014026; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-9014026 | head -40

description:
List folder contents and check public issues
````

### TOOL RESULT  2026-12-29T18:28:58

````
Tue Dec 29 18:28:57 UTC 2026
.:
total 188
drwxrwxr-x    7 user user  4096 Dec 29 18:28 .
drwxrwxr-x 1368 user user 61440 Dec 29 18:28 ..
drwxrwxr-x    2 user user  4096 Dec 29 18:18 __pycache__
-rw-rw-r--    1 user user  4300 Dec 29 18:21 notes_statement.md
-rw-rw-r--    1 user user  3875 Dec 29 18:19 certify.py
-rw-rw-r--    1 user user  3438 Dec 29 18:18 cex.py
-rw-rw-r--    1 user user  2066 Dec 29 18:18 cex_core.py
-rw-rw-r--    1 user user 10169 Dec 29 18:24 code_search.md
drwxrwxr-x    5 user user  4096 Dec 29 18:26 dl
drwxrwxr-x    2 user user  4096 Dec 29 18:15 input
-rw-rw-r--    1 user user  1068 Dec 29 18:18 nice.py
drwxrwxr-x    2 user user  4096 Dec 29 18:21 out
-rw-rw-r--    1 user user  4128 Dec 29 18:21 notes_plan.md
-rw-rw-r--    1 user user  5403 Dec 29 18:28 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 18:28 runs
-rw-rw-r--    1 user user  1117 Dec 29 18:20 third.py
-rw-rw-r--    1 user user  2755 Dec 29 18:16 walk.py
-rw-rw-r--    1 user user  1474 Dec 29 18:17 walk_core.py
-rw-rw-r--    1 user user  1890 Dec 29 18:20 wall.py

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 29 18:15 .
drwxrwxr-x 7 user user 4096 Dec 29 18:28 ..
-rw-rw-r-- 1 user user    2 Dec 29 18:15 accepted_results.json
-rw-rw-r-- 1 user user 6472 Dec 29 18:15 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 18:15 proposal_comments.md
-rw-rw-r-- 1 user user 6868 Dec 29 18:15 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 18:15 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 18:15 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 18:21 .
drwxrwxr-x 7 user user 4096 Dec 29 18:28 ..
-rw-rw-r-- 1 user user  921 Dec 29 18:28 log.md
-rw-rw-r-- 1 user user 1534 Dec 29 18:28 sources.md
   50   671  4128 notes_plan.md
   44   615  4300 notes_statement.md
   38   872  5403 notes_literature.md
  132  2158 13831 total
0 issue(s) name PC-9014026
````

### TOOL CALL Bash  2026-12-29T18:28:58

````
command:
cd /WORK/PC-9014026; cat notes_plan.md | cut -c1-3000; echo ------; cat notes_statement.md | cut -c1-3000

description:
Read the plan and brief
````

### TOOL RESULT  2026-12-29T18:28:58

````
[setup line removed]

## Main target
Disprove the claim: "for every m and every ordered a with prod a = 1 and prod_{j<=2i} a_j != 1 (1<=i<m) there are exactly A_m(S) critical profiles u>0, all with nonsingular DF_a(u)".
Theorem to state: for n=8 (m=4), a=(2,4,1/4,1,2,2,1/4,1/2) has S={1,2,3} and A_4(S)=1, yet it has at least two critical profiles u>0.
The mirrored order a=(1/2,1/4,1,4,1/2,1/2,2,4) has S empty, A_4=1, and also at least two.
Three certified profiles with both Jacobian signs: a=(1/2,5/3,1/6,1/2,32/3,1/6,5,81/50), S empty, A_4=1.

## What counts as settled
One admissible a with more than A_m(S) positive critical profiles, certified in exact arithmetic. This is already done in this folder (`certify.py`, `runs/cert1.log` to `runs/cert4.log`). It refutes the "exactly" claim without using the degree theorem.

## Routes
1. Certified counterexample at n=8.
   - Find candidates by a random walk on the manifold of critical chains. Done.
   - Rational contraction certificate on cubes of radius 1e-10. Done, passes.
   - Standalone verifier with frozen rational centres, and a second independent check. Routine.
2. Structural disproof by wall splitting, aimed at every m>=4. This is an extension and is not needed for the answer.
   - At prefix product P=1 a zero link 2i splits p_n into two critical blocks. Known (proposal note, section 6).
   - Near the wall p_n = p_L p_R - t u_{2i} (minor)(minor), so the n roots of p_L p_R sit near 1 + d*w with w^n = c. Routine expansion.
   - Each conjugation-closed 2i-subset with nonzero sum gives its own branch, on the side of the wall fixed by the sign of the sum. Needs a scaled implicit function argument. Plausible, NOT proved here.
   - For i=1, w^n=-1 there are floor(m/2) negative sums. That would exceed A_m(empty)=1 for every m>=4. The sign of c has to be proved.
3. Proof of the claim: impossible, since it is false at m=4.

## Probe
- `walk.py`: walk over (a,u) with p_n=(t-1)^n, looking for (-1)^{1+|S|} det DF_a < 0. n=4: none. n=6: none in four runs (up to 300 walkers, 1200 steps). n=8: many, in the first sample already.
- `cex.py`: 126 rational a at n=8 with a wrong-sign profile confirmed in 50 digits. Typical pattern is 3 profiles, signs 2 and 1, where A=1.
- `nice.py`: power-of-two examples. Shortest found has exponents (1,2,-2,0,1,1,-2,-1).
- `certify.py`: exact rational certificates for four orders. All cubes pass (q<6e-4), are positive and are disjoint. The polynomial was cross-checked against a pencil determinant at three rational t.
- `third.py`: third profile of the main example, det about -2992.57 (50 digits, not yet certified). Signs +,+,- sum to +1, which agrees with the degree theorem.
- `wall.py`: blocks (b^{1-k},b,...,b) with b=2 near a wall. n=8, i=1, P=9/10 gives 3 profiles with S empty, links near 1e-11.2, 1e-7.6 and 1e-2.4, as the splitting picture predicts.
- `wall.py` counts are multistart counts, so they are lower bounds. At n=10, P=9/10 two profiles were found where A=1.

## The bar
- Proposal note (proof.md, sections 3 and 8): degree (-1)^{1+|S|}A_m(S), and the claim proved for m=1,2 and for one-end detuning.
- Proposal note, section 9: five certified profiles at n=8 where A=5. This is consistent with the claim.
- Two web searches found no earlier count or refutation. No issue names the problem.

## Open statement
"For every $m$ and every ordered $a$ satisfying (3), does the critical equation have exactly $A_m(S)$ solutions $u>0$, all with $\det D F_a(u)\ne0$?" (proof.md, section 2, "Open question"). The proposal issue adds: "We found no resolution of this critical count and regularity problem."

## Risks
- The proposal is pending. It may be rejected, edited or answered by its authors first.
- A reviewer may call one numerical-looking counterexample thin. Route 2 and a statement on n=6 would add weight.
- m=3 stays undecided. The n=6 walks suggest the claim holds there, but that is evidence only.

## Problem
[... 4434 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:29:00

````
command:
cd /WORK/PC-9014026; cat notes_literature.md; cat input/problem.json | cut -c1-6500; cat input/proposal_comments.md

description:
Read prior work notes and problem statement
````

### TOOL RESULT  2026-12-29T18:29:01

````
[setup line removed]
Closest earlier result: Proposal #14026 and its note, github.com/DelicateNorman/gyroscopic-chain-count, commit 88fe475, proof.md sections 2, 3, 6 and 9 (degree theorem, wall crossing, five profiles where A=5). It poses the question and leaves it open.

## By source type
- Papers: nine subject searches (gyroscopic chain count, prescribed-diagonal tridiagonal inverse problem, T-fraction and relativistic Toda, bidiagonal pencil, quadratic pencil, polynomial splitting near (t-1)^n). No source counts positive links for a fixed ordered diagonal. No source refutes such a count.
- Citing papers: math/0204155 (24 listed, titles only) and Seyranian, Stoustrup, Kliem (25 in OpenAlex, titles only). No title touches the count. The Seyranian citer Zenodo 24284227 is about AI training worlds (record description read).
- Public issues: 0 issues name PC-9014026. #14026 has one comment, an automatic intake message. No target was proved, sketched or removed there. A search of the issues for "gyroscopic" gives #14026 and four unrelated ones by title (7061, 4486, 3738, 11650). "tridiagonal descents" gives none.
- Theses: six wordings with the thesis search. Abstracts read for three: Homeyer (indefinite damping), Mac Dowell da Costa (bidiagonal coordinates), de Pina (homology of isospectral manifolds). None treats the count. No thesis full text was opened. The two PUC-Rio pages returned only a session page.
- GitHub: the proposer's repository has one commit, no forks, no issues, no other branch (checked twice, last at 18:28 UTC). Four repository searches found nothing else. All 44 other files listed in full in the code search were downloaded and searched by keyword (not read). None combines a gyroscopic chain with this count. The code search shows only part of its matches.
- Zenodo and personal pages: three Zenodo searches and four web searches with "github.io", "Zenodo", "preprint", "github" or 2026. Nothing on the question.
- Limits: pdftotext is missing here, so 2612.08600, math/0207041 and the 1995 ZAMP paper were read as crude text with a small own extractor. The Aydin and Guseinov paper was not opened. The question went public on 2026-12-29 about 17:25 UTC, so a very new parallel answer may not be indexed yet.

## Target 1 (main): the count A_m(S) is false at n=8
- Abstract statement: fix positive a_1..a_n with product 1 and even prefix products different from 1. The number of positive u with p_n(t) = (t-1)^n, for p_j = (t+a_j)p_{j-1} - t u_{j-1} p_{j-2}, need not equal the number of permutations of m = n/2 with the matching descent set. The absolute Brouwer degree is not the count.
- Searched: all the queries above. Opened:
  - proof.md: section 2 states the question as open. Section 9 says that another pair of opposite sign "could remain undetected". This is a warning, not an example.
  - math/0204155 (Coussement, Kuijlaars, Van Assche), lines 512-633, Theorem 2.8: same type of recurrence, but the data are distinct positive spectrum plus weights, and a and b are both unknown. It does not fix a, so it gives no count.
  - math/0207041 (Gibson), abstract, contents and keyword passages: the Euler characteristic of a generic isospectral set of symmetric tridiagonal matrices is a tangent number. The diagonal is not fixed. Related combinatorics only.
  - Seyranian, Stoustrup, Kliem 1995, Theorem 2: a sufficient stability condition for a perfect matching. No chain and no count.
  - 2612.08600 (Hao), abstract and keyword passages: positive definite stiffness with indefinite damping. A different problem.
  - 1912.10403, abstract: mass chains with inerters and repeated frequencies. Existence by multiplicity, no count for a fixed diagonal.
- From search summaries only, not opened (do not cite): Ram and Elhay 1996 give an upper bound for the number of solutions of a symmetric tridiagonal quadratic pencil problem, with other data.
- Still new: the whole counterexample (two or three certified profiles where A=1, with both signs).
- Overlap to state openly: 
[... 8719 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:29:02

````
command:
cd /WORK/PC-9014026; cat certify.py cex_core.py third.py wall.py; cat out/log.md out/sources.md; cat setup_record.json; find dl -type f | head -50; ls runs; python3 -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"

description:
Read existing scripts and logs
````

### TOOL RESULT  2026-12-29T18:29:02

````
# exact rational certificate (fractions only). mpmath and numpy are used only to propose centres.
import sys, itertools
from fractions import Fraction as Fr
from math import comb
n=8
def poly(a,u):
    sh=lambda p:[Fr(0)]+p[:-1]; p0=[Fr(1)]+[Fr(0)]*n; p1=[a[0]*x+y for x,y in zip(p0,sh(p0))]
    for j in range(1,n): p0,p1=p1,[y+a[j]*x-u[j-1]*s for x,y,s in zip(p1,sh(p1),sh(p0))]
    return p1
def F(a,u): p=poly(a,u); return [p[k]-comb(n,k)*(-1)**(n-k) for k in range(1,n)]
# p_n is affine in each u_i separately, so dF/du_i is the exact difference F(u_i=1)-F(u_i=0)
def J(a,u):
    c=[]
    for i in range(n-1):
        v=u[:];v[i]=Fr(1);w=u[:];w[i]=Fr(0); c.append([x-y for x,y in zip(poly(a,v)[1:n],poly(a,w)[1:n])])
    return [[c[i][k] for i in range(n-1)] for k in range(n-1)]
def det(M):
    M=[r[:] for r in M]; d=Fr(1); N=len(M)
    for i in range(N):
        p=next((r for r in range(i,N) if M[r][i]!=0),None)
        if p is None: return Fr(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,N):
            f=M[r][i]/M[i][i]; M[r]=[x-f*y for x,y in zip(M[r],M[i])]
    return d
def pencil(a,u,t):
    # det(t I + A - s G) with s^2=-t is even in s: similar tridiagonal with off-diagonal product s^2*G_{i,i+1}G_{i+1,i}=t*u_i
    M=[[Fr(0)]*n for _ in range(n)]
    for i in range(n): M[i][i]=t+a[i]
    for i in range(n-1): M[i][i+1]=t; M[i+1][i]=u[i]
    return det(M)
def certify(a,u,Y,rad):
    # contraction of T(u)=u-Y F(u) on the cube |u-c|<=rad. Bound I-Y*J over the cube by |I-YJ(c)|+|Y|*D, D from second differences
    N=n-1; Jc=J(a,u); f=F(a,u)
    inv=[[Fr(int(i==k))-sum(Y[i][l]*Jc[l][k] for l in range(N)) for k in range(N)] for i in range(N)]
    # interval J over cube: each entry is multi-affine in u, so its range is attained at vertices
    lo=[[None]*N for _ in range(N)]; hi=[[None]*N for _ in range(N)]
    for s in itertools.product((-1,1),repeat=N):
        v=J(a,[x+e*rad for x,e in zip(u,s)])
        for i in range(N):
            for k in range(N):
                x=v[i][k]; lo[i][k]=x if lo[i][k] is None else min(lo[i][k],x); hi[i][k]=x if hi[i][k] is None else max(hi[i][k],x)
    D=[[max(hi[i][k]-Jc[i][k],Jc[i][k]-lo[i][k]) for k in range(N)] for i in range(N)]
    q=max(sum(abs(inv[i][k])+sum(abs(Y[i][l])*D[l][k] for l in range(N)) for k in range(N)) for i in range(N))
    b=max(abs(sum(Y[i][l]*f[l] for l in range(N))) for i in range(N))
    return q,b,(b+q*rad<rad and q<1)
if __name__=='__main__':
    import numpy as np, mpmath as mp, cex_core as C
    a=[Fr(x) for x in sys.argv[1].split(',')]; q=Fr(1); pp=[]
    for x in a: q*=x; pp.append(q)
    assert q==1; S=[i for i in (1,2,3) if pp[2*i-1]>1]; assert all(pp[2*i-1]!=1 for i in (1,2,3))
    A=sum(1 for s in itertools.permutations(range(4)) if [i+1 for i in range(3) if s[i]>s[i+1]]==S)
    print('a',sys.argv[1],'S',S,'A_4(S)',A,'predicted det sign',(-1)**(1+len(S)))
    sols,_=C.fixed_a_solutions(a,4000,60); tab=[]
    for x in sols:
        v,r,_d=C.solve_mp(a,x)
        if r<1e-35 and min(v)>0 and not any(max(abs(p-w) for p,w in zip(v,t))<1e-12 for t in tab): tab.append(v)
    rad=Fr(1,10**10); boxes=[]
    for v in tab:
        c=[Fr(int(mp.nint(x*10**20)),10**20) for x in v]; Jm=mp.matrix([[mp.mpf(y.numerator)/y.denominator for y in r] for r in J(a,c)])
        Yi=mp.inverse(Jm); Y=[[Fr(int(mp.nint(Yi[i,k]*10**15)),10**15) for k in range(7)] for i in range(7)]
        q,b,ok=certify(a,c,Y,rad); d=det(J(a,c))
        for t in (Fr(-2),Fr(1,3),Fr(5)): assert pencil(a,c,t)==sum(x*t**k for k,x in enumerate(poly(a,c)))
        boxes.append(c); print('certified' if ok and min(c)>rad else 'FAILED','q=%.2e b=%.2e det=%.8g'%(q,b,d),'u=',[mp.nstr(x,16) for x in v],flush=True)
    print('disjoint cubes',all(max(abs(x-y) for x,y in zip(p,r))>2*rad for p,r in itertools.combinations(boxes,2)),'count',len(boxes))
# find wrong-sign critical profiles for n=8 with simple rational a (last a_n fixes the product), confirm in mpmath
import num
[... 10004 more characters cut ...]
````

## ASSISTANT  2026-12-29T18:30:15

The folder already holds a certified counterexample at n=8. Expanding near a wall suggests a proof of failure for every m≥4. It also gives a sharp local test for n=6, so I'll run that test first.

### TOOL CALL Bash  2026-12-29T18:30:21

````
command:
cd /WORK/PC-9014026; mkdir -p src; cat > src/n6test.py <<'E'
# 4-chain critical profiles R; r = (log R')'(1), kappa sign = sign R'(1), R' = chain without first coord.
import numpy as np
from math import comb
from scipy.optimize import fsolve
rng=np.random.default_rng(1)
def chain(a,u):
    p0=np.array([1.]);p1=np.array([a[0],1.])  # ascending
    for j in range(1,len(a)):
        q=np.zeros(j+2); q[1:]+=p1; q[:-1]+=a[j]*p1; q[1:1+len(p0)]-=u[j-1]*p0
        p0,p1=p1,q
    return p1
T=np.array([comb(4,k)*(-1)**k for k in range(5)],float)
out=[]
for tr in range(6000):
    s=rng.choice([.3,1,2,3]); l=rng.normal(size=4)*s; l-=l.mean(); a=np.exp(l)
    # solve exactly: unknown u1,u2,u3 : coefficients
    for _ in range(6):
        z0=np.log(rng.dirichlet(np.ones(3))*(a.sum()+4)+1e-9)
        z,info,ok,_m=fsolve(lambda z:(chain(a,np.exp(np.clip(z,-60,30)))-T)[1:4]/(1+a.max()),z0,full_output=True,xtol=1e-13)
        if ok==1 and np.abs(info['fvec']).max()<1e-10:
            u=np.exp(z); q=chain(a[1:],u[1:]); K=q.sum(); r=(q*np.arange(4)).sum()/K
            out.append((np.sign(K),a[0]*a[1]>1,r,abs(K),*a)); break
out=np.array(out); print(len(out))
for sg in (1,-1):
    for S in (0,1):
        m=(out[:,0]==sg)&(out[:,1]==S); 
        if m.any(): print(sg,S,m.sum(),'r quantiles',np.quantile(out[m,2],[0,.01,.1,.5,.9,.99,1]))
E
python3 -I src/n6test.py; sed -n 1,20p runs/walk6_1.log | cut -c1-300; ls dl dl/note; grep -n "^#" dl/note/proof.md

description:
Test the second-order sign for six coordinates
````

### TOOL RESULT  2026-12-29T18:30:29

````
5912
1 0 2978 r quantiles [-1.64446795e+03 -1.27441120e+02 -1.66401295e+01 -1.32869832e+00
  3.60084670e-01  8.08067331e-01  9.76905823e-01]
1 1 2934 r quantiles [2.07596211e+00 2.18454264e+00 2.62689789e+00 4.38961375e+00
 2.01571479e+01 1.48547975e+02 2.71344660e+03]
starts ok 1756 of 2000
initial signed det: min 0.00010666641840724503 neg 0 of 100
good negative visits 0
S (np.int64(0), np.int64(0)) walkers 13 min g 2.474e-04
   log a [-1.6892, 1.0085, -0.3847, 0.483, 1.8883, -1.3059]
   log u [1.4598, -5.8466, 1.4593, -5.9371, 2.2505]
S (np.int64(0), np.int64(1)) walkers 35 min g 1.232e-05
   log a [-1.0054, 0.4785, -0.5629, 1.2419, 1.1668, -1.3188]
   log u [1.2477, -5.9508, 1.9075, -5.7402, 1.6613]
S (np.int64(1), np.int64(0)) walkers 30 min g 1.437e-05
   log a [-1.0651, 1.534, -0.5492, -0.0812, 1.6229, -1.4614]
   log u [2.011, -5.9794, 1.071, -5.9993, 1.9997]
S (np.int64(1), np.int64(1)) walkers 22 min g 1.946e-04
   log a [-0.7113, 1.3671, -0.882, 0.8325, 1.1593, -1.7656]
   log u [1.9614, -5.96, 1.5192, -5.9732, 1.5695]
dl:
code
note
prior

dl/note:
README.md
audit.md
proof.md
roots.json
1:# Critical couplings in a gyroscopic chain
7:## 1. Unstable modes in a line
32:# 2. Which critical chains are tunable?
54:# 3. Results and proof plan
65:## Why the particular signs?
73:# 4. Degree conventions and compactness
87:# 5. A solvable family
115:## Reconstruction
124:## Orientation of the reconstruction
150:# 6. Crossing one wall
162:## The side face
179:## Sign of the multiplication map
194:## Boundary orientation
204:## The signed shuffle
208:# 7. From degrees to descents
223:# 8. Stability and the small cases
231:## The question for four coordinates
241:# 9. A five-profile example
258:## How to certify five distinct profiles
274:# 10. Context and limitations
````

### TOOL CALL Bash  2026-12-29T18:30:40

````
command:
cd /WORK/PC-9014026; sed -n 34,72p dl/note/proof.md; sed -n 87,150p dl/note/proof.md; sed -n 223,257p dl/note/proof.md

description:
Read note sections 2, 3, 5 and 8
````

### TOOL RESULT  2026-12-29T18:30:40

````
The lower bound (2) forces all squared frequencies to approach one whenever a sequence of stable chains approaches the bound. Indeed the roots then stay in a compact subset of $(0,\infty)$ and equality of the arithmetic and geometric means forces every limit to have all coordinates one.

Call $u$ **critical** if $u\ge0$ and $p_n=(t-1)^n$. A real critical chain need not be stable. In fact, when every link is nonzero, solving the tridiagonal kernel equation at $t=1$ determines the vector from the first entry. Hence the repeated phase space eigenvalue $i$ has eigenspace dimension one. Throughout this note stability is a property of the nearby designs, with simple imaginary exponents.

Define
$$
 F_a(u)=([t]p_n,[t^2]p_n,\ldots,[t^{n-1}]p_n),\quad
 s_j=\log\prod_{l=1}^j a_l,\quad S=\{1\le i<m:s_{2i}>0\}.
$$
Let $A_m(S)$ count permutations $\sigma$ of $1,\ldots,m$ whose descent set $\{i:\sigma_i>\sigma_{i+1}\}$ is **exactly** $S$. Impose
$$
 s_{2i}\ne0\qquad(1\le i<m).\tag{3}
$$

**Open question.** For every $m$ and every ordered $a$ satisfying (3), does the critical equation have exactly $A_m(S)$ solutions $u>0$, all with $\det D F_a(u)\ne0$?

A positive answer would enumerate the possible minimum-cost limiting configurations and make each locally tunable by the inverse function theorem. A neighborhood in coefficient space permits prescribing any sufficiently close distinct positive squared frequencies of product one. An arbitrarily small Jacobian determinant in a numerical search does not imply singularity.

\newpage

# 3. Results and proof plan

**Theorem.** For every $a$ satisfying (3), all critical solutions are strictly positive. The Brouwer degree of $F_a$ at the coefficient vector $y_*$ of $(t-1)^n$, over a sufficiently large positive box, is
$$
 D_m(S)=(-1)^{1+|S|}A_m(S).
 \tag{4}
$$
Consequently at least one critical solution exists. Every sufficiently close monic target with constant term one is realized. For every sufficiently close **regular** target there are at least $A_m(S)$ solutions. If all critical solutions are regular then the same lower count holds for them, and equality in the count is equivalent to a common Jacobian sign. The question has a positive answer for $m=1,2$ and for the special family on page 5.

**Corollary.** For every ordered $a$, including those violating (3), the infimum of $\sum u_i$ under bounded evolution is $\sum a_i+n$. Even requiring all links positive and all squared frequencies distinct gives the same infimum.

## Why the particular signs?

In the smallest case $n=2$, the critical link has $u_1=a_1+a_2+2$ and $F_a$ has derivative $-1$. In longer chains a zero link separates the chain into two independent subsystems. Such a splitting at the critical target is possible only when the log product of the prefix vanishes and its size is even. This identifies the possible changes in the degree. Crossing one such wall will produce the same recursion that counts permutations with a single comparison left unspecified.

We first pin down the orientation in a region with every even prefix product below one. We then calculate the change across a wall, including all ways of distributing a nearby collection of distinct squared frequencies between the two subchains. A cancellation leaves a binomial coefficient of half the length. The last pages describe exact checks and limitations.

\newpage

# 5. A solvable family

Take $b>1$, $a_1=b^{1-n}$ and $a_j=b$ for $j>1$. Then $S$ is empty. Put $\rho=1/b$, $\delta=1-\rho^n$, $v_i=u_i/b$ and
$$
 z=t/b=\tau^2,\qquad x=\tau+1/\tau .
$$
Let $P$ be the characteristic polynomial of the zero-diagonal symmetric tridiagonal matrix with off-diagonals $\sqrt{v_i}$, and $R$ that of its principal submatrix obtained by removing the first vertex. For $\tau\ne0$, the determinant recursion or expansion at the first site gives
$$
 b^{-n}p_n(t)=\tau^n P(x)-\delta\tau^{n-1}R(x).
$$
The only change from all equal diagonal entries after scaling is $-\delta$ at the first site. Thus
[... 5824 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:32:05

````
command:
cd /WORK/PC-9014026; cat > notes.md <<'E'
# notes (2026-12-29 18:45 UTC)
## Theorem A (all m>=4 fail) - proof found
Blocks L=(beta,..,beta,beta^{1-k}) beta<1, last entry *P ; R=(c^{1-l},c,..,c) c>1, first entry /P. k=2i,l=n-k. S empty for P<1.
Block lemma: tau param x=tau+1/tau, q_{k-1}=(Q(tau)^k-Q(1/tau)^k)/(delta(tau-1/tau)), positive at t=1; regular since affine map injective + recurrence invertible.
Blow-up t=1+delta w, u_k=delta^n, f_L=delta^k g, f_R=delta^l h: gh=w^n+(1+delta w)L'R'(1+delta w). delta=0: gh=w^n+kappa, kappa>0. IFT per
conjugation closed k-subset B. P=1+s_B delta+..  s_B<0 => branch for all P in (1-eps,1). Count >= N(m,i)=#i-subsets of cos((2j-1)pi/2m) with negative sum; N(m,1)=floor(m/2).
Nonsingular: kernel -> (g',h')deltadot, Pdot=0 -> deltadot=0.
## m=3 idea: det DF = -(P2-1)(P4-1)*(positive) on critical manifold M? r=(log R')'(1) never in [1,2] for 4-chains (src/n6test.py)
E
cat > src/m6.py <<'E'
# param of critical manifold by p_{n-1}: peel off; exact fractions
import sys,random
from fractions import Fraction as Fr
from math import comb
def peel(q,n):
    # q = p_{n-1} ascending monic coefficients; returns a,u with p_n=(t-1)^n or None
    P=[Fr(comb(n,k)*(-1)**(n-k)) for k in range(n+1)]; a=[];u=[]
    while len(P)>1:
        if len(q)==1: a.append(P[0]);break
        if q[0]==0:return None
        an=P[0]/q[0]; j=len(P)-1
        r=[(P[k]-(q[k-1] if k>0 else 0)-(an*q[k] if k<len(q) else 0)) for k in range(j+1)]
        # r=-t u p_{j-2}: r[0]=0,r[j]=0
        un=-r[j-1]
        if un==0:return None
        a.append(an);u.append(un);P,q=q,[-x/un for x in r[1:j]]
    return a[::-1],u[::-1]
def chain(a,u):
    p0=[Fr(1)];p1=[a[0],Fr(1)]
    for j in range(1,len(a)):
        r=[Fr(0)]*(j+2)
        for k,x in enumerate(p1): r[k+1]+=x; r[k]+=a[j]*x
        for k,x in enumerate(p0): r[k+1]-=u[j-1]*x
        p0,p1=p1,r
    return p1
def mul(p,q):
    r=[Fr(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): r[i+j]+=x*y
    return r
def det(M):
    M=[r[:] for r in M]; d=Fr(1); N=len(M)
    for i in range(N):
        p=next((r for r in range(i,N) if M[r][i]!=0),None)
        if p is None: return Fr(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,N):
            f=M[r][i]/M[i][i]; M[r]=[x-f*y for x,y in zip(M[r],M[i])]
    return d
def sub(a,u,i,j): # chain on coords i..j-1
    return [Fr(1)] if i>=j else chain(a[i:j],u[i:j-1])
def detDF(a,u):
    n=len(a); M=[[-x for x in mul(sub(a,u,0,i),sub(a,u,i+2,n))] for i in range(n-1)]
    return det([[M[i][k] for i in range(n-1)] for k in range(n-1)])
E
cat > src/m6a.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from m6 import *
import sympy as sp
n=int(sys.argv[2]); random.seed(3); y=sp.symbols('y')
# slice: q coefficients linear in y ; factor det numerator
q0=[Fr(random.randint(-5,9),random.randint(1,3)) for _ in range(n-1)]; q1=[random.randint(-3,3) for _ in range(n-1)]
import itertools
def S(v): return sp.Rational(v.numerator,v.denominator)
# symbolic peel over Q(y)
P=[sp.Integer(comb(n,k)*(-1)**(n-k)) for k in range(n+1)]; q=[S(c)+d*y for c,d in zip(q0,q1)]+[sp.Integer(1)]
a=[];u=[]
while len(P)>1:
    if len(q)==1: a.append(P[0]);break
    an=sp.cancel(P[0]/q[0]); j=len(P)-1
    r=[sp.cancel(P[k]-(q[k-1] if k>0 else 0)-(an*q[k] if k<len(q) else 0)) for k in range(j+1)]
    un=-r[j-1]; a.append(an);u.append(un);P,q=q,[sp.cancel(-x/un) for x in r[1:j]]
a=a[::-1];u=u[::-1]
def ch(i,j):
    if i>=j:return [sp.Integer(1)]
    p0=[sp.Integer(1)];p1=[a[i],sp.Integer(1)]
    for l in range(i+1,j):
        r=[0]*(len(p1)+1)
        for k,x in enumerate(p1): r[k+1]+=x; r[k]+=a[l]*x
        for k,x in enumerate(p0): r[k+1]-=u[l-1]*x
        p0,p1=p1,[sp.cancel(x) for x in r]
    return p1
M=[]
for i in range(n-1):
    A,B=ch(0,i),ch(i+2,n); r=[0]*(n-1)
    for s,x in enumerate(A):
        for t,z in enumerate(B): r[s+t]+=x*z
    M.append([-sp.cancel(x) for x in r])
D=sp.factor(sp.Matrix(M).T.det(method='berkowitz')) if n<6 else sp.factor(sp.cancel(sp.Matrix(M).T.det(method='domain-ge') if False else sp.Matrix(M).T.det(method='berkowitz')))
def sh(e): 
    c,f=sp.factor_list(sp.fraction(sp.together(e))[0]); c2,g=sp.factor_list(sp.fraction(sp.together(e))[1])
    return [(sp.degree(x,y),k,hash(sp.Poly(x,y).monic())%9973) for x,k in f],[(sp.degree(x,y),k,hash(sp.Poly(x,y).monic())%9973) for x,k in g]
print('det',sh(D))
pr=sp.Integer(1)
for i,x in enumerate(a):
    pr=sp.cancel(pr*x); print('a',i+1,sh(x),' prefix-1',sh(pr-1) if sp.cancel(pr-1)!=0 else 0)
for i,x in enumerate(u): print('u',i+1,sh(x))
E
timeout 300 python3 -I src/m6a.py $PWD/src 4; timeout 900 python3 -I src/m6a.py $PWD/src 6

description:
Factor the Jacobian determinant on a slice of the critical manifold

timeout:
600000
````

### TOOL RESULT  2026-12-29T18:42:05

````
det ([(1, 1, 2302), (4, 1, 5190)], [(1, 1, 1219), (1, 1, 6742), (3, 1, 4541)])
a 1 ([(3, 1, 397)], [(3, 1, 4541)])  prefix-1 ([(3, 1, 3259)], [(3, 1, 4541)])
a 2 ([(1, 1, 6742), (3, 1, 4541)], [(1, 1, 1219), (3, 1, 397)])  prefix-1 ([(1, 1, 2302)], [(1, 1, 1219)])
a 3 ([(1, 1, 1219)], [(1, 1, 6742)])  prefix-1 ([], [])
a 4 ([], [])  prefix-1 0
u 1 ([(1, 1, 6742), (1, 4, 8759)], [(3, 1, 4541), (3, 1, 397)])
u 2 ([(3, 1, 4541)], [(1, 1, 1219), (1, 1, 6742)])
u 3 ([(1, 1, 1219)], [])
Command did not complete within its 600s timeout and was moved to the background (ID: bvnzmll0m). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9014026; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2026-12-29T18:42:11

The n=4 slice confirms it: (P₂−1) is a factor of det DF. For n=6 the symbolic route was too slow, so I'll stop that run and use modular interpolation, which should take seconds.

### TOOL CALL Bash  2026-12-29T18:42:26

````
command:
cd /WORK/PC-9014026; for p in $(pgrep -u $USER -f "src/m6a.py $PWD/src 6"); do echo $p; kill $p; done
cat > src/m6b.py <<'E'
# slice of M over GF(p): rational reconstruction of det DF, a_i, u_i, prefix-1 ; factor degrees and matching
import sys,random
from math import comb
from sympy import GF, Poly, symbols, factor_list
p=1000003; y=symbols('y'); n=int(sys.argv[1]); random.seed(int(sys.argv[2])); inv=lambda x: pow(x,p-2,p)
q0=[random.randrange(p) for _ in range(n-1)]; q1=[random.randrange(p) for _ in range(n-1)]
def peel(q):
    P=[comb(n,k)*(-1)**(n-k)%p for k in range(n+1)]; a=[];u=[]
    while len(P)>1:
        if len(q)==1: a.append(P[0]);break
        an=P[0]*inv(q[0])%p; j=len(P)-1
        r=[(P[k]-(q[k-1] if k else 0)-(an*q[k] if k<len(q) else 0))%p for k in range(j+1)]
        un=-r[j-1]%p; iv=inv(un); a.append(an);u.append(un);P,q=q,[-x*iv%p for x in r[1:j]]
    return a[::-1],u[::-1]
def ch(a,u):
    if not a:return [1]
    p0=[1];p1=[a[0],1]
    for j in range(1,len(a)):
        r=[0]*(j+2)
        for k,x in enumerate(p1): r[k+1]+=x; r[k]+=a[j]*x
        for k,x in enumerate(p0): r[k+1]-=u[j-1]*x
        p0,p1=p1,[x%p for x in r]
    return p1
def det(M):
    d=1;N=len(M)
    for i in range(N):
        s=next((r for r in range(i,N) if M[r][i]%p),None)
        if s is None:return 0
        if s!=i:M[i],M[s]=M[s],M[i];d=-d
        d=d*M[i][i]%p;iv=inv(M[i][i])
        for r in range(i+1,N):
            f=M[r][i]*iv%p
            if f:M[r]=[(x-f*z)%p for x,z in zip(M[r],M[i])]
    return d%p
def ev(t):
    a,u=peel([(c+d*t)%p for c,d in zip(q0,q1)]+[1]); M=[]
    for i in range(n-1):
        A=ch(a[:i],u[:max(i-1,0)]);B=ch(a[i+2:],u[i+2:]); r=[0]*(n-1)
        for s,x in enumerate(A):
            for k,z in enumerate(B): r[s+k]=(r[s+k]-x*z)%p
        M.append(r)
    o={'det':det(M)}; pr=1
    for i,x in enumerate(a):
        o['a%d'%(i+1)]=x; pr=pr*x%p
        if i<n-1:o['P%d-1'%(i+1)]=(pr-1)%p
    for i,x in enumerate(u):o['u%d'%(i+1)]=x
    return o
N=int(sys.argv[3]); xs=random.sample(range(p),N); E=[ev(x) for x in xs]
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,z in enumerate(b): r[i+j]=(r[i+j]+x*z)%p
    return r
def trim(a):
    while a and a[-1]==0:a.pop()
    return a
def rr(vals): # rational reconstruction by EEA, minimal total degree at largest quotient
    m=[1]; f=[0]
    for x,v in zip(xs,vals): # newton interpolation
        fe=0;me=0
        for c in reversed(f):fe=(fe*x+c)%p
        for c in reversed(m):me=(me*x+c)%p
        k=(v-fe)*inv(me)%p; f=[((f[i] if i<len(f) else 0)+k*c)%p for i,c in enumerate(m)]; m=pmul(m,[-x%p,1])
    A,B=m,trim(f); s0,s1=[0],[1]; best=(9**9,None)
    if not B:return [0],[1]
    while B:
        cost=len(B)+len(s1)
        if cost<best[0]:best=(cost,(B[:],s1[:]))
        Q=[0]*(len(A)-len(B)+1);R=A[:];iv=inv(B[-1])
        for k in range(len(Q)-1,-1,-1):
            c=R[k+len(B)-1]*iv%p;Q[k]=c
            for j,z in enumerate(B):R[k+j]=(R[k+j]-c*z)%p
        R=trim(R); t=pmul(Q,s1); L=max(len(t),len(s0)); s2=trim([((s0[i] if i<len(s0) else 0)-(t[i] if i<len(t) else 0))%p for i in range(L)])
        A,B,s0,s1=B,R,s1,s2
    return best[1]
names={}
def fac(c):
    if len(c)<2:return []
    o=[]
    for f,k in Poly(c[::-1],y,modulus=p).factor_list()[1]:
        key=tuple(int(z)%p for z in f.monic().all_coeffs()); names.setdefault(key,'%s%d'%('f',len(names))+'(%d)'%f.degree()); o.append(names[key]+('^%d'%k if k>1 else ''))
    return o
for k in ['P%d-1'%i for i in range(1,n)]+['a%d'%i for i in range(1,n+1)]+['u%d'%i for i in range(1,n)]+['det']:
    a,b=rr([e[k] for e in E]); print(k,len(a)+len(b)-2,'/',N,'num',*fac(a),' den',*fac(b))
E
sed -n 1,3p /dev/null; time timeout 100 python3 -I src/m6b.py 4 1 60; time timeout 100 python3 -I src/m6b.py 6 1 160

description:
Factor the determinant over a finite field on a random slice

timeout:
220000
````

### TOOL RESULT  2026-12-29T18:42:27

````
3937578
3937579
P1-1 6 / 60 num f0(3)  den f1(1) f2(1) f3(1)
P2-1 4 / 60 num f4(2)  den f5(2)
P3-1 1 / 60 num f6(1)  den
a1 6 / 60 num f7(1) f8(2)  den f1(1) f2(1) f3(1)
a2 10 / 60 num f1(1) f2(1) f3(1) f9(2)  den f7(1) f8(2) f5(2)
a3 5 / 60 num f10(1) f5(2)  den f9(2)
a4 1 / 60 num  den f10(1)
u1 12 / 60 num f11(1)^4 f9(2)  den f1(1) f7(1) f2(1) f3(1) f8(2)
u2 8 / 60 num f1(1) f2(1) f3(1) f10(1)  den f9(2) f5(2)
u3 3 / 60 num f5(2)  den f10(1)
det 16 / 60 num f12(1) f13(2) f4(2) f14(3)  den f1(1) f2(1) f3(1) f10(1) f9(2) f5(2)

real	0m0.263s
user	0m0.228s
sys	0m0.035s
P1-1 10 / 160 num f0(1) f1(4)  den f2(1) f3(1) f4(3)
P2-1 8 / 160 num f5(1) f6(1) f7(2)  den f8(1) f9(1) f10(2)
P3-1 6 / 160 num f11(3)  den f12(3)
P4-1 4 / 160 num f13(2)  den f14(2)
P5-1 1 / 160 num f15(1)  den
a1 10 / 160 num f16(5)  den f2(1) f3(1) f4(3)
a2 18 / 160 num f2(1) f3(1) f4(3) f17(4)  den f8(1) f9(1) f10(2) f16(5)
a3 14 / 160 num f8(1) f18(1) f9(1) f19(2) f10(2)  den f12(3) f17(4)
a4 10 / 160 num f20(1) f21(1) f12(3)  den f18(1) f14(2) f19(2)
a5 5 / 160 num f22(1) f14(2)  den f20(1) f21(1)
a6 1 / 160 num  den f22(1)
u1 20 / 160 num f23(1)^6 f17(4)  den f2(1) f3(1) f4(3) f16(5)
u2 16 / 160 num f2(1) f18(1) f3(1) f19(2) f4(3)  den f8(1) f9(1) f10(2) f17(4)
u3 12 / 160 num f8(1) f20(1) f21(1) f9(1) f10(2)  den f18(1) f19(2) f12(3)
u4 8 / 160 num f22(1) f12(3)  den f20(1) f21(1) f14(2)
u5 3 / 160 num f14(2)  den f22(1)
det 48 / 160 num f24(1) f25(6) f26(17)  den f8(1) f20(1) f2(1) f18(1) f3(1) f22(1) f21(1) f9(1) f14(2) f19(2) f10(2) f12(3) f4(3) f17(4)

real	0m0.418s
user	0m0.370s
sys	0m0.047s
````

### TOOL CALL Bash  2026-12-29T18:42:46

````
command:
cd /WORK/PC-9014026; cat walk_core.py | head -40; cat > src/wallpts.py <<'E'
# positive critical n-chains with prefix product P_{2i}=1: LM in log variables from random starts
import numpy as np, sys
from math import comb
from scipy.optimize import least_squares
n=int(sys.argv[1]); i=int(sys.argv[2]); T=int(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4]))
tgt=np.array([comb(n,k)*(-1.)**(n-k) for k in range(n+1)]); sc=np.abs(tgt)
def poly(a,u):
    p0=np.array([1.]);p1=np.array([a[0],1.])
    for j in range(1,n):
        q=np.zeros(j+2); q[1:]+=p1; q[:-1]+=a[j]*p1; q[1:1+len(p0)]-=u[j-1]*p0
        p0,p1=p1,q
    return p1
def f(z):
    z=np.clip(z,-40,40); a=np.exp(z[:n]);u=np.exp(z[n:]); r=((poly(a,u)-tgt)/sc)[:n]
    return np.append(r,z[:2*i].sum())
hits=[]
for t in range(T):
    s=rng.choice([.5,1,2]); z0=np.append(rng.normal(size=n)*s,rng.normal(size=n-1)*1.5+.5); z0[:n]-=z0[:n].mean()
    try: r=least_squares(f,z0,method='trf',xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=200)
    except Exception: continue
    if np.abs(r.fun).max()<1e-10: hits.append((r.x[n:].min(),r.x))
print('n',n,'i',i,'starts',T,'solutions',len(hits)); 
if hits:
    m=np.array([h[0] for h in hits]); print('min log u quantiles',np.round(np.quantile(m,[0,.1,.25,.5,.75,.9,1]),2))
    b=max(hits,key=lambda h:h[0])[1]; print('best log a',np.round(b[:n],3),'log u',np.round(b[n:],3))
E
export OMP_NUM_THREADS=1; for c in "4 1" "6 1" "6 2" "8 1" "8 2"; do timeout 100 python3 -I src/wallpts.py $c 250 1 > runs/wallpts_${c// /_}.log 2>&1 & done; wait; tail -n 4 runs/wallpts_*.log

description:
Search for positive critical chains on the wall

timeout:
120000
````

### TOOL RESULT  2026-12-29T18:43:20

````
# walk on the manifold of critical chains (a,u) with p_n=(t-1)^n, minimise signed normalised Jacobian
import numpy as np, sys
from math import comb
import sys
from math import comb
n=8;m=4
target=np.array([comb(n,k)*(-1)**(n-k) for k in range(n+1)],float)
def P(z):
    # z=(log a (n), log u (n-1)); returns coeffs (B,n+1) and derivative wrt z, forward mode
    B=z.shape[0]; N=2*n-1; a=np.exp(z[:,:n]); u=np.exp(z[:,n:])
    p0=np.zeros((B,n+1));p0[:,0]=1; d0=np.zeros((B,N,n+1))
    def sh(x): 
        y=np.zeros_like(x); y[...,1:]=x[...,:-1]; return y
    p1=sh(p0)+a[:,:1]*p0; d1=np.zeros((B,N,n+1)); d1[:,0,0]=a[:,0]
    for j in range(1,n):
        s0=sh(p0)
        p2=sh(p1)+a[:,j:j+1]*p1-u[:,j-1:j]*s0
        d2=sh(d1)+a[:,j,None,None]*d1-u[:,j-1,None,None]*sh(d0)
        d2[:,j]+=a[:,j:j+1]*p1; d2[:,n+j-1]-=u[:,j-1:j]*s0
        p0,p1,d0,d1=p1,p2,d1,d2
    return p1,d1
def newton(z,it=8):
    for _ in range(it):
        p,d=P(z); r=(p-target)[:,:n]; J=np.swapaxes(d[:,:,:n],1,2)
        dz=-np.einsum('bij,bj->bi',np.linalg.pinv(J),r)
        nr=np.linalg.norm(dz,axis=1,keepdims=True); z=z+dz*np.minimum(1,1.0/np.maximum(nr,1e-300))
    p,d=P(z); r=np.abs((p-target)[:,:n]).max(1); return z,r,d
def stat(z,d):
    J=d[:,n:,1:n]                       # d coeffs 1..n-1 / d log u
    Jn=J/np.linalg.norm(J,axis=2,keepdims=True)
    A=np.cumsum(z[:,:n],1)[:,1:n-1:2]   # log prefix products
    k=(A>0).sum(1); s=(-1.0)**(1+k)
    return s*np.linalg.det(Jn),A
[1]   Done                    timeout 100 python3 -I src/wallpts.py $c 250 1 > runs/wallpts_${c// /_}.log 2>&1
[2]   Done                    timeout 100 python3 -I src/wallpts.py $c 250 1 > runs/wallpts_${c// /_}.log 2>&1
[3]   Done                    timeout 100 python3 -I src/wallpts.py $c 250 1 > runs/wallpts_${c// /_}.log 2>&1
[4]-  Done                    timeout 100 python3 -I src/wallpts.py $c 250 1 > runs/wallpts_${c// /_}.log 2>&1
[5]+  Done                    timeout 100 python3 -I src/wallpts.py $c 250 1 > runs/wallpts_${c// /_}.log 2>&1
==> runs/wallpts_4_1.log <==
n 4 i 1 starts 250 solutions 0

==> runs/wallpts_6_1.log <==
n 6 i 1 starts 250 solutions 1
min log u quantiles [-24.93 -24.93 -24.93 -24.93 -24.93 -24.93 -24.93]
best log a [ 0.173 -0.173 -0.115 -0.492 -0.336  0.942] log u [  1.394 -24.927   1.067  -5.272   1.77 ]

==> runs/wallpts_6_2.log <==
n 6 i 2 starts 250 solutions 2
min log u quantiles [-22.58 -22.52 -22.42 -22.25 -22.09 -21.99 -21.92]
best log a [-0.032 -1.292  0.564  0.76   2.474 -2.474] log u [  0.701  -2.019   1.945 -21.92    2.636]

==> runs/wallpts_8_1.log <==
n 8 i 1 starts 250 solutions 73
min log u quantiles [-4.82 -4.3  -3.95 -3.5  -3.17 -2.66 -1.07]
best log a [-3.948  3.948  2.649  0.524 -1.892  1.388  0.698 -3.367] log u [ 3.969 -0.471  3.062 -1.073  1.337 -0.922  0.897]

==> runs/wallpts_8_2.log <==
n 8 i 2 starts 250 solutions 3
min log u quantiles [-25.81 -21.7  -15.52  -5.24  -5.16  -5.11  -5.08]
best log a [-0.492  2.042 -1.161 -0.389  1.156 -0.007  0.509 -1.657] log u [ 2.456 -1.045  0.562 -5.078  1.907 -2.045  0.992]
````

### TOOL CALL Bash  2026-12-29T18:43:49

````
command:
cd /WORK/PC-9014026; cat >> notes.md <<'E'
## m=3 evidence (19:0x UTC)
det DF on M (param by p_{n-1}): n=4 numerator divisible by P2-1; n=6 numerator NOT divisible by P2-1 (src/m6b.py). So m=3 claim needs: no positive critical 6-chain with P2=1 or P4=1.
src/wallpts.py LM search: n=4,6 none (only links ->0), n=8 many (73/250). => conjecture: claim true for m<=3, false for all m>=4. M+ (n=6) should be 6 cells.
E
date -u
for s in 1 2 3 4 5; do python3 -I src/m6b.py 4 $s 60 | tail -1; done; for s in 2 3 4 5 6 7; do python3 -I src/m6b.py 6 $s 130 | tail -1 | cut -c1-120; done
cat > src/singpts.py <<'E'
import numpy as np, sys
from math import comb
from scipy.optimize import least_squares
n=int(sys.argv[1]); T=int(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3]))
tgt=np.array([comb(n,k)*(-1.)**(n-k) for k in range(n+1)]); sc=np.abs(tgt)
def ch(a,u):
    if len(a)==0:return np.array([1.])
    p0=np.array([1.]);p1=np.array([a[0],1.])
    for j in range(1,len(a)):
        q=np.zeros(j+2); q[1:]+=p1; q[:-1]+=a[j]*p1; q[1:1+len(p0)]-=u[j-1]*p0
        p0,p1=p1,q
    return p1
def f(z):
    a=np.exp(np.clip(z[:n],-30,30));u=np.exp(np.clip(z[n:2*n-1],-30,30));c=z[2*n-1:]
    r=((ch(a,u)-tgt)/sc)[:n]; v=np.zeros(n-1)
    for i in range(n-1): 
        w=np.convolve(ch(a[:i],u[:max(i-1,0)]),ch(a[i+2:],u[i+2:])); v+=c[i]*w/np.abs(w).max()
    return np.concatenate([r,v,[c@c-1]])
hits=[]
for t in range(T):
    s=rng.choice([.5,1,2]); z0=np.concatenate([rng.normal(size=n)*s,rng.normal(size=n-1)*1.5+.5,rng.normal(size=n-1)/np.sqrt(n-1)]); z0[:n]-=z0[:n].mean()
    try: r=least_squares(f,z0,xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=150)
    except Exception: continue
    if np.abs(r.fun).max()<1e-10: hits.append((r.x[n:2*n-1].min(),r.x))
print('n',n,'starts',T,'singular critical chains',len(hits))
if hits:
    print('min log u quantiles',np.round(np.quantile([h[0] for h in hits],[0,.1,.5,.9,1]),2)); b=max(hits,key=lambda h:h[0])[1]; print('best log a',np.round(b[:n],3),'log u',np.round(b[n:2*n-1],3))
E
for c in "4 200 1" "6 200 1" "6 200 2" "6 200 3" "6 200 4" "8 100 1" "8 100 2"; do timeout 110 python3 -I src/singpts.py $c > "runs/sing_${c// /_}.log" 2>&1 & done; wait; tail -n 3 runs/sing_*.log; date -u

description:
Search for singular critical chains and check factorisation patterns

timeout:
130000
````

### TOOL RESULT  2026-12-29T18:44:54

````
Tue Dec 29 18:43:49 UTC 2026
det 16 / 60 num f12(1) f13(2) f4(2) f14(3)  den f1(1) f2(1) f3(1) f10(1) f9(2) f5(2)
det 16 / 60 num f3(1) f13(1) f4(1) f14(1) f15(4)  den f5(1) f6(1) f11(1) f10(2) f2(3)
det 16 / 60 num f10(2) f2(2) f11(4)  den f8(1) f6(1) f7(1) f3(2) f1(3)
det 16 / 60 num f3(1) f4(1) f12(2) f13(2) f14(2)  den f1(1) f10(1) f9(2) f2(2) f5(2)
det 16 / 60 num f14(1) f3(1) f4(1) f15(1) f16(2) f17(2)  den f5(1) f10(1) f6(1) f11(1) f12(1) f2(3)
det 48 / 130 num f29(1) f30(2) f31(21)  den f25(1) f12(1) f21(1) f26(1) f15(1) f22(1) f2(1) f16(1) f8(1) f9(1) f27(1) f1
det 48 / 130 num f24(10) f25(14)  den f22(1) f17(1) f11(1) f20(1) f21(1) f14(2) f7(2) f12(2) f8(2) f19(3) f18(3) f4(5)
det 48 / 130 num f26(1) f27(1) f28(2) f29(10) f30(10)  den f7(1) f3(1) f20(1) f24(1) f8(1) f21(1) f9(1) f10(1) f22(1) f1
det 48 / 130 num f32(1) f33(11) f34(12)  den f26(1) f13(1) f28(1) f30(1) f16(1) f17(1) f3(1) f4(1) f23(1) f24(1) f29(1) 
det 48 / 130 num f26(1) f27(23)  den f16(1) f17(1) f24(1) f18(1) f22(1) f19(1) f20(1) f12(1) f2(1) f13(1) f23(1) f21(2) 
det 48 / 130 num f24(1) f25(2) f26(2) f27(3) f28(16)  den f11(1) f18(1) f4(1) f12(1) f19(1) f22(1) f20(1) f16(2) f21(2) 
[1]   Done                    timeout 110 python3 -I src/singpts.py $c > "runs/sing_${c// /_}.log" 2>&1
[2]   Done                    timeout 110 python3 -I src/singpts.py $c > "runs/sing_${c// /_}.log" 2>&1
[4]   Done                    timeout 110 python3 -I src/singpts.py $c > "runs/sing_${c// /_}.log" 2>&1
[5]   Done                    timeout 110 python3 -I src/singpts.py $c > "runs/sing_${c// /_}.log" 2>&1
[3]   Done                    timeout 110 python3 -I src/singpts.py $c > "runs/sing_${c// /_}.log" 2>&1
[6]-  Done                    timeout 110 python3 -I src/singpts.py $c > "runs/sing_${c// /_}.log" 2>&1
[7]+  Done                    timeout 110 python3 -I src/singpts.py $c > "runs/sing_${c// /_}.log" 2>&1
==> runs/sing_4_200_1.log <==
n 4 starts 200 singular critical chains 0

==> runs/sing_6_200_1.log <==
n 6 starts 200 singular critical chains 0

==> runs/sing_6_200_2.log <==
n 6 starts 200 singular critical chains 0

==> runs/sing_6_200_3.log <==
n 6 starts 200 singular critical chains 0

==> runs/sing_6_200_4.log <==
n 6 starts 200 singular critical chains 0

==> runs/sing_8_100_1.log <==
n 8 starts 100 singular critical chains 2
min log u quantiles [-5.53 -5.27 -4.21 -3.15 -2.89]
best log a [ 0.126  0.46  -2.564 -2.023  1.155  2.431  0.058  0.357] log u [ 1.321 -1.405 -1.65   0.902  2.832 -2.888  1.452]

==> runs/sing_8_100_2.log <==
n 8 starts 100 singular critical chains 0
Tue Dec 29 18:44:54 UTC 2026
````

### TOOL CALL Bash  2026-12-29T18:46:53

````
command:
cd /WORK/PC-9014026; cat >> notes.md <<'E'
## Lemma (kappa>0 for ANY critical positive blocks)
H(w)=w^2 I + A - w K, K=iG hermitian, det H = p_n(w^2). Critical => det>0 on [0,1) and H(0)=A>0 => H>0 for |w|<1; w->inf also => H>0 for |w|>1; H(1)>=0.
Kernel at 1 is 1-dim with no zero entries (tridiagonal), so all proper contiguous minors p_j(t),r_j(t) >0 for all t>0. So splitting theorem holds for all regular blocks.
n=4 wall emptiness: P2=1 => u1*u3=(c+2)^2 but u1,u3<c+2 (c=a1+1/a1).
Identity n=6: r_3(-a1) a1 u1=(1+a1)^6.
Compact n=6 system: (t-1)^6 = B C - t v p q, p=t^2+al t+P, q=t^2+ga t+Q, B,C cubics const P a3, Q a4; a1=(P+al a3-b1)/(al+a3-b2).
## Claims planned: 1 n=8 cert 3 profiles; 2 singular admissible chain n=8 via rational segment in p_{n-1}-space; 3 all m>=4; 4 exponential; 5 cert n=10 / n=12; 6 m=3 if proved
E
cat > src/seg.py <<'E'
# find two rational points q0,q1 of M+ (n=8), same chamber S, opposite det sign, straight segment stays in M+ and off the walls
import sys; sys.path.insert(0,sys.argv[1]); from m6 import *
import numpy as np, time
n=8; rng=random.Random(int(sys.argv[2])); t0=time.time()
def info(q):
    r=peel(list(q)+[Fr(1)],n)
    if r is None:return None
    a,u=r
    if min(a)<=0 or min(u)<=0:return None
    P=Fr(1);S=[]
    for i,x in enumerate(a[:-1]):
        P*=x
        if i%2==1:
            if P==1:return None
            S.append(P>1)
    return a,u,tuple(S)
def flt(q):  # quick float version
    return info(q)
# start points: critical chains of the main example (floats -> rational q)
U=[(9.49785505275291,0.631240638532688,1.810366038996248,3.119397418725087e-6,6.505423276970084,0.3961981736430391,1.158913699707612),
(9.843441881867156,0.546741514060229,1.771843335219292,0.01563167861669626,6.2647158057045,0.358257692860379,1.199368091671747),
(10.16903029,0.4363404266,1.741663868,0.08073915624,6.030785451,0.3006195082,1.240821294)]
a=[Fr(x) for x in '2,4,1/4,1,2,2,1/4,1/2'.split(',')]
Q=[chain(a[:7],[Fr(x) for x in u[:6]])[:7] for u in U]
for k in range(3):
    for D in (10**3,10**4,10**5,10**6,10**8):
        q=[Fr(round(x*D),D) for x in Q[k]]; r=info(q)
        if r: print(k,D,r[2],'det',float(detDF(r[0],r[1])),[str(x) for x in q]); break
    else: print(k,'none')
def seg(q0,q1,N=200):
    s=set();sg=[]
    for j in range(N+1):
        y=Fr(j,N); r=info([(1-y)*c+y*d for c,d in zip(q0,q1)])
        if r is None:return j,None,None
        s.add(r[2]); sg.append(detDF(r[0],r[1])>0)
    return N,s,sg.count(True)
qq=[[Fr(round(x*10**8),10**8) for x in z] for z in Q]
print('seg 1-2',seg(qq[1],qq[2]))
E
python3 -I src/seg.py $PWD/src 1

description:
Test a rational segment joining opposite-sign critical chains

timeout:
60000
````

### TOOL RESULT  2026-12-29T18:46:54

````
0 1000000 (True, True, True) det 6.423545187561785 ['2', '-1457381/1000000', '-351861/25000', '18165241/500000', '-7955273/200000', '23332289/1000000', '-3670543/500000']
1 1000 (True, True, True) det 899.2546946513032 ['2', '-81/100', '-6581/500', '17553/500', '-38999/1000', '2878/125', '-7301/1000']
2 1000 (True, True, True) det -2861.3446322657187 ['2', '-147/1000', '-316/25', '273/8', '-4768/125', '4537/200', '-7259/1000']
seg 1-2 (200, {(True, True, True)}, 72)
````

### TOOL CALL Bash  2026-12-29T18:47:08

````
command:
cd /WORK/PC-9014026; cat > src/branch.py <<'E'
# near-wall branches: solve blow-up system by continuation in delta for blocks L (beta<1), R (c>1); report profiles at a common rational P
import sys, itertools, mpmath as mp, json
mp.mp.dps=60
n,i=int(sys.argv[1]),int(sys.argv[2]); eps=mp.mpf(sys.argv[3]); b=mp.mpf(2); k=2*i; l=n-k; m=n//2
def orders(P): return [1/b]*(k-1)+[b**(k-1)*P]+[b**(1-l)/P]+[b]*(l-1)
def poly(a,u):
    p0=[mp.mpf(1)];p1=[a[0],mp.mpf(1)]
    for j in range(1,len(a)):
        r=[mp.mpf(0)]*(j+2)
        for q,x in enumerate(p1): r[q+1]+=x; r[q]+=a[j]*x
        for q,x in enumerate(p0): r[q+1]-=u[j-1]*x
        p0,p1=p1,r
    return p1
def newton(a,u,tgt,it=60,tol=mp.mpf(10)**-50):
    N=len(u); u=list(u)
    for _ in range(it):
        base=poly(a,u); F=mp.matrix([base[q]-tgt[q] for q in range(1,N+1)])
        J=mp.matrix(N,N)
        for c in range(N):
            v=u[:]; v[c]+=1; pv=poly(a,v)
            for q in range(1,N+1): J[q-1,c]=(pv[q]-base[q])*u[c]   # log derivative
        d=mp.lu_solve(J,-F); s=max(abs(x) for x in d); f=min(mp.mpf(1),mp.mpf('0.5')/s) if s else 1
        u=[x*mp.exp(f*y) for x,y in zip(u,d)]
        if s<tol:return u
    return None
def binom(k): return [mp.binomial(k,q)*(-1)**(k-q) for q in range(k+1)]
def block(a):
    N=len(a)-1; import random; rg=random.Random(1)
    for _ in range(400):
        w=[rg.expovariate(1) for _ in range(N)]; s=sum(w); u0=[x/s*(sum(a)+len(a)) for x in w]
        try: u=newton(a,u0,binom(len(a)),80)
        except ZeroDivisionError: u=None
        if u and min(u)>0:return u
a=orders(mp.mpf(1)); uL=block(a[:k]); uR=block(a[k:]); print('blocks',[mp.nstr(x,8) for x in uL],[mp.nstr(x,8) for x in uR])
def ev(p,t): return sum(c*t**q for q,c in enumerate(p))
Lp=ev(poly(a[:k-1],uL[:-1]),1) ; Rp=ev(poly(a[k+1:],uR[1:]),1); kap=Lp*Rp; print('kappa',mp.nstr(kap,10))
rho=kap**(mp.mpf(1)/n); P=1-eps; aP=orders(P); prof=[]
for B in itertools.combinations(range(1,m+1),i):
    s=2*rho*sum(mp.cos((2*j-1)*mp.pi/n) for j in B)
    if s>-mp.mpf(10)**-20: continue
    d=mp.log(P)/s
    # start: solve blocks for f_L=prod(t-1-d w_j) at first order, then Newton on the full chain
    rt=lambda J:[1+d*rho*mp.expj(e*(2*j-1)*mp.pi/n) for j in J for e in (1,-1)]
    def mon(rs):
        p=[mp.mpc(1)]
        for r in rs:
            z=[mp.mpc(0)]*(len(p)+1)
            for q,c in enumerate(p): z[q+1]+=c; z[q]-=r*c
            p=z
        return [c.real for c in p]
    C=[j for j in range(1,m+1) if j not in B]
    u1=newton(aP[:k],uL,mon(rt(B)));u2=newton(aP[k:],uR,mon(rt(C)))
    u=newton(aP,u1+[d**n]+u2,binom(n),200) if u1 and u2 else None
    if u is None: print(B,'lost',mp.nstr(s,6));continue
    prof.append(u); print(B,'s',mp.nstr(s,6),'delta0',mp.nstr(d,5),'delta',mp.nstr(u[k-1]**(mp.mpf(1)/n),5),'g_k ok, min u',mp.nstr(min(u),5))
D=[max(abs(mp.log(x/y)) for x,y in zip(p,q)) for p,q in itertools.combinations(prof,2)]
print('n',n,'i',i,'P',mp.nstr(P,6),'found',len(prof),'min log-dist',mp.nstr(min(D),4) if D else None)
json.dump({'n':n,'i':i,'P':mp.nstr(P,15),'u':[[mp.nstr(x,50) for x in p] for p in prof]},open(sys.argv[4],'w'))
E
for c in "8 1 0.01" "8 2 0.01" "10 1 0.01" "10 2 0.01" "12 3 0.001" "12 3 0.01" "12 2 0.01"; do set -- $c; timeout 100 /usr/bin/env python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1 & done; wait; tail -n 11 runs/br_*.log | cut -c1-200

description:
Follow near-wall branches numerically for several sizes

timeout:
110000
````

### TOOL RESULT  2026-12-29T18:47:21

````
[1]   Done                    timeout 100 /usr/bin/env python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[2]   Done                    timeout 100 /usr/bin/env python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[4]   Exit 1                  timeout 100 /usr/bin/env python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[3]   Exit 1                  timeout 100 /usr/bin/env python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[5]   Done                    timeout 100 /usr/bin/env python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[6]-  Done                    timeout 100 /usr/bin/env python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[7]+  Exit 1                  timeout 100 /usr/bin/env python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
==> runs/br_10_1_0.01.log <==
    u=newton(aP,u1+[d**n]+u2,binom(n),200) if u1 and u2 else None
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9014026/src/branch.py", line 22, in newton
    d=mp.lu_solve(J,-F); s=max(abs(x) for x in d); f=min(mp.mpf(1),mp.mpf('0.5')/s) if s else 1
      ^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/matrices/linalg.py", line 217, in lu_solve
    A, p = ctx.LU_decomp(A)
           ^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/matrices/linalg.py", line 143, in LU_decomp
    raise ZeroDivisionError('matrix is numerically singular')
ZeroDivisionError: matrix is numerically singular

==> runs/br_10_2_0.01.log <==
    u=newton(aP,u1+[d**n]+u2,binom(n),200) if u1 and u2 else None
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9014026/src/branch.py", line 22, in newton
    d=mp.lu_solve(J,-F); s=max(abs(x) for x in d); f=min(mp.mpf(1),mp.mpf('0.5')/s) if s else 1
      ^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/matrices/linalg.py", line 217, in lu_solve
    A, p = ctx.LU_decomp(A)
           ^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/matrices/linalg.py", line 143, in LU_decomp
    raise ZeroDivisionError('matrix is numerically singular')
ZeroDivisionError: matrix is numerically singular

==> runs/br_12_2_0.01.log <==
    u=newton(aP,u1+[d**n]+u2,binom(n),200) if u1 and u2 else None
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9014026/src/branch.py", line 22, in newton
    d=mp.lu_solve(J,-F); s=max(abs(x) for x in d); f=min(mp.mpf(1),mp.mpf('0.5')/s) if s else 1
      ^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/matrices/linalg.py", line 217, in lu_solve
    A, p = ctx.LU_decomp(A)
           ^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/matrices/linalg.py", line 143, in LU_decomp
    raise ZeroDivisionError('matrix is numerically singular')
ZeroDivisionError: matrix is numerically singular

==> runs/br_12_3_0.001.log <==
kappa 4.184311224
(1, 4, 6) lost -0.583214
(1, 5, 6) lost -1.59337
(2, 4, 5) lost -0.583214
(2, 4, 6) lost -1.16643
(2, 5, 6) lost -2.17659
(3, 4, 5) lost -1.59337
(3, 4, 6) lost -2.17659
(3, 5, 6) lost -3.18674
(4, 5, 6) lost -4.35317
n 12 i 3 P 0.999 found 0 min log-dist None

==> runs/br_12_3_0.01.log <==
kappa 4.184311224
(1, 4, 6) lost -0.583214
(1, 5, 6) lost -1.59337
(2, 4, 5) lost -0.583214
(2, 4, 6) lost -1.16643
(2, 5, 6) lost -2.17659
(3, 4, 5) lost -1.59337
(3, 4, 6) lost -2.17659
(3, 5, 6) lost -3.18674
(4, 5, 6) lost -4.35317
n 12 i 3 P 0.99 found 0 min log-dist None

==> runs/br_8_1_0.01.log <==
blocks ['4.5'] ['2.3169643', '0.91659785', '5.2084987', '0.038168781', '7.5510204']
kappa 17.35714286
(3,) lost -1.09346
(4,) lost -2.63986
n 8 i 1 P 0.99 found 0 min log-dist None

==> runs/br_8_2_0.01.log <==
blocks ['1.73
[... 217 more characters cut ...]
````

## ASSISTANT  2026-12-29T18:47:27

The segment works with small rational points. The branch follower should solve the scaled (blow-up) system itself, not the raw stiff equations, so I'm rewriting it that way.

### TOOL CALL Bash  2026-12-29T18:47:38

````
command:
cd /WORK/PC-9014026; python3 - <<'E'
s=open('src/branch.py').read()
i0=s.index("    # start: solve blocks"); i1=s.index("D=[max(abs(mp.log")
new='''    rt=lambda J:[rho*mp.expj(e*(2*j-1)*mp.pi/n) for j in J for e in (1,-1)]
    def mon(rs):
        p=[mp.mpc(1)]
        for r in rs:
            z=[mp.mpc(0)]*(len(p)+1)
            for q,c in enumerate(p): z[q+1]+=c; z[q]-=r*c
            p=z
        return [c.real for c in p]
    C=[j for j in range(1,m+1) if j not in B]
    x=mon(rt(B))[:k]+mon(rt(C))[:l]+[d]; st={'L':uL,'R':uR}
    def shift(p): # coefficients of p(1+x) in x
        return [sum(p[q]*mp.binomial(q,r) for q in range(r,len(p))) for r in range(len(p))]
    def res(x,keep=False):
        g=x[:k]+[mp.mpf(1)];h=x[k:n]+[mp.mpf(1)];de=x[n]
        fs=lambda g,k:[g[j]*de**(k-j) for j in range(k+1)]
        un=lambda p:[sum(p[q]*mp.binomial(q,r)*(-1)**(q-r) for q in range(r,len(p))) for r in range(len(p))]
        fL,fR=un(fs(g,k)),un(fs(h,l)); PL,PR=fL[0],fR[0]
        aL=[1/b]*(k-1)+[b**(k-1)*PL]; aR=[b**(1-l)*PR]+[b]*(l-1)
        vL,vR=newton(aL,st['L'],fL),newton(aR,st['R'],fR)
        if keep: st['L'],st['R']=vL,vR
        T=[mp.mpf(0)]*(n)
        A,Bb=poly(aL[:-1],vL[:-1]),poly(aR[1:],vR[1:])
        for p,c in enumerate(A):
            for q,z in enumerate(Bb): T[p+q+1]+=c*z
        T=shift(T); E=[mp.mpf(0)]*(n+1)
        for p,c in enumerate(g):
            for q,z in enumerate(h): E[p+q]+=c*z
        return mp.matrix([E[j]-T[j]*de**j for j in range(n)]+[(PL-P)/de]),vL,vR
    ok=False
    for it in range(40):
        F,vL,vR=res(x,True); J=mp.matrix(n+1,n+1); hh=mp.mpf(10)**-25
        for c in range(n+1):
            y=x[:]; y[c]+=hh*(d if c==n else 1); G,_1,_2=res(y)
            for r in range(n+1): J[r,c]=(G[r]-F[r])/hh
        dx=mp.lu_solve(J,-F); 
        x=[z+w*(d if c==n else 1) for c,(z,w) in enumerate(zip(x,dx))]
        if max(abs(w) for w in dx)<mp.mpf(10)**-22: ok=True;break
        if x[n]<=0 or x[n]>40*d:break
    if not ok: print(B,'lost',mp.nstr(s,6));continue
    F,vL,vR=res(x); u=newton(aP,vL+[x[n]**n]+vR,binom(n),20)
    if u is None: print(B,'polish failed');continue
    prof.append(u); print(B,'s',mp.nstr(s,6),'delta0',mp.nstr(d,5),'delta',mp.nstr(x[n],5),'min u',mp.nstr(min(u),5),flush=True)
'''
open('src/branch.py','w').write(s[:i0]+new+s[i1:])
E
for c in "8 1 0.01" "8 1 0.1" "8 2 0.01" "10 1 0.01" "10 2 0.01" "10 1 0.05" "12 3 0.001" "12 3 0.0001" "12 1 0.01"; do set -- $c; timeout 170 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1 & done; wait; tail -qn 11 runs/br_*.log | cut -c1-160

description:
Solve the scaled near-wall system by Newton for several sizes

timeout:
180000
````

### TOOL RESULT  2026-12-29T18:49:39

````
[1]   Done                    timeout 170 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[2]   Done                    timeout 170 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[3]   Done                    timeout 170 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[4]   Done                    timeout 170 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[5]   Done                    timeout 170 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[7]   Done                    timeout 170 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[8]-  Done                    timeout 170 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[6]-  Done                    timeout 170 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[9]+  Done                    timeout 170 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
blocks ['4.5'] ['2.1019301', '1.4808528', '3.7527351', '0.20744276', '6.7324147', '0.010735461', '7.7217015']
kappa 38.59411765
(4,) polish failed
(5,) polish failed
n 10 i 1 P 0.99 found 0 min log-dist None
blocks ['4.5'] ['2.1019301', '1.4808528', '3.7527351', '0.20744276', '6.7324147', '0.010735461', '7.7217015']
kappa 38.59411765
(4,) polish failed
(5,) polish failed
n 10 i 1 P 0.95 found 0 min log-dist None
blocks ['1.7307692', '0.069230769', '11.7'] ['2.3169643', '0.91659785', '5.2084987', '0.038168781', '7.5510204']
kappa 7.810714286
(2, 5) polish failed
(3, 4) polish failed
(3, 5) polish failed
(4, 5) polish failed
n 10 i 2 P 0.99 found 0 min log-dist None
blocks ['4.5'] ['2.0312786', '1.7902405', '2.8446912', '0.57892769', '5.6410888', '0.053264613', '7.2600522', '0.0049117167', '7.7974977']
kappa 86.58211144
(4,) polish failed
(5,) polish failed
(6,) polish failed
n 12 i 1 P 0.99 found 0 min log-dist None
    u=newton(aP,u1+[d**n]+u2,binom(n),200) if u1 and u2 else None
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9014026/src/branch.py", line 22, in newton
    d=mp.lu_solve(J,-F); s=max(abs(x) for x in d); f=min(mp.mpf(1),mp.mpf('0.5')/s) if s else 1
      ^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/matrices/linalg.py", line 217, in lu_solve
    A, p = ctx.LU_decomp(A)
           ^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/matrices/linalg.py", line 143, in LU_decomp
    raise ZeroDivisionError('matrix is numerically singular')
ZeroDivisionError: matrix is numerically singular
kappa 4.184311224
(1, 4, 6) polish failed
(1, 5, 6) polish failed
(2, 4, 5) polish failed
(2, 4, 6) polish failed
(2, 5, 6) polish failed
(3, 4, 5) polish failed
(3, 4, 6) polish failed
(3, 5, 6) polish failed
(4, 5, 6) polish failed
n 12 i 3 P 0.9999 found 0 min log-dist None
kappa 4.184311224
(1, 4, 6) polish failed
(1, 5, 6) polish failed
(2, 4, 5) polish failed
(2, 4, 6) polish failed
(2, 5, 6) polish failed
(3, 4, 5) polish failed
(3, 4, 6) polish failed
(3, 5, 6) polish failed
(4, 5, 6) polish failed
n 12 i 3 P 0.999 found 0 min log-dist None
kappa 4.184311224
(1, 4, 6) lost -0.583214
(1, 5, 6) lost -1.59337
(2, 4, 5) lost -0.583214
(2, 4, 6) lost -1.16643
(2, 5, 6) lost -2.17659
(3, 4, 5) lost -1.59337
(3, 4, 6) lost -2.17659
(3, 5, 6) lost -3.18674
(4, 5, 6) lost -4.35317
n 12 i 3 P 0.99 found 0 min log-dist None
blocks ['4.5'] ['2.3169643', '0.91659785', '5.2084987', '0.038168781', '7.5510204']
kappa 17.35714286
(3,) polish failed
(4,) polish failed
n 8 i 1 P 0.99 found 0 min log-dist None
blocks ['4.5'] ['2.3169643', '0.91659785', '5.2084987', '0.038168781', '7.5510204']
kappa 17.35714286
(3,) s -1.09346 delta0 0.096355 delta 0.11222 min u 2.5149e-8
(4,) s -2.63986 delta0 0.039911 delta 0.039351 min u 5.7499e-12
n 8 i 1 
[... 255 more characters cut ...]
````

## ASSISTANT  2026-12-29T18:49:46

The scaled system converges for every predicted branch, including all 9 at n=12, i=3, where A=1. Only the final polish failed, from lack of working precision, so I'll raise it.

### TOOL CALL Bash  2026-12-29T18:49:50

````
command:
cd /WORK/PC-9014026; sed -i 's/mp.mp.dps=60/mp.mp.dps=110/; s/tol=mp.mpf(10)\*\*-50/tol=mp.mpf(10)**-45/' src/branch.py
sed -i "s/for c in range(n+1):\n            y=x/&/; s/for it in range(40)/for it in range(25)/" src/branch.py
for c in "8 1 0.1" "8 2 0.01" "10 1 0.05" "10 1 0.1" "10 2 0.01" "12 3 0.001" "12 1 0.05" "12 2 0.001"; do set -- $c; timeout 115 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1 & done; wait; for f in runs/br_8_1_0.1 runs/br_8_2_0.01 runs/br_10_1_0.05 runs/br_10_1_0.1 runs/br_10_2_0.01 runs/br_12_3_0.001 runs/br_12_1_0.05 runs/br_12_2_0.001; do tail -n +3 $f.log | cut -c1-140; done; date -u

description:
Rerun near-wall branches with higher precision

timeout:
120000
````

### TOOL RESULT  2026-12-29T18:51:45

````
[1]   Done                    timeout 115 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[2]   Done                    timeout 115 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[3]   Done                    timeout 115 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[5]   Done                    timeout 115 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[6]   Done                    timeout 115 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[4]   Done                    timeout 115 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[7]-  Exit 124                timeout 115 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
[8]+  Done                    timeout 115 python3 -I src/branch.py $1 $2 $3 runs/br_$1_$2_$3.json > runs/br_$1_$2_$3.log 2>&1
(3,) s -1.09346 delta0 0.096355 delta 0.11222 min u 2.5149e-8
(4,) s -2.63986 delta0 0.039911 delta 0.039351 min u 5.7499e-12
n 8 i 1 P 0.9 found 2 min log-dist 8.383
(2, 4) s -1.27232 delta0 0.0078992 delta 0.0079045 min u 1.5241e-17
(3, 4) s -3.07166 delta0 0.003272 delta 0.0032742 min u 1.3207e-20
n 8 i 2 P 0.99 found 2 min log-dist 7.051
(4,) s -1.69395 delta0 0.03028 delta 0.030717 min u 7.4786e-16
(5,) s -2.74087 delta0 0.018714 delta 0.018532 min u 4.7781e-18
n 10 i 1 P 0.95 found 2 min log-dist 5.053
(4,) s -1.69395 delta0 0.062198 delta 0.064242 min u 1.1973e-12
(5,) s -2.74087 delta0 0.038441 delta 0.037676 min u 5.7637e-15
n 10 i 1 P 0.9 found 2 min log-dist 5.336
(2, 5) s -0.892339 delta0 0.011263 delta 0.011234 min u 3.202e-20
(3, 4) s -1.44384 delta0 0.0069609 delta 0.0069872 min u 2.7734e-22
(3, 5) s -2.33618 delta0 0.004302 delta 0.0043053 min u 2.1881e-24
(4, 5) s -3.78001 delta0 0.0026588 delta 0.0026599 min u 1.7728e-26
n 10 i 2 P 0.99 found 4 min log-dist 4.749
(1, 4, 6) s -0.583214 delta0 0.0017155 delta 0.0017156 min u 6.5004e-34
(1, 5, 6) s -1.59337 delta0 0.00062791 delta 0.00062795 min u 3.7591e-39
(2, 4, 5) s -0.583214 delta0 0.0017155 delta 0.0017156 min u 6.5004e-34
(2, 4, 6) s -1.16643 delta0 0.00085775 delta 0.00085779 min u 1.587e-37
(2, 5, 6) s -2.17659 delta0 0.00045967 delta 0.00045969 min u 8.9038e-41
(3, 4, 5) s -1.59337 delta0 0.00062791 delta 0.00062795 min u 3.7591e-39
(3, 4, 6) s -2.17659 delta0 0.00045967 delta 0.00045969 min u 8.9038e-41
(3, 5, 6) s -3.18674 delta0 0.00031396 delta 0.00031397 min u 9.1774e-43
(4, 5, 6) s -4.35317 delta0 0.00022983 delta 0.00022984 min u 2.1738e-44
n 12 i 3 P 0.999 found 9 min log-dist 7.104e-7
(2, 6) s -0.656655 delta0 0.0015236 delta 0.001521 min u 1.5328e-34
(3, 5) s -1.13736 delta0 0.00087967 delta 0.00088024 min u 2.1638e-37
(3, 6) s -1.79402 delta0 0.00055769 delta 0.00055772 min u 9.0563e-40
(4, 5) s -2.45067 delta0 0.00040826 delta 0.00040833 min u 2.1484e-41
(4, 6) s -3.10733 delta0 0.00032198 delta 0.000322 min u 1.2423e-42
(5, 6) s -4.24469 delta0 0.00023571 delta 0.00023571 min u 2.941e-44
n 12 i 2 P 0.999 found 6 min log-dist 2.85
Tue Dec 29 18:51:45 UTC 2026
````

### TOOL CALL Bash  2026-12-29T18:52:22

````
command:
cd /WORK/PC-9014026; cat >> notes.md <<'E'
## 18:55 UTC near-wall branches confirmed numerically (src/branch.py, scaled system): n=12,i=3,P=.999: 9 profiles; n=10,i=2,P=.99: 4; n=8,i=2: 2. N(m,i) matches. Data runs/br_*.json (50 digits) -> certify.
seg.py: rational segment in p_7-space between profiles 2,3 of main example stays in M+, S={1,2,3}, det changes sign => singular admissible chain at n=8.
## m=3 attempt: M (n=6) is rational in the left half (a1,a2,a3,u1,u2): v q = -(t-1)^6/(t p) mod B, C=((t-1)^6+t v p q)/B.
E
cat > src/half.py <<'E'
import sympy as sp, sys, time
t=sp.symbols('t'); a1,a2,a3,u1,u2=sp.symbols('a1 a2 a3 u1 u2',positive=True)
n=int(sys.argv[1]); T0=time.time()
if n==4:
    p1=t+a1; p2=sp.expand((t+a2)*p1-t*u1)
    # (t-1)^4 = p2*r3 - t*u2*p1*r4 , r3 monic quadr, r4=t+a4 ; u2*r4 = -(t-1)^4/(t p1) mod p2
    x,y,z,w=sp.symbols('x y z w')
    e=sp.Poly(sp.expand((t-1)**4-(p2*(t**2+z*t+w)-t*p1*(x*t+y))),t).coeffs()
    s=sp.solve(e,[x,y,z,w],dict=True)[0]
    v=sp.factor(s[x]); a4=sp.factor(s[y]/s[x]); P=a1*a2; a3v=sp.factor(1/(P*a4)); u3=sp.factor(a3v+a4-s[z])
    print('u2',v);print('a4',a4);print('a3',a3v);print('u3',u3)
    r3=t**2+s[z]*t+s[w]
    M=sp.Matrix([[sp.Poly(sp.expand(f),t).coeff_monomial(t**k) for k in range(3)] for f in (r3,p1*(t+s[y]/s[x]),p2)])
    print('det',sp.factor(M.det()))
E
timeout 60 python3 -I src/half.py 4

description:
Compute the four-coordinate determinant in left-half coordinates

timeout:
70000
````

### TOOL RESULT  2026-12-29T18:52:24

````
u2 -(a1**4*a2 - 2*a1**3*a2*u1 + 4*a1**3*a2 - a1**2*a2**2*u1 + a1**2*a2*u1**2 - 4*a1**2*a2*u1 + 6*a1**2*a2 + 4*a1*a2 + a2 - u1)/(a1**2*a2*u1)
a4 (a1**4*a2**2 - a1**3*a2**2*u1 + 4*a1**3*a2**2 + 6*a1**2*a2**2 + 4*a1*a2**2 - 4*a1*a2*u1 - a1*u1 + a2**2 - 2*a2*u1 + u1**2)/(a1**4*a2 - 2*a1**3*a2*u1 + 4*a1**3*a2 - a1**2*a2**2*u1 + a1**2*a2*u1**2 - 4*a1**2*a2*u1 + 6*a1**2*a2 + 4*a1*a2 + a2 - u1)
a3 (a1**4*a2 - 2*a1**3*a2*u1 + 4*a1**3*a2 - a1**2*a2**2*u1 + a1**2*a2*u1**2 - 4*a1**2*a2*u1 + 6*a1**2*a2 + 4*a1*a2 + a2 - u1)/(a1*a2*(a1**4*a2**2 - a1**3*a2**2*u1 + 4*a1**3*a2**2 + 6*a1**2*a2**2 + 4*a1*a2**2 - 4*a1*a2*u1 - a1*u1 + a2**2 - 2*a2*u1 + u1**2))
u3 (-a1**3*a2 + a1**2*a2*u1 - 3*a1**2*a2 - 3*a1*a2 - a2 + u1)**4/(a1**2*a2*u1*(a1**4*a2 - 2*a1**3*a2*u1 + 4*a1**3*a2 - a1**2*a2**2*u1 + a1**2*a2*u1**2 - 4*a1**2*a2*u1 + 6*a1**2*a2 + 4*a1*a2 + a2 - u1)*(a1**4*a2**2 - a1**3*a2**2*u1 + 4*a1**3*a2**2 + 6*a1**2*a2**2 + 4*a1*a2**2 - 4*a1*a2*u1 - a1*u1 + a2**2 - 2*a2*u1 + u1**2))
det (a1*a2 - 1)*(a1**6*a2**2 + a1**5*a2**3 - 2*a1**5*a2**2*u1 + 8*a1**5*a2**2 + a1**5*a2 + 4*a1**4*a2**3 + a1**4*a2**2*u1**2 - 8*a1**4*a2**2*u1 + 23*a1**4*a2**2 - 2*a1**4*a2*u1 + 4*a1**4*a2 + 6*a1**3*a2**3 - 12*a1**3*a2**2*u1 + 32*a1**3*a2**2 + a1**3*a2*u1**2 - 8*a1**3*a2*u1 + 6*a1**3*a2 + 4*a1**2*a2**3 - 8*a1**2*a2**2*u1 + 23*a1**2*a2**2 + 4*a1**2*a2*u1**2 - 12*a1**2*a2*u1 + 4*a1**2*a2 + a1*a2**3 - 2*a1*a2**2*u1 + 8*a1*a2**2 + a1*a2*u1**2 - 8*a1*a2*u1 + a1*a2 + a2**2 - 2*a2*u1 + u1**2)/(a1*a2*(a1**4*a2 - 2*a1**3*a2*u1 + 4*a1**3*a2 - a1**2*a2**2*u1 + a1**2*a2*u1**2 - 4*a1**2*a2*u1 + 6*a1**2*a2 + 4*a1*a2 + a2 - u1))
````

### TOOL CALL Bash  2026-12-29T18:53:31

````
command:
cd /WORK/PC-9014026; mkdir -p out/src out/runs; cat >> notes.md <<'E'
## 19:05 UTC. m=3 dropped as target (obstacle: det numerator deg 24 irreducible on random slice, no P2-1 factor; needs positivity certificate in 5 variables). Evidence only: 1000 LM starts no singular / no wall chain.
## Theorem C: every m>=4 has an admissible order with a SINGULAR critical profile: chamber S=empty is convex in log a, projection proper, one-end detuned order has exactly 1 profile, near-wall order >=2. If all regular => covering => constant count, contradiction.
Final claims: 1 n=8 three profiles; 2 explicit singular on rational segment; 3 splitting theorem; 4 count>=N(m,i) for all m>=4, S empty, exponential; 5 singular for all m>=4; 6 certified n=10 (4), n=12 (9).
E
cp src/m6.py out/src/fraction_chain.py; cp src/seg.py out/src/segment_probe.py; cp src/branch.py out/src/branch_search.py; cp src/m6b.py out/src/det_factor_slice.py; cp src/wallpts.py out/src/wall_search.py; cp src/singpts.py out/src/singular_search.py
sed -i 's/from m6 import/from fraction_chain import/' out/src/segment_probe.py
cat > out/src/make_cert.py <<'E'
# polish all centres to 200 digits (untrusted step) and write certificate.json. args: folder with the branch files, output file
import json, sys, mpmath as mp
mp.mp.dps=320
from fractions import Fraction as Fr
def poly(a,u):
    p0=[mp.mpf(1)];p1=[a[0],mp.mpf(1)]
    for j in range(1,len(a)):
        r=[mp.mpf(0)]*(j+2)
        for q,x in enumerate(p1): r[q+1]+=x; r[q]+=a[j]*x
        for q,x in enumerate(p0): r[q+1]-=u[j-1]*x
        p0,p1=p1,r
    return p1
def polish(a,u):
    n=len(a); am=[mp.mpf(x.numerator)/x.denominator for x in a]; u=[mp.mpf(x) for x in u]
    for it in range(40):
        b=poly(am,u); F=mp.matrix([b[q]-mp.binomial(n,q)*(-1)**(n-q) for q in range(1,n)]); J=mp.matrix(n-1,n-1)
        for c in range(n-1):
            v=u[:];v[c]+=1;w=poly(am,v)
            for q in range(1,n): J[q-1,c]=(w[q]-b[q])*u[c]
        d=mp.lu_solve(J,-F); s=max(abs(x) for x in d); u=[x*(1+y) for x,y in zip(u,d)]
        if s<mp.mpf(10)**-230: return u
    raise SystemExit('no convergence')
out=[]
main=[Fr(x) for x in '2,4,1/4,1,2,2,1/4,1/2'.split(',')]
U=[['9.49785505275291','0.631240638532688','1.810366038996248','3.119397418725087e-6','6.505423276970084','0.3961981736430391','1.158913699707612'],
['9.843441881867156','0.546741514060229','1.771843335219292','0.01563167861669626','6.2647158057045','0.358257692860379','1.199368091671747'],
['10.16903029','0.4363404266','1.741663868','0.08073915624','6.030785451','0.3006195082','1.240821294']]
def add(name,a,us):
    ps=[polish(a,u) for u in us]; out.append({'name':name,'a':[str(x) for x in a],'u':[[mp.nstr(x,200,min_fixed=1,max_fixed=0) for x in p] for p in ps]}); print(name,len(ps),[mp.nstr(min(p),4) for p in ps])
add('main n=8',main,U)
for n,i,e in ((10,2,'0.01'),(12,3,'0.001')):
    d=json.load(open('%s/br_%d_%d_%s.json'%(sys.argv[1],n,i,e))); k=2*i;l=n-k;P=1-Fr(e); b=Fr(2)
    add('near wall n=%d i=%d'%(n,i),[1/b]*(k-1)+[b**(k-1)*P]+[b**(1-l)/P]+[b]*(l-1),d['u'])
json.dump(out,open(sys.argv[2],'w'),indent=0)
E
time timeout 100 python3 -I out/src/make_cert.py runs out/certificate.json; ls -la out/certificate.json; head -c 300 out/certificate.json

description:
Polish profile centres and write the certificate file

timeout:
110000
````

### TOOL RESULT  2026-12-29T18:53:32

````
main n=8 3 ['3.119e-6', '0.01563', '0.08074']
near wall n=10 i=2 4 ['3.202e-20', '2.773e-22', '2.188e-24', '1.773e-26']
near wall n=12 i=3 9 ['6.5e-34', '3.759e-39', '6.5e-34', '1.587e-37', '8.904e-41', '3.759e-39', '8.904e-41', '9.177e-43', '2.174e-44']

real	0m0.478s
user	0m0.448s
sys	0m0.029s
-rw-rw-r-- 1 user user 32641 Dec 29 18:53 out/certificate.json
[
{
"name": "main n=8",
"a": [
"2",
"4",
"1/4",
"1",
"2",
"2",
"1/4",
"1/2"
],
"u": [
[
"9.4978550527529098179181805987058148259289856370588545317564861821470942804239656609406393982652198079105259390498084361985846971541809861944115282207586972991566055863549986595476508415646002544374011",
"6.3124
````

### TOOL CALL Bash  2026-12-29T18:54:53

````
command:
cd /WORK/PC-9014026/out; cat > verify.py <<'E'
#!/usr/bin/env python3
"""Checker for 'critical couplings of a gyroscopic chain'. Run: python3 -I verify.py  (inside out/).
Exact arithmetic: Fraction, integers, and outward rounded fixed-point intervals. mpmath only proposes the
preconditioner Y (which needs no trust) and evaluates cosines in interval mode. sympy counts real roots exactly."""
import json, sys, os, itertools, random
from fractions import Fraction as Fr
from math import comb
import mpmath as mp
from sympy import QQ, Poly, symbols, cyclotomic_poly
from sympy.polys.fields import field

HERE = os.path.dirname(os.path.abspath(__file__))
results = {}

def claim(k, ok, text):
    results[k] = bool(ok)
    print('CLAIM %d: %s  %s' % (k, 'PASS' if ok else 'FAIL', text), flush=True)

# ---------- exact chain algebra ----------
def chain(a, u, one=Fr(1)):
    """ascending coefficients of p_len(a)"""
    if len(a) == 0: return [one]
    p0 = [one]; p1 = [a[0], one]
    for j in range(1, len(a)):
        r = [0*one]*(j+2)
        for k, x in enumerate(p1): r[k+1] = r[k+1] + x; r[k] = r[k] + a[j]*x
        for k, x in enumerate(p0): r[k+1] = r[k+1] - u[j-1]*x
        p0, p1 = p1, r
    return p1

def mul(p, q):
    r = [0*p[0]]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i+j] = r[i+j] + x*y
    return r

def target(n): return [comb(n, k)*(-1)**(n-k) for k in range(n+1)]

def jac_cols(a, u, one=Fr(1)):
    """columns dp_n/du_i = -t p_{i-1} r_{i+2}; entry k is the coefficient of t^k, k=1..n-1"""
    n = len(a)
    return [[-x for x in mul(chain(a[:i], u[:max(i-1, 0)], one), chain(a[i+2:], u[i+2:], one))] for i in range(n-1)]

def det(M):
    M = [r[:] for r in M]; d = Fr(1); N = len(M)
    for i in range(N):
        p = next((r for r in range(i, N) if M[r][i] != 0), None)
        if p is None: return Fr(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i+1, N):
            f = M[r][i]/M[i][i]
            if f: M[r] = [x-f*y for x, y in zip(M[r], M[i])]
    return d

def detDF(a, u):
    c = jac_cols(a, u); N = len(c)
    return det([[c[i][k] for i in range(N)] for k in range(N)])

def descent_set(a):
    """S from the even prefix products, None if the order is not admissible"""
    P = Fr(1); S = []
    for j, x in enumerate(a, 1):
        P *= x
        if j % 2 == 0 and j < len(a):
            if P == 1: return None
            if P > 1: S.append(j//2)
    return S if P == 1 else None

def A(m, S):
    return sum(1 for s in itertools.permutations(range(m)) if [i+1 for i in range(m-1) if s[i] > s[i+1]] == S)

# ---------- outward rounded fixed point intervals ----------
SC = 10**420
class I:
    __slots__ = ('l', 'h')
    def __init__(s, l, h): s.l = l; s.h = h
    @staticmethod
    def fr(x):
        x = Fr(x); return I(x.numerator*SC//x.denominator, -((-x.numerator*SC)//x.denominator))
    def __add__(s, o): return I(s.l+o.l, s.h+o.h)
    def __sub__(s, o): return I(s.l-o.h, s.h-o.l)
    def __neg__(s): return I(-s.h, -s.l)
    def __mul__(s, o):
        if isinstance(o, int): return I(min(s.l*o, s.h*o), max(s.l*o, s.h*o))
        v = (s.l*o.l, s.l*o.h, s.h*o.l, s.h*o.h); return I(min(v)//SC, -((-max(v))//SC))
    __rmul__ = __mul__
    def mag(s): return max(abs(s.l), abs(s.h))

def certify(a, c, R=Fr(1, 10**60)):
    """Unique zero of F_a - y* in the box u_j = c_j(1+x_j), |x_j|<=R, with nonsingular DF_a on the whole box.
    T(x) = x - Y (F_a(u(x)) - y*). Checks q = sup||I - Y DF diag(c)|| < 1 and |Y(F(c)-y*)| + q R < R (sup norm)."""
    n = len(a); N = n-1; one = I.fr(1)
    if min(c) <= 0: return False, None
    cols = jac_cols(a, c)
    mp.mp.dps = 320
    Jm = mp.matrix(N, N)
    for i in range(N):
        for k in range(N): v = cols[i][k]*c[i]; Jm[k, i] = mp.mpf(v.numerator)/v.denominator
    try: Ym = mp.inverse(Jm)
    except ZeroDivisionError: return False, None
    Y = [[I.fr(Fr(int(mp.nint(Ym[i, k]*mp.mpf(10)**200)), 10**200)) for k in range(N)] for i in range(N)]
    ai = [I.fr(x) for x in a]; ci = [I.fr(x) for x in c]
    box = [I.fr(x)*I(I.fr(1-R).l, I.fr(1+R).h) for x in c]
    F0 = chain(ai, ci, one); t = target(n)
    F0 = [F0[k] - one*t[k] for k in range(1, n)]
    Jb = jac_cols(ai, box, one); zero = I(0, 0)
    q = 0; b = 0
    for i in range(N):
        s = zero
        for k in range(N): s = s + Y[i][k]*F0[k]
        b = max(b, s.mag()); row = 0
        for j in range(N):
            s = one if i == j else zero
            for k in range(N): s = s - Y[i][k]*(Jb[j][k]*ci[j])
            row += s.mag()
        q = max(q, row)
    q = Fr(q, SC); b = Fr(b, SC)
    return (q < 1 and b + q*R < R), (q, b)

def disjoint(c, d, R=Fr(1, 10**60)):
    return any(abs(x-y) > 2*R*(x+y) for x, y in zip(c, d))

cert = json.load(open(os.path.join(HERE, 'certificate.json')))
data = {}
for e in cert: data[e['name']] = ([Fr(x) for x in e['a']], [[Fr(x) for x in p] for p in e['u']])

print('--- self tests')
rng = random.Random(5); ok = True
rf = lambda: Fr(rng.randint(1, 30), rng.randint(1, 12))
for n in (2, 4, 6, 8):
    for _ in range(3):
        a = [rf() for _ in range(n)]; u = [rf() for _ in range(n-1)]; p = chain(a, u)
        for lam in (Fr(1, 2), Fr(-3), Fr(7, 5)):   # p_n(t) = det(lambda^2 + lambda G - A) at t=-lambda^2 (G scaled by a diagonal similarity)
            M = [[Fr(0)]*n for _ in range(n)]
            for i in range(n): M[i][i] = lam**2 - a[i]
            for i in range(n-1): M[i][i+1] = lam; M[i+1][i] = -lam*u[i]
            ok &= det(M) == sum(x*(-lam**2)**k for k, x in enumerate(p))
        cols = jac_cols(a, u)
        for i in range(n-1):   # p_n is affine in each u_i
            v = u[:]; v[i] += 1; w = chain(a, v); ok &= [w[k]-p[k] for k in range(1, n)] == cols[i]
        for k in range(1, n):  # splitting identity p_n = p_L p_R - t u_k L' R'
            x = mul(chain(a[:k], u[:k-1]), chain(a[k:], u[k:])); y = mul(chain(a[:k-1], u[:max(k-2, 0)]), chain(a[k+1:], u[k+1:]))
            ok &= p == [x[j] - (u[k-1]*y[j-1] if 1 <= j <= n-1 else 0) for j in range(n+1)]
for _ in range(400):           # interval operations against exact rationals
    x, y = Fr(rng.randint(-10**9, 10**9), rng.randint(1, 10**9)), Fr(rng.randint(-10**9, 10**9), 10**rng.randint(0, 40))
    for z, e in ((I.fr(x)*I.fr(y), x*y), (I.fr(x)-I.fr(y), x-y), (I.fr(x)+I.fr(y), x+y), (-I.fr(x), -x)):
        ok &= Fr(z.l, SC) <= e <= Fr(z.h, SC)
selftest = ok
print('pencil determinant, Jacobian columns, splitting identity, interval operations:', 'ok' if ok else 'BROKEN')

print('--- claim 1: counterexample with n=8')
a, prof = data['main n=8']; S = descent_set(a); am = A(4, S)
print('a =', ', '.join(map(str, a)), ' S =', S, ' A_4(S) =', am)
ok1 = selftest and a == [Fr(x) for x in '2 4 1/4 1 2 2 1/4 1/2'.split()] and S == [1, 2, 3] and am == 1; sg = []
for c in prof:
    good, qb = certify(a, c); d = detDF(a, c); sg.append(1 if d > 0 else -1); ok1 &= good
    print('  certified' if good else '  NOT certified', 'det sign %+d' % sg[-1], 'det ~ %.6g' % float(d), 'u ~', ' '.join('%.7g' % float(x) for x in c))
ok1 &= len(prof) == 3 and sg == [1, 1, -1] and all(disjoint(p, q) for p, q in itertools.combinations(prof, 2))
claim(1, ok1, 'a=(2,4,1/4,1,2,2,1/4,1/2) has at least 3 critical profiles u>0 (Jacobian signs +,+,-), but A_4({1,2,3})=1')

print('--- claim 2: an admissible order with n=8 and a singular critical profile')
y = symbols('y'); K, yy = field('y', QQ)
Q0 = '2 -81/100 -6581/500 17553/500 -38999/1000 2878/125 -7301/1000'.split()
Q1 = '2 -147/1000 -316/25 273/8 -4768/125 4537/200 -7259/1000'.split()
def peel(q, n, one):
    """from p_{n-1} (ascending, monic) and p_n=(t-1)^n recover a and u"""
    P = [one*x for x in target(n)]; a = []; u = []
    while len(P) > 1:
        if len(q) == 1: a.append(P[0]); break
        an = P[0]/q[0]; j = len(P)-1
        r = [P[k] - (q[k-1] if k > 0 else 0*one) - (an*q[k] if k < len(q) else 0*one) for k in range(j+1)]
        un = -r[j-1]; a.append(an); u.append(un); P, q = q, [-x/un for x in r[1:j]]
    return a[::-1], u[::-1]
def segment(Q0, Q1, n=8):
    """exact check that the segment stays among positive critical chains with constant S. returns (ok, S, det signs at the ends)"""
    q = [K(QQ(Fr(x).numerator, Fr(x).denominator)) + K(QQ((Fr(z)-Fr(x)).numerator, (Fr(z)-Fr(x)).denominator))*yy for x, z in zip(Q0, Q1)] + [K(1)]
    a, u = peel(q, n, K(1))
    if chain(a, u, K(1)) != [K(x) for x in target(n)]: return False, None, None
    def noroot(f):
        for g in (f.numer, f.denom):
            g = Poly(g.as_expr(), y, domain=QQ)
            if g.is_zero or (g.degree() > 0 and g.count_roots(0, 1) != 0): return False
        return True
    ok = all(noroot(f) for f in a+u); P = K(1)
    for j, x in enumerate(a[:-1], 1):
        P = P*x
        if j % 2 == 0: ok = ok and P != K(1) and noroot(P-K(1))
    if not ok: return False, None, None
    ends = []
    for Q in (Q0, Q1):
        aa, uu = peel([Fr(x) for x in Q]+[Fr(1)], n, Fr(1)); ends.append((aa, uu))
        if min(aa) <= 0 or min(uu) <= 0: return False, None, None
    S = [descent_set(e[0]) for e in ends]
    return S[0] is not None and S[0] == S[1], S[0], [1 if detDF(*e) > 0 else -1 for e in ends]
okS, S2, sg2 = segment(Q0, Q1); ok2 = selftest and okS and sg2 == [1, -1]
print('segment stays positive and admissible:', okS, ' S =', S2, ' det signs at the ends:', sg2)
if ok2:
    f = lambda s: peel([(1-s)*Fr(x)+s*Fr(z) for x, z in zip(Q0, Q1)]+[Fr(1)], 8, Fr(1)); lo, hi = Fr(0), Fr(1)
    for _ in range(40):
        md = (lo+hi)/2
        if detDF(*f(md)) > 0: lo = md
        else: hi = md
    aa, uu = f(lo); print('  sign change between y=%.10f and that value plus 2^-40' % float(lo)); print('  near it a ~', ' '.join('%.6g' % float(x) for x in aa), '| u ~', ' '.join('%.6g' % float(x) for x in uu))
claim(2, ok2, 'some admissible order with n=8 and S={1,2,3} has a critical profile u>0 with det DF=0 (sign change on an exact rational segment)')

print('--- claim 3: blocks and splitting (theorem proved in proof.md, ingredients tested here)')
def block(k, b):
    """the critical profile of (b,...,b,b^(1-k)) from the closed formulas, exact"""
    rho = 1/Fr(b); de = 1-rho**k
    # polynomials in x from sin(j th)/sin(th) = U_{j-1}: U_0=1, U_1=x, U_{j}=xU_{j-1}-U_{j-2}
    U = [[Fr(1)], [Fr(0), Fr(1)]]
    while len(U) < k+2: p = [Fr(0)]+U[-1]; q = U[-2]; U.append([p[i]-(q[i] if i < len(q) else 0) for i in range(len(p))])
    def comb_sin(freqs):
        r = [Fr(0)]*(k+1)
        for j, c in freqs:
            if j:
                for i, x in enumerate(U[abs(j)-1]): r[i] += (c if j > 0 else -c)*x
        while r[-1] == 0: r.pop()
        return r
    R = [x/de for x in comb_sin([(k-2*r, comb(k, r)*(-rho)**r) for r in range(k+1)])]
    P = comb_sin([(k-2*r+1, comb(k, r)*(-rho)**r) for r in range(k+1)])
    v = []
    while len(P) > 2:
        T = [Fr(0)]+R; T = [T[i]-P[i] for i in range(len(P))]; w = T[len(P)-3]; v.append(w); P, R = R, [x/w for x in T[:len(P)-2]]
    return [Fr(b)]*(k-1)+[Fr(b)**(1-k)], [x*b for x in v[::-1]]
ok3 = selftest
for k in (2, 4, 6, 8, 10):
    for b in (Fr(2), Fr(3, 2), Fr(5)):
        a, u = block(k, b); ok3 &= chain(a, u) == target(k) and len(u) == k-1 and min(u) > 0 and detDF(a, u) != 0 and sum(chain(a[:-1], u[:-1])) > 0
        ai = [1/x for x in a]; ui = [u[j]/(a[j]*a[j+1]) for j in range(k-1)]; ok3 &= chain(ai, ui) == target(k) and chain(a[::-1], u[::-1]) == target(k)
print('closed-form blocks k=2..10, b=2, 3/2, 5: critical, positive, regular, p_{k-1}(1)>0, inversion and reversal:', ok3)

def cyc_reduce(m):
    """integer vectors of zeta^(2j-1)+zeta^-(2j-1) modulo the cyclotomic polynomial of order 4m"""
    N = 4*m; phi = [int(c) for c in Poly(cyclotomic_poly(N, y), y).all_coeffs()[::-1]]; dg = len(phi)-1
    pw = []; v = [1]+[0]*(dg-1)
    for _ in range(N):
        pw.append(v); w = [0]+v; c = w.pop(); v = [w[i]-c*phi[i] for i in range(dg)]
    return [[x+z for x, z in zip(pw[2*j-1], pw[N-2*j+1])] for j in range(1, m+1)]
def negative_subsets(m, i):
    """i-subsets B of {1..m} with sum of cos((2j-1)pi/(2m)) < 0. zero sums are detected exactly, other signs by intervals"""
    red = cyc_reduce(m); mp.iv.dps = 50; cs = [mp.iv.cos((2*j-1)*mp.iv.pi/(2*m)) for j in range(1, m+1)]; neg = []; pos = zero = 0
    for B in itertools.combinations(range(m), i):
        if all(sum(red[j][r] for j in B) == 0 for r in range(len(red[0]))): zero += 1; continue
        s = sum((cs[j] for j in B), mp.iv.mpf(0))
        if s.b < 0: neg.append(B)
        elif s.a > 0: pos += 1
        else: raise SystemExit('undecided sign')
    return neg, pos, zero

def match(a, us, i):
    """scaled left factor p_L(1+delta w)/delta^k against the limit factor of its subset B. returns list of subsets, or None"""
    n = len(a); m = n//2; k = 2*i; mp.mp.dps = 120; mf = lambda x: mp.mpf(x.numerator)/x.denominator
    neg = negative_subsets(m, i)[0]; P = Fr(1); out = []
    for x in a[:k]: P *= x
    aL = a[:k-1]+[a[k-1]/P]; aR = [a[k]*P]+a[k+1:]
    # kappa from the exact blocks at P=1
    bl, ul = block(k, 1/a[0]); ul = [ul[j]/(bl[j]*bl[j+1]) for j in range(k-1)]; bl = [1/x for x in bl]
    br, ur = block(n-k, a[-1]); br, ur = br[::-1], ur[::-1]
    if bl != aL or br != aR: return None
    kap = mf(sum(chain(bl[:-1], ul[:-1]))*sum(chain(br[1:], ur[1:]))); rho = kap**(mp.mpf(1)/n)
    for u in us:
        de = mf(u[k-1])**(mp.mpf(1)/n); pL = chain(a[:k], u[:k-1])
        sh = [sum(pL[q]*comb(q, r) for q in range(r, k+1)) for r in range(k+1)]; g = [mf(sh[r])/de**(k-r) for r in range(k+1)]; best = None
        for B in neg:
            p = [mp.mpf(1)]
            for j in B:
                c = 2*rho*mp.cos((2*j+1)*mp.pi/n); f = [rho**2, -c, mp.mpf(1)]; z = [mp.mpf(0)]*(len(p)+2)
                for q, x in enumerate(p):
                    for r, w in enumerate(f): z[q+r] += x*w
                p = z
            e = max(abs(x-w)/max(1, rho**(k-r)) for r, (x, w) in enumerate(zip(g, p)))
            if best is None or e < best[0]: best = (e, B)
        out.append((float(best[0]), tuple(j+1 for j in best[1])))
    return out, len(neg)

near = {}
for name, i, n in (('near wall n=10 i=2', 2, 10), ('near wall n=12 i=3', 3, 12)):
    a, us = data[name]; r = match(a, us, i); near[name] = r
    good = r is not None and len({B for _, B in r[0]}) == len(us) == r[1] and max(e for e, _ in r[0]) < 0.1; ok3 &= good
    print('%s: %d profiles, matched one to one with the %d subsets of negative sum: %s, largest scaled deviation %.4f' % (name, len(us), r[1], good, max(e for e, _ in r[0])))
claim(3, ok3, 'splitting theorem (proof.md, Theorem 1). Tested here: closed-form blocks exactly, and the predicted branch labels on 4+9 profiles')

print('--- claim 4: number of branches (theorem proved in proof.md, combinatorics tested for m<=12)')
ok4 = selftest
for m in range(2, 13):
    row = []
    for i in range(1, m):
        neg, pos, z = negative_subsets(m, i); row.append(len(neg)); ok4 &= len(neg) == pos and 2*len(neg) >= comb(m-2, i-1) and len(neg)+pos+z == comb(m, i)
    ok4 &= row[0] == m//2 and (m < 4 or max(row) >= 2) and 2*row[m//2-1] >= comb(m-2, m//2-1); print('  m=%d  N(m,i), i=1..m-1:' % m, row)
for m in (4, 5, 6, 7, 8): ok4 &= A(m, []) == 1
claim(4, ok4, 'for every m>=4 a nonempty open set of orders with S empty, A_m(S)=1, has at least max_i N(m,i)>=2 regular critical profiles (proof.md, Theorem 2). Tested here: N(m,i), its symmetry and lower bounds for m<=12')

print('--- claim 5: singular profiles for every m>=4 (theorem proved in proof.md, end points tested)')
ok5 = selftest and ok4
for m in range(4, 9):
    n = 2*m; b = Fr(2); one_end = [b**(1-n)]+[b]*(n-1); ok5 &= descent_set(one_end) == []
    for i in range(1, m):
        k = 2*i; l = n-k
        for P in (Fr(99, 100), Fr(9999, 10000)): ok5 &= descent_set([1/b]*(k-1)+[b**(k-1)*P]+[b**(1-l)/P]+[b]*(l-1)) == []
for m in (4, 5): a, u = block(2*m, Fr(2)); a, u = a[::-1], u[::-1]; ok5 &= descent_set(a) == [] and chain(a, u) == target(2*m) and min(u) > 0 and detDF(a, u) != 0
claim(5, ok5, 'for every m>=4 some admissible order with S empty has a critical profile u>0 with det DF=0 (proof.md, Theorem 3). Tested here: both orders joined in the proof have S empty for m<=8')

print('--- claim 6: certified near-wall orders with S empty')
ok6 = selftest
for name, m, cnt in (('near wall n=10 i=2', 5, 4), ('near wall n=12 i=3', 6, 9)):
    a, us = data[name]; S = descent_set(a); am = A(m, S) if S is not None else None; good = [certify(a, c) for c in us]
    sg = [1 if detDF(a, c) > 0 else -1 for c in us]; ok = all(g for g, _ in good) and len(us) == cnt and S == [] and am == 1 and len(a) == 2*m and all(disjoint(p, q) for p, q in itertools.combinations(us, 2)); ok6 &= ok
    print('%s: a = %s' % (name, ', '.join(map(str, a)))); print('  S = %s, A = %s, certified %d of %d, det signs %s' % (S, am, sum(g for g, _ in good), len(us), sg))
claim(6, ok6, 'n=10: at least 4 regular critical profiles, n=12: at least 9, in explicit orders with S empty and A_m(S)=1')

print('--- negative controls (each must be rejected)')
a, prof = data['main n=8']; bad = prof[1][:]; bad[2] *= Fr(1001, 1000)
c1 = not certify(a, bad)[0]
c2 = not certify([a[1], a[0]]+a[2:], prof[1])[0]
c3 = not segment(Q0, ['2', '3']+Q1[2:])[0]
c4 = descent_set([Fr(2), Fr(1, 2), Fr(3), Fr(1, 3)]) is None
print('moved centre:', c1, ' wrong order of a:', c2, ' segment leaving the positive chains:', c3, ' order on a wall:', c4)
controls = c1 and c2 and c3 and c4
print('CONTROLS:', 'PASS' if controls else 'FAIL')
good = controls and selftest and all(results.get(k) for k in range(1, 7))
print('ALL CLAIMS PASS' if good else 'SOME CHECK FAILED')
sys.exit(0 if good else 1)
E
time timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-220 check_output.txt

description:
Write and run the checker

timeout:
310000
````

### TOOL RESULT  2026-12-29T18:54:55

````
real	0m2.682s
user	0m2.632s
sys	0m0.048s
exit 0
--- self tests
pencil determinant, Jacobian columns, splitting identity, interval operations: ok
--- claim 1: counterexample with n=8
a = 2, 4, 1/4, 1, 2, 2, 1/4, 1/2  S = [1, 2, 3]  A_4(S) = 1
  certified det sign +1 det ~ 11.1568 u ~ 9.497855 0.6312406 1.810366 3.119397e-06 6.505423 0.3961982 1.158914
  certified det sign +1 det ~ 503.308 u ~ 9.843442 0.5467415 1.771843 0.01563168 6.264716 0.3582577 1.199368
  certified det sign -1 det ~ -2992.57 u ~ 10.16903 0.4363404 1.741664 0.08073916 6.030785 0.3006195 1.240821
CLAIM 1: PASS  a=(2,4,1/4,1,2,2,1/4,1/2) has at least 3 critical profiles u>0 (Jacobian signs +,+,-), but A_4({1,2,3})=1
--- claim 2: an admissible order with n=8 and a singular critical profile
segment stays positive and admissible: True  S = [1, 2, 3]  det signs at the ends: [1, -1]
  sign change between y=0.3783730055 and that value plus 2^-40
  near it a ~ 0.843291 8.24322 0.213566 1.35658 1.99909 1.9873 0.249967 0.5 | u ~ 12.9727 0.448704 2.21565 0.0369847 6.16871 0.335402 1.21489
CLAIM 2: PASS  some admissible order with n=8 and S={1,2,3} has a critical profile u>0 with det DF=0 (sign change on an exact rational segment)
--- claim 3: blocks and splitting (theorem proved in proof.md, ingredients tested here)
closed-form blocks k=2..10, b=2, 3/2, 5: critical, positive, regular, p_{k-1}(1)>0, inversion and reversal: True
near wall n=10 i=2: 4 profiles, matched one to one with the 4 subsets of negative sum: True, largest scaled deviation 0.0146
near wall n=12 i=3: 9 profiles, matched one to one with the 9 subsets of negative sum: True, largest scaled deviation 0.0054
CLAIM 3: PASS  splitting theorem (proof.md, Theorem 1). Tested here: closed-form blocks exactly, and the predicted branch labels on 4+9 profiles
--- claim 4: number of branches (theorem proved in proof.md, combinatorics tested for m<=12)
  m=2  N(m,i), i=1..m-1: [1]
  m=3  N(m,i), i=1..m-1: [1, 1]
  m=4  N(m,i), i=1..m-1: [2, 2, 2]
  m=5  N(m,i), i=1..m-1: [2, 4, 4, 2]
  m=6  N(m,i), i=1..m-1: [3, 6, 9, 6, 3]
  m=7  N(m,i), i=1..m-1: [3, 9, 16, 16, 9, 3]
  m=8  N(m,i), i=1..m-1: [4, 12, 28, 32, 28, 12, 4]
  m=9  N(m,i), i=1..m-1: [4, 16, 39, 59, 59, 39, 16, 4]
  m=10  N(m,i), i=1..m-1: [5, 20, 60, 100, 125, 100, 60, 20, 5]
  m=11  N(m,i), i=1..m-1: [5, 25, 80, 160, 226, 226, 160, 80, 25, 5]
  m=12  N(m,i), i=1..m-1: [6, 30, 108, 240, 390, 450, 390, 240, 108, 30, 6]
CLAIM 4: PASS  for every m>=4 a nonempty open set of orders with S empty, A_m(S)=1, has at least max_i N(m,i)>=2 regular critical profiles (proof.md, Theorem 2). Tested here: N(m,i), its symmetry and lower bounds for m<=
--- claim 5: singular profiles for every m>=4 (theorem proved in proof.md, end points tested)
CLAIM 5: PASS  for every m>=4 some admissible order with S empty has a critical profile u>0 with det DF=0 (proof.md, Theorem 3). Tested here: both orders joined in the proof have S empty for m<=8
--- claim 6: certified near-wall orders with S empty
near wall n=10 i=2: a = 1/2, 1/2, 1/2, 198/25, 25/792, 2, 2, 2, 2, 2
  S = [], A = 1, certified 4 of 4, det signs [-1, -1, -1, -1]
near wall n=12 i=3: a = 1/2, 1/2, 1/2, 1/2, 1/2, 3996/125, 125/3996, 2, 2, 2, 2, 2
  S = [], A = 1, certified 9 of 9, det signs [-1, -1, -1, -1, -1, -1, -1, -1, -1]
CLAIM 6: PASS  n=10: at least 4 regular critical profiles, n=12: at least 9, in explicit orders with S empty and A_m(S)=1
--- negative controls (each must be rejected)
moved centre: True  wrong order of a: True  segment leaving the positive chains: True  order on a wall: True
CONTROLS: PASS
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-29T18:55:34

````
command:
cd /WORK/PC-9014026; date -u; T=/TOOLS; python3 -I $T/list_issues.py PC-9014026 | head; python3 -I $T/list_issues.py PC-9014026 --comments 14026 | cut -c1-600 | head -30; python3 -I $T/list_citing.py math/0204155 --grep gyroscop,descent,critical,count | tail -8 | cut -c1-300; curl -s -m 20 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/gyroscopic-chain-count/commits | grep -E '"(sha|date|message)"' | head -8 | cut -c1-160

description:
Recheck public issues, thread, citations and the proposer's repository

timeout:
90000
````

### TOOL CALL WebSearch  2026-12-29T18:55:35

````
query:
number of tridiagonal matrices prescribed diagonal characteristic polynomial (t-1)^n gyroscopic chain permutations descent set counterexample count solutions

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:55:36

````
query:
gyroscopic stabilization chain nearest neighbor coupling all frequencies coincide number of critical couplings inverse spectral problem thesis OR github.io OR Zenodo

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:55:37

````
query:
additive inverse eigenvalue problem fixed diagonal Jacobi matrix number of real solutions nilpotent spectrum bifurcation roots of unity splitting multiple eigenvalue relativistic Toda isospectral fiber fixed diagonal degree

mode:
standard
````

### TOOL RESULT  2026-12-29T18:55:37

````
Tue Dec 29 18:55:34 UTC 2026
0 issue(s) name PC-9014026
0 issue(s) name PC-9014026
== public issues that name math/0204155: 0
== papers that cite math/0204155: 24, 0 with gyroscop/descent/critical/count
[{"sha":"88fe475446c5fc682056bcc2fa4b86fdce937de0","node_id":"C_kwDOWmsiYtoAKDg4ZmU0NzU0NDZjNWZjNjgyMDU2YmNjMmZhNGI4NmZkY2U5MzdkZTA","commit":{"author":{"name":
````

### TOOL RESULT  2026-12-29T18:55:43

````
Web search results for query: "gyroscopic stabilization chain nearest neighbor coupling all frequencies coincide number of critical couplings inverse spectral problem thesis OR github.io OR Zenodo"

Links: [{"title":"link.aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevE.84.016227"},{"title":"𝔻nsubscript𝔻𝑛\\mbox{$\\mathbb{D}$}_{n} Symmetric Hamiltonian System: A Network of Coupled Gyroscopes as a Case Study","url":"https://ar5iv.labs.arxiv.org/html/1309.3196"},{"title":"Two Mechanisms of Remote Synchronization in a Chain of Stuart-Landau Oscillators","url":"https://arxiv.org/pdf/2108.13676"},{"title":"Tunable Band Topology in Gyroscopic Lattices","url":"https://arxiv.org/pdf/1807.11106"},{"title":"usc.edu","url":"https://ruk.usc.edu/bio/udwadia/papers/Stability%20of%20Gyroscopic%20Circulatory%20Systems.pdf"},{"title":"springer.com","url":"https://rd.springer.com/chapter/10.1007/978-3-319-30379-6_6"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2502.09666"},{"title":"Dn Symmetric Hamiltonian System: A Network of Coupled Gyroscopes as a Case Study","url":"https://arxiv.org/pdf/1309.3196"},{"title":"Phase synchronized array of non-identical oscillators using coupling network","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6880400"},{"title":"One-way topological edge states in nonlinear gyroscopic phononic crystals","url":"https://arxiv.org/pdf/1712.01492"}]

The single search didn't turn up what you were looking for. I found no thesis, github.io page, or Zenodo record on an inverse spectral problem for gyroscopic chains where the number of critical couplings is counted. The results were related but not on that exact question.

- **Ring of gyroscopes (arXiv 1309.3196):** Gyroscopes coupled to nearest neighbors are analyzed through normal forms, and the paper examines the linearized spectrum for all N. It studies the critical coupling strength where synchronization sets in, which is the closest match to "critical couplings" here. Section 3 investigates the effect of the symmetry on the linearized equations from which we obtain explicit expressions for the eigenvalues and determine the distribution of the spectrum for all N.
- **Gyroscopic lattices (arXiv 1807.11106):** This paper covers gyroscopic chains with neighbor coupling and their band structure. It notes that next-nearest neighbor coupling arises from the lattice geometry, which may matter if your setup includes longer-range terms.
- **Gyroscopic stabilization (Udwadia, USC):** This work covers stability when gyroscopic forces are combined with circulatory forces. It notes that prior results were restricted to systems whose frequencies of vibration are identical. That makes the "all frequencies coincide" case a known special case in the stability literature.
- **Chain of gyrostats (Springer):** This chapter describes a chain of two coupled gyrostats in which one can stabilize the other's equilibrium. It is a stabilization result, not a spectral inversion.

For the inverse-problem thesis, a more targeted search would help, such as "inverse eigenvalue problem gyroscopic Jacobi matrix" or "gyroscopic chain inverse problem Zenodo." I can run that next if you want.


````

### TOOL RESULT  2026-12-29T18:55:43

````
Web search results for query: "number of tridiagonal matrices prescribed diagonal characteristic polynomial (t-1)^n gyroscopic chain permutations descent set counterexample count solutions"

Links: [{"title":"Nilpotent tridiagonal matrices with entries in {-1,0,1}","url":"https://arxiv.org/pdf/2611.28952"},{"title":"On the Enumeration of Symmetric Tridiagonal Matrices with prescribed Determinant over Commutative Finite Chain Rings","url":"https://arxiv.org/pdf/2509.17719"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2509.17719v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.03082v2"},{"title":"www.degruyterbrill.com","url":"https://www.degruyterbrill.com/document/doi/10.1515/spma-2023-0114/html?lang=en"},{"title":"www.degruyterbrill.com","url":"https://www.degruyterbrill.com/document/doi/10.1515/spma-2023-0114/html"},{"title":"On a family of tridiagonal matrices","url":"https://arxiv.org/pdf/0809.1411"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2601.03082v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2601.03082v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2601.03082"}]

The search didn't turn up anything on the specific combination in your query. Nothing mentioned gyroscopic chains, descent sets, or a counterexample. The results do cover nearby topics:

- **Counting tridiagonal matrices with a prescribed determinant:** A paper in a De Gruyter journal (SPMA, 2023) reports that the number of tridiagonal matrices with prescribed determinant over F q and the number of non-singular tridiagonal matrices with prescribed determinant over R are completely determined. A related arXiv paper by Martinez-Moro, Rodnit, and Jitman gives a recursive count for the numbers of singular and nonsingular symmetric tridiagonal matrices.
- **Nilpotent tridiagonal matrices:** Blattner's paper counts tridiagonal matrices with entries in {-1,0,1} whose characteristic polynomial is λ^n. It reports the sequence 1, 9, 73, 585, 4809, 39113. This is the nilpotent case (eigenvalue 0), not the (t-1)^n case in your query, so it may not apply directly.
- **Characteristic polynomials of tridiagonal matrices:** Hu and Zhang prove a conjecture of Xin and Zhang giving a simple product formula for the characteristic polynomial of an (n-1) × (n-1) tridiagonal matrix.

I did not find any source on counting tridiagonal matrices with a fixed diagonal and characteristic polynomial (t-1)^n, or on descent-set counterexamples. A more targeted search, or the original source of the problem, would be needed for that.


````

### TOOL RESULT  2026-12-29T18:55:43

````
Web search results for query: "additive inverse eigenvalue problem fixed diagonal Jacobi matrix number of real solutions nilpotent spectrum bifurcation roots of unity splitting multiple eigenvalue relativistic Toda isospectral fiber fixed diagonal degree"

Links: [{"title":"Inverse eigenvalue problems","url":"https://www.academia.edu/181560851/Inverse_eigenvalue_problems"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0508099"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0505095"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2601.09604v1"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/41422964.pdf"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/BF01083965"},{"title":"global-sci.org","url":"https://global-sci.org/intro/article_detail/auth/8717.html"},{"title":"Inverse spectral analysis for finite matrix-valued Jacobi operators","url":"https://arxiv.org/pdf/math/0607809"},{"title":"A generalized Hermite-Biehler theorem and non-Hermitian perturbations of Jacobi matrices","url":"https://arxiv.org/pdf/2302.07018"},{"title":"mtchu.math.ncsu.edu","url":"https://mtchu.math.ncsu.edu/Research/Lectures/Iep/reference.pdf"}]

I ran one search on the core topic, since the query combined many terms. The results cover the general additive inverse eigenvalue problem and some Jacobi-matrix variants. They don't address the specific items like nilpotent spectrum, roots of unity, or relativistic Toda, so those would need separate searches.

- **Number of solutions:** A 1977 paper by Friedland says that for a fixed matrix A and a target spectrum, a diagonal D solving the additive problem exists. The number of such D is finite and does not exceed n!.
- **Spectrum-preserving diagonal changes:** A 2026 arXiv preprint asks when one can change the diagonal of a matrix without changing its spectrum. It claims a complete answer over algebraically closed fields of characteristic zero, and notes links to Floquet isospectrality in solid-state physics.
- **Topological degree:** A reference list cites J. C. Alexander's paper The additive inverse eigenvalue problem and topological degree, which is the standard route for counting solutions via degree theory.
- **Jacobi matrices:** Jacobi matrices are real symmetric tridiagonal with positive off-diagonal entries, and have simple spectrum. Related work includes a 2007 paper giving a new sufficient and necessary condition for the solvability of a problem with a prescribed leading principal submatrix.

The fixed-diagonal Jacobi case is the most relevant to your query, but the sources I found don't give the real-solution counts, bifurcation behavior, or nilpotent and roots-of-unity cases. The Friedland paper and the 2026 preprint are the best starting points for a follow-up search.


````

## ASSISTANT  2026-12-29T18:55:46

Nothing public answers the question. I'll write the full proof now.

### TOOL CALL Bash  2026-12-29T18:57:03

````
command:
cd /WORK/PC-9014026/out; cat > proof.md <<'E'
# Permutation descents do not count the critical couplings of a gyroscopic chain

## 0. Statement

Let n = 2m, let a_1,...,a_n > 0 with product 1, and define for u in [0,inf)^(n-1)

    p_0 = 1,  p_1 = t + a_1,  p_j = (t + a_j) p_(j-1) - t u_(j-1) p_(j-2)   (2 <= j <= n).

A profile u is *critical* if p_n = (t-1)^n. F_a(u) lists the coefficients of t,...,t^(n-1) of p_n. The order a is *admissible* if a_1...a_(2i) is not 1 for 1 <= i < m. For an admissible order, S is the set of i < m with a_1...a_(2i) > 1, and A_m(S) is the number of permutations of 1..m with descent set S. The question is whether every admissible order has exactly A_m(S) critical profiles u > 0, all with det DF_a(u) not 0.

**Answer: no.** Both parts of the claim fail, and they fail for every m >= 4.

For 1 <= i < m let N(m,i) be the number of i-element subsets B of {1,...,m} with

    sum over j in B of cos((2j-1) pi / (2m))  <  0.

**Theorem 1 (splitting).** Let k = 2i and l = n-k with 1 <= i < m. Let L° = (a_1,...,a_k) and R° = (a_(k+1),...,a_n) be positive with product 1 each. Let L° have a critical profile u_L° > 0 and R° a critical profile u_R° > 0, both with nonsingular Jacobian. For P > 0 let a(P) be the order (L°,R°) with a_k replaced by P a_k and a_(k+1) replaced by a_(k+1)/P. Then there is eps > 0 such that for every P in (1-eps,1) and for every P in (1,1+eps) the order a(P) has at least N(m,i) different critical profiles u > 0 with det DF_(a(P))(u) not 0.

**Theorem 2 (the count fails for every m >= 4).** Let m >= 2 and 1 <= i < m. There is a nonempty open set of admissible orders (open in {a > 0, product 1}) with S empty, so A_m(S) = 1, that have at least N(m,i) critical profiles u > 0 with nonsingular Jacobian. Moreover N(m,1) = floor(m/2), which is at least 2 for m >= 4, and N(m,i) >= C(m-2,i-1)/2. Hence for i = floor(m/2) the number of profiles is at least 2^(m-2)/(2(m-1)), while the claimed number is 1.

**Theorem 3 (regularity fails for every m >= 4).** For every m >= 4 there is an admissible order with S empty that has a critical profile u > 0 with det DF_a(u) = 0.

**Theorem 4 (explicit counterexamples, by exact computation).**
(a) n = 8, a = (2,4,1/4,1,2,2,1/4,1/2): S = {1,2,3}, A_4(S) = 1, at least three critical profiles u > 0, with Jacobian signs +, +, -.
(b) Some admissible order with n = 8 and S = {1,2,3} has a critical profile u > 0 with singular Jacobian.
(c) n = 10, a = (1/2,1/2,1/2,198/25,25/792,2,2,2,2,2): S empty, A_5(S) = 1, at least 4 critical profiles.
(d) n = 12, a = (1/2,1/2,1/2,1/2,1/2,3996/125,125/3996,2,2,2,2,2): S empty, A_6(S) = 1, at least 9 critical profiles.
All profiles in (a), (c), (d) have nonsingular Jacobian.

Theorem 4(a) alone answers the question. Theorems 1 to 3 do not use a computer, and they do not use the degree theorem of the proposal note.

## 1. Preliminaries

**1.1 Subchains.** For a block of consecutive coordinates with its inner links, the polynomial defined by the recursion is the determinant of the tridiagonal matrix with diagonal t + a_j and products t u_j of opposite off-diagonal entries. It is therefore unchanged when the block is reversed. Write r_j for the polynomial of the block j,...,n, with r_(n+1) = 1. Expanding the determinant along the link k gives, for 1 <= k < n,

    p_n = p_k r_(k+1) - t u_k p_(k-1) r_(k+2).                                    (1)

Hence dp_n/du_k = -t p_(k-1) r_(k+2). The constant coefficient of p_n is the product of all a_j, and p_n is monic of degree n.

**1.2 Inversion.** Put a'_j = 1/a_j and u'_j = u_j/(a_j a_(j+1)), and let p'_j be the polynomials for (a',u'). Then p'_j(t) = t^j p_j(1/t)/(a_1...a_j). This is clear for j = 0, 1. If it holds up to j-1, then t^j p_j(1/t)/(a_1...a_j) = ((1 + a_j t)/a_j) p'_(j-1) - t u_(j-1)/(a_(j-1) a_j) p'_(j-2) = (t + a'_j) p'_(j-1) - t u'_(j-1) p'_(j-2), which is p'_j. For even n and product 1, (t-1)^n is invariant under p -> t^n p(1/t). So inversion maps critical profiles of a bijectively to critical profiles of 1/a. The map u -> u' is linear and invertible, and the coefficient list is reversed, so nonsingular Jacobians stay nonsingular. The same holds for reversal of the order.

**1.3 Lemma A (positivity at t = 1).** Let k be even, a_1...a_k = 1, and let u > 0 be critical for this block. Then p_(k-1)(1) > 0 and r_2(1) > 0.

*Proof.* Let H(w) be the Hermitian tridiagonal k x k matrix with diagonal w^2 + a_j and entries -i w sqrt(u_j) at (j,j+1) and i w sqrt(u_j) at (j+1,j), for real w. The product of the two opposite entries is w^2 u_j, so the leading j x j minor of H(w) is p_j(w^2). In particular det H(w) = (w^2-1)^k, which is not 0 for 0 <= w < 1. H(0) = diag(a_j) is positive definite. The eigenvalues of H(w) are real and continuous in w and none vanishes on [0,1), so H(w) is positive definite there, and H(1) is positive semidefinite. Let B be the leading (k-1) x (k-1) block of H(1). It is positive semidefinite. Suppose By = 0 with y not 0, and put z = (y,0). Then z*H(1)z = y*By = 0, and since H(1) is positive semidefinite, H(1)z = 0. The last entry of z is 0. The k-th equation of H(1)z = 0 then gives z_(k-1) = 0 because the off-diagonal entry is not 0. The equations k-1, k-2, ..., 2 give z_(k-2) = 0, ..., z_1 = 0 in turn. So z = 0, a contradiction. (For k = 2 the k-th equation already gives z_1 = 0.) Hence B is positive definite and p_(k-1)(1) = det B > 0. The statement for r_2 follows by reversal. QED

**1.4 Lemma B (one solvable block).** Let k >= 2 be even and b > 1. The order (b,...,b,b^(1-k)) has exactly one critical profile v* > 0, and its Jacobian is nonsingular.

*Proof.* Put rho = 1/b, d = 1 - rho^k > 0, v_j = u_j/b, t = b s^2, x = s + 1/s. Define q_0 = 1, q_1 = x and q_j = x q_(j-1) - v_(j-1) q_(j-2) for 2 <= j <= k. Then q_j is monic in x of degree j with the parity of j.

For j <= k-1 we have p_j(b s^2) = b^j s^j q_j(x). Indeed t + b = b s x, and t u_(j-1) = b^2 s^2 v_(j-1), so both recursions agree. For the last coordinate t + b^(1-k) = b(s^2 + rho^k) = b s (x - d/s). Therefore p_k(b s^2) = b^k s^k (q_k(x) - (d/s) q_(k-1)(x)). Since (b s^2 - 1)^k = b^k s^k (s - rho/s)^k, the profile is critical if and only if

    q_k(x) - (d/s) q_(k-1)(x) = Q(s)^k   with   Q(s) = s - rho/s,                 (2)

as Laurent polynomials in s.

*The pair is determined.* Let s = e^(i th) with 0 < th < pi, so x = 2 cos th is real. Let E be the difference of the two sides of (2). For real q_k and q_(k-1), E = 0 is equivalent to Im E = 0 and Im(sE) = 0, because s is not real. These two conditions read

    q_(k-1)(2 cos th) = Im(Q^k)/(d sin th),    q_k(2 cos th) = Im(s Q^k)/sin th.   (3)

An identity on the arc is an identity of Laurent polynomials. So (2) holds if and only if (3) holds on the arc.
The right sides of (3) are polynomials in x of the required form. Expand Q^k as the sum over r of C(k,r)(-rho)^r s^(k-2r). The function sin(j th)/sin th is a monic polynomial of degree j-1 in 2 cos th with the parity of j-1, for j >= 1. In the first formula the frequencies k and -k give the coefficient (1 - rho^k)/d = 1 of sin(k th)/sin th, and all other frequencies are smaller in absolute value and even. In the second formula only frequency k+1 has absolute value k+1, its coefficient is 1, and all frequencies are odd. So (3) defines a monic polynomial R of degree k-1 with odd parity and a monic polynomial T of degree k with even parity.

*Signs.* On the arc Q = (1-rho) cos th + i (1+rho) sin th. This runs along a half ellipse from the positive to the negative real axis. Its argument phi increases strictly from 0 to pi, since d(phi)/d(th) = Re((s + rho/s)/(s - rho/s)) = (1 - rho^2)/|Q|^2 > 0. So R has zeros at the points x_j = 2 cos th_j with k phi(th_j) = j pi, 1 <= j <= k-1. These are k-1 different points x_1 > x_2 > ... > x_(k-1), hence all zeros of R, and they are simple. At th_j we have Q^k = (-1)^j |Q|^k, so T(x_j) = (-1)^j |Q|^k and has the sign (-1)^j. Hence:

(I) R is monic of degree k-1 with simple real zeros x_1 > ... > x_(k-1), and T(x_j) has the sign (-1)^j.

*Reconstruction.* Let (T,R) be a monic pair of degrees (h,h-1), h >= 2, with the parities of their degrees, that satisfies (I) with h in place of k. The recursion T = xR - v W with W monic of degree h-2 determines v and W uniquely from (T,R), if they exist: v is the coefficient of x^(h-2) in xR - T. Partial fractions and parity give T/R = x - sum over j of c_j/(x - x_j) with -c_j = T(x_j)/R'(x_j). The sign of R'(x_j) is (-1)^(j-1), so c_j > 0. Hence v = sum c_j > 0, and W = (1/v) R sum c_j/(x - x_j) is monic of degree h-2 with the right parity. We have W(x_j) = (c_j/v) R'(x_j), with sign (-1)^(j-1). So W has a zero y_j in (x_(j+1),x_j) for 1 <= j <= h-2. These are all its zeros, they are simple, and R(y_j) has the sign (-1)^j. So (R,W) satisfies (I) with h-1. By induction down to the pair (x,1) all links are positive and uniquely determined. This proves existence and uniqueness.

*Regularity.* Let V be the affine space of pairs (T,R) of monic polynomials of degrees k, k-1 with even and odd parity. Its dimension is k/2 + (k/2 - 1) = k-1. The map v -> (q_k,q_(k-1)) from (0,inf)^(k-1) to V has a left inverse near its image, given by the successive formulas for v and W above. These are rational with denominators v_j, which are not 0, hence smooth. So the derivative of the map is injective, and it is bijective by equality of dimensions. The map (T,R) -> T - (d/s) R is affine. If a tangent vector (T',R') has T' - (d/s) R' = 0, then s T'(x) = d R'(x). The right side is invariant under s -> 1/s, so (s - 1/s) T'(x) = 0, thus T' = 0 and R' = 0. So this map has injective derivative. For tangent vectors, T' has degree at most k-2 and R' at most k-3, so the terms s^k and s^(-k) do not occur in T' - (d/s)R'. Multiplication by b^k s^k turns this into a change of the coefficients of t^1,...,t^(k-1) of p_k only. This is a space of dimension k-1, so the derivative is bijective. Altogether DF is nonsingular at every v > 0 for this order. QED

By 1.2, exactly one critical profile, with nonsingular Jacobian, also belongs to the following orders. For b < 1 to (b,...,b,b^(1-k)) (inversion of the order with 1/b), and for c > 1 to (c^(1-k),c,...,c) (reversal).

## 2. Proof of Theorem 1

**2.1 Local charts.** For a monic polynomial f of degree k near (t-1)^k put P = f(0), and let L(P) be L° with a_k replaced by P a_k. The polynomial p_k of the chain (L(P),u_L) has constant coefficient P. At P = 1, u_L = u_L° its other coefficients have a nonsingular derivative in u_L. By the analytic implicit function theorem there is an analytic map f -> U_L(f) near (t-1)^k with U_L((t-1)^k) = u_L°, such that u_L = U_L(f) is the only profile near u_L° for which the chain (L(f(0)),u_L) has polynomial f. In the same way, for monic f of degree l near (t-1)^l let R[f] be R° with its first entry multiplied by f(0), and let U_R(f) be the profile near u_R° for which (R[f],U_R(f)) has polynomial f. Let L'_f(t) be the polynomial of (L(f(0)),U_L(f)) without its last coordinate, and R'_f(t) the polynomial of (R[f],U_R(f)) without its first coordinate. They are monic of degrees k-1 and l-1, and their coefficients are analytic in f. By Lemma A

    kappa = L'_f(1) R'_h(1) > 0   at f = (t-1)^k, h = (t-1)^l.                    (4)

**2.2 Scaled equation.** Let g and h be monic polynomials in w of degrees k and l, with coefficients g_j (j < k) and h_j (j < l), and let e be a real number near 0. Put

    f_L(t) = sum over j <= k of g_j e^(k-j) (t-1)^j,   f_R(t) = sum over j <= l of h_j e^(l-j) (t-1)^j,   g_k = h_l = 1.

They are polynomial in (e,g,h), equal (t-1)^k and (t-1)^l at e = 0, and f_L(1 + e w) = e^k g(w), f_R(1 + e w) = e^l h(w). For g, h in a bounded set and small e they lie in the domains of the charts. Define

    E(e,g,h)(w) = g(w) h(w) - w^n - (1 + e w) L'_(f_L)(1 + e w) R'_(f_R)(1 + e w).

The last term has degree at most 1 + (k-1) + (l-1) = n-1 in w, and gh is monic of degree n. So E is a polynomial of degree at most n-1 in w, with n coefficients that are analytic in (e,g,h). There are n unknown coefficients in (g,h).

**2.3 What a zero of E means.** Let e > 0 and E(e,g,h) = 0. Multiply by e^n and write t = 1 + e w. Then

    f_L(t) f_R(t) - e^n t L'_(f_L)(t) R'_(f_R)(t) = (t-1)^n.                       (5)

At t = 0 this gives f_L(0) f_R(0) = 1. With P = f_L(0) we get L(P) = L° with a_k multiplied by P, and R[f_R] = R° with first entry divided by P. So the joined order is a(P). By (1) and (5) the profile

    u = (U_L(f_L), e^n, U_R(f_R))                                                 (6)

is critical for a(P). For small e it is positive, since u_L° and u_R° are positive and e^n > 0.

**2.4 Solutions.** At e = 0 the equation E = 0 is g h = w^n + kappa. Since kappa > 0 and n = 2m, the zeros of w^n + kappa are simple and not real. They are K exp(+-i(2j-1)pi/n), 1 <= j <= m, with K = kappa^(1/n). For an i-element subset B of {1,...,m} let g_B be the monic polynomial with zeros K exp(+-i(2j-1)pi/n), j in B, and h_B the one with the remaining zeros. They are real, of degrees k and l, and g_B h_B = w^n + kappa. The derivative of E in (g,h) at (0,g_B,h_B) is (g',h') -> g' h_B + g_B h' with deg g' < k, deg h' < l. (At e = 0 the last term of E is the constant kappa for all g, h.) If the image is 0 then g_B divides g' h_B. As g_B and h_B have no common zero, g_B divides g', so g' = 0 and then h' = 0. So the derivative is bijective. The implicit function theorem gives an analytic curve (g_B(e),h_B(e)) with E = 0 for |e| < e_0, equal to (g_B,h_B) at e = 0. There are finitely many B, so e_0 can be chosen for all of them.

**2.5 The prefix product along a branch.** Let P_B(e) = f_L(0) on the branch B. Since k is even,

    P_B(e) = sum over j <= k of g_j e^(k-j) (-1)^j = 1 - e g_(k-1) + O(e^2) = 1 + s_B e + O(e^2),
    s_B = sum of the zeros of g_B = 2K sum over j in B of cos((2j-1)pi/n).

There are N(m,i) subsets with s_B < 0. The map j -> m+1-j changes the sign of cos((2j-1)pi/(2m)), so there are also N(m,i) subsets with s_B > 0. After decreasing e_0, P_B'(e) is not 0 on [0,e_0] whenever s_B is not 0. For s_B < 0 the function P_B maps (0,e_0) onto an interval (1-eps_B,1). Let eps be the smallest eps_B. For each P in (1-eps,1) and each B with s_B < 0 there is one e in (0,e_0) with P_B(e) = P, and (6) gives a positive critical profile of a(P). For P > 1 use the subsets with s_B > 0.

**2.6 The profiles are different.** Let the profiles of B and B' for the same P be equal. Their k-th links agree, so the values of e agree. The first k-1 links and the order agree, so f_L agrees, and then g_B(e) = g_(B')(e) since e > 0. The polynomials g_B and g_(B') at e = 0 are different for different B and B'. By continuity g_B(e) and g_(B')(e) are different for all e in [0,e_0] after decreasing e_0. So B = B'.

**2.7 The profiles are regular.** Fix a branch B with s_B not 0, a value e in (0,e_0), P = P_B(e), and let u be the profile (6). Let u' be a vector with DF_(a(P))(u) u' = 0. We show u' = 0. Near u, for the fixed order a(P), the coordinates (u_L,u_k,u_R) correspond smoothly and with smooth inverse to triples (f_L,e,f_R) with f_L(0) = P and f_R(0) = 1/P, by the charts and u_k = e^n, e > 0. For e > 0 these correspond in the same way to triples (g,e,h) with f_L(0) = P and f_R(0) = 1/P. Let (g',e',h') be the image of u'. By (1) the polynomial of the chain satisfies p_n(1 + e w) - (e w)^n = e^n E(e,g,h)(w) on this set. The left side has derivative 0 in the direction u' at fixed t = 1 + ew. Since E = 0 at the point, the derivative of E in the direction (g',e',h') is 0. The derivative of E in (g,h) is invertible along the branch for small e, by continuity. So (g',h') = e' (dg_B/de, dh_B/de). Hence the derivative of f_L(0) in this direction is e' P_B'(e). It is 0, because f_L(0) = P is fixed. Since P_B'(e) is not 0, e' = 0. Then g' = 0 and h' = 0, so u' = 0. This proves Theorem 1. QED

In the step "derivative 0 at fixed t" we used that the polynomial identity in w can be written as an identity in t, namely p_n(t) - (t-1)^n = e^n E(e,g,h)((t-1)/e). Differentiating the right side where E = 0 as a polynomial leaves e^n times the derivative of E.

## 3. Proof of Theorem 2

Take 0 < b < 1 < c, k = 2i, l = n-k and

    L° = (b,...,b,b^(1-k)),    R° = (c^(1-l),c,...,c).

By Lemma B and the remark after it, both have a positive critical profile with nonsingular Jacobian. So Theorem 1 applies. For P < 1 the even prefix products of a(P) are b^(2j) < 1 for 2j < k, then P < 1 at k, and P (c^(1-l)/P) c^(2j-1) = c^(2j-l) < 1 at k + 2j with 0 < 2j < l. So a(P) is admissible with S empty. Only the identity has no descent, so A_m(S) = 1. By Theorem 1 the order a(P) has at least N(m,i) regular positive critical profiles for P in (1-eps,1). By the implicit function theorem each of these finitely many different regular profiles moves continuously with the order, so the same lower bound holds for all orders of product 1 in a neighborhood of a(P). S stays empty nearby. This gives the open set.

*The numbers N(m,i).* Put c_j = cos((2j-1)pi/(2m)). For i = 1, c_j < 0 holds exactly for 2j-1 > m, that is for floor(m/2) indices. For the general bound consider the i-subsets that contain exactly one of the indices 1 and m. They form C(m-2,i-1) pairs, where the two members of a pair differ by exchanging 1 and m. The two sums differ by c_1 - c_m = 2c_1 > 0, so at most one of them is 0. Hence at least C(m-2,i-1) of the i-subsets have a nonzero sum. By the symmetry j -> m+1-j exactly half of all i-subsets with nonzero sum have a negative sum. So N(m,i) >= C(m-2,i-1)/2. For i = floor(m/2), C(m-2,i-1) is the largest of the m-1 binomial coefficients C(m-2,.), whose sum is 2^(m-2). Therefore C(m-2,i-1) >= 2^(m-2)/(m-1). QED

## 4. Proof of Theorem 3

Let m >= 4 and let D be the set of admissible orders with S empty. In the coordinates log a_j it is given by one linear equation and m-1 strict linear inequalities. So it is convex and connected. Let X be the set of pairs (a,u) with a in D and u > 0 critical for a, and let pr: X -> D be the projection.

*pr is proper.* Let (a^(r),u^(r)) be in X with a^(r) -> a in D. The coefficient of t^(n-1) in p_n is sum a_j - sum u_j = -n. So the u^(r) are bounded, and a subsequence converges to some u >= 0 that is critical for a. Suppose u_k = 0 for some k. By (1) (t-1)^n = p_k r_(k+1), so p_k = (t-1)^k. Its constant coefficient a_1...a_k is positive, so k is even, and it equals 1. This contradicts a in D. So u > 0 and the limit is in X.

Suppose that all critical profiles u > 0 of all orders in D are regular. Then pr is a local homeomorphism by the implicit function theorem. A proper local homeomorphism between these locally compact spaces has finite fibers, and the number of points in the fibers is locally constant. Since D is connected, the number is constant on D. The order (c^(1-n),c,...,c) with c > 1 has even prefix products c^(2j-n) < 1 for 2j < n, so it is in D, and by Lemma B it has exactly one critical profile. The orders of Theorem 2 with i = 1 are in D and have at least floor(m/2) >= 2. This is a contradiction. QED

## 5. Theorem 4: exact certificates

The centres are stored with 200 digits in `certificate.json`. The checker does not repeat the search.

*Certified profiles.* For a centre c > 0 write u_j = c_j(1 + x_j) with |x_j| <= R = 10^(-60). Let G(x) = F_a(u(x)) - F*, where F* is the coefficient list of (t-1)^n. Let Y be a fixed rational matrix and T(x) = x - Y G(x). If q is an upper bound of the maximal absolute row sum of I - Y DG(x) over the box, q < 1, and |Y G(0)| + q R < R in the maximum norm, then T maps the box into itself and is a contraction by the mean value inequality on the convex box. So T has exactly one fixed point in the box. Y is invertible, because I - Y DG has norm below 1 and thus Y DG is invertible. The fixed point is therefore the only zero of G in the box. DG = DF_a diag(c) is nonsingular on the whole box, and u > 0 there since R < 1. The checker bounds q and Y G(0) by interval arithmetic on integers scaled by 10^420, with each division rounded outward. The entries of DF_a come from dp_n/du_k = -t p_(k-1) r_(k+2). The sign of det DF_a is constant on the box because it does not vanish there. It is computed exactly at the centre. Two boxes are disjoint if |c_j - d_j| > 2R(c_j + d_j) for some j.

This proves (a), (c) and (d). The descent sets and the numbers A_m(S) are found by exact products and by listing all permutations.

*Singular profile (b).* The recursion (1.1) can be inverted. From p_n = (t-1)^n and a monic p_(n-1) with p_(n-1)(0) not 0 one gets a_n = p_n(0)/p_(n-1)(0), and u_(n-1) p_(n-2) = ((t + a_n) p_(n-1) - p_n)/t, where u_(n-1) is the leading coefficient of the right side. Repeating this gives a and u as rational functions of the coefficients of p_(n-1). Take the two rational polynomials p_7 listed in `verify.py` (claim 2) and the segment between them with parameter y in [0,1]. All a_j, u_j and the three numbers a_1...a_(2i) - 1 are rational functions of y with rational coefficients. The checker counts real roots exactly and finds no zero of any numerator or denominator in [0,1]. So all a_j and u_j stay positive, as they are at y = 0 and y = 1, and S = {1,2,3} is constant. The function det DF_(a(y))(u(y)) is continuous. It is positive at y = 0 and negative at y = 1, by exact evaluation. So it vanishes for some y in (0,1), and there the order is admissible and the profile is critical, positive and singular. QED

## 6. Relation to the proposal note, and what stays open

The proposal note (DelicateNorman, commit 88fe475, proof.md) proves that the Brouwer degree is (-1)^(1+|S|) A_m(S), and that the claim holds for m = 1, 2. It poses the question answered here. The note warns that profiles of opposite sign could cancel. Theorem 4(a) shows that this does happen. The solvable block of Lemma B is the family of section 5 of the note. The proof is repeated here in our notation so that this text is complete. The splitting at a zero link is also in the note (section 6), where only the signed count is computed, for targets with simple roots. New here are the count of branches at the critical target itself, the failure for every m >= 4, the exponential lower bound, the singular profiles, and the certified examples.

*Remark (depends on the degree theorem of the note).* All certified near-wall profiles in Theorem 4(c),(d) have the sign -1 of the degree, and the degree is -1. So the other critical profiles of these orders have total local degree +3 and +8.

*Open.* The case m = 3 (n = 6) is not decided here. Theorem 1 gives only N(3,1) = N(3,2) = 1 there, which is no contradiction. In numerical searches (listed in `log.md`) no singular positive critical profile with n = 6 was found. This is evidence, not a proof. For m >= 4 the exact number of critical profiles as a function of the order is also open.
E
grep -n ";" proof.md README.md 2>/dev/null | head; date -u

description:
Write the full proof document
````

### TOOL RESULT  2026-12-29T18:57:03

````
Tue Dec 29 18:57:03 UTC 2026
````

### TOOL CALL Bash  2026-12-29T18:57:30

````
command:
cd /WORK/PC-9014026/out; cat > src/random_blocks.py <<'E'
# independent test of the splitting theorem: random blocks, both sides of the wall, plain multistart on the full chain (no branch prediction used)
import numpy as np, sys
from math import comb
from scipy.optimize import least_squares
n,i,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); k=2*i; rng=np.random.default_rng(seed)
def pj(a,u):
    N=len(a); m=max(N-1,0); p0=np.array([1.]);p1=np.array([a[0],1.]);d0=np.zeros((m,1));d1=np.zeros((m,2))
    for j in range(1,N):
        q=np.zeros(j+2);q[1:]+=p1;q[:-1]+=a[j]*p1;q[1:1+len(p0)]-=u[j-1]*p0
        d=np.zeros((m,j+2));d[:,1:]+=d1;d[:,:-1]+=a[j]*d1;d[:,1:1+len(p0)]-=u[j-1]*d0;d[j-1,1:1+len(p0)]-=p0
        p0,p1,d0,d1=p1,q,d1,d
    return p1,d1
def sols(a,T,small=None):
    N=len(a);t=np.array([comb(N,r)*(-1.)**(N-r) for r in range(N+1)]);out=[]
    for _ in range(T):
        z=np.log(rng.dirichlet(np.ones(N-1))*(sum(a)+N)+1e-9)
        if small is not None: z[small]=rng.uniform(-32,1)
        ok=False
        for it in range(80):
            u=np.exp(z);p,d=pj(a,u);F=(p-t)[1:N];J=(d[:,1:N]*u[:,None]).T;s=np.abs(J).max(0)+1e-300
            try: st=-np.linalg.solve(J/s,F)/s
            except np.linalg.LinAlgError: break
            m=np.abs(st).max()
            if not np.isfinite(m):break
            z=np.clip(z+st*min(1,1/m),-45,8)
            if m<1e-7: ok=True;break
        if ok and np.abs(F).max()<1e-9*(1+max(a))**2 and z.min()>-44 and not any(np.abs(z-w).max()<1e-3 for w,_ in out): out.append((z,np.sign(np.linalg.det(J/s))))
    return out
def rand(N):
    l=rng.normal(size=N)*.7; return np.exp(l-l.mean())
L,R=rand(k),rand(n-k)
cs=[np.cos((2*j-1)*np.pi/n) for j in range(1,n//2+1)]
import itertools
Nmi=sum(1 for B in itertools.combinations(cs,i) if sum(B)<-1e-12); nb=len(sols(L,60))*len(sols(R,150)) if k>2 else len(sols(R,150))
for P in (0.93,1/0.93):
    a=np.concatenate([L,R]);a[k-1]*=P;a[k]/=P;S=sols(a,1500,k-1)
    print('n',n,'i',i,'seed',seed,'P %.3f'%P,'block profile pairs',nb,'N(m,i)',Nmi,'near-wall profiles (link<1e-4)',sum(z[k-1]<np.log(1e-4) for z,_ in S),'all found',len(S),'signs',int(sum(s>0 for _,s in S)),int(sum(s<0 for _,s in S)),flush=True)
E
export OMP_NUM_THREADS=1; for c in "6 1 1" "6 1 2" "8 1 1" "8 1 2" "8 1 3" "8 2 1" "8 2 2" "8 2 3" "8 3 4"; do timeout 110 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1 & done; wait; cat runs/random_blocks_*.log; date -u

description:
Test the splitting theorem on random blocks independently

timeout:
120000
````

### TOOL RESULT  2026-12-29T18:57:55

````
[1]   Done                    timeout 110 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1
[2]   Done                    timeout 110 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1
[3]   Done                    timeout 110 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1
[4]   Done                    timeout 110 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1
[5]   Done                    timeout 110 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1
[6]   Done                    timeout 110 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1
[7]   Done                    timeout 110 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1
[8]-  Done                    timeout 110 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1
[9]+  Done                    timeout 110 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1
/WORK/PC-9014026/out/src/random_blocks.py:25: RuntimeWarning: divide by zero encountered in scalar divide
  z=np.clip(z+st*min(1,1/m),-45,8)
n 6 i 1 seed 1 P 0.930 block profile pairs 1 N(m,i) 1 near-wall profiles (link<1e-4) 1 all found 1 signs 0 1
n 6 i 1 seed 1 P 1.075 block profile pairs 1 N(m,i) 1 near-wall profiles (link<1e-4) 1 all found 2 signs 2 0
/WORK/PC-9014026/out/src/random_blocks.py:25: RuntimeWarning: divide by zero encountered in scalar divide
  z=np.clip(z+st*min(1,1/m),-45,8)
n 6 i 1 seed 2 P 0.930 block profile pairs 1 N(m,i) 1 near-wall profiles (link<1e-4) 1 all found 1 signs 0 1
n 6 i 1 seed 2 P 1.075 block profile pairs 1 N(m,i) 1 near-wall profiles (link<1e-4) 1 all found 2 signs 2 0
/WORK/PC-9014026/out/src/random_blocks.py:25: RuntimeWarning: divide by zero encountered in scalar divide
  z=np.clip(z+st*min(1,1/m),-45,8)
n 8 i 1 seed 1 P 0.930 block profile pairs 2 N(m,i) 2 near-wall profiles (link<1e-4) 1 all found 1 signs 1 0
n 8 i 1 seed 1 P 1.075 block profile pairs 2 N(m,i) 2 near-wall profiles (link<1e-4) 4 all found 6 signs 1 5
n 8 i 1 seed 2 P 0.930 block profile pairs 1 N(m,i) 2 near-wall profiles (link<1e-4) 0 all found 0 signs 0 0
/WORK/PC-9014026/out/src/random_blocks.py:25: RuntimeWarning: divide by zero encountered in scalar divide
  z=np.clip(z+st*min(1,1/m),-45,8)
n 8 i 1 seed 2 P 1.075 block profile pairs 1 N(m,i) 2 near-wall profiles (link<1e-4) 0 all found 3 signs 2 1
/WORK/PC-9014026/out/src/random_blocks.py:25: RuntimeWarning: divide by zero encountered in scalar divide
  z=np.clip(z+st*min(1,1/m),-45,8)
n 8 i 1 seed 3 P 0.930 block profile pairs 1 N(m,i) 2 near-wall profiles (link<1e-4) 1 all found 2 signs 0 2
n 8 i 1 seed 3 P 1.075 block profile pairs 1 N(m,i) 2 near-wall profiles (link<1e-4) 0 all found 0 signs 0 0
/WORK/PC-9014026/out/src/random_blocks.py:25: RuntimeWarning: divide by zero encountered in scalar divide
  z=np.clip(z+st*min(1,1/m),-45,8)
n 8 i 2 seed 1 P 0.930 block profile pairs 1 N(m,i) 2 near-wall profiles (link<1e-4) 0 all found 0 signs 0 0
n 8 i 2 seed 1 P 1.075 block profile pairs 1 N(m,i) 2 near-wall profiles (link<1e-4) 0 all found 0 signs 0 0
/WORK/PC-9014026/out/src/random_blocks.py:25: RuntimeWarning: divide by zero encountered in scalar divide
  z=np.clip(z+st*min(1,1/m),-45,8)
n 8 i 2 seed 2 P 0.930 block profile pairs 1 N(m,i) 2 near-wall profiles (link<1e-4) 0 all found 1 signs 0 1
n 8 i 2 seed 2 P 1.075 block profile pairs 1 N(m,i) 2 near-wall profiles (link<1e-4) 1 all found 1 signs 1 0
n 8 i 2 seed 3 P 0.930 block profile pairs 1 N(m,i) 2 near-wall profiles (link<1e-4) 0 all found 0 signs 0 0
n 8 i 2 seed 3 P 1.075 block profile pairs 1 N(m,i) 2 near-wall profiles (link<1e-4) 0 all found 0 signs 0 0
/WORK/PC-9014026/out/src/random_blocks.py:25: RuntimeWarning: divide by zero encountered in scalar divide
  z=
[... 277 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:58:10

````
command:
cd /WORK/PC-9014026/out; rm -f runs/random_blocks_*.log src/random_blocks.py
python3 - <<'E'
s=open('src/branch_search.py').read()
s=s.replace("# near-wall branches:","# test of the splitting theorem on RANDOM blocks (args n i eps seed, eps<0 means P>1). near-wall branches:")
s=s.replace("def orders(P): return [1/b]*(k-1)+[b**(k-1)*P]+[b**(1-l)/P]+[b]*(l-1)",
"""import random; rs=random.Random(int(sys.argv[4]))
def rblock(N):
    x=[mp.mpf(rs.randint(2,30))/10 for _ in range(N-1)]; return x+[1/mp.fprod(x)]
L0,R0=rblock(k),rblock(l)
def orders(P): return L0[:-1]+[L0[-1]*P]+[R0[0]/P]+R0[1:]""")
s=s.replace("if s>-mp.mpf(10)**-20: continue","if s*mp.log(P)<mp.mpf(10)**-20: continue")
s=s.replace("aL=[1/b]*(k-1)+[b**(k-1)*PL]; aR=[b**(1-l)*PR]+[b]*(l-1)","aL=L0[:-1]+[L0[-1]*PL]; aR=[R0[0]*PR]+R0[1:]")
i0=s.index("D=[max(abs(mp.log"); s=s[:i0]+'''res_=[max(abs(x-y) for x,y in zip(poly(aP,u),binom(n))) for u in prof]
def det_sign(u):
    base=poly(aP,u); J=mp.matrix(n-1,n-1)
    for c in range(n-1):
        v=u[:]; v[c]+=1; pv=poly(aP,v)
        for q in range(1,n): J[q-1,c]=pv[q]-base[q]
    return int(mp.sign(mp.det(J)))
D=[max(abs(mp.log(x/y)) for x,y in zip(p,q)) for p,q in itertools.combinations(prof,2)]
exp=sum(1 for B in itertools.combinations(range(1,m+1),i) if sum(mp.cos((2*j-1)*mp.pi/n) for j in B)*mp.log(P)>mp.mpf(10)**-20)
print('RESULT n',n,'i',i,'seed',sys.argv[4],'P',mp.nstr(P,6),'kappa',mp.nstr(kap,5),'expected',exp,'confirmed on the full chain',sum(r<mp.mpf(10)**-40 and min(u)>0 for r,u in zip(res_,prof)),'min log-dist',mp.nstr(min(D),3) if D else None,'det signs',[det_sign(u) for u in prof])
'''
open('src/random_blocks.py','w').write(s)
E
i=0; for c in "6 1 0.001 1" "6 2 -0.001 2" "8 1 0.001 3" "8 1 -0.001 4" "8 2 0.001 5" "8 2 -0.001 6" "8 3 0.001 7" "10 2 0.001 8" "10 2 -0.001 9" "10 3 0.0005 10" "8 2 0.001 11" "8 1 -0.001 12"; do timeout 55 python3 -I src/random_blocks.py $c > "runs/random_blocks_${c// /_}.log" 2>&1 & done; wait 2>/dev/null; for f in runs/random_blocks_*.log; do tail -n 1 "$f" | cut -c1-230; done

description:
Confirm predicted branches for random blocks on both wall sides

timeout:
70000
````

### TOOL RESULT  2026-12-29T18:58:12

````
RESULT n 10 i 2 seed 9 P 1.001 kappa 0.057754 expected 4 confirmed on the full chain 4 min log-dist 4.8 det signs [1, 1, 1, 1]
RESULT n 10 i 2 seed 8 P 0.999 kappa 0.0014024 expected 4 confirmed on the full chain 4 min log-dist 4.74 det signs [1, 1, 1, 1]
RESULT n 10 i 3 seed 10 P 0.9995 kappa 0.52937 expected 4 confirmed on the full chain 4 min log-dist 4.81 det signs [1, 1, 1, 1]
RESULT n 6 i 1 seed 1 P 0.999 kappa 2.3298 expected 1 confirmed on the full chain 1 min log-dist None det signs [1]
RESULT n 6 i 2 seed 2 P 1.001 kappa 16.774 expected 1 confirmed on the full chain 1 min log-dist None det signs [-1]
RESULT n 8 i 1 seed 12 P 1.001 kappa 0.1884 expected 2 confirmed on the full chain 2 min log-dist 7.06 det signs [1, 1]
RESULT n 8 i 1 seed 4 P 1.001 kappa 0.083935 expected 2 confirmed on the full chain 2 min log-dist 7.04 det signs [-1, -1]
RESULT n 8 i 1 seed 3 P 0.999 kappa 0.28304 expected 2 confirmed on the full chain 2 min log-dist 7.04 det signs [-1, -1]
RESULT n 8 i 2 seed 6 P 1.001 kappa 2.8734 expected 2 confirmed on the full chain 2 min log-dist 7.05 det signs [-1, -1]
RESULT n 8 i 2 seed 11 P 0.999 kappa 9.8078 expected 2 confirmed on the full chain 2 min log-dist 7.05 det signs [-1, -1]
RESULT n 8 i 2 seed 5 P 0.999 kappa 1.5923 expected 2 confirmed on the full chain 2 min log-dist 7.05 det signs [-1, -1]
RESULT n 8 i 3 seed 7 P 0.999 kappa 0.1198 expected 2 confirmed on the full chain 2 min log-dist 7.07 det signs [1, 1]
````

## ASSISTANT  2026-12-29T18:58:20

All 12 random-block tests match the prediction exactly, at n=6, 8 and 10 and on both sides of the wall. Now I'll finish the claim wording, README, log, sources and `summary.json`.

### TOOL CALL Bash  2026-12-29T18:58:55

````
command:
cd /WORK/PC-9014026/out; python3 - <<'E'
s=open('verify.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("claim(3, ok3, 'splitting theorem (proof.md, Theorem 1). Tested here: closed-form blocks exactly, and the predicted branch labels on 4+9 profiles')",
  "claim(3, ok3, 'tested: closed-form blocks exactly for k<=10, and the predicted branch labels on 4+9 certified profiles. The splitting theorem itself rests on proof.md, Theorem 1')")
r("claim(4, ok4, 'for every m>=4 a nonempty open set of orders with S empty, A_m(S)=1, has at least max_i N(m,i)>=2 regular critical profiles (proof.md, Theorem 2). Tested here: N(m,i), its symmetry and lower bounds for m<=12')",
  "claim(4, ok4, 'tested: N(m,1)=floor(m/2), symmetry and N(m,i)>=C(m-2,i-1)/2 for m<=12. That orders with S empty and at least N(m,i) regular profiles exist for every m>=4 rests on proof.md, Theorem 2')")
r("claim(5, ok5, 'for every m>=4 some admissible order with S empty has a critical profile u>0 with det DF=0 (proof.md, Theorem 3). Tested here: both orders joined in the proof have S empty for m<=8')",
  "claim(5, ok5, 'tested: the two orders joined in the proof both have S empty for m<=8. That a singular critical profile exists for every m>=4 rests on proof.md, Theorem 3')")
r("near[name] = r\n","near[name] = r\n    if r is None: ok3 = False; print(name, 'blocks do not match'); continue\n")
open('verify.py','w').write(s)
E
mkdir -p runs; cp ../runs/br_10_2_0.01.* ../runs/br_12_3_0.001.* ../runs/sing_*.log ../runs/wallpts_*.log runs/ 2>/dev/null
cat ../runs/wall8_1.log ../runs/walk6_2.log 2>/dev/null | head -5 | cut -c1-200
for s in 1 2 3; do python3 -I src/det_factor_slice.py 6 $s 130 > runs/det_factor_6_$s.log; done
T=$(date -u '+%Y-%m-%d %H:%M'); cat >> log.md <<E
- 2026-12-29 18:29 UTC. Work session started. Public issue search: no issue names the problem.
- 2026-12-29 18:35 UTC. Expansion near an order whose prefix product is one. Extra critical profiles correspond to subsets of the 2m-th roots of -1. This gives a proof for every m >= 4.
- 2026-12-29 18:43 UTC. Case n=6. The Jacobian determinant on the manifold of critical chains does not contain the wall factor on random slices over a finite field (runs/det_factor_6_*.log). Searches for singular chains (800 random starts, runs/sing_6_*.log) found none. Searches for positive chains on the wall found only chains whose link tends to zero (500 starts, runs/wallpts_6_*.log). At n=8 the same programs find examples. So n=6 stays undecided. A proof would need the sign of a determinant numerator of degree 24 on slices, in five parameters. Dropped.
- 2026-12-29 18:51 UTC. Two attempts to follow the branches failed for numerical reasons (stiff equations, too few digits). The scaled equations with 110 digits work. n=12 gives 9 profiles, n=10 gives 4, as predicted.
- 2026-12-29 18:53 UTC. Certificate with 200-digit centres written. Checker written. All claims pass in 3 seconds.
- 2026-12-29 18:55 UTC. Repeated search: public issues, proposal thread, the proposer's repository (one commit), citing papers of math/0204155, three web searches. No count and no refutation found.
- 2026-12-29 18:57 UTC. Proof written. A plain double precision multistart test on random blocks was inconclusive, because it missed solutions that must exist. It was replaced by src/random_blocks.py.
- $T UTC. Splitting theorem tested on 12 random pairs of blocks (n=6, 8, 10, both sides of the wall). Every predicted profile was confirmed on the full chain with 110 digits.
E
cat >> sources.md <<'E'
- https://github.com/DelicateNorman/gyroscopic-chain-count (commit list). Took that the repository still has one commit.
- Physics Commons proposal issue 14026 (statement and thread). Took the question, its definitions and the list of known results.
E
cat > README.md <<'E'
# Descents do not count the critical couplings of a gyroscopic chain

**Question** (Physics Commons proposal 14026). For n = 2m and a fixed order a_1,...,a_n > 0 of product 1, are there always exactly A_m(S) profiles u > 0 with p_n = (t-1)^n, all with nonsingular Jacobian? Here S records which even prefix products exceed one, and A_m(S) counts permutations of 1..m with descent set S.

**Answer: no.** Both parts of the claim are false, for every m >= 4.

## Claims

1. For n = 8 and a = (2,4,1/4,1,2,2,1/4,1/2) we have S = {1,2,3} and A_4(S) = 1, but there are at least three critical profiles u > 0. Their Jacobian signs are +, +, -. (Exact certificate.)
2. Some admissible order with n = 8 and S = {1,2,3} has a critical profile u > 0 with singular Jacobian. (Exact sign change on a rational segment.)
3. Splitting theorem. Join two blocks of even sizes 2i and n-2i, each of product 1 and with a regular critical profile, and move the prefix product P slightly away from 1. On each side of P = 1 there are at least N(m,i) regular critical profiles. N(m,i) is the number of i-subsets of the m numbers cos((2j-1)pi/(2m)) with negative sum. (Proof.)
4. For every m >= 4 there is a nonempty open set of orders with S empty, so A_m(S) = 1, and at least N(m,i) regular critical profiles. N(m,1) = floor(m/2) >= 2. For i = floor(m/2) the number is at least 2^(m-2)/(2(m-1)), so it grows exponentially. (Proof.)
5. For every m >= 4 there is an admissible order with S empty that has a singular critical profile u > 0. (Proof.)
6. Explicit orders with S empty and A_m(S) = 1: at least 4 critical profiles for n = 10 and at least 9 for n = 12. (Exact certificate.)

Claim 1 alone settles the question.

## Reproduce

    python3 -I verify.py

It needs mpmath and sympy and runs in a few seconds. It exits with 0 only if every claim line and the four negative controls pass. Claims 1, 2 and 6 are complete computer checks in exact or outward rounded arithmetic. Claims 3, 4 and 5 are theorems. Their proofs are in `proof.md`, and the checker tests only the ingredients named in each line. The decimal values it prints are rounded for reading and are not enclosures.

## Files

`proof.md` (statements and proofs), `verify.py`, `check_output.txt`, `certificate.json` (200-digit centres), `log.md`, `sources.md`, `src/` (search programs), `runs/` (their output).

## Closest earlier result

The proposal note by DelicateNorman (commit 88fe475) proves that the Brouwer degree is (-1)^(1+|S|) A_m(S) and that the claim holds for m = 1 and 2. It leaves the count and the regularity open and warns that profiles of opposite sign could cancel. New here: they do cancel, the count and the regularity fail for every m >= 4, and the excess is exponential in m. Our solvable block and the splitting at a zero link are also in that note. Our proofs are complete without it.

## What stays open

The case m = 3 (n = 6). Numerical searches found no violation there, which is not a proof. For m >= 4 the exact number of critical profiles for a given order is not determined.
E
python3 - <<'E'
import json
d={[setup field],"claim":"negative result",
"title":"No: for every m >= 4 critical profiles can outnumber A_m(S), and some are singular",
"open_part":"The full question: whether every admissible order has exactly A_m(S) critical profiles u > 0, all with nonsingular Jacobian. Both parts are disproved.",
"builds_on":"None. The question is proposal issue #14026, whose note is the closest earlier result.",
"result":"The claim is false. For $n=8$ and $a=(2,4,1/4,1,2,2,1/4,1/2)$ we have $S=\\{1,2,3\\}$ and $A_4(S)=1$, but an exact certificate gives at least three critical profiles $u>0$, with Jacobian signs +, +, -. The failure is general. For every $m\\ge4$ there is a nonempty open set of admissible orders with $S$ empty, so $A_m(S)=1$, that have at least $\\lfloor m/2\\rfloor\\ge2$ critical profiles with nonsingular Jacobian. Suitable orders have at least $2^{m-2}/(2(m-1))$ of them, so the excess grows exponentially. The mechanism is a splitting near an even prefix product of one, where profiles are labelled by subsets of the $2m$-th roots of $-1$ with nonzero sum. Regularity fails as well: for every $m\\ge4$ some admissible order with $S$ empty has a critical profile $u>0$ with $\\det DF_a(u)=0$. Explicit certified orders with $A_m(S)=1$ have at least 4 profiles for $n=10$ and at least 9 for $n=12$. The case $m=3$ stays open.",
"checker_note":"verify.py proves the explicit examples (n = 8, 10, 12 and the singular profile at n = 8) with exact rational or outward rounded interval arithmetic from stored centres, without repeating the search, and rejects four negative controls. The theorems for all m >= 4 are proved in proof.md, and the checker tests their ingredients.",
"sources":[
"DelicateNorman, Critical couplings in a gyroscopic chain, https://github.com/DelicateNorman/gyroscopic-chain-count/blob/88fe475446c5fc682056bcc2fa4b86fdce937de0/proof.md, definitions, open question, degree theorem, solvable family, wall crossing, cases m = 1 and 2",
"DelicateNorman, audit.md in the same repository, https://github.com/DelicateNorman/gyroscopic-chain-count/blob/88fe475446c5fc682056bcc2fa4b86fdce937de0/audit.md, the authors' account of their literature search",
"Coussement, Kuijlaars, Van Assche, arXiv math/0204155, https://arxiv.org/abs/math/0204155, Theorem 2.8, inverse spectral result for the same type of recurrence with other data (comparison only)",
"Gibson, arXiv math/0207041, https://arxiv.org/abs/math/0207041, abstract and selected passages, topology of isospectral tridiagonal matrices (comparison only)",
"Seyranian, Stoustrup, Kliem, On Gyroscopic Stabilization (1995), https://vbn.aau.dk/ws/files/52662209/zamp_1995.pdf, Theorem 2, sufficient condition for disjoint pairs (comparison only)"],
"software":"Python 3.12.9, mpmath 1.4.1, sympy 1.14.0, numpy 2.3.4 and scipy 1.16.3 (searches only)",
"notes":["Method: scale t = 1 + e w and the joining link as e^n near a prefix product of one, then apply the implicit function theorem to g h = w^n + kappa with kappa > 0.",
"kappa > 0 holds for all positive critical blocks, because the Hermitian matrix w^2 + A - w K stays positive semidefinite.",
"Hypotheses: exactly those of the question (order fixed, product 1, no even prefix product equal to 1).",
"The singular profiles for all m >= 4 follow from a covering argument on the connected set of orders with S empty.",
"Closest earlier result: the proposal note proves the Brouwer degree (-1)^(1+|S|) A_m(S) and the claim for m = 1, 2. New here: the count and the regularity both fail for every m >= 4, with an exponential excess.",
"Open: m = 3, where searches found no violation, and the exact number of profiles for m >= 4."],
[setup field]}
assert len(d["title"])<=110; json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
E
time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -E "CLAIM|CONTROLS|ALL" check_output.txt | cut -c1-200; grep -n ";" README.md proof.md log.md sources.md summary.json check_output.txt | head; grep -nE "notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]|user" -r . | grep -v "^./certificate" | head; ls -la . src runs | head -60; du -sh .

description:
Finalize claim wording and write the deliverables

timeout:
60000
````

### TOOL RESULT  2026-12-29T18:58:59

````
n 8 i 1 b 2 P 3/4 S=empty A 1 predicted sign -1 found 1 + 0 - 1 log10 link [-7.8]
n 8 i 1 b 2 P 9/10 S=empty A 1 predicted sign -1 found 3 + 1 - 2 log10 link [-11.2, -7.6, -2.4]
n 8 i 1 b 2 P 4/3 S={1} A 3 predicted sign 1 found 3 + 3 - 0 log10 link [-7.6, -5.3, -1.2]
starts ok 1759 of 2000
initial signed det: min 1.2492808524580434e-05 neg 0 of 100

real	0m2.682s
user	0m2.660s
sys	0m0.020s
exit 0
CLAIM 1: PASS  a=(2,4,1/4,1,2,2,1/4,1/2) has at least 3 critical profiles u>0 (Jacobian signs +,+,-), but A_4({1,2,3})=1
CLAIM 2: PASS  some admissible order with n=8 and S={1,2,3} has a critical profile u>0 with det DF=0 (sign change on an exact rational segment)
CLAIM 3: PASS  tested: closed-form blocks exactly for k<=10, and the predicted branch labels on 4+9 certified profiles. The splitting theorem itself rests on proof.md, Theorem 1
CLAIM 4: PASS  tested: N(m,1)=floor(m/2), symmetry and N(m,i)>=C(m-2,i-1)/2 for m<=12. That orders with S empty and at least N(m,i) regular profiles exist for every m>=4 rests on proof.md, Theorem 2
CLAIM 5: PASS  tested: the two orders joined in the proof both have S empty for m<=8. That a singular critical profile exists for every m>=4 rests on proof.md, Theorem 3
CLAIM 6: PASS  n=10: at least 4 regular critical profiles, n=12: at least 9, in explicit orders with S empty and A_m(S)=1
CONTROLS: PASS
ALL CLAIMS PASS
.:
total 112
drwxrwxr-x 4 user user  4096 Dec 29 18:58 .
drwxrwxr-x 8 user user  4096 Dec 29 18:32 ..
-rw-rw-r-- 1 user user  3053 Dec 29 18:58 README.md
-rw-rw-r-- 1 user user 32641 Dec 29 18:53 certificate.json
-rw-rw-r-- 1 user user  3539 Dec 29 18:58 check_output.txt
-rw-rw-r-- 1 user user  2686 Dec 29 18:58 log.md
-rw-rw-r-- 1 user user 22880 Dec 29 18:57 proof.md
-rw-rw-r-- 1 user user  3752 Dec 29 18:58 summary.json
drwxrwxr-x 2 user user  4096 Dec 29 18:58 runs
-rw-rw-r-- 1 user user  1784 Dec 29 18:58 sources.md
drwxrwxr-x 2 user user  4096 Dec 29 18:58 src
-rw-rw-r-- 1 user user 17754 Dec 29 18:58 verify.py

runs:
total 136
drwxrwxr-x 2 user user 4096 Dec 29 18:58 .
drwxrwxr-x 4 user user 4096 Dec 29 18:58 ..
-rw-rw-r-- 1 user user 2054 Dec 29 18:58 br_10_2_0.01.json
-rw-rw-r-- 1 user user  443 Dec 29 18:58 br_10_2_0.01.log
-rw-rw-r-- 1 user user 5593 Dec 29 18:58 br_12_3_0.001.json
-rw-rw-r-- 1 user user  865 Dec 29 18:58 br_12_3_0.001.log
-rw-rw-r-- 1 user user  979 Dec 29 18:58 det_factor_6_1.log
-rw-rw-r-- 1 user user 1140 Dec 29 18:58 det_factor_6_2.log
-rw-rw-r-- 1 user user  913 Dec 29 18:58 det_factor_6_3.log
-rw-rw-r-- 1 user user  535 Dec 29 18:58 random_blocks_10_2_-0.001_9.log
-rw-rw-r-- 1 user user  548 Dec 29 18:58 random_blocks_10_2_0.001_8.log
-rw-rw-r-- 1 user user  558 Dec 29 18:58 random_blocks_10_3_0.0005_10.log
-rw-rw-r-- 1 user user  264 Dec 29 18:58 random_blocks_6_1_0.001_1.log
-rw-rw-r-- 1 user user  257 Dec 29 18:58 random_blocks_6_2_-0.001_2.log
-rw-rw-r-- 1 user user  361 Dec 29 18:58 random_blocks_8_1_-0.001_12.log
-rw-rw-r-- 1 user user  365 Dec 29 18:58 random_blocks_8_1_-0.001_4.log
-rw-rw-r-- 1 user user  364 Dec 29 18:58 random_blocks_8_1_0.001_3.log
-rw-rw-r-- 1 user user  368 Dec 29 18:58 random_blocks_8_2_-0.001_6.log
-rw-rw-r-- 1 user user  368 Dec 29 18:58 random_blocks_8_2_0.001_11.log
-rw-rw-r-- 1 user user  368 Dec 29 18:58 random_blocks_8_2_0.001_5.log
-rw-rw-r-- 1 user user  368 Dec 29 18:58 random_blocks_8_3_0.001_7.log
-rw-rw-r-- 1 user user   42 Dec 29 18:58 sing_4_200_1.log
-rw-rw-r-- 1 user user   42 Dec 29 18:58 sing_6_200_1.log
-rw-rw-r-- 1 user user   42 Dec 29 18:58 sing_6_200_2.log
-rw-rw-r-- 1 user user   42 Dec 29 18:58 sing_6_200_3.log
-rw-rw-r-- 1 user user   42 Dec 29 18:58 sing_6_200_4.log
-rw-rw-r-- 1 user user  220 Dec 29 18:58 sing_8_100_1.log
-rw-rw-r-- 1 user user   42 Dec 29 18:58 sing_8_100_2.log
-rw-rw-r-- 1 user user   31 Dec 29 18:58 wallpts_4_1.log
[... 671 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:59:10

````
command:
cd /WORK/PC-9014026; ls out/src; cat >> notes.md <<'E'
## Review list (self attack), done 18:59 UTC
- Bound directions: q and |Y G(0)| are upper bounds (mag of outward intervals), both needed as upper. Box from I.fr(1-R).l, I.fr(1+R).h outward. Only stored constants: R=1e-60, SC=1e420, both exact. Cosine signs by mpmath iv, zeros exact in cyclotomic ring.
- Printed numbers: decimals are for reading, README says so. Claims use integers and exact fractions only.
- PASS meaning: claims 3,4,5 lines name the tested part and say the theorem rests on proof.md.
- Lemma ends: k=2 in Lemma A/B ok (a=(b,1/b), u=b+1/b+2). b->1 excluded (product then equals 1 on walls). m=2,3 give N=1, consistent with known m=2.
- Model: pencil det(l^2+lG-A) tested against p_n. Same F, S, A as in the question.
- Claim type: universal claim refuted => negative result. m=3 stays open, said everywhere.
- Closest result: proposal note, named in README/summary.json/proof.md.
- random blocks 12/12 confirmed (out/src/random_blocks.py).
E
T=/TOOLS; python3 -I $T/list_issues.py PC-9014026 | head -3; python3 -I $T/list_issues.py PC-9014026 --comments 14026 | head -5 | cut -c1-300; grep -c Schuture input/proposal_comments.md; python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(len(d['title']),d['setup field'],d['claim'])"; echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Final public issue search: still no issue on this problem. Deliverables complete." >> out/log.md; date -u

description:
Record the review list and run the final issue check

timeout:
60000
````

### TOOL RESULT  2026-12-29T18:59:11

````
branch_search.py
det_factor_slice.py
fraction_chain.py
make_cert.py
random_blocks.py
segment_probe.py
singular_search.py
wall_search.py
0 issue(s) name PC-9014026
0 issue(s) name PC-9014026
1
82 [setup value] negative result
Tue Dec 29 18:59:11 UTC 2026
````

## ASSISTANT  2026-12-29T18:59:14

The `--comments` call printed no thread content, so it doesn't show that the proposal thread is unchanged. I'll check the thread directly.

### TOOL CALL Bash  2026-12-29T18:59:16

````
command:
cd /WORK/PC-9014026; T=/TOOLS; grep -n "comments\|argparse\|github.com\|repos/" $T/list_issues.py | head -20; R=$(grep -oE "repos/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+" $T/list_issues.py | head -1); echo "repo: $R"; [ -n "$R" ] && curl -s -m 20 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/$R/issues/14026" | python3 -I -c "
import json,sys;d=json.load(sys.stdin);print({k:d.get(k) for k in ('number','state','comments','updated_at','title','message')})"

description:
Check the proposal thread directly for new comments

timeout:
40000
````

### TOOL RESULT  2026-12-29T18:59:16

````
Exit code 1
4:       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
14:def comments(n):
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
29:    if a[0] == "--comments":
30:        return comments(int(a[1].lstrip("#")))
35:                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
repo:
````

### TOOL CALL Bash  2026-12-29T18:59:19

````
command:
cd /WORK/PC-9014026; T=/TOOLS; python3 -I $T/list_issues.py --comments 14026 | cut -c1-400 | head -20; echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Proposal thread read again." >> out/log.md

description:
Read the proposal thread comments

timeout:
40000
````

### TOOL RESULT  2026-12-29T18:59:20

````
Schuture, 2026-12-29T17:46:09Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking pr

1 comment(s) on #14026
````

## ASSISTANT  2026-12-29T18:59:21

Done.

## USER  2026-12-29T19:09:04

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T19:09:07

````
command:
cd /WORK/PC-9014026; date -u; wc notes_review.md; cut -c1-3000 notes_review.md | head -150; ls -la --time-sort=yes . 2>/dev/null | head -12

description:
Read the reviewer's report
````

### TOOL RESULT  2026-12-29T19:09:07

````
Tue Dec 29 19:09:07 UTC 2026
  84 1665 9958 notes_review.md
[setup line removed]
Closest earlier result: Proposal note of issue #14026 (github.com/DelicateNorman/gyroscopic-chain-count, commit 88fe475, proof.md): Brouwer degree (-1)^(1+|S|) A_m(S), positive answer for m = 1, 2 and one solvable family, count and regularity left open ("Open question", line 48, and line 270: a pair of opposite signs or a singular solution "could remain undetected").
[setup line removed]

# Review report, PC-9014026 (pending proposal #14026)

Review session 2026-12-29, 18:59 to 19:12 UTC.

## Does it settle the whole question?

Question: "Prove or disprove that for every such m and ordered a there are exactly A_m(S) critical profiles u>0, all with nonsingular Jacobian DF_a(u)."

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "for every such m and ordered a" (n = 2m >= 2, a_i > 0, product 1, order fixed, no even prefix product equal to 1) | settled, not narrowed | The counterexample a = (2,4,1/4,1,2,2,1/4,1/2) has product 1 and even prefix products 8, 2, 8. Same recursion, same F_a, same u > 0. |
| "exactly A_m(S) critical profiles u>0" | settled (false) | Theorem 4(a): S = {1,2,3}, A_4(S) = 1, three certified profiles. Theorem 2: fails on an open set for every m >= 4. |
| "all with nonsingular Jacobian" | settled (false) | Theorem 4(b) (n = 8) and Theorem 3 (every m >= 4). |

No hypothesis was added and no range was narrowed. A universal claim is refuted by one admissible example, so "negative result" as a full answer is the right type. The case m = 3 is not decided, and README, proof.md section 6 and summary.json all say so.

## What I checked, with my own numbers

All my code is in `ref/`, logs in `runs/`.

1. Statement. Recomputed admissibility, S and A_m(S) by listing permutations (`ref/own.py`): n = 8 gives S = {1,2,3}, A = 1. n = 10 and n = 12 give S empty, A = 1.

2. Theorem 4(a), (c), (d), independent certificate (`ref/own.py`, `ref/own2.py`, `ref/own3.py`). My own recursion from the problem statement, my own Jacobian (difference of two evaluations, since p_n is affine in each u_k, so it does not use the submission's formula dp_n/du_k = -t p_(k-1) r_(k+2)), exact Fractions with exact interval endpoints, centres truncated by me.
   - n = 8: three boxes pass. det = 11.1568, 503.308, -2992.57. q <= 6.5e-27 (absolute radius 1e-30, 70 digits) and q <= 2.2e-24 (relative radius 1e-50, 190 digits). Boxes disjoint. min u = 3.119e-06, 0.01563, 0.08074. Signs +, +, -.
   - n = 10: four boxes pass, q <= 4.5e-4, all dets negative, min link 1.8e-26.
   - n = 12: nine boxes pass with exact inverse and relative radius 1e-80, q <= 9.5e-30, all dets negative, min link 2.2e-44. The closest two profiles differ by 3.55e-07 relative, far above the radius. (My first tries failed for my own reasons: a string truncation that cut exponents, then a 30-digit preconditioner too coarse for this conditioning.)
   - These confirm the submission's numbers.

3. Theorem 4(b) (`ref/sing.py`). Own inversion of the recursion. Chain identity exact at 4001 rational points of the segment. min a = 0.2136, min u = 0.01448, min even prefix product = 1.997 over these points. det = 899.255 at y = 0 and -2861.34 at y = 1. Sign change near y = 0.3783730055. Same as check_output.txt. Limit: positivity on the whole segment rests on sympy's exact root count in verify.py. My sampling is not a proof. My attempt at a naive interval enclosure of the segment blew up (width 1e-6 in y gives width 10 in a) and is a dead end (`ref/sing_iv.py`).

4. Proof, read line by line.
   - 1.1 to 1.2: identities checked exactly (inversion and reversal on a k = 6 block).
   - Lemma A: argument is correct (Hermitian H(w) with minors p_j(w^2), positive definite on [0,
[... 6011 more characters cut ...]
````

## ASSISTANT  2026-12-29T19:09:16

There is nothing fatal, but eight minor points to handle. I'll look up the missing authors, recheck the thread and repository, and pull the exact passages to edit.

### TOOL CALL Bash  2026-12-29T19:09:20

````
command:
cd /WORK/PC-9014026; T=/TOOLS; python3 -I $T/read_paper.py 1912.10403 | head -14 | cut -c1-500; echo ----; python3 -I $T/read_paper.py 2612.08600 | head -5 | cut -c1-300; echo ----; python3 -I $T/list_issues.py PC-9014026 | head -3; python3 -I $T/list_issues.py --comments 14026 | tail -1; curl -s -m 20 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/gyroscopic-chain-count | python3 -I -c "import json,sys;d=json.load(sys.stdin);print({k:d.get(k) for k in ('pushed_at','forks_count','open_issues_count','message')})"; curl -s -m 20 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/gyroscopic-chain-count/commits | python3 -I -c "import json,sys;d=json.load(sys.stdin);print(len(d),[c['sha'][:8] for c in d])"
cd out; grep -n "Regularity\|2^(m-2)\|exponential\|Remark (dep\|count_roots\|counts real roots" proof.md README.md summary.json verify.py | cut -c1-260; grep -n "def noroot" -A6 verify.py; date -u

description:
Look up authors, recheck thread and repository, locate passages

timeout:
90000
````

### TOOL RESULT  2026-12-29T19:09:23

````
cache file: /PAPERS/1912.10403.txt (1641 lines)
# Inverse Eigenvalue Problem For Mass-Spring-Inerter Systems

arXiv:1912.10403 (fetched 2026-12-29)

## Abstract

This paper has solved the inverse eigenvalue problem for "fixed-free" mass-chain systems with inerters. It is well known that for a spring-mass system wherein the adjacent masses are linked through a spring, the natural frequency assignment can be achieved by choosing appropriate masses and spring stiffnesses if and only if the given positive eigenvalues are distinct. However, when we involve inerters, multiple eigenvalues in the assignment are allowed. In fact, arbitrarily given a set of positi

Full text source: arxiv html

section headings:
   11: # Inverse Eigenvalue Problem For Mass-Spring-Inerter Systems 1 1
   27: ###### Abstract
----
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
----
0 issue(s) name PC-9014026
1 comment(s) on #14026
{'pushed_at': '2026-12-29T17:30:37Z', 'forks_count': 0, 'open_issues_count': 0, 'message': None}
1 ['88fe4754']
proof.md:19:**Theorem 2 (the count fails for every m >= 4).** Let m >= 2 and 1 <= i < m. There is a nonempty open set of admissible orders (open in {a > 0, product 1}) with S empty, so A_m(S) = 1, that have at least N(m,i) critical profiles u > 0 with nonsingu
proof.md:69:*Regularity.* Let V be the affine space of pairs (T,R) of monic polynomials of degrees k, k-1 with even and odd parity. Its dimension is k/2 + (k/2 - 1) = k-1. The map v -> (q_k,q_(k-1)) from (0,inf)^(k-1) to V has a left inverse near its image, gi
proof.md:122:*The numbers N(m,i).* Put c_j = cos((2j-1)pi/(2m)). For i = 1, c_j < 0 holds exactly for 2j-1 > m, that is for floor(m/2) indices. For the general bound consider the i-subsets that contain exactly one of the indices 1 and m. They form C(m-2,i-1) p
proof.md:140:*Singular profile (b).* The recursion (1.1) can be inverted. From p_n = (t-1)^n and a monic p_(n-1) with p_(n-1)(0) not 0 one gets a_n = p_n(0)/p_(n-1)(0), and u_(n-1) p_(n-2) = ((t + a_n) p_(n-1) - p_n)/t, where u_(n-1) is the leading coefficient
proof.md:144:The proposal note (DelicateNorman, commit 88fe475, proof.md) proves that the Brouwer degree is (-1)^(1+|S|) A_m(S), and that the claim holds for m = 1, 2. It poses the question answered here. The note warns that profiles of opposite sign could can
proof.md:146:*Remark (depends on the degree theorem of the note).* All certified near-wall profiles in Theorem 4(c),(d) have the sign -1 of the degree, and the degree is -1. So the other critical profiles of these orders have total local degree +3 and +8.
README.md:12:4. For every m >= 4 there is a nonempty open set of orders with S empty, so A_m(S) = 1, and at least N(m,i) regular critical profiles. N(m,1) = floor(m/2) >= 2. For i = floor(m/2) the number is at least 2^(m-2)/(2(m-1)), so it grows exponentially.
README.md:30:The proposal note by DelicateN
[... 1293 more characters cut ...]
````

## ASSISTANT  2026-12-29T19:09:29

Issue 2 deserves a real fix. I'll write a second exact proof of claim 2 that uses no sympy: my own rational-function arithmetic, plus Bernstein-coefficient sign certificates on [0,1].

### TOOL CALL Bash  2026-12-29T19:09:47

````
command:
cd /WORK/PC-9014026/out; sed -n 11,27p ..//PAPERS/1912.10403.txt | cut -c1-300; grep -n "1912.10403\|2612.08600" sources.md
python3 - <<'E'
s=open('verify.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("okS, S2, sg2 = segment(Q0, Q1); ok2 = selftest and okS and sg2 == [1, -1]\n", '''# second exact proof of the same statement, without sympy: own rational functions in y and Bernstein sign certificates
def ptrim(p):
    while p and p[-1] == 0: p.pop()
    return p
def padd(p, q, s=1): return ptrim([(p[i] if i < len(p) else 0)+s*(q[i] if i < len(q) else 0) for i in range(max(len(p), len(q)))])
def pmul(p, q): return ptrim(mul(p, q)) if p and q else []
def pdivmod(p, q):
    p = p[:]; o = [Fr(0)]*max(len(p)-len(q)+1, 0)
    for i in range(len(o)-1, -1, -1):
        c = p[i+len(q)-1]/q[-1]; o[i] = c
        for j, x in enumerate(q): p[i+j] -= c*x
    return ptrim(o), ptrim(p)
class RF:
    """reduced quotient of two polynomials in y with Fraction coefficients (ascending)"""
    def __init__(s, n, d=None):
        n = ptrim([Fr(x) for x in n]); d = [Fr(x) for x in d] if d else [Fr(1)]; g, h = d, n
        while h: g, h = h, pdivmod(g, h)[1]
        s.n = pdivmod(n, g)[0]; s.d = pdivmod(d, g)[0]; c = s.d[-1]; s.n = [x/c for x in s.n]; s.d = [x/c for x in s.d]
    @staticmethod
    def of(x): return x if isinstance(x, RF) else RF([x])
    def __add__(s, o): o = RF.of(o); return RF(padd(pmul(s.n, o.d), pmul(o.n, s.d)), pmul(s.d, o.d))
    __radd__ = __add__
    def __neg__(s): return RF([-x for x in s.n], s.d)
    def __sub__(s, o): return s + (-RF.of(o))
    def __mul__(s, o): o = RF.of(o); return RF(pmul(s.n, o.n), pmul(s.d, o.d))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = RF.of(o)
        if not o.n: raise ZeroDivisionError
        return RF(pmul(s.n, o.d), pmul(s.d, o.n))
    def __eq__(s, o): o = RF.of(o); return s.n == o.n and s.d == o.d
def bernstein_sign(p, depth=30):
    """+1 or -1 if p has this strict sign on all of [0,1], proved by Bernstein coefficients of one sign on each piece. 0 if not proved"""
    d = len(p)-1
    if d < 0: return 0
    b = [sum(p[j]*Fr(comb(i, j), comb(d, j)) for j in range(i+1)) for i in range(d+1)]
    def go(b, dep):
        if all(x > 0 for x in b): return 1
        if all(x < 0 for x in b): return -1
        if dep == 0 or b[0]*b[-1] <= 0: return 0
        L = [b[0]]; R = [b[-1]]; c = b
        while len(c) > 1: c = [(x+z)/2 for x, z in zip(c, c[1:])]; L.append(c[0]); R.append(c[-1])
        x = go(L, dep-1); return x if x and x == go(R[::-1], dep-1) else 0
    return go(b, depth)
def segment2(Q0, Q1, n=8):
    """all a_j, u_j > 0 and constant S on the whole segment. returns (ok, S)"""
    q = [RF([Fr(x), Fr(z)-Fr(x)]) for x, z in zip(Q0, Q1)]+[RF([1])]
    a, u = peel(q, n, RF([1]))
    if not all(x == z for x, z in zip(chain(a, u, RF([1])), target(n))): return False, None
    sign = lambda f: bernstein_sign(f.n)*bernstein_sign(f.d)
    if any(sign(f) != 1 for f in a+u): return False, None
    P = RF([1]); S = []
    for j, x in enumerate(a[:-1], 1):
        P = P*x
        if j % 2 == 0:
            s = sign(P-1)
            if s == 0: return False, None
            if s > 0: S.append(j//2)
    return True, S
okS, S2, sg2 = segment(Q0, Q1); okB, SB = segment2(Q0, Q1); ok2 = selftest and okS and okB and S2 == SB and sg2 == [1, -1]
print('second exact proof without sympy (Bernstein coefficients):', okB, ' S =', SB)
''')
r("c3 = not segment(Q0, ['2', '3']+Q1[2:])[0]","c3 = not segment(Q0, ['2', '3']+Q1[2:])[0] and not segment2(Q0, ['2', '3']+Q1[2:])[0]")
r('sympy counts real roots exactly."""','sympy counts real roots exactly in claim 2,\nwhere a second exact proof without sympy (own rational functions, Bernstein coefficients) is run as well. Tested with\nPython 3.12.9, mpmath 1.4.1, sympy 1.14.0."""')
open('verify.py','w').write(s)
E
time timeout 200 python3 -I verify.py > /tmp/chk_9014026.txt 2>&1; echo exit $?; sed -n '/claim 2:/,/CLAIM 2/p;/negative controls/,$p' /tmp/chk_9014026.txt | cut -c1-200; diff /tmp/chk_9014026.txt check_output.txt
python3 -I - <<'E'
# test of the sign routine itself
import re,random
from fractions import Fraction as Fr
from math import comb
src=open('verify.py').read(); i=src.index('def bernstein_sign'); j=src.index('def segment2'); exec(src[i:j])
rng=random.Random(1); bad=0;und=0
def ev(p,t): return sum(c*t**k for k,c in enumerate(p))
for _ in range(3000):
    p=[Fr(rng.randint(-9,9)) for _ in range(rng.randint(1,7))]
    while p and p[-1]==0:p.pop()
    s=bernstein_sign(p); v=[ev(p,Fr(k,60)) for k in range(61)] if p else [0]
    if s and not all(x*s>0 for x in v): bad+=1
    if not s and (all(x>0 for x in v) or all(x<0 for x in v)): und+=1
print('bernstein test: wrong',bad,' undecided although the samples have one sign',und)
print(bernstein_sign([Fr(1,4),Fr(-1),Fr(1)]), bernstein_sign([Fr(26,100),Fr(-1),Fr(1)]))
E

description:
Add a second exact proof of claim 2 and rerun the checker

timeout:
220000
````

### TOOL RESULT  2026-12-29T19:10:01

````
# Inverse Eigenvalue Problem For Mass-Spring-Inerter Systems 1 1
1

The work was supported by the National Natural Science Foundation of China under Grants 11925109 and 11688101.

Zhaobo Liu 2 2
2

Z. B. Liu, Q. D. Xie and C. Li are with the Key Laboratory of Systems and Control, Academy of Mathematics and Systems Science, Chinese Academy of Sciences, Beijing 100190, P. R. China. They are also with the School of Mathematical Sciences, University of Chinese Academy of Sciences, Beijing 100049, 

Qida Xie 2 2 footnotemark:
2

Chanying Li 2 2 footnotemark:
2

###### Abstract
8:- https://arxiv.org/abs/2612.08600 (Hao), abstract and selected passages. Took that it concerns positive definite stiffness with indefinite damping, a different problem.
9:- https://arxiv.org/abs/1912.10403, abstract. Took that it treats repeated frequencies in mass chains with inerters, a different problem.

real	0m12.486s
user	0m12.419s
sys	0m0.055s
exit 0
--- claim 2: an admissible order with n=8 and a singular critical profile
second exact proof without sympy (Bernstein coefficients): True  S = [1, 2, 3]
segment stays positive and admissible: True  S = [1, 2, 3]  det signs at the ends: [1, -1]
  sign change between y=0.3783730055 and that value plus 2^-40
  near it a ~ 0.843291 8.24322 0.213566 1.35658 1.99909 1.9873 0.249967 0.5 | u ~ 12.9727 0.448704 2.21565 0.0369847 6.16871 0.335402 1.21489
CLAIM 2: PASS  some admissible order with n=8 and S={1,2,3} has a critical profile u>0 with det DF=0 (sign change on an exact rational segment)
--- negative controls (each must be rejected)
moved centre: True  wrong order of a: True  segment leaving the positive chains: True  order on a wall: True
CONTROLS: PASS
ALL CLAIMS PASS
10d9
< second exact proof without sympy (Bernstein coefficients): True  S = [1, 2, 3]
bernstein test: wrong 0  undecided although the samples have one sign 0
0 1
````

## ASSISTANT  2026-12-29T19:10:04

The second proof passes, and its sign routine made no errors on 3,000 random polynomials. Next are the text fixes for the remaining points.

### TOOL CALL Bash  2026-12-29T19:10:23

````
command:
cd /WORK/PC-9014026/out; python3 - <<'E'
import json
def ed(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(f,'w').write(s)
p=open('proof.md').read()
i=p.index('*Regularity.* Let V be'); j=p.index('Altogether DF is nonsingular at every v > 0 for this order. QED')
p=p[:i]+'''*Regularity.* We show that the derivative of the map from v in (0,inf)^(k-1) to the k-1 coefficients of t^1,...,t^(k-1) of p_k is injective. It is a square matrix, so it is then nonsingular. The map is a composition v -> (q_k,q_(k-1)) -> p_k. The first map has a left inverse near its image, given by the successive formulas for v and W above. These are rational with denominators v_j, which are not 0, hence smooth. So its derivative is injective. The second map is affine by the formula before (2). A tangent vector (T',R') of the first map keeps the leading coefficients and the parities, so T' is even and R' is odd in x. If T' - (d/s) R' = 0, then s T'(x) = d R'(x). The right side is invariant under s -> 1/s, so (s - 1/s) T'(x) = 0, thus T' = 0 and R' = 0. So the second derivative is injective too. The constant and the leading coefficient of p_k are fixed (they are 1), so an injective derivative into all coefficients is an injective derivative into the coefficients of t^1,...,t^(k-1). '''+p[j:]
open('proof.md','w').write(p)
ed('proof.md',[
("Hence for i = floor(m/2) the number of profiles is at least 2^(m-2)/(2(m-1)), while the claimed number is 1.",
 "Hence for i = floor(m/2) the number of profiles is at least 2^(m-2)/(2(m-1)), while the claimed number is 1. This last bound shows the exponential growth for large m. It is below 2 for m <= 6, where N(m,1) = floor(m/2) and the exact values N(4,2) = 2, N(5,2) = 4, N(6,3) = 9 are the useful ones."),
("So all a_j and u_j stay positive,","The checker proves the same statement a second time without sympy. It uses its own arithmetic for rational functions of y and shows that the Bernstein coefficients of each numerator and denominator have one sign on every piece of a subdivision of [0,1]. A polynomial on an interval is a convex combination of its Bernstein coefficients, so it has that sign there. So all a_j and u_j stay positive,"),
("The proposal note (DelicateNorman, commit 88fe475, proof.md) proves","The proposal note (DelicateNorman, commit 88fe475, proof.md, not refereed) proves"),
("*Remark (depends on the degree theorem of the note).* All","*Remark.* This remark depends on the degree theorem of the note, which is not refereed. No theorem above uses it. All"),
])
ed('README.md',[
("For i = floor(m/2) the number is at least 2^(m-2)/(2(m-1)), so it grows exponentially. (Proof.)",
 "For i = floor(m/2) the number is also at least 2^(m-2)/(2(m-1)), so it grows exponentially for large m. For m <= 6 that bound is below 2, and the exact values N(4,2) = 2, N(5,2) = 4, N(6,3) = 9 are the useful ones. (Proof.)"),
("(Exact sign change on a rational segment.)","(Exact sign change on a rational segment. That the segment stays admissible and positive is proved twice, with sympy's exact root count and with Bernstein coefficients in our own arithmetic.)"),
("It needs mpmath and sympy and runs in a few seconds.","It needs the Python packages mpmath and sympy (tested with Python 3.12.9, mpmath 1.4.1, sympy 1.14.0) and runs in about 15 seconds on one core."),
("The proposal note by DelicateNorman (commit 88fe475) proves","The proposal note by DelicateNorman (commit 88fe475, not refereed) proves"),
])
ed('sources.md',[("https://arxiv.org/abs/1912.10403, abstract.","https://arxiv.org/abs/1912.10403 (Liu, Xie, Li, Inverse Eigenvalue Problem For Mass-Spring-Inerter Systems), abstract.")])
d=json.load(open('summary.json'))
a="Suitable orders have at least $2^{m-2}/(2(m-1))$ of them, so the excess grows exponentially."; assert a in d['result']
d['result']=d['result'].replace(a,"Suitable orders also have at least $2^{m-2}/(2(m-1))$ of them, which is exponential growth for large $m$ (for $m\\le6$ the first bound is the better one).")
a="with exact rational or outward rounded interval arithmetic from stored centres, without repeating the search, and rejects four negative controls."; assert a in d['checker_note']
d['checker_note']=d['checker_note'].replace(a,"with exact rational or outward rounded interval arithmetic from stored data, without repeating the search, and rejects four negative controls.")
n=d['notes']; k=[i for i,x in enumerate(n) if x.startswith('Closest earlier')][0]
n[k]="Closest earlier result: the proposal note (not refereed) proves the Brouwer degree (-1)^(1+|S|) A_m(S) and the claim for m = 1, 2. New here: the count and the regularity both fail for every m >= 4, with an excess that is exponential for large m. No claim here uses the degree theorem."
n.insert(k,"The singular profile at n = 8 is proved twice in exact arithmetic, once with sympy's root count and once without sympy.")
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
E
cat >> log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Revision after a review report (no fatal problem, eight minor points). Added a second exact proof of claim 2 without sympy. Shortened the regularity step of Lemma B. Said plainly that the exponential bound is useful only for larger m and gave the exact small values. Marked the proposal note as not refereed. Added package versions and the missing authors of arXiv 1912.10403. The checker lines for claims 3 to 5 already say that the theorems rest on the written proof.
- 2026-12-29 19:09 UTC. Proposal thread (one automatic comment), public issues (none on this problem) and the proposer's repository (one commit, no forks) checked again.
E
python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -E "CLAIM|CONTROLS|second|ALL" check_output.txt | cut -c1-150; grep -n ";" README.md proof.md log.md sources.md summary.json check_output.txt; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user" . | head -3; sed -n '/^\*Regularity/p' proof.md | cut -c1-250; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']));print(d['result'])"

description:
Apply text fixes, rerun the checker, validate deliverables

timeout:
120000
````

### TOOL RESULT  2026-12-29T19:10:35

````
exit 0
CLAIM 1: PASS  a=(2,4,1/4,1,2,2,1/4,1/2) has at least 3 critical profiles u>0 (Jacobian signs +,+,-), but A_4({1,2,3})=1
second exact proof without sympy (Bernstein coefficients): True  S = [1, 2, 3]
CLAIM 2: PASS  some admissible order with n=8 and S={1,2,3} has a critical profile u>0 with det DF=0 (sign change on an exact rational segment)
CLAIM 3: PASS  tested: closed-form blocks exactly for k<=10, and the predicted branch labels on 4+9 certified profiles. The splitting theorem itself r
CLAIM 4: PASS  tested: N(m,1)=floor(m/2), symmetry and N(m,i)>=C(m-2,i-1)/2 for m<=12. That orders with S empty and at least N(m,i) regular profiles e
CLAIM 5: PASS  tested: the two orders joined in the proof both have S empty for m<=8. That a singular critical profile exists for every m>=4 rests on 
CLAIM 6: PASS  n=10: at least 4 regular critical profiles, n=12: at least 9, in explicit orders with S empty and A_m(S)=1
CONTROLS: PASS
ALL CLAIMS PASS
*Regularity.* We show that the derivative of the map from v in (0,inf)^(k-1) to the k-1 coefficients of t^1,...,t^(k-1) of p_k is injective. It is a square matrix, so it is then nonsingular. The map is a composition v -> (q_k,q_(k-1)) -> p_k. The fir
[setup value] negative result 82
The claim is false. For $n=8$ and $a=(2,4,1/4,1,2,2,1/4,1/2)$ we have $S=\{1,2,3\}$ and $A_4(S)=1$, but an exact certificate gives at least three critical profiles $u>0$, with Jacobian signs +, +, -. The failure is general. For every $m\ge4$ there is a nonempty open set of admissible orders with $S$ empty, so $A_m(S)=1$, that have at least $\lfloor m/2\rfloor\ge2$ critical profiles with nonsingular Jacobian. Suitable orders also have at least $2^{m-2}/(2(m-1))$ of them, which is exponential growth for large $m$ (for $m\le6$ the first bound is the better one). The mechanism is a splitting near an even prefix product of one, where profiles are labelled by subsets of the $2m$-th roots of $-1$ with nonzero sum. Regularity fails as well: for every $m\ge4$ some admissible order with $S$ empty has a critical profile $u>0$ with $\det DF_a(u)=0$. Explicit certified orders with $A_m(S)=1$ have at least 4 profiles for $n=10$ and at least 9 for $n=12$. The case $m=3$ stays open.
````

## ASSISTANT  2026-12-29T19:10:42

I've fixed all eight minor points from the review. The reviewer found nothing fatal. The checker was rerun and exits 0, with all six claims and the four negative controls passing.

1. **Claims 3–5:** no change. The reviewer found no gap in the proofs, and the claim lines already say these theorems rest on `proof.md`.
2. **Singular profile at n=8:** `verify.py` now proves a second time, without sympy, that the segment stays positive and admissible. The checker takes about 12 seconds instead of 3.
3. **Dependencies:** the README lists mpmath and sympy with the versions I tested.
4. **Exponential bound:** the text now says it is only useful for large m, and gives the exact values for small m.
5. **Proposal note:** it is now marked as not refereed, and the text says no theorem of ours uses its degree theorem.
6. **arXiv 1912.10403:** the authors (Liu, Xie, Li) are added to `sources.md`.
7. **Lemma B:** I removed the redundant dimension count from the regularity step.
8. **Recheck at 19:09 UTC:** the proposal thread still has only the automatic comment, no public issue names this problem, and the proposer's repository still has one commit. Check once more just before release.

`summary.json`, `README.md`, `proof.md`, `sources.md`, `log.md` and `check_output.txt` are all updated. The verdict stays [setup value] with claim type "negative result", and m = 3 is still stated as open.

Done.
