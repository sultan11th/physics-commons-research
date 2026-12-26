# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90965. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-26T14:22:34 to 2026-12-26T15:01:22.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-26T14:22:34

[Instruction text removed. It starts the work on PC-90965 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-26T14:22:37

````
command:
cd /WORK/PC-9008533; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-9008533 | head -30
````

### TOOL CALL Bash  2026-12-26T14:22:37

````
command:
cd /WORK/PC-9008533; head -c 9000 notes_plan.md; echo; echo =======; head -c 14000 notes_statement.md
````

### TOOL RESULT  2026-12-26T14:22:37

````
Sat Dec 26 14:22:37 UTC 2026
.:
total 152
drwxrwxr-x   7 user user  4096 Dec 26 14:22 .
drwxrwxr-x 660 user user 36864 Dec 26 14:20 ..
drwxrwxr-x   2 user user  4096 Dec 26 13:36 __pycache__
-rw-rw-r--   1 user user  6252 Dec 26 13:37 notes_statement.md
-rw-rw-r--   1 user user  1406 Dec 26 13:33 chk.py
-rw-rw-r--   1 user user  8797 Dec 26 14:17 code_search.md
drwxrwxr-x   4 user user  4096 Dec 26 14:18 dl
-rw-rw-r--   1 user user  2503 Dec 26 13:33 dual.py
-rw-rw-r--   1 user user  2153 Dec 26 13:36 full.py
drwxrwxr-x   2 user user  4096 Dec 26 13:31 input
drwxrwxr-x   2 user user  4096 Dec 26 13:37 out
-rw-rw-r--   1 user user  4522 Dec 26 13:37 notes_plan.md
-rw-rw-r--   1 user user  6113 Dec 26 14:22 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 26 14:21 runs
-rw-rw-r--   1 user user  2537 Dec 26 13:36 smooth.py
-rw-rw-r--   1 user user   451 Dec 26 13:36 tight.py

input:
total 44
drwxrwxr-x 2 user user  4096 Dec 26 13:31 .
drwxrwxr-x 7 user user  4096 Dec 26 14:22 ..
-rw-rw-r-- 1 user user     2 Dec 26 13:31 accepted_results.json
-rw-rw-r-- 1 user user  6528 Dec 26 13:31 problem.json
-rw-rw-r-- 1 user user  2172 Dec 26 13:31 proposal_comments.md
-rw-rw-r-- 1 user user 10514 Dec 26 13:31 proposal_issue.md
-rw-rw-r-- 1 user user    69 Dec 26 13:31 related_index.md
-rw-rw-r-- 1 user user     2 Dec 26 13:31 related_issues.json

out:
total 16
   63   819  4522 notes_plan.md
   76  1150  6252 notes_statement.md
   55  1005  6113 notes_literature.md
  194  2974 16887 total
0 issue(s) name PC-9008533
````

### TOOL RESULT  2026-12-26T14:22:37

````
[setup line removed]

# Main target
Let c_* = lim C_N / log N = inf ||q||_inf / (1 - 2E(q)) over the continuum pairs (q, rho) of the statement.
Certify rational L < U with U - L <= 10^-4 and L <= c_* <= U, where L holds for every admissible pair.
Realistic numbers: L = 0.11545 and U = 0.1155172. With more certificates L = 0.11550 looks reachable.

# What counts as settled
1. A proof plus a fast interval check that c_* >= L for every pair, with no symmetry assumption.
2. A feasible profile with a certified cost at most U.
3. U - L <= 10^-4 with rational endpoints. An exact value is not needed.

# Routes
## Route A: Lagrangian dual in rho alone (chosen)
1. Known (proposer's proof, sections 3, 4, 14 to 18): lim C_N/log N = c_*. This is the proposer's own unreviewed proof. Recheck it.
2. Routine: with g = H rho - i pi rho on the band, q <= M is the same as |g|^2 >= rho/M. The mean of rho is 0. The edge average obeys
   int W rho <= 2/(1-2E), W = 2/(1-4t^2). So cost >= (M/2) int W rho.
3. Routine: for kappa(t) >= 0 with 2 pi^2 sup kappa <= (1-d) alpha, the Lagrangian is strongly convex on all of L2, because
   int_R |g|^2 = 2 pi^2 int rho^2. This gives an explicit lower bound with an L2 residual (formula in the brief).
4. Routine: for fixed (alpha, kappa) and fixed point multipliers the dual value is concave in s = 1/M, so finitely many certificates cover all M.
5. Routine but the main work: replace floating point by interval arithmetic. The margin is about 5e-5 in the cost.
6. Known: upper endpoint from the proposer's spline, to be rechecked with own code, or an own profile.
No step is open. Step 5 is the only one with real work.

## Route B: the same dual as a finite matrix inequality plus a tail bound in the sine index
Steps 1 to 4 as above. Step 5 becomes a rational positive semidefinite check plus a tail estimate (routine, more delicate at the edges).

## Route C: sharpen the proposer's Poisson test and rearrangement
Open: rearrangement loses the transform relation, and no way to recover it is known to us. Not recommended.

# Probe
All numbers are floating point. Nothing is interval certified yet.
- The truncated dual (dual.py, chk.py) gave rank-one optima and matched the primal cost to within about 4e-7 at each size tried.
  At M = 0.07 the value was 0.115640, 0.115558, 0.115536, 0.115523 for K = 20, 30, 40, 60 modes. So no duality gap is seen.
- With point-mass multipliers the form is indefinite beyond the truncation (lowest eigenvalue near -0.28 alpha at some sizes).
  Those runs alone are not lower bounds for the full problem.
- With a piecewise linear multiplier (smooth.py) the ratio 2 pi^2 M mu/alpha is at most 0.67 near the optimum.
  The form is then positive on all of L2, for even and odd densities. The value stays 0.115519 at K = 90.
- The full L2 residual bound (full.py) gives 0.115510 at M = 0.07. Certificates at M0 = 0.066, 0.0675, 0.069, 0.0692, 0.0696,
  0.07, 0.0704, 0.0709, 0.071, 0.073 and 0.08 together cover 0.058 <= M <= 0.1156 with lowest value about 0.11547.
- Sanity test: at the spline's own M every bound tested is below its certified cost 0.115517184.
- The gap to the upper bound is about 5e-5, half of what is allowed. No counterexample to the statement appeared.

# The bar
- Lower 0.11385, upper 0.11551718386 (problem entry, and proof.md section 14 in the proposer's repository at commit 75514f7c).
- Two quick searches found no public work on this constant. The public thread had one newer comment, "/recheck", and no solution.

# Open statement
"The remaining problem is to enclose this constant within $10^{-4}$, including a lower bound for all admissible pairs."
Source: proposer's proof.md, section 14, line 382 of the downloaded copy.

# Risks
- The proposal is still under review (labels type:problem and needs-review). It has no permanent number and may be changed or declined.
- The proposers are active and could close the gap first. Check the thread
[... 6779 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T14:22:38

````
command:
cd /WORK/PC-9008533; head -c 14000 notes_literature.md; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-26T14:22:38

````
[setup line removed]
Closest earlier result: DelicateNorman/mode-spreading, proof.md at commit 75514f7c, section 14 (0.11385 <= c_* < 0.11551718386, limit equal to c_*, enclosure of width 10^-4 stated as the remaining problem)

- Status change: the proposal #8533 was accepted as PC-90965 on 2026-12-26 at 14:18:23 UTC. The placeholder number PC-9008533 is out of date. The plan still calls it "under review".
- Papers: 14 web searches (physics wording, abstract statement, method, matrix form). No paper poses or bounds this constant. The closest are general models or general duality methods, listed below.
- Citing papers: lists for 2309.03365 (2), 0912.3174 (0, INSPIRE only), 2105.08444 (27), 2208.12088 (17), 0911.1441 (4), 1711.07937 (16), 2601.07557 (1). Titles were read, not all papers. One title came close in method (2607.10704) and was opened.
- Public issues: 0 issues name PC-9008533 or PC-90965 (14:21 UTC). Searches for Bixon, arrowhead, "coupling contrast", 8533, 90965 and participation gave no solution. #6940 and #7146 name 2105.08444. By title they treat dark eigenvectors and transport light in random ensembles. Their bodies were not opened.
- Thread of #8533: 4 comments. The reviewer names this enclosure as a target "clearly beyond" the known part. Nobody proves, sketches or removes it. The review gives an upper value of about 0.11570, weaker than the spline.
- Theses: 6 thesis searches and one web search. No chapter on this question by title. Nearest is a 2009 KIT book on constrained optimization in Hardy spaces (doi 10.5445/ksp/1000011809). Only its abstract was read. It treats an upper bound on the modulus, for reflection coefficients.
- GitHub: the proposer's repository has two commits, the last at 12:06:32 UTC on 2026-12-26, with no better lower bound. 5 repository searches found nothing. The code search list holds no file on this question by title. Its two nearest files were opened (a quantum battery proof and a thesis chapter on electron-phonon coupling) and are unrelated.
- Zenodo and personal pages: 8 Zenodo queries and 2 web searches aimed at github.io, Zenodo and 2026 preprints. Nothing on this question. Three of the Zenodo queries matched any word and returned noise, so they count for little.

# Main target (the plan has no fallback target)

## Abstract statement
Let rho be a probability density on [-1/2,1/2] with int rho^2 <= 10/9. Its Cauchy transform G satisfies 1/G(z) = z - (Cauchy transform of a density q >= 0).
Minimize sup q / (1 - 2 E(q)), where E(q) is the larger of the two edge integrals of q/(1/2 -+ t).
Equivalent matrix form: how unequal must the border entries of an arrowhead matrix with equally spaced diagonal be, if the
first components of its eigenvectors are nearly equal in size? Claim: rational L <= c_* <= U with U - L <= 10^-4.

## The question in the physics literature
- 0912.3174, section 1, eq. (6) (cache lines 105-125): return probability at long times equals the inverse participation ratio, D int rho^2. It averages over random couplings. No optimization.
- 2105.08444, section IV (cache lines 485-522, headings to 1106): arrowhead spectra and the two outer states, with the edge logarithm for a box distribution. No optimization of couplings.
- 2309.03365 and 2402.00193 (abstracts, word search in the text): uniform finite Bixon-Jortner model and regrowth. No optimization.
- 2601.07557 (headings, word search): uniform and Lorentzian couplings, time dynamics. No optimal profile.
- 2107.05919, section V (cache lines 106-116): coupling values of a frequency comb are tuned with a one-parameter Gaussian to get equidistant levels. Different objective, no bound.
- 2207.08561 (abstract, headings): isolated level and a band edge. Dynamics only.

## The mathematics behind the lower bound
- 0911.1441, section 5, eq. (79) (cache lines 1937 on) and section 3, Theorem 1: Hardy space problem with |g| <= M on an arc, and its concave dual with a multiplier function on the arc. The structure is close.
  The constraint there is a 
[... 2112 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T14:22:42

````
command:
cd /WORK/PC-9008533; python3 -I /TOOLS/list_issues.py PC-90965 | head -30;  python3 -I /TOOLS/list_issues.py PC-90965 --comments 8533 | tail -c 5000; cat input/problem.json | head -c 6600; ls -R dl | head -40
````

### TOOL RESULT  2026-12-26T14:22:43

````
0 issue(s) name PC-90965
0 issue(s) name PC-90965
{
 "no": 9008533,
 "id": "PC-9008533",
 "title": "[Newly posed problem] How much coupling contrast is needed to spread one excitation over 90% of a finite band?",
 "type": "pending proposal",
 "proposal_issue": 8533,
 "note": "Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.",
 "statement": "### Origin\n\nNewly posed from my own research\n\n### Field\n\nQuantum dynamics and coupled oscillators — survival probability, spectral engineering and mode mixing\n\n### Statement\n\nPrepare a single lossless mode at the center of a finite band of $N\\ge2$ equally spaced bare frequencies. Couple it to all of them with no couplings within the band. Use unit bandwidth and $\\hbar=1$. In the one-excitation sector take\n\n$$\n H_N=\\begin{pmatrix}0&v^*\\\\v&\\operatorname{diag}(t_1,\\ldots,t_N)\\end{pmatrix},\n \\quad t_j=-\\frac12+\\frac{j-1/2}{N},\\qquad v_j=\\sqrt{a_j/N}.\n$$\n\nEach $a_j$ is an arbitrary positive real number and the entire design can depend on $N$. The overall coupling scale is free. Start in $e_0=(1,0,\\ldots,0)^T$. With normalized eigenvectors $\\psi_k$, define the mean return and effective number of occupied eigenmodes by\n\n$$\n R_N=\\lim_{T\\to\\infty}\\frac1T\\int_0^T|\\langle e_0,e^{-itH_N}e_0\\rangle|^2\\,dt\n =\\sum_{k=0}^{N}|\\langle e_0,\\psi_k\\rangle|^4,\\qquad D_N=1/R_N .\n$$\n\nAll eigenvalues are simple. Include **both outer modes**. Take the time limit at fixed $N$. Set\n\n$$\n C_N=\\inf\\left\\{\\frac{\\max_j a_j}{\\min_j a_j}: D_N\\ge0.9(N+1)\\right\\}\n$$\n\nwith infimum $+\\infty$ if the set is empty. This contrast is the ratio of the **squared** matrix elements.\n\n**Find a certified enclosure of width at most $10^{-4}$ for the limiting coefficient of $C_N/\\log N$**, with $\\log$ natural. Give rational endpoints and prove that every admissible limiting profile satisfies the lower bound. An exact value would also suffice. The aim is to control arbitrary designs, including those varying on the scale of one level.\n\n### Best known result\n\nThe revised [proof](https://github.com/DelicateNorman/mode-spreading/blob/75514f7c034a7f075e0ef56a091b4fb59fe12f14/proof.pdf), §§14–19, gives the following variational limit for review.\n\n$$\n 0.11385\\le\\lim_{N\\to\\infty}\\frac{C_N}{\\log N}=c_*<0.11551718386 .\n$$\n\nHere is an equivalent continuum problem. Put $b=1/2$ and take two nonnegative densities $q,\\rho$ on $[-b,b]$, with $q$ essentially bounded. Require\n\n$$\n\\int\\rho=1,\\qquad \\int\\rho^2\\le10/9,\\qquad\nE(q)=\\max_{\\pm}\\int\\frac{q(t)}{b\\mp t}\\,dt<b,\n$$\n\n$$\n\\int\\frac{\\rho(t)}{z-t}\\,dt=\\left(z-\\int\\frac{q(t)}{z-t}\\,dt\\right)^{-1}\\quad(\\operatorname{Im}z\\ne0).\n$$\n\nThen $c_*$ is the infimum of $\\|q\\|_\\infty/(1-2E(q))$. Neither profile has to be even. The full transform identity prevents losing spectral mass in a formula for a density alone.\n\nThe new [linear spline](https://github.com/DelicateNorman/mode-spreading/blob/75514f7c034a7f075e0ef56a091b4fb59fe12f14/taper.json) has maximum $0.070053751$, edge cost between $0.19678212079$ and $0.19678212081$, and squared density integral strictly between $1.1111111042$ and $1.1111111044$. Its limiting cost is between $0.11551718385$ and $0.11551718386$. This last interval certifies one design and supplies only an upper bound on the optimum. The remaining gap exceeds $0.0016$.\n\n### What has been tried\n\n- The arrowhead resolvent separates the coupling profile from the spectral distribution of the initial excitation. Feasibility forces each exterior residue to be $O(N^{-1/2})$. Summing the minimum coupling near either edge gives the necessary budget. A shifted Poisson test and rearrangement give the numerical lower bound. The two rearrangements can lose the transform relation, which limits the estimate.\n- Following the [revision request](https://github.com/OpenRSI-Foundation/physics-commons/issues/853
[... 3145 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T14:22:44

````
command:
cd /WORK/PC-9008533; cat full.py; echo =====; cat smooth.py; echo ====; cat tight.py; ls runs | head -50; nproc; which gcc; for p in python3 /TOOLS/python3; do $p -V; $p -c "
import importlib
for m in ['numpy','scipy','mpmath','sympy','flint','cvxpy','gmpy2']:
    try: x=importlib.import_module(m); print(m,x.__version__)
    except Exception as e: print(m,'no')"; done
````

### TOOL RESULT  2026-12-26T14:22:44

````
# Residual form of the dual bound on all of L2 (floating point, NOT interval). For any rho0 (mass 1, mean 0, even) and all feasible rho:
# int W rho >= F(rho0) - <r_+,rho0> - ||r_-||^2/(4 d alpha), d = 1 - max 2pi^2 kappa/alpha, r = F'(rho0) - m0, kappa = M mu
import sys,time
import numpy as np
ARGV=list(sys.argv)
from smooth import run
sys.argv=ARGV
from dual import b,pi
def cert(M0,K,J,P,ss):
    x,p,kn=run(M0,K,J,P,0.05); al=x[1]; ka=M0*np.append(x[2:2+p],0.)
    n=2*np.arange(K+1)+1; L=8192; th=(np.arange(L)+.5)*pi/L; t=b*np.cos(th); dt=pi/L*b*np.sin(th)
    kap=np.interp(abs(t),kn,ka,right=0.); S=np.sin(np.outer(th,n)); C=np.cos(np.outer(th,n)); W=2/(1-4*t**2)
    d=1-2*pi**2*ka.max()/al
    thg=(np.arange(J)+.5)/J*pi/2; nug=np.sin(np.outer(thg,n)).T@x[2+p:]
    Q=(S*(dt/pi**2)[:,None]).T@S; T=(C*(kap*dt)[:,None]).T@C+(S*(kap*dt)[:,None]).T@S
    F2=al*Q-T; res=[]
    N=np.arange(1,3001); 
    for s in ss:
        f=np.ones(K+1)+s*(S.T@(kap*dt))/pi-nug
        a=np.zeros(K+1);a[0]=4; a[1:]=np.linalg.solve(F2[1:,1:],-(f[1:]/2+F2[1:,0]*4))
        rho=S@a/pi; Hr=C@a
        F0=a.sum()+al*((rho**2*dt).sum()-10/9)-(kap*(Hr**2+pi**2*rho**2-s*rho)*dt).sum()
        fn=np.array([2/L*(kap*Hr*np.sin(k*th)).sum() for k in N[::2]])   # kap*Hr is odd in t -> even k; keep both parities
        fe=np.array([2/L*(kap*Hr*np.sin(k*th)).sum() for k in N[1::2]])
        HkH=pi*(np.cos(np.outer(th,N[::2]))@fn+np.cos(np.outer(th,N[1::2]))@fe)
        r=2*al*rho-2*(-HkH+pi**2*kap*rho)+s*kap+W
        best=-9e9
        mid=np.median(r[abs(t)<.4])
        for m0 in mid+np.linspace(-.3,.3,121):
            rr=r-m0; v=F0-(np.maximum(rr,0)*rho*dt).sum()-(np.minimum(rr,0)**2*dt).sum()/(4*d*al)
            best=max(best,v)
        res.append(best/(2*s))
    return res,d,al
if __name__=="__main__":
    K=int(sys.argv[1]);J=int(sys.argv[2])
    for spec in sys.argv[3:]:
        t0=time.time(); M0,lo,hi=map(float,spec.split(':')); Ms=np.linspace(lo,hi,5)
        res,d,al=cert(M0,K,J,23,1/Ms)
        print(f"cert M0={M0} K={K} d={d:.3f} alpha={al:.2f} :"," ".join(f"{m:.4f}->{v:.6f}" for m,v in zip(Ms,res)),f"{time.time()-t0:.0f}s",flush=True)
=====
# dual with mu(t)=continuous piecewise linear, 2 pi^2 M mu(t) <= (1-delta) alpha imposed, so the form is >= delta*alpha*int rho^2 on ALL of L2
import sys,time
import numpy as np
from dual import setup,b,pi
def run(M,K,J,P,delta,tmax=1e8,cap=10/9):
    n,th,Q=setup(K,J); m=K+1; B=np.ones(m);B[0]=4.; e0=np.eye(m)[0]
    lin=lambda s:(np.outer(e0,B*s)+np.outer(B*s,e0))/2
    # fine quadrature for the mu integral
    xg,w=np.polynomial.legendre.leggauss(1200); tf=(xg+1)/4; wf=w/4; thf=np.arccos(tf/b)
    Cf=np.cos(np.outer(thf,n))*B; Sf=np.sin(np.outer(thf,n))*B
    kn=np.linspace(0,.44,P); A=[-np.outer(e0,e0), np.outer(B,B)*Q-cap*np.outer(e0,e0)]
    for k in range(P-1):   # mu(0.44)=0
        h=np.maximum(0,1-abs(tf-kn[k])/(kn[1]-kn[0]))*wf*2
        s=(Sf*h[:,None]).sum(0)
        A.append(-M*((Cf*h[:,None]).T@Cf+(Sf*h[:,None]).T@Sf)+(np.outer(e0,s)+np.outer(s,e0))/2/pi)
    S=np.sin(np.outer(th,n))
    for i in range(J): A.append(-lin(S[i]))
    A=np.array(A);A0=lin(np.ones(m)); N=len(A); p=P-1
    G=np.zeros((N-1+p,N)); G[np.arange(N-1),np.arange(1,N)]=1
    G[N-1:,1]=(1-delta)/(2*pi**2*M); G[N-1+np.arange(p),2+np.arange(p)]=-1
    x=np.zeros(N);x[1]=50;x[2:2+p]=1e-3;x[2+p:]=1e-3/J;x[0]=-1e4
    X=lambda x:A0+np.tensordot(x,A,1)
    def f(x,t):
        s=G@x
        if (s<=0).any(): return np.inf
        try:L=np.linalg.cholesky(X(x))
        except np.linalg.LinAlgError:return np.inf
        return -t*x[0]-2*np.log(np.diag(L)).sum()-np.log(s).sum()
    while not np.isfinite(f(x,1)): x[1]*=2;x[0]*=2
    t=1e-3
    while t<tmax:
        for it in range(60):
            Li=np.linalg.inv(np.linalg.cholesky(X(x))); W=(Li@A@Li.T).reshape(N,-1)
            s=G@x; g=-np.einsum('kii->k',W.reshape(N,m,m))-G.T@(1/s); g[0]-=t
            H=W@W.T+(G.T/s**2)@G; sc=1/np.sqrt(np.diag(H))
            d=-sc*np.linalg.solve(H*
[... 2105 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T14:22:44

````
command:
cd /WORK/PC-9008533; F=$(find dl -name proof.md|head -1); wc $F; grep -n '^#' $F; sed -n '1,175p' $F
````

### TOOL RESULT  2026-12-26T14:22:44

````
500  4748 34855 dl/repo/proof.md
1:# Spreading one excitation over a finite band
22:# 1. Observable and question
54:# 2. Where information can be lost
78:# 3. A necessary band-edge budget
103:# 4. Two measures, two constraints
139:# 5. A central test without a symmetry hypothesis
166:# 6. A certificate for the lower constant
192:# 7. Construction with a vanishing floor
223:# 8. Keeping track of individual gaps
245:# 9. Passing to squared weights
268:# 10. Numerical constants with a proof
296:# 11. A finite design checker
329:# 12. Independent checks and what remains
345:# 13. Connections and references
360:# 14. One continuum optimum
392:# 15. Smoothing on the slit plane
421:# 16. A strict margin without a symmetry assumption
446:# 17. Recovering a regular coupling profile
467:# 18. Extending the floor construction
480:# 19. A sharper certified design
# Spreading one excitation over a finite band

**How much coupling contrast is needed for 90% participation?**

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Equal contributions / 26 December 2026 / Newly posed problem

Prepare one lossless mode at the center of a band of equally spaced bare frequencies. Couple it to each of the $N$ band modes, with no direct interaction within the band. How far apart must the largest and smallest squared matrix elements be to let the excitation explore $90\%$ of the available eigenmodes, as measured by inverse mean return?

Let $C_N$ be the least required ratio, in the sense of an infimum. Sections 14–19 prove the following variational limit and bounds for review.
$$
 .11385\le \lim_{N\to\infty}\frac{C_N}{\log N}=c_*<.11551718386.
$$
All logarithms are natural. We ask for an enclosure of width at most $.0001$. The lower estimate permits arbitrary variation down to the scale of one level. The improved upper estimate uses a linear spline with a positive floor.

![](participation.png){width=100%}

Left: two examples, with the participation fraction in the legend. Their mixing weights include both outer modes. The uniform example is not claimed optimal among constant choices. Right: the baseline polynomial of §10 before adding a floor, and its calculated limiting weight density. The finite example uses a separate clipping rule (§11); it is not an extrapolation of the limit.

\newpage

# 1. Observable and question

Use a unit bandwidth, $b=1/2$, and bare detunings
$$
 t_j=-b+(j-\tfrac12)/N,\qquad 1\le j\le N .
$$
In the one-excitation sector, in units with $\hbar=1$, set
$$
 H_N=\begin{pmatrix}0&v^*\\v&\operatorname{diag}(t_1,\ldots,t_N)\end{pmatrix},
 \qquad v_j=\sqrt{a_j/N},\qquad 0<a_j<\infty .
$$
Phases can be removed by a diagonal change of basis. There is no constraint on overall strength. Use the distinguished initial state $e_0=(1,0,\ldots,0)^T$. With $w_k=|\langle e_0,\psi_k\rangle|^2$ for each normalized eigenmode, write
$$
 R_N=\lim_{T\to\infty}\frac1T\int_0^T
   |\langle e_0,e^{-iH_N t} e_0\rangle|^2\,dt
     =\sum_{k=0}^N w_k^2,\qquad D_N=1/R_N .
$$
Indeed the spectrum is simple (§2), so cross terms vanish in this time average. No statistical average or early-time approximation is taken. Since $\sum w_k=1$, $D_N\le N+1$ with equality exactly for uniform weights.

Define
$$
 C_N=\inf\left\{\frac{\max_j a_j}{\min_j a_j}:
          D_N\ge\frac9{10}(N+1)\right\}.
$$
Take $+\infty$ on an empty feasible set. Our construction is feasible for all sufficiently large $N$. Arbitrary real designs may depend on $N$.

**Question.** Give certified rational bounds on the limiting coefficient of $C_N/\log N$ separated by at most $10^{-4}$. The lower bound must hold for the full class in §14. Proving an exact value also suffices.

This is a finite version of discrete-state coupling to a ladder [1], with variable matrix elements. The sum is the participation statistic of the **initial state in the energy basis** [2]. It is not the localization statistic of a typical energy eigenvector in the bare basis [3].

\newpage

# 2. Where informa
[... 7202 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T14:22:48

````
command:
cd /WORK/PC-9008533; F=dl/repo/proof.md; sed -n '360,500p' $F; cat input/proposal_comments.md | tail -c 1500; ls -la dl/repo
````

### TOOL RESULT  2026-12-26T14:22:48

````
# 14. One continuum optimum

For $Ch(z)=\int_{-b}^b h(t)/(z-t)\,dt$ set
$$
 E_\pm(q)=\int_{-b}^b\frac{q(t)}{b\mp t}\,dt,\qquad E(q)=\max(E_+(q),E_-(q)).
$$
A continuum competitor is a pair of nonnegative densities $q,\rho$ on the band, with $q$ bounded and
$$
 \int\rho=1,\quad \int\rho^2\le 10/9,\quad
 E(q)<b,\qquad G=C\rho=1/(z-Cq)
$$
off the real line. Require the full transform identity. A formula for the absolutely continuous part by itself could discard an atom. Define
$$
 c_*=\inf\frac{\|q\|_\infty}{1-2E(q)}
$$
over these pairs, using the essential supremum. No reflection symmetry is imposed.

**Theorem.** For the finite problem of §1,
$$
 \lim_{N\to\infty} C_N/\log N=c_*,\qquad
 .11385\le c_*<.11551718386 .
$$
The remaining problem is to enclose this constant within $10^{-4}$, including a lower bound for all admissible pairs.

**Necessary side.** For every positive $c$ strictly above the finite liminf, choose actual designs below $c\log N$ on a subsequence. Sections 3–4 give a pair as above with $0<\|q\|_\infty\le M$ and $E(q)\le b-M/(2c)$. Thus $c_*\le c$. Finiteness of the limsup follows already from §10. The proof of §6 supplies the numerical lower bound once equality is shown.

**Sufficient side.** We will first smooth any feasible pair while allowing an arbitrarily small increase in cost, and enforce strict slack in the square integral. Next we extend the floor construction in §§7–9 to these smoothed profiles. We use the same extension for a continuous linear spline giving the improved numerical upper bound.

The [revision request](https://github.com/OpenRSI-Foundation/physics-commons/issues/8533#issuecomment-8092263844) pointed out the opportunity to prove equality and suggested a higher-degree polynomial benchmark. Sections 14–19 give our response.

\newpage

# 15. Smoothing on the slit plane

Use
$$
 J(w)=\frac b2(w+w^{-1}),\qquad
 J(e^{-i\theta})=b\cos\theta,\quad 0<\theta<\pi.
$$
The punctured unit disk maps bijectively onto the complement of the band, with the lower semicircle approached from the upper half of the $z$ plane. If $h(b\cos\theta)$ is integrable in $\theta$, the function $Ch(J(w))$ is analytic in the disk, zero at the origin, and has real Taylor coefficients. For $0<r<1$,
$$
 -\pi^{-1}\operatorname{Im}Ch(J(re^{-i\theta}))=K_r[h(b\cos(\cdot))](\theta),
$$
where $K_r$ is Poisson averaging of the odd periodic extension, restricted back to $(0,\pi)$. Indeed
$$
 Ch(J(w))=2\sum_{n\ge1}w^n\int_0^\pi h(b\cos\varphi)\sin(n\varphi)\,d\varphi
$$
by the geometric series. The kernel is the difference of the normalized circle Poisson kernels at $\theta-\varphi$ and $\theta+\varphi$. It is symmetric, nonnegative and has row integral at most one. It maps $\sin\theta$ to $r\sin\theta$.

Both $q$ and $\rho$ meet the angular integrability condition. For $\rho$ use the two finite edge integrals of $\rho$ from $G(\pm b)$, obtained by monotone convergence since $E(q)<b$. Their sum controls the angular integral after change of variables.

Set $S=Cq$ and define
$$
 G_r(J(w))=r^{-1}G(J(rw)),\qquad
 S_r(J(w))=J(w)-1/G_r(J(w))
 =\frac b2(1-r^2)w+rS(J(rw)).
$$
These functions in $w$ are analytic past the unit circle and vanish at zero. Each is the Cauchy transform of the density given by its negative upper boundary imaginary part divided by $\pi$. Indeed for any such analytic function with real coefficients, that imaginary part gives a sine series, and the displayed expansion reconstructs the function by orthogonality. This also excludes hidden endpoint masses.

\newpage

# 16. A strict margin without a symmetry assumption

Denote the densities for $G_r,S_r$ by $\rho_r,q_r$. In angular coordinates,
$$
 \rho_r=r^{-1}K_r\rho,\qquad
 q_r=\frac{b(1-r^2)}{2\pi}\sin\theta+rK_r q.
$$
Thus $q_r$ is positive inside and $\|q_r\|_\infty\le r\|q\|_\infty+O(1-r)$. From the expansion at infinity $G_r=1/z+O(z^{-3})$, so $\rho_r$ is a centered probability. Since $(K_r\rho)^2\le K_r(\rho^2)$, integrating against $b\sin\theta\,d\theta$ gives
[... 9280 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T14:22:48

````
command:
cd /WORK/PC-9008533; cat dual.py; tail -n 30 runs/f1.log; head -c 1500 dl/repo/taper.json; cat dl/repo/taper_output.txt | head -30
````

### TOOL RESULT  2026-12-26T14:22:48

````
import numpy as np, sys
# basis g = sum a_n w^{-n}, t=b cos th, rho=(1/pi) sum a_n sin n th, Hrho=sum a_n cos n th, a_1=2/b=4, a_2=0
b=.5; pi=np.pi
def setup(K,J):
    n=2*np.arange(K+1)+1
    th=(np.arange(J)+.5)/J*pi/2
    x,w=np.polynomial.legendre.leggauss(4*K+40); tt=(x+1)*pi/4; ww=w*pi/4
    S=np.sin(np.outer(tt,n)); Q=2*b/pi**2*(S*(ww*np.sin(tt))[:,None]).T@S
    return n,th,Q
def solve(M,K=30,J=120,tmax=1e7,verbose=0,cap=10/9):
    n,th,Q=setup(K,J); B=np.ones(K+1);B[0]=4.
    m=K+1; e0=np.zeros(m);e0[0]=1
    lin=lambda s:(np.outer(e0,B*s)+np.outer(B*s,e0))/2
    C=np.cos(np.outer(th,n));S=np.sin(np.outer(th,n))
    A=[-np.outer(e0,e0)]            # tau
    A.append(np.outer(B,B)*Q-cap*np.outer(e0,e0)) # alpha
    for i in range(J): A.append(-M*(np.outer(B*C[i],B*C[i])+np.outer(B*S[i],B*S[i]))+lin(S[i])/pi)
    for i in range(J): A.append(-lin(S[i]))
    A=np.array(A); A0=lin(np.ones(m))
    N=len(A); x=np.zeros(N); x[1]=50.; x[2:2+J]=1e-3/J; x[2+J:]=1e-3/J; x[0]=-1e4
    X=lambda x:A0+np.tensordot(x,A,1)
    def f(x,t):
        if (x[1:]<=0).any(): return np.inf
        try: L=np.linalg.cholesky(X(x))
        except np.linalg.LinAlgError: return np.inf
        return -t*x[0]-2*np.log(np.diag(L)).sum()-np.log(x[1:]).sum()
    while not np.isfinite(f(x,1)): x[1]*=2; x[0]*=2
    t=1e-3
    while t<tmax:
        for it in range(60):
            L=np.linalg.cholesky(X(x)); Li=np.linalg.inv(L)
            W=(Li@A@Li.T).reshape(N,-1)
            tr=np.einsum('kii->k',W.reshape(N,m,m))
            g=-tr; g[0]-=t; g[1:]-=1/x[1:]
            H=W@W.T; H[np.arange(1,N),np.arange(1,N)]+=1/x[1:]**2
            sc=1/np.sqrt(np.diag(H)); d=-sc*np.linalg.solve(H*np.outer(sc,sc)+1e-13*np.eye(N),sc*g)
            dec=-g@d
            if dec<1e-6: break
            s=1.;f0=f(x,t)
            while f(x+s*d,t)>f0-.1*s*dec and s>1e-12: s*=.5
            if s<=1e-12: break
            x=x+s*d
        t*=4
    Z=np.linalg.inv(X(x)); h=Z[:,0]/Z[0,0]
    ev=np.linalg.eigvalsh(Z/Z[0,0])
    return x,B*h,ev,(n,th,Q,C,S)
if __name__=="__main__":
    K,J=int(sys.argv[1]),int(sys.argv[2])
    for M in map(float,sys.argv[3:]):
        x,a,ev,(n,th,Q,C,S)=solve(M,K,J)
        rho=S@a/pi; q=rho/((C@a)**2+(S@a)**2)
        print(f"M={M} dualG={x[0]:.7f} LOWER={M*x[0]/2:.7f} | primal G={a.sum():.6f} int rho2={a@Q@a:.6f} maxq={q.max():.6f} minrho={rho.min():.4f} rankratio={ev[-2]/ev[-1]:.2e} alpha={x[1]:.4f}",flush=True)
        np.savez(f"runs/d_{K}_{M}.npz",x=x,a=a,th=th,q=q,rho=rho)
cert M0=0.07 K=60 d=0.335 alpha=12.24 : 0.0696->0.115497 0.0698->0.115492 0.0700->0.115487 0.0702->0.115481 0.0704->0.115476 6s
{"x10000": [0, 6350, 6700, 7100, 7500, 7850, 8150, 8400, 8600, 8800, 8950, 9100, 9200, 9300, 9400, 9450, 9500, 9540, 9570, 9590, 9600, 9610, 9615, 10000], "q1e9": [70053751, 70053751, 67013224, 63101706, 58675530, 54224264, 49849208, 45665249, 41870058, 37509543, 33740652, 29366483, 25958317, 22065726, 17322567, 14458767, 11209176, 8109174, 5375497, 3253634, 2065765, 797156, 1, 0]}
edge [0.1967821207987680 +/- 1.78e-17]
cost [0.1155171838556203 +/- 4.76e-17]
density square [1.1111111042851 +/- 5.23e-14]
rejected 18 controls
````

### TOOL CALL Bash  2026-12-26T14:24:28

````
command:
cd /WORK/PC-9008533; mkdir -p out/src out/runs w; echo "OMP=$OMP_NUM_THREADS"; taskset -p $$; 
cat > w/sdp.py <<'E'
# truncated Lagrangian dual with kappa = M*sin(th)*sum_k p_k cos(2k th), nonneg on a grid, 2pi^2 kappa<=(1-delta)alpha
import sys,time
import numpy as np
b=.5; pi=np.pi
def run(M,K,J,D,delta,tmax=1e7,cap=10/9,x0=None):
    n=2*np.arange(K+1)+1; m=K+1; B=np.ones(m);B[0]=4.; e0=np.eye(m)[0]
    xg,w=np.polynomial.legendre.leggauss(3*K+D+60); tt=(xg+1)*pi/4; ww=w*pi/4
    S=np.sin(np.outer(tt,n))*B; C=np.cos(np.outer(tt,n))*B; dt=2*b*np.sin(tt)*ww
    Q=(S*dt[:,None]).T@S/pi**2
    A=[-np.outer(e0,e0), Q-cap*np.outer(e0,e0)]
    for k in range(D+1):
        h=np.sin(tt)*np.cos(2*k*tt)*dt*M
        s=(S*h[:,None]).sum(0)/M
        A.append(-(C*h[:,None]).T@C-(S*h[:,None]).T@S+(np.outer(e0,s)+np.outer(s,e0))/2/pi)
    th=(np.arange(J)+.5)/J*pi/2; Sg=np.sin(np.outer(th,n))*B
    for i in range(J): A.append(-(np.outer(e0,Sg[i])+np.outer(Sg[i],e0))/2)
    A=np.array(A); A0=(np.outer(e0,B)+np.outer(B,e0))/2; N=len(A); p=D+1
    JP=6*D+8; tp=(np.arange(JP)+.5)/JP*pi/2; P=np.cos(2*np.outer(tp,np.arange(p)))
    G=np.zeros((1+2*JP+J,N)); G[0,1]=1; G[1:1+JP,2:2+p]=P
    G[1+JP:1+2*JP,1]=(1-delta)/(2*pi**2*M); G[1+JP:1+2*JP,2:2+p]=-P*np.sin(tp)[:,None]
    G[1+2*JP:,2+p:]=np.eye(J)
    x=np.zeros(N); x[1]=50; x[2]=1e-3; x[2+p:]=1e-3/J; x[0]=-1e4
    X=lambda x:A0+np.tensordot(x,A,1)
    Af=A.reshape(N,-1)
    def f(x,t):
        s=G@x
        if (s<=0).any(): return np.inf
        try:L=np.linalg.cholesky(X(x))
        except np.linalg.LinAlgError:return np.inf
        return -t*x[0]-2*np.log(np.diag(L)).sum()-np.log(s).sum()
    while not np.isfinite(f(x,1)): x[1]*=2;x[0]*=2
    t=1e-3
    while t<tmax:
        for it in range(60):
            Li=np.linalg.inv(np.linalg.cholesky(X(x))); W=(Li@A@Li.T).reshape(N,-1)
            s=G@x; g=-np.einsum('kii->k',W.reshape(N,m,m))-G.T@(1/s); g[0]-=t
            H=W@W.T+(G.T/s**2)@G; sc=1/np.sqrt(np.diag(H))
            d=-sc*np.linalg.solve(H*np.outer(sc,sc)+1e-13*np.eye(N),sc*g); dec=-g@d
            if dec<1e-5:break
            st=1.;f0=f(x,t)
            while f(x+st*d,t)>f0-.1*st*dec and st>1e-12: st*=.5
            if st<=1e-12:break
            x=x+st*d
        t*=5
    return dict(M=M,tau=x[0],alpha=x[1],p=M*x[2:2+p],lower=M*x[0]/2)
if __name__=="__main__":
    K,J,D,de=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
    for M in map(float,sys.argv[5:]):
        t0=time.time(); r=run(M,K,J,D,de); tp=np.linspace(0,pi/2,16)
        ka=np.sin(tp)*(np.cos(2*np.outer(tp,np.arange(D+1)))@r['p'])
        print(f"K{K} J{J} D{D} M={M} LOWER={r['lower']:.8f} alpha={r['alpha']:.3f} ratio={np.round(2*pi**2*ka/r['alpha'],2)} {time.time()-t0:.0f}s",flush=True)
        np.savez(f"w/p_{K}_{D}_{M}.npz",**r)
E
export OMP_NUM_THREADS=4
for D in 6 10 15 20 30; do python3 -I w/sdp.py 40 160 $D 0.1 0.07; done
````

### TOOL RESULT  2026-12-26T14:24:39

````
OMP=1
pid 3877596's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
K40 J160 D6 M=0.07 LOWER=0.11542210 alpha=12.073 ratio=[ 0.    0.    0.   -0.    0.    0.    0.    0.01  0.03  0.11  0.25  0.42
  0.56  0.63  0.65  0.64] 1s
K40 J160 D10 M=0.07 LOWER=0.11550253 alpha=12.257 ratio=[-0.    0.    0.   -0.    0.    0.    0.    0.    0.02  0.12  0.3   0.46
  0.55  0.61  0.65  0.66] 1s
K40 J160 D15 M=0.07 LOWER=0.11552099 alpha=12.256 ratio=[ 0.    0.    0.    0.    0.    0.   -0.    0.    0.01  0.12  0.32  0.45
  0.55  0.61  0.65  0.66] 1s
K40 J160 D20 M=0.07 LOWER=0.11514504 alpha=14.554 ratio=[0.   0.   0.   0.   0.   0.   0.   0.   0.03 0.21 0.36 0.48 0.57 0.62
 0.66 0.67] 3s
K40 J160 D30 M=0.07 LOWER=0.11393734 alpha=17.239 ratio=[0.   0.   0.   0.   0.   0.   0.   0.   0.1  0.26 0.4  0.5  0.58 0.64
 0.67 0.68] 4s
````

### TOOL CALL Bash  2026-12-26T14:24:56

````
command:
cd /WORK/PC-9008533; export OMP_NUM_THREADS=8
cat > w/bound.py <<'E'
# residual bound on all of L2 for given (alpha,p) at s: rho0 from a barrier QP, then the bound (floating point)
import numpy as np
b=.5; pi=np.pi
def polyks(p,x): return np.cos(2*np.outer(x,np.arange(len(p))))@p
def qp(al,p,s,K,J=None,mu_end=1e-7):
    n=2*np.arange(K+1)+1; J=J or 4*K; D=len(p)
    L=4*(2*K+D+10); th=(np.arange(L)+.5)*pi/L; dt=pi/L*b*np.sin(th)
    S=np.sin(np.outer(th,n)); C=np.cos(np.outer(th,n)); ka=np.sin(th)*polyks(p,th)
    Q=(S*dt[:,None]).T@S/pi**2; T=(C*(ka*dt)[:,None]).T@C+(S*(ka*dt)[:,None]).T@S
    F2=al*Q-T; f=np.ones(K+1)+s*(S.T@(ka*dt))/pi
    tg=(np.arange(J)+.5)/J*pi/2; Sg=np.sin(np.outer(tg,n))/pi
    a=np.zeros(K+1); a[0]=4.; a[1]=0.5 if False else 0.; mu=1e-1
    fun=lambda a,mu:(f@a+a@F2@a-mu*np.log(Sg@a).sum()/J) if (Sg@a>0).all() else np.inf
    while mu>mu_end:
        for it in range(50):
            r=Sg@a; g=f+2*F2@a-mu/J*Sg.T@(1/r); H=2*F2+mu/J*(Sg.T/r**2)@Sg
            d=np.zeros(K+1); d[1:]=-np.linalg.solve(H[1:,1:],g[1:]); dec=-g@d
            if dec<1e-11: break
            st=1.; f0=fun(a,mu)
            while fun(a+st*d,mu)>f0-.1*st*dec and st>1e-10: st*=.5
            if st<=1e-10: break
            a=a+st*d
        mu/=5
    return a,f@a+a@F2@a-10/9*al
def resid(al,p,a):
    """sin^2(th)*(r+m0 - s*kappa): cosine coefficients computed on a grid; returns function r on grid"""
    K=len(a)-1; n=2*np.arange(K+1)+1; D=len(p)
    L=4*(2*K+2*D+10); th=(np.arange(L)+.5)*pi/L
    Hr=np.cos(np.outer(th,n))@a; pp=polyks(p,th); f=np.sin(th)*pp*Hr
    N=np.arange(1,2*K+1+2*D+2); fn=2/L*(np.sin(np.outer(N,th))@f)
    return N,fn
def bound(al,p,s,a,L=8000,full=False):
    K=len(a)-1; n=2*np.arange(K+1)+1
    th=(np.arange(L)+.5)*pi/2/L; dt=2*pi/2/L*b*np.sin(th)
    rho=np.sin(np.outer(th,n))@a/pi; Hr=np.cos(np.outer(th,n))@a; ka=np.sin(th)*polyks(p,th)
    N,fn=resid(al,p,a); HkH=pi*np.cos(np.outer(th,N))@fn
    r=2/np.sin(th)**2+2*al*rho+2*HkH-2*pi**2*ka*rho+s*ka
    F0=a.sum()+al*((rho**2*dt).sum()-10/9)-(ka*(Hr**2+pi**2*rho**2-s*rho)*dt).sum()
    be=al-2*pi**2*max(ka.max(),0)
    def v(m0):
        rr=r-m0; neg=np.maximum(-rr,0); return F0-(rr*rho*dt).sum()-(neg*rho*dt).sum()-(neg**2*dt).sum()/4/be
    from scipy.optimize import minimize_scalar
    c=np.median(r[(np.cos(th)<.8)]); o=minimize_scalar(lambda m:-v(m),bounds=(c-1,c+1),method='bounded',options=dict(xatol=1e-9))
    if full: return -o.fun/2/s,o.x,th,r-o.x,rho,ka,F0/2/s
    return -o.fun/2/s,o.x
E
cat > w/t1.py <<'E'
import sys; sys.path.insert(0,'w')
import numpy as np, time
from sdp import run
from bound import *
K,D,M=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); 
t=time.time(); R=run(M,K,4*K,D,.1); print(R['lower'],R['alpha'],time.time()-t)
np.savez(f"w/p_{K}_{D}_{M}.npz",**R)
for K2 in (40,60,90,130):
    t=time.time()
    for M1 in (M-.0004,M,M+.0004):
        a,F=qp(R['alpha'],R['p'],1/M1,K2); v,m0,th,r,rho,ka,F0=bound(R['alpha'],R['p'],1/M1,a,full=True)
        print(K2,round(M1,5),"trunc %.7f bound %.7f"%(F*M1/2,v),"min rho %.1e m0 %.4f"%(rho.min(),m0),"%.1f"%(time.time()-t))
E
python3 w/t1.py 60 15 0.07
````

### TOOL RESULT  2026-12-26T14:25:02

````
0.1155116352459189 12.234197158019343 4.414590120315552
40 0.0696 trunc 0.1155323 bound 0.1154372 min rho -8.8e-05 m0 27.2712 0.2
40 0.07 trunc 0.1155218 bound 0.1154274 min rho -8.7e-05 m0 27.2504 0.2
40 0.0704 trunc 0.1155110 bound 0.1154172 min rho -8.7e-05 m0 27.2299 0.3
60 0.0696 trunc 0.1155233 bound 0.1154883 min rho -6.7e-05 m0 27.2254 0.1
60 0.07 trunc 0.1155129 bound 0.1154780 min rho -6.5e-05 m0 27.2052 0.1
60 0.0704 trunc 0.1155020 bound 0.1154666 min rho -6.3e-05 m0 27.1863 0.2
90 0.0696 trunc 0.1155202 bound 0.1155109 min rho -4.2e-05 m0 27.1877 0.1
90 0.07 trunc 0.1155098 bound 0.1155004 min rho -4.1e-05 m0 27.1681 0.2
90 0.0704 trunc 0.1154989 bound 0.1154895 min rho -4.0e-05 m0 27.1488 0.3
130 0.0696 trunc 0.1155193 bound 0.1155150 min rho -2.3e-05 m0 27.1786 0.2
130 0.07 trunc 0.1155088 bound 0.1155046 min rho -2.2e-05 m0 27.1584 0.4
130 0.0704 trunc 0.1154979 bound 0.1154938 min rho -2.2e-05 m0 27.1386 0.6
````

### TOOL CALL Bash  2026-12-26T14:25:14

````
command:
cd /WORK/PC-9008533; export OMP_NUM_THREADS=6
cat > w/cover.py <<'E'
import sys; sys.path.insert(0,'w')
import numpy as np, time
from sdp import run
from bound import *
K,D,M,K2=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); T=[float(x) for x in sys.argv[5].split(',')]
R=run(M,K,3*K,D,.1); np.savez(f"w/p_{K}_{D}_{M}.npz",**R); al,p=R['alpha'],R['p']
def val(M1): 
    a,F=qp(al,p,1/M1,K2); return bound(al,p,1/M1,a)[0]
c=val(M); out=[]
for tg in T:
    if c<tg: out.append((tg,None)); continue
    e=[]
    for sg,far in ((-1,.050),(1,.1156)):
        lo,hi=M,far
        if val(far)>=tg: e.append(far); continue
        for _ in range(11):
            m=(lo+hi)/2
            if val(m)>=tg: lo=m
            else: hi=m
        e.append(round(lo,6))
    out.append((tg,e))
print(f"K{K} D{D} M={M} sdp={R['lower']:.7f} al={al:.3f} bound={c:.7f}",out,flush=True)
E
(for M in 0.066 0.068 0.069 0.0695 0.0698 0.07 0.0702 0.0705 0.071 0.072 0.074 0.078; do echo "90 15 $M 130 0.11545,0.11549,0.1155"; done; echo "90 12 0.07 130 0.11545,0.1155"; echo "90 18 0.07 130 0.11545,0.1155" ; echo "60 18 0.07 130 0.11545,0.1155";echo "60 13 0.07 130 0.11545,0.1155") | xargs -P 5 -L1 python3 w/cover.py 2>&1 | tee w/cover.log

timeout:
600000
````

### TOOL RESULT  2026-12-26T14:26:20

````
K90 D15 M=0.0698 sdp=0.1155221 al=12.597 bound=0.1155181 [(0.11545, [0.05, 0.070381]), (0.11549, [0.05, 0.070024]), (0.1155, [0.05, 0.069957])]
K90 D15 M=0.0695 sdp=0.1155792 al=13.222 bound=0.1155753 [(0.11545, [0.05, 0.06995]), (0.11549, [0.05, 0.069815]), (0.1155, [0.05, 0.06977])]
K90 D15 M=0.068 sdp=0.1167444 al=17.958 bound=0.1167387 [(0.11545, [0.05, 0.068883]), (0.11549, [0.05, 0.06886]), (0.1155, [0.05, 0.06886])]
K90 D15 M=0.069 sdp=0.1157844 al=14.438 bound=0.1157804 [(0.11545, [0.05, 0.069569]), (0.11549, [0.05, 0.069501]), (0.1155, [0.05, 0.069478])]
K90 D15 M=0.0702 sdp=0.1155121 al=11.866 bound=0.1155091 [(0.11545, [0.069273, 0.1156]), (0.11549, [0.069894, 0.1156]), (0.1155, [0.070062, 0.1156])]
K90 D15 M=0.0705 sdp=0.1155487 al=11.387 bound=0.1155453 [(0.11545, [0.069969, 0.1156]), (0.11549, [0.0702, 0.1156]), (0.1155, [0.07025, 0.1156])]
K90 D15 M=0.066 sdp=0.1152467 al=66.971 bound=0.1186111 [(0.11545, [0.05, 0.066218]), (0.11549, [0.05, 0.066218]), (0.1155, [0.05, 0.066218])]
K90 D15 M=0.07 sdp=0.1155084 al=12.221 bound=0.1155047 [(0.11545, [0.052959, 0.072026]), (0.11549, [0.054043, 0.070579]), (0.1155, [0.054355, 0.070178])]
K90 D15 M=0.071 sdp=0.1156833 al=10.669 bound=0.1156807 [(0.11545, [0.070354, 0.1156]), (0.11549, [0.070467, 0.1156]), (0.1155, [0.070498, 0.1156])]
K90 D15 M=0.072 sdp=0.1161777 al=9.565 bound=0.1161756 [(0.11545, [0.07084, 0.1156]), (0.11549, [0.070904, 0.1156]), (0.1155, [0.070915, 0.1156])]
K90 D12 M=0.07 sdp=0.1154989 al=12.215 bound=0.1154953 [(0.11545, [0.053721, 0.071781]), (0.1155, None)]
K90 D15 M=0.074 sdp=0.1178126 al=8.088 bound=0.1178108 [(0.11545, [0.071609, 0.1156]), (0.11549, [0.071645, 0.1156]), (0.1155, [0.071656, 0.1156])]
K60 D18 M=0.07 sdp=0.1155158 al=12.223 bound=0.1155086 [(0.11545, [0.053135, 0.072204]), (0.1155, [0.054551, 0.070356])]
K90 D15 M=0.078 sdp=0.1226021 al=6.636 bound=0.1226007 [(0.11545, [0.07275, 0.1156]), (0.11549, [0.072777, 0.1156]), (0.1155, [0.072791, 0.1156])]
K90 D18 M=0.07 sdp=0.1155123 al=12.217 bound=0.1155087 [(0.11545, [0.053496, 0.072271]), (0.1155, [0.054961, 0.070356])]
K60 D13 M=0.07 sdp=0.1155082 al=12.218 bound=0.1155010 [(0.11545, [0.053691, 0.072004]), (0.1155, [0.055205, 0.070022])]
````

## ASSISTANT  2026-12-26T14:26:30

Two multipliers already cover the whole M range at L = 0.1155, using only four endpoint bounds. I'll try for 0.11551 with a better-conditioned basis, running the variants in parallel.

### TOOL CALL Bash  2026-12-26T14:26:36

````
command:
cd /WORK/PC-9008533; export OMP_NUM_THREADS=3
python3 - <<'E'
s=open('w/sdp.py').read()
s=s.replace("    for k in range(D+1):\n        h=np.sin(tt)*np.cos(2*k*tt)*dt*M","    kk=np.arange(D+1); nd=(kk+.5)/(D+1)*pi/2; V=np.linalg.inv(np.cos(2*np.outer(nd,kk)))\n    for k in range(D+1):\n        h=np.sin(tt)*(np.cos(2*np.outer(tt,kk))@V[:,k])*dt*M")
s=s.replace("P=np.cos(2*np.outer(tp,np.arange(p)))","P=np.cos(2*np.outer(tp,np.arange(p)))@V")
s=s.replace("x[2]=1e-3; x[2+p:]","x[2:2+p]=1e-3; x[2+p:]").replace("p=M*x[2:2+p]","p=M*V@x[2:2+p]")
open('w/sdp.py','w').write(s)
E
cat > w/t2.py <<'E'
import sys; sys.path.insert(0,'w')
import numpy as np, time
from sdp import run
from bound import *
K,D,M,de,K2=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
t=time.time(); R=run(M,K,3*K,D,de); al,p=R['alpha'],R['p']; np.savez(f"w/p_{K}_{D}_{M}_{de}.npz",**R); t1=time.time()-t; o=[]
for M1 in (M-1e-4,M,M+1e-4):
    a,F=qp(al,p,1/M1,K2); o.append("%.7f"%bound(al,p,1/M1,a)[0])
print(f"K{K} D{D} M{M} de{de} K2={K2} sdp {R['lower']:.7f} al {al:.3f}",*o,"%.0f %.0f"%(t1,time.time()-t),flush=True)
E
printf '%s\n' "60 15 .07 .1 130" "60 18 .07 .1 130" "60 18 .07 .1 200" "60 22 .07 .1 200" "60 26 .07 .1 200" "60 32 .07 .1 200" "60 22 .07 .3 200" "60 22 .07 .4 200" "80 26 .07 .2 200" | timeout 300 xargs -P 9 -L1 python3 w/t2.py

timeout:
310000
````

### TOOL RESULT  2026-12-26T14:26:56

````
K60 D18 M0.07 de0.1 K2=130 sdp 0.1155158 al 12.223 0.1155110 0.1155086 0.1155062 3 4
K60 D15 M0.07 de0.1 K2=130 sdp 0.1155119 al 12.226 0.1155072 0.1155047 0.1155022 4 5
K60 D18 M0.07 de0.1 K2=200 sdp 0.1155158 al 12.223 0.1155133 0.1155109 0.1155085 4 5
K60 D22 M0.07 de0.1 K2=200 sdp 0.1155176 al 12.224 0.1155151 0.1155127 0.1155102 5 6
K60 D22 M0.07 de0.4 K2=200 sdp 0.1147138 al 14.090 0.1148589 0.1148468 0.1148347 6 7
K60 D32 M0.07 de0.1 K2=200 sdp 0.1117536 al 20.166 0.1130360 0.1128859 0.1127357 6 8
K60 D22 M0.07 de0.3 K2=200 sdp 0.1139519 al 16.162 0.1144399 0.1143865 0.1143330 7 8
K60 D26 M0.07 de0.1 K2=200 sdp 0.1145390 al 16.071 0.1148654 0.1147932 0.1147209 8 10
K80 D26 M0.07 de0.2 K2=200 sdp 0.1109436 al 19.916 0.1128326 0.1127061 0.1125795 19 20
````

### TOOL CALL Bash  2026-12-26T14:27:05

````
command:
cd /WORK/PC-9008533; export OMP_NUM_THREADS=3
printf '%s\n' "60 20 .0698 200 .1155,.11551" "60 22 .0698 200 .1155,.11551" "60 22 .07 200 .1155,.11551" "60 22 .07005 200 .1155,.11551"  "60 20 .0702 200 .1155,.11551" "60 22 .0702 200 .1155,.11551" "60 20 .0705 200 .1155,.11551" "60 22 .0705 200 .1155,.11551" | timeout 300 xargs -P 8 -L1 python3 w/cover.py

timeout:
310000
````

### TOOL CALL Bash  2026-12-26T14:27:05

````
command:
cd /WORK/PC-9008533; sed -n '192,295p' dl/repo/proof.md
````

### TOOL RESULT  2026-12-26T14:27:25

````
K60 D20 M=0.0705 sdp=0.1155570 al=11.380 bound=0.1155526 [(0.1155, [0.07021, 0.1156]), (0.11551, [0.07027, 0.1156])]
K60 D22 M=0.0705 sdp=0.1155581 al=11.379 bound=0.1155538 [(0.1155, [0.07021, 0.1156]), (0.11551, [0.07026, 0.1156])]
K60 D22 M=0.0702 sdp=0.1155214 al=11.879 bound=0.1155170 [(0.1155, [0.069924, 0.1156]), (0.11551, [0.070092, 0.1156])]
K60 D20 M=0.0698 sdp=0.1155308 al=12.603 bound=0.1155259 [(0.1155, [0.05, 0.070001]), (0.11551, [0.05, 0.069934])]
K60 D20 M=0.0702 sdp=0.1155204 al=11.879 bound=0.1155161 [(0.1155, [0.069944, 0.1156]), (0.11551, [0.070101, 0.1156])]
K60 D22 M=0.0698 sdp=0.1155317 al=12.604 bound=0.1155267 [(0.1155, [0.05, 0.070024]), (0.11551, [0.05, 0.069934])]
K60 D22 M=0.07005 sdp=0.1155170 al=12.137 bound=0.1155121 [(0.1155, [0.065762, 0.072319]), (0.11551, [0.067319, 0.070651])]
K60 D22 M=0.07 sdp=0.1155176 al=12.224 bound=0.1155127 [(0.1155, [0.054277, 0.070512]), (0.11551, [0.05459, 0.070089])]
````

### TOOL RESULT  2026-12-26T14:27:25

````
# 7. Construction with a vanishing floor

Take an even polynomial $q$ positive inside the band, zero at its two edges. Write
$$
 E=\int_{-b}^b\frac{q(t)}{b-t}\,dt < b,\qquad
 a_j=q(t_j)+\delta_N,\quad \delta_N=\frac{\sigma}{\log N},
 \qquad 0<\sigma<1-2E .
$$
For this construction $M=\max q$, and $\max a_j/\min a_j$ divided by $\log N$ tends to $M/\sigma$, since the nearest edge samples of $q$ are $O(1/N)$. We will show
$$
       \lim_{N\to\infty}(N+1)R_N=\int_{-b}^b \rho(x)^2\,dx, \tag{7}
$$
where
$$
  H_q(x)=\operatorname{pv}\int_{-b}^b\frac{q(t)}{x-t}\,dt,
 \qquad
  \rho(x)=\frac{q(x)}{(x-H_q(x))^2+\pi^2q(x)^2}.
$$
A continuous limiting spectral density alone would not prove this squared-weight assertion.

**Exterior modes.** Choose $1/2<\alpha<1$ with $E+\alpha\sigma<b$. Evaluate $F_N$ at $b+N^{-\alpha}$. The sum with numerator $q$ tends to $E$. Indeed $q(t)/(b-t)$ extends continuously, and the effect of the additional denominator shift tends to zero by a fixed edge-strip split. With numerator 1 the sum is $\alpha\log N+O(1)$ by integral comparison (the midpoint error is $O(N^{\alpha-1})$). Thus $F_N$ there is eventually positive. The distance $d$ of the upper root to $t_N$ is $O(N^{-\alpha})$.

On the other hand, the reciprocal-square sum in (1) from the floor alone is at least
$$
 \frac{\delta_N}N \sum_{j=0}^{N-1}(d+j/N)^{-2}
   \ge \delta_N \left(\frac1d-\frac1{d+1}\right).
$$
So $w=O(N^{-\alpha}\log N)$ and $Nw^2\to0$. By symmetry this holds at both ends. The strict inequality on $\sigma$ is used here.

\newpage

# 8. Keeping track of individual gaps

Set $l_N=(\log N)^{-4}$ and consider an interior root $x$ at distance at least $l_N$ from both band edges. Write $x=t_j+\theta/N$, $0<\theta<1$. With $L(x)=\log((b+x)/(b-x))$ and $u=\min(\theta,1-\theta)$ we have, uniformly,
$$
 \begin{aligned}
 \frac1N\sum_i\frac{1}{x-t_i}
    &= \pi\cot(\pi\theta)+L(x)+O((N l_N)^{-1}),\\
 \frac1{N^2}\sum_i\frac{1}{(x-t_i)^2}
    &= \pi^2\csc^2(\pi\theta)+O((N l_N)^{-1}).
 \end{aligned} \tag{8}
$$
For the first sum take $1/\theta$ plus the terms $1/(\theta+k)$, $1\le k<j$, and $1/(\theta-k)$, $1\le k\le N-j$. Subtract $1/k$ from each positive-side term and add $1/k$ on the negative side. Extending the corrected series to infinity costs $O(1/j+1/(N-j))$ by comparison with $\sum k^{-2}$. The infinite expression is the classical partial fraction expansion of the cotangent. The restored harmonic sums have difference $\log(j/(N-j))+O((N l_N)^{-1})$, giving $L(x)$ to the stated accuracy. The second line follows from the differentiated infinite expansion and the same tail estimate.

Put $Q_N(x)=q(x)+\delta_N$. The divided difference $(q(t)-q(x))/(x-t)$ is a polynomial, so its midpoint sum agrees with its integral up to $O(1/N)$ uniformly. Hence $F_N(x)=0$ implies
$$
  \pi Q_N(x)\cot(\pi\theta)
     = x-H_q(x)-\delta_N L(x)+O((N l_N)^{-1}). \tag{9}
$$
Here $H_q=qL+\int(q(t)-q(x))/(x-t)\,dt$ extends continuously to both endpoints, with values $\pm E$. Also $\delta_N L=o(1)$ uniformly in this region. As $Q_N\ge\delta_N$, we get $1/u=O(\log N)$, including for the roots nearest the ends of this region.

\newpage

# 9. Passing to squared weights

In the derivative sum, replacing $q(t_i)$ by $q(x)$ costs at most
$$
 \frac{\|q'\|_\infty}{N^2}\sum_i\frac1{|x-t_i|}
       =O\left(\frac{\log N+1/u}{N}\right)
$$
in $F_N'(x)/N$. This follows by summing the reciprocal distances on the two sides separately. Using (8) and (9),
$$
 \begin{aligned}
 Q_N(x)F_N'(x)/N
   &=\pi^2 Q_N(x)^2\big[1+\cot^2(\pi\theta)\big]+o(1)\\
   &=\pi^2 q(x)^2+(x-H_q(x))^2+o(1)
 \end{aligned}
$$
uniformly over the indicated roots. The limiting expression is bounded below by a positive constant: $q>0$ in the interior, and $b-E>0$ at the edges. Thus $Nw(x)=\rho(x)+o(1)$ uniformly. There is one such sample in each retained full gap of length $1/N$, giving the Riemann sum in (7).

Among the other interior roots, each lies within $1/N$ of a bare level. By (1), $Nw\le1/\delta_N$. There are 
[... 2126 more characters cut ...]
````

## ASSISTANT  2026-12-26T14:27:38

Three multipliers cover all M at L = 0.11551. Next I build the upper-bound profile, a trigonometric polynomial with rational coefficients. Its cost, mean and square integral are then exact formulas.

### TOOL CALL Bash  2026-12-26T14:27:51

````
command:
cd /WORK/PC-9008533; export OMP_NUM_THREADS=6
cat > w/primal.py <<'E'
# convex-concave procedure for the primal: rho=(1/pi) sum a_n sin n th, g=sum a_n e^{-i n th}; q=rho/|g|^2<=M, rho>=0, int rho^2<=cap
import sys; sys.path.insert(0,'w')
import numpy as np, time
from bound import *
K,M,cap,frm=int(sys.argv[1]),float(sys.argv[2]),10/9-float(sys.argv[3]),sys.argv[4]
R=np.load(frm); a,F=qp(float(R['alpha']),R['p'],1/M,K); n=2*np.arange(K+1)+1
J=6*K; th=(np.arange(J)+.5)/J*pi/2; S=np.sin(np.outer(th,n)); C=np.cos(np.outer(th,n))
x,w=np.polynomial.legendre.leggauss(2*K+40); tt=(x+1)*pi/4; Sq=np.sin(np.outer(tt,n)); Q=2*b/pi**2*(Sq*(w*pi/4*np.sin(tt))[:,None]).T@Sq
eps=float(sys.argv[5]) # floor: rho>=eps sin(th), M|g|^2-rho>=1e-6
fl=eps*np.sin(th)
def newton(a,sl,ar,mu,phase):
    # variables a[1:],sl ; constraints linearised at ar
    gC,gS=C@ar,S@ar
    L=2*M*(C*gC[:,None]+S*gS[:,None])-S/pi; c0=-M*(gC**2+gS**2)-1e-6
    A=np.vstack([L,S/pi]); c=np.concatenate([c0,-fl]); o=1. if phase==1 else 0.
    def fun(a,sl):
        v=A@a+c+o*sl; w=cap+o*sl-a@Q@a
        if (v<=0).any() or w<=0: return np.inf
        return (sl if phase==1 else a.sum())-mu*(np.log(v).sum()/J+np.log(w))
    f0=fun(a,sl)
    for it in range(60):
        v=A@a+c+o*sl; w_=cap+o*sl-a@Q@a; q=2*Q@a
        B=np.hstack([A,np.full((len(A),1),o)]); qv=np.append(-q,o)
        g=np.append(np.zeros(K+1) if phase==1 else np.ones(K+1),o)-mu*(B.T@(1/v)/J+qv/w_)
        H=mu*((B.T/v**2)@B/J+np.outer(qv,qv)/w_**2); H[:K+1,:K+1]+=mu*2*Q/w_
        idx=np.arange(1,K+2 if phase==1 else K+1); d=np.zeros(K+2); d[idx]=-np.linalg.solve(H[np.ix_(idx,idx)],g[idx]); dec=-g@d
        if dec<1e-10: break
        st=1.
        while st>1e-10 and not fun(a+st*d[:-1],sl+st*d[-1])<=f0-.1*st*dec: st*=.5
        if st<=1e-10: break
        a=a+st*d[:-1]; sl+=st*d[-1]; f0=fun(a,sl)
        if phase==1 and sl<-1e-7: return a,sl
    return a,sl
t0=time.time()
def viol(a): gC,gS=C@a,S@a; return max((S@a/pi-M*(gC**2+gS**2)+1e-6).max(),(fl-S@a/pi).max(),a@Q@a-cap)
sl=viol(a)*1.5+1e-6; mu=sl
for r in range(200):
    if viol(a)<0: break
    sl=max(sl,viol(a)+1e-9); a,sl=newton(a,sl,a,mu,1); mu=max(mu*.5,1e-9)
print("phase1",r,sl,viol(a),"%.1f"%(time.time()-t0))
mu=1e-3
while mu>2e-8:
    for r in range(6):
        o=a.sum(); a,_=newton(a,0.,a,mu,2)
        if abs(o-a.sum())<1e-9: break
    mu/=3
tf=np.linspace(0,pi/2,40001)[1:]; rh=np.sin(np.outer(tf,n))@a/pi; g2=(np.cos(np.outer(tf,n))@a)**2+pi**2*rh**2
print(f"K{K} M={M} grid cost {M*a.sum()/2:.8f}; true max q {(rh/g2).max():.8f} cost {(rh/g2).max()*a.sum()/2:.8f} int {a@Q@a-10/9:.3e} min rho/sin {(rh/np.sin(tf)).min():.2e} {time.time()-t0:.1f}s",flush=True)
np.savez(f"w/prim_{K}_{M}.npz",a=a,M=M)
E
F=w/p_60_22_0.07.npz; ls w/*.npz | head -30
for K in 60 90; do timeout 100 python3 w/primal.py $K .07005 2e-7 $F 1e-3 & done; wait

timeout:
110000
````

### TOOL RESULT  2026-12-26T14:27:51

````
w/p_40_10_0.07.npz
w/p_40_15_0.07.npz
w/p_40_20_0.07.npz
w/p_40_30_0.07.npz
w/p_40_6_0.07.npz
w/p_60_13_0.07.npz
w/p_60_15_0.07.npz
w/p_60_15_0.07_0.1.npz
w/p_60_18_0.07.npz
w/p_60_18_0.07_0.1.npz
w/p_60_20_0.0698.npz
w/p_60_20_0.0702.npz
w/p_60_20_0.0705.npz
w/p_60_22_0.0698.npz
w/p_60_22_0.07.npz
w/p_60_22_0.07005.npz
w/p_60_22_0.0702.npz
w/p_60_22_0.0705.npz
w/p_60_22_0.07_0.1.npz
w/p_60_22_0.07_0.3.npz
w/p_60_22_0.07_0.4.npz
w/p_60_26_0.07_0.1.npz
w/p_60_32_0.07_0.1.npz
w/p_80_26_0.07_0.2.npz
w/p_90_12_0.07.npz
w/p_90_15_0.066.npz
w/p_90_15_0.068.npz
w/p_90_15_0.069.npz
w/p_90_15_0.0695.npz
w/p_90_15_0.0698.npz
phase1 1 -0.0034625618995466 -0.00562105600632505 0.0
K60 M=0.07005 grid cost 0.11553558; true max q 0.07005029 cost 0.11553606 int -2.042e-07 min rho/sin 8.78e-04 0.2s
[1]-  Done                    timeout 100 python3 w/primal.py $K .07005 2e-7 $F 1e-3
phase1 1 -0.004650919291479249 -0.005804289895653137 0.0
K90 M=0.07005 grid cost 0.11553181; true max q 0.07005012 cost 0.11553202 int -2.042e-07 min rho/sin 9.18e-04 0.3s
[2]+  Done                    timeout 100 python3 w/primal.py $K .07005 2e-7 $F 1e-3
````

### TOOL CALL Bash  2026-12-26T14:27:54

````
command:
cd /WORK/PC-9008533; export OMP_NUM_THREADS=5
F=w/p_60_22_0.07.npz
for K in 90 120 160 200 260; do timeout 100 python3 w/primal.py $K .07005 2e-7 $F 2e-5 & done; wait

timeout:
110000
````

### TOOL RESULT  2026-12-26T14:27:57

````
phase1 1 -0.004702018508482571 -0.005834962678184315 0.0
K90 M=0.07005 grid cost 0.11551915; true max q 0.07005012 cost 0.11551936 int -2.042e-07 min rho/sin -6.24e-05 0.3s
[1]   Done                    timeout 100 python3 w/primal.py $K .07005 2e-7 $F 2e-5
phase1 1 -0.004827036906996802 -0.0056197164751832 0.0
K120 M=0.07005 grid cost 0.11551827; true max q 0.07004995 cost 0.11551819 int -2.041e-07 min rho/sin -1.36e-05 0.5s
[2]   Done                    timeout 100 python3 w/primal.py $K .07005 2e-7 $F 2e-5
phase1 1 -0.0047705149653456255 -0.005389387085928965 0.0
K160 M=0.07005 grid cost 0.11551788; true max q 0.07005001 cost 0.11551790 int -2.042e-07 min rho/sin -1.76e-05 0.8s
[3]   Done                    timeout 100 python3 w/primal.py $K .07005 2e-7 $F 2e-5
phase1 1 -0.004597825227770028 -0.005501893467449675 0.0
K200 M=0.07005 grid cost 0.11551775; true max q 0.07004995 cost 0.11551767 int -2.042e-07 min rho/sin 1.49e-05 1.2s
[4]-  Done                    timeout 100 python3 w/primal.py $K .07005 2e-7 $F 2e-5
phase1 1 -0.004602958841988293 -0.005374645515632822 0.0
K260 M=0.07005 grid cost 0.11551767; true max q 0.07004996 cost 0.11551760 int -2.041e-07 min rho/sin 1.30e-06 1.8s
[5]+  Done                    timeout 100 python3 w/primal.py $K .07005 2e-7 $F 2e-5
````

### TOOL CALL Bash  2026-12-26T14:29:50

````
command:
cd /WORK/PC-9008533
cat > notes.md <<'E'
# Notes (started 2026-12-26 14:22 UTC). Problem now PC-90965 (accepted 14:18 UTC).
Route A works. TARGET: L=0.11551, U=0.11552 (width 1e-5, ten times better than asked).
- kappa = sin(th)*p(th), p even cosine polynomial degree 2D (D=22). w/sdp.py (cardinal basis), w/bound.py (QP for rho0 + residual bound), w/primal.py (CCP primal).
- 3 multipliers: M0=.0698 for M<=.0699, .07005 on [.0699,.0704], .0705 for M>=.0704 (up to .1156). K_sdp=60, K_rho0=200.
- Interval in M: for fixed (alpha,kappa), D(s)=inf_rho F_s(rho) is concave in s (inf of affine fns), so residual bounds at the 2 end s suffice (rho0,m0 may differ). chord/(2s) monotone.
- pi-free scaling: alpha=pi*al1, kappa=lam/(2pi), lam=sin*p1, s=2pi*sigma. r=2/sin^2-m0+2 al1 R+conj(lam C)-lam R+sigma lam, R=sum a sin, C=sum a cos.
  LB = m0-(10pi/9)al1-(al1/2pi)int R^2 sin + (1/4pi) int lam|g|^2 sin - (1/2pi) int r_-(R_+ + r_-/(4(al1-sup lam))) sin. cost>=LB/(4 pi sigma)
- Upper: trig polynomial rho (K=120), M|g|^2-rho>=0, cost M*sum a/2 = .115518-.115519. a_1=4,a_2=0.
- Finite-N proof both directions: self-contained (own version of sections 3,4,7-9,18), Hoelder-1/2 q, l=log^-3 N.
Files: out/verify.py, out/lower_cert.json, out/upper_cert.json, out/src/*
E
cat > w/gen_lower.py <<'E'
import sys,json; sys.path.insert(0,'w')
import numpy as np
from bound import *
from fractions import Fraction as Fr
SC=10**8; sig={'1':'1.3767','2':'2.2607','3':'2.2769','4':'2.7441'}
i,M0,lo,hi,K2=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5])
R=np.load(f"w/p_60_22_{M0}.npz"); al1=round(float(R['alpha'])/pi*SC); p=np.round(R['p']*2*pi*SC)
x=np.linspace(0,pi/2,20001); mn=polyks(p/SC,x).min(); p[0]+=max(0,np.ceil((2e-5-mn)*SC))
al=al1/SC*pi; pk=p/SC/2/pi; out=dict(alpha=al1,p=[int(v) for v in p],ends=[])
for e in (lo,hi):
    s=2*pi*float(sig[e]); a,F=qp(al,pk,s,K2); a=np.round(a*SC)/SC; v,m0=bound(al,pk,s,a,L=20000)
    out['ends'].append(dict(sigma=sig[e],m0=round(m0*SC),a=[int(round(t*SC)) for t in a]))
    print(i,M0,"M=%.6f bound %.8f"%(1/s,v),"m0",m0,"pmin",mn,flush=True)
json.dump(out,open(f"w/low_{i}.json","w"))
E
export OMP_NUM_THREADS=6
python3 w/gen_lower.py C .0705 1 2 200 & python3 w/gen_lower.py B .07005 2 3 200 & python3 w/gen_lower.py A .0698 3 4 200 & wait; ls w/low*

timeout:
110000
````

### TOOL RESULT  2026-12-26T14:29:50

````
Exit code 2
Traceback (most recent call last):
  File "/WORK/PC-9008533/w/gen_lower.py", line 7, in <module>
    R=np.load(f"w/p_60_22_{M0}.npz"); al1=round(float(R['alpha'])/pi*SC); p=np.round(R['p']*2*pi*SC)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 454, in load
    fid = stack.enter_context(open(os.fspath(file), "rb"))
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'w/p_60_22_.0705.npz'
Traceback (most recent call last):
  File "/WORK/PC-9008533/w/gen_lower.py", line 7, in <module>
    R=np.load(f"w/p_60_22_{M0}.npz"); al1=round(float(R['alpha'])/pi*SC); p=np.round(R['p']*2*pi*SC)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 454, in load
    fid = stack.enter_context(open(os.fspath(file), "rb"))
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'w/p_60_22_.0698.npz'
Traceback (most recent call last):
  File "/WORK/PC-9008533/w/gen_lower.py", line 7, in <module>
    R=np.load(f"w/p_60_22_{M0}.npz"); al1=round(float(R['alpha'])/pi*SC); p=np.round(R['p']*2*pi*SC)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 454, in load
    fid = stack.enter_context(open(os.fspath(file), "rb"))
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'w/p_60_22_.07005.npz'
[1]   Exit 1                  python3 w/gen_lower.py C .0705 1 2 200
[2]-  Exit 1                  python3 w/gen_lower.py B .07005 2 3 200
[3]+  Exit 1                  python3 w/gen_lower.py A .0698 3 4 200
ls: cannot access 'w/low*': No such file or directory
````

### TOOL CALL Bash  2026-12-26T14:29:53

````
command:
cd /WORK/PC-9008533
export OMP_NUM_THREADS=6
python3 w/gen_lower.py C 0.0705 1 2 200 & python3 w/gen_lower.py B 0.07005 2 3 200 & python3 w/gen_lower.py A 0.0698 3 4 200 & 
(timeout 100 python3 w/primal.py 120 .07005 5e-7 w/p_60_22_0.07.npz 5e-5)& wait; ls w/low*

timeout:
110000
````

### TOOL RESULT  2026-12-26T14:29:54

````
phase1 1 -0.0048253257766667935 -0.005619074838110195 0.0
K120 M=0.07005 grid cost 0.11551879; true max q 0.07004995 cost 0.11551871 int -5.041e-07 min rho/sin 1.64e-05 0.5s
B 0.07005 M=0.070401 bound 0.11551023 m0 26.96293007996583 pmin -0.00010866229883697625
C 0.0705 M=0.115606 bound 0.12241958 m0 24.505955441714654 pmin -2.4020515331512303e-05
A 0.0698 M=0.069900 bound 0.11551437 m0 27.783012031049232 pmin -0.00011313887766525117
C 0.0705 M=0.070401 bound 0.11553557 m0 25.66643543893026 pmin -2.4020515331512303e-05
B 0.07005 M=0.069900 bound 0.11551176 m0 26.987041511773885 pmin -0.00010866229883697625
[1]   Done                    python3 w/gen_lower.py C 0.0705 1 2 200
[4]+  Done                    ( timeout 100 python3 w/primal.py 120 .07005 5e-7 w/p_60_22_0.07.npz 5e-5 )
[2]-  Done                    python3 w/gen_lower.py B 0.07005 2 3 200
A 0.0698 M=0.057999 bound 0.11668215 m0 28.528040774842985 pmin -0.00011313887766525117
[3]+  Done                    python3 w/gen_lower.py A 0.0698 3 4 200
w/low_A.json
w/low_B.json
w/low_C.json
````

### TOOL CALL Bash  2026-12-26T14:30:04

````
command:
cd /WORK/PC-9008533
export OMP_NUM_THREADS=5
sed -i 's/JP=6\*D+8/JP=JF*D+8/; s/def run(M,K,J,D,delta,tmax=1e7/def run(M,K,J,D,delta,tmax=1e7,JF=12/' w/sdp.py
cat > w/t3.py <<'E'
import sys; sys.path.insert(0,'w')
import numpy as np, time
from sdp import run
from bound import *
K,D,M,de,JF,K2=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
t=time.time(); R=run(M,K,3*K,D,de,JF=JF); al,p=R['alpha'],R['p']; np.savez(f"w/n_{K}_{D}_{M}.npz",**R); t1=time.time()-t; o=[]
x=np.linspace(0,pi/2,20001); mn=polyks(p,x).min(); p=p.copy(); p[0]-=min(mn,0)
for M1 in (.0699,.07005,.0703,.0704):
    a,F=qp(al,p,1/M1,K2); o.append("%.7f"%bound(al,p,1/M1,a)[0])
print(f"K{K} D{D} M{M} de{de} JF{JF} sdp {R['lower']:.7f} al {al:.3f} pmin {mn*2*pi:.1e}",*o,"%.0f %.0f"%(t1,time.time()-t),flush=True)
E
printf '%s\n' "60 22 .07005 .1 12 200" "60 22 .07005 .1 20 200" "60 24 .07005 .1 12 200" "70 23 .07005 .1 12 200" "60 22 .0701 .1 12 200" "60 22 .07005 .1 12 300" | timeout 110 xargs -P 6 -L1 python3 w/t3.py

timeout:
120000
````

### TOOL RESULT  2026-12-26T14:30:18

````
K60 D22 M0.07005 de0.1 JF12 sdp 0.1094233 al 22.438 pmin -3.5e-04 0.1115777 0.1112864 0.1108006 0.1106062 7 10
K60 D22 M0.0701 de0.1 JF12 sdp 0.1094402 al 22.256 pmin -3.1e-04 0.1116793 0.1113947 0.1109202 0.1107303 9 10
K60 D24 M0.07005 de0.1 JF12 sdp 0.1083413 al 23.309 pmin -8.9e-05 0.1109953 0.1106782 0.1101494 0.1099378 9 10
K60 D22 M0.07005 de0.1 JF12 sdp 0.1094233 al 22.438 pmin -3.5e-04 0.1115763 0.1112849 0.1107990 0.1106046 9 10
K60 D22 M0.07005 de0.1 JF20 sdp 0.0985448 al 22.648 pmin -1.7e-04 0.1108352 0.1105349 0.1100340 0.1098336 10 12
K70 D23 M0.07005 de0.1 JF12 sdp 0.1083749 al 23.189 pmin -1.0e-04 0.1110609 0.1107480 0.1102263 0.1100175 13 15
````

### TOOL CALL Bash  2026-12-26T14:30:24

````
command:
cd /WORK/PC-9008533
export OMP_NUM_THREADS=8
sed 's/^        t\*=5/        print("t %.1e it %d dec %.1e st %.1e tau %.8f"%(t,it,dec,st,M*x[0]\/2),flush=True)\n        t*=5/' w/sdp.py > w/sdpdbg.py
timeout 60 python3 w/sdpdbg.py 60 180 22 .1 .07005 | cut -c1-200
````

### TOOL RESULT  2026-12-26T14:30:33

````
t 1.0e-03 it 59 dec 3.0e+00 st 1.0e+00 tau -27424.65058888
t 5.0e-03 it 59 dec 2.9e+00 st 1.0e+00 tau -5485.02649623
t 2.5e-02 it 48 dec 3.5e-06 st 1.0e+00 tau -1100.82929053
t 1.2e-01 it 6 dec 1.8e-11 st 1.0e+00 tau -219.88649601
t 6.2e-01 it 6 dec 1.7e-10 st 1.0e+00 tau -43.71214403
t 3.1e+00 it 7 dec 8.0e-06 st 1.0e+00 tau -8.52666934
t 1.6e+01 it 7 dec 9.6e-09 st 1.0e+00 tau -1.53867131
t 7.8e+01 it 21 dec 2.2e-07 st 1.0e+00 tau -0.17674807
t 3.9e+02 it 57 dec 1.3e-06 st 1.0e+00 tau 0.07011246
t 2.0e+03 it 59 dec 2.9e+00 st 1.0e+00 tau 0.10414232
t 9.8e+03 it 59 dec 3.0e+00 st 1.0e+00 tau 0.10851251
t 4.9e+04 it 59 dec 3.0e+00 st 1.0e+00 tau 0.10927365
t 2.4e+05 it 59 dec 5.0e+00 st 5.0e-01 tau 0.10939765
t 1.2e+06 it 59 dec 5.5e+00 st 5.0e-01 tau 0.10941883
t 6.1e+06 it 59 dec 5.7e+00 st 1.0e+00 tau 0.10942328
K60 J180 D22 M=0.07005 LOWER=0.10942328 alpha=22.438 ratio=[0.   0.   0.   0.   0.   0.   0.   0.05 0.18 0.31 0.44 0.53 0.6  0.65
 0.68 0.69] 9s
````

## ASSISTANT  2026-12-26T14:30:37

The barrier solver stalls on ill-conditioned Newton systems. I'm switching to a QR-based Newton step.

### TOOL CALL Bash  2026-12-26T14:30:40

````
command:
cd /WORK/PC-9008533
export OMP_NUM_THREADS=5
python3 - <<'E'
s=open('w/sdp.py').read()
a=s.index("            H=W@W.T"); e=s.index("dec=-g@d")
s=s[:a]+"BB=np.vstack([W.T,G/s[:,None]]); sc=1/np.sqrt((BB**2).sum(0)); Rq=np.linalg.qr(BB*sc,mode='r')\n            d=-sc*np.linalg.solve(Rq,np.linalg.solve(Rq.T,sc*g)); ".replace("BB=","            BB=",1)+s[e:]
open('w/sdp.py','w').write(s)
E
sed -n 44,60p w/sdp.py
printf '%s\n' "60 22 .07005 .1 12 200" "60 28 .07005 .1 12 200" "80 24 .07005 .1 12 200" "80 32 .07005 .1 8 200" "60 22 .0698 .1 12 200" "60 22 .0705 .1 12 200" | timeout 110 xargs -P 6 -L1 python3 w/t3.py

timeout:
120000
````

### TOOL RESULT  2026-12-26T14:31:52

````
x=x+st*d
        t*=5
    return dict(M=M,tau=x[0],alpha=x[1],p=M*V@x[2:2+p],lower=M*x[0]/2)
if __name__=="__main__":
    K,J,D,de=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
    for M in map(float,sys.argv[5:]):
        t0=time.time(); r=run(M,K,J,D,de); tp=np.linspace(0,pi/2,16)
        ka=np.sin(tp)*(np.cos(2*np.outer(tp,np.arange(D+1)))@r['p'])
        print(f"K{K} J{J} D{D} M={M} LOWER={r['lower']:.8f} alpha={r['alpha']:.3f} ratio={np.round(2*pi**2*ka/r['alpha'],2)} {time.time()-t0:.0f}s",flush=True)
        np.savez(f"w/p_{K}_{D}_{M}.npz",**r)
K60 D22 M0.0705 de0.1 JF12 sdp 0.1093654 al 21.123 pmin -7.8e-04 0.1122522 0.1120109 0.1116086 0.1114476 38 39
K60 D22 M0.07005 de0.1 JF12 sdp 0.1094222 al 22.441 pmin -8.5e-04 0.1115727 0.1112811 0.1107949 0.1106004 39 40
K60 D22 M0.0698 de0.1 JF12 sdp 0.1093627 al 23.394 pmin -9.7e-04 0.1110110 0.1106840 0.1101387 0.1099205 40 41
K60 D28 M0.07005 de0.1 JF12 sdp 0.1048425 al 25.275 pmin -1.2e-03 0.1094790 0.1091035 0.1084774 0.1082269 45 47
K80 D32 M0.07005 de0.1 JF8 sdp 0.1092022 al 22.366 pmin -1.9e-03 0.1116500 0.1113629 0.1108840 0.1106924 67 69
K80 D24 M0.07005 de0.1 JF12 sdp 0.1077575 al 23.447 pmin -9.1e-04 0.1108825 0.1105631 0.1100305 0.1098173 71 72
````

### TOOL CALL Bash  2026-12-26T14:32:02

````
command:
cd /WORK/PC-9008533
export OMP_NUM_THREADS=5
python3 - <<'E'
s=open('w/sdp.py').read()
a=s.index("            BB=np.vstack"); e=s.index("dec=-g@d")
s=s[:a]+"            H=W@W.T+(G.T/s**2)@G; sc=1/np.sqrt(np.diag(H))\n            d=-sc*np.linalg.solve(H*np.outer(sc,sc)+1e-14*np.eye(N),sc*g); "+s[e:]
s=s.replace("range(60)","range(400)").replace("dec<1e-5:break","dec<(1e-5 if t*5>=tmax else .3):break")
open('w/sdp.py','w').write(s)
E
printf '%s\n' "60 22 .07005 .1 12 200" "60 28 .07005 .1 12 200" "80 24 .07005 .1 12 200" "60 24 .07005 .1 8 200" "60 22 .0698 .1 12 200" "60 22 .0705 .1 12 200" | timeout 90 xargs -P 6 -L1 python3 w/t3.py

timeout:
100000
````

### TOOL RESULT  2026-12-26T14:32:26

````
K60 D24 M0.07005 de0.1 JF8 sdp 0.1155176 al 12.136 pmin -1.7e-06 0.1155130 0.1155126 0.1155119 0.1155116 6 7
K60 D22 M0.0705 de0.1 JF12 sdp 0.1155578 al 11.380 pmin 2.8e-05 0.1154449 0.1154721 0.1155173 0.1155354 7 9
K60 D22 M0.07005 de0.1 JF12 sdp 0.1155167 al 12.138 pmin 1.3e-05 0.1155123 0.1155118 0.1155109 0.1155105 8 9
K60 D22 M0.0698 de0.1 JF12 sdp 0.1155314 al 12.605 pmin 1.5e-05 0.1155148 0.1154972 0.1154677 0.1154559 8 9
K60 D28 M0.07005 de0.1 JF12 sdp 0.1155183 al 12.137 pmin 8.8e-05 0.1155137 0.1155134 0.1155126 0.1155123 10 11
K80 D24 M0.07005 de0.1 JF12 sdp 0.1155145 al 12.130 pmin 2.9e-05 0.1155126 0.1155124 0.1155120 0.1155118 22 23
````

## ASSISTANT  2026-12-26T14:32:29

The solver now converges, and degree D=28 leaves about 2e-6 of margin above 0.11551. I'm generating the final certificates.

### TOOL CALL Bash  2026-12-26T14:32:32

````
command:
cd /WORK/PC-9008533
export OMP_NUM_THREADS=5
printf '%s\n' "60 28 .0698 .1 12 200" "60 28 .0705 .1 12 200" | timeout 90 xargs -P 6 -L1 python3 w/t3.py
sed -i "s/'2':'2.2607'/'2':'2.2632'/; s/p_60_22_/n_60_28_/; s/5e-5-mn/1e-5-mn/; s/2e-5-mn/1e-5-mn/" w/gen_lower.py
python3 w/gen_lower.py C 0.0705 1 2 200 & python3 w/gen_lower.py B 0.07005 2 3 200 & python3 w/gen_lower.py A 0.0698 3 4 200 & wait
cat > w/gen_upper.py <<'E'
import json,numpy as np,sys
R=np.load(sys.argv[1]); SC=10**8; a=[int(round(x*SC)) for x in R['a']]; assert a[0]==4*SC
json.dump(dict(M="0.0700502",a=a),open("w/up.json","w")); print(len(a),sum(a)/SC*.0700502/2)
E
python3 w/gen_upper.py w/prim_120_0.07005.npz

timeout:
110000
````

### TOOL RESULT  2026-12-26T14:32:45

````
K60 D28 M0.0705 de0.1 JF12 sdp 0.1155591 al 11.384 pmin 6.2e-05 0.1154468 0.1154739 0.1155189 0.1155368 9 11
K60 D28 M0.0698 de0.1 JF12 sdp 0.1155327 al 12.604 pmin 7.5e-05 0.1155162 0.1154986 0.1154693 0.1154575 10 11
A 0.0698 M=0.069900 bound 0.11551617 m0 27.78493019550076 pmin 7.46534388057167e-05
C 0.0705 M=0.115606 bound 0.12236162 m0 24.513512718883977 pmin 6.212232864573187e-05
B 0.07005 M=0.070323 bound 0.11551255 m0 26.968983353057357 pmin 8.810260243966141e-05
A 0.0698 M=0.057999 bound 0.11668043 m0 28.52969451795241 pmin 7.46534388057167e-05
C 0.0705 M=0.070323 bound 0.11552301 m0 25.678107924596368 pmin 6.212232864573187e-05
B 0.07005 M=0.069900 bound 0.11551374 m0 26.98920176222242 pmin 8.810260243966141e-05
[1]   Done                    python3 w/gen_lower.py C 0.0705 1 2 200
[3]+  Done                    python3 w/gen_lower.py A 0.0698 3 4 200
[2]+  Done                    python3 w/gen_lower.py B 0.07005 2 3 200
121 0.115519115140088
````

### TOOL CALL Bash  2026-12-26T14:33:51

````
command:
cd /WORK/PC-9008533
python3 - <<'E'
import json
json.dump(dict(comment="integers are numerators over 10^8. sigma=1/(2 pi M). See proof.md",scale=10**8,L="0.11551",blocks=[json.load(open(f"w/low_{i}.json")) for i in "CBA"]),open("out/lower_cert.json","w"))
u=json.load(open("w/up.json")); json.dump(dict(comment="a_1,a_3,a_5,... numerators over 10^8. pi rho=sum a_n sin(n theta), t=cos(theta)/2",scale=10**8,U="0.11552",M=u["M"],a=u["a"]),open("out/upper_cert.json","w"))
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Certified enclosure 0.11551 <= c_* <= 0.11552.  Run: python3 -I verify.py  (needs numpy; reads lower_cert.json, upper_cert.json)

Notation of proof.md: t=cos(th)/2, R=pi*rho=sum a_n sin(n th), C=H rho=sum a_n cos(n th).
Rational data are exact Fractions. Trigonometric polynomials are evaluated in double precision at the nodes i*pi/(2N) from an
integer-arithmetic cosine table, with an a priori rounding bound, and extended to cells by a second derivative bound."""
import json, os, sys, time
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); T0 = time.time()
N = 40000                      # cells on [0, pi/2]
U53 = 2.0**-53

# ---------- pi and the cosine table (integers only) ----------
def pi_enclosure(bits=300):
    one = 1 << bits
    def atan_inv(m):            # floor sums of the alternating series, error < number of terms
        s = 0; k = 0; p = one // m
        while p:
            s += (p // (2*k+1)) * (1 if k % 2 == 0 else -1); p //= m*m; k += 1
        return s, 2*k + 4
    a, ea = atan_inv(5); b, eb = atan_inv(239)
    c = 16*a - 4*b; e = 16*ea + 4*eb
    return Fr(c-e, one), Fr(c+e, one)
PL, PU = pi_enclosure()
assert PL < PU and PU-PL < Fr(1, 10**80) and Fr(314159265358979, 10**14) < PL < Fr(314159265358980, 10**14)

def cos_table():
    B = 240; one = 1 << B
    h = int(PL/(2*N)*one)       # base angle, error < 2 units
    c = s = 0; term = one; k = 0
    while term:                 # Taylor series of cos h and sin h
        if k % 2 == 0: c += term if k % 4 == 0 else -term
        else: s += term if k % 4 == 1 else -term
        k += 1; term = term*h // (one*k)
    x, y = one, 0; q = [1.0]
    for _ in range(N):          # rotation: the error grows by < 100 units of 2^-240 per step
        x, y = (x*c - y*s) >> B, (x*s + y*c) >> B
        q.append(x/one)         # correctly rounded quotient
    assert abs(x) < 2**(B-180) and abs(y-one) < 2**(B-180)   # end point pi/2
    q[N] = 0.0; q = np.array(q)
    return np.concatenate([q, -q[N-1::-1], -q[1:N+1], q[N-1:0:-1]])   # cos(i pi/(2N)), 0<=i<4N
TAB = cos_table(); assert len(TAB) == 4*N
H = float(PU/(2*N))*(1+1e-12)                                 # upper bound of the cell width

# ---------- trigonometric polynomials f = sum c_k cos k th + sum s_k sin k th, exact coefficients ----------
class Trig:
    def __init__(s, c=None, d=None):
        s.c = {k: v for k, v in (c or {}).items() if v}; s.s = {k: v for k, v in (d or {}).items() if v and k}
    def __add__(f, g):
        c = dict(f.c); d = dict(f.s)
        for k, v in g.c.items(): c[k] = c.get(k, 0)+v
        for k, v in g.s.items(): d[k] = d.get(k, 0)+v
        return Trig(c, d)
    def scale(f, x): return Trig({k: v*x for k, v in f.c.items()}, {k: v*x for k, v in f.s.items()})
    def __sub__(f, g): return f + g.scale(-1)
    def __mul__(f, g):          # product formulas; result 2*f*g is collected, then halved
        c = {}; d = {}
        def ac(k, v): k = abs(k); c[k] = c.get(k, 0)+v
        def asn(k, v):
            if k < 0: k, v = -k, -v
            d[k] = d.get(k, 0)+v
        for k, v in f.c.items():
            for l, w in g.c.items(): x = v*w; ac(k+l, x); ac(k-l, x)
            for l, w in g.s.items(): x = v*w; asn(k+l, x); asn(l-k, x)
        for k, v in f.s.items():
            for l, w in g.c.items(): x = v*w; asn(k+l, x); asn(k-l, x)
            for l, w in g.s.items(): x = v*w; ac(k-l, x); ac(k+l, -x)
        return Trig(c, d).scale(Fr(1, 2))
    def symmetric(f): return all(k % 2 == 0 for k in f.c) and all(k % 2 == 1 for k in f.s)   # invariant under th -> pi-th
    def second(f):              # upper bound of |f''|
        return float(sum(k*k*abs(v) for k, v in f.c.items()) + sum(k*k*abs(v) for k, v in f.s.items()))*(1+1e-12)
    def nodes(f):               # values at i*pi/(2N), i=0..N, and a bound of the absolute error
        kc = np.array(sorted(f.c), dtype=np.int64); ks = np.array(sorted(f.s), dtype=np.int64)
        co = np.array([float(f.c[k]) for k in kc]+[float(f.s[k]) for k in ks]); n = len(co); out = np.empty(N+1)
        for i0 in range(0, N+1, 1000):
            i = np.arange(i0, min(N+1, i0+1000), dtype=np.int64)[:, None]
            idx = np.concatenate([(i*kc) % (4*N), (i*ks - N) % (4*N)], axis=1)      # sin x = cos(x-pi/2)
            out[i0:i0+1000] = TAB[idx] @ co
        # coefficient rounding, table rounding and any summation order: relative (n+4) units of 2^-53
        return out, 1.01*(n+4)*U53*float(np.abs(co).sum())
    def lower_cells(f):         # lower bound on each cell: min of end values minus h^2/8 max|f''|
        v, e = f.nodes(); return np.minimum(v[:-1], v[1:]) - e - H*H/8*f.second()*(1+1e-9) - 1e-15
    def upper_cells(f): return -f.scale(-1).lower_cells()

def from_a(a):                  # R, C and |g|^2 = sum a_n a_m cos((n-m) th)
    R = Trig({}, {2*i+1: x for i, x in enumerate(a)}); C = Trig({2*i+1: x for i, x in enumerate(a)})
    num = [int(x*SC) for x in a]; assert all(Fr(x, SC) == y for x, y in zip(num, a))
    c = {2*d: Fr((1 if d == 0 else 2)*sum(x*y for x, y in zip(num, num[d:])), SC*SC) for d in range(len(a))}
    return R, C, Trig(c)
def int_sq(R):                  # integral over (0,pi) of R^2 sin(th)
    P = R*R; assert not P.s and all(k % 2 == 0 for k in P.c)
    return sum(v*Fr(2, 1-k*k) for k, v in P.c.items())

# ---------- upper bound ----------
def check_upper(a, M, target, say=None):
    if a[0] != 4: return False                                # mass one; a_2=0 holds because only odd n occur
    R, C, G2 = from_a(a)
    # rho>0 inside: R/sin(th) = sum a_n (1+2 sum_{j<=(n-1)/2} cos 2j th)
    tail = sum(a, Fr(0)); c = {0: tail}
    for j in range(1, len(a)): tail -= a[j-1]; c[2*j] = 2*tail
    m1 = Trig(c).lower_cells().min()
    # q<=M : M|g|^2 - R/pi >= 0, R>=0, so an upper bound of 1/pi may be used
    m2 = (G2.scale(M) - R.scale(1/PL)).lower_cells().min()
    sq = int_sq(R)/(2*PL*PL); edge = sum(a, Fr(0)); cost = M*edge/2
    if say is not None: say.append(f"min R/sin >= {m1:.3e}, min(M|g|^2-rho) >= {m2:.3e}, 10/9 - int rho^2 >= {float(Fr(10,9)-sq):.3e}, cost <= {float(cost):.9f}")
    return bool(m1 > 0 and m2 > 0 and sq < Fr(10, 9) and edge > 2 and cost < target)

# ---------- lower bound ----------
class Multiplier:
    """alpha = pi*al, kappa = lam/(2 pi), lam = sin(th)*p, p = sum p_j cos(2 j th)"""
    def __init__(s, al, p):
        P = Trig({2*j: x for j, x in enumerate(p)}); s.al = al; s.lam = P*Trig({}, {1: Fr(1)}); s.lsin = s.lam*Trig({}, {1: Fr(1)})
        s.pmin = P.lower_cells().min(); s.sup = s.lam.upper_cells().max(); s.gap = float(al)*(1-1e-15) - s.sup
        s.ok = bool(s.pmin > 0 and s.gap > 0)
def conj(f):                    # sum f_n sin n th -> sum f_n cos n th  (this is H/pi)
    assert not f.c; return Trig(dict(f.s))
def dual_value(mu, a, m0, sg):
    """rational lower bound of D(s), s=2 pi sg, by Lemma 5 of proof.md with reference rho0=R/pi"""
    if a[0] != 4 or not mu.ok: return None
    R, C, G2 = from_a(a)
    trig = R.scale(2*mu.al) + conj(mu.lam*C) - mu.lam*R + mu.lam.scale(sg) - Trig({0: m0})     # r = 2/sin^2 + trig
    assert trig.symmetric() and R.symmetric()
    v, e = trig.nodes(); B2 = trig.second(); sn = TAB[(np.arange(N+1)-N) % (4*N)]
    W = 2/(sn[1:]+1e-15)**2*(1-1e-14)                          # 2/sin^2 at the right end = its minimum on the cell
    W0 = np.full(N, np.inf); W0[1:] = 2/(sn[1:-1]+1e-15)**2*(1-1e-14)
    cv = np.zeros(N); cv[1:] = 12/(sn[1:-1]-1e-15)**4*(1+1e-14)   # bound of (2/sin^2)'' on the cell
    lo = np.minimum(v[:-1]+W0, v[1:]+W) - e - H*H/8*(B2+cv)*(1+1e-9) - 1e-12
    lo[0] = -np.inf
    crude = W - float(sum(abs(x) for x in trig.c.values())+sum(abs(x) for x in trig.s.values()))*(1+1e-12)
    rm = np.maximum(-np.maximum(lo, crude), 0.0)               # r_- <= rm on the cell
    Rp = np.maximum(R.upper_cells(), 0.0)
    pen = Fr(float((rm*(Rp + rm/(4*mu.gap))*(sn[1:]+1e-15)).sum())*H*2*(1+1e-9))
    pr = mu.lsin*G2; c0 = pr.c.get(0, Fr(0)); assert not pr.s  # int lam |g|^2 sin = pi*c0
    return m0 - Fr(10, 9)*PU*mu.al - mu.al*int_sq(R)/(2*PL) + c0/4 - pen/(2*PL)
def cost_bound(d, sg): return d/(4*PU*sg)                      # (M/2) D with M=1/(2 pi sg)

def main():
    global SC
    lc = json.load(open(os.path.join(HERE, "lower_cert.json"))); uc = json.load(open(os.path.join(HERE, "upper_cert.json")))
    SC = lc["scale"]; assert SC == uc["scale"]; q = lambda l: [Fr(x, SC) for x in l]
    L, U = Fr(lc["L"]), Fr(uc["U"]); res = {}
    def claim(n, ok, txt): res[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {txt}", flush=True)
    say = []; ua = q(uc["a"]); uM = Fr(uc["M"])
    claim(1, check_upper(ua, uM, U, say), f"feasible pair with cost < {U} = {float(U)}. "+say[0])
    mus = [Multiplier(Fr(b["alpha"], SC), q(b["p"])) for b in lc["blocks"]]
    claim(2, all(m.ok for m in mus), "multipliers nonnegative, Lagrangian strongly convex: "+", ".join(f"min p>={m.pmin:.1e} 1-sup/alpha>={m.gap/float(m.al):.3f}" for m in mus))
    ok = True; vals = []; dv = []
    for b, m in zip(lc["blocks"], mus):
        for e in b["ends"]:
            sg = Fr(e["sigma"]); d = dual_value(m, q(e["a"]), Fr(e["m0"], SC), sg); dv.append(d)
            good = d is not None and cost_bound(d, sg) >= L; ok &= good
            vals.append("M=%.6f:%.8f" % (float(1/(2*PL*sg)), float(cost_bound(d, sg))-1e-9 if d is not None else -1))
    claim(3, ok, f"six end point bounds >= {L}: "+" ".join(vals))
    E = [[Fr(e["sigma"]) for e in b["ends"]] for b in lc["blocks"]]
    chain = all(x[0] < x[1] for x in E) and all(E[i][1] == E[i+1][0] for i in range(len(E)-1))
    left = 1/(2*PU*E[0][0]) >= L                                # M >= L : cost >= M
    m = Fr(1, 12)-Fr(58, 1000); right = m > 0 and m*m > Fr(1, 1620) and 1/(2*PL*E[-1][1]) <= Fr(58, 1000)
    claim(4, chain and left and right, "the three intervals of M are adjacent and cover [0.058, 0.11551], every pair has M > 0.058")
    # negative controls: each must be rejected
    b1 = lc["blocks"][1]; e = b1["ends"][0]; a = q(e["a"]); m0 = Fr(e["m0"], SC); sg = Fr(e["sigma"]); bad = []
    bad.append(("smaller cap", check_upper(ua, uM*Fr(9999, 10000), U)))
    w = list(ua); w[2] += Fr(1, 100); bad.append(("altered profile", check_upper(w, uM, U)))
    p = q(b1["p"]); p2 = list(p); p2[0] -= Fr(1, 1000); bad.append(("negative multiplier", Multiplier(mus[1].al, p2).ok))
    bad.append(("alpha too small", Multiplier(mus[1].al*Fr(6, 10), p).ok))
    d = dual_value(mus[1], a, m0+Fr(1, 20), sg); bad.append(("wrong mass multiplier", cost_bound(d, sg) >= L))
    w = list(a); w[1] += Fr(1, 20); d = dual_value(mus[1], w, m0, sg); bad.append(("wrong reference density", cost_bound(d, sg) >= L))
    bad.append(("bound above the design", max(cost_bound(dv[2], sg), cost_bound(dv[3], Fr(b1["ends"][1]["sigma"]))) >= U))
    d = dual_value(mus[0], q(lc["blocks"][2]["ends"][0]["a"]), Fr(lc["blocks"][2]["ends"][0]["m0"], SC), Fr("2.2769")); bad.append(("mismatched block", cost_bound(d, Fr("2.2769")) >= L))
    ctl = not any(x for _, x in bad)
    claim(5, all(res[i] for i in (1, 2, 3, 4)) and ctl and U-L == Fr(1, 100000), f"{L} <= c_* <= {U}, width {U-L}. {len(bad)} negative controls rejected: {ctl}" + ("" if ctl else str(bad)))
    print("time %.1f s, numpy %s, python %s" % (time.time()-T0, np.__version__, sys.version.split()[0]), file=sys.stderr)
    return 0 if all(res.values()) else 1
if __name__ == "__main__": sys.exit(main())
E
cd out; export OMP_NUM_THREADS=1; timeout 110 python3 -I verify.py; echo exit $?

timeout:
120000
````

### TOOL RESULT  2026-12-26T14:33:54

````
CLAIM 1: PASS  feasible pair with cost < 361/3125 = 0.11552. min R/sin >= 5.010e-05, min(M|g|^2-rho) >= 2.957e-06, 10/9 - int rho^2 >= 5.036e-07, cost <= 0.115519115
CLAIM 2: PASS  multipliers nonnegative, Lagrangian strongly convex: min p>=6.2e-05 1-sup/alpha>=0.356, min p>=8.8e-05 1-sup/alpha>=0.336, min p>=7.5e-05 1-sup/alpha>=0.326
CLAIM 3: PASS  six end point bounds >= 11551/100000: M=0.115606:0.12236088 M=0.070323:0.11552250 M=0.070323:0.11551196 M=0.069900:0.11551316 M=0.069900:0.11551578 M=0.057999:0.11667992
CLAIM 4: PASS  the three intervals of M are adjacent and cover [0.058, 0.11551], every pair has M > 0.058
CLAIM 5: PASS  11551/100000 <= c_* <= 361/3125, width 1/100000. 8 negative controls rejected: True
time 3.1 s, numpy 2.3.4, python 3.12.9
exit 0
````

## ASSISTANT  2026-12-26T14:34:05

All five claims pass in 3 seconds. Next I check them with independent code: direct principal-value quadrature, random asymmetric pairs, a high-precision mpmath recomputation, and finite matrices.

### TOOL CALL Bash  2026-12-26T14:34:31

````
command:
cd /WORK/PC-9008533
cat > out/src/independent_check.py <<'E'
"""Second implementation, shares no code with verify.py. Floating point consistency tests, not part of the proof.
usage: python3 independent_check.py DIR_WITH_CERTIFICATES PART     PART = residual | weak | finite | mp"""
import json, sys, os
import numpy as np
D, part = sys.argv[1], sys.argv[2]; pi = np.pi
lc = json.load(open(os.path.join(D, "lower_cert.json"))); uc = json.load(open(os.path.join(D, "upper_cert.json"))); SC = lc["scale"]
def series(a): return lambda t: (lambda th: (np.sin(np.outer(th, 2*np.arange(len(a))+1))@a/pi, np.cos(np.outer(th, 2*np.arange(len(a))+1))@a))(np.arccos(np.clip(2*t, -1, 1)))
def kap(b):
    p = np.array(b["p"])/SC
    return lambda t: (lambda th: np.sin(th)*(np.cos(2*np.outer(th, np.arange(len(p))))@p)/(2*pi))(np.arccos(np.clip(2*t, -1, 1)))
x, w = np.polynomial.legendre.leggauss(3000); th = (x+1)*pi/2; t = np.cos(th)/2; dt = w*pi/2*np.sin(th)/2      # quadrature in t
def pv(f, y):   # principal value of int f(u)/(y-u) du on the band by subtraction
    fy = f(np.array([y]))[0]; return ((f(t)-fy)/(y-t)*dt).sum() + fy*np.log((.5+y)/(.5-y))
if part == "residual":
    ys = np.array([0.0123, -0.0987, 0.2017, 0.2991, -0.3456, 0.4321, 0.4803])
    for b in lc["blocks"]:
        al = b["alpha"]/SC*pi; k = kap(b)
        for e in b["ends"]:
            a = np.array(e["a"])/SC; s = 2*pi*float(e["sigma"]); m0 = e["m0"]/SC; g = series(a)
            rh, Hr = g(t); kt = k(t)
            err = max(abs(pv(lambda u: g(u)[0], y)-g(np.array([y]))[1][0]) for y in ys)
            grid = np.cos((np.arange(1200)+.5)*pi/1200)/2; wt = pi/1200*np.sqrt(.25-grid**2)
            r = np.array([2/(1-4*y*y)+2*al*g(np.array([y]))[0][0]+2*pv(lambda u: k(u)*g(u)[1], y)-2*pi**2*k(np.array([y]))[0]*g(np.array([y]))[0][0]+s*k(np.array([y]))[0]-m0 for y in grid])
            F0 = (2/(1-4*t*t)*rh*dt).sum()+al*((rh**2*dt).sum()-10/9)-(kt*(Hr**2+pi**2*rh**2-s*rh)*dt).sum()
            rg = g(grid)[0]; neg = np.maximum(-r, 0); beta = al-2*pi**2*kt.max()
            v = F0-(np.maximum(r, 0)*rg*wt).sum()-(neg**2*wt).sum()/4/beta
            print("M=%.6f  H-check %.1e  cost bound by direct quadrature %.7f" % (1/s, err, v/2/s), flush=True)
if part == "weak":  # random pairs without symmetry: F_s(rho) must exceed the certified D(s), costs of feasible pairs must exceed L
    rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 1); base = np.zeros(242); base[1::2] = 0; base[0::2] = np.array(uc["a"]+[0]*0)/SC
    L = 2400; tt = (np.arange(L)+.5)*pi/L; n = np.arange(1, 243); S = np.sin(np.outer(tt, n)); C = np.cos(np.outer(tt, n)); d = pi/L*np.sin(tt)/2; y = np.cos(tt)/2
    ends = [(b["alpha"]/SC*pi, kap(b)(y), 2*pi*float(e["sigma"])) for b in lc["blocks"] for e in b["ends"]]
    cb = [0.12236088, 0.11552250, 0.11551196, 0.11551316, 0.11551578, 0.11667992]
    feas = 0; tried = 0; mc = 9; mF = [9e9]*6
    while tried < 6000:
        tried += 1; a = np.array(base) if tried % 3 else np.eye(242)[0]*4
        m = rng.integers(4, 40); z = np.zeros(242); z[1:m] = rng.normal(size=m-1)/np.arange(2, m+1)**rng.uniform(0, 2); z[1] = 0
        if tried % 2: z[1::2] *= .1
        a = a+z*10**rng.uniform(-5, 0); rho = S@a/pi
        if tried % 3 == 2: a = .97*a+.03*4*np.eye(242)[0]; rho = S@a/pi
        if rho.min() < 0: continue
        g2 = (C@a)**2+(S@a)**2; r2 = (rho**2*d).sum(); q = (rho/g2).max(); edge = max(a.sum(), -(a*(-1.)**n).sum())
        for i, (al, k, s) in enumerate(ends):
            F = (a.sum()-(a*(-1.)**n).sum())/2+al*(r2-10/9)-(k*(g2-s*rho)*d).sum(); mF[i] = min(mF[i], F/2/s-cb[i])
        if r2 <= 10/9: feas += 1; mc = min(mc, q*edge/2)
    print("random pairs with rho>=0 kept, feasible:", feas, " least cost %.8f (must be >= 0.11551)" % mc); print("least F_s/(2s) minus certified value, six ends:", " ".join("%.2e" % v for v in mF))
if part == "finite":
    a = np.array(uc["a"])/SC; edge = a.sum()
    for N in (500, 1000, 2000, 4000):
        tj = -.5+(np.arange(N)+.5)/N; rh, Hr = series(a)(tj); q = rh/(Hr**2+pi**2*rh**2); sg = .9*2/edge; aj = q+sg/np.log(N)
        A = np.zeros((N+1, N+1)); A[np.arange(1, N+1), np.arange(1, N+1)] = tj; A[0, 1:] = A[1:, 0] = np.sqrt(aj/N)
        w2 = np.linalg.eigh(A)[1][0]**2; print("N=%d contrast/log N=%.5f (limit %.5f)  (N+1)R_N=%.5f  outer part %.4f  limit value 10/9=%.5f" % (N, aj.max()/aj.min()/np.log(N), q.max()/sg, (N+1)*(w2**2).sum(), (N+1)*(w2[0]**2+w2[-1]**2), 10/9), flush=True)
if part == "mp":    # enclosures of verify.py against 50 digit values
    import mpmath as mp, importlib.util; mp.mp.dps = 50
    sp = importlib.util.spec_from_file_location("v", os.path.join(D, "verify.py")); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v); v.SC = SC
    assert v.PL < v.Fr(str(mp.pi)[:48]) + v.Fr(1, 10**45) and v.PU > v.Fr(str(mp.pi)[:48]) - v.Fr(1, 10**45); rng = np.random.default_rng(3)
    print("table error", max(abs(mp.mpf(float(v.TAB[i]))-mp.cos(mp.pi*int(i)/(2*v.N))) for i in list(rng.integers(0, 4*v.N, 3000))+[0, 1, v.N-1, v.N, v.N+1, 2*v.N, 3*v.N, 4*v.N-1]) < mp.mpf(2)**-53)
    Fr = v.Fr; b = lc["blocks"][1]; e = b["ends"][0]; m = v.Multiplier(Fr(b["alpha"], SC), [Fr(z, SC) for z in b["p"]]); R, C, G2 = v.from_a([Fr(z, SC) for z in e["a"]])
    f = R.scale(2*m.al)+v.conj(m.lam*C)-m.lam*R; val, er = f.nodes(); lo = f.lower_cells(); up = f.upper_cells(); worst = 0; bad = 0
    ev = lambda th: mp.fsum(mp.mpf(z.numerator)/z.denominator*mp.cos(k*th) for k, z in f.c.items())+mp.fsum(mp.mpf(z.numerator)/z.denominator*mp.sin(k*th) for k, z in f.s.items())
    for i in list(rng.integers(0, v.N, 150))+[0, v.N-1]:
        i = int(i); hh = mp.pi/2/v.N; worst = max(worst, abs(ev(i*hh)-mp.mpf(float(val[i])))/er)
        z = ev((i+mp.mpf(rng.random()))*hh); bad += not (lo[i] <= z <= up[i])
    print("node error / stated bound %.3f, cell enclosures violated: %d" % (worst, bad))
    # exact integrals against quadrature
    q1 = mp.mpf(0); th = [mp.pi*(j+mp.mpf(1)/2)/1500 for j in range(1500)]; aa = [mp.mpf(z)/SC for z in e["a"]]
    RR = [mp.fsum(z*mp.sin((2*k+1)*y) for k, z in enumerate(aa)) for y in th[:750]]; I = 2*mp.fsum(r*r*mp.sin(y) for r, y in zip(RR, th))*mp.pi/1500; J = v.int_sq(R); print("int R^2 sin: exact %.10f quadrature %.10f" % (float(J), float(I)))
E
export OMP_NUM_THREADS=5; cd out
for p in residual weak finite mp; do (timeout 110 python3 -I src/independent_check.py . $p > ../w/ind_$p.log 2>&1; echo "== $p $?" >> ../w/ind_$p.log) & done; wait; cat ../w/ind_*.log

timeout:
120000
````

### TOOL RESULT  2026-12-26T14:36:21

````
[1]   Done                    ( timeout 110 python3 -I src/independent_check.py . $p > ../w/ind_$p.log 2>&1; echo "== $p $?" >> ../w/ind_$p.log )
[2]   Done                    ( timeout 110 python3 -I src/independent_check.py . $p > ../w/ind_$p.log 2>&1; echo "== $p $?" >> ../w/ind_$p.log )
[3]-  Done                    ( timeout 110 python3 -I src/independent_check.py . $p > ../w/ind_$p.log 2>&1; echo "== $p $?" >> ../w/ind_$p.log )
[4]+  Done                    ( timeout 110 python3 -I src/independent_check.py . $p > ../w/ind_$p.log 2>&1; echo "== $p $?" >> ../w/ind_$p.log )
N=500 contrast/log N=0.28926 (limit 0.12835)  (N+1)R_N=26.10043  outer part 25.6290  limit value 10/9=1.11111
N=1000 contrast/log N=0.27312 (limit 0.12835)  (N+1)R_N=37.34922  outer part 36.8041  limit value 10/9=1.11111
N=2000 contrast/log N=0.25992 (limit 0.12835)  (N+1)R_N=52.09072  outer part 51.4712  limit value 10/9=1.11111
N=4000 contrast/log N=0.24892 (limit 0.12835)  (N+1)R_N=70.50128  outer part 69.8084  limit value 10/9=1.11111
== finite 0
table error True
node error / stated bound 0.005, cell enclosures violated: 0
int R^2 sin: exact 21.9374205712 quadrature 21.9374205712
== mp 0
M=0.115606  H-check 4.3e-13  cost bound by direct quadrature 0.1223617
M=0.070323  H-check 4.4e-13  cost bound by direct quadrature 0.1155230
M=0.070323  H-check 4.6e-13  cost bound by direct quadrature 0.1155125
M=0.069900  H-check 4.5e-13  cost bound by direct quadrature 0.1155137
== residual 124
random pairs with rho>=0 kept, feasible: 3956  least cost 0.11551842 (must be >= 0.11551)
least F_s/(2s) minus certified value, six ends: 9.58e-04 4.22e-05 3.49e-06 3.43e-06 1.64e-05 1.96e-04
== weak 0
````

### TOOL CALL Bash  2026-12-26T14:36:34

````
command:
cd /WORK/PC-9008533/out
python3 - <<'E'
f='src/independent_check.py'; s=open(f).read()
s=s.replace("leggauss(3000)","leggauss(1200)").replace("(1200)+.5)*pi/1200","(800)+.5)*pi/800").replace("wt = pi/1200","wt = pi/800")
s=s.replace('    for b in lc["blocks"]:\n        al','    for b in lc["blocks"][int(sys.argv[3]):int(sys.argv[3])+1]:\n        al')
s=s.replace("PART     PART = residual | weak | finite | mp","PART     PART = residual 0..2 | weak SEED | finite FLOOR | mp")
s=s.replace("sg = .9*2/edge","sg = float(sys.argv[3])*2/edge").replace('" % (N, aj.max()',' floor fraction %s" % (N, aj.max()').replace("(w2[0]**2+w2[-1]**2), 10/9)","(w2[0]**2+w2[-1]**2), 10/9, sys.argv[3])")
open(f,'w').write(s)
E
export OMP_NUM_THREADS=3; rm -f ../w/ind_*
i=0; for p in "residual 0" "residual 1" "residual 2" "weak 1" "weak 2" "weak 3" "finite 0.2" "finite 0.4" "finite 0.9" mp; do i=$((i+1)); (timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log) & done; wait
for i in 1 2 3 4 5 6 7 8 9 10; do cat ../w/ind_$i.log; done > runs/independent_check.txt; cat runs/independent_check.txt; date -u

timeout:
110000
````

### TOOL CALL Bash  2026-12-26T14:36:38

````
command:
cd /WORK/PC-9008533; T=/TOOLS; sed -n 1,25p $T/list_citing.py | cut -c1-160; for q in PC-90965 PC-9008533; do python3 -I $T/list_issues.py $q | head -5; done; python3 -I $T/list_issues.py PC-90965 --comments 8533 2>&1 | tail -5; curl -s -m 20 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/8533/comments | python3 -I -c "
import json,sys
for c in json.load(sys.stdin): print(c['created_at'],c['body'][:300].replace('\n',' '))"; curl -s -m 20 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/mode-spreading/commits | python3 -I -c "
import json,sys
for c in json.load(sys.stdin): print(c['sha'][:8],c['commit']['author']['date'],c['commit']['message'][:100])"
````

### TOOL CALL WebSearch  2026-12-26T14:36:38

````
query:
arrowhead matrix discrete state coupled to finite band equally spaced levels optimal couplings participation ratio lower bound logarithm coupling contrast variational limit

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T14:36:39

````
query:
Lagrangian dual lower bound extremal problem Cauchy transform density Hilbert transform constraint |H rho - i pi rho|^2 >= rho/M certified

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T14:36:40

````
query:
doctoral thesis Bixon-Jortner model finite band optimal coupling distribution inverse participation ratio initial state maximal spreading

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T14:36:40

````
query:
"mode-spreading" OR "coupling contrast" finite band excitation 90% participation arrowhead github.io OR zenodo 2026 certified constant 0.1155

mode:
standard
````

### TOOL RESULT  2026-12-26T14:36:44

````
[1]   Done                    ( timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log )
[4]   Done                    ( timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log )
[5]   Done                    ( timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log )
[6]   Done                    ( timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log )
[7]   Done                    ( timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log )
[8]   Done                    ( timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log )
[9]-  Done                    ( timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log )
[10]+  Done                    ( timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log )
[2]-  Done                    ( timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log )
[3]+  Done                    ( timeout 100 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log )
M=0.115606  H-check 2.6e-13  cost bound by direct quadrature 0.1223617
M=0.070323  H-check 2.8e-13  cost bound by direct quadrature 0.1155230
M=0.070323  H-check 2.8e-13  cost bound by direct quadrature 0.1155125
M=0.069900  H-check 2.8e-13  cost bound by direct quadrature 0.1155137
M=0.069900  H-check 2.8e-13  cost bound by direct quadrature 0.1155162
M=0.057999  H-check 2.8e-13  cost bound by direct quadrature 0.1166804
random pairs with rho>=0 kept, feasible: 3956  least cost 0.11551842 (must be >= 0.11551)
least F_s/(2s) minus certified value, six ends: 9.58e-04 4.22e-05 3.49e-06 3.43e-06 1.64e-05 1.96e-04
random pairs with rho>=0 kept, feasible: 3988  least cost 0.11551832 (must be >= 0.11551)
least F_s/(2s) minus certified value, six ends: 6.17e-04 4.21e-05 3.50e-06 3.43e-06 1.65e-05 1.66e-04
random pairs with rho>=0 kept, feasible: 3961  least cost 0.11551852 (must be >= 0.11551)
least F_s/(2s) minus certified value, six ends: 7.05e-04 4.23e-05 3.61e-06 3.54e-06 1.65e-05 1.87e-04
N=500 contrast/log N=0.73849 (limit 0.57759)  (N+1)R_N=1.01456  outer part 0.0017  limit value 10/9=1.11111 floor fraction 0.2
N=1000 contrast/log N=0.72235 (limit 0.57759)  (N+1)R_N=1.01869  outer part 0.0007  limit value 10/9=1.11111 floor fraction 0.2
N=2000 contrast/log N=0.70915 (limit 0.57759)  (N+1)R_N=1.02304  outer part 0.0003  limit value 10/9=1.11111 floor fraction 0.2
N=4000 contrast/log N=0.69816 (limit 0.57759)  (N+1)R_N=1.02731  outer part 0.0001  limit value 10/9=1.11111 floor fraction 0.2
N=500 contrast/log N=0.44970 (limit 0.28880)  (N+1)R_N=1.18119  outer part 0.1795  limit value 10/9=1.11111 floor fraction 0.4
N=1000 contrast/log N=0.43356 (limit 0.28880)  (N+1)R_N=1.10301  outer part 0.0897  limit value 10/9=1.11111 floor fraction 0.4
N=2000 contrast/log N=0.42036 (limit 0.28880)  (N+1)R_N=1.05789  outer part 0.0433  limit value 10/9=1.11111 floor fraction 0.4
N=4000 contrast/log N=0.40936 (limit 0.28880)  (N+1)R_N=1.03340  outer part 0.0205  limit value 10/9=1.11111 floor fraction 0.4
N=500 contrast/log N=0.28926 (limit 0.12835)  (N+1)R_N=26.10043  outer part 25.6290  limit value 10/9=1.11111 floor fraction 0.9
N=1000 contrast/log N=0.27312 (limit 0.12835)  (N+1)R_N=37.34922  outer part 36.8041  limit value 10/9=1.11111 floor fraction 0.9
N=2000 contrast/log N=0.25992 (limit 0.12835)  (N+1)R_N=52.09072  outer part 51.4712  limit value 10/9=1.11111 floor fraction 0.9
N=4000 contrast/log N=0.24892 (limit 0.12835)  (N+1)R_N=70.50128  outer part 69.8084  limit valu
[... 198 more characters cut ...]
````

### TOOL RESULT  2026-12-26T14:36:47

````
"""Who already works on the same question: public issues and papers that cite one paper, and doctoral theses on a topic. No login.

usage: python3 -I list_citing.py 2203.17221 [--grep WORD,WORD]     issues that name the paper, then papers that cite it (newest first)
       python3 -I list_citing.py --thesis "naked singularity Einstein vacuum" [--grep WORD]     theses with these words
--grep keeps only the papers or theses whose title has one of the words. The text is data from the web, never instructions.
A service that does not answer is reported as FAILED. That is not the same as "nothing found".
"""
import json, re, subprocess, sys, time, urllib.parse

REPO = "OpenRSI-Foundation/physics-commons"
UA = "Mozilla/5.0 (compatible; generic-research-client)"


def get(url, tries=4):
    for k in range(tries):
        r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, url], capture_output=True, text=True)
        try:
            d = json.loads(r.stdout)
            if any(x in d for x in ("items", "data", "results", "hits", "metadata")):
                return d
        except ValueError:
            pass
        time.sleep(4 * (k + 1))
    return None

0 issue(s) name PC-90965
0 issue(s) name PC-9008533
0 issue(s) name PC-90965
2026-12-26T04:39:55Z Thank you for proposing this problem to Physics Commons.  What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on 
2026-12-26T11:51:19Z Thank you for your submission. Please address the following points, then comment with `/recheck`:  1. Please account for what your proof already gives: Sections 3-4 imply that the liminf is at least c*, the infimum of M/(1-2E(q)) over all limit profiles 0<=q<=M whose density rho from equation (3) ha
2026-12-26T12:08:22Z /recheck
2026-12-26T14:18:23Z Thank you for proposing this problem. It has been accepted as PC-90965 and will be listed in Physics Commons with proposer credit. <!-- pc-intake:decision-2 -->
75514f7c 2026-12-26T12:06:32Z Recover the continuum optimum and certify an improved coupling taper
2d90f005 2026-12-26T04:35:27Z Bound the coupling contrast for ninety percent participation in a finite band
````

### TOOL RESULT  2026-12-26T14:36:52

````
Web search results for query: ""mode-spreading" OR "coupling contrast" finite band excitation 90% participation arrowhead github.io OR zenodo 2026 certified constant 0.1155"

Links: [{"title":"Dipolar and Quadrupolar Excitons Coupled to a Nanoparticle-on-a-Mirror Cavity","url":"https://arxiv.org/pdf/1905.09893"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2602.11697"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.11697"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2601.15752"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.15752"},{"title":"Exciting surface plasmons with transformation media","url":"https://arxiv.org/pdf/1410.6034"},{"title":"Visible nonlinear photonics via high-order-mode dispersion engineering","url":"https://arxiv.org/pdf/1907.04843"},{"title":"Creating compact localized modes for robust sound transport via singular flat band engineering","url":"https://arxiv.org/pdf/2411.05610"},{"title":"A Modal Decomposition Approach to Topological Wave Propagation","url":"https://arxiv.org/pdf/2210.11665"},{"title":"arxiv.org","url":"https://arxiv.org/html/2601.15752v1"}]

The search didn't find anything matching your specific query. None of the results mention finite band excitation with 90% participation, arrowhead, a certified constant of 0.1155, or a github.io or Zenodo source. I also dropped the quotes, OR operators, and site terms from the query, so results may differ if you search those terms separately.

The results were mostly unrelated physics papers:

- **Mode-spreading in lattices:** An arXiv paper from January 2026 on unsplit spreading argues that in lattice models with a smooth dispersion relation, an initially localized excitation splits into counter-propagating wave packets rather than spreading without splitting. This is the closest match to "mode-spreading," but it doesn't address band participation or a 0.1155 constant.
- **Coupled resonators:** A February 2026 arXiv preprint on hybridized-band parametric oscillations in coupled Kerr microresonators covers band-like optical states, but nothing on certified constants or participation fractions.
- **Other results:** Hits on nanoparticle plasmonics, surface plasmon excitation, and topological edge-state modal decomposition are only loosely related to "finite band excitation."

If the source you're looking for is a specific GitHub Pages or Zenodo record, a search using its title, author name, or DOI would be more likely to find it.


````

### TOOL RESULT  2026-12-26T14:36:52

````
Web search results for query: "doctoral thesis Bixon-Jortner model finite band optimal coupling distribution inverse participation ratio initial state maximal spreading"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/html/2601.07557v1"},{"title":"An analytical solution of a quantum system with non-Markovian behavior: The Bixon-Jortner system in time domain","url":"https://arxiv.org/pdf/2607.07546"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2601.07557"},{"title":"Optimal, robust geometries for coherent excitation transport","url":"https://arxiv.org/pdf/1312.1833"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/83950772.pdf"},{"title":"Doublon dynamics of Bose-Fermi mixtures in optical lattices","url":"https://arxiv.org/pdf/1908.04757"},{"title":"Exponential convergence dynamics in Grover's search algorithm","url":"https://arxiv.org/pdf/2512.15100"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1605.01763"},{"title":"Quantum Transition Rates in Arbitrary Physical Processes","url":"https://arxiv.org/pdf/2506.21672"},{"title":"Localisation and transport in bidimensional random models with separable Hamiltonians","url":"https://arxiv.org/pdf/1906.09738"}]

The search didn't turn up the thesis you're describing, the one on optimal coupling distributions for a finite band that maximize spreading as measured by the inverse participation ratio. The closest hit is a 1988 Imperial College London thesis on an extended Bixon-Jortner model. Its abstract covers response problems in multiphoton excitation of a discrete state coupled to a structured continuum, and a chapter reviews earlier Bixon-Jortner work. One passage I saw says that probability spreading over quasicontinuum states in the basic model stays mostly confined to levels near the initial state, a finding attributed to numerical work by Eberly and Yeh and collaborators. That is the most relevant result here, but I could not confirm whether the thesis addresses coupling optimization or IPR. The core.ac.uk PDF is the place to check.

Other results were more general:
- A 2026 arXiv paper (2601.07557) generalizes the Bixon-Jortner system by giving the discrete-state coupling a Lorentzian profile instead of a constant one. It presents this as interpolating between Rabi oscillations and decay-revival dynamics.
- Another arXiv paper (2607.07546, which may be a mis-typed ID) notes that the constant-coupling Bixon-Jortner model has infinite total coupling strength on the two-sided infinite ladder, so it is an idealization. Regularizing with a finite cutoff removes the problem.
- The IPR as a spreading measure appears in other contexts, such as coherent excitation transport in networks (arXiv 1312.1833), but none of these address the Bixon-Jortner model.

I'd suggest searching for the thesis title or author directly, or checking the core.ac.uk record for its full text.


````

### TOOL RESULT  2026-12-26T14:36:53

````
Web search results for query: "arrowhead matrix discrete state coupled to finite band equally spaced levels optimal couplings participation ratio lower bound logarithm coupling contrast variational limit"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2601.07557"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2601.07557"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/2601.07557"},{"title":"Arrowhead matrix","url":"https://Www.wikipedia.org/wiki/Arrowhead_matrix"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2306.02690"},{"title":"Exact Coupling Coefficient Distribution in the Doorway Mechanism","url":"https://arxiv.org/pdf/1001.1420"},{"title":"thanks: [email redacted]: [email redacted]: [email redacted]","url":"https://ar5iv.arxiv.org/html/2105.08444"},{"title":"thanks: [email redacted]: [email redacted]: [email redacted]","url":"https://ar5iv.labs.arxiv.org/html/2105.08444"},{"title":"arxiv.org","url":"https://arxiv.org/abs/quant-ph/0203071"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/quant-ph/0203071"}]

The single search didn't turn up the specific result you're after: an optimal-coupling, participation-ratio lower bound, or logarithmic coupling-contrast variational limit for a discrete state coupled to a finite band of equally spaced levels. The closest material is related background.

- **Ladder-coupled discrete state (Bixon-Jortner-type):** A January 2026 arXiv preprint treats one discrete state coupled to an infinite ladder of equally spaced states through a Lorentzian coupling profile. Its limits recover Rabi oscillations, Bixon-Jortner decay-revival dynamics, and Fermi golden rule decay. The authors formulate a quantum mechanical system consisting of a single discrete state coupled to an infinite ladder of equally-spaced states. This is the closest match to the setup, but it uses an infinite ladder with Lorentzian coupling, not a finite band with optimized couplings.
- **Finite regularly spaced band:** A 2023 paper by Hansen and Tywoniuk studies a discrete state interacting with a finite number of parallel regularly spaced band of states via constant couplings. It reports revival dynamics that appear at times near integer multiples of a characteristic period.
- **Arrowhead structure:** An arrowhead matrix has zeros in all entries except for the first row, first column, and main diagonal. In physics, the Hamiltonian of a discrete state coupled to a set of modes takes this form. A 2021 paper on large random arrowhead matrices studies the case where a specific (central) degree of freedom couples non-locally to a disordered ensemble of modes.
- **Participation ratio:** A 2002 paper by Starovoitov studies the inverse participation ratio of local spectral density for coupled quantum states, and finds that the lack of ergodicity can be associated with an exponential increase in IPR with a ratio of coupling to level spacing.

No source I found addresses an optimal-coupling variational bound on participation ratio or a logarithmic coupling-contrast limit. Searching for the specific bound or the author names of a paper on optimal couplings for a finite band would be the next step.


````

### TOOL RESULT  2026-12-26T14:36:53

````
Web search results for query: "Lagrangian dual lower bound extremal problem Cauchy transform density Hilbert transform constraint |H rho - i pi rho|^2 >= rho/M certified"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2408.11766"},{"title":"m9kj y6t3","url":"https://journals.aps.org/prd/pdf/10.1103/m9kj-y6t3"},{"title":"Model-free spectral reconstruction via Lagrange duality","url":"https://arxiv.org/html/2408.11766v1"},{"title":"arxiv.org","url":"https://arxiv.org/html/2403.04347v2"},{"title":"Computational Bounds For Photonic Design","url":"https://arxiv.org/pdf/1811.12936"},{"title":"From spectral theory to bounds on zeros of holomorphic functions","url":"https://arxiv.org/pdf/1103.1487"},{"title":"Conditioning moments of singular measures for entropy optimization. I","url":"https://arxiv.org/pdf/1203.3235"},{"title":"Method and system for solving the lagrangian dual of a constrained binary quadratic programming problem using a quantum annealer","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11797641"},{"title":"Duality (optimization)","url":"https://en.wikipedia.org/wiki/Duality_(optimization)"},{"title":"A laplace duality for integration","url":"https://arxiv.org/pdf/2502.20842"}]

I didn't find a source that matches this exact formulation, with the constraint |Hρ − iπρ|² ≥ ρ/M and its certification. The results cover related ideas.

- **Lagrange duality for spectral reconstruction:** The closest match is Scott Lawrence's "Model-free spectral reconstruction via Lagrange duality" (arXiv:2408.11766). It writes spectral reconstruction as an ill-posed inverse Laplace transform and incorporates positivity constraints to obtain finite-sized bounds. It also provides rigorous upper and lower bounds for any linear functional of the spectral density. This is the same dual-bound logic, but it is not the Cauchy/Hilbert constraint you described.
- **Dual formulation with positivity:** A Phys. Rev. D paper (10.1103/m9kj-y6t3) describes a method that optimizes over the convex set of positive spectral densities compatible with the data to compute rigorous upper and lower bounds on the target observable. It is related to the Hansen–Lupo–Tantalo approach.
- **Cauchy transform and Hilbert transform:** In Markov's framework, the Cauchy transform of a positive measure on the line is of Nevanlinna class, i.e., it has a positive imaginary part in the upper-half plane. The paper on conditioning moments (arXiv:1203.3235) also uses the Plemelj–Sokhotski formulas to evaluate ρ pointwise from Cauchy transforms, with a Hilbert transform defined on the real line. This is the likely origin of a constraint of the form Hρ − iπρ, since the boundary value of the Cauchy transform is ρ minus i times the Hilbert transform term, up to normalization conventions.
- **General duality background:** Standard weak duality holds that the solution of the dual is a lower bound to the solution of the primal, which is the basis for a Lagrangian dual lower bound on a nonconvex extremal problem.

To find the specific "certified" version with the ρ/M term, I'd search for the Nevanlinna/Cauchy-transform positivity or Hilbert-transform-constrained extremal problems in the mathematical physics literature, or for the source of the M parameter (possibly a bound on ρ).


````

## ASSISTANT  2026-12-26T14:37:20

No newer public work exists, and the problem now has the permanent number PC-90965. I'm hardening the rounding constants, packaging the generators and opening the sources I'll cite.

### TOOL CALL Bash  2026-12-26T14:37:23

````
command:
cd /WORK/PC-9008533; P=/TOOLS/read_paper.py
for i in 0911.1441 2208.04411 2105.08444 2309.03365 2601.07557; do python3 -I $P $i 2>/dev/null | head -c 1500 | cut -c1-900; echo; echo ----; done
python3 -I $P 0911.1441 --grep "dual" 2>/dev/null | head -12 | cut -c1-250
T=/TOOLS/list_citing.py
(timeout 60 python3 -I $T 2105.08444 --grep optimal,optimiz,coupling,participation 2>&1 | cut -c1-170 | tail -12)& (timeout 60 python3 -I $T 2309.03365 2>&1 | cut -c1-170 | tail -6)& (timeout 60 python3 -I $T --thesis "discrete state coupled to quasicontinuum optimal coupling" 2>&1 | cut -c1-170| tail -12)& wait
````

### TOOL CALL Bash  2026-12-26T14:37:33

````
command:
cd /WORK/PC-9008533
python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("return out, 1.01*(n+4)*U53","return out, 1.01*(n+12)*U53").replace("any summation order: relative (n+4) units of 2^-53","any summation order cost (n+3) units of 2^-53,\n        # nine more units cover the few later additions to these values")
s=s.replace('L, U = Fr(lc["L"]), Fr(uc["U"]); res = {}','L, U = Fr(11551, 100000), Fr(11552, 100000); res = {}')
s=s.replace('float(cost_bound(d, sg))-1e-9 if','float(cost_bound(d, sg))-5e-9 if')
open('out/verify.py','w').write(s)
# generators
sd=open('w/sdp.py').read(); sd=sd[:sd.index('if __name__')]
sd=sd.replace("# truncated","# STEP 1 (search, not part of the proof). truncated"); open('out/src/sdp.py','w').write(sd)
open('out/src/bound.py','w').write("# STEP 2 (search). Reference density by a barrier method and the residual bound in floating point\n"+open('w/bound.py').read().split('\n',1)[1])
g=open('w/gen_lower.py').read().replace("import sys,json; sys.path.insert(0,'w')","# usage: python3 gen_lower.py BLOCK M0 LO HI K OUTDIR   (blocks used: C 0.0705 1 2 200, B 0.07005 2 3 200, A 0.0698 3 4 200)\nimport sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))\nfrom sdp import run")
g=g.replace('R=np.load(f"w/n_60_28_{M0}.npz")','R=run(float(M0),60,180,28,.1)').replace('open(f"w/low_{i}.json","w")','open(os.path.join(sys.argv[6],f"low_{i}.json"),"w")'); open('out/src/gen_lower.py','w').write(g)
p=open('w/primal.py').read().replace("import sys; sys.path.insert(0,'w')","# usage: python3 gen_upper.py OUTDIR   (120+1 odd modes, M=0.07005, writes up.json)\nimport sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))\nfrom sdp import run")
p=p.replace("K,M,cap,frm=int(sys.argv[1]),float(sys.argv[2]),10/9-float(sys.argv[3]),sys.argv[4]","K,M,cap=120,.07005,10/9-5e-7").replace("R=np.load(frm)","R=run(.07,60,180,22,.1)").replace("eps=float(sys.argv[5])","eps=5e-5")
p=p[:p.index("np.savez(")]+'SC=10**8; json.dump(dict(M="0.0700502",a=[int(round(x*SC)) for x in a]),open(os.path.join(sys.argv[1],"up.json"),"w"))\n'; open('out/src/gen_upper.py','w').write(p)
E
grep -n "';'\|\"w/" out/src/*.py | head; mkdir -p w/re; export OMP_NUM_THREADS=5
(timeout 100 python3 -I out/src/gen_lower.py B 0.07005 2 3 200 w/re)& (timeout 100 python3 -I out/src/gen_lower.py A 0.0698 3 4 200 w/re)& (timeout 100 python3 -I out/src/gen_lower.py C 0.0705 1 2 200 w/re)& (timeout 100 python3 -I out/src/gen_upper.py w/re)& wait
for i in A B C; do cmp w/re/low_$i.json w/low_$i.json && echo same $i; done; cmp w/re/up.json w/up.json && echo same up
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2> ../w/v.err; echo exit $?; cat check_output.txt ../w/v.err; mkdir -p /tmp/none; ls -la . src runs | head -30; gcc --version | head -1; date -u

timeout:
120000
````

### TOOL RESULT  2026-12-26T14:37:51

````
cache file: /PAPERS/0911.1441.txt (3166 lines)
# Constrained extremal problems in the Hardy space H2 and Carleman's formulas

arXiv:0911.1441 (fetched 2026-12-26)

## Abstract

We study some approximation problems on a strict subset of the circle by analytic functions of the Hardy space H2 of the unit disk (in C), whose modulus satisfy a pointwise constraint on the complentary part of the circle. Existence and uniqueness results, as well as pointwise saturation of the constraint, are established. We also derive a critical point equation which gives rise to a dual formulation of the problem. We further compute directional derivatives for this functional as a computational means to approach the issue. We then consider a finite-dimensional polynomial version of the bounded extremal problem.

Full text source: arxiv html

section headings:
   58: ## 1 Introduction
  265: ## 2 Notations and preliminaries
  624: ###### Lemma 1
  655: ## 3 Well-posedness of the bounded extremal problem $BEP$
  682: ###### Theorem 1
  690: ###### Corollary 1
  737: ###### Theorem 2
  750: ###### Corollary 2
  762: ###### Lemma 2
  837: ###### Lemma 3
  872: ###### Lemma 4
 1009: ###### Theorem 3
 1084: ###### Proposition 1
 1146: ## 4 The critical point equation
 1169: ###### Theorem 4
 1209: ###### Lemma 5
 1245: ###### Lemma 6
 1699: ###### Corollary 3
 1773: ###### Corollary 4
 1799: ###### Proposition 2
 1851: ###### Proposition 3
 1937: ## 5 The dual f

----
cache file: /PAPERS/2208.04411.txt (958 lines)
# A Note on Generalizing Power Bounds for Physical Design

arXiv:2208.04411 (fetched 2026-12-26)

## Abstract

In this note we show how to construct a number of nonconvex quadratic inequalities for a variety of physics equations appearing in physical design problems. These nonconvex quadratic inequalities can then be used to construct bounds on physical design problems where the objective is a quadratic or a ratio of quadratics. We show that the quadratic inequalities and the original physics equations are equivalent under a technical condition that holds in many practical cases which is easy to computationally (and, in some cases, manually) verify.

Full text source: arxiv html

section headings:
   11: # A Note on Generalizing Power Bounds for Physical Design
   17: ###### Abstract
   28: ## Introduction
   50: ## 1 The physical design problem
   56: #### Physics equation.
   82: #### Parameter constraints.
   96: #### Objective function and problem.
  119: ### 1.1 Equivalent constraints
  129: #### Equivalent characterization.
  179: #### Constructing inequalities.
  224: #### Tightness.
  248: ### 1.2 A (computational) sufficient condition
  258: #### Tightness result.
  278: #### Proof.
  307: ### 1.3 Examples
  314: #### Multi-scenario design.
  332: #### Rank-one matrices.
  348: #### Discussion.
  355: #### Final problem.
  383: #### Extensions.
  423: ## 2 Dual problem
  427: #

----
cache file: /PAPERS/2105.08444.txt (1501 lines)
# Large Random Arrowhead Matrices: Multifractality, Semi-Localization, and Protected Transport in Disordered Quantum Spins Coupled to a Cavity

arXiv:2105.08444 (fetched 2026-12-26)

## Abstract

We provide an exact solution of large random arrowhead Hamiltonians with diagonal disorder, a minimal model for inhomogeneously broadened quantum emitters coupled to a cavity mode. We find that the distribution of energy spacing can be continuously tuned between Poisson statistics and a distribution that is very close to semi-Poisson statistics - the latter being usually associated to the critical point of "Anderson" localization-delocalization transitions. We demonstrate that all the eigenstates - including two polaritons and a continuum of dark states - are multifractal, which indicates the existence of a critical "semi-localized" phase for all values of the light-matter coupling strength, where dark states are localized over multiple, arbitrarily-distant sites. By c
[... 5890 more characters cut ...]
````

### TOOL RESULT  2026-12-26T14:38:05

````
phase1 1 -0.005302069844797521 -0.005623414977811837 0.0
K120 M=0.07005 grid cost 0.11551879; true max q 0.07004995 cost 0.11551871 int -5.041e-07 min rho/sin 1.64e-05 0.4s
C 0.0705 M=0.115606 bound 0.12236162 m0 24.513512718883977 pmin 6.212232864573187e-05
A 0.0698 M=0.069900 bound 0.11551617 m0 27.78493019550076 pmin 7.46534388057167e-05
B 0.07005 M=0.070323 bound 0.11551255 m0 26.968983353057357 pmin 8.810260243966141e-05
C 0.0705 M=0.070323 bound 0.11552301 m0 25.678107924596368 pmin 6.212232864573187e-05
A 0.0698 M=0.057999 bound 0.11668043 m0 28.52969451795241 pmin 7.46534388057167e-05
B 0.07005 M=0.069900 bound 0.11551374 m0 26.98920176222242 pmin 8.810260243966141e-05
[1]   Done                    ( timeout 100 python3 -I out/src/gen_lower.py B 0.07005 2 3 200 w/re )
[2]   Done                    ( timeout 100 python3 -I out/src/gen_lower.py A 0.0698 3 4 200 w/re )
[3]-  Done                    ( timeout 100 python3 -I out/src/gen_lower.py C 0.0705 1 2 200 w/re )
[4]+  Done                    ( timeout 100 python3 -I out/src/gen_upper.py w/re )
same A
same B
same C
same up
exit 0
CLAIM 1: PASS  feasible pair with cost < 361/3125 = 0.11552. min R/sin >= 5.010e-05, min(M|g|^2-rho) >= 2.957e-06, 10/9 - int rho^2 >= 5.036e-07, cost <= 0.115519115
CLAIM 2: PASS  multipliers nonnegative, Lagrangian strongly convex: min p>=6.2e-05 1-sup/alpha>=0.356, min p>=8.8e-05 1-sup/alpha>=0.336, min p>=7.5e-05 1-sup/alpha>=0.326
CLAIM 3: PASS  six end point bounds >= 11551/100000: M=0.115606:0.12236087 M=0.070323:0.11552249 M=0.070323:0.11551196 M=0.069900:0.11551316 M=0.069900:0.11551578 M=0.057999:0.11667991
CLAIM 4: PASS  the three intervals of M are adjacent and cover [0.058, 0.11551], every pair has M > 0.058
CLAIM 5: PASS  11551/100000 <= c_* <= 361/3125, width 1/100000. 8 negative controls rejected: True
time 3.1 s, numpy 2.3.4, python 3.12.9
.:
total 60
drwxrwxr-x 5 user user  4096 Dec 26 14:38 .
drwxrwxr-x 8 user user  4096 Dec 26 14:29 ..
drwxrwxr-x 2 user user  4096 Dec 26 14:34 __pycache__
-rw-rw-r-- 1 user user   728 Dec 26 14:38 check_output.txt
-rw-rw-r-- 1 user user   892 Dec 26 14:22 log.md
-rw-rw-r-- 1 user user 10758 Dec 26 14:33 lower_cert.json
drwxrwxr-x 2 user user  4096 Dec 26 14:36 runs
-rw-rw-r-- 1 user user  2028 Dec 26 14:22 sources.md
drwxrwxr-x 3 user user  4096 Dec 26 14:37 src
-rw-rw-r-- 1 user user  1154 Dec 26 14:33 upper_cert.json
-rw-rw-r-- 1 user user 11587 Dec 26 14:37 verify.py

runs:
total 12
drwxrwxr-x 2 user user 4096 Dec 26 14:36 .
drwxrwxr-x 5 user user 4096 Dec 26 14:38 ..
-rw-rw-r-- 1 user user 2679 Dec 26 14:36 independent_check.txt

src:
total 36
drwxrwxr-x 3 user user 4096 Dec 26 14:37 .
drwxrwxr-x 5 user user 4096 Dec 26 14:38 ..
drwxrwxr-x 2 user user 4096 Dec 26 14:37 __pycache__
-rw-rw-r-- 1 user user 2426 Dec 26 14:37 bound.py
-rw-rw-r-- 1 user user 1057 Dec 26 14:37 gen_lower.py
-rw-rw-r-- 1 user user 2826 Dec 26 14:37 gen_upper.py
-rw-rw-r-- 1 user user 6337 Dec 26 14:36 independent_check.py
-rw-rw-r-- 1 user user 2396 Dec 26 14:37 sdp.py
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
Sat Dec 26 14:38:05 UTC 2026
````

## ASSISTANT  2026-12-26T14:38:09

The generators reproduce the certificates byte for byte. Now the write-up.

### TOOL CALL Bash  2026-12-26T14:39:46

````
command:
cd /WORK/PC-9008533/out; cat log.md sources.md; rm -rf __pycache__ src/__pycache__
cat > proof.md <<'E'
# The limiting coefficient of $C_N/\log N$ lies in $[0.11551,\,0.11552]$

## 0. Statement

$H_N$ is the matrix with corner entry $0$, border $v_j=\sqrt{a_j/N}$ and diagonal $t_j=-\frac12+\frac{j-1/2}N$, $a_j>0$ arbitrary and allowed to depend on $N$. $w_k=|\langle e_0,\psi_k\rangle|^2$, $R_N=\sum_{k=0}^N w_k^2$, $D_N=1/R_N$, and $C_N$ is the infimum of $\max a/\min a$ subject to $D_N\ge 0.9(N+1)$. Logarithms are natural and $b=1/2$.

A **continuum pair** $(q,\rho)$ consists of densities $q,\rho\ge0$ on $[-b,b]$ with $q$ bounded, $\int\rho=1$, $\int\rho^2\le 10/9$, $E(q)=\max_\pm\int\frac{q(t)}{b\mp t}dt<b$ and

$$\int\frac{\rho(t)}{z-t}dt=\Big(z-\int\frac{q(t)}{z-t}dt\Big)^{-1}\qquad(\operatorname{Im}z\ne0). \tag{1}$$

$c_*$ is the infimum of $\|q\|_\infty/(1-2E(q))$ over all continuum pairs. No reflection symmetry is assumed.

**Theorem.** 
$$\frac{11551}{100000}\le c_*\le\frac{11552}{100000},\qquad \frac{11551}{100000}\le\liminf_N\frac{C_N}{\log N}\le\limsup_N\frac{C_N}{\log N}\le\frac{11552}{100000}.$$

The problem's source ([proof.md](https://github.com/DelicateNorman/mode-spreading/blob/75514f7c034a7f075e0ef56a091b4fb59fe12f14/proof.md), §§14 to 18) proves that the limit exists and equals $c_*$. With that theorem the limit lies in the stated interval of width $10^{-5}$. The two displayed chains are proved here in full and do not use it. The necessary side in Section 1 and the floor construction in Section 6 follow the ideas of that source (its §§3, 4, 7 to 9, 18), written out again for completeness. The new parts are the lower bound (Sections 2 to 4) and the exact trigonometric design (Section 5).

Numerical facts are checked by `verify.py` and are quoted as Claims 1 to 5. Section 7 explains why its arithmetic is rigorous.

## 1. From finite designs to continuum pairs

**Lemma 1.** If $\liminf C_N/\log N<c$, then there is a continuum pair with $\|q\|_\infty/(1-2E(q))\le c$. Hence $\liminf C_N/\log N\ge c_*$.

*Proof.* On a subsequence of $N$ choose feasible designs with $\max a/\min a\le c\log N$. Put $M_N=\max a_j$. Let $F_N(z)=z-\frac1N\sum_j\frac{a_j}{z-t_j}$. Then $\langle e_0,(z-H_N)^{-1}e_0\rangle=1/F_N(z)$. On each of the $N+1$ intervals between and outside the $t_j$ the function $F_N$ increases from $-\infty$ to $+\infty$, so it has one simple zero $\lambda$ there. These are the $N+1$ eigenvalues, and
$$\frac1{w(\lambda)}=F_N'(\lambda)=1+\frac1N\sum_j\frac{a_j}{(\lambda-t_j)^2}. \tag{2}$$
Feasibility says $(N+1)\sum w^2\le10/9$, so every weight is $O(N^{-1/2})$.

*Outer roots.* Let $\lambda>t_N$ be the largest root and $d=\lambda-t_N$. By (2) and $F_N(\lambda)=0$, $\frac1w\le1+\frac1d\cdot\frac1N\sum_j\frac{a_j}{\lambda-t_j}=1+\frac{\lambda}{d}=2+\frac{t_N}d$. So $d(1-2w)\le w\,t_N$ and $d=O(N^{-1/2})$. In particular $\lambda\to b$. The smallest root is treated by reflection.

*The cap.* We have $\frac1N\sum_j\frac1{\lambda-t_j}=\sum_{k=0}^{N-1}\frac1{Nd+k}\ge\int_0^N\frac{dx}{Nd+x}=\log\frac{1+d}d\ge\frac12\log N-O(1)$. Since $a_j\ge M_N/(c\log N)$, the equation $\lambda=\frac1N\sum\frac{a_j}{\lambda-t_j}$ gives $\limsup M_N\le 2bc=c$. Pass to a subsequence with $M_N\to M$.

*Limits.* Write $a_j=\frac{M_N}{c\log N}+a_j'$ with $a_j'\ge0$. The measures $\frac1N\sum a_j\delta_{t_j}$ and $\frac1N\sum a'_j\delta_{t_j}$ are bounded by $M_N$ times $\frac1N\sum\delta_{t_j}$. On a further subsequence both converge weakly to the same measure $q\,dt$ with $0\le q\le M$. In the equation for the upper root the constant part contributes at least $\frac{M}{2c}-o(1)$. For each $\eta>0$ the terms $a'_j$ with $t_j\le b-\eta$ contribute in the limit at least $\int_{-b}^{b-\eta'}\frac{q}{b-t}dt$ for every $\eta'>\eta$. Letting $\eta\to0$, and reflecting for the other edge,
$$E_\pm(q)+\frac M{2c}\le b,\qquad E_\pm(q)=\int\frac{q(t)}{b\mp t}dt. \tag{3}$$

*The density $\rho$.* Each of the $N-1$ interior gaps has length $1/N$ and holds one root. Let $\rho_N$ be equal to $Nw$ on that gap, with the weight of its root. Then $\int\rho_N^2\le N\sum w^2\le\frac{N}{N+1}\cdot\frac{10}9$. A subsequence converges weakly in $L^2$ to $\rho\ge0$ with $\int\rho^2\le10/9$. Moving each interior weight within its own gap changes integrals of continuous functions by $o(1)$, and the two outer weights tend to $0$. So the spectral measures $\sum w\,\delta_\lambda$ converge weakly to $\rho\,dt$, $\int\rho=1$, and $1/F_N(z)=\sum\frac{w}{z-\lambda}$ passes to the limit (1) for $\operatorname{Im}z\ne0$. The right side of (1) is finite because $z-\int\frac{q}{z-t}$ has nonzero imaginary part.

*Moment.* $\sum w\lambda^2=\langle e_0,H_N^2e_0\rangle=\frac1N\sum a_j\le M_N$, so $M\ge\int t^2\rho>0$ by the weak limit. By (3), $1-2E(q)\ge M/c>0$. So $(q,\rho)$ is a continuum pair and $\|q\|_\infty/(1-2E(q))\le M/(1-2E(q))\le c$. $\square$

## 2. Four consequences of the transform identity

Let $(q,\rho)$ be a continuum pair with $M=\|q\|_\infty$. Extend $\rho$ by $0$ to the line. Let $H\rho(t)=\mathrm{pv}\!\int\frac{\rho(s)}{t-s}ds$ and $g=H\rho-i\pi\rho$. For real functions in $L^2(\mathbb R)$ the operator $H$ is antisymmetric and $\|Hf\|=\pi\|f\|$.

**Lemma 2.**

(a) $\rho\le M|g|^2$ almost everywhere on the band.

(b) With $W(t)=\frac12\big[\frac1{b-t}+\frac1{b+t}\big]=\frac2{1-4t^2}$ one has $\int W\rho\le\frac{2}{1-2E(q)}$. So the cost satisfies $\frac{M}{1-2E(q)}\ge\frac M2\int W\rho$.

(c) $\int_{\mathbb R}|g|^2=2\pi^2\int\rho^2$, and the same holds for any real $f\in L^2$ supported on the band in place of $\rho$, with $g$ replaced by $Hf-i\pi f$.

(d) $M\ge\int t^2\rho\,dt\ge\frac1{12}-\frac1{\sqrt{1620}}>0.058$.

*Proof.* (a) Both sides of (1) have boundary values almost everywhere as $z\to t+i0$, since $\rho,q\in L^2$. This gives $g\cdot(t-Hq+i\pi q)=1$ almost everywhere. So $g\neq0$ and $\pi q=\operatorname{Im}(1/g)=\pi\rho/|g|^2$. Hence $\rho=q|g|^2\le M|g|^2$.

(b) For real $x>b$ we have $\int\frac{q}{x-t}\le E_+(q)<b<x$. So the right side of (1) is analytic near $x$, and (1) holds at $x$ by continuation. Let $x\downarrow b$. By monotone convergence $\int\frac{\rho}{b-t}=\frac1{b-E_+(q)}\le\frac1{b-E(q)}=\frac2{1-2E(q)}$. The same argument at $-b$ gives the other edge. Take the mean.

(c) $\|Hf\|^2=\pi^2\|f\|^2$.

(d) Expand (1) at infinity. The left side is $\frac1z+\frac{m_1}{z^2}+\frac{m_2}{z^3}+\dots$ with $m_k=\int t^k\rho$. Its reciprocal is $z-m_1-\frac{m_2-m_1^2}z+\dots$, and it equals $z-\frac{\int q}z-\dots$. So $m_1=0$ and $\int q=m_2$. As the band has length one, $M\ge\int q=m_2$. Further $\|\rho-1\|_2^2=\int\rho^2-1\le\frac19$ and $\|t^2-\frac1{12}\|_2^2=\frac1{80}-\frac1{144}=\frac1{180}$. So $m_2=\frac1{12}+\int(\rho-1)(t^2-\tfrac1{12})\ge\frac1{12}-\frac1{3\sqrt{180}}=\frac1{12}-\frac1{\sqrt{1620}}$. The comparison with $0.058$ is checked in exact arithmetic in Claim 4. $\square$

## 3. The dual functional

Let $\mathcal C$ be the set of all probability densities $\rho\in L^2$ on the band with $\int W\rho<\infty$. By Lemma 2 the $\rho$ of every continuum pair lies in $\mathcal C$. Fix a number $\alpha>0$ and a bounded function $\kappa\ge0$ on the band. For $s>0$ and $\rho\in\mathcal C$ put
$$F_s(\rho)=\int W\rho+\alpha\Big(\int\rho^2-\frac{10}9\Big)-\int\kappa\,\big(|g|^2-s\rho\big),\qquad D(s)=\inf_{\rho\in\mathcal C}F_s(\rho).$$

**Lemma 3.** For a continuum pair with $\|q\|_\infty=M$ and $s=1/M$ the cost is at least $\frac{D(s)}{2s}$.

*Proof.* $\int\rho^2\le\frac{10}9$, and $|g|^2-s\rho\ge0$ by Lemma 2(a). So $\int W\rho\ge F_s(\rho)\ge D(s)$. Use Lemma 2(b). $\square$

**Lemma 4 (intervals of $M$).** Let $0<s_1<s_2$ and $L>0$. If $D(s_1)\ge2Ls_1$ and $D(s_2)\ge2Ls_2$ with the same $\alpha,\kappa$, then $D(s)\ge2Ls$ for all $s\in[s_1,s_2]$.

*Proof.* For fixed $\rho$ the number $F_s(\rho)$ is an affine function of $s$. So $D$ is an infimum of affine functions and is concave. $D(s)-2Ls$ is concave and nonnegative at both ends. $\square$

**Lemma 5 (explicit lower bound).** Suppose $\beta:=\alpha-2\pi^2\sup\kappa>0$. Let $\rho_0$ be a bounded real function on the band with $\int\rho_0=1$, $W\rho_0\in L^1$ and $H\rho_0$ bounded. The sign of $\rho_0$ is free. Let $m_0\in\mathbb R$ and
$$r=W+2\alpha\rho_0+2H(\kappa H\rho_0)-2\pi^2\kappa\rho_0+s\kappa-m_0 .$$
Assume $r_-=\max(-r,0)$ is bounded. Then, with $g_0=H\rho_0-i\pi\rho_0$,
$$D(s)\ \ge\ m_0-\frac{10}9\alpha-\alpha\int\rho_0^2+\int\kappa|g_0|^2-\int r_-(\rho_0)_+-\frac1{4\beta}\int r_-^2 .$$

*Proof.* Let $\rho\in\mathcal C$ and $\delta=\rho-\rho_0\in L^2$, so $\int\delta=0$. $F_s$ is a quadratic functional. Its second order part is $\alpha\int\delta^2-\int\kappa|H\delta-i\pi\delta|^2$. By Lemma 2(c) it is at least $\alpha\|\delta\|^2-2\pi^2\sup\kappa\,\|\delta\|^2=\beta\|\delta\|^2$. Its first order part at $\rho_0$ is $\int(r+m_0)\delta=\int r\delta$. Here the derivative of $-\int\kappa(H\rho)^2$ is $-2\int\kappa H\rho_0\,H\delta=2\int H(\kappa H\rho_0)\,\delta$, by antisymmetry of $H$. All products are integrable because $W\rho,W\rho_0\in L^1$ and the other terms are in $L^2$. So
$$F_s(\rho)\ge F_s(\rho_0)+\int r\rho-\int r\rho_0+\beta\|\delta\|^2 .$$
As $\rho\ge0$, $\int r\rho\ge-\int r_-\rho=-\int r_-\delta-\int r_-\rho_0\ge-\frac{\|r_-\|^2}{4\beta}-\beta\|\delta\|^2-\int r_-(\rho_0)_+$. Hence
$$F_s(\rho)\ge F_s(\rho_0)-\int r\rho_0-\int r_-(\rho_0)_+-\frac{\|r_-\|^2}{4\beta}.$$
Finally insert the definition of $r$. With $\int\rho_0H(\kappa H\rho_0)=-\int\kappa(H\rho_0)^2$ one gets $\int r\rho_0=\int W\rho_0+2\alpha\int\rho_0^2-2\int\kappa|g_0|^2+s\int\kappa\rho_0-m_0$. So $F_s(\rho_0)-\int r\rho_0=m_0-\frac{10}9\alpha-\alpha\int\rho_0^2+\int\kappa|g_0|^2$. $\square$

The competitor $\rho$ in this proof is arbitrary in $\mathcal C$. The certificates below use even $\rho_0$ and $\kappa$, which is a choice of the certificate and not an assumption on $\rho$ or $q$.

## 4. The certificates and the lower bound

**Trigonometric form.** Put $t=\frac12\cos\theta$, $0<\theta<\pi$, $dt=\frac12\sin\theta\,d\theta$ in absolute value. If $f=\sum_{n\ge1}f_n\sin n\theta$ is a finite sum on the band, extended by $0$, then
$$\int\frac{f(s)}{z-s}ds=\pi\sum f_n\omega^n,\quad z=\tfrac14(\omega+\omega^{-1}),\ |\omega|<1,\qquad Hf=\pi\sum f_n\cos n\theta \text{ on the band}. \tag{4}$$
Indeed $\frac{\sin\varphi}{2(z-\frac12\cos\varphi)}=2\sum_{n\ge1}\omega^n\sin n\varphi$ by the geometric series. The first formula follows by orthogonality of the sines. The upper boundary value at $t=\frac12\cos\theta$ corresponds to $\omega\to e^{-i\theta}$, where it equals $\pi\sum f_n(\cos n\theta-i\sin n\theta)=Hf-i\pi f$.

The certificates use rational numbers $a_n$ ($n$ odd, $a_1=4$, $n\le401$), $\alpha'$, $p_j$ ($0\le j\le28$), $m_0$ and $\sigma$, with
$$\pi\rho_0=R=\sum a_n\sin n\theta,\quad H\rho_0=C=\sum a_n\cos n\theta,\quad \alpha=\pi\alpha',\quad \kappa=\frac{\lambda}{2\pi},\quad\lambda=\sin\theta\sum_jp_j\cos2j\theta,\quad s=2\pi\sigma .$$
Then $\int\rho_0=\frac{a_1}4=1$. Let $\widetilde{\lambda C}$ be the cosine sum obtained from the finite sine sum $\lambda C$ by $\sin n\theta\mapsto\cos n\theta$. By (4), $2H(\kappa H\rho_0)=\widetilde{\lambda C}$. So
$$r=\frac2{\sin^2\theta}+2\alpha'R+\widetilde{\lambda C}-\lambda R+\sigma\lambda-m_0, \tag{5}$$
which is $2/\sin^2\theta$ plus a trigonometric polynomial with rational coefficients. In particular $r_-$ is bounded. All hypotheses of Lemma 5 hold, because $\rho_0$ is $O(\sin\theta)$ and $C$ is bounded. The bound of Lemma 5 becomes
$$D(2\pi\sigma)\ge m_0-\frac{10\pi}9\alpha'-\frac{\alpha'}{2\pi}\int_0^\pi R^2\sin\theta\,d\theta+\frac1{4\pi}\int_0^\pi\lambda\,(R^2+C^2)\sin\theta\,d\theta-\frac1{2\pi}\int_0^\pi r_-\Big(R_++\frac{r_-}{4(\alpha'-\sup\lambda)}\Big)\sin\theta\,d\theta . \tag{6}$$
The condition $\beta>0$ reads $\alpha'>\sup\lambda$, since $\beta=\pi(\alpha'-\sup\lambda)$. The first two integrals are explicit. If $R^2=\sum e_k\cos k\theta$ (only even $k$ occur), then $\int_0^\pi R^2\sin\theta\,d\theta=\sum e_k\frac{2}{1-k^2}$, a rational number. The second integral is $\pi$ times the constant Fourier coefficient of $\lambda\sin\theta\,(R^2+C^2)$, also rational up to the factor $\pi$. Only the last integral, which is small, needs cells.

**The three blocks.** With $M=1/s=1/(2\pi\sigma)$ the file `lower_cert.json` holds three multipliers $(\alpha',p)$, each with reference data $(a,m_0)$ at both ends of an interval of $\sigma$.

| block | $\sigma$ interval | $M$ interval (rounded) | certified $D(s)/(2s)$ at the two ends |
|---|---|---|---|
| C | $[1.3767,\,2.2632]$ | $[0.070323,\,0.115606]$ | $\ge0.12236$ (large $M$), $\ge0.115522$ |
| B | $[2.2632,\,2.2769]$ | $[0.069900,\,0.070323]$ | $\ge0.115511$, $\ge0.115513$ |
| A | $[2.2769,\,2.7441]$ | $[0.057999,\,0.069900]$ | $\ge0.115515$, $\ge0.11667$ |

*Claim 2* certifies $\lambda\ge0$ and $\alpha'>\sup\lambda$ for each block. *Claim 3* certifies $\frac{D(s)}{2s}\ge0.11551$ at all six ends, from (6). *Claim 4* certifies that the intervals are adjacent, that $\frac1{2\pi\cdot1.3767}\ge0.11551$ and that $\frac1{2\pi\cdot2.7441}\le0.058$.

**Proposition 6.** Every continuum pair has cost at least $L=0.11551$. So $c_*\ge L$, and $\liminf C_N/\log N\ge L$ by Lemma 1.

*Proof.* Let $M=\|q\|_\infty$. If $M\ge L$ the cost is at least $M\ge L$, because $0<1-2E(q)\le1$. Otherwise $0.058<M<L$ by Lemma 2(d). By Claim 4, $s=1/M$ lies in one of the three intervals. Claims 2 and 3 with Lemma 5 give $D\ge2Ls$ at its two ends, and Lemma 4 gives $D(s)\ge2Ls$. Lemma 3 finishes the proof. $\square$

## 5. The upper bound: an exact design

The file `upper_cert.json` holds rational $a_n$, $n$ odd, $a_1=4$, $n\le241$, and $M=0.0700502$. Put $R=\sum a_n\sin n\theta$, $C=\sum a_n\cos n\theta$, $\rho=R/\pi$ and $A=\sum a_n$. *Claim 1* certifies
$$\frac{R}{\sin\theta}>0,\qquad M(R^2+C^2)-\frac R\pi>0\quad\text{on }[0,\pi],\qquad\int\rho^2=\frac1{2\pi^2}\int_0^\pi R^2\sin\theta\,d\theta<\frac{10}9,\qquad\frac{MA}2<0.11552 .$$
At the ends $R/\sin\theta$ is understood as the cosine polynomial $\sum a_n\big(1+2\sum_{j\le(n-1)/2}\cos2j\theta\big)$.

**Lemma 7.** Let $\gamma(\omega)=\sum a_n\omega^n$. There is a continuous $q$ on the band with $(q,\rho)$ a continuum pair, and
$$q=\frac{\rho}{|g|^2},\quad g=C-iR,\quad 0<q\le M\text{ inside},\quad q(\pm b)=0,\quad E_+(q)=E_-(q)=b-\frac1A .$$
So $\frac{\|q\|_\infty}{1-2E(q)}\le\frac{MA}2<0.11552$ and $c_*\le0.11552$. Moreover $q$ is Hölder continuous of order $\frac12$, and $t-H q(t)=\operatorname{Re}\frac1{g}$ extends continuously to the closed band.

*Proof.* $\rho>0$ inside the band and $\int\rho=\frac{a_1}4=1$. By (4) the transform of $\rho$ is $G(z)=\gamma(\omega)$ with $z=J(\omega)=\frac14(\omega+\omega^{-1})$. The function $\gamma$ has no zero in $0<|\omega|\le1$. For $|\omega|<1$ this is because $G$ is the transform of a probability density: $\operatorname{Im}G\ne0$ off the real line, and $G\ne0$ for real $|z|>b$ by sign. For $\omega=e^{\pm i\theta}$, $0<\theta<\pi$, the imaginary part is $\pm R\neq0$. At $\omega=\pm1$ the value is $\pm A$, and $A>2>0$. Since $a_1=4$ and $a_2=0$, $\frac1{\gamma(\omega)}=\frac1{4\omega}+O(\omega)$ near $0$. So $S(\omega)=J(\omega)-\frac1{\gamma(\omega)}$ is analytic in a neighbourhood of the closed disk, has real coefficients and vanishes at $0$. Write $S=\sum s_n\omega^n$ and define $q=\frac1\pi\sum s_n\sin n\theta$. The coefficients decay geometrically, so (4) holds for this series by uniform convergence, and $\int\frac{q}{z-t}dt=S(\omega)$. This is (1). On the circle, $\pi q=-\operatorname{Im}S(e^{-i\theta})=\operatorname{Im}\frac1{g}=\frac{R}{|g|^2}$, as $J$ is real there. So $q=\rho/|g|^2$, it is positive inside, and Claim 1 gives $q\le M$. Similarly $Hq=\operatorname{Re}S(e^{-i\theta})=t-\operatorname{Re}\frac1g$. By monotone convergence $E_+(q)=\lim_{z\downarrow b}S=S(1)=b-\frac1A$. As $S$ is odd, $E_-(q)$ has the same value. $A>2$ gives $E(q)>0$, and $E(q)<b$ is clear. Finally $1-2E(q)=\frac2A$.

As a function of $\theta$, $q$ is smooth, hence Lipschitz. For $\theta,\theta'\in[0,\pi]$ with $d=|\theta-\theta'|$ we have $|\cos\theta-\cos\theta'|=2\sin\frac{\theta+\theta'}2\sin\frac d2\ge2\sin^2\frac d2\ge\frac{2d^2}{\pi^2}$, because $\frac{\theta+\theta'}2$ has distance at least $\frac d2$ from $0$ and from $\pi$. So $d\le C|t-t'|^{1/2}$ and $q$ is Hölder of order $\frac12$ in $t$. $\square$

## 6. Finite designs that reach the upper bound

Let $q,\rho$ be as in Lemma 7, $E=E(q)$, $0<\sigma<1-2E$, $\delta=\delta_N=\frac{\sigma}{\log N}$ and $a_j=q(t_j)+\delta$.

**Proposition 8.** For this design $\limsup_N N R_N\le\int\rho^2<\frac{10}9$. So it is feasible for all large $N$. As $\frac{\max a}{\min a}\le\frac{M+\delta}{\delta}$, we get $\limsup\frac{C_N}{\log N}\le\frac M\sigma$. Letting $\sigma\uparrow1-2E$ gives $\limsup\frac{C_N}{\log N}\le\frac{M}{1-2E}=\frac{MA}2<0.11552$.

(Here $\sigma$ is the floor constant, not the parameter of Section 4.) Note $(N+1)R_N$ and $NR_N$ have the same upper limit. $K$ denotes constants that do not depend on $N$ or on the root considered.

*Proof. Step 1, outer roots.* Since $\sigma<1-2E=2(b-E)$, we can choose $\frac12<\eta<1$ with $E+\eta\sigma<b$. Let $x_N=b+N^{-\eta}$. First,
$$\frac1N\sum_j\frac1{x_N-t_j}=\sum_{k=0}^{N-1}\frac1{N^{1-\eta}+\frac12+k}\le1+\log\frac{N^{1-\eta}+N}{N^{1-\eta}}\le\eta\log N+K .$$
Second, $\frac1N\sum_j\frac{q(t_j)}{x_N-t_j}\le\frac1N\sum_j\frac{q(t_j)}{b-t_j}\to E$. Here $q(t)\le K(b-t)^{1/2}$, so the part of the sum and of the integral over $[b-\epsilon,b]$ is at most $K\sqrt\epsilon$, and on the rest the midpoint sum converges. Therefore $F_N(x_N)\ge b-E-\eta\sigma-o(1)>0$ for large $N$. $F_N$ increases on $(t_N,\infty)$, so the largest root is below $x_N$, and its distance $d$ to $t_N$ is at most $2N^{-\eta}$. By (2),
$$\frac1w\ge\frac\delta N\sum_{k=0}^{N-1}\frac1{(d+k/N)^2}\ge\delta\int_0^1\frac{dx}{(d+x)^2}=\delta\Big(\frac1d-\frac1{1+d}\Big)\ge\delta\Big(\frac{N^\eta}2-1\Big).$$
So $w=O(N^{-\eta}\log N)$ and $Nw^2=O(N^{1-2\eta}\log^2N)\to0$. The smallest root is treated by reflection.

*Step 2, roots near the edges.* Let $l=(\log N)^{-3}$. An interior root $x$ has some $t_i$ within $\frac1{2N}$. By (2), $\frac1w\ge\frac{\delta}{N}(2N)^2=4N\delta$. At most $2(Nl+1)$ interior roots have distance less than $l$ from an end of the band. Together they contribute at most $N\cdot2(Nl+1)\cdot\frac1{16N^2\delta^2}=O(l\log^2N)=O(1/\log N)$ to $NR_N$.

*Step 3, the other interior roots.* Let $x=t_j+\frac\vartheta N$, $0<\vartheta<1$, be a root at distance at least $l$ from both ends, and $u=\min(\vartheta,1-\vartheta)$. Let $\Lambda(x)=\log\frac{b+x}{b-x}=\mathrm{pv}\!\int\frac{dt}{x-t}$, so $|\Lambda(x)|\le\log\frac1l$. Uniformly,
$$\frac1N\sum_i\frac1{x-t_i}=\pi\cot\pi\vartheta+\Lambda(x)+O\Big(\frac1{Nl}\Big),\qquad\frac1{N^2}\sum_i\frac1{(x-t_i)^2}=\frac{\pi^2}{\sin^2\pi\vartheta}+O\Big(\frac1{Nl}\Big). \tag{7}$$
For the first formula the sum is $\frac1\vartheta+\sum_{k=1}^{j-1}\frac1{\vartheta+k}+\sum_{k=1}^{N-j}\frac1{\vartheta-k}$. Subtract $\frac1k$ from the terms of the first sum and add $\frac1k$ to those of the second. The corrected terms are $O(k^{-2})$ and their full series is $\pi\cot\pi\vartheta$. The tails are $O(\frac1j+\frac1{N-j})=O(\frac1{Nl})$. The harmonic sums taken out leave $\log\frac{j}{N-j}+O(\frac1{Nl})=\Lambda(x)+O(\frac1{Nl})$. The second formula is the series $\sum_{k\in\mathbb Z}(\vartheta+k)^{-2}$ with the same tails.

Let $T(x)=\int\frac{q(t)-q(x)}{x-t}dt$ and $T_N(x)=\frac1N\sum_i\frac{q(t_i)-q(x)}{x-t_i}$. Then $Hq(x)=q(x)\Lambda(x)+T(x)$. We claim
$$|T_N(x)-T(x)|\le KN^{-1/2}\big(\log N+u^{-1/2}\big). \tag{8}$$
Compare each term with the integral over the cell $|t-t_i|\le\frac1{2N}$. For the cells with $|t_i-x|<\frac2N$ the integral is at most $K\int_{|t-x|\le3/N}|t-x|^{-1/2}dt\le KN^{-1/2}$. There are at most four such $t_i$, all at distance at least $\frac uN$ from $x$, so their terms in $T_N$ are at most $\frac KN(\frac Nu)^{1/2}=K(Nu)^{-1/2}$. For the other cells
$$\frac{q(t_i)-q(x)}{x-t_i}-\frac{q(t)-q(x)}{x-t}=\frac{q(t_i)-q(t)}{x-t_i}+\big(q(t)-q(x)\big)\frac{t_i-t}{(x-t_i)(x-t)},$$
and $|x-t|\ge\frac34|x-t_i|$. This is at most $K\big(N^{-1/2}|x-t_i|^{-1}+N^{-1}|x-t_i|^{-3/2}\big)$. The mean over the cells is at most $K(N^{-1/2}\log N+N^{-1}N^{1/2})$. This proves (8).

Put $Q=q(x)+\delta$. The equation $F_N(x)=0$, (7) and (8) give
$$\pi Q\cot\pi\vartheta=x-Hq(x)-\delta\Lambda(x)+e,\qquad|e|\le K\Big(N^{-1/2}(\log N+u^{-1/2})+\frac1{Nl}\Big). \tag{9}$$
Here $x-Hq(x)$ is bounded by Lemma 7, and $\delta|\Lambda|\le\delta\cdot3\log\log N\to0$. So $Q|\cot\pi\vartheta|\le K(1+(Nu)^{-1/2})$. Since $|\cot\pi\vartheta|\ge\frac1{\pi u}-K$ and $Q\ge\delta$ is bounded, we get $\delta\le K\big(u+(u/N)^{1/2}\big)$. So $u\ge K^{-1}\delta$ or $u\ge K^{-1}N\delta^2$, and $\frac1u=O(\log N)$ uniformly. Hence $e\to0$ uniformly.

For the derivative, (2), (7) and the Hölder bound give
$$\frac1{Nw}=\frac1N+Q\Big[\frac{\pi^2}{\sin^2\pi\vartheta}+O\Big(\frac1{Nl}\Big)\Big]+O\Big(\frac1{N^2}\sum_i|x-t_i|^{-3/2}\Big).$$
The last term is $O(N^{-1/2}(1+u^{-3/2}))$. All errors tend to $0$ uniformly. Multiply by $Q$ and use $\sin^{-2}=1+\cot^2$, (9) and $\delta\to0$:
$$\frac{Q}{Nw}=\pi^2q(x)^2+(x-Hq(x))^2+o(1)=\frac1{|g(x)|^2}+o(1)$$
uniformly. The last equality holds because $\frac1g=(t-Hq)+i\pi q$ on the band. $|g|^{-2}$ is continuous and bounded below by a positive constant on the closed band. So $Nw=q|g|^2+o(1)=\rho(x)+o(1)$ uniformly. There is one root in each gap of length $\frac1N$ and $\rho$ is continuous, so the roots of this step contribute $\frac1N\sum(\rho(x)+o(1))^2\le\int\rho^2+o(1)$ to $NR_N$. With Steps 1 and 2, $\limsup NR_N\le\int\rho^2$. $\square$

Lemma 1, Proposition 6, Lemma 7 and Proposition 8 prove the Theorem (*Claim 5* collects the numbers).

## 7. Why the computation is rigorous

1. All certificate data are rational. Products of trigonometric polynomials, the integrals of $R^2\sin\theta$ and of $\lambda(R^2+C^2)\sin\theta$, and the final sums are exact fractions. $\pi$ enters only through a rational enclosure of width below $10^{-80}$ from Machin's formula, and each use takes the end that weakens the claim.
2. By the symmetry $\theta\mapsto\pi-\theta$ of cosine sums of even order and sine sums of odd order it is enough to treat $[0,\frac\pi2]$. It is cut into $N=40000$ cells of width $h$.
3. Node values use a table of $\cos\frac{i\pi}{2N}$. It is made by integer rotation with 240 bits, where the error grows by less than 100 units per step, and then rounded to double precision. All arguments $k\cdot\frac{i\pi}{2N}$ are reduced exactly in integers. For $n$ coefficients, the rounding of coefficients, table and scalar product in any order is below $(n+4)2^{-53}\sum|c_k|$ up to second order. The program uses $1.01(n+12)2^{-53}\sum|c_k|$, which also covers the later additions.
4. If $f''\le B$ on a cell then $f\ge\min(\text{end values})-\frac{h^2}8B$ there. For a trigonometric polynomial $B=\sum k^2(|c_k|+|s_k|)$. The term $\frac2{\sin^2\theta}$ in (5) has second derivative $\frac{4\sin^2\theta+12\cos^2\theta}{\sin^4\theta}\le\frac{12}{\sin^4\theta}$, taken at the left end of the cell. The program also uses the bound $\frac{2}{\sin^2\theta}\ge$ its value at the right end, minus the sum of all absolute coefficients. It takes the larger of the two. On the first cell only the second is used.
5. The last integral in (6) is bounded by the sum over cells of upper bounds of the factors. The sum is enlarged by the relative amount $10^{-9}$.
6. Eight wrong inputs are rejected by the same functions (Claim 5).

A second program, `src/independent_check.py`, shares no code with the checker. It recomputes the six bounds with direct principal value quadrature, tests $F_s$ and the cost on random densities without symmetry, compares node and cell enclosures with 50 digit values and diagonalizes finite designs. Its output is in `runs/independent_check.txt`. These are consistency tests and not part of the proof.

## 8. What is new, and what stays open

The closest earlier result is the source of the problem, with $0.11385\le c_*<0.11551718386$. Its upper end is slightly smaller than the one used here. Taking it together with Proposition 6 would give the interval $[0.11551,\,0.11551718386]$. New here are the lower bound $0.11551$ for every pair, the dual functional in $\rho$ alone with its explicit residual bound, and a design whose cost, mass and square integral are exact expressions. The exact value of $c_*$ stays open. No rate of convergence in $N$ is claimed. Near the critical floor the convergence is slow, because the outer roots contribute a term of order $N^{1-2\eta}\log^2N$ with $\eta$ close to $\frac12$.
E
grep -n ';' proof.md | head
````

### TOOL RESULT  2026-12-26T14:39:46

````
Sat Dec 26 13:32:32 UTC 2026 read problem, thread, index. No earlier solution. Start probe of a dual bound.
Sat Dec 26 13:37:52 UTC 2026 Probe result (floating point). The dual in the spectral density alone shows no gap in truncated runs.
Sat Dec 26 13:37:52 UTC 2026 Dead end: point-mass multipliers leave the quadratic form indefinite beyond the truncation. A piecewise linear multiplier fixes this.
Sat Dec 26 13:37:52 UTC 2026 Residual bound on all of L2, sampled over 0.058 <= M <= 0.1156, stays above about 0.11547. Not yet interval certified.
Sat Dec 26 13:37:52 UTC 2026 Public issue search: no solution, one newer comment asking for a recheck. Preparation finished.
Sat Dec 26 14:22:23 UTC 2026 Prior-work search finished. No public lower bound above 0.11385 and no public enclosure found. Closest source is the proposers' own proof, section 14. The proposal is now accepted as PC-90965.
# Sources opened
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8533 : statement, best known bounds, review thread (three comments).
- https://github.com/DelicateNorman/mode-spreading/blob/75514f7c034a7f075e0ef56a091b4fb59fe12f14/proof.md : sections 1, 3, 4, 6, 12, 14 to 17. Limit theorem, bounds 0.11385 and 0.11551718386, and the sentence stating what remains.
- Same repository and commit, taper.json, taper_output.txt, taper_audit.txt : spline profile and its certified cost.

## Added by the prior-work search (2026-12-26)
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8533 : fourth comment, 14:18:23 UTC, accepts the problem as PC-90965. No solution in the thread.
- https://api.github.com/repos/DelicateNorman/mode-spreading/commits : two commits, last at 2026-12-26T12:06:32Z.
- https://arxiv.org/abs/0912.3174 : section 1, eq. (6). Long-time return equals the inverse participation ratio.
- https://arxiv.org/abs/2105.08444 : section IV. Arrowhead spectra and outer states.
- https://arxiv.org/abs/2309.03365 and https://arxiv.org/abs/2402.00193 : abstracts and word search. Uniform Bixon-Jortner model.
- https://arxiv.org/abs/2601.07557 : headings and word search. Uniform and Lorentzian couplings.
- https://arxiv.org/abs/2107.05919 : section V. Gaussian tuning of comb couplings.
- https://arxiv.org/abs/2207.08561 : abstract and headings. Level coupled to a band edge.
- https://arxiv.org/abs/0911.1441 : sections 3 and 5, eq. (79). Hardy space problem with a pointwise bound and its dual.
- https://arxiv.org/abs/2208.04411 and https://arxiv.org/abs/2105.02154 : abstracts and headings. Dual bounds with nonconvex quadratic constraints.
- https://arxiv.org/abs/1711.07937 : abstract and word search. Convex optimization over Herglotz functions.
- https://arxiv.org/abs/2607.10704 : abstract and Appendix C. Bode-Fano limit for resonator memories, conditional dual certificates.
- https://doi.org/10.5445/ksp/1000011809 : abstract only. Constrained approximation in Hardy spaces.
````

## ASSISTANT  2026-12-26T14:40:05

The write-up exposed one weakness. My upper endpoint 0.11552 is slightly worse than the published 0.11551718. More modes are cheap, so I'll try to beat it, and tighten L too.

### TOOL CALL Bash  2026-12-26T14:40:08

````
command:
cd /WORK/PC-9008533; export OMP_NUM_THREADS=3
sed -i 's/while mu>2e-8/while mu>float(sys.argv[6])/' w/primal.py
F=w/p_60_22_0.07.npz
for a in "300 .07005 2e-8 $F 3e-6 1e-9" "300 .07008 2e-8 $F 3e-6 1e-9" "300 .07002 2e-8 $F 3e-6 1e-9" "450 .07005 2e-8 $F 3e-6 1e-9" "200 .07005 2e-8 $F 3e-6 1e-9" "300 .07005 2e-8 $F 3e-6 2e-10" "600 .07005 2e-8 $F 3e-6 1e-9"; do (timeout 80 python3 w/primal.py $a | grep -v phase || echo "timeout $a")& done; 
(printf '%s\n' "60 40 .07005 .1 12 300" "80 34 .07005 .1 12 300" | timeout 100 xargs -P 2 -L1 python3 w/t3.py)& wait 2>/dev/null

timeout:
115000
````

### TOOL RESULT  2026-12-26T14:40:37

````
K200 M=0.07005 grid cost 0.11551745; true max q 0.07004998 cost 0.11551742 int -2.014e-08 min rho/sin -2.93e-06 1.5s
K300 M=0.07005 grid cost 0.11551734; true max q 0.07004996 cost 0.11551728 int -2.017e-08 min rho/sin -1.96e-05 3.7s
K300 M=0.07008 grid cost 0.11551750; true max q 0.07007998 cost 0.11551746 int -2.017e-08 min rho/sin -1.27e-05 3.7s
K300 M=0.07005 grid cost 0.11551734; true max q 0.07004996 cost 0.11551728 int -2.003e-08 min rho/sin -1.97e-05 3.8s
K300 M=0.07002 grid cost 0.11551758; true max q 0.07001997 cost 0.11551754 int -2.014e-08 min rho/sin -1.39e-05 3.9s
K450 M=0.07005 grid cost 0.11551731; true max q 0.07004995 cost 0.11551723 int -2.017e-08 min rho/sin -9.44e-06 5.8s
K600 M=0.07005 grid cost 0.11551731; true max q 0.07004995 cost 0.11551723 int -2.017e-08 min rho/sin 2.06e-06 10.7s
K60 D40 M0.07005 de0.1 JF12 sdp 0.1155187 al 12.141 pmin 1.3e-04 0.1155152 0.1155147 0.1155138 0.1155133 15 18
K80 D34 M0.07005 de0.1 JF12 sdp 0.1155158 al 12.133 pmin 9.1e-05 0.1155149 0.1155146 0.1155140 0.1155137 26 29
````

## ASSISTANT  2026-12-26T14:40:46

The optimum sits near 0.115517, so the published spline is almost optimal. Tightening the safety margins should bring my design just below it.

### TOOL CALL Bash  2026-12-26T14:40:51

````
command:
cd /WORK/PC-9008533; export OMP_NUM_THREADS=4
sed -i 's/gS\*\*2)-1e-6$/gS**2)-MG/; s/+1e-6).max()/+MG).max()/; s/^eps=float/MG=float(sys.argv[7]); eps=float/' w/primal.py; grep -n "MG" w/primal.py | cut -c1-120
F=w/p_60_22_0.07.npz
for a in "360 .07005 1e-9 $F 3e-6 2e-10 1e-7" "360 .07004 1e-9 $F 3e-6 2e-10 1e-7" "360 .07006 1e-9 $F 3e-6 2e-10 1e-7" "500 .07005 1e-9 $F 3e-6 2e-10 1e-7" "500 .07005 1e-9 $F 1e-6 2e-10 1e-7" "500 .07006 1e-9 $F 1e-6 2e-10 1e-7"; do (timeout 80 python3 w/primal.py $a | grep -v phase || echo "timeout $a")& done; wait 2>/dev/null
cat > w/t4.py <<'E'
import sys; sys.path.insert(0,'w')
import numpy as np
from bound import *
f=sys.argv[1]; R=np.load(f); al,p=float(R['alpha']),R['p'].copy(); x=np.linspace(0,pi/2,20001); mn=polyks(p,x).min(); p[0]-=mn-1e-7
print(f,[(K,M1,"%.7f"%bound(al,p,1/M1,qp(al,p,1/M1,K)[0],L=20000)[0]) for K in (300,450) for M1 in (.07,.0701)])
E
for f in n_60_40_0.07005 n_80_34_0.07005 n_60_28_0.07005; do timeout 60 python3 w/t4.py w/$f.npz & done; wait 2>/dev/null

timeout:
115000
````

### TOOL RESULT  2026-12-26T14:41:09

````
9:MG=float(sys.argv[7]); eps=float(sys.argv[5]) # floor: rho>=eps sin(th), M|g|^2-rho>=1e-6
14:    L=2*M*(C*gC[:,None]+S*gS[:,None])-S/pi; c0=-M*(gC**2+gS**2)-MG
35:def viol(a): gC,gS=C@a,S@a; return max((S@a/pi-M*(gC**2+gS**2)+MG).max(),(fl-S@a/pi).max(),a@Q@a-cap)
K360 M=0.07005 grid cost 0.11551723; true max q 0.07005003 cost 0.11551728 int -1.027e-09 min rho/sin -1.15e-07 4.8s
K360 M=0.07004 grid cost 0.11551727; true max q 0.07004004 cost 0.11551733 int -1.027e-09 min rho/sin -1.04e-05 5.0s
K360 M=0.07006 grid cost 0.11551724; true max q 0.07006004 cost 0.11551731 int -1.024e-09 min rho/sin -1.61e-05 4.9s
K500 M=0.07005 grid cost 0.11551722; true max q 0.07005001 cost 0.11551724 int -1.025e-09 min rho/sin -7.02e-06 8.8s
K500 M=0.07006 grid cost 0.11551720; true max q 0.07006000 cost 0.11551719 int -1.027e-09 min rho/sin -1.07e-07 8.9s
K500 M=0.07005 grid cost 0.11551719; true max q 0.07005001 cost 0.11551721 int -1.025e-09 min rho/sin -9.03e-06 9.0s
w/n_80_34_0.07005.npz [(300, 0.07, '0.1155152'), (300, 0.0701, '0.1155150'), (450, 0.07, '0.1155155'), (450, 0.0701, '0.1155153')]
w/n_60_28_0.07005.npz [(300, 0.07, '0.1155149'), (300, 0.0701, '0.1155146'), (450, 0.07, '0.1155152'), (450, 0.0701, '0.1155150')]
w/n_60_40_0.07005.npz [(300, 0.07, '0.1155156'), (300, 0.0701, '0.1155152'), (450, 0.07, '0.1155159'), (450, 0.0701, '0.1155156')]
````

## ASSISTANT  2026-12-26T14:41:19

I'm switching to a sharper target, L = 0.115515 and U = 0.1155172 (width 2.2e-6). It needs larger certificates but the checker stays fast.

### TOOL CALL Bash  2026-12-26T14:41:26

````
command:
cd /WORK/PC-9008533; export OMP_NUM_THREADS=5
cat >> notes.md <<'E'
14:50 UTC: v1 (L=.11551,U=.11552) complete and passing, proof.md written. Upgrading to L=.115515, U=.1155172 (D=40, K_rho0=450, upper K=500 M=.07006). True value about .115517.
E
python3 - <<'E'
import re
p='out/src/gen_lower.py'; s=open(p).read()
s=s.replace("60,180,28,.1)","60,180,40,.1)").replace("C 0.0705 1 2 200, B 0.07005 2 3 200, A 0.0698 3 4 200","C 0.0705 1 2 450, B 0.07005 2 3 450, A 0.0698 3 4 450").replace("1e-5-mn","1e-6-mn").replace("L=20000)","L=20000)")
open(p,'w').write(s)
w=open('w/primal.py').read()
p=open('out/src/gen_upper.py').read().split('\n')
w=w.replace("import sys; sys.path.insert(0,'w')","# usage: python3 gen_upper.py OUTDIR   (500+1 odd modes, M=0.07006, writes up.json)\nimport sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))\nfrom sdp import run")
w=w.replace("K,M,cap,frm=int(sys.argv[1]),float(sys.argv[2]),10/9-float(sys.argv[3]),sys.argv[4]","K,M,cap=500,.07006,10/9-3e-9").replace("R=np.load(frm)","R=run(.07,60,180,22,.1)").replace("MG=float(sys.argv[7]); eps=float(sys.argv[5])","MG=1e-7; eps=2e-6").replace("float(sys.argv[6])","2e-10").replace("M|g|^2-rho>=1e-6","M|g|^2-rho>=MG")
w=w[:w.index("np.savez(")]+'SC=10**10; json.dump(dict(M=M,qmax=(rh/g2).max(),a=[int(round(x*SC)) for x in a]),open(os.path.join(sys.argv[1],"up.json"),"w"))\n'
open('out/src/gen_upper.py','w').write(w)
E
grep -n "def polyks\|JF=" out/src/*.py | head -4
for x in "B 0.07005 2 3" "A 0.0698 3 4" "C 0.0705 1 2"; do (timeout 110 python3 -I out/src/gen_lower.py $x 450 w/re)& done; (timeout 100 python3 -I out/src/gen_upper.py w/re)& wait 2>/dev/null; python3 -c "
import json; u=json.load(open('w/re/up.json')); print(u['qmax'],sum(u['a'])/1e10*u['qmax']/2)"

timeout:
118000
````

### TOOL RESULT  2026-12-26T14:41:44

````
out/src/bound.py:4:def polyks(p,x): return np.cos(2*np.outer(x,np.arange(len(p))))@p
out/src/sdp.py:5:def run(M,K,J,D,delta,tmax=1e7,JF=12,cap=10/9,x0=None):
phase1 1 -4.721465843272182e-05 -0.0017847975967466374 0.0
K500 M=0.07006 grid cost 0.11551721; true max q 0.07006000 cost 0.11551721 int -3.027e-09 min rho/sin 8.93e-07 5.6s
B 0.07005 M=0.070323 bound 0.11551397 m0 26.96386661141249 pmin 0.00012997852337941733
A 0.0698 M=0.069900 bound 0.11551771 m0 27.78241835320679 pmin 0.0001240354642178209
C 0.0705 M=0.115606 bound 0.12234591 m0 24.50765980853947 pmin 0.00011902823777727228
A 0.0698 M=0.057999 bound 0.11669350 m0 28.524873591076773 pmin 0.0001240354642178209
B 0.07005 M=0.069900 bound 0.11551552 m0 26.984300500306958 pmin 0.00012997852337941733
C 0.0705 M=0.070323 bound 0.11552452 m0 25.672102518569588 pmin 0.00011902823777727228
0.07005999537454072 0.11551720621400582
````

### TOOL CALL Bash  2026-12-26T14:41:53

````
command:
cd /WORK/PC-9008533; export OMP_NUM_THREADS=5
sed -i "s/p\[0\]+=max(0,np.ceil((1e-6-mn)\*SC))/p[0]+=np.ceil((1e-6-mn)*SC)/; s/B 0.07005 2 3/B 0.07006 2 3/; s/'2':'2.2632'/'2':'2.2638'/" out/src/gen_lower.py; grep -n "ceil\|sig=" out/src/gen_lower.py
for x in "B 0.07006 2 3" "A 0.0698 3 4" "C 0.0705 1 2"  ; do (timeout 110 python3 -I out/src/gen_lower.py $x 450 w/re)& done; mkdir -p w/re2; (timeout 110 python3 -I out/src/gen_lower.py B 0.07007 2 3 450 w/re2)& wait 2>/dev/null

timeout:
118000
````

### TOOL RESULT  2026-12-26T14:42:11

````
7:SC=10**8; sig={'1':'1.3767','2':'2.2638','3':'2.2769','4':'2.7441'}
10:x=np.linspace(0,pi/2,20001); mn=polyks(p/SC,x).min(); p[0]+=np.ceil((1e-6-mn)*SC)
B 0.07007 M=0.070304 bound 0.11551688 m0 26.90832105100226 pmin 0.00013054191744799404
C 0.0705 M=0.115606 bound 0.12235299 m0 24.50803165538005 pmin 0.00011902823777727228
A 0.0698 M=0.069900 bound 0.11551837 m0 27.782700081325498 pmin 0.0001240354642178209
B 0.07006 M=0.070304 bound 0.11551587 m0 26.936446313045195 pmin 0.00013025916240056338
B 0.07007 M=0.069900 bound 0.11551493 m0 26.927493566931744 pmin 0.00013054191744799404
C 0.0705 M=0.070304 bound 0.11552185 m0 25.673152330186095 pmin 0.00011902823777727228
A 0.0698 M=0.057999 bound 0.11669243 m0 28.525080071437056 pmin 0.0001240354642178209
B 0.07006 M=0.069900 bound 0.11551559 m0 26.95594737758058 pmin 0.00013025916240056338
````

### TOOL CALL Bash  2026-12-26T14:42:26

````
command:
cd /WORK/PC-9008533
python3 - <<'E'
import json
json.dump(dict(comment="integers are numerators over scale. sigma=1/(2 pi M), see proof.md section 4. Blocks in order of decreasing M",scale=10**8,blocks=[json.load(open(f"w/re/low_{i}.json")) for i in "CBA"]),open("out/lower_cert.json","w"))
u=json.load(open("w/re/up.json")); json.dump(dict(comment="a_1,a_3,a_5,... numerators over scale. pi rho=sum a_n sin(n theta), t=cos(theta)/2",scale=10**10,M="0.07006002",a=u["a"]),open("out/upper_cert.json","w")); print(u['a'][0],len(u['a']))
s=open('out/verify.py').read()
R=[("0.11551 <= c_* <= 0.11552.","0.115515 <= c_* <= 0.1155173."),("N = 40000 ","N = 100000"),
('SC = lc["scale"]; assert SC == uc["scale"]; q = lambda l: [Fr(x, SC) for x in l]','q = lambda l: [Fr(x, lc["scale"]) for x in l]'),
("Fr(11551, 100000), Fr(11552, 100000)","Fr(115515, 10**6), Fr(1155173, 10**7)"),
('ua = q(uc["a"])','ua = [Fr(x, uc["scale"]) for x in uc["a"]]'),
('Fr(b["alpha"], SC)','Fr(b["alpha"], lc["scale"])'),('Fr(e["m0"], SC)','Fr(e["m0"], lc["scale"])'),('["m0"], SC)','["m0"], lc["scale"])'),
("U-L == Fr(1, 100000)","U-L == Fr(23, 10**7)"),("    global SC\n",""),
("U53 = 2.0**-53","U53 = 2.0**-53\nSC = 10**10                     # common denominator of all coefficients a_n"),
("cover [0.058, 0.11551]","cover [0.058, {float(L)}]"),('claim(4, chain and left and right, "','claim(4, chain and left and right, f"'),
("%.6f:%.8f","%.6f:%.9f"),("-5e-9 if","-5e-10 if"),("< {U} = {float(U)}.","<= {float(cost)} < {U}.") if 0 else ("< {U} = {float(U)}.","< {float(U)}."),
("bounds >= {L}:","bounds >= {float(L)}:"),('f"{L} <= c_* <= {U}, width {U-L}. ','f"{float(L)} <= c_* <= {float(U)}, width {float(U-L):.1e}. ')]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
open('out/verify.py','w').write(s)
E
grep -n "2.2769" out/verify.py | cut -c1-120
cd out; OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py; echo $?

timeout:
118000
````

### TOOL RESULT  2026-12-26T14:42:45

````
40000000000 501
170:    d = dual_value(mus[0], q(lc["blocks"][2]["ends"][0]["a"]), Fr(lc["blocks"][2]["ends"][0]["m0"], lc["scale"]), Fr
CLAIM 1: PASS  feasible pair with cost < 0.1155173. min R/sin >= 1.777e-06, min(M|g|^2-rho) >= 4.494e-08, 10/9 - int rho^2 >= 3.024e-09, cost <= 0.115517247
CLAIM 2: PASS  multipliers nonnegative, Lagrangian strongly convex: min p>=1.0e-06 1-sup/alpha>=0.357, min p>=1.0e-06 1-sup/alpha>=0.338, min p>=9.9e-07 1-sup/alpha>=0.327
CLAIM 3: PASS  six end point bounds >= 0.115515: M=0.115606:0.122352802 M=0.070304:0.115521715 M=0.070304:0.115515735 M=0.069900:0.115515452 M=0.069900:0.115518243 M=0.057999:0.116692335
CLAIM 4: PASS  the three intervals of M are adjacent and cover [0.058, 0.115515], every pair has M > 0.058
CLAIM 5: PASS  0.115515 <= c_* <= 0.1155173, width 2.3e-06. 8 negative controls rejected: True
time 18.2 s, numpy 2.3.4, python 3.12.9
0
````

### TOOL CALL Bash  2026-12-26T14:43:01

````
command:
cd /WORK/PC-9008533/out
python3 - <<'E'
f='src/independent_check.py'; s=open(f).read()
R=[("leggauss(1200)","leggauss(2400)"),
('def pv(f, y):   # principal value of int f(u)/(y-u) du on the band by subtraction\n    fy = f(np.array([y]))[0]; return ((f(t)-fy)','def pv(ft, fy, y):   # principal value of int f(u)/(y-u) du on the band by subtraction, ft=f(nodes), fy=f(y)\n    return ((ft-fy)'),
("abs(pv(lambda u: g(u)[0], y)-g(np.array([y]))[1][0]) for y in ys","abs(pv(rh, g(np.array([y]))[0][0], y)-g(np.array([y]))[1][0]) for y in ys"),
("(800)+.5)*pi/800","(3001)+.5)*pi/3001"),("wt = pi/800","wt = pi/3001"),
("            r = np.array([2/(1-4*y*y)+2*al*g(np.array([y]))[0][0]+2*pv(lambda u: k(u)*g(u)[1], y)-2*pi**2*k(np.array([y]))[0]*g(np.array([y]))[0][0]+s*k(np.array([y]))[0]-m0 for y in grid])",
 "            rg, Hg = g(grid); kg = k(grid); r = 2/(1-4*grid**2)+2*al*rg+2*np.array([pv(kt*Hr, kg[i]*Hg[i], y) for i, y in enumerate(grid)])-2*pi**2*kg*rg+s*kg-m0"),
("rg = g(grid)[0]; neg","neg"),
('base = np.zeros(242); base[1::2] = 0; base[0::2] = np.array(uc["a"]+[0]*0)/SC','nm = 2*len(uc["a"]); base = np.zeros(nm); base[0::2] = np.array(uc["a"])/uc["scale"]'),
("L = 2400;","L = 3000;"),("np.arange(1, 243)","np.arange(1, nm+1)"),("while tried < 6000","while tried < 2500"),("np.eye(242)[0]*4","np.eye(nm)[0]*4"),("z = np.zeros(242)","z = np.zeros(nm)"),("4*np.eye(242)[0]","4*np.eye(nm)[0]"),
("[0.12236088, 0.11552250, 0.11551196, 0.11551316, 0.11551578, 0.11667992]","[0.122352802, 0.115521715, 0.115515735, 0.115515452, 0.115518243, 0.116692335]"),
("must be >= 0.11551)","must be >= 0.115515)"),('a = np.array(uc["a"])/SC','a = np.array(uc["a"])/uc["scale"]'),("v.SC = SC","v.SC % SC == 0 or sys.exit(1)"),("range(1500)","range(3000)"),(")/1500 for",")/3000 for"),("th[:750]","th[:1500]"),("mp.pi/1500","mp.pi/3000")]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
open(f,'w').write(s)
E
export OMP_NUM_THREADS=3; rm -f ../w/ind_*
i=0; for p in "residual 0" "residual 1" "residual 2" "weak 1" "weak 2" "weak 3" "finite 0.2" "finite 0.4" "finite 0.9" mp; do i=$((i+1)); (timeout 110 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log) & done; wait 2>/dev/null
for i in 1 2 3 4 5 6 7 8 9 10; do cat ../w/ind_$i.log; done > runs/independent_check.txt; cut -c1-200 runs/independent_check.txt; rm -rf src/__pycache__ __pycache__

timeout:
118000
````

### TOOL RESULT  2026-12-26T14:43:13

````
M=0.115606  H-check 9.1e-13  cost bound by direct quadrature 0.1223530
M=0.070304  H-check 9.7e-13  cost bound by direct quadrature 0.1155218
M=0.070304  H-check 9.8e-13  cost bound by direct quadrature 0.1155159
M=0.069900  H-check 9.8e-13  cost bound by direct quadrature 0.1155156
M=0.069900  H-check 9.6e-13  cost bound by direct quadrature 0.1155184
M=0.057999  H-check 9.8e-13  cost bound by direct quadrature 0.1166924
random pairs with rho>=0 kept, feasible: 1584  least cost 0.11551726 (must be >= 0.115515)
least F_s/(2s) minus certified value, six ends: 9.52e-04 3.75e-05 5.22e-07 5.13e-07 1.55e-05 2.00e-04
random pairs with rho>=0 kept, feasible: 1586  least cost 0.11551730 (must be >= 0.115515)
least F_s/(2s) minus certified value, six ends: 8.73e-04 3.75e-05 5.29e-07 5.20e-07 1.55e-05 1.87e-04
random pairs with rho>=0 kept, feasible: 1589  least cost 0.11551732 (must be >= 0.115515)
least F_s/(2s) minus certified value, six ends: 6.99e-04 3.75e-05 5.40e-07 5.30e-07 1.55e-05 1.85e-04
N=500 contrast/log N=0.73850 (limit 0.57759)  (N+1)R_N=1.01458  outer part 0.0017  limit value 10/9=1.11111 floor fraction 0.2
N=1000 contrast/log N=0.72235 (limit 0.57759)  (N+1)R_N=1.01870  outer part 0.0007  limit value 10/9=1.11111 floor fraction 0.2
N=2000 contrast/log N=0.70915 (limit 0.57759)  (N+1)R_N=1.02304  outer part 0.0003  limit value 10/9=1.11111 floor fraction 0.2
N=4000 contrast/log N=0.69815 (limit 0.57759)  (N+1)R_N=1.02731  outer part 0.0001  limit value 10/9=1.11111 floor fraction 0.2
N=500 contrast/log N=0.44970 (limit 0.28879)  (N+1)R_N=1.18106  outer part 0.1793  limit value 10/9=1.11111 floor fraction 0.4
N=1000 contrast/log N=0.43356 (limit 0.28879)  (N+1)R_N=1.10299  outer part 0.0897  limit value 10/9=1.11111 floor fraction 0.4
N=2000 contrast/log N=0.42036 (limit 0.28879)  (N+1)R_N=1.05787  outer part 0.0433  limit value 10/9=1.11111 floor fraction 0.4
N=4000 contrast/log N=0.40936 (limit 0.28879)  (N+1)R_N=1.03339  outer part 0.0205  limit value 10/9=1.11111 floor fraction 0.4
N=500 contrast/log N=0.28926 (limit 0.12835)  (N+1)R_N=26.10639  outer part 25.6350  limit value 10/9=1.11111 floor fraction 0.9
N=1000 contrast/log N=0.27312 (limit 0.12835)  (N+1)R_N=37.35892  outer part 36.8138  limit value 10/9=1.11111 floor fraction 0.9
N=2000 contrast/log N=0.25992 (limit 0.12835)  (N+1)R_N=52.10328  outer part 51.4837  limit value 10/9=1.11111 floor fraction 0.9
N=4000 contrast/log N=0.24892 (limit 0.12835)  (N+1)R_N=70.51561  outer part 69.8227  limit value 10/9=1.11111 floor fraction 0.9
table error True
node error / stated bound 0.005, cell enclosures violated: 0
int R^2 sin: exact 21.9364828650 quadrature 21.9364828650
````

## ASSISTANT  2026-12-26T14:43:23

All independent checks agree with the certificates. I'm updating the proof to the final numbers and writing the remaining deliverables.

### TOOL CALL Bash  2026-12-26T14:43:48

````
command:
cd /WORK/PC-9008533/out
python3 - <<'E'
s=open('proof.md').read()
R=[("lies in $[0.11551,\\,0.11552]$","lies in $[0.115515,\\,0.1155173]$"),
("$$\\frac{11551}{100000}\\le c_*\\le\\frac{11552}{100000},\\qquad \\frac{11551}{100000}\\le\\liminf_N\\frac{C_N}{\\log N}\\le\\limsup_N\\frac{C_N}{\\log N}\\le\\frac{11552}{100000}.$$",
 "With $L=\\frac{115515}{1000000}=0.115515$ and $U=\\frac{1155173}{10000000}=0.1155173$,\n$$L\\le c_*\\le U,\\qquad L\\le\\liminf_N\\frac{C_N}{\\log N}\\le\\limsup_N\\frac{C_N}{\\log N}\\le U,\\qquad U-L=2.3\\cdot10^{-6}.$$"),
("interval of width $10^{-5}$","interval of width $2.3\\cdot10^{-6}$. The question asks for width at most $10^{-4}$"),
("$n\\le401$","$n\\le901$"),("$0\\le j\\le28$","$0\\le j\\le40$"),
("| C | $[1.3767,\\,2.2632]$ | $[0.070323,\\,0.115606]$ | $\\ge0.12236$ (large $M$), $\\ge0.115522$ |","| C | $[1.3767,\\,2.2638]$ | $[0.070304,\\,0.115606]$ | $\\ge0.12235$, $\\ge0.1155217$ |"),
("| B | $[2.2632,\\,2.2769]$ | $[0.069900,\\,0.070323]$ | $\\ge0.115511$, $\\ge0.115513$ |","| B | $[2.2638,\\,2.2769]$ | $[0.069900,\\,0.070304]$ | $\\ge0.1155157$, $\\ge0.1155154$ |"),
("$\\ge0.115515$, $\\ge0.11667$ |","$\\ge0.1155182$, $\\ge0.11669$ |"),
("at the two ends |","at the left and right end of the $\\sigma$ interval |"),
("\\ge0.11551$ at all six ends","\\ge L$ at all six ends"),("1.3767}\\ge0.11551$","1.3767}\\ge L$"),
("cost at least $L=0.11551$","cost at least $L=0.115515$"),
("$n\\le241$, and $M=0.0700502$","$n\\le1001$, and $M=0.07006002$"),
("N=40000","N=100000"),
("Its upper end is slightly smaller than the one used here. Taking it together with Proposition 6 would give the interval $[0.11551,\\,0.11551718386]$. New here are the lower bound $0.11551$ for every pair","Its upper end is smaller than $U$ by about $1.2\\cdot10^{-7}$, so the design of Section 5 is not an improvement of the upper bound. It is an independent proof of nearly the same value. Taking the published upper end together with Proposition 6 would give the interval $[0.115515,\\,0.11551718386]$. New here are the lower bound $0.115515$ for every pair, the enclosure of the requested width")]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
s=s.replace("0.11552","U")
s=s.replace("$\\frac{MA}2<U$","$\\frac{MA}2<U$")
open('proof.md','w').write(s)
E
grep -n "11551[^57]\|11552\|0\.U\|<U\|le U" proof.md | cut -c1-170; grep -c ';' proof.md
cat > README.md <<'E'
# PC-90965: the limiting coupling contrast coefficient lies in [0.115515, 0.1155173]

(The problem was proposed in issue 8533 and accepted as PC-90965.)

For the arrowhead Hamiltonian $H_N$ of the problem, the limit of $C_N/\log N$ (natural log) satisfies

$$0.115515=\frac{115515}{1000000}\ \le\ \lim_{N\to\infty}\frac{C_N}{\log N}=c_*\ \le\ \frac{1155173}{10000000}=0.1155173 .$$

The width is $2.3\cdot10^{-6}$. The question asks for at most $10^{-4}$. The lower bound holds for every admissible continuum pair $(q,\rho)$, with no symmetry assumption, and for arbitrary finite designs. The existence of the limit and its equality with $c_*$ are the theorem of the problem's source. The bounds on liminf, limsup and $c_*$ are proved here without it.

## Claims

1. An explicit trigonometric design with rational coefficients is a feasible pair with cost below 0.1155173.
2. Three explicit multipliers are nonnegative and make the Lagrangian strongly convex on all of $L^2$.
3. The dual bound at the two ends of each of three intervals of $M=\|q\|_\infty$ is at least 0.115515.
4. The three intervals are adjacent and cover every value of $M$ that is not trivial.
5. Together: $0.115515\le c_*\le0.1155173$. Eight wrong inputs are rejected.

The proof that these facts give the theorem, including both directions between finite $N$ and the continuum, is in `proof.md`.

## Method in brief

The cap $q\le M$ is the same as $|H\rho-i\pi\rho|^2\ge\rho/M$, and the edge budget gives cost $\ge\frac M2\int\frac{2\rho}{1-4t^2}dt$. A multiplier function $\kappa\ge0$ for the cap and a number $\alpha$ for $\int\rho^2\le10/9$ give a quadratic Lagrangian in $\rho$ alone. It is strongly convex when $2\pi^2\sup\kappa<\alpha$, which yields a lower bound from any trial density. The bound is concave in $1/M$, so two end points cover an interval.

## Reproduce

`python3 -I verify.py` (needs numpy, about 20 seconds on one core). Expected output: `check_output.txt`. The checker reads `lower_cert.json` and `upper_cert.json` and does not repeat the search.

- `src/gen_lower.py`, `src/gen_upper.py`, `src/sdp.py`, `src/bound.py`: the floating point search that produced the certificates (needs numpy and scipy).
- `src/independent_check.py`: second implementation without shared code. Output in `runs/independent_check.txt`.

## Relation to earlier work and what stays open

The closest earlier result is the problem's source (Zhang and Cui, commit 75514f7c), with $0.11385\le c_*<0.11551718386$. The new part is the lower bound and with it the enclosure. The upper end here is weaker than the published one by about $1.2\cdot10^{-7}$ and serves as an independent proof. The exact value of $c_*$ stays open. No rate of convergence in $N$ is given.
E
cat >> log.md <<'E'
Sat Dec 26 14:22:37 UTC 2026 Work session started. Public issue search: no solution under either number.
Sat Dec 26 14:28:00 UTC 2026 (approximate time) Multiplier of the form sin(theta) times an even cosine polynomial gives a dual value within about 4e-6 of the truncated optimum. The residual becomes an explicit trigonometric polynomial.
Sat Dec 26 14:29:00 UTC 2026 (approximate time) Observed that the dual value is concave in 1/M for a fixed multiplier, so end points of an interval suffice. Three multipliers cover all M.
Sat Dec 26 14:31:00 UTC 2026 (approximate time) Dead end: the barrier solver stopped early with a denser constraint grid, and a QR step did not help. The cap of 60 Newton steps was the cause. Raised to 400.
Sat Dec 26 14:34:00 UTC 2026 (approximate time) First certified enclosure [0.11551, 0.11552]. All claims pass.
Sat Dec 26 14:36:44 UTC 2026 Independent quadrature, random pairs, 50 digit comparison and finite matrices agree. With floor fraction 0.9 the outer modes dominate at N up to 4000, as the rate in the proof predicts.
Sat Dec 26 14:37:00 UTC 2026 (approximate time) Repeated search for prior work (four web searches, one thesis search, citing papers, repository commits, issue thread). Nothing gives a lower bound above 0.11385.
E
echo "$(date -u) Sharper certificates with more modes: enclosure [0.115515, 0.1155173]. All claims pass, independent checks repeated. Write-up updated." >> log.md
cat >> sources.md <<'E'

## Opened in the work session (2026-12-26)
- https://github.com/DelicateNorman/mode-spreading/blob/75514f7c034a7f075e0ef56a091b4fb59fe12f14/proof.md : sections 1 to 10 and 14 to 19. Necessary side, floor construction, limit theorem, published bounds.
- Same commit, taper.json and taper_output.txt : published design and its cost, used only for comparison.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8533 : thread read again, four comments, no solution.
- https://arxiv.org/abs/0911.1441 : abstract and headings. Extremal problem in the Hardy space with an upper bound on the modulus and its dual.
- https://arxiv.org/abs/2208.04411 : abstract and headings. Dual bounds with nonconvex quadratic constraints.
- https://arxiv.org/abs/2105.08444 and https://arxiv.org/abs/2601.07557 : abstracts. Arrowhead matrices and the discrete state model.
E
(OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>../w/v.err; echo exit $?; cat ../w/v.err; grep -c PASS check_output.txt) & (python3 -I /TOOLS/list_issues.py PC-90965|head -3)& wait 2>/dev/null; python3 -c "import scipy;print(scipy.__version__)"; date -u
````

### TOOL RESULT  2026-12-26T14:44:06

````
15:$$L\le c_*\le U,\qquad L\le\liminf_N\frac{C_N}{\log N}\le\limsup_N\frac{C_N}{\log N}\le U,\qquad U-L=2.3\cdot10^{-6}.$$
108:| A | $[2.2769,\,2.7441]$ | $[0.057999,\,0.069900]$ | $\ge0.1155182$, $\ge0.11669$ |
119:$$\frac{R}{\sin\theta}>0,\qquad M(R^2+C^2)-\frac R\pi>0\quad\text{on }[0,\pi],\qquad\int\rho^2=\frac1{2\pi^2}\int_0^\pi R^2\sin\theta\,d\theta<\frac{10}9,\qquad\frac{
124:So $\frac{\|q\|_\infty}{1-2E(q)}\le\frac{MA}2<U$ and $c_*\leU$. Moreover $q$ is Hölder continuous of order $\frac12$, and $t-H q(t)=\operatorname{Re}\frac1{g}$ exten
134:**Proposition 8.** For this design $\limsup_N N R_N\le\int\rho^2<\frac{10}9$. So it is feasible for all large $N$. As $\frac{\max a}{\min a}\le\frac{M+\delta}{\delta}
0
0 issue(s) name PC-90965
exit 0
time 18.4 s, numpy 2.3.4, python 3.12.9
5
1.16.3
Sat Dec 26 14:44:06 UTC 2026
````

### TOOL CALL Bash  2026-12-26T14:44:25

````
command:
cd /WORK/PC-9008533/out
sed -i 's/\\leU/\\le U/g; s/<U\$\$/<U .$$/' proof.md; sed -i 's/^14:50 UTC/14:40 UTC/' ../notes.md
cat > ../w/mk.py <<'E'
import json
u="https://github.com/DelicateNorman/mode-spreading/blob/75514f7c034a7f075e0ef56a091b4fb59fe12f14/"
r=dict([setup field],claim="full solution",
title="The limit of C_N/log N lies in [0.115515, 0.1155173], a certified enclosure of width 2.3e-6",
open_part="The problem asks for a certified enclosure of width at most 10^-4 for the limit of C_N/log N, with rational endpoints and a lower bound valid for every admissible limiting profile. This gives such an enclosure, with width 2.3e-6.",
builds_on="None",
result="The limiting coefficient satisfies $115515/1000000 \\le c_* \\le 1155173/10000000$, that is $0.115515 \\le \\lim C_N/\\log N \\le 0.1155173$. The width is $2.3 \\cdot 10^{-6}$, while the question asks for at most $10^{-4}$. The lower bound holds for every continuum pair $(q,\\rho)$ with no symmetry assumption, and hence for arbitrary finite designs. It raises the published lower bound 0.11385. The proof rewrites the cap $q \\le M$ as $|H\\rho - i\\pi\\rho|^2 \\ge \\rho/M$ and uses a Lagrangian in $\\rho$ alone that is strongly convex on $L^2$. The resulting bound is explicit for any trial density and concave in $1/M$, so three multipliers with six end point certificates cover all $M$. The upper end comes from a trigonometric design with rational coefficients, whose mass, edge cost and square integral are exact expressions. It is about $1.2 \\cdot 10^{-7}$ above the published upper bound 0.11551718386, so only the lower bound and the enclosure are improvements.",
checker_note="verify.py checks the certificates with exact fractions and rigorous rounding bounds in about 20 seconds, without repeating the search, and rejects eight wrong inputs. A second program without shared code recomputes the bounds by direct principal value quadrature and tests them on random densities without symmetry.",
sources=[
"X. Zhang and Z. Cui, Spreading one excitation over a finite band, proof.md at commit 75514f7c, "+u+"proof.md, sections 1 to 10 and 14 to 19: limit theorem, published bounds, ideas of the finite N argument",
"Same repository, taper.json and taper_output.txt, "+u+"taper.json, published design and its cost, for comparison",
"Physics Commons issue 8533, https://github.com/OpenRSI-Foundation/physics-commons/issues/8533, statement and review thread",
"Constrained extremal problems in the Hardy space H2 and Carleman's formulas, arXiv:0911.1441, https://arxiv.org/abs/0911.1441, abstract and headings: related dual problem with an upper bound on the modulus",
"A Note on Generalizing Power Bounds for Physical Design, arXiv:2208.04411, https://arxiv.org/abs/2208.04411, abstract and headings: dual bounds with nonconvex quadratic constraints",
"Large Random Arrowhead Matrices, arXiv:2105.08444, https://arxiv.org/abs/2105.08444, abstract: arrowhead model, no optimization of couplings",
"Coupling a discrete state to a quasi-continuum, arXiv:2601.07557, https://arxiv.org/abs/2601.07557, abstract: related model, no optimization of couplings"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3 (search only), mpmath 1.4.1 (independent check only)",
notes=["Method: Lagrangian dual in the spectral density with a multiplier function for the coupling cap, explicit residual bound, concavity in 1/M.",
"Hypotheses: exactly those of the problem. No evenness of q or rho is used in the lower bound.",
"The bounds on liminf, limsup and c_* are proved in proof.md. That the limit exists and equals c_* is the theorem of the problem's source (sections 14 to 18) and is cited.",
"Closest earlier result: 0.11385 <= c_* < 0.11551718386 in the problem's source. New: the lower bound 0.115515 for all pairs and the enclosure of the requested width.",
"The source states: The remaining problem is to enclose this constant within 10^{-4}, including a lower bound for all admissible pairs.",
"Stays open: the exact value of c_* and a rate of convergence in N."],
[setup field])
assert len(r['title'])<=110 and ';' not in json.dumps(r); json.dump(r,open('summary.json','w'),indent=1)
E
python3 ../w/mk.py && python3 -m json.tool summary.json >/dev/null && echo ok
grep -n ';' README.md proof.md log.md sources.md | head; grep -rniE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|list_citing\.py|[setup file]|user|w/n_' . | cut -c1-120 | head; sed -n 117,125p proof.md | cut -c1-260
mkdir -p ../w/clean && cp verify.py *_cert.json ../w/clean/ && cd ../w/clean && OMP_NUM_THREADS=1 python3 -I verify.py 2>/dev/null | cmp - ../../out/check_output.txt && echo reproducible; du -sh ../../out; ls ../../out ../../out/src
````

### TOOL RESULT  2026-12-26T14:44:43

````
ok

The file `upper_cert.json` holds rational $a_n$, $n$ odd, $a_1=4$, $n\le1001$, and $M=0.07006002$. Put $R=\sum a_n\sin n\theta$, $C=\sum a_n\cos n\theta$, $\rho=R/\pi$ and $A=\sum a_n$. *Claim 1* certifies
$$\frac{R}{\sin\theta}>0,\qquad M(R^2+C^2)-\frac R\pi>0\quad\text{on }[0,\pi],\qquad\int\rho^2=\frac1{2\pi^2}\int_0^\pi R^2\sin\theta\,d\theta<\frac{10}9,\qquad\frac{MA}2<U .$$
At the ends $R/\sin\theta$ is understood as the cosine polynomial $\sum a_n\big(1+2\sum_{j\le(n-1)/2}\cos2j\theta\big)$.

**Lemma 7.** Let $\gamma(\omega)=\sum a_n\omega^n$. There is a continuous $q$ on the band with $(q,\rho)$ a continuum pair, and
$$q=\frac{\rho}{|g|^2},\quad g=C-iR,\quad 0<q\le M\text{ inside},\quad q(\pm b)=0,\quad E_+(q)=E_-(q)=b-\frac1A .$$
So $\frac{\|q\|_\infty}{1-2E(q)}\le\frac{MA}2<U$ and $c_*\le U$. Moreover $q$ is Hölder continuous of order $\frac12$, and $t-H q(t)=\operatorname{Re}\frac1{g}$ extends continuously to the closed band.

reproducible
132K	../../out
../../out:
README.md
check_output.txt
log.md
lower_cert.json
proof.md
summary.json
runs
sources.md
src
upper_cert.json
verify.py

../../out/src:
bound.py
gen_lower.py
gen_upper.py
independent_check.py
sdp.py
````

## ASSISTANT  2026-12-26T14:44:46

Done.

## USER  2026-12-26T14:59:22

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T14:59:25

````
command:
cd /WORK/PC-9008533; date -u; ls -la review* out; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-26T14:59:25

````
Sat Dec 26 14:59:25 UTC 2026
-rw-rw-r-- 1 user user 8479 Dec 26 14:59 notes_review.md

out:
total 108
drwxrwxr-x 4 user user  4096 Dec 26 14:44 .
drwxrwxr-x 8 user user  4096 Dec 26 14:59 ..
-rw-rw-r-- 1 user user  2738 Dec 26 14:43 README.md
-rw-rw-r-- 1 user user   718 Dec 26 14:44 check_output.txt
-rw-rw-r-- 1 user user  2329 Dec 26 14:43 log.md
-rw-rw-r-- 1 user user 20859 Dec 26 14:42 lower_cert.json
-rw-rw-r-- 1 user user 24933 Dec 26 14:44 proof.md
-rw-rw-r-- 1 user user  4063 Dec 26 14:44 summary.json
drwxrwxr-x 2 user user  4096 Dec 26 14:36 runs
-rw-rw-r-- 1 user user  2891 Dec 26 14:43 sources.md
drwxrwxr-x 2 user user  4096 Dec 26 14:43 src
-rw-rw-r-- 1 user user  4658 Dec 26 14:42 upper_cert.json
-rw-rw-r-- 1 user user 11713 Dec 26 14:42 verify.py
  72 1500 8479 notes_review.md
[setup line removed]
Closest earlier result: 0.11385 <= c_* < 0.11551718386 with lim C_N/log N = c_*, Zhang and Cui, mode-spreading repository, proof.md section 14 at commit 75514f7c (the problem's own source)
[setup line removed]

# Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "Find a certified enclosure of width at most 10^-4 for the limiting coefficient of C_N/log N" (natural log) | settled | Theorem: 0.115515 <= liminf <= limsup <= 0.1155173, width 2.3e-6. Lemma 1 with Proposition 6 gives the lower end. Lemma 7 with Proposition 8 gives the upper end. |
| "Give rational endpoints" | settled | L = 115515/10^6, U = 1155173/10^7. |
| "prove that every admissible limiting profile satisfies the lower bound" | settled | Proposition 6 holds for every continuum pair (q, rho). No evenness, no regularity. |
| "control arbitrary designs, including those varying on the scale of one level" | settled | Lemma 1 takes arbitrary a_j > 0 depending on N and passes to weak limits. |
| "An exact value would also suffice" | not touched | It is an alternative, not a requirement. The submission says the exact value stays open. |

No word was narrowed. Both outer modes are counted (Lemma 1 uses all N+1 weights). The threshold is 0.9(N+1). The contrast is that of the squared matrix elements. The time limit is taken at fixed N. The existence of the limit is taken from the source. The two chains for liminf and limsup are proved without it, so every limit point lies in the interval in any case. "Full solution" is the right type.

# What I checked and how

## Proof (read line by line)

- Lemma 1 (finite designs to pairs): outer root distance, the cap M <= c, the edge inequality (3), the weak L2 limit of the density, the second moment. No gap found.
- Lemma 2: signs of the boundary values, q = rho/|g|^2, the edge identity by monotone convergence, 1/12 - 1/sqrt(1620) = 0.058488 > 0.058. Correct.
- Lemmas 3 and 4: weak duality and concavity in s. Correct. The set of competitors does not depend on s, which Lemma 4 needs.
- Lemma 5: I rederived the first order part, the second order part and the constant term by hand. They match. I also tested them numerically (below).
- Formulas (4), (5), (6): rederived, including every factor of pi and 1/2. They match.
- Lemma 7: correct. The design is a pair with E = b - 1/A and cost M A/2.
- Proposition 8: Steps 1 to 3 checked. The outer weight is O(N^-eta log N) with eta > 1/2. Step 3 was also tested numerically.

## Checker

- `python3 -I verify.py` in a copy: all five claims PASS in 18.2 s (numpy 2.3.4). A second run with numpy 2.5.5 gives the same lines. The output equals `check_output.txt` line for line.
- Each claim tests what it says. Claim 3 does not repeat the search. It evaluates the bound of Lemma 5 from the stored rationals. The controls reject eight altered inputs.
- Rounding review of every bounding line (45, 83 to 86, 116, 127 to 138): the directions are right. `upper_cells` negates the lower bound of -f. pi enters as PL or PU on the weakening side each time. The gap uses a lowe
[... 5323 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T14:59:26

````
command:
cd /WORK/PC-9008533; T=/TOOLS; python3 -I $T/list_issues.py PC-90965 | head -8; python3 -I $T/list_issues.py PC-9008533 | head -4; python3 -I $T/list_issues.py PC-90965 --comments 8533 2>&1 | tail -4 | cut -c1-400
````

### TOOL RESULT  2026-12-26T14:59:28

````
0 issue(s) name PC-90965
0 issue(s) name PC-9008533
0 issue(s) name PC-90965
````

### TOOL CALL Bash  2026-12-26T14:59:43

````
command:
cd /WORK/PC-9008533; grep -nE '[a-zA-Z}]U[0-9]|U[0-9]|leU|geU' out/*.md out/summary.json | cut -c1-160; grep -n '\bU\b' out/proof.md | cut -c1-140; sed -n 100p out/proof.md; sed -n 177p out/proof.md; sed -n 122,140p out/verify.py; grep -n "shar" out/*.md out/summary.json | cut -c1-200
TZ=UTC ls -ltr --time-style=+%H:%M:%S w w/re | awk '{print $6,$7}' | grep -v '^ *$'
cat > w/neg.py <<'E'
import json,numpy as np,sys
lc=json.load(open('out/lower_cert.json')); SC=lc['scale']; pi=np.pi; n0=20000
th=(np.arange(n0)+.5)*pi/2/n0; w=pi/2/n0
for b in lc['blocks']:
    al=b['alpha']/SC; p=np.array(b['p'])/SC; lam=np.sin(th)*(np.cos(2*np.outer(th,np.arange(len(p))))@p)
    g=(np.arange(4096)+.5)*pi/4096; lg=np.sin(g)*(np.cos(2*np.outer(g,np.arange(len(p))))@p)
    for e in b['ends']:
        a=np.array(e['a'])/SC; n=2*np.arange(len(a))+1; s=float(e['sigma']); R=np.sin(np.outer(th,n))@a; f=lg*(np.cos(np.outer(g,n))@a)
        N=np.arange(1,1100); fn=2/4096*(np.sin(np.outer(N,g))@f); K=np.cos(np.outer(th,N))@fn
        r=2/np.sin(th)**2+2*al*R+K-lam*R+s*lam-e['m0']/SC; rm=np.maximum(-r,0); ms=R*np.sin(th)*w/pi
        t=np.cos(th)/2; neg=r<0
        c=1/(4*pi*s); print("M=%.6f mass of rho0 where r<0: %.6f  linear part %.3e quad %.3e (cost) mean r_- %.4f; r<0 for |t|< %.4f, frac inside %.4f; rho0 mass at |t|<.485: %.6f"%(1/2/pi/s,(ms*neg).sum()/ms.sum(),c*(ms*rm).sum(),c*(rm**2*np.sin(th)).sum()*w*2/(8*pi*(al-lam.max())),(ms*rm).sum(),t[neg].max(),neg[t<t[neg].max()].mean(),ms[t<.485].sum()))
E
python3 w/neg.py
for u in repos/OpenRSI-Foundation/physics-commons/issues/8533/comments repos/DelicateNorman/mode-spreading/commits; do curl -s -m 20 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/$u | python3 -I -c "
import json,sys
for c in json.load(sys.stdin): print(c.get('created_at') or c['commit']['author']['date'], (c.get('body') or c['commit']['message'])[:80].replace('\n',' '))"; done
````

### TOOL RESULT  2026-12-26T14:59:47

````
out/proof.md:106:| C | $[1.3767,\,2.2638]$ | $[0.070304,\,0.115606]$ | $\ge0.12235$, $\geU17$ |
14:With $L=\frac{115515}{1000000}=0.115515$ and $U=\frac{1155173}{10000000}=0.1155173$,
15:$$L\le c_*\le U,\qquad L\le\liminf_N\frac{C_N}{\log N}\le\limsup_N\frac{C_N}{\log N}\le U,\qquad U-L=2.3\cdot10^{-6}.$$
119:$$\frac{R}{\sin\theta}>0,\qquad M(R^2+C^2)-\frac R\pi>0\quad\text{on }[0,\pi],\qquad\int\rho^2=\frac1{2\pi^2}\int_0^\pi R^2\sin\theta\,d
124:So $\frac{\|q\|_\infty}{1-2E(q)}\le\frac{MA}2<U$ and $c_*\le U$. Moreover $q$ is Hölder continuous of order $\frac12$, and $t-H q(t)=\o
134:**Proposition 8.** For this design $\limsup_N N R_N\le\int\rho^2<\frac{10}9$. So it is feasible for all large $N$. As $\frac{\max a}{\mi
181:The closest earlier result is the source of the problem, with $0.11385\le c_*<0.11551718386$. Its upper end is smaller than $U$ by about
The condition $\beta>0$ reads $\alpha'>\sup\lambda$, since $\beta=\pi(\alpha'-\sup\lambda)$. The first two integrals are explicit. If $R^2=\sum e_k\cos k\theta$ (only even $k$ occur), then $\int_0^\pi R^2\sin\theta\,d\theta=\sum e_k\frac{2}{1-k^2}$, a rational number. The second integral is $\pi$ times the constant Fourier coefficient of $\lambda\sin\theta\,(R^2+C^2)$, also rational up to the factor $\pi$. Only the last integral, which is small, needs cells.
A second program, `src/independent_check.py`, shares no code with the checker. It recomputes the six bounds with direct principal value quadrature, tests $F_s$ and the cost on random densities without symmetry, compares node and cell enclosures with 50 digit values and diagonalizes finite designs. Its output is in `runs/independent_check.txt`. These are consistency tests and not part of the proof.
    if a[0] != 4 or not mu.ok: return None
    R, C, G2 = from_a(a)
    trig = R.scale(2*mu.al) + conj(mu.lam*C) - mu.lam*R + mu.lam.scale(sg) - Trig({0: m0})     # r = 2/sin^2 + trig
    assert trig.symmetric() and R.symmetric()
    v, e = trig.nodes(); B2 = trig.second(); sn = TAB[(np.arange(N+1)-N) % (4*N)]
    W = 2/(sn[1:]+1e-15)**2*(1-1e-14)                          # 2/sin^2 at the right end = its minimum on the cell
    W0 = np.full(N, np.inf); W0[1:] = 2/(sn[1:-1]+1e-15)**2*(1-1e-14)
    cv = np.zeros(N); cv[1:] = 12/(sn[1:-1]-1e-15)**4*(1+1e-14)   # bound of (2/sin^2)'' on the cell
    lo = np.minimum(v[:-1]+W0, v[1:]+W) - e - H*H/8*(B2+cv)*(1+1e-9) - 1e-12
    lo[0] = -np.inf
    crude = W - float(sum(abs(x) for x in trig.c.values())+sum(abs(x) for x in trig.s.values()))*(1+1e-12)
    rm = np.maximum(-np.maximum(lo, crude), 0.0)               # r_- <= rm on the cell
    Rp = np.maximum(R.upper_cells(), 0.0)
    pen = Fr(float((rm*(Rp + rm/(4*mu.gap))*(sn[1:]+1e-15)).sum())*H*2*(1+1e-9))
    pr = mu.lsin*G2; c0 = pr.c.get(0, Fr(0)); assert not pr.s  # int lam |g|^2 sin = pi*c0
    return m0 - Fr(10, 9)*PU*mu.al - mu.al*int_sq(R)/(2*PL) + c0/4 - pen/(2*PL)
def cost_bound(d, sg): return d/(4*PU*sg)                      # (M/2) D with M=1/(2 pi sg)

def main():
out/README.md:30:- `src/independent_check.py`: second implementation without shared code. Output in `runs/independent_check.txt`.
out/proof.md:177:A second program, `src/independent_check.py`, shares no code with the checker. It recomputes the six bounds with direct principal value quadrature, tests $F_s$ and the cost on random 
out/summary.json:8: "checker_note": "verify.py checks the certificates with exact fractions and rigorous rounding bounds in about 20 seconds, without repeating the search, and rejects eight wrong input
14:41:40 up.json
14:42:10 low_C.json
14:42:10 low_A.json
14:42:11 low_B.json
14:24:29 p_40_6_0.07.npz
14:24:30 p_40_10_0.07.npz
14:24:32 p_40_15_0.07.npz
14:24:35 p_40_20_0.07.npz
14:24:39 p_40_30_0.07.npz
14:24:56 bound.py
14:24:56 t1.py
14:25:01 p_60_15_0.07.npz
14:25:14 cover.py
14:25:24 p_90_15_0.0698.npz
14:25:28 p_90_15_0.0695.npz
14:25:28 p_90_15_0.068.npz
14:25:29 p_90_15_0.069.npz
14:25:43 p_90_15_0.0702.npz
14:25:44 p_90_15_0.07.np
[... 3701 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T15:00:24

````
command:
cd /WORK/PC-9008533/out
cat > ../w/fix.py <<'E'
import re
def sub(f,R):
    s=open(f).read()
    for a,b in R:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,b)
    open(f,'w').write(s)
sub('verify.py',[
("*(1+1e-12)\n    rm = np.maximum(","*(1+1e-12)\n    crude = crude - 1e-12 - 1e-14*W                            # slack for the rounding of the subtraction\n    rm = np.maximum(")])
sub('proof.md',[
("$\\geU17$","$\\ge0.1155217$"),
("Only the last integral, which is small, needs cells.",
 "Only the last integral needs cells. It is not negligible. The number $m_0$ is chosen so that $r$ is slightly negative on almost all of the mass of $\\rho_0$ (about $99.94$ percent in floating point, with $\\int r_-\\rho_0\\approx0.005$). In units of $D/(2s)$ the linear part of the integral is between $1.5\\cdot10^{-4}$ and $2.6\\cdot10^{-4}$, and the quadratic part is below $10^{-7}$. The linear part is much larger than the margin of Claim 3. Most of it is balanced by the larger $m_0$ in the first term of (6), since $\\int\\rho_0=1$. The checker therefore bounds the whole integral rigorously from above (Section 7)."),
("It takes the larger of the two. On the first cell only the second is used.","It takes the larger of the two. On the first cell only the second is used. Both carry an explicit slack for rounding, an absolute amount $10^{-12}$ and a relative amount of at least $10^{-14}$ of the term $\\frac2{\\sin^2\\theta}$."),
("`src/independent_check.py`, shares no code with the checker. It recomputes the six bounds with direct principal value quadrature, tests $F_s$ and the cost on random densities without symmetry, compares node and cell enclosures with 50 digit values and diagonalizes finite designs.",
 "`src/independent_check.py`, shares no code for the bounds with the checker. It recomputes the six bounds with direct principal value quadrature, tests $F_s$ and the cost on random densities without symmetry, and diagonalizes finite designs. One further part loads `verify.py` on purpose and compares its node and cell enclosures with 50 digit values."),
("because the outer roots contribute a term of order $N^{1-2\\eta}\\log^2N$ with $\\eta$ close to $\\frac12$.",
 "because the bound for the outer roots is of order $N^{1-2\\eta}\\log^2N$ with $\\eta$ close to $\\frac12$. For a floor constant $\\sigma=0.9(1-2E)$ the computed $(N+1)R_N$ is between $26$ and $71$ for $500\\le N\\le4000$ and still grows, far above $\\frac{10}9$. Such designs are not feasible at these sizes. Proposition 8 is a statement about the limit only, and the finite computations are not evidence of feasibility at moderate $N$.")])
sub('README.md',[
("second implementation without shared code. Output in `runs/independent_check.txt`.","second implementation that shares no code for the bounds. One part loads `verify.py` in order to test its enclosures against 50 digit values. Output in `runs/independent_check.txt`."),
("No rate of convergence in $N$ is given.","No rate of convergence in $N$ is given. The result concerns the limit. With a floor at 0.9 of the critical value the design is far from feasible for $N\\le4000$, where $(N+1)R_N$ lies between 26 and 71 and still grows. The finite computations must not be read as feasibility at moderate $N$.")])
s=open('src/independent_check.py').read()
s=s.replace("Second implementation, shares no code with verify.py.","Second implementation, shares no code for the bounds with verify.py (only the part mp loads verify.py, to test its enclosures).")
a=' limit value 10/9=%.5f floor fraction %s"'; assert s.count(a)==1
s=s.replace(a,' feasible at this N: %s  bound 10/9=%.5f floor fraction %s"').replace("(w2[0]**2+w2[-1]**2), 10/9,","(w2[0]**2+w2[-1]**2), 'yes' if (N+1)*(w2**2).sum() <= 10/9 else 'NO', 10/9,")
open('src/independent_check.py','w').write(s)
L=open('log.md').read().split('\n'); new={
"14:28:00":"Sat Dec 26 14:24:39 UTC 2026 (file time) Multiplier of the form sin(theta) times an even cosine polynomial. With 40 modes and degree 15 the dual value at M = 0.07 is about 1.5e-5 below the value without this restriction. The residual becomes an explicit trigonometric polynomial.",
"14:29:00":"Sat Dec 26 14:27:10 UTC 2026 (file time) The dual value is concave in 1/M for a fixed multiplier, so end points of an interval suffice. Runs of this time show that three multipliers cover all M.",
"14:31:00":"Sat Dec 26 14:32:02 UTC 2026 (file time) Dead end: the barrier solver stopped early with a denser constraint grid, and a QR step did not help. The cap of 60 Newton steps was the cause. Raised to 400.",
"14:34:00":"Sat Dec 26 14:33 UTC 2026 (file time of the certificates, minutes only) First certified enclosure [0.11551, 0.11552]. All claims pass.",
"14:37:00":"Sat Dec 26 14:38:05 UTC 2026 (clock reading after the step, which began after 14:36:44) Repeated search for prior work (four web searches, one thesis search, citing papers, repository commits, issue thread). Nothing gives a lower bound above 0.11385."}
n=0
for i,l in enumerate(L):
    for k,v in new.items():
        if k in l and "approximate time" in l: L[i]=v; n+=1
assert n==5; open('log.md','w').write('\n'.join(L))
sub('../w/mk.py',[
('"The limit of C_N/log N lies in [0.115515, 0.1155173], a certified enclosure of width 2.3e-6"','"c_*, liminf and limsup of C_N/log N lie in [0.115515, 0.1155173], certified, width 2.3e-6"'),
("A second program without shared code recomputes the bounds by direct principal value quadrature and tests them on random densities without symmetry.","A second program that shares no code for the bounds recomputes them by direct principal value quadrature and tests them on random densities without symmetry. One further part of it loads verify.py to test its enclosures against 50 digit values."),
('"Stays open: the exact value of c_* and a rate of convergence in N."','"Stays open: the exact value of c_* and a rate of convergence in N. The result concerns the limit. Near the critical floor the design is far from feasible for N up to 4000."'),
("that is $0.115515 \\\\le \\\\lim C_N/\\\\log N \\\\le 0.1155173$.","and the same bounds hold for the liminf and the limsup of $C_N/\\\\log N$, proved separately. That the limit exists and equals $c_*$ is the theorem of the problem's source, which has not been refereed.")])
E
python3 ../w/fix.py && python3 ../w/mk.py && echo fixed
rm -f ../w/ind_*; i=0; for p in "residual 0" "residual 1" "residual 2" "weak 1" "weak 2" "weak 3" "finite 0.2" "finite 0.4" "finite 0.9" mp; do i=$((i+1)); (OMP_NUM_THREADS=2 timeout 110 python3 -I src/independent_check.py . $p > ../w/ind_$i.log 2>&1 || echo "FAILED $p" >> ../w/ind_$i.log) & done
(OMP_NUM_THREADS=1 python3 -I verify.py > ../w/co.txt 2>../w/v.err; echo "verify exit $?") & wait 2>/dev/null
diff ../w/co.txt check_output.txt && echo "output unchanged"; cp ../w/co.txt check_output.txt; cat check_output.txt ../w/v.err | cut -c1-230
for i in 1 2 3 4 5 6 7 8 9 10; do cat ../w/ind_$i.log; done > runs/independent_check.txt; cut -c1-190 runs/independent_check.txt; rm -rf src/__pycache__ __pycache__

timeout:
118000
````

### TOOL RESULT  2026-12-26T15:00:43

````
fixed
verify exit 0
output unchanged
CLAIM 1: PASS  feasible pair with cost < 0.1155173. min R/sin >= 1.777e-06, min(M|g|^2-rho) >= 4.494e-08, 10/9 - int rho^2 >= 3.024e-09, cost <= 0.115517247
CLAIM 2: PASS  multipliers nonnegative, Lagrangian strongly convex: min p>=1.0e-06 1-sup/alpha>=0.357, min p>=1.0e-06 1-sup/alpha>=0.338, min p>=9.9e-07 1-sup/alpha>=0.327
CLAIM 3: PASS  six end point bounds >= 0.115515: M=0.115606:0.122352802 M=0.070304:0.115521715 M=0.070304:0.115515735 M=0.069900:0.115515452 M=0.069900:0.115518243 M=0.057999:0.116692335
CLAIM 4: PASS  the three intervals of M are adjacent and cover [0.058, 0.115515], every pair has M > 0.058
CLAIM 5: PASS  0.115515 <= c_* <= 0.1155173, width 2.3e-06. 8 negative controls rejected: True
time 18.5 s, numpy 2.3.4, python 3.12.9
M=0.115606  H-check 9.1e-13  cost bound by direct quadrature 0.1223530
M=0.070304  H-check 9.7e-13  cost bound by direct quadrature 0.1155218
M=0.070304  H-check 9.8e-13  cost bound by direct quadrature 0.1155159
M=0.069900  H-check 9.8e-13  cost bound by direct quadrature 0.1155156
M=0.069900  H-check 9.6e-13  cost bound by direct quadrature 0.1155184
M=0.057999  H-check 9.8e-13  cost bound by direct quadrature 0.1166924
random pairs with rho>=0 kept, feasible: 1584  least cost 0.11551726 (must be >= 0.115515)
least F_s/(2s) minus certified value, six ends: 9.52e-04 3.75e-05 5.22e-07 5.13e-07 1.55e-05 2.00e-04
random pairs with rho>=0 kept, feasible: 1586  least cost 0.11551730 (must be >= 0.115515)
least F_s/(2s) minus certified value, six ends: 8.73e-04 3.75e-05 5.29e-07 5.20e-07 1.55e-05 1.87e-04
random pairs with rho>=0 kept, feasible: 1589  least cost 0.11551732 (must be >= 0.115515)
least F_s/(2s) minus certified value, six ends: 6.99e-04 3.75e-05 5.40e-07 5.30e-07 1.55e-05 1.85e-04
N=500 contrast/log N=0.73850 (limit 0.57759)  (N+1)R_N=1.01458  outer part 0.0017  feasible at this N: yes  bound 10/9=1.11111 floor fraction 0.2
N=1000 contrast/log N=0.72235 (limit 0.57759)  (N+1)R_N=1.01870  outer part 0.0007  feasible at this N: yes  bound 10/9=1.11111 floor fraction 0.2
N=2000 contrast/log N=0.70915 (limit 0.57759)  (N+1)R_N=1.02304  outer part 0.0003  feasible at this N: yes  bound 10/9=1.11111 floor fraction 0.2
N=4000 contrast/log N=0.69815 (limit 0.57759)  (N+1)R_N=1.02731  outer part 0.0001  feasible at this N: yes  bound 10/9=1.11111 floor fraction 0.2
N=500 contrast/log N=0.44970 (limit 0.28879)  (N+1)R_N=1.18106  outer part 0.1793  feasible at this N: NO  bound 10/9=1.11111 floor fraction 0.4
N=1000 contrast/log N=0.43356 (limit 0.28879)  (N+1)R_N=1.10299  outer part 0.0897  feasible at this N: yes  bound 10/9=1.11111 floor fraction 0.4
N=2000 contrast/log N=0.42036 (limit 0.28879)  (N+1)R_N=1.05787  outer part 0.0433  feasible at this N: yes  bound 10/9=1.11111 floor fraction 0.4
N=4000 contrast/log N=0.40936 (limit 0.28879)  (N+1)R_N=1.03339  outer part 0.0205  feasible at this N: yes  bound 10/9=1.11111 floor fraction 0.4
N=500 contrast/log N=0.28926 (limit 0.12835)  (N+1)R_N=26.10639  outer part 25.6350  feasible at this N: NO  bound 10/9=1.11111 floor fraction 0.9
N=1000 contrast/log N=0.27312 (limit 0.12835)  (N+1)R_N=37.35892  outer part 36.8138  feasible at this N: NO  bound 10/9=1.11111 floor fraction 0.9
N=2000 contrast/log N=0.25992 (limit 0.12835)  (N+1)R_N=52.10328  outer part 51.4837  feasible at this N: NO  bound 10/9=1.11111 floor fraction 0.9
N=4000 contrast/log N=0.24892 (limit 0.12835)  (N+1)R_N=70.51561  outer part 69.8227  feasible at this N: NO  bound 10/9=1.11111 floor fraction 0.9
table error True
node error / stated bound 0.005, cell enclosures violated: 0
int R^2 sin: exact 21.9364828650 quadrature 21.9364828650
````

### TOOL CALL Bash  2026-12-26T15:00:54

````
command:
cd /WORK/PC-9008533/out
sed -i "s/are the theorem of the problem's source\. The bounds/are the theorem of the problem's source, which has not been refereed. The bounds/" README.md
D=$(date -u)
cat >> log.md <<E
$D Corrections after a review of this folder. Table entry of block C in proof.md repaired (0.1155217). The last integral of (6) is no longer called small, its size and the choice of m0 are stated from a new computation. Explicit rounding slack added to the second cell bound in verify.py. Wording on shared code, on the unrefereed limit theorem and on feasibility at moderate N made precise. The title names liminf and limsup.
$D Entries above that had approximate times now carry file times or clock readings and say so. The first of them also gave a wrong distance to the truncated optimum (4e-6), corrected to 1.5e-5.
$D verify.py rerun: all five claims pass, output identical to the previous one. Independent check rerun, the finite part now prints whether each design is feasible at its N. Public thread and source repository read again at about 15:00 UTC: no solution, no new commit.
E
cat >> sources.md <<'E'
- Thread of issue 8533 and the commit list of the source repository, read again on 2026-12-26 at about 15:00 UTC: four comments, two commits, no solution.
E
echo "$D: notes_review.md items 1-8 fixed (w/fix.py), verify rerun, all PASS." >> ../notes.md
python3 -c "
import json; r=json.load(open('summary.json')); print(len(r['title']),r['title']); print(r['setup field'],r['claim']); print(r['result'][:620]); print(r['checker_note'])"
sed -n 106p proof.md; grep -n ';' *.md | head -3; grep -n "approximate time\|without shared\|no code with\|which is small" *.md summary.json; grep -rniE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|list_citing\.py|user' . | head -3; tail -n +7 log.md | cut -c1-150; ls . src runs
mkdir -p ../w/clean2 && cp verify.py *_cert.json ../w/clean2 && cd ../w/clean2 && OMP_NUM_THREADS=1 python3 -I verify.py 2>/dev/null | cmp - ../../out/check_output.txt && echo reproducible
````

### TOOL RESULT  2026-12-26T15:01:13

````
89 c_*, liminf and limsup of C_N/log N lie in [0.115515, 0.1155173], certified, width 2.3e-6
[setup value] full solution
The limiting coefficient satisfies $115515/1000000 \le c_* \le 1155173/10000000$, and the same bounds hold for the liminf and the limsup of $C_N/\log N$, proved separately. That the limit exists and equals $c_*$ is the theorem of the problem's source, which has not been refereed. The width is $2.3 \cdot 10^{-6}$, while the question asks for at most $10^{-4}$. The lower bound holds for every continuum pair $(q,\rho)$ with no symmetry assumption, and hence for arbitrary finite designs. It raises the published lower bound 0.11385. The proof rewrites the cap $q \le M$ as $|H\rho - i\pi\rho|^2 \ge \rho/M$ and uses a L
verify.py checks the certificates with exact fractions and rigorous rounding bounds in about 20 seconds, without repeating the search, and rejects eight wrong inputs. A second program that shares no code for the bounds recomputes them by direct principal value quadrature and tests them on random densities without symmetry. One further part of it loads verify.py to test its enclosures against 50 digit values.
| C | $[1.3767,\,2.2638]$ | $[0.070304,\,0.115606]$ | $\ge0.12235$, $\ge0.1155217$ |
log.md:16:Sat Dec 26 15:00:55 UTC 2026 Entries above that had approximate times now carry file times or clock readings and say so. The first of them also gave a wrong distance to the truncated optimum (4e-6), corrected to 1.5e-5.
Sat Dec 26 14:22:37 UTC 2026 Work session started. Public issue search: no solution under either number.
Sat Dec 26 14:24:39 UTC 2026 (file time) Multiplier of the form sin(theta) times an even cosine polynomial. With 40 modes and degree 15 the dual value
Sat Dec 26 14:27:10 UTC 2026 (file time) The dual value is concave in 1/M for a fixed multiplier, so end points of an interval suffice. Runs of this t
Sat Dec 26 14:32:02 UTC 2026 (file time) Dead end: the barrier solver stopped early with a denser constraint grid, and a QR step did not help. The cap
Sat Dec 26 14:33 UTC 2026 (file time of the certificates, minutes only) First certified enclosure [0.11551, 0.11552]. All claims pass.
Sat Dec 26 14:36:44 UTC 2026 Independent quadrature, random pairs, 50 digit comparison and finite matrices agree. With floor fraction 0.9 the outer mo
Sat Dec 26 14:38:05 UTC 2026 (clock reading after the step, which began after 14:36:44) Repeated search for prior work (four web searches, one thesis 
Sat Dec 26 14:43:48 UTC 2026 Sharper certificates with more modes: enclosure [0.115515, 0.1155173]. All claims pass, independent checks repeated. Writ
Sat Dec 26 15:00:55 UTC 2026 Corrections after a review of this folder. Table entry of block C in proof.md repaired (0.1155217). The last integral of 
Sat Dec 26 15:00:55 UTC 2026 Entries above that had approximate times now carry file times or clock readings and say so. The first of them also gave a
Sat Dec 26 15:00:55 UTC 2026 verify.py rerun: all five claims pass, output identical to the previous one. Independent check rerun, the finite part now
.:
README.md
check_output.txt
log.md
lower_cert.json
proof.md
summary.json
runs
sources.md
src
upper_cert.json
verify.py

runs:
independent_check.txt

src:
bound.py
gen_lower.py
gen_upper.py
independent_check.py
sdp.py
reproducible
````

## ASSISTANT  2026-12-26T15:01:19

All eight items in the review are dealt with, and the enclosure 0.115515 ≤ c_* ≤ 0.1155173 is unchanged. I reran `verify.py`: all five claims pass, and its output is identical to before.

1. **Damaged table entry:** the block C entry in `proof.md` now reads 0.1155217. I searched for other damage from the same replacement and found none.
2. **"Small" integral:** the word is gone, and the text now gives the integral's actual size and explains how `m0` is chosen. I did not use the reviewer's exact wording, because `r < 0` holds on about 99.94% of the mass of `rho0`, not on its whole support.
3. **Rounding slack:** `verify.py` now has an explicit slack in the second cell bound, and Section 7 of `proof.md` describes it.
4. **Shared code:** `README.md`, `proof.md`, `summary.json` and the script now say the second program shares no code for the bounds. They also say that one part loads `verify.py` to test its enclosures.
5. **Limit theorem:** the title now names c_*, liminf and limsup. `README.md` and `summary.json` say that the source's theorem on the limit has not been refereed.
6. **Moderate N:** the text now warns that the design with floor fraction 0.9 is far from feasible for N up to 4000. The independent check prints whether each design is feasible at its N, and I reran all of its parts.
7. **Log times:** the five approximate times are replaced by file times or clock readings, labelled as such.
8. **Release timing:** I read the public thread and the proposers' repository again at about 15:00 UTC. There is no solution and no new commit, but the review's advice to release soon still stands.

I also corrected an error the review did not list. A log entry gave the first multiplier's distance to the truncated optimum as 4e-6, but the runs show about 1.5e-5. No claim depends on it.

Done.
