# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91209. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T18:01:45 to 2026-12-27T18:37:25.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T18:01:46

[Instruction text removed. It starts the work on PC-91209 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T18:01:48

````
command:
cd /WORK/PC-9010836; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-9010836 | head -40
````

### TOOL RESULT  2026-12-27T18:01:49

````
Sun Dec 27 18:01:49 UTC 2026
.:
total 140
drwxrwxr-x   6 user user  4096 Dec 27 18:01 .
drwxrwxr-x 913 user user 36864 Dec 27 18:01 ..
-rw-rw-r--   1 user user  5527 Dec 27 17:47 notes_statement.md
-rw-rw-r--   1 user user  9134 Dec 27 17:52 code_search.md
drwxrwxr-x  12 user user  4096 Dec 27 18:01 dl
-rw-rw-r--   1 user user  3409 Dec 27 17:46 fullcheck.py
drwxrwxr-x   2 user user  4096 Dec 27 17:43 input
drwxrwxr-x   2 user user  4096 Dec 27 17:47 out
-rw-rw-r--   1 user user  3362 Dec 27 17:47 notes_plan.md
-rw-rw-r--   1 user user  5172 Dec 27 18:01 notes_literature.md
-rw-rw-r--   1 user user  4524 Dec 27 17:45 probe.py
drwxrwxr-x   3 user user  4096 Dec 27 17:55 runs
-rw-rw-r--   1 user user  2026 Dec 27 17:46 signcheck.py

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 17:43 .
drwxrwxr-x 6 user user 4096 Dec 27 18:01 ..
-rw-rw-r-- 1 user user    2 Dec 27 17:43 accepted_results.json
-rw-rw-r-- 1 user user 6588 Dec 27 17:43 problem.json
-rw-rw-r-- 1 user user 1202 Dec 27 17:43 proposal_comments.md
-rw-rw-r-- 1 user user 6667 Dec 27 17:43 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 17:43 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 17:43 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 17:47 .
drwxrwxr-x 6 user user 4096 Dec 27 18:01 ..
-rw-rw-r-- 1 user user  950 Dec 27 18:01 log.md
-rw-rw-r-- 1 user user 2291 Dec 27 18:01 sources.md
   49   557  3362 notes_plan.md
   69   974  5527 notes_statement.md
   35   839  5172 notes_literature.md
  153  2370 14061 total
0 issue(s) name PC-9010836
````

### TOOL CALL Bash  2026-12-27T18:01:49

````
command:
cd /WORK/PC-9010836; head -c 14000 notes_plan.md
````

### TOOL RESULT  2026-12-27T18:01:49

````
[setup line removed]

## Main target
Theorem: R_phys = R_NH for the two-Bell-pair experiment (R = pi/4, noise 1/2). Common value about 0.10476410769506.
The probe already found an explicit optimal POVM (25 outcomes) and an explicit NH dual point with the same cost, plus a short
analytic argument that the costs agree exactly. The next stage has to write it up and build an exact or interval verifier.

## What counts as settled
A normalized POVM and an NH dual feasible point whose costs are proved equal (not only numerically). This is the certificate
the problem names itself for equality.

## Routes
1. Symmetry-reduced primal-dual pair (chosen).
   - Split H by swap parity and total spin: J=0 (a,b), J=1 (s), J=2 (q), antisymmetric J=1 (o), J=1 (v). Routine.
   - Explicit dual: K_ij, antihermitian part of the off-diagonal block, Y by Schur complement. Positivity by L.S eigenvalues. Done on paper, checked in 64 dimensions.
   - Explicit covariant POVM, made finite with the 12 icosahedron vertices (J=0,1,2 stay irreducible under the icosahedral group). Done, checked in 16 dimensions.
   - Equality of costs: Cauchy-Schwarz equality case at the stationary point mu. Done on paper.
   - Existence of mu: sign change of F on [0.17, 0.18]. Done with interval arithmetic from closed forms in pi.
2. Strict gap through a dual Y. Refuted by route 1.
3. General attainability theorem for the Bayesian NH bound. Open, and not needed.
No open step is left in route 1.

## Probe
- `probe.py`: cutting-plane optimum of the swap-even physical problem agrees with the reduced NH value to 2.3e-10.
- `fullcheck.py` (log `runs/fullcheck.log`): at noise 0.5, completeness error 7e-16, risk minus dual 9e-17, smallest eigenvalue of the
  64x64 slack -8e-17 (exact value 0). The same construction also works at noise 0.05, 0.2, 0.8, 0.95 (differences below 1e-15).
- `signcheck.py` (log `runs/signcheck.log`): closed forms of all moments, F(0.17) > 0 > F(0.18) with interval enclosures.
- First hand attempt left out the antihermitian multiplier for "X_i Hermitian" and gave a false gap. Do not drop it.

## The bar
- arXiv 2607.15398, Sec. VI: achieved risk minus bound 9.6e-6 at 21 radial points, below 1e-6 for n_r >= 170. Numerical only.
- arXiv 2302.14223, Theorem 4: the lower bound, nothing on attainment for this model.
- arXiv 2511.16645, appendix (cache lines 2266-2308): exact for two parameters on a single qubit. Closest attainability result, does not cover three parameters on four qubits.
- arXiv 2610.38299: finite-copy NH relaxation in the Cramer-Rao setting (abstract and a word search only, no hit for "Bayes").
Two web searches found no proof for this model.

## Open statement
"Whether the Bayesian NH bound can be attained is an open problem [ 34 ] , and we do not prove attainment." (arXiv 2607.15398, Sec. VI, cache line 263)

## Risks
- Another solver may post first. The proof is short.
- A grader may call it a single special case. Stating the theorem for a general noise level (and a condition on R) would help. Only five noise values were tested, a proof for all of them needs the sign condition.
- The verifier must prove the sign and the positivity by exact or interval means, not by floating point.

## Problem faults
None found. The proposal is still pending and has no permanent number yet.
````

### TOOL CALL Bash  2026-12-27T18:01:50

````
command:
cd /WORK/PC-9010836; head -c 16000 notes_statement.md
````

### TOOL RESULT  2026-12-27T18:01:50

````
# Brief: R_phys = R_NH for two Bell pairs (PC-9010836, pending proposal #10836)

## Exact statement
theta uniform by volume in the ball D of radius R = pi/4. U = exp(-i theta.sigma), Lambda(T) = U T U^dag/2 + Tr(T) I/4.
rho_theta = [(id x Lambda)(|Phi><Phi|)]^{x2} on 4 qubits. A = E rho, B_i = E(theta_i rho).
R_phys = inf over POVMs M(dt) on D of (1/3) E int |t-theta|^2 Tr(rho M(dt)).
R_NH = pi^2/80 + inf_{X,L} (1/3) sum_i Tr(A L_ii - 2 B_i X_i), with [[L,X],[X^dag,I]] >= 0, X_i Hermitian, L_ij = L_ji = L_ij^dag.
Question: is R_phys = R_NH? Prove equality or a strict gap. Success for equality: a normalized POVM and an NH dual feasible point with
matching costs, positivity and identities certified, continuum covered. A small solver residual does not count.

## Answer found: EQUALITY, common value 0.1047641076950679 (double precision)

### Setup (real basis)
In the Bell basis with phases absorbed, one pair is q = (1-l) u u^T + l I/4, u = (cos r, sin r n) in R^4, theta = r n, l = 1/2. rho = q x q.
Write down the phase change explicitly in the write-up (|n> -> -i|n> up to sign). fullcheck.py starts from q, not from the qubit
channel, so the verifier must also check this unitary equivalence, including that theta_i matches axis i.
Vectors: a = e0e0, b = sum e_ie_i/sqrt3, s_i = (e0e_i+e_ie0)/sqrt2, o_i = (e0e_i-e_ie0)/sqrt2, v_k = (e_ie_j-e_je_i)/sqrt2, q = J=2 (q0 = (2zz-xx-yy)/sqrt6).
A is diagonal on these spaces except the 2x2 block A_ab on (a,b). Scalars As, A2, Ao, Ae (Ae on v).
beta = (<a|B_z|s_z>, <b|B_z|s_z>), b2 = <q0|B_z|s_z>/sqrt(2/3), bt = |<o_x|B_z|v_y>|.
Closed forms in pi for all of them: signcheck.py. Values: A_ab = [[.2207120901,.0290105358],[.,.0387641553]], As .0983273493,
A2 .0328583413, Ao .0648288680, Ae .0289211320, beta (.0283150623,.0113457372), b2 .0126572029, bt .0056529010.

### The number mu
F(mu) = |(A_ab+mu)^{-1} beta|^2 - (10/3) b2^2/Q^2, Q = 5A2+3As-mu. F(0.17) > 0 > F(0.18) (interval arithmetic), so a root
mu = 0.17477695 exists inside (0, 3As). Put nu = (1-mu/As)/2 = -0.38875, inside (-1, 1/2).

### POVM (upper bound), 25 outcomes
c = (A_ab+mu)^{-1}beta, normalized. For the 12 icosahedron vertices n (rotate the z-axis seed to n):
- t = r_s n, element |psi><psi|/12, psi = c1 a + c2 b + sqrt3 s_z + sqrt5 q0, r_s = 2(sqrt3 c.beta + sqrt10 b2)/(c^T A_ab c + 3As + 5A2) = 0.28138
- t = r_a n, element (1.5/12)(|p1><p1|+|p2><p2|), p1 = o_x + g v_y, p2 = o_y - g v_x, g = sign <o_x|B_z|v_y>, r_a = 2bt/(Ao+Ae) = 0.12060
- t = 0, element |d><d|, d = -c2 a + c1 b.
Both radii are below pi/4. Completeness: J = 0,1,2 are inequivalent irreps of the icosahedral group, cross terms o-v cancel between p1 and p2.

### Dual (lower bound)
Slack S = [[M, -Xd],[-Xd^T, -Y]] >= 0, M_ij = delta_ij A/3 + K_ij, K_ij = -K_ji real antisymmetric, Xd_i = (B_i + C_i)/3 with C_i antisymmetric
(free because X_i is Hermitian). Dual value pi^2/80 + Tr Y with Y = -Xd^T M^+ Xd.
K = LS coupling per sector with strength: s: As nu/3, q: -A2/6, o: -Ao/3, v: -Ae/3. LS eigenvalues: spin 1 -> J=2,1,0: 1,-1,-2, spin 2 -> J=3,2,1: 2,-1,-3.
So M >= 0: s-sector (As/3)(1+nu, 1-nu, 1-2nu) > 0, q-sector (0, A2/2, 5A2/6), o and v (0, 2/3, 1) times Ao or Ae. The zero spaces (J=3, J=2) are not hit by Xd.
B_i + C_i: replace the coupling beta by x (s -> a,b) and y (a,b -> s), x = 2A_ab(A_ab+mu)^{-1}beta, y = 2mu(A_ab+mu)^{-1}beta, and scale
B_i by 2p/(p+w) (s -> q), 2w/(p+w) (q -> s), 2Ae/(Ao+Ae) (o -> v), 2Ao/(Ao+Ae) (v -> o), with p = 1.5A2, w = 0.6As(1+nu).
-Tr Y = 4[beta^T (A_ab+mu)^{-1} beta + (10/3) b2^2/Q] + 4bt^2/(Ao+Ae).

### Equality of costs
POVM gain = 4(sqrt3 c.beta + sqrt10 b2)^2 / (3(c^T A_ab c + 3As + 5A2)) + 4bt^2/(Ao+Ae).
With P = c^T A_ab c + mu, P + Q is the denominator. Cauchy-Schwarz gives (sqrt3 c.beta + sqrt10 b2)^2/(3(P+Q)) <= (c.beta)^2/P + (10/3)b2^2/Q,
with equality iff sqrt3 c.beta/P = sqrt10 b2/Q. Since c.beta/P = |(A_ab+mu)^{-1}beta|, that is exactly F(mu) = 0. And (c.beta)^2/P = beta^T(A_ab+mu)^{-1}beta.

## The bar
- arXiv 26
[... 1526 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:01:50

````
command:
cd /WORK/PC-9010836; head -c 12000 notes_literature.md; cat notes.md 2>/dev/null | head -100
````

### TOOL RESULT  2026-12-27T18:01:50

````
[setup line removed]
Closest earlier result: arXiv 2607.15398 (Bia, Gagatsos, PRA 114, 052401), Sec. VI and Fig. 2: numerical agreement only, "we do not prove attainment". Closest rigorous item: Zenodo DOI 10.5281/zenodo.25027550 (He, 2026-12-10, removed from Zenodo 2026-12-18, abstract still in DataCite): exact finite SDP for the physical risk in this channel model, explicitly without equality to NH.

## By source type
- Papers: 2607.15398, 2302.14223, 2511.16645, 2607.07031, 2607.01685, 2610.28070, 2609.36874, 2411.14955, 2602.09655 looked at through the cache (abstract, headings, word searches, a few line ranges, none read in full). No proof for this model. Seven web searches on NH attainment and covariant or moment methods: nothing.
- Citing papers: list_citing.py on 2607.15398 (1), 2302.14223 (12), 2511.16645 (17), 2610.38299 (2). Only 2610.28070 cites the source paper, and it is about other losses and a factor-of-two bound.
- Public issues: no Commons issue names PC-9010836. Proposal #10836 has only the automatic comment, with no sketch. Commons issues on NH (#10787, #10748, #5344, #4722, #3778) are in the local unbiased setting (judged from titles and the proposer's duplicate check, bodies not opened). THE SAME QUESTION is public elsewhere: https://github.com/Okidoki9903/unsolved-science/issues/4291 (2026-12-03). It is open, with 0 comments, no linked pull request and no matching file name in the repository tree. It asks for a Lean proof.
- Theses: list_citing.py --thesis with two wordings (10 and 50 hits) and two web searches. One title is near: "Hybrid Risk Framework and Lower Bounds for Quantum Multi-Parameter Estimation in the presence of Random Nuisance Parameters" (doi 10.18952/0002000985). NOT CHECKED: I reached only the title, no abstract or text.
- GitHub: hmyuuu/OP OP-0036 is the proposer's own folder (problem, sources, bound checker). Its file list has no solution and sources.md says no proof was found. brookie32/quantum-wiki only copies the arXiv abstract. gjf-web/Jinfu-Gu-Research has only non-Bayesian NH items by title. The other code_search.md hits I saw look unrelated by name and were not opened (the middle of that list was not displayed). Three repository searches: nothing relevant.
- Zenodo and personal pages: Zenodo and DataCite searches plus web searches with github.io and Zenodo. Relevant: 25027550, 25147689, 24909769 (all by He, all removed by Zenodo as "spam", user blocked), 23489570 and 22083724 (Wang). One Zenodo query timed out and was replaced by narrower ones. No personal page found.
- Site Discoveries page: word search, no NH or Bayesian estimation item.

## Main target: R_phys = R_NH for two Bell pairs, R = pi/4, noise 1/2
Abstract statement: for the averaged operator A and first moments B_i of an SO(3)-covariant family on (C^4)^{x2}, the relaxation over symmetric Hermitian blocks L >= X X^dag has the same minimum as the problem over true moments of one normalized POVM.

Found:
- 2607.15398 lines 257-271: gap 9.6e-6 at 21 radii, below 1e-6 from 170 radii. Attainment left open (line 263).
- He 25027550 (abstract only, the files are gone). SDP for the physical risk for every k, every noise level and R > 0, in a fixed causal order: minimize R^2/5 + Tr(G0 A2 - 2 G3 A1)/3 with [[A0,A1],[A1,A2]] >= 0, R A1 - A2 >= 0, Haar average of A0 = S. Atoms sit at no more than 2 rank(A0) radii. Last lines: it "does not establish ... equality with the Bayesian Nagaoka-Hayashi benchmark".
- He 25147689 (abstract only): NH and achievable risk share the leading term as k -> infinity, also for the fixed Bell family. "The claims do not assert finite-sample NH attainability".
- Wang 23489570 (source, introduction read): two parameters, four levels, NH NOT attained although weak commutativity holds. He 24909769 (abstract only): strict gap for a weighted qutrit model. So no general attainability theorem can give the target for free.
- 2511.16645 lines 649-653 and 2266-2308: exact for two parameters on one qubit.
- 2607.07031 Cor. 8: a different bou
[... 1171 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:01:52

````
command:
cd /WORK/PC-9010836; cat fullcheck.py; cat probe.py | head -60; cat signcheck.py
````

### TOOL RESULT  2026-12-27T18:01:52

````
# independent full 16/64-dimensional check of the explicit POVM (25 outcomes) and the explicit NH dual point
import sys,re,numpy as np
from scipy.optimize import brentq
src=open(sys.argv[1]).read().split("Aab=np.array")[0]; exec(src)
def run(lam):
    A,B=build(lam)
    Aab=np.array([[a@A@a,a@A@b],[a@A@b,b@A@b]]);As=s[2]@A@s[2];A2=q0@A@q0
    be=np.array([a@B[2]@s[2],b@B[2]@s[2]]); b2=q0@B[2]@s[2]/(2/3)**.5
    Ao=o[2]@A@o[2];Ae=v[2]@A@v[2]
    f=lambda mu:np.linalg.norm(np.linalg.solve(Aab+mu*np.eye(2),be))-(10/3)**.5*b2/(5*A2+3*As-mu)
    print('lam',lam,'f(0),f(3As)',f(0),f(3*As))
    if f(0)*f(3*As)>0: print('  no interior root');return
    mu=brentq(f,0,3*As,xtol=1e-16); nu=(1-mu/As)/2
    c=np.linalg.solve(Aab+mu*np.eye(2),be); c/=np.linalg.norm(c)
    # POVM: 12 icosahedron vertices
    g=(1+5**.5)/2; V=[]
    for x in(1,-1):
        for y in(g,-g): V+=[(0,x,y),(x,y,0),(y,0,x)]
    V=np.array(V)/np.sqrt(1+g*g); Rs=[]
    outs=[]
    bz=o[0]@B[2]@v[1]; bt=abs(bz)
    rs=2*(3**.5*c@be+10**.5*b2)/(c@Aab@c+3*As+5*A2); ra=2*bt/(Ao+Ae) if Ao+Ae>1e-14 else 0.0
    for n in V:
        z=np.array([0,0,1.]);h=np.array([1.,0,0]) if abs(n[0])<.5 else np.array([0,1.,0])
        x=h-n*(h@n);x/=np.linalg.norm(x);yv=np.cross(n,x); Q=np.eye(4);Q[1:,1:]=np.c_[x,yv,n]
        W=np.kron(Q,Q)
        psi=W@(c[0]*a+c[1]*b+3**.5*s[2]+5**.5*q0); outs.append((rs*n,np.outer(psi,psi)/12))
        sg=np.sign(bz)
        # B_z couples o_x with v_y and o_y with v_x (opposite sign)
        p1=W@(o[0]+sg*v[1]);p2=W@(o[1]-sg*v[0]); outs.append((ra*n,(np.outer(p1,p1)+np.outer(p2,p2))*1.5/12))
    d=-c[1]*a+c[0]*b; outs.append((np.zeros(3),np.outer(d,d)))
    comp=np.abs(sum(M for t,M in outs)-np.eye(16)).max()
    risk=R*R/5+sum(np.trace(M@(t@t*A-2*sum(t[i]*B[i] for i in range(3)))) for t,M in outs)/3
    # dual
    eps=np.zeros((3,3,3))
    for i,j,k in((0,1,2),(1,2,0),(2,0,1)): eps[i,j,k]=1;eps[j,i,k]=-1
    E=np.zeros((3,4,4)); E[:,1:,1:]=eps; Gk=[np.kron(E[k],np.eye(4))+np.kron(np.eye(4),E[k]) for k in range(3)]
    pr=lambda L:sum(np.outer(x,x) for x in L)
    Ps,Po,Pv=pr(s),pr(o),pr(v); P0=pr([a,b]); Sw=np.zeros((16,16))
    for i in range(4):
        for j in range(4): Sw[4*i+j,4*j+i]=1
    Pq=(np.eye(16)+Sw)/2-Ps-P0
    # generator restricted
    Kop=As*nu/3*Ps-A2/6*Pq-Ao/3*Po-Ae/3*Pv
    K=[[-sum(eps[k,i,j]*Gk[k] for k in range(3))@Kop for j in range(3)] for i in range(3)]
    U=np.c_[a,b]; x0=U@(2*[email redacted](Aab+mu*np.eye(2),be)); y0=U@(2*mu*np.linalg.solve(Aab+mu*np.eye(2),be))
    p=1.5*A2;q=.6*As*(1+nu)
    X=[]
    for i in range(3):
        m=np.outer(x0,s[i])+np.outer(s[i],y0)
        m+=Pq@B[i]@Ps*2*p/(p+q)+Ps@B[i]@Pq*2*q/(p+q)+Pv@B[i]@Po*2*Ae/(Ao+Ae)+Po@B[i]@Pv*2*Ao/(Ao+Ae)
        X.append(m)
    herm=max(np.abs((X[i]+X[i].T)/2-B[i]).max() for i in range(3))
    M=np.block([[A/3*(i==j)+K[i][j] for j in range(3)] for i in range(3)]); XX=np.vstack(X)/3
    anti=max(np.abs(K[i][j]+K[i][j].T).max() for i in range(3) for j in range(3))
    ks=max(np.abs(K[i][j]+K[j][i]).max() for i in range(3) for j in range(3))
    Y=[email redacted](M,rcond=1e-10)@XX
    S=np.block([[M,-XX],[-XX.T,-Y]])
    print('  mu',mu,'nu',nu,'r_s',rs,'r_a',ra,'R',R,'c',c)
    print('  completeness',comp,'risk',risk,'dual',R*R/5+np.trace(Y),'diff',risk-R*R/5-np.trace(Y),'min eig S',np.linalg.eigvalsh(S)[0],'constraints',herm,anti,ks)
for lam in (.5,.05,.2,.8,.95): run(lam)
# symmetric (swap-even) sector: NH dual in reduced variables, physical dual by cutting planes
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize, linprog
R=np.pi/4; lam=.5
def build(lam=.5,N=40):
    x,w=leggauss(N); r=(x+1)*R/2; wr=w*R/2*3*r**2/R**3
    ct,wc=leggauss(8); ph=np.arange(12)*2*np.pi/12
    A=np.zeros((16,16)); B=np.zeros((3,16,16))
    for ri,wi in zip(r,wr):
        for c,wci in zip(ct,wc):
            for p in ph:
                s=np.sqrt(1-c*c); n=np.array([s*np.cos(p),s*np.sin(p),c])
                u=np.r_[np.cos(ri),np.
[... 4474 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:01:54

````
command:
cd /WORK/PC-9010836; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print('##',k,':',str(v)[:3500])"; cat out/log.md out/sources.md input/proposal_comments.md; ls runs dl; tail -5 runs/*.log; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-27T18:01:54

````
## no : 9010836
## id : PC-9010836
## title : [New problem] Can two Bell pairs attain the Bayesian Nagaoka–Hayashi bound for a noisy qubit rotation?
## type : pending proposal
## proposal_issue : 10836
## note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
## statement : ### Field

Quantum Estimation and Quantum Metrology — Bayesian multiparameter channel estimation

### Statement

A single unknown rotation vector $\theta\in\mathbb R^3$ is drawn uniformly by volume from the ball $`D=\{\theta:\|\theta\|_2\le R\}`$ with $R=\pi/4$. Both channel uses see the **same** $\theta$. Let $`\sigma=(\sigma_x,\sigma_y,\sigma_z)`$ be the Pauli matrices and set

```math
U_\theta=\exp(-i\theta\cdot\sigma),\qquad
\Lambda_\theta(T)=\tfrac12 U_\theta T U_\theta^\dagger
                     +\tfrac12\mathrm{Tr}(T) I_2/2 .
```

Use two fixed Bell pairs in parallel. On each pair the first qubit is retained and the second undergoes $\Lambda_\theta$, with independent depolarization. For $|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2$ the four-qubit state on $\mathcal H=(\mathbb C^2)^{\otimes4}$ is

```math
\rho_\theta=\big[(\mathrm{id}\otimes\Lambda_\theta)(|\Phi\rangle\langle\Phi|)\big]^{\otimes2}.
```

Allow any joint positive operator-valued measure (POVM) $M(dt)$ on $\mathcal H$ with $`\int_D M(dt)=I_{16}`$, reporting $t\in D$ as the estimate. Projection onto $D$ never increases the squared loss. With $\mathbb E$ denoting the stated prior, define

```math
R_{\mathrm{phys}}=\inf_M \frac13\,\mathbb E\int_D
\|t-\theta\|_2^2\,\mathrm{Tr}(\rho_\theta M(dt)),\qquad
A=\mathbb E\rho_\theta,\qquad B_i=\mathbb E(\theta_i\rho_\theta).
```

The Bayesian Nagaoka–Hayashi (NH) relaxation for this fixed probe is

```math
R_{\mathrm{NH}}=\frac{\pi^2}{80}+
\inf_{X,L}\frac13\sum_{i=1}^3
\mathrm{Tr}(A L_{ii}-2B_i X_i),\qquad
\begin{pmatrix}L&X\\ X^\dagger&I_{16}\end{pmatrix}\succeq0 .
```

Here $X$ is a block column of three Hermitian $16\times16$ matrices $X_i$, and $L$ is a $3\times3$ block array with $`L_{ij}=L_{ji}=L_{ij}^\dagger`$. These are all the constraints. Each physical measurement induces feasible moments $`X_i=\int t_i M(dt)`$ and $`L_{ij}=\int t_i t_j M(dt)`$ with exactly its risk, so $`R_{\mathrm{NH}}\le R_{\mathrm{phys}}`$.

**Is $`R_{\mathrm{phys}}=R_{\mathrm{NH}}`$ for this experiment?** Prove equality or a strictly positive gap. The probe, noise probability $1/2$, prior and number of uses are fixed. There is no unbiasedness constraint.

### Best known result

Suzuki [2, Theorem 4 in the linked manuscript] established the Bayesian NH lower bound. Bia and Gagatsos [1, Sec. VI and Fig. 2] studied exactly this Bell-pair case alongside probe optimization. At 21 radial estimate points they report an achieved risk about $9.6\times10^{-6}$ above the computed bound for the fixed Bell probe. On the tested grids with at least 170 points this difference fell below $10^{-6}$. These discrepancies involve a discretized strategy and a numerical lower bound. The authors explicitly leave exact attainment unresolved.

### Why it matters

This experiment asks whether a collective readout of four qubits can realize the precision predicted by a tractable matrix optimization [1, 2]. An equality proof would certify attainability for a noisy three-parameter channel. A strict gap would quantify a limitation of the relaxation hidden by the numerical agreement in [1].

### How an answer can be checked

For equality, one possible certificate is a normalized POVM and an NH dual feasible point with matching costs. It suffices to consider at most 257 outcomes. Write $`M(dt)=16P(t)\,d\mu(t)`$, where $d\mu=\mathrm{Tr}(M(dt))/16$ is a probability measure and $P(t)$ has trace one almost everywhere. The pair consisting of $P(t)$ and its scalar cost at $t$ ranges 
# Log

- 2026-12-27 17:43 UTC. Read the problem and the main sources.
- 2026-12-27 17:45 UTC. Reduced the problem by rotation and swap symmetry. A 
[... 4570 more characters cut ...]
````

## ASSISTANT  2026-12-27T18:02:15

The plan's route is sound, so I'll first scan where the sign condition holds. That tells me how general the theorem can be.

### TOOL CALL Bash  2026-12-27T18:02:24

````
command:
cd /WORK/PC-9010836; mkdir -p src; cat > src/scan.py <<'E'
import numpy as np
def mom(C2,C4,T1,T3,l):
    S2=1-C2;S2C2=C2-C4;S4=1-2*C2+C4;h=1-l;k=h*l/4;w=l*l/16
    Aaa=h*h*C4+k*2*C2+w;Abb=h*h*S4/3+k*2*S2/3+w;Aab=h*h*S2C2/3**.5
    As=h*h*S2C2*2/3+k*(C2+S2/3)+w;A2=h*h*S4*2/15+k*2*S2/3+w
    ba=2**.5*(h*h*T3+k*T1)/3; bb=(2/3)**.5*(h*h*(T1-T3)/3+k*T1/1.0*1/3*1)  # check below
    return Aaa,Abb,Aab,As,A2
from numpy.polynomial.legendre import leggauss
def build(lam,rs,ws):
    ct,wc=leggauss(8); ph=np.arange(12)*2*np.pi/12
    A=np.zeros((16,16)); B=np.zeros((16,16))
    for ri,wi in zip(rs,ws):
        for c,wci in zip(ct,wc):
            for p in ph:
                s=np.sqrt(1-c*c); n=np.array([s*np.cos(p),s*np.sin(p),c])
                u=np.r_[np.cos(ri),np.sin(ri)*n]; q=(1-lam)*np.outer(u,u)+lam*np.eye(4)/4
                k=np.kron(q,q)*wi*wci/2/12; A+=k; B+=ri*n[2]*k
    return A,B
e=np.eye(4);kr=lambda i,j:np.kron(e[i],e[j])
a=kr(0,0);b=(kr(1,1)+kr(2,2)+kr(3,3))/3**.5;sz=(kr(0,3)+kr(3,0))/2**.5;q0=(2*kr(3,3)-kr(1,1)-kr(2,2))/6**.5
def F(lam,rs,ws):
    A,B=build(lam,rs,ws)
    Aab=np.array([[a@A@a,a@A@b],[a@A@b,b@A@b]]);As=sz@A@sz;A2=q0@A@q0
    be=np.array([a@B@sz,b@B@sz]);b2=q0@B@sz/(2/3)**.5
    f=lambda mu:np.linalg.norm(np.linalg.solve(Aab+mu*np.eye(2),be))/((10/3)**.5*abs(b2)/(5*A2+3*As-mu))-1
    return f(0),f(3*As),be,b2
def ball(R,N=30):
    x,w=leggauss(N);r=(x+1)*R/2;return r,w*R/2*3*r**2/R**3
if __name__=='__main__':
    print('ball: R/pi, then (f0,f3) per lam')
    for Rp in(.01,.05,.1,.2,.25,.3,.35,.4,.45,.5,.6,.8,1,1.5,2):
        print(Rp,*['(%.3g,%.3g)'%F(l,*ball(Rp*np.pi))[:2] for l in(1e-3,.05,.2,.5,.8,.95,.999)])
    print('shell r/pi')
    for Rp in(.01,.05,.1,.2,.25,.3,.35,.4,.45,.49):
        print(Rp,*['(%.3g,%.3g)'%F(l,np.array([Rp*np.pi]),np.array([1.]))[:2] for l in(1e-3,.05,.2,.5,.8,.95,.999)])
E
python3 src/scan.py
````

### TOOL RESULT  2026-12-27T18:02:32

````
ball: R/pi, then (f0,f3) per lam
0.01 (2.27e+03,-0.999) (72.7,-0.965) (16.8,-0.86) (5.69,-0.644) (3.6,-0.407) (3.76,-0.265) (4.05,-0.211)
0.05 (243,-0.986) (55.1,-0.957) (15.6,-0.855) (5.59,-0.642) (3.6,-0.406) (3.77,-0.265) (4.05,-0.211)
0.1 (62.8,-0.95) (31.6,-0.927) (12.8,-0.839) (5.29,-0.636) (3.59,-0.402) (3.78,-0.263) (4.05,-0.211)
0.2 (13.9,-0.841) (11.1,-0.826) (7.11,-0.767) (4.3,-0.602) (3.56,-0.381) (3.83,-0.253) (4.05,-0.21)
0.25 (8.04,-0.78) (6.96,-0.767) (5.15,-0.716) (3.77,-0.568) (3.55,-0.36) (3.86,-0.246) (4.06,-0.21)
0.3 (4.92,-0.712) (4.49,-0.699) (3.73,-0.653) (3.29,-0.517) (3.56,-0.331) (3.91,-0.237) (4.06,-0.21)
0.35 (3.12,-0.623) (2.97,-0.611) (2.75,-0.567) (2.94,-0.445) (3.62,-0.292) (3.96,-0.226) (4.06,-0.21)
0.4 (2.06,-0.496) (2.05,-0.485) (2.13,-0.447) (2.76,-0.346) (3.73,-0.244) (4.02,-0.214) (4.06,-0.21)
0.45 (1.52,-0.323) (1.58,-0.315) (1.88,-0.285) (2.83,-0.22) (3.92,-0.189) (4.09,-0.201) (4.06,-0.209)
0.5 (1.59,-0.102) (1.72,-0.0958) (2.18,-0.0775) (3.3,-0.0669) (4.21,-0.129) (4.18,-0.188) (4.06,-0.209)
0.6 (38.4,6.16) (35.6,5.48) (27.7,3.76) (15.1,1.52) (7.2,0.286) (4.73,-0.104) (4.07,-0.207)
0.8 (3.72,-0.131) (3.65,-0.126) (3.56,-0.112) (3.85,-0.0894) (4.36,-0.124) (4.21,-0.183) (4.06,-0.209)
1 (1.91,-0.244) (1.98,-0.268) (2.26,-0.315) (3,-0.324) (3.69,-0.259) (3.99,-0.22) (4.06,-0.21)
1.5 (1.74,-0.405) (1.82,-0.409) (2.08,-0.413) (2.73,-0.381) (3.48,-0.293) (3.91,-0.232) (4.06,-0.21)
2 (2.06,-0.108) (2.1,-0.136) (2.31,-0.198) (3.03,-0.239) (3.82,-0.218) (4.05,-0.209) (4.06,-0.209)
shell r/pi
0.01 (1.47e+03,-0.998) (71.5,-0.964) (16.7,-0.859) (5.68,-0.643) (3.6,-0.407) (3.77,-0.265) (4.05,-0.211)
0.05 (92,-0.978) (41.3,-0.948) (14.3,-0.848) (5.47,-0.638) (3.6,-0.404) (3.77,-0.264) (4.05,-0.211)
0.1 (22.2,-0.92) (17.1,-0.896) (9.72,-0.813) (4.88,-0.62) (3.59,-0.392) (3.8,-0.258) (4.05,-0.21)
0.2 (4.52,-0.765) (4.34,-0.75) (3.91,-0.694) (3.5,-0.54) (3.61,-0.338) (3.91,-0.238) (4.06,-0.21)
0.25 (2.65,-0.683) (2.66,-0.669) (2.72,-0.616) (3.08,-0.471) (3.7,-0.294) (3.98,-0.224) (4.06,-0.21)
0.3 (2.03,-0.571) (2.08,-0.556) (2.3,-0.502) (3.01,-0.366) (3.88,-0.236) (4.06,-0.209) (4.06,-0.209)
0.35 (2.43,-0.372) (2.49,-0.358) (2.71,-0.311) (3.4,-0.208) (4.15,-0.167) (4.14,-0.194) (4.06,-0.209)
0.4 (4.79,-0.0356) (4.71,-0.0314) (4.52,-0.00976) (4.43,0.00559) (4.47,-0.0978) (4.21,-0.182) (4.06,-0.209)
0.45 (18.5,0.373) (15.3,0.369) (9.94,0.376) (6.01,0.232) (4.76,-0.0435) (4.26,-0.174) (4.06,-0.209)
0.49 (411,0.575) (62.7,0.728) (16.9,0.648) (6.92,0.336) (4.87,-0.0236) (4.28,-0.171) (4.06,-0.209)
````

## ASSISTANT  2026-12-27T18:03:54

The sign condition holds well beyond R = π/4. F(0) > 0 looks provable analytically for every rotation-invariant prior. Next I'll test linearized sufficient conditions for F(3A_s) < 0.

### TOOL CALL Bash  2026-12-27T18:04:03

````
command:
cd /WORK/PC-9010836; cat > src/lin.py <<'E'
import numpy as np
# x=lam/(4(1-lam)); all quantities polys in x with moment coefficients. pairwise-symmetrised coefficients.
def f(r):
    c,s=np.cos(r),np.sin(r); return c*c,s*s,c**4,s*s*c*c,s**4,r*s*c,r*s*c**3,r*s**3*c
def coeffs(U1,U2,m,n):
    # m,n moment tuples (C2,S2,C4,X,S4,T1,T3,tau); product T-part from m, A-part from n ; returns coefs (>=0 wanted)
    C2,S2,C4,X,S4,T1,T3,t=m; c2,s2,c4,x,s4=n[:5]; V=3**.5*U2
    A=[2/3*s4,10/3*s2,5+0*s2]; P1=[T3,T1];P2=[t,T1];P3=[.4*t,T1]
    Ma=[c4+2*x,5*c2+s2,4+0*s2]; Mb=[s4/3+2*x,5/3*s2+3*c2,4+0*s2]
    def mul(p,q):
        r=[0]*4
        for i in range(2):
            for j in range(3): r[i+j]=r[i+j]+p[i]*q[j]
        return r
    e1=[U1*u-v for u,v in zip(mul(P3,Ma),mul(P1,A))]
    e2=[V*u-v for u,v in zip(mul(P3,Mb),mul(P2,A))]
    return e1,e2
def pairmin(R,U1,U2,N=300):
    r=np.linspace(1e-3,R,N);a,b=np.meshgrid(r,r);m,n=f(a),f(b)
    p=coeffs(U1,U2,m,n);q=coeffs(U1,U2,n,m)
    nz=[a*a+b*b,(a*b)**2+0*a]
    return [[round(float(((u+v)/(a*a+b*b)).min()),5) for u,v in zip(pp,qq)] for pp,qq in zip(p,q)]
for R in(np.pi/4,.9,1.0,np.pi/3,1.1):
    for U1 in(1.3,1.4,1.5,1.55,1.6):
        U2=(10/3-U1**2)**.5; print(round(R,3),U1,round(U2,3),pairmin(R,U1,U2))
print('ball')
from numpy.polynomial.legendre import leggauss
def ball(R,N=30):
    x,w=leggauss(N);r=(x+1)*R/2;w=w*R/2*3*r**2/R**3
    return tuple(float(w@g) for g in f(r))
for R in(.3,.785,1,1.2,1.3,1.4,1.5,np.pi/2):
    for U1 in(1.3,1.4,1.5,1.6):
        U2=(10/3-U1**2)**.5;m=ball(R); print(round(R,3),U1,[[round(u/R**2,4) for u in z] for z in coeffs(U1,U2,m,m)])
E
python3 src/lin.py
````

### TOOL RESULT  2026-12-27T18:04:03

````
0.785 1.3 1.282 [[0.0, 0.48065, 0.49232, 0.12732], [0.0, 1e-05, 1.77646, 2.471]]
0.785 1.4 1.172 [[0.0, 0.56659, 0.73423, 0.38197], [0.0, 1e-05, 1.3963, 1.98569]]
0.785 1.5 1.041 [[0.0, 0.65254, 0.97615, 0.63662], [0.0, 1e-05, 0.94349, 1.40763]]
0.785 1.55 0.965 [[0.0, 0.69551, 1.09711, 0.76394], [0.0, 1e-05, 0.68079, 1.07227]]
0.785 1.6 0.879 [[0.0, 0.73848, 1.21807, 0.89127], [0.0, 0.0, 0.38572, 0.69558]]
0.9 1.3 1.282 [[0.0, 0.31458, 0.32907, 0.10821], [0.0, 1e-05, 1.03393, 2.09996]]
0.9 1.4 1.172 [[0.0, 0.38212, 0.51991, 0.32462], [0.0, 1e-05, 0.70773, 1.68752]]
0.9 1.5 1.041 [[0.0, 0.44965, 0.71075, 0.54103], [0.0, 1e-05, 0.31919, 1.19626]]
0.9 1.55 0.965 [[0.0, 0.48342, 0.80617, 0.64923], [0.0, 1e-05, 0.09377, 0.91126]]
0.9 1.6 0.879 [[0.0, 0.51719, 0.90159, 0.75744], [0.0, 0.0, -0.15941, 0.59114]]
1.0 1.3 1.282 [[0.0, 0.19236, 0.21411, 0.09093], [0.0, 1e-05, 0.53636, 1.76469]]
1.0 1.4 1.172 [[0.0, 0.24295, 0.36417, 0.27279], [0.0, 1e-05, 0.26005, 1.4181]]
1.0 1.5 1.041 [[0.0, 0.29353, 0.51423, 0.45465], [0.0, 1e-05, -0.06905, 1.00527]]
1.0 1.55 0.965 [[0.0, 0.31882, 0.58927, 0.54558], [0.0, -0.02832, -0.25999, 0.76577]]
1.0 1.6 0.879 [[0.0, 0.34411, 0.6643, 0.63651], [0.0, -0.10653, -0.47445, 0.49676]]
1.047 1.3 1.282 [[0.0, 0.14421, 0.16953, 0.0827], [0.0, 1e-05, 0.3536, 1.60496]]
1.047 1.4 1.172 [[0.0, 0.18711, 0.30185, 0.2481], [0.0, 1e-05, 0.10143, 1.28974]]
1.047 1.5 1.041 [[0.0, 0.23001, 0.43417, 0.4135], [0.0, -0.06379, -0.19894, 0.91428]]
1.047 1.55 0.965 [[0.0, 0.25146, 0.50033, 0.4962], [0.0, -0.1271, -0.3732, 0.69646]]
1.047 1.6 0.879 [[0.0, 0.27291, 0.56649, 0.5789], [-0.01001, -0.1982, -0.56893, 0.45179]]
1.1 1.3 1.282 [[0.0, 0.09833, 0.12704, 0.0735], [0.0, 1e-05, 0.18838, 1.42642]]
1.1 1.4 1.172 [[0.0, 0.13318, 0.24074, 0.2205], [0.0, -0.06668, -0.03657, 1.14627]]
1.1 1.5 1.041 [[0.0, 0.16803, 0.35443, 0.3675], [-0.0097, -0.16293, -0.30451, 0.81258]]
1.1 1.55 0.965 [[0.0, 0.18545, 0.41128, 0.441], [-0.01796, -0.21877, -0.45996, 0.61898]]
1.1 1.6 0.879 [[0.0, 0.20288, 0.46813, 0.5145], [-0.02724, -0.28149, -0.63455, 0.40154]]
ball
0.3 1.3 [[0.0174, 0.7379, 0.8573, 0.1149], [0.0031, 0.2138, 3.5846, 2.2304]]
0.3 1.4 [[0.0189, 0.8021, 1.1382, 0.3448], [0.0028, 0.1948, 3.2528, 1.7924]]
0.3 1.5 [[0.0203, 0.8662, 1.4192, 0.5746], [0.0025, 0.1721, 2.8576, 1.2706]]
0.3 1.6 [[0.0217, 0.9304, 1.7001, 0.8045], [0.0021, 0.1443, 2.3708, 0.6279]]
0.785 1.3 [[0.0515, 0.4831, 0.5976, 0.088], [0.0502, 0.5926, 1.8161, 1.7079]]
0.785 1.4 [[0.0572, 0.5458, 0.7871, 0.264], [0.0448, 0.5241, 1.5513, 1.3725]]
0.785 1.5 [[0.0628, 0.6085, 0.9767, 0.44], [0.0384, 0.4426, 1.2359, 0.9729]]
0.785 1.6 [[0.0685, 0.6712, 1.1662, 0.616], [0.0305, 0.3422, 0.8473, 0.4808]]
1 1.3 [[0.0436, 0.3201, 0.4209, 0.0711], [0.0545, 0.45, 1.0444, 1.3796]]
1 1.4 [[0.0491, 0.3698, 0.5614, 0.2133], [0.0471, 0.3811, 0.8271, 1.1086]]
1 1.5 [[0.0547, 0.4195, 0.7019, 0.3554], [0.0383, 0.2991, 0.5682, 0.7859]]
1 1.6 [[0.0602, 0.4692, 0.8424, 0.4976], [0.0275, 0.1981, 0.2492, 0.3883]]
1.2 1.3 [[0.0276, 0.1756, 0.2506, 0.0542], [0.0335, 0.2259, 0.5116, 1.0521]]
1.2 1.4 [[0.0318, 0.2096, 0.3484, 0.1626], [0.0264, 0.1693, 0.3447, 0.8455]]
1.2 1.5 [[0.0359, 0.2436, 0.4463, 0.2711], [0.018, 0.1019, 0.1458, 0.5993]]
1.2 1.6 [[0.04, 0.2776, 0.5441, 0.3795], [0.0076, 0.0189, -0.0992, 0.2962]]
1.3 1.3 [[0.0192, 0.1142, 0.172, 0.0457], [0.019, 0.1232, 0.3249, 0.8874]]
1.3 1.4 [[0.0224, 0.1405, 0.2507, 0.1372], [0.0128, 0.0752, 0.1842, 0.7131]]
1.3 1.5 [[0.0256, 0.1669, 0.3294, 0.2286], [0.0054, 0.0181, 0.0165, 0.5055]]
1.3 1.6 [[0.0288, 0.1932, 0.408, 0.3201], [-0.0038, -0.0523, -0.19, 0.2498]]
1.4 1.3 [[0.0115, 0.0632, 0.1023, 0.0374], [0.0061, 0.0434, 0.1894, 0.7255]]
1.4 1.4 [[0.0138, 0.0827, 0.1636, 0.1122], [0.001, 0.0046, 0.0747, 0.583]]
1.4 1.5 [[0.0161, 0.1021, 0.2249, 0.1869], [-0.0051, -0.0416, -0.0618, 0.4133]]
1.4 1.6 [[0.0185, 0.1215, 0.2862, 0.2617], [-0.0127, -0.0984, -0.2299, 0.2042]]
1.5 1.3 [[0.0052, 0.0239, 0.0442, 0.0293], [-0.003, -0.0078, 0.099, 0.5
[... 565 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:06:18

````
command:
cd /WORK/PC-9010836; cat > notes.md <<'E'
# notes (18:20 UTC)
GENERAL THEOREM (proved on paper): any rotation-invariant prior supported in |theta|<=1, any lam in [0,1]: R_phys=R_NH. Contains R=pi/4, lam=1/2.
x=lam/(4(1-lam)); divide A,B by (1-lam)^2. sig=sin^2(1)=.70807. Facts on [0,1]: s^2, s^4, T=r s c nondecreasing => S2*T<=tau, S4*T<=sig*tau (Chebyshev), S4<=sig S2, tau<=sig T.
p1=T3+xT, p2=tau+xT, p3=.4tau+xT ; beta=(sqrt2/3)(p1,p2/sqrt3), b2=(sqrt2/3)p3.
F(0)>0: test vector e_b: (5A2+3As)p2>sqrt10 p3 (Abb+Aab), coefficientwise in x.
F(3As)<0: y1<=p1/(Aaa+3As)<=sqrt2 p3/(5A2), y2<=(p2/sqrt3)/(Abb+3As)<=(2/sqrt3)p3/(5A2), 2+4/3=10/3. Coefficientwise in x.
Radii inside support: posterior mean. lam=0 by continuity. Dual feasible for EVERY mu in (0,3As), rational arithmetic possible.
Completeness: icosahedron 2nd and 4th moments (elementary).
E
cat > src/gap.py <<'E'
# physical optimum of swap-even part by LP on rank-one seeds vs NH, when F(3As)>0
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from scipy.optimize import linprog
import scan as S
qx=(S.kr(1,3)+S.kr(3,1))/2**.5; sx=(S.kr(0,1)+S.kr(1,0))/2**.5
def go(lam,rs,ws,nit=60):
    A,B=S.build(lam,rs,ws); a,b,sz,q0=S.a,S.b,S.sz,S.q0
    V0=np.c_[a,b,sz,q0]; V1=np.c_[sx,qx]
    # mz=1 blocks: (sx, qxz); mz=2: q only (t=0)
    A0,B0=V0.T@A@V0,V0.T@B@V0;A1,B1=V1.T@A@V1,V1.T@B@V1
    As,A2=A0[2,2],A0[3,3];be=B0[:2,2];b2=B0[3,2]/(2/3)**.5
    from scipy.optimize import minimize_scalar
    c=lambda mu:4*([email redacted](A0[:2,:2]+mu*np.eye(2),be)+10/3*b2**2/(5*A2+3*As-mu))
    o=minimize_scalar(c,bounds=(0,3*As),method='bounded',options=dict(xatol=1e-12));nh=min(o.fun,c(0),c(3*As))
    rows=[];rh=[]
    def add(bl,r,v):
        AA,BB=(A0,B0) if bl==0 else (A1,B1)
        rh.append(v@(r*r*AA-2*r*BB)@v/3)
        rows.append([v[0]**2,v[1]**2,2*v[0]*v[1],v[2]**2,v[3]**2] if bl==0 else [0,0,0,v[0]**2,v[1]**2])
    rng=np.random.default_rng(1)
    for v in np.vstack([np.eye(4),rng.normal(size=(300,4))]): add(0,(v@B0@v)/(v@A0@v),v); w=v[2:]; 
    for v in rng.normal(size=(200,2)): add(1,(v@B1@v)/(v@A1@v),v)
    g=np.linspace(0,np.pi,1500)
    for it in range(nit):
        L=linprog(-np.array([1,1,0,3,5.]),A_ub=rows,b_ub=rh,bounds=[(-9,9)]*5,method='highs');y=L.x
        Y0=np.diag([y[0],y[1],y[3],y[4]]);Y0[0,1]=Y0[1,0]=y[2];Y1=np.diag(y[3:]);worst=0
        for bl,AA,BB,YY in((0,A0,B0,Y0),(1,A1,B1,Y1)):
            w,U=np.linalg.eigh((g[:,None,None]**2*AA-2*g[:,None,None]*BB)/3-YY);worst=min(worst,w[:,0].min())
            m=w[:,0];ii=[i for i in range(len(g)) if m[i]<-1e-14 and m[i]<=m[max(i-1,0)] and m[i]<=m[min(i+1,len(g)-1)]]
            for i in ii:
                v=U[i,:,0];r=(v@BB@v)/(v@AA@v);add(bl,abs(r),v if r>0 or bl==1 else v)
        if worst>-1e-13: break
    print('lam %.2f F0,F3 (%.3f,%.3f) phys gain in [%.10f,..] NH gain %.10f  diff %.2e worst %.1e it %d'%(lam,*S.F(lam,rs,ws)[:2],L.fun,nh,nh+L.fun,worst,it),L.fun)
one=np.array([1.])
for lam,r in((.5,.25),(.2,.42),(.2,.45),(.5,.45),(.05,.45),(.5,.49)): print('shell r/pi',r,end=' ');go(lam,np.array([r*np.pi]),one)
for lam in(.2,.5): print('ball .6pi',end=' ');go(lam,*S.ball(.6*np.pi))
E
python3 src/gap.py src
````

### TOOL RESULT  2026-12-27T18:06:22

````
shell r/pi 0.25 lam 0.50 F0,F3 (3.082,-0.471) phys gain in [0.0363892532,..] NH gain 0.0363893841  diff 7.28e-02 worst -7.8e-08 it 59 0.036389253204985116
shell r/pi 0.42 lam 0.20 F0,F3 (6.045,0.138) phys gain in [0.0837924623,..] NH gain 0.0837925220  diff 1.68e-01 worst -9.1e-08 it 59 0.08379246232238069
shell r/pi 0.45 lam 0.20 F0,F3 (9.940,0.376) phys gain in [0.0426642960,..] NH gain 0.0426646868  diff 8.53e-02 worst -5.9e-08 it 59 0.042664295995949425
shell r/pi 0.45 lam 0.50 F0,F3 (6.012,0.232) phys gain in [0.0146372041,..] NH gain 0.0146373368  diff 2.93e-02 worst -7.6e-08 it 59 0.014637204061507899
shell r/pi 0.45 lam 0.05 F0,F3 (15.311,0.369) phys gain in [0.0629387028,..] NH gain 0.0629389028  diff 1.26e-01 worst -3.0e-08 it 59 0.06293870283492613
shell r/pi 0.49 lam 0.50 F0,F3 (6.919,0.336) phys gain in [0.0007373547,..] NH gain 0.0007375578  diff 1.47e-03 worst -6.3e-08 it 59 0.0007373547443553317
ball .6pi lam 0.20 F0,F3 (27.731,3.757) phys gain in [0.0026236821,..] NH gain 0.0026239063  diff 5.25e-03 worst -9.0e-08 it 59 0.00262368207606317
ball .6pi lam 0.50 F0,F3 (15.120,1.521) phys gain in [0.0007514591,..] NH gain 0.0007517108  diff 1.50e-03 worst -5.3e-08 it 59 0.0007514590961132937
````

### TOOL CALL Bash  2026-12-27T18:09:34

````
command:
cd /WORK/PC-9010836; cat >> notes.md <<'E'
# 18:40 UTC STRONGER THEOREM: every rotation-invariant bounded prior, every lam in [0,1], NO sign condition (sign lemma above not needed).
g(mu)=4[beta^T(A+mu)^-1 beta+(10/3)b2^2/Q]+4bt^2/(Ao+Ae), Q=5A2+3As-mu, mu in [0,3As], convex. Dual feasible for all mu, value (1/3)E|th|^2-g(mu).
y=(A+mu)^-1 beta, c=y/|y|, P=c^T A c+mu. F(mu)=|y|^2-(10/3)b2^2/Q^2=-g'(mu)/4.
 case interior F=0: seed c+sqrt3 s_z+sgn sqrt5 q0.
 case F(0)<0 -> mu=0: seed sqrt(al) c+..., sqrt al=sqrt3|y|Q/(sqrt10|b2|)<=1, leftover (1-al)cc^T at t=0.
 case F(3As)>0 -> mu=3As: seed c+sqrt3 s+sgn sqrt(bq) q0, sqrt bq=sqrt(2/3)|b2|/(A2|y|)<=sqrt5, leftover (1-bq/5)P_q at t=0.
lam=0 by continuity, lam=1 trivial.
E
date -u
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: two Bell pairs attain the Bayesian Nagaoka-Hayashi bound.
Standard library, mpmath, numpy, sympy.  Run: python3 -I verify.py
Exact parts use Fractions, sympy or the field Q(sqrt5).  The enclosure of the value uses Fraction intervals."""
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp

OK = {}
def claim(n, good, text):
    OK[n] = bool(good); print("CLAIM %d: %s  %s" % (n, "PASS" if good else "FAIL", text), flush=True)
def sub(good, text):
    print("   [%s] %s" % ("ok" if good else "BAD", text), flush=True); return bool(good)

R3, R4 = range(3), range(4)
eps = {(0,1,2):1,(1,2,0):1,(2,0,1):1,(0,2,1):-1,(2,1,0):-1,(1,0,2):-1}
ep = lambda i,j,k: eps.get((i,j,k),0)

# ---------- small exact matrix kit ----------
def zeros(n,m): return [[Fr(0)]*m for _ in range(n)]
def add(*Ms): return [[sum(x) for x in zip(*rows)] for rows in zip(*Ms)]
def scal(a,M): return [[a*x for x in r] for r in M]
def tr(M): return [list(c) for c in zip(*M)]
def mul(A,B):
    Bt=[[(k,x) for k,x in enumerate(r) if x] for r in B]; m=len(B[0]); out=[]
    for r in A:
        o=[Fr(0)]*m
        for k,x in enumerate(r):
            if x:
                for j,y in Bt[k]: o[j]+=x*y
        out.append(o)
    return out
def eye(n): return [[Fr(int(i==j)) for j in range(n)] for i in range(n)]
def trace(M): return sum(M[i][i] for i in range(len(M)))
def outer(u,v): return [[a*b for b in v] for a in u]
def psd(M):
    """exact test of positive semidefiniteness by symmetric elimination"""
    M=[r[:] for r in M]; n=len(M)
    for i in range(n):
        for j in range(n):
            if M[i][j]!=M[j][i]: return False
    for k in range(n):
        d=M[k][k]
        if d<0: return False
        nz=[j for j in range(k+1,n) if M[k][j]]
        if d==0:
            if nz: return False
            continue
        for i in nz:
            f=M[k][i]/d
            for j in nz: M[i][j]-=f*M[k][j]
    return True

# rational projectors on R^4 x R^4, index 4i+j
def vec(d):
    v=[Fr(0)]*16
    for (i,j),x in d.items(): v[4*i+j]=Fr(x)
    return v
vA=vec({(0,0):1}); vB=vec({(1,1):1,(2,2):1,(3,3):1})                       # b = vB/sqrt3
vS=[vec({(0,i):1,(i,0):1}) for i in (1,2,3)]; vO=[vec({(0,i):1,(i,0):-1}) for i in (1,2,3)]   # /sqrt2
vV=[vec({(2,3):1,(3,2):-1}),vec({(3,1):1,(1,3):-1}),vec({(1,2):1,(2,1):-1})]                  # /sqrt2
Pa=outer(vA,vA); Pb=scal(Fr(1,3),outer(vB,vB)); P0=add(Pa,Pb)
pr=lambda L: scal(Fr(1,2),add(*[outer(x,x) for x in L]))
Ps,Po,Pv=pr(vS),pr(vO),pr(vV)
SW=[[Fr(int(i//4==j%4 and i%4==j//4)) for j in range(16)] for i in range(16)]
Pq=add(scal(Fr(1,2),add(eye(16),SW)),scal(-1,Ps),scal(-1,P0))
SEC={'0':P0,'s':Ps,'q':Pq,'o':Po,'v':Pv}
def gen(k):   # rotation generator J_k on R^4 x R^4 (e_k x .)
    E=zeros(4,4)
    for i in R3:
        for j in R3: E[i+1][j+1]=Fr(ep(k,j,i))
    G=zeros(16,16)
    for i,j,l in itertools.product(R4,R4,R4):
        G[4*i+l][4*j+l]+=E[i][j]; G[4*l+i][4*l+j]+=E[i][j]
    return G
J=[gen(k) for k in R3]

# ---------- CLAIM 1: model and structure ----------
def smom(a):   # mean of n1^a1 n2^a2 n3^a3 over the unit sphere
    if any(x%2 for x in a): return Fr(0)
    df=lambda m: 1 if m<=0 else m*df(m-2)
    N=sum(a); return Fr(df(a[0]-1)*df(a[1]-1)*df(a[2]-1), df(N+1))
def poly_AB(c,s,r,h,l4,one):
    """A and B_i of one shell |theta|=r from the definition. h=1-lam, l4=lam/4. Works for symbols and Fractions."""
    A=[[0]*16 for _ in range(16)]; B=[[[0]*16 for _ in range(16)] for _ in R3]
    def uu(idx,extra=None):
        co=one; a=[0,0,0]
        for i in idx:
            if i==0: co=co*c
            else: co=co*s; a[i-1]+=1
        if extra is not None: a[extra]+=1
        m=smom(a)
        return 0 if m==0 else co*(sp.Rational(m.numerator,m.denominator) if isinstance(one,sp.Basic) else m)
    for i,j,k,l in itertools.product(R4,repeat=4):
        for t in (None,0,1,2):
            x=h*h*uu((i,k,j,l),t)
            if j==l: x=x+h*l4*uu((i,k),t)
            if i==k: x=x+h*l4*uu((j,l),t)
            if i==k and j==l and t is None: x=x+l4*l4
            if t is None: A[4*i+j][4*k+l]=x
            else: B[t][4*i+j][4*k+l]=r*x
    return A,B
def scalars(m,h,l4):
    """closed forms from moments m=(C2,C4,T1,T3). beta=(sqrt2/3)(p1,p2/sqrt3), b2=(sqrt2/3)p3, Aab off-diagonal X/sqrt3"""
    C2,C4,T1,T3=m; S2=1-C2; X=C2-C4; S4=1-2*C2+C4; H=h*h; k=h*l4; w=l4*l4; th=Fr(1,3) if not isinstance(h,sp.Basic) else sp.Rational(1,3)
    return dict(Aaa=H*C4+2*k*C2+w, Abb=H*S4*th+2*k*S2*th+w, X=H*X, As=2*H*X*th+k*(C2+S2*th)+w,
        A2=2*H*S4*th/5+2*k*S2*th+w, Ao=k*(C2+S2*th)+w, Ae=2*k*S2*th+w,
        p1=H*T3+k*T1, p2=H*(T1-T3)+k*T1, p3=2*H*(T1-T3)/5+k*T1, bt=k*T1*th)
def structured(d):
    """A and B_i rebuilt from the scalars, all entries rational in them"""
    add2=lambda *M:[[sum(x) for x in zip(*r)] for r in zip(*M)]
    sc=lambda a,M:[[a*x for x in r] for r in M]
    q=lambda n,m: (sp.Rational(n,m) if isinstance(d['As'],sp.Basic) else Fr(n,m))
    con=(lambda M:[[sp.Rational(x.numerator,x.denominator) for x in r] for r in M]) if isinstance(d['As'],sp.Basic) else (lambda M:M)
    out=lambda u,v: con(outer(u,v))
    A=add2(sc(d['Aaa'],con(Pa)),sc(d['Abb'],con(Pb)),sc(d['X']*q(1,3),add2(out(vA,vB),out(vB,vA))),
        sc(d['As'],con(Ps)),sc(d['A2'],con(Pq)),sc(d['Ao'],con(Po)),sc(d['Ae'],con(Pv)))
    B=[]
    for i in R3:
        # <a|B_i|s_i>=sqrt2 p1/3 , s_i=vS/sqrt2 ; <b|B_i|s_i>=sqrt2 p2/(3 sqrt3)
        G=add2(sc(d['p1']*q(1,3),out(vA,vS[i])),sc(d['p2']*q(1,9),out(vB,vS[i])))
        # <T|B_i|s_j>=b2 T_ij with b2=sqrt2 p3/3 : sum_j b2 proj(e_i o e_j) s_j^T
        for j in R3:
            t=vec({(i+1,j+1):Fr(1,2)}); t2=vec({(j+1,i+1):Fr(1,2)}); t=[x+y for x,y in zip(t,t2)]
            if i==j: t=[x-y/3 for x,y in zip(t,vB)]
            G=add2(G,sc(d['p3']*q(1,3),out(t,vS[j])))
        for j in R3:
            for k in R3:
                if ep(i,j,k): G=add2(G,sc(d['bt']*q(1,2)*ep(i,j,k)*SGN,out(vO[j],vV[k])))
        B.append(add2(G,[list(x) for x in zip(*G)]))
    return A,B
SGN=1
def check1():
    good=True
    # Bell basis f_0=|Phi>, f_j=-i(1 x sigma_j)|Phi>, exact in Gaussian integers (vectors times sqrt2)
    sig=[np.array([[0,1],[1,0]],object),np.array([[0,-1j],[1j,0]],object),np.array([[1,0],[0,-1]],object)]
    Phi=np.array([1,0,0,1],object); I2=np.array([[1,0],[0,1]],object)
    F=[Phi]+[-1j*np.kron(I2,s).dot(Phi) for s in sig]
    gram=[[sum(complex(x).conjugate()*y for x,y in zip(f,g)) for g in F] for f in F]
    good&=sub(all(gram[i][j]==2*(i==j) for i in R4 for j in R4),"Bell vectors f_0..f_3 orthonormal, so (1 x U)|Phi> = cos r f_0 + sin r sum n_j f_j")
    # the channel itself, with a matrix exponential, for random theta
    rng=np.random.default_rng(3); err=0
    from numpy.linalg import eigh
    Fm=np.array([[complex(x) for x in f] for f in F]).T/2**.5; Pd=np.outer(Phi.astype(float),Phi.astype(float))/2
    for _ in range(20):
        th=rng.normal(size=3); lam=rng.uniform(); r=np.linalg.norm(th); H=sum(t*np.array(s,complex) for t,s in zip(th,sig))
        w,V=eigh(H); U=(V*np.exp(-1j*w))@V.conj().T; rho=np.zeros((4,4),complex)
        for i in range(2):
            for j in range(2):
                T=Pd[2*i:2*i+2,2*j:2*j+2]; rho[2*i:2*i+2,2*j:2*j+2]=(1-lam)*U@[email redacted]().T+lam*np.trace(T)*np.eye(2)/2
        u=np.r_[np.cos(r),np.sin(r)*th/r]; err=max(err,abs(Fm.conj().T@rho@Fm-((1-lam)*np.outer(u,u)+lam*np.eye(4)/4)).max())
    good&=sub(err<1e-13,"one-pair state equals (1-lam) u u^T + lam/4 in that basis, 20 random channels, error %.1e"%err)
    c,s,r,h=sp.symbols('c s r h'); l4=(1-h)/4
    A,B=poly_AB(c,s,r,h,l4,sp.Integer(1))
    d=scalars((c**2,c**4,r*s*c,r*s*c**3),h,l4); red=lambda e: sp.rem(sp.expand(e),s**2+c**2-1,s)
    A2,B2=structured(d)
    bad=sum(red(A[i][j]-A2[i][j])!=0 for i in range(16) for j in range(16))
    badB=sum(red(B[t][i][j]-B2[t][i][j])!=0 for t in R3 for i in range(16) for j in range(16))
    good&=sub(bad==0 and badB==0,"block structure and closed forms of A, B_i: 1024 exact polynomial identities in (c,s,r,lam)")
    d['p3']=d['p2']; _,B3=structured(d)
    good&=sub(any(red(B[t][i][j]-B3[t][i][j])!=0 for t in R3 for i in range(16) for j in range(16)),"negative control: a wrong closed form for b2 is detected")
    return good

# ---------- CLAIM 2: completeness ----------
class Q5:
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): o=o if isinstance(o,Q5) else Q5(o); return Q5(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __mul__(s,o): o=o if isinstance(o,Q5) else Q5(o); return Q5(s.a*o.a+5*s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def __eq__(s,o): o=o if isinstance(o,Q5) else Q5(o); return s.a==o.a and s.b==o.b
def ico():   # 12 vertices times sqrt(1+phi^2), and 1/(1+phi^2)=(5-sqrt5)/10
    g=Q5(Fr(1,2),Fr(1,2)); V=[]
    for x in (1,-1):
        for y in (1,-1):
            a,b,z=Q5(x),y*g,Q5(0); V+=[(z,a,b),(a,b,z),(b,z,a)]
    return V,Q5(Fr(1,2),Fr(-1,10))
def check2(corrupt=False):
    V,nn=ico(); good=True; w=[1]*12
    if corrupt: w[0]=2
    mean=lambda f: Fr(1,12)*sum((wi*f(v) for wi,v in zip(w,V)),Q5(0))
    d=lambda i,j:int(i==j); I=list(itertools.product(R3,repeat=2))
    e0=all(mean(lambda v:v[i]*v[i2]*v[j])==0 and mean(lambda v:v[i])==0 for i in R3 for i2 in R3 for j in R3)
    e2=all(nn*mean(lambda v:v[i]*v[j])==Fr(d(i,j),3) for i,j in I)
    e4=all(nn*nn*mean(lambda v:v[i]*v[j]*v[k]*v[l])==Fr(d(i,j)*d(k,l)+d(i,k)*d(j,l)+d(i,l)*d(j,k),15) for i,j in I for k,l in I)
    if corrupt: return e0 and e2 and e4
    good&=sub(e0 and e2 and e4,"icosahedron means of n, n n, n n n, n n n n equal the sphere means, exact in Q(sqrt5)")
    # with these means: 5*(3/2)*mean (nn-1/3)(nn-1/3)^T = P_q, 3 mean s(n)s(n)^T = P_s, (3/2) mean (1-nn) = 1
    T=zeros(16,16)
    for i,j in I:
        for k,l in I: T[4*i+j+5][4*k+l+5]=Fr(15,2)*(Fr(d(i,j)*d(k,l)+d(i,k)*d(j,l)+d(i,l)*d(j,k),15)-Fr(d(i,j)*d(k,l),9))
    good&=sub(T==Pq,"averaged spin-2 part of the seed is the projector P_q, exact")
    good&=sub(add(P0,Ps,Pq,Po,Pv)==eye(16) and all(mul(SEC[x],SEC[y])==(SEC[x] if x==y else zeros(16,16)) for x in SEC for y in SEC),"five sector projectors are orthogonal and sum to 1, exact")
    good&=sub(not check2(True),"negative control: a corrupted weight breaks the moment identities")
    return good

# ---------- CLAIM 3: dual point ----------
def moments(shells):
    return tuple(sum(w*f(r,c,s) for w,r,c,s in shells) for f in (lambda r,c,s:c*c,lambda r,c,s:c**4,lambda r,c,s:r*s*c,lambda r,c,s:r*s*c**3))
def gfun(d,mu):
    """g(mu), rational in the scalars: beta^T(A+mu)^-1 beta = (2/9)(D p1^2 -2 X p1 p2/3 + Aa p2^2/3)/det"""
    a,b=d['Aaa']+mu,d['Abb']+mu; det=a*b-d['X']*d['X']/3
    q=Fr(2,9)*(b*d['p1']*d['p1']-Fr(2,3)*d['X']*d['p1']*d['p2']+a*d['p2']*d['p2']/3)/det
    return 4*q+Fr(40,3)*Fr(2,9)*d['p3']*d['p3']/(5*d['A2']+3*d['As']-mu)+4*d['bt']*d['bt']/(d['Ao']+d['Ae'])
def dual(d,A,B,mu,useC=True):
    """rational 64x64 slack S and Y"""
    As,A2,Ao,Ae=(d[k] for k in ('As','A2','Ao','Ae')); nu=(1-mu/As)/2
    Kop=add(scal(As*nu/3,Ps),scal(-A2/6,Pq),scal(-Ao/3,Po),scal(-Ae/3,Pv)); JK=[mul(J[k],Kop) for k in R3]
    K=[[add(*[scal(Fr(ep(k,i,j)),JK[k]) for k in R3]) for j in R3] for i in R3]
    a,b,X=d['Aaa']+mu,d['Abb']+mu,d['X']; det=a*b-X*X/3
    # N=(A+mu)^{-1} on span(a,b): off-diagonal -X/sqrt3/det
    ab=add(outer(vA,vB),outer(vB,vA)); N=scal(1/det,add(scal(b,Pa),scal(a,Pb),scal(-X/3,ab)))
    A0=mul(P0,mul(A,P0)); p,w=Fr(3,2)*A2,Fr(3,5)*As*(1+nu)
    Xd=[]; okC=True
    for i in R3:
        BP=mul(P0,mul(B[i],Ps))
        x=scal(2,mul(A0,mul(N,BP))); y=tr(scal(2*mu,mul(N,BP)))
        if not useC: x,y=BP,tr(BP)
        sq=mul(Pq,mul(B[i],Ps)); ov=mul(Pv,mul(B[i],Po))
        m=add(x,y,scal(2*p/(p+w),sq),scal(2*w/(p+w),tr(sq)),scal(2*Ae/(Ao+Ae),ov),scal(2*Ao/(Ao+Ae),tr(ov)))
        okC&=scal(Fr(1,2),add(m,tr(m)))==B[i]; Xd.append(scal(Fr(1,3),m))
    okK=all(K[i][j]==scal(-1,K[j][i]) and K[i][j]==scal(-1,tr(K[i][j])) for i in R3 for j in R3)
    # explicit Y
    z=scal(Fr(1,1),mul(N,mul(P0,mul(B[0],Ps)))); zz=mul(z,tr(z))          # y y^T with y=(A+mu)^{-1} beta
    b22=Fr(2,9)*d['p3']**2; bt2=d['bt']**2
    ayy=trace(mul(A0,zz))
    Y=add(scal(-4*mu,zz),scal(-(4*ayy+4*p*b22/(p+w)**2)/3,Ps),scal(-4*w*b22/(p+w)**2/5,Pq),
          scal(-4*Ae*bt2/(Ao+Ae)**2/3,Po),scal(-4*Ao*bt2/(Ao+Ae)**2/3,Pv))
    S=zeros(64,64)
    for i in R3:
        for j in R3:
            for r in range(16):
                for c in range(16): S[16*i+r][16*j+c]=K[i][j][r][c]+(A[r][c]/3 if i==j else 0)
        for r in range(16):
            for c in range(16): S[16*i+r][48+c]=-Xd[i][r][c]; S[48+c][16*i+r]=-Xd[i][r][c]
    for r in range(16):
        for c in range(16): S[48+r][48+c]=-Y[r][c]
    return S,Y,okC,okK
def rshell(rng):
    a,b=rng.randint(1,9),rng.randint(1,9); n=a*a+b*b
    return Fr(rng.randint(1,30),10),Fr(a*a-b*b,n),Fr(2*a*b,n)
def LS():
    """L.S on R^3 x R^16 is -sum_k J3_k x J_k. exact annihilating polynomials give its eigenvalues on each sector"""
    M=zeros(48,48)
    for k in R3:
        for i in R3:
            for j in R3:
                if ep(k,i,j):
                    for r in range(16):
                        for c in range(16): M[16*i+r][16*j+c]+=ep(k,i,j)*J[k][r][c]
    ok=True
    for name,ev in (('0',(0,)),('s',(1,-1,-2)),('o',(1,-1,-2)),('v',(1,-1,-2)),('q',(2,-1,-3))):
        E=zeros(48,48)
        for i in R3:
            for r in range(16):
                for c in range(16): E[16*i+r][16*i+c]=SEC[name][r][c]
        W=E
        for e in ev: W=mul(add(M,scal(Fr(-e),eye(48))),W)
        ok&=W==zeros(48,48)
    return ok
def check3():
    good=sub(LS(),"L.S has eigenvalues 1,-1,-2 on spin 1 and 2,-1,-3 on spin 2, exact annihilating polynomials"); rng=random.Random(5)
    n=0; allok=True; ctrl=True
    for it in range(8):
        lam=Fr(rng.randint(1,19),20); m=rng.randint(1,3); ws=[Fr(rng.randint(1,5)) for _ in range(m)]
        sh=[(w/sum(ws),)+rshell(rng) for w in ws]; h,l4=1-lam,lam/4
        AB=[poly_AB(c,s,r,h,l4,Fr(1)) for _,r,c,s in sh]
        A=[[sum(w*ab[0][i][j] for (w,_,_,_),ab in zip(sh,AB)) for j in range(16)] for i in range(16)]
        B=[[[sum(w*ab[1][t][i][j] for (w,_,_,_),ab in zip(sh,AB)) for j in range(16)] for i in range(16)] for t in R3]
        d=scalars(moments(sh),h,l4)
        for mu in ((Fr(0),3*d['As']) if it<2 else (3*d['As']*Fr(rng.randint(1,19),20),)):
            S,Y,oC,oK=dual(d,A,B,mu); ok=oC and oK and psd(S) and trace(Y)==-gfun(d,mu); allok&=ok; n+=1
            if it in (1,2):
                for i in range(48,64): S[i][i]-=Fr(1,10**6)
                S2=dual(d,A,B,mu,False)[0]; ctrl&=(not psd(S)) and (not psd(S2))
    good&=sub(allok,"%d random exact instances (noise, prior, mu, with both ends mu=0 and mu=3A_s): constraints, S>=0, Tr Y=-g(mu)"%n)
    good&=sub(ctrl,"negative controls: Y raised by 1e-6, or the antisymmetric multiplier dropped on spin 0, makes S indefinite")
    return good

# ---------- CLAIM 4: equality for every isotropic prior ----------
def mpdata(sh,lam):
    h,l4=1-lam,lam/4; m=[mp.mpf(0)]*4; r2=mp.mpf(0)
    for w,r in sh:
        c,s=mp.cos(r),mp.sin(r); r2+=w*r*r
        for i,x in enumerate((c*c,c**4,r*s*c,r*s*c**3)): m[i]+=w*x
    return {k:mp.mpf(1)*v for k,v in scal_mp(m,h,l4).items()},r2
def scal_mp(m,h,l4):
    C2,C4,T1,T3=m; S2=1-C2; X=C2-C4; S4=1-2*C2+C4; H=h*h; k=h*l4; w=l4*l4
    return dict(Aaa=H*C4+2*k*C2+w,Abb=H*S4/3+2*k*S2/3+w,X=H*X,As=2*H*X/3+k*(C2+S2/3)+w,A2=2*H*S4/15+2*k*S2/3+w,
        Ao=k*(C2+S2/3)+w,Ae=2*k*S2/3+w,p1=H*T3+k*T1,p2=H*(T1-T3)+k*T1,p3=2*H*(T1-T3)/5+k*T1,bt=k*T1/3)
def solve(d):
    """returns case, mu, c, |y|, b2, F"""
    be=(mp.sqrt(2)/3*d['p1'],mp.sqrt(2)/3/mp.sqrt(3)*d['p2']); b2=mp.sqrt(2)/3*d['p3']; X=d['X']/mp.sqrt(3)
    def y(mu):
        a,b=d['Aaa']+mu,d['Abb']+mu; D=a*b-X*X; return (b*be[0]-X*be[1])/D,(a*be[1]-X*be[0])/D
    F=lambda mu:(lambda v:v[0]**2+v[1]**2)(y(mu))-mp.mpf(10)/3*b2**2/(5*d['A2']+3*d['As']-mu)**2
    lo,hi=mp.mpf(0),3*d['As']
    if F(lo)<=0: case,mu='mu=0',lo
    elif F(hi)>=0: case,mu='mu=3As',hi
    else:
        case='interior'
        for _ in range(200):
            mid=(lo+hi)/2
            if F(mid)>0: lo=mid
            else: hi=mid
        mu=(lo+hi)/2
    v=y(mu); ny=mp.sqrt(v[0]**2+v[1]**2); return case,mu,(v[0]/ny,v[1]/ny),ny,b2,F
def povm(d,sol):
    """explicit list of (t, matrix) in R^4 x R^4, 25 outcomes"""
    case,mu,c,ny,b2,F=sol; r2,r3=mp.sqrt(2),mp.sqrt(3); sg=1 if b2>=0 else -1; Q=5*d['A2']+3*d['As']-mu
    sal=mp.mpf(1); sbq=mp.sqrt(5)
    if case=='mu=0': sal=r3*ny*Q/(mp.sqrt(10)*abs(b2))
    if case=='mu=3As': sbq=mp.sqrt(mp.mpf(2)/3)*abs(b2)/(d['A2']*ny)
    X=d['X']/r3; be=(r2/3*d['p1'],r2/3/r3*d['p2'])
    cAc=c[0]**2*d['Aaa']+2*c[0]*c[1]*X+c[1]**2*d['Abb']; cb=c[0]*be[0]+c[1]*be[1]
    rs=2*(sal*r3*cb+sbq*mp.sqrt(2)*abs(b2))/(sal**2*cAc+3*d['As']+sbq**2*d['A2'])
    ra=2*abs(d['bt'])/(d['Ao']+d['Ae']); g=(1 if d['bt']>=0 else -1)*SGN
    fv=lambda L:[mp.mpf(x.numerator)/x.denominator for x in L]
    a=fv(vA); b=[x/r3 for x in fv(vB)]; s=[[x/r2 for x in fv(v)] for v in vS]; o=[[x/r2 for x in fv(v)] for v in vO]; vv=[[x/r2 for x in fv(v)] for v in vV]
    ph=(1+mp.sqrt(5))/2; nn=mp.sqrt(1+ph*ph); outs=[]
    for x in (1,-1):
        for yy in (ph,-ph):
            for n in ((0,x,yy),(x,yy,0),(yy,0,x)):
                n=[mp.mpf(t)/nn for t in n]
                q=[mp.mpf(0)]*16
                for i in R3:
                    for j in R3: q[4*(i+1)+j+1]=mp.sqrt(mp.mpf(3)/2)*(n[i]*n[j]-(mp.mpf(1)/3 if i==j else 0))
                psi=[sal*(c[0]*a[k]+c[1]*b[k])+r3*sum(n[i]*s[i][k] for i in R3)+sg*sbq*q[k] for k in range(16)]
                outs.append(([rs*t for t in n],[[u*v/12 for v in psi] for u in psi]))
                # p(e)=o(e)+g v(n x e) for e orthogonal to n
                M=[[mp.mpf(0)]*16 for _ in range(16)]
                for l in R3:
                    e=[(1 if l==i else 0)-n[l]*n[i] for i in R3]; ne=[sum(ep(i,j,k)*n[j]*e[k] for j in R3 for k in R3) for i in R3]
                    p=[sum(e[i]*o[i][k]+g*ne[i]*vv[i][k] for i in R3) for k in range(16)]
                    for u in range(16):
                        if p[u]:
                            for v in range(16): M[u][v]+=p[u]*p[v]/8
                outs.append(([ra*t for t in n],M))
    dd=[-c[1]*a[k]+c[0]*b[k] for k in range(16)]; cc=[c[0]*a[k]+c[1]*b[k] for k in range(16)]
    outs.append(([mp.mpf(0)]*3,[[dd[i]*dd[j]+(1-sal**2)*cc[i]*cc[j]+(1-sbq**2/5)*mp.mpf(Pq[i][j].numerator)/Pq[i][j].denominator for j in range(16)] for i in range(16)]))
    return outs,rs,ra,sal,sbq
def risk(outs,sh,lam):
    """cost straight from the definition: shells integrated with exact sphere means, no block structure"""
    A=[[mp.mpf(0)]*16 for _ in range(16)]; B=[[[mp.mpf(0)]*16 for _ in range(16)] for _ in R3]; r2=mp.mpf(0)
    toF=lambda x: mp.mpf(x.numerator)/x.denominator
    for w,r in sh:
        a,b=poly_AB_mp(mp.cos(r),mp.sin(r),r,1-lam,lam/4); r2+=w*r*r
        for i in range(16):
            for j in range(16):
                A[i][j]+=w*a[i][j]
                for t in R3: B[t][i][j]+=w*b[t][i][j]
    tot=r2
    for t,M in outs:
        tt=sum(x*x for x in t)
        tot+=sum(M[i][j]*(tt*A[i][j]-2*sum(t[k]*B[k][i][j] for k in R3)) for i in range(16) for j in range(16) if M[i][j])
    comp=max(abs(sum(M[i][j] for _,M in outs)-(i==j)) for i in range(16) for j in range(16))
    return tot/3,comp
SM={}
def poly_AB_mp(c,s,r,h,l4):
    A=[[mp.mpf(0)]*16 for _ in range(16)]; B=[[[mp.mpf(0)]*16 for _ in range(16)] for _ in R3]
    def uu(idx,e):
        key=(idx,e)
        if key not in SM:
            a=[0,0,0]
            for i in idx:
                if i: a[i-1]+=1
            if e is not None: a[e]+=1
            SM[key]=(smom(a),sum(i==0 for i in idx))
        m,z=SM[key]
        return 0 if m==0 else mp.mpf(m.numerator)/m.denominator*c**z*s**(len(idx)-z)
    for i,j,k,l in itertools.product(R4,repeat=4):
        for t in (None,0,1,2):
            x=h*h*uu((i,k,j,l),t)
            if j==l: x+=h*l4*uu((i,k),t)
            if i==k: x+=h*l4*uu((j,l),t)
            if t is None: A[4*i+j][4*k+l]=x+(l4*l4 if i==k and j==l else 0)
            else: B[t][4*i+j][4*k+l]=r*x
    return A,B
def gmp(d,mu):
    a,b=d['Aaa']+mu,d['Abb']+mu; X=d['X']; det=a*b-X*X/3
    q=mp.mpf(2)/9*(b*d['p1']**2-2*X*d['p1']*d['p2']/3+a*d['p2']**2/3)/det
    return 4*q+mp.mpf(80)/27*d['p3']**2/(5*d['A2']+3*d['As']-mu)+4*d['bt']**2/(d['Ao']+d['Ae'])
def check4():
    mp.mp.dps=50; rng=random.Random(11); cases={}; worst=[mp.mpf(0)]*3; rad=True; amp=True; ctrl=True; done=0
    want={'interior':8,'mu=0':5,'mu=3As':5}
    while any(cases.get(k,0)<v for k,v in want.items()) and done<20000:
        done+=1; m=rng.randint(1,3); ws=[rng.uniform(.05,1) for _ in range(m)]
        sh=[(mp.mpf(w)/mp.fsum(ws),mp.mpf(rng.uniform(.05,3.1))) for w in ws]; lam=mp.mpf(rng.choice([.001,.01,.1,.3,.5,.7,.9,.99]))
        d,r2=mpdata(sh,lam); sol=solve(d)
        if cases.get(sol[0],0)>=want[sol[0]]: continue
        cases[sol[0]]=cases.get(sol[0],0)+1
        outs,rs,ra,sal,sbq=povm(d,sol); R,comp=risk(outs,sh,lam); D=r2/3-gmp(d,sol[1])
        worst=[max(worst[0],abs(R-D)),max(worst[1],comp),0]; Rm=max(r for _,r in sh)
        rad&=0<=rs<=Rm and 0<=ra<=Rm; amp&=sal<=1 and sbq<=mp.sqrt(5)
        if cases[sol[0]]==1:
            mu=sol[1]; other=mu+d['As']/10 if mu<d['As'] else mu-d['As']/10; ctrl&=r2/3-gmp(d,other)<D-mp.mpf(10)**-12
    good=sub(all(cases.get(k,0)>=v for k,v in want.items()),"random isotropic priors with 1 to 3 shells, noise .001 to .99, all cases met: %s"%cases)
    good&=sub(worst[0]<mp.mpf(10)**-40 and worst[1]<mp.mpf(10)**-40,"measurement risk minus dual value <= %s, completeness error <= %s (50 digits)"%(mp.nstr(worst[0],2),mp.nstr(worst[1],2)))
    good&=sub(rad and amp,"estimates stay inside the support radius, leftover weights are nonnegative")
    good&=sub(ctrl,"negative control: a shifted mu gives a strictly smaller dual value")
    return good

# ---------- CLAIM 5: the stated experiment, rational interval arithmetic ----------
class Iv:
    """closed interval with Fraction ends, outward rounded to 2^-400"""
    G=1<<400
    __slots__=('l','u')
    def __init__(s,l,u=None):
        l=Fr(l); u=l if u is None else Fr(u); assert l<=u
        s.l=Fr((l*Iv.G).__floor__(),Iv.G); s.u=Fr((u*Iv.G).__ceil__(),Iv.G)
    @staticmethod
    def of(x): return x if isinstance(x,Iv) else Iv(x)
    def __add__(s,o): o=Iv.of(o); return Iv(s.l+o.l,s.u+o.u)
    __radd__=__add__
    def __neg__(s): return Iv(-s.u,-s.l)
    def __sub__(s,o): return s+(-Iv.of(o))
    def __rsub__(s,o): return Iv.of(o)-s
    def __mul__(s,o):
        o=Iv.of(o); p=(s.l*o.l,s.l*o.u,s.u*o.l,s.u*o.u); return Iv(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(s,o):
        o=Iv.of(o); assert o.l>0 or o.u<0; return s*Iv(1/o.u,1/o.l)
    def __rtruediv__(s,o): return Iv.of(o)/s
    def __pow__(s,n):
        r=Iv(1)
        for _ in range(n): r=r*s
        return r
def isqrt_iv(n):
    from math import isqrt
    k=isqrt(n<<600); return Iv(Fr(k,1<<300),Fr(k+1,1<<300))
def pi_iv():     # Machin formula with alternating series remainder
    def at(q):
        s=Fr(0); k=0
        while True:
            t=Fr((-1)**k,(2*k+1)*q**(2*k+1)); 
            if abs(t)<Fr(1,10**100): return Iv(min(s,s+t),max(s,s+t))
            s+=t; k+=1
    return 16*at(5)-4*at(239)
def check5():
    mp.mp.dps=50; pi=pi_iv(); R=pi/4
    good=sub(pi.l<=Fr(int(mp.floor(mp.pi*mp.mpf(10)**45))+1,10**45) and pi.u>=Fr(int(mp.floor(mp.pi*mp.mpf(10)**45)),10**45) and pi.u-pi.l<Fr(1,10**90),"pi enclosed to 90 digits")
    k=3/R**3; c2=R*R/2-Fr(1,4); s2=3*R*R/4-Fr(3,8)
    C2=Fr(1,2)+k*c2/2; C4=Fr(3,8)+k*(c2/2-R/64); T1=k*s2/2; T3=k*(s2/4+(R**3/4-3*R/32)/8)
    q=lambda f: 3/(mp.pi/4)**3*mp.quad(lambda r:r*r*f(r),[0,mp.pi/4])
    num=[q(f) for f in (lambda r:mp.cos(r)**2,lambda r:mp.cos(r)**4,lambda r:r*mp.sin(r)*mp.cos(r),lambda r:r*mp.sin(r)*mp.cos(r)**3)]
    tm=lambda x:(mp.mpf(x.l.numerator)/x.l.denominator+mp.mpf(x.u.numerator)/x.u.denominator)/2
    good&=sub(max(abs(tm(a)-b) for a,b in zip((C2,C4,T1,T3),num))<mp.mpf(10)**-45,"closed forms of the four radial moments agree with quadrature to 45 digits")
    h,l4=Fr(1,2),Fr(1,8); d=scalars((C2,C4,T1,T3),h,l4); dm=scal_mp(num,mp.mpf(1)/2,mp.mpf(1)/8); sol=solve(dm)
    good&=sub(sol[0]=='interior',"stationary point is interior: mu = %s, 3A_s = %s"%(mp.nstr(sol[1],16),mp.nstr(3*dm['As'],12)))
    mu=Fr(int(sol[1]*mp.mpf(10)**35),10**35); good&=sub(0<mu<(3*d['As']).l,"rational mu lies in (0, 3A_s)")
    # lower bound: dual value at the rational mu
    low=(pi*pi/80-gfun(d,mu)).l
    # upper bound: measurement with a rational unit vector c, gain 4(sqrt3 c.beta+sqrt10 b2)^2/(3(c^T A c+3As+5A2))
    t=sol[2][1]/(1+sol[2][0]); t=Fr(int(t*mp.mpf(10)**35),10**35); c1,c2_=(1-t*t)/(1+t*t),2*t/(1+t*t); assert c1*c1+c2_*c2_==1
    r3,r10=isqrt_iv(3),isqrt_iv(10)
    n=r3*c1*d['p1']+c2_*d['p2']+r10*d['p3']; den=c1*c1*d['Aaa']+c2_*c2_*d['Abb']+2*c1*c2_*d['X']/r3+3*d['As']+5*d['A2']
    up=(pi*pi/80-Fr(4,3)*Fr(2,9)*n*n/den-4*d['bt']**2/(d['Ao']+d['Ae'])).u
    fl=lambda x,e: mp.nstr(mp.mpf(int((x*10**e).__floor__()))/mp.mpf(10)**e,e)
    good&=sub(low<=up and up-low<Fr(1,10**60),"certified: %s <= R_NH <= R_phys <= that + 1e-30, certified width %.1e"%(fl(low,30),float(up-low)))
    L=Fr('0.10476410769506'); good&=sub(L<low and up<L+Fr(1,10**14),"0.10476410769506 < R_NH <= R_phys < 0.10476410769507")
    rs=n*r3*0+2*(Fr(1,1)*n)/den*(isqrt_iv(2)/3); ra=2*d['bt']/(d['Ao']+d['Ae'])
    good&=sub(rs.u<R.l and ra.u<R.l,"estimate radii %.10f and %.10f are below pi/4"%(float(rs.l),float(ra.l)))
    # 25 outcomes in the original qubit basis, NH primal feasibility of its moments, floating point
    outs,rsm,ram,_,_=povm(dm,sol); mp.mp.dps=20
    N=[(np.array([float(x) for x in t]),np.array([[float(x) for x in r] for r in M])) for t,M in outs]
    sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]; Phi=np.array([1,0,0,1])/2**.5
    V=np.array([Phi]+[-1j*np.kron(np.eye(2),s)@Phi for s in sig]).T; W=np.kron(V,V); N=[(t,W@[email redacted]().T) for t,M in N]
    from numpy.polynomial.legendre import leggauss
    x,wx=leggauss(24); ct,wc=leggauss(8); Rf=np.pi/4; A=np.zeros((16,16),complex); B=np.zeros((3,16,16),complex); Pd=np.outer(Phi,Phi)
    for xi,wi in zip(x,wx):
        r=(xi+1)*Rf/2; wr=wi*Rf/2*3*r*r/Rf**3
        for c,wcc in zip(ct,wc):
            for f in range(12):
                n_=np.array([np.sqrt(1-c*c)*np.cos(f*np.pi/6),np.sqrt(1-c*c)*np.sin(f*np.pi/6),c])
                U=np.kron(np.eye(2),np.cos(r)*np.eye(2)-1j*np.sin(r)*sum(a*s for a,s in zip(n_,sig)))
                q1=.5*U@[email redacted]().T+np.eye(4)/8; kk=np.kron(q1,q1)*wr*wcc/24; A+=kk
                for i in R3: B[i]+=r*n_[i]*kk
    X=[sum(t[i]*M for t,M in N) for i in R3]; Lb=[[sum(t[i]*t[j]*M for t,M in N) for j in R3] for i in R3]
    comp=abs(sum(M for _,M in N)-np.eye(16)).max(); mine=min(np.linalg.eigvalsh(M)[0] for _,M in N)
    val=np.pi**2/80+sum(np.trace(A@Lb[i][i]-2*B[i]@X[i]).real for i in R3)/3
    G=np.block([[Lb[i][j] for j in R3]+[X[i]] for i in R3]+[[X[j].conj().T for j in R3]+[np.eye(16)]]); ge=np.linalg.eigvalsh(G)[0]
    good&=sub(len(N)==25 and comp<1e-13 and mine>-1e-14 and ge>-1e-13 and abs(val-float(low))<1e-13,"25 outcomes in the qubit basis: risk %.16f, completeness %.0e, least eigenvalues %.0e (measurement), %.0e (moment block)"%(val,comp,mine,ge))
    return good

if __name__=='__main__':
    # orientation sign of the o-v coupling: fixed once from the definition
    A,B=poly_AB(Fr(3,5),Fr(4,5),Fr(1),Fr(1,2),Fr(1,8),Fr(1))
    val=sum(vO[0][i]*B[2][i][j]*vV[1][j] for i in range(16) for j in range(16)); SGN=1 if val*ep(2,0,1)>0 else -1
    claim(1,check1(),"structure of A and B_i for every isotropic prior and noise level")
    claim(2,check2(),"the covariant measurement has 25 outcomes and is normalized")
    claim(3,check3(),"dual point feasible for every mu in [0,3A_s], value (1/3)E|theta|^2 - g(mu)")
    claim(4,check4(),"R_phys = R_NH = (1/3)E|theta|^2 - min g for isotropic priors, all three cases")
    claim(5,check5(),"stated experiment: R_phys = R_NH, value enclosed")
    sys.exit(0 if len(OK)==5 and all(OK.values()) else 1)
E
cd out; time python3 -I verify.py
````

### TOOL RESULT  2026-12-27T18:11:15

````
Exit code 1
Sun Dec 27 18:09:34 UTC 2026
   [ok] Bell vectors f_0..f_3 orthonormal, so (1 x U)|Phi> = cos r f_0 + sin r sum n_j f_j
   [ok] one-pair state equals (1-lam) u u^T + lam/4 in that basis, 20 random channels, error 5.0e-16
   [ok] block structure and closed forms of A, B_i: 1024 exact polynomial identities in (c,s,r,lam)
   [ok] negative control: a wrong closed form for b2 is detected
CLAIM 1: PASS  structure of A and B_i for every isotropic prior and noise level
   [ok] icosahedron means of n, n n, n n n, n n n n equal the sphere means, exact in Q(sqrt5)
   [ok] averaged spin-2 part of the seed is the projector P_q, exact
   [ok] five sector projectors are orthogonal and sum to 1, exact
   [ok] negative control: a corrupted weight breaks the moment identities
CLAIM 2: PASS  the covariant measurement has 25 outcomes and is normalized
   [ok] L.S has eigenvalues 1,-1,-2 on spin 1 and 2,-1,-3 on spin 2, exact annihilating polynomials
   [ok] 10 random exact instances (noise, prior, mu, with both ends mu=0 and mu=3A_s): constraints, S>=0, Tr Y=-g(mu)
   [ok] negative controls: Y raised by 1e-6, or the antisymmetric multiplier dropped on spin 0, makes S indefinite
CLAIM 3: PASS  dual point feasible for every mu in [0,3A_s], value (1/3)E|theta|^2 - g(mu)
   [BAD] random isotropic priors with 1 to 3 shells, noise .001 to .99, all cases met: {'mu=3As': 5, 'interior': 8}
   [ok] measurement risk minus dual value <= 4.8e-50, completeness error <= 5.3e-51 (50 digits)
   [ok] estimates stay inside the support radius, leftover weights are nonnegative
   [ok] negative control: a shifted mu gives a strictly smaller dual value
CLAIM 4: FAIL  R_phys = R_NH = (1/3)E|theta|^2 - min g for isotropic priors, all three cases
   [ok] pi enclosed to 90 digits
   [ok] closed forms of the four radial moments agree with quadrature to 45 digits
   [ok] stationary point is interior: mu = 0.1747769506922043, 3A_s = 0.294982047885
   [ok] rational mu lies in (0, 3A_s)
   [ok] certified: 0.104764107695067939126725015935 <= R_NH <= R_phys <= that + 1e-30, certified width 1.2e-71
   [ok] 0.10476410769506 < R_NH <= R_phys < 0.10476410769507
   [ok] estimate radii 0.2813781345 and 0.1205952214 are below pi/4
   [ok] 25 outcomes in the qubit basis: risk 0.1047641076950677, completeness 7e-16, least eigenvalues -1e-16 (measurement), -4e-16 (moment block)
CLAIM 5: PASS  stated experiment: R_phys = R_NH, value enclosed

real	1m40.225s
user	1m40.092s
sys	0m0.048s
````

### TOOL CALL Bash  2026-12-27T18:11:26

````
command:
cd /WORK/PC-9010836; cat > src/mu0.py <<'E'
import numpy as np
rng=np.random.default_rng(0)
def F0(r,w,lam):
    c,s=np.cos(r),np.sin(r);E=lambda f:(w*f).sum(-1)
    C2,C4,T1,T3=E(c*c),E(c**4),E(r*s*c),E(r*s*c**3);h=1-lam;k=h*lam/4;W=lam*lam/16;H=h*h;S2=1-C2;X=C2-C4;S4=1-2*C2+C4
    a=H*C4+2*k*C2+W;b=H*S4/3+2*k*S2/3+W;x=H*X/3**.5;As=2*H*X/3+k*(C2+S2/3)+W;A2=2*H*S4/15+2*k*S2/3+W
    p1=H*T3+k*T1;p2=(H*(T1-T3)+k*T1)/3**.5;p3=.4*H*(T1-T3)+k*T1
    D=a*b-x*x;y=np.hypot((b*p1-x*p2)/D,(a*p2-x*p1)/D)
    return y*(5*A2+3*As)/((10/3)**.5*abs(p3)+1e-300)
for rmax in(np.pi/2,np.pi,8):
  best=None
  for rep in range(30):
    n=200000;m=rng.integers(1,4);r=rng.uniform(0,rmax,(n,m));w=rng.dirichlet(np.ones(m)*.6,n);lam=1/(1+np.exp(rng.uniform(-9,6,n)))
    q=F0(r,w,lam);i=q.argmin()
    if best is None or q[i]<best[0]:best=(q[i],r[i],w[i],lam[i])
  # local refinement
  q,r,w,l=best;sc=.2
  for it in range(300):
    R=np.clip(r+sc*rng.normal(size=(2000,len(r))),1e-3,rmax);W=np.abs(w*np.exp(sc*rng.normal(size=(2000,len(r)))));W/=W.sum(1,keepdims=True)
    L=1/(1+np.exp(np.log((1-l)/l)+sc*3*rng.normal(size=2000)));z=F0(R,W,L);j=z.argmin()
    if z[j]<q:q,r,w,l=z[j],R[j],W[j],L[j]
    else:sc=max(sc*.9,1e-4)
  print(round(rmax,3),'min ratio',q,'r',r,'w',w,'lam',l)
E
time timeout 100 python3 src/mu0.py
````

### TOOL RESULT  2026-12-27T18:11:33

````
1.571 min ratio 1.5811403805984496 r [1.00000000e-03 1.57040994e+00] w [0.00668957 0.99331043] lam 7.800195063628439e-08
3.142 min ratio 1.581140384330285 r [1.00000000e-03 1.57040872e+00] w [0.02051248 0.97948752] lam 2.6221154501491752e-08
8 min ratio 1.5811394798790221 r [4.71216444e+00 1.00000000e-03] w [0.97076632 0.02923368] lam 2.65563605498685e-08

real	0m7.456s
user	0m7.216s
sys	0m0.232s
````

### TOOL CALL Bash  2026-12-27T18:11:50

````
command:
cd /WORK/PC-9010836; cat > src/patch.py <<'E'
import sys
p=sys.argv[1];t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
rep('def risk(outs,sh,lam):\n    """cost straight','''def artificial(rng):
    """covariant data (A,B) that need not come from a prior, used to reach the case mu=0"""
    f=lambda lo,hi: Fr(rng.randint(int(lo*1000),int(hi*1000)),1000)
    d=dict(Aaa=f(1,2),Abb=f(1,2),X=f(-1,1),As=f(.1,.5),A2=f(.1,.5),Ao=f(.1,1),Ae=f(.1,1),p1=f(-.3,.3),p2=f(-.3,.3),p3=f(-1,1),bt=f(-1,1))
    A,B=structured(d); m=lambda M:[[mp.mpf(x.numerator)/x.denominator for x in r] for r in M]
    return {k:mp.mpf(v.numerator)/v.denominator for k,v in d.items()},(m(A),[m(b) for b in B],mp.mpf(1))
def risk(outs,sh,lam,data=None):
    """cost straight''')
rep('''    for w,r in sh:
        a,b=poly_AB_mp(''','''    if data: A,B,r2=data
    for w,r in ([] if data else sh):
        a,b=poly_AB_mp(''')
rep('''want={'interior':8,'mu=0':5,'mu=3As':5}''','''want={'interior':8,'mu=3As':5}''')
rep('''    good=sub(all(cases.get(k,0)>=v''','''    art={}
    while any(art.get(k,0)<3 for k in ('interior','mu=0','mu=3As')):
        d,data=artificial(rng); sol=solve(d)
        if art.get(sol[0],0)>=3: continue
        art[sol[0]]=art.get(sol[0],0)+1; outs,rs,ra,sal,sbq=povm(d,sol); R,comp=risk(outs,None,None,data)
        worst=[max(worst[0],abs(R-(data[2]/3-gmp(d,sol[1])))),max(worst[1],comp),0]; amp&=sal<=1 and sbq<=mp.sqrt(5)
    sub(True,"cases met: priors %s, artificial covariant data %s"%(cases,art))
    good=sub(all(cases.get(k,0)>=v''')
rep('noise .001 to .99, all cases met: %s"%cases)','noise .001 to .99, and artificial covariant data for the case mu=0")')
i=t.index("    claim(1,check1()");j=t.index("    sys.exit(0 if")
t=t[:i]+'''    T={1:(check1,"structure of A and B_i for every isotropic prior and noise level"),
       2:(check2,"the covariant measurement has 25 outcomes and is normalized"),
       3:(check3,"dual point feasible for every mu in [0,3A_s], value (1/3)E|theta|^2 - g(mu)"),
       4:(check4,"R_phys = R_NH = (1/3)E|theta|^2 - min g for isotropic priors, all cases"),
       5:(check5,"stated experiment: R_phys = R_NH, value enclosed")}
    todo=[int(x) for x in sys.argv[1:]] or sorted(T)      # optional: verify.py 3 runs claim 3 only
    for n in todo: claim(n,T[n][0](),T[n][1])
    sys.exit(0 if len(OK)==len(todo) and all(OK.values()) else 1)
'''
open(p,'w').write(t)
E
python3 src/patch.py out/verify.py; cd out; mkdir -p /tmp/pc9010836
for n in 1 2 3 4 5; do ( s=$(date +%s); OMP_NUM_THREADS=1 python3 -I verify.py $n > /tmp/pc9010836/$n.log 2>&1; echo "claim $n exit $? $(( $(date +%s)-s )) s" ) & done; wait; grep -h -A9 "" /tmp/pc9010836/4.log | tail -8; grep -h "BAD\|FAIL\|Error" /tmp/pc9010836/*.log
````

### TOOL RESULT  2026-12-27T18:11:53

````
claim 2 exit 0 1 s
claim 5 exit 0 1 s
claim 1 exit 0 1 s
[1]   Done                    ( s=$(date +%s); OMP_NUM_THREADS=1 python3 -I verify.py $n > /tmp/pc9010836/$n.log 2>&1; echo "claim $n exit $? $(( $(date +%s)-s )) s" )
[2]   Done                    ( s=$(date +%s); OMP_NUM_THREADS=1 python3 -I verify.py $n > /tmp/pc9010836/$n.log 2>&1; echo "claim $n exit $? $(( $(date +%s)-s )) s" )
[5]+  Done                    ( s=$(date +%s); OMP_NUM_THREADS=1 python3 -I verify.py $n > /tmp/pc9010836/$n.log 2>&1; echo "claim $n exit $? $(( $(date +%s)-s )) s" )
claim 3 exit 0 1 s
[3]-  Done                    ( s=$(date +%s); OMP_NUM_THREADS=1 python3 -I verify.py $n > /tmp/pc9010836/$n.log 2>&1; echo "claim $n exit $? $(( $(date +%s)-s )) s" )
claim 4 exit 0 2 s
[4]+  Done                    ( s=$(date +%s); OMP_NUM_THREADS=1 python3 -I verify.py $n > /tmp/pc9010836/$n.log 2>&1; echo "claim $n exit $? $(( $(date +%s)-s )) s" )
   [ok] cases met: priors {'mu=3As': 5, 'interior': 8}, artificial covariant data {'mu=0': 3, 'interior': 3, 'mu=3As': 3}
   [ok] random isotropic priors with 1 to 3 shells, noise .001 to .99, and artificial covariant data for the case mu=0
   [ok] measurement risk minus dual value <= 4.8e-50, completeness error <= 5.3e-51 (50 digits)
   [ok] estimates stay inside the support radius, leftover weights are nonnegative
   [ok] negative control: a shifted mu gives a strictly smaller dual value
CLAIM 4: PASS  R_phys = R_NH = (1/3)E|theta|^2 - min g for isotropic priors, all cases
````

### TOOL CALL Bash  2026-12-27T18:11:56

````
command:
cd /WORK/PC-9010836; T=/TOOLS
(timeout 100 python3 -I $T/list_issues.py PC-9010836 > /tmp/a1 2>&1)& (timeout 100 python3 -I $T/list_issues.py PC-9010836 --comments 10836 >/tmp/a2 2>&1)&
(timeout 100 python3 -I $T/list_citing.py 2607.15398 --grep Nagaoka,Hayashi,attain >/tmp/a3 2>&1)& (timeout 100 python3 -I $T/list_citing.py 2511.16645 --grep Nagaoka,attain >/tmp/a4 2>&1)& 
(timeout 100 python3 -I $T/read_paper.py 2607.15398 --lines 255-266 >/tmp/a5 2>&1)& (timeout 100 python3 -I $T/read_paper.py 2511.16645 --lines 2264-2310 >/tmp/a6 2>&1)&
(timeout 100 python3 -I $T/read_paper.py 2302.14223 --lines 360-396 >/tmp/a7 2>&1)&
(curl -s -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/repos/Okidoki9903/unsolved-science/issues/4291' | python3 -I -c "import json,sys;d=json.load(sys.stdin);print(d.get('state'),d.get('comments'),d.get('title'),d.get('updated_at'))" >/tmp/a8 2>&1)&
(curl -s -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.datacite.org/dois?query=Nagaoka+AND+Hayashi+AND+Bayesian&page%5Bsize%5D=25&sort=-created' | python3 -I -c "
import json,sys
for x in json.load(sys.stdin)['data']: a=x['attributes'];print(a['created'][:10],x['id'],a['titles'][0]['title'][:110])" >/tmp/a9 2>&1)&
wait; for i in 1 2 3 4 5 6 7 8 9; do echo "== $i"; head -c 2600 /tmp/a$i; done; ls dl/z25147689 dl/z25027550
````

### TOOL CALL WebSearch  2026-12-27T18:11:57

````
query:
Bayesian Nagaoka-Hayashi bound attainable exactly covariant measurement SU(2) channel estimation Bell pairs isotropic prior equality proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T18:11:58

````
query:
doctoral thesis Bayesian multiparameter quantum estimation Nagaoka-Hayashi bound attainability semidefinite relaxation tight group covariant

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T18:11:58

````
query:
github.io OR zenodo Bayesian Nagaoka-Hayashi bound attained rotation-invariant prior depolarized rotation two copies tightness

mode:
standard
````

### TOOL RESULT  2026-12-27T18:12:39

````
[1]   Done                    ( timeout 100 python3 -I $T/list_issues.py PC-9010836 > /tmp/a1 2>&1 )
[5]   Done                    ( timeout 100 python3 -I $T/read_paper.py 2607.15398 --lines 255-266 > /tmp/a5 2>&1 )
[6]   Done                    ( timeout 100 python3 -I $T/read_paper.py 2511.16645 --lines 2264-2310 > /tmp/a6 2>&1 )
[7]   Done                    ( timeout 100 python3 -I $T/read_paper.py 2302.14223 --lines 360-396 > /tmp/a7 2>&1 )
[2]   Done                    ( timeout 100 python3 -I $T/list_issues.py PC-9010836 --comments 10836 > /tmp/a2 2>&1 )
[8]-  Done                    ( curl -s -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/repos/Okidoki9903/unsolved-science/issues/4291' | python3 -I -c "import json,sys;d=json.load(sys.stdin);print(d.get('state'),d.get('comments'),d.get('title'),d.get('updated_at'))" > /tmp/a8 2>&1 )
[3]   Done                    ( timeout 100 python3 -I $T/list_citing.py 2607.15398 --grep Nagaoka,Hayashi,attain > /tmp/a3 2>&1 )
[4]-  Done                    ( timeout 100 python3 -I $T/list_citing.py 2511.16645 --grep Nagaoka,attain > /tmp/a4 2>&1 )
[9]+  Done                    ( curl -s -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.datacite.org/dois?query=Nagaoka+AND+Hayashi+AND+Bayesian&page%5Bsize%5D=25&sort=-created' | python3 -I -c "
import json,sys
for x in json.load(sys.stdin)['data']: a=x['attributes'];print(a['created'][:10],x['id'],a['titles'][0]['title'][:110])" > /tmp/a9 2>&1 )
== 1
0 issue(s) name PC-9010836
== 2
0 issue(s) name PC-9010836
== 3
== public issues that name 2607.15398: 0
== papers that cite 2607.15398 (INSPIRE only, the list can be incomplete, so add a web search for the title): 1, 0 with nagaoka/hayashi/attain
== 4
== public issues that name 2511.16645: 0
== papers that cite 2511.16645: 17, 3 with nagaoka/attain
  2026-09-22  Dynamical, thermal, and ground-state multiparameter quantum metrology: Fundamental limits and their attainability in magnetometry  2609.25977
  2026-07-16  Saturating the Bayesian Nagaoka-Hayashi bound within numerical precision for the depolarization SU(2) rotation channel  2607.15398
  2026-07-08  Bayesian Gill-Massar Bound: An Attainable Lower Bound for Qubit Parameter Estimation  2607.07031
== 5
  255: Figure 1: Bayes risk and bounds for the $\mathrm{SU}(2)$ channel as a function of the depolarizing strength $\lambda$. Each number of channel uses $k$ is one hue, dark solid lines for the optimized probe and bright dashed lines of the same hue for the tensored Bell probe. Thick lines are the NH bound and thin lines the SLD bound. Markers are the achieved risk $\bar{\epsilon}^{\star}$, filled dots for the optimized probe and open circles for the Bell probe. Markers lying on the thick lines show attainment of the NH bound, and the offset to the thin lines is the incompatibility cost. The two achieved-risk curves of each hue meet as $\lambda$ grows, past which the tensored Bell probe is optimal. The gray line is the prior risk $r_{\mathrm{p}}^{2}/5$, approached by every curve as $\lambda\to 1$. All curves and markers are evaluated from the exact moments. Numerical parameters: the radial estimate grid has $n_{r}=21$ points uniformly spaced on $[0,r_{\mathrm{p}}]$, the parameter ball is sampled on a lattice of $14147$ points, a $31^{3}$ cubic lattice on $[-r_{\mathrm{p}},r_{\mathrm{p}}]^{3}$ restricted to the ball with equal weights, the depolarizing strength is sampled at 6 values of $\lambda$, and all semidefinite programs are solved with MOSEK 11.1.8 through YALMIP to its default primal-dual tolerance of $10^{-8}$.
  256: 
  257: ## VI Results
  258: 
  259: All results take the ball radius $r_{\mathrm{p}}=\pi/4$, for which $\bar{\epsilon}_{\mathrm{prior}}=\pi^{2}/80\approx 0.1234$, and two probe classes, which differ only in how the transposed input marginal $\sigma$ of Eq. ( 13 ) is treated. For the tensored Bell probe $\ket{\Phi^{+}}^{\otimes k}$, $\sigma=\mathbbm{1}/2^{k}$ is held fixed. For the optimi
[... 7602 more characters cut ...]
````

### TOOL RESULT  2026-12-27T18:12:45

````
Web search results for query: "doctoral thesis Bayesian multiparameter quantum estimation Nagaoka-Hayashi bound attainability semidefinite relaxation tight group covariant"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.14223"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2302.14223"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2302.14223v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.14223v1"},{"title":"Bayesian Nagaoka-Hayashi Bound for Multiparameter Quantum-State Estimation Problem","url":"https://ar5iv.labs.arxiv.org/html/2302.14223"},{"title":"Bayesian Monotone Metrics for Multiparameter Quantum Estimation","url":"https://arxiv.org/pdf/2607.01685"},{"title":"arxiv.org","url":"https://arxiv.org/html/2405.10525v2"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2511.16645"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2008.02612"},{"title":"Measurement incompatibility in Bayesian multiparameter quantum estimation","url":"https://arxiv.org/html/2511.16645v1"}]

I ran one search and didn't find a doctoral thesis matching this query. The results are research papers on the same topic, and none of them directly addresses attainability or tight group-covariant conditions.

- **Bayesian Nagaoka-Hayashi bound (Suzuki, 2023):** Jun Suzuki proposes a Bayesian version of the bound for estimating parametric families of quantum states, and shows it is tighter than the Bayesian quantum Cramér-Rao bounds. It can be efficiently computed as a semidefinite programming problem. ([arXiv:2302.14223](https://arxiv.org/abs/2302.14223))
- **Efficient computation (Conlon, Suzuki, Lam, Assad, 2020):** This paper extends the Nagaoka bound from two parameters to any number, and shows the minimization can be cast as a semidefinite program. It applies to separable measurements on a finite number of copies of the probe state, unlike the Holevo bound, which is only asymptotically attainable in general. ([arXiv:2008.02612](https://arxiv.org/pdf/2008.02612))
- **Lower bounds on the Bayesian bound (Suzuki and collaborators, 2024):** This work derives a one-parameter family of lower bounds on the Bayesian Nagaoka-Hayashi bound, analogous to the Holevo bound. ([arXiv:2405.10525](https://arxiv.org/html/2405.10525v2))
- **Measurement incompatibility (Albarelli, Branford, Rubio, 2025):** This paper gives conditions for achieving minimum quadratic losses in Bayesian multiparameter estimation. It uses the pretty good measurement, evaluated against the Nagaoka-Hayashi lower bound, to derive upper bounds. ([arXiv:2511.16645](https://arxiv.org/html/2511.16645v1))

For a thesis specifically, you could try searching a university repository or ProQuest with terms like "Nagaoka-Hayashi" and "dissertation."


````

### TOOL RESULT  2026-12-27T18:12:46

````
Web search results for query: "github.io OR zenodo Bayesian Nagaoka-Hayashi bound attained rotation-invariant prior depolarized rotation two copies tightness"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2302.14223"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.14223v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.14223"},{"title":"Bayesian Nagaoka-Hayashi Bound for Multiparameter Quantum-State Estimation Problem","url":"https://ar5iv.labs.arxiv.org/html/2302.14223"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2302.14223v1"},{"title":"Saturating the Bayesian Nagaoka-Hayashi bound within numerical precision for the depolarization SU(2) rotation channel","url":"https://arxiv.org/pdf/2607.15398"},{"title":"IEICE Transactions on Fundamentals of Electronics, Communications and Computer Sciences","url":"https://www.jstage.jst.go.jp/article/transfun/E107.A/3/E107.A_2023TAP0014/_article"},{"title":"arxiv.org","url":"https://arxiv.org/html/2405.10525v2"},{"title":"Bayesian Logarithmic Derivative Type Lower Bounds for Quantum Estimation","url":"https://arxiv.org/pdf/2405.10525"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2405.10525"}]

The search turned up the core Bayesian Nagaoka-Hayashi (BNH) literature but nothing on zenodo or github.io, and nothing specific to rotation-invariant priors or two-copy tightness. I dropped the OR operators from the query.

- **Original proposal:** Jun Suzuki's 2023 arXiv paper introduces a Bayesian version of the Nagaoka-Hayashi bound for estimating a parametric family of quantum states, and it can be efficiently computed as a semidefinite programming problem. The paper also proves that the new lower bound is tighter than the Bayesian quantum Cramér-Rao bounds. (arXiv:2302.14223)
- **Follow-up work:** A 2024 paper by Jianchao Zhang and collaborators derives one-parameter family of Bayesian logarithmic derivative type lower bounds in a closed form for the parameter independent weight matrix setting. It also shows that the latter bound generalizes previously known Bayesian lower bounds, reducing to the Personick bound and its variants as special cases. (arXiv:2405.10525)
- **Most relevant hit:** An arXiv preprint titled "Saturating the Bayesian Nagaoka-Hayashi bound within numerical precision for the depolarization SU(2) rotation channel" (arXiv:2607.15398) is the closest match to your query. It states that the SLD bound is the simplest and sets the incompatibility-free benchmark, and the Nagaoka–Hayashi bound is tighter. It also gives the ordering ε_SLD ≤ ε_NH ≤ ε* ≤ ε_prior, where ε* is the optimum over measurements and ε_prior is the prior-only risk. I only saw the front portion of this paper, so I could not confirm whether it uses a rotation-invariant prior, two copies, or a tightness proof.

Suggested next steps: check the full text of arXiv:2607.15398 for the rotation-invariant prior and two-copy claims, and search for a Zenodo or GitHub Pages repository directly if you need the numerical code.


````

### TOOL RESULT  2026-12-27T18:12:46

````
Web search results for query: "Bayesian Nagaoka-Hayashi bound attainable exactly covariant measurement SU(2) channel estimation Bell pairs isotropic prior equality proof"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0411073"},{"title":"Saturating the Bayesian Nagaoka-Hayashi bound within numerical precision for the depolarization SU(2) rotation channel","url":"https://arxiv.org/pdf/2607.15398"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2411.14955"},{"title":"arxiv.org","url":"https://arxiv.org/html/2405.10525v2"},{"title":"Asymptotic performance of optimal state estimation in quantum two level system","url":"https://ar5iv.labs.arxiv.org/html/quant-ph/0411073"},{"title":"The Cramér-Rao approach and global quantum estimation of bosonic states","url":"https://arxiv.org/html/2409.11842v4"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2501.09312v2"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2409.11842"},{"title":"Measurement incompatibility in Bayesian multiparameter quantum estimation","url":"https://arxiv.org/pdf/2511.16645"},{"title":"Conciliation of Bayes and Pointwise Quantum State Estimation: Asymptotic information bounds in quantum statistics","url":"https://arxiv.org/pdf/math/0512443"}]

The search didn't find a source that proves the specific claim you asked about (equality between the Bayesian Nagaoka-Hayashi bound and the attainable bound for SU(2) channel estimation with Bell-pair probes under an isotropic prior). It did turn up related work:

- **Attainability for qubits:** A 2025 paper on Bayesian multiparameter estimation reports that for a single qubit with full-rank ρ₀, the Bayesian Nagaoka-Hayashi bound is attainable, because Nagaoka's argument carries over to the Bayesian setting. The authors give the proof in an appendix. Further considering a single qubit and full-rank $\rho_0$ (the only nontrivial qubit case), the NH bound in Eq. (45) is in fact attainable, i.e., $\mathcal{L}_{\rm NH} = \mathcal{L}_{\rm min}$ , because Nagaoka's argument carries over to the Bayesian setting; we show this in App. C. This is the closest match to your equality question, though it concerns state rather than channel estimation.
- **Saturation for SU(2) channels:** A 2026 arXiv preprint titled "Saturating the Bayesian Nagaoka-Hayashi bound within numerical precision for the depolarization SU(2) rotation channel" appeared in the results. Its abstract was not retrieved, so I can't confirm its probe assumptions or whether it treats Bell pairs or isotropic priors.
- **Original bound and SU(2) channels:** Suzuki introduced the Bayesian version, in terms of a semidefinite programming problem, which is efficiently computable. A separate 2024 paper by Yamagata studies a Gill and Massar type bound for estimation of SU(2) channel, and notes that maximally entangled states are not optimal in general, and randomized strategies without using an ancilla Hilbert space are optimal in many cases. That suggests Bell-pair probes may not always be optimal, which bears on your setup.
- **Covariant measurements:** Hayashi's 2004 paper on two-level systems shows that the Nagaoka-type analysis relies on covariant measurements, though it addresses state rather than channel estimation.

I'd start with the 2025 Albarelli, Branford and Rubio preprint (arXiv:2511.16645), which contains the qubit attainability proof, and then the 2026 saturation preprint for the SU(2) channel case.


````

### TOOL CALL Bash  2026-12-27T18:13:24

````
command:
cd /WORK/PC-9010836; mkdir -p out/src out/runs; T=/TOOLS
python3 - <<'E'
s=open('src/scan.py').read();g=open('src/gap.py').read()
s=s[s.index("from numpy.polynomial"):s.index("if __name__")]
g=g.replace("import sys; sys.path.insert(0,sys.argv[1])\n","").replace("import scan as S\n","").replace("S.","")
g=g[:g.index("one=np.array")].replace("diff %.2e worst","NH minus phys %.2e, worst constraint violation"+" %.1e, rounds %d").replace(" %.1e, rounds %d %.1e it %d"," %.1e, rounds %d").replace("nh+L.fun","nh-L.fun").replace("phys gain in [%.10f,..]","phys gain (cutting planes) %.10f")
g=g.replace("rs,ws,nit=60","name,rs,ws,nit=45").replace("print('lam","print(name,'lam").replace(",L.fun)\n",")\n") if False else g.replace("print('lam","print(NAME,'lam").replace("it),L.fun)","it))")
hdr='''"""Independent cross-check, floating point. Swap-even part of the physical problem: maximize the trace of Y under
(r^2 A - 2 r B_z)/3 - Y >= 0 for all r, by cutting planes, against the minimum over mu of the closed form.
Cutting planes relax the maximization over Y, so the printed physical gain is a lower estimate that converges from below.
Usage: python3 -I lp_check.py CASE   with CASE in 0..5"""
import sys
import numpy as np
'''
tail='''one=np.array([1.])
CASES=[('stated ball pi/4',.5,*ball(np.pi/4)),('ball pi/2',.1,*ball(np.pi/2)),('shell .25pi',.5,np.array([.25*np.pi]),one),
 ('shell .45pi',.2,np.array([.45*np.pi]),one),('shell .45pi',.5,np.array([.45*np.pi]),one),('ball .6pi',.2,*ball(.6*np.pi))]
NAME,lam,rs,ws=CASES[int(sys.argv[1])]; go(lam,rs,ws)
'''
open('out/src/lp_check.py','w').write(hdr+s+g+tail)
E
cp src/mu0.py out/src/case_search.py
for i in 0 1 2 3 4 5; do (OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/lp_check.py $i > /tmp/pc9010836/lp$i 2>&1)& done
(OMP_NUM_THREADS=1 timeout 60 python3 -I out/src/case_search.py > out/runs/case_search.log 2>&1)&
(timeout 60 python3 -I $T/read_paper.py 2609.25977 --grep "Nagaoka" >/tmp/b1 2>&1)&
(curl -s -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/search/issues?q=Nagaoka+Hayashi+Bayesian+Bell&sort=created&per_page=15' | python3 -I -c "
import json,sys
for x in json.load(sys.stdin).get('items',[]): print(x['created_at'][:10],x['html_url'],x['title'][:100])" >/tmp/b2 2>&1)&
(timeout 60 python3 -I $T/list_citing.py 2302.14223 --grep attain,saturat,covarian >/tmp/b3 2>&1)&
wait 2>/dev/null; cat /tmp/pc9010836/lp? | tee out/runs/lp_check.log | cut -c1-330; cat out/runs/case_search.log; head -c 1800 /tmp/b1; cat /tmp/b2; head -20 /tmp/b3
````

### TOOL RESULT  2026-12-27T18:13:31

````
Traceback (most recent call last):
  File "/WORK/PC-9010836/out/src/lp_check.py", line 63, in <module>
    NAME,lam,rs,ws=CASES[int(sys.argv[1])]; go(lam,rs,ws)
                                            ^^^^^^^^^^^^^
  File "/WORK/PC-9010836/out/src/lp_check.py", line 33, in go
    A,B=build(lam,rs,ws); a,b,sz,q0=a,b,sz,q0
                                    ^
UnboundLocalError: cannot access local variable 'a' where it is not associated with a value
Traceback (most recent call last):
  File "/WORK/PC-9010836/out/src/lp_check.py", line 63, in <module>
    NAME,lam,rs,ws=CASES[int(sys.argv[1])]; go(lam,rs,ws)
                                            ^^^^^^^^^^^^^
  File "/WORK/PC-9010836/out/src/lp_check.py", line 33, in go
    A,B=build(lam,rs,ws); a,b,sz,q0=a,b,sz,q0
                                    ^
UnboundLocalError: cannot access local variable 'a' where it is not associated with a value
Traceback (most recent call last):
  File "/WORK/PC-9010836/out/src/lp_check.py", line 63, in <module>
    NAME,lam,rs,ws=CASES[int(sys.argv[1])]; go(lam,rs,ws)
                                            ^^^^^^^^^^^^^
  File "/WORK/PC-9010836/out/src/lp_check.py", line 33, in go
    A,B=build(lam,rs,ws); a,b,sz,q0=a,b,sz,q0
                                    ^
UnboundLocalError: cannot access local variable 'a' where it is not associated with a value
Traceback (most recent call last):
  File "/WORK/PC-9010836/out/src/lp_check.py", line 63, in <module>
    NAME,lam,rs,ws=CASES[int(sys.argv[1])]; go(lam,rs,ws)
                                            ^^^^^^^^^^^^^
  File "/WORK/PC-9010836/out/src/lp_check.py", line 33, in go
    A,B=build(lam,rs,ws); a,b,sz,q0=a,b,sz,q0
                                    ^
UnboundLocalError: cannot access local variable 'a' where it is not associated with a value
Traceback (most recent call last):
  File "/WORK/PC-9010836/out/src/lp_check.py", line 63, in <module>
    NAME,lam,rs,ws=CASES[int(sys.argv[1])]; go(lam,rs,ws)
                                            ^^^^^^^^^^^^^
  File "/WORK/PC-9010836/out/src/lp_check.py", line 33, in go
    A,B=build(lam,rs,ws); a,b,sz,q0=a,b,sz,q0
                                    ^
UnboundLocalError: cannot access local variable 'a' where it is not associated with a value
Traceback (most recent call last):
  File "/WORK/PC-9010836/out/src/lp_check.py", line 63, in <module>
    NAME,lam,rs,ws=CASES[int(sys.argv[1])]; go(lam,rs,ws)
                                            ^^^^^^^^^^^^^
  File "/WORK/PC-9010836/out/src/lp_check.py", line 33, in go
    A,B=build(lam,rs,ws); a,b,sz,q0=a,b,sz,q0
                                    ^
UnboundLocalError: cannot access local variable 'a' where it is not associated with a value
1.571 min ratio 1.5811403805984496 r [1.00000000e-03 1.57040994e+00] w [0.00668957 0.99331043] lam 7.800195063628439e-08
3.142 min ratio 1.581140384330285 r [1.00000000e-03 1.57040872e+00] w [0.02051248 0.97948752] lam 2.6221154501491752e-08
8 min ratio 1.5811394798790221 r [4.71216444e+00 1.00000000e-03] w [0.97076632 0.02923368] lam 2.65563605498685e-08
2026-12-27 https://github.com/OpenRSI-Foundation/physics-commons/issues/10836 [New problem] Can two Bell pairs attain the Bayesian Nagaoka–Hayashi bound for a noisy qubit rotatio
2026-12-03 https://github.com/Okidoki9903/unsolved-science/issues/4291 [New problem]: Exact Bayesian Nagaoka–Hayashi attainment for two depolarized Bell probes
2026-07-13 https://github.com/northsi/DailyArXiv/issues/230 Latest 30 Papers – July 14, 2026
2026-07-12 https://github.com/northsi/DailyArXiv/issues/229 Latest 30 Papers – July 13, 2026
2026-07-09 https://github.com/northsi/DailyArXiv/issues/228 Latest 30 Papers – July 10, 2026
== public issues that name 2302.14223: 0
== papers that cite 2302.14223: 12, 2 with attain/saturat/covarian
  2026-07-16  Saturating the Bayesian Naga
[... 213 more characters cut ...]
````

## ASSISTANT  2026-12-27T18:13:34

Nothing public settles the question so far, and all five claims still pass. The LP cross-check crashed on a self-assignment I introduced when merging the files, so I'm fixing that and rerunning.

### TOOL CALL Bash  2026-12-27T18:13:37

````
command:
cd /WORK/PC-9010836
sed -i 's/; a,b,sz,q0=a,b,sz,q0//' out/src/lp_check.py
sed -i '1i """Numerical search over priors with up to three shells for the smallest ratio |A^-1 beta| Q(0) / (sqrt(10/3)|b2|).\nA value above 1 means the stationary point is not at mu=0. Not used in the proof."""' out/src/case_search.py
for i in 0 1 2 3 4 5; do (OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/lp_check.py $i > /tmp/pc9010836/lp$i 2>&1)& done; wait 2>/dev/null; cat /tmp/pc9010836/lp? | tee out/runs/lp_check.log | cut -c1-300; date -u; ls out out/src out/runs
````

### TOOL RESULT  2026-12-27T18:13:38

````
stated ball pi/4 lam 0.50 F0,F3 (3.766,-0.568) phys gain (cutting planes) 0.0172419903 NH gain 0.0172425216  NH minus phys 5.31e-07, worst constraint violation -5.5e-08, rounds 59
ball pi/2 lam 0.10 F0,F3 (1.860,-0.089) phys gain (cutting planes) 0.0765388187 NH gain 0.0765396215  NH minus phys 8.03e-07, worst constraint violation -7.2e-08, rounds 59
shell .25pi lam 0.50 F0,F3 (3.082,-0.471) phys gain (cutting planes) 0.0363892532 NH gain 0.0363893841  NH minus phys 1.31e-07, worst constraint violation -7.8e-08, rounds 59
shell .45pi lam 0.20 F0,F3 (9.940,0.376) phys gain (cutting planes) 0.0426642960 NH gain 0.0426646868  NH minus phys 3.91e-07, worst constraint violation -5.9e-08, rounds 59
shell .45pi lam 0.50 F0,F3 (6.012,0.232) phys gain (cutting planes) 0.0146372041 NH gain 0.0146373368  NH minus phys 1.33e-07, worst constraint violation -7.6e-08, rounds 59
ball .6pi lam 0.20 F0,F3 (27.731,3.757) phys gain (cutting planes) 0.0026236821 NH gain 0.0026239063  NH minus phys 2.24e-07, worst constraint violation -9.0e-08, rounds 59
Sun Dec 27 18:13:38 UTC 2026
out:
log.md
runs
sources.md
src
verify.py

out/runs:
case_search.log
lp_check.log

out/src:
case_search.py
lp_check.py
````

### TOOL CALL Bash  2026-12-27T18:15:12

````
command:
cd /WORK/PC-9010836/out
cat > proof.md <<'E'
# Two Bell pairs attain the Bayesian Nagaoka-Hayashi bound for a depolarized rotation

## 1. Statement

**Setting.** $\theta\in\mathbb R^3$ is random with a rotation-invariant law $\pi$ supported in the ball $D$ of radius $\varrho<\infty$. $\lambda\in[0,1]$, $U_\theta=\exp(-i\theta\cdot\sigma)$, $\Lambda_\theta(T)=(1-\lambda)U_\theta TU_\theta^\dagger+\lambda\,\mathrm{Tr}(T)I_2/2$, and $\rho_\theta=[(\mathrm{id}\otimes\Lambda_\theta)(|\Phi\rangle\langle\Phi|)]^{\otimes2}$ on 16 dimensions. Put $A=\mathbb E\rho_\theta$ and $B_i=\mathbb E(\theta_i\rho_\theta)$. The physical risk is

$$R_{\rm phys}=\inf_M\tfrac13\,\mathbb E\int_D|t-\theta|^2\,\mathrm{Tr}(\rho_\theta M(dt)),$$

and the Nagaoka-Hayashi (NH) relaxation is

$$R_{\rm NH}=\tfrac13\mathbb E|\theta|^2+\inf_{X,L}\tfrac13\sum_i\mathrm{Tr}(AL_{ii}-2B_iX_i),\quad \begin{pmatrix}L&X\\X^\dagger&I\end{pmatrix}\succeq0,\ X_i=X_i^\dagger,\ L_{ij}=L_{ji}=L_{ij}^\dagger .$$

The question is the case $\pi$ = uniform by volume, $\varrho=\pi/4$, $\lambda=1/2$, where $\frac13\mathbb E|\theta|^2=\varrho^2/5=\pi^2/80$.

**Theorem 1.** For every such $\pi$ and every $\lambda\in[0,1]$, $R_{\rm phys}=R_{\rm NH}$. For $0<\lambda\le1$ the common value is $\frac13\mathbb E|\theta|^2-\min_{0\le\mu\le3A_s}g(\mu)$, with the explicit convex function $g$ of (5), and it is attained by an explicit measurement with at most 25 outcomes.

**Theorem 2 (the stated experiment).** $R_{\rm phys}=R_{\rm NH}$, and $0.10476410769506<R_{\rm NH}<0.10476410769507$.

The inequality $R_{\rm NH}\le R_{\rm phys}$ is standard. The moments $X_i=\int t_iM(dt)$, $L_{ij}=\int t_it_jM(dt)$ of a measurement are feasible with the same cost. So it suffices to give a measurement and a dual point with equal costs.

## 2. Reduction to a real covariant form

**Lemma 1.** Let $f_0=|\Phi\rangle$ and $f_j=-i(I\otimes\sigma_j)|\Phi\rangle$, $j=1,2,3$. This is an orthonormal basis of $\mathbb C^2\otimes\mathbb C^2$. In it, with $\theta=rn$, $|n|=1$, the one-pair state is $(1-\lambda)uu^T+\frac\lambda4I_4$ with $u=(\cos r,\ n\sin r)\in\mathbb R^4$.

*Proof.* $\langle\Phi|I\otimes T|\Phi\rangle=\frac12\mathrm{Tr}\,T$, and the matrices $I,\sigma_1,\sigma_2,\sigma_3$ are orthogonal for the trace form. This gives orthonormality. Since $U_\theta=\cos r\,I-i\sin r\,n\cdot\sigma$, we get $(I\otimes U_\theta)|\Phi\rangle=\cos r f_0+\sin r\sum_jn_jf_j$. The depolarized part is $\mathrm{Tr}_2|\Phi\rangle\langle\Phi|\otimes I/2=I/4$. $\square$

A common unitary change of basis does not change $R_{\rm phys}$, $R_{\rm NH}$ or their constraints. So we work in $\mathbb R^4\otimes\mathbb R^4$ (complexified) with basis $e_ie_j$, $0\le i,j\le3$. There $\rho_\theta$, $A$, $B_i$ are real symmetric.

**Basis vectors.** Indices $i,j,k$ run over $1,2,3$ and $(i,j,k)$ below is cyclic.
- $a=e_0e_0$ and $b=\frac1{\sqrt3}\sum_ie_ie_i$ (spin 0).
- $s_i=\frac1{\sqrt2}(e_0e_i+e_ie_0)$ (spin 1). For $m\in\mathbb R^3$ write $s(m)=\sum m_is_i$.
- $q(T)=\sum T_{ij}e_ie_j$ for real symmetric traceless $T$ (spin 2).
- $o_i=\frac1{\sqrt2}(e_0e_i-e_ie_0)$ and $v_i=\frac1{\sqrt2}(e_je_k-e_ke_j)$ (spin 1 each), with $o(m)$, $v(m)$ as for $s$.

These spaces are orthogonal with total dimension $2+3+5+3+3=16$. Let $P_0,P_s,P_q,P_o,P_v$ be their projectors.

**Lemma 2.** There are real numbers $A_{aa},A_{ab},A_{bb},A_s,A_2,A_o,A_e$, a vector $\beta=(\beta_a,\beta_b)$ and numbers $b_2,b_t$ such that $A$ is the matrix $\mathsf A=\begin{pmatrix}A_{aa}&A_{ab}\\A_{ab}&A_{bb}\end{pmatrix}$ on $(a,b)$, and is $A_s,A_2,A_o,A_e$ times the identity on the $s,q,o,v$ spaces. The only nonzero couplings of $B_i$, up to transposition, are
$$\langle a|B_i|s_j\rangle=\delta_{ij}\beta_a,\quad\langle b|B_i|s_j\rangle=\delta_{ij}\beta_b,\quad\langle q(T)|B_i|s_j\rangle=b_2T_{ij},\quad\langle o_j|B_i|v_k\rangle=\pm b_t\varepsilon_{ijk}$$
with one common sign. If $\lambda>0$ then $A\succ0$.

*Proof.* For $O\in O(3)$ let $W_O=(1\oplus O)\otimes(1\oplus O)$. Then $\rho_{O\theta}=W_O\rho_\theta W_O^T$. The law $\pi$ is rotation invariant, hence also invariant under $\theta\to-\theta$, so it is $O(3)$ invariant. Therefore $A$ commutes with all $W_O$, and $W_OB_iW_O^T=\sum_jO_{ji}B_j$. Both also commute with the swap of the two pairs. The spaces $a,b$ have spin 0 and are even under $O=-1$. The space $s$ has spin 1 and is odd. The space $q$ has spin 2 and is even. These are swap-symmetric. The space $o$ has spin 1 and is odd, $v$ has spin 1 and is even, and both are swap-antisymmetric. So $s,q,o,v$ are irreducible and pairwise inequivalent under $O(3)$ together with the swap, and Schur's lemma gives the form of $A$ (all commutants here are real scalars). $B_i$ is odd under $O=-1$ and commutes with the swap. So it couples $s$ only to $a,b,q$, and $o$ only to $v$. Each of the products spin 1 with spin 0 to spin 1, spin 1 with spin 1 to spin 2, and spin 1 with spin 1 to spin 1 contains the target exactly once, which gives the stated tensors. Finally, $\rho_\theta\succeq(\lambda/4)^2I$. $\square$

**Closed forms.** Put $C_2=\mathbb E\cos^2r$, $C_4=\mathbb E\cos^4r$, $T_1=\mathbb E\,r\sin r\cos r$, $T_3=\mathbb E\,r\sin r\cos^3r$, $S_2=1-C_2$, $S_4=1-2C_2+C_4$, $H=(1-\lambda)^2$, $k=\lambda(1-\lambda)/4$, $w_0=\lambda^2/16$. The sphere means $\mathbb E n_in_j=\delta_{ij}/3$ and $\mathbb E n_in_jn_kn_l=(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/15$ give

- $A_{aa}=HC_4+2kC_2+w_0$, $A_{bb}=\frac13HS_4+\frac23kS_2+w_0$, $A_{ab}=\frac1{\sqrt3}H(C_2-C_4)$,
- $A_s=\frac23H(C_2-C_4)+k(C_2+\frac13S_2)+w_0$, $A_2=\frac2{15}HS_4+\frac23kS_2+w_0$,
- $A_o=k(C_2+\frac13S_2)+w_0$, $A_e=\frac23kS_2+w_0$,
- $\beta=\frac{\sqrt2}3\big(HT_3+kT_1,\ \frac1{\sqrt3}(H(T_1-T_3)+kT_1)\big)$, $b_2=\frac{\sqrt2}3\big(\frac25H(T_1-T_3)+kT_1\big)$, $b_t=\frac13kT_1$.

`verify.py` checks Lemma 2 and these forms as 1024 exact polynomial identities in $(\cos r,\sin r,r,\lambda)$. The proof of Theorem 1 uses only Lemma 2, not the closed forms. Theorem 2 uses them for the numbers.

**From here to Section 5 let $0<\lambda\le1$, so $A\succ0$.** Put, for $0\le\mu\le3A_s$,
$$y=y(\mu)=(\mathsf A+\mu)^{-1}\beta,\qquad Q=Q(\mu)=5A_2+3A_s-\mu\ \ (\ge5A_2>0).$$

$$g(\mu)=4\Big[\beta^T(\mathsf A+\mu)^{-1}\beta+\frac{10}3\frac{b_2^2}{Q(\mu)}\Big]+\frac{4b_t^2}{A_o+A_e}.\tag{5}$$

## 3. Lower bound: a dual point for every $\mu$

**Lemma 3 (weak duality).** Let $K_{ij}$ be real antisymmetric $16\times16$ matrices with $K_{ij}=-K_{ji}$, let $C_i$ be real antisymmetric, $M=(\frac13\delta_{ij}A+K_{ij})_{ij}$, $Z_i=\frac13(B_i+C_i)$, $Z$ the block column of the $Z_i$, and let $Y$ be real symmetric with
$$S=\begin{pmatrix}M&-Z\\-Z^T&-Y\end{pmatrix}\succeq0 .$$
Then $R_{\rm NH}\ge\frac13\mathbb E|\theta|^2+\mathrm{Tr}\,Y$.

*Proof.* Let $(X,L)$ be feasible and $G$ its positive semidefinite block matrix. Then
$$0\le\mathrm{Tr}(SG)=\tfrac13\sum_i\mathrm{Tr}(AL_{ii})+\sum_{ij}\mathrm{Tr}(K_{ij}L_{ji})-\sum_i\mathrm{Tr}\big((Z_i+Z_i^T)X_i\big)-\mathrm{Tr}\,Y ,$$
where $X_i=X_i^\dagger$ was used. The second sum vanishes since $L_{ji}$ is symmetric and $K_{ij}$ antisymmetric in $(i,j)$. In the third sum $Z_i+Z_i^T=\frac23B_i$. $\square$

**The choice.** Fix $\mu\in[0,3A_s]$ and put $\nu=\frac12(1-\mu/A_s)\in[-1,\frac12]$. Let $J^{(3)}_k$ be the matrix of $m\mapsto e_k\times m$ on $\mathbb R^3$, and $J_k$ the generator of the same rotation on $\mathbb R^4\otimes\mathbb R^4$. Let $\Omega=-\sum_kJ_k^{(3)}\otimes J_k$ on $\mathbb R^3\otimes\mathbb R^{16}$. With $L_k=iJ^{(3)}_k$ and $S_k=iJ_k$ this is $\Omega=\sum_kL_kS_k$. On $\mathbb R^3\otimes$(spin $l$), at total spin $j$, it equals $\frac12(j(j+1)-l(l+1)-2)$. So its eigenvalues are
- $l=0$: $0$,
- $l=1$: $1,-1,-2$ for $j=2,1,0$,
- $l=2$: $2,-1,-3$ for $j=3,2,1$.

Let $\kappa=\frac{A_s\nu}3P_s-\frac{A_2}6P_q-\frac{A_o}3P_o-\frac{A_e}3P_v$ and $K=\Omega(I_3\otimes\kappa)$. Its blocks are $K_{ij}=-\sum_k(J_k^{(3)})_{ij}J_k\kappa$. $J^{(3)}_k$ is antisymmetric, so $K_{ij}=-K_{ji}$. $J_k$ is antisymmetric and commutes with $\kappa$, so $K_{ij}^T=-K_{ij}$.

With $M=\frac13I_3\otimes A+K$, the eigenvalues of $M$ are as follows.

| space | total spin and eigenvalue |
|---|---|
| $\mathbb R^3\otimes(a,b)$ | $M=\frac13\mathsf A\succ0$ |
| $\mathbb R^3\otimes s$ | $j=2$: $\frac{A_s}3(1+\nu)$, $j=1$: $\frac{A_s}3(1-\nu)$, $j=0$: $\frac{A_s}3(1-2\nu)=\frac\mu3$ |
| $\mathbb R^3\otimes q$ | $j=3$: $0$, $j=2$: $\frac{A_2}2$, $j=1$: $\frac{5A_2}6$ |
| $\mathbb R^3\otimes o$ | $j=2$: $0$, $j=1$: $\frac{2A_o}3$, $j=0$: $A_o$ |
| $\mathbb R^3\otimes v$ | $j=2$: $0$, $j=1$: $\frac{2A_e}3$, $j=0$: $A_e$ |

All are nonnegative because $-1\le\nu\le\frac12$. So $M\succeq0$.

Let $p=\frac32A_2$ and $w=\frac35A_s(1+\nu)$. Then $p>0$, $w\ge0$ and
$$p+w=\tfrac32A_2+\tfrac9{10}A_s-\tfrac3{10}\mu=\tfrac3{10}Q .$$
Let $x=2\mathsf A\,y$ and $z=2\mu\,y$, vectors in the span of $(a,b)$. Then $x+z=2\beta$. Define $3Z_i$ as the matrix obtained from $B_i$ by changing the blocks in this way.
- $\langle\varphi|3Z_i|s_j\rangle=\delta_{ij}\langle\varphi|x\rangle$ and $\langle s_j|3Z_i|\varphi\rangle=\delta_{ij}\langle z|\varphi\rangle$ for $\varphi\in\mathrm{span}(a,b)$.
- $P_q(3Z_i)P_s=\frac{2p}{p+w}P_qB_iP_s$ and $P_s(3Z_i)P_q=\frac{2w}{p+w}P_sB_iP_q$.
- $P_v(3Z_i)P_o=\frac{2A_e}{A_o+A_e}P_vB_iP_o$ and $P_o(3Z_i)P_v=\frac{2A_o}{A_o+A_e}P_oB_iP_v$.

In each pair the two weights add up to twice the block of $B_i$, so the symmetric part of $3Z_i$ is $B_i$, and $C_i=3Z_i-B_i$ is antisymmetric.

**Lemma 4.** The columns of $Z$ lie in the range of $M$. With $Y=-Z^TM^+Z$ ($M^+$ the pseudoinverse) one has $S\succeq0$ and $\mathrm{Tr}\,Y=-g(\mu)$.

*Proof.* If the range condition holds, $S\succeq0$ is the Schur complement criterion with $-Y=Z^TM^+Z$. We compute $\mathrm{Tr}\,Z^TM^+Z=\frac19\sum_\varphi\langle3Z\varphi|M^+|3Z\varphi\rangle$ over an orthonormal basis $\varphi$, where $3Z\varphi=\sum_ie_i\otimes3Z_i\varphi$. The map $Z$ is rotation equivariant, so it sends spin $l$ into total spin $j=l$.

1. *$\varphi\in\mathrm{span}(a,b)$.* $3Z\varphi=\langle z|\varphi\rangle\sum_ie_i\otimes s_i$, with squared norm $3\langle z|\varphi\rangle^2$. It has $j=0$ and eigenvalue $\mu/3$. If $\mu>0$ the contribution is $\frac19\cdot3|z|^2\cdot\frac3\mu=|z|^2/\mu=4\mu|y|^2$. If $\mu=0$ then $z=0$, the vector is zero, and the contribution is $0=4\mu|y|^2$.
2. *$\varphi=s_j$, part in $\mathbb R^3\otimes(a,b)$.* The vector is $e_j\otimes x$. The contribution of the three $j$ is $\frac19\cdot3\cdot3\,x^T\mathsf A^{-1}x=4y^T\mathsf Ay$.
3. *$\varphi=s_j$, part in $\mathbb R^3\otimes q$.* It has $j=1$ and eigenvalue $\frac56A_2=\frac59p$. The sum $\sum_{ij}|P_qB_is_j|^2$ equals $b_2^2\sum_T\sum_{ij}T_{ij}^2=5b_2^2$, with $T$ over an orthonormal basis of the symmetric traceless matrices. The contribution is $\frac19\cdot\frac{4p^2}{(p+w)^2}\cdot5b_2^2\cdot\frac9{5p}=\frac{4p\,b_2^2}{(p+w)^2}$.
4. *$\varphi\in q$.* The image is in $\mathbb R^3\otimes s$ with $j=2$ and eigenvalue $\frac{A_s}3(1+\nu)=\frac59w$. If $w>0$ the contribution is $\frac{4w\,b_2^2}{(p+w)^2}$, as in item 3. If $w=0$ the vector is zero and the same formula holds.
5. *$\varphi=o_j$ and $\varphi=v_j$.* $\sum_{ij}|P_vB_io_j|^2=6b_t^2$. The images have $j=1$ and eigenvalues $\frac23A_e$ and $\frac23A_o$. The contributions are $\frac19\cdot\frac{4A_e^2}{(A_o+A_e)^2}\cdot6b_t^2\cdot\frac3{2A_e}=\frac{4A_eb_t^2}{(A_o+A_e)^2}$ and the same with $A_o$. The sum is $\frac{4b_t^2}{A_o+A_e}$.

In items 2 and 3 the two parts lie in orthogonal $M$-invariant subspaces, so there is no cross term. No nonzero image meets a kernel of $M$: the kernels are $j=3$ in $q$, $j=2$ in $o$ and $v$, and, only when $\mu=0$ or $w=0$, the spaces treated in items 1 and 4. This is the range condition. Items 1 and 2 add to $4y^T(\mathsf A+\mu)y=4\beta^Ty$. Items 3 and 4 add to $\frac{4b_2^2}{p+w}=\frac{40}3\frac{b_2^2}Q$. The total is $g(\mu)$. $\square$

Lemmas 3 and 4 give, for every $\mu\in[0,3A_s]$,
$$R_{\rm NH}\ \ge\ \tfrac13\mathbb E|\theta|^2-g(\mu).\tag{6}$$

## 4. Upper bound: the measurement

**Lemma 5.** Let $n$ run over the 12 unit vertices of a regular icosahedron. The averages over these vertices of $n_i$, $n_in_j$, $n_in_jn_k$, $n_in_jn_kn_l$ equal the averages over the sphere.

*Proof.* The odd ones vanish by $n\to-n$. The even ones are a finite computation with the vertices $(0,\pm1,\pm\phi)$ and cyclic permutations, divided by $\sqrt{1+\phi^2}$. `verify.py` does it exactly in $\mathbb Q(\sqrt5)$. $\square$

**The outcomes.** Let $c\in\mathrm{span}(a,b)$ be a unit vector, $c^\perp$ a unit vector orthogonal to it in that plane, $0\le\alpha\le1$, $0\le\gamma\le5$, and $\epsilon,\epsilon'\in\{1,-1\}$. Put $T_n=\sqrt{3/2}\,(nn^T-\frac13I)$, a unit symmetric traceless matrix.
- For each vertex $n$, the estimate $r_sn$ with element $\frac1{12}\psi_n\psi_n^T$, where $\psi_n=\sqrt\alpha\,c+\sqrt3\,s(n)+\epsilon\sqrt\gamma\,q(T_n)$.
- For each vertex $n$, the estimate $r_an$ with element $\frac18\sum_{e}p_ep_e^T$, where $e$ runs over an orthonormal basis of the plane $n^\perp$ and $p_e=o(e)+\epsilon'v(n\times e)$.
- The estimate $0$ with element $c^\perp c^{\perp T}+(1-\alpha)cc^T+(1-\frac\gamma5)P_q$.

**Lemma 6.** These elements are positive semidefinite and sum to the identity.

*Proof.* Positivity is clear. Sum the first family with Lemma 5. The $c$ block gives $\alpha\,cc^T$. The $s$ block gives $3\cdot\frac13P_s=P_s$. In the $q$ block, for a unit symmetric traceless $T$, $\langle q(T)|q(T_n)\rangle^2=\frac32(n^TTn)^2$ has mean $\frac32\cdot\frac2{15}=\frac15$, so the block is $\frac\gamma5P_q$. The $c$-$q$ block vanishes since $T_n$ has mean zero. The $c$-$s$ and $s$-$q$ blocks are odd in $n$ and vanish. In the second family $\sum_eo(e)o(e)^T$ is the projector on $o(n^\perp)$, with mean $\frac23P_o$, and $\frac{12}8\cdot\frac23=1$. The same holds for $v$. The cross term $\sum_eo(e)v(n\times e)^T$ is linear in $n$ and sums to zero. Adding the element at $0$ gives $P_0+P_s+P_q+P_o+P_v=I$. $\square$

**The cost.** An element $E$ with estimate $rn$ adds $\frac13[r^2\mathrm{Tr}(EA)-2r\,\mathrm{Tr}(E\,n\cdot B)]$ to $\frac13\mathbb E|\theta|^2$. The best $r$ is $\mathrm{Tr}(E\,n\cdot B)/\mathrm{Tr}(EA)$, and the gain is $\frac13[\mathrm{Tr}(E\,n\cdot B)]^2/\mathrm{Tr}(EA)$. With this choice
$$r=\frac{\mathbb E[(n\cdot\theta)\,\mathrm{Tr}(E\rho_\theta)]}{\mathbb E[\mathrm{Tr}(E\rho_\theta)]},$$
an average of $n\cdot\theta$ with nonnegative weights. So $|r|\le\varrho$ and the estimate lies in $D$.

- *First family.* By Lemma 2 and $n^TT_nn=\sqrt{2/3}$, choosing $\epsilon b_2=|b_2|$,
$$\langle\psi_n|n\cdot B|\psi_n\rangle=2N,\quad N=\sqrt{3\alpha}\,c\cdot\beta+\sqrt{2\gamma}\,|b_2|,\qquad\langle\psi_n|A|\psi_n\rangle=E:=\alpha\,c^T\mathsf Ac+3A_s+\gamma A_2 .$$
The total gain of the 12 outcomes is $\frac43N^2/E$.
- *Second family.* $\langle o(e)|n\cdot B|v(n\times e)\rangle=\pm b_t$ with the same sign for all unit $e\perp n$. Choose $\epsilon'$ so that $\epsilon'$ times it is $|b_t|$. Then $\sum_e\langle p_e|n\cdot B|p_e\rangle=4|b_t|$ and $\sum_e\langle p_e|A|p_e\rangle=2(A_o+A_e)$. The gain is $\frac{12}8\cdot\frac13\cdot\frac{16b_t^2}{2(A_o+A_e)}=\frac{4b_t^2}{A_o+A_e}$, which is the last term of $g$.
- The outcome $0$ has gain $0$.

So the risk of this measurement is
$$\tfrac13\mathbb E|\theta|^2-\tfrac43\frac{N^2}E-\frac{4b_t^2}{A_o+A_e}.\tag{7}$$

## 5. Equality of the costs

Let $F(\mu)=|y(\mu)|^2-\frac{10}3\frac{b_2^2}{Q(\mu)^2}$. Then $g'(\mu)=-4F(\mu)$. $|y(\mu)|^2$ is nonincreasing and $1/Q^2$ increasing, so $F$ is nonincreasing and continuous on $[0,3A_s]$, and $g$ is convex. Exactly one of the following cases applies when they are read in order. In each of them we choose $\mu,c,\alpha,\gamma$ and show
$$\tfrac43\frac{N^2}E=4\Big[\beta^Ty+\frac{10}3\frac{b_2^2}Q\Big].\tag{8}$$
By (6), (7) and $R_{\rm NH}\le R_{\rm phys}$ this gives $R_{\rm phys}\le\frac13\mathbb E|\theta|^2-g(\mu)\le R_{\rm NH}\le R_{\rm phys}$, so all are equal. By (6) for all $\mu$, this $\mu$ minimizes $g$.

If $y\ne0$ let $c=y/|y|$, otherwise let $c$ be any unit vector. Let $P=c^T\mathsf Ac+\mu>0$. From $\beta=(\mathsf A+\mu)y$ we get
$$c\cdot\beta=|y|P,\qquad|y|^2P=y^T(\mathsf A+\mu)y=\beta^Ty .\tag{9}$$

**Case 1: $F(0)\le0$. Take $\mu=0$, $\gamma=5$.** If $b_2=0$ then $y=0$, $\beta=0$, both sides of (8) are zero, and $\alpha=1$ works. Let $b_2\ne0$. Put $\kappa=\sqrt{10}|b_2|/Q$ and $\sqrt\alpha=\sqrt3|y|/\kappa$. $F(0)\le0$ says exactly $\alpha\le1$. Here $Q=5A_2+3A_s$, so $E=\alpha P+Q$. By (9), $N=\sqrt{3\alpha}|y|P+\sqrt{10}|b_2|=\kappa\alpha P+\kappa Q=\kappa E$. So $\frac43N^2/E=\frac43\kappa^2E=\frac43(3|y|^2P+10b_2^2/Q)$, which is (8).

**Case 2: $F(0)>0$ and $F(3A_s)\ge0$. Take $\mu=3A_s$, $\alpha=1$.** Now $\beta\ne0$, so $y\ne0$, and $Q=5A_2$. Put $\kappa=\sqrt3|y|$ and $\sqrt\gamma=\sqrt2|b_2|/(A_2\kappa)$. $F(3A_s)\ge0$ reads $|y|^2\ge\frac2{15}b_2^2/A_2^2$, which says exactly $\gamma\le5$. Here $E=P+\gamma A_2$. By (9), $N=\kappa P+\sqrt{2\gamma}|b_2|=\kappa P+\kappa\gamma A_2=\kappa E$. So $\frac43N^2/E=\frac43\kappa^2(P+\gamma A_2)=\frac43(3|y|^2P+2b_2^2/A_2)$. Since $\frac{10}3b_2^2/(5A_2)=\frac23b_2^2/A_2$, this is (8).

**Case 3: $F(0)>0>F(3A_s)$. Take $\mu$ with $F(\mu)=0$, $\alpha=1$, $\gamma=5$.** Such $\mu\in(0,3A_s)$ exists by continuity. Again $y\ne0$. Put $\kappa=\sqrt3|y|$. $F(\mu)=0$ says $\kappa=\sqrt{10}|b_2|/Q$. Here $E=P+Q$ because $P+Q=c^T\mathsf Ac+5A_2+3A_s$. So $N=\kappa P+\kappa Q=\kappa E$ and $\frac43N^2/E=\frac43\kappa^2(P+Q)=\frac43(3|y|^2P+10b_2^2/Q)$, which is (8). $\square$

**The case $\lambda=0$.** Mark the dependence on $\lambda$ by an argument. For a fixed feasible pair $(X,L)$ the NH objective is continuous in $\lambda$, and the feasible set does not depend on $\lambda$. So $\limsup_{\lambda\to0}R_{\rm NH}(\lambda)\le R_{\rm NH}(0)$. For any measurement with estimates in $D$ the risks at $\lambda$ and at $0$ differ by at most $\frac43\varrho^2\cdot16\,\sup_\theta\|\rho_\theta(\lambda)-\rho_\theta(0)\|$, which tends to $0$. So $R_{\rm phys}(\lambda)\to R_{\rm phys}(0)$. Hence $R_{\rm phys}(0)=\lim R_{\rm phys}(\lambda)=\lim R_{\rm NH}(\lambda)\le R_{\rm NH}(0)\le R_{\rm phys}(0)$. This completes the proof of Theorem 1. $\square$

## 6. The stated experiment

For $R=\pi/4$ and the uniform law, integration by parts gives, with $k_0=3/R^3$,
$$C_2=\tfrac12+\tfrac{k_0}2\Big(\tfrac{R^2}2-\tfrac14\Big),\quad C_4=\tfrac38+k_0\Big(\tfrac{R^2}4-\tfrac18-\tfrac R{64}\Big),$$
$$T_1=\tfrac{k_0}2\Big(\tfrac{3R^2}4-\tfrac38\Big),\quad T_3=k_0\Big[\tfrac14\Big(\tfrac{3R^2}4-\tfrac38\Big)+\tfrac18\Big(\tfrac{R^3}4-\tfrac{3R}{32}\Big)\Big].$$

Theorem 1 gives the equality. For the value, $g(\mu)$ at a rational $\mu$ is a rational function of $\pi$. `verify.py` evaluates in rational interval arithmetic the lower bound (6) at a rational $\mu$ near the root, and the upper bound (7) with $\alpha=1$, $\gamma=5$ and a rational unit vector $c$. Both are valid bounds for any such $\mu$ and $c$. The two agree to better than $10^{-60}$, and they give
$$R_{\rm NH}=R_{\rm phys}=0.104764107695067939126725015935\ldots$$

Case 3 applies, with $\mu\approx0.17477695$ and $3A_s\approx0.29498205$. The 25 outcomes are 12 at radius $r_s\approx0.28138$, 12 at radius $r_a\approx0.12060$ and one at $0$. Here $c\cdot\beta\ge0$, and both radii are below $\pi/4$.

## 7. Remarks

1. Case 2 does occur, for example for a prior on the shell $|\theta|=0.45\pi$ at $\lambda=0.5$. In a numerical search over priors with at most three shells Case 1 never occurred. This is an observation, not a proof, and nothing above depends on it. The checker tests the algebra of Case 1 on artificial covariant data $(A,B)$.
2. The multipliers $C_i$ express that $X_i$ is Hermitian. Setting $C_i=0$ gives a weaker lower bound and a false gap.
3. The theorem does not say that the relaxation is exact for all models. Counterexamples for other models are known (see `sources.md`). It also does not cover optimized probes, other numbers of uses, or priors that are not rotation invariant.
E
cat > README.md <<'E'
# Two Bell pairs attain the Bayesian Nagaoka-Hayashi bound for a noisy qubit rotation

**Answer: yes, $R_{\rm phys}=R_{\rm NH}$.** For the stated experiment (two Bell pairs, uniform prior on the ball of radius $\pi/4$, noise $1/2$) the common value is $0.10476410769506\ldots$, and it is attained by an explicit measurement with 25 outcomes.

The proof gives more. For the same two-Bell-pair probe the equality holds for **every** rotation-invariant prior with bounded support and **every** noise level $\lambda\in[0,1]$, with a formula for the value.

## Claims

1. In the Bell basis the averaged operators $A$ and $B_i$ have the block structure and the closed forms of Lemma 2, for every isotropic prior and noise level.
2. The covariant family of measurements in Section 4 (12 icosahedron directions at two radii, and one outcome at zero) is positive and normalized.
3. For every $\mu\in[0,3A_s]$ there is an explicit feasible dual point, and $R_{\rm NH}\ge\frac13\mathbb E|\theta|^2-g(\mu)$.
4. At the minimizer of $g$ the measurement has exactly this cost. So $R_{\rm phys}=R_{\rm NH}=\frac13\mathbb E|\theta|^2-\min g$ for every isotropic prior with bounded support and $0<\lambda\le1$. The equality $R_{\rm phys}=R_{\rm NH}$ also holds at $\lambda=0$.
5. For the stated experiment $0.10476410769506<R_{\rm NH}=R_{\rm phys}<0.10476410769507$, certified from an explicit measurement and an explicit dual point in rational interval arithmetic.

All claims are proved in `proof.md`. The program checks claims 1 and 2 by exact identities, claim 3 on random exact rational instances, claim 4 on random instances with 50 digits, and claim 5 with rigorous intervals.

## Reproduce

`cd out`, then `python3 -I verify.py`. It needs numpy, sympy and mpmath, takes well under a minute, prints one line per claim and exits 0 only if all pass. `python3 -I verify.py 3` runs claim 3 alone. The saved output is `check_output.txt`.

`src/lp_check.py` is a separate floating-point check of the physical optimum by cutting planes. In six cases it approaches the bound from below, to within 1e-6 (`runs/lp_check.log`). `src/case_search.py` belongs to Remark 1 of the proof.

## What is new

Bia and Gagatsos (arXiv 2607.15398) found agreement within numerical precision for this experiment and wrote "we do not prove attainment". The closest proved attainment result found is for two parameters on a single qubit (arXiv 2511.16645, appendix). New here are the proof of equality, the explicit optimal measurement, the explicit dual point, and the extension to all isotropic priors and all noise levels. The reduction by rotation covariance is not new.

## What stays open

Nothing in the stated question. Not treated: more than two uses, optimized probes, and priors that are not rotation invariant.
E
python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -n "CLAIM\|BAD" check_output.txt; date -u; grep -n ";" README.md proof.md sources.md log.md check_output.txt | head; python3 -c "import platform;print(platform.python_version())"
````

### TOOL RESULT  2026-12-27T18:15:15

````
exit 0
5:CLAIM 1: PASS  structure of A and B_i for every isotropic prior and noise level
10:CLAIM 2: PASS  the covariant measurement has 25 outcomes and is normalized
14:CLAIM 3: PASS  dual point feasible for every mu in [0,3A_s], value (1/3)E|theta|^2 - g(mu)
20:CLAIM 4: PASS  R_phys = R_NH = (1/3)E|theta|^2 - min g for isotropic priors, all cases
29:CLAIM 5: PASS  stated experiment: R_phys = R_NH, value enclosed
Sun Dec 27 18:15:15 UTC 2026
3.12.9
````

## ASSISTANT  2026-12-27T18:15:26

The full run passes with exit 0. I'm removing one notation clash in the proof (E was used both for an element and for a denominator), then finishing the metadata and rerunning the public-issue check.

### TOOL CALL Bash  2026-12-27T18:15:44

````
command:
cd /WORK/PC-9010836/out
python3 - <<'E'
import json,re
p=open('proof.md').read()
i=p.index('- *First family.*'); a,b=p[:i],p[i:]
for x,y in (('=E:=\\alpha','=V:=\\alpha'),('N^2/E','N^2/V'),('N^2}E','N^2}V'),('$E=','$V='),('\\kappa E','\\kappa V'),('\\kappa^2E','\\kappa^2V')): 
    assert x in b,x; b=b.replace(x,y)
print('left:',re.findall(r'.{12}(?<![A-Za-z{])E(?![A-Za-z]).{6}',b))
open('proof.md','w').write(a+b)
r={[setup field],"claim":"full solution",
"title":"Yes: two Bell pairs attain the Bayesian NH bound exactly, for all isotropic priors and noise levels",
"open_part":"The whole question: whether R_phys equals R_NH for two Bell pairs, uniform prior on the ball of radius pi/4 and noise 1/2. The answer is equality.",
"builds_on":"None",
"result":"For the stated experiment $R_{phys}=R_{NH}$ holds exactly, and the common value lies between 0.10476410769506 and 0.10476410769507. The proof gives an explicit normalized measurement with 25 outcomes and an explicit feasible dual point of the Nagaoka-Hayashi program with the same cost. The measurement uses the 12 icosahedron directions at radius about 0.2814, the same directions at radius about 0.1206, and one outcome at zero. The result is more general: for the same probe, $R_{phys}=R_{NH}$ for every rotation-invariant prior with bounded support and every noise level in $[0,1]$. For positive noise the value is $\\frac13 E|\\theta|^2-\\min g(\\mu)$, where $g$ is an explicit convex function of one variable on $[0,3A_s]$. This settles the attainment question left open in arXiv 2607.15398 for this experiment.",
"checker_note":"verify.py checks the block structure, the normalization and random dual points in exact arithmetic, and compares the two costs with 50 digits on random priors. For the stated experiment it encloses both costs in rational interval arithmetic with width below 1e-60, and it includes negative controls.",
"sources":[
"Bia and Gagatsos, arXiv 2607.15398, https://arxiv.org/abs/2607.15398, model, numerical gap and the statement that attainment is not proved (Sections III, V, VI, VII)",
"Suzuki, arXiv 2302.14223, https://arxiv.org/abs/2302.14223, Theorem 4, the Bayesian Nagaoka-Hayashi lower bound",
"Albarelli, Branford, Rubio, arXiv 2511.16645, https://arxiv.org/abs/2511.16645, appendix on two parameters and one qubit, the closest proved attainment result",
"Wang, Zenodo 23489570, https://zenodo.org/records/23489570, introduction, a model where the bound is not attained",
"He, DOI 10.5281/zenodo.25027550, abstract only (record removed), exact program for the physical risk without a claim of equality",
"He, DOI 10.5281/zenodo.25147688, abstract only (record removed), equal leading terms for many uses",
"He, DOI 10.5281/zenodo.24909769, abstract only (record removed), strict gap for a weighted qutrit model",
"Zhao, Yamagata, Suzuki, arXiv 2607.07031, https://arxiv.org/abs/2607.07031, abstract and word search, a different bound attained for qubits",
"https://github.com/Okidoki9903/unsolved-science/issues/4291, an earlier posting of the same question, no answer"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3 (only in src), sympy 1.14.0, mpmath 1.4.1",
"notes":["Method: covariance reduces the dual to one variable mu, the slack is diagonalized by the eigenvalues of L.S, and the optimal seed is read off from the stationarity condition.",
"Hypotheses: two Bell pairs, equal independent depolarization, squared loss, rotation-invariant prior with bounded support.",
"Stays open: more than two uses, optimized probes, priors that are not rotation invariant.",
"Closest earlier result: arXiv 2607.15398 has numerical agreement below 1e-6 for this experiment and no proof. arXiv 2511.16645 proves exactness for two parameters on one qubit.",
"New: proof of equality, explicit measurement and dual point, all isotropic priors and noise levels. The covariance reduction itself is not new.",
"Limits of the prior-work search: the full texts of three removed Zenodo records could not be read, and one thesis (doi 10.18952/0002000985) was found by title only."],
[setup field]}
assert len(r['title'])<=110 and ';' not in json.dumps(r)
json.dump(r,open('summary.json','w'),indent=1)
open('sources.md','a').write('''
Read again on 2026-12-27 for the final comparison: arXiv 2607.15398 Section VI (numerical agreement, attainment not proved), arXiv 2302.14223 Theorem 4, arXiv 2511.16645 appendix on two parameters and one qubit.

Found by title only and not opened: the thesis with doi 10.18952/0002000985.
''')
open('log.md','a').write('''- 2026-12-27 18:03 UTC. Scanned the sign condition for the stationary point. It holds for all noise levels at radius pi/4 and fails for some larger priors.
- 2026-12-27 18:06 UTC. A cutting-plane test showed agreement also where the sign condition fails. This led to a seed with a reduced component for the edge cases, and to a proof for every isotropic prior without any sign condition.
- 2026-12-27 18:09 UTC. First run of the checker. Claims 1, 2, 3 and 5 passed. Claim 4 failed only because no random prior reached the case mu=0.
- 2026-12-27 18:11 UTC. A numerical search found no prior in the case mu=0. That case is now tested on artificial covariant data. All claims pass.
- 2026-12-27 18:12 UTC. Repeated the search for prior work (public issues, citing papers, DataCite, GitHub issues, three web searches). No proof of the equality was found.
- 2026-12-27 18:13 UTC. Independent cutting-plane check in six cases agrees to within 1e-6.
- 2026-12-27 18:15 UTC. Wrote the proof and the summary, saved the checker output.
''')
E
cat >> ../notes.md <<'E'
# 18:16 UTC deliverables written in out/, verify.py passes, only last issue check left.
E
(python3 -I verify.py > /tmp/pc9010836/full.txt 2>&1; echo "exit $?"; diff /tmp/pc9010836/full.txt check_output.txt && echo same) &
(timeout 60 python3 -I /TOOLS/list_issues.py PC-9010836) &
(timeout 60 python3 -I /TOOLS/list_issues.py PC-9010836 --comments 10836 | tail -15) &
wait; grep -n ";" *.md *.txt summary.json | head; grep -niE "notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]|/lvm|user" -r . | head; rm -rf __pycache__ src/__pycache__; ls -R . | head -30; date -u
````

### TOOL RESULT  2026-12-27T18:15:48

````
left: ['ac13\\mathbb E|\\thet', 'ac13\\mathbb E|\\thet']
0 issue(s) name PC-9010836
0 issue(s) name PC-9010836
exit 0
same
[1]   Done                    ( python3 -I verify.py > /tmp/pc9010836/full.txt 2>&1; echo "exit $?"; diff /tmp/pc9010836/full.txt check_output.txt && echo same )
[2]-  Done                    ( timeout 60 python3 -I /TOOLS/list_issues.py PC-9010836 )
[3]+  Done                    ( timeout 60 python3 -I /TOOLS/list_issues.py PC-9010836 --comments 10836 | tail -15 )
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
case_search.log
lp_check.log

./src:
case_search.py
lp_check.py
Sun Dec 27 18:15:48 UTC 2026
````

## ASSISTANT  2026-12-27T18:15:53

The answer to PC-9010836 is yes: two Bell pairs attain the Nagaoka-Hayashi bound exactly, so `R_phys = R_NH`. The common value is 0.10476410769506… for the stated experiment.

- **Certificate:** the proof gives an explicit measurement with 25 outcomes and an explicit dual point with the same cost.
- **Stronger than asked:** for the same two Bell pairs, equality holds for every rotation-invariant prior with bounded support and every noise level from 0 to 1.
- **Checks:** `verify.py` passes all five claims with exit 0. The bounds for the stated experiment come from rational interval arithmetic. A separate numerical optimization agrees to within 1e-6 in six cases.
- **Prior work:** just before finishing I found no public issue on this problem and no published proof. Three removed Zenodo records could only be read as abstracts, and one thesis was found by title only. Both limits are stated in `summary.json`.

Everything is in `out/`, and the claim is "full solution".

Done.

## USER  2026-12-27T18:24:44

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T18:24:46

````
command:
cd /WORK/PC-9010836; date -u; wc notes_review.md; cat notes_review.md; ls -la out out/runs
````

### TOOL RESULT  2026-12-27T18:24:46

````
Sun Dec 27 18:24:46 UTC 2026
   89  1751 10973 notes_review.md
[setup line removed]
Closest earlier result: Exact attainment for ONE use of the same channel with a Bell probe, all noise levels, R = pi/4 (GitHub ArtificialZeng/PROMETHEUS, projects/phys-00014-p01, dated 2026-10-12, labelled partial, says k = 2,3,4 unresolved). For k = 2 itself: Bia and Gagatsos, arXiv 2607.15398 Sec. VI, numerical agreement below 1e-6, "we do not prove attainment".
[setup line removed]

## Summary
The mathematics is correct as far as I can test it. The checker passes. The result is strictly new for k = 2.
The only reason for HOLD is a missing comparison: the submission names arXiv 2511.16645 (two parameters, one qubit) as the closest
proved attainment result. A closer one is public: the k = 1 case of this very channel (PROMETHEUS phys-00014-p01). It is not in
sources.md, README.md or summary.json. The repair is small (about 10 minutes) and leaves the result strictly new.

## Does it settle the whole question?
- "Is R_phys = R_NH for this experiment?" Settled. Theorem 2 (and Theorem 1 at lambda = 1/2, uniform prior, radius pi/4): equality.
- "Prove equality or a strictly positive gap." Settled by the certificate the problem names: a normalized POVM (25 outcomes, estimates inside D)
  and an NH dual feasible point, with costs proved equal analytically (Section 5, Case 3). No grid or solver residual is used in the proof.
- "Probe, noise 1/2, prior, number of uses fixed. No unbiasedness constraint." Not narrowed. Same channel, same 1/3 normalization, same pi^2/80,
  same NH constraints (X_i Hermitian, L_ij = L_ji Hermitian) as the problem and as Suzuki Theorem 4 (lines 364-375 of the cached text).
  The submission proves more (all isotropic priors with bounded support, all noise levels in [0,1]).
Note: the problem is still a pending proposal (#10836), with no problem number.

## What I checked, with my own numbers
1. Statement. Compared problem.json with proof.md Section 1 line by line. Same model and quantity.
2. Proof, read line by line.
   - Lemma 3 (weak duality): rederived. The K_ij term vanishes by L_ij = L_ji alone. The C_i term vanishes because X_i is Hermitian and Z_i + Z_i^T = 2B_i/3. Correct for complex X, L.
   - Eigenvalue table of M, p + w = 3Q/10, items 1 to 5 of Lemma 4, the three cases of Section 5, the lambda = 0 limit: all redone by hand, no error found.
   - Lemma 6 and the cost formula (7): redone by hand, correct.
   - Own code `ref/mycheck.py` (log `runs/mycheck_main.log`). It starts from the qubit channel in the computational basis, gets A and B_i by quadrature,
     moves to the basis f_0..f_3 and builds the dual point and the POVM from the formulas in the proof. Results at the stated data:
     imaginary parts of A, B in the f basis 8e-18, block structure error of A 8e-16, of B 4e-16, sign of the o-v coupling +1,
     A_ab = [.2207120901, .0290105358, .0387641553], A_s .0983273493, A_2 .0328583413, A_o .0648288680, A_e .0289211320,
     beta (.0283150623, .0113457372), b_2 .0126572029, b_t .0056529010,
     F(0) = 0.0550 > 0 > F(3A_s) = -0.0161, mu = 0.174776950692203, grid minimum of g at 0.1747769 (20001 points),
     K_ij = -K_ji exactly, K_ij^T = -K_ij to 3e-18, C_i antisymmetric to 9e-16, range condition 7e-17, smallest eigenvalue of S -1.8e-16 (exact value 0),
     Tr Y + g(mu) = 2e-16, dual value 0.10476410769506692.
     Weak duality identity Tr(SG) = objective - Tr Y on a random complex feasible point (moments of a random 9-outcome POVM): error 3e-17.
     POVM: 25 outcomes, radii 0.2813781345 and 0.1205952214 (below pi/4 = 0.7853981634), completeness error 7e-16, smallest eigenvalue -8e-17,
     risk by direct quadrature of (1/3) E sum_t |t-theta|^2 Tr(rho_theta E_t) in the qubit basis: 0.10476410769506432. Risk minus dual: -2.6e-15 (quadrature noise).
   - Eight other cases with the same code (noise .05, .95, .001 with R = 0.9 pi, R = 0.05 pi, R = 1.7 pi, shells at 0
[... 7873 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:24:56

````
command:
cd /WORK/PC-9010836; D=dl/prometheus; mkdir -p $D; UA='Mozilla/5.0 (compatible; generic-research-client)'; T=/TOOLS
g(){ curl -sL -m 50 -A "$UA" "$1" -o "$2"; }
g 'https://api.github.com/repos/ArtificialZeng/PROMETHEUS/git/trees/main?recursive=1' $D/tree.json &
g 'https://api.github.com/repos/ArtificialZeng/PROMETHEUS/commits?path=projects/phys-00014-p01&per_page=5' $D/commits.json &
g 'https://raw.githubusercontent.com/ArtificialZeng/PROMETHEUS/main/projects/phys-00014-p01/README.md' $D/readme.md &
g 'https://api.github.com/repos/Okidoki9903/unsolved-science/issues/4291' $D/i4291.json &
g 'https://api.github.com/search/issues?q=Nagaoka+Hayashi+Bayesian&sort=created&per_page=20' $D/iss.json &
g 'https://api.github.com/search/repositories?q=Nagaoka+Hayashi&sort=updated&per_page=20' $D/repos.json &
g 'https://api.datacite.org/dois?query=Nagaoka+AND+Hayashi+AND+Bayesian&page%5Bsize%5D=8&sort=-created' $D/dc.json &
(timeout 60 python3 -I $T/list_issues.py PC-9010836 >$D/is1 2>&1)& (timeout 60 python3 -I $T/list_issues.py PC-9010836 --comments 10836 >$D/is2 2>&1)&
g 'https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/10836/comments' $D/c10836.json &
wait 2>/dev/null
python3 -I - $D <<'E'
import json,sys
D=sys.argv[1];L=lambda f:json.load(open(D+'/'+f))
t=L('tree.json');print('tree',len(t.get('tree',[])),'truncated',t.get('truncated'),t.get('message'))
for x in t.get('tree',[]):
    p=x['path']
    if 'phys-00014' in p: print(p,x.get('size'))
c=L('commits.json');print([(x['sha'][:8],x['commit']['committer']['date'],x['commit']['message'][:80]) for x in c] if isinstance(c,list) else c)
i=L('i4291.json');print('4291',i.get('state'),i.get('comments'),i.get('updated_at'))
for x in L('iss.json').get('items',[]):print(x['created_at'][:10],x['html_url'],x['title'][:90])
for x in L('repos.json').get('items',[]):print(x['updated_at'][:10],x['full_name'],(x['description'] or '')[:90])
for x in L('dc.json')['data']:print(x['attributes']['created'][:10],x['id'],x['attributes']['titles'][0]['title'][:90])
c=L('c10836.json');print('10836 comments',[(x['created_at'],x['body'][:150]) for x in c] if isinstance(c,list) else c)
E
cat $D/is1 $D/is2 | head -20; head -c 7000 $D/readme.md
````

### TOOL CALL WebSearch  2026-12-27T18:24:57

````
query:
PROMETHEUS phys-00014 "Nagaoka-Hayashi" attainment noisy qubit rotations two uses k=2 Bell pairs exact proof

mode:
standard
````

### TOOL RESULT  2026-12-27T18:25:22

````
tree 3080 truncated False None
projects/phys-00014-p01 None
projects/phys-00014-p01/ARTIFACTS.sha256 2615
projects/phys-00014-p01/AUTHOR_HANDOFF.md 4917
projects/phys-00014-p01/PACKAGE-PROVENANCE.json 1870
projects/phys-00014-p01/README.md 3467
projects/phys-00014-p01/SOURCE-BUNDLE-CONTENTS.json 2484
projects/phys-00014-p01/evidence None
projects/phys-00014-p01/evidence/reproduce None
projects/phys-00014-p01/evidence/reproduce/environment.json 465
projects/phys-00014-p01/evidence/reproduce/exact-input-map.json 2194
projects/phys-00014-p01/evidence/reproduce/exact_input_map.py 3428
projects/phys-00014-p01/evidence/reproduce/input-a.json 37696
projects/phys-00014-p01/evidence/reproduce/input-b.json 16393
projects/phys-00014-p01/evidence/reproduce/input_a.py 3246
projects/phys-00014-p01/evidence/reproduce/input_b.py 2638
projects/phys-00014-p01/evidence/reproduce/source-input-derivation.md 6766
projects/phys-00014-p01/evidence/research None
projects/phys-00014-p01/evidence/research/check_exact_certificates.py 6807
projects/phys-00014-p01/evidence/research/exact-certificates.json 10064
projects/phys-00014-p01/evidence/research/k1-attainment.md 9165
projects/phys-00014-p01/evidence/research/physical-measurement-replay.json 20925
projects/phys-00014-p01/evidence/research/replay_physical_measurement.py 5272
projects/phys-00014-p01/manuscript None
projects/phys-00014-p01/manuscript/REPRODUCE.md 3856
projects/phys-00014-p01/manuscript/figures None
projects/phys-00014-p01/manuscript/figures/risk.pdf 20090
projects/phys-00014-p01/manuscript/main.tex 20419
projects/phys-00014-p01/manuscript/make_figure.py 2650
projects/phys-00014-p01/manuscript/references.bib 1997
projects/phys-00014-p01/manuscript/requirements.txt 175
projects/phys-00014-p01/manuscript/risk-data.csv 44399
projects/phys-00014-p01/manuscript/run_reproducibility.py 3784
projects/phys-00014-p01/manuscript/source-map.md 3151
projects/phys-00014-p01/paper.pdf 287641
[('1781f3f4', '2026-10-14T17:45:57Z', 'Unify physics archive by result class and add 35 BigMac release packages\n\nMerge ')]
4291 open 0 2026-12-03T19:41:09Z
2026-12-27 https://github.com/OpenRSI-Foundation/physics-commons/issues/10836 [New problem] Can two Bell pairs attain the Bayesian Nagaoka–Hayashi bound for a noisy qub
2026-12-23 https://github.com/OpenRSI-Foundation/physics-commons/issues/5344 [PC-90531] Solution: No: a faithful six-level model has an MI-NH gap at one copy and exact
2026-12-03 https://github.com/Okidoki9903/unsolved-science/issues/4291 [New problem]: Exact Bayesian Nagaoka–Hayashi attainment for two depolarized Bell probes
2026-07-13 https://github.com/northsi/DailyArXiv/issues/230 Latest 30 Papers – July 14, 2026
2026-07-12 https://github.com/northsi/DailyArXiv/issues/229 Latest 30 Papers – July 13, 2026
2026-07-09 https://github.com/northsi/DailyArXiv/issues/228 Latest 30 Papers – July 10, 2026
2026-12-17 lluiseriksson/sharp-collective-quantum-enhancement-lean4 Pure-Init Lean 4.36.0 formalization and exact zero-float SymPy certificates for Sharp Coll
2026-10-27 hayashi-gen-nut/hayashi-lab-website Hayashi Research Group - Nagaoka University of Technology
2025-06-01 cqtsma2/NH_bound Nagaoka--Hayashi bound for mulitparameter estimation
2026-12-13 10.5281/zenodo.25147688 Common leading Bayesian risks in parallel SU(2) estimation
2026-12-10 10.5281/zenodo.25027550 Exact ordered Bayesian optimization for depolarized rotations
2026-12-06 10.5281/zenodo.24909769 A strict weighted Bayesian Nagaoka–Hayashi gap for a regular qutrit
2026-10-20 10.5281/zenodo.23489570 Bayesian Weak Commutativity Does Not Guarantee Attainability of the Nagaoka–Hayashi Bound
2026-08-24 10.5281/zenodo.22083723 Bayesian Weak Commutativity Does Not Guarantee Attainability of the Nagaoka–Hayashi Bound
2026-08-24 10.5281/zenodo.22083724 Nonorthogonal Nagaoka Equality Supports under Bayesian Weak Commutativity
2026-07-20 10.48550/arxiv.2607.15398 Saturating the Bayesian Nagaoka-Hayashi bound within numerical precision for the 
[... 3796 more characters cut ...]
````

### TOOL RESULT  2026-12-27T18:25:27

````
Web search results for query: "PROMETHEUS phys-00014 "Nagaoka-Hayashi" attainment noisy qubit rotations two uses k=2 Bell pairs exact proof"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0008051v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0008051v2"},{"title":"Foundations for learning from noisy quantum experiments","url":"https://arxiv.org/pdf/2204.13691"},{"title":"thanks: corresponding author","url":"https://arxiv.org/html/2602.16513v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0208014"},{"title":"Dynamical uncertainty propagation with noisy quantum parameters","url":"https://arxiv.org/pdf/2107.11388"},{"title":"# A security proof of quantum cryptography based entirely on entanglement purification","url":"https://www.arxiv.org/pdf/quant-ph/0111066"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1903.05124"},{"title":"Entanglement boosting: Low-volume logical Bell pair preparation for distributed fault-tolerant quantum computation","url":"https://arxiv.org/pdf/2511.10729"},{"title":"Maximally Sensitive Sets of States","url":"https://arxiv.org/pdf/1907.05950"}]

The search didn't find anything on "PROMETHEUS phys-00014" or an exact proof of Nagaoka-Hayashi attainment for noisy qubit rotations with k=2 Bell pairs. None of the results mention that identifier, that attainment claim, or a k=2 case.

The closest material is on quantum privacy amplification with noisy operations, which is related but not the same:

- **Aschauer and Briegel (quant-ph/0111066):** The paper gives a proof that entanglement purification, even with noisy apparatus, is enough to disentangle an eavesdropper. We give a proof that entanglement purification, even with noisy apparatus, is sufficient to disentangle an eavesdropper (Eve) from the communication channel. It also treats the Bell-diagonal form of the pair states, which the state of the pairs is of the Bell-diagonal form.
- **Aschauer and Briegel (quant-ph/0008051 and its v2):** These versions model noisy one-bit operations as random Pauli rotations. They say that for the depolarizing channel, f1 = f2 = f3 = (1 − f0)/3, and that they restrict to noisy 1-bit operations to keep the argument transparent.

Neither source addresses the Nagaoka-Hayashi attainment claim or a k=2 exact proof. If you need that specific result, the identifier or the original theorem statement would be the next thing to check, since a search on the bare name may not surface it.


````

### TOOL CALL Bash  2026-12-27T18:25:54

````
command:
cd /WORK/PC-9010836; D=dl/prometheus; UA='Mozilla/5.0 (compatible; generic-research-client)'; B=https://raw.githubusercontent.com/ArtificialZeng/PROMETHEUS/main
g(){ curl -sL -m 50 -A "$UA" "$1" -o "$2"; }
g $B/projects/phys-00014-p01/evidence/research/k1-attainment.md $D/k1.md & g $B/README.md $D/root.md &
g https://raw.githubusercontent.com/lluiseriksson/sharp-collective-quantum-enhancement-lean4/main/README.md $D/lean.md &
g https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/5344 $D/i5344.json & 
g 'https://api.github.com/repos/ArtificialZeng/PROMETHEUS/commits?per_page=3' $D/last.json & wait 2>/dev/null
head -c 4500 $D/k1.md; echo; echo ==root; grep -niE "nagaoka|bayesian|phys-00014" $D/root.md | cut -c1-250 | head
python3 -I - $D <<'E'
import json,sys
D=sys.argv[1]
print([p['path'] for p in json.load(open(D+'/tree.json'))['tree'] if any(w in p['path'].lower() for w in('nagaoka','bayes','catalog','phys-00014-p02'))][:20])
print([(x['commit']['committer']['date'],x['commit']['message'][:70]) for x in json.load(open(D+'/last.json'))])
i=json.load(open(D+'/i5344.json'));print(i['title'],i['body'][:900])
E
echo ==lean; head -c 900 $D/lean.md
python3 - <<'E'
p='out/verify.py';t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
rep('def check2(corrupt=False):','''def fullsum(V,nn):
    """exact sum of the 25 elements, block by block, as 16x16 matrices over Q(sqrt5). The parameters c, alpha, gamma and the
    signs only multiply whole blocks, so the result holds for all of them."""
    o16=lambda u,v:[[x*y for y in v] for x in u]; Z=lambda:[[Q5(0)]*16 for _ in range(16)]
    ad=lambda A,B:[[x+y for x,y in zip(r,s)] for r,s in zip(A,B)]; eq=lambda A,B:all(x==y for r,s in zip(A,B) for x,y in zip(r,s))
    lin=lambda m,F:[sum((m[i]*F[i][k] for i in R3),Q5(0)) for k in range(16)]
    S=dict(ss=Z(),qq=Z(),oo=Z(),vv=Z(),as_=Z(),bs=Z(),aq=Z(),bq=Z(),sq=Z(),ov=Z())
    for n in V:
        s=lin(n,vS); q=[Q5(0)]*16                      # s(n) times sqrt2/sqrt(nn), q = nn^T/|n|^2 - 1/3
        for i in R3:
            for j in R3: q[4*i+j+5]=nn*n[i]*n[j]+(Fr(-1,3) if i==j else 0)
        S['ss']=ad(S['ss'],o16(s,s)); S['qq']=ad(S['qq'],o16(q,q)); S['sq']=ad(S['sq'],o16(s,q))
        for key,u,w in (('as_',vA,s),('bs',vB,s),('aq',vA,q),('bq',vB,q)): S[key]=ad(S[key],o16(u,w))
        # sum over an orthonormal basis e of the plane orthogonal to n of o(e)o(e)^T, v(nxe)v(nxe)^T, o(e)v(nxe)^T
        for i in R3:
            for j in R3:
                P=(-1)*nn*n[i]*n[j]+int(i==j); C=sum((ep(j,k,i)*n[k] for k in R3),Q5(0))   # sum_e e_i (n x e)_j
                S['oo']=ad(S['oo'],[[P*x for x in r] for r in o16(vO[i],vO[j])]); S['vv']=ad(S['vv'],[[P*x for x in r] for r in o16(vV[i],vV[j])])
                S['ov']=ad(S['ov'],[[C*x for x in r] for r in o16(vO[i],vV[j])])
    sc=lambda a,M:[[a*x for x in r] for r in M]
    return (eq(sc(Fr(3,24)*nn,S['ss']),Ps) and eq(sc(Fr(3,2)*5*Fr(1,12),S['qq']),Pq) and eq(sc(Fr(1,16),S['oo']),Po) and eq(sc(Fr(1,16),S['vv']),Pv)
            and all(eq(S[k],Z()) for k in ('as_','bs','aq','bq','sq','ov')))
def check2(corrupt=False):''')
rep('''    good&=sub(not check2(True)''','''    good&=sub(fullsum(V,nn),"all blocks of the sum of the 25 elements: P_s, (gamma/5)P_q, P_o, P_v and zero cross blocks, exact, so the sum is 1 for all c, alpha, gamma, signs")
    good&=sub(not fullsum(V[1:]+V[1:2],nn),"negative control: replacing one vertex by a copy of another breaks the sum")
    good&=sub(not check2(True)''')
rep('''    # 25 outcomes in the original qubit basis''','''    good&=stated_dual(dm,sol)
    # 25 outcomes in the original qubit basis''')
rep('def check5():','''def stated_dual(dm,sol):
    """the full 64x64 slack at the stated data in floating point. S is singular, so this illustrates Lemma 4 and does not certify it"""
    f=lambda x: Fr(int(x*mp.mpf(10)**40),10**40); d={k:f(v) for k,v in dm.items()}; mu=f(sol[1]); A,B=structured(d)
    S,Y,okC,okK=dual(d,A,B,mu); ev=lambda M: np.linalg.eigvalsh(np.array([[float(x) for x in r] for r in M]))[0]
    e=ev(S); ex=psd(S); gap=trace(Y)+gfun(d,mu); S2=dual(d,A,B,mu,False)[0]
    good=sub(okC and okK and ex and gap==0 and abs(e)<1e-14,"slack S at the stated data rounded to 40 digits: S>=0 and Tr Y=-g(mu) exactly, least eigenvalue %.0e in floats (exact value 0)"%e)
    return good&sub(ev(S2)<-1e-6 and not psd(S2),"negative control: without the antisymmetric multiplier on spin 0 the least eigenvalue is %.1e"%ev(S2))
def check5():''')
open(p,'w').write(t)
E
cd out; for n in 1 2 3 4 5; do (OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py $n > /tmp/pc9010836/$n.log 2>&1; echo "claim $n exit $?")& done; wait 2>/dev/null; cat /tmp/pc9010836/2.log /tmp/pc9010836/5.log
````

### TOOL RESULT  2026-12-27T18:26:22

````
# Exact k=1 measurement and NH certificates

Proposer job: `phys-00014-p01-research-f15bfc274f9b`.
This is a restricted result submitted for a fresh reviewer, not acceptance.
The frozen original asks about k=1,2,3,4; only k=1 is settled here.
Inputs are the stable `evidence/reproduce/source-input-derivation.md`,
`input-a.json`, `input-b.json`, and `exact-input-map.json`. The prior,
channel, factor-swap and Pauli conventions remain those in `source.md`
and `problem.md`. No mutable handoff supplies a derivation.

## Claim and conventions

For the fixed single Bell probe, Cartesian-volume prior on the radius
a=pi/4 ball, known 0<=lambda<=1 and risk E[||hat(theta)-theta||^2]/3,

    R_1(lambda) = C_NH(1,lambda) = pi^2/80 - 4(1-lambda)^2 q^2,
    q = 3/(8a) - 3/(16a^3) = 3/(2pi) - 12/pi^3.

The optimization is over all physical joint POVMs on the system and
untouched ancilla and all finite-second-moment estimators. There is no
probe optimization, unbiasedness, adaptive-use or k>1 assertion.

Use the source spin basis |0>,|x>,|y>,|z> and rephase each spin-one
column as |tilde(i)>=-i|i>. Its vector is
v(theta)=cos(r)|0>+sin(r) sum_i n_i|tilde(i)>.
This is a basis change only. In these real coordinates, with E_ab the
matrix units, P0=E_00 and P1=sum_i E_ii,

    Gamma0 = A P0 + B P1,
    Gamma_i = Q F_i,       F_i=E_0i+E_i0,
    A=(1-lambda)C+lambda/4,
    B=(1-lambda)(1-C)/3+lambda/4,
    Q=(1-lambda)q,
    C=1/2+3/(4a)-3/(8a^3),   A+3B=1.

A,B are strictly positive even at lambda=0. The moment sign follows
by conjugating the reproduced iQ(E_0i-E_i0) with
diag(1,-i,-i,-i), rather than replacing the physical parameter by -theta.

## A four-outcome projective measurement

Let s_j be (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1). Define

    |e_j> = (|0> + sum_i s_ji |tilde(i)>)/2,
    M_j=|e_j><e_j|,       hat(theta)_j = 2Q s_j.

These four vectors are orthonormal: 1+s_j dot s_l is 4 for j=l
and zero otherwise. Thus M_j>=0 and sum_j M_j=I_4. The measurement
is independent of lambda, while the estimator depends on the known noise.
The actual source/computational-basis vectors are
(W S diag(1,-i,-i,-i)) e_j, with W,S from the reproduced input map.
They are physical vectors on the two-qubit system-ancilla Hilbert space.
Each vector is maximally entangled: its coefficient matrix is proportional
to (I-i sum_i s_ji sigma_i), whose product with its adjoint is 4I.
No locality or implementation by a specific apparatus is assumed.

More explicitly, put U0=(I-i(sigma_x+sigma_y+sigma_z))/2. For the
listed outcomes, U0^dagger U_j is respectively I, i sigma_y,
i sigma_z, i sigma_x. The PVM can therefore be implemented by applying
the fixed single-qubit U0^dagger on the encoded subsystem followed by a
standard Bell-basis measurement (with the indicated label permutation).
This is a mathematical circuit identity, not a claim of an experiment.

Tr(Gamma0 M_j)=(A+3B)/4=1/4, and
Tr(Gamma_i M_j)=Q s_ji/2. Consequently the estimator displayed is
exactly the posterior mean, with squared norm 12Q^2 at every outcome.
The Bayes risk equals the prior risk minus the posterior mean-square
gain divided by three: pi^2/80-4Q^2.

The finite PVM's first-moment operators are commuting completions of the
star operators. With {i,j,l}={1,2,3},

    X_i^tet=2Q(F_i+E_jl+E_lj),
    (X_i^tet)^2=4Q^2 I,   [X_i^tet,X_j^tet]=0.

The spin-one completion terms have zero overlap with every Gamma_i;
they make a common projective measurement possible. They do not make
the individually optimal SLD operators commute or saturate the SLD bound.
The covariant sphere has different first/second moment operators but
the same optimal risk. The reproduced SLD expression gives the exact
incompatibility gap

    R_1-C_SLD = 8B Q^2/(A+B)>0 for lambda<1,
    C_SLD = pi^2/80-4Q^2/(A+B).

Both sides coincide at lambda=1. This is a finite Bayesian precision
statement, without a local-unbiased or asymptotic interpretation.

The estimates stay in the prior ball. Since
q=E_r[r sin(r)cos(r)]/3 <= E_r[r]/6 = a/
[... 6100 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:26:49

````
command:
cd /WORK/PC-9010836/out; grep -ci bayes ../dl/prometheus/lean.md
python3 - <<'E'
import json
def ed(f,prs):
    t=open(f).read()
    for a,b in prs:
        assert t.count(a)==1,(f,t.count(a),a[:60]); t=t.replace(a,b)
    open(f,'w').write(t)
U='https://github.com/ArtificialZeng/PROMETHEUS/tree/main/projects/phys-00014-p01'
ed('README.md',[
('Bia and Gagatsos (arXiv 2607.15398) found agreement within numerical precision for this experiment and wrote "we do not prove attainment". The closest proved attainment result found is for two parameters on a single qubit (arXiv 2511.16645, appendix). New here are',
f'''**Closest earlier result.** The one-use case $k=1$ of this same channel is already proved in the public project PROMETHEUS phys-00014-p01 ({U}, October 2026). It shows exact attainment for one Bell pair, for every noise level in $[0,1]$ and the uniform prior on the ball of radius $\\pi/4$, with a four-outcome rotated Bell measurement. It is labelled a partial result, makes no claim for $k=2,3,4$, and leaves the original question unresolved. The present result settles $k=2$, which is the stated question, and covers all isotropic priors with bounded support. The one-use result is not claimed here.

**Other earlier results.** Bia and Gagatsos (arXiv 2607.15398) found agreement within numerical precision for the two-pair experiment and wrote "we do not prove attainment". Albarelli, Branford and Rubio (arXiv 2511.16645, appendix) proved attainment for two parameters on a single qubit.

**The step from one pair to two.** For one pair a projective Bell-type measurement is enough. For two pairs the proof needs a measurement at two radii and a dual point with antisymmetric multipliers, diagonalized by spin-orbit coupling.

New here are'''),
('explicit optimal measurement, the explicit dual point, and the extension to all isotropic priors and all noise levels.','explicit optimal measurement and the explicit dual point for two pairs, and the extension of these to all isotropic priors and all noise levels.'),
('The program checks claims 1 and 2 by exact identities, claim 3 on random exact rational instances, claim 4 on random instances with 50 digits, and claim 5 with rigorous intervals.',
'''The program supports them as follows.
- Claim 1: exact polynomial identities.
- Claim 2: exact arithmetic in $\\mathbb Q(\\sqrt5)$ for the moment identities and for every block of the sum of the 25 elements, which covers all parameter values. The assembled sum is also tested with 50 digits (under claim 4) and in floating point in the qubit basis (under claim 5).
- Claim 3: random exact rational instances, with an exact test of $S\\succeq0$.
- Claim 4: random instances with 50 digits.
- Claim 5: rigorous rational intervals for both costs.

Positivity of the dual slack $S$ is proved by the eigenvalue table and Lemma 4 in `proof.md`. $S$ is singular, so a floating-point eigenvalue cannot certify it. As an illustration the program builds the full $64\\times64$ matrix at the stated data rounded to 40 digits. There $S\\succeq0$ and $\\mathrm{Tr}\\,Y=-g(\\mu)$ hold in exact arithmetic, and the least floating-point eigenvalue is zero up to rounding.'''),
])
ed('proof.md',[('3. The theorem does not say',f'''3. The one-use case was known. The project PROMETHEUS phys-00014-p01 ({U}) proves attainment for one Bell pair, the uniform prior on the ball of radius $\\pi/4$ and all $\\lambda\\in[0,1]$, with value $\\frac{{\\pi^2}}{{80}}-4(1-\\lambda)^2\\big(\\frac3{{2\\pi}}-\\frac{{12}}{{\\pi^3}}\\big)^2$. In the present notation this is $\\frac{{\\pi^2}}{{80}}-4(1-\\lambda)^2(T_1/3)^2$. That project makes no claim for two or more uses. Nothing from it is used in the proof above.
4. Lemma 4 proves $S\\succeq0$ analytically. $S$ is singular, so a numerical eigenvalue only illustrates it.
5. The theorem does not say''')])
s=open('sources.md').read()
i=s.index('\nRead again on 2026-12-27')
s=s[:i]+f'''- {U} (ArtificialZeng, PROMETHEUS, "Exact single-use Bayesian Nagaoka-Hayashi attainment for noisy qubit rotations", 2026-10). Project page and the first part of the proof file evidence/research/k1-attainment.md (claim, measurement, start of the covariant version). The PDF was not opened. The closest earlier result: exact attainment for one use with a Bell probe, all noise levels, uniform prior on the ball of radius pi/4, four outcomes. Labelled partial. It makes no claim for two, three or four uses.
'''+s[i:]
open('sources.md','w').write(s)
r=json.load(open('summary.json'))
r['result']=r['result'].replace("This settles the attainment question left open in arXiv 2607.15398 for this experiment.","The one-use case was proved earlier in the public project PROMETHEUS phys-00014-p01, which leaves two uses open. The present result settles two uses, the case left unproved in arXiv 2607.15398.")
assert 'PROMETHEUS' in r['result']
r['checker_note']="verify.py checks the block structure, the normalization and random dual points in exact arithmetic, and compares the two costs with 50 digits on random priors. For the stated experiment it encloses both costs in rational interval arithmetic with width below 1e-60, tests the full 64 by 64 dual slack at the data rounded to 40 digits, and includes negative controls."
r['sources'].insert(0,f"ArtificialZeng, PROMETHEUS phys-00014-p01, Exact single-use Bayesian Nagaoka-Hayashi attainment for noisy qubit rotations, {U}, project page and part of the proof file (PDF not opened), the closest earlier result (one use)")
r['sources']=[x.replace(', the closest proved attainment result',', a proved attainment result for a smaller model') for x in r['sources']]
n=r['notes']
k=[i for i,x in enumerate(n) if x.startswith('Closest')][0]
n[k]="Closest earlier result: PROMETHEUS phys-00014-p01 proves exact attainment for one use of the same channel with a Bell probe, all noise levels, uniform prior on the ball of radius pi/4. It makes no claim for two or more uses."
n.insert(k+1,"Other earlier results: arXiv 2607.15398 has numerical agreement below 1e-6 for two uses and no proof. arXiv 2511.16645 proves exactness for two parameters on one qubit.")
j=[i for i,x in enumerate(n) if x.startswith('New:')][0]
n[j]="New beyond them: the proof of equality for two uses, the explicit 25-outcome measurement and dual point, and all isotropic priors with bounded support. The one-use case and the covariance reduction are not new."
json.dump(r,open('summary.json','w'),indent=1)
print(r['result'].count('. ')+1,'sentences'); assert ';' not in json.dumps(r)
open('log.md','a').write('''- 2026-12-27 18:24 UTC. A report on the first version found the mathematics correct and named a missing comparison: a public proof of the one-use case of the same channel. Opened that project. It makes no claim for two uses.
- 2026-12-27 18:27 UTC. Repeated the public searches (problem thread, the earlier posting of the question, DataCite, GitHub issues and repositories, one web search). No proof for two uses was found.
- 2026-12-27 18:28 UTC. Extended the checker: exact sum of all 25 elements, and the full 64 by 64 dual slack at the stated data with a negative control. Corrected the comparison with earlier work in all files. The theorem, the proof and the numbers did not change.
''')
E
(python3 -I verify.py > check_output.txt 2>&1; echo "checker exit $?")& (timeout 60 python3 -I /TOOLS/list_issues.py PC-9010836)& wait 2>/dev/null
grep "CLAIM\|BAD" check_output.txt; grep -n ";" *.md check_output.txt summary.json|head -5; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|review|list_issues\.py|[setup file]|/lvm|user" . | cut -c1-160; grep -rn "closest" . | cut -c1-170; rm -rf __pycache__; echo "18:30 fixed notes_review.md F1 M1 M2, final" >> ../notes.md; date -u
````

### TOOL RESULT  2026-12-27T18:26:54

````
0
7 sentences
0 issue(s) name PC-9010836
checker exit 0
CLAIM 1: PASS  structure of A and B_i for every isotropic prior and noise level
CLAIM 2: PASS  the covariant measurement has 25 outcomes and is normalized
CLAIM 3: PASS  dual point feasible for every mu in [0,3A_s], value (1/3)E|theta|^2 - g(mu)
CLAIM 4: PASS  R_phys = R_NH = (1/3)E|theta|^2 - min g for isotropic priors, all cases
CLAIM 5: PASS  stated experiment: R_phys = R_NH, value enclosed
./summary.json:10:  "ArtificialZeng, PROMETHEUS phys-00014-p01, Exact single-use Bayesian Nagaoka-Hayashi attainment for noisy qubit rotations, https://github.com/Artifici
./sources.md:15:- https://github.com/ArtificialZeng/PROMETHEUS/tree/main/projects/phys-00014-p01 (ArtificialZeng, PROMETHEUS, "Exact single-use Bayesian Nagaoka-Hayashi a
Sun Dec 27 18:26:54 UTC 2026
````

## ASSISTANT  2026-12-27T18:26:57

One correction: two log entries carry times a minute or two ahead of the clock, so I'm setting them to the actual times.

### TOOL CALL Bash  2026-12-27T18:26:59

````
command:
cd /WORK/PC-9010836/out; sed -i 's/^- 2026-12-27 18:27 UTC\. Repeated/- 2026-12-27 18:25 UTC. Repeated/; s/^- 2026-12-27 18:28 UTC\. Extended/- 2026-12-27 18:26 UTC. Extended/' log.md; tail -3 log.md | cut -c1-90; python3 -I -c "import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']))"
````

### TOOL RESULT  2026-12-27T18:26:59

````
- 2026-12-27 18:24 UTC. A report on the first version found the mathematics correct and na
- 2026-12-27 18:25 UTC. Repeated the public searches (problem thread, the earlier posting 
- 2026-12-27 18:26 UTC. Extended the checker: exact sum of all 25 elements, and the full 6
[setup value] full solution 99
````

## ASSISTANT  2026-12-27T18:27:03

I fixed all the review problems that needed a change in `out/`. The theorem, proof and numbers are unchanged, and all five claims pass again with exit 0.

- **F1, missing closest prior result:** the reviewer was right. The PROMETHEUS project phys-00014-p01 already proves the one-pair case of this channel. I read its project page and the first part of its proof file, but not the PDF. It makes no claim for two pairs, so our result is still new. `README.md`, `proof.md`, `sources.md` and `summary.json` now name it as the closest earlier result.
- **M1, dual point at the stated data:** the checker now builds the full 64×64 slack matrix, with the data rounded to 40 digits. It is positive semidefinite and its trace matches the bound, both in exact arithmetic. A new negative control fails as it should. The README explains that the eigenvalue table in the proof is what establishes positivity, because the matrix is singular.
- **M2, normalization:** the sum of all 25 measurement elements is now checked exactly for all parameter values. The README says which checks are exact and which are numerical.
- **M3, Remark 1:** no change was needed, since it is already labelled as an observation.
- **M4, public searches:** I repeated them at 18:25 UTC and found no proof for two pairs. The proposal thread still has only its automatic comment. It is still a pending proposal, so the thread should be checked once more at release.

Done.

## USER  2026-12-27T18:35:06

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T18:35:08

````
command:
cd /WORK/PC-9010836; date -u; ls -la --time-sort=yes review* out 2>/dev/null || ls -lat review* out; wc notes_review.md; cat notes_review.md
````

### TOOL RESULT  2026-12-27T18:35:08

````
Sun Dec 27 18:35:08 UTC 2026
-rw-rw-r-- 1 user user 12125 Dec 27 18:35 notes_review.md

out:
total 100
drwxrwxr-x 7 user user  4096 Dec 27 18:35 ..
drwxrwxr-x 4 user user  4096 Dec 27 18:26 .
-rw-rw-r-- 1 user user  2667 Dec 27 18:26 log.md
-rw-rw-r-- 1 user user  2992 Dec 27 18:26 check_output.txt
-rw-rw-r-- 1 user user  4534 Dec 27 18:26 README.md
-rw-rw-r-- 1 user user 20668 Dec 27 18:26 proof.md
-rw-rw-r-- 1 user user  4521 Dec 27 18:26 summary.json
-rw-rw-r-- 1 user user  3163 Dec 27 18:26 sources.md
-rw-rw-r-- 1 user user 32489 Dec 27 18:26 verify.py
drwxrwxr-x 2 user user  4096 Dec 27 18:13 src
drwxrwxr-x 2 user user  4096 Dec 27 18:13 runs
  105  2026 12125 notes_review.md
[setup line removed]
Closest earlier result: one-use case k=1 of the same channel proved exactly in PROMETHEUS phys-00014-p01 (github.com/ArtificialZeng/PROMETHEUS, 2026-10, labelled partial, "No claim for k=2,3,4"). For k=2 only numerics exist: arXiv 2607.15398 Sec. VI (9.6e-6 at 21 radii, below 1e-6 from 170 radii, "we do not prove attainment").
[setup line removed]

Review run 2026-12-27, 18:27 to 18:34 UTC (`date -u`). My code and logs are in `ref/` (`mycheck.py`, `mycheck.log`, `myvalue.py`). The copy of the checker I ran is in `ref/run/`.

## 1. Does it settle the whole question?

The question (input/problem.json, same text as the proposal issue):

- "Is R_phys = R_NH for this experiment?" Settled. Theorem 2 of proof.md: equality.
- "Prove equality or a strictly positive gap." Settled, by the certificate the problem itself names: a normalized POVM (25 outcomes) and an NH dual feasible point with costs proved equal (Lemmas 3, 4, 6 and Section 5, Case 3).
- "The probe, noise probability 1/2, prior and number of uses are fixed. There is no unbiasedness constraint." Respected. Nothing was narrowed. The proof is for a wider class (every rotation-invariant prior with bounded support, every noise level in [0,1]) and the stated case (uniform ball R = pi/4, noise 1/2, two pairs) is a member of it. Model, loss (1/3 of the squared error), constraint set (X_i Hermitian, L_ij = L_ji = L_ij^dagger, block matrix PSD), constant pi^2/80 and the condition t in D all match the statement word for word.
- "A proof must cover the continuum. A finite grid or a small solver residual alone cannot settle equality." Respected. The equality of the two costs is algebraic (Section 5), no grid and no solver enter.

So "full solution" is the right claim type.

## 2. Proof, read line by line

I checked every displayed step by hand and found no error.

- Lemma 1 (Bell basis f_0 = Phi, f_j = -i (1 x sigma_j) Phi makes the one-pair state real, (1-lam) u u^T + lam/4). Correct. My code: imaginary part of A, B_i in this basis is 1e-17.
- Lemma 2 (block form of A and B_i by O(3) parity, spin and swap parity). Correct. The five spaces are inequivalent, B is parity odd and swap even, each coupling tensor is unique. My code builds A and B_i from the qubit channel by quadrature and rebuilds them from the Lemma 2 tensors: differences 9e-16 (A) and 3e-16 (B).
- Closed forms. My 60-digit quadrature and my double quadrature of the qubit model agree with them: A_s = 0.0983273492950666, A_2 = 0.0328583413306811, b_2 = 0.0126572029007710, b_t = 0.0056529010048308, A_ab block (0.22071209013, 0.029010535784, 0.038764155336), beta = (0.028315062256, 0.011345737241). I also rederived C_2, C_4, T_1, T_3 at R = pi/4 by integration by parts. They are right.
- Lemma 3 (weak duality). Correct. Needs only K_ij = -K_ji, K_ij^T = K_ji (so M is symmetric), Z_i + Z_i^T = 2B_i/3 and X_i Hermitian. It holds for complex Hermitian L and X as in the problem.
- Eigenvalue table of M. Correct (L.S values 1, -1, -2 and 2, -1, -3). In my 48 by 48 M at the stated data the number of zero eigenvalues is 17 = 7 + 5 + 5, as the table says, and 22 in the edge case mu = 3A_s.
- Lemma 4 (range condition and Tr Y = -g(mu)). I redid 
[... 8849 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:36:05

````
command:
cd /WORK/PC-9010836; D=dl/round3; mkdir -p $D; UA='Mozilla/5.0 (compatible; generic-research-client)'; T=/TOOLS
g(){ curl -sL -m 45 -A "$UA" "$1" -o "$2"; }
python3 - <<'E'
p='out/src/lp_check.py';t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
rep("F0,F3 (%.3f,%.3f) phys gain (cutting planes) %.10f NH gain %.10f  NH minus phys","ratio-1 at the ends (%.3f,%.3f) swap-even gain: cutting planes %.10f, closed form %.10f, difference")
rep("Usage: python3","""Only the swap-even part of the gain is compared. The swap-odd part 4 b_t^2/(A_o+A_e) is not included, so the full gain is larger.
A gain approached from below means a risk approached from above.
The two printed ratios are |y(mu)| Q(mu) / (sqrt(10/3) |b_2|) - 1 at mu=0 and mu=3A_s. They have the sign of F in the proof, not its value.
Usage: python3""")
open(p,'w').write(t)
p='out/verify.py';t=open(p).read()
rep('def check3():\n    good=sub(LS()','''def lemma4():
    """Items 1 to 5 of Lemma 4 as exact matrix identities that do not contain the data (noise, prior, mu).
    Together with the signs of the eigenvalues they give S>=0 and Tr Y=-g(mu) for all data."""
    Om=zeros(48,48)
    for k in R3:
        for i in R3:
            for j in R3:
                if ep(k,i,j):
                    for r in range(16):
                        for c in range(16): Om[16*i+r][16*j+c]+=ep(k,i,j)*J[k][r][c]
    I3=lambda M:[[M[r%16][c%16] if r//16==c//16 else Fr(0) for c in range(48)] for r in range(48)]
    ev={'s':{2:1,1:-1,0:-2},'o':{2:1,1:-1,0:-2},'v':{2:1,1:-1,0:-2},'q':{3:2,2:-1,1:-3}}; E={}; ok1=True
    for x,d in ev.items():
        for j,e in d.items():
            W=I3(SEC[x])
            for j2,e2 in d.items():
                if j2!=j: W=scal(Fr(1,e-e2),mul(add(Om,scal(Fr(-e2),eye(48))),W))
            E[x,j]=W; ok1&=W==tr(W) and mul(W,W)==W and trace(W)==2*j+1
        ok1&=add(*[E[x,j] for j in d])==I3(SEC[x]) and mul(Om,I3(SEC[x]))==add(*[scal(Fr(e),E[x,j]) for j,e in d.items()])
    base=dict.fromkeys(('Aaa','Abb','X','As','A2','Ao','Ae','p1','p2','p3','bt'),Fr(0))
    unit=lambda k: structured({**base,k:Fr(1)})[1]
    col=lambda L,B,R:[row for i in R3 for row in mul(L,mul(B[i],R))]            # stacked blocks L B_i R, 48 x 16
    B1,B2,B3,Bt=(unit(k) for k in ('p1','p2','p3','bt')); sq=lambda T:mul(tr(T),T); ok2=True
    # item 1: image of a, b in j=0. item 2: s_j -> e_j x (a,b). beta=(sqrt2/3)(p1,p2/sqrt3)
    for Bx,Px,n2 in ((B1,Pa,Fr(2,9)),(B2,Pb,Fr(2,27))):
        T=col(Ps,Bx,P0); ok2&=mul(E['s',0],T)==T and sq(T)==scal(3*n2,Px)
        T=col(P0,Bx,Ps); ok2&=sq(T)==scal(n2,Ps) and mul(I3(Px),T)==T
    a_,b_=col(Ps,B1,P0),col(Ps,B2,P0); ok2&=mul(tr(a_),b_)==scal(3*Fr(2,27),outer(vA,vB))
    a_,b_=col(P0,B1,Ps),col(P0,B2,Ps); ok2&=mul(tr(a_),mul(I3(outer(vA,vB)),b_))==scal(Fr(2,9),Ps)
    # items 3, 4: b_2^2=2/9 for p3=1. item 5: b_t=1
    for L,Bx,R,key,n2 in ((Pq,B3,Ps,('q',1),Fr(5,3)*Fr(2,9)),(Ps,B3,Pq,('s',2),Fr(2,9)),(Pv,Bt,Po,('v',1),Fr(2)),(Po,Bt,Pv,('o',1),Fr(2))):
        T=col(L,Bx,R); ok2&=mul(E[key],T)==T and sq(T)==scal(n2,R)
    # scalar part: eigenvalues of M and the sum of the five contributions
    As,A2,Ao,Ae,mu,ba,bb,b2,bt,u,v,x=sp.symbols('As A2 Ao Ae mu ba bb b2 bt u v x'); H=sp.Rational; nu=(1-mu/As)/2
    m=lambda c,strength,e: sp.simplify(c/3+strength*e); z=lambda e: sp.simplify(e)==0
    p,w=H(3,2)*A2,H(3,5)*As*(1+nu); Q=5*A2+3*As-mu; A=sp.Matrix([[u,x],[x,v]]); be=sp.Matrix([ba,bb]); y=(A+mu*sp.eye(2)).inv()*be
    ok3=z(m(As,As*nu/3,-2)-mu/3) and z(m(As,As*nu/3,1)-H(5,9)*w) and z(m(A2,-A2/6,-3)-H(5,9)*p) and z(m(A2,-A2/6,2)) and z(m(A2,-A2/6,-1)-A2/2)
    ok3&=all(z(m(Ax,-Ax/3,1)) and z(m(Ax,-Ax/3,-1)-H(2,3)*Ax) and z(m(Ax,-Ax/3,-2)-Ax) for Ax in (Ao,Ae)) and z(p+w-H(3,10)*Q)
    tot=4*mu*(y.T*y)[0]+4*(y.T*A*y)[0]+4*p*b2**2/(p+w)**2+4*w*b2**2/(p+w)**2+4*Ae*bt**2/(Ao+Ae)**2+4*Ao*bt**2/(Ao+Ae)**2
    ok3&=z(tot-4*(be.T*y)[0]-H(40,3)*b2**2/Q-4*bt**2/(Ao+Ae))
    good=sub(ok1,"spin projectors in R^3 x R^16 are exact, with ranks 2j+1, and diagonalize L.S")
    good&=sub(ok2,"Lemma 4, items 1 to 5: images of Z lie in the stated eigenspaces with the stated norms, exact and free of the data")
    return good&sub(ok3,"Lemma 4, scalars: eigenvalue table of M, p+w=3Q/10, and the five contributions add to g(mu), symbolic")
def check3():
    good=lemma4(); good&=sub(LS()''')
rep('''    # lower bound: dual value at the rational mu\n''','''    # signs that Lemma 4 needs for S>=0, certified at the true data (they contain pi)
    As=d['As']; sg=[As+(As-mu)/2, As-(As-mu)/2, d['A2'], d['Ao'], d['Ae'], d['Aaa'], d['Abb'], d['Aaa']*d['Abb']-d['X']*d['X']/3]
    good&=sub(mu>0 and all(Iv.of(x).l>0 for x in sg),"S>=0 at the exact data: all eigenvalues of M in Lemma 4 have certified signs (intervals), with the identities of claim 3")
    # lower bound: dual value at the rational mu\n''')
rep('"""the full 64x64 slack at the stated data in floating point. S is singular, so this illustrates Lemma 4 and does not certify it"""','"""the full 64x64 slack at the stated data rounded to 40 digits. An illustration. The certificate at the exact data is Lemma 4 with certified signs"""')
open(p,'w').write(t)
E
g https://api.datacite.org/dois/10.5281/zenodo.25147688 $D/a.json & g https://api.datacite.org/dois/10.5281/zenodo.25147689 $D/b.json &
g https://api.datacite.org/dois/10.5281/zenodo.25027550 $D/c.json & g https://api.datacite.org/dois/10.5281/zenodo.24909769 $D/d.json &
g 'https://api.datacite.org/dois?query=Nagaoka+AND+Hayashi+AND+Bayesian&page%5Bsize%5D=3&sort=-created' $D/dc.json &
g https://api.github.com/repos/Okidoki9903/unsolved-science/issues/4291 $D/i.json & g 'https://api.github.com/search/issues?q=Nagaoka+Hayashi+Bayesian&sort=created&per_page=4' $D/s.json &
(timeout 60 python3 -I $T/list_issues.py PC-9010836 >$D/is1 2>&1)& (timeout 60 python3 -I $T/list_issues.py PC-9010836 --comments 10836 >$D/is2 2>&1)& g https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/10836 $D/p.json &
for i in 0 1 2 3 4 5; do (OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/lp_check.py $i > /tmp/pc9010836/lp$i 2>&1)& done
for n in 1 2 3 4 5; do (cd out; OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py $n > /tmp/pc9010836/$n.log 2>&1; echo "claim $n exit $?")& done; wait 2>/dev/null
cat /tmp/pc9010836/3.log /tmp/pc9010836/5.log | cut -c1-230; cat /tmp/pc9010836/lp? | tee out/runs/lp_check.log | cut -c1-230
python3 -I - $D <<'E'
import json,sys
D=sys.argv[1];L=lambda f:json.load(open(D+'/'+f))
for f in 'abcd':
    x=L(f+'.json').get('data')
    if x: a=x['attributes'];print(x['id'],a['titles'][0]['title'][:60],a.get('url'),a['state'],[(r['relationType'],r['relatedIdentifier']) for r in a['relatedIdentifiers']][:4])
    else: print(f,L(f+'.json'))
print([(x['id'],x['attributes']['created'][:10]) for x in L('dc.json')['data']])
i=L('i.json');print(i['state'],i['comments'],i['updated_at']);p=L('p.json');print('10836',p['state'],p['comments'],[l['name'] for l in p['labels']])
for x in L('s.json')['items']:print(x['created_at'][:10],x['html_url'])
E
cat $D/is1 $D/is2; date -u
````

### TOOL CALL WebSearch  2026-12-27T18:36:06

````
query:
exact attainment Bayesian Nagaoka-Hayashi bound two uses depolarized SU(2) rotation Bell probes proof

mode:
standard
````

### TOOL RESULT  2026-12-27T18:36:17

````
claim 5 exit 0
claim 1 exit 0
claim 3 exit 0
claim 2 exit 0
claim 4 exit 0
   [ok] spin projectors in R^3 x R^16 are exact, with ranks 2j+1, and diagonalize L.S
   [ok] Lemma 4, items 1 to 5: images of Z lie in the stated eigenspaces with the stated norms, exact and free of the data
   [ok] Lemma 4, scalars: eigenvalue table of M, p+w=3Q/10, and the five contributions add to g(mu), symbolic
   [ok] L.S has eigenvalues 1,-1,-2 on spin 1 and 2,-1,-3 on spin 2, exact annihilating polynomials
   [ok] 10 random exact instances (noise, prior, mu, with both ends mu=0 and mu=3A_s): constraints, S>=0, Tr Y=-g(mu)
   [ok] negative controls: Y raised by 1e-6, or the antisymmetric multiplier dropped on spin 0, makes S indefinite
CLAIM 3: PASS  dual point feasible for every mu in [0,3A_s], value (1/3)E|theta|^2 - g(mu)
   [ok] pi enclosed to 90 digits
   [ok] closed forms of the four radial moments agree with quadrature to 45 digits
   [ok] stationary point is interior: mu = 0.1747769506922043, 3A_s = 0.294982047885
   [ok] rational mu lies in (0, 3A_s)
   [ok] S>=0 at the exact data: all eigenvalues of M in Lemma 4 have certified signs (intervals), with the identities of claim 3
   [ok] certified: 0.104764107695067939126725015935 <= R_NH <= R_phys <= that + 1e-30, certified width 1.2e-71
   [ok] 0.10476410769506 < R_NH <= R_phys < 0.10476410769507
   [ok] estimate radii 0.2813781345 and 0.1205952214 are below pi/4
   [ok] slack S at the stated data rounded to 40 digits: S>=0 and Tr Y=-g(mu) exactly, least eigenvalue -2e-17 in floats (exact value 0)
   [ok] negative control: without the antisymmetric multiplier on spin 0 the least eigenvalue is -1.3e-03
   [ok] 25 outcomes in the qubit basis: risk 0.1047641076950677, completeness 7e-16, least eigenvalues -1e-16 (measurement), -4e-16 (moment block)
CLAIM 5: PASS  stated experiment: R_phys = R_NH, value enclosed
stated ball pi/4 lam 0.50 ratio-1 at the ends (3.766,-0.568) swap-even gain: cutting planes 0.0172419903, closed form 0.0172425216, difference 5.31e-07, worst constraint violation -5.5e-08, rounds 59
ball pi/2 lam 0.10 ratio-1 at the ends (1.860,-0.089) swap-even gain: cutting planes 0.0765388187, closed form 0.0765396215, difference 8.03e-07, worst constraint violation -7.2e-08, rounds 59
shell .25pi lam 0.50 ratio-1 at the ends (3.082,-0.471) swap-even gain: cutting planes 0.0363892532, closed form 0.0363893841, difference 1.31e-07, worst constraint violation -7.8e-08, rounds 59
shell .45pi lam 0.20 ratio-1 at the ends (9.940,0.376) swap-even gain: cutting planes 0.0426642960, closed form 0.0426646868, difference 3.91e-07, worst constraint violation -5.9e-08, rounds 59
shell .45pi lam 0.50 ratio-1 at the ends (6.012,0.232) swap-even gain: cutting planes 0.0146372041, closed form 0.0146373368, difference 1.33e-07, worst constraint violation -7.6e-08, rounds 59
ball .6pi lam 0.20 ratio-1 at the ends (27.731,3.757) swap-even gain: cutting planes 0.0026236821, closed form 0.0026239063, difference 2.24e-07, worst constraint violation -9.0e-08, rounds 59
10.5281/zenodo.25147688 Common leading Bayesian risks in parallel SU(2) estimation https://zenodo.org/doi/10.5281/zenodo.25147688 findable [('HasVersion', '10.5281/zenodo.25147689')]
b {'errors': [{'status': '404', 'title': "The resource you are looking for doesn't exist."}]}
10.5281/zenodo.25027550 Exact ordered Bayesian optimization for depolarized rotation https://zenodo.org/doi/10.5281/zenodo.25027550 findable [('HasVersion', '10.5281/zenodo.25027551')]
10.5281/zenodo.24909769 A strict weighted Bayesian Nagaoka–Hayashi gap for a regular https://zenodo.org/doi/10.5281/zenodo.24909769 findable [('HasVersion', '10.5281/zenodo.24909770')]
[('10.5281/zenodo.25147688', '2026-12-13'), ('10.5281/zenodo.25027550', '2026-12-10'), ('10.5281/zenodo.24909769', '2026-12-06')]
open 0 2026-12-03T19:41:09Z
10836 open 1 ['type:problem', 'needs-review']
2026-12-27 https://github.com/OpenRSI-Foundation/physics-commons/issues/10836
2026-12-23 https://git
[... 268 more characters cut ...]
````

### TOOL RESULT  2026-12-27T18:36:23

````
Web search results for query: "exact attainment Bayesian Nagaoka-Hayashi bound two uses depolarized SU(2) rotation Bell probes proof"

Links: [{"title":"Saturating the Bayesian Nagaoka-Hayashi bound within numerical precision for the depolarization SU(2) rotation channel","url":"https://arxiv.org/pdf/2607.15398"},{"title":"Bayesian Nagaoka-Hayashi Bound for Multiparameter Quantum-State Estimation Problem","url":"https://ar5iv.labs.arxiv.org/html/2302.14223"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.14223"},{"title":"Optimal noisy sequential multiparameter quantum sensing","url":"https://arxiv.org/pdf/2609.30398"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2302.14223"},{"title":"arxiv.org","url":"https://arxiv.org/html/2405.10525v2"},{"title":"Multiparameter Estimation with Two-Qubit Probes in Noisy Channels","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10453296/"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2302.14223v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.14223v1"},{"title":"Closing a single-copy gap to the Holevo bound with two-copy measurements","url":"https://arxiv.org/pdf/2609.36874"}]

The top result matches your query, but it does not show an exact proof. It reports numerical attainment.

- **Main hit (arXiv 2607.15398):** The paper is titled "Saturating the Bayesian Nagaoka-Hayashi bound within numerical precision for the depolarization SU(2) rotation channel." It compares two probes: a tensored Bell probe and an optimized probe. The achieved risk sits on the NH bound curve, and the authors say the small remaining deviation comes from discretization. They describe the achieved risk as an upper bound on the exact optimum, so the attainment is numerical, not exact. The paper also says the two achieved-risk curves meet as the depolarizing strength grows, past which the Bell probe is optimal.
- **Bayesian NH bound definition (arXiv 2302.14223, Suzuki):** This paper proposes the Bayesian Nagaoka-Hayashi bound and shows it can be computed as a semidefinite program. It also states that the new bound is tighter than the Bayesian quantum Cramér-Rao bounds.
- **Analytic NH expressions (arXiv 2609.30398):** This paper cites closed-form NH bounds for 1-, 2- and 3-parameter rotations under depolarizing noise, from a prior source it labels as Section III.A of reference [71]. Those expressions are the closest thing to an analytic benchmark I found, but I did not see a proof of attainment for the Bell-probe case in these results.

I did not find a document giving an exact, analytic proof that the Bayesian NH bound is attained with depolarized SU(2) rotations and Bell probes. The search would need a follow-up, such as the full text of 2607.15398 or the source cited as [71] in 2609.30398, to check whether an exact proof exists.


````

### TOOL CALL Bash  2026-12-27T18:36:42

````
command:
cd /WORK/PC-9010836/out; P=/TOOLS/read_paper.py
(timeout 60 python3 -I $P 2609.30398 | head -c 1900; echo; echo ==; timeout 60 python3 -I $P 2609.30398 --grep "Bayes" | cut -c1-300 | head -12) &
wait
python3 - <<'E'
import json
def ed(f,prs):
    t=open(f).read()
    for a,b in prs:
        assert t.count(a)==1,(f,t.count(a),a[:70]); t=t.replace(a,b)
    open(f,'w').write(t)
R=open('README.md').read()
i=R.index('- Claim 3: random exact'); j=R.index("`cd out`, then"); k=R.index('`src/lp_check.py` is'); l=R.index('## What is new')
R=R[:i]+'''- Claim 3: the content of Lemma 4 as exact identities that do not contain the data. They cover the spin projectors, the images of the dual blocks and their norms, and the scalar sum that gives $g(\\mu)$. In addition random exact rational instances with an exact test of $S\\succeq0$.
- Claim 4: random instances with 50 digits. The proof for all priors is Section 5 of `proof.md`.
- Claim 5: rigorous rational intervals for both costs. The signs that Lemma 4 needs for $S\\succeq0$ are certified by intervals at the exact data, which contain $\\pi$.

The dual slack $S$ is singular, so a floating-point eigenvalue cannot certify $S\\succeq0$. The certificate is the identities of claim 3 together with the signs of claim 5. As an illustration the program also builds the full $64\\times64$ matrix at the stated data rounded to 40 digits and tests it exactly.

## Reproduce

From the folder that contains `verify.py`, run '''+R[j+len("`cd out`, then "):k]+'''`src/lp_check.py` is a separate floating-point check by cutting planes. It compares only the swap-even part of the gain, where the gain is the prior risk minus the risk. In six cases the cutting-plane gain approaches the closed form from below, to within 1e-6, so the risk approaches the bound from above (`runs/lp_check.log`). For the stated experiment the swap-even gain is about 0.01724. The swap-odd part $4b_t^2/(A_o+A_e)\\approx0.00136$ is not in that log. The two ratios printed there have the sign of $F(0)$ and $F(3A_s)$ in the proof, not their values. `src/case_search.py` belongs to Remark 1 of the proof.

'''+R[l:]
open('README.md','w').write(R)
ed('proof.md',[
('In a numerical search over priors with at most three shells Case 1 never occurred. This is an observation, not a proof, and nothing above depends on it.','In a numerical search over priors with at most three shells Case 1 never occurred. The smallest value of $|y(0)|\\,Q(0)\\big/\\big(\\sqrt{10/3}\\,|b_2|\\big)$ found was about $1.5811$, close to $\\sqrt{5/2}$, and Case 1 needs a value of at most $1$. This is an observation, not a proof, and nothing above depends on it, because Section 5 proves (8) in Case 1 as well.'),
('4. Lemma 4 proves $S\\succeq0$ analytically. $S$ is singular, so a numerical eigenvalue only illustrates it.','4. $S$ is singular, so a numerical eigenvalue cannot certify $S\\succeq0$. The checker verifies items 1 to 5 of Lemma 4 as exact identities free of the data, and certifies the signs of the eigenvalues of $M$ at the exact data of the stated experiment with intervals.')])
ed('sources.md',[('- https://doi.org/10.5281/zenodo.25147688 (He, "Common leading Bayesian risks in parallel SU(2) estimation").','- https://doi.org/10.5281/zenodo.25147688 (He, "Common leading Bayesian risks in parallel SU(2) estimation"). This DOI stands for all versions. The DataCite registry lists one version, 10.5281/zenodo.25147689, with record page https://zenodo.org/records/25147689.')])
r=json.load(open('summary.json'))
r['checker_note']="verify.py checks the block structure, the normalization and the dual point through exact identities that hold for all data, and compares the two costs with 50 digits on random priors. For the stated experiment it certifies dual positivity and encloses both costs in rational interval arithmetic with width below 1e-60, and it includes negative controls."
r['sources']=[x.replace('He, DOI 10.5281/zenodo.25147688, abstract only','He, DOI 10.5281/zenodo.25147688 (all versions, record 25147689), abstract only') for x in r['sources']]
assert any('25147689' in x for x in r['sources']) and ';' not in json.dumps(r)
json.dump(r,open('summary.json','w'),indent=1)
open('log.md','a').write('''- 2026-12-27 18:35 UTC. A second report confirmed the result and listed six minor points. Checked the DOI of one source in the DataCite registry: 25147688 stands for all versions, 25147689 is its one version.
- 2026-12-27 18:36 UTC. The checker now verifies Lemma 4 through exact identities free of the data and certifies positivity of the dual slack at the exact data with intervals. Relabelled the output of the cutting-plane check and ran it again with the same numbers. Repeated the public searches. No proof for two uses was found.
''')
E
python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep "CLAIM\|BAD" check_output.txt; grep -n ";" *.md check_output.txt summary.json src/lp_check.py | grep -v "py:.*[=(]" | head -5; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|/lvm|user" . | head; sed -n '14,48p' README.md | cut -c1-200; rm -rf __pycache__; echo "18:38 second review minor points fixed" >> ../notes.md; date -u
````

### TOOL RESULT  2026-12-27T18:36:51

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

==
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
[1]+  Done                    ( timeout 60 python3 -I $P 2609.30398 | head -c 1900; echo; echo ==; timeout 60 python3 -I $P 2609.30398 --grep "Bayes" | cut -c1-300 | head -12 )
exit 0
CLAIM 1: PASS  structure of A and B_i for every isotropic prior and noise level
CLAIM 2: PASS  the covariant measurement has 25 outcomes and is normalized
CLAIM 3: PASS  dual point feasible for every mu in [0,3A_s], value (1/3)E|theta|^2 - g(mu)
CLAIM 4: PASS  R_phys = R_NH = (1/3)E|theta|^2 - min g for isotropic priors, all cases
CLAIM 5: PASS  stated experiment: R_phys = R_NH, value enclosed

All claims are proved in `proof.md`. The program supports them as follows.
- Claim 1: exact polynomial identities.
- Claim 2: exact arithmetic in $\mathbb Q(\sqrt5)$ for the moment identities and for every block of the sum of the 25 elements, which covers all parameter values. The assembled sum is also tested with
- Claim 3: the content of Lemma 4 as exact identities that do not contain the data. They cover the spin projectors, the images of the dual blocks and their norms, and the scalar sum that gives $g(\mu)
- Claim 4: random instances with 50 digits. The proof for all priors is Section 5 of `proof.md`.
- Claim 5: rigorous rational intervals for both costs. The signs that Lemma 4 needs for $S\succeq0$ are certified by intervals at the exact data, which contain $\pi$.

The dual slack $S$ is singular, so a floating-point eigenvalue cannot certify $S\succeq0$. The certificate is the identities of claim 3 together with the signs of claim 5. As an illustration the progr

## Reproduce

From the folder that contains `verify.py`, run `python3 -I verify.py`. It needs numpy, sympy and mpmath, takes well under a minute, prints
[... 1265 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:36:55

````
command:
sed -n '25,62p' /TOOLS/read_paper.py; find /WORK -maxdepth 5 -name "*2609.30398*" 2>/dev/null | head; python3 -c "
for m in ('fitz','pypdf','PyPDF2','pdfminer'):
    try: __import__(m);print(m)
    except Exception: pass"
````

### TOOL RESULT  2026-12-27T18:36:56

````
text = html.unescape(re.sub(r"<[^>]+>", " ", page))
    lines = [re.sub(r"[ \t\xa0]+", " ", l).strip() for l in text.splitlines()]
    out = []
    for l in lines:
        if l or (out and out[-1]):
            out.append(l)
    return "\n".join(out)


def fetch(aid):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, re.sub(r"[^0-9A-Za-z.]", "_", aid) + ".txt")
    if os.path.exists(path) and os.path.getsize(path) > 500:
        return path
    absp = get("https://arxiv.org/abs/" + aid)
    title = re.search(r'citation_title" content="([^"]*)"', absp)
    abstract = re.search(r'(?s)<blockquote class="abstract[^>]*>(.*?)</blockquote>', absp)
    head = "# %s\n\narXiv:%s (fetched %s)\n\n## Abstract\n\n%s\n" % (
        html.unescape(title.group(1)) if title else "?", aid, time.strftime("%Y-%m-%d", time.gmtime()),
        strip(abstract.group(1)).replace("Abstract:", "").strip() if abstract else "?")
    body, src = "", "none"
    page = get("https://arxiv.org/html/" + aid)
    if "ltx_document" in page or "ltx_page_main" in page:
        m = re.search(r'(?s)<article.*</article>', page)
        body, src = strip(m.group(0) if m else page), "arxiv html"
    else:
        pdf = path[:-4] + ".pdf"
        open(pdf, "wb").write(get("https://arxiv.org/pdf/" + aid, binary=True))
        r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        if r.returncode == 0 and len(r.stdout) > 2000:
            body, src = re.sub(r"\n{3,}", "\n\n", r.stdout.decode("utf-8", "replace")), "pdf text (formulas may be garbled)"
        os.remove(pdf)
    open(path, "w").write(head + "\nFull text source: %s\n\n" % src + body)
    return path


def main(a):
    if not a:
/PAPERS/2609.30398.pdf
````

### TOOL CALL Read  2026-12-27T18:36:57

````
file_path:
/PAPERS/2609.30398.pdf

pages:
1-6
````

### TOOL RESULT  2026-12-27T18:36:57

````
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
````

## ASSISTANT  2026-12-27T18:37:00

The PDF is cached, but there's no PDF reader on this machine. I'll pull the text out with a short script of my own, enough to see whether the paper covers the Bayesian bound at all.

### TOOL CALL Bash  2026-12-27T18:37:05

````
command:
cd /WORK/PC-9010836; cat > src/pdftxt.py <<'E'
import re,sys,zlib
d=open(sys.argv[1],'rb').read();out=[]
for m in re.finditer(rb'stream\r?\n(.*?)endstream',d,re.S):
    try: s=zlib.decompressobj().decompress(m.group(1))
    except Exception: continue
    if b'BT' not in s or (b'TJ' not in s and b'Tj' not in s): continue
    t=''
    for a in re.finditer(rb'\[((?:\\.|\((?:\\.|[^\\)])*\)|[^\]])*)\]\s*TJ|\(((?:\\.|[^\\)])*)\)\s*Tj|T[dDm*]\b',s):
        if a.group(1) is not None:
            for x in re.finditer(rb'\(((?:\\.|[^\\)])*)\)|(-?\d+\.?\d*)',a.group(1)):
                if x.group(1) is not None: t+=re.sub(rb'\\([0-7]{3})',lambda q:bytes([int(q[1],8)&255]),x.group(1)).decode('latin1')
                elif float(x.group(2))<-200: t+=' '
        elif a.group(2) is not None: t+=a.group(2).decode('latin1')
        else: t+=' '
    out.append(re.sub(r'\s+',' ',t))
T='\n'.join(out);print(len(out),'pages',len(T),'chars');print(T[:1800]);
for w in sys.argv[2:]:
    L=[m.start() for m in re.finditer(w,T,re.I)];print('==',w,len(L))
    for i in L[:7]: print('  ..',T[max(0,i-130):i+170].replace('\n',' '))
E
timeout 60 python3 -I src/pdftxt.py /PAPERS/2609.30398.pdf Bayes Nagaoka "Bell p" attain | cut -c1-1900
````

### TOOL RESULT  2026-12-27T18:37:05

````
83 pages 194881 chars
 41 which implies that º M  M º M     M . Thus, M  k  k is a POVM since each M  k is positive semide nite and Q k M  k   º M   Q k M k ´¹¹¹¹¹¹¹¸¹¹¹¹¹¹¶  M  º M   Q k G k    M I  M    I : (G8) Now consider the operator º M   P j º j SM j ytM j S   A T   A T a C T (recall that A T a C T  A T ). Then note that each G k satis es 0 B G k B I  M so that, for any Sve in the support of  M , we have 0 B G k Sve B Sve M Sve   0; (G9) which means that G k  M    M G k   0. Then this implies that º M  G k º M   0. Similarly since 0 B M k B M, the support of M k is contained in the support of M, so that we have M k  M    M M k . Since º M  º M    M , we have º M  M  k º M   º M  º M  M k º M  º M º M  G k º M   M k : (G10) Therefore, pkSM;     Tr º M   º M  M  k , where º M   º M  is a linear map of the form L  A T    LA T a C T  and M  k  k is a POVM over A T aC T . 2. Decomposing intermediate operations into isometries Now we will describe how one can obtain an initial state S e and a sequence of isometries V 1 ;:::;V T1 imple- menting the intermediate operations corresponding to the map º M  º M  . We describe this through an example of sequentially estimating the angle of T   2 copies of single-qubit Pauli-Z rotation channels as described in Section L1 in the main text. A general method of obtaining this decomposition for T   2 steps is described in Proposition 5. For T   2, an optimal estimator matrix is X  0;1 , given by X  0;1   1 4 SM 1 ytM 1 S 1 4 SM 2 ytM 2 S for SM 1 y   S0 4 eS1 4 e º 2 ; SM 2 y   S0 4 eS1 4 e º 2 ; (G11) and the optimal strategy can be described by positive semide nite operator M > LA 2 aA  1 aA 1 aA 0  is given by M   12 Q k 1 M k   SM 1 ytM 1 SSM 2 ytM 2 SS0111e`0111SS1000e`1
== Bayes 0
== Nagaoka 15
  ..    I 1cos2 2 ; if k   2;E   I 1cos2 2 ; if k   1;E   Z 1cos2 2 ; if k   2;E   Z 0 ; otherwise : (N22)  62 Appendix O: Nagaoka-Hayashi bound Section IIB reviews the NagaokaHayashi bound for a xed output-state model   , whereas Theorem 1 in Section III extends this bound to arbitrary se
  .. ; if k   1;E   Z 1cos2 2 ; if k   2;E   Z 0 ; otherwise : (N22)  62 Appendix O: Nagaoka-Hayashi bound Section IIB reviews the NagaokaHayashi bound for a xed output-state model   , whereas Theorem 1 in Section III extends this bound to arbitrary sequential strategies of a parameterized multi-t
  .. m Q i;j 1 Sie`jSaX i;j ; X i;j   X  i;j ; Tr ; X 0;j    0 ; @ @ i Tr ; X 0;j     i;j ¡ ; (O6) which is precisely the Nagaoka-Hayashi bound as proposed in [54].  8 for some positive semide nite operators M 1 ;:::;M K , then we can obtain an optimal strategy given by the es- timator ^  a
  .. and sequential probe M. For estimating parameters of a single copy of a chan- nel   , our SDP bound in Theorem 1 reduces to the Nagaoka-Hayashi bound (see Appendix O). For a regu- lar, locally identi able single-parameter state model, the NagaokaHayashi bound reduces to the SLD Cramér Rao bound 
  .. m 1 reduces to the Nagaoka-Hayashi bound (see Appendix O). For a regu- lar, locally identi able single-parameter state model, the NagaokaHayashi bound reduces to the SLD Cramér Rao bound and is locally attainable [39, 67]. For multi- time processes, quantum Fisher information is obtained by maximi
  .. missible strategies [55, 56, 68, 69]. The following proposition shows that the single- parameter specialization of our sequential Nagaoka Hayashi SDP reduces exactly to the reciprocal of this established quantity. Proposition 2 (Single-parameter attainability). Let m   1. Assume nite dimension, reg
  .. te over admis- sible probe combs [55, 56, 68, 69]. Proposition 2 shows that the single-parameter specialization of our sequential NagaokaHayashi SDP is exactly the reciprocal of this established sequential quantum Fisher information J seq . The examples in the next section and Appendix L explic- it
== Bell p 
[... 2768 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:37:12

````
command:
cd /WORK/PC-9010836/out; python3 - <<'E'
import json
s=open('sources.md').read();i=s.index('\nRead again on 2026-12-27')
s=s[:i]+'- https://arxiv.org/abs/2609.30398 (optimal noisy sequential multiparameter sensing). Lines found by word search in text extracted from the PDF. Nagaoka-Hayashi bounds for locally unbiased estimation, with attainability shown for one parameter. The word "Bayes" was not found. It does not treat the question here.\n'+s[i:]
open('sources.md','w').write(s)
r=json.load(open('summary.json'));r['sources'].append("arXiv 2609.30398, https://arxiv.org/abs/2609.30398, word search only, locally unbiased setting with one-parameter attainability, does not treat the Bayesian question")
json.dump(r,open('summary.json','w'),indent=1);print(r['setup field'],r['claim'],len(r['sources']),len(r['title']))
E
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Looked at one more paper from the search, arXiv 2609.30398. It is about locally unbiased estimation and does not touch the result. Final run of the checker passes." >> log.md
python3 -I verify.py > /tmp/pc9010836/full.txt 2>&1; echo "exit $?"; diff /tmp/pc9010836/full.txt check_output.txt && echo "same as saved output"; grep -c "PASS" check_output.txt; grep -n ";" *.md summary.json check_output.txt | head -3; rm -rf __pycache__; ls . src runs; tail -2 log.md | cut -c1-120
````

### TOOL RESULT  2026-12-27T18:37:18

````
[setup value] full solution 11 99
exit 0
same as saved output
5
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

runs:
case_search.log
lp_check.log

src:
case_search.py
lp_check.py
- 2026-12-27 18:36 UTC. The checker now verifies Lemma 4 through exact identities free of the data and certifies positiv
- 2026-12-27 18:37 UTC. Looked at one more paper from the search, arXiv 2609.30398. It is about locally unbiased estimat
````

## ASSISTANT  2026-12-27T18:37:23

All six points from the second review are dealt with, and the final checker run passes all five claims with exit 0. The theorem and the numbers are unchanged.

1. **DOI in `sources.md`:** both numbers were right. `…25147688` is the DOI for all versions and `…25147689` is its single version, so both are now cited.
2. **Numerical cross-check:** the README now says the log compares only the swap-even part of the gain. It also says the gain approaches from below, so the risk approaches from above. I relabelled the log columns and reran it, with the same numbers.
3. **Positivity of the dual point:** this no longer rests on the hand proof alone. The checker now verifies the steps of Lemma 4 as exact identities valid for any prior and noise level. It also certifies the needed signs with intervals at the exact data, which contain π.
4. **Case 1 (μ = 0):** Remark 1 now gives the smallest ratio found, about 1.5811, where this case would need at most 1. It is still labelled an observation, and the proof covers the case either way.
5. **Public searches:** I repeated them and found no proof for two pairs. One new paper came up, arXiv 2609.30398. A word search of its text shows it treats a different, non-Bayesian setting, and I recorded it.
6. **Run instructions:** the README no longer assumes a folder called `out`.

The problem is still a pending proposal without a permanent number, so the public search should be repeated just before posting.

Done.
