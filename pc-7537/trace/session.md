# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-7537. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-02T00:49:23 to 2027-01-02T02:02:34.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-02T00:49:23

[Instruction text removed. It starts the work on PC-7537 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-02T00:49:26

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-7537 | head -40
````

### TOOL RESULT  2027-01-02T00:49:27

````
Sat Jan  2 00:49:26 UTC 2027
.:
total 164
drwxrwxr-x    7 user user  4096 Jan  2 00:49 .
drwxrwxr-x 2196 user user 73728 Jan  2 00:49 ..
-rw-rw-r--    1 user user  7553 Jan  1 12:06 notes_statement.md
-rw-rw-r--    1 user user  5518 Jan  2 00:42 code_search.md
drwxrwxr-x    8 user user  4096 Jan  2 00:48 dl
drwxrwxr-x    2 user user  4096 Jan  1 11:59 input
drwxrwxr-x    2 user user  4096 Jan  1 12:06 out
-rw-rw-r--    1 user user  6716 Jan  1 12:06 notes_plan.md
-rw-rw-r--    1 user user  7048 Jan  2 00:49 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 12:05 probe
drwxrwxr-x    2 user user  4096 Jan  1 12:04 runs
-rw-rw-r--    1 user user     0 Jan  2 00:49 setup_record.json.lock

input:
total 24
drwxrwxr-x 2 user user 4096 Jan  1 11:59 .
drwxrwxr-x 7 user user 4096 Jan  2 00:49 ..
-rw-rw-r-- 1 user user    2 Jan  1 11:59 accepted_results.json
-rw-rw-r-- 1 user user 2252 Jan  1 11:59 problem.json
-rw-rw-r-- 1 user user  101 Jan  1 11:59 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 11:59 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 12:06 .
drwxrwxr-x 7 user user 4096 Jan  2 00:49 ..
-rw-rw-r-- 1 user user  778 Jan  2 00:49 log.md
-rw-rw-r-- 1 user user 1989 Jan  2 00:49 sources.md
   56  1041  6716 notes_plan.md
   50  1238  7553 notes_statement.md
   40  1080  7048 notes_literature.md
    0     1     2 input/accepted_results.json
   46   271  2252 input/problem.json
    3    16   101 input/related_index.md
    0     1     2 input/related_issues.json
  195  3648 23674 total
0 issue(s) name PC-7537
````

### TOOL CALL Bash  2027-01-02T00:49:27

````
command:
cd /WORK; head -c 9000 notes_plan.md; echo; echo ======; head -c 12000 notes_statement.md
````

### TOOL RESULT  2027-01-02T00:49:27

````
[setup line removed]

## Main target
Theorem to prove (answer "Yes, uniformly bounded, no arbitrary amplification"). For every Durgut-Kunduri soliton (all N, all q_I > 0 with alpha_0 = alpha_1), smooth finite-energy solutions of the full linearized bosonic system with reflecting conditions and fixed sources satisfy ||h(t)|| <= C ||h(0)|| for all t. The norm is a nondegenerate energy norm modulo gauge and stationary parameter variations. C depends only on the background.

## What counts as settled
A complete proof for the coupled metric, gauge and scalar perturbations, with the quotient stated exactly. A test-scalar result alone does not count. Neither does a mode-by-mode result without a uniform constant.

## Routes
### Route A (best): the supersymmetric energy bound for two opposite Killing spinors
1. d_T is strictly timelike everywhere (2111.06831 eq 63). KNOWN.
2. The supersymmetric field is V = d_T - 2g d_phi, and d_phi lies in the isometry algebra SU(2). Rotation by pi maps V to V' = d_T + 2g d_phi, which therefore also comes from a Killing spinor. So d_T = (V+V')/2. ROUTINE (norms checked symbolically).
3. The canonical energy of V is nonnegative on perturbations that obey the linearized constraints. Expand the Witten-Nester identity to second order. Same for V', so E_T = (E_V+E_V')/2 >= 0.
   - Bulk identity with vector multiplets: checked numerically for U(1)^3, see Probe. General C_IJK is ROUTINE but must be written out with the symmetric space condition.
   - Boundary term equals the charge combination, including the Delta=2 scalars at the Breitenlohner-Freedman bound. ROUTINE but delicate.
   - Link between second-order charges and the symplectic form E_T = Omega(h, L_T h) (Hollands-Wald style). KNOWN method.
   - The space is not spin. The spinors are spin^c, charged under Xbar_I A^I (quantization in eq 86). Needs care, no new idea.
4. Coercivity. E_T controls the nondegenerate H^1-type norm modulo gauge, up to a compact term. Principal symbol after removing gauge and constraints is N(|pi|^2+|xi|^2|h|^2/4) + (beta.xi) pi h, positive because N > |beta| for timelike d_T. Near infinity compare with pure AdS. OPEN in detail, plan clear. This is the hardest analytic step.
5. Kernel of E_T. E_T(h)=0 forces preserved linearized supersymmetry for all Killing spinors, so h is invariant under every V_n, hence under d_T and SU(2), modulo gauge. The kernel is finite-dimensional (ODE problem). Expected: only the two broken SU(2)_R rotations on the fixed-flux space. OPEN in detail, finite ODE check.
6. Fluxes. Charges Q_I are fixed by fluxes (Gauss law, no interior boundary), so all N parameter variations change the fluxes, which are conserved. On zero flux variation, steps 3 to 5 give the bound. For each flux direction a Riesz argument on E_T gives a stationary representative, including the one non-supersymmetric direction. Then every h is stationary plus fixed-flux. ROUTINE given 4 and 5.
7. Conservation of E_T plus 4, 5, 6 gives the uniform bound. ROUTINE. Well-posedness with reflecting conditions: KNOWN type of result, needs a citation that covers Delta=2 scalars, or an argument by the self-adjoint generator.

### Route B: harmonic decomposition under SU(2)xU(1)
Reduce to ODE systems, show a positive quadratic form in each sector, with a uniform constant. Uniformity in the harmonic label is OPEN and there are up to dozens of coupled functions. Use only as a cross-check.

### Route C: amplification in the style of Keir
Needs quasimodes with vanishing conserved energy. Blocked, since E_T is positive on high-frequency waves near the ergosurface. His Theorem 10.1 assumes asymptotically flat or Kaluza-Klein ends, so it does not apply. The only possible growth is linear growth from a degenerate kernel, excluded by steps 5 and 6.

## Probe
- `probe/nester.py`, `runs/nester.log`. Random data obeying Hamiltonian, momentum, Gauss and Bianchi constraints, U(1)^3 theory. The bulk operator equ
[... 10276 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T00:49:27

````
command:
cd /WORK; head -c 9000 notes_literature.md; echo; echo =====; head -c 6000 input/problem.json
````

### TOOL RESULT  2027-01-02T00:49:27

````
[setup line removed]
Closest earlier result: arXiv:2508.19108, Theorems 5.3 and 5.4 and the remarks after Corollary 5.2.1 (spinorial BPS inequalities, minimal gauged supergravity, exact F only, no vector multiplets, no second variation, no stability statement)

## By source type
- Papers: about 20 web searches on the question, the abstract statement and the method. No paper bounds or amplifies coupled perturbations of these solitons. Known results are for scalar waves or are heuristic.
- Citing papers: lists run for 2111.06831 (2), 2307.02466 (6), 1810.03026 (13), 2508.19108 (2), 1607.06828 (74), 1609.01733 (26), 0909.3289 (27). Titles were filtered by keyword and the relevant ones opened. None treats the target. One title was not found on the web: "A tale of spinors and positive energy theorems" (2026-04, cites 2307.02466, no arXiv number shown). NOT opened. From the title it is possibly the thesis behind 2508.19108 (a guess). Look again before release.
- Public issues: none names PC-7537. Issues naming 2111.06831 are #13592, #13181, #6333, and those naming 2508.19108 are #12901, #8890. Judged by title only (black rings, orthotoric ends, black lenses, another problem), bodies not opened.
- Theses: two thesis searches (50 hits each, first 24 titles of each read) and two web searches. Eperon (Cambridge 2019, "Wave Equations on Curved Spacetimes") downloaded, contents and keyword hits read: microstate geometries with scalar waves, no coupled supergravity result seen. Durgut (Memorial, "Gravitational Solitons in Anti-de Sitter Spacetimes") FAILED: the repository blocks automated clients (bot check, then 403) and the archived copy is truncated. The search summary calls it manuscript-style, with a chapter titled like 2212.12685. That paper, 2111.06831 and 2307.02466 were checked instead. A person could open the thesis in a browser: https://memorial.scholaris.ca/items/[id]
- GitHub: the code search file was read for its first and last groups. The hits on "multicharge solitons" and on 1810.03026 (PC-11983, PC-5378, PC-7554 files) were downloaded and searched by keyword: other questions. The file trees of three solution repositories have no PC-7537 path. Repository search on three phrases gave 0. The other hits were judged by name.
- Zenodo and personal pages: Zenodo API, "evanescent ergosurface" 0, "canonical energy" with supergravity 0, "gauged supergravity" with soliton 0, soliton with supergravity and stability 10 (none relevant by title). Four web searches with Zenodo, github.io or preprint found no such page. The web tool indexes these sites poorly, so this is weak evidence.

## Main target
Abstract statement: a stationary horizonless solution with reflecting boundary has two causal Killing fields, each the square of a Killing spinor, whose average is strictly timelike. Then the conserved quadratic energy of the full linearized system is nonnegative, is coercive modulo gauge and stationary solutions, and gives a uniform bound.

Searched: canonical energy with Killing spinor, second variation of the Witten-Nester energy, supersymmetry implies linear stability, stability with Killing spinors (Riemannian analogue), positive energy with vector multiplets, coercive energy and boundedness in AdS, spin^c with BPS bound violation, plus soliton-specific wordings.

Found (line numbers refer to /PAPERS/):
- 2111.06831, lines 456 and 643 on: d_T strictly timelike, V null on y=x. The posing source suggests instability and proves nothing on perturbations. Boundedness of a massless test scalar follows at once from timelike d_T, so it is NOT new and must not be sold as a result.
- 2307.02466, line 899: linearized gravitational perturbations of a related family are called a "related challenging problem". It points to a harmonic decomposition for SU(2)xU(1).
- 1607.06828, section 2.5: nonnegative energy from V alone does not control the field on the ergosurface, but a Killing field timelike everywhere does give a norm for scalar waves. This is the scalar version of 
[... 5272 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T00:57:21

````
command:
cd /WORK; cat > notes.md <<'E'
# notes (session start 00:49 UTC 2 Jan 2027)
PLAN (decided 01:00): X = closure of C_c^inf data in N-weighted norm (h in H^1_N, p,e,pi in L2_N, b=da in L2_N, phi twisted H^1).
1 off-shell Nester identity, second variation for C_c data, NO boundary terms, extend by density. spin^c: zero flux => bundle fixed.
  D-slash adjoint = gamma0 conj => D-slash: H^1->L^2 iso.
2 E_T=(E_V+E_V')/2 >=0. Polarised off-shell identity: kernel k => L_V k = -gauge(deltaV), deltaV = spinor bilinears.
3 Gauge div h=0, tr K'=0. Garding: E_T >= c|u|_X^2 - C|low|_{L2(B_R)}. Infinity: TT form 1/4 int N(|Dh|^2-2|h|^2), Hardy const 4>2.
4 Constraint map surjective (KID estimate), Omega nondegenerate mod gauge.
5 Kernel: bilinears f_n=f0+n.f, g(V0,V0)=-f0^2-c, g(V0,Vi)=-f0 fi, g(Vi,Vj)=-fi fj+c dij; i_V F^I=-d(f X^I). Uniaxial => only SU(2)_R rotation.
  bg: f0=y P^-1/3, u=P^-1/3, c=P^(1/3)/alpha0, A^I = P^-1/3 X^I(sigma3/2g -+ y dT).
6 flux directions: invariant representative, Riesz. Stone gives the evolution.
E
python3 -I -c "import sympy,mpmath,numpy,scipy;print(sympy.__version__,numpy.__version__)"; sed -n 1,200p probe/nester.py | head -150; cat out/log.md | head -20; ls /PAPERS | grep -E "2111.06831|2508.19108|0105046"
````

### TOOL RESULT  2027-01-02T00:57:21

````
1.14.0 2.3.4
# Pointwise test of the Witten-Nester identity for U(1)^3 gauged sugra on a spatial slice, random jets obeying the constraints.
import numpy as np, itertools
from scipy.optimize import least_squares
rng=np.random.default_rng(1); s0=np.eye(2); sx=np.array([[0,1],[1,0]]); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1])
G=[np.kron(sx,s0),np.kron(sy,sx),np.kron(sy,sy),np.kron(sy,sz)]           # hermitian spatial gammas
g5=G[0]@G[1]@G[2]@G[3]; I4=np.eye(4)
eps=np.zeros((4,)*4)
for p in itertools.permutations(range(4)): eps[p]=round(np.linalg.det(np.eye(4)[list(p)]))
def setup(s5):
    g0=1j*s5*g5                                                            # g0^2=-1
    assert np.allclose(g0@g0,-I4) and all(np.allclose(g0@x+x@g0,0) for x in G)
    return [g0]+G
def asym(gs): 
    n=len(gs); out=0
    for p in itertools.permutations(range(n)):
        t=I4*round(np.linalg.det(np.eye(n)[list(p)]))
        for k in p: t=t@gs[k]
        out=out+t
    return out/np.math.factorial(n) if hasattr(np,'math') else out/[1,1,2,6][n]
g=0.7
def sample(s5,sE,sCS,sP,sM):
    gam=setup(s5); up=[-gam[0]]+gam[1:]                                     # gam[a]=gamma^a ; lower index
    g2=[[asym([gam[i+1],gam[j+1]]) for j in range(4)] for i in range(4)]
    ph=rng.normal(size=3)*.4; ph-=ph.mean(); X=np.exp(ph)
    dph=rng.normal(size=(3,4)); dph-=dph.mean(0); pi=rng.normal(size=3); pi-=pi.mean()
    E=rng.normal(size=(3,4)); B=rng.normal(size=(3,4,4)); B-=B.transpose(0,2,1)
    K=rng.normal(size=(4,4)); K+=K.T
    A=rng.normal(size=(3,4)); dA=rng.normal(size=(3,4,4))
    dA=(dA+dA.transpose(0,2,1))/2+B/2                                       # dA[i,j]=d_i A_j, B_ij=d_iA_j-d_jA_i
    dB=rng.normal(size=(3,4,4,4)); dB-=dB.transpose(0,1,3,2); dB-=(dB+dB.transpose(0,2,3,1)+dB.transpose(0,3,1,2))/3
    dX=dph*X[:,None]
    # Gauss: d_i(X^-2 E_i)= sCS * (1/4) eps B_j B_k /... with F_jF_k normalisation: d(X^-2*F)= F_j^F_k
    dE=rng.normal(size=(3,4,4))
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3; rhs=sCS*np.einsum('ijkl,ij,kl',eps,B[b],B[c])/4
        cur=np.trace(dE[a])-2*dph[a]@E[a]; dE[a]+=np.eye(4)*(rhs*X[a]**2-cur)/4
    P=.5*sP*(pi@dph)+.5*sM*np.einsum('a,aij,aj->i',X**-2,B,E)                # d_jK_ij-d_iK
    dK=rng.normal(size=(4,4,4)); dK+=dK.transpose(0,2,1)                    # dK[i,j,k]=d_iK_jk
    cur=np.einsum('jij->i',dK)-np.einsum('ijj->i',dK); w=(P-cur)/3*(-1)      # add w_i delta_jk: change = w_i-4w_i
    dK+=np.einsum('i,jk->ijk',w,np.eye(4))
    R=np.sum(K*K)-np.trace(K)**2+.5*(pi@pi+np.sum(dph**2))-4*g*g*np.sum(1/X)+.5*np.sum(X**-2*(np.sum(E*E,1)+.5*np.sum(B*B,(1,2))))
    def FA(i,e,b):  # slash part: F_ab(gamma_i^ab-4 delta_i^a gamma^b), F_{i0}=sE*e_i, gamma^0 upper
        t=0
        for a in range(4):
            if a!=i: t=t+2*sE*e[a]*asym([gam[i+1],gam[a+1],gam[0]])
            t=t-4*b[i,a]*gam[a+1]
            for c in range(4):
                if len({i,a,c})==3: t=t+b[a,c]*asym([gam[i+1],gam[a+1],gam[c+1]])
        return t-4*sE*e[i]*gam[0]
    f=1j/24
    M=[.5*sum(K[i,k]*gam[k+1] for k in range(4))@gam[0]-.5j*g*A[:,i].sum()*I4+g/6*X.sum()*gam[i+1]
       +f*sum(FA(i,E[a],B[a])/X[a] for a in range(3)) for i in range(4)]
    def dM(i,j): return .5*sum(dK[i,j,k]*gam[k+1] for k in range(4))@gam[0]-.5j*g*dA[:,i,j].sum()*I4+g/6*dX[:,i].sum()*gam[j+1]\
       +f*sum((FA(j,dE[a,i],dB[a,i])-dph[a,i]*FA(j,E[a],B[a]))/X[a] for a in range(3))
    c1=max(np.abs(sum(M[i].conj().T@g2[i][j]+g2[i][j]@M[i] for i in range(4))).max() for j in range(4))
    C=-R/4*I4+sum(g2[i][j]@(M[i]@M[j]+dM(i,j)) for i in range(4) for j in range(4))
    pr=np.eye(3)-1/3
    S=[sum(dph[a,i]*gam[i+1] for i in range(4)) for a in range(3)]; T=[pi[a]*gam[0] for a in range(3)]
    Fs=[(2*sE*sum(E[a,i]*gam[i+1] for i in range(4))@gam[0]+sum(B[a,i,j]*gam[i+1]@gam[j+1] for i in range(4) for j in range(4)))*1j/X[a] for a in range(3)]
    Fp=[sum(pr[a,b]*Fs[b] for b in range(3)) for a in range(3)]; Xp=pr@X
    return c1,C,S,T,Fp,Xp
best=None
for sg in
[... 1628 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T00:57:21

````
command:
cd /WORK; f=/PAPERS/2111.06831.txt; grep -n "alpha_0 = \|regular\|spin\|(7[0-9])\|(6[0-9])" $f | cut -c1-170 | head -60
````

### TOOL RESULT  2027-01-02T00:57:21

````
33:The majority of these known solutions are asymptotically flat and supersymmetric (i.e., they are supergravity solutions admitting one or more Killing spinors [ 7 ] ). 
37:The above constructions focused mainly on black hole solutions, but the local metrics of [ 17 ] produced as a byproduct the first examples of $\tfrac{1}{2}-$ BPS asymp
41:A global analysis of the local metrics reveals a family of everywhere regular solutions parameterized by $N$ positive moduli subject to one constraint. We also demonst
111:Given a Killing spinor, one can show that there is a Killing vector field $V$, which is non-spacelike. So we assume we are in a region where $V^{2}=f^{2}<0$ so that $
167:All these conditions are necessary and turn out to be sufficient to guarantee and the existence of a supercovariantly constant spinor. All the field equations are sat
427:(60)
436:(61)
446:(62)
454:(63)
458:The functions $W(r),H(r),B(r)>0$ from the requirement $\alpha_{i}>0$, $i=0,1,2$. From ( 37 ) it is sufficient to assume $\mathfrak{q}_{I}>0$ and $C_{IJK}\geq 0$ with 
462:(64)
470:(65)
476:(66)
482:(67)
488:(68)
494:(69)
500:(70)
506:(71)
512:(72)
518:(73)
524:(74)
530:(75)
536:(76)
546:(77)
548:The parameters $\mathfrak{q}_{i}$ are subject to the regularity condition is simply $\mathfrak{q}_{1}\mathfrak{q}_{2}\mathfrak{q}_{3}=\mathfrak{q}_{1}\mathfrak{q}_{2}
552:(78)
558:(79)
602:From this and the regularity condition it follows that
608:which is the Dirac quantisation condition appropriate for a manifold with a spin C structure.
610:Above, we mentioned that the $U(1)^{3}$ solutions could be locally uplifted to Type IIB supergravity along a Sasaki-Einstein five-manifold $Y_{5}$. However, in the ca
633:which from ( 85 ) implies $k_{i}=p/q_{i}>0$. However the regularity constraint ( 86 ) imposes the condition
643:We conclude with a discussion on the classical stability of these solutions. As observed above, there is a strictly timelike Killing vector field $\partial_{T}$, whic
````

### TOOL CALL Bash  2027-01-02T00:57:27

````
command:
cd /WORK; f=/PAPERS/2111.06831.txt; sed -n 36,110p $f | grep -v '^$' | cut -c1-420; echo ------; sed -n 385,470p $f | grep -v '^$' | cut -c1-500
````

### TOOL RESULT  2027-01-02T00:57:27

````
The above constructions focused mainly on black hole solutions, but the local metrics of [ 17 ] produced as a byproduct the first examples of $\tfrac{1}{2}-$ BPS asymptotically globally AdS 5 gravitational solitons. All the known BPS black holes and solitons have a base space which is a particular member of a class of orthotoric Kähler spaces parameterized by two arbitrary functions of a single variable. A systemati
The purpose of the present work is to construct generalizations of these BPS solitons to the case of gauged supergravity coupled to an arbitrary number of Abelian vector multiplets (referred to as ‘$U(1)^{N}$ supergravity’). These new solutions reduce in the case of equal electric charges to the solutions of the minimal theory found by [ 17 ] . In the special case of $U(1)^{3}$ supergravity, our solutions reduce 
A global analysis of the local metrics reveals a family of everywhere regular solutions parameterized by $N$ positive moduli subject to one constraint. We also demonstrate that they must possess an evanescent ergosurface instability, which to our knowledge is the first such example of this type in the asymptotically AdS setting. This is an instability of stationary solutions associated with the stable trapping of nul
Our work is organized as follows. In Section 2, we review the construction of supersymmetric solutions of $U(1)^{N}$ gauged supergravity and derive our local solutions. We then perform a global analysis of these solutions and compute their conserved charges. We also give a self-contained description of the three-charge BPS soliton solutions of $U(1)^{3}-$supergravity and describe their lifting to ten dimensions. Fina
## 2 Supersymmetric AdS 5 solitons
### 2.1 Supersymmetric solutions to gauged supergravity
The bosonic sector of the theory consists of the metric, $N$ gauge fields $A^{I}$, and $N-1$ real scalar fields, which are represented by $N$ real scalar fields $X^{I}$ subject to the constraint [ 11 , 12 ]
$\frac{1}{6}C_{IJK}X^{I}X^{J}X^{K}=1.$
(1)
The $C_{IJK}$ are constants and as a tensor it is totally symmetric, i.e. $C_{IJK}=C_{(IJK)}$ with $I=1\ldots N$. A particular combination that often comes up is
$X_{I}=\frac{1}{6}C_{IJK}X^{J}X^{K}$
(2)
The theory is governed by the action [ 12 ]
$\displaystyle S=\frac{1}{16\pi G}\int\left(R\star_{5}1-Q_{IJ}F^{I}\wedge\star_{5}F^{J}-Q_{IJ}\text{d}X^{I}\wedge\star_{5}\text{d}X^{J}-\frac{1}{6}C_{IJK}F^{I}\wedge F^{J}\wedge A^{K}+2g^{2}V\star_{5}1\right)$
(3)
with $F^{I}:=\text{d}A^{I}$ where $A^{I}$ are local $U(1)$ gauge fields. The matrix $Q_{IJ}$ is given by
$Q_{IJ}=\frac{9}{2}X_{I}X_{J}-\frac{1}{2}C_{IJK}X^{K}.$
(4)
The $C_{IJK}$ are assumed to satisfy the following symmetric space condition
$C_{IJK}C_{J^{\prime}(LM}C_{PQ)K^{\prime}}\delta^{JJ^{\prime}}\delta^{KK^{\prime}}=\frac{4}{3}\delta_{I(L}C_{MPQ)}.$
(5)
This condition ensures that $Q_{IJ}$ has an inverse
$Q^{IJ}=2X^{I}X^{J}-6C^{IJK}X_{K},$
(6)
with the identification $C^{IJK}:=C_{IJK}$. This also allows us to invert for $X^{I}$ in terms of the $X_{J}$:
$X^{I}=\frac{9}{2}C^{IJK}X_{J}X_{K},$
(7)
which then implies
$C^{IJK}X_{I}X_{J}X_{K}=\frac{2}{9}.$
(8)
Finally the potential
$V=27C^{IJK}\bar{X}_{I}\bar{X}_{J}X_{K},$
(9)
where the $\bar{X}_{I}$ are a set of constants. As shown in [ 11 ] , the vacuum AdS 5 background with radius $\ell=1/g$ corresponds to $A^{I}\equiv 0$ and constant scalars $X^{I}=\bar{X}^{I}$, and
$\bar{X}^{I}\equiv\frac{9}{2}C^{IJK}\bar{X}_{J}\bar{X}_{K}.$
(10)
The special $U(1)^{3}$ supergravity case corresponds to $N=3$, $C_{IJK}=1$ if $(IJK)$ is a permutation of $(123)$ and $C_{IJK}=0$ otherwise and $\bar{X}^{I}=1$, or equivalently $\bar{X}_{I}=1/3$. The symmetric space condition ( 5 ) holds automatically.
------
(54)
$\displaystyle\cdot\left[\text{d}y\wedge(\text{d}\Phi+x\text{d}\Psi)-\text{d}x\wedge(\text{d}\Phi+y\text{d}\Psi)\right].$
We have once again verified that ( 53 ) is satisfied. It only remains to verify that the Maxwell equation ( 22 ) holds without any f
[... 4858 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T00:57:28

````
command:
cd /WORK; f=/PAPERS/2111.06831.txt; sed -n 520,540p $f | grep -v '^$'| cut -c1-400;  sed -n 643,650p $f | cut -c1-2500; for i in math/0105046; do python3 -I ../..//TOOLS/read_paper.py $i | head -60 | cut -c1-200; done
````

### TOOL RESULT  2027-01-02T00:57:31

````
Note that the mass ( 69 ) of these supersymmetric solutions satisfies the BPS relation
$E=|\bar{X}^{I}Q_{I}|=\frac{\pi\alpha_{2}}{4g^{2}\alpha_{0}}.$
(74)
The angular momentum associated to the Killing vector field $\eta=2\partial_{\psi}$, which has $2\pi-$periodic closed orbits, is computed from the Komar integral
$J=\frac{1}{16\pi}\int_{S^{3}_{\infty}}\star\text{d}\eta=\frac{\pi}{2\alpha_{0}g^{3}}.$
(75)
where we have used the expansion
$\star\text{d}\eta|_{S^{3}_{\infty}}=\left(\frac{1}{2\alpha_{0}g^{3}}+O(r^{-1})\right)\sin\theta\text{d}\theta\wedge\text{d}\psi\wedge\text{d}\phi.$
(76)
This corresponds to equal angular momenta in two orthogonal planes of rotation at spatial infinity. Note that the angular momentum associated to the Killing vector field $\partial_{\phi}$ vanishes.
### 2.4 The $U(1)^{3}$ supergravity theory
We conclude with a discussion on the classical stability of these solutions. As observed above, there is a strictly timelike Killing vector field $\partial_{T}$, which is static in the asymptotically globally AdS 5 region. This differs from the supersymmetric Killing vector field $V=\partial_{t}$ associated to the bilinear of a Killing spinor field $\epsilon$ via $V^{a}\sim\bar{\epsilon}\gamma^{a}\epsilon$. The Killing vector field $V$ is everywhere causal:

$|V|^{2}=\left(\frac{\partial}{\partial t}\right)^{2}=-f^{2}=-\frac{(y-x)^{2}}{P(y)^{2/3}}\leq 0.$

(90)

and $|V|^{2}$ vanishes if and only if $y=x$. This relation defines a smooth timelike hypersurface $\mathcal{S}$ along which $V$ is null. Hence $\mathcal{S}$ may be identified as an evanescent ergosurface [ 24 , 23 , 25 ] . The geometry of $\mathcal{S}$ is simplest to see in the $(T,r,\theta,\phi,\psi)$ coordinate chart, as $\partial_{T}$ remains timelike. The induced metric on the timelike hypersurface $\mathcal{S}$ is

cache file: /PAPERS/math_0105046.txt (6887 lines)
# Fredholm Operators and Einstein Metrics on Conformally Compact Manifolds

arXiv:math/0105046 (fetched 2027-01-02)

## Abstract

The main purpose of this monograph is to give an elementary and self-contained account of the existence of asymptotically hyperbolic Einstein metrics with prescribed conformal infinities sufficiently 

Full text source: arxiv html

section headings:
   11: # Fredholm Operators and Einstein Metrics
   29: ###### Abstract.
   42: ###### Key words and phrases:
   46: ###### 2000 Mathematics Subject Classification
   49: ## Chapter 1 Introduction
  151: ###### Theorem A .
  394: ###### Proposition B .
  420: ###### Theorem C .
  480: ###### Proposition D .
  503: ###### Proposition E .
  524: ###### Proposition F .
  562: ###### Proposition G .
  753: ## Chapter 2 Möbius Coordinates
  912: ###### Lemma 2.1 .
  934: ###### Proof.
  977: ###### Lemma 2.2 .
  989: ###### Proof.
 1021: ## Chapter 3 Function Spaces
 1084: ###### Lemma 3.1 .
 1124: ###### Proof.
 1214: ###### Lemma 3.2 .
 1242: ###### Proof.
 1313: ###### Lemma 3.3 .
 1317: ###### Proof.
 1339: ###### Lemma 3.4 .
 1362: ###### Proof.
 1421: ###### Lemma 3.5 .
 1439: ###### Proof.
 1483: ###### Lemma 3.6 .
 1558: ###### Lemma 3.7 .
 1574: ###### Proof.
 1829: ###### Lemma 3.8 .
 1838: ###### Proof.
 1851: ###### Lemma 3.9 .
 1857: ###### Proof.
 1888: ## Chapter 4 Elliptic Operators
 1949: ###### Lemma 4.1 .
 1960: ###### Proof.
 2047: ###### Lemma 4.2 .
 2056: ###### Proof.
 2209: ###### Lemma 4.3 .
 2220: ###### Proof.
 2324: ###### Proposition 4.4 .
 2336: ###### Proof.
 2408: ###### Corollary 4.5 .
 2414: ###### Proof.
 2440: ###### Lemma 4.6 .
 2459: ###### Proof.
````

### TOOL CALL Bash  2027-01-02T00:57:38

````
command:
cd /WORK; f=/PAPERS/math_0105046.txt; sed -n 340,600p $f | grep -v '^$' | cut -c1-330 | head -120
````

### TOOL RESULT  2027-01-02T00:57:38

````
Now consider a
formally self-adjoint operator acting on sections of a
tensor
bundle $E$ of
type $\binom{r_{1}}{r_{2}}$ (i.e., covariant rank $r_{1}$ and contravariant
rank $r_{2}$). In this case,
the difference $r=r_{1}-r_{2}$, which we call the weight
of $E$, is of central importance, and
the exponent $n/2-r$ plays a special role.
If $\overline{u}$ is a section of $E$
that is continuous up to the boundary, then
$\rho^{n/2-r}\overline{u}$
is just on the borderline of being in $L^{2}$ (see Lemma
3.2 ( c )).
If $P$ is formally self-adjoint,
the set of characteristic
exponents turns out to be
symmetric about the line $\operatorname{Re}s=n/2-r$
(Corollary 4.5 ).
Therefore, we define the
indicial radius of $P$ to be the smallest real
number $R\geq 0$ such that $P$ has a characteristic
exponent whose real part is equal to $n/2-r+R$.
A little experimentation leads one to expect that $Pu=f$
should be well-posed roughly
when $u$ and $f$ behave like $\rho^{s}\overline{u}$, where $\overline{u}$ is continuous up to the boundary and
$n/2-r-R<s<n/2-r+R$, because for lower values of $s$
one expects $P$ to have an infinite-dimensional kernel, and
for higher values one expects an infinite-dimensional cokernel.
(This will be made precise in Chapter 6 .)
Therefore, a fundamental necessary condition for all
of our Fredholm results will be that $P$ has positive
indicial radius.
To control the order of vanishing or singularity of $u$ and $f$
at the boundary, we work in weighted Sobolev and Hölder spaces, with
weights given by powers of the defining function $\rho$. Precise
definitions are given in Chapter 3 , but the spaces we work
in can be roughly defined as follows: The weighted Sobolev space
$H^{k,p}_{\delta}$ is just the space of tensor fields of the form $\rho^{\delta}u$
for $u$ in the usual intrinsic Sobolev space $H^{k,p}$ (tensor fields
with $k$ covariant derivatives in $L^{p}$ with respect to $g$); and the
weighted Hölder space $C^{k,\alpha}_{\delta}$ consists of tensor fields of
the form $\rho^{\delta}u$ for $u$ in the usual Hölder space $C^{k,\alpha}$.
In each case, the Sobolev and Hölder norms are defined with respect to
a fixed conformally compact metric on $M$.
An elementary criterion for operators to be Fredholm
on $L^{2}$ is given in the following proposition. Terms
used in the statements of these results
will be defined in Chapters 3
and 4 .
###### Proposition B .
Let $(M,g)$ be a connected
asymptotically hyperbolic $(n+1)$-manifold of
class $C^{l,\beta}$, with $n\geq 1$, $l\geq 2$,
and $0\leq\beta<1$, and
let $E\rightarrow M$ be a
geometric tensor bundle over $M$. Suppose
$P\colon C^{\infty}(M;E)\rightarrow C^{\infty}(M;E)$ is an
elliptic, formally self-adjoint, geometric partial differential
operator of order $m$, $0<m\leq l$.
As an unbounded operator,
$P\colon L^{2}(M;E)\rightarrow L^{2}(M;E)$ is Fredholm if and only if
there exist a compact set $K\subset M$ and a
positive constant $C$ such that
$u\in C^{\infty}_{c}(M\smallsetminus K;E)$ $\|u\|_{L^{2}}\leq C\|Pu\|_{L^{2}}\text{ for all $ $.}$
(1.4)
The main analytic result we need for Theorem A
is the following sharp Fredholm theorem in
weighted Sobolev and Hölder spaces for geometric elliptic
operators. (See below for references to
other proofs of these and similar results using different approaches.)
###### Theorem C .
Let $(M,g)$ be a connected
asymptotically hyperbolic $(n+1)$-manifold of
class $C^{l,\beta}$, with $n\geq 1$, $l\geq 2$,
and $0\leq\beta<1$, and
let $E\rightarrow M$ be a
geometric tensor bundle over $M$. Suppose
$P\colon C^{\infty}(M;E)\rightarrow C^{\infty}(M;E)$ is an
elliptic, formally self-adjoint, geometric partial differential
operator of order $m$, $0<m\leq l$, and
assume $P$ satisfies
( 1.4 ).
(a)
The indicial radius $R$ of $P$ is positive.
(b)
If $1<p<\infty$ and $m\leq k\leq l$ , the natural extension
$P\colon H^{k,p}_{\delta}(M;E)\rightarrow H^{k-m,p}_{\delta}(M;E)$
is Fredholm if and only if $|\delta+n/p-n/2|<R$ .
In that case, its index is zero, a
[... 1253 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T00:59:48

````
command:
cd /WORK; cat >> notes.md <<'E'
Conventions general C: D_i=nabla_i+1/2 K_ik g^k g^0 - i(3g/2)Xbar_I A^I_i+(g/2)W g_i+(i/8)FF_ab(g_i^ab-4 d_i^a g^b), FF=X_I F^I, W=Xbar_I X^I.
Lam^I=1/2 g^i d_i X^I -1/2 pi^I g^0 -(i/4)F_perp^I_ab g^ab -(3/2)g Xbar_perp^I, norm with Q_IJ. Q(F,F)=3/2 FF^2+Q(Fp,Fp). Pot=6W^2-(9/2)|Xbar_perp|^2.
Identity is bilinear in perp vectors so N=2 (1-dim perp) suffices. Quadratic poly => check on integer points e_i, e_i+e_j exactly.
Weights lemma: self-contained (conjugation with N^{1/2}, Korn 1/2|L xi g|^2 = |D xi|^2+(div)^2-Ric), no need of Lee's theorem.
E
mkdir -p work; cat > work/nest.py <<'E'
import numpy as np, itertools, sys
s0=np.eye(2,dtype=complex); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
G=[np.kron(sx,s0),np.kron(sy,sx),np.kron(sy,sy),np.kron(sy,sz)]
g5=G[0]@G[1]@G[2]@G[3]; I4=np.eye(4,dtype=complex)
g0=-1j*g5   # lower/upper as in probe: gam[0]
def perm_sign(p):
    s=1;p=list(p)
    for i in range(len(p)):
        for j in range(i): s*= 1 if p[j]<p[i] else -1
    return s
def g3(a,b,c): return a@b@c   # all used with distinct indices
pairs=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
names=[];
def add(n,k): names.extend([(n,i) for i in range(k)])
for n,k in [('K',10),('e',4),('b',6),('x',4),('pi',1),('E',4),('B',6),('W',1),('w',1),('dK',40),('de',16),('db',24),('R',1)]: add(n,k)
off={};
for i,(n,k) in enumerate(names): off.setdefault(n,i)
n=len(names)
sym=[(i,j) for i in range(4) for j in range(i,4)]
def S(v):
    m=np.zeros((4,4))
    for t,(i,j) in enumerate(sym): m[i,j]=m[j,i]=v[t]
    return m
def AS(v):
    m=np.zeros((4,4))
    for t,(i,j) in enumerate(pairs): m[i,j]=v[t]; m[j,i]=-v[t]
    return m
eps=np.zeros((4,)*4)
for p in itertools.permutations(range(4)): eps[p]=perm_sign(p)
sE=-1
def FA(i,e,b):
    t=0
    for a in range(4):
        if a!=i: t=t+2*sE*e[a]*G[i]@G[a]@g0
        t=t-4*b[i,a]*G[a]
        for c in range(4):
            if len({i,a,c})==3: t=t+b[a,c]*G[i]@G[a]@G[c]
    return t-4*sE*e[i]*g0
GG=[[G[i]@G[j] if i!=j else 0*I4 for j in range(4)] for i in range(4)]
def slash(e,b): return 2*sE*sum(e[i]*G[i] for i in range(4))@g0+sum(b[i,j]*G[i]@G[j] for i in range(4) for j in range(4))
def pieces(v):
    g=lambda nm,k: v[off[nm]:off[nm]+k]
    K=S(g('K',10)); e=g('e',4); b=AS(g('b',6)); x=g('x',4); pi=g('pi',1)[0]; E=g('E',4); B=AS(g('B',6)); W=g('W',1)[0]; w=g('w',1)[0]
    dK=np.array([S(v[off['dK']+10*i:off['dK']+10*i+10]) for i in range(4)]); de=g('de',16).reshape(4,4)
    db=np.array([AS(v[off['db']+6*i:off['db']+6*i+6]) for i in range(4)]); R=v[off['R']]
    M=[.5*sum(K[i,k]*G[k] for k in range(4))@g0+.5*W*G[i]+.125j*FA(i,e,b) for i in range(4)]
    dM=lambda i,j: .5*sum(dK[i,j,k]*G[k] for k in range(4))@g0+.5*w*x[i]*G[j]+.125j*FA(j,de[i],db[i])
    C=-R/4*I4
    for i in range(4):
        for j in range(4): C=C+GG[i][j]@(M[i]@M[j]+dM(i,j)-0.75j*(W*b[i,j]+w*B[i,j])*I4)
    # constraints residuals
    H=R-(np.sum(K*K)-np.trace(K)**2+1.5*(e@e+.5*np.sum(b*b))+E@E+.5*np.sum(B*B)+pi*pi+x@x-2*(6*W*W-4.5*w*w))
    Mo=np.einsum('jij->i',dK)-np.einsum('ijj->i',dK)+pi*x-1.5*b@e*1-B@E*1
    Gs=1.5*np.trace(de)-x@E            # minus CS
    CS=np.einsum('ijkl,ij,kl',eps,b,b)*6-2*np.einsum('ijkl,ij,kl',eps,B,B)
    # bianchi: d FF = -(2/3) x ^ Bperp
    Bi=np.array([sum(eps[l,i,j,k]*(db[i,j,k]+x[i]*B[j,k]*2/3) for i in range(4) for j in range(4) for k in range(4)) for l in range(4)])
    L=.5*sum(x[i]*G[i] for i in range(4))-.5*pi*g0-.25j*slash(E,B)-1.5*w*I4
    return C,L.conj().T@L,H,Mo,Gs,CS,Bi
if __name__=='__main__':
    rng=np.random.default_rng(0)
    # fit
    rows=[];rhs=[]
    for _ in range(12):
        v=rng.integers(-3,4,n).astype(float)
        C,LL,H,Mo,Gs,CS,Bi=pieces(v)
        T=[H*I4]+[sum(Mo[i]*G[i] for i in range(4))@g0]+[Gs*g0*1j,CS*g0*1j, sum(Bi[l]*G[l] for l in range(4))@g5*1j,sum(Bi[l]*G[l] for l in range(4))*1j, 1j*sum(Bi[l]*G[l] for l in range(4))@g0]
        Y=(C+LL).ravel(); A=np.array([t.ravel() for t in T]).T
        rows+=[A.real,A.imag]; rhs+=[Y.real,Y.imag]
    A=np.vstack(rows);Y=np.concatenate(rhs); s=np.linalg.lstsq(A,Y,rcond=None); print(s[0], np.abs(A@s[0]-Y).max(), np.abs(Y).max())
E
python3 -I work/nest.py
````

### TOOL RESULT  2027-01-02T00:59:48

````
[-2.50000000e-01 -5.00000000e-01 -5.00000000e-01  3.12500000e-02
 -3.75000000e-01 -1.29549328e-18  2.82008192e-18] 5.684341886080802e-14 98.875
````

### TOOL CALL Bash  2027-01-02T01:00:15

````
command:
cd /WORK; cat >> notes.md <<'E'
FOUND (work/nest.py): off-shell identity closes for general C_IJK:
 C + Lam^dag Lam = -1/4 H -1/2 M_i g^i g^0 - (i/2) g^0 (X^I G_I) - (3i/8) Bianchi, H=R-(..), G_I=div(Q_IJ E^J)-(1/16)C_IJK eps B^J B^K.
 => int N(-H) -2 b^i M_i -2 Phi X^I G_I = 4 int |D eps|^2+|Lam eps|^2-|Dslash eps|^2, N=eps^+eps, b^i=eps^+ g^i g^0 eps, Phi=eps^+ i g^0 eps.
E
cat > work/bg.py <<'E'
# find doublet Killing spinors numerically: eta (4x2), X_c eps -> eta t_c
import sys; sys.path.insert(0,'work')
from nest import *
import itertools
from scipy.linalg import null_space
def bgU3(q,y):
    q=np.array(q,float); P=np.prod(y+q); a0=np.prod(q); a2=q.sum(); a1=q[0]*q[1]+q[0]*q[2]+q[1]*q[2]
    return q,P,a0,a1,a2
def test(q,y,sg,verbose=0):
    # g=1
    o3,sT,sA,sb=sg
    q,P,a0,a1,a2=bgU3(q,y); W_=y*y+(a2+a0)*y+a1; B_=y*y+a2*y+a1
    N=np.sqrt(P**(1/3)*W_/(a0*B_)); Om=lambda y:-2*a0/(y*y+a2*y+a1)
    bb=lambda y: np.sqrt(np.prod(y+q)**(1/3)/(4*a0)); aa=lambda y: np.sqrt(y*(y*y+a2*y+a1)/(4*a0*np.prod(y+q)**(2/3)))
    # dr: y=a0 r^2, grr=P^{1/3}a0/W ; proper d rho = sqrt(grr) dy/(2 a0 r)
    drdy=np.sqrt(P**(1/3)*a0/W_)/(2*np.sqrt(a0*y)); d=lambda f: (f(y+1e-5)-f(y-1e-5))/2e-5/drdy
    X=lambda y: np.prod(y+q)**(1/3)/(y+q); Apsi=lambda y:1/(2*(y+q)); AT=lambda y: sT*y/(y+q)
    b=bb(y);a=aa(y); bp=d(bb);ap=d(aa); Omp=d(Om)
    Xv=X(y); QI=.5/Xv**2
    # frame e1=b s1,e2=b s2,e3=a(s3+Om dT), e4=drho ; slices T const. ds3=-s1^s2, ds1=-s2^s3, ds2=-s3^s1
    # spin connection on slice: [e_i,e_j]=c_ij^k e_k ; X1,X2 ->X3
    c=np.zeros((4,4,4))
    def setc(i,j,k,v): c[i,j,k]=v;c[j,i,k]=-v
    setc(0,1,2,a/b**2);setc(1,2,0,1/a);setc(2,0,1,1/a)
    for i,v in ((0,-bp/b),(1,-bp/b),(2,-ap/a)): setc(3,i,i,v)
    om=np.zeros((4,4,4)) # om[i][j][k]=<nabla_i e_j,e_k>
    for i in range(4):
        for j in range(4):
            for k in range(4): om[i,j,k]=.5*(c[i,j,k]-c[j,k,i]+c[k,i,j])
    # K_ij = sb/(2N) (L_beta g), beta=Om d_psi (shift: e3=a(s3+Om dT)) -> (L_beta g)(e3,e4)= a*Om'
    K=np.zeros((4,4)); K[2,3]=K[3,2]=sb*a*Omp/(2*N)
    # fields: A=Apsi s3+AT dT ; F= Apsi' drho^s3 + Apsi ds3 + AT' drho^dT ; s3=e3/a-Om dT
    Bf=np.zeros((3,4,4)); Ef=np.zeros((3,4))
    Ap=d(Apsi);ATp=d(AT)
    for I in range(3):
        Bf[I,3,2]=Ap[I]/a; Bf[I,2,3]=-Ap[I]/a; Bf[I,0,1]=-Apsi(y)[I]/b**2; Bf[I,1,0]=-Bf[I,0,1]
        Ef[I,3]=sA*(ATp[I]-Ap[I]*Om(y))/N
    XI=1/(3*Xv); e=XI@Ef; bF=np.einsum('I,Iij',XI,Bf); Wv=Xv.sum()/3
    Ep=Ef-np.outer(Xv,e); Bp=Bf-np.einsum('I,ij->Iij',Xv,bF); Xbp=1/QI/3-2/3*Xv*Wv; dX=d(X)
    G3=G[:3]+[o3*G[3]]  # orientation handled by flipping e4 sign below
    t=[-.5j*s for s in (sx,sy,sz)]
    def Mi(i,ga): # spin conn + algebra
        sp=.25*sum(om[i,j,k]*G[j]@G[k] for j in range(4) for k in range(4) if j!=k)
        return sp+.5*sum(K[i,k]*G[k] for k in range(4))@g0-1.5j*ga+.5*Wv*G[i]+.125j*FA(i,e,bF)
    ops=[]
    I2=np.eye(2)
    for I in range(3):
        L=.5*dX[I]*G[3]-.25j*slash(Ep[I],Bp[I])-1.5*Xbp[I]*I4
        ops.append(np.kron(L,I2))
    for i,sc in ((0,b),(1,b),(2,a)):
        ga=(Apsi(y).sum()/3/a) if i==2 else 0
        ops.append(np.kron(Mi(i,ga),I2)+np.kron(I4,t[i].T)/sc)
    M=np.vstack(ops); u,s,vh=np.linalg.svd(M)
    return s,vh,N,b,a,Om(y),P,Mi,a0
if __name__=='__main__':
    q2=2.;q1=2.5; # regularity 1/q1+1/q2+1/q3=1
    q3=1/(1-1/q1-1/q2); q=(q1,q2,q3); y=.7
    for sg in itertools.product([1],[1,-1],[1,-1],[1,-1]):
        s,vh,*r=test(q,y,sg); print(sg,np.round(s[-3:],6))
E
python3 -I work/bg.py 2>/dev/null || python3 work/bg.py
````

### TOOL RESULT  2027-01-02T01:00:15

````
(1, 1, 1, 1) [8.120949 6.282269 3.650352]
(1, 1, 1, -1) [8.197952 6.479883 3.545884]
(1, 1, -1, 1) [7.678421 6.403141 3.399698]
(1, 1, -1, -1) [7.715532 6.555393 3.338061]
(1, -1, 1, 1) [7.430894 6.293005 3.540164]
(1, -1, 1, -1) [7.434096 6.407369 3.491362]
(1, -1, -1, 1) [8.557564 6.078089 3.84837 ]
(1, -1, -1, -1) [8.629824 6.255671 3.804011]
````

### TOOL CALL Bash  2027-01-02T01:00:32

````
command:
cd /WORK; python3 - <<'E'
s=open('work/bg.py').read()
s=s.replace("o3,sT,sA,sb=sg","o3,sT,sA,sb,sF=sg")
s=s.replace("/(2*np.sqrt(a0*y)); d=lambda","/(2*np.sqrt(a0*y))*o3; d=lambda")
s=s.replace("Apsi=lambda y:1/(2*(y+q)); AT=lambda y: sT*y/(y+q)","Apsi=lambda y:sF/(2*(y+q)); AT=lambda y: sT*y/(y+q)")
s=s.replace("product([1],[1,-1],[1,-1],[1,-1])","product([1,-1],[1,-1],[1],[1,-1],[1,-1])")
s=s.replace("s,vh,*r=test(q,y,sg); print(sg,np.round(s[-3:],6))","s,vh,*r=test(q,y,sg); print(sg,np.round(s[-4:],6))")
# constraint check
s=s.replace("    G3=G[:3]","    test.con=(K,e,bF,Ep,Bp,dX,Wv,Xbp,QI,Ef,Bf)\n    G3=G[:3]")
open('work/bg.py','w').write(s)
E
python3 work/bg.py
cat > work/chk.py <<'E'
# 5D check of Maxwell/Einstein constraint R(slice) for bg numerically with slice curvature
import sys; sys.path.insert(0,'work')
from bg import *
q=(2.5,2.,10.); y=.7
import numpy as np
test(q,y,(1,1,1,1,1)); K,e,bF,Ep,Bp,dX,Wv,Xbp,QI,Ef,Bf=test.con
q,P,a0,a1,a2=bgU3(q,y); print('a0,a1',a0,a1)
rhs=np.sum(K*K)+sum(QI[I]*(Ef[I]@Ef[I]+.5*np.sum(Bf[I]**2)) for I in range(3))+sum(QI*dX[:]**2)-2*(6*Wv**2-4.5*sum(QI*Xbp**2))
b=lambda y: np.sqrt(np.prod(y+q)**(1/3)/(4*a0)); a=lambda y: np.sqrt(y*(y*y+a2*y+a1)/(4*a0*np.prod(y+q)**(2/3)))
dr=lambda y: np.sqrt(np.prod(y+q)**(1/3)*a0/(y*y+(a2+a0)*y+a1))/(2*np.sqrt(a0*y))
h=1e-3
d=lambda f:(lambda y:(f(y+h)-f(y-h))/(2*h)/dr(y))
bp,ap,bpp,app=d(b)(y),d(a)(y),d(d(b))(y),d(d(a))(y); B=b(y);A=a(y)
R=-2*(2*bpp/B+app/A)-2*(bp/B)**2-4*bp*ap/(A*B)+2/B**2-A*A/(2*B**4)
print('R',R,'rhs',rhs)
E
python3 work/chk.py
````

### TOOL RESULT  2027-01-02T01:00:32

````
(1, 1, 1, 1, 1) [9.791726 8.120949 6.282269 3.650352]
(1, 1, 1, 1, -1) [10.237351  9.484976  4.085895  2.843399]
(1, 1, 1, -1, 1) [9.926118 8.197952 6.479883 3.545884]
(1, 1, 1, -1, -1) [10.16303   9.421048  3.856483  2.803655]
(1, -1, 1, 1, 1) [8.912264 7.430894 6.293005 3.540164]
(1, -1, 1, 1, -1) [8.661585 8.029771 4.017747 3.608416]
(1, -1, 1, -1, 1) [8.93967  7.434096 6.407369 3.491362]
(1, -1, 1, -1, -1) [8.546824 7.967609 3.856799 3.580301]
(-1, 1, 1, 1, 1) [8.661585 8.029771 4.017747 3.608416]
(-1, 1, 1, 1, -1) [8.912264 7.430894 6.293005 3.540164]
(-1, 1, 1, -1, 1) [8.546824 7.967609 3.856799 3.580301]
(-1, 1, 1, -1, -1) [8.93967  7.434096 6.407369 3.491362]
(-1, -1, 1, 1, 1) [10.237351  9.484976  4.085895  2.843399]
(-1, -1, 1, 1, -1) [9.791726 8.120949 6.282269 3.650352]
(-1, -1, 1, -1, 1) [10.16303   9.421048  3.856483  2.803655]
(-1, -1, 1, -1, -1) [9.926118 8.197952 6.479883 3.545884]
a0,a1 50.0 50.0
R 43.53625656987492 rhs 43.536199995902734
````

### TOOL CALL Bash  2027-01-02T01:00:41

````
command:
cd /WORK; cat > work/scan.py <<'E'
import sys; sys.path.insert(0,'work')
from bg import *
q=(2.5,2.,10.); y=.7
for sg in itertools.product([1,-1],repeat=5):
    s,vh,*r=test(q,y,sg); K,e,bF,Ep,Bp,dX,Wv,Xbp,QI,Ef,Bf=test.con
    L=[.5*dX[I]*G[3]-.25j*slash(Ep[I],Bp[I])-1.5*Xbp[I]*I4 for I in range(3)]
    print(sg,np.round(s[-3:],4),np.round(np.linalg.svd(np.vstack(L))[1],4))
E
python3 work/scan.py | sort -k7 | head -40
````

### TOOL RESULT  2027-01-02T01:00:41

````
(-1, -1, 1, -1, 1) [9.421  3.8565 2.8037] [2.1793 2.1793 0.2451 0.2451]
(1, 1, 1, -1, -1) [9.421  3.8565 2.8037] [2.1793 2.1793 0.2451 0.2451]
(-1, -1, 1, 1, 1) [9.485  4.0859 2.8434] [2.1793 2.1793 0.2451 0.2451]
(1, 1, 1, 1, -1) [9.485  4.0859 2.8434] [2.1793 2.1793 0.2451 0.2451]
(-1, -1, 1, -1, -1) [8.198  6.4799 3.5459] [2.4244 2.4244 0.     0.    ]
(1, 1, 1, -1, 1) [8.198  6.4799 3.5459] [2.4244 2.4244 0.     0.    ]
(-1, 1, 1, -1, 1) [7.9676 3.8568 3.5803] [2.4244 2.4244 0.     0.    ]
(1, -1, 1, -1, -1) [7.9676 3.8568 3.5803] [2.4244 2.4244 0.     0.    ]
(-1, 1, -1, -1, 1) [8.9965 4.0039 2.8828] [2.4244 2.4244 0.     0.    ]
(1, -1, -1, -1, -1) [8.9965 4.0039 2.8828] [2.4244 2.4244 0.     0.    ]
(-1, 1, 1, 1, 1) [8.0298 4.0177 3.6084] [2.4244 2.4244 0.     0.    ]
(1, -1, 1, 1, -1) [8.0298 4.0177 3.6084] [2.4244 2.4244 0.     0.    ]
(-1, -1, -1, -1, 1) [7.8164 4.0407 3.7302] [2.1793 2.1793 0.2451 0.2451]
(1, 1, -1, -1, -1) [7.8164 4.0407 3.7302] [2.1793 2.1793 0.2451 0.2451]
(-1, -1, -1, 1, 1) [7.8706 4.1574 3.7863] [2.1793 2.1793 0.2451 0.2451]
(1, 1, -1, 1, -1) [7.8706 4.1574 3.7863] [2.1793 2.1793 0.2451 0.2451]
(-1, 1, -1, 1, 1) [9.0626 4.2233 2.9132] [2.4244 2.4244 0.     0.    ]
(1, -1, -1, 1, -1) [9.0626 4.2233 2.9132] [2.4244 2.4244 0.     0.    ]
(-1, 1, -1, 1, -1) [8.5576 6.0781 3.8484] [2.1793 2.1793 0.2451 0.2451]
(1, -1, -1, 1, 1) [8.5576 6.0781 3.8484] [2.1793 2.1793 0.2451 0.2451]
(-1, 1, -1, -1, -1) [8.6298 6.2557 3.804 ] [2.1793 2.1793 0.2451 0.2451]
(1, -1, -1, -1, 1) [8.6298 6.2557 3.804 ] [2.1793 2.1793 0.2451 0.2451]
(-1, -1, 1, 1, -1) [8.1209 6.2823 3.6504] [2.4244 2.4244 0.     0.    ]
(1, 1, 1, 1, 1) [8.1209 6.2823 3.6504] [2.4244 2.4244 0.     0.    ]
(-1, 1, 1, 1, -1) [7.4309 6.293  3.5402] [2.1793 2.1793 0.2451 0.2451]
(1, -1, 1, 1, 1) [7.4309 6.293  3.5402] [2.1793 2.1793 0.2451 0.2451]
(-1, -1, -1, 1, -1) [7.6784 6.4031 3.3997] [2.4244 2.4244 0.     0.    ]
(1, 1, -1, 1, 1) [7.6784 6.4031 3.3997] [2.4244 2.4244 0.     0.    ]
(-1, 1, 1, -1, -1) [7.4341 6.4074 3.4914] [2.1793 2.1793 0.2451 0.2451]
(1, -1, 1, -1, 1) [7.4341 6.4074 3.4914] [2.1793 2.1793 0.2451 0.2451]
(-1, -1, -1, -1, -1) [7.7155 6.5554 3.3381] [2.4244 2.4244 0.     0.    ]
(1, 1, -1, -1, 1) [7.7155 6.5554 3.3381] [2.4244 2.4244 0.     0.    ]
````

### TOOL CALL Bash  2027-01-02T01:00:52

````
command:
cd /WORK; sed -i 's/sp=.25\*sum/sp=-.25*sum/' work/bg.py; python3 work/scan.py | grep " 0\.    *\]" | head -40; cat >> work/bg.py <<'E'
E
cat > work/bil.py <<'E'
import sys; sys.path.insert(0,'work')
from bg import *
np.set_printoptions(precision=4,suppress=True,linewidth=150)
q=(2.5,2.,10.); y=.7
for sg in itertools.product([1,-1],repeat=5):
    s,vh,N,b,a,Om,P,Mi,a0=test(q,y,sg)
    if s[-1]<1e-5:
        k=vh[-2:].conj()
        print(sg,'null dim',sum(s<1e-5))
        e=k[-1].reshape(4,2); print(e/np.abs(e).max())
        # bilinears as 2x2 matrices on doublet index:
        for nm,M in (('N',I4),('1',G[0]@g0),('2',G[1]@g0),('3',G[2]@g0),('4',G[3]@g0),('f',1j*g0)):
            print(nm,(e.conj().T@M@e).ravel()/np.trace(e.conj().T@e).real*2*N)
        print('N',N,'y/P',y/P**(1/3),1/P**(1/3),'b',b,'a',a,'Om a',Om*a)
        break
E
python3 work/bil.py
````

### TOOL RESULT  2027-01-02T01:00:52

````
(1, 1, 1, 1, 1) [6.6948 5.7947 5.3712] [2.4244 2.4244 0.     0.    ]
(1, 1, 1, -1, 1) [6.8169 5.8644 5.4017] [2.4244 2.4244 0.     0.    ]
(1, 1, -1, 1, 1) [7.1944 6.5671 6.0671] [2.4244 2.4244 0.     0.    ]
(1, 1, -1, -1, 1) [7.3345 6.6092 6.1028] [2.4244 2.4244 0.     0.    ]
(1, -1, 1, 1, -1) [8.1631 6.9291 6.8215] [2.4244 2.4244 0.     0.    ]
(1, -1, 1, -1, -1) [8.1297 6.945  6.7439] [2.4244 2.4244 0.     0.    ]
(1, -1, -1, 1, -1) [7.1232 6.6793 6.0676] [2.4244 2.4244 0.     0.    ]
(1, -1, -1, -1, -1) [7.1954 6.7441 5.9927] [2.4244 2.4244 0.     0.    ]
(-1, 1, 1, 1, 1) [8.1631 6.9291 6.8215] [2.4244 2.4244 0.     0.    ]
(-1, 1, 1, -1, 1) [8.1297 6.945  6.7439] [2.4244 2.4244 0.     0.    ]
(-1, 1, -1, 1, 1) [7.1232 6.6793 6.0676] [2.4244 2.4244 0.     0.    ]
(-1, 1, -1, -1, 1) [7.1954 6.7441 5.9927] [2.4244 2.4244 0.     0.    ]
(-1, -1, 1, 1, -1) [6.6948 5.7947 5.3712] [2.4244 2.4244 0.     0.    ]
(-1, -1, 1, -1, -1) [6.8169 5.8644 5.4017] [2.4244 2.4244 0.     0.    ]
(-1, -1, -1, 1, -1) [7.1944 6.5671 6.0671] [2.4244 2.4244 0.     0.    ]
(-1, -1, -1, -1, -1) [7.3345 6.6092 6.1028] [2.4244 2.4244 0.     0.    ]
````

### TOOL CALL Bash  2027-01-02T01:01:22

````
command:
cd /WORK; cat > work/t2.py <<'E'
import sys; sys.path.insert(0,'work')
import bg
from bg import *
q=(2.5,2.,10.); y=.7
np.set_printoptions(precision=3,suppress=True,linewidth=160)
# S3 test of spin connection: round S3, doublet
for sg in [(1,1,1,1,1),(1,1,1,-1,1),(1,1,-1,1,1),(1,-1,1,1,-1)]:
    s,vh,N,b,a,Om,P,Mi,a0=test(q,y,sg); K,e,bF,Ep,Bp,dX,Wv,Xbp,QI,Ef,Bf=test.con
    L=np.vstack([.5*dX[I]*G[3]-.25j*slash(Ep[I],Bp[I])-1.5*Xbp[I]*I4 for I in range(3)])
    ns=null_space(L,rcond=1e-5); print(sg,'nullity',ns.shape[1])
    print('proj basis',ns.T)
    print('e',e,'bF34',bF[3,2],'b12',bF[0,1],'K',K[2,3],'W',Wv,'a,b',a,b,'N',N)
E
python3 work/t2.py
````

### TOOL RESULT  2027-01-02T01:01:23

````
(1, 1, 1, 1, 1) nullity 2
proj basis [[ 0.706-0.j     0.706-0.j     0.   -0.033j  0.   +0.034j]
 [ 0.454-0.j    -0.454+0.j    -0.   -0.542j -0.   -0.542j]]
e [0.    0.    0.    2.729] bF34 -2.161373238708881 b12 -4.891044939896395 K 0.4488566142911817 W 1.1701009844545467 a,b 0.10188598421979396 0.15036078654415544 N 0.3776632898067895
(1, 1, 1, -1, 1) nullity 2
proj basis [[ 0.706-0.j     0.706-0.j     0.   -0.033j  0.   +0.034j]
 [ 0.454-0.j    -0.454+0.j    -0.   -0.542j -0.   -0.542j]]
e [0.    0.    0.    2.729] bF34 -2.161373238708881 b12 -4.891044939896395 K -0.4488566142911817 W 1.1701009844545467 a,b 0.10188598421979396 0.15036078654415544 N 0.3776632898067895
(1, 1, -1, 1, 1) nullity 2
proj basis [[-0.033-0.j     0.034-0.j     0.   +0.706j  0.   +0.707j]
 [-0.542-0.j    -0.542+0.j    -0.   +0.454j -0.   -0.453j]]
e [ 0.     0.     0.    -2.729] bF34 -2.161373238708881 b12 -4.891044939896395 K 0.4488566142911817 W 1.1701009844545467 a,b 0.10188598421979396 0.15036078654415544 N 0.3776632898067895
(1, -1, 1, 1, -1) nullity 2
proj basis [[-0.033-0.j    -0.034-0.j    -0.   +0.706j  0.   -0.707j]
 [ 0.542-0.j    -0.542-0.j    -0.   -0.454j  0.   -0.453j]]
e [ 0.     0.     0.    -2.729] bF34 2.161373238708881 b12 4.891044939896395 K 0.4488566142911817 W 1.1701009844545467 a,b 0.10188598421979396 0.15036078654415544 N 0.3776632898067895
````

### TOOL CALL Bash  2027-01-02T01:01:32

````
command:
cd /WORK; cat > work/t3.py <<'E'
import sys; sys.path.insert(0,'work')
from bg import *
q=(2.5,2.,10.)
for y in (.7,50.,5000.):
  for sg in [(1,1,1,1,1),(1,1,1,-1,1),(1,1,-1,1,1),(1,1,-1,-1,1)]:
    s,vh,N,b,a,Om,P,Mi,a0=test(q,y,sg); K,e,bF,Ep,Bp,dX,Wv,Xbp,QI,Ef,Bf=test.con
    L=np.vstack([.5*dX[I]*G[3]-.25j*slash(Ep[I],Bp[I])-1.5*Xbp[I]*I4 for I in range(3)])
    t=[-.5j*s for s in (sx,sy,sz)]
    ga=.5*sum(1/(2*(y+np.array(q))))/a/1.5
    for tt in (1,-1,0):
      for gs in (1,-1):
        ops=[np.kron(L,np.eye(2)),np.kron(Mi(0,0),np.eye(2))+tt*np.kron(I4,t[0].T)/b,np.kron(Mi(1,0),np.eye(2))+tt*np.kron(I4,t[1].T)/b,np.kron(Mi(2,gs*ga),np.eye(2))+tt*np.kron(I4,t[2].T)/a]
        sv=[np.linalg.svd(np.vstack(o))[1][-1] for o in (ops[1:],ops[:1]+ops[1:2],ops[:1]+ops[3:],ops)]
        print(y,sg,tt,gs,np.round(sv,4))
E
python3 work/t3.py | awk '$NF+0<100' | sort -t[ -k2 | head -12;python3 work/t3.py | grep "^5000"|head
````

### TOOL RESULT  2027-01-02T01:01:33

````
5000.0 (1, 1, -1, -1, 1) 0 -1 [0.     0.0003 0.0003 0.0003]
5000.0 (1, 1, -1, -1, 1) 0 1 [0.     0.0003 0.0003 0.0003]
5000.0 (1, 1, -1, 1, 1) 0 -1 [0.     0.0003 0.0003 0.0003]
5000.0 (1, 1, -1, 1, 1) 0 1 [0.     0.0003 0.0003 0.0003]
5000.0 (1, 1, 1, -1, 1) -1 -1 [0.     0.0003 0.0003 0.0003]
5000.0 (1, 1, 1, 1, 1) -1 -1 [0.     0.0003 0.0003 0.0003]
5000.0 (1, 1, -1, -1, 1) -1 -1 [0. 0. 0. 0.]
5000.0 (1, 1, -1, -1, 1) -1 1 [0. 0. 0. 0.]
5000.0 (1, 1, -1, 1, 1) -1 -1 [0. 0. 0. 0.]
5000.0 (1, 1, -1, 1, 1) -1 1 [0. 0. 0. 0.]
5000.0 (1, 1, 1, -1, 1) 0 -1 [0. 0. 0. 0.]
5000.0 (1, 1, 1, -1, 1) 0 1 [0. 0. 0. 0.]
5000.0 (1, 1, 1, 1, 1) 1 1 [0.0338 0.0003 0.0003 0.0338]
5000.0 (1, 1, 1, 1, 1) 1 -1 [0.0337 0.0003 0.0003 0.0337]
5000.0 (1, 1, 1, 1, 1) -1 1 [0.0001 0.0003 0.0003 0.0003]
5000.0 (1, 1, 1, 1, 1) -1 -1 [0.     0.0003 0.0003 0.0003]
5000.0 (1, 1, 1, 1, 1) 0 1 [0. 0. 0. 0.]
5000.0 (1, 1, 1, 1, 1) 0 -1 [0. 0. 0. 0.]
5000.0 (1, 1, 1, -1, 1) 1 1 [0.0338 0.0003 0.0003 0.0338]
5000.0 (1, 1, 1, -1, 1) 1 -1 [0.0337 0.0003 0.0003 0.0337]
5000.0 (1, 1, 1, -1, 1) -1 1 [0.0001 0.0003 0.0003 0.0003]
5000.0 (1, 1, 1, -1, 1) -1 -1 [0.     0.0003 0.0003 0.0003]
````

### TOOL CALL Bash  2027-01-02T01:01:55

````
command:
cd /WORK; sed -i 's/np.kron(I4,t\[i\].T)/np.kron(I4,t[i])/' work/bg.py; python3 work/scan.py | awk '$9<0.01 || $8 ~ /^0\.?]/' | head; python3 work/bil.py
````

### TOOL RESULT  2027-01-02T01:01:56

````
(Bash completed with no output)
````

### TOOL CALL Bash  2027-01-02T01:01:58

````
command:
cd /WORK; python3 work/scan.py | grep " 0\.    *\]" | head -40; sed -n 48,62p work/bg.py
````

### TOOL RESULT  2027-01-02T01:01:58

````
(1, 1, 1, 1, 1) [7.8014 3.7724 3.485 ] [2.4244 2.4244 0.     0.    ]
(1, 1, 1, -1, 1) [7.8752 3.8816 3.6006] [2.4244 2.4244 0.     0.    ]
(1, 1, -1, 1, 1) [8.8875 4.2745 2.293 ] [2.4244 2.4244 0.     0.    ]
(1, 1, -1, -1, 1) [8.9758 4.438  2.3726] [2.4244 2.4244 0.     0.    ]
(1, -1, 1, 1, -1) [8.9881 7.1088 2.3702] [2.4244 2.4244 0.     0.    ]
(1, -1, 1, -1, -1) [8.9539 6.9585 2.4637] [2.4244 2.4244 0.     0.    ]
(1, -1, -1, 1, -1) [8.1442 6.7561 3.076 ] [2.4244 2.4244 0.     0.    ]
(1, -1, -1, -1, -1) [8.1248 6.6168 3.1705] [2.4244 2.4244 0.     0.    ]
(-1, 1, 1, 1, 1) [8.9881 7.1088 2.3702] [2.4244 2.4244 0.     0.    ]
(-1, 1, 1, -1, 1) [8.9539 6.9585 2.4637] [2.4244 2.4244 0.     0.    ]
(-1, 1, -1, 1, 1) [8.1442 6.7561 3.076 ] [2.4244 2.4244 0.     0.    ]
(-1, 1, -1, -1, 1) [8.1248 6.6168 3.1705] [2.4244 2.4244 0.     0.    ]
(-1, -1, 1, 1, -1) [7.8014 3.7724 3.485 ] [2.4244 2.4244 0.     0.    ]
(-1, -1, 1, -1, -1) [7.8752 3.8816 3.6006] [2.4244 2.4244 0.     0.    ]
(-1, -1, -1, 1, -1) [8.8875 4.2745 2.293 ] [2.4244 2.4244 0.     0.    ]
(-1, -1, -1, -1, -1) [8.9758 4.438  2.3726] [2.4244 2.4244 0.     0.    ]
    for I in range(3):
        L=.5*dX[I]*G[3]-.25j*slash(Ep[I],Bp[I])-1.5*Xbp[I]*I4
        ops.append(np.kron(L,I2))
    for i,sc in ((0,b),(1,b),(2,a)):
        ga=(Apsi(y).sum()/3/a) if i==2 else 0
        ops.append(np.kron(Mi(i,ga),I2)+np.kron(I4,t[i])/sc)
    M=np.vstack(ops); u,s,vh=np.linalg.svd(M)
    return s,vh,N,b,a,Om(y),P,Mi,a0
if __name__=='__main__':
    q2=2.;q1=2.5; # regularity 1/q1+1/q2+1/q3=1
    q3=1/(1-1/q1-1/q2); q=(q1,q2,q3); y=.7
    for sg in itertools.product([1,-1],[1,-1],[1],[1,-1],[1,-1]):
        s,vh,*r=test(q,y,sg); print(sg,np.round(s[-4:],6))
````

### TOOL CALL Bash  2027-01-02T01:02:08

````
command:
cd /WORK; cat > work/t4.py <<'E'
import sys; sys.path.insert(0,'work')
import bg
from bg import *
src=open('work/bg.py').read()
q=(2.5,2.,10.)
for sp in ('-.25','+.25'):
  ns={}
  exec(compile(src.replace('sp=-.25','sp='+sp).replace("__name__=='__main__'","0"),'x','exec'),ns)
  for y in (.7,20000.):
   for sg in [(1,1,1,1,1),(1,1,1,-1,1),(1,1,-1,1,1),(1,1,-1,-1,1)]:
    s,vh,N,b,a,Om,P,Mi,a0=ns['test'](q,y,sg)
    K,e,bF,Ep,Bp,dX,Wv,Xbp,QI,Ef,Bf=ns['test'].con
    L=np.vstack([.5*dX[I]*G[3]-.25j*slash(Ep[I],Bp[I])-1.5*Xbp[I]*I4 for I in range(3)])
    Z=np.kron(null_space(L,rcond=1e-3),np.eye(2)) if y<1 else np.eye(8)
    t=[-.5j*s for s in (sx,sy,sz)]; ga=.5*sum(1/(2*(y+np.array(q))))/a/1.5
    out=[]
    for tt in (1,-1,0):
      for gs in (1,-1):
        o=[np.kron(Mi(0,0),np.eye(2))+tt*np.kron(I4,t[0])/b,np.kron(Mi(1,0),np.eye(2))+tt*np.kron(I4,t[1])/b,np.kron(Mi(2,gs*ga),np.eye(2))+tt*np.kron(I4,t[2])/a]
        out.append([np.linalg.svd(np.vstack(k)@Z)[1][-1] for k in ([o[0]],[o[2]],o)])
    print(sp,y,sg,np.round(np.array(out),4).tolist())
E
python3 work/t4.py
````

### TOOL RESULT  2027-01-02T01:02:08

````
-.25 0.7 (1, 1, 1, 1, 1) [[2.2533, 2.1443, 4.4839], [2.2533, 3.9841, 6.6148], [2.2533, 2.1443, 6.0508], [2.2533, 3.9841, 6.7278], [2.4455, 3.6329, 5.0159], [2.4455, 2.5079, 4.2721]]
-.25 0.7 (1, 1, 1, -1, 1) [[2.2533, 2.4638, 4.6524], [2.2533, 4.2105, 6.7816], [2.2533, 2.4638, 6.1722], [2.2533, 4.2105, 6.8617], [2.4455, 3.7815, 5.1245], [2.4455, 2.8444, 4.4779]]
-.25 0.7 (1, 1, -1, 1, 1) [[0.0, 2.1691, 2.8383], [0.0, 3.8236, 5.3861], [0.0, 2.1691, 6.5527], [0.0, 3.8236, 7.3744], [3.3253, 4.3235, 6.3882], [3.3253, 2.2032, 5.1932]]
-.25 0.7 (1, 1, -1, -1, 1) [[0.0, 1.9736, 2.92], [0.0, 3.6542, 5.3054], [0.0, 1.9736, 6.5503], [0.0, 3.6542, 7.2956], [3.3253, 4.2279, 6.3238], [3.3253, 1.905, 5.0739]]
-.25 20000.0 (1, 1, 1, 1, 1) [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
-.25 20000.0 (1, 1, 1, -1, 1) [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
-.25 20000.0 (1, 1, -1, 1, 1) [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
-.25 20000.0 (1, 1, -1, -1, 1) [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
+.25 0.7 (1, 1, 1, 1, 1) [[3.9494, 4.8924, 8.153], [3.9494, 2.6939, 7.3819], [3.9494, 4.8924, 8.0773], [3.9494, 2.6939, 6.8806], [2.6685, 2.6294, 5.0679], [2.6685, 2.8028, 6.4237]]
+.25 0.7 (1, 1, 1, -1, 1) [[3.9494, 4.6115, 8.3207], [3.9494, 2.6431, 7.5742], [3.9494, 4.6115, 8.1285], [3.9494, 2.6431, 7.0102], [2.6685, 3.0079, 5.3194], [2.6685, 2.7584, 6.4022]]
+.25 0.7 (1, 1, -1, 1, 1) [[2.7359, 5.5529, 7.6091], [2.7359, 2.3831, 5.7561], [2.7359, 5.5529, 6.9044], [2.7359, 2.3831, 5.0442], [1.4757, 5.1566, 5.7405], [1.4757, 3.8914, 5.4076]]
+.25 0.7 (1, 1, -1, -1, 1) [[2.7359, 5.5365, 7.8693], [2.7359, 2.5756, 5.8508], [2.7359, 5.5365, 7.0673], [2.7359, 2.5756, 5.1454], [1.4757, 5.4596, 6.0382], [1.4757, 3.9061, 5.4405]]
+.25 20000.0 (1, 1, 1, 1, 1) [[0.0, 0.0, 0.0086], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
+.25 20000.0 (1, 1, 1, -1, 1) [[0.0, 0.0, 0.0086], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
+.25 20000.0 (1, 1, -1, 1, 1) [[0.0, 0.0, 0.0086], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
+.25 20000.0 (1, 1, -1, -1, 1) [[0.0, 0.0, 0.0086], [0.0, 0.0, 0.0086], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
````

### TOOL CALL Bash  2027-01-02T01:02:20

````
command:
cd /WORK; cat > work/t5.py <<'E'
import sys; sys.path.insert(0,'work')
from bg import *
q=(2.5,2.,10.);y=.7
for sg in [(1,1,1,1,1),(1,-1,1,1,1),(1,1,-1,1,1)]:
    test(q,y,sg); print(sg,test.con[9][:,3])
E
python3 work/t5.py; grep -n "sg\b\|=sg" work/bg.py | head; grep -n "AT=" work/bg.py
````

### TOOL RESULT  2027-01-02T01:02:20

````
(1, 1, 1, 1, 1) [3.3341029  3.28568111 1.63307005]
(1, -1, 1, 1, 1) [-6.61570025 -7.89522251 -1.92657653]
(1, 1, -1, 1, 1) [-3.3341029  -3.28568111 -1.63307005]
9:def test(q,y,sg,verbose=0):
11:    o3,sT,sA,sb,sF=sg
59:    for sg in itertools.product([1,-1],[1,-1],[1],[1,-1],[1,-1]):
60:        s,vh,*r=test(q,y,sg); print(sg,np.round(s[-4:],6))
17:    X=lambda y: np.prod(y+q)**(1/3)/(y+q); Apsi=lambda y:sF/(2*(y+q)); AT=lambda y: sT*y/(y+q)
````

### TOOL CALL Bash  2027-01-02T01:02:31

````
command:
cd /WORK; cat > work/t6.py <<'E'
import sys; sys.path.insert(0,'work')
from bg import *
np.set_printoptions(precision=4,suppress=True,linewidth=160)
q=(2.5,2.,10.);y=.7
for sb in (1,-1):
    s,vh,N,b,a,Om,P,Mi,a0=test(q,y,(1,1,-1,sb,1)); K,e,bF,Ep,Bp,dX,Wv,Xbp,QI,Ef,Bf=test.con
    L=np.vstack([np.kron(.5*dX[I]*G[3]-.25j*slash(Ep[I],Bp[I])-1.5*Xbp[I]*I4,np.eye(2)) for I in range(3)])
    t=[-.5j*s for s in (sx,sy,sz)]
    D=[np.kron(Mi(i,0),np.eye(2))+np.kron(I4,t[i])/(b,b,a)[i] for i in range(3)]
    Z=null_space(np.vstack([L,D[0],D[1]]),rcond=1e-5); Z1=null_space(np.vstack([L,D[0]]),rcond=1e-5); print(sb,Z.shape,Z1.shape)
    for zz in (Z,Z1):
      if zz.shape[1]:
        v=zz[:,0]; print('res', np.linalg.norm(D[2]@v), (v.conj()@D[2]@v), .5*sum(1/(2*(y+np.array(q))))/a)
    print(np.linalg.svd(np.vstack([L,D[0],D[1]]))[1][-3:])
E
python3 work/t6.py
````

### TOOL RESULT  2027-01-02T01:02:31

````
1 (8, 1) (8, 2)
res 1.9570631949220447 (4.366084160570744e-18+1.9048947710340776j) 1.9048947709551163
res 4.353895113272913 (1.971079549578647e-16+1.9048947710404587j) 1.9048947709551163
[5.9058 2.795  0.    ]
-1 (8, 1) (8, 2)
res 1.9048947710340773 (1.79073334567816e-18+1.9048947710340778j) 1.9048947709551163
res 4.330696294728912 (2.396086801192965e-16+1.9048947710404587j) 1.9048947709551163
[5.9058 2.795  0.    ]
````

### TOOL CALL Bash  2027-01-02T01:02:38

````
command:
cd /WORK; cat > work/t7.py <<'E'
import sys; sys.path.insert(0,'work')
from bg import *
q=(2.5,2.,10.);y=.7
s,vh,N,b,a,Om,P,Mi,a0=test(q,y,(1,1,-1,-1,1)); print(s)
print(s.shape, vh.shape); import inspect; print(inspect.getsource(test)[-900:])
E
python3 work/t7.py
````

### TOOL RESULT  2027-01-02T01:02:39

````
[14.58558223 12.97337657 11.66032813 10.41236522 10.00978677  8.97577278
  4.43802078  2.37259721]
(8,) (8, 8)
/(3*Xv); e=XI@Ef; bF=np.einsum('I,Iij',XI,Bf); Wv=Xv.sum()/3
    Ep=Ef-np.outer(Xv,e); Bp=Bf-np.einsum('I,ij->Iij',Xv,bF); Xbp=1/QI/3-2/3*Xv*Wv; dX=d(X)
    test.con=(K,e,bF,Ep,Bp,dX,Wv,Xbp,QI,Ef,Bf)
    G3=G[:3]+[o3*G[3]]  # orientation handled by flipping e4 sign below
    t=[-.5j*s for s in (sx,sy,sz)]
    def Mi(i,ga): # spin conn + algebra
        sp=-.25*sum(om[i,j,k]*G[j]@G[k] for j in range(4) for k in range(4) if j!=k)
        return sp+.5*sum(K[i,k]*G[k] for k in range(4))@g0-1.5j*ga+.5*Wv*G[i]+.125j*FA(i,e,bF)
    ops=[]
    I2=np.eye(2)
    for I in range(3):
        L=.5*dX[I]*G[3]-.25j*slash(Ep[I],Bp[I])-1.5*Xbp[I]*I4
        ops.append(np.kron(L,I2))
    for i,sc in ((0,b),(1,b),(2,a)):
        ga=(Apsi(y).sum()/3/a) if i==2 else 0
        ops.append(np.kron(Mi(i,ga),I2)+np.kron(I4,t[i])/sc)
    M=np.vstack(ops); u,s,vh=np.linalg.svd(M)
    return s,vh,N,b,a,Om(y),P,Mi,a0
````

### TOOL CALL Bash  2027-01-02T01:02:42

````
command:
cd /WORK; sed -i 's/-1.5j\*ga+/-1.5j*ga*I4+/' work/bg.py; python3 work/bil.py
````

### TOOL RESULT  2027-01-02T01:02:42

````
(1, 1, -1, -1, 1) null dim 1
[[ 0.0474-0.j     -0.7676-0.j    ]
 [-0.0474-0.j     -0.7676-0.j    ]
 [ 0.    -1.j     -0.    +0.6427j]
 [ 0.    -1.j      0.    -0.6427j]]
N [ 0.3777+0.j -0.    +0.j -0.    -0.j  0.3777+0.j]
1 [-0.    +0.j  0.3007-0.j  0.3007+0.j  0.    -0.j]
2 [-0.+0.j      0.+0.3007j  0.-0.3007j  0.-0.j    ]
3 [ 0.0358+0.j  0.    +0.j  0.    -0.j -0.3718+0.j]
4 [ 0.-0.j  0.+0.j  0.-0.j -0.-0.j]
f [ 0.376 +0.j -0.    +0.j -0.    -0.j -0.0663+0.j]
N 0.3776632898067895 y/P 0.15480994866445866 0.22115706952065525 b 0.15036078654415544 a 0.10188598421979396 Om a -0.16801778400361803
````

### TOOL CALL Bash  2027-01-02T01:03:45

````
command:
cd /WORK; cat >> notes.md <<'E'
BUG fixed: gauge term needs I4. Background doublet found: signs bg.py (1,1,-1,-1,1): A^I=P^-1/3 X^I(s3/2+y dT), K=-L_beta g/(2N), E sign flipped.
 eps=sum D_ab eta_b, X_c eta = (I x t_c) eta, t=-i tau/2, [X1,X2]=X3, ds3=-s1^s2, frame (b s1,b s2,a s3,d rho).
 eta0=(p,-p,-is,-is), eta1=(-u,-u,iv,-iv); 4p^2=N-f00,4s^2=N+f00, f00=(y+1)/P^(1/3), 4u^2=N-f11,4v^2=N+f11,f11=(y-1)/P^(1/3).
Kernel: use exact algebraic facts: (i) d(f X^I)= +-(N E + beta.F), (ii) f(c)^2=N(c)^2-|beta(c)|^2; and delta zeta_i=0 from polar identity.
E
cat > work/alg.py <<'E'
import sympy as sp, sys
sys.path.insert(0,'work')
I=sp.I
s0=sp.eye(2); sx=sp.Matrix([[0,1],[1,0]]); sy=sp.Matrix([[0,-I],[I,0]]); sz=sp.diag(1,-1)
K_=lambda A,B: sp.kronecker_product(A,B)
G=[K_(sx,s0),K_(sy,sx),K_(sy,sy),K_(sy,sz)]; g5=G[0]*G[1]*G[2]*G[3]; g0=-I*g5; I4=sp.eye(4)
t=[-I*m/2 for m in (sx,sy,sz)]
def FA(i,e,b):
    r=sp.zeros(4)
    for a in range(4):
        if a!=i: r+=-2*e[a]*G[i]*G[a]*g0
        r+=-4*b[i,a]*G[a]
        for c in range(4):
            if len({i,a,c})==3: r+=b[a,c]*G[i]*G[a]*G[c]
    return r+4*e[i]*g0
def slash(e,b):
    r=sp.zeros(4)
    for i in range(4):
        r+=-2*e[i]*G[i]*g0
        for j in range(4):
            if i!=j: r+=b[i,j]*G[i]*G[j]
    return r
def spin(c):   # c[i][j][k]: [e_i,e_j]=c e_k ; returns Omega_i
    om=lambda i,j,k: (c[i][j][k]-c[j][k][i]+c[k][i][j])/2
    out=[]
    for i in range(4):
        r=sp.zeros(4)
        for j in range(4):
            for k in range(4):
                if j!=k: r+=-om(i,j,k)*G[j]*G[k]/4
        out.append(r)
    return out
def zeros3(): return [[[sp.Integer(0)]*4 for _ in range(4)] for _ in range(4)]
def setc(c,i,j,k,v): c[i][j][k]=c[i][j][k]+v; c[j][i][k]=c[j][i][k]-v
def act(i,sc,eta): return eta*t[i].T/sc    # eta 4x2: eta_b' = t_{b'b} eta_b
def Dmat(Om,K,A3,W,e,b):
    return [Om[i]+sum((K[i,k]*G[k] for k in range(4)),sp.zeros(4))*g0/2-sp.Rational(3,2)*I*A3[i]*I4+W*G[i]/2+I*FA(i,e,b)/8 for i in range(4)]
E
cat > work/k0.py <<'E'
from alg import *
a,b,ap,bp,k,e,m,n,W,A=sp.symbols('a b ap bp k e m n W A',real=True)
p,s,u,v=sp.symbols('p s u v',real=True)
c=zeros3(); setc(c,0,1,2,a/b**2);setc(c,1,2,0,1/a);setc(c,2,0,1,1/a)
setc(c,3,0,0,-bp/b);setc(c,3,1,1,-bp/b);setc(c,3,2,2,-ap/a)
Kk=sp.zeros(4);Kk[2,3]=Kk[3,2]=k
B=sp.zeros(4);B[0,1]=m;B[1,0]=-m;B[3,2]=n;B[2,3]=-n
D=Dmat(spin(c),Kk,[0,0,A,0],W,[0,0,0,e],B)
eta=sp.Matrix([[p,-u],[-p,-u],[-I*s,I*v],[-I*s,-I*v]])
eqs=set()
for i,sc in ((0,b),(1,b),(2,a)):
    R=(D[i]*eta+act(i,sc,eta)).applyfunc(sp.expand)
    for x in R:
        for q in (sp.re(x),sp.im(x)):
            q=sp.factor(q)
            if q!=0: eqs.add(sp.numer(sp.together(q)))
E=[]
for q in eqs:
    if not any(sp.expand(q-r)==0 or sp.expand(q+r)==0 for r in E): E.append(q)
for q in E: print(q)
print('D4:',(D[3]*eta).applyfunc(sp.expand))
E
python3 work/k0.py
````

### TOOL RESULT  2027-01-02T01:03:46

````
6*A*a*b**2*u + 2*W*a*b**2*v - a**2*u - a*b**2*e*u - 2*a*b**2*k*v - a*b**2*m*v + 2*a*b**2*n*v - 2*ap*b**2*u
-2*W*b**2*p + a*s - b**2*e*s + 2*b**2*m*p + b**2*n*p + 2*b*bp*s - 2*b*v
6*A*a*b**2*p - 2*W*a*b**2*s + a**2*p + a*b**2*e*p - 2*a*b**2*k*s - a*b**2*m*s + 2*a*b**2*n*s + 2*ap*b**2*p
-2*W*b**2*v - a*u + b**2*e*u - 2*b**2*m*v + b**2*n*v + 2*b*bp*u + 2*b*p
-2*W*b**2*s - a*p + b**2*e*p + 2*b**2*m*s - b**2*n*s + 2*b*bp*p + 2*b*u
-6*A*a*b**2*v + 2*W*a*b**2*u + a**2*v + a*b**2*e*v - 2*a*b**2*k*u - a*b**2*m*u - 2*a*b**2*n*u - 2*ap*b**2*v
-6*A*a*b**2*s - 2*W*a*b**2*p - a**2*s - a*b**2*e*s - 2*a*b**2*k*p - a*b**2*m*p - 2*a*b**2*n*p + 2*ap*b**2*s
-2*W*b**2*u + a*v - b**2*e*v - 2*b**2*m*u - b**2*n*u + 2*b*bp*v - 2*b*s
D4: Matrix([[-W*s/2 - e*p/2 + k*s/2 - m*s/4 + n*s/2, W*v/2 + e*u/2 + k*v/2 - m*v/4 + n*v/2], [W*s/2 + e*p/2 - k*s/2 + m*s/4 - n*s/2, W*v/2 + e*u/2 + k*v/2 - m*v/4 + n*v/2], [I*W*p/2 - I*e*s/2 - I*k*p/2 + I*m*p/4 + I*n*p/2, -I*W*u/2 + I*e*v/2 - I*k*u/2 + I*m*u/4 + I*n*u/2], [I*W*p/2 - I*e*s/2 - I*k*p/2 + I*m*p/4 + I*n*p/2, I*W*u/2 - I*e*v/2 + I*k*u/2 - I*m*u/4 - I*n*u/2]])
````

### TOOL CALL Bash  2027-01-02T01:04:05

````
command:
cd /WORK; cat >> work/k0.py <<'E'
print('-----')
# parametrise p=R sin al, s=R cos al, u=R sin be', v=R cos be'
al,be,R=sp.symbols('al be R')
sa,ca,sb,cb=sp.symbols('sa ca sb cb')
sub={p:R*sa,s:R*ca,u:R*sb,v:R*cb}
aa=R**2*(sa*ca+sb*cb); bb_=R**2*(sa*cb+ca*sb)
import random
unk=[e,k,W,m,n,A,ap,bp]
M=sp.Matrix([[sp.diff(q,x) for x in unk] for q in E]); rhs=-sp.Matrix([q.subs({x:0 for x in unk}) for q in E])
# rational test point
def pyth(t): return (2*t/(1+t*t),(1-t*t)/(1+t*t))
t1,t2,RR=sp.Rational(1,7),sp.Rational(3,5),sp.Rational(5,4)
S1,C1=pyth(t1);S2,C2=pyth(t2)
vals={p:RR*S1,s:RR*C1,u:RR*S2,v:RR*C2}
vals[a]=vals[p]*vals[s]+vals[u]*vals[v]; vals[b]=vals[p]*vals[v]+vals[s]*vals[u]
Mn=M.subs(vals);rn=rhs.subs(vals); print('rank',Mn.rank(),'aug',Mn.row_join(rn).rank())
print(Mn.row_join(rn).rref()[0])
U=vals[s]**2-vals[p]**2+vals[u]**2-vals[v]**2; f0=vals[s]**2-vals[p]**2-vals[u]**2+vals[v]**2
print('U',U,'f0',f0,'m pred',-U/(2*vals[b]**2), 'y',f0/U)
E
python3 work/k0.py | sed -n '/-----/,$p'
````

### TOOL RESULT  2027-01-02T01:04:06

````
-----
rank 7 aug 7
Matrix([[1, 0, 0, 0, 0, 0, 0, -493/1287, -297/650], [0, 1, 0, 0, 0, 0, 0, 74936/127413, 76/325], [0, 0, 1, 0, 0, 0, 0, -272/297, 0], [0, 0, 0, 1, 0, 0, 0, 0, -152/325], [0, 0, 0, 0, 1, 0, 0, 5168/3861, 0], [0, 0, 0, 0, 0, 1, 0, -82688/88209, 0], [0, 0, 0, 0, 0, 0, 1, -121819/42075, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0]])
U 15808/7225 f0 25839/57800 m pred -152/325 y 25839/126464
````

### TOOL CALL Bash  2027-01-02T01:04:59

````
command:
cd /WORK; cat >> notes.md <<'E'
Angular Killing eq (work/k0.py): given (p,s,u,v) with a=ps+uv, b=pv+su: all of e,k,W,m,n,A,a' are fixed multiples of b'. Expect (b^2 U)'=0, W=-U'/(U^2 y'), y=f0/U.
 => local even m=0 solutions: X_I/U = Xbar_I y+q_I, c=1/(kappa U): N+1 params. Zero flux + bolt fixes all (y_b: g_Tpsi(0)=0).
m=0 odd: h_r3, beta_r both gauge (xi^3(r), tau(r)). m=1: align u_a by xi^pm, then only s=h_r1; show s=0. m=2: zero since uniaxial.
E
cat > work/k1.py <<'E'
from alg import *
def pyth(t): return (2*t/(1+t*t),(1-t*t)/(1+t*t))
def point(t1,t2,RR,bp):
    S1,C1=pyth(t1);S2,C2=pyth(t2); p,s,u,v=RR*S1,RR*C1,RR*S2,RR*C2
    a=p*s+u*v;b=p*v+s*u
    return p,s,u,v,a,b
import k0mod as km
def bgvals(p,s,u,v,a,b,bp):
    # solve background linear system
    return km.solve(p,s,u,v,a,b,bp)
if __name__=='__main__':
    for T in [(sp.Rational(1,7),sp.Rational(3,5),sp.Rational(5,4),sp.Rational(2,3)),(sp.Rational(2,7),sp.Rational(1,2),sp.Rational(3,4),sp.Rational(1,3))]:
        p,s,u,v,a,b=point(*T[:3],0); bp=T[3]; d=bgvals(p,s,u,v,a,b,bp)
        N=p*p+s*s+u*u+v*v; U=s*s-p*p+u*u-v*v; Om=2*(p*s-u*v)/a  # 4ps=a(Om+2), -4uv=a(Om-2)
        print('Om check',4*p*s-a*(Om+2), 'consts',d)
        S=sp.Symbol('S',real=True)
        c=zeros3(); setc(c,0,1,2,a/b**2);setc(c,1,2,0,1/a);setc(c,2,0,1,1/a)
        setc(c,3,0,0,-bp/b);setc(c,3,1,1,-bp/b);setc(c,3,2,2,-d['ap']/a)
        c0=[[x[:] for x in y] for y in c]
        setc(c,3,1,2,-S*a/b**3);setc(c,3,2,1,S/(a*b))
        K=sp.zeros(4);K[2,3]=K[3,2]=d['k']; K0=K.copy(); K[1,3]=K[3,1]=-Om*S/(2*N*b)
        B=sp.zeros(4);B[0,1]=d['m'];B[1,0]=-d['m'];B[3,2]=d['n'];B[2,3]=-d['n'];B0=B.copy()
        B[3,1]=S*U/(2*b**3);B[1,3]=-B[3,1]
        D0=Dmat(spin(c0),K0,[0,0,d['A'],0],d['W'],[0,0,0,d['e']],B0)
        D1=Dmat(spin(c),K,[0,0,d['A'],0],d['W'],[0,0,0,d['e']],B)
        eta=sp.Matrix([[p,-u],[-p,-u],[-I*s,I*v],[-I*s,-I*v]])
        xs=sp.symbols('x0:16',real=True); psi=sp.Matrix(4,2,lambda i,j: xs[2*(2*i+j)]+I*xs[2*(2*i+j)+1])
        eq=[]
        for i,sc in ((0,b),(1,b),(2,a)):
            assert sp.simplify(D0[i]*eta+act(i,sc,eta))==sp.zeros(4,2)
            R=D0[i]*psi+act(i,sc,psi)+(D1[i]-D0[i])*eta
            for x in R:
                x=sp.expand(x); eq+= [sp.re(x),sp.im(x)]
        M=sp.Matrix([[sp.diff(q,z) for z in list(xs)+[S]] for q in eq])
        ns=M.nullspace(); print('nullity',len(ns),'S comps',[n[16] for n in ns]); 
        for n in ns: print([sp.nsimplify(q) for q in n])
E
cat > work/k0mod.py <<'E'
from alg import *
def solve(pv,sv,uv,vv,av,bv,bpv):
    ap,k,e,m,n,W,A=x=sp.symbols('ap k e m n W A',real=True)
    a,b,bp=av,bv,bpv
    c=zeros3(); setc(c,0,1,2,a/b**2);setc(c,1,2,0,1/a);setc(c,2,0,1,1/a)
    setc(c,3,0,0,-bp/b);setc(c,3,1,1,-bp/b);setc(c,3,2,2,-ap/a)
    Kk=sp.zeros(4);Kk[2,3]=Kk[3,2]=k
    B=sp.zeros(4);B[0,1]=m;B[1,0]=-m;B[3,2]=n;B[2,3]=-n
    D=Dmat(spin(c),Kk,[0,0,A,0],W,[0,0,0,e],B)
    eta=sp.Matrix([[pv,-uv],[-pv,-uv],[-I*sv,I*vv],[-I*sv,-I*vv]])
    eq=[]
    for i,sc in ((0,b),(1,b),(2,a)):
        for q in (D[i]*eta+act(i,sc,eta)): q=sp.expand(q); eq+=[sp.re(q),sp.im(q)]
    r=sp.solve(eq,x,dict=True); assert len(r)==1
    return {str(q):r[0][q] for q in x}
E
python3 work/k1.py
````

### TOOL RESULT  2027-01-02T01:05:00

````
Om check 0 consts {'ap': 243638/126225, 'k': -1512172/9555975, 'e': -2993/14850, 'm': -152/325, 'n': -10336/11583, 'W': 544/891, 'A': 165376/264627}
nullity 2 S comps [0, 0]
[0, 119/200, 0, -15/8, 0, -119/200, 0, -15/8, 51/25, 0, -1, 0, 51/25, 0, 1, 0, 0]
[-119/200, 0, 15/8, 0, 119/200, 0, 15/8, 0, 0, 51/25, 0, -1, 0, 51/25, 0, 1, 0]
Om check 0 consts {'ap': 88657/196365, 'k': 520736/2013297, 'e': -341674/220077, 'm': -64/99, 'n': -33920/73359, 'W': 4240/6669, 'A': 135680/549081}
nullity 2 S comps [0, 0]
[0, 140/159, 0, -4/3, 0, -140/159, 0, -4/3, 75/53, 0, -1, 0, 75/53, 0, 1, 0, 0]
[-140/159, 0, 4/3, 0, 140/159, 0, 4/3, 0, 0, 75/53, 0, -1, 0, 75/53, 0, 1, 0]
````

### TOOL CALL Bash  2027-01-02T01:05:22

````
command:
cd /WORK; cat > work/k2.py <<'E'
from alg import *
import k0mod as km
t1,t2,R,bp=sp.symbols('t1 t2 R bp',positive=True)
S1,C1=2*t1/(1+t1**2),(1-t1**2)/(1+t1**2); S2,C2=2*t2/(1+t2**2),(1-t2**2)/(1+t2**2)
p,s,u,v=R*S1,R*C1,R*S2,R*C2
a=sp.factor(p*s+u*v);b=sp.factor(p*v+s*u)
d=km.solve.__wrapped__(p,s,u,v,a,b,bp) if hasattr(km.solve,'__wrapped__') else km.solve(p,s,u,v,a,b,bp)
d={q:sp.factor(d[q]) for q in d}
for q in d: print(q,d[q])
N=2*R**2;U=sp.factor(s*s-p*p+u*u-v*v);f0=sp.factor(s*s-p*p+v*v-u*u)
print('U',U,'f0',f0)
chk=lambda nm,x: print(nm,sp.factor(sp.simplify(x)))
chk('m+U/2b^2',d['m']+U/(2*b*b)); chk('a^2-b^2+U^2/4',a*a-b*b+U*U/4)
chk('n*a*b/(U bp)',d['n']*a*b/(U*bp))
# D4
eta=sp.Matrix([[p,-u],[-p,-u],[-I*s,I*v],[-I*s,-I*v]])
c=zeros3()
Kk=sp.zeros(4);Kk[2,3]=Kk[3,2]=d['k'];B=sp.zeros(4);B[0,1]=d['m'];B[1,0]=-d['m'];B[3,2]=d['n'];B[2,3]=-d['n']
D4=Dmat(spin(c),Kk,[0,0,0,0],d['W'],[0,0,0,d['e']],B)[3]
E=(-D4*eta).applyfunc(sp.factor)
pp,sp_,up,vp=E[0,0],sp.factor(E[2,0]/(-I)),-E[0,1],sp.factor(E[2,1]/I)
chk('N consistency',p*pp+s*sp_-u*up-v*vp)
Up=2*(s*sp_-p*pp+u*up-v*vp); f0p=2*(s*sp_-p*pp+v*vp-u*up)
chk("U' b/(U b')",Up*b/(U*bp)); chk("ap",pp*s+p*sp_+up*v+u*vp-d['ap']); chk("bp",pp*v+p*vp+sp_*u+s*up-bp)
y=f0/U; yp=sp.factor((f0p*U-f0*Up)/U**2)
chk("W U^2 y'/U'",d['W']*U**2*yp/Up)
chk("e + (f0' ..)", sp.factor(d['e']*N)/sp.factor(f0p)) ; chk('A-WU/2a',d['A']-d['W']*U/(2*a))
E
time python3 work/k2.py
````

### TOOL RESULT  2027-01-02T01:05:54

````
ap bp*(t1**4*t2**4 + 10*t1**4*t2**2 + t1**4 - 16*t1**3*t2**3 + 16*t1**3*t2 + 10*t1**2*t2**4 - 28*t1**2*t2**2 + 10*t1**2 + 16*t1*t2**3 - 16*t1*t2 + t2**4 + 10*t2**2 + 1)/((t1**2 + 1)*(t2**2 + 1)*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1))
k -(t1 - t2)*(t1*t2 + 1)*(6*bp*t1**4*t2**4 - 6*bp*t1**4 - 24*bp*t1**3*t2**3 - 24*bp*t1**3*t2 - 24*bp*t1*t2**3 - 24*bp*t1*t2 - 6*bp*t2**4 + 6*bp - t1**4*t2**4 + 2*t1**4*t2**2 - t1**4 - 8*t1**3*t2**3 + 8*t1**3*t2 + 2*t1**2*t2**4 - 20*t1**2*t2**2 + 2*t1**2 + 8*t1*t2**3 - 8*t1*t2 - t2**4 + 2*t2**2 - 1)/(2*R**2*(t1 + t2)*(t1*t2 - 1)*(t1*t2 - t1 + t2 + 1)**2*(t1*t2 + t1 - t2 + 1)**2)
e -(2*bp*t1**4*t2**4 - 2*bp*t1**4 - 8*bp*t1**3*t2**3 - 8*bp*t1**3*t2 - 8*bp*t1*t2**3 - 8*bp*t1*t2 - 2*bp*t2**4 + 2*bp - t1**4*t2**4 + 2*t1**4*t2**2 - t1**4 - 8*t1**3*t2**3 + 8*t1**3*t2 + 2*t1**2*t2**4 - 20*t1**2*t2**2 + 2*t1**2 + 8*t1*t2**3 - 8*t1*t2 - t2**4 + 2*t2**2 - 1)/(2*R**2*(t1 + t2)*(t1*t2 - 1)*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1))
m -(t1 - t2)*(t1*t2 + 1)/(R**2*(t1 + t2)*(t1*t2 - 1))
n -2*bp*(t1 - t2)*(t1**2 + 1)*(t2**2 + 1)*(t1*t2 + 1)/(R**2*(t1 + t2)*(t1*t2 - 1)*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1))
W bp*(t1**2 + 1)*(t2**2 + 1)/(R**2*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1))
A -2*bp*(t1 - t2)*(t1**2 + 1)*(t2**2 + 1)*(t1*t2 + 1)/(R**2*(t1*t2 - t1 + t2 + 1)**2*(t1*t2 + t1 - t2 + 1)**2)
U 8*R**2*(t1 - t2)*(t1 + t2)*(t1*t2 - 1)*(t1*t2 + 1)/((t1**2 + 1)**2*(t2**2 + 1)**2) f0 2*R**2*(t1*t2 - t1 - t2 - 1)*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1)*(t1*t2 + t1 + t2 - 1)/((t1**2 + 1)**2*(t2**2 + 1)**2)
m+U/2b^2 0
a^2-b^2+U^2/4 0
n*a*b/(U bp) -1
N consistency 0
U' b/(U b') -2
ap 0
bp 0
W U^2 y'/U' -1
e + (f0' ..) -(t1**2 + 1)*(t2**2 + 1)*(2*bp*t1**4*t2**4 - 2*bp*t1**4 - 8*bp*t1**3*t2**3 - 8*bp*t1**3*t2 - 8*bp*t1*t2**3 - 8*bp*t1*t2 - 2*bp*t2**4 + 2*bp - t1**4*t2**4 + 2*t1**4*t2**2 - t1**4 - 8*t1**3*t2**3 + 8*t1**3*t2 + 2*t1**2*t2**4 - 20*t1**2*t2**2 + 2*t1**2 + 8*t1*t2**3 - 8*t1*t2 - t2**4 + 2*t2**2 - 1)/((t1*t2 - t1 + t2 + 1)**2*(t1*t2 + t1 - t2 + 1)**2*(2*bp*t1**2*t2**2 - 2*bp*t1**2 - 8*bp*t1*t2 - 2*bp*t2**2 + 2*bp - t1**2*t2**2 - t1**2 - t2**2 - 1))
A-WU/2a 0

real	0m32.646s
user	0m32.477s
sys	0m0.136s
````

### TOOL CALL Bash  2027-01-02T01:09:55

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
VERIFIED symbolically (work/k2.py): U' b=-2 U b', W=-U'/(U^2 y'), n=U'/2a, A3=WU/2a, a^2=b^2-U^2/4. work/k1.py: m=1 => s=0.
FULL PROOF STRUCTURE (g=1, all weights by N):
 Z=H^1_{-1} (f,xi,Lam); X=closure C_c^inf; Phi': X->Z* ; <Phi'(u),zeta>=Omega(u,gamma_zeta). code pi=-n(X), E_i=F(n,e_i), K=(gdot-L_beta g)/2N.
 LemW: P=-Lap+V (V=3 or V=|K|^2+Ric(n,n)>=2/3 Pot>0, Pot=P''/P^(1/3)) iso H^1_s->H^-1_s, s=+-1 via <Pf,w^2f>=|d(wf)|^2+(V-|dlog w|^2)(wf)^2, truncated weights.
 LemW': vector, 1/2|L_eta g|^2-2|theta.eta|^2 >= |D eta|^2 -Ric-2|theta|^2. L2 Killing =0: <xi,gamma'> const on geodesics to infinity.
 KID in Z is 0: trK=0 => Pf=0 => f=0 => xi Killing =>0 => Lam const =>0. Gives estimate |zeta|_Z<=C|Phi'* zeta| => Phi' onto. Nondegeneracy by annihilator.
 tau=tr h compact: -Lap tau+3tau=decaying*u. Hence E = coercive + compact on gauge-fixed H.
 TT at AdS: <T'h,h>/2 = 1/4N|Dh|^2-1/2 N|h|^2 derived. scalars: N|Dphi|^2-4N phi^2 = N|Dphi+2phi dlogN|^2+O(1/N)phi^2.
 Kernel: polar identity => L_{V_c}k=-gamma(delta zeta_c) => k SU(2)_L inv, delta V_i=0. m=2:0. m=1: k=gamma(xi^pm X_pm) => 1 complex dim. m=0: q_I,kappa consts killed at bolt (f0(bolt)=0 as g(beta,X3)=0); rest gauge; ODE fluxes C/rho not in L2.
 Omega(k1,k2)=-+J !=0. Flux reps: omega=d(chi s3), invariant, E(s,K)=0 by U(1)_R weight, Riesz.
 Evolution weak form Omega(v,udot)=2E(v,u). Done.
TODO: numerical independent tests (nonlinear integrated identity in radial sector, m=2 and m=0 energies), verify.py, proof.md, sources.
E
wc -l probe/radial2.py; sed -n 1,40p probe/radial2.py | cut -c1-220; tail -3 runs/r2_*.log | cut -c1-200 | head -30
````

### TOOL RESULT  2027-01-02T01:09:55

````
Sat Jan  2 01:09:55 UTC 2027
81 probe/radial2.py
# Second variation of the mass in the SU(2)xU(1)-invariant sector, U(1)^3 theory, g=1, fixed fluxes.
# metric -N^2dt^2+h^2dr^2+a^2/4(s1^2+s2^2)+b^2/4(s3+Om dt)^2, A_i=al_i s3+.., A_t,Om eliminated (Routhian).
import sys, numpy as np, sympy as sp, scipy.linalg as sl
q1,q2=float(sys.argv[1]),float(sys.argv[2]); q3=q1*q2/(q1*q2-q1-q2); assert q3>0
q=[q1,q2,q3]; a0=q1*q2*q3; a1=q1*q2+q1*q3+q2*q3; a2=sum(q)
names='N a b h l1 l2 A1 A2 A3'.split(); u=sp.symbols(names); d=sp.symbols([n+'p' for n in names])
N,a,b,h,l1,l2,*al=u; Np,ap,bp,hp,l1p,l2p,*alp=d
l=[l1,l2,-l1-l2]; lp=[l1p,l2p,-l1p-l2p]; X=[sp.exp(t) for t in l]
al0=[sp.Rational(1,2)/sp.Float(t,40) for t in q]
c=[al0[1]*al0[2],al0[0]*al0[2],al0[0]*al0[1]]
p=[8*(al[1]*al[2]-c[0]),8*(al[0]*al[2]-c[1]),8*(al[0]*al[1]-c[2])]
G=lambda v:v[0]*v[1]*v[2]-sum(ci*vi for ci,vi in zip(c,v))
j=8*(G(al)-G(al0)); s=N*h*a**2*b
R=2/h*(Np*(2*a*ap*b+a**2*bp)+N*(ap**2*b+2*a*ap*bp))+s*(8/a**2-2*b**2/a**4)
R+=s*sum(-(4*alp[i]**2/(h**2*b**2)+16*al[i]**2/a**4)/(2*X[i]**2)-lp[i]**2/(2*h**2)+4/X[i] for i in range(3))
R-=sum(N*h*p[i]**2*X[i]**2/(2*a**2*b) for i in range(3))+2*N*h*j**2/(a**2*b**3)
v=list(u)+list(d); grad=[sp.diff(R,t) for t in v]
fg=sp.lambdify(v,grad,'numpy'); fh=sp.lambdify(v,[[sp.diff(x,t) for t in v] for x in grad],'numpy')
# background as functions of r
r=sp.symbols('r',positive=True); y=a0*r**2
H=a0*sp.prod([1+y/t for t in q]); H=sp.expand((y+q1)*(y+q2)*(y+q3))
W=y**2+(a2+a0)*y+a1; B=y**2+a2*y+a1; Xb=[H**sp.Rational(1,3)/(y+t) for t in q]
bg=[sp.sqrt(H**sp.Rational(1,3)*W/(a0*B)),sp.sqrt(H**sp.Rational(1,3)/a0),sp.sqrt(r**2*B/H**sp.Rational(2,3)),
    sp.sqrt(H**sp.Rational(1,3)*a0/W),sp.log(Xb[0]),sp.log(Xb[1])]+[1/(2*(y+t)) for t in q]
fb=sp.lambdify(r,bg+[sp.diff(t,r) for t in bg],'numpy')
el=[]
import mpmath as mp
mp.mp.dps=30
fbm=sp.lambdify(r,bg+[sp.diff(t,r) for t in bg],'mpmath'); fgm=sp.lambdify(v,grad,'mpmath')
for rv in (mp.mpf('0.4'),mp.mpf('1.1')):
    out=[]
    for f in range(9):
        t1=fgm(*fbm(rv))[f]; t2=mp.diff(lambda x:fgm(*fbm(x))[9+f],rv)
        out.append(float((t1-t2)/(abs(t1)+abs(t2)+mp.mpf(10)**-20)))
    print('EL residual N a b h l1 l2 A1 A2 A3:',' '.join('%.1e'%t for t in out))
def run(n,nq=400):
    x,w=np.polynomial.legendre.leggauss(nq); z=(x+1)/2; w=w/2       # z=y/(1+y)
    yy=z/(1-z); rr=np.sqrt(yy/a0); dzdr=2*a0*rr*(1-z)**2; wr=w/dzdr
    one=np.ones(nq); V=np.array([t*one for t in fb(rr)])
    g=np.array([t*one for t in fg(*V)]); Hs=np.array([[t*one for t in row] for row in fh(*V)])
tail: option used in invalid context -- 3
````

### TOOL CALL Bash  2027-01-02T01:10:36

````
command:
cd /WORK; cat > work/k3.py <<'E'
# weight +-1 block: metric perturbation 2 d rho (S1 s1 + S2 s2), psi weight block
from alg import *
import k0mod as km
t1,t2,R,bp=sp.symbols('t1 t2 R bp',positive=True)
S1_,C1=2*t1/(1+t1**2),(1-t1**2)/(1+t1**2); S2_,C2=2*t2/(1+t2**2),(1-t2**2)/(1+t2**2)
p,s,u,v=R*S1_,R*C1,R*S2_,R*C2
a=sp.factor(p*s+u*v);b=sp.factor(p*v+s*u)
d=km.solve(p,s,u,v,a,b,bp)
N=2*R**2;U=sp.factor(s*s-p*p+u*u-v*v);Om=sp.factor(2*(p*s-u*v)/a)
Sa,Sb=sp.symbols('Sa Sb')
def dD(Sa,Sb):  # first variation of D_i minus background, linear in S
    c=zeros3()
    # e4=d_rho-(Sa/b^2)X1-(Sb/b^2)X2
    setc(c,3,1,2,-Sa*a/b**3);setc(c,3,2,1,Sa/(a*b))
    setc(c,3,0,2,Sb*a/b**3);setc(c,3,2,0,-Sb/(a*b))
    K=sp.zeros(4);K[1,3]=K[3,1]=-Om*Sa/(2*N*b);K[0,3]=K[3,0]=Om*Sb/(2*N*b)
    B=sp.zeros(4);B[3,1]=Sa*U/(2*b**3);B[1,3]=-B[3,1];B[3,0]=-Sb*U/(2*b**3);B[0,3]=-B[3,0]
    return Dmat(spin(c),K,[0]*4,0,[0]*4,B)
c=zeros3(); setc(c,0,1,2,a/b**2);setc(c,1,2,0,1/a);setc(c,2,0,1,1/a)
setc(c,3,0,0,-bp/b);setc(c,3,1,1,-bp/b);setc(c,3,2,2,-d['ap']/a)
K=sp.zeros(4);K[2,3]=K[3,2]=d['k'];B=sp.zeros(4);B[0,1]=d['m'];B[1,0]=-d['m'];B[3,2]=d['n'];B[2,3]=-d['n']
D0=Dmat(spin(c),K,[0,0,d['A'],0],d['W'],[0,0,0,d['e']],B)
eta=sp.Matrix([[p,-u],[-p,-u],[-I*s,I*v],[-I*s,-I*v]])
al,be=sp.symbols('al be')
for name,psi in (('col0',sp.Matrix([[al,0],[al,0],[be,0],[-be,0]])),('col1',sp.Matrix([[0,al],[0,-al],[0,be],[0,be]]))):
  for sg in (1,-1):
    S=sp.Symbol('S'); dd=dD(S,sg*I*S); eq=[]
    for i,sc in ((0,b),(1,b),(2,a)):
        eq+=list(D0[i]*psi+act(i,sc,psi)+dd[i]*eta)
    M=sp.Matrix([[sp.diff(sp.expand(q),z) for z in (al,be,S)] for q in eq])
    pt={t1:sp.Rational(1,7),t2:sp.Rational(3,5),R:sp.Rational(5,4),bp:sp.Rational(2,3)}
    Mn=M.subs(pt).applyfunc(sp.nsimplify); print(name,sg,'rank',Mn.rank(),'rank psi',Mn[:,:2].rank())
    if Mn.rank()==3 and Mn[:,:2].rank()==2 or True:
        # print distinct rows simplified
        rows=[]
        for i in range(M.rows):
            r=[sp.factor(x) for x in M.row(i)]
            if any(x!=0 for x in r) and r not in rows and [-x for x in r] not in rows: rows.append(r); 
        for r in rows:
            rr=[x for x in r if x!=0]
            if len(rr)==1 : print('   single',r)
        print('   nrows',len(rows))
E
time python3 work/k3.py
````

### TOOL RESULT  2027-01-02T01:12:20

````
col0 1 rank 3 rank psi 2
   nrows 10
col0 -1 rank 3 rank psi 2
   single [0, 0, -(t1 - 1)*(t1 + 1)*(t1 - t2)*(t1**2 + 1)*(t2**2 + 1)**2*(t1*t2 + 1)/(4*R**3*(t1 + t2)**2*(t1*t2 - 1)**2*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1))]
   single [0, 0, -I*t1*(t1 - t2)*(t1**2 + 1)*(t2**2 + 1)**2*(t1*t2 + 1)/(2*R**3*(t1 + t2)**2*(t1*t2 - 1)**2*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1))]
   nrows 12
col1 1 rank 3 rank psi 2
   single [0, 0, (t1 - t2)*(t1**2 + 1)**2*(t2 - 1)*(t2 + 1)*(t2**2 + 1)*(t1*t2 + 1)/(4*R**3*(t1 + t2)**2*(t1*t2 - 1)**2*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1))]
   single [0, 0, I*t2*(t1 - t2)*(t1**2 + 1)**2*(t2**2 + 1)*(t1*t2 + 1)/(2*R**3*(t1 + t2)**2*(t1*t2 - 1)**2*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1))]
   nrows 12
col1 -1 rank 3 rank psi 2
   nrows 10

real	1m43.016s
user	1m42.844s
sys	0m0.088s
````

### TOOL CALL Bash  2027-01-02T01:13:05

````
command:
cd /WORK; cat >> notes.md <<'E'
m=1 (work/k3.py): weight block col0, S(1,-i): an equation row contains only S with coefficient ~ U p, U s => S=0. W=b'/(pu+sv). bg: y'=4 a0 N a (makes everything polynomial in N,a,b with known squares).
E
sed -n 41,81p probe/radial2.py | cut -c1-260; (time timeout 100 python3 probe/radial2.py 3 3) 2>&1 | tail -12 | cut -c1-200
````

### TOOL RESULT  2027-01-02T01:13:07

````
P=np.array([np.polynomial.legendre.Legendre.basis(k)(x) for k in range(n+8)]); dP=np.array([2*np.polynomial.legendre.Legendre.basis(k).deriv()(x) for k in range(n+8)])
    cols=[]  # each: 18 x nq array of (field,deriv)
    def add(f,env,denv,mult,nb=None):
        for k in range(nb or n):
            e=env*P[k]; de=(denv*P[k]+env*dP[k])*dzdr; C=np.zeros((18,nq))
            C[f]=V[f]*e if mult else e; C[9+f]=(V[9+f]*e+V[f]*de) if mult else de; cols.append(C)
    o=1-z
    add(1,o**2,-2*o,True); add(3,z*o**2,o**2-2*z*o,True,n+8)     # da/a, dh/h (dh=0 at bolt), gauge db=0
    add(4,o,-one,False); add(5,o,-one,False)
    for f in (6,7,8): add(f,z*o,1-2*z,False)
    C=np.array(cols); M=len(cols); N0=fb(1e-9)[0]; aa=fb(1e-9)[1]
    a_at0=np.zeros(M); a_at0[:n]=[aa*(-1)**k for k in range(n)]
    first=np.einsum('mfq,fq,q->m',C,g,wr)+4*N0*aa*a_at0
    scale=np.einsum('mfq,fq,q->m',abs(C),abs(g),wr)
    HC=np.einsum('fgq,mgq->mfq',Hs,C)
    Q=-np.einsum('mfq,kfq,q->mk',C,HC,wr)-4*N0*np.outer(a_at0,a_at0)
    # r^4 sum(dl_i^2) at infinity, dl=(1-z)*e, y(1-z)->1, r^4=y^2/a0^2; area factor a^2 b N/h -> a0-dependent, taken numerically
    zz=1-1e-7; yb=zz/(1-zz); Vb=fb(np.sqrt(yb/a0)); rho=Vb[0]*Vb[1]**2*Vb[2]/Vb[3]*Vb[11]/Vb[2]/yb**2
    L1=np.zeros(M); L2=np.zeros(M); L1[2*n+8:3*n+8]=1; L2[3*n+8:4*n+8]=1; L3=-L1-L2
    Q+=2*rho*sum(np.outer(t,t) for t in (L1,L2,L3))
    nt=n+16; T=[]
    for k in range(nt):
        Pk=np.polynomial.legendre.Legendre.basis(k); e=Pk(x); de=2*Pk.deriv()(x)*dzdr
        row=np.einsum('mq,q,q->m',HC[:,0],e,wr)+np.einsum('mq,q,q->m',HC[:,9],de,wr)+4*aa*a_at0*(-1)**k
        T.append(row)
    T=np.array(T)
    # solve the constraint for dh in terms of the other six functions (least squares)
    ih=np.arange(n,2*n+8); io=np.r_[np.arange(n),np.arange(2*n+8,M)]
    S=-np.linalg.lstsq(T[:,ih],T[:,io],rcond=1e-12)[0]
    res=np.abs(T[:,ih]@S+T[:,io]).max()/np.abs(T[:,io]).max()
    Z=np.zeros((M,len(io))); Z[io,np.arange(len(io))]=1; Z[ih]=S
    K=Z.T@Q@Z; K=(K+K.T)/2
    # positive reference norm: weighted L2 of the six free functions (kinetic-type weight)
    wt=V[3]*V[1]**2*V[2]/V[0]; D=np.zeros_like(K)
    for b_,f in enumerate([1,4,5,6,7,8]):
        sl_=slice(b_*n,(b_+1)*n); F=C[io][sl_,f]/(V[1] if f==1 else one)
        m=wt if f<6 else wt/V[2]**2
        D[sl_,sl_]=np.einsum('mq,kq,q->mk',F,F,wr*m)
    ev=sl.eigh(K,D,eigvals_only=True)
    print(f'q={q1:.2f},{q2:.2f},{q3:.2f} n={n} constraint res={res:.1e} negatives={(ev<-1e-7).sum()} lowest',np.round(ev[:6],5))
for n in (6,9,12,15): run(n)
EL residual N a b h l1 l2 A1 A2 A3: 1.3e-17 -6.1e-18 2.3e-17 1.0e+00 -1.7e-53 -1.7e-53 -4.9e-17 -4.9e-17 -4.9e-17
EL residual N a b h l1 l2 A1 A2 A3: 1.3e-17 1.2e-17 2.3e-17 1.0e+00 -3.4e-10 -3.4e-10 4.9e-17 4.9e-17 4.9e-17
q=3.00,3.00,3.00 n=6 constraint res=3.3e-04 negatives=0 lowest [ 4.68463 13.42713 13.95435 20.99937 39.60367 40.04546]
q=3.00,3.00,3.00 n=9 constraint res=1.9e-04 negatives=0 lowest [ 4.2503  12.56482 12.68597 18.40143 32.32949 37.18399]
q=3.00,3.00,3.00 n=12 constraint res=1.4e-04 negatives=0 lowest [ 4.15264 12.15636 12.39964 17.4186  29.07508 35.87182]
q=3.00,3.00,3.00 n=15 constraint res=1.1e-04 negatives=0 lowest [ 4.13232 12.01046 12.34005 17.06064 27.59425 35.41911]

real	0m1.822s
user	0m1.697s
sys	0m0.123s
````

### TOOL CALL Bash  2027-01-02T01:13:11

````
command:
cd /WORK; cat > work/m2.py <<'E'
# weight 2 squashing energy: int N J [2 f'^2 + (8/a^2-4/b^2-8 Om^2/N^2) f^2] drho, J=a b^2; any cubic P with a1=a0 (only P enters)
import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(5)
def run(a0,a2,n=40,nq=600):
    x,w=np.polynomial.legendre.leggauss(nq); z=(x+1)/2; w=w/2; y=z/(1-z)
    P=y**3+a2*y*y+a0*y+a0; W=y*y+(a2+a0)*y+a0; B=y*y+a2*y+a0; t=P**(1/3)
    N=np.sqrt(t*W/(a0*B)); a=np.sqrt(y*B/(4*a0*t*t)); b=np.sqrt(t/(4*a0)); Om=-2*a0/B
    yp=4*a0*N*a; drho=w/(1-z)**2/yp; J=a*b*b
    V=8/a**2-4/b**2-8*Om**2/N**2
    # f ~ rho^4 ~ y^2 at bolt, y^-2 at infinity
    Pn=np.polynomial.legendre.Legendre.basis
    F=[];Fp=[]
    for k in range(n):
        p=Pn(k); env=z**2*(1-z)**2; denv=2*z*(1-z)**2-2*z**2*(1-z)
        f=env*p(x); fz=denv*p(x)+env*2*p.deriv()(x); F.append(f); Fp.append(fz*(1-z)**2*yp)
    F=np.array(F);Fp=np.array(Fp)
    E=(Fp*(N*J*2*drho))@Fp.T+(F*(N*J*V*drho))@F.T
    M=(Fp*(N*J*2*drho))@Fp.T+(F*(N*J*(2+1/a**2)*drho))@F.T
    T=(F*(8*J/N*drho*.25))@F.T
    d=1/np.sqrt(np.diag(M)); E=E*d[:,None]*d; M=M*d[:,None]*d
    return sl.eigh(E,M,eigvals_only=True)[0], V.min()
for _ in range(8):
    a0=10**rng.uniform(.5,3); a2=a0**(1/3)*3*10**rng.uniform(0,1.5)
    print('%.3g %.3g'%(a0,a2), run(a0,a2,20), run(a0,a2,30)[0])
E
python3 work/m2.py
````

### TOOL RESULT  2027-01-02T01:13:12

````
325 336 (np.float64(1.0097028736683704), np.float64(0.020869618762989945)) 1.0042407777492877
61.4 31.8 (np.float64(1.012114715145183), np.float64(0.003940012986606829)) 1.0051669062377164
4.31 18.4 (np.float64(0.9021209993682707), np.float64(0.00027670581621222213)) 0.8771445913711565
33.2 11.3 (np.float64(1.012414677767478), np.float64(0.0021299953513449817)) 0.9740930191743293
4.19 152 (np.float64(0.9173322572260001), np.float64(0.00026853938670874867)) 0.8887071189579308
135 34.6 (np.float64(1.0143976330157842), np.float64(0.008671712638387622)) 1.0063112928496494
38.7 293 (np.float64(1.0020179646298206), np.float64(0.002479709725271964)) 0.9811708311522892
555 455 (np.float64(1.0107441353408253), np.float64(0.03557396215195594)) 1.004697877050188
````

### TOOL CALL Bash  2027-01-02T01:14:01

````
command:
cd /WORK; cat > work/b2.py <<'E'
import sys,time
from alg import *
T0=time.time()
y,al0,al2,t,N,a,b=sp.symbols('y al0 al2 t N a b',positive=True)
P=y**3+al2*y**2+al0*y+al0; W_=y*y+(al2+al0)*y+al0; B_=y*y+al2*y+al0
def red(x):
    x=sp.numer(sp.together(x)); po=sp.Poly(sp.expand(x),N,a,b); out={}
    for (i,j,k),c in po.terms():
        key=(i%2,j%2,k%2); out[key]=out.get(key,0)+c*(t*W_/(al0*B_))**(i//2)*(y*B_/(4*al0*t*t))**(j//2)*(t/(4*al0))**(k//2)
    for c in out.values():
        n=sp.Poly(sp.expand(sp.numer(sp.together(c))),t); r=[0,0,0]
        for (i,),co in n.terms(): r[i%3]+=co*P**(i//3)
        if any(sp.expand(z)!=0 for z in r): return False
    return True
# functions of y; t'=P'/(3t^2)
Py=sp.diff(P,y); ty=Py/(3*t*t)
dy=lambda f: sp.diff(f,y)+sp.diff(f,t)*ty
yp=4*al0*N*a
U=1/t; f0=y/t; Om=-2*al0/B_; Om_y=dy(Om); W=Py/(3*t*t)
ap=yp*dy(y*B_/(4*al0*t*t))/(2*a); bp=yp*dy(t/(4*al0))/(2*b); Np=yp*dy(t*W_/(al0*B_))/(2*N)
k=-2*al0*a*a*Om_y; m=-U/(2*b*b); n=2*al0*N*dy(U); A=W*U/(2*a); e=-4*al0*a*(dy(f0)-Om*dy(U)/2)
c=zeros3(); setc(c,0,1,2,a/b**2);setc(c,1,2,0,1/a);setc(c,2,0,1,1/a)
setc(c,3,0,0,-bp/b);setc(c,3,1,1,-bp/b);setc(c,3,2,2,-ap/a)
Kk=sp.zeros(4);Kk[2,3]=Kk[3,2]=k
B=sp.zeros(4);B[0,1]=m;B[1,0]=-m;B[3,2]=n;B[2,3]=-n
D=Dmat(spin(c),Kk,[0,0,A,0],W,[0,0,0,e],B)
# eta columns (p,-p,-is,-is),(-u,-u,iv,-iv). products pp,ss,ps,... known: multiply each equation by s or p (col0), v or u (col1)
pp,ss,ps=(N-f0-U)/4,(N+f0+U)/4,a*(Om+2)/4
uu,vv,uv=(N-f0+U)/4,(N+f0-U)/4,a*(2-Om)/4
p,s,u,v=sp.symbols('p s u v')
# cross products: 2(pv+su)=2b ; 2i.. offdiag beta4=0: need pv, su, pu, sv individually: pv+su=b, and (pv-su)=? from N: compute
eta=sp.Matrix([[p,-u],[-p,-u],[-I*s,I*v],[-I*s,-I*v]])
res=[]
for i,sc in ((0,b),(1,b),(2,a)):
    R=(D[i]*eta+act(i,sc,eta))
    res+=[sp.expand(q) for q in R]
# pv=(b+w)/2, su=(b-w)/2 with w=pv-su: w*b=p^2v^2-s^2u^2 ; pu*..: pu=z1, sv=z2: z1=ps*uv... use z1=p u=(p v)(u v)/v^2
w=(pp*vv-ss*uu)/b; pv=(b+w)/2; su=(b-w)/2
# multiply col0 eq by s: terms p->ps, s->ss, u->su, v->sv ; sv=(pv)(ps)/pp is ugly -> multiply also: use sv+pu=q, sv-pu=: (sv+pu)(pv+su)=ps vv+ss uv+pp uv+ps uu -> q=(..)/b ; (sv-pu)(pv+su)=ps vv+ss uv-pp uv-ps uu
q=(ps*(uu+vv)+uv*(pp+ss))/b; r=(ps*(vv-uu)+uv*(ss-pp))/b; sv=(q+r)/2; pu=(q-r)/2
def mul(expr,which):
    tab={'s':{p:ps,s:ss,u:su,v:sv},'v':{p:pv,s:sv,u:uv,v:vv}}[which]
    return sum(sp.diff(expr,g)*tab[g] for g in (p,s,u,v))
ok=True
for idx,x in enumerate(res):
    col=idx%2
    if x==0: continue
    for g in (('s',),('v',))[col]: ok&=red(sp.re(mul(x,g)) if False else mul(x,g))
print('angular D eps=0:',ok,time.time()-T0)
print('consistency', red(pp*ss-ps**2),red(uu*vv-uv**2),red(pv*su-ps*uv),red(pv*pv-pp*vv),red(sv*pu-ps*uv),red(pv*ps-pp*sv),time.time()-T0)
# radial: eta'+D4 eta=0 ; multiply: p*p'=(pp)'/2
def dr(f): return yp*(sp.diff(f,y)+sp.diff(f,t)*ty)+Np*sp.diff(f,N)+ap*sp.diff(f,a)+bp*sp.diff(f,b)
D4=D[3]*eta
tabp={p:pp,s:ps,u:pu,v:pv}
e0=D4[0,0]; c1=sum(sp.diff(e0,g)*tabp[g] for g in (p,s,u,v)); ok1=red(dr(pp)/2+c1)
e2=D4[2,0]/(-I); c2=mul(sp.expand(e2),'s'); ok2=red(dr(ss)/2+c2)
e1=-D4[0,1]; tabu={p:pu,s:su,u:uu,v:uv}; c3=sum(sp.diff(sp.expand(e1),g)*tabu[g] for g in (p,s,u,v)); ok3=red(dr(uu)/2+c3)
e3=D4[2,1]/I; c4=mul(sp.expand(e3),'v'); ok4=red(dr(vv)/2+c4)
print('radial',ok1,ok2,ok3,ok4,time.time()-T0)
E
timeout 300 python3 work/b2.py
````

### TOOL RESULT  2027-01-02T01:14:08

````
angular D eps=0: True 5.846818208694458
consistency True True True True True True 6.077565431594849
radial True True True True 7.001610040664673
````

### TOOL CALL Bash  2027-01-02T01:14:22

````
command:
cd /WORK; cat >> notes.md <<'E'
work/b2.py: D_i eps=0 (i=1..4) proved symbolically for every cubic P with a1=a0. Bolt: p=v=0,s=u; gauge holonomy 1/4*4pi=pi cancels spin sign for all charges.
NEXT: out/verify.py (claims 1-5), then proof.md.
E
cat > work/bi.py <<'E'
import sys; sys.path.insert(0,'work')
from nest import *
rng=np.random.default_rng(1)
v=rng.integers(-3,4,n).astype(float); g=lambda nm,k: v[off[nm]:off[nm]+k]
e=g('e',4); b=AS(g('b',6)); E=g('E',4); B=AS(g('B',6)); x=g('x',4);pi=3.;w=2.;W=5.; K=S(g('K',10))
L=.5*sum(x[i]*G[i] for i in range(4))-.5*pi*g0-.25j*slash(E,B)-1.5*w*I4
for i in range(4):
    M=.5*sum(K[i,k]*G[k] for k in range(4))@g0+.5*W*G[i]+.125j*FA(i,e,b)
    Z=1j*g0
    dZ=-(M.conj().T@Z+Z@M)
    T=[e[i]*I4,sum(b[j,i]*G[j] for j in range(4))@g0]
    A=np.array([t.ravel() for t in T]).T; s=np.linalg.lstsq(A,dZ.ravel(),rcond=None); print(s[0],np.abs(A@s[0]-dZ.ravel()).max())
    # perp: x_i Z - c1(E_i) - c2 B_ji g^j g0 = c*(Y L)+h.c.
    Y=[G[i]@g0*1j,1j*g0@G[i],G[i]]
    T=[E[i]*I4,sum(B[j,i]*G[j] for j in range(4))@g0]+[q@L+(q@L).conj().T for q in Y]+[1j*(q@L)-1j*(q@L).conj().T*1 for q in Y]
    A=np.array([np.r_[t.ravel().real,t.ravel().imag] for t in T]).T; r=(x[i]*Z).ravel(); r=np.r_[r.real,r.imag]
    s=np.linalg.lstsq(A,r,rcond=None); print('perp',np.round(s[0],4),np.abs(A@s[0]-r).max())
E
python3 work/bi.py
````

### TOOL RESULT  2027-01-02T01:14:22

````
[-1.+0.j -1.+0.j] 0.0
perp [-1.  -1.  -0.5  0.5 -0.  -0.   0.  -0. ] 3.552713678800501e-15
[-1.+0.j -1.+0.j] 9.930136612989092e-16
perp [ 0.  -1.  -0.5  0.5 -0.   0.  -0.   0. ] 2.08973120803209e-15
[-1.+0.j -1.+0.j] 0.0
perp [-1.  -1.  -0.5  0.5  0.  -0.   0.  -0. ] 3.143910683841434e-15
[-1.+0.j -1.+0.j] 1.2560739669470201e-15
perp [0. 0. 0. 0. 0. 0. 0. 0.] 0.0
````

### TOOL CALL Bash  2027-01-02T01:16:08

````
command:
cd /WORK; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the energy bound on the coupled linear perturbations of the Durgut-Kunduri solitons.
Units g=1. Run: python3 -I verify.py. What each PASS line covers is printed with it.
Parts 1, 2, 4 and the squashing test of part 5 are exact. The radial test of part 5 is floating point."""
import itertools, sys, time
import numpy as np
import sympy as sp
T0=time.time(); FAIL=[]
def claim(n,ok,text):
    print('CLAIM %d: %s  %s  [%.0fs]'%(n,'PASS' if ok else 'FAIL',text,time.time()-T0),flush=True)
    if not ok: FAIL.append(n)
def info(ok,text): print('   %s  %s'%('ok ' if ok else 'BAD',text),flush=True); return ok
# ---------------------------------------------------------------- Clifford algebra, numpy version
s0=np.eye(2,dtype=complex); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
G=[np.kron(sx,s0),np.kron(sy,sx),np.kron(sy,sy),np.kron(sy,sz)]; g5=G[0]@G[1]@G[2]@G[3]; I4=np.eye(4,dtype=complex); g0=-1j*g5
pairs=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; sym=[(i,j) for i in range(4) for j in range(i,4)]
eps=np.zeros((4,)*4)
for p_ in itertools.permutations(range(4)): eps[p_]=round(np.linalg.det(np.eye(4)[list(p_)]))
GG=[[G[i]@G[j] if i!=j else 0*I4 for j in range(4)] for i in range(4)]
def Sy(v):
    m=np.zeros((4,4))
    for t,(i,j) in enumerate(sym): m[i,j]=m[j,i]=v[t]
    return m
def As(v):
    m=np.zeros((4,4))
    for t,(i,j) in enumerate(pairs): m[i,j]=v[t]; m[j,i]=-v[t]
    return m
def FA(i,e,b):
    t=4*e[i]*g0
    for a in range(4):
        if a!=i: t=t-2*e[a]*G[i]@G[a]@g0
        t=t-4*b[i,a]*G[a]
        for c in range(4):
            if len({i,a,c})==3: t=t+b[a,c]*G[i]@G[a]@G[c]
    return t
def slash(e,b): return -2*sum(e[i]*G[i] for i in range(4))@g0+sum(b[i,j]*GG[i][j] for i in range(4) for j in range(4))
def Mmat(i,K,A,W,e,b): return .5*sum(K[i,k]*G[k] for k in range(4))@g0-1.5j*A[i]*I4+.5*W*G[i]+.125j*FA(i,e,b)
# ---------------------------------------------------------------- part 1
layout=[('K',10),('e',4),('b',6),('x',4),('pi',1),('E',4),('B',6),('W',1),('w',1),('dK',40),('de',16),('db',24),('R',1)]
off={}; nv=0
for nm,k in layout: off[nm]=(nv,k); nv+=k
def residual(v,flip=1):
    g=lambda nm: v[off[nm][0]:off[nm][0]+off[nm][1]]
    K=Sy(g('K')); e=g('e'); b=As(g('b')); x=g('x'); pi=g('pi')[0]; E=g('E'); B=As(g('B')); W=g('W')[0]; w=g('w')[0]; R=g('R')[0]
    dK=np.array([Sy(r) for r in g('dK').reshape(4,10)]); de=g('de').reshape(4,4); db=np.array([As(r) for r in g('db').reshape(4,6)])
    Z=np.zeros(4); M=[Mmat(i,K,Z,W,e,b) for i in range(4)]
    dM=lambda i,j: .5*sum(dK[i,j,k]*G[k] for k in range(4))@g0+.5*w*x[i]*G[j]+.125j*FA(j,de[i],db[i])
    C=-R/4*I4
    for i in range(4):
        for j in range(4):
            if i!=j: C=C+GG[i][j]@(M[i]@M[j]+dM(i,j)-.75j*(W*b[i,j]+w*B[i,j])*I4)
    H=R-(np.sum(K*K)-np.trace(K)**2+1.5*(e@e+.5*np.sum(b*b))+E@E+.5*np.sum(B*B)+pi*pi+x@x-2*(6*W*W-4.5*w*w))
    Mo=np.einsum('jij->i',dK)-np.einsum('ijj->i',dK)+pi*x-1.5*b@e-B@E
    Ga=1.5*np.trace(de)-x@E-flip*(6*np.einsum('ijkl,ij,kl',eps,b,b)-2*np.einsum('ijkl,ij,kl',eps,B,B))/16
    Bi=np.array([sum(eps[l,i,j,k]*(db[i,j,k]+x[i]*B[j,k]*2/3) for i in range(4) for j in range(4) for k in range(4)) for l in range(4)])
    L=.5*sum(x[i]*G[i] for i in range(4))-.5*pi*g0-.25j*slash(E,B)-1.5*w*I4
    return C+L.conj().T@L+.25*H*I4+.5*sum(Mo[i]*G[i] for i in range(4))@g0+.5j*Ga*g0+.375j*sum(Bi[l]*G[l] for l in range(4))@g5
def part1():
    # a polynomial of degree 2 vanishes iff it vanishes at 0, +-6e_i, 6e_i+6e_j. All numbers are dyadic and small, so the arithmetic is exact.
    worst=np.abs(residual(np.zeros(nv))).max(); E6=6*np.eye(nv)
    quad=list(range(off['dK'][0]))       # derivative entries and R enter only linearly with constant coefficients
    for i in range(nv): worst=max(worst,np.abs(residual(E6[i])).max(),np.abs(residual(-E6[i])).max())
    for i in quad:
        for j in quad:
            if i<j: worst=max(worst,np.abs(residual(E6[i]+E6[j])).max())
    r=np.random.default_rng(0); mix=max(np.abs(residual(6.*r.integers(-4,5,nv))).max() for _ in range(40))
    ok=info(worst==0,'off-shell identity: all coefficients vanish exactly')&info(mix<1e-9,'same at 40 random full jets, residual %.1e'%mix)
    bad=max(np.abs(residual(6.*r.integers(-4,5,nv),flip=-1)).max() for _ in range(3))
    ok&=info(bad>1,'NEGATIVE CONTROL: with the wrong Chern-Simons sign the residual is %.0f'%bad)
    # adjoints: sum_i (M_i^+ g^{ij}+g^{ij} M_i)=0 and (g^i M_i)^+ = g0 g^i M_i g0^-1, linear in the data
    lin=0
    for t in range(10+4+1+4+6):
        v=np.zeros(25); v[t]=8; K=Sy(v[:10]); M=[Mmat(i,K,v[10:14],v[14],v[15:19],As(v[19:25])) for i in range(4)]
        for j in range(4): lin=max(lin,np.abs(sum(M[i].conj().T@GG[i][j]+GG[i][j]@M[i] for i in range(4))).max())
        S=sum(G[i]@M[i] for i in range(4)); lin=max(lin,np.abs(S.conj().T+g0@S@g0).max())
    ok&=info(lin==0,'flux adjoint relation and Dslash^* = g0 Dslash g0^-1')
    # d_i(f X^I) = -F^I(V,e_i) on solutions of D eps=0, Lambda eps=0
    wb=0
    for t in range(10+4+1+4+6):
        v=np.zeros(25); v[t]=8; K=Sy(v[:10]); e=v[15:19]; b=As(v[19:25])
        for i in range(4):
            M=Mmat(i,K,v[10:14],v[14],e,b); wb=max(wb,np.abs(-(M.conj().T@(1j*g0)+1j*g0@M)+e[i]*I4+sum(b[j,i]*G[j] for j in range(4))@g0).max())
    for t in range(4+1+4+6+1):
        v=np.zeros(16); v[t]=8; x=v[:4]; E=v[5:9]; B=As(v[9:15]); L=.5*sum(x[i]*G[i] for i in range(4))-.5*v[4]*g0-.25j*slash(E,B)-1.5*v[15]*I4
        for i in range(4):
            Y=1j*g0@G[i]@L; wb=max(wb,np.abs(x[i]*1j*g0+E[i]*I4+sum(B[j,i]*G[j] for j in range(4))@g0-Y-Y.conj().T).max())
    ok&=info(wb==0,'bilinear identity d(f X^I) = -i_V F^I')
    z=sp.symbols('z0:8',real=True); psi=sp.Matrix([z[2*i]+sp.I*z[2*i+1] for i in range(4)]); q=lambda M: sp.expand((psi.H*sp.Matrix(4,4,lambda i,j: sp.nsimplify(complex(M[i,j])))*psi)[0])
    fz=q(I4)**2-q(1j*g0)**2-sum(q(G[i]@g0)**2 for i in range(4))
    ok&=info(sp.expand(fz)==0,'Fierz identity N^2-|beta|^2=f^2')
    return ok
# ---------------------------------------------------------------- Clifford algebra, sympy version
I=sp.I; Q_=sp.Rational
toS=lambda M: sp.Matrix(4,4,lambda i,j: sp.nsimplify(complex(M[i,j])))
GS=[toS(m) for m in G]; G0=toS(g0); E4=sp.eye(4); ts=[-I*sp.Matrix(2,2,lambda i,j: sp.nsimplify(complex(m[i,j])))/2 for m in (sx,sy,sz)]
def FAs(i,e,b):
    r=4*e[i]*G0
    for a in range(4):
        if a!=i: r+=-2*e[a]*GS[i]*GS[a]*G0
        r+=-4*b[i,a]*GS[a]
        for c in range(4):
            if len({i,a,c})==3: r+=b[a,c]*GS[i]*GS[a]*GS[c]
    return r
def slashs(e,b):
    r=sp.zeros(4)
    for i in range(4):
        r+=-2*e[i]*GS[i]*G0
        for j in range(4):
            if i!=j: r+=b[i,j]*GS[i]*GS[j]
    return r
def spin(c):
    om=lambda i,j,k: (c[i][j][k]-c[j][k][i]+c[k][i][j])/2
    return [sum((-om(i,j,k)*GS[j]*GS[k]/4 for j in range(4) for k in range(4) if j!=k),sp.zeros(4)) for i in range(4)]
def brk(items):
    c=[[[sp.Integer(0)]*4 for _ in range(4)] for _ in range(4)]
    for i,j,k,v in items: c[i][j][k]+=v; c[j][i][k]-=v
    return c
def Ds(c,K,A,W,e,b):
    O=spin(c); return [O[i]+sum((K[i,k]*GS[k] for k in range(4)),sp.zeros(4))*G0/2-Q_(3,2)*I*A[i]*E4+W*GS[i]/2+I*FAs(i,e,b)/8 for i in range(4)]
act=lambda i,sc,eta: eta*ts[i].T/sc
def bgD(a,b,ap,bp,k,e,m,n,W,A):
    c=brk([(0,1,2,a/b**2),(1,2,0,1/a),(2,0,1,1/a),(3,0,0,-bp/b),(3,1,1,-bp/b),(3,2,2,-ap/a)])
    K=sp.zeros(4); K[2,3]=K[3,2]=k; B=sp.zeros(4); B[0,1]=m; B[1,0]=-m; B[3,2]=n; B[2,3]=-n
    return Ds(c,K,[0,0,A,0],W,[0,0,0,e],B)
p,s,u,v=sp.symbols('p s u v'); ETA=sp.Matrix([[p,-u],[-p,-u],[-I*s,I*v],[-I*s,-I*v]])
# ---------------------------------------------------------------- part 2: background
y,al0,al2,t,N,a,b=sp.symbols('y alpha0 alpha2 t N a b',positive=True)
P=y**3+al2*y**2+al0*y+al0; Ww=y*y+(al2+al0)*y+al0; Bb=y*y+al2*y+al0; Py=sp.diff(P,y)
N2,a2,b2=t*Ww/(al0*Bb),y*Bb/(4*al0*t*t),t/(4*al0)
def red(x):   # exact zero test modulo N^2, a^2, b^2, t^3=P
    po=sp.Poly(sp.expand(sp.numer(sp.together(x))),N,a,b); out={}
    for (i,j,k),c in po.terms():
        key=(i%2,j%2,k%2); out[key]=out.get(key,0)+c*N2**(i//2)*a2**(j//2)*b2**(k//2)
    for c in out.values():
        r=[0,0,0]
        for (i,),co in sp.Poly(sp.expand(sp.numer(sp.together(c))),t).terms(): r[i%3]+=co*P**(i//3)
        if any(sp.expand(z)!=0 for z in r): return False
    return True
dy=lambda f: sp.diff(f,y)+sp.diff(f,t)*Py/(3*t*t)
yp=4*al0*N*a; U=1/t; f0=y/t; Om=-2*al0/Bb; W=Py/(3*t*t)
BG=dict(a=a,b=b,ap=yp*dy(a2)/(2*a),bp=yp*dy(b2)/(2*b),k=-2*al0*a*a*dy(Om),e=-4*al0*a*(dy(f0)-Om*dy(U)/2),m=-U/(2*b*b),n=2*al0*N*dy(U),W=W,A=W*U/(2*a))
Np=yp*dy(N2)/(2*N)
pp,ss,ps,uu,vv,uv=(N-f0-U)/4,(N+f0+U)/4,a*(Om+2)/4,(N-f0+U)/4,(N+f0-U)/4,a*(2-Om)/4
wd=(pp*vv-ss*uu)/b; pv=(b+wd)/2; su=(b-wd)/2
qq=(ps*(uu+vv)+uv*(pp+ss))/b; rr=(ps*(vv-uu)+uv*(ss-pp))/b; sv=(qq+rr)/2; pu=(qq-rr)/2
TAB={p:{p:pp,s:ps,u:pu,v:pv},s:{p:ps,s:ss,u:su,v:sv},u:{p:pu,s:su,u:uu,v:uv},v:{p:pv,s:sv,u:uv,v:vv}}
mul=lambda ex,g: sum(sp.diff(sp.expand(ex),h)*TAB[g][h] for h in (p,s,u,v))
def quadr(ex):  # replace products of p,s,u,v in a quadratic form by their values
    po=sp.Poly(sp.expand(ex),p,s,u,v); g=(p,s,u,v); o=0
    for mon,c in po.terms():
        L=[g[i] for i in range(4) for _ in range(mon[i])]; o+=c*TAB[L[0]][L[1]]
    return o
def part2():
    D=bgD(**BG); ok=True; z=True
    for i,sc in ((0,b),(1,b),(2,a)):
        R=D[i]*ETA+act(i,sc,ETA)
        for c in (0,1):
            for r in range(4): z&=red(mul(R[r,c],(s,v)[c])) if R[r,c]!=0 else True
    ok&=info(z,'D_i eps_a=0 along the three sphere directions, every cubic P with alpha1=alpha0')
    z=red(pp*ss-ps**2)&red(uu*vv-uv**2)&red(pv*su-ps*uv)&red(pv**2-pp*vv)&red(sv*pu-ps*uv)&red(pv*ps-pp*sv)
    ok&=info(z,'the products of p,s,u,v are consistent')
    dr=lambda f: yp*dy(f)+Np*sp.diff(f,N)+BG['ap']*sp.diff(f,a)+BG['bp']*sp.diff(f,b)
    R=D[3]*ETA; z=red(dr(pp)/2+mul(R[0,0],p))&red(dr(ss)/2+mul(R[2,0]/(-I),s))&red(dr(uu)/2+mul(-R[0,1],u))&red(dr(vv)/2+mul(R[2,1]/I,v))
    ok&=info(z,'D_rho eps_a=0')
    # gaugino: every perp quantity is a multiple of Xbar_perp, dX^I/dy=-(3/2) U Xbar_perp^I
    xr=-Q_(3,2)*U*yp; Bp=sp.zeros(4); Bp[3,2]=U*xr/(2*a); Bp[2,3]=-Bp[3,2]
    L=xr*GS[3]/2-I*slashs([0,0,0,-(f0-Om*U/2)*xr/N],Bp)/4-Q_(3,2)*E4; R=L*ETA
    z=all(red(mul(R[r,c],(s,v)[c])) for r in range(4) for c in (0,1)); ok&=info(z,'Lambda^I eps_a=0 for every vector multiplet')
    # constraints of the background, with |Xbar_perp|^2=(2/9)(6W^2-Pot), Pot=P''/t
    Pot=sp.diff(P,y,2)/t; Xp2=Q_(2,9)*(6*W*W-Pot); d2=lambda f: dr(f)
    bp,ap=BG['bp'],BG['ap']; bpp=d2(bp); app=d2(ap)
    R4=-2*(2*bpp/b+app/a)-2*(bp/b)**2-4*bp*ap/(a*b)+2/b**2-a*a/(2*b**4)
    Ep=-(f0-Om*U/2)*xr/N
    H=R4-(2*BG['k']**2+Q_(3,2)*(BG['e']**2+BG['m']**2+BG['n']**2)+Xp2*(Ep**2+Bp[3,2]**2+xr**2)-2*Pot)
    ok&=info(red(H),'Hamiltonian constraint of the background')
    # norms
    ok&=info(red(N**2-a**2*Om**2-f0**2-4*b**2),'N^2-|beta|^2 = f0^2+4b^2 > 0, so d_T is timelike')
    ok&=info(sp.simplify((BG['A']*a).subs(t,sp.Symbol('T')).subs(y,0)*sp.Symbol('T')**3/al0)==Q_(1,6),'(3/2)*Xbar.A at the bolt is (1/4) sigma_3 for all charges: holonomy -1 cancels the spin sign')
    bad=dict(BG); bad['k']=-BG['k']; D=bgD(**bad); R=D[2]*ETA+act(2,a,ETA)
    ok&=info(not red(mul(R[0,0],s)),'NEGATIVE CONTROL: reversed extrinsic curvature is not supersymmetric')
    return ok
# ---------------------------------------------------------------- part 3: coercivity inputs
def part3():
    ok=True
    # decay orders, x=1/sqrt(y), N ~ 1/x
    x=sp.Symbol('x',positive=True); Tt=sp.cbrt(1+al2*x**2+al0*x**4+al0*x**6)/x**2
    sub=lambda f: f.subs(t,sp.Symbol('T')).subs(y,x**-2).subs(sp.Symbol('T'),Tt)
    def lead(f2): # leading power of N in the square f2
        f=sp.simplify(sub(f2)); k=0
        for k in range(-12,30):
            l=sp.limit(f*x**(-k),x,0)
            if l!=0 and l!=sp.oo: return -k,l
    rat=lambda ex: sp.together(sp.expand(ex)).subs(N**2,N2).subs(a**2,a2).subs(b**2,b2)
    Om2=dy(Om)
    sq={'N':N2,'|beta|':a2*Om**2,'K_34':4*al0**2*a2**2*Om2**2,'B_12':U**2/(4*b2**2),'B_43':4*al0**2*N2*dy(U)**2,'E_4':16*al0**2*a2*(dy(f0)-Om*dy(U)/2)**2}
    want={'N':2,'|beta|':-6,'K_34':-8,'B_12':-8,'B_43':-6,'E_4':-6}
    for nm in sq:
        pw,c=lead(sq[nm]); ok&=info(pw==want[nm],'%s decays like N^(%s)'%(nm,sp.Rational(pw,2)))
    pw,c=lead(W-1); ok&=info(pw<=-4,'Xbar_I X^I-1 = O(N^-4)')
    Pot=sp.diff(P,y,2)/t; ok&=info(sp.limit(sub(Pot),x,0)==6 and sp.expand(sp.diff(P,y,2)-6*y-2*al2)==0,'potential = (6y+2 alpha2)/P^(1/3) > 0, limit 6')
    # second variation on hyperbolic space, static potential N=1/z, TT perturbations: <T'(h),h> = N|Dh|^2/2-N|h|^2 + divergence
    X=sp.symbols('x1 x2 x3 z',positive=True); z=X[3]; ep=sp.Symbol('ep')
    def T(g,order=1):
        gi=(sp.eye(4)*z**2-ep*z**2*(g.diff(ep))*z**2)
        tr=lambda e: sp.expand(sp.series(sp.expand(e),ep,0,2).removeO()) if False else sum(sp.diff(sp.expand(e),ep,k).subs(ep,0)*ep**k for k in (0,1))
        Gam=[[[tr(sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(4))/2) for k in range(4)] for j in range(4)] for i in range(4)]
        Ric=sp.zeros(4)
        for j in range(4):
            for k in range(j,4):
                Ric[j,k]=Ric[k,j]=tr(sum(sp.diff(Gam[i][j][k],X[i])-sp.diff(Gam[i][j][i],X[k])+sum(Gam[i][i][l]*Gam[l][j][k]-Gam[i][k][l]*Gam[l][j][i] for l in range(4)) for i in range(4)))
        Nn=1/z; HN=sp.Matrix(4,4,lambda i,j: tr(sp.diff(Nn,X[i],X[j])-sum(Gam[k][i][j]*sp.diff(Nn,X[k]) for k in range(4))))
        R=tr(sum(gi[i,j]*Ric[i,j] for i in range(4) for j in range(4))); LN=tr(sum(gi[i,j]*HN[i,j] for i in range(4) for j in range(4)))
        return sp.Matrix(4,4,lambda i,j: tr(Nn*Ric[i,j]-Nn*R*g[i,j]/2-6*Nn*g[i,j]+LN*g[i,j]-HN[i,j]))
    F=sp.Function('F')(X[2],z); q=sp.Function('q')(X[1])
    tests=[]
    h=sp.zeros(4); h[0,1]=h[1,0]=F/z**2; tests.append(h)
    h=sp.zeros(4); h[0,3]=h[3,0]=q*z**2; tests.append(h)          # div-free: h_xz ~ z^2
    for h in tests:
        g=sp.eye(4)/z**2+ep*h; TT=T(g); T0_=TT.subs(ep,0).applyfunc(sp.simplify); T1=TT.diff(ep)
        up=h*z**4; lhs=sum(T1[i,j]*up[i,j] for i in range(4) for j in range(4))
        Ga=lambda i,j,k: (-(1 if i==j else 0)*(1 if k==3 else 0)-(1 if i==k else 0)*(1 if j==3 else 0)+(1 if j==k else 0)*(1 if i==3 else 0))/z
        Dh=[[[sp.diff(h[i,j],X[k])-sum(Ga(l,k,i)*h[l,j]+Ga(l,k,j)*h[i,l] for l in range(4)) for k in range(4)] for j in range(4)] for i in range(4)]
        div=[sp.simplify(sum(Dh[i][j][j] for j in range(4))) for i in range(4)]
        n1=sum(Dh[i][j][k]**2 for i in range(4) for j in range(4) for k in range(4))*z**6; n0=sum(h[i,j]**2 for i in range(4) for j in range(4))*z**4
        # both sides times sqrt(g)=z^-4. difference must be a divergence: test with the Euler operator in the free function
        d=sp.expand((lhs-n1/(2*z)+n0/z)/z**4)
        fn=F if h[0,1]!=0 else q; vs=[w for w in X if fn.has(w)]
        EL=sp.diff(d,fn)-sum(sp.diff(sp.diff(d,sp.Derivative(fn,w)),w) for w in vs)+sum(sp.diff(d.coeff(sp.Derivative(fn,(w,2))) if d.has(sp.Derivative(fn,(w,2))) else 0,(w,2)) for w in vs)
        ok&=info(all(x==0 for x in T0_) and all(x==0 for x in div) and sp.simplify(EL)==0,'TT second variation at AdS: (1/4)N|Dh|^2-(1/2)N|h|^2 up to a divergence')
    al=sp.Symbol('al'); ok&=info(sp.solve(sp.diff(al*(4-al),al),al)==[2] and 4>2,'Hardy constant 4 for int N|df|^2 beats the curvature constant 2')
    return ok
# ---------------------------------------------------------------- part 4: kernel of the energy
def part4():
    ok=True; t1,t2,R,bd=sp.symbols('t1 t2 R bd',positive=True)
    sa,ca,sb,cb=2*t1/(1+t1**2),(1-t1**2)/(1+t1**2),2*t2/(1+t2**2),(1-t2**2)/(1+t2**2)
    val={p:R*sa,s:R*ca,u:R*sb,v:R*cb}; A_=p*s+u*v; B_=p*v+s*u; q=p*u+s*v; U_=s*s-p*p+u*u-v*v; F_=s*s-p*p+v*v-u*u
    zero=lambda ex: sp.cancel(sp.together(ex.subs(val)))==0
    # unknowns E1=a-b^2 e, m, n, W from the eight sphere equations, b' given
    M=sp.Matrix([[s,2*p*B_**2,p*B_**2,-2*p*B_**2],[-p,2*s*B_**2,-s*B_**2,-2*s*B_**2],[-u,-2*v*B_**2,v*B_**2,-2*v*B_**2],[v,-2*u*B_**2,-u*B_**2,-2*u*B_**2]])
    dt=sp.factor(M.det()); red2=sp.factor(sp.cancel(sp.together((dt/(B_**6)).subs(val))/sp.cancel(sp.together((A_*q).subs(val)))))
    ok&=info(red2.is_number and red2!=0,'determinant of the first 4x4 block = %s * b^6 * a * (pu+sv), nonzero'%red2)
    Wv=bd/q; m=-U_/(2*B_**2); n=-U_*bd/(A_*B_); e1=(2*B_*v-2*B_*bd*s-p*B_**2*(2*m+n-2*Wv))/s; e=(A_-e1)/B_**2
    X,k,ap=sp.symbols('X k ap')   # X=6A
    eq3=[u*(X-A_/B_**2-e-2*ap/A_)+v*(2*Wv-2*k-m+2*n),p*(X+A_/B_**2+e+2*ap/A_)+s*(-2*Wv-2*k-m+2*n),v*(-X+A_/B_**2+e-2*ap/A_)+u*(2*Wv-2*k-m-2*n),s*(-X-A_/B_**2-e+2*ap/A_)+p*(-2*Wv-2*k-m-2*n)]
    J=sp.Matrix([[sp.diff(x,w) for w in (X,k,ap)] for x in eq3]); gram=[sp.factor(J[[i for i in range(4) if i!=r],:].det()) for r in range(4)]
    print('      3x3 minors:',gram)
    mins=sum(g_**2 for g_ in gram)
    Av=Wv*U_/(2*A_)
    sub3=lambda ex: sp.cancel(sp.together(ex.subs(val)))
    sol=sp.solve([sub3(eq3[1].subs(X,6*Av)),sub3(eq3[3].subs(X,6*Av))],(k,ap),dict=True)[0]
    full={k:sol[k],ap:sol[ap]}
    c=dict(a=A_,b=B_,ap=ap,bp=bd,k=k,e=e,m=m,n=n,W=Wv,A=Av); D=bgD(**c); z=True
    for i,sc in ((0,B_),(1,B_),(2,A_)):
        Rr=D[i]*ETA+act(i,sc,ETA)
        for x in Rr: z&=(x==0) or sp.cancel(sp.together(x.subs(val).subs(full)))==0
    ok&=info(z,'solution of the sphere equations: W=b\'/(pu+sv), m=-U/2b^2, n=-U b\'/(ab), A=WU/2a')
    R4=D[3]*ETA; d={p:-R4[0,0],s:R4[2,0]/I,u:R4[0,1],v:-R4[2,1]/I}
    der=lambda f: sum(sp.diff(f,g_)*d[g_] for g_ in d)
    Z=lambda ex: sp.cancel(sp.together(ex.subs(val).subs(full)))==0
    ok&=info(Z(der(U_)*B_+2*U_*bd),'(b^2 U)\'=0')
    yy=F_/U_; ok&=info(Z(Wv*U_**2*der(yy)+der(U_)),'W U^2 y\' = -U\', y=f0/U')
    ok&=info(Z(der(A_)-ap) and Z(der(B_)-bd) and Z(der(p*p+s*s-u*u-v*v)),'the normalisations are propagated')
    ok&=info(zero(A_**2-B_**2+U_**2/4),'4a^2=4b^2-U^2')
    # weight one: metric change 2 d rho (S1 s1+S2 s2). one matrix row contains S only
    S=sp.Symbol('S'); a_,b_,N_,U0,O=sp.symbols('a_ b_ N_ U0 O',positive=True)
    def dD(Sa,Sb):
        cc=brk([(3,1,2,-Sa*a_/b_**3),(3,2,1,Sa/(a_*b_)),(3,0,2,Sb*a_/b_**3),(3,2,0,-Sb/(a_*b_))])
        K=sp.zeros(4); K[1,3]=K[3,1]=-O*Sa/(2*N_*b_); K[0,3]=K[3,0]=O*Sb/(2*N_*b_)
        B=sp.zeros(4); B[3,1]=Sa*U0/(2*b_**3); B[1,3]=-B[3,1]; B[3,0]=-Sb*U0/(2*b_**3); B[0,3]=-B[3,0]
        return Ds(cc,K,[0]*4,0,[0]*4,B)
    dd=dD(S,-I*S); be_=sp.symbols('be1 be2'); psi=sp.Matrix([[be_[0],0],[be_[0],0],[be_[1],0],[-be_[1],0]])
    sy_=sp.symbols('ap_ bp_ k_ e_ m_ n_ W_ A3_'); D0=bgD(a_,b_,*sy_)
    Rr=[(D0[i]*psi+act(i,sc,psi)+dd[i]*ETA) for i,sc in ((0,b_),(1,b_),(2,a_))]
    combo=[(Rr[0]-I*Rr[1]),(Rr[0]+I*Rr[1]),Rr[2]]; only=[]
    for x in [w for C_ in combo for w in C_]+[w for C_ in Rr for w in C_]:
        x=sp.expand(x)
        if x!=0 and not any(x.has(w) for w in be_): only.append(sp.factor(x))
    only=sorted(set(map(str,only))); print('      rows with S only:',only)
    rows=[sp.sympify(r,locals={'a_':a_,'b_':b_,'N_':N_,'U0':U0,'O':O,'S':S,'p':p,'s':s}) for r in only]
    Oval=2*(p*s-u*v)/A_; wit=[sp.cancel(sp.together(r.subs({a_:A_,b_:B_,N_:p*p+s*s+u*u+v*v,O:Oval,U0:U_}).subs(val)))/S for r in rows]
    wit=[sp.factor(w) for w in wit]; print('      value:',wit)
    ok&=info(any(w!=0 for w in wit),'weight one: the shift S is forced to vanish')
    # angular momentum: a^3 b^2 Om'/N at infinity
    x=sp.Symbol('x',positive=True); js=sp.limit((a2*b2*4*al0*a2*dy(Om)).subs(t,sp.Symbol('T')).subs(y,1/x).subs(sp.Symbol('T'),sp.cbrt(1+al2*x+al0*x**2+al0*x**3)/x),x,0)
    ok&=info(js==1/(8*al0**2)*sp.Integer(1) or sp.simplify(js*al0**2).is_number and js!=0,'a^2 b^2 a Om\'/N at infinity = %s, nonzero, so Omega is nondegenerate on the kernel'%js)
    return ok
if __name__=='__main__':
    which=sys.argv[1:] or ['1','2','3','4']
    if '1' in which: claim(1,part1(),'spinor identity')
    if '2' in which: claim(2,part2(),'background')
    if '3' in which: claim(3,part3(),'coercivity inputs')
    if '4' in which: claim(4,part4(),'kernel')
E
cd out; for i in 1 2 3 4; do (timeout 280 python3 -I verify.py $i > ../work/v$i.log 2>&1 &) ; done; sleep 100; tail -n 25 ../work/v?.log | cut -c1-700
````

### TOOL RESULT  2027-01-02T01:17:48

````
==> ../work/v1.log <==
   ok   off-shell identity: all coefficients vanish exactly
   ok   same at 40 random full jets, residual 0.0e+00
   ok   NEGATIVE CONTROL: with the wrong Chern-Simons sign the residual is 1188
   BAD  flux adjoint relation and Dslash^* = g0 Dslash g0^-1
   ok   bilinear identity d(f X^I) = -i_V F^I
   ok   Fierz identity N^2-|beta|^2=f^2
CLAIM 1: FAIL  spinor identity  [1s]

==> ../work/v2.log <==
   ok   D_i eps_a=0 along the three sphere directions, every cubic P with alpha1=alpha0
   ok   the products of p,s,u,v are consistent
   ok   D_rho eps_a=0
   ok   Lambda^I eps_a=0 for every vector multiplet
   ok   Hamiltonian constraint of the background
   ok   N^2-|beta|^2 = f0^2+4b^2 > 0, so d_T is timelike
   ok   (3/2)*Xbar.A at the bolt is (1/4) sigma_3 for all charges: holonomy -1 cancels the spin sign
   ok   NEGATIVE CONTROL: reversed extrinsic curvature is not supersymmetric
CLAIM 2: PASS  background  [10s]

==> ../work/v3.log <==
   ok   N decays like N^(1)
   ok   |beta| decays like N^(-3)
   ok   K_34 decays like N^(-4)
   ok   B_12 decays like N^(-4)
   ok   B_43 decays like N^(-3)
   ok   E_4 decays like N^(-3)
   ok   Xbar_I X^I-1 = O(N^-4)
   ok   potential = (6y+2 alpha2)/P^(1/3) > 0, limit 6
   ok   TT second variation at AdS: (1/4)N|Dh|^2-(1/2)N|h|^2 up to a divergence
   BAD  TT second variation at AdS: (1/4)N|Dh|^2-(1/2)N|h|^2 up to a divergence
   ok   Hardy constant 4 for int N|df|^2 beats the curvature constant 2
CLAIM 3: FAIL  coercivity inputs  [1s]

==> ../work/v4.log <==
   BAD  determinant of the first 4x4 block = -16*(t1**2 + 1)*(t2**2 + 1)/((t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1)) * b^6 * a * (pu+sv), nonzero
      3x3 minors: [-8*s*(p*u + s*v)/(p*s + u*v), -8*v*(p*u + s*v)/(p*s + u*v), 8*p*(p*u + s*v)/(p*s + u*v), 8*u*(p*u + s*v)/(p*s + u*v)]
   ok   solution of the sphere equations: W=b'/(pu+sv), m=-U/2b^2, n=-U b'/(ab), A=WU/2a
   ok   (b^2 U)'=0
   ok   W U^2 y' = -U', y=f0/U
   ok   the normalisations are propagated
   ok   4a^2=4b^2-U^2
      rows with S only: ['-I*S*(3*N_*U0*a_*p - 2*N_*a_**2*s + 2*N_*b_**2*s - 2*O*a_*b_**2*p)/(4*N_*a_*b_**3)', '-I*S*(N_*U0*a_*u + 2*N_*a_**2*v - 2*N_*b_**2*v - 2*O*a_*b_**2*u)/(4*N_*a_*b_**3)', '-S*(-U0*a_*v + 2*a_**2*u - 2*b_**2*u)/(4*a_*b_**3)', '-S*(3*N_*U0*a_*s + 2*N_*a_**2*p - 2*N_*b_**2*p + 2*O*a_*b_**2*s)/(4*N_*a_*b_**3)', 'I*S*(N_*U0*a_*u + 2*N_*a_**2*v - 2*N_*b_**2*v - 2*O*a_*b_**2*u)/(4*N_*a_*b_**3)', 'I*S*(U0*a_*u + 2*a_**2*v - 2*b_**2*v)/(4*a_*b_**3)', 'S*(-N_*U0*a_*v + 2*N_*a_**2*u - 2*N_*b_**2*u - 2*O*a_*b_**2*v)/(4*N_*a_*b_**3)', 'S*(-U0*a_*v + 2*a_**2*u - 2*b_**2*u)/(4*a_*b_**3)', 'S*(3*N_*U0*a_*s + 2*N_*a_**2*p - 2*N_*b_**2*p + 2*O*a_*b_**2*s)/(4*N_*a_*b_**3)']
      value: [I*(t1 - t2)*(t2**2 + 1)*(t1*t2 + 1)*(t1**4*t2 + 3*t1**3*t2**2 - 3*t1**3 + 6*t1**2*t2 - 3*t1*t2**2 + 3*t1 + t2)/(2*R**3*(t1 + t2)**2*(t1*t2 - 1)**2*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1)), I*(t1 - t2)*(t1**2 + 1)*(t2 - 1)*(t2 + 1)*(t1*t2 + 1)/(2*R**3*(t1 + t2)*(t1*t2 - 1)*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1)), (t1 - 1)*(t1 + 1)*(t1 - t2)*(t1**2 + 1)*(t2**2 + 1)**2*(t1*t2 + 1)/(4*R**3*(t1 + t2)**2*(t1*t2 - 1)**2*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1)), -(t1 - t2)*(t2**2 + 1)*(t1*t2 + 1)*(t1**4*t2**2 - t1**4 + 6*t1**3*t2 - 6*t1*t2 + t2**2 - 1)/(2*R**3*(t1 + t2)**2*(t1*t2 - 1)**2*(t1*t2 - t1 + t2 + 1)*(t1*t2 + t1 - t2 + 1)), -I*(t1 - t2)*(t1**2 + 1)*(t2 - 1)*(t2 + 
   ok   weight one: the shift S is forced to vanish
   BAD  a^2 b^2 a Om'/N at infinity = 1/(4*alpha0), nonzero, so Omega is nondegenerate on the kernel
CLAIM 4: FAIL  kernel  [45s]
````

### TOOL CALL Bash  2027-01-02T01:18:55

````
command:
cd /WORK/out; cat > ../work/patch1.py <<'E'
s=open('verify.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,(a[:60],s.count(a)); s=s.replace(a,b)
rep("        S=sum(G[i]@M[i] for i in range(4)); lin=max(lin,np.abs(S.conj().T+g0@S@g0).max())\n",
"""        K0=K-np.trace(K)/4*np.eye(4); M=[Mmat(i,K0,v[10:14],v[14],v[15:19],As(v[19:25])) for i in range(4)]
        S=sum(G[i]@M[i] for i in range(4)); lin=max(lin,np.abs(S.conj().T+g0@S@g0).max())   # tr K=0 on the background
""")
rep("'flux adjoint relation and Dslash^* = g0 Dslash g0^-1'","'flux adjoint relation, and Dslash^* = g0 Dslash g0^-1 when tr K=0'")
i=s.index("        # both sides times sqrt(g)=z^-4."); j=s.index("    al=sp.Symbol('al'); ok&=info(sp.solve")
s=s[:i]+"""        # exact pointwise form: <T'h,h> = (N/2)(|Dh|^2-(1/2)Lap|h|^2) + h^{ij} D_i h_jk N^k - (1/4) N^k d_k |h|^2
        Lap=lambda f: z**4*sum(sp.diff(f/z**2,X[i],X[i])*0 for i in range(4))+sum(z**2*sp.diff(f,w,w) for w in X)-2*z*sp.diff(f,z)
        NU=-1     # N^k = z^2 d_z(1/z) = -1 along z
        rhs=(n1-Lap(n0)/2)/(2*z)+sum(h[i,j]*z**4*Dh[j][3][i]*NU for i in range(4) for j in range(4))-Q_(1,4)*NU*sp.diff(n0,z)
        ok&=info(all(x==0 for x in T0_) and all(x==0 for x in div) and sp.simplify(sp.expand(lhs-rhs))==0,'TT second variation at AdS matches the formula of Lemma 5 (test tensor %d)'%(1+(h[0,1]==0)))
"""+s[j:]
rep("red2=sp.factor(sp.cancel(sp.together((dt/(B_**6)).subs(val))/sp.cancel(sp.together((A_*q).subs(val)))))","red2=sp.factor(sp.cancel(sp.together((dt/(B_**6)).subs(val))/sp.cancel(sp.together((A_*(p*p+s*s+u*u+v*v)).subs(val)))))")
rep("= %s * b^6 * a * (pu+sv), nonzero","= %s * b^6 * a * N, nonzero")
rep("    ok&=info(any(w!=0 for w in wit),'weight one: the shift S is forced to vanish')",
"""    ref=sp.cancel(sp.together((s*U_*(p*p+s*s+u*u+v*v)/(A_*B_**3)).subs(val))); rt=[sp.cancel(w/ref) for w in wit]; rt=[r for r in rt if r.is_number and r!=0]
    ok&=info(len(rt)>0,'weight one: one equation reads (%s) s U N S/(a b^3)=0, and s,U,N>0, so S=0'%(rt[:1] or ['?'])[0])""")
rep("print('      value:',wit)","")
rep("ok&=info(js==1/(8*al0**2)*sp.Integer(1) or sp.simplify(js*al0**2).is_number and js!=0,","ok&=info(sp.simplify(js*al0)==Q_(1,4),")
rep("    print('      rows with S only:',only)\n" if "    print('      rows with S only:',only)\n" in s else "; print('      rows with S only:',only)","")
p5='''# ---------------------------------------------------------------- part 5: tests that do not use the proof
def squash_exact():
    # weight two: h=2f b^2(s1^2-s2^2), momentum p1 (11,-22), p2 (12). Energy from the bosonic action against 2 sum_a |delta D eps_a|^2.
    f,fp,p1,p2=sp.symbols('f fp p1 p2'); A_,B_=a,b
    dc=brk([(1,2,0,2*f/a),(2,0,1,-2*f/a),(3,0,0,-fp),(3,1,1,fp)]); K=sp.zeros(4); K[0,0]=p1; K[1,1]=-p1; K[0,1]=K[1,0]=p2
    dD=Ds(dc,K,[0]*4,0,[0]*4,sp.zeros(4)); de=[act(0,b,ETA)*(-f),act(1,b,ETA)*f,sp.zeros(4,2),sp.zeros(4,2)]
    Rr=[dD[i]*ETA+de[i] for i in range(4)]; w=sum((GS[i]*Rr[i] for i in range(4)),sp.zeros(4,2))
    z=all(red(mul(w[r,c],(s,v)[c])) for r in range(4) for c in (0,1) if sp.expand(w[r,c])!=0)
    Q=0
    for R in Rr:
        for x in R:
            x=sp.expand(x); re_=sp.expand((x+x.subs(I,-I))/2); im_=sp.expand((x-x.subs(I,-I))/(2*I)); Q+=re_**2+im_**2
    Q=quadr(2*Q); En=N*(2*p1**2+2*p2**2)+8*p2*f*Om+N*(2*fp**2+(8/a**2-4/b**2)*f**2)
    d=sp.Poly(sp.expand(Q-En),f,fp,p1,p2); g=lambda *m: d.coeff_monomial(m)
    z2=all(red(g(*m)) for m in [(0,2,0,0),(0,0,2,0),(0,0,0,2),(0,1,1,0),(0,1,0,1),(0,0,1,1),(1,0,1,0),(1,0,0,1)])
    Gc=g(1,1,0,0)/2; J=a*b*b; dr=lambda F: yp*dy(F)+Np*sp.diff(F,N)+BG['ap']*sp.diff(F,a)+BG['bp']*sp.diff(F,b)
    z3=red(g(2,0,0,0)-dr(J*Gc)/J)
    return info(z and z2 and z3,'squashing sector, exact: bosonic energy = 2 sum_a |delta D eps_a|^2 + divergence, Witten spinor 0')
def squash_spectrum():
    rng=np.random.default_rng(5); lo=9
    for _ in range(12):
        A0=10**rng.uniform(.5,3); A2=A0**(1/3)*3*10**rng.uniform(0,1.5); x,w=np.polynomial.legendre.leggauss(500); z=(x+1)/2; w=w/2; yy=z/(1-z)
        PP=yy**3+A2*yy**2+A0*yy+A0; Wn=yy**2+(A2+A0)*yy+A0; Bn=yy**2+A2*yy+A0; tt=np.cbrt(PP)
        Nn=np.sqrt(tt*Wn/(A0*Bn)); an=np.sqrt(yy*Bn/(4*A0*tt**2)); bn=np.sqrt(tt/(4*A0)); On=-2*A0/Bn; ypn=4*A0*Nn*an; dr=w/(1-z)**2/ypn; J=an*bn**2
        V=8/an**2-4/bn**2-8*On**2/Nn**2; F=[];Fp=[]
        for k in range(24):
            L=np.polynomial.legendre.Legendre.basis(k); env=z**2*(1-z)**2; F.append(env*L(x)); Fp.append(((2*z*(1-z)**2-2*z**2*(1-z))*L(x)+2*env*L.deriv()(x))*(1-z)**2*ypn)
        F=np.array(F);Fp=np.array(Fp); E=(Fp*(2*Nn*J*dr))@Fp.T+(F*(Nn*J*V*dr))@F.T; M=(Fp*(2*Nn*J*dr))@Fp.T+(F*(Nn*J*(2+1/an**2)*dr))@F.T
        d=1/np.sqrt(np.diag(M)); E=E*d[:,None]*d; M=M*d[:,None]*d; c=np.linalg.cholesky(M); ci=np.linalg.inv(c); lo=min(lo,np.linalg.eigvalsh(ci@E@ci.T)[0])
    return info(lo>0.3,'squashing sector: energy/norm >= %.2f for 12 random backgrounds (numerical)'%(np.floor(lo*100)/100))
def radial(seed,q,flip=1):
    # nonlinear integrated identity for random SU(2)xU(1)-invariant data and spinors, U(1)^3 theory, compact change of the soliton
    rng=np.random.default_rng(seed); q=np.array(q,float); n=120; A0=q.prod(); A2=q.sum()
    th=np.pi*np.arange(n+1)/n; xc=np.cos(th); c=np.r_[2,np.ones(n-1),2]*(-1)**np.arange(n+1); Xm=np.tile(xc,(n+1,1)).T; dX=Xm-Xm.T
    Dm=np.outer(c,1/c)/(dX+np.eye(n+1)); Dm-=np.diag(Dm.sum(1)); yy=1.1+.9*xc; Dm=Dm/.9
    k=np.arange(0,n+1); wq=np.zeros(n+1)
    for j in range(n+1): wq[j]=2/n*(1 if 0<j<n else .5)*sum((1 if kk in (0,n) else 2)*(0 if kk%2 else 1/(1-kk*kk))*np.cos(kk*th[j]) for kk in k)*(.5*2)
    wq=wq*.9/1. 
    bump=(1-xc**2)**6; rf=lambda amp: amp*bump*sum(rng.normal()*np.cos(j*th)/(1+j) for j in range(5))
    PP=np.prod(yy[:,None]+q,1); Wn=yy**2+(A2+A0)*yy+A0; Bn=yy**2+A2*yy+A0; tt=np.cbrt(PP); Nn=np.sqrt(tt*Wn/(A0*Bn)); a0_=np.sqrt(yy*Bn/(4*A0*tt**2)); b0_=np.sqrt(tt/(4*A0)); On=-2*A0/Bn
    ypn=4*A0*Nn*a0_; Om_y=2*A0*(2*yy+A2)/Bn**2; X0=tt[:,None]/(yy[:,None]+q); al_=1/(2*(yy[:,None]+q)); f00=(yy+1)/tt; f11=(yy-1)/tt
    P_=np.sqrt(np.maximum(Nn-f00,0))/2; S_=np.sqrt(Nn+f00)/2; U_=np.sqrt(Nn-f11)/2; V_=np.sqrt(Nn+f11)/2
    eta=np.zeros((n+1,4,2),complex); eta[:,0,0]=P_;eta[:,1,0]=-P_;eta[:,2,0]=eta[:,3,0]=-1j*S_; eta[:,0,1]=eta[:,1,1]=-U_; eta[:,2,1]=1j*V_; eta[:,3,1]=-1j*V_
    E0=-((A0*0+1)*((1/(yy[:,None]+q)-yy[:,None]/(yy[:,None]+q)**2)+.5*On[:,None]/(yy[:,None]+q)**2))*(ypn/Nn)[:,None]
    an=a0_*np.exp(rf(.5)); bn=b0_*np.exp(rf(.5)); wn=np.exp(rf(.5))/ypn
    l=np.array([rf(.4) for _ in range(3)]).T; l-=l.mean(1)[:,None]; Xn=X0*np.exp(l); Al=al_+np.array([rf(.1) for _ in range(3)]).T; E=E0+np.array([rf(.5) for _ in range(3)]).T
    pi=np.array([rf(.5) for _ in range(3)]).T*Xn; pi-=Xn*((pi/Xn).mean(1))[:,None]
    k11,k33,k44=rf(.5),rf(.5),rf(.5); k34=-a0_*Om_y*ypn/(2*Nn)+rf(.5)
    for i in range(4):
        for j in range(2): eta[:,i,j]+=rf(.5)+1j*rf(.5)
    d=lambda g: (Dm@g)/(wn if g.ndim==1 else wn.reshape((-1,)+(1,)*(g.ndim-1))) if g.ndim<3 else np.einsum('ij,jkl->ikl',Dm,g)/wn[:,None,None]
    ap,bp=d(an),d(bn); J=an*bn**2; Jp=d(J)
    R=-2*(2*d(bp)/bn+d(ap)/an)-2*(bp/bn)**2-4*bp*ap/(an*bn)+2/bn**2-an**2/(2*bn**4)
    QI=.5/Xn**2; XI=1/(3*Xn); B12=-Al/bn[:,None]**2; B43=d(Al)/an[:,None]; Xp=d(Xn); Wv=Xn.sum(1)/3
    KK=2*k11**2+k33**2+k44**2+2*k34**2; tr=2*k11+k33+k44
    H=R-KK+tr**2-(QI*(E**2+B12**2+B43**2)).sum(1)-(QI*(pi**2+Xp**2)).sum(1)+4*(1/Xn).sum(1)
    M4=d(k44)+Jp/J*k44-2*bp/bn*k11-ap/an*k33-d(tr)+(QI*pi*Xp).sum(1)
    M3=d(k34)+Jp/J*k34+ap/an*k34-(QI*(-B43)*E).sum(1)
    Ga=np.array([d(QI[:,i]*E[:,i])+Jp/J*QI[:,i]*E[:,i]-flip*(1/16)*2*4*(B12[:,(i+1)%3]*(-B43[:,(i+2)%3])+(-B43[:,(i+1)%3])*B12[:,(i+2)%3]) for i in range(3)]).T
    den=np.zeros(n+1); sq=np.zeros(n+1); t2=[-.5j*m for m in (sx,sy,sz)]; ep_=d(eta)
    for r in range(n+1):
        h=eta[r]; tc=lambda M: np.trace(h.conj().T@M@h).real
        den[r]=tc(I4)*(-H[r])-2*(tc(G[2]@g0)*M3[r]+tc(G[3]@g0)*M4[r])-2*tc(1j*g0)*(Xn[r]@Ga[r])
        c=np.zeros((4,4,4))
        for i,j,k_,val in ((0,1,2,an[r]/bn[r]**2),(1,2,0,1/an[r]),(2,0,1,1/an[r]),(3,0,0,-bp[r]/bn[r]),(3,1,1,-bp[r]/bn[r]),(3,2,2,-ap[r]/an[r])): c[i,j,k_]+=val; c[j,i,k_]-=val
        om=.5*(c-np.einsum('jki->ijk',c)+np.einsum('kij->ijk',c)); K=np.diag([k11[r],k11[r],k33[r],k44[r]]); K[2,3]=K[3,2]=k34[r]
        e=np.array([0,0,0,XI[r]@E[r]]); b_=np.zeros((4,4)); b_[0,1]=XI[r]@B12[r]; b_[1,0]=-b_[0,1]; b_[3,2]=XI[r]@B43[r]; b_[2,3]=-b_[3,2]; Ag=np.array([0,0,Al[r].sum()/3/an[r],0])
        dirs=[h@t2[0].T/bn[r],h@t2[1].T/bn[r],h@t2[2].T/an[r],ep_[r]]
        De=[dirs[i]+(-.25*sum(om[i,j,k_]*GG[j][k_] for j in range(4) for k_ in range(4) if j!=k_)+Mmat(i,K,Ag,Wv[r],e,b_))@h for i in range(4)]
        sq[r]=sum(np.sum(abs(x)**2) for x in De)-np.sum(abs(sum(G[i]@De[i] for i in range(4)))**2)
        for m in range(3):
            Bp=np.zeros((4,4)); Bp[0,1]=B12[r,m]-Xn[r,m]*b_[0,1]; Bp[1,0]=-Bp[0,1]; Bp[3,2]=B43[r,m]-Xn[r,m]*b_[3,2]; Bp[2,3]=-Bp[3,2]
            L=.5*Xp[r,m]*G[3]-.5*pi[r,m]*g0-.25j*slash([0,0,0,E[r,m]-Xn[r,m]*e[3]],Bp)-1.5*(2/3*Xn[r,m]**2-2/3*Xn[r,m]*Wv[r])*I4; sq[r]+=QI[r,m]*np.sum(abs(L@h)**2)
    vol=J*wn*wq; return float((den*vol).sum()),float(4*(sq*vol).sum())
def part5():
    ok=squash_exact(); ok&=squash_spectrum()
    for seed,q in ((1,(3,3,3)),(2,(2.5,2,10)),(3,(1.3,9,1/(1-1/1.3-1/9)))):
        l,r=radial(seed,q); ok&=info(abs(l-r)<1e-6*abs(r)+1e-7,'integrated identity, nonlinear radial data, charges %s: %.9f against %.9f'%(tuple(round(float(x),3) for x in q),l,r))
    l,r=radial(1,(3,3,3),-1); ok&=info(abs(l-r)>1e-4,'NEGATIVE CONTROL: wrong Chern-Simons sign gives %.6f against %.6f'%(l,r))
    return ok
if __name__=='__main__':'''
rep("if __name__=='__main__':",p5)
rep("or ['1','2','3','4']","or ['1','2','3','4','5']")
rep("    if '4' in which: claim(4,part4(),'kernel')","    if '4' in which: claim(4,part4(),'kernel')\n    if '5' in which: claim(5,part5(),'independent tests')")
open('verify.py','w').write(s)
E
python3 ../work/patch1.py; for i in 1 3 4 5; do (timeout 280 python3 -I verify.py $i > ../work/v$i.log 2>&1 &) ; done; sleep 60; tail -n 16 ../work/v[1345].log | cut -c1-400
````

### TOOL RESULT  2027-01-02T01:19:55

````
==> ../work/v1.log <==
   ok   off-shell identity: all coefficients vanish exactly
   ok   same at 40 random full jets, residual 0.0e+00
   ok   NEGATIVE CONTROL: with the wrong Chern-Simons sign the residual is 1188
   ok   flux adjoint relation, and Dslash^* = g0 Dslash g0^-1 when tr K=0
   ok   bilinear identity d(f X^I) = -i_V F^I
   ok   Fierz identity N^2-|beta|^2=f^2
CLAIM 1: PASS  spinor identity  [1s]

==> ../work/v3.log <==
   ok   N decays like N^(1)
   ok   |beta| decays like N^(-3)
   ok   K_34 decays like N^(-4)
   ok   B_12 decays like N^(-4)
   ok   B_43 decays like N^(-3)
   ok   E_4 decays like N^(-3)
   ok   Xbar_I X^I-1 = O(N^-4)
   ok   potential = (6y+2 alpha2)/P^(1/3) > 0, limit 6
   ok   TT second variation at AdS matches the formula of Lemma 5 (test tensor 1)
   ok   TT second variation at AdS matches the formula of Lemma 5 (test tensor 2)
   ok   Hardy constant 4 for int N|df|^2 beats the curvature constant 2
CLAIM 3: PASS  coercivity inputs  [1s]

==> ../work/v4.log <==
   ok   determinant of the first 4x4 block = -8 * b^6 * a * N, nonzero
      3x3 minors: [-8*s*(p*u + s*v)/(p*s + u*v), -8*v*(p*u + s*v)/(p*s + u*v), 8*p*(p*u + s*v)/(p*s + u*v), 8*u*(p*u + s*v)/(p*s + u*v)]
   ok   solution of the sphere equations: W=b'/(pu+sv), m=-U/2b^2, n=-U b'/(ab), A=WU/2a
   ok   (b^2 U)'=0
   ok   W U^2 y' = -U', y=f0/U
   ok   the normalisations are propagated
   ok   4a^2=4b^2-U^2
   BAD  weight one: one equation reads (?) s U N S/(a b^3)=0, and s,U,N>0, so S=0
   ok   a^2 b^2 a Om'/N at infinity = 1/(4*alpha0), nonzero, so Omega is nondegenerate on the kernel
CLAIM 4: FAIL  kernel  [47s]

==> ../work/v5.log <==
   ok   squashing sector, exact: bosonic energy = 2 sum_a |delta D eps_a|^2 + divergence, Witten spinor 0
   ok   squashing sector: energy/norm >= 0.88 for 12 random backgrounds (numerical)
   ok   integrated identity, nonlinear radial data, charges (3.0, 3.0, 3.0): -0.563479663 against -0.563479663
   ok   integrated identity, nonlinear radial data, charges (2.5, 2.0, 10.0): -1.767811726 against -1.767811726
   ok   integrated identity, nonlinear radial data, charges (1.3, 9.0, 8.357): -3.864276834 against -3.864276834
   ok   NEGATIVE CONTROL: wrong Chern-Simons sign gives -0.569068 against -0.563480
CLAIM 5: PASS  independent tests  [1s]
````

### TOOL CALL Bash  2027-01-02T01:21:24

````
command:
cd /WORK/out; date -u; cat > ../work/patch2.py <<'E'
s=open('verify.py').read()
a=s.index("    ref=sp.cancel("); b=s.index("    # angular momentum: a^3 b^2")
s=s[:a]+"""    ref=sp.cancel(sp.together((s*U_/(A_*B_**2)).subs(val))); rt=[sp.cancel(w/ref) for w in wit]; rt=[r for r in rt if r.is_number and r!=0]
    ok&=info(len(rt)>0,'weight one: one equation reads (%s) s U S/(a b^2)=0 with s,U>0, so S=0'%(rt[:1] or ['?'])[0])
"""+s[b:]
s=s.replace("claim(1,part1(),'spinor identity')","claim(1,part1(),'off-shell Witten-Nester identity with vector multiplets, for all C_IJK (exact)')")
s=s.replace("claim(2,part2(),'background')","claim(2,part2(),'two Killing spinors, d_T timelike, for every soliton of the family (exact)')")
s=s.replace("claim(3,part3(),'coercivity inputs')","claim(3,part3(),'decay rates and constants used in the coercivity proof (exact, the estimate itself is proved in proof.md)')")
s=s.replace("claim(4,part4(),'kernel')","claim(4,part4(),'algebra of the zero modes and the nonzero symplectic pairing (exact, the reduction to it is proved in proof.md)')")
s=s.replace("claim(5,part5(),'independent tests')","claim(5,part5(),'consistency tests of the energy formula behind the theorem (the uniform bound itself is proved in proof.md)')")
s=s.replace("""        Lap=lambda f: z**4*sum(sp.diff(f/z**2,X[i],X[i])*0 for i in range(4))+sum(z**2*sp.diff(f,w,w) for w in X)-2*z*sp.diff(f,z)""","""        Lap=lambda f: sum(z**2*sp.diff(f,w,w) for w in X)-2*z*sp.diff(f,z)""")
s=s.replace("sp.expand(sp.series(sp.expand(e),ep,0,2).removeO()) if False else ","")
s=s.replace("-((A0*0+1)*((1/","-(((1/").replace("wq=wq*.9/1. ","wq=wq*.9")
if "sys.exit(1 if FAIL else 0)" not in s:
    s=s.rstrip()+"\n    print('ALL CLAIMS PASS' if not FAIL else 'FAILED: %s'%FAIL); sys.exit(1 if FAIL else 0)\n"
open('verify.py','w').write(s)
E
python3 ../work/patch2.py; mkdir -p src runs; cp ../probe/radial2.py src/radial_energy.py
(python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../work/exit.txt) &
for c in "3 3" "2 5" "1.3 9" "10 1.2"; do set -- $c; OMP_NUM_THREADS=1 timeout 110 python3 -I src/radial_energy.py $1 $2 > runs/radial_$1_$2.log 2>&1 & done; wait; cat ../work/exit.txt; grep -c "ok " check_output.txt; grep -E "CLAIM|BAD|ALL|weight one|Error" check_output.txt; tail -qn1 runs/*.log | cut -c1-170
cat sources.md | cut -c1-260
````

### TOOL CALL Bash  2027-01-02T01:21:27

````
command:
cd /WORK; P=../..//TOOLS/read_paper.py; grep -n "spin\^\|spin \$^\|incompatible with Witten\|remains open whether" /PAPERS/2508.19108.txt | cut -c1-500 | tail -8; python3 -I $P 1201.0463 --grep "canonical energy" 2>/dev/null | cut -c1-260 | head -14; python3 -I $P hep-th/0611111 --grep "instab" 2>/dev/null| cut -c1-400 | head -8; python3 -I ../..//TOOLS/list_issues.py PC-7537 | head -5; python3 -I ../..//TOOLS/list_citing.py 2111.06831 --grep stab,pertur,linear,energy | cut -c1-200 | head -20
````

### TOOL CALL WebSearch  2027-01-02T01:21:27

````
query:
linear stability supersymmetric AdS5 soliton gauged supergravity vector multiplets canonical energy positive Killing spinor coupled perturbations uniform boundedness

mode:
standard
````

### TOOL CALL WebSearch  2027-01-02T01:21:28

````
query:
"canonical energy" second variation Witten-Nester identity supersymmetric background linear stability theorem asymptotically AdS solitons thesis OR github.io OR Zenodo

mode:
standard
````

### TOOL RESULT  2027-01-02T01:22:23

````
Sat Jan  2 01:21:24 UTC 2027
[1]   Done                    ( python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../work/exit.txt )
[2]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/radial_energy.py $1 $2 > runs/radial_$1_$2.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/radial_energy.py $1 $2 > runs/radial_$1_$2.log 2>&1
[4]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/radial_energy.py $1 $2 > runs/radial_$1_$2.log 2>&1
[5]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/radial_energy.py $1 $2 > runs/radial_$1_$2.log 2>&1
exit 0
39
CLAIM 1: PASS  off-shell Witten-Nester identity with vector multiplets, for all C_IJK (exact)  [1s]
CLAIM 2: PASS  two Killing spinors, d_T timelike, for every soliton of the family (exact)  [11s]
CLAIM 3: PASS  decay rates and constants used in the coercivity proof (exact, the estimate itself is proved in proof.md)  [12s]
   ok   weight one: one equation reads (1/4) s U S/(a b^2)=0 with s,U>0, so S=0
CLAIM 4: PASS  algebra of the zero modes and the nonzero symplectic pairing (exact, the reduction to it is proved in proof.md)  [57s]
CLAIM 5: PASS  consistency tests of the energy formula behind the theorem (the uniform bound itself is proved in proof.md)  [58s]
ALL CLAIMS PASS
q=1.30,9.00,8.36 n=15 constraint res=6.6e-05 negatives=0 lowest [ 4.21349  6.74926 12.30475 13.07265 15.35223 18.79833]
q=10.00,1.20,15.00 n=15 constraint res=1.4e-04 negatives=0 lowest [ 3.97797  4.6699   9.42007 13.71858 14.21715 16.44834]
q=2.00,5.00,3.33 n=15 constraint res=1.0e-04 negatives=0 lowest [ 4.10613 11.70763 12.40646 16.47526 24.16478 33.13079]
q=3.00,3.00,3.00 n=15 constraint res=1.1e-04 negatives=0 lowest [ 4.13232 12.01046 12.34005 17.06064 27.59425 35.41911]
# Sources opened
- arXiv:2111.06831, https://arxiv.org/abs/2111.06831. Sections 2 and 3. Background solution, timelike Killing field, evanescent ergosurface, expectation of linear instability.
- arXiv:1810.03026, https://arxiv.org/abs/1810.03026. Abstract and Theorem 10.1. Scalar wave instability for asymptotically flat or Kaluza-Klein ends.
- arXiv:2508.19108, https://arxiv.org/abs/2508.19108. Abstract and parts of section 5. BPS inequalities in minimal gauged supergravity with exact Maxwell field.
- arXiv:2307.02466, https://arxiv.org/abs/2307.02466. Section 3. Linearized gravitational perturbations of a related family named as a challenging problem.
- arXiv:1607.06828, https://arxiv.org/abs/1607.06828. Section 2.5. Energy from a causal Killing field degenerates on the evanescent ergosurface, while a timelike one gives a norm for scalar waves.
- arXiv:1609.01733, https://arxiv.org/abs/1609.01733. Section 1.3. Scalar waves on asymptotically flat microstate geometries are bounded with a loss of derivatives.
- arXiv:2007.04283, https://arxiv.org/abs/2007.04283. Abstract, introduction and start of section 3. Scalar boundedness together with slow decay on a soliton.
- arXiv:hep-th/0611111, https://arxiv.org/abs/hep-th/0611111. Section 4. Witten-Nester positivity used as a stability argument for a supersymmetric background.
- arXiv:0909.3289, https://arxiv.org/abs/0909.3289. Abstract and parts of sections 5.4, 7.2 and 9. Smooth AdS solitons that violate the usual BPS bound.
- arXiv:2508.19108, https://arxiv.org/abs/2508.19108. Also the remarks after Corollary 5.2.1. The use of spin^c structures in Witten's method is called open.
- arXiv:1201.0463, https://arxiv.org/abs/1201.0463. Abstract and headings. Canonical energy method.
- arXiv:1407.3355, https://arxiv.org/abs/1407.3355. Abstract. Witten-Nester positivity in extended supergravities.
- arXiv:2212.12685, https://arxiv.org/abs/2212.12685. Abstract and headings. Scalar normal modes on another AdS soliton.
````

### TOOL RESULT  2027-01-02T01:22:25

````
1815:Subtleties of $F$’s exactness also arise tacitly when solving the Dirac equation, $\gamma^{I}\nabla_{I}\varepsilon=0$. The connection, $\nabla_{a}$, is constructed to be gauge covariant; in particular, under $A_{a}\to A_{a}+D_{a}\lambda$, if $\varepsilon\to\mathrm{e}^{\mathrm{i}\lambda}\varepsilon$, then $\nabla_{a}\varepsilon\to\mathrm{e}^{\mathrm{i}\lambda}\nabla_{a}\varepsilon$. However, on a manifold, changing from one coordinate patch to another also transforms $A_{a}$ in a formally 
    7: We establish a new criterion for the dynamical stability of black holes in $D \geq 4$ spacetime dimensions in general relativity with respect to axisymmetric perturbations: Dynamical stability is equivalent to the positivity of the canonical energy, $\E
   27: equivalent to the positivity of the canonical energy, ${\mathcal{E}}$, on a
  238: we define a quantity ${\mathcal{E}}$—called the canonical energy —which is quadratic in the perturbation
  302: canonical energy
  310: which differs from the canonical energy evaluated on $\mathscr{S}(t)$
  353: we have just seen that the canonical energy is
  386: remarkably simple: Evaluate the canonical energy ${\mathcal{E}}$ of initial data
  464: and for which the flux of canonical energy through $\mathscr{H}^{+}$ (or $\mathscr{I}^{+}$ if one instead
  469: In the next section, we impose our horizon gauge conditions, define canonical energy, and establish
  470: many of its properties. In section 3 we prove our results on the flux of canonical energy at infinity and
  486: ## 2 Canonical Energy
  752: In this subsection, we will develop the machinery needed to define the canonical energy and
 1113: ### 2.3 Second variations and canonical energy
 1140: where we have defined the canonical energy by
   62: lead to instabilities. Bogomol’nyi bounds are useful for displaying
   63: instabilities within such a restricted symmetry class. For instance,
  473: total energy, and therefore cannot cause an instability. We will now
  644: possible instabilities would arise in the massive Kaluza-Klein tensor
  756: instabilities that arise when the ${\cal N}=1$ supergravity with
0 issue(s) name PC-7537
== public issues that name 2111.06831: 3
  #13592 2026-12-29  [Challenge] PC-7538: settled[0] quotes arXiv:1812.04268 Theorem 1 while stripping 3+1D, spherical symmetry, Einstein–massless Vlas  type:challenge,challenge-upheld
  #13181 2026-12-29  [PC-5379] Solution: Orthotoric ends with two smooth axes and inhomogeneous lens-space counterexamples  type:solution,no-checker,accepted
  #6333 2026-12-24  [PC-5378] Solution: Smoothness, resonance, and separable-base no-go theorems for STU AdS5 supersymmetric black rings  type:solution,no-checker,needs-credit-info,accepted
== papers that cite 2111.06831: 2, 0 with stab/pertur/linear/energy
````

### TOOL RESULT  2027-01-02T01:22:31

````
Web search results for query: ""canonical energy" second variation Witten-Nester identity supersymmetric background linear stability theorem asymptotically AdS solitons thesis OR github.io OR Zenodo"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1603.02530"},{"title":"Stability, Instability, Canonical Energy and Charged Black Holes","url":"https://arxiv.org/pdf/1306.6087"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1201.0463"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1603.02530"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1306.6087"},{"title":"The General Supersymmetric Solution of Topologically Massive Supergravity","url":"https://arxiv.org/pdf/0807.2613"},{"title":"Stability of Black Holes and Black Branes","url":"https://ar5iv.arxiv.org/html/1201.0463"},{"title":"On the Stability of String Theory Vacua","url":"https://arxiv.org/pdf/2112.10795"},{"title":"Stability of Horava-Witten Spacetimes","url":"https://arxiv.org/pdf/hep-th/0501212"},{"title":"The Stability of D-term Cosmic Strings","url":"https://arxiv.org/pdf/hep-th/0701115"}]

The search didn't turn up what you asked for. None of the results is a thesis, GitHub Pages page, or Zenodo record, and none directly connects canonical energy to a Witten-Nester identity on a supersymmetric background for AdS solitons. The results are still useful background.

- **Canonical energy as a stability tool:** Hollands and Wald's method treats canonical energy as the second variation of the energy, and it reduces stability questions to its positivity on a subspace of linearized solutions. Dynamical stability is equivalent to the positivity of the canonical energy, E, on a subspace, T, of linearized solutions that have vanishing linearized ADM charges (arXiv:1201.0463, Hollands and Wald, "Stability of Black Holes and Black Branes"). Keir's paper (arXiv:1306.6087) extends the same idea to scalar and p-form fields coupled to gravity, in asymptotically flat settings.

- **Hairy AdS black holes:** Hyun, Park and Yi (arXiv:1603.02530) build a modified canonical energy from the Euler-Lagrange expression alone, rather than from the Lagrangian. They apply it to extremal rotating hairy black holes in three dimensions.

- **Witten-Nester energy:** This is the positive-energy argument that the canonical energy search was meant to connect to. In the Horava-Witten setting, the argument uses a commuting spinor that tends to a background Killing spinor and satisfies a Witten condition (arXiv:hep-th/0501212). The Nester-Witten identity for topologically massive gravity (arXiv:0807.2613) fails to give a general positivity result because its bulk term has indefinite sign, which is a useful caution for AdS3 backgrounds.

- **Gap:** I found no source that combines the canonical energy second variation with the Witten-Nester identity for supersymmetric AdS solitons. Searching for the specific thesis, github.io, or Zenodo entries by name, or for "Hollands-Wald canonical energy supersymmetric AdS soliton", may locate them.


````

### TOOL RESULT  2027-01-02T01:22:31

````
Web search results for query: "linear stability supersymmetric AdS5 soliton gauged supergravity vector multiplets canonical energy positive Killing spinor coupled perturbations uniform boundedness"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2111.06831v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2111.06831"},{"title":"# Supersymmetric asymptotically locally  $AdS_5$ gravitational solitons","url":"https://web3.arxiv.org/pdf/2307.02466"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2111.06831"},{"title":"Supersymmetric asymptotically locally AdS$_5$ gravitational solitons","url":"https://arxiv.org/pdf/2307.02466"},{"title":"mun.ca","url":"https://research.library.mun.ca/16110/1/converted.pdf"},{"title":"Supersymmetric asymptotically locally AdS5 gravitational solitons","url":"https://ar5iv.labs.arxiv.org/html/2307.02466"},{"title":"Supersymmetric multi-charge solitons in AdS$_5$","url":"https://arxiv.org/pdf/2111.06831"},{"title":"Supersymmetric AdS Solitons and the interconnection of different vacua of ${\\cal N}=4$ Super Yang-Mills","url":"https://arxiv.org/pdf/2402.18482"},{"title":"SCFT deformations via uplifted solitons","url":"https://arxiv.org/pdf/2406.01685"}]

The search found the construction papers for these solitons and a stability discussion, but nothing on the specific linear stability analysis you described (canonical energy, Killing spinor coupled perturbations, uniform boundedness).

- **The solitons:** Durgut and Kunduri built supersymmetric, asymptotically AdS5 soliton solutions of five-dimensional gauged supergravity coupled to arbitrarily many vector multiplets, generalizing the U(1)^3 solitons of Chong, Cvetič, Lu, and Pope. These generalize the supersymmetric solitons of U(1)3 gauged supergravity previously constructed by Chong, Cvetic, Lu, and Pope. Their global analysis is in arXiv:2111.06831, and a later paper, arXiv:2307.02466, covers SU(2)×U(1)-invariant solitons.

- **Stability, as the papers state it:** The authors argue the U(1)^3 solitons should be nonlinearly unstable. They show that the soliton spacetimes contain evanescent ergosurfaces and argue that, as a result, these solitons should be nonlinearly unstable. In the 2023 paper, they suggest the vector-multiplet solitons may instead be nonlinearly stable, since the absence of such tapping mechanisms suggests that the supersymmetric solitons constructed here could be nonlinearly stable.

- **Linear stability results:** The closest linear result is for the non-supersymmetric Eguchi-Hanson-AdS5/Z_p soliton. It was shown that, similar to AdS, the geometry admits a normal mode spectrum, so that scalar modes neither grow nor decay in time. That analysis covers scalar wave equation modes, not coupled gravitational or gauge-field perturbations in the supersymmetric vector-multiplet setting.

The search did not return a paper that does a canonical-energy or uniform-boundedness analysis of coupled perturbations of the supersymmetric vector-multiplet AdS5 soliton. A targeted search on "canonical energy" with "soliton" or "Killing spinor" might surface one, though I haven't run it.


````

### TOOL CALL Bash  2027-01-02T01:22:37

````
command:
cd /WORK; sed -n 1815,1830p /PAPERS/2508.19108.txt | cut -c480-2600; P=../..//TOOLS/read_paper.py; python3 -I $P hep-th/0701115 2>/dev/null | sed -n 1,40p | cut -c1-900; python3 -I $P hep-th/0701115 --grep "perturbation" 2>/dev/null | cut -c1-240 | head -14; sed -n 470,476p /PAPERS/hep-th_0611111.txt
````

### TOOL CALL WebSearch  2027-01-02T01:22:38

````
query:
"A tale of spinors and positive energy theorems" thesis 2026

mode:
standard
````

### TOOL RESULT  2027-01-02T01:22:38

````
Exit code 2
$ in a formally identical way. Thus, $\varepsilon$ must also transform by a phase to keep $\nabla_{a}$ covariant. Hence, in principle one could get merely a $\mathrm{spin}^{c}$ structure, rather than a spin structure. This appears to be incompatible with Witten’s method though because $\gamma^{I}\nabla_{I}\varepsilon=0$ is solved subject to the boundary condition, $\varepsilon\to\varepsilon_{k}$, in which $\varepsilon_{k}$ is a true spinor, not a section of a non-trivial $\mathrm{spin}^{c}$ bundle. Therefore, imposing the required boundary condition breaks the gauge covariance. If $F$ were exact though, the issue is avoided. It remains open whether Witten’s method can be adjusted in any way to accommodate $\mathrm{spin}^{c}$ structures.



tic charge. Another subtlety explained by [ 50 ] is that the 4D minimal supergravity has two distinct vacuum states, one of which has a non-zero magnetic charge determined by the cosmological constant.

constraint equations that in a purely electrovacuum spacetime with non-zero magnetic field, their modified dominant energy condition never holds.

ss-section topology) and equation 5.42 below, but the analytic steps required - including the Dirac equation analysis in appendix A - are not given in [ 22 ] .







cache file: /PAPERS/hep_th_0701115.txt (279 lines)
# The Stability of D-term Cosmic Strings

arXiv:hep-th/0701115 (fetched 2027-01-02)

## Abstract

In this note, which is based on hep-th/0611111 , we review the stability of the static, positive deficit angle D-term string solutions of D=4, N=1 supergravity with a constant Fayet-Iliopoulos term. We prove the semi-classical stability of this class of solutions using standard positive energy theorem techniques. In particular, we discuss how the negative deficit angle D-term string, which also solves the Killing spinor equations, violates the dominant energy condition and so is excluded from our arguments.

Full text source: arxiv html

section headings:
   30: ## Introduction
   42: ## The $D$-term string in ${\cal N}=1$ supergravity
  142: ## Negative deficit angle D-term strings
  152: ## The positive energy theorem and semi-classical stability
  207: ### Acknowledgments
  211: ## References
   38: is usually defined using such Bogomol’nyi-type arguments [ 6 , 11 ] . However, as noted in [ 11 ] , a Bogomol’nyi bound does not prove the stability of such local string solutions, as one is implicitly assuming that the solutions
  171: three-dimensional subsurface $M$. In order to evaluate the Witten-Nester total four-momentum explicitly for a particular solution, the surface charge integral must be regulated [ 13 ] . One must wrap the spatial worldvolume of the st
  179: In order to prove the positivity of the Witten-Nester four-momentum we now turn to the volume integral expression. We want to show that an arbitrary on-shell perturbation of a supersymmetric
  185: allowing for the most general perturbations. A lengthy calculation using
  203: Our result proves that the positive deficit angle D-term string is stable against perturbations that vanish asymptotically, but are arbitrarily large in the bulk. An analogous result holds for point-like sources in three-dimensional 
sed: can't read /PAPERS/hep-th_0611111.txt: No such file or directory
````

### TOOL CALL Bash  2027-01-02T01:22:38

````
command:
cd /WORK; (python3 -I ../..//TOOLS/list_citing.py 2508.19108 --grep spinor,energy,stab; python3 -I ../..//TOOLS/list_citing.py hep-th/0701115 --grep soliton,AdS,stab,energy) | cut -c1-200 | head -40
````

### TOOL RESULT  2027-01-02T01:22:42

````
Web search results for query: ""A tale of spinors and positive energy theorems" thesis 2026"

Links: [{"title":"Positive Energy Theorems for Spin Initial Data with Charge","url":"https://arxiv.org/html/2509.05244v1"},{"title":"On energy bounds in asymptotically locally AdS spacetimes","url":"https://arxiv.org/html/2508.19108v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.11728"},{"title":"Charged parallel spinors and applications to mass--charge inequalities","url":"https://arxiv.org/pdf/2607.05980"},{"title":"Spinor Formulations for Gravitational Energy-Momentum","url":"https://arxiv.org/pdf/gr-qc/0209100"},{"title":"Positive Energy Theorems for Spin Initial Data with Charge","url":"https://arxiv.org/pdf/2509.05244"},{"title":"Positive energy theorems in General Relativity","url":"https://arxiv.org/pdf/1302.3405"},{"title":"Lectures on gravitation","url":"https://arxiv.org/pdf/1703.05155"},{"title":"Dark Energy: Observational Evidence and Theoretical Models","url":"https://arxiv.org/pdf/1502.04177"},{"title":"A Spinor Approach to Penrose Inequality","url":"https://arxiv.org/pdf/2009.00480"}]

I couldn't find a thesis with the exact title "A tale of spinors and positive energy theorems" in the results. The search returned related 2025–2026 work on positive energy theorems and spinors, but none of it is identified as that thesis.

- **Raulot, charged spin initial data (Sept 2025):** This paper proves positive energy theorems for spin initial data with charge in dimensions n ≥ 4, and it treats the equality case through super-covariantly constant spinors. The equality case in the charged positive energy theorem is closely related to the notion of BPS states and is characterized by the existence of a super-covariantly constant spinor.
- **Raulot, asymptotically AdS version (arXiv 2601.11728, Jan 2026):** This follow-up extends the charged results to asymptotically anti-de Sitter settings. Its analytic tool is a Witten-type argument using a modified Dirac–Witten operator.
- **Charged parallel spinors (arXiv 2607.05980, July 2026):** This paper studies mass–charge inequalities and treats charged parallel spinors as the spinorial counterpart of parallel spinors in Einstein–Maxwell theory.
- **Background:** The classic spinor proof of the positive energy theorem is Witten's, and the Nester–Witten form is central to it.

If the thesis is a specific document, searching for the author's name or a university repository would be the next step.


````

### TOOL RESULT  2027-01-02T01:22:50

````
== public issues that name 2508.19108: 2
  #12901 2026-12-29  [PC-4671] Solution: Non-existence results for AdS5 supersymmetric black lenses/multi-black holes in toric symplectic-potential PDE  type:solution,no-checker,accepted
  #8890 2026-12-26  [PC-4671] Solution: No supersymmetric AdS5 black lens on the three-rod L(q,1) diagram of Lucietti–Ntokos–Ovchinnikov, every q≥2 an  type:solution,no-checker,accepted
== papers that cite 2508.19108: 2, 2 with spinor/energy/stab
  2026-03-17  Positivity of Holographic Energy.  2604.08183
  2025-04-16  Spinorial quasilocal mass for spacetimes with negative cosmological constant  2504.11971
== public issues that name hep-th/0701115: 0
== papers that cite hep-th/0701115: 0, 0 with soliton/ads/stab/energy
````

### TOOL CALL Bash  2027-01-02T01:23:34

````
command:
cd /WORK/out; cat >> ../notes.md <<'E'
verify.py all PASS (58 s). No prior found in fresh search. hep-th/0701115 (D-term strings, semi-classical stability by spinors) is a close idea, cite. Writing proof.md now.
E
python3 - <<'E'
s=open('verify.py').read()
a=s.index("    # weight one: metric change 2 d rho")
s=s[:a]+"""    # gaugino for general (p,s,u,v): every perp field is X'^I times a fixed matrix, and that matrix acts on eps as -1/(U y')
    Nv=p*p+s*s+u*u+v*v; Ov=2*(p*s-u*v)/A_; Bq=sp.zeros(4); Bq[3,2]=U_/(2*A_); Bq[2,3]=-Bq[3,2]; ypv=2*q/(B_*U_)
    Gq=(GS[3]/2-I*slashs([0,0,0,-(F_-Ov*U_/2)/Nv],Bq)/4)*ETA*U_*ypv+ETA
    ok&=info(all(sp.cancel(sp.together(x.subs(val)))==0 for x in Gq),'gaugino equation gives dX^I/dy=-(3/2) U Xbar_perp^I, so X_I/U=Xbar_I y+q_I')
"""+s[a:]
open('verify.py','w').write(s)
E
python3 -I verify.py > check_output.txt 2>&1; echo $?; grep -E "CLAIM|BAD|gaugino|ALL|Err" check_output.txt; python3 -c "
import sys;s=open('verify.py').read();print(len(s))"; python3 -V; cat log.md | tail -3
````

### TOOL RESULT  2027-01-02T01:24:33

````
0
CLAIM 1: PASS  off-shell Witten-Nester identity with vector multiplets, for all C_IJK (exact)  [1s]
CLAIM 2: PASS  two Killing spinors, d_T timelike, for every soliton of the family (exact)  [11s]
CLAIM 3: PASS  decay rates and constants used in the coercivity proof (exact, the estimate itself is proved in proof.md)  [12s]
   ok   gaugino equation gives dX^I/dy=-(3/2) U Xbar_perp^I, so X_I/U=Xbar_I y+q_I
CLAIM 4: PASS  algebra of the zero modes and the nonzero symplectic pairing (exact, the reduction to it is proved in proof.md)  [58s]
CLAIM 5: PASS  consistency tests of the energy formula behind the theorem (the uniform bound itself is proved in proof.md)  [59s]
ALL CLAIMS PASS
28659
Python 3.12.9
- 2027-01-01 12:05 UTC. Pointwise spinor identity with vector multiplets holds to 2.7e-15 at random constrained data.
- 2027-01-01 12:06 UTC. Wrote the plan.
- 2027-01-02 00:49 UTC. Prior-work search finished. No public result on the coupled perturbations found. Two warnings noted: the spin^c question in Witten's method is called open in arXiv:2508.19108, and arXiv:0909.3289 has AdS solitons that violate the BPS bound. One thesis (Durgut) could not be opened.
````

### TOOL CALL Bash  2027-01-02T01:28:32

````
command:
cd /WORK/out; cat > proof.md <<'E'
# Uniform boundedness of the coupled linear perturbations of the Durgut-Kunduri solitons

## 0. Setting and theorem

**Theory.** Five-dimensional gauged supergravity with $N$ Abelian vectors, in the conventions of arXiv:2111.06831, section 2.1. The constants $C_{IJK}$ satisfy the symmetric space condition, $X_I=\frac16C_{IJK}X^JX^K$, $X_IX^I=1$, $Q_{IJ}=\frac92X_IX_J-\frac12C_{IJK}X^K$, and the potential is $\mathcal V=27C^{IJK}\bar X_I\bar X_JX_K$. We set $g=1$. This is no restriction, because $ds^2\to g^{-2}ds^2$, $A^I\to g^{-1}A^I$ maps solutions with $g=1$ to solutions with coupling $g$.

**Background.** Let $P(y)=y^3+\alpha_2y^2+\alpha_1y+\alpha_0$ be the cubic of the solution with charges $q_I$ (written $\mathfrak q_I$ in the source), with $\alpha_i>0$ and the smoothness condition $\alpha_1=\alpha_0$. We assume, as is standard, that $Q_{IJ}$ is positive definite along the background (no ghosts). For $U(1)^3$ this is automatic. The spacetime is $\mathbb R_T\times\Sigma$. The slice $\Sigma$ is $\mathbb{CP}^2$ minus a point, that is, a disc bundle over the bolt $S^2$ at $y=0$.

Let $\sigma_1,\sigma_2,\sigma_3=d\psi+\cos\theta\,d\phi$ be the left-invariant forms of $S^3$ with $d\sigma_3=-\sigma_1\wedge\sigma_2$ and cyclic, and $X_1,X_2,X_3$ the dual fields, $[X_1,X_2]=X_3$. Write $U=P^{-1/3}$, $f_0=yU$, $W=\bar X_IX^I$, $B=y^2+\alpha_2y+\alpha_0$. Then

- $g=b^2(\sigma_1^2+\sigma_2^2)+a^2\sigma_3^2+d\rho^2$ on $\Sigma$, $\;4b^2=1/(\alpha_0U)$, $\;4a^2=4b^2-U^2$, $\;dy/d\rho=4\alpha_0\mathcal N a$,
- lapse $\mathcal N$ with $\mathcal N^2=P^{1/3}(y^2+(\alpha_2+\alpha_0)y+\alpha_0)/(\alpha_0B)$, shift $\beta=\omega X_3$ with $\omega=-2\alpha_0/B$,
- $A^I=UX^I(\frac12\sigma_3+y\,dT)$ up to gauge, and $X_I=U(\bar X_Iy+q_I)$.

The isometry group of the slice data contains $SU(2)_L$ (generators $L_i$, commuting with all $X_a$) and $U(1)_R$ (generator $X_3$).

**Perturbations.** All perturbations of the metric, the gauge fields and the scalars are allowed. Boundary sources are fixed, and gauge parameters vanish at infinity. The data space $\hat X$, the energy norm, the gauge directions and the notion of solution are defined in section 2. The norm is an $\mathcal N$-weighted $H^1\times L^2$ norm of (metric, scalars, potentials) and their momenta on the slices $T=$ const. It is nondegenerate at every point of $\Sigma$, also on the evanescent ergosurface $y=\cos\theta$.

**Theorem.** For every soliton of the family there is a constant $C$, depending only on the background, such that every solution of the linearized constraint and evolution equations with data in $\hat X$ satisfies
$$\|[u(T)]\|\le C\,\|[u(0)]\|\qquad\text{for all }T\in\mathbb R .$$
Here $[u]$ is the class of $u$ modulo pure gauge perturbations and $\|\cdot\|$ is the quotient of the energy norm. The same bound holds after the further quotient by the stationary variations of the solution parameters. So there is no amplification by arbitrarily large factors.

The idea is as follows. The field $\partial_T$ is timelike everywhere and is the average of two Killing fields $V,V'$ that are both squares of Killing spinors. Each of $V,V'$ becomes null somewhere. A second-order Witten-Nester identity shows that the conserved quadratic energies of $V$ and $V'$ are nonnegative. So the energy of $\partial_T$ is nonnegative. Since $\partial_T$ is timelike, this energy also controls the full norm up to a compact error. Its kernel is then finite-dimensional and can be computed. It is spanned by two rotations of the solution and is not degenerate for the symplectic form, which excludes linear growth.

## 1. Facts about the background

**Frames and spinors.** Use the frame $e_1=X_1/b$, $e_2=X_2/b$, $e_3=X_3/a$, $e_4=\partial_\rho$ and Hermitian $\gamma^1,\dots,\gamma^4$ with $(\gamma^i)^2=1$. Put $\gamma^0=-i\gamma^1\gamma^2\gamma^3\gamma^4$, so $(\gamma^0)^2=-1$. For data $(g,K,A,E,X,\pi)$ on a slice write $n$ for the unit normal, $K=\frac12\mathcal L_ng$, $E^I_i=F^I(n,e_i)$, $\pi^I=-n(X^I)$, $\mathfrak F=X_IF^I$, $F^I_\perp=F^I-X^I\mathfrak F$, $\bar X^I_\perp=Q^{IJ}\bar X_J-\frac23X^IW$. Define
$$D_i=\nabla_i+\tfrac12K_{ik}\gamma^k\gamma^0-\tfrac{3i}2\bar X_IA^I_i+\tfrac12W\gamma_i+\tfrac i8\mathfrak F_{ab}(\gamma_i{}^{ab}-4\delta_i^a\gamma^b),$$
$$\Lambda^I=\tfrac12\gamma^i\partial_iX^I-\tfrac12\pi^I\gamma^0-\tfrac i4F^I_{\perp ab}\gamma^{ab}-\tfrac32\bar X^I_\perp .$$
In sums over $a,b$ the index $0$ is included, with the sign convention fixed in `verify.py` (functions `FA`, `slash`). We write $|\Lambda\epsilon|^2=Q_{IJ}(\Lambda^I\epsilon)^\dagger\Lambda^J\epsilon$.

**Lemma 1.** (a) There are two smooth global spinors $\epsilon_1,\epsilon_2$, a doublet of $SU(2)_L$, with $D_i\epsilon_a=0$ and $\Lambda^I\epsilon_a=0$. They are sections of $S^c$, the spinor bundle of $\Sigma$ twisted by the line bundle on which $\frac32\bar X_IA^I$ is a connection.
(b) For $c\in\mathbb C^2$ with $|c|=1$ and $\epsilon_c=c_a\epsilon_a$ put $N_c=\epsilon_c^\dagger\epsilon_c$, $\beta_c^i=\epsilon_c^\dagger\gamma^i\gamma^0\epsilon_c$, $f_c=\epsilon_c^\dagger i\gamma^0\epsilon_c$. Then $N_c=\mathcal N$, and $V_c=N_cn+\beta_c=\partial_T-2\,\hat n\cdot L$, where $\hat n\in S^2$ is the direction of $c$. Moreover $f_c=f_0+\hat n\cdot\vec f$, where $\vec f$ has length $U$ and points along the radial direction of the $S^2$ of $(\theta,\phi)$.
(c) $\mathcal N^2-|\beta|^2=f_0^2+4b^2>0$, and $\sup_\Sigma|\beta|/\mathcal N<1$.

*Proof.* In the frame above write $\epsilon_a=\sum_bD_{ab}(h)\eta_b(\rho)$, where $D$ is the two-dimensional representation matrix of $h\in SU(2)$. The fields $X_a$ act on it by right multiplication with $t_a=-\frac i2\tau_a$. Take
$$\eta_1=(p,-p,-is,-is),\qquad\eta_2=(-u,-u,iv,-iv),$$
$4p^2=\mathcal N-f_0-U$, $4s^2=\mathcal N+f_0+U$, $4u^2=\mathcal N-f_0+U$, $4v^2=\mathcal N+f_0-U$, with nonnegative roots for $p,s,u,v$. The equations $D_i\epsilon_a=0$, $i=1,\dots,4$, and $\Lambda^I\epsilon_a=0$ are then identities in $y,\alpha_0,\alpha_2$. They are verified exactly for every such cubic in `verify.py`, part 2. The gravitino equations contain the scalars only through $X_IF^I=d(U(\frac12\sigma_3+y\,dT))$ and $W=\frac13P'P^{-2/3}$, so they depend on $P$ only. In the gaugino equations every term is a multiple of $\bar X_\perp^I$, because $dX^I/dy=-\frac32U\bar X^I_\perp$. This last relation follows from $dX_I/dy=U(\bar X_I-X_IW)=UQ_{IJ}\bar X^J_\perp$ and $dX_I=-\frac23Q_{IJ}dX^J$.

Smoothness. On $\Sigma$ minus the bolt the $\epsilon_a$ are parallel for the connection $D$, which is smooth on $S^c$ over all of $\Sigma$. A parallel section on the complement of a surface extends smoothly if it is single-valued around small loops. At the bolt $\frac32\bar X_IA^I=\frac14\sigma_3$ for all charges, since $W U=\alpha_0/(3\alpha_0)=\frac13$ there. Around a small loop $\psi\in[0,4\pi]$ the gauge holonomy is therefore $e^{i\pi}=-1$. It cancels the sign of the spin lift of the rotating frame $(e_3,e_4)$. So $S^c$ is a spin$^c$ spinor bundle, it exists for all allowed real charges, and $\epsilon_a$ are smooth on it.

(b) With $4ps=a(\omega+2)$, $4uv=a(2-\omega)$, $pv+su=b$ and $p^2+s^2=u^2+v^2=\mathcal N/2$ one reads off all bilinears. The matrix $N_{ab}$ is $\mathcal N\delta_{ab}$, $f_{ab}=\mathrm{diag}(f_0+U,f_0-U)$ and $\beta_{ab}$ has $3$-components $a(\omega\pm2)$ and off-diagonal $1,2$-components of size $2b$ in the basis $\eta_b$. Conjugation with $D(h)$ turns this into the statement. (c) The first identity is exact (part 2). The supremum is below one because $|\beta|/\mathcal N<1$ pointwise and $|\beta|=O(\mathcal N^{-3})$ at infinity. $\square$

**Asymptotics.** $\mathcal N\to\infty$ at infinity. In powers of $x^2=1/y\sim\mathcal N^{-2}$ the slice data have smooth expansions whose leading term is the static slice of AdS$_5$. In orthonormal frames, with the same rates for all covariant derivatives (rates of the components checked in part 3),
$$|\beta|=O(\mathcal N^{-3}),\quad K=O(\mathcal N^{-4}),\quad B^I,E^I=O(\mathcal N^{-3}),\quad X^I-\bar X^I,\ dX^I=O(\mathcal N^{-2}),$$
$$\mathrm{Ric}_g=-3g+O(\mathcal N^{-2}),\quad\nabla\nabla\mathcal N=\mathcal Ng+O(\mathcal N^{-1}),\quad|d\mathcal N|^2=\mathcal N^2+O(1).$$
The sectional curvatures of $g$ are $-1+O(\mathcal N^{-2})$. Near infinity we use the coordinate $\log\mathcal N$. The area of its level sets is $J\sim\mathrm{const}\cdot\mathcal N^3$.

Also $\mathrm{tr}K=0$, since $K=-\mathcal L_\beta g/(2\mathcal N)$ and $\beta$ is Killing for $g$ up to the factor $\omega(\rho)$ with $\beta(\rho)=0$. The only component of $K$ is $K_{34}=-2\alpha_0a^2\,d\omega/dy$.

**Lemma 2.** $v_0:=|K|^2+\mathrm{Ric}_5(n,n)$ is bounded below by a positive constant and tends to $4$.

*Proof.* The Einstein equation gives $\mathrm{Ric}_5(n,n)=Q(\frac23|E|^2+\frac16B_{ij}B_{ij})+Q(\pi,\pi)+\frac23\mathcal V$. From $P=\frac92C^{IJK}z_Iz_Jz_K$ with $z_I=\bar X_Iy+q_I$ we get $P''=27C^{IJK}\bar X_I\bar X_Jz_K$. Hence $\mathcal V=P''P^{-1/3}=(6y+2\alpha_2)P^{-1/3}>0$, with limit $6$. $\square$

## 2. Hamiltonian form, spaces, solutions

**Data.** A perturbation of the slice data is $u=(h,p,a,d,\varphi,\varpi)$. Here $h=\delta g$, $p=\delta P/\sqrt g$ with $P^{ij}=\sqrt g(K^{ij}-Kg^{ij})$, $a^I=\delta A^I$, $d_I=\delta\mathcal D_I/\sqrt g$ with $\mathcal D^i_I=2\sqrt gQ_{IJ}E^{Ji}$, $\varphi^I=\delta X^I$ (tangent to the scalar manifold), and $\varpi$ is the perturbation of the scalar momentum divided by $\sqrt g$. We write $b^I=da^I$ for the perturbed field strength. There is no confusion with the metric function $b$, which only appears in sections 1 and 6.

**Constraint functional.** For $\zeta=(f,\xi,\lambda^I)$ (lapse, shift, electric potential) let
$$\mathcal H_\zeta=\int_\Sigma\sqrt g\,\big[-f\,H-2\xi^iM_i-2\lambda^IG_I\big],$$
$$H=R-|K|^2+(\mathrm{tr}K)^2-Q(E\cdot E+\tfrac12B_{ij}B_{ij})-Q(\pi\pi+\nabla X\cdot\nabla X)+2\mathcal V,$$
$$M_i=\nabla^jK_{ij}-\nabla_i\mathrm{tr}K+Q(\pi,\nabla_iX)-Q(B_{ij},E_j),\qquad G_I=\nabla_i(Q_{IJ}E^{Ji})-\tfrac1{16}C_{IJK}\varepsilon^{ijkl}B^J_{ij}B^K_{kl}.$$
These are the Hamiltonian, momentum and Gauss constraints of the action (3) of arXiv:2111.06831, for the orientation that agrees with its Chern-Simons sign. In $4+1$ form that action reads
$$S=\int dT\Big(\int_\Sigma P^{ij}\dot g_{ij}+\mathcal D_I\cdot\dot A^I+p_X\dot X+\vartheta_A(\dot A)-\mathcal H_\zeta\Big),$$
where $\zeta$ is the lapse, shift and potential $A_T$. The one-form $\vartheta$ comes from $-\frac16C_{IJK}F^IF^JA^K=-\frac12C_{IJK}A_T^I\,dT\wedge\hat F^J\wedge\hat F^K+(\text{terms }C\,\hat A\wedge\hat F\wedge dT\wedge\dot{\hat A})$ up to total derivatives. Its exterior derivative is a constant multiple of $C_{IJK}\int F^I\wedge\delta_1A^J\wedge\delta_2A^K$. So the field equations are Hamilton's equations for the symplectic form
$$\Omega(u_1,u_2)=\int_\Sigma\big(p_1\cdot h_2-p_2\cdot h_1+d_1\cdot a_2-d_2\cdot a_1+\varpi_1\varphi_2-\varpi_2\varphi_1\big)\sqrt g+c_0\,C_{IJK}\int_\Sigma F^I\wedge a_1^J\wedge a_2^K .$$
Let $\gamma(\zeta)$ be the infinitesimal gauge transformation of the background data with parameter $\zeta$ (normal displacement $f$, diffeomorphism $\xi$, gauge function). Let $\mathfrak c(u)$ be the linearized constraints, $\langle\mathfrak c(u),\zeta\rangle=D\mathcal H_\zeta(u)$. Then for compactly supported smooth $u$ or $\zeta$
$$\langle\mathfrak c(u),\zeta\rangle=\Omega(u,\gamma(\zeta)).\tag{2.1}$$
Let $\zeta_T=(\mathcal N,\beta,f_0X^I)$ be the background values. The linearized evolution is
$$\dot u=\mathcal L_Tu+\gamma(\zeta),\qquad D^2\mathcal H_{\zeta_T}(u,v)=\Omega(u,\mathcal L_Tv),\tag{2.2}$$
with arbitrary perturbations $\zeta$ of lapse, shift and potential. Define the energy
$$\mathcal E(u,v)=\tfrac12D^2\mathcal H_{\zeta_T}(u,v),\qquad\mathcal E(u)=\mathcal E(u,u).$$

**Norms.** For $s\in\mathbb R$ let $L^2_s$ have the norm $\int\mathcal N^s|\cdot|^2\sqrt g$, let $H^k_s$ be the corresponding Sobolev spaces with covariant derivatives, and let $H^{-1}_{-s}$ be the dual of $H^1_s$ under the $L^2$ pairing. $C_c^\infty(\Sigma)$ is dense in all of them. Put
$$\|u\|^2=\|h\|^2_{H^1_1}+\|p\|^2_{L^2_1}+\|a\|^2_{L^2_1}+\|da\|^2_{L^2_1}+\|d\|^2_{L^2_1}+\|\varpi\|^2_{L^2_1}+\|\varphi\|_*^2,$$
$$\|\varphi\|_*^2=\int\Big(\mathcal N\,|\nabla\varphi+2\varphi\,d\log\mathcal N|^2+\frac{\mathcal N}{1+(\log\mathcal N)^2}|\varphi|^2\Big)\sqrt g .$$
Let $\mathbf X$ be the completion of the smooth compactly supported $u$ in this norm. The twisted derivative is needed since the scalars have mass squared $-4$, so they fall off like $\mathcal N^{-2}$ (the source, with falloff $\mathcal N^{-2}\log\mathcal N$, has infinite norm). Modes with fixed sources have $h=O(\mathcal N^{-4})$, $a=O(\mathcal N^{-3})$, $\varphi=O(\mathcal N^{-2})$ in orthonormal frames and lie in $\mathbf X$. For $\varphi=\mathcal N^{-2}\chi$ with bounded $\chi$ and $d\chi=O(\mathcal N^{-1})$, the cutoffs $\kappa(\log\mathcal N/R)$ show this, since $\int_R^{2R}R^{-2}d\log\mathcal N\to0$.

The gauge parameters live in $\mathbf Z=H^1_{-1}$ (all three components). By (2.1) and the decay rates, $|\Omega(u,\gamma(\zeta))|\le C\|u\|\|\zeta\|_{\mathbf Z}$. So $\mathfrak c:\mathbf X\to\mathbf Z^*$ is bounded and (2.1) holds for all $u\in\mathbf X$, $\zeta\in\mathbf Z$. Also $\Omega$ is bounded on $\mathbf X$, because $\mathcal N$ is bounded below and $|\int\varpi\varphi|\le\|\varpi\|_{L^2_1}\|\varphi\|_{L^2_{-1}}$. Put
$$\mathbf X_0=\{u\in\mathbf X:\mathfrak c(u)=0\},\quad\mathbf W=\{\zeta\in\mathbf Z:\gamma(\zeta)\in\mathbf X\},\quad\mathbf Q=\mathbf X_0/\gamma(\mathbf W).$$

**Fluxes.** In $\mathbf X$ the perturbation $a^I$ is a global one-form, so $\int_{S^2}\delta F^I=0$. General perturbations also change the $N$ fluxes through the bolt. Let $\kappa(\rho)$ be a cutoff, $1$ near the bolt and $0$ for large $\rho$. The closed two-form $\varpi_0=d(\kappa\sigma_3)$ is smooth on $\Sigma$, compactly supported, invariant under $SU(2)_L\times U(1)_R$, and has nonzero integral over the bolt. Let $\hat{\mathbf X}=\mathbf X\oplus\mathrm{span}\{\omega_1,\dots,\omega_N\}$, where $\omega_I$ has $\delta F^I=\varpi_0$ and no other component. This is the full space of finite-energy perturbations, since $H^2(\Sigma)$ is one-dimensional. Gauge-covariant expressions such as $\mathfrak c$ and $\mathcal L_T$ contain $a$ only through $da$ and so are defined on $\hat{\mathbf X}$.

**Solutions.** A solution is a curve $u(T)\in\hat{\mathbf X}$ with $\mathfrak c(u)=0$ that satisfies (2.2) with $\zeta(T)\in\mathbf W$, and is differentiable in $T$ with $\dot u\in\mathbf X$. Smooth solutions of the linearized equations with fixed sources are of this kind: $u$ and $\dot u$ have the falloff above, $\delta\mathcal N,\delta\beta$ are $O(\mathcal N^{-3})$ and $\delta A_T=O(\mathcal N^{-2})$, so $\zeta\in\mathbf Z$, and $\gamma(\zeta)=\dot u-\mathcal L_Tu\in\mathbf X$. Section 8 shows that a solution exists for every datum in an energy space, in the weak form (2.3).

**Lemma 3.** Let $v\in\mathbf X_0$. (a) $\mathcal E(v,\gamma(\zeta))=0$ for $\zeta\in\mathbf W$. (b) Along a solution $u(T)$ with zero flux, $\Omega(v,\dot u)=2\mathcal E(v,u)$, which we call (2.3).

*Proof.* $\mathcal E$ is bounded on $\mathbf X$, see section 4. (a) Let $\zeta\in C_c^\infty$. Extend the normal displacement and the spatial part of $\zeta$ to a $T$-invariant vector field $Z$ and a $T$-invariant gauge function. The Lie derivative of the background along $Z$ is a $T$-invariant solution of the linearized equations with data $\gamma(\zeta)$ and with some compactly supported lapse, shift and potential perturbation $\zeta'$. By (2.2), $0=\mathcal L_T\gamma(\zeta)+\gamma(\zeta')$. So $2\mathcal E(v,\gamma(\zeta))=-\Omega(v,\gamma(\zeta'))=-\langle\mathfrak c(v),\zeta'\rangle=0$ (first for $v_n\in C_c^\infty$, $v_n\to v$, then in the limit). Lemma 6 shows that $C_c^\infty$ is dense in $\mathbf W$ for the norm $\|\zeta\|_{\mathbf Z}+\|\gamma(\zeta)\|$. This gives (a). (b) Take $v_n\to v$ in $\mathbf X$ with $v_n\in C_c^\infty$. Then $\Omega(v_n,\dot u)=2\mathcal E(v_n,u)+\langle\mathfrak c(v_n),\zeta\rangle$ and the last term tends to $\langle\mathfrak c(v),\zeta\rangle=0$. $\square$

## 3. Elliptic lemmas

We use the Hardy inequality $\int_{R}^\infty e^{2kt}F^2dt\le k^{-2}\int_R^\infty e^{2kt}F'^2dt$ for $k>0$ and $F\in C^1_c([R,\infty))$. It follows from integrating $(e^{2kt}F^2)'$, whose boundary term at $R$ has the good sign.

**Lemma 4 (functions).** Let $P_v=-\Delta+v$ with $v$ smooth, $v\ge c>0$ and $v\to v_\infty>1$ at infinity. Then $P_v:H^1_s\to H^{-1}_s$ is an isomorphism for $s\in\{-1,0,1\}$, and $P_v:H^2_1\to L^2_1$ is an isomorphism.

*Proof.* $s=0$ is Lax-Milgram. For a positive weight $w$ and $F\in C_c^\infty$,
$$\langle P_vF,w^2F\rangle=\int|d(wF)|^2+(v-|d\log w|^2)(wF)^2 .\tag{3.1}$$
Let $s=1$ and $w_\varepsilon=\mathcal N^{1/2}(1+\varepsilon\mathcal N)^{-1/2}$. This weight is bounded and $|d\log w_\varepsilon|\le\frac12|d\log\mathcal N|\to\frac12$ at infinity. Since $v_\infty>1>\frac14$, (3.1) gives $\|w_\varepsilon F\|_{H^1}^2\le C\|w_\varepsilon P_vF\|^2_{H^{-1}}+C\|F\|^2_{L^2(K)}$ with a compact set $K$ and $C$ independent of $\varepsilon$. For $F$ the solution in $H^1$ with right side in $H^{-1}_1\subset H^{-1}$, let $\varepsilon\to0$. So the solution lies in $H^1_1$ with a bound. This is the case $s=1$. The case $s=-1$ follows by duality, because $P_v$ is symmetric. Uniqueness in $H^1_{-1}$ is part of the dual statement. The $H^2$ statement follows from local elliptic estimates on unit balls, which are uniform because $g$ has bounded geometry and $\mathcal N$ has bounded logarithmic derivative. $\square$

**Lemma 5 (vector fields).** Let $\mathcal K\xi=\mathcal L_\xi g$ and $P_1\xi=-\mathrm{div}\,\mathcal K\xi=\frac12\mathcal K^*\mathcal K\xi$. Then $P_1:H^1_s\to H^{-1}_s$ is an isomorphism for $s\in\{-1,0,1\}$, and so is $P_1:H^2_1\to L^2_1$.

*Proof.* For $\xi\in C_c^\infty$, integration by parts gives $\frac12\int|\mathcal K\xi|^2=\int|\nabla\xi|^2+(\mathrm{div}\xi)^2-\mathrm{Ric}(\xi,\xi)$. Near infinity $-\mathrm{Ric}\ge(3-o(1))g$. So $\frac12\|\mathcal K\xi\|^2\ge c\|\xi\|^2_{H^1}-C\|\xi\|^2_{L^2(K)}$. Put $\eta=w\xi$, $\theta=d\log w$. Then $\mathcal K\xi=w^{-1}(\mathcal K\eta-2\theta\odot\eta)$ and $\mathcal K(w^2\xi)=w(\mathcal K\eta+2\theta\odot\eta)$, with $\theta\odot\eta$ the symmetrized product. Hence
$$\langle P_1\xi,w^2\xi\rangle=\tfrac12\int|\mathcal K\eta|^2-4|\theta\odot\eta|^2\ \ge\int|\nabla\eta|^2-\mathrm{Ric}(\eta,\eta)-2|\theta|^2|\eta|^2 .$$
With $|\theta|\le\frac12+o(1)$ the zeroth-order coefficient at infinity is at least $3-\frac12-o(1)>0$. So the argument of Lemma 4 applies once the kernel of $P_1$ in $H^1$ is zero. An element $\xi$ of the kernel is an $L^2$ Killing field of $g$. By uniform local elliptic estimates $|\xi|\to0$ at infinity. Let $x$ be a point far out. Since $\nabla\nabla\mathcal N=\mathcal Ng+O(\mathcal N^{-1})>0$ there, $\mathcal N$ is convex along geodesics, and all geodesics from $x$ whose direction lies in an open cone around $\nabla\mathcal N$ run to infinity. The product $\langle\xi,\dot c\rangle$ is constant along a geodesic $c$, so it is zero on this open cone, and $\xi(x)=0$. So $\xi$ vanishes on an open set, and a Killing field that does so is zero. $\square$

**Lemma 6.** (a) (No decaying symmetries.) If $\zeta\in\mathbf Z$ and $\gamma(\zeta)=0$ then $\zeta=0$. (b) $\|\zeta\|_{\mathbf Z}\le C\|\gamma(\zeta)\|_{\mathbf X^*}$, where $\gamma(\zeta)$ acts on $\mathbf X$ by $\Omega(\cdot,\gamma(\zeta))$. (c) $\mathfrak c:\mathbf X\to\mathbf Z^*$ is onto. (d) If $\zeta\in\mathbf W$ then $f,\xi\in H^2_1$ and $\lambda\in H^1_1$, and $C_c^\infty$ is dense in $\mathbf W$ for the norm $\|\zeta\|_{\mathbf Z}+\|\gamma(\zeta)\|$.

*Proof.* The variation of $\mathrm{tr}K$ under $\gamma(\zeta)$ is $\pm P_vf$ with $v=v_0$ of Lemma 2, because $\mathrm{tr}K=0$ on the background and so $\xi$ does not contribute. The $h$ component is $\mathcal K\xi+2fK$. The $a$ component is $d\lambda$ plus terms $i_\xi F$ and $fE$.

(b) Testing with $u$ that have only a $p$, only an $h$, or only a $d$ component shows
$$\|\delta h\|_{L^2_{-1}}+\|\delta p\|_{H^{-1}_{-1}}+\|\delta a\|_{L^2_{-1}}\le C\|\gamma(\zeta)\|_{\mathbf X^*}=:C\mu .$$
$\delta\mathrm{tr}K$ is a combination of $\mathrm{tr}\,\delta p$ and $K*\delta h$. So $\|P_{v_0}f\|_{H^{-1}_{-1}}\le C\mu$ and by Lemma 4 $\|f\|_{H^1_{-1}}\le C\mu$. Then $\|\mathcal K\xi\|_{L^2_{-1}}\le C\mu$, so $\|P_1\xi\|_{H^{-1}_{-1}}\le C\mu$ and by Lemma 5 $\|\xi\|_{H^1_{-1}}\le C\mu$. Finally $\|d\lambda\|_{L^2_{-1}}\le C\mu$. We need $\|\lambda\|_{L^2_{-1}}\le C\|d\lambda\|_{L^2_{-1}}$ on $\mathbf Z$. Near infinity this is the Hardy inequality with $2k=3-1$, up to an error in $L^2(K)$. If it failed there would be $\lambda_n$ with norm one and $d\lambda_n\to0$. By Rellich and the control at infinity, $\lambda_n$ converges strongly to a nonzero constant in $L^2_{-1}$. This is impossible since $\int\mathcal N^{-1}\sqrt g=\infty$. The same proof with $2k=3+1$ gives the inequality in $L^2_1$.

(a) follows from (b). (c) The adjoint of $\mathfrak c$ is $\zeta\mapsto\Omega(\cdot,\gamma(\zeta))$ by (2.1). It is bounded below by (b), so $\mathfrak c$ is onto by the closed range theorem. (d) If $\gamma(\zeta)\in\mathbf X$ then $P_{v_0}f\in L^2_1$ and $P_1\xi=-\mathrm{div}(\delta h-2fK)\in L^2_1$. By Lemmas 4 and 5, and uniqueness in $H^1_{-1}$, $f,\xi\in H^2_1$. Then $d\lambda\in L^2_1$, and $\lambda\in L^2_1$: outside a compact set the Hardy inequality in $L^2_1$ holds for $\lambda$ minus its limit, and the limit is zero because $\lambda\in L^2_{-1}$. $C_c^\infty$ is dense in $H^2_1$ and $H^1_1$, and $\gamma$ is bounded from $H^2_1\times H^2_1\times H^1_1$ to $\mathbf X$ (note $d(d\lambda)=0$). $\square$

**Lemma 7 (potentials).** For every $a\in\mathbf X$-type one-form, that is $a,da\in L^2_1$, there is a unique representative $a'=a-d\lambda$, $\lambda\in H^1_1$, with $\mathrm{div}(\mathcal Na')=0$. It satisfies $\|a'\|_{L^2_1}\le C\|da\|_{L^2_1}$, and $\|a'\|_{H^1(K)}\le C_K\|da\|_{L^2_1}$ for compact $K$.

*Proof.* Let $a'$ be $a$ minus its orthogonal projection in $L^2_1$ to the space $dH^1_1$, which is closed by the inequality in the last proof. Then $\|a'\|_{L^2_1}=\min_\lambda\|a-d\lambda\|_{L^2_1}$. It is enough to find one $\lambda$ with the bound, for $a\in C_c^\infty$. In the end $\{\log\mathcal N>R\}$ let $\lambda_2=-\int_{\log\mathcal N}^\infty a(\partial_t)dt$. Then $a-d\lambda_2$ has only components $F_i=(a-d\lambda_2)(X_i)$ along the spheres, and $|da|^2\ge c\,\mathcal N^{-2}\sum|\partial_tF_i|^2$. The Hardy inequality with $2k=1+3-2=2$ gives $\|a-d\lambda_2\|_{L^2_1}\le C\|da\|_{L^2_1}$ in the end. On the compact part $\Sigma_{2R}$, which is simply connected with boundary $S^3$, Hodge theory gives $\lambda_1$ with $\|a-d\lambda_1\|_{H^1}\le C\|da\|_{L^2(\Sigma_{2R})}$. In the overlap $d(\lambda_1-\lambda_2)$ is bounded in $L^2$ by $C\|da\|$. After adding a constant to $\lambda_1$, so is $\lambda_1-\lambda_2$. Glue with a cutoff. The local $H^1$ bound follows from $\mathrm{div}\,a'=-a'(\nabla\log\mathcal N)$ and the local estimate for $d+d^*$. $\square$

**Proposition 8 (gauge fixing).** Let
$$\mathbf H=\{u\in\mathbf X_0:\ \mathrm{div}\,h=0,\ \delta\mathrm{tr}K=0,\ \mathrm{div}(\mathcal Na^I)=0\}.$$
Every class in $\mathbf Q$ has exactly one representative in $\mathbf H$, and $\mathbf H\to\mathbf Q$ is an isomorphism of Banach spaces. The form $\Omega$ is well defined and nondegenerate on $\mathbf Q$: if $u\in\mathbf X_0$ and $\Omega(u,v)=0$ for all $v\in\mathbf X_0$, then $u\in\gamma(\mathbf W)$.

*Proof.* Given $u$, solve $\pm P_{v_0}f=\delta\mathrm{tr}K(u)\in L^2_1$, then $P_1\xi=-\mathrm{div}(h-2fK)\in L^2_1$, then apply Lemma 7. This gives $\zeta\in\mathbf W$ with $u-\gamma(\zeta)\in\mathbf H$ and a bounded map. If $\gamma(\zeta)\in\mathbf H$ then $P_{v_0}f=0$, so $f=0$, then $P_1\xi=0$, so $\xi=0$, and $d\lambda$ is orthogonal to $dH^1_1$, so $\lambda=0$. $\Omega$ vanishes on $\mathbf X_0\times\gamma(\mathbf W)$ by (2.1). If $\Omega(v,u)=0$ for all $v\in\mathbf X_0=\ker\mathfrak c$, then $\Omega(\cdot,u)$ is in the annihilator of $\ker\mathfrak c$. As $\mathfrak c$ has closed range, this annihilator is the range of the adjoint. So $\Omega(v,u)=\Omega(v,\gamma(\zeta))$ for all $v\in\mathbf X$ with some $\zeta\in\mathbf Z$. Testing with $v$ having one component, $d$ first, gives $u=\gamma(\zeta)$. $\square$

## 4. Coercivity of the energy

A bounded quadratic form on a Hilbert space is called compact if it is continuous for weak convergence.

**Proposition 9.** $\mathcal E$ is bounded on $\mathbf X$. On $\mathbf H$, $\mathcal E=\mathcal A+\mathcal B$ with $\mathcal B$ compact and $\mathcal A(u)\ge c\|u\|^2$.

*Proof.* We expand $\frac12D^2\mathcal H_{\zeta_T}$ for $u\in C_c^\infty$, and integrate by parts freely.

*Low terms.* Call $p,\nabla h,d,da,\varpi,\nabla\varphi+2\varphi\,d\log\mathcal N$ the top quantities (bounded in $L^2_1$) and $h,\varphi,a$ the low ones. A term $\int T*q_1*q_2$ with $q_2$ low, $q_1$ top or low, and $|T|=o(\mathcal N)$ is bounded and compact on $\mathbf H$ if neither factor is $\varphi$. Indeed the restriction of $h$ to a compact set $K$ is a compact map from $\mathbf H$ to $L^2(K)$ by Rellich, the same holds for $a$ by Lemma 7, and the part outside $K$ is small. If a factor is $\varphi$ the same holds for $|T|=O(\mathcal N^{-1})$, since the weight of $\varphi$ in $\|\cdot\|_*$ is $\mathcal N/(1+\log^2\mathcal N)$. Every term of $\mathcal E$ not listed below is of this type, by the decay rates of section 1. In particular, each background field $K,B,E,dX,\nabla\mathcal V$ carries a factor $O(\mathcal N^{-2})$, and $\nabla\beta=O(\mathcal N^{-3})$.

*Chern-Simons term.* The only quadratic term of $\mathcal H_{\zeta_T}$ without a metric-type principal part comes from $G_I$. It is a constant times $C_{IJK}\int f_0X^I\,da^J\wedge da^K=-C_{IJK}\int d(f_0X^I)\wedge a^J\wedge da^K$. Since $d(f_0X^I)=O(\mathcal N^{-2})$ it is compact. Here it matters that $a$ is a global one-form.

*Gauge fields.* The remaining part is $\int\mathcal N(\frac14Q^{IJ}d_I\cdot d_J+\frac12Q_{IJ}b^I_{ij}b^J_{ij})+\beta^id_I^jb^I_{ij}$, $b^I=da^I$. Since $b$ is antisymmetric, $|b(\beta,d)|\le|\beta||d|(\frac12b_{ij}b_{ij})^{1/2}$. After diagonalizing $Q$ the last term is at most $|\beta|$ times the bracket. So the sum is at least $\int(\mathcal N-|\beta|)(\cdots)\ge c(\|d\|^2_{L^2_1}+\|da\|^2_{L^2_1})$ by Lemma 1(c). By Lemma 7 this also controls $\|a\|_{L^2_1}$.

*Scalars.* The remaining part is $\int\mathcal N(\frac14Q^{-1}\varpi^2+Q(\nabla\varphi,\nabla\varphi)-4Q(\varphi,\varphi))+\varpi\,\beta(\varphi)$ plus compact terms. The coefficient $-4$ is the second variation of $-2\mathcal V$ at $X=\bar X$: with $X_I\varphi^I=0$ one finds $W=1+\frac13Q(\varphi,\varphi)$, $\bar X_\perp=\frac23\varphi$ to the needed order, and $\mathcal V=6W^2-\frac92Q(\bar X_\perp,\bar X_\perp)=6+2Q(\varphi,\varphi)$. The error is $O(\mathcal N^{-1})|\varphi|^2$. Integration by parts gives
$$\int\mathcal N(|\nabla\varphi|^2-4|\varphi|^2)=\int\mathcal N|\nabla\varphi+2\varphi\,d\log\mathcal N|^2+\int\Big(2\Delta\mathcal N-\frac{4|d\mathcal N|^2}{\mathcal N}-4\mathcal N\Big)|\varphi|^2,$$
and the last bracket is $O(\mathcal N^{-1})$. The shift term is bounded by $|\beta|(\frac14|\varpi|^2+|\nabla\varphi|^2)$, and $|\nabla\varphi|^2\le(1+\varepsilon)|\nabla\varphi+2\varphi\,d\log\mathcal N|^2+C_\varepsilon|\varphi|^2$ with $|\beta|C_\varepsilon=O(\mathcal N^{-3})$. So the scalar part is at least $c(\|\varpi\|^2_{L^2_1}+\|\nabla\varphi+2\varphi\,d\log\mathcal N\|^2_{L^2_1})$ plus a compact form. With $\varphi=\mathcal N^{-2}\chi$ the one-dimensional Hardy inequality $\int\chi'^2dt\ge\frac14\int\chi^2t^{-2}dt$ shows that this controls $\|\varphi\|_*$ up to $\|\varphi\|_{L^2(K)}$.

*Metric, kinetic part.* This is $\int\mathcal N(|p|^2-\frac13(\mathrm{tr}p)^2)+p^{ij}(\mathcal L_\beta h)_{ij}$. Since $\delta\mathrm{tr}K=0$, $\mathrm{tr}\,p$ is $K*h$, which gives compact terms. Moreover $|p\cdot\nabla_\beta h|\le|\beta|(|p|^2+\frac14|\nabla h|^2)$.

*Metric, potential part.* All remaining terms with two factors $h$ and no small coefficient are in $S(h)=\frac12D^2\big(\int\mathcal N\sqrt g(-R-12)\big)(h,h)$. The first variation of this functional is $\int\sqrt g\langle\mathcal T(g),h\rangle$ with $\mathcal T(g)=\mathcal N(\mathrm{Ric}-\frac12Rg-6g)-\nabla\nabla\mathcal N+\Delta\mathcal N\,g$, and $\mathcal T=O(\mathcal N^{-1})$ on our background. So $S(h)=\frac12\int\langle\mathcal T'(h),h\rangle$ plus a compact term. Let $\delta=\mathrm{div}\,h=0$ and $\tau=\mathrm{tr}\,h$. We have
$$\mathrm{Ric}'(h)=\tfrac12\big(-\Delta h-2\mathring Rh+\mathrm{Ric}\circ h+h\circ\mathrm{Ric}-\nabla\nabla\tau\big),\qquad(\nabla\nabla\mathcal N)'_{ij}=-\tfrac12(\nabla_ih_{jk}+\nabla_jh_{ik}-\nabla_kh_{ij})\nabla^k\mathcal N .$$
Replace curvature, $\nabla\nabla\mathcal N$ and $\mathrm{Ric}$ by their AdS values. The errors are $o(\mathcal N)$ times $h*h$, so compact. All terms with $\tau$ can be written, after integration by parts, as $O(\mathcal N)$ times $\tau*h$, $\tau*\nabla h$, $d\tau*h$, $d\tau*\nabla h$. The rest is
$$\langle\mathcal T'(h),h\rangle=\tfrac12\mathcal N\langle-\Delta h,h\rangle+h^{ij}\nabla_ih_{jk}\nabla^k\mathcal N-\tfrac14\nabla^k\mathcal N\nabla_k|h|^2 ,$$
where the zeroth-order terms $\frac12(-8)+6-6+4=0$ cancel. Integrating, the first term gives $\frac12\mathcal N|\nabla h|^2+\frac14\nabla\mathcal N\cdot\nabla|h|^2$, which cancels the last one. The middle term gives $-h^{ij}h_{jk}\nabla_i\nabla^k\mathcal N=-\mathcal N|h|^2$. Hence
$$S(h)=\int\mathcal N\big(\tfrac14|\nabla h|^2-\tfrac12|h|^2\big)+(\text{terms with }\tau)+\text{compact}.\tag{4.1}$$
(The pointwise formula is also checked on two test tensors in part 3.)

*The trace is compact.* The linearized Hamiltonian constraint with $\mathrm{div}\,h=0$ reads $-\Delta\tau-\langle\mathrm{Ric},h\rangle=\mathcal G(u)$, where $\mathcal G$ is linear in $p,h,d,da,\varpi,\nabla\varphi,\varphi$ with coefficients $O(\mathcal N^{-2})$. So $(-\Delta+3)\tau=\mathcal G_1(u)$ with $\mathcal G_1$ of the same form, and $\mathcal G_1:\mathbf H\to L^2_1$ is a norm limit of operators $\chi_K\mathcal G_1$ with compact $K$. The inclusion of $L^2(K)$ into $H^{-1}_1$ is compact. By Lemma 4 with $v=3$, the map $u\mapsto\tau$ is compact from $\mathbf H$ to $H^1_1$. So all terms with $\tau$ in (4.1) are compact forms.

*Hardy inequality.* For functions $F$ supported near infinity and $w=\mathcal N^{-2}$, $\int\mathcal N|dF|^2\ge-\int\frac{\mathrm{div}(\mathcal N\nabla w)}wF^2$, and $-\mathrm{div}(\mathcal N\nabla w)/w=2\Delta\mathcal N-4|d\mathcal N|^2/\mathcal N=(4-o(1))\mathcal N$. With $F=|h|$, $|d|h||\le|\nabla h|$ and a cutoff, and since $|\beta|=O(\mathcal N^{-3})$,
$$\int(\mathcal N-|\beta|)|\nabla h|^2\ge(4-\varepsilon)\int\mathcal N|h|^2-C_\varepsilon\int_{K_\varepsilon}|h|^2 .$$
So the metric part of $\mathcal E$ is, up to compact forms, at least
$$\int(\mathcal N-|\beta|)\big(|p|^2+\tfrac14|\nabla h|^2\big)-\tfrac12\int\mathcal N|h|^2\ \ge\ \int(\mathcal N-|\beta|)\big(|p|^2+(\tfrac14-\tfrac1{2(4-\varepsilon)})|\nabla h|^2\big)-C\int_K|h|^2 ,$$
and $\frac14-\frac18>0$. By the Hardy inequality this controls $\|p\|_{L^2_1}^2+\|h\|_{H^1_1}^2$ up to $\|h\|^2_{L^2(K)}$. Collect the compact forms, and add a multiple of $\int_K|h|^2+|\varphi|^2$ to $\mathcal A$ and subtract it from $\mathcal B$. $\square$

## 5. Positivity

**Lemma 10 (off-shell identity).** For all data on $\Sigma$, not assumed to satisfy any constraint except $dF^I=0$, and every section $\epsilon$ of $S^c$,
$$\mathrm{div}(\epsilon^\dagger\gamma^{ij}D_j\epsilon)=|\slashed D\epsilon|^2-|D\epsilon|^2-|\Lambda\epsilon|^2-\tfrac14\big[N_\epsilon H+2\beta_\epsilon^iM_i+2f_\epsilon X^IG_I\big],$$
with $\slashed D=\gamma^iD_i$, $N_\epsilon=\epsilon^\dagger\epsilon$, $\beta_\epsilon^i=\epsilon^\dagger\gamma^i\gamma^0\epsilon$, $f_\epsilon=\epsilon^\dagger i\gamma^0\epsilon$.

*Proof.* Write $D_i=\nabla_i+\mathsf M_i$. One checks $\sum_i(\mathsf M_i^\dagger\gamma^{ij}+\gamma^{ij}\mathsf M_i)=0$. So the left side is $(D_i\epsilon)^\dagger\gamma^{ij}D_j\epsilon+\epsilon^\dagger\mathsf C\epsilon$ with $\mathsf C=\gamma^{ij}D_iD_j=-\frac14R+\gamma^{ij}(\mathsf M_i\mathsf M_j+\nabla_i\mathsf M_j)$, where the gauge curvature $-\frac{3i}2\bar X_IF^I$ is part of $\nabla_i\mathsf M_j$ antisymmetrized. The first term is $|\slashed D\epsilon|^2-|D\epsilon|^2$, by $\gamma^{ij}=\gamma^i\gamma^j-\delta^{ij}$. It remains to show
$$\mathsf C+Q_{IJ}\Lambda^{I\dagger}\Lambda^J=-\tfrac14H-\tfrac12M_i\gamma^i\gamma^0-\tfrac i2X^IG_I\gamma^0 .\tag{5.1}$$
We use $F^I=X^I\mathfrak F+F^I_\perp$, $\bar X_IF^I=W\mathfrak F+Q(\bar X_\perp,F_\perp)$, $\nabla W=Q(\bar X_\perp,\nabla X)$, $d\mathfrak F=-\frac23Q_{IJ}dX^J\wedge F^I_\perp$, $Q(F,F)=\frac32\mathfrak F^2+Q(F_\perp,F_\perp)$, $C_{IJK}X^IF^JF^K=(9X_JX_K-2Q_{JK})F^JF^K$, $X^IG_I=\frac32\nabla_i\mathfrak E_i-Q(\nabla_iX,E_{\perp i})-\frac1{16}\varepsilon(6\mathfrak B\mathfrak B-2Q(B_\perp,B_\perp))$ and $\mathcal V=6W^2-\frac92Q(\bar X_\perp,\bar X_\perp)$. They follow from the definitions and the symmetric space condition. After this, both sides of (5.1) depend on the vectors $\nabla_iX,\pi,E_{\perp i},B_{\perp ij},\bar X_\perp$ orthogonal to $X_I$ only through their $Q$-products. So (5.1) is a finite set of identities between coefficients, and it is enough to check it when the orthogonal space is one-dimensional. Then (5.1) is a polynomial identity of degree two in $118$ variables ($K$, $\mathfrak E$, $\mathfrak B$, the orthogonal fields, $W$, $\bar X_\perp$, all first derivatives, $R$). Derivatives enter linearly. It is verified in exact arithmetic by evaluating all coefficients (part 1). $\square$

**Lemma 11.** $\slashed D:H^1(S^c)\to L^2(S^c)$ for the background is an isomorphism.

*Proof.* Lemma 10 on the background, where all constraints hold, gives $\|\slashed D\psi\|^2=\|D\psi\|^2+\|\Lambda\psi\|^2$ for $\psi\in C_c^\infty$, and so for $\psi\in H^1$. Near infinity $D_\nu\psi=\nabla_\nu\psi+\frac12\gamma_\nu\psi+O(\mathcal N^{-2})\psi$ for the radial unit vector $\nu$. On the eigenspaces $\gamma_\nu=\pm1$ the Hardy inequality applies to $e^{\pm t/2}\psi_\pm$ with $2k=3\mp1$, so $k\ge1$. This gives $\|D\psi\|^2\ge c\|\psi\|^2_{H^1}-C\|\psi\|^2_{L^2(K)}$. If $\psi\in H^1$ and $D\psi=0$, then along outward rays $|\psi|'\ge-(\frac12+C\mathcal N^{-2})|\psi|$, so $|\psi|\ge ce^{-t/2}$ on each ray where $\psi\ne0$. Since the volume grows like $e^{3t}$, this is not in $L^2$. So $\psi=0$. By the usual compactness argument $\|\slashed D\psi\|\ge c\|\psi\|_{H^1}$. So $\slashed D$ is injective with closed range. Its formal adjoint is $\gamma^0\slashed D(\gamma^0)^{-1}$, because $\mathrm{tr}K=0$ (part 1). A $\psi\in L^2$ orthogonal to the range satisfies $\slashed D^*\psi=0$, is in $H^1$ by local elliptic estimates, and $(\gamma^0)^{-1}\psi$ is in the kernel of $\slashed D$, so $\psi=0$. $\square$

Let $\zeta_c=(N_c,\beta_c,f_cX^I)$ be the parameters of Lemma 1(b), and $\mathcal E_c=\frac12D^2\mathcal H_{\zeta_c}$.

**Proposition 12.** (a) For every $u\in\mathbf X_0$ and unit $c$ let $\psi_c=\psi_c(u)\in H^1$ solve $\slashed D\psi_c=-\slashed D'(u)\epsilon_c$. Then
$$\mathcal E_c(u)=4\int\big|D'(u)\epsilon_c+D\psi_c\big|^2+4\int\big|\Lambda'(u)\epsilon_c+\Lambda\psi_c\big|^2\ \ge0 .$$
(b) $\mathcal E(u)=\frac12(\mathcal E_c(u)+\mathcal E_{c^\perp}(u))\ge0$ on $\mathbf X_0$, where $c^\perp$ is the unit vector orthogonal to $c$.
(c) If $k\in\mathbf X_0$ and $\mathcal E(k)=0$, then for all $c$: $D'(k)\epsilon_c+D\psi_c=0$, $\Lambda'(k)\epsilon_c+\Lambda\psi_c=0$, and $\mathcal L_ck+\gamma(\delta\zeta_c)=0$. Here $\mathcal L_c$ is the linearized evolution along $V_c$ and $\delta\zeta_c\in\mathbf Z$ is the first variation of $(\epsilon^\dagger\epsilon,\epsilon^\dagger\gamma\gamma^0\epsilon,\epsilon^\dagger i\gamma^0\epsilon X^I)$ under $(k,\psi_c)$.

*Proof.* Take $u\in C_c^\infty$ (no constraint assumed) and $\psi\in C_c^\infty$. Spinors are identified for different metrics by the symmetric frame change. Integrate Lemma 10 for the data with perturbation $su$ and the spinor $\epsilon_c+s\psi$. Outside a compact set nothing changes, and there both sides vanish identically. So there is no boundary term, and
$$\int\sqrt g[-N_\epsilon H-2\beta_\epsilon^iM_i-2f_\epsilon X^IG_I]=4\int\sqrt g(|D\epsilon|^2+|\Lambda\epsilon|^2-|\slashed D\epsilon|^2)\tag{5.2}$$
along the family. Here the twisting bundle does not change, because $a^I$ is a global one-form. The first derivative at $s=0$ gives $D\mathcal H_{\zeta_c}=0$. Half of the second derivative gives
$$\mathcal E_c(u)+\langle\mathfrak c(u),\delta\zeta_c(u,\psi)\rangle=4\|D'(u)\epsilon_c+D\psi\|^2+4\|\Lambda'(u)\epsilon_c+\Lambda\psi\|^2-4\|\slashed D'(u)\epsilon_c+\slashed D\psi\|^2 .\tag{5.3}$$
Both sides are continuous in $(u,\psi)\in\mathbf X\times H^1$. To see this recall $|\epsilon_c|^2=\mathcal N$. So $D'(u)\epsilon_c$ is bounded in $L^2$ by $\|u\|$, since it contains $\nabla h,p,d,da,a$ and low terms with bounded coefficients, while $\varphi$ enters with coefficient $O(\mathcal N^{-2})$. In $\Lambda'(u)\epsilon_c$ the only delicate term is $\frac12(\gamma^i\partial_i\varphi-2\varphi)\epsilon_c=\frac12\gamma^i(\partial_i\varphi+2\varphi\,\partial_i\log\mathcal N)\epsilon_c-\varphi(1+\gamma(d\log\mathcal N))\epsilon_c$. The equation $D_i\epsilon_c=0$ gives $\partial_i\mathcal N=-\epsilon_c^\dagger\gamma_i\epsilon_c(1+O(\mathcal N^{-2}))+O(\mathcal N^{-2})$, so $|(1+\gamma(d\log\mathcal N))\epsilon_c|^2=O(\mathcal N^{-1})$, and $\int\mathcal N^{-1}|\varphi|^2\le C\|\varphi\|_*^2$. Also $\delta\zeta_c(u,\psi)$ is bounded in $\mathbf Z$: terms $\epsilon_c^\dagger\psi$ are of size $\mathcal N^{1/2}|\psi|$, terms $h*\beta_c$ of size at most $\mathcal N|h|$, and terms $f_c\varphi$ of size $C|\varphi|$. So (5.3) holds on $\mathbf X\times H^1$. For $u\in\mathbf X_0$ and $\psi=\psi_c(u)$, which exists by Lemma 11, it is (a).

(b) By Lemma 1(b), $\zeta_c+\zeta_{c^\perp}=2\zeta_T$. (c) $\mathcal E_c(k)=\mathcal E_{c^\perp}(k)=0$, so the squares vanish, and $\slashed D'(k)\epsilon_c+\slashed D\psi_c=0$. Polarize (5.3) with $(v,0)$, $v\in C_c^\infty$, and $(k,\psi_c)$. The right side is zero and $\mathfrak c(k)=0$. So $2\mathcal E_c(v,k)+\langle\mathfrak c(v),\delta\zeta_c\rangle=0$, that is $\Omega(v,\mathcal L_ck+\gamma(\delta\zeta_c))=0$ for all $v\in C_c^\infty$. $\square$

*Remark on spin$^c$.* arXiv:2508.19108 (after Corollary 5.2.1) leaves open whether Witten's method can be adapted to spin$^c$ structures. For the second variation at fixed flux this is not an obstacle. The background spinors are global sections of $S^c$, the bundle does not change under the perturbation, and the perturbed Witten equation is solved on the same bundle with decaying $\psi$. Positivity is claimed only at fixed flux. This agrees with arXiv:0909.3289, where smooth solitons with other fluxes violate the usual BPS bound.

**Corollary 13.** $\mathbf K=\{k\in\mathbf H:\mathcal E(k)=0\}$ is finite-dimensional, equals the radical of $\mathcal E$ on $\mathbf H$, and for every closed complement $\mathbf H_1$ of $\mathbf K$ in $\mathbf H$ there is $c>0$ with $\mathcal E(u)\ge c\|u\|^2$ on $\mathbf H_1$.

*Proof.* A nonnegative form has its zero set equal to its radical. If $u_n\in\mathbf K$ or $u_n\in\mathbf H_1$ with $\|u_n\|=1$ and $\mathcal E(u_n)\to0$, take a weak limit $u$. Then $\mathcal A(u_n-u)=\mathcal E(u_n-u)-\mathcal B(u_n-u)$, $\mathcal B(u_n-u)\to0$, and $\mathcal E(u_n-u)=\mathcal E(u_n)-2\mathcal E(u_n,u)+\mathcal E(u)\to-\mathcal E(u)\le0$. So $u_n\to u$ strongly and $\mathcal E(u)=0$. In $\mathbf K$ this shows that the unit ball is compact. In $\mathbf H_1$ it gives $u\in\mathbf K\cap\mathbf H_1$ with norm one, a contradiction. $\square$

## 6. The kernel

**Proposition 14.** $\mathbf K$ has real dimension two. It is spanned by the classes $k_1,k_2$ of $\gamma(\kappa X_1),\gamma(\kappa X_2)$, where $\kappa(\rho)$ is a cutoff that vanishes near the bolt and is $1$ near infinity. These are the two rotations of the solution by the broken part of $SU(2)_R$. Moreover $\Omega(k_1,k_2)\neq0$, and $U(1)_R$ acts on $\mathbf K$ without nonzero invariant vector.

*Step 1. Invariance.* $SU(2)_L\times U(1)_R$ acts on $\mathbf H$ by bounded operators, continuously, and preserves $\mathcal E$. So it acts smoothly on the finite-dimensional space $\mathbf K$. Let $k\in\mathbf K$. Subtract the last equations of Proposition 12(c) for $c$ and $c^\perp$. As $V_c-V_{c^\perp}=-4\hat n\cdot L$ we get $\ell_{\hat n}k=\gamma(\zeta')$, where $\ell_{\hat n}$ is the Lie derivative along $\hat n\cdot L$ and $\zeta'$ is $\frac14(\delta\zeta_c-\delta\zeta_{c^\perp})$ plus the gauge function $a(\hat n\cdot L)$. This function accounts for $i_L da=\mathcal L_La-d(a(L))$. It lies in $\mathbf Z$. Since $\ell_{\hat n}k\in\mathbf K\subset\mathbf H$, Proposition 8 gives $\ell_{\hat n}k=0$ and $\zeta'=0$. So $k$ is $SU(2)_L$-invariant, and the vector part of $\delta\zeta_c$ does not depend on $c$. In other words, for the perturbed data and spinors the bilinear vectors $V_i=-2L_i$ are unchanged to first order, and $V_0=\partial_T$ when $\delta\zeta_{c}$ is used as perturbation of lapse, shift and potential. The latter perturbation is $SU(2)_L$-invariant and we use it from now on. The perturbed spacetime fields are then $T$-independent and $SU(2)_L$-invariant. They depend on functions of $\rho$ only. The map $u\mapsto\psi_c(u)$ is equivariant, so the perturbed $\epsilon_a$ is again a doublet $D_{ab}(h)(\eta_b+\delta\eta_b)(\rho)$.

*Step 2. Algebraic relations.* For every spinor $\epsilon$ the Fierz identity $N_\epsilon^2-|\beta_\epsilon|^2=f_\epsilon^2$ holds (part 1). Apply it to $\epsilon_c$ for all $c$. With $f_c=f_0+\hat n\cdot\vec f$, $V_c=V_0+\hat n\cdot\vec V$ and $|\hat n|=1$ we get a function $C_0$ with
$$g_5(V_0,V_0)=-f_0^2-C_0,\quad g_5(V_0,V_i)=-f_0f_i,\quad g_5(V_i,V_j)=-f_if_j+C_0\delta_{ij}.\tag{6.1}$$
Also $D_i\epsilon=0$ and $\Lambda^I\epsilon=0$ imply $d(f_cX^I)=-F^I(V_c,\cdot)$ on $\Sigma$ (part 1). Hence
$$F^I(V_0,\cdot)=-d(f_0X^I),\qquad F^I(V_i,\cdot)=-d(f_iX^I).\tag{6.2}$$
These relations hold for the perturbed fields to first order. By $SU(2)_L$-invariance $f_0$ and $C_0$ are functions of $\rho$, and $f_i=\mathsf R_{ia}(h)u_a(\rho)$ with $\mathsf R$ the adjoint representation. On the background $(u_a)=(0,0,\pm U)$ and $C_0=4b^2$. In the frame $X_a$, (6.1) says $4g(X_a,X_b)=C_0\delta_{ab}-u_au_b$. Evaluated on $L_i,L_j$, (6.2) gives $A^I(X_a)=\pm\frac12u_aX^I$, with the sign for which the background is $\frac12UX^I\sigma_3$.

Decompose under $U(1)_R$. An invariant tensor field has weights $0,\pm1,\pm2$ and the components decouple.

*Step 3. Weight $\pm2$.* Only the components $h(X_a,X_b)$, $a,b\in\{1,2\}$, trace-free, have this weight, together with the same components of $p$. By (6.1) they are first variations of $-\frac14u_au_b$ with $u_1=u_2=0$ on the background, so they vanish. The same components of $K$ are determined by $K=(\partial_T-\mathcal L_\beta)g/(2\mathcal N)$ and vanish. So there is no kernel element of weight $\pm2$.

*Step 4. Weight $\pm1$.* Let $\xi=\xi_1(\rho)X_1+\xi_2(\rho)X_2$. Under $\gamma(\xi)$ the functions $u_1,u_2$ change by $\pm U\xi_2,\mp U\xi_1$. Since $U>0$ there is a unique such $\xi\in H^1_{loc}(0,\infty)$ for which $k'=k-\gamma(\xi)$ has $u_1=u_2=0$. By (6.1) and (6.2), $k'$ then has no weight-one component in $h(X_a,X_b)$, in $g_5(V_0,X_a)$, in $A(X_a)$, and none in $F(V_0,\cdot)$ and $F(X_a,\partial_\rho)$. Scalars have weight zero. The only remaining component is $h(\partial_\rho,X_a)=:S_a$, $a=1,2$. It changes the frame ($e_4=\partial_\rho-b^{-2}S_aX_a$), and with it the connection, $K_{14},K_{24}$ and the components $B_{14},B_{24}$. The equations $D_i'\epsilon+D_i\psi=0$ along the sphere directions contain no derivative of $S_a$ or $\psi$. Split them by weight. Among them, for each of the two weights, is an equation that contains $S$ alone (part 4, printed there, and its complex conjugate): it reads
$$\frac{s\,U}{4ab^2}\,S=0 .$$
This uses the identity $2av+Uu=2sb$, which follows from $a=ps+uv$, $b=pv+su$, $U=s^2-p^2+u^2-v^2$ and $p^2+s^2=u^2+v^2$. Since $s,U>0$, $S=0$. So $k=\gamma(\xi)$ away from the bolt, $h(\partial_\rho,X_a)=b^2\xi_a'$ and, in frame components, $h_{23},h_{13}=\pm\xi_aU^2/(4ab)$.

We claim that $\xi_\infty=\lim_{\rho\to\infty}\xi$ exists and determines $k$. Near the bolt $a\sim\rho/2$ and $J\sim\mathrm{const}\cdot\rho$. From $h\in L^2_1$ we get $\int(\xi'^2+\xi^2/\rho^2)\rho\,d\rho<\infty$ there. At infinity $\int\mathcal N^6|\xi'|^2dt<\infty$ with $t=\log\mathcal N$, so $\xi_\infty$ exists and $|\xi-\xi_\infty|\le C\mathcal N^{-3}$. Suppose $\xi_\infty=0$. Since $\mathrm{div}\,h=0$ and $h=\mathcal L_\xi g$, $\frac12\int|h|^2$ over a shell equals the difference of the boundary terms $Jb^2\,\xi\cdot\xi'$. At the bolt $|J\xi\xi'|\le C\rho^2(\xi'^2+\xi^2/\rho^2)$, which tends to zero along a sequence. At infinity $|Jb^2\xi\xi'|\le C\mathcal N^2|\xi'|$, which tends to zero along a sequence. So $h=0$ and then $\xi=0$. Hence the weight $\pm1$ part of $\mathbf K$ has real dimension at most two.

Conversely, $\gamma(\kappa X_a)$, $a=1,2$, lies in $\mathbf X_0$. Near infinity $|h|=U^2/(4ab)=O(\mathcal N^{-6})$, $|i_{X_a}F|=O(\mathcal N^{-3})$, and the other components are not larger. As in Lemma 3(a), $\mathcal L_T\gamma(\kappa X_a)=-\gamma(\zeta')$, where $\zeta'$ is the Lie derivative of $(\mathcal N,\beta,f_0X^I)$ along $\kappa X_a$. Its only component is the shift $[\kappa X_a,\omega X_3]=O(\mathcal N^{-3})$, so $\zeta'\in\mathbf Z$. Therefore $2\mathcal E(v,\gamma(\kappa X_a))=-\langle\mathfrak c(v),\zeta'\rangle=0$ for all $v\in\mathbf X_0$. So its class $k_a$ is in $\mathbf K$.

*Step 5. Symplectic pairing.* $\gamma(\kappa X_1)$ satisfies the constraints, and $\gamma(\kappa X_2)$ is generated by $\mathcal H_{\kappa X_2}$. Integrate by parts over $\{\rho<R\}$. Only the boundary term of the momentum constraint survives,
$$\Omega(k_1,k_2)=\pm\lim_{R\to\infty}2\oint_{S_R}\delta P(X_2,\nu),\qquad\delta P=\mathcal L_{X_1}P .$$
By invariance of the integral under the flow of $X_1$ on $S_R$, this is $\mp2\oint P([X_1,X_2],\nu)=\mp2\oint P(X_3,\nu)=\mp2\cdot16\pi^2\lim ab^2\cdot aK_{34}$. By the exact limit $a^3b^2\omega'/\mathcal N\to1/(4\alpha_0)$ (part 4), and $K_{34}=-a\omega'/(2\mathcal N)$, we get $|\Omega(k_1,k_2)|=4\pi^2/\alpha_0\ne0$. This is the angular momentum of the soliton in units $16\pi G=1$, in agreement with $J=\pi/(2\alpha_0g^3)$ for $2\partial_\psi$ in (75) of arXiv:2111.06831. In particular $k_1,k_2$ are nonzero and independent.

*Step 6. Weight zero.* Let $k\in\mathbf K$ have weight zero. The functions $f_0,C_0,X^I$ and $u_3=:\pm U$ (perturbed) are scalars under the transformations $\xi_3(\rho)X_3$ and $\tau(\rho)\partial_T$. Using these, locally on $(0,\infty)$, we remove $h(\partial_\rho,X_3)$ and $g_5(\partial_T,\partial_\rho)$. The latter is possible since $g_5(\partial_T,\partial_T)\ne0$. Then by (6.1), (6.2) the fields have the form of the background with perturbed functions $a,b,U,f_0,X^I,\mathcal N,\omega$ and $g_{\rho\rho}$. The component $A_\rho(\rho)$ is pure gauge. The perturbed $\eta_b$ has weight zero, so it is of the form in Lemma 1 with perturbed complex $p,s,u,v$. The equations are linear in these with real coefficients, in the sense that each component equation is $1$ or $i$ times a real one. So the real parts also solve them, and we may take them real. By Step 1 the normalizations $a=ps+uv$, $b=pv+su$, $p^2+s^2=u^2+v^2$ persist, and $U=s^2-p^2+u^2-v^2$, $f_0=s^2-p^2+v^2-u^2$.

The eight sphere components of $D_i\epsilon=0$ are linear equations for the functions $a',K_{34},\mathfrak E_4,\mathfrak B_{12},\mathfrak B_{43},W,\bar X\cdot A(e_3)$ with $b'$ given. The determinants that occur are $-8b^6a\mathcal N$ and $\mp8s(pu+sv)/a$, which do not vanish. So these functions are determined by $(p,s,u,v,b')$. Together with $D_4\epsilon=0$ and $\Lambda^I\epsilon=0$ the solution satisfies (exact, part 4)
$$(b^2U)'=0,\qquad WU^2\,(f_0/U)'=-U',\qquad (X^I)'=-\tfrac32U\,(f_0/U)'\,\bar X^I_\perp .\tag{6.3}$$
The last two give $(X_I/U)'=\bar X_I(f_0/U)'$. Since (6.3) follows from equations that hold to first order with nonvanishing determinants, the perturbation satisfies the linearized (6.3). Hence the numbers
$$\delta q_I=\delta\big(X_I/U-\bar X_If_0/U\big),\qquad\delta(b^2U)$$
do not depend on $\rho$. Evaluate them at the bolt.

- $a\in L^2$ and $da\in L^2$ near the bolt. With $a=\alpha(\rho)\sigma_3+\dots$ this gives $\int(\alpha^2+\alpha'^2)\rho^{-1}d\rho<\infty$, so $\alpha\to0$. So $\delta(UX^I)\to0$. Contract with $X_I$ to get $\delta U\to0$, and then $\delta X^I\to0$.
- $h\in H^1$ near the bolt. The function $h(X_3,X_3)/a^2$ is the component $h_{33}$ and $h(X_3,X_3)\to0$ along a sequence. By (6.1) $\delta(4b^2-U^2)=4h(X_3,X_3)$, so $\delta(4b^2)\to0$. Hence $\delta(b^2U)=0$.
- $g_5(\partial_T,X_3)=g(\beta,X_3)$ equals $\pm\frac12f_0U$ by (6.1). Its variation is $\omega h(X_3,X_3)+g(\delta\beta,X_3)$, and $|g(\delta\beta,X_3)|\le a|\delta\beta|$ with $\delta\beta\in L^2$ near the bolt, so it tends to zero along a sequence. Hence $\delta f_0\to0$, because $f_0=0$ and $U>0$ at the bolt.

So all $\delta q_I$ and $\delta(b^2U)$ vanish. Then the perturbation of $(U,f_0,X^I,b)$ is the one given by a change of the coordinate, $\chi(\rho)\partial_\rho$. After removing it these functions are unperturbed, $a$, $\mathcal N$, $\omega$ are unperturbed by (6.1), $g_{\rho\rho}$ is unperturbed by the second equation of (6.3) (it fixes $d\rho$ in terms of $b'$ and the functions, through $W=b'/(pu+sv)$), and $K,E,\pi$ are unperturbed by stationarity and (6.2). We conclude that away from the bolt
$$k=\gamma(\zeta),\qquad\zeta=\tau(\rho)\zeta_T+\xi_3(\rho)X_3+\chi(\rho)\partial_\rho+\lambda^I(\rho).$$

It remains to show $k=0$. We use $k\in\mathbf H$.

- $\delta\mathrm{tr}K=0$ gives $P_{v_0}(\mathcal N\tau)=0$. Since $P_{v_0}\mathcal N=0$ (the case $\tau=1$), $(J\mathcal N^2\tau')'=0$ and $\tau'=c_1/(J\mathcal N^2)$. Near the bolt this is of size $c_1/\rho$. The $(4,4)$ component of $\delta K$ contains $(\mathcal N\tau)''\sim c_1/\rho^2$. The other terms are $\mathcal N\tau$ times bounded functions, of size $\log\rho$, and $2K_{34}a\xi_3'$. Now $a\xi_3'=h_{34}-2\mathcal N\tau K_{34}$ and $K_{34}=O(\rho^2)$, so these are in $L^2$. As $p\in L^2$ and $h\in L^2$, $c_1=0$. So $\tau$ is constant, and we may take $\tau=0$ because $\gamma(\zeta_T)=0$.
- $\mathrm{div}\,h=0$ contracted with the Killing field $X_3$ gives $(Ja^2\xi_3')'=0$, so $h_{34}=a\xi_3'=c_2/(Ja)\sim c_2/\rho^2$, which is in $L^2$ only for $c_2=0$. So $\xi_3$ is constant and $\gamma(\xi_3X_3)=0$.
- Now $h=\mathcal L_{\chi\partial_\rho}g$ has frame components $2\chi b'/b$ (twice), $2\chi a'/a$, $2\chi'$. So $\frac12\int J|h|^2$ over a shell is the difference of $J h_{44}\chi$ at its ends. Near the bolt $|\chi|\le C\rho|h|$, so $|Jh_{44}\chi|\le C\rho^2|h|^2$, which tends to zero along a sequence since $\int\rho|h|^2d\rho<\infty$. At infinity $b'/b\to1$, so $|Jh_{44}\chi|\le CJ|h|^2$, which tends to zero along a sequence since $\int\mathcal NJ|h|^2<\infty$. So $h=0$ and $\chi=0$.
- $\mathrm{div}(\mathcal Nd\lambda^I)=0$ gives $\lambda'=c_3/(J\mathcal N)\sim c_3/\rho$. This is in $L^2(\rho\,d\rho)$ only for $c_3=0$.

So $k=0$. Steps 3 to 6 prove the proposition, with $U(1)_R$ acting on $\mathrm{span}(k_1,k_2)$ as rotation. $\square$

## 7. Flux directions

**Proposition 15.** There are $N$ stationary elements $s_1,\dots,s_N\in\hat{\mathbf X}$ with $\mathfrak c(s_I)=0$, such that $s_I-\omega_I\in\mathbf X$ and $\mathcal E(s_I,v)=0$ for all $v\in\mathbf X_0$. Every $u\in\hat{\mathbf X}$ with $\mathfrak c(u)=0$ is $\sum_Ic^Is_I+v$ with unique $c\in\mathbb R^N$ and $v\in\mathbf X_0$. The variations of the soliton parameters are, modulo gauge, combinations of the $s_I$ and elements of $\mathbf K$.

*Proof.* $\mathfrak c(\omega_I)$ is smooth with compact support. By Lemma 6(c) there is $w_I\in\mathbf X$ with $\mathfrak c(\omega_I+w_I)=0$. Averaging over the compact group $SU(2)_L\times U(1)_R$, we may take $w_I$ invariant. For $v\in\mathbf X$ define $2\mathcal E(\omega_I+w_I,v)=\Omega(v,\mathcal L_T(\omega_I+w_I))$. This contains $v$'s global potential $a_v$ and is bounded in $v$. The proof of Lemma 3(a) uses only local identities, a partition of unity for $\zeta$ and $\mathfrak c=0$, so $\mathcal E(\omega_I+w_I,\gamma(\zeta))=0$ for $\zeta\in\mathbf W$. So $v\mapsto\mathcal E(\omega_I+w_I,v)$ is a bounded functional on $\mathbf Q\cong\mathbf H$. It is invariant under $U(1)_R$ and so vanishes on $\mathbf K$ by Proposition 14. By Corollary 13 and the Riesz theorem there is $v_I\in\mathbf H$ with $\mathcal E(v_I,v)=-\mathcal E(\omega_I+w_I,v)$ for all $v\in\mathbf H$. Put $s_I=\omega_I+w_I+v_I$. Then $\Omega(v,\mathcal L_Ts_I)=0$ for all $v\in\mathbf X_0$. The vector $\mathcal L_Ts_I$ has zero flux, because the evolution changes $\delta F$ by an exact form. So by Proposition 8 it is pure gauge, and $s_I$ is stationary modulo gauge. The decomposition is clear from the definition of $\hat{\mathbf X}$. A variation $\dot s$ of the parameters $q_I$ (tangent to $\alpha_1=\alpha_0$, in coordinates with fixed asymptotics, see (62) of arXiv:2111.06831) is in $\hat{\mathbf X}$ and stationary, so $\mathcal E(\dot s,v)=\frac12\Omega(v,\mathcal L_T\dot s)=0$. Subtracting $\sum c^Is_I$ leaves an element of the radical $\mathbf K$. $\square$

The fluxes of a parameter variation are $2\pi$ times the variation of $UX^I$ at the bolt, and $X_I/U=q_I$ there. So the $N-1$ parameter directions have independent fluxes. One more stationary direction remains. It is not a variation of the supersymmetric family. The theorem needs no quotient by it.

## 8. Proof of the theorem

Let $\mathbf H_1=\{v\in\mathbf H:\Omega(v,k)=0\ \forall k\in\mathbf K\}$. By Proposition 14, $\Omega$ is nondegenerate on $\mathbf K$, so $\mathbf H=\mathbf K\oplus\mathbf H_1$. By Corollary 13, $\mathcal E\ge c\|\cdot\|^2$ on $\mathbf H_1$.

Let $u(T)$ be a solution. The fluxes are conserved, so $u(T)=\sum c^Is_I+v(T)$ with constant $c$ and $v(T)\in\mathbf X_0$. By (2.2), Lemma 3(b) and $\mathcal E(s_I,\cdot)=0$,
$$\Omega(v',\dot v)=2\mathcal E(v',v)\qquad\text{for all }v'\in\mathbf X_0 .\tag{8.1}$$
Write $[v]=k(T)+v_1(T)$ with $k\in\mathbf K$, $v_1\in\mathbf H_1$. For $v'\in\mathbf K$ the right side of (8.1) is zero. So $\Omega(v',\dot k)=0$ for all $v'\in\mathbf K$, and $k$ is constant. For $v'=\dot v$, $0=\Omega(\dot v,\dot v)=2\mathcal E(\dot v,v)=\frac{d}{dT}\mathcal E(v)$. Hence $\mathcal E(v_1(T))=\mathcal E(v(T))$ is constant and
$$\|v_1(T)\|\le c^{-1/2}\mathcal E(v_1(0))^{1/2}\le C\|v_1(0)\| .$$
The norm of $[u]$ is equivalent to $|c|+\|k\|+\|v_1\|$, because these are components in a topological direct sum. So $\|[u(T)]\|\le C\|[u(0)]\|$ for all $T$, with $C$ depending only on the background. The span $\mathbf S$ of the parameter variations is finite-dimensional, so closed, and it consists of stationary classes. So the evolution acts on the quotient by $\mathbf S$ and the norm of the quotient map is not larger than $C$. $\square$

**Existence.** On the Hilbert space $(\mathbf H_1,\mathcal E)$ define the bounded operator $\mathsf S$ by $\Omega(v',v)=2\mathcal E(v',\mathsf Sv)$. It is skew-adjoint, and injective because $\Omega$ is nondegenerate on $\mathbf H_1$. So $\mathsf S^{-1}$ is a densely defined skew-adjoint operator, and by Stone's theorem it generates a one-parameter group of isometries of $(\mathbf H_1,\mathcal E)$. Equation (8.1) is $\mathsf S\dot v_1=v_1$. So every datum has a unique evolution, it is given by this group, and the theorem holds for it. Since the group commutes with its generator, the same bound holds for all $T$-derivatives of a solution.

## 9. Remarks

1. *Why trapping does not matter here.* The supersymmetric energy $\mathcal E_c$ is degenerate for waves concentrated where $V_c$ is null, which is the surface $y=\cos\theta$ for $V=\partial_t$. This is the reason for the expectation of instability in arXiv:2111.06831, and for the amplification theorem of arXiv:1810.03026, whose geometries have asymptotically flat or Kaluza-Klein ends and no globally timelike Killing field of this kind. Here the average of $\mathcal E_c$ and $\mathcal E_{c^\perp}$ has no such degeneration. Stable trapping is still present, and boundedness is compatible with very slow decay or no decay. By the existence statement the evolution on $\mathbf H_1$ is a group of isometries, so its energy does not decay at all.
2. *Where supersymmetry is used.* Timelikeness of $\partial_T$ gives Proposition 9, that is, finitely many possible growing modes. Supersymmetry excludes them (Proposition 12) and allows the exact computation of the kernel (Proposition 14).
3. *What is not claimed.* Nothing is said about the nonlinear evolution, about decay, or about the size of $C$.
4. *Charges.* The electric charges of a perturbation are fixed by the fluxes, because $\Sigma$ has no inner boundary and $d(Q_{IJ}*F^J)$ is quadratic in $F$. So no condition on charges is needed.
E
grep -n ";" proof.md | head; wc proof.md; date -u
````

### TOOL RESULT  2027-01-02T01:28:32

````
11:- $g=b^2(\sigma_1^2+\sigma_2^2)+a^2\sigma_3^2+d\rho^2$ on $\Sigma$, $\;4b^2=1/(\alpha_0U)$, $\;4a^2=4b^2-U^2$, $\;dy/d\rho=4\alpha_0\mathcal N a$,
  274  6810 57267 proof.md
Sat Jan  2 01:28:32 UTC 2027
````

### TOOL CALL Bash  2027-01-02T01:32:13

````
command:
cd /WORK/out; grep -n "^def \|^# \|nvar\|len(" verify.py | head -70; cat check_output.txt | cut -c1-190 | head -50
````

### TOOL RESULT  2027-01-02T01:32:13

````
9:def claim(n,ok,text):
12:def info(ok,text): print('   %s  %s'%('ok ' if ok else 'BAD',text),flush=True); return ok
13:# ---------------------------------------------------------------- Clifford algebra, numpy version
20:def Sy(v):
24:def As(v):
28:def FA(i,e,b):
34:            if len({i,a,c})==3: t=t+b[a,c]*G[i]@G[a]@G[c]
36:def slash(e,b): return -2*sum(e[i]*G[i] for i in range(4))@g0+sum(b[i,j]*GG[i][j] for i in range(4) for j in range(4))
37:def Mmat(i,K,A,W,e,b): return .5*sum(K[i,k]*G[k] for k in range(4))@g0-1.5j*A[i]*I4+.5*W*G[i]+.125j*FA(i,e,b)
38:# ---------------------------------------------------------------- part 1
42:def residual(v,flip=1):
58:def part1():
93:# ---------------------------------------------------------------- Clifford algebra, sympy version
97:def FAs(i,e,b):
103:            if len({i,a,c})==3: r+=b[a,c]*GS[i]*GS[a]*GS[c]
105:def slashs(e,b):
112:def spin(c):
115:def brk(items):
119:def Ds(c,K,A,W,e,b):
122:def bgD(a,b,ap,bp,k,e,m,n,W,A):
127:# ---------------------------------------------------------------- part 2: background
131:def red(x):   # exact zero test modulo N^2, a^2, b^2, t^3=P
149:def quadr(ex):  # replace products of p,s,u,v in a quadratic form by their values
154:def part2():
183:# ---------------------------------------------------------------- part 3: coercivity inputs
184:def part3():
233:# ---------------------------------------------------------------- part 4: kernel of the energy
234:def part4():
288:    ok&=info(len(rt)>0,'weight one: one equation reads (%s) s U S/(a b^2)=0 with s,U>0, so S=0'%(rt[:1] or ['?'])[0])
293:# ---------------------------------------------------------------- part 5: tests that do not use the proof
294:def squash_exact():
311:def squash_spectrum():
323:def radial(seed,q,flip=1):
324:    # nonlinear integrated identity for random SU(2)xU(1)-invariant data and spinors, U(1)^3 theory, compact change of the soliton
367:def part5():
   ok   off-shell identity: all coefficients vanish exactly
   ok   same at 40 random full jets, residual 0.0e+00
   ok   NEGATIVE CONTROL: with the wrong Chern-Simons sign the residual is 1188
   ok   flux adjoint relation, and Dslash^* = g0 Dslash g0^-1 when tr K=0
   ok   bilinear identity d(f X^I) = -i_V F^I
   ok   Fierz identity N^2-|beta|^2=f^2
CLAIM 1: PASS  off-shell Witten-Nester identity with vector multiplets, for all C_IJK (exact)  [1s]
   ok   D_i eps_a=0 along the three sphere directions, every cubic P with alpha1=alpha0
   ok   the products of p,s,u,v are consistent
   ok   D_rho eps_a=0
   ok   Lambda^I eps_a=0 for every vector multiplet
   ok   Hamiltonian constraint of the background
   ok   N^2-|beta|^2 = f0^2+4b^2 > 0, so d_T is timelike
   ok   (3/2)*Xbar.A at the bolt is (1/4) sigma_3 for all charges: holonomy -1 cancels the spin sign
   ok   NEGATIVE CONTROL: reversed extrinsic curvature is not supersymmetric
CLAIM 2: PASS  two Killing spinors, d_T timelike, for every soliton of the family (exact)  [11s]
   ok   N decays like N^(1)
   ok   |beta| decays like N^(-3)
   ok   K_34 decays like N^(-4)
   ok   B_12 decays like N^(-4)
   ok   B_43 decays like N^(-3)
   ok   E_4 decays like N^(-3)
   ok   Xbar_I X^I-1 = O(N^-4)
   ok   potential = (6y+2 alpha2)/P^(1/3) > 0, limit 6
   ok   TT second variation at AdS matches the formula of Lemma 5 (test tensor 1)
   ok   TT second variation at AdS matches the formula of Lemma 5 (test tensor 2)
   ok   Hardy constant 4 for int N|df|^2 beats the curvature constant 2
CLAIM 3: PASS  decay rates and constants used in the coercivity proof (exact, the estimate itself is proved in proof.md)  [12s]
   ok   determinant of the first 4x4 block = -8 * b^6 * a * N, nonzero
      3x3 minors: [-8*s*(p*u + s*v)/(p*s + u*v), -8*v*(p*u + s*v)/(p*s + u*v), 8*p*(p*u + s*v)/(p*s + u*v), 8*u*(p*u + s*v)/(p*s + u*v)]
   ok   solution of the sphere equations: W=b'/(pu+sv), m=-U/2b^2, n=-U b'/(ab), A=WU/2a
   ok   (b^2 U)'=0
   ok   W U^2 y' = -U', y=f0/U
   ok   the normalisations are
[... 1187 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T01:32:22

````
command:
cd /WORK/work; cat > chk.py <<'E'
import sympy as sp, mpmath as mp
mp.mp.dps=30
# 4ps, 4uv, pv+su
for a0,a2 in [(3.,2.),(0.7,5.),(10.,1.)]:
  for y in [0.01,0.5,3.,40.]:
    a0,a2,y=map(mp.mpf,(a0,a2,y))
    P=y**3+a2*y*y+a0*y+a0;t=mp.cbrt(P);U=1/t;f0=y/t;B=y*y+a2*y+a0;W_=y*y+(a2+a0)*y+a0
    N=mp.sqrt(t*W_/(a0*B));a=mp.sqrt(y*B/(4*a0*t*t));b=mp.sqrt(t/(4*a0));w=-2*a0/B
    p,s,u,v=[mp.sqrt(z)/2 for z in (N-f0-U,N+f0+U,N-f0+U,N+f0-U)]
    print(mp.nstr([4*p*s-a*(w+2),4*u*v-a*(2-w),p*v+s*u-b,a*p*0+2*a*v+U*u-2*s*b, 4*a*a-4*b*b+U*U, w*a*a-(-f0*U/2), w*a*a-(f0*U/2)],3))
# (b')^2 as a function of b: expansion
e,a0,a2=sp.symbols('e a0 a2',positive=True)
y=1/e
P=y**3+a2*y**2+a0*y+a0
B=y**2+a2*y+a0;W_=y**2+(a2+a0)*y+a0
t=sp.Symbol('t')
# b=sqrt(t/(4a0)), db/drho = b*(P'/(6P))*4 a0 N a ; N a = sqrt(W_*y/(4 a0^2 t))
bp2=lambda:sp.simplify((sp.diff(y**0,e)))
Y=sp.symbols('Y',positive=True)
PY=Y**3+a2*Y**2+a0*Y+a0
b2=PY**sp.Rational(1,3)/(4*a0)
yp2=16*a0**2*(Y**2+(a2+a0)*Y+a0)*Y/(4*a0**2*PY**sp.Rational(1,3))
bp=b2*(sp.diff(PY,Y)/(6*PY))**2*yp2
expr=(bp-b2).subs(Y,1/e)
# extract P^(1/3)= (1/e)*(1+...)^(1/3)
c=(1+a2*e+a0*e**2+a0*e**3)**sp.Rational(1,3)
b2e=c/e/(4*a0)
ype=4*(1+(a2+a0)*e+a0*e**2)/e**2/c
dP=(3+2*a2*e+a0*e**2)*e/(1+a2*e+a0*e**2+a0*e**3)
bpe=b2e*dP**2/36*ype
print(sp.series(sp.expand(sp.series(bpe-b2e,e,0,3).removeO()),e,0,2))
E
/TOOLS/python3 -I chk.py
````

### TOOL RESULT  2027-01-02T01:32:22

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/work/chk.py", line 1, in <module>
    import sympy as sp, mpmath as mp
ModuleNotFoundError: No module named 'sympy'
````

### TOOL CALL Bash  2027-01-02T01:32:26

````
command:
cd /WORK/work; which python3; (time python3 -I chk.py) 2>&1 | head -40; sed -n 38,92p ../out/verify.py | cut -c1-210
````

### TOOL RESULT  2027-01-02T01:32:26

````
/PYTHON/bin/python3
[1.4e-28, 2.47e-32, 3.55e-30, 4.93e-32, 0.0, -3.85e-34, -0.00478]
[0.0, 9.86e-32, 0.0, 0.0, -4.93e-32, 0.0, -0.168]
[9.86e-32, 0.0, 9.86e-32, 9.86e-32, 2.47e-31, 0.0, -0.203]
[0.0, 0.0, 0.0, 7.89e-31, 2.48e-30, 0.0, -0.0242]
[-1.03e-29, -2.47e-31, -1.97e-31, 1.97e-31, 1.97e-31, 2.31e-33, -0.0126]
[9.86e-32, 1.97e-31, 0.0, 0.0, 0.0, 2.47e-32, -0.277]
[0.0, 0.0, -1.97e-31, -3.94e-31, -1.09e-30, 1.23e-32, -0.169]
[-7.89e-31, 0.0, 3.94e-31, 1.58e-30, 3.46e-30, 0.0, -0.0231]
[-7.08e-28, -4.31e-31, -1.76e-29, -2.47e-32, 4.93e-32, 0.0, -0.00214]
[-2.44e-30, -9.86e-32, -3.7e-31, 4.93e-32, 4.93e-32, -6.16e-33, -0.0809]
[-9.86e-32, 0.0, -4.93e-32, 0.0, 7.4e-32, 1.23e-32, -0.167]
[0.0, 0.0, 1.97e-31, 1.97e-31, 1.13e-30, 1.54e-33, -0.0245]
1/4 + e*(-a2/6 - 1/6 + a2**2/(18*a0)) + O(e**2)

real	0m0.411s
user	0m0.359s
sys	0m0.052s
# ---------------------------------------------------------------- part 1
layout=[('K',10),('e',4),('b',6),('x',4),('pi',1),('E',4),('B',6),('W',1),('w',1),('dK',40),('de',16),('db',24),('R',1)]
off={}; nv=0
for nm,k in layout: off[nm]=(nv,k); nv+=k
def residual(v,flip=1):
    g=lambda nm: v[off[nm][0]:off[nm][0]+off[nm][1]]
    K=Sy(g('K')); e=g('e'); b=As(g('b')); x=g('x'); pi=g('pi')[0]; E=g('E'); B=As(g('B')); W=g('W')[0]; w=g('w')[0]; R=g('R')[0]
    dK=np.array([Sy(r) for r in g('dK').reshape(4,10)]); de=g('de').reshape(4,4); db=np.array([As(r) for r in g('db').reshape(4,6)])
    Z=np.zeros(4); M=[Mmat(i,K,Z,W,e,b) for i in range(4)]
    dM=lambda i,j: .5*sum(dK[i,j,k]*G[k] for k in range(4))@g0+.5*w*x[i]*G[j]+.125j*FA(j,de[i],db[i])
    C=-R/4*I4
    for i in range(4):
        for j in range(4):
            if i!=j: C=C+GG[i][j]@(M[i]@M[j]+dM(i,j)-.75j*(W*b[i,j]+w*B[i,j])*I4)
    H=R-(np.sum(K*K)-np.trace(K)**2+1.5*(e@e+.5*np.sum(b*b))+E@E+.5*np.sum(B*B)+pi*pi+x@x-2*(6*W*W-4.5*w*w))
    Mo=np.einsum('jij->i',dK)-np.einsum('ijj->i',dK)+pi*x-1.5*b@e-B@E
    Ga=1.5*np.trace(de)-x@E-flip*(6*np.einsum('ijkl,ij,kl',eps,b,b)-2*np.einsum('ijkl,ij,kl',eps,B,B))/16
    Bi=np.array([sum(eps[l,i,j,k]*(db[i,j,k]+x[i]*B[j,k]*2/3) for i in range(4) for j in range(4) for k in range(4)) for l in range(4)])
    L=.5*sum(x[i]*G[i] for i in range(4))-.5*pi*g0-.25j*slash(E,B)-1.5*w*I4
    return C+L.conj().T@L+.25*H*I4+.5*sum(Mo[i]*G[i] for i in range(4))@g0+.5j*Ga*g0+.375j*sum(Bi[l]*G[l] for l in range(4))@g5
def part1():
    # a polynomial of degree 2 vanishes iff it vanishes at 0, +-6e_i, 6e_i+6e_j. All numbers are dyadic and small, so the arithmetic is exact.
    worst=np.abs(residual(np.zeros(nv))).max(); E6=6*np.eye(nv)
    quad=list(range(off['dK'][0]))       # derivative entries and R enter only linearly with constant coefficients
    for i in range(nv): worst=max(worst,np.abs(residual(E6[i])).max(),np.abs(residual(-E6[i])).max())
    for i in quad:
        for j in quad:
            if i<j: worst=max(worst,np.abs(residual(E6[i]+E6[j])).max())
    r=np.random.default_rng(0); mix=max(np.abs(residual(6.*r.integers(-4,5,nv))).max() for _ in range(40))
    ok=info(worst==0,'off-shell identity: all coefficients vanish exactly')&info(mix<1e-9,'same at 40 random full jets, residual %.1e'%mix)
    bad=max(np.abs(residual(6.*r.integers(-4,5,nv),flip=-1)).max() for _ in range(3))
    ok&=info(bad>1,'NEGATIVE CONTROL: with the wrong Chern-Simons sign the residual is %.0f'%bad)
    # adjoints: sum_i (M_i^+ g^{ij}+g^{ij} M_i)=0 and (g^i M_i)^+ = g0 g^i M_i g0^-1, linear in the data
    lin=0
    for t in range(10+4+1+4+6):
        v=np.zeros(25); v[t]=8; K=Sy(v[:10]); M=[Mmat(i,K,v[10:14],v[14],v[15:19],As(v[19:25])) for i in range(4)]
        for j in range(4): lin=max(lin,np.abs(sum(M[i].conj().T@GG[i][j]+GG[i][j]@M[i] for i in range(4))).max())
        K0=K-np.trace(K)/4*np.eye(4); M=[Mmat(i,K0,v[10:14],v[14],v[15:19],As(v[19:25])) for i in range(4)]
        S=sum(G[i]@M[i] for i in range(4)); lin=max(lin,np.abs(S.conj().T+g0@S@g0).max())   # tr K=0 on the background
    ok&=info(lin==0,'flux adjo
[... 1130 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T01:32:26

````
command:
cd /WORK/out; sed -n 270,292p verify.py | cut -c1-260; grep -n "Lemma 5" verify.py | cut -c1-160
````

### TOOL RESULT  2027-01-02T01:32:26

````
S=sp.Symbol('S'); a_,b_,N_,U0,O=sp.symbols('a_ b_ N_ U0 O',positive=True)
    def dD(Sa,Sb):
        cc=brk([(3,1,2,-Sa*a_/b_**3),(3,2,1,Sa/(a_*b_)),(3,0,2,Sb*a_/b_**3),(3,2,0,-Sb/(a_*b_))])
        K=sp.zeros(4); K[1,3]=K[3,1]=-O*Sa/(2*N_*b_); K[0,3]=K[3,0]=O*Sb/(2*N_*b_)
        B=sp.zeros(4); B[3,1]=Sa*U0/(2*b_**3); B[1,3]=-B[3,1]; B[3,0]=-Sb*U0/(2*b_**3); B[0,3]=-B[3,0]
        return Ds(cc,K,[0]*4,0,[0]*4,B)
    dd=dD(S,-I*S); be_=sp.symbols('be1 be2'); psi=sp.Matrix([[be_[0],0],[be_[0],0],[be_[1],0],[-be_[1],0]])
    sy_=sp.symbols('ap_ bp_ k_ e_ m_ n_ W_ A3_'); D0=bgD(a_,b_,*sy_)
    Rr=[(D0[i]*psi+act(i,sc,psi)+dd[i]*ETA) for i,sc in ((0,b_),(1,b_),(2,a_))]
    combo=[(Rr[0]-I*Rr[1]),(Rr[0]+I*Rr[1]),Rr[2]]; only=[]
    for x in [w for C_ in combo for w in C_]+[w for C_ in Rr for w in C_]:
        x=sp.expand(x)
        if x!=0 and not any(x.has(w) for w in be_): only.append(sp.factor(x))
    only=sorted(set(map(str,only)))
    rows=[sp.sympify(r,locals={'a_':a_,'b_':b_,'N_':N_,'U0':U0,'O':O,'S':S,'p':p,'s':s}) for r in only]
    Oval=2*(p*s-u*v)/A_; wit=[sp.cancel(sp.together(r.subs({a_:A_,b_:B_,N_:p*p+s*s+u*u+v*v,O:Oval,U0:U_}).subs(val)))/S for r in rows]
    wit=[sp.factor(w) for w in wit]; 
    ref=sp.cancel(sp.together((s*U_/(A_*B_**2)).subs(val))); rt=[sp.cancel(w/ref) for w in wit]; rt=[r for r in rt if r.is_number and r!=0]
    ok&=info(len(rt)>0,'weight one: one equation reads (%s) s U S/(a b^2)=0 with s,U>0, so S=0'%(rt[:1] or ['?'])[0])
    # angular momentum: a^3 b^2 Om'/N at infinity
    x=sp.Symbol('x',positive=True); js=sp.limit((a2*b2*4*al0*a2*dy(Om)).subs(t,sp.Symbol('T')).subs(y,1/x).subs(sp.Symbol('T'),sp.cbrt(1+al2*x+al0*x**2+al0*x**3)/x),x,0)
    ok&=info(sp.simplify(js*al0)==Q_(1,4),'a^2 b^2 a Om\'/N at infinity = %s, nonzero, so Omega is nondegenerate on the kernel'%js)
    return ok
230:        ok&=info(all(x==0 for x in T0_) and all(x==0 for x in div) and sp.simplify(sp.expand(lhs-rhs))==0,'TT second variation at AdS matches the formula of
````

### TOOL CALL Bash  2027-01-02T01:32:55

````
command:
cd /WORK/out; cat > ../work/ed.py <<'E'
p='proof.md';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r(r"$\;4b^2=1/(\alpha_0U)$, $\;4a^2=4b^2-U^2$, $\;dy/d\rho=4\alpha_0\mathcal N a$",r"$4b^2=1/(\alpha_0U)$, $4a^2=4b^2-U^2$, $dy/d\rho=4\alpha_0\mathcal N a$")
r(r"For every $a\in\mathbf X$-type one-form, that is $a,da\in L^2_1$, there is",r"Let $a$ be a one-form with $a,da\in L^2_1$. There is")
r("Only the boundary term of the momentum constraint survives,\n$$\\Omega(k_1,k_2)=\\pm\\lim_{R\\to\\infty}2\\oint_{S_R}\\delta P(X_2,\\nu),\\qquad\\delta P=\\mathcal L_{X_1}P .$$\nBy invariance of the integral under the flow of $X_1$ on $S_R$, this is $\\mp2\\oint P([X_1,X_2],\\nu)=\\mp2\\oint P(X_3,\\nu)=",
 "The constraint functional has shift $\\kappa X_2$ and no lapse, so the boundary terms come from the momentum constraint and from the potential part $i_{X_2}F$ of the gauge-covariant transformation. The latter are products of $E^I_4=O(\\mathcal N^{-3})$ or $F^I$ with $F^I(X_1,X_2)=b^2B^I_{12}=O(\\mathcal N^{-2})$ on spheres of area $O(\\mathcal N^3)$, and tend to zero. With the momentum as a density with mixed indices, $P^i{}_j$,\n$$\\Omega(k_1,k_2)=\\pm\\lim_{R\\to\\infty}2\\oint_{S_R}\\delta P^{\\nu}{}_j X_2^j,\\qquad\\delta P=\\mathcal L_{X_1}P .$$\nThe field $X_1$ is tangent to $S_R$ and commutes with $\\partial_\\rho$. So the integral of the Lie derivative of the density $P^\\nu{}_jX_2^j$ along $X_1$ over $S_R$ is zero, and the limit is that of $\\mp2\\oint P^\\nu{}_j[X_1,X_2]^j=\\mp2\\oint P^\\nu{}_jX_3^j=")
r(r"The latter is possible since $g_5(\partial_T,\partial_T)\ne0$.",r"This is possible since the Gram matrix of $\partial_T,X_3$ has determinant $-\mathcal N^2a^2\ne0$.")
r(r"and $2K_{34}a\xi_3'$. Now $a\xi_3'=h_{34}-2\mathcal N\tau K_{34}$ and",r"and $2K_{34}a(\xi_3+\tau\omega)'$. Now $a(\xi_3+\tau\omega)'=h_{34}-2\mathcal N\tau K_{34}$ and")
r(r"Put $s_I=\omega_I+w_I+v_I$. Then $\Omega(v,\mathcal L_Ts_I)=0$ for all $v\in\mathbf X_0$. The vector $\mathcal L_Ts_I$ has zero flux, because the evolution changes $\delta F$ by an exact form. So by Proposition 8 it is pure gauge, and $s_I$ is stationary modulo gauge.",
 r"Put $s_I=\omega_I+w_I+v_I$. The functional $v\mapsto2\mathcal E(s_I,v)=\Omega(v,\mathcal L_Ts_I)$ is bounded on $\mathbf X$ and vanishes on $\mathbf X_0=\ker\mathfrak c$. By the closed range theorem, as in Proposition 8, it is $v\mapsto\Omega(v,\gamma(\zeta_I))$ with some $\zeta_I\in\mathbf Z$. So $\mathcal L_Ts_I=\gamma(\zeta_I)$ in the sense of distributions, and $s_I$ is stationary modulo gauge.")
r(r"in coordinates with fixed asymptotics, see (62) of arXiv:2111.06831) is in $\hat{\mathbf X}$ and stationary,",
 r"in coordinates with fixed asymptotics) is in $\hat{\mathbf X}$. Indeed, along the family $(db/d\rho)^2=b^2+\frac14+O(b^{-2})$. So, with $\rho$ normalized at infinity, $b$ as a function of $\rho$ varies by a relative amount $O(\mathcal N^{-4})$, and so does $a$ because $4a^2=4b^2-U^2$. The variations of $X^I$ are $O(\mathcal N^{-2})$, those of the potential $\frac12UX^I\sigma_3$, of $E^I$ and of $F^I$ are $O(\mathcal N^{-3})$, and that of $K$ is $O(\mathcal N^{-4})$. The variation is stationary,")
r("By (2.2), Lemma 3(b) and $\\mathcal E(s_I,\\cdot)=0$,","The flux of $\\dot u\\in\\mathbf X$ is zero, which is why $c$ is constant. The proof of Lemma 3(b) applies to $u(T)$ without change. With $\\mathcal E(s_I,\\cdot)=0$ on $\\mathbf X_0$ it gives")
r(r"whose geometries have asymptotically flat or Kaluza-Klein ends and no globally timelike Killing field of this kind.",r"whose geometries have asymptotically flat or Kaluza-Klein ends.")
open(p,'w').write(s)
v=open('verify.py').read(); assert v.count('formula of Lemma 5')==1
v=v.replace('formula of Lemma 5','formula (4.1) of proof.md')
open('verify.py','w').write(v)
E
python3 -I ../work/ed.py && grep -n ';' proof.md | head; (python3 -I verify.py > check_output.txt 2>&1; echo exit $?) ; tail -2 check_output.txt; grep -c BAD check_output.txt
python3 - <<'E' 2>/dev/null
import sympy,numpy,scipy,sys;print(sys.version.split()[0],numpy.__version__,sympy.__version__,scipy.__version__)
E
head -5 log.md; tail -4 log.md; tail -5 sources.md; grep -n "open\|question" ../input/problem.json | cut -c1-900 | head
````

### TOOL CALL Bash  2027-01-02T01:32:56

````
command:
cd /WORK; T=/TOOLS; python3 -I $T/list_issues.py PC-7537 | tail -4; python3 -I $T/read_paper.py 1810.03026 --grep "timelike" | cut -c1-260 | head -14; python3 -I $T/read_paper.py 2111.06831 --grep "symmetric space" | cut -c1-300 | head -6; python3 -I $T/read_paper.py 2111.06831 --grep "instab" | cut -c1-300 | head
````

### TOOL CALL WebSearch  2027-01-02T01:32:57

````
query:
linear stability supersymmetric AdS5 soliton evanescent ergosurface multi-charge positive energy Witten-Nester second variation canonical energy boundedness

mode:
standard
````

### TOOL CALL WebSearch  2027-01-02T01:32:58

````
query:
Durgut thesis Memorial University solitons supergravity stability evanescent ergosurface anti-de Sitter gravitational perturbations github.io Zenodo

mode:
standard
````

### TOOL RESULT  2027-01-02T01:33:54

````
exit 0
CLAIM 5: PASS  consistency tests of the energy formula behind the theorem (the uniform bound itself is proved in proof.md)  [59s]
ALL CLAIMS PASS
0
3.12.9 2.3.4 1.14.0 1.16.3
# Log
- 2027-01-01 11:59 UTC. Read the problem entry. No earlier issue names the problem.
- 2027-01-01 12:02 UTC. First radial positivity test failed its own background check because boundary terms were missing. Discarded.
- 2027-01-01 12:03 UTC. Corrected radial test. No negative direction for four charge sets.
- 2027-01-01 12:05 UTC. Pointwise spinor identity with vector multiplets holds to 2.7e-15 at random constrained data.
- 2027-01-01 12:03 UTC. Corrected radial test. No negative direction for four charge sets.
- 2027-01-01 12:05 UTC. Pointwise spinor identity with vector multiplets holds to 2.7e-15 at random constrained data.
- 2027-01-01 12:06 UTC. Wrote the plan.
- 2027-01-02 00:49 UTC. Prior-work search finished. No public result on the coupled perturbations found. Two warnings noted: the spin^c question in Witten's method is called open in arXiv:2508.19108, and arXiv:0909.3289 has AdS solitons that violate the BPS bound. One thesis (Durgut) could not be opened.
- arXiv:0909.3289, https://arxiv.org/abs/0909.3289. Abstract and parts of sections 5.4, 7.2 and 9. Smooth AdS solitons that violate the usual BPS bound.
- arXiv:2508.19108, https://arxiv.org/abs/2508.19108. Also the remarks after Corollary 5.2.1. The use of spin^c structures in Witten's method is called open.
- arXiv:1201.0463, https://arxiv.org/abs/1201.0463. Abstract and headings. Canonical energy method.
- arXiv:1407.3355, https://arxiv.org/abs/1407.3355. Abstract. Witten-Nester positivity in extended supergravities.
- arXiv:2212.12685, https://arxiv.org/abs/2212.12685. Abstract and headings. Scalar normal modes on another AdS soliton.
6: "statement": "Linearize the bosonic equations of five-dimensional gauged supergravity with Abelian vector multiplets about a smooth, horizonless, supersymmetric multicharge solution of Durgut and Kunduri. The geometry has global anti-de Sitter asymptotics with spatial boundary S³, and the supersymmetric Killing field is null on a timelike hypersurface that traps light rays. Allow smooth finite-energy perturbations of the metric, gauge fields and scalars obeying the linearized constraints, regularity at the soliton's interior, and reflecting conditions at infinity with boundary sources fixed. After quotienting pure gauge perturbations and stationary variations of the solution parameters, determine whether the linear evolution has a uniform bound in a regular, nondegenerate energy norm or can amplify physical perturbations by arbitrarily large factors. Stable trapping motivates this qu
21: "status": "open",
25: "tier": "open_problem",
````

### TOOL RESULT  2027-01-02T01:33:55

````
0 issue(s) name PC-7537
    7: Some exotic compact objects possess evanescent ergosurfaces: timelike submanifolds on which a Killing vector field, which is timelike everywhere else, becomes null. We show that any manifold possessing an evanescent ergosurface but no event horizon exhi
   23: Some exotic compact objects, including supersymmetric microstate geometries and certain boson stars, possess evanescent ergosurfaces : timelike submanifolds on which a Killing vector field, which is timelike everywhere else, becomes null. We show that a
   34: In this context, the evanescent ergoregion has been called a “light point”. This terminology comes about because the null geodesic has constant spatial coordinates in any coordinate system in which the spatial coordinates are Lie transported with re
   37: For asymptotically Kaluza-Klein manifolds, a different (but functionally similar) definition can be given. . Thus, these submanifolds are similar to the boundary of an ergoregion, however, unlike an ergoregion, there is no “interior” where the asymp
   59: i.e. a family of observers moving along integral curves of some vector field $N$, where the Lie derivative of $N$ along the asymptotically timelike Killing vector field vanishes. Note that this does not mean that each member of the family moves parallel
   68: Note that the “energy” measured by the family of observers referred to above is not the energy measured with respect to the asymptotically timelike Killing vector field, which (since it is a Killing field) is conserved. In fact, the family of observ
   72: Of the two possible instability scenarios outlined above, we can guarantee that we have an instability of type (A) if there exists another Killing vector field (in addition to the asymptotically timelike one) such that the span of these two Killing vect
  101: First, we need to invoke two notions of the energy of a solution to the wave equation: the non-degenerate energy , which we call $\mathcal{E}^{(N)}$, which is the energy measured by a family of timelike-moving observers, and the conserved energy associa
  137: One might wonder whether the ideas in this paper can be applied to extremal black holes. After all, the event horizon of an extremal black hole bears many similarities with an evanescent ergosurface. However, there are several technical reasons why our 
  145: In this section, we will often refer to “the asymptotically timelike Killing vector field $T$”. In all these cases, when considering the asymptotically Kaluza-Klein case, the vector field $T$ should be replaced by the vector field $V$.
  163: Given some subset $U_{t}\subset\Sigma_{t}\subset\mathcal{M}$ of a hypersurface $\Sigma_{t}$, we define the corresponding set $U$ as the set of $T$-translations of $U_{t}$, where $T$ is the asymptotically timelike Killing vector field. In other words, we
  188: The notation $\partial\phi$, for some scalar field $\phi$, will be used to denote (schematically) the collection of first derivatives of $\phi$. To be more precise: assuming that the asymptotically timelike Killing field $T$ is transverse to the spaceli
  196: Given a vector field $X$, we will say that $X$ is uniformly timelike if there are positive constants $c$ and $C$ such that
  299: The asymptotically timelike Killing vector field, $T$, is given in the coordinates above by $\partial_{t}$. Note that the above definition ensures that this vector field is invariant under the action of $\mathcal{G}$ in the asymptotic region; we require
   73: The $C_{IJK}$ are assumed to satisfy the following symmetric space condition
  109: The special $U(1)^{3}$ supergravity case corresponds to $N=3$, $C_{IJK}=1$ if $(IJK)$ is a permutation of $(123)$ and $C_{IJK}=0$ otherwise and $\bar{X}^{I}=1$, or equivalently $\bar{X}_{I}=1/3$. The symmetric space condition ( 5 ) holds automatically.
  189: For convenience, we also record here an alternate form of the symmetric space condition ( 5 ) as follows
  892: “Slowly Decaying Wav
[... 1594 more characters cut ...]
````

### TOOL RESULT  2027-01-02T01:34:01

````
Web search results for query: "Durgut thesis Memorial University solitons supergravity stability evanescent ergosurface anti-de Sitter gravitational perturbations github.io Zenodo"

Links: [{"title":"mun.ca","url":"https://research.library.mun.ca/16110/1/converted.pdf"},{"title":"mun.ca","url":"https://research.library.mun.ca/16110"},{"title":"experts.mcmaster.ca","url":"https://experts.mcmaster.ca/scholarly-works/2378546"},{"title":"indico.cern.ch","url":"https://indico.cern.ch/event/1072579/contributions/4802567/contribution.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2111.06831"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2111.06831v1"},{"title":"Jun 15 – 17, 2023","url":"https://indico.cern.ch/event/1256365/contributions/5421524"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/JHEP04(2016)130"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2111.06831"},{"title":"Evanescent ergosurfaces and ambipolar hyperk\\\"ahler metrics","url":"https://arxiv.org/pdf/1601.01898"}]

I found the thesis and related papers, but no GitHub Pages or Zenodo pages came up.

**The thesis:** Turkuler Durgut's PhD thesis, *Gravitational Solitons in Anti-de Sitter Spacetimes*, is held by Memorial University of Newfoundland (Durgut, Turkuler (2023) Gravitational solitons in anti-de sitter spacetimes. Doctoral (PhD) thesis, Memorial University of Newfoundland.). Its supervisor is Hari K. Kunduri (This is Ph.D. thesis is supervised by Dr. Hari K. Kunduri.). Its abstract says the supersymmetric AdS5 solitons it constructs contain evanescent ergosurfaces and that they should be nonlinearly unstable (In Chapter 2, we construct supersymmetric, asymptotically AdS5 gravitational soliton solutions of five-dimensional gauged supergravity. We show that the solitons contain evanescent ergosurfaces and give an argument that these solitons should be nonlinearly unstable.). The thesis also covers the Eguchi-Hanson-AdS soliton, including its stability and thermodynamics (In Chapter 3, we revisit a well-known example of a gravitational soliton in AdS, the Eguchi-Hanson-AdS5 solution, and investigate a number of its geometric and thermodynamic properties.).

**The related paper:** The Chapter 2 material appears as Durgut and Kunduri, "Supersymmetric multi-charge solitons in AdS5" (arXiv:2111.06831; published in Physical Review D, vol. 105). It generalizes solitons of U(1)^3 gauged supergravity (These generalize the supersymmetric solitons of U(1)3 gauged supergravity previously constructed by Chong, Cvetic, Lu, and Pope.).

**Background on the instability:** An evanescent ergosurface is a timelike hypersurface where the canonical Killing vector becomes null. Niehoff and Reall introduced the concept in the context of 5d supergravity (An evanescent ergosurface is a timelike hypersurface such that this canonical Killing vector field is timelike outside the hypersurface but null on the hypersurface.). The thesis's instability argument rests on stable trapping of null geodesics near that surface.

**Not found:** I did not find a GitHub.io page or a Zenodo record for the thesis or its associated code or data. The Memorial University repository entry (research.library.mun.ca/16110) is the most direct source for the full text.


````

### TOOL RESULT  2027-01-02T01:34:01

````
Web search results for query: "linear stability supersymmetric AdS5 soliton evanescent ergosurface multi-charge positive energy Witten-Nester second variation canonical energy boundedness"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2111.06831"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2111.06831v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2111.06831"},{"title":"experts.mcmaster.ca","url":"https://experts.mcmaster.ca/scholarly-works/2378546"},{"title":"Supersymmetric multi-charge solitons in AdS$_5$","url":"https://arxiv.org/pdf/2111.06831"},{"title":"experts.mcmaster.ca","url":"https://experts.mcmaster.ca/scholarly-works/3236611"},{"title":"# Supersymmetric asymptotically locally  $AdS_5$ gravitational solitons","url":"https://web3.arxiv.org/pdf/2307.02466"},{"title":"mun.ca","url":"https://research.library.mun.ca/16110/1/converted.pdf"},{"title":"Supersymmetric asymptotically locally AdS5 gravitational solitons","url":"https://ar5iv.labs.arxiv.org/html/2307.02466"},{"title":"Evanescent ergosurface instability","url":"https://arxiv.org/pdf/1810.03026"}]

The search turned up the Durgut–Kunduri papers on supersymmetric multi-charge AdS5 solitons and the evanescent ergosurface literature, but nothing on the Witten-Nester, second-variation, or canonical-energy boundedness side of your query.

- **Main paper:** Durgut and Kunduri's "Supersymmetric multi-charge solitons in AdS5" (arXiv:2111.06831, published in Phys. Rev. D 105(6)) constructs these solitons as generalizations of the Chong–Cvetič–Lü–Pope BPS solitons. They generalize the supersymmetric solitons of U(1)^3 gauged supergravity previously constructed by Chong, Cvetic, Lu, and Pope. The authors show that the solitons contain evanescent ergosurfaces and give an argument that these solitons should be nonlinearly unstable.
- **Why the ergosurface matters:** Per the paper's introduction, the evanescent ergosurface is an instability of stationary solutions associated with the stable trapping of null geodesics near a timelike hypersurface. The paper also notes that in asymptotically AdS5 spacetimes, there is more than one such choice of a stationary Killing field, and for a particular choice, this ergosurface is revealed.
- **Positive energy:** The earlier BPS soliton summary is that there is an asymptotically globally AdS5 soliton with positive energy and non-zero angular momenta and electric charge and no free continuous parameters.
- **Related work:** Durgut and Kunduri's follow-up on asymptotically locally AdS5 solitons (arXiv:2307.02466) notes that this second class of solutions must possess an evanescent ergosurface, which suggests non-linear instability from stable null-geodesic trapping.
- **General theory:** Keir's "Evanescent ergosurface instability" (arXiv:1810.03026) shows that any manifold possessing an evanescent ergosurface but no event horizon exhibits a linear instability of a peculiar kind. This is the general linear-instability result your query is probably looking for.

Gaps: I found no source on linear stability of these AdS5 solitons via Witten-Nester or canonical-energy methods, and none on second-variation boundedness. The Durgut–Kunduri papers argue for nonlinear instability rather than proving linear stability. A targeted search on canonical energy or Witten-Nester for AdS solitons would be the next step.


````

### TOOL CALL Bash  2027-01-02T01:34:07

````
command:
cd /WORK; T=/TOOLS; python3 -I $T/read_paper.py 1810.03026 --lines 60-73 | cut -c1-1500; mkdir -p dl/thesis; curl -sL -m 50 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/thesis/t.pdf https://research.library.mun.ca/16110/1/converted.pdf; ls -la dl/thesis; file dl/thesis/t.pdf; cd dl/thesis && pdftotext t.pdf t.txt && wc t.txt && grep -n -i "linear perturb\|linearized\|linearised\|unstable\|Witten" t.txt | head -40
````

### TOOL RESULT  2027-01-02T01:34:09

````
Exit code 127
   60: 
   61: (B)
   62: 
   63: The spacetime exhibits an Aretakis-type instability (see [ 22 ] , [ 23 ] ), where there are waves arising from smooth, compactly supported initial data, whose local energy 5 5
   64: 5
   65: 
   66: That is, the energy measured by a subset of the family of observers mentioned above, which is such that the worldlines of these observers intersect a spacelike hypersurface in a compact set. fails to decay in a neighbourhood of the ergosurface, although it decays everywhere else. In fact, a non-zero amount of energy is concentrated in a smaller and smaller region, leading to pointwise blow-up.
   67: 
   68: Note that the “energy” measured by the family of observers referred to above is not the energy measured with respect to the asymptotically timelike Killing vector field, which (since it is a Killing field) is conserved. In fact, the family of observers referred to above cannot move parallel to the asymptotically timelike Killing vector field, since this is vector field is null (rather than timelike) on the evanescent ergosurface.
   69: 
   70: Note also that, although we cannot rule it out in general, we do not know of a particular case where behaviour of type (B) is exhibited. This is in contrast to the behaviour of type (A) , which (as we will show) is exhibited by the supersymmetric microstate geometries studied in [ 11 , 12 , 13 , 14 , 15 , 16 , 17 , 18 , 9 , 10 ] .
   71: 
   72: Of the two possible instability scenarios outlined above, we can guarantee that we have an instability of type (A) if there exists another Killing vector field (in addition to the asymptotically timelike one) such that the span of these two Killing vector fields is timelike in a neighbourhood of the evanescent ergosurface 6 6
   73: 6
total 24
drwxrwxr-x 2 user user 4096 Jan  2 01:34 .
drwxrwxr-x 8 user user 4096 Jan  2 00:48 ..
-rw-rw-r-- 1 user user 6200 Jan  2 00:44 durgut.pdf
-rw-rw-r-- 1 user user 6200 Jan  2 01:34 t.pdf
dl/thesis/t.pdf: HTML document, Unicode text, UTF-8 text, with very long lines (1213)
/bin/bash: line 1: pdftotext: command not found
````

## ASSISTANT  2027-01-02T01:34:19

Nothing public on this problem has appeared since the last check, and all five checker claims pass after a second review of the proof. I now write the remaining deliverables.

### TOOL CALL Bash  2027-01-02T01:34:51

````
command:
cd /WORK; rm dl/thesis/t.pdf; cat > work/ed2.py <<'E'
import json
p='out/proof.md';s=open(p).read()
i=s.index('1. *Why trapping does not matter here.*'); j=s.index('2. *Where supersymmetry is used.*')
s=s[:i]+r"""1. *Why trapping does not matter here.* The supersymmetric energy $\mathcal E_c$ is degenerate for waves concentrated where $V_c$ is null, which is the surface $y=\cos\theta$ for $V=\partial_t$. This is the reason for the expectation of instability in arXiv:2111.06831. In arXiv:1810.03026 amplification by arbitrary factors is proved for geometries with asymptotically flat or Kaluza-Klein ends. There the Killing field that is timelike near infinity is null on the ergosurface. With an AdS$_5$ end there are several Killing fields that are timelike near infinity, and one of them, $\partial_T$, is timelike everywhere. So that theorem does not apply. The average of $\mathcal E_c$ and $\mathcal E_{c^\perp}$ has no degeneration. Stable trapping is still present, and boundedness is compatible with very slow decay or no decay. By the existence statement the evolution on $\mathbf H_1$ is a group of isometries, so its energy does not decay at all.
"""+s[j:]
open(p,'w').write(s)

title="No amplification: coupled linear perturbations of all Durgut-Kunduri AdS5 solitons stay uniformly bounded"
assert len(title)<=110,len(title)
readme=r"""# Uniform bound for the coupled linear perturbations of the Durgut-Kunduri solitons

**Answer.** The linear evolution has a uniform bound in a regular, nondegenerate energy norm. Amplification by arbitrarily large factors does not occur.

**Theorem.** Take any smooth supersymmetric multicharge soliton of arXiv:2111.06831 (any number $N$ of vectors, any $C_{IJK}$ with the symmetric space condition and positive kinetic matrix $Q_{IJ}$, any charges $q_I>0$ with $\alpha_0=\alpha_1$). Consider all finite-energy perturbations of metric, gauge fields and scalars that satisfy the linearized constraints, are regular at the bolt and have fixed boundary sources. Modulo pure gauge,
$$\|[u(T)]\|\le C\,\|[u(0)]\|\quad\text{for all }T\in\mathbb R,$$
with $C$ depending only on the background. The norm is a weighted $H^1\times L^2$ norm that is nondegenerate everywhere, also on the evanescent ergosurface. The same bound holds after the further quotient by stationary variations of the parameters. No derivatives are lost and no symmetry is assumed.

**Idea.** The Killing field $\partial_T$ is timelike everywhere. It is the average of two Killing fields $V,V'$ built from Killing spinors. A Witten-Nester identity with vector multiplets, expanded to second order, shows that the energies of $V$ and $V'$ are nonnegative. So the energy of $\partial_T$ is nonnegative. It also controls the full norm up to a compact error. Its kernel is exactly two-dimensional (rotations of the soliton by broken $SU(2)_R$) and the symplectic form is nondegenerate on it. This excludes growing modes and linear growth.

## Claims

1. The off-shell Witten-Nester identity with vector multiplets holds for all $C_{IJK}$ of the theory. Exact check of all coefficients in `verify.py`. The reduction to finitely many coefficients is in `proof.md`, Lemma 10.
2. Every soliton of the family has a doublet of global Killing spinors, and $\partial_T$ is timelike: $\mathcal N^2-|\beta|^2=f_0^2+4b^2>0$. Exact check.
3. The conserved energy of $\partial_T$ is a coercive form plus a compact form on the constrained, gauge-fixed perturbations. Proved in `proof.md`, Proposition 9. The decay rates and constants used there are checked.
4. The energy is nonnegative, its kernel has dimension two, and $|\Omega(k_1,k_2)|=4\pi^2/\alpha_0\neq0$ on it (units $16\pi G=g=1$). Proved in `proof.md`, Propositions 12 and 14. The algebra is checked exactly.
5. The uniform bound of the theorem. Proved in `proof.md`, sections 7 and 8. `verify.py` tests the energy formula behind it in two sectors with code that does not use the proof (one exact, one numerical at nonlinear level).

A PASS line covers only what the program tests. The functional analysis (claims 3, 4, 5) rests on the written proof.

## Reproduce

`cd out && python3 -I verify.py` (about one minute, needs numpy and sympy). `python3 -I verify.py 1 3` runs single parts. The saved output is `check_output.txt`. Three negative controls are included: wrong Chern-Simons sign (twice) and reversed extrinsic curvature.

`src/radial_energy.py` is a separate numerical test of the energy in the $SU(2)\times U(1)$ invariant sector. Its output for four charge sets is in `runs/`. It found no negative direction. It is supporting evidence and not part of the proof.

## Closest earlier results

- arXiv:2111.06831 (Durgut, Kunduri) constructs the solitons and suggests, from stable trapping, that they are nonlinearly unstable and likely also linearly unstable. The theorem shows that the linear instability does not occur in the sense of the question.
- arXiv:1810.03026 (Keir) proves amplification for the wave equation on geometries with evanescent ergosurfaces and asymptotically flat or Kaluza-Klein ends. It does not cover AdS ends.
- arXiv:2508.19108 is the closest positivity result: BPS inequalities by Witten's method in minimal gauged supergravity with exact $F$. It leaves the use of spin$^c$ structures open. The solitons here need them.
- hep-th/0701115 argues for semi-classical stability of supersymmetric strings with a Witten-Nester argument. hep-th/0611111 and arXiv:1201.0463 contain related energy methods.

New here: the coupled statement itself, the identity for general $C_{IJK}$ in this form, the use on the spin$^c$ bundle at fixed flux, the coercivity, the exact kernel, the flux directions, and the uniform constant.

## What stays open

The nonlinear evolution, decay or its absence for particular data, and the numerical size of $C$.
"""
open('out/README.md','w').write(readme)
res={[setup field],"claim":"full solution","title":title,
"open_part":"The whole question: whether the coupled linear evolution about the smooth Durgut-Kunduri multicharge AdS5 solitons has a uniform bound in a nondegenerate energy norm after quotienting gauge and stationary parameter variations, or can amplify by arbitrarily large factors. The answer is the uniform bound.",
"builds_on":"None",
"result":r"For every smooth supersymmetric multicharge soliton of arXiv:2111.06831 (any number of vectors, any $C_{IJK}$ with the symmetric space condition and positive kinetic matrix, all charges $q_I>0$ with $\alpha_0=\alpha_1$) the coupled linear evolution of metric, gauge field and scalar perturbations with fixed boundary sources satisfies $\|[u(T)]\| \le C \|[u(0)]\|$ for all $T$. The norm is a weighted $H^1\times L^2$ norm modulo gauge that is nondegenerate everywhere, also on the evanescent ergosurface, and $C$ depends only on the background. So amplification by arbitrarily large factors does not occur, with or without the quotient by stationary parameter variations. The proof uses that $\partial_T$ is timelike everywhere and is the average of two Killing fields built from a doublet of Killing spinors. An off-shell Witten-Nester identity with vector multiplets, expanded to second order, makes the conserved energy of $\partial_T$ nonnegative at fixed flux. This energy is coercive up to a compact form. Its kernel is exactly two-dimensional, spanned by broken $SU(2)_R$ rotations of the soliton, and the symplectic form on it is $\pm 4\pi^2/\alpha_0$ (units $16\pi G=g=1$), which excludes linear growth. The flux-changing directions are represented by stationary solutions.",
"checker_note":"verify.py checks the spinor identity, the Killing spinors, the decay rates and the zero-mode algebra in exact arithmetic, with negative controls, and tests the energy formula in two symmetric sectors with separate code. The functional analysis (coercivity, positivity by density, kernel reduction, uniform bound) is a written proof in proof.md.",
"sources":[
"Durgut, Kunduri, arXiv:2111.06831, https://arxiv.org/abs/2111.06831, theory, solitons, regularity, charges (75), the expectation of instability in section 3",
"Keir, arXiv:1810.03026, https://arxiv.org/abs/1810.03026, amplification theorem and its asymptotic assumptions",
"arXiv:2508.19108, https://arxiv.org/abs/2508.19108, Theorems 5.3 and 5.4 and the remarks after Corollary 5.2.1, closest positivity result and the spin^c question",
"Durgut, Kunduri, arXiv:2307.02466, https://arxiv.org/abs/2307.02466, section 3, names linearized gravitational perturbations as a challenging related problem",
"hep-th/0701115, The Stability of D-term Cosmic Strings, https://arxiv.org/abs/hep-th/0701115, semi-classical stability by a Witten-Nester argument",
"hep-th/0611111, https://arxiv.org/abs/hep-th/0611111, searched for the related energy argument",
"arXiv:1201.0463, https://arxiv.org/abs/1201.0463, abstract and headings, canonical energy method",
"arXiv:0909.3289, https://arxiv.org/abs/0909.3289, AdS solitons that violate the usual BPS bound",
"arXiv:1607.06828, https://arxiv.org/abs/1607.06828, scalar waves on supersymmetric microstate geometries",
"arXiv:2007.04283, https://arxiv.org/abs/2007.04283, scalar analogue, prior-work comparison"],
"software":"Python 3.12.9, numpy 2.3.4, sympy 1.14.0, scipy 1.16.3 (supporting script only)",
"notes":[
"Method: second-order Witten-Nester identity for two opposite Killing spinors, coercivity from a globally timelike Killing field, exact kernel by spinor bilinears, symplectic complement.",
"Hypotheses: smooth soliton (alpha_0=alpha_1, q_I>0), positive kinetic matrix Q_IJ, fixed boundary sources, gauge parameters that vanish at infinity, finite-energy data that satisfy the linearized constraints.",
"Perturbations that change the magnetic fluxes through the bolt are included. They are combinations of stationary solutions plus zero-flux data.",
"Claims 3, 4 and 5 rest on the written proof for the functional analysis. The program checks their algebraic inputs.",
"Closest earlier result: arXiv:2508.19108 (BPS inequalities in minimal gauged supergravity with exact F). New beyond it: vector multiplets with general C_IJK, the spin^c bundle at fixed flux, second-order positivity, coercivity, kernel and a uniform bound for the coupled evolution.",
"arXiv:2111.06831 suggests a likely linear instability and arXiv:1810.03026 proves amplification for asymptotically flat or Kaluza-Klein ends. The theorem here shows that the AdS5 solitons behave differently.",
"Open: nonlinear evolution, decay, numerical size of C."],
[setup field]}
json.dump(res,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I work/ed2.py
grep -n "1607.06828\|2007.04283\|0611111\|1609.01733\|2508.19108" out/sources.md | cut -c1-260
T=/TOOLS; for i in 2508.19108 1607.06828 2007.04283 hep-th/0611111 hep-th/0701115; do python3 -I $T/read_paper.py $i | head -6 | cut -c1-420; echo ---; done; python3 -I $T/list_citing.py 2508.19108 --grep spin,stab,soliton | tail -5 | cut -c1-250; python3 -I $T/list_citing.py 2111.06831 --grep stab,perturb | tail -5 | cut -c1-250; date -u
````

### TOOL RESULT  2027-01-02T01:35:11

````
4:- arXiv:2508.19108, https://arxiv.org/abs/2508.19108. Abstract and parts of section 5. BPS inequalities in minimal gauged supergravity with exact Maxwell field.
6:- arXiv:1607.06828, https://arxiv.org/abs/1607.06828. Section 2.5. Energy from a causal Killing field degenerates on the evanescent ergosurface, while a timelike one gives a norm for scalar waves.
7:- arXiv:1609.01733, https://arxiv.org/abs/1609.01733. Section 1.3. Scalar waves on asymptotically flat microstate geometries are bounded with a loss of derivatives.
8:- arXiv:2007.04283, https://arxiv.org/abs/2007.04283. Abstract, introduction and start of section 3. Scalar boundedness together with slow decay on a soliton.
9:- arXiv:hep-th/0611111, https://arxiv.org/abs/hep-th/0611111. Section 4. Witten-Nester positivity used as a stability argument for a supersymmetric background.
11:- arXiv:2508.19108, https://arxiv.org/abs/2508.19108. Also the remarks after Corollary 5.2.1. The use of spin^c structures in Witten's method is called open.
cache file: /PAPERS/2508.19108.txt (2701 lines)
# On energy bounds in asymptotically locally AdS spacetimes

arXiv:2508.19108 (fetched 2027-01-01)

## Abstract
---
cache file: /PAPERS/1607.06828.txt (1640 lines)
# Instability of supersymmetric microstate geometries

arXiv:1607.06828 (fetched 2027-01-02)

## Abstract
---
cache file: /PAPERS/2007.04283.txt (2799 lines)
# Slow decay of waves in gravitational solitons

arXiv:2007.04283 (fetched 2027-01-02)

## Abstract
---
cache file: /PAPERS/hep_th_0611111.txt (1007 lines)
# The energy and stability of D-term strings

arXiv:hep-th/0611111 (fetched 2027-01-02)

## Abstract
---
cache file: /PAPERS/hep_th_0701115.txt (279 lines)
# The Stability of D-term Cosmic Strings

arXiv:hep-th/0701115 (fetched 2027-01-02)

## Abstract
---
== public issues that name 2508.19108: 2
  #12901 2026-12-29  [PC-4671] Solution: Non-existence results for AdS5 supersymmetric black lenses/multi-black holes in toric symplectic-potential PDE  type:solution,no-checker,accepted
  #8890 2026-12-26  [PC-4671] Solution: No supersymmetric AdS5 black lens on the three-rod L(q,1) diagram of Lucietti–Ntokos–Ovchinnikov, every q≥2 an  type:solution,no-checker,accepted
== papers that cite 2508.19108: 2, 1 with spin/stab/soliton
  2025-04-16  Spinorial quasilocal mass for spacetimes with negative cosmological constant  2504.11971
== public issues that name 2111.06831: 3
  #13592 2026-12-29  [Challenge] PC-7538: settled[0] quotes arXiv:1812.04268 Theorem 1 while stripping 3+1D, spherical symmetry, Einstein–massless Vlas  type:challenge,challenge-upheld
  #13181 2026-12-29  [PC-5379] Solution: Orthotoric ends with two smooth axes and inhomogeneous lens-space counterexamples  type:solution,no-checker,accepted
  #6333 2026-12-24  [PC-5378] Solution: Smoothness, resonance, and separable-base no-go theorems for STU AdS5 supersymmetric black rings  type:solution,no-checker,needs-credit-info,accepted
== papers that cite 2111.06831: 2, 0 with stab/perturb
Sat Jan  2 01:35:11 UTC 2027
````

### TOOL CALL Bash  2027-01-02T01:35:32

````
command:
cd /WORK; cat >> out/sources.md <<'E'
- arXiv:hep-th/0701115, https://arxiv.org/abs/hep-th/0701115. Abstract and the section on the positive energy theorem and semi-classical stability. The same idea (Witten-Nester for perturbations of a supersymmetric background) for D-term strings.
- arXiv:2111.06831, https://arxiv.org/abs/2111.06831. Read again: section 2.1 (action and identities), the local solution, the smoothness condition, the charges (75) and the discussion of instability in section 3.
- arXiv:1810.03026, https://arxiv.org/abs/1810.03026. Read again: introduction and the asymptotic assumptions.
- arXiv:math/0105046, https://arxiv.org/abs/math/0105046. Theorem C (Fredholm theory on asymptotically hyperbolic manifolds). Not needed in the final proof, which contains its own weighted estimates.
- Durgut, doctoral thesis, Memorial University 2023, https://research.library.mun.ca/16110. The full text could not be downloaded. Only the abstract shown by a web search was seen. It describes the content of arXiv:2111.06831 and work on the Eguchi-Hanson-AdS5 soliton.
E
U=$(date -u +"%Y-%m-%d %H:%M"); cat >> out/log.md <<E
- 2027-01-02 01:20 UTC (approximate). Derived the off-shell spinor identity, the Killing spinor doublet, the energy of the average Killing field and the structure of the kernel. Wrote verify.py. The first run failed in three parts: an adjoint relation that needs trace-free extrinsic curvature, a wrong prefactor of a determinant and a wrong expected limit. All were corrected after a new derivation.
- 2027-01-02 01:20 UTC (approximate). Dead end: using one supersymmetric energy alone. It degenerates on the evanescent ergosurface. The average of two opposite ones does not.
- 2027-01-02 01:28 UTC. Wrote proof.md.
- 2027-01-02 01:34 UTC. Second reading of the proof. Corrected the stationarity argument for the flux directions, the gauge step in the weight-zero part of the kernel and the boundary terms in the symplectic pairing. Added the falloff of parameter variations. verify.py run again, all five claims pass.
- 2027-01-02 01:34 UTC. Repeated the search for earlier results (public issue search, citing papers, two web searches). Nothing on the coupled perturbations found. The thesis of Durgut could not be downloaded.
- $U UTC. Wrote README.md and summary.json. Final check of the folder.
E
cat >> notes.md <<'E'

## Self-attack checklist (01:36 UTC)
- Direction of bounds: no stored decimals enter the proof. Exact sympy/dyadic arithmetic in parts 1-4. 0.88 in part 5 is a tested threshold, numerical only, not used.
- Printed numbers: only exact ones (4pi^2/alpha0, 1/(4 alpha0)). Independent check with (75) of 2111.06831.
- PASS meaning: claims 3,4,5 lines say that the estimate/reduction is proved in proof.md. README says it too.
- Lemmas at ends: bolt (p=v=0, minors 8p,8v vanish there but 8s,8u do not, limits taken along sequences), infinity (Hardy constants: functions 1/4<v, vectors 3-1/2, spinors k>=1, TT 4*1/4>1/2, scalars at BF bound with log weight), lambda const not in L2_{-1}, flux sector handled apart.
- Model: constraints, fixed sources, all fields, gauge + stationary quotient as in the question. Norm nondegenerate.
- Claim type: full solution. Hypothesis Q_IJ>0 stated.
- Closest earlier: 2508.19108, 2111.06831, 1810.03026, hep-th/0701115 named in README and summary.json.
- Extra numeric checks (work/chk.py): 4ps=a(w+2), 4uv=a(2-w), pv+su=b, 2av+Uu=2sb, w a^2=-f0U/2, (b')^2=b^2+1/4+O(b^-2).
E
cd out; grep -n ';' README.md proof.md log.md sources.md summary.json | head; grep -n -i "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes\.md\|list_issues\.py\|list_citing\.py\|[setup file]\|notes_review\.md\|user\|grade" -r . | head; grep -n '\\\\,\|\\\\\\\\' summary.json | head -3; python3 -c "import json;d=json.load(open('summary.json'));print(len(d['title']),d['setup field'])"; ls -R . | head -30; (time python3 -I verify.py > /tmp/pc7537_chk.txt) 2>&1 | grep real; diff <(sed 's/\[.*s\]//' /tmp/pc7537_chk.txt) <(sed 's/\[.*s\]//' check_output.txt) && echo same; python3 -I /TOOLS/list_issues.py PC-7537 | tail -1
````

### TOOL RESULT  2027-01-02T01:36:32

````
105 [setup value]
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
radial_1.3_9.log
radial_10_1.2.log
radial_2_5.log
radial_3_3.log

./src:
radial_energy.py
real	0m59.348s
same
0 issue(s) name PC-7537
````

## ASSISTANT  2027-01-02T01:36:38

Done.

## USER  2027-01-02T01:52:09

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-02T01:52:12

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2027-01-02T01:52:13

````
Sat Jan  2 01:52:13 UTC 2027
.:
total 192
drwxrwxr-x    8 user user  4096 Jan  2 01:52 .
drwxrwxr-x 2199 user user 73728 Jan  2 01:51 ..
-rw-rw-r--    1 user user  7553 Jan  1 12:06 notes_statement.md
-rw-rw-r--    1 user user  5518 Jan  2 00:42 code_search.md
drwxrwxr-x    8 user user  4096 Jan  2 00:48 dl
drwxrwxr-x    2 user user  4096 Jan  1 11:59 input
-rw-rw-r--    1 user user  6031 Jan  2 01:35 notes.md
drwxrwxr-x    4 user user  4096 Jan  2 01:34 out
-rw-rw-r--    1 user user  6716 Jan  1 12:06 notes_plan.md
-rw-rw-r--    1 user user  7048 Jan  2 00:49 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 12:05 probe
-rw-rw-r--    1 user user 10929 Jan  2 01:52 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  1 12:04 runs
-rw-rw-r--    1 user user     0 Jan  2 01:52 setup_record.json.lock
drwxrwxr-x    3 user user  4096 Jan  2 01:34 work

out:
total 132
drwxrwxr-x 4 user user  4096 Jan  2 01:34 .
drwxrwxr-x 8 user user  4096 Jan  2 01:52 ..
-rw-rw-r-- 1 user user  4480 Jan  2 01:34 README.md
-rw-rw-r-- 1 user user  3262 Jan  2 01:33 check_output.txt
-rw-rw-r-- 1 user user  1992 Jan  2 01:35 log.md
-rw-rw-r-- 1 user user 58672 Jan  2 01:34 proof.md
-rw-rw-r-- 1 user user  4852 Jan  2 01:34 summary.json
drwxrwxr-x 2 user user  4096 Jan  2 01:21 runs
-rw-rw-r-- 1 user user  3031 Jan  2 01:35 sources.md
drwxrwxr-x 2 user user  4096 Jan  2 01:21 src
-rw-rw-r-- 1 user user 28666 Jan  2 01:32 verify.py
   56  1841 10929 notes_review.md
[setup line removed]
Closest earlier result: hep-th/0611111 section 4 (Witten-Nester positivity used as a stability argument for a supersymmetric background, no norm, no coercivity, no kernel) and arXiv:2508.19108 Theorems 5.3, 5.4 with the remark after Corollary 5.2.1 (BPS inequalities in minimal gauged supergravity, exact F only, spin^c case called open). arXiv:2111.06831 section 3 expects the opposite answer ("likely also unstable at the linear level") and proves nothing on perturbations.
[setup line removed]

Review session 2027-01-02, 01:36 to about 01:55 UTC. Five of eight web searches used.

## Does it settle the whole question?

Question, part by part (input/problem.json):

1. "Linearize the bosonic equations of five-dimensional gauged supergravity with Abelian vector multiplets about a smooth, horizonless, supersymmetric multicharge solution of Durgut and Kunduri." Settled. The theorem covers every member of the family: any N, any C_IJK with the symmetric space condition (the setting of 2111.06831), all q_I > 0 with alpha_0 = alpha_1. Setting g = 1 is a scaling, not a restriction.
2. "smooth finite-energy perturbations of the metric, gauge fields and scalars obeying the linearized constraints, regularity at the soliton's interior, and reflecting conditions at infinity with boundary sources fixed". Settled. The space X-hat holds all such data, including the N flux directions (H^2 of the slice is one-dimensional). No symmetry is assumed. The scalars sit at the Breitenlohner-Freedman bound and the norm uses the twisted derivative, so the no-source falloff N^-2 is inside and the log branch is outside.
3. "After quotienting pure gauge perturbations and stationary variations of the solut
[... 9088 more characters cut ...]
````

## ASSISTANT  2027-01-02T01:53:36

The review finds no fatal error and lists nine fixable points. I am starting with the material they need.

### TOOL CALL Bash  2027-01-02T01:53:38

````
command:
cd /WORK; T=/TOOLS; echo "- 2027-01-02 $(date -u +%H:%M) UTC start of revision" > work/rev.txt
python3 -I $T/list_issues.py PC-7537 | tail -2; python3 -I $T/read_paper.py 2111.06831 --lines 60-135 | cut -c1-420 | grep -v ': $' | head -48; python3 -I $T/read_paper.py 2111.06831 --lines 452-462 | cut -c1-500 | grep -v ': $'; ls dl dl/thesis; python3 -I $T/read_paper.py hep-th/0002230 | head -40 | cut -c1-300; diff [setup file] <(git show HEAD:[setup file] 2>/dev/null) >/dev/null; tail -12 [setup file] | cut -c1-300
````

### TOOL CALL Bash  2027-01-02T01:53:39

````
command:
cd /WORK; sed -n 93,126p out/verify.py | cut -c1-230; sed -n 234,269p out/verify.py | cut -c1-260; sed -n 367,400p out/verify.py | cut -c1-200
````

### TOOL RESULT  2027-01-02T01:53:40

````
0 issue(s) name PC-7537
   61: The theory is governed by the action [ 12 ]
   63: $\displaystyle S=\frac{1}{16\pi G}\int\left(R\star_{5}1-Q_{IJ}F^{I}\wedge\star_{5}F^{J}-Q_{IJ}\text{d}X^{I}\wedge\star_{5}\text{d}X^{J}-\frac{1}{6}C_{IJK}F^{I}\wedge F^{J}\wedge A^{K}+2g^{2}V\star_{5}1\right)$
   65: (3)
   67: with $F^{I}:=\text{d}A^{I}$ where $A^{I}$ are local $U(1)$ gauge fields. The matrix $Q_{IJ}$ is given by
   69: $Q_{IJ}=\frac{9}{2}X_{I}X_{J}-\frac{1}{2}C_{IJK}X^{K}.$
   71: (4)
   73: The $C_{IJK}$ are assumed to satisfy the following symmetric space condition
   75: $C_{IJK}C_{J^{\prime}(LM}C_{PQ)K^{\prime}}\delta^{JJ^{\prime}}\delta^{KK^{\prime}}=\frac{4}{3}\delta_{I(L}C_{MPQ)}.$
   77: (5)
   79: This condition ensures that $Q_{IJ}$ has an inverse
   81: $Q^{IJ}=2X^{I}X^{J}-6C^{IJK}X_{K},$
   83: (6)
   85: with the identification $C^{IJK}:=C_{IJK}$. This also allows us to invert for $X^{I}$ in terms of the $X_{J}$:
   87: $X^{I}=\frac{9}{2}C^{IJK}X_{J}X_{K},$
   89: (7)
   91: which then implies
   93: $C^{IJK}X_{I}X_{J}X_{K}=\frac{2}{9}.$
   95: (8)
   97: Finally the potential
   99: $V=27C^{IJK}\bar{X}_{I}\bar{X}_{J}X_{K},$
  101: (9)
  103: where the $\bar{X}_{I}$ are a set of constants. As shown in [ 11 ] , the vacuum AdS 5 background with radius $\ell=1/g$ corresponds to $A^{I}\equiv 0$ and constant scalars $X^{I}=\bar{X}^{I}$, and
  105: $\bar{X}^{I}\equiv\frac{9}{2}C^{IJK}\bar{X}_{J}\bar{X}_{K}.$
  107: (10)
  109: The special $U(1)^{3}$ supergravity case corresponds to $N=3$, $C_{IJK}=1$ if $(IJK)$ is a permutation of $(123)$ and $C_{IJK}=0$ otherwise and $\bar{X}^{I}=1$, or equivalently $\bar{X}_{I}=1/3$. The symmetric space condition ( 5 ) holds automatically.
  111: Given a Killing spinor, one can show that there is a Killing vector field $V$, which is non-spacelike. So we assume we are in a region where $V^{2}=f^{2}<0$ so that $f>0$ for some function $f$ and the metric can be decomposed as
  113: $\text{d}s^{2}=-f^{2}(\text{d}t+\omega)^{2}+f^{-1}h_{ab}\text{d}x^{a}\text{d}x^{b},$
  115: (11)
  117: where $V=\partial/\partial t$. Supersymmetry implies that the 4d metric $h$ is Kähler with Kähler form $J$, and the orientation of the base space $B$ chosen so that $J$ is anti self dual $\star J=-J$. The 5-form $(\text{d}t+\omega)\wedge\text{d}\text{vol}(h)$ having a positive orientation in the full spacetime.
  119: The Maxwell field has to take the form
  121: $F^{I}=\text{d}\left[X^{I}f(\text{d}t+\omega)\right]+\Theta^{I}-9gf^{-1}C^{IJK}\bar{X}_{J}X_{K}J,$
  123: (12)
  125: and $\Theta^{I}$ are self-dual two-forms on $B$, and we must have
  127: $X_{I}\Theta^{I}=-\frac{2}{3}G^{+},$
  129: (13)
  131: and $G^{\pm}$ is the (anti-)self dual two-form with $\star G^{\pm}=\pm G^{\pm}$, defined as
  133: $G^{\pm}=\frac{1}{2}f(\text{d}\omega\pm\star\text{d}\omega).$
  135: (14)
  452: $\left(\frac{\partial}{\partial T}\right)^{2}=g_{TT}=-\frac{\alpha_{0}^{2}g^{6}r^{6}+\alpha_{0}g^{4}(\alpha_{0}+\alpha_{2})r^{4}+\alpha_{1}g^{2}r^{2}+1}{H^{2/3}}<0,$
  454: (63)
  456: and hence $\partial_{T}$ is strictly timelike everywhere. A similar computation shows that $(\text{d}T)^{2}=g^{TT}<0$ everywhere, and hence the function $T$ may be identified a time function on the spacetime, which is stably causal. Timelike surfaces of constant $r>0$ have topology $\mathbb{R}\times S^{3}$.
  458: The functions $W(r),H(r),B(r)>0$ from the requirement $\alpha_{i}>0$, $i=0,1,2$. From ( 37 ) it is sufficient to assume $\mathfrak{q}_{I}>0$ and $C_{IJK}\geq 0$ with at least one positive. Hence the metric is non-degenerate for all $r>0$. As $r\to 0$, $g_{\psi\psi}=O(r^{2})$ and the Killing vector field $\partial/\partial\psi$ degenerates. To ensure a smooth degeneration of the $S^{1}$ generated by this vector field, we must impose the regularity constraint
  460: $\alpha_{0}=\alpha_{1}.$
  462: (64)
dl:
eperon
gh
thesis
thesis2
thesis3
thesis4

dl/thesis:
durgut.pdf
cache file: /PAPERS/hep_th_0002230.txt (2177 lines)
# Holo
[... 2705 more characters cut ...]
````

### TOOL RESULT  2027-01-02T01:53:40

````
# ---------------------------------------------------------------- Clifford algebra, sympy version
I=sp.I; Q_=sp.Rational
toS=lambda M: sp.Matrix(4,4,lambda i,j: sp.nsimplify(complex(M[i,j])))
GS=[toS(m) for m in G]; G0=toS(g0); E4=sp.eye(4); ts=[-I*sp.Matrix(2,2,lambda i,j: sp.nsimplify(complex(m[i,j])))/2 for m in (sx,sy,sz)]
def FAs(i,e,b):
    r=4*e[i]*G0
    for a in range(4):
        if a!=i: r+=-2*e[a]*GS[i]*GS[a]*G0
        r+=-4*b[i,a]*GS[a]
        for c in range(4):
            if len({i,a,c})==3: r+=b[a,c]*GS[i]*GS[a]*GS[c]
    return r
def slashs(e,b):
    r=sp.zeros(4)
    for i in range(4):
        r+=-2*e[i]*GS[i]*G0
        for j in range(4):
            if i!=j: r+=b[i,j]*GS[i]*GS[j]
    return r
def spin(c):
    om=lambda i,j,k: (c[i][j][k]-c[j][k][i]+c[k][i][j])/2
    return [sum((-om(i,j,k)*GS[j]*GS[k]/4 for j in range(4) for k in range(4) if j!=k),sp.zeros(4)) for i in range(4)]
def brk(items):
    c=[[[sp.Integer(0)]*4 for _ in range(4)] for _ in range(4)]
    for i,j,k,v in items: c[i][j][k]+=v; c[j][i][k]-=v
    return c
def Ds(c,K,A,W,e,b):
    O=spin(c); return [O[i]+sum((K[i,k]*GS[k] for k in range(4)),sp.zeros(4))*G0/2-Q_(3,2)*I*A[i]*E4+W*GS[i]/2+I*FAs(i,e,b)/8 for i in range(4)]
act=lambda i,sc,eta: eta*ts[i].T/sc
def bgD(a,b,ap,bp,k,e,m,n,W,A):
    c=brk([(0,1,2,a/b**2),(1,2,0,1/a),(2,0,1,1/a),(3,0,0,-bp/b),(3,1,1,-bp/b),(3,2,2,-ap/a)])
    K=sp.zeros(4); K[2,3]=K[3,2]=k; B=sp.zeros(4); B[0,1]=m; B[1,0]=-m; B[3,2]=n; B[2,3]=-n
    return Ds(c,K,[0,0,A,0],W,[0,0,0,e],B)
p,s,u,v=sp.symbols('p s u v'); ETA=sp.Matrix([[p,-u],[-p,-u],[-I*s,I*v],[-I*s,-I*v]])
def part4():
    ok=True; t1,t2,R,bd=sp.symbols('t1 t2 R bd',positive=True)
    sa,ca,sb,cb=2*t1/(1+t1**2),(1-t1**2)/(1+t1**2),2*t2/(1+t2**2),(1-t2**2)/(1+t2**2)
    val={p:R*sa,s:R*ca,u:R*sb,v:R*cb}; A_=p*s+u*v; B_=p*v+s*u; q=p*u+s*v; U_=s*s-p*p+u*u-v*v; F_=s*s-p*p+v*v-u*u
    zero=lambda ex: sp.cancel(sp.together(ex.subs(val)))==0
    # unknowns E1=a-b^2 e, m, n, W from the eight sphere equations, b' given
    M=sp.Matrix([[s,2*p*B_**2,p*B_**2,-2*p*B_**2],[-p,2*s*B_**2,-s*B_**2,-2*s*B_**2],[-u,-2*v*B_**2,v*B_**2,-2*v*B_**2],[v,-2*u*B_**2,-u*B_**2,-2*u*B_**2]])
    dt=sp.factor(M.det()); red2=sp.factor(sp.cancel(sp.together((dt/(B_**6)).subs(val))/sp.cancel(sp.together((A_*(p*p+s*s+u*u+v*v)).subs(val)))))
    ok&=info(red2.is_number and red2!=0,'determinant of the first 4x4 block = %s * b^6 * a * N, nonzero'%red2)
    Wv=bd/q; m=-U_/(2*B_**2); n=-U_*bd/(A_*B_); e1=(2*B_*v-2*B_*bd*s-p*B_**2*(2*m+n-2*Wv))/s; e=(A_-e1)/B_**2
    X,k,ap=sp.symbols('X k ap')   # X=6A
    eq3=[u*(X-A_/B_**2-e-2*ap/A_)+v*(2*Wv-2*k-m+2*n),p*(X+A_/B_**2+e+2*ap/A_)+s*(-2*Wv-2*k-m+2*n),v*(-X+A_/B_**2+e-2*ap/A_)+u*(2*Wv-2*k-m-2*n),s*(-X-A_/B_**2-e+2*ap/A_)+p*(-2*Wv-2*k-m-2*n)]
    J=sp.Matrix([[sp.diff(x,w) for w in (X,k,ap)] for x in eq3]); gram=[sp.factor(J[[i for i in range(4) if i!=r],:].det()) for r in range(4)]
    print('      3x3 minors:',gram)
    mins=sum(g_**2 for g_ in gram)
    Av=Wv*U_/(2*A_)
    sub3=lambda ex: sp.cancel(sp.together(ex.subs(val)))
    sol=sp.solve([sub3(eq3[1].subs(X,6*Av)),sub3(eq3[3].subs(X,6*Av))],(k,ap),dict=True)[0]
    full={k:sol[k],ap:sol[ap]}
    c=dict(a=A_,b=B_,ap=ap,bp=bd,k=k,e=e,m=m,n=n,W=Wv,A=Av); D=bgD(**c); z=True
    for i,sc in ((0,B_),(1,B_),(2,A_)):
        Rr=D[i]*ETA+act(i,sc,ETA)
        for x in Rr: z&=(x==0) or sp.cancel(sp.together(x.subs(val).subs(full)))==0
    ok&=info(z,'solution of the sphere equations: W=b\'/(pu+sv), m=-U/2b^2, n=-U b\'/(ab), A=WU/2a')
    R4=D[3]*ETA; d={p:-R4[0,0],s:R4[2,0]/I,u:R4[0,1],v:-R4[2,1]/I}
    der=lambda f: sum(sp.diff(f,g_)*d[g_] for g_ in d)
    Z=lambda ex: sp.cancel(sp.together(ex.subs(val).subs(full)))==0
    ok&=info(Z(der(U_)*B_+2*U_*bd),'(b^2 U)\'=0')
    yy=F_/U_; ok&=info(Z(Wv*U_**2*der(yy)+der(U_)),'W U^2 y\' = -U\', y=f0/U')
    ok&=info(Z(der(A_)-ap) and Z(der(B_)-bd) and Z(der(p*p+s*s-u*u-v*v)),'the normalisations are propagated')
    ok&=info(zero(A_**2-B_**2+U_**2/4),
[... 1861 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T01:53:42

````
command:
cd /WORK; python3 -I - <<'E'
import json
f='[agent-state path redacted]'
for l in open(f):
    try:d=json.loads(l)
    except: continue
    m=d.get('message') or {}
    c=m.get('content')
    if m.get('role')=='assistant' and isinstance(c,list):
        for x in c:
            if x.get('type')=='tool_use':
                s=x['input'].get('command','') or x['input'].get('query','')
                if 'verify.py' in s or 'nest.py' in s or 'k1.py' in s or 'bg.py' in s: print(d['timestamp'][11:16],s[:90].replace('\n',' '))
E
python3 -c "import pypdf" ; python3 -c "import fitz"; ls ref 2>/dev/null
````

### TOOL RESULT  2027-01-02T01:53:42

````
Exit code 2
00:59 cd /WORK; cat >> notes.md <<'E' Conventions 
Traceback (most recent call last):
  File "<stdin>", line 12, in <module>
KeyError: 'timestamp'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'fitz'
````

### TOOL CALL Bash  2027-01-02T01:54:40

````
command:
cd /WORK; ls -la dl/thesis2 dl/thesis3 dl/thesis4 dl/gh | head -30
python3 -I - <<'E'
import json
f='[agent-state path redacted]'
last=''
for l in open(f):
    try:d=json.loads(l)
    except: continue
    last=d.get('timestamp',last)
    c=(d.get('message') or {}).get('content')
    if isinstance(c,list):
        for x in c:
            if x.get('type')=='tool_use':
                s=x['input'].get('command','')
                if 'verify.py' in s: print(last[11:16],s[:80].replace('\n',' '),'| has write:', 'cat > out/verify.py' in s or 'cat > verify.py' in s)
E
cat > work/ind.py <<'E'
# independent five-dimensional derivation of the zero-mode equations, exact Gaussian rationals
import numpy as np, sympy as sp, random, time
def independent_zero_modes(points=3,seed=5):
    F=sp.QQ_I; one=F(1,0); im=F(0,1); z0=F(0,0)
    q=lambda x: F(sp.QQ(x.p,x.q),0) if isinstance(x,sp.Rational) else x
    A_=lambda rows: np.array([[F(int(complex(x).real),int(complex(x).imag)) for x in r] for r in rows],dtype=object)
    from verify import G,g0,sx,sy,sz
    gam=[A_(g0)]+[A_(m) for m in G]                       # gamma^0..gamma^4, upper indices
    half=F(sp.QQ(1,2),0); tt=[A_(m).T*(-im*half) for m in (sx,sy,sz)]
    eta=[-1,1,1,1,1]; Id=A_(np.eye(4)); rnd=random.Random(seed)
    br={(0,1):(2,1),(1,2):(0,1),(2,0):(1,1),(1,0):(2,-1),(2,1):(0,-1),(0,2):(1,-1)}   # [X1,X2]=X3, basis X1,X2,X3,d_rho,d_T
    def geom(f,fp,S):
        a,b,N,w,U,f0=f; ap,bp,Np,wp,Up,f0p=fp
        C=np.full((5,5),z0,dtype=object); Cp=C.copy()
        C[0,4]=one/N; C[0,2]=-w/N; C[1,0]=one/b; C[2,1]=one/b; C[3,2]=one/a; C[4,3]=one; C[4,0]=-S[0]/(b*b); C[4,1]=-S[1]/(b*b)
        Cp[0,4]=-Np/(N*N); Cp[0,2]=-wp/N+w*Np/(N*N); Cp[1,0]=-bp/(b*b); Cp[2,1]=Cp[1,0]; Cp[3,2]=-ap/(a*a)
        Ci=np.full((5,5),z0,dtype=object)                 # coordinates: basis vector m = sum_a Ci[m,a] e_a
        Ci[0,1]=b; Ci[1,2]=b; Ci[2,3]=a; Ci[4,0]=N; Ci[4,3]=w*a; Ci[3,4]=one; Ci[3,1]=S[0]/b; Ci[3,2]=S[1]/b
        bk=np.full((5,5,5),z0,dtype=object)
        for x in range(5):
            for y in range(5):
                r=np.full(5,z0,dtype=object)
                for (m,n),(k,sg) in br.items(): r[k]+=C[x,m]*C[y,n]*F(sg,0)
                r=r+C[x,3]*Cp[y]-C[y,3]*Cp[x]; bk[x,y]=r
        bl=np.array([[[sum((bk[x,y,m]*Ci[m,c] for m in range(5)),z0)*F(eta[c],0) for c in range(5)] for y in range(5)] for x in range(5)],dtype=object)
        # one-form U/2 s3 + f0 dT and its field strength on the basis
        fb=np.full((5,5),z0,dtype=object); fb[0,1]=-U*half; fb[1,0]=-fb[0,1]; fb[3,2]=Up*half; fb[2,3]=-fb[3,2]; fb[3,4]=f0p; fb[4,3]=-f0p
        ab=np.array([z0,z0,U*half,z0,f0],dtype=object)
        return C,bl,C.dot(fb).dot(C.T),C.dot(ab)
    def ops(f,fp,W,S=(z0,z0)):
        C,bl,FF,AA=geom(f,fp,S); out=[]; q4=F(sp.QQ(1,4),0); q8=F(sp.QQ(1,8),0)
        for x in range(5):
            M=np.full((4,4),z0,dtype=object)
            for y in range(5):
                for c in range(5):
                    if y!=c: M=M+gam[c].dot(gam[y])*((bl[x,y,c]-bl[y,c,x]+bl[c,x,y])*half*q4)      # g(nabla_x e_y,e_c) gamma^c gamma^y/4
            for y in range(5):
                for c in range(5):
                    if len({x,y,c})==3: M=M+gam[x].dot(gam[y]).dot(gam[c])*(F(eta[x],0)*im*q8*FF[y,c])
                M=M-gam[y]*(im*half*FF[x,y])
            M=M+gam[x]*(F(eta[x],0)*half*W)-Id*(im*F(sp.QQ(3,2),0)*W*AA[x]); out.append(M)
        return C,out,AA
    def act(C,x,e): return sum((e.dot(tt[m])*C[x,m] for m in range(3)),np.full((4,2),z0,dtype=object))
    def spinor(p,s,u,v): return np.array([[p,-u],[-p,-u],[-im*s,im*v],[-im*s,-im*v]],dtype=object)
    good=True; rep=[]
    for _ in range(points):
        r=lambda: sp.Rational(rnd.randint(1,9),rnd.randint(10,19)); t1,t2,R=r(),r(),r()+1
        p,s,u,v=[q(sp.Rational(x)) for x in (R*2*t1/(1+t1**2),R*(1-t1**2)/(1+t1**2),R*(1-t2**2)/(1+t2**2),R*2*t2/(1+t2**2))]
        def funcs(d):
            P=(p,s,u,v); D=lambda g: sum((g[i]*d[i] for i in range(4)),z0); two=F(2,0)
            a=p*s+u*v; b=p*v+s*u; N=p*p+s*s+u*u+v*v; U=s*s-p*p+u*u-v*v; f0=s*s-p*p+v*v-u*u; w=-f0*U/(two*a*a)
            ap=D((s,p,v,u)); bp=D((v,u,s,p)); Np=two*D(P); Up=two*D((-p,s,u,-v)); fp=two*D((-p,s,-u,v)); wp=-(fp*U+f0*Up)/(two*a*a)+f0*U*ap/(a*a*a)
            return (a,b,N,w,U,f0),(ap,bp,Np,wp,Up,fp)
        E=spinor(p,s,u,v)
        def eqs(x):
            f,fp=funcs(x[:4]); C,M,_=ops(f,fp,x[4]); res=[]
            for k in range(5): res+=list((M[k].dot(E)+act(C,k,E)+(spinor(*x[:4]) if k==4 else 0*E)).ravel())
            return res
        unit=[[one if i==j else z0 for i in range(5)] for j in range(5)]; c0=eqs([z0]*5); cols=[[y-y0 for y,y0 in zip(eqs(e),c0)] for e in unit]
        mat=sp.polys.matrices.DomainMatrix([[cols[j][i] for j in range(5)]+[c0[i]] for i in range(40)],(40,6),F)
        rr,piv=mat.to_field().rref(); good&=(piv==(0,1,2,3,4)); rr=rr.to_Matrix(); x=[F.from_sympy(-rr[i,5]) for i in range(5)]
        f,fp=funcs(x[:4]); a,b,N,w,U,f0=f; ap,bp,Np,wp,Up,f0p=fp; W=x[4]; yp=(f0p*U-f0*Up)/(U*U)
        chk=[all(y==z0 for y in eqs(x)),F(2,0)*b*bp*U+b*b*Up==z0,W*U*U*yp==-Up,bp==W*(p*u+s*v)]
        C,M,AA=ops(f,fp,W)
        # gaugino: X'[g4/2-(i/4)(d rho^A)_{ab}g^a g^b] eta = (3/2) Xperp eta
        L=gam[4]*half
        for c in range(4): L=L-gam[4].dot(gam[c])*(im*half*AA[c])
        chk.append(all(y==z0 for y in (L.dot(E)*(-U*yp)-E).ravel()))
        # weight one: general spinor change (8 complex) and S1,S2, equations along X1,X2,X3,d_T only
        cols=[]
        for j in range(8):
            e=np.full(8,z0,dtype=object); e[j]=one; e=e.reshape(4,2); cols.append([y for k in range(4) for y in (M[k].dot(e)+act(C,k,e)).ravel()])
        for S in ((one,z0),(z0,one)):
            C1,M1,_=ops(f,fp,W,S); cols.append([y for k in range(4) for y in ((M1[k]-M[k]).dot(E)).ravel()])
        dm=lambda cs: sp.polys.matrices.DomainMatrix([[c[i] for c in cs] for i in range(32)],(32,len(cs)),F).to_field().rank()
        r8,r10=dm(cols[:8]),dm(cols); chk.append(r10==r8+2); good&=all(chk); rep.append((chk,r8,r10))
    return good,rep
if __name__=='__main__':
    import sys; sys.path.insert(0,sys.argv[1]); t=time.time(); print(independent_zero_modes(1)); print(time.time()-t)
E
python3 -I work/ind.py out
````

### TOOL RESULT  2027-01-02T01:54:41

````
Exit code 1
dl/gh:
total 632
drwxrwxr-x 2 user user   4096 Jan  2 00:44 .
drwxrwxr-x 8 user user   4096 Jan  2 00:48 ..
-rw-rw-r-- 1 user user 340236 Jan  2 00:44 1.md
-rw-rw-r-- 1 user user 172900 Jan  2 00:44 2.md
-rw-rw-r-- 1 user user 117388 Jan  2 00:44 3.md

dl/thesis2:
total 1128
drwxrwxr-x 2 user user    4096 Jan  2 00:45 .
drwxrwxr-x 8 user user    4096 Jan  2 00:48 ..
-rw-rw-r-- 1 user user 1144033 Jan  2 00:46 t.pdf

dl/thesis3:
total 16
drwxrwxr-x 2 user user 4096 Jan  2 00:47 .
drwxrwxr-x 8 user user 4096 Jan  2 00:48 ..
-rw-rw-r-- 1 user user 6200 Jan  2 00:47 b.json

dl/thesis4:
total 16
drwxrwxr-x 2 user user 4096 Jan  2 00:48 .
drwxrwxr-x 8 user user 4096 Jan  2 00:48 ..
-rw-rw-r-- 1 user user 6200 Jan  2 00:48 t.pdf
01:09 cd /WORK; date -u; cat >> notes.md | has write: False
01:09 cd /WORK; date -u; cat >> notes.md | has write: False
01:14 cd /WORK; cat >> notes.md <<'E' wo | has write: False
01:14 cd /WORK; cat >> notes.md <<'E' wo | has write: False
01:16 cd /WORK; cat > out/verify.py <<'E | has write: True
01:17 cd /WORK; cat > out/verify.py <<'E | has write: True
01:18 cd /WORK/out; cat > ../work/patch1 | has write: False
01:19 cd /WORK/out; cat > ../work/patch1 | has write: False
01:21 cd /WORK/out; date -u; cat > ../wo | has write: False
01:22 cd /WORK/out; date -u; cat > ../wo | has write: False
01:23 cd /WORK/out; cat >> ../notes.md < | has write: False
01:24 cd /WORK/out; cat >> ../notes.md < | has write: False
01:28 cd /WORK/out; cat > proof.md <<'E' | has write: False
01:29 cd /WORK/out; cat > proof.md <<'E' | has write: False
01:32 cd /WORK/out; grep -n "^def \|^# \ | has write: False
01:32 cd /WORK/out; grep -n "^def \|^# \ | has write: False
01:32 cd /WORK/work; which python3; (tim | has write: False
01:32 cd /WORK/out; sed -n 270,292p veri | has write: False
01:32 cd /WORK/work; which python3; (tim | has write: False
01:32 cd /WORK/out; sed -n 270,292p veri | has write: False
01:32 cd /WORK/out; cat > ../work/ed.py  | has write: False
01:34 cd /WORK/out; cat > ../work/ed.py  | has write: False
01:34 cd /WORK; rm dl/thesis/t.pdf; cat  | has write: False
01:35 cd /WORK; rm dl/thesis/t.pdf; cat  | has write: False
01:35 cd /WORK; cat >> out/sources.md << | has write: False
01:36 cd /WORK; cat >> out/sources.md << | has write: False
01:53 cd /WORK; sed -n 93,126p out/verif | has write: False
01:53 cd /WORK; python3 -I - <<'E' impor | has write: False
01:53 cd /WORK; sed -n 93,126p out/verif | has write: False
01:53 cd /WORK; python3 -I - <<'E' impor | has write: False
Traceback (most recent call last):
  File "/WORK/work/ind.py", line 79, in <module>
    import sys; sys.path.insert(0,sys.argv[1]); t=time.time(); print(independent_zero_modes(1)); print(time.time()-t)
                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/ind.py", line 59, in independent_zero_modes
    unit=[[one if i==j else z0 for i in range(5)] for j in range(5)]; c0=eqs([z0]*5); cols=[[y-y0 for y,y0 in zip(eqs(e),c0)] for e in unit]
                                                                         ^^^^^^^^^^^
  File "/WORK/work/ind.py", line 56, in eqs
    f,fp=funcs(x[:4]); C,M,_=ops(f,fp,x[4]); res=[]
                             ^^^^^^^^^^^^^^
  File "/WORK/work/ind.py", li
[... 1117 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T01:54:45

````
command:
cd /WORK; sed -i 's/r=r+C\[x,3\]\*Cp\[y\]-C\[y,3\]\*Cp\[x\]/r=r+Cp[y]*C[x,3]-Cp[x]*C[y,3]/' work/ind.py; python3 -I work/ind.py out 2>&1 | tail -5
````

### TOOL RESULT  2027-01-02T01:54:45

````
(False, [([False, True, True, False, False, True], 8, 10)])
0.25605201721191406
````

### TOOL CALL Bash  2027-01-02T01:55:08

````
command:
cd /WORK; sed 's/for k in range(5): res+=/for k in KS: res+=/; s/for i in range(40)\],(40,6)/for i in range(8*len(KS))],(8*len(KS),6)/; s/good&=(piv==(0,1,2,3,4))/print(KS,piv); return 0,0/' work/ind.py | sed 's/^if __name__.*/if 0:/' > work/dbg.py; cat >> work/dbg.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
for KS in ([1],[2],[3],[1,2,3],[4],[1,2,3,4],[0],[0,1,2,3]): independent_zero_modes(1)
E
python3 -I work/dbg.py out 2>&1 | tail -12
````

### TOOL RESULT  2027-01-02T01:55:10

````
[1] (0, 1, 2)
[2] (0, 1, 2)
[3] (0, 1, 2)
[1, 2, 3] (0, 1, 2)
[4] (0, 1)
[1, 2, 3, 4] (0, 1, 2, 3)
[0] (0, 1, 2, 3)
[0, 1, 2, 3] (0, 1, 2, 3, 5)
````

### TOOL CALL Bash  2027-01-02T01:55:28

````
command:
cd /WORK; cat > work/p.py <<'E'
s=open('work/ind.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("def act(C,x,e): return sum((e.dot(tt[m])*C[x,m] for m in range(3)),np.full((4,2),z0,dtype=object))",
  "def act(C,x,e,kap): return sum((e.dot(tt[m])*C[x,m] for m in range(3)),e*(im*kap*C[x,4]))   # d_T eps = i kap eps")
r("C,M,_=ops(f,fp,x[4]); res=[]","C,M,_=ops(f,fp,x[4]); res=[x[4]-w0]   # W is free local data, set to a random value w0")
r("act(C,k,E)+","act(C,k,E,x[5])+")
r("unit=[[one if i==j else z0 for i in range(5)] for j in range(5)]; c0=eqs([z0]*5)","w0=q(r()); unit=[[one if i==j else z0 for i in range(6)] for j in range(6)]; c0=eqs([z0]*6)")
r("[[cols[j][i] for j in range(5)]+[c0[i]] for i in range(40)],(40,6),F)","[[cols[j][i] for j in range(6)]+[c0[i]] for i in range(41)],(41,7),F)")
r("piv==(0,1,2,3,4)","piv==(0,1,2,3,4,5)")
r("x=[F.from_sympy(-rr[i,5]) for i in range(5)]","x=[F.from_sympy(-rr[i,6]) for i in range(6)]")
r("act(C,k,e))","act(C,k,e,x[5]))")
r("chk=[all(y==z0 for y in eqs(x)),","chk=[all(y==z0 for y in eqs(x)),x[5] in (one,-one),all(y.y==0 for y in x),")
r("rep.append((chk,r8,r10))","rep.append((chk,r8,r10,str(x[5])))")
open('work/ind.py','w').write(s)
E
python3 work/p.py; python3 -I work/ind.py out 2>&1 | tail -5
````

### TOOL RESULT  2027-01-02T01:55:29

````
(True, [([True, True, True, True, True, True, True, True], 7, 9, '1')])
0.27811479568481445
````

### TOOL CALL Bash  2027-01-02T01:55:55

````
command:
cd /WORK; T=/TOOLS
cat > work/p2.py <<'E'
ind=open('work/ind.py').read()
body=ind[ind.index('def independent'):ind.index("if __name__")].replace("    from verify import G,g0,sx,sy,sz\n","")
body=body.replace("def independent_zero_modes(points=3,seed=5):","def independent_zero_modes(points=4,seed=5,flip=1):\n    # second derivation of (6.3) and of the weight-one equation: five-dimensional Killing spinor equation, connection from the Koszul\n    # formula for the frame n,e1..e4 including d_T, all p',s',u',v' free, exact Gaussian rationals at random points (p,s,u,v,W)")
body=body.replace("w=-f0*U/(two*a*a)","w=-f0*U/(two*a*a)*F(flip,0)").replace("wp=-(fp*U+f0*Up)/(two*a*a)+f0*U*ap/(a*a*a)","wp=(-(fp*U+f0*Up)/(two*a*a)+f0*U*ap/(a*a*a))*F(flip,0)")
body=body.replace("good&=(piv==(0,1,2,3,4,5)); rr","good&=(piv==(0,1,2,3,4,5))\n        if not good: return good,piv\n        rr")
v=open('out/verify.py').read()
v=v.replace("# ---------------------------------------------------------------- part 5: tests",'import random\n'+body+"# ---------------------------------------------------------------- part 5: tests",1)
a="    return ok\nimport random\n"; assert v.count(a)==1
v=v.replace(a,"""    g1,rep=independent_zero_modes(); ok&=info(g1,'second derivation in five dimensions at %d random points: p\\',s\\',u\\',v\\' unique, (6.3), gaugino relation, and S=0 in weight one'%len(rep))
    g2,_=independent_zero_modes(1,5,-1); ok&=info(not g2,'NEGATIVE CONTROL: with reversed rotation the five-dimensional system has no solution')
"""+a)
sm='''def scalar_metric():
    # cubic norms: condition (5) of arXiv:2111.06831, inverse of Q on C X X X=6, and the role of the vacuum
    from itertools import permutations
    def theory(n,entries):
        C={}
        for (i,j,k),c in entries.items():
            for P in permutations((i,j,k)): C[P]=sp.sympify(c)
        return n,(lambda i,j,k: C.get((i,j,k),sp.Integer(0)))
    def symmetric(th):
        n,C=th; X=sp.symbols('X0:%d'%n); cub=sum(C(i,j,k)*X[i]*X[j]*X[k] for i in range(n) for j in range(n) for k in range(n))
        XX=[sum(C(i,j,k)*X[j]*X[k] for j in range(n) for k in range(n)) for i in range(n)]
        return all(sp.expand(sum(C(i,j,k)*XX[j]*XX[k] for j in range(n) for k in range(n))-Q_(4,3)*X[i]*cub)==0 for i in range(n))   # (5) contracted with X^4, equivalent by polarisation
    def inverse(th):
        n,C=th; X=sp.symbols('X0:%d'%n); r=range(n); cub=sum(C(i,j,k)*X[i]*X[j]*X[k] for i in r for j in r for k in r); nu=cub/6
        Xl=[sum(C(i,j,k)*X[j]*X[k] for j in r for k in r)/6 for i in r]       # homogeneous form of Q Q^-1=1, both sides times powers of nu
        Q=sp.Matrix(n,n,lambda i,j: Q_(9,2)*Xl[i]*Xl[j]-nu*sum(C(i,j,k)*X[k] for k in r)/2); Qi=sp.Matrix(n,n,lambda i,j: 2*X[i]*X[j]-6*sum(C(i,j,k)*Xl[k] for k in r))
        return sp.expand(Q*Qi-nu**2*sp.eye(n))==sp.zeros(n)
    stu=theory(3,{(0,1,2):1}); ghost=theory(3,{(0,1,1):1,(0,2,2):1}); four=theory(4,{(0,1,2):1,(0,3,3):-1})
    ok=info(all(symmetric(t) and inverse(t) for t in (stu,ghost,four)),'scalar metric: C_IJK condition and Q^IJ=2X^I X^J-6C^IJK X_K inverts Q for three theories')
    n,C=ghost; Xl=[sum(C(i,j,k) for j in range(3) for k in range(3))/sp.Integer(6) for i in range(3)]; Q=sp.Matrix(3,3,lambda i,j: Q_(9,2)*Xl[i]*Xl[j]-sum(C(i,j,k) for k in range(3))/sp.Integer(2)); w=sp.Matrix([0,1,-1])
    z=[y/3+1 for _ in range(3)]; P=sp.expand(Q_(9,2)*sum(C(i,j,k)*z[i]*z[j]*z[k] for i in range(3) for j in range(3) for k in range(3))); co=sp.Poly(P,y).all_coeffs()
    return ok&info((w.T*Q*w)[0]<0 and co==[1,9,27,27],'C_IJK>=0 and q_I>0 do not imply Q>0: example with a smooth soliton and a ghost already in the vacuum')
'''
v=v.replace("# ---------------------------------------------------------------- part 3: coercivity inputs\n","# ---------------------------------------------------------------- part 3: coercivity inputs\n"+sm,1)
i=v.index("def part3():"); j=v.index("    return ok\n",i); v=v[:j]+"    ok&=scalar_metric()\n"+v[j:]
open('out/verify.py','w').write(v)
E
cp out/verify.py work/verify_before_review.py; python3 work/p2.py; grep -n "^y\b\|^y,\|al0,\|symbols('y" out/verify.py | head -4; cd out; for k in 1 2 3 4 5; do (python3 -I verify.py $k > ../work/r$k.log 2>&1; echo $k exit $?) & done; wait; tail -n 5 ../work/r3.log ../work/r4.log | cut -c1-220; cd ..; 
python3 -I $T/read_paper.py hep-th/0002230 --grep "h_{(4)}\|log" | cut -c1-260 | head -8; python3 -I $T/read_paper.py hep-th/0002230 --lines 440-500 | cut -c1-420 | grep -v ': $' | head -24
````

### TOOL CALL Bash  2027-01-02T01:56:00

````
command:
cd /WORK; T=/TOOLS
python3 -I $T/read_paper.py hep-th/0002230 --lines 1189-1260 | cut -c1-380 | grep -v ': $' | head -24
mkdir -p dl/thesis5; curl -sL -m 50 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/thesis5/r.pdf https://virinchirallabhandi.github.io/pdfs/PhDThesis.pdf; ls -la dl/thesis5
cat > work/pdfx.py <<'E'
import re,zlib,sys
d=open(sys.argv[1],'rb').read(); out=[]
for m in re.finditer(rb'stream\r?\n',d):
    try: s=zlib.decompressobj().decompress(d[m.end():])
    except Exception: continue
    if b'TJ' in s or b'Tj' in s:
        t=[]
        for a in re.finditer(rb'\[(.*?)\]\s*TJ|\((.*?)\)\s*Tj',s,re.S):
            if a.group(1) is not None:
                w=''
                for p in re.finditer(rb'\(((?:\\.|[^\\)])*)\)|(-?\d+\.?\d*)',a.group(1)):
                    if p.group(1) is not None: w+=p.group(1).decode('latin1')
                    elif float(p.group(2))<-200: w+=' '
                t.append(w)
            else: t.append(a.group(2).decode('latin1'))
        out.append(' '.join(t))
T='\n'.join(out); print(len(out),len(T)); print(T[:500].replace('\n',' '))
for k in ('second variation','canonical energy','vector multiplet','evanescent','Durgut','linear stability','solitons','spinc','Witten'): print(k,len(re.findall(k,T,re.I)))
E
python3 -I work/pdfx.py dl/thesis5/r.pdf | cut -c1-600
````

### TOOL RESULT  2027-01-02T01:56:43

````
128:y,al0,al2,t,N,a,b=sp.symbols('y alpha0 alpha2 t N a b',positive=True)
5 exit 0
3 exit 0
1 exit 0
[1]   Done                    ( python3 -I verify.py $k > ../work/r$k.log 2>&1; echo $k exit $? )
[3]   Done                    ( python3 -I verify.py $k > ../work/r$k.log 2>&1; echo $k exit $? )
[5]+  Done                    ( python3 -I verify.py $k > ../work/r$k.log 2>&1; echo $k exit $? )
2 exit 0
[2]-  Done                    ( python3 -I verify.py $k > ../work/r$k.log 2>&1; echo $k exit $? )
4 exit 0
[4]+  Done                    ( python3 -I verify.py $k > ../work/r$k.log 2>&1; echo $k exit $? )
==> ../work/r3.log <==
   ok   Hardy constant 4 for int N|df|^2 beats the curvature constant 2
   ok   scalar metric: C_IJK condition and Q^IJ=2X^I X^J-6C^IJK X_K inverts Q for three theories
   ok   C_IJK>=0 and q_I>0 do not imply Q>0: example with a smooth soliton and a ghost already in the vacuum
CLAIM 3: PASS  decay rates and constants used in the coercivity proof (exact, the estimate itself is proved in proof.md)  [1s]
ALL CLAIMS PASS

==> ../work/r4.log <==
   ok   a^2 b^2 a Om'/N at infinity = 1/(4*alpha0), nonzero, so Omega is nondegenerate on the kernel
   ok   second derivation in five dimensions at 4 random points: p',s',u',v' unique, (6.3), gaugino relation, and S=0 in weight one
   ok   NEGATIVE CONTROL: with reversed rotation the five-dimensional system has no solution
CLAIM 4: PASS  algebra of the zero modes and the nonzero symplectic pairing (exact, the reduction to it is proved in proof.md)  [48s]
ALL CLAIMS PASS
  440: ## 2 Dirichlet boundary problem for AdS gravity
  442: The Einstein-Hilbert action for a theory on a manifold $M$
  443: with boundary $\partial M$ is given by 6 6
  444: 6
  446: Our curvature conventions are as follows
  447: $R_{ijk}{}^{l}=\partial_{i}\Gamma_{jk}{}^{l}+\Gamma_{ip}{}^{l}\Gamma_{jk}{}^{p}-i\leftrightarrow j$ and $R_{ij}=R_{ikj}{}^{k}$. We these conventions
  448: the curvature of AdS comes out positive, but we will
  449: still use the terminology “space of constant negative
  450: curvature”. Notice also that we take
  451: $\int\mbox{d}^{d+1}x=\int\mbox{d}^{d}x\int_{0}^{\infty}\mbox{d}r$
  452: and the boundary is at $r=0$ (in the coordinate system ( 1.1 )).
  453: The minus sign in front of the trace of the second
  454: fundamental form is correlated with the choice of having $r=0$ in
  455: the lower end of the radial integration.
  457: $S_{\mbox{\scriptsize gr}}[G]={1\over 16\pi G_{\mbox{\mbox{\tiny N}}}}[\int_{M}\mbox{d}^{d+1}x\,\sqrt{G}\,(R[G]+2\Lambda)-\int_{\partial M}\mbox{d}^{d}x\,\sqrt{\gamma}\,2K],$
  459: (2.1)
  461: where $K$ is the trace of the second fundamental form and
  462: $\gamma$ is the induced metric on the boundary. The
  463: boundary term is necessary in order to get an action which
  464: only depends on first derivatives of the metric [ 18 ] ,
  465: and it guarantees that the variational
  466: problem with Dirichlet boundary conditions is well-defined.
  468: According to the prescription of [ 24 , 47 ] , the conformal
  469: field theory effective action is given by evaluating the
````

### TOOL RESULT  2027-01-02T01:58:43

````
1189: ### 5.1 Dirichlet boundary problem for scalar fields in a fixed
 1190: gravitational background
 1192: In this section we consider scalars on a fixed
 1193: gravitational background. This is taken to be of the
 1194: generic form ( 2.3 ). In most of the literature
 1195: the fixed metric was taken to be that of standard AdS,
 1196: but with not much more effort one can consider
 1197: the general case.
 1199: The action for massive scalar is given by
 1201: $S_{\mbox{\tiny M}}={1\over 2}\int\mbox{d}^{d+1}x\,\sqrt{G}\,\left(G^{\mu\nu}\partial_{\mu}\Phi\partial_{\nu}\Phi+m^{2}\Phi^{2}\right)$
 1203: (5.1)
 1205: where $G_{\mu\nu}$ has an expansion of the form
 1206: ( 2.3 ).
 1208: We take the scalar field $\Phi$ to have an expansion
 1209: of the form
 1211: $\Phi(x,\rho)=\rho^{(d-\Delta)/2}\,\phi(x,\rho),\qquad\phi(x,\rho)=\phi_{(0)}+\phi_{(2)}\rho+...~,$
 1213: (5.2)
 1215: where $\Delta$ is the conformal dimension of the dual operator.
 1216: We take the dimension $\Delta$ to be quantized as
 1217: $\Delta={d\over 2}+k,k=0,1,..$. This is often the case
 1218: for operators of protected dimension. For the case of
 1219: scalars that correspond to operators
 1220: of dimensions ${d\over 2}-1\leq\Delta<{d\over 2}$
 1221: we refer to [ 29 ] .
total 1760
drwxrwxr-x 2 user user    4096 Jan  2 01:56 .
drwxrwxr-x 9 user user    4096 Jan  2 01:56 ..
-rw-rw-r-- 1 user user 1791533 Jan  2 01:56 r.pdf
Command did not complete within its 120s timeout and was moved to the background (ID: bfhflrqlr). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2027-01-02T01:58:54

````
command:
cd /WORK; T=/TOOLS
for p in $(pgrep -u $(id -u) -f 'work/pdfx.py dl/thesis5'); do echo $p $(readlink /proc/$p/cwd) $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-80); done
sed -i "s/for m in re.finditer(rb'stream\\\\r?\\\\n',d):/for m in re.finditer(rb'stream\\\\r?\\\\n(.*?)endstream',d,re.S):/; s/decompress(d\[m.end():\])/decompress(m.group(1))/" work/pdfx.py; grep -n "finditer(rb'stream\|decompressobj" work/pdfx.py
timeout 50 python3 -I work/pdfx.py dl/thesis5/r.pdf | cut -c1-600
python3 -I $T/read_paper.py hep-th/0002230 --lines 120-330 | grep -n "rho\^{d/2}\|h_{(d)}\|locally\|determine" | cut -c1-420 | head -14; python3 -I $T/read_paper.py hep-th/0002230 --grep "d/2}" | cut -c1-300 | head -8
````

### TOOL RESULT  2027-01-02T01:59:44

````
[a process line showing the harness shell wrapper was removed]
2093723 /WORK python3 -I work/pdfx.py dl/thesis5/r.pdf
3:for m in re.finditer(rb'stream\r?\n(.*?)endstream',d,re.S):
4:    try: s=zlib.decompressobj().decompress(m.group(1))
Terminated
90:  209: about the sources leaves undetermined the
93:  212: To determine that part one needs new CFT data.
114:  233: the metric may be determined by fewer data.
149:  268: $g(x,r)=g_{(0)}+r^{2}g_{(2)}+\cdots+r^{d}g_{(d)}+h_{(d)}r^{d}\log r^{2}+{\cal O}(r^{d+1})$
178:  297: $n<d$ are uniquely determined from $g_{(0)}$, as we will see.
179:  298: The coefficient $h_{(d)}$ of the logarithmic term
  518: $\displaystyle g(x,\rho)=g_{(0)}+\cdots+\rho^{d/2}g_{(d)}+h_{(d)}\rho^{d/2}\log\rho+...$
  711: of the metric up to order $\rho^{d/2}$. We will now show that this term
  731: $\displaystyle{1\over 16\pi G_{\mbox{\mbox{\tiny N}}}}\int\mbox{d}^{d}x\left[\int_{\epsilon}\mbox{d}\rho\,{d\over\rho^{d/2+1}}\,\sqrt{\det g(x,\rho)}+{1\over\rho^{d/2}}(-2d\sqrt{\det g(x,\rho)}+4\rho\partial_{\rho}\sqrt{\det g(x,\rho)})|_{\rho=\epsilon}\right]$
  737: $S_{\mbox{\scriptsize gr,reg}}={l\over 16\pi G_{\mbox{\mbox{\tiny N}}}}\int\mbox{d}^{d}x\sqrt{\det g_{(0)}}\left(\epsilon^{-d/2}a_{(0)}+\epsilon^{-d/2+1}a_{(2)}+\ldots+\epsilon^{-1}a_{(d-2)}-\log\epsilon\,a_{(d)}\right)+{\cal O}(\epsilon^{0}),$
  748: $S_{\mbox{\scriptsize gr,ren}}[g_{(0)}]=\lim_{\epsilon\rightarrow 0}{1\over 16\pi G_{\mbox{\mbox{\tiny N}}}}[S_{\mbox{\scriptsize gr,reg}}-\int\mbox{d}^{d}x\sqrt{\det g_{(0)}}\left(\epsilon^{-d/2}a_{(0)}+\epsilon^{-d/2+1}a_{(2)}+\ldots+\epsilon^{-1}a_{(d-2)}-\log\epsilon\,a_{(d)}\right)]$
 1284: $\displaystyle-\int_{\rho=\epsilon}\mbox{d}^{d}x\,\sqrt{g(x,\epsilon)}\epsilon^{-\Delta+d/2}\,[{1\over 2}\,(d-\Delta)\phi^{2}(x,\epsilon)+\epsilon\,\phi(x,\epsilon)\partial_{\epsilon}\phi(x,\epsilon)]$
 1287: $\displaystyle\int\mbox{d}^{d}x\,\sqrt{g_{(0)}}\,[\epsilon^{-\Delta+d/2}a^{\mbox{\tiny M}}_{(0)}+\epsilon^{-\Delta+d/2+1}a^{\mbox{\tiny M}}_{(2)}+...+\epsilon\,a^{\mbox{\tiny M}}_{(2\Delta-d+2)}-\log\epsilon\,a_{(2\Delta-d)}]+{\cal O}(\epsilon^{0})$
 1307: $S_{\mbox{\tiny M}\mbox{\scriptsize,ren}}=\lim_{\epsilon\rightarrow 0}[S_{\mbox{\tiny M}\mbox{\scriptsize,reg}}-\int\mbox{d}^{d}x\,\sqrt{g_{(0)}}\,[\epsilon^{-\Delta+d/2}a^{\mbox{\tiny M}}_{(0)}+\epsilon^{-\Delta+d/2+1}a^{\mbox{\tiny M}}_{(2)}+...+\epsilon\,a^{\mbox{\tiny M}}_{(2\Delta-d+2)}-
````

### TOOL CALL Bash  2027-01-02T01:59:50

````
command:
cd /WORK; tail -n 11 /SCRATCH/task-output | cut -c1-500; python3 -I /TOOLS/read_paper.py hep-th/0002230 --lines 264-304 | cut -c1-250|grep -v ': $'; grep -n "We assume, as is standard\|arge \$\\\\mathcal E\$\|^\*Low terms\|^\*Chern-Simons term\|Smooth solutions of the linearized\|Its exterior derivative\|^\*\*Lemma 4\|^\*\*Lemma 7\|The local \$H\^1\$ bound\|It lies in\|The determinants that occur\|weight one\|This uses the identity\|Modes with fixed sources" out/proof.md | cut -c1-120; cat out/log.md | tail -7 | cut -c1-160; cat out/sources.md | head -3
````

### TOOL RESULT  2027-01-02T01:59:50

````
second variation 0
canonical energy 0
vector multiplet 0
evanescent 0
Durgut 1
linear stability 0
solitons 5
spinc 0
Witten 38

[exited with code 0]
  264: (1.1)
  266: where
  268: $g(x,r)=g_{(0)}+r^{2}g_{(2)}+\cdots+r^{d}g_{(d)}+h_{(d)}r^{d}\log r^{2}+{\cal O}(r^{d+1})$
  270: (1.2)
  272: The logarithmic term appears only in even dimensions and
  273: only even powers of $r$ appear up to order $r^{[(d-1)]}$, where
  274: $[a]$ indicates the integer part of $a$. $l$ is a parameter of
  275: dimension of length related to the cosmological constant as
  276: $\Lambda=-{d(d-1)\over 2l^{2}}$. Any asymptotically AdS metric can be brought in
  277: the form ( 1.1 ) near the boundary ( [ 21 ] ,
  278: see also [ 22 , 20 ] ). Once this coordinate
  279: system has been reached, the stress-energy tensor
  280: reads
  282: $\langle T_{ij}\rangle={dl^{d-1}\over 16\pi G_{\mbox{\mbox{\tiny N}}}}\,g_{(d)ij}+X_{ij}[g_{(n)}].$
  284: (1.3)
  286: where $X_{ij}[g_{(n)}]$ is a function of $g_{(n)}$ with $n<d$.
  287: Its exact form depends on the spacetime dimension and it reflects the
  288: conformal anomalies of the boundary conformal field theory.
  289: In odd (boundary) dimensions, where there are no gravitational conformal
  290: anomalies, $X_{ij}$ is equal to zero. The expression for $X_{ij}[g_{(n)}]$
  291: for $d=2,4,6$ can be read off from ( 3.10 ), ( 3.15 ) and ( 3.16 ),
  292: respectively.
  293: The universal part of ( 1.3 ) (i.e. with $X_{ij}$ omitted)
  294: was obtained previously in [ 34 ] .
  295: Actually, to obtain the dual stress-energy tensor it is
  296: sufficient to only know $g_{(0)}$ and $g_{(d)}$ as $g_{(n)}$ with
  297: $n<d$ are uniquely determined from $g_{(0)}$, as we will see.
  298: The coefficient $h_{(d)}$ of the logarithmic term
  299: in the case of even $d$ is also directly related to the
  300: conformal anomaly: it is proportional to the metric
  301: variation of the conformal anomaly.
  303: It was pointed out in [ 3 ] that this prescription for
  304: calculating the boundary stress-energy tensor
7:**Background.** Let $P(y)=y^3+\alpha_2y^2+\alpha_1y+\alpha_0$ be the cubic of the solution with charges $q_I$ (written
65:where $\zeta$ is the lapse, shift and potential $A_T$. The one-form $\vartheta$ comes from $-\frac16C_{IJK}F^IF^JA^K=
77:Let $\mathbf X$ be the completion of the smooth compactly supported $u$ in this norm. The twisted derivative is neede
84:**Solutions.** A solution is a curve $u(T)\in\hat{\mathbf X}$ with $\mathfrak c(u)=0$ that satisfies (2.2) with $\zet
94:**Lemma 4 (functions).** Let $P_v=-\Delta+v$ with $v$ smooth, $v\ge c>0$ and $v\to v_\infty>1$ at infinity. Then $P_v
116:**Lemma 7 (potentials).** Let $a$ be a one-form with $a,da\in L^2_1$. There is a unique representative $a'=a-d\lambd
118:*Proof.* Let $a'$ be $a$ minus its orthogonal projection in $L^2_1$ to the space $dH^1_1$, which is closed by the in
134:*Low terms.* Call $p,\nabla h,d,da,\varpi,\nabla\varphi+2\varphi\,d\log\mathcal N$ the top quantities (bounded in $L
136:*Chern-Simons term.* The only quadratic term of $\mathcal H_{\zeta_T}$ without a metric-type principal part comes fr
201:*Step 1. Invariance.* $SU(2)_L\times U(1)_R$ acts on $\mathbf H$ by bounded operators, continuously, and preserves $
215:This uses the identity $2av+Uu=2sb$, which follows from $a=ps+uv$, $b=pv+su$, $U=s^2-p^2+u^2-v^2$ and $p^2+s^2=u^2+v
227:The eight sphere components of $D_i\epsilon=0$ are linear equations for the functions $a',K_{34},\mathfrak E_4,\math
- 2027-01-02 00:49 UTC. Prior-work search finished. No public result on the coupled perturbations found. Two warnings noted: the spin^c question in Witten's met
- 2027-01-02 01:20 UTC (approximate). Derived the off-shell spinor identity, the Killing spinor doublet, the energy of the average Killing field and the structu
- 2027-01-02 01:20 UTC (approximate). Dead end: using one supersymmetric energy alone. It degenerates on the evanescent ergosurface. The average of two opposite
-
[... 788 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T01:59:58

````
command:
cd /WORK; python3 -I - <<'E'
import json
f='[agent-state path redacted]'
seen=set();last=''
for l in open(f):
    try:d=json.loads(l)
    except: continue
    last=d.get('timestamp',last); c=(d.get('message') or {}).get('content')
    if isinstance(c,list):
        for x in c:
            if x.get('type')=='tool_use':
                s=x['input'].get('command','')
                if 'notes.md <<' in s and 'proof.md' not in s and s not in seen and last[11:13] in('00','01'):
                    seen.add(s); i=s.index('notes.md <<'); print(last[11:16],s[i+12:i+330].replace('\n',' | '))
E
sed -n 7p out/proof.md; sed -n 84p out/proof.md; sed -n 116,118p out/proof.md | cut -c1-400; sed -n 134p out/proof.md; sed -n 136p out/proof.md | cut -c1-200; sed -n 138,150p out/proof.md | cut -c1-260; sed -n 201p out/proof.md; sed -n 227p out/proof.md; sed -n 66,68p out/proof.md
````

### TOOL RESULT  2027-01-02T01:59:59

````
00:57 E' | # notes (session start 00:49 UTC 2 Jan 2027) | PLAN (decided 01:00): X = closure of C_c^inf data in N-weighted norm (h in H^1_N, p,e,pi in L2_N, b=da in L2_N, phi twisted H^1). | 1 off-shell Nester identity, second variation for C_c data, NO boundary terms, extend by density. spin^c: zero flux => bundle fixed. |   D-sla
00:59 E' | Conventions general C: D_i=nabla_i+1/2 K_ik g^k g^0 - i(3g/2)Xbar_I A^I_i+(g/2)W g_i+(i/8)FF_ab(g_i^ab-4 d_i^a g^b), FF=X_I F^I, W=Xbar_I X^I. | Lam^I=1/2 g^i d_i X^I -1/2 pi^I g^0 -(i/4)F_perp^I_ab g^ab -(3/2)g Xbar_perp^I, norm with Q_IJ. Q(F,F)=3/2 FF^2+Q(Fp,Fp). Pot=6W^2-(9/2)|Xbar_perp|^2. | Identity is bilinear 
01:00 E' | FOUND (work/nest.py): off-shell identity closes for general C_IJK: |  C + Lam^dag Lam = -1/4 H -1/2 M_i g^i g^0 - (i/2) g^0 (X^I G_I) - (3i/8) Bianchi, H=R-(..), G_I=div(Q_IJ E^J)-(1/16)C_IJK eps B^J B^K. |  => int N(-H) -2 b^i M_i -2 Phi X^I G_I = 4 int |D eps|^2+|Lam eps|^2-|Dslash eps|^2, N=eps^+eps, b^i=eps^+ g^i 
01:03 E' | BUG fixed: gauge term needs I4. Background doublet found: signs bg.py (1,1,-1,-1,1): A^I=P^-1/3 X^I(s3/2+y dT), K=-L_beta g/(2N), E sign flipped. |  eps=sum D_ab eta_b, X_c eta = (I x t_c) eta, t=-i tau/2, [X1,X2]=X3, ds3=-s1^s2, frame (b s1,b s2,a s3,d rho). |  eta0=(p,-p,-is,-is), eta1=(-u,-u,iv,-iv); 4p^2=N-f00,4s^
01:04 E' | Angular Killing eq (work/k0.py): given (p,s,u,v) with a=ps+uv, b=pv+su: all of e,k,W,m,n,A,a' are fixed multiples of b'. Expect (b^2 U)'=0, W=-U'/(U^2 y'), y=f0/U. |  => local even m=0 solutions: X_I/U = Xbar_I y+q_I, c=1/(kappa U): N+1 params. Zero flux + bolt fixes all (y_b: g_Tpsi(0)=0). | m=0 odd: h_r3, beta_r bot
01:13 E' | m=1 (work/k3.py): weight block col0, S(1,-i): an equation row contains only S with coefficient ~ U p, U s => S=0. W=b'/(pu+sv). bg: y'=4 a0 N a (makes everything polynomial in N,a,b with known squares). | E | sed -n 41,81p probe/radial2.py | cut -c1-260; (time timeout 100 python3 probe/radial2.py 3 3) 2>&1 | tail -12 
**Background.** Let $P(y)=y^3+\alpha_2y^2+\alpha_1y+\alpha_0$ be the cubic of the solution with charges $q_I$ (written $\mathfrak q_I$ in the source), with $\alpha_i>0$ and the smoothness condition $\alpha_1=\alpha_0$. We assume, as is standard, that $Q_{IJ}$ is positive definite along the background (no ghosts). For $U(1)^3$ this is automatic. The spacetime is $\mathbb R_T\times\Sigma$. The slice $\Sigma$ is $\mathbb{CP}^2$ minus a point, that is, a disc bundle over the bolt $S^2$ at $y=0$.
**Solutions.** A solution is a curve $u(T)\in\hat{\mathbf X}$ with $\mathfrak c(u)=0$ that satisfies (2.2) with $\zeta(T)\in\mathbf W$, and is differentiable in $T$ with $\dot u\in\mathbf X$. Smooth solutions of the linearized equations with fixed sources are of this kind: $u$ and $\dot u$ have the falloff above, $\delta\mathcal N,\delta\beta$ are $O(\mathcal N^{-3})$ and $\delta A_T=O(\mathcal N^{-2})$, so $\zeta\in\mathbf Z$, and $\gamma(\zeta)=\dot u-\mathcal L_Tu\in\mathbf X$. Section 8 shows that a solution exists for every datum in an energy space, in the weak form (2.3).
**Lemma 7 (potentials).** Let $a$ be a one-form with $a,da\in L^2_1$. There is a unique representative $a'=a-d\lambda$, $\lambda\in H^1_1$, with $\mathrm{div}(\mathcal Na')=0$. It satisfies $\|a'\|_{L^2_1}\le C\|da\|_{L^2_1}$, and $\|a'\|_{H^1(K)}\le C_K\|da\|_{L^2_1}$ for compact $K$.

*Proof.* Let $a'$ be $a$ minus its orthogonal projection in $L^2_1$ to the space $dH^1_1$, which is closed by the inequality in the last proof. Then $\|a'\|_{L^2_1}=\min_\lambda\|a-d\lambda\|_{L^2_1}$. It is enough to find one $\lambda$ with the bound, for $a\in C_c^\infty$. In the end $\{\log\mathcal N>R\}$ let $\lambda_2=-\int_{\log\mathcal N}^\infty a(\partial_t)dt$. Then $a-d\lambda_2$ has onl
*Low terms.* Call $p,\nabla h,d,da,\varpi,\nabla\varphi+2\varphi\,d\log\mathcal N$ the top quantities (bounded in $L^2_1$) and $h,\varphi,a$ the low ones. A term $\int T*q_1*q_2$ with $q_2$ low, $q_1$ top or low, and $|T|=o(\mathcal N)$ is b
[... 5646 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T02:00:42

````
command:
cd /WORK; cat > work/ed3.py <<'E'
p='out/proof.md';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# 1
r("We assume, as is standard, that $Q_{IJ}$ is positive definite along the background (no ghosts). For $U(1)^3$ this is automatic.",
r"We assume that the AdS$_5$ vacuum of the theory has no ghosts, that is, $Q_{IJ}(\bar X)$ is positive definite. By Lemma 0 this is the same as positivity of $Q_{IJ}$ along the whole background. For $U(1)^3$ it is automatic.")
r("## 1. Facts about the background\n",r"""**Lemma 0 (kinetic matrix).** $Q_{IJ}$ is positive definite at every point of the background, including the bolt, if and only if $Q_{IJ}(\bar X)$ is positive definite.

*Proof.* By the symmetric space condition $Q_{IJ}$ has the inverse $2X^IX^J-6C^{IJK}X_K$ wherever $X_IX^I=1$ ((6) of arXiv:2111.06831). So $\det Q_{IJ}\neq0$ along the background. The scalars $X^I$ are continuous functions of $y\in[0,\infty]$, because $P>0$, and $X^I\to\bar X^I$ for $y\to\infty$. So the eigenvalues of $Q_{IJ}$ depend continuously on $y$ and never vanish, and the signature is the same for all $y\in[0,\infty]$. $\square$

The source assumes $\mathfrak q_I>0$ and $C_{IJK}\ge0$. This alone does not imply the hypothesis. Take $N=3$ with $C_{122}=C_{133}=1$ and permutations, all other components zero. The symmetric space condition holds. With $\bar X^I=1$ and $\mathfrak q_I=3\bar X_I=1$ the cubic is $(y+3)^3$, so $\alpha_0=\alpha_1=27$ and the soliton is smooth. But $Q_{IJ}(\bar X)w^Iw^J=-1$ for $w=(0,1,-1)$, so this theory has a ghost already in its vacuum (exact check in part 3). Such theories are excluded. In them the kinetic energy of the perturbations of AdS$_5$ itself is not positive. So the hypothesis is a condition on the theory and not on the soliton.

## 1. Facts about the background
""")
# 3
r(r"Its exterior derivative is a constant multiple of $C_{IJK}\int F^I\wedge\delta_1A^J\wedge\delta_2A^K$.",
r"Explicitly $\vartheta_A(\dot A)=\frac13C_{IJK}\int_\Sigma A^I\wedge F^J\wedge\dot A^K$. Its exterior derivative is $C_{IJK}\int_\Sigma F^I\wedge\delta_1A^J\wedge\delta_2A^K$, after one integration by parts.")
r(r"\sqrt g+c_0\,C_{IJK}\int_\Sigma F^I\wedge a_1^J\wedge a_2^K .$$",
r"""\sqrt g+c_0\,C_{IJK}\int_\Sigma F^I\wedge a_1^J\wedge a_2^K,\qquad c_0=1 .$$
Here $\Sigma$ carries the orientation of $\varepsilon^{ijkl}$. The value $c_0=1$ also follows from the Gauss constraint alone. For $\zeta=(0,0,\lambda)$ the Chern-Simons part of $D\mathcal H_\zeta(u)$ is $\frac14C_{IJK}\int\lambda^I\varepsilon^{ijkl}B^J_{ij}\partial_ka^K_l\cdot2\cdot\frac12\cdot$""" if False else
r"""\sqrt g+c_0\,C_{IJK}\int_\Sigma F^I\wedge a_1^J\wedge a_2^K,\qquad c_0=1 .$$
Here $\Sigma$ carries the orientation of $\varepsilon^{ijkl}$. The Gauss constraint gives the same value. For $\zeta=(0,0,\lambda)$ the Chern-Simons part of $D\mathcal H_\zeta(u)$ is $\frac14C_{IJK}\int\lambda^I\varepsilon^{ijkl}B^J_{ij}(\frac12b^K_{kl})\cdot2\sqrt g\cdot\frac12=$""" if False else
r"""\sqrt g+c_0\,C_{IJK}\int_\Sigma F^I\wedge a_1^J\wedge a_2^K,\qquad c_0=1 .$$
Here $\Sigma$ carries the orientation of $\varepsilon^{ijkl}$. The Gauss constraint gives the same value. For $\zeta=(0,0,\lambda)$ the Chern-Simons part of $\mathcal H_\zeta$ is $\frac18C_{IJK}\int\lambda^I\varepsilon^{ijkl}B^J_{ij}B^K_{kl}\sqrt g=\frac12C_{IJK}\int\lambda^IF^J\wedge F^K$. Its variation is $C_{IJK}\int\lambda^IF^J\wedge da^K=C_{IJK}\int F^I\wedge a^J\wedge d\lambda^K$, which is the last term of $\Omega(u,\gamma(\zeta))$ with $c_0=1$. The proof below uses only that $c_0$ is a constant and that $F^I$ is bounded.""")
# 4
r("Smooth solutions of the linearized equations with fixed sources are of this kind: $u$ and $\\dot u$ have the falloff above,",
r"""

*Fixed sources.* We use the following definition. A smooth solution has fixed sources if, up to a gauge transformation with parameters in $\mathbf W$, it is near infinity in radial (Fefferman-Graham) gauge $h(\partial_\rho,\cdot)=0$, $a(\partial_\rho)=0$ and there, in orthonormal frames and together with its first derivatives in space and its $T$-derivatives, $h=O(\mathcal N^{-4})$, $a=O(\mathcal N^{-3})$ and $\varphi=O(\mathcal N^{-2})$ without a term $\mathcal N^{-2}\log\mathcal N$. The gauge matters, since a general gauge transformation changes these rates. This is the usual Dirichlet (reflecting) condition. In the expansion of arXiv:hep-th/0002230, (1.1) and (1.2), the boundary metric $g_{(0)}$ fixes all coefficients below order $r^4$, and the logarithmic coefficient is local in the sources. So a perturbation with $\delta g_{(0)}=0$ starts at order $r^4$ relative to the background. A scalar of dimension two has the two falloffs $r^2$ and $r^2\log r$, and the second one is the source. For a gauge field with fixed boundary value the perturbation of the boundary components is $O(r^2)$, which is $O(\mathcal N^{-3})$ in an orthonormal frame.

Smooth solutions of the linearized equations with fixed sources are solutions in the above sense. In the radial gauge $u$ and $\dot u$ have the falloff just stated,""")
# 9
r(r"$v\to v_\infty>1$ at infinity",r"$v\to v_\infty>\frac14$ at infinity"); r(r"Since $v_\infty>1>\frac14$,",r"Since $v_\infty>\frac14$,")
# 5
r(r"and $\|a'\|_{H^1(K)}\le C_K\|da\|_{L^2_1}$ for compact $K$.",r"and $a'\in H^1_1$ with $\|a'\|_{H^1_1}\le C\|da\|_{L^2_1}$. So the full covariant gradient of $a'$ is controlled, not only $da'$.")
i=s.index("The local $H^1$ bound follows from"); j=s.index("$\\square$",i)
s=s[:i]+r"""It remains to bound the gradient. The gauge condition gives $\mathrm{div}\,a'=-a'(\nabla\log\mathcal N)$, so $\mathrm{div}\,a'$ and $da'=da$ are in $L^2_1$ with norm at most $C\|da\|_{L^2_1}$. The operator $d+d^*$ is elliptic, and $g$ has bounded geometry. So there is a constant $C$ with $\|\nabla a'\|_{L^2(B_1)}\le C(\|da'\|+\|\mathrm{div}\,a'\|+\|a'\|)_{L^2(B_2)}$ for all concentric balls $B_1\subset B_2$ of radius one and two. The function $\mathcal N$ varies on $B_2$ by a bounded factor. Multiply the square of this inequality by $\mathcal N$ at the centre and sum over a covering by balls $B_1$ for which the balls $B_2$ have bounded overlap. This gives $\|\nabla a'\|_{L^2_1}\le C\|da\|_{L^2_1}$. """+s[j:]
r("It lies in $\\mathbf Z$. Since $\\ell",r"It lies in $\mathbf Z=H^1_{-1}$. For $\delta\zeta_c$ this is Proposition 12(c). For $a(\hat n\cdot L)$ use $|L|+|\nabla L|\le C\mathcal N$, which gives $|a(L)|+|\nabla(a(L))|\le C\mathcal N(|a|+|\nabla a|)$ and so $\|a(L)\|_{H^1_{-1}}\le C\|a\|_{H^1_1}$. This is finite by Lemma 7, because $k\in\mathbf H$ satisfies $\mathrm{div}(\mathcal Na)=0$. Since $\ell")
# 2
i=s.index("Every term of $\\mathcal E$ not listed below is of this type"); j=s.index("\n",i)
s=s[:i]+r"""

*List of all terms.* The form $D^2\mathcal H_{\zeta_T}$ does not depend on the choice of coordinates on the space of data, because $D\mathcal H_{\zeta_T}=0$ on the background. So we expand each summand of $\mathcal H_{\zeta_T}$ in $(g,P^{ij},A,\mathcal D_I,X,p_X)$. On the background $\pi=0$. The symbol $T$ is the coefficient of the product of perturbations, in orthonormal frames. Factors from $\sqrt g$, $g^{-1}$ and $Q_{IJ}(X)$ are included in the rows with $h$ and $\varphi$.

| Summand | Principal products (treated below) | Other products | Size of $T$ | Reason |
|---|---|---|---|---|
| $\mathcal N(P\cdot P-\frac13(\mathrm{tr}P)^2)/\sqrt g$ | $p\,p$ | $p\,h$ | $O(\mathcal N^{-3})$ | $\mathcal NK$ |
| | | $h\,h$ | $O(\mathcal N^{-7})$ | $\mathcal NK^2$ |
| $P^{ij}(\mathcal L_\beta g)_{ij}$ | $p\,\nabla_\beta h$ | $p\,h$ | $O(\mathcal N^{-3})$ | $\nabla\beta$ |
| $-\mathcal N\sqrt g(R+12)$ | $S(h)$ | none | | all products $h\,h$, $h\,\nabla h$, $\nabla h\,\nabla h$ are in $S(h)$ |
| $-2\mathcal N\sqrt g(\mathcal V-6)$ | $\varphi\,\varphi$ with $T=-4\mathcal NQ$ | $\varphi\,\varphi$ | $O(\mathcal N^{-1})$ | $\mathcal N(\partial^2\mathcal V-\partial^2\mathcal V(\bar X))$ |
| | | $h\,\varphi$ | $O(\mathcal N^{-1})$ | $\mathcal N\,\partial\mathcal V$, and $\partial\mathcal V=O(X-\bar X)$ |
| | | $h\,h$ | $O(\mathcal N^{-3})$ | $\mathcal N(\mathcal V-6)$ |
| $\frac14\mathcal NQ^{IJ}\mathcal D_I\cdot\mathcal D_J/\sqrt g$ | $d\,d$ | $d\,h$, $d\,\varphi$ | $O(\mathcal N^{-2})$ | $\mathcal NE$ |
| | | $h\,h$, $h\,\varphi$, $\varphi\,\varphi$ | $O(\mathcal N^{-5})$ | $\mathcal NE^2$ |
| $\frac12\mathcal N\sqrt gQ_{IJ}B^I_{ij}B^J_{ij}$ | $b\,b$ | $b\,h$, $b\,\varphi$ | $O(\mathcal N^{-2})$ | $\mathcal NB$ |
| | | $h\,h$, $h\,\varphi$, $\varphi\,\varphi$ | $O(\mathcal N^{-5})$ | $\mathcal NB^2$ |
| $\beta^i\mathcal D^j_IB^I_{ij}$ | $d\,b$ | none | | bilinear in $\mathcal D$ and $A$, free of $g$ and $X$ |
| $\frac14\mathcal NQ^{IJ}p_Xp_X/\sqrt g$ | $\varpi\,\varpi$ | none | | $\pi=0$ on the background |
| $\mathcal N\sqrt gQ(\nabla X,\nabla X)$ | $\nabla\varphi\,\nabla\varphi$ | $h\,\nabla\varphi$, $\varphi\,\nabla\varphi$ | $O(\mathcal N^{-1})$ | $\mathcal N\,dX$ |
| | | $h\,h$, $h\,\varphi$, $\varphi\,\varphi$ | $O(\mathcal N^{-3})$ | $\mathcal N\lvert dX\rvert^2$ |
| $p_X\beta(X)$ | $\varpi\,\beta(\varphi)$ | none | | bilinear in $p_X$ and $X$ |
| $-\lambda^I\nabla_i\mathcal D^i_I$ | none | none | | linear in $\mathcal D$, free of $g$ |
| $\frac18C_{IJK}\lambda^I\varepsilon BB$ | $b\wedge b$ | none | | next paragraph |

Products of $\mathrm{tr}\,p$ are treated with the kinetic part, where $\delta\mathrm{tr}K=0$ turns them into $K*h$ products. In the rows with $\nabla\varphi$ write $\nabla\varphi=(\nabla\varphi+2\varphi\,d\log\mathcal N)-2\varphi\,d\log\mathcal N$, a top and a low quantity with bounded coefficients. Every entry in the column of other products contains at least one low factor. Without $\varphi$ its coefficient is $O(\mathcal N^{-2})=o(\mathcal N)$, and with $\varphi$ it is $O(\mathcal N^{-1})$. So all these terms are compact by the criterion above."""+s[j:]
# 6
r("the solution satisfies (exact, part 4)",r"the solution satisfies (exact, part 4, where the system is derived twice: once in the slice form of $D_i$ with symbolic $p,s,u,v$, and once from the five-dimensional Killing spinor equation with $p',s',u',v'$ free, at random rational points)")
r("This uses the identity $2av+Uu=2sb$,",r"The second derivation in part 4 allows every perturbation of the spinors (eight complex functions) together with $S_1,S_2$ and also gives $S=0$. The displayed form uses the identity $2av+Uu=2sb$,")
open(p,'w').write(s)
E
python3 -I work/ed3.py && grep -n ';' out/proof.md | head; sed -n 78,92p out/proof.md | cut -c1-500; grep -n "compact \$K\$\|by Lemma 7" out/proof.md | cut -c1-160
````

### TOOL RESULT  2027-01-02T02:00:42

````
with arbitrary perturbations $\zeta$ of lapse, shift and potential. Define the energy
$$\mathcal E(u,v)=\tfrac12D^2\mathcal H_{\zeta_T}(u,v),\qquad\mathcal E(u)=\mathcal E(u,u).$$

**Norms.** For $s\in\mathbb R$ let $L^2_s$ have the norm $\int\mathcal N^s|\cdot|^2\sqrt g$, let $H^k_s$ be the corresponding Sobolev spaces with covariant derivatives, and let $H^{-1}_{-s}$ be the dual of $H^1_s$ under the $L^2$ pairing. $C_c^\infty(\Sigma)$ is dense in all of them. Put
$$\|u\|^2=\|h\|^2_{H^1_1}+\|p\|^2_{L^2_1}+\|a\|^2_{L^2_1}+\|da\|^2_{L^2_1}+\|d\|^2_{L^2_1}+\|\varpi\|^2_{L^2_1}+\|\varphi\|_*^2,$$
$$\|\varphi\|_*^2=\int\Big(\mathcal N\,|\nabla\varphi+2\varphi\,d\log\mathcal N|^2+\frac{\mathcal N}{1+(\log\mathcal N)^2}|\varphi|^2\Big)\sqrt g .$$
Let $\mathbf X$ be the completion of the smooth compactly supported $u$ in this norm. The twisted derivative is needed since the scalars have mass squared $-4$, so they fall off like $\mathcal N^{-2}$ (the source, with falloff $\mathcal N^{-2}\log\mathcal N$, has infinite norm). Modes with fixed sources have $h=O(\mathcal N^{-4})$, $a=O(\mathcal N^{-3})$, $\varphi=O(\mathcal N^{-2})$ in orthonormal frames and lie in $\mathbf X$. For $\varphi=\mathcal N^{-2}\chi$ with bounded $\chi$ and $d\chi=O(

The gauge parameters live in $\mathbf Z=H^1_{-1}$ (all three components). By (2.1) and the decay rates, $|\Omega(u,\gamma(\zeta))|\le C\|u\|\|\zeta\|_{\mathbf Z}$. So $\mathfrak c:\mathbf X\to\mathbf Z^*$ is bounded and (2.1) holds for all $u\in\mathbf X$, $\zeta\in\mathbf Z$. Also $\Omega$ is bounded on $\mathbf X$, because $\mathcal N$ is bounded below and $|\int\varpi\varphi|\le\|\varpi\|_{L^2_1}\|\varphi\|_{L^2_{-1}}$. Put
$$\mathbf X_0=\{u\in\mathbf X:\mathfrak c(u)=0\},\quad\mathbf W=\{\zeta\in\mathbf Z:\gamma(\zeta)\in\mathbf X\},\quad\mathbf Q=\mathbf X_0/\gamma(\mathbf W).$$

**Fluxes.** In $\mathbf X$ the perturbation $a^I$ is a global one-form, so $\int_{S^2}\delta F^I=0$. General perturbations also change the $N$ fluxes through the bolt. Let $\kappa(\rho)$ be a cutoff, $1$ near the bolt and $0$ for large $\rho$. The closed two-form $\varpi_0=d(\kappa\sigma_3)$ is smooth on $\Sigma$, compactly supported, invariant under $SU(2)_L\times U(1)_R$, and has nonzero integral over the bolt. Let $\hat{\mathbf X}=\mathbf X\oplus\mathrm{span}\{\omega_1,\dots,\omega_N\}$, wher

**Solutions.** A solution is a curve $u(T)\in\hat{\mathbf X}$ with $\mathfrak c(u)=0$ that satisfies (2.2) with $\zeta(T)\in\mathbf W$, and is differentiable in $T$ with $\dot u\in\mathbf X$. 

145:*Low terms.* Call $p,\nabla h,d,da,\varpi,\nabla\varphi+2\varphi\,d\log\mathcal N$ the top quantities (bounded in $L^2_1$) and $h,\varphi,a$ the low ones. A
237:*Step 1. Invariance.* $SU(2)_L\times U(1)_R$ acts on $\mathbf H$ by bounded operators, continuously, and preserves $\mathcal E$. So it acts smoothly on the
````

### TOOL CALL Bash  2027-01-02T02:01:13

````
command:
cd /WORK; head -2 /SCRATCH/task-output | cut -c1-100; grep -a -o "^ *[0-9]* [0-9]*$" /SCRATCH/task-output | head -2; grep -a -i "spinors\|thesis" /SCRATCH/task-output | cut -c1-300 | head -4
cat > work/ed4.py <<'E'
import json,subprocess
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
now=subprocess.check_output(['date','-u','+%Y-%m-%d %H:%M']).decode().strip()
# README
p='out/README.md';s=open(p).read()
s=sub(s,"# Uniform bound for the coupled linear perturbations of the Durgut-Kunduri solitons","# No amplification: coupled linear perturbations of all Durgut-Kunduri AdS5 solitons stay uniformly bounded")
s=sub(s,"any $C_{IJK}$ with the symmetric space condition and positive kinetic matrix $Q_{IJ}$, any charges","any $C_{IJK}$ with the symmetric space condition and an AdS$_5$ vacuum without ghosts, any charges")
s=sub(s,"No derivatives are lost and no symmetry is assumed.\n","""No derivatives are lost and no symmetry is assumed.

**The one hypothesis on the theory.** The kinetic matrix $Q_{IJ}$ must be positive definite in the vacuum, $X^I=\\bar X^I$. It is then positive definite along every soliton (`proof.md`, Lemma 0). For $U(1)^3$ supergravity this is automatic. It does not follow from $C_{IJK}\\ge0$ and $q_I>0$ alone. `proof.md` gives a theory with these properties that has a ghost already in the vacuum.
""")
s=sub(s,"The algebra is checked exactly.","The algebra is checked exactly. The zero-mode equations are derived twice, by two different programs inside `verify.py`.")
s=sub(s,"Three negative controls are included: wrong Chern-Simons sign (twice) and reversed extrinsic curvature.","Four negative controls are included: wrong Chern-Simons sign (twice), reversed extrinsic curvature, and reversed rotation in the second derivation of the zero-mode equations.")
open(p,'w').write(s)
# summary.json
p='out/summary.json';d=json.load(open(p))
d['result']=sub(d['result'],"any $C_{IJK}$ with the symmetric space condition and positive kinetic matrix, all charges","any $C_{IJK}$ with the symmetric space condition and a ghost-free AdS$_5$ vacuum, all charges")
d['notes'][1]="Hypotheses: smooth soliton (alpha_0=alpha_1, q_I>0), kinetic matrix Q_IJ positive definite in the AdS5 vacuum (then it is positive along the whole soliton, automatic for U(1)^3), fixed boundary sources, gauge parameters that vanish at infinity, finite-energy data that satisfy the linearized constraints."
d['notes'].insert(2,"C_IJK>=0 and q_I>0 alone do not imply the kinetic hypothesis. proof.md gives a three-vector example with a ghost already in the vacuum. Such theories are excluded.")
d['checker_note']="verify.py checks the spinor identity, the Killing spinors, the decay rates and the zero-mode algebra (derived twice, in slice form and in five-dimensional form) in exact arithmetic, with negative controls, and tests the energy formula in two symmetric sectors with separate code. The functional analysis (coercivity, positivity by density, kernel reduction, uniform bound) is a written proof in proof.md."
d['sources'].append("hep-th/0002230, Holographic Reconstruction of Spacetime and Renormalization in the AdS/CFT Correspondence, https://arxiv.org/abs/hep-th/0002230, (1.1), (1.2) and section 5.1, asymptotic expansion used to state the fixed-source condition")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
# sources
p='out/sources.md';L=open(p).read().rstrip('\n').split('\n')
t=[l for l in L if l.startswith('- Durgut, doctoral thesis')]; assert len(t)==1; L.remove(t[0])
L+=["- arXiv:hep-th/0002230, https://arxiv.org/abs/hep-th/0002230. Equations (1.1) and (1.2) with the text below them, and the start of section 5.1. Radial expansion of the metric and of scalars, used to state the fixed-source condition.",
"- Rallabhandi, doctoral thesis, https://virinchirallabhandi.github.io/pdfs/PhDThesis.pdf. Downloaded and searched by keyword only, with a simple text extractor. No hit for second variation, canonical energy, vector multiplet, evanescent or linear stability.",
"","# Not opened","- Durgut, doctoral thesis, Memorial University 2023, https://research.library.mun.ca/16110. The download failed. Only the abstract shown by a web search was seen. Nothing in the proof uses it."]
open(p,'w').write('\n'.join(L)+'\n')
# log
p='out/log.md';L=open(p).read().rstrip('\n').split('\n'); i=[k for k,l in enumerate(L) if '(approximate)' in l]; assert len(i)==2 and i[1]==i[0]+1
L[i[0]:i[1]+1]=["- 2027-01-02 00:57 UTC. Chose the energy space and the average of two opposite supersymmetric energies. One supersymmetric energy alone is a dead end, because it degenerates on the evanescent ergosurface.",
"- 2027-01-02 01:00 UTC. The off-shell spinor identity closes for general C_IJK.",
"- 2027-01-02 01:03 UTC. Found the Killing spinor doublet, after the correction of a gauge term in the test code.",
"- 2027-01-02 01:13 UTC. Weight-zero and weight-one equations of the kernel solved.",
"- 2027-01-02 01:16 UTC. Wrote verify.py. The first run failed in three parts: an adjoint relation that needs trace-free extrinsic curvature, a wrong prefactor of a determinant and a wrong expected limit. All were corrected after a new derivation by 01:22 UTC."]
L+=["- 2027-01-02 01:52 UTC. Started the revision after an independent reading, which found no failing step and nine points to improve. Public issue search repeated, no issue on this problem.",
"- 2027-01-02 01:55 UTC. Kinetic matrix: positivity in the vacuum is enough, because the matrix is invertible along the soliton (new Lemma 0). Positivity does not follow from nonnegative C_IJK and positive charges. An explicit theory shows this. Both checked in verify.py, part 3.",
"- 2027-01-02 01:56 UTC. Second derivation of the zero-mode equations from the five-dimensional Killing spinor equation. A first version failed because it left out the T-dependence of the spinors in the gauge used. With a free T-frequency the system has a unique solution, it confirms (6.3), the gaugino relation and the weight-one equation. Added to verify.py, part 4, with a negative control.",
f"- {now} UTC. Revised proof.md: table of all terms in Proposition 9, value of the Chern-Simons constant in the symplectic form, definition of fixed sources with a reference, full gradient bound in Lemma 7 and its use in Proposition 14, weaker hypothesis in Lemma 4. Corrected the times of earlier entries of this log and the list of sources. Updated README.md and summary.json."]
open(p,'w').write('\n'.join(L)+'\n')
E
python3 -I work/ed4.py
cd out; (time python3 -I verify.py > check_output.txt 2>&1; echo exit $?) 2>&1 | grep "real\|exit"; grep -c PASS check_output.txt; grep "BAD\|FAIL\|CLAIM" check_output.txt | cut -c1-120
````

### TOOL RESULT  2027-01-02T02:02:14

````
1189: ### 5.1 Dirichlet boundary problem for scalar fields in a fixed
 1190: gravitational background
151 442358
A tale of spinors and positive energy theorems Virinchi Rallabhandi Doctor of Philosophy April 2026    Declaration I declare that this thesis was composed by myself and that the work contained therein is my own, except where explicitly stated otherwise in the text. This work has not been submitted f
real	1m1.020s
exit 0
6
CLAIM 1: PASS  off-shell Witten-Nester identity with vector multiplets, for all C_IJK (exact)  [1s]
CLAIM 2: PASS  two Killing spinors, d_T timelike, for every soliton of the family (exact)  [11s]
CLAIM 3: PASS  decay rates and constants used in the coercivity proof (exact, the estimate itself is proved in proof.md)
CLAIM 4: PASS  algebra of the zero modes and the nonzero symplectic pairing (exact, the reduction to it is proved in pro
CLAIM 5: PASS  consistency tests of the energy formula behind the theorem (the uniform bound itself is proved in proof.m
ALL CLAIMS PASS
````

### TOOL CALL Bash  2027-01-02T02:02:24

````
command:
cd /WORK/out; python3 -I - <<'E'
import json,sys
sys.path.insert(0,'.'); import verify as v
print('control pivots',v.independent_zero_modes(1,5,-1)[1],'seed 77:',v.independent_zero_modes(2,77)[0])
p='sources.md';s=open(p).read(); s=s.replace('- Rallabhandi, doctoral thesis, https','- Rallabhandi, A tale of spinors and positive energy theorems, doctoral thesis, April 2026, https'); open(p,'w').write(s)
p='README.md';s=open(p).read(); a="hep-th/0701115 argues for semi-classical stability of supersymmetric strings with a Witten-Nester argument. hep-th/0611111 and arXiv:1201.0463 contain related energy methods."
assert a in s; s=s.replace(a,"hep-th/0611111 (section 4) and hep-th/0701115 are the closest in method: Witten-Nester positivity as a stability argument for a supersymmetric background (D-term strings). They give no norm, no coercivity and no kernel. arXiv:1201.0463 is the canonical energy method."); open(p,'w').write(s)
d=json.load(open('summary.json')); d['notes']=[n+(" In method the closest are hep-th/0611111 section 4 and hep-th/0701115 (Witten-Nester positivity as a stability argument for D-term strings, without norm, coercivity or kernel)." if n.startswith('Closest earlier') else '') for n in d['notes']]
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False); print(len(d['title']),d['setup field'],d['result'].count('. ')+1, ';' in json.dumps(d))
E
rm -rf __pycache__; grep -n ';' README.md proof.md log.md sources.md | head -3; grep -rn -i "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes\.md\|notes_review\.md\|list_issues\.py\|list_citing\.py\|[setup file]\|user\|approximate" . | cut -c1-120 | head; python3 -I /TOOLS/list_issues.py PC-7537 | tail -1
cat >> ../notes.md <<'E'

## Revision after review (02:0x UTC): all 9 points handled
1 Lemma 0 + ghost example (part 3). 2 table in Prop 9. 3 c_0=1. 4 fixed sources defined, hep-th/0002230. 5 Lemma 7 full gradient, used in step 1. 6 second 5D derivation (part 4). 7 log times, sources "Not opened". 8 README title. 9 Lemma 4 v_inf>1/4.
E
ls; sed -n 4,9p README.md | cut -c1-300
````

### TOOL RESULT  2027-01-02T02:02:26

````
control pivots (0, 1, 2, 3, 4, 5, 6) seed 77: True
105 [setup value] 8 False
0 issue(s) name PC-7537
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

**Theorem.** Take any smooth supersymmetric multicharge soliton of arXiv:2111.06831 (any number $N$ of vectors, any $C_{IJK}$ with the symmetric space condition and an AdS$_5$ vacuum without ghosts, any charges $q_I>0$ with $\alpha_0=\alpha_1$). Consider all finite-energy perturbations of metric, ga
$$\|[u(T)]\|\le C\,\|[u(0)]\|\quad\text{for all }T\in\mathbb R,$$
with $C$ depending only on the background. The norm is a weighted $H^1\times L^2$ norm that is nondegenerate everywhere, also on the evanescent ergosurface. The same bound holds after the further quotient by stationary variations of the parameters. No derivatives are lost and no symmetry is assumed.

**The one hypothesis on the theory.** The kinetic matrix $Q_{IJ}$ must be positive definite in the vacuum, $X^I=\bar X^I$. It is then positive definite along every soliton (`proof.md`, Lemma 0). For $U(1)^3$ supergravity this is automatic. It does not follow from $C_{IJK}\ge0$ and $q_I>0$ alone. `pr
````

## ASSISTANT  2027-01-02T02:02:32

All nine points in `notes_review.md` are fixed. The checker ran again with exit code 0 and all five claims pass. `check_output.txt` holds that run. The answer is unchanged: a uniform bound, no amplification.

1. **Kinetic matrix:** the hypothesis is now only that the AdS5 vacuum has no ghosts. A new Lemma 0 shows that this gives positivity along the whole soliton. Nonnegative `C_IJK` and positive charges alone are not enough, and `proof.md` gives an explicit counterexample, checked exactly.
2. **Proposition 9:** a table now lists every term of the energy with its decay rate and the reason for it.
3. **Chern-Simons constant:** its value in the symplectic form is now given, `c_0 = 1`, with the derivation.
4. **Fixed sources:** they are now defined in radial gauge, with hep-th/0002230 cited for the expansion.
5. **Gradient of the potentials:** Lemma 7 now bounds the full gradient, and step 1 of Proposition 14 uses it.
6. **Kernel computation:** `verify.py` now derives the zero-mode equations a second time, from the five-dimensional Killing spinor equation. This uses exact arithmetic at random rational points and has its own negative control. It confirms the first derivation.
7. **Log and sources:** the approximate log times are replaced by times from the session record. Durgut's thesis is now listed as not opened. Rallabhandi's thesis is added as searched by keyword only.
8. **README title:** it now starts with the answer.
9. **Lemma 4:** the hypothesis is weakened to what the proof uses.

`README.md`, `summary.json`, `sources.md` and `log.md` are updated to match. The public issue search still shows no issue on this problem. The coercivity, positivity and kernel reduction still rest on the written proof, and the deliverables say so.

Done.
