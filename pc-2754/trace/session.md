# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-2754. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T17:46:16 to 2026-12-25T18:47:02.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T17:46:16

[Instruction text removed. It starts the work on PC-2754 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T17:46:19

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-2754 | head -40
````

### TOOL CALL Bash  2026-12-25T17:46:19

````
command:
cd /WORK; head -c 14000 notes_plan.md; echo; echo =====; head -c 14000 notes_statement.md
````

### TOOL RESULT  2026-12-25T17:46:20

````
Fri Dec 25 17:46:19 UTC 2026
.:
total 116
drwxrwxr-x   6 user user  4096 Dec 25 17:46 .
drwxrwxr-x 551 user user 24576 Dec 25 17:44 ..
-rw-rw-r--   1 user user  6175 Dec 25 07:54 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 25 17:45 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
drwxrwxr-x   2 user user  4096 Dec 25 07:54 out
-rw-rw-r--   1 user user  6997 Dec 25 07:54 notes_plan.md
-rw-rw-r--   1 user user  8360 Dec 25 17:46 notes_literature.md
-rw-rw-r--   1 user user  2889 Dec 25 07:51 probe.py
-rw-rw-r--   1 user user  2701 Dec 25 07:52 probe2.py
-rw-rw-r--   1 user user  1954 Dec 25 07:53 probe3.py
drwxrwxr-x   2 user user  4096 Dec 25 17:45 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 6 user user 4096 Dec 25 17:46 ..
-rw-rw-r-- 1 user user    2 Dec 25 12:57 accepted_results.json
-rw-rw-r-- 1 user user 2318 Dec 25 12:57 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 12:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 12:57 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 07:54 .
drwxrwxr-x 6 user user 4096 Dec 25 17:46 ..
-rw-rw-r-- 1 user user 1134 Dec 25 17:46 log.md
-rw-rw-r-- 1 user user 1801 Dec 25 17:46 sources.md
   97  1272  6997 notes_plan.md
   81  1080  6175 notes_statement.md
  108  1385  8360 notes_literature.md
  286  3737 21532 total
0 issue(s) name PC-2754
````

### TOOL RESULT  2026-12-25T17:46:20

````
[setup line removed]

# Main target

Notation: g_J = 2J+1, G = (1+Jmax)^2 = rho_tot/rho0, t_H = 2 pi hbar rho0. For an eigenvector psi of H with energy near E,
p = |P_0 psi|^2 is its weight in the J=0 block. p* is the size-biased version of p (density proportional to p times the density of p).

**Theorem to prove (block size to infinity, E at the spectrum center, fixed Omega).**
1. Exact law: tau = t_H u(theta) / (p* chi2_3) in distribution, with three independent factors. Here theta is uniform, chi2_3 is
   chi-square with 3 degrees of freedom, and u = kappa/(cos^2 theta + kappa^2 sin^2 theta) with kappa = 1/4 for the stated variance
   of w. Equivalently P_Omega(tau) = E[ p* P_0(p* tau) ], a scale mixture of the uncoupled density.
2. Answer: P_Omega = P_0(tau/n)/n holds for some n if and only if p* is constant. For 0 < Omega < infinity it is not constant, so the
   rescaled form is false at every finite nonzero coupling. It is recovered at Omega = 0 (n=1) and as Omega goes to infinity (n=G).
3. Mean: <tau> = G t_H for every Omega > 0, so the only candidate is n = G. The bulk needs a smaller n.
4. Tail: P_Omega ~ E[(p*)^(-3/2)] C tau^(-5/2), where P_0 ~ C tau^(-5/2). The exponent is unchanged. By Jensen the
   coefficient is strictly larger than G^(3/2) C, which is the coefficient of the rescaled form with the correct mean.
5. Block size: leading finite-size effect is a shift of the local density by a factor f. It changes t_H to f t_H and kappa to f kappa.

# What counts as settled

A proof of items 1 to 4 for all Jmax, tables of the departure (distance to the best rescaled P_0, tail ratio) as a function of Omega,
and a block-size study. This covers every part of the statement: yes or no, departures, tail, block size.

# Routes

**Route A (preferred): level crossings of a rank-one shifted Hamiltonian.**
1. K(E) = x exactly when E is an eigenvalue of H_x = H - w w^T/(2x). There tau = 4 hbar x^2 / ((1+x^2) (w.psi_x)^2). Routine (derived).
2. Change of variables from E to arg S turns the law of tau into a level average with weight 1/tau. Routine.
3. Lemma: near E and for large blocks, the weight p of psi_x has the same law as for H, and (w.psi_x)^2 = p g^2 / (2 pi rho0 (1+kappa^2/x^2))
   with g standard normal and independent of p. For x = infinity this is immediate, since w is Gaussian and independent of H.
   For finite x a written proof is needed. This is the hardest step. Expected to be routine to known (local statistics
   under a finite-rank perturbation, or route B). I have not proved it.
4. Combine to get item 1. Items 3 and 4 follow by moments and Jensen. Routine.
5. p is not constant: with positive probability a J=0 level sits at E and all other levels are far away, which gives p near 1, while
   the mean of p is 1/G. Needs a lower bound that is uniform in block size. Routine, from gap probabilities and a second-order bound.

**Route B: phase rotation symmetry.** At perfect coupling the S-matrix process of the J=0 block is invariant under a phase rotation of the
channel w. The other blocks attach to other channels, so the symmetry survives the coupling. Then the phase is independent of tau, only
x = infinity is needed in step 3, and kappa = 1/4 enters through the map K = kappa K'. The Lorentzian ensemble makes this exact at
finite size. The transfer to GOE is a universality statement, expected to be known. Not checked in detail.

**Route C: known one-channel relation.** Eq. (11) of cond-mat/0411576 gives P(t) = t^(-3) P_y(1/t) for perfect coupling, with y the scaled
eigenfunction intensity. It is stated for systems described by a nonlinear sigma model. It needs an extension to kappa = 1/4.

# Probe

- `probe.py`: Jmax = 1 and 2, seven values of Omega. At small and moderate Omega the simulation follows the mixture law and not the best
  rescaled P_0. At Omega = 4 the uncorrected law misses by 0.33, 0.19, 0.10 (KS distance) at N0 = 20, 40, 80, so the error falls like 1/N0.
- 
[... 9174 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:46:22

````
command:
cd /WORK; cat notes_literature.md | cut -c1-900; echo ====; cat input/problem.json; echo; cat out/log.md; cat out/sources.md; ls runs dl
````

### TOOL RESULT  2026-12-25T17:46:22

````
[setup line removed]
Closest earlier result: Ossipov and Fyodorov, arXiv:cond-mat/0411576, Eqs. (11), (61) and (62): one-channel delay law from the eigenfunction intensity law at any coupling T. With y = G p g^2 it gives the planned exact law (item 1) and tail (item 4) as a short corollary.

# Summary

- The core of the plan (item 1) is public at the level of a physics derivation. The plan stops at Eq. (11) and says that relation
  "needs an extension to kappa = 1/4". That extension is Eq. (61) of the same paper (Section IV, cache lines 888-922).
- No opened source applies it to block-coupled matrices, and none answers the rescaling question of the problem.
- Worth the work: the answer "no" with a proof, the size of the departures and the block-size effect. The exact law must not lead as a new result.
- Public issue search: 0 issues name PC-2754. `problem.json` names no proposal or community issue, so there is no review thread to read.

# Target 1. Exact law of tau

**Abstract statement.** For a one-channel S-matrix built from a random symmetric H and an independent Gaussian vector w, the phase
derivative is a product of independent factors: a Poisson-kernel phase factor and the inverse of the size-biased intensity (w.psi)^2.

**Found.**
- cond-mat/0411576, Eq. (11), lines 304-311: P_w(t) = t^(-3) P_y(1/t) at perfect coupling.
- Same paper, Eq. (61), lines 888-907: the same relation at any T <= 1, averaged over the scattering phase, with g = 2/T - 1.
- Same paper, lines 866-887 and 918-922: stated assumptions. They are a smooth density of states, a uniform phase independent of the modulus
  at perfect coupling, and the validity range of the nonlinear sigma model. This is not a rigorous theorem.
- cond-mat/0011141, Eqs. (9), (12), (13), lines 205-315: the reduction from nonideal to ideal coupling for time delays. It uses that the phase
  and its derivative are uncorrelated in the circular ensemble. It is also stated for partly broken time reversal. This is the idea of Route B.
- 2606.10957 (2026 review), lines 612-642: independent uniform phase at perfect coupling, given for the RMT symmetry classes. No block model in the part read.

**The corollary.** w is Gaussian in the J=0 block, so the scaled intensity is y = G p g^2 with g standard normal and independent of p.
Put this in Eq. (61) with T = 4 kappa/(1+kappa)^2 = 16/25. The phase factor 1/(2 pi rho(theta)) = g_gamma - sqrt(g_gamma^2-1) cos(theta)
has, under the phase density, the law of u in the plan.
I checked this numerically with a toy two-point law of p (`runs/check_eq61.py`). Eq. (61) and the planned law agree to relative error below 1e-14
at six values of tau from 0.05 to 500 t_H. This checks the algebra only. It does not test the assumptions for the block model.

**Still new.** The explicit use for coupled angular-momentum blocks, and a rigorous proof if one is found (the finite-x lemma). I found no
rigorous proof for this block model. **Verdict: KNOWN as a formula, up to the step y = G p g^2.**

# Target 2. The rescaled form fails at every finite nonzero coupling

**Abstract statement.** A scale mixture of a fixed density is a rescaled copy of it only if the mixing variable is constant. The weight of a
bulk eigenvector in one block of a weakly coupled block GOE matrix is not constant.

**Found.**
- 2203.13598, Supplement V.2.2, line 1387: the source leaves the shape open and assumes it. Lines 1371-1374 note that the mean delay jumps
  at any coupling. Lines 1385-1386 report the collapse at Omega = 4.
- nucl-th/9911072, abstract and Section V (lines 857-998): two coupled GOE blocks. Transition probabilities deviate from Porter-Thomas at partial
  mixing. The authors call the analysis qualitative. Eigenvector components are fitted by an ansatz, Eqs. (52) to (58).
- nlin/0606037, Eqs. (2) to (6), lines 136-254: the partial width law for two coupled GOE blocks, again by an interpolating ansatz fitted to
  Monte Carlo. Its Eq. (5) is a mixture at zero coupling, averaged over levels and 
[... 9764 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:46:23

````
command:
cd /WORK; cat probe2.py; cat probe3.py; nproc; uptime; for p in /usr/bin/python3 python3 /TOOLS/python3; do $p -I -c "import sys,numpy,scipy,sympy,mpmath;print(sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; done
````

### TOOL RESULT  2026-12-25T17:46:24

````
Exit code 1
# usage: probe2.py Jmax N0 Omega reps_per_worker workers
import os,sys
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from multiprocessing import Pool
def goe(rng,n):
    a=rng.standard_normal((n,n)); return (a+a.T)/np.sqrt(8*n)
def job(a):
    N0,Jm,Om,seed,reps,nw=a
    rng=np.random.default_rng([seed,N0,Jm,int(1000*Om),7])
    d=[(2*J+1)*N0 for J in range(Jm+1)];o=np.cumsum([0]+d);N=o[-1]
    r0=2*N0/np.pi;tH=2*np.pi*r0;al=Om/(4*r0*np.sqrt(4/3));T=[];P=[];cnt=0
    for i in range(reps):
        H=np.zeros((N,N))
        for J in range(Jm+1):
            H[o[J]:o[J+1],o[J]:o[J+1]]=goe(rng,d[J])
            if J<Jm:
                C=al*np.sqrt(1/(2*J+1)+1/(2*J+3))*rng.standard_normal((d[J],d[J+1]))
                H[o[J]:o[J+1],o[J+1]:o[J+2]]=C;H[o[J+1]:o[J+2],o[J]:o[J+1]]=C.T
        e,v=np.linalg.eigh(H);v0=v[:N0]
        c2=(rng.standard_normal((nw,N0))/np.sqrt(2*np.pi*r0)@v0)**2
        for E in(-.06,-.03,0.,.03,.06):
            K=-.5*(c2/(E-e)).sum(1);T.append((c2/(E-e)**2).sum(1)/(1+K*K)/tH)
        m=np.abs(e)<.08;cnt+=m.sum();P.append((v0[:,m]**2).sum(0))
    return np.array(T).reshape(reps,-1),np.concatenate(P),cnt/reps/.16
if __name__=="__main__":
    Jm,N0,Om,R,W=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
    with Pool(W) as p:r=p.map(job,[(N0,Jm,Om,s,R,10) for s in range(W)],chunksize=1)
    t=np.concatenate([a[0] for a in r]);p=np.concatenate([a[1] for a in r]);rt=np.mean([a[2] for a in r])
    rng=np.random.default_rng(3);M=3000000;r0=2*N0/np.pi
    f=rt*p.mean()/r0                         # local rho0 over nominal rho0
    g=np.logspace(-2,4,241);lg=np.log(g);F=lambda x:np.searchsorted(np.sort(x),g)/len(x)
    def u(k):
        a=np.pi*rng.random(M);return k/(np.cos(a)**2+k*k*np.sin(a)**2)
    F0=F(u(.25)/rng.chisquare(3,M));ps=rng.choice(p,M,p=p/p.sum())
    Fm=F(u(.25)/(ps*rng.chisquare(3,M)));Fc=F(f*u(.25*f)/(ps*rng.chisquare(3,M)));Ft=F(t.ravel())
    B=np.array([np.abs(F(t[k::20].ravel())-Ft).max() for k in range(20)]);se=B.mean()/np.sqrt(20)
    ns=np.exp(np.linspace(-.2,2*np.log(Jm+1)+.4,300))
    ks=[np.abs(np.interp(lg-np.log(n),lg,F0)-Ft).max() for n in ns];i=int(np.argmin(ks))
    # tail check: P(tau>T)*T^1.5 sim vs law at T=30*mean
    T0=20*(Jm+1)**2;tl=np.mean(t>T0);tc=np.mean(f*u(.25*f)/(ps*rng.chisquare(3,M))>T0);tr=np.mean(ns[i]*u(.25)/rng.chisquare(3,M)>T0)
    print(f"Jm{Jm} N0={N0} Om={Om} H={R*W} f={f:.3f} cv2(p)={p.var()/p.mean()**2:.3f} KSnaive={np.abs(Ft-Fm).max():.4f} KSlocal={np.abs(Ft-Fc).max():.4f} noise~{se:.4f} KSbestresc={ks[i]:.4f} n={ns[i]:.2f} | P(tau>{T0}tH) sim={tl:.2e} law={tc:.2e} resc={tr:.2e}")
# Lemma test. H_x = H - w w^T/(2x). Claim: at K=x, p=|P0 psi|^2 has the law it has for H, and
# (w.psi)^2 * 2 pi rho0 * (1+1/(16x^2))/p is chi^2_1 independent of p. Also cv2(p) versus Omega.
import os,sys
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from multiprocessing import Pool
from scipy.stats import kstest,ks_2samp,spearmanr
def goe(r,n):
    a=r.standard_normal((n,n));return (a+a.T)/np.sqrt(8*n)
def job(a):
    N0,Om,x,seed,reps=a;r=np.random.default_rng([seed,N0,int(100*Om),int(100*abs(x)) if np.isfinite(x) else 9999]);n1=3*N0
    r0=2*N0/np.pi;al=Om/(4*r0*np.sqrt(4/3));P=[];G=[]
    for _ in range(reps):
        H=np.zeros((4*N0,4*N0));H[:N0,:N0]=goe(r,N0);H[N0:,N0:]=goe(r,n1)
        C=al*np.sqrt(4/3)*r.standard_normal((N0,n1));H[:N0,N0:]=C;H[N0:,:N0]=C.T
        w=r.standard_normal(N0)/np.sqrt(2*np.pi*r0)
        if np.isfinite(x):H[:N0,:N0]-=np.outer(w,w)/(2*x)
        e,v=np.linalg.eigh(H);m=np.abs(e)<.05;v0=v[:N0,m];p=(v0**2).sum(0)
        P.append(p);G.append((w@v0)**2*2*np.pi*r0*(1+(1/(16*x*x) if np.isfinite(x) else 0))/p)
    return np.concatenate(P),np.concatenate(G)
if __name__=="__main__":
    with Pool(24) as pool:
        ref={}
        for N0,Om,x,R in [(80,1,np.inf,25),(80,1,.25,25)
[... 1010 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:00:07

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 1609.09011 | cut -c1-300 | head -60; echo; python3 -I $T solv-int/9907008 | cut -c1-300 | head -30; python3 -I $T 1609.09011 --grep "fixed energy" | cut -c1-300 | head -30
````

### TOOL CALL WebSearch  2026-12-25T18:00:08

````
query:
fixed energy universality Dyson Brownian motion Landon Sosoe Yau deterministic initial data local correlation functions GOE theorem

mode:
standard
````

### TOOL RESULT  2026-12-25T18:00:10

````
cache file: /PAPERS/1609.09011.txt (9035 lines)
# Fixed energy universality for Dyson Brownian motion

arXiv:1609.09011 (fetched 2026-12-25)

## Abstract

We consider Dyson Brownian motion for classical values of $\beta$ with deterministic initial data $V$. We prove that the local eigenvalue statistics coincide with the GOE/GUE in the fixed energy sense after time $t \gtrsim 1/N$ if the density of states of $V$ is bounded above and below down to scale

Full text source: arxiv html

section headings:
   11: # Deformed GOE
   43: ## 1 Introduction
  121: ### 1.1 Applications
  127: #### 1.1.1 Fixed energy universality for general random matrix ensembles
  131: #### 1.1.2 Eigenvalue interval probabilities
  135: #### 1.1.3 Invertibility of symmetric random matrices
  169: ### 1.2 Overview
  175: ## 2 Model
  185: ###### Definition 2.1 .
  203: ### 2.1 Free convolution
  225: ### 2.2 Fixed energy universality
  236: ###### Theorem 2.2 .
  256: #### 2.2.1 Applications to other ensembles
  278: ### 2.3 Further results
  280: #### 2.3.1 Multitime correlation functions
  303: ###### Theorem 2.3 .
  318: #### 2.3.2 Jimbo-Miwa-Mori-Sato formula
  336: #### 2.3.3 Invertibility of symmetric random matrices
  346: #### 2.3.4 Fixed energy universality for $\beta$-ensembles
  366: ###### Theorem 2.4 .
  386: #### 2.3.5 Mesoscopic statistics for DBM
  390: ###### Theorem 2.5 .
  411: ### 2.4 Local law and rigidity
  436: ###### Theorem 2.6 .
  450: #### 2.4.1 Classical eigenvalue locations
  472: #### 2.4.2 Rigidity estimates
  476: ###### Theorem 2.7 .
  496: ### 2.5 Proof strategy
  677: ### 2.6 Notation
  681: ###### Definition 2.8 .
  695: ## 3 Homogenization
  747: ###### Theorem 3.1 .
  772: ###### Proposition 3.2 .
  786: ### 3.1 Re-indexing
  797: ### 3.2 Interpolation
  837: ###### Lemma 3.3 .
  878: ###### Lemma 3.4 .
  932: ###### Lemma 3.5 .
  948: #### 3.2.1 Reformulation of homogenization
 1001: ###### Lemma 3.6 .
 1007: ###### Theorem 3.7 .
 1024: ### 3.3 Short-range DBM
 1112: ###### Lemma 3.8 .
 1224: ### 3.4 Derivation of parabolic equation
 1278: ### 3.5 The kernel $\mathcal{U}^{B}$
 1357: ###### Lemma 3.9 .
 1377: ###### Lemma 3.10 .
 1401: ### 3.6 Homogenization of $\mathcal{U}^{B}$

cache file: /PAPERS/solv_int_9907008.txt (2816 lines)
# Inter-relationships between orthogonal, unitary and symplectic matrix ensembles

arXiv:solv-int/9907008 (fetched 2026-12-25)

## Abstract

We consider the following problem: When do alternate eigenvalues taken from a matrix ensemble themselves form a matrix ensemble? More precisely, we classify all weight functions for which alternate eigenvalues from the corresponding orthogonal ensemble form a symplectic ensemble, and similarly class

Full text source: arxiv html

section headings:
   11: # Inter-relationships between orthogonal, unitary and
   18: ###### Abstract
   41: ## 1 Introduction
  323: ## 2 Pseudo-ensembles
  347: ###### Theorem 2.1 .
  361: ###### Proof.
  433: ###### Theorem 2.2 .
  447: ###### Proof.
  677: ## 3 Linear fractional transformations
  694: ###### Lemma 3.1 .
  704: ###### Proof.
  717: ###### Theorem 3.2 .
  742: ###### Proof.
  767: ###### Remark .
  775: ## 4 The main results
  784: ###### Lemma 4.1 .
  800: ###### Proof.
  827: ###### Remark .
    1: # Fixed energy universality for Dyson Brownian motion
    7: We consider Dyson Brownian motion for classical values of $\beta$ with deterministic initial data $V$. We prove that the local eigenvalue statistics coincide with the GOE/GUE in the fixed energy sense after time $t \gtrsim 1/N$ if the density of states of $V$ is bounded above and below down t
   13: Fixed energy universality of Dyson Brownian motion
   41: Abstract: We consider Dyson Brownian motion for classical values of $\beta$ with deterministic initial data $V$. We prove that the local eigenvalue statistics coincide with the GOE/GUE in the fixed energy sense after time $t\gtrsim 1/N$ if the density of states of $
[... 6169 more characters cut ...]
````

### TOOL RESULT  2026-12-25T18:00:14

````
Web search results for query: "fixed energy universality Dyson Brownian motion Landon Sosoe Yau deterministic initial data local correlation functions GOE theorem"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1609.09011v3"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1609.09011v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1609.09011v2"},{"title":"Fixed energy universality for Dyson Brownian motion","url":"https://arxiv.org/pdf/1609.09011"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1609.09011v2"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/1609.09011"},{"title":"Convergence of local statistics of Dyson Brownian motion","url":"https://arxiv.org/pdf/1504.03605"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1407.5606"},{"title":"Fixed energy universality for generalized Wigner matrices","url":"https://arxiv.org/pdf/1407.5606"},{"title":"Edge statistics of Dyson Brownian motion","url":"https://arxiv.org/pdf/1712.03881"}]

The main paper is Landon, Sosoe, and Yau's "Fixed energy universality for Dyson Brownian motion" (arXiv:1609.09011, v3 dated January 2019). Its abstract describes the result: for classical β with deterministic initial data V, local eigenvalue statistics match GOE/GUE at fixed energy after time t ≳ 1/N, under a density-of-states condition on V. Our results imply that fixed energy universality holds for essentially any random matrix ensemble for which averaged energy universality was previously known.

Related context from the search:
- An earlier paper by Landon and Yau (arXiv:1504.03605) studies the rate of convergence of local statistics for short times with deterministic initial data. Its main result requires the density of states of V to be bounded above and below down to scales ℓ ≪ t in a window around E₀.
- A separate paper (arXiv:1407.5606, "Fixed energy universality for generalized Wigner matrices") covers the Wigner case. Its proof compares Dyson Brownian motion started from a generalized Wigner matrix with GOE-started processes, and it settles the real symmetric case of the fixed-energy Wigner–Dyson–Mehta conjecture.

I only ran one search, so I did not check the published journal versions or the exact theorem numbering. The abstracts and excerpts above are the basis for these points.


````

### TOOL CALL Bash  2026-12-25T18:00:19

````
command:
cd /WORK; T=/TOOLS/read_paper.py; date -u
python3 -I $T 1609.09011 --lines 175-256 | cut -c1-900; python3 -I $T 1609.09011 --lines 318-326 | cut -c1-900
grep -n -i "GOE" /PAPERS/solv_int_9907008.txt | cut -c1-200| head -20; grep -n "even(\|{\\\\rm even}\|Theorem 5\|Theorem 4" /PAPERS/solv_int_9907008.txt | cut -c1-250| head -30
````

### TOOL RESULT  2026-12-25T18:00:19

````
Fri Dec 25 18:00:19 UTC 2026
  175: ## 2 Model
  176: 
  177: Let $V$ be a deterministic diagonal matrix and let $W$ be a standard GOE matrix. We consider the following model
  178: 
  179: (2.1)
  180: 
  181: $H_{t}=V+\sqrt{t}W.$
  182: 
  183: We make the following assumptions on $V$.
  184: 
  185: ###### Definition 2.1 .
  186: 
  187: Let $G=G_{N}$ and $g=g_{N}$ be $N$-dependent parameters. For definiteness we assume that there is a $\delta>0$ s.t. $N^{-\delta}\geq g\geq N^{\delta}/N$ and $G\leq N^{-\delta}$. This $\delta$ will not be important in the method or the main results. We say that $V$ is $(g,G)$-regular if
  188: 
  189: (2.2)
  190: 
  191: $c\leq\mathrm{Im}\mbox{ }[m_{V}(E+\mathrm{i}\eta)]\leq C$
  192: 
  193: for $|E|\leq G$ and $g\leq\eta\leq 10$, and if there is a $C_{V}>0$ s.t.
  194: 
  195: (2.3)
  196: 
  197: $||V||\leq N^{C_{V}}.$
  198: 
  199: Remark. The assumption ( 2.3 ) is technical and can be removed with some minor work. We omit this from the current paper.
  200: 
  201: We will be considering times satisfying $gN^{\sigma}\leq t\leq N^{-\sigma}G^{2}$. We also introduce here the frequently used notation $z=E+\mathrm{i}\eta$ for $E,\eta\in\mathbb{R}$.
  202: 
  203: ### 2.1 Free convolution
  204: 
  205: In this section we introduce the free convolution. The semicircle law is given by
  206: 
  207: (2.4)
  208: 
  209: $\rho_{\mathrm{sc}}(E):=\frac{1}{2\pi}\boldsymbol{1}_{\{|E|\leq 2\}}\sqrt{4-E^{2}}.$
  210: 
  211: It describes the limiting eigenvalue density of the GOE. The eigenvalue density of $H_{t}$ does not follow the semicircle law and is given by a free convolution. We define the free convolution of $V$ with the semicircle law at time $t$ via its Stieltjes transform which we denote by $m_{\mathrm{fc},t}$. The function $m_{\mathrm{fc},t}$ is defined as the unique solution to
  212: 
  213: (2.5)
  214: 
  215: $m_{\mathrm{fc},t}(z)=\frac{1}{N}\sum_{i=1}^{N}\frac{1}{V_{i}-z-tm_{\mathrm{fc},t}(z)},\qquad\mathrm{Im}\mbox{ }[m_{\mathrm{fc},t}(z)],\quad\eta\geq 0.$
  216: 
  217: The free convolution law is defined by
  218: 
  219: (2.6)
  220: 
  221: $\rho_{\mathrm{fc},t}(E):=\lim_{\eta\downarrow 0}\frac{1}{\pi}\mathrm{Im}\mbox{ }[m_{\mathrm{fc},t}(E+\mathrm{i}\eta)].$
  222: 
  223: The free convolution is well-studied. For example, it is known that a unique solution to ( 2.5 ) exists and that $\rho_{\mathrm{fc},t}$ is analytic on the interior of its support. We refer to [ 11 ] for further details. We will also denote the free convolution law at time $t$ by $\rho_{\mathrm{fc},t}(E):=\rho_{V}\boxplus\rho_{\mathrm{sc},t}$.
  224: 
  225: ### 2.2 Fixed energy universality
  226: 
  227: Let $p_{H_{t}}^{(N)}$ denote the symmetrized eigenvalue density of $H_{t}$. The $k$-point correlation functions are defined by
  228: 
  229: (2.7)
  230: 
  231: $p_{H_{t}}^{(k)}(\lambda_{1},\cdots,\lambda_{k}):=\int p_{H_{t}}^{(N)}(\lambda_{1},\cdots,\lambda_{N})\mathrm{d}\lambda_{k+1}\cdots\mathrm{d}\lambda_{N}.$
  232: 
  233: The corresponding objects for the GOE are denoted $p^{(N)}_{GOE}$ and $p^{(k)}_{GOE}$.
  234: The following is our main result which states that the $k$-point correlation functions of $H_{t}$ converges to those of the GOE in the fixed energy sense.
  235: 
  236: ###### Theorem 2.2 .
  237: 
  238: Let $V$ be a deterministic $(g,G)$-regular diagonal matrix. Let $\sigma>0$ and let
  239: 
  240: (2.8)
  241: 
  242: $gN^{\sigma}\leq t\leq N^{-\sigma}G^{2}.$
  243: 
  244: Let $0<q<1$ and let $|E|\leq qG$. There is a constant $\kappa>0$ so that the following holds. For every $k$ and smooth test function $O\in C^{\infty}_{c}(\mathbb{R}^{k})$ there is a constant $C>0$ such that
  245: 
  246: $\displaystyle\bigg|$
  247: $\displaystyle\frac{1}{(\rho_{\mathrm{fc},t}(E))^{k}}\int O(\alpha_{1},...,\alpha_{k})p_{H_{t}}^{(k)}\left(E+\frac{\alpha_{1}}{N\rho_{\mathrm{fc},t}(E)},\cdots E+\frac{\alpha_{k}}{N\rho_{\mathrm{fc},t}(E)}\right)\mathrm{d}\alpha_{1}\cdots\mathrm{d}\alpha_{k}$
  24
[... 3334 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:04:45

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > notes.md <<'E'
# notes (working memory)
Start 2026-12-25 17:46 UTC. Stop exploring 21:00, finish by 21:46.
Scaled units: energies times rho0. d_j=2j+1, N_j=d_j n, GOE offdiag var alpha_j=n/(pi^2 d_j) (diag twice), s_0=Omega/4,
s_j^2=s_0^2 (1/d_j+1/d_{j+1})/(4/3). omega=sqrt(rho0) w var 2kappa/pi, kappa=1/4. K=.5 om^T (H-e)^-1 om. tau/tH=K'/(pi(1+K^2)).
PROOF PLAN (all found, to write up):
 F1 counts: GOE_n u GOE_{n+1} even = GUE_n (Forrester-Rains Thm 5.2), GUE counts sum of indep Bernoulli, K_N(x,x)<=sqrt(2N).
 F2 far sums S_M=sum_{|l|>M}1/l is O(M^-1/2) in L^r. rank one spike changes counts by <=1.
 F3 GOE and spiked GOE have Sine_1 limit at 0: Landon-Sosoe-Yau 1609.09011 Thm 2.2.
 L1 a priori moments X_j=Tr P_j G by flow D+sqrt t V: y'<=C(1+y)^2/eta, random eta_* = first dyadic eta>=c(1+|X^0(i eta)|).
 L2 row bound E|G_ii-1/l_i|<=C(1+eta*)^4/l_i^2 (Schur). L3 cutoff: switch off V_near,far costs M^-c uniformly in n => limit exists,
   depends only on Sine_1 limit => same for H_x=H-om om^T/2x.
 L4 omega given A_x: near comps iid Gaussian, variance factor 1/(1+kappa^2/x^2) (exact density), signs free.
 L5 weight law: Kac-Rice; density of p <= C poly * prod(1+2tau_j^2/alpha_j)^(-(N_j-1)/4); det is polynomial of bounded degree in
   sqrt(p_{j+1}/p_j), hypercontractivity+Cauchy-Schwarz. => all negative moments, bounded density (so p not constant),
   exponent Q=(pi^2/2) sum s_j^2(d_j^2 r_j + d_{j+1}^2/r_j), r_j=p_{j+1}/p_j, min at r=d_{j+1}/d_j => p0->1/G as Omega->inf.
 L6 limit levels simple: a double level is hit by every x, gives level with zero omega mass at x, contradiction with L5 + law equality.
 Thm: crossing identity in the limit => tau/tH = u/(p* chi2_3). E[1/p*]=G. Not rescaled (char. functions). tail coefficient E p*^-3/2.
 Omega->0: p*->1, tail ratio -> inf (Holder). Heuristic Jmax=1: ratio ~ (24/pi^2)sqrt(8/pi)/Omega=3.88/Omega. rel var p ~ 3/(pi^2 Omega^2) large Omega.
E
cat > out/src/law.py <<'E'
# Limit law tools. tau in units of t_H = 2 pi hbar rho0. Law: tau = u(theta)/(pstar*chi2_3).
import numpy as np
from scipy.stats import chi2
KAP=0.25
_th=(np.arange(200)+.5)*np.pi/200
_u=KAP/(np.cos(_th)**2+KAP**2*np.sin(_th)**2)
def F0(t):
    """distribution function of the uncoupled delay (periodic midpoint rule in theta)"""
    t=np.atleast_1d(np.asarray(t,float));out=np.empty(len(t))
    for i in range(0,len(t),2000): out[i:i+2000]=chi2.sf(_u/t[i:i+2000,None],3).mean(1)
    return out
LG=np.linspace(np.log(1e-3),np.log(1e6),6001)      # log t grid
F0G=F0(np.exp(LG))
def F0i(lt): return np.interp(lt,LG,F0G,left=0.,right=1.)
C0=np.mean(_u**1.5)/np.sqrt(2*np.pi)               # P0(t) ~ C0 t^(-5/2)
def mix(p,w,lt):
    """F_Omega on log grid lt for levels with weights p. w = p gives the size-biased mixture"""
    h,e=np.histogram(np.log(p),bins=1500,range=(-30,0),weights=w);c=.5*(e[1:]+e[:-1]);k=h>0
    return (h[k]/h.sum())@np.array([F0i(lt+x) for x in c[k]])
def best(F,lt,cs):
    """best rescaled uncoupled law in sup distance: returns (distance, c)"""
    d=np.array([np.abs(F0i(lt-np.log(c))-F).max() for c in cs]);i=int(d.argmin());return d[i],cs[i]
E
cat > out/src/sim.py <<'E'
# usage: sim.py OUT Jmax n Omega reps_per_worker workers seed.  Scaled units (block 0 has local density 1).
import os,sys
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,json
from multiprocessing import Pool
import law
def sample(rng,Jm,n,Om):
    d=[2*j+1 for j in range(Jm+1)];o=np.cumsum([0]+[x*n for x in d]);H=np.zeros((o[-1],o[-1]))
    for j in range(Jm+1):
        a=rng.standard_normal((d[j]*n,d[j]*n));H[o[j]:o[j+1],o[j]:o[j+1]]=(a+a.T)*np.sqrt(n/(2*np.pi**2*d[j]))
        if j<Jm:
            s=Om/4*np.sqrt((1/d[j]+1/d[j+1])/(4/3));c=s*rng.standard_normal((d[j]*n,d[j+1]*n))
            H[o[j]:o[j+1],o[j+1]:o[j+2]]=c;H[o[j+1]:o[j+2],o[j]:o[j+1]]=c.T
    return H
ES=np.array([-2,-1,0,1,2.]);NW=8
def job(a):
    Jm,n,Om,seed,reps=a;rng=np.random.default_rng([seed,Jm,n,int(1000*Om)]);P=[];T=[];cnt=0
    for _ in range(reps):
        e,v=np.linalg.eigh(sample(rng,Jm,n,Om));v0=v[:n];m=np.abs(e)<4;P.append((v0[:,m]**2).sum(0));cnt+=m.sum()
        s2=(rng.standard_normal((NW,n))*np.sqrt(2*law.KAP/np.pi)@v0)**2
        for E in ES:
            K=.5*(s2/(e-E)).sum(1);T.append(.5*(s2/(e-E)**2).sum(1)/(1+K*K)/np.pi)
    return np.concatenate(P),np.concatenate(T),cnt/reps/8
def stats(P,T,Jm):
    G=(Jm+1)**2;w=P/P.sum();lt=law.LG[::10];r={}
    r["pbarG"]=P.mean()*G;r["cv2"]=P.var()/P.mean()**2;r["tail"]=float((w*P**-1.5).sum())
    r["pinvhalf"]=float(G*(P**-.5).mean())
    F=law.mix(P,P,lt);cs=np.exp(np.linspace(-.1,2*np.log(Jm+1)+.1,400));r["Dlaw"],r["c"]=law.best(F,lt,cs)
    Ft=np.searchsorted(np.sort(T),np.exp(lt))/len(T);r["KSlaw"]=np.abs(Ft-F).max();r["KSresc"],r["cT"]=law.best(Ft,lt,cs)
    r["tail_over_fit"]=r["tail"]/r["c"]**1.5;r["tail_over_mean"]=r["tail"]/G**1.5;r["P9"]=float(np.mean(P>.9))
    return {k:float(x) for k,x in r.items()}
if __name__=="__main__":
    out,Jm,n,Om,R,W,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7])
    with Pool(W) as pl:z=pl.map(job,[(Jm,n,Om,seed*1000+s,R) for s in range(W)],chunksize=1)
    A=stats(np.concatenate([a[0] for a in z]),np.concatenate([a[1] for a in z]),Jm);A["dens"]=float(np.mean([a[2] for a in z]))
    g=np.array_split(np.arange(W),10);B=[stats(np.concatenate([z[i][0] for i in k]),np.concatenate([z[i][1] for i in k]),Jm) for k in g]
    se={k:float(np.std([b[k] for b in B],ddof=1)/np.sqrt(10)) for k in B[0]}
    P=np.concatenate([a[0] for a in z]);q=np.quantile(P,(np.arange(1000)+.5)/1000)
    rec=dict(Jmax=Jm,n=n,Omega=Om,matrices=R*W,levels=len(P),stats=A,se=se)
    open(out,"a").write(json.dumps(rec)+"\n");np.save(out+f".J{Jm}_n{n}_O{Om}.npy",q.astype(np.float32))
    print(Jm,n,Om,{k:(round(A[k],4),round(se.get(k,0),4)) for k in A},flush=True)
E
PY=/TOOLS/python3
time $PY -I out/src/sim.py /tmp/t.jsonl 1 40 1 20 30 1; time $PY -I out/src/sim.py /tmp/t.jsonl 1 40 0.1 20 30 1
sed -n 1600,1640p /PAPERS/solv_int_9907008.txt | cut -c1-300
````

### TOOL RESULT  2026-12-25T18:04:47

````
1 40 1.0 {'pbarG': (0.987, 0.0025), 'cv2': (0.2857, 0.0024), 'tail': (9.1887, 0.0387), 'pinvhalf': (9.069, 0.0165), 'Dlaw': (0.0193, 0.0002), 'c': (3.4004, 0.0078), 'KSlaw': (0.0186, 0.0021), 'KSresc': (0.0225, 0.0026), 'cT': (3.2163, 0.0452), 'tail_over_fit': (1.4654, 0.0039), 'tail_over_mean': (1.1486, 0.0048), 'P9': (0.0, 0.0), 'dens': (3.9392, 0)}

real	0m0.930s
user	0m2.124s
sys	0m0.654s
1 40 0.1 {'pbarG': (0.9913, 0.004), 'cv2': (2.3233, 0.0134), 'tail': (42.5445, 0.3733), 'pinvhalf': (42.1756, 0.264), 'Dlaw': (0.0259, 0.0002), 'c': (1.3306, 0.0027), 'KSlaw': (0.0108, 0.0026), 'KSresc': (0.0308, 0.0027), 'cT': (1.2992, 0.0227), 'tail_over_fit': (27.7182, 0.2591), 'tail_over_mean': (5.3181, 0.0467), 'P9': (0.1593, 0.0016), 'dens': (3.9648, 0)}

real	0m0.954s
user	0m2.083s
sys	0m0.695s
(5.4)

Because the weights in Theorem 5.1 occur in the matrix
ensembles listed in the Introduction, the theorems of
Section 4 imply inter-relationships between the different
ensembles.

###### Theorem 5.2 .

The following relations hold between the above matrix ensembles under
decimation, for all $n>0$:

$\displaystyle\even(\GOE_{2n+1})$
$\displaystyle=\GSE_{n}$

(5.5)

$\displaystyle\even(\Symm(n;\mathbb{C}))$
$\displaystyle=\Anti(n;\mathbb{C})$

(5.6)

$\displaystyle\even(\Mat(2p+1,2q+1;\mathbb{R}))$
$\displaystyle=\Mat(p,q;\mathbb{H})$

(5.7)

$\displaystyle\even({\rm Beta}(2p_{1}+1,2p_{2}+1,2q+1;\mathbb{R}))$
$\displaystyle={\rm Beta}(p_{1},p_{2},q;\mathbb{H})$

(5.8)

$\displaystyle\even(\GOE_{n}\cup\GOE_{n+1})$
$\displaystyle=\GUE_{n}$

(5.9)

$\displaystyle\even(\Symm(n;\mathbb{C})\cup\Symm(n;\mathbb{C}))$
$\displaystyle=\Mat(n,n;\mathbb{C})$

(5.10)
````

### TOOL CALL Bash  2026-12-25T18:04:57

````
command:
cd /WORK
cat > out/src/sweep.sh <<'E'
#!/bin/sh
# full sweep, 30 processes
PY=/TOOLS/python3; S=out/src/sim.py; O=out/runs/sweep.jsonl
for Om in 0.05 0.1 0.2 0.3 0.6 1 1.5 2 3 4 6; do
 $PY -I $S $O 1 50 $Om 1500 30 1; $PY -I $S $O 1 100 $Om 700 30 2; $PY -I $S $O 1 200 $Om 150 30 3
done
for Om in 0.1 0.3 1 2 4; do $PY -I $S $O 2 25 $Om 1200 30 4; $PY -I $S $O 2 50 $Om 500 30 5; $PY -I $S $O 2 100 $Om 70 30 6; done
for Om in 0.3 1 2 4; do $PY -I $S $O 3 15 $Om 1200 30 7; $PY -I $S $O 3 30 $Om 300 30 8; $PY -I $S $O 3 60 $Om 60 30 9; done
for Om in 0.3 1; do for n in 5 10 20 40; do $PY -I $S $O 1 $n $Om 8000 30 10; done; $PY -I $S $O 1 80 $Om 2500 30 11; $PY -I $S $O 1 160 $Om 700 30 12; done
touch runs/sweep.done
E
rm -f /tmp/t.jsonl*; setsid nohup sh out/src/sweep.sh > runs/sweep.log 2>&1 & 
sleep 100; cd /WORK; date -u; cut -c1-420 runs/sweep.log
````

### TOOL RESULT  2026-12-25T18:06:37

````
[1]+  Done                    setsid nohup sh out/src/sweep.sh > runs/sweep.log 2>&1
Fri Dec 25 18:06:37 UTC 2026
1 50 0.05 {'pbarG': (0.9973, 0.0005), 'cv2': (2.6429, 0.002), 'tail': (80.9711, 0.1065), 'pinvhalf': (80.7527, 0.0738), 'Dlaw': (0.0145, 0.0), 'c': (1.1578, 0.0), 'KSlaw': (0.0099, 0.0004), 'KSresc': (0.0172, 0.0004), 'cT': (1.1215, 0.0023), 'tail_over_fit': (64.9979, 0.0855), 'tail_over_mean': (10.1214, 0.0133), 'P9': (0.2077, 0.0002), 'dens': (3.9784, 0)}
1 100 0.05 {'pbarG': (0.9984, 0.0005), 'cv2': (2.6383, 0.0022), 'tail': (79.9893, 0.1221), 'pinvhalf': (79.8603, 0.1056), 'Dlaw': (0.0146, 0.0), 'c': (1.1578, 0.0), 'KSlaw': (0.0049, 0.0003), 'KSresc': (0.017, 0.0005), 'cT': (1.144, 0.0022), 'tail_over_fit': (64.2097, 0.098), 'tail_over_mean': (9.9987, 0.0153), 'P9': (0.2077, 0.0001), 'dens': (3.9928, 0)}
1 200 0.05 {'pbarG': (0.9966, 0.0018), 'cv2': (2.6407, 0.0064), 'tail': (79.9764, 0.3466), 'pinvhalf': (79.7027, 0.2157), 'Dlaw': (0.0148, 0.0001), 'c': (1.1578, 0.001), 'KSlaw': (0.0056, 0.001), 'KSresc': (0.0164, 0.0007), 'cT': (1.144, 0.0082), 'tail_over_fit': (64.1994, 0.2994), 'tail_over_mean': (9.997, 0.0433), 'P9': (0.207, 0.0006), 'dens': (3.9983, 0)}
1 50 0.1 {'pbarG': (0.9984, 0.0005), 'cv2': (2.2985, 0.0022), 'tail': (41.321, 0.0673), 'pinvhalf': (41.2569, 0.0482), 'Dlaw': (0.0258, 0.0), 'c': (1.3306, 0.0008), 'KSlaw': (0.0081, 0.0003), 'KSresc': (0.0282, 0.0004), 'cT': (1.2941, 0.0026), 'tail_over_fit': (26.9211, 0.0589), 'tail_over_mean': (5.1651, 0.0084), 'P9': (0.1607, 0.0002), 'dens': (3.9799, 0)}
1 100 0.1 {'pbarG': (0.9985, 0.0006), 'cv2': (2.2987, 0.0034), 'tail': (40.9451, 0.0673), 'pinvhalf': (40.8824, 0.0485), 'Dlaw': (0.0258, 0.0), 'c': (1.3306, 0.0008), 'KSlaw': (0.0043, 0.0007), 'KSresc': (0.027, 0.0005), 'cT': (1.3096, 0.0053), 'tail_over_fit': (26.6762, 0.0646), 'tail_over_mean': (5.1181, 0.0084), 'P9': (0.1606, 0.0003), 'dens': (3.9916, 0)}
1 200 0.1 {'pbarG': (0.998, 0.0009), 'cv2': (2.294, 0.0032), 'tail': (40.7648, 0.1119), 'pinvhalf': (40.6852, 0.0948), 'Dlaw': (0.026, 0.0001), 'c': (1.3306, 0.0011), 'KSlaw': (0.0039, 0.0018), 'KSresc': (0.0277, 0.0009), 'cT': (1.3412, 0.0127), 'tail_over_fit': (26.5587, 0.0926), 'tail_over_mean': (5.0956, 0.014), 'P9': (0.1597, 0.0006), 'dens': (3.9996, 0)}
1 50 0.2 {'pbarG': (0.9974, 0.0007), 'cv2': (1.7349, 0.0017), 'tail': (22.0714, 0.0237), 'pinvhalf': (22.0137, 0.0114), 'Dlaw': (0.0384, 0.0001), 'c': (1.6891, 0.0009), 'KSlaw': (0.0078, 0.0004), 'KSresc': (0.0407, 0.0005), 'cT': (1.6427, 0.0039), 'tail_over_fit': (10.0544, 0.0097), 'tail_over_mean': (2.7589, 0.003), 'P9': (0.0719, 0.0003), 'dens': (3.9776, 0)}
1 100 0.2 {'pbarG': (0.9993, 0.0006), 'cv2': (1.7261, 0.002), 'tail': (21.7728, 0.034), 'pinvhalf': (21.7584, 0.024), 'Dlaw': (0.0386, 0.0), 'c': (1.6958, 0.0011), 'KSlaw': (0.0033, 0.0005), 'KSresc': (0.0393, 0.0004), 'cT': (1.6757, 0.0026), 'tail_over_fit': (9.8594, 0.0174), 'tail_over_mean': (2.7216, 0.0042), 'P9': (0.0719, 0.0002), 'dens': (3.994, 0)}
1 200 0.2 {'pbarG': (0.9997, 0.0014), 'cv2': (1.7211, 0.0032), 'tail': (21.686, 0.0689), 'pinvhalf': (21.6791, 0.0489), 'Dlaw': (0.0384, 0.0), 'c': (1.6958, 0.0029), 'KSlaw': (0.0028, 0.0012), 'KSresc': (0.0381, 0.0013), 'cT': (1.6757, 0.0172), 'tail_over_fit': (9.8201, 0.0386), 'tail_over_mean': (2.7108, 0.0086), 'P9': (0.0708, 0.0005), 'dens': (3.9962, 0)}
````

### TOOL CALL Bash  2026-12-25T18:08:50

````
command:
cd /WORK; date -u; wc -l runs/sweep.log; ls runs/sweep.done 2>/dev/null
cat > runs/tab.py <<'E'
import json,sys
for l in open(sys.argv[1]):
    r=json.loads(l);a,s=r["stats"],r["se"]
    print(r["Jmax"],r["n"],r["Omega"],r["matrices"]," ".join(f"{k}={a[k]:.4f}({s.get(k,0):.4f})" for k in("cv2","Dlaw","c","tail","KSlaw","KSresc")),f"dens/G/8={a['dens']/(r['Jmax']+1)**2:.4f}")
E
python3 -I runs/tab.py out/runs/sweep.jsonl | tail -n +10
````

### TOOL RESULT  2026-12-25T18:08:50

````
Fri Dec 25 18:08:50 UTC 2026
21 runs/sweep.log
1 50 0.3 45000 cv2=1.3075(0.0014) Dlaw=0.0416(0.0000) c=2.0361(0.0012) tail=15.9153(0.0128) KSlaw=0.0078(0.0003) KSresc=0.0442(0.0003) dens/G/8=0.9940
1 100 0.3 21000 cv2=1.2984(0.0014) Dlaw=0.0415(0.0001) c=2.0442(0.0015) tail=15.7345(0.0146) KSlaw=0.0029(0.0007) KSresc=0.0433(0.0006) dens/G/8=0.9978
1 200 0.3 4500 cv2=1.2909(0.0035) Dlaw=0.0416(0.0001) c=2.0524(0.0018) tail=15.6396(0.0363) KSlaw=0.0022(0.0010) KSresc=0.0423(0.0010) dens/G/8=0.9981
1 50 0.6 45000 cv2=0.6077(0.0007) Dlaw=0.0318(0.0000) c=2.8434(0.0000) tail=10.5895(0.0051) KSlaw=0.0081(0.0006) KSresc=0.0339(0.0003) dens/G/8=0.9917
1 100 0.6 21000 cv2=0.5989(0.0006) Dlaw=0.0318(0.0000) c=2.8547(0.0015) tail=10.4907(0.0065) KSlaw=0.0049(0.0006) KSresc=0.0327(0.0005) dens/G/8=0.9967
1 200 0.6 4500 cv2=0.5909(0.0028) Dlaw=0.0314(0.0001) c=2.8434(0.0024) tail=10.3628(0.0311) KSlaw=0.0023(0.0007) KSresc=0.0333(0.0009) dens/G/8=0.9990
1 50 1.0 45000 cv2=0.2801(0.0004) Dlaw=0.0188(0.0000) c=3.4004(0.0018) tail=9.1428(0.0057) KSlaw=0.0135(0.0005) KSresc=0.0224(0.0002) dens/G/8=0.9858
1 100 1.0 21000 cv2=0.2705(0.0004) Dlaw=0.0183(0.0000) c=3.4004(0.0013) tail=9.0136(0.0070) KSlaw=0.0077(0.0006) KSresc=0.0196(0.0005) dens/G/8=0.9934
1 200 1.0 4500 cv2=0.2666(0.0008) Dlaw=0.0182(0.0000) c=3.4004(0.0035) tail=8.9642(0.0117) KSlaw=0.0101(0.0016) KSresc=0.0189(0.0014) dens/G/8=0.9969
1 50 1.5 45000 cv2=0.1439(0.0002) Dlaw=0.0109(0.0000) c=3.7260(0.0000) tail=8.7688(0.0038) KSlaw=0.0257(0.0006) KSresc=0.0156(0.0003) dens/G/8=0.9752
1 100 1.5 21000 cv2=0.1347(0.0002) Dlaw=0.0105(0.0000) c=3.7112(0.0024) tail=8.5866(0.0062) KSlaw=0.0138(0.0010) KSresc=0.0121(0.0003) dens/G/8=0.9879
1 200 1.5 4500 cv2=0.1293(0.0005) Dlaw=0.0101(0.0000) c=3.6965(0.0038) tail=8.5072(0.0110) KSlaw=0.0086(0.0020) KSresc=0.0121(0.0008) dens/G/8=0.9939
````

## ASSISTANT  2026-12-25T18:08:55

The sweep agrees with the theory so far. I'm writing the full proof now while the larger runs finish.

### TOOL CALL Write  2026-12-25T18:11:20

````
file_path:
/WORK/out/proof.md

content:
# Wigner time delay for partly coupled GOE blocks: limit law, failure of the rescaled form, tail

## 0. Model, units, results

### 0.1 Model in scaled units

Fix $m=J_{max}\ge 1$, $d_j=2j+1$, $G=\sum_{j\le m}d_j=(m+1)^2$. All energies are multiplied by $\rho_0$, so block 0 has local density 1 at the
spectrum center. Block $j$ has size $N_j=d_jn$. The scaled Hamiltonian is $H=\oplus_jA_j+V$.

- $A_j$ is GOE with off-diagonal variance $\alpha_j=n/(\pi^2d_j)$ and diagonal variance $2\alpha_j$. Its density is proportional to $\exp(-\mathrm{Tr}A_j^2/(4\alpha_j))$. The
  semicircle radius is $2n/\pi$ for each block, and the local density at 0 is $d_j$.
- $V$ joins only blocks $j$ and $j+1$. The entries are independent $N(0,s_j^2)$ with $s_j^2=\frac{\Omega^2}{16}\cdot\frac{1/d_j+1/d_{j+1}}{4/3}$. In particular
  $s_0=\Omega/4$, which is the definition $\Omega=(\rho_0+\rho_1)\,\mathrm{rms}$ in the statement, since $\rho_0+\rho_1=4\rho_0$.
- The scaled channel vector $\omega=\sqrt{\rho_0}\,w$ lives in block 0 with independent $N(0,v)$ entries, $v=2\kappa/\pi$. The stated variance $1/(2\pi\rho_0)$ is $\kappa=1/4$. The proof holds
  for every $\kappa>0$.
- $K(e)=\frac12\omega^T(H-e)^{-1}\omega$, which is $-\frac12w^T(E-H)^{-1}w$ at $E=e/\rho_0$. With $S=(1+iK)/(1-iK)$ and $t_H=2\pi\hbar\rho_0$,
  $$\frac{\tau}{t_H}=\frac{1}{\pi}\,\frac{K'(e)}{1+K(e)^2}.$$

"Near the spectrum center" means that $e$ is fixed while $n\to\infty$. The parameters $m,\Omega,\kappa$ are fixed unless said otherwise.

For an eigenpair $(E_k,\psi_k)$ of $H$ write $p_{k,j}=|P_j\psi_k|^2$ for its weight in block $j$. Put $u(\theta)=\kappa/(\cos^2\theta+\kappa^2\sin^2\theta)$.

### 0.2 Theorem

Let $0<\Omega<\infty$.

1. **Limit law.** The levels of $H$ near 0, marked by their block weights, converge in law as $n\to\infty$ to a stationary point process. Let $\Lambda(d\vec p)$ be the
   number of its levels per unit length with weight vector in $d\vec p$. Then $\Lambda(1)=G$ and $\int p_0\,d\Lambda=1$. For each fixed $e$ the pair $(\arg S,\tau)$ converges in law, and
   $$\tau/t_H\to\frac{u(\theta)}{p^*\,\chi_3^2},\qquad \mathrm{law}(p^*)=p_0\,\Lambda(d\vec p).$$
   The three factors are independent, $\theta$ is uniform on $(-\pi/2,\pi/2)$ and equals $\arctan(K/\kappa)$, and $\chi^2_3$ is chi-square with 3 degrees of freedom. With $P_0$ the uncoupled limit density
   (the case $p^*=1$), the limit density is $P_\Omega(\tau)=E[p^*P_0(p^*\tau)]$.
2. **Weight law.** $\Lambda$ has a density on the simplex that is bounded by $C_k(\min_jp_j)^k$ for every $k$. So $p^*$ has a bounded density on $(0,1)$, and all its negative moments are finite. Moreover
   $P(|p^*-1/G|>\delta)\le C_\delta e^{-c_\delta\Omega^2}$ for $\Omega\ge1$.
3. **No rescaling.** There is no $c>0$ with $P_\Omega(\tau)=P_0(\tau/c)/c$. The number $\Delta(\Omega)=\inf_c\sup_\tau|F_\Omega(\tau)-F_0(\tau/c)|$, with $F$ the distribution functions, is positive, and
   the same distance computed at block size $n$ converges to $\Delta(\Omega)$. So the failure is not a finite-size effect.
4. **Mean and tail.** The mean of the limit law is $Gt_H$. The tail is $P_\Omega(\tau)\sim T(\Omega)\,C_0\,\tau^{-5/2}$ where $P_0(\tau)\sim C_0\tau^{-5/2}$ (in units of $t_H$, $C_0=E[u(\theta)^{3/2}]/\sqrt{2\pi}$) and
   $$T(\Omega)=E[(p^*)^{-3/2}]=\int p_0^{-1/2}d\Lambda,\qquad G^{3/2}<T(\Omega)<\infty .$$
5. **Limits of the coupling.** As $\Omega\to0$, $P_\Omega\to P_0$ weakly, but $T(\Omega)\to\infty$ and the mean stays $Gt_H$. As $\Omega\to\infty$, $P_\Omega\to P_0(\cdot/G)/G$ weakly and
   $T(\Omega)\to G^{3/2}$.

**What was known.** The relation between one-channel delay times and eigenfunction intensities is Eqs. (11) and (61) of Ossipov and Fyodorov, arXiv:cond-mat/0411576, derived in the
physics literature under stated assumptions. Inserting the intensity $p_0g^2$ gives the formula of item 1. New here are the proof for this block model, items 2, 3 and 5, and the strict tail statement in item 4.

### 0.3 Results from the literature that are used

- (T1) $\mathrm{even}(GOE_n\cup GOE_{n+1})=GUE_n$ for independent spectra (Forrester and Rains, arXiv:solv-int/9907008, Theorem 5.2).
- (T2) Fixed-energy universality for $V_0+\sqrt tW$ with $V_0$ deterministic and regular (Landon, Sosoe and Yau, arXiv:1609.09011, Theorem 2.2).
- (T3) Textbook facts. The number of points of a determinantal process with a Hermitian projection kernel in an interval is a sum of independent Bernoulli variables. The semicircle law. The GOE
  has the Sine$_1$ local limit, and this process is stationary, simple, and has infinitely many points on both half-lines. For a smooth function $f$ of independent standard Gaussians, $\|f-Ef\|_r\le C_r\|\,|\nabla f|\,\|_r$. For a
  polynomial $Q$ of degree $D$ in Gaussians, $\|Q\|_4\le3^{D/2}\|Q\|_2$, hence by Hölder $\|Q\|_2\le3^D\|Q\|_1$. If analytic functions that map the upper half-plane to itself converge locally uniformly, then their boundary measures
  converge vaguely.

Notation: $C$ is a constant that depends on $m,\Omega,\kappa$ and on named parameters, never on $n$ or $M$. $\|\cdot\|_r$ is the $L^r$ norm. $\mathcal N(I)$ is a number of eigenvalues in $I$.

## 1. One GOE block

Let $A$ be one of the $A_j$, and for real $x\ne0$ let $A_x=A_0-\omega\omega^T/(2x)$.

**Lemma 1 (counts).** (a) $E\mathcal N_A(I)\le C|I|+C$ and $\|\mathcal N_A(I)-E\mathcal N_A(I)\|_r\le C_r(1+|I|)^{1/2}$ for every interval $I$. (b) There are $c,\delta>0$ with $E\mathcal N_A(-s,s)\ge cs-C$ for $s\le\delta n$.
(c) For every half-line, the counts of $A_x$ and $A_0$ differ by at most 1.

*Proof.* Let $K_N$ be the kernel of the GUE with weight $e^{-x^2}$ and $\varphi_k$ the Hermite functions. Then $\frac{d}{dx}K_N(x,x)=-\sqrt{2N}\varphi_N\varphi_{N-1}$, so by Cauchy-Schwarz
$K_N(x,x)\le\sqrt{2N}\int|\varphi_N\varphi_{N-1}|\le\sqrt{2N}$. In our units ($\lambda=\sqrt{2\alpha}\,x$ with $N=dn$) the GUE density is at most $\sqrt{N/\alpha}=\pi d$. The GUE count $\mathcal N_U$ is a sum of
independent Bernoulli variables with mean at most $\pi d|I|$, so its centered $L^r$ norm is at most $C_r(1+|I|)^{1/2}$ (Rosenthal). By (T1), $\mathcal N_1+\mathcal N_2=2\mathcal N_U+O(1)$, where $\mathcal N_1,\mathcal N_2$ are independent counts of
$GOE_N$ and $GOE_{N+1}$ with the same entry variances. By Jensen (average over $\mathcal N_2$), $\|\mathcal N_1-E\mathcal N_1\|_r\le\|\mathcal N_1+\mathcal N_2-E(\mathcal N_1+\mathcal N_2)\|_r$, which gives the second part of (a). By interlacing of $GOE_{N+1}$ with its minor $GOE_N$, $|E\mathcal N_1-E\mathcal N_2|\le1$, so
$E\mathcal N_1=E\mathcal N_U+O(1)$. This gives the first part of (a), and (b) follows from the locally uniform convergence of the scaled GUE density to the semicircle in the bulk. (c) is interlacing for a rank-one
perturbation of fixed sign. $\square$

**Admissible spectra.** Let $D=\oplus_jD_j$ be random real diagonal, the $D_j$ independent, with entries $\lambda_i$. For $M\ge1$ call an index near if $|\lambda_i|\le M$ and far otherwise. Put
$$S_{j,M}=\sum_{i\in j,\,far}\frac1{\lambda_i},\quad Q_{j,M}=\sum_{i\in j,\,far}\frac1{\lambda_i^2},\quad X^0_c(z)=\sum_{i\in c}\frac1{\lambda_i-z},$$
where $c$ is a class, that is, the near or the far part of a block. Call the sequence $D=D^{(n)}$ admissible if

- (i) the point process of the entries of $D_j$ converges in law to Sine$_1$ with density $d_j$,
- (ii) for each $r$, uniformly in $n$, $M\ge1$, $\eta\ge1$: $\|S_{j,M}\|_r\le C_rM^{-1/2}$, $\|Q_{j,M}\|_r\le C_rM^{-1}$, $\|X^0_c(i\eta)\|_r\le C_r$.

**Lemma 2.** The following are admissible: (a) the spectra of $A_0,\dots,A_m$, (b) the same shifted by a fixed $e$, (c) the same with $A_0$ replaced by $A_x$.

*Proof of (ii).* Let $\Delta_M(s)=\mathcal N(M,s]-\mathcal N[-s,-M)$. For an odd $C^1$ function $g$ that vanishes at infinity, $\sum_{far}g(\lambda_i)=\int_M^\infty(-g'(s))\Delta_M(s)\,ds$. The mean of $\Delta_M(s)$ is 0 for $A_j$ by the
symmetry $A_j\to-A_j$. It is bounded by $C$ after a shift by $e$, because the mean density is bounded up to the additive $C$ of Lemma 1(a). It changes by at most 2 in case (c). So $\|\Delta_M(s)\|_r\le C_r(1+s)^{1/2}$ in all cases. With $g(s)=1/s$ this gives
$\|S_{j,M}\|_r\le C\int_M^\infty s^{-3/2}ds$. With $g(s)=s/(s^2+\eta^2)$, $|g'|\le1/(s^2+\eta^2)$, and the real part of the far sum $X^0_c(i\eta)$ is bounded in $L^r$. The same formula from 0 bounds the full
real sum, hence the near one. $Q_{j,M}$ and the imaginary parts are sums of positive terms, bounded by summing Lemma 1(a) over unit intervals.

*Proof of (i).* (a) is (T3), and (b) follows since the limit is stationary. For (c) write $A_0=\sqrt{1-t}A'+\sqrt tA''$ with independent copies and $t=N^{-1/2}$, $N=n$. Condition on $(A',\omega)$ and apply (T2) to
$V_0=\sqrt{1-t}A'-\omega\omega^T/(2x)$, after an orthogonal change of basis and in units where the semicircle radius is 2. The regularity condition asks for $c\le\mathrm{Im}\,m_{V_0}(E+i\eta)\le C$ for $|E|\le N^{-1/8}$ and $N^{-3/4}\le\eta\le10$. For
$\sqrt{1-t}A'$ it holds with probability tending to 1: the mean of $m$ converges to that of the semicircle uniformly on this set by Lemma 1 (its count identity $E\mathcal N_1=E\mathcal N_U+O(1)$) and the GUE bulk density, the fluctuation at one point
has $L^r$ norm at most $C_r(N\eta)^{-1/2}$ by Lemma 1(a), and a grid of $N^C$ points suffices since $m$ is Lipschitz with constant $\eta^{-2}$. The rank-one term changes $m$ by at most $\pi/(N\eta)\le CN^{-1/4}$. The norm of $V_0$ is
at most $N^{C}$. The times allowed in (T2) are $N^{-3/4+\sigma}\le t\le N^{-1/4-\sigma}$, which contains $N^{-1/2}$. The free convolution density at 0 converges to the semicircle density, since its defining equation
$m_{fc}=m_{V_0}(tm_{fc})$ evaluates $m_{V_0}$ at a point with real part $O(t)$ and imaginary part of order $t$. So the correlation functions of $A_x$ converge to those of Sine$_1$, conditionally on $(A',\omega)$ with probability
tending to 1. These correlation functions determine the process, and the limit does not depend on the condition. $\square$

**Lemma 3 (channel vector in the eigenbasis of $A_x$).** Let $\lambda_i$ be the eigenvalues of $A_x$ and $\omega_i$ the components of $\omega$ in its eigenbasis. (a) Given $(\lambda_i,|\omega_i|)_i$ the signs of the $\omega_i$ are independent and
uniform. (b) For fixed $M_0$, given the $\lambda_i$, the law of $(\omega_i)_{|\lambda_i|\le M_0}$ approaches in total variation, in probability, the law of independent $N(0,v_x)$ variables, with
$$v_x=\frac{v}{1+\kappa^2/x^2}.$$
(c) $\sup_nP\big(\sum_{|\lambda_i|>M}\omega_i^2/\lambda_i^2>\varepsilon\big)\to0$ as $M\to\infty$, for each $\varepsilon>0$.

*Proof.* The map $(A_0,\omega)\to(A_x,\omega)$ has Jacobian 1 and $\mathrm{Tr}A_0^2=\mathrm{Tr}A_x^2+\omega^TA_x\omega/x+|\omega|^4/(4x^2)$. So, given $A_x$, the density of $\omega$ is proportional to
$$\exp\Big(-\sum_i\omega_i^2\Big[\frac{\lambda_i}{4\alpha_0x}+\frac1{2v}\Big]-\frac{|\omega|^4}{16x^2\alpha_0}\Big).$$
This depends only on the $\omega_i^2$, which is (a). Let $T$ be the sum of $\omega_i^2$ over $|\lambda_i|>M_0$. Given $T$ and the $\lambda_i$, the near components have density proportional to
$\exp(-\sum\omega_i^2[\frac{\lambda_i}{4\alpha_0x}+\frac1{2v}+\frac{T}{8x^2\alpha_0}]-\frac{(\sum\omega_i^2)^2}{16x^2\alpha_0})$. The bracket is at least $1/(2v)-o(1)$ and the number of near components is tight, so the near part of $|\omega|^2$ is tight. Unconditionally $|\omega|^2/n\to v$ in
probability, hence $T/n\to v$. As $\alpha_0=n/\pi^2$, the bracket tends to $\frac1{2v}+\frac{\pi^2v}{8x^2}=\frac1{2v}\big(1+\frac{\pi^2v^2}{4x^2}\big)=\frac1{2v}(1+\kappa^2/x^2)$, and the quartic term tends to 0. This is (b).

(c) Let $k(z)=\frac12\omega^T(A_0-z)^{-1}\omega$ and $F(z)=\omega^T(A_x-z)^{-1}\omega=2xk/(x-k)$ (rank-one formula). Then $\mathrm{Im}F=2x^2\mathrm{Im}k/|x-k|^2\le2x^2/\mathrm{Im}k$. In the eigenbasis of $A_0$ the components of $\omega$ are $N(0,v)$, so
$\mathrm{Im}\,k(is)\ge\frac1{4s}\sum_{|\lambda_i(A_0)|\le s}\omega_i'^2$, which is $v/(4s)$ times a chi-square variable with $\mathcal N_{A_0}(-s,s)$ degrees of freedom. By Lemma 1 the number of degrees is at least $c's$ with probability at least $1-C/s$, and then the chi-square variable is at least
$c's/2$ with probability at least $1-e^{-cs}$, for $C\le s\le\delta n$. So with probability at least $1-C/M$, $\mathrm{Im}\,k(is)\ge c''$ at all dyadic multiples $s=2^lM\le\delta n$. On this event
$\sum_{|\lambda_i|\le s}\omega_i^2\le2s\,\mathrm{Im}F(is)\le Cs$ (with $\lambda_i,\omega_i$ for $A_x$), and summing over dyadic shells bounds the sum over $M<|\lambda_i|\le\delta n/2$ by $C\sum_l(2^lM)^{-1}\le C/M$. The rest is at most
$|\omega|^2/(\delta n/2)^2$, which tends to 0. For small $n$ (with $\delta n\le M$) only this last bound is needed, and it is $O(1/M)$ in probability. $\square$

## 2. Resolvent bounds for coupled blocks

Let $D$ be deterministic diagonal with near and far classes, and $H=D+V$ where the entries $V_{ab}=V_{ba}$, $a,b$ in adjacent blocks, are independent $N(0,s_{ab}^2)$. Here $s_{ab}$ depends only on the classes of $a$ and $b$, and
$s_{ab}\le s_*$. $E_V$ is the expectation over $V$. $G(z)=(H-z)^{-1}$, $X_c(z)=\mathrm{Tr}P_cG(z)$, $\eta=\mathrm{Im}z$. We use the Ward identity $\sum_b|G_{ab}|^2=\mathrm{Im}G_{aa}/\eta$, so $\|P_cG\|_{HS}^2=\mathrm{Im}X_c/\eta$. Let
$$\eta_*=\min\{2^k:k\ge0,\ 2^k\ge c_1(1+\textstyle\sum_c|X_c^0(i2^k)|)\}.$$
It is a function of $D$. For admissible $D$, $P(\eta_*>2^k)\le P(1+\sum_c|X^0_c(i2^k)|>2^k/c_1)\le C_r2^{-kr}$ for each $r$, so all moments of $\eta_*$ are bounded uniformly in $n$ and $M$.

**Lemma 4.** For a suitable $c_1(s_*)$, for each compact $Z\subset\{\mathrm{Im}z>0\}$ and each $r$: $E_V|X_c(z)|^r\le C(1+\eta_*)^{2r}$ for $z\in Z$.

*Proof.* Let $H_t=D+\sqrt tV$, $0\le t\le1$. For smooth $f$, $\frac{d}{dt}E_Vf(H_t)=\frac12\sum_{\{a,b\}}s_{ab}^2E_V\partial_{ab}^2f$, where $\partial_{ab}$ changes $H_{ab}=H_{ba}$. With $Y=GP_cG$,
$$\partial_{ab}X_c=-2Y_{ab},\qquad\partial^2_{ab}X_c=2(G_{aa}Y_{bb}+G_{bb}Y_{aa}+2G_{ab}Y_{ab}).\tag{2.1}$$
By the Ward identity $\sum_a|Y_{aa}|\le\mathrm{Im}X_c/\eta$ and $\|Y\|_{HS}\le\mathrm{Im}X_c/\eta$. Summing (2.1) over pairs of classes, at $z=i\eta$ with $\eta\ge1$,
$$\Big|\frac{d}{dt}E_VX_c\Big|\le\frac C\eta E_V\Big[\mathrm{Im}X_c\Big(\sum_{c'}|X_{c'}|+\big(\sum_{c'}\mathrm{Im}X_{c'}/\eta\big)^{1/2}\Big)\Big]\le\frac C\eta E_V\Big(1+\sum_{c'}|X_{c'}|\Big)^2 .$$
By (2.1) and $\|GP_cG\|_{HS}\le\eta^{-1}\|P_cG\|_{HS}$ the squared gradient of $X_c$ is at most $C\eta^{-3}\mathrm{Im}X_c$. The Poincaré inequality gives $E_V|X_c-E_VX_c|^2\le C\eta^{-3}E_V\mathrm{Im}X_c$. So $y(t)=\sum_c|E_VX_c(i\eta)|$ satisfies
$|E_VX_c(t)-X_c^0|\le C\eta^{-1}\int_0^t(1+y)^2$, and $1+y(t)\le2(1+y(0))$ if $\eta\ge c_1(1+y(0))$ with $c_1$ large (compare with $u'=au^2$, $au(0)\le1/2$). This holds at $\eta=\eta_*$. The $L^r$ form of the Poincaré inequality gives
$\|X_c\|_r\le|E_VX_c|+C_r\eta^{-3/2}\|\mathrm{Im}X_c\|_{r/2}^{1/2}$, hence $\|X_c(i\eta_*)\|_r\le C_r(1+\eta_*)$ (these norms are finite, since $|X_c|\le(\sum N_j)/\eta$).

For $z\in Z$: $\eta\,\mathrm{Im}X_c(i\eta)$ is nondecreasing in $\eta$, so $\mathrm{Im}X_c(z)\le C\,\mathrm{Im}X_c(i)\le C\eta_*\mathrm{Im}X_c(i\eta_*)$. By Cauchy-Schwarz
$|X_c(z)-X_c(i\eta_*)|\le|z-i\eta_*|(\mathrm{Im}X_c(z)\,\mathrm{Im}X_c(i\eta_*)/(\eta\,\eta_*))^{1/2}\le C(1+\eta_*)\mathrm{Im}X_c(i\eta_*)$. $\square$

The number of levels in a bounded window $W$ is at most $C\sum_c\mathrm{Im}X_c(i)$. So for admissible $D$ all moments of $\mathcal N_H(W)$ are bounded uniformly in $n$.

**Lemma 5 (rows).** For $z\in Z$ and $\lambda_i\ne0$: $E_V|G_{ii}(z)-1/\lambda_i|\le C(1+\eta_*)^4/\lambda_i^2$. In particular $E_V\mathrm{Im}G_{ii}(z)\le C(1+\eta_*)^4/\lambda_i^2$.

*Proof.* Let $G^{(i)}$ be the resolvent without row and column $i$, and $h$ the removed row. Then $G_{ii}=(\lambda_i-z-\Sigma)^{-1}$ with $\Sigma=h^TG^{(i)}h$. From $G_{ab}-G^{(i)}_{ab}=G_{ai}G_{ib}/G_{ii}$ and the Ward identity,
$|X_c-X_c^{(i)}|\le2/\eta$. As $h$ is independent of $G^{(i)}$, $E_V|\Sigma|^2\le CE_V\sum_c(|X_c^{(i)}|^2+\mathrm{Im}X^{(i)}_c/\eta)\le C(1+\eta_*)^4$. Now
$|G_{ii}-1/\lambda_i|=|z+\Sigma||G_{ii}|/|\lambda_i|$. If $|z+\Sigma|\le|\lambda_i|/2$ this is at most $2|z+\Sigma|/\lambda_i^2$. Otherwise it is at most $|z+\Sigma|/(\eta|\lambda_i|)\le2|z+\Sigma|^2/(\eta\lambda_i^2)$. Take expectations. $1/\lambda_i$ is real, which
gives the last claim. $\square$

**Lemma 6 (cutoff).** Let $D$ be admissible, $H=D+V$ with the variances $s_j^2$, and let $H^{(M)}$ be $H$ with all entries between near and far indices set to 0. Fix $M_0$ and a random vector $q$, supported on indices of block 0 with $|\lambda_i|\le M_0$, independent of
$V$ given $D$, with bounded moments of $|q|$. Put $J_q(z)=q^TG(z)q$. Let $\Theta$ be a smooth function, bounded with its first two derivatives, of the real and imaginary parts of finitely many values $X_j(z_a),J_q(z_a)$, with $X_j=\mathrm{Tr}P_jG$ for whole blocks. Then
$|E\Theta(H)-E\Theta(H^{(M)})|\le C_\Theta M^{-1/4}$ for all $n$ and $M\ge M_0$. The far part $\mathrm{Tr}P_{j,far}G$ has $L^1$ norm at most $CM^{-1/2}$ for both matrices.

*Proof.* Multiply the near-far entries by $\sqrt t$. For each $t\in[0,1]$ Lemmas 4 and 5 apply. Let $\delta=\sum_{j,a}|X_{j,far}(z_a)|$. By Lemma 5, $E_V\delta\le C\sum_j(|S_{j,M}|+(1+\eta_*)^4Q_{j,M})$, so $E\delta\le CM^{-1/2}$. This proves the last claim. Next
$\frac{d}{dt}E\Theta=\frac12\sum_{a\,near,\,b\,far}s_{ab}^2E\partial_{ab}^2\Theta$. We bound the terms at one point $z$ with fixed imaginary part. Let $\Xi=1+|q|^2+\sum_{c,a}|X_c(z_a)|$, so that $\delta\le\Xi$ and $\|P_{far}G\|_{HS}^2\le C\delta$.
- $\partial^2X_j$, by (2.1). $|\sum_{b\,far}Y_{bb}|\le\|P_{far}G\|_{HS}^2\le C\delta$, and $\sum_{b\,far}G_{bb}$ is a far trace. The mixed term is at most $\|P_{far}G\|_{HS}\|Y\|_{HS}\le C\delta^{1/2}\Xi$.
- Products of first derivatives: $\sum|Y_{ab}|^2\le\|GP_jGP_{far}\|_{HS}^2\le C\delta$.
- With $g=Gq$: $\partial_{ab}J_q=-2g_ag_b$ and $\partial_{ab}^2J_q=2(G_{aa}g_b^2+G_{bb}g_a^2+2G_{ab}g_ag_b)$. Here $|g|^2\le C|q|^2$ and $\sum_{b\,far}|g_b|^2\le|q|^2\|P_{far}G\|_{HS}^2\le C|q|^2\delta$. The three sums are at most $C\Xi^2\delta$, $C\Xi\delta$ and
  $C\Xi^2\delta^{1/2}$, and $\sum|\partial_{ab}J_q|^2\le C\Xi^2\delta$. Mixed products of first derivatives follow by Cauchy-Schwarz.

So the derivative is at most $CE[\Xi^3\delta^{1/2}]\le C(E\Xi^6)^{1/2}(E\delta)^{1/2}\le CM^{-1/4}$. $\square$

**Proposition 7 (limit and universality).** Let $D$ be admissible. Suppose that, given $D$, $q=q^{(n)}$ has components on $\{i\in\text{block }0,\ |\lambda_i|\le M_0\}$ whose joint law approaches that of independent $N(0,v')$ variables, in total variation and in probability. Then the random analytic functions
$(X_0,\dots,X_m,J_q)$ converge in law, locally uniformly on the upper half-plane. The limit law depends only on $m,\Omega,M_0,v'$, not on the admissible sequence.

*Proof.* We may take $q$ exactly Gaussian. $H^{(M)}$ decouples near and far indices. By Lemma 6, $E\Theta(H)$ equals, up to $\varepsilon(M)$ uniformly in $n$, the value of $\Theta$ for the near part of $H^{(M)}$ alone. The near part is a finite matrix built
from the entries of $D$ in $[-M,M]$ and independent Gaussians. By (i) its law converges as $n\to\infty$ to a limit that is the same for all admissible sequences, and $\Theta$ is an almost surely continuous function of it. So $E\Theta(H)$ is a Cauchy
sequence with a universal limit. By Lemma 4 the functions are bounded in probability on compact sets, so they are tight as analytic functions, and the values at finitely many points determine the limit. $\square$

**Consequences.** Let $\nu_j^n=\sum_kp_{k,j}\delta_{E_k}$, $N^n=\sum_j\nu^n_j=\sum_k\delta_{E_k}$, and let $\nu_\omega^n=\sum_k(\omega\cdot\psi_k)^2\delta_{E_k}$ be the spectral measure of $\omega$. For real $x\ne0$ let $H_x=H-\omega\omega^T/(2x)$, with $N^{x,n}$ and $\nu^{x,n}_\omega$ its
level and spectral measures (of the same vector $\omega$).

(A) $(\nu^n_j)_j,N^n,\nu^n_\omega,K_n$ converge jointly in law to a limit $(\nu_j)_j,N,\nu_\omega,K_\infty$, and the limit law is invariant under shifts of the energy.

(B) $(N^{x,n},\nu_\omega^{x,n})$ converges in law to the law of $(N,\,c_x\nu_\omega)$ with $c_x=(1+\kappa^2/x^2)^{-1}$.

*Proof.* In the eigenbases of the blocks, $V$ keeps its law and stays independent of the spectra and of $\omega$. (A) Split $\omega=q+\omega_F$ at $M_0$. Given $H$, $\omega$ has independent $N(0,v)$ components, and
$\omega_F^TG\omega_F$ has mean $v\,\mathrm{Tr}P_{0,far}G$ and variance at most $C\|P_{far}G\|^2_{HS}$, while $E|q^TG\omega_F|^2\le C\,\|P_{far}G\|_{HS}^2$. By Lemma 6 with $M=M_0$ these are small in probability, uniformly in $n$, when $M_0$ is large. So $K_n=\frac12J_q+$small and
Proposition 7 gives the convergence. The boundary measures are $\nu_j$ and $\nu_\omega$. A shift by $e$ is Lemma 2(b).

(B) $H_x$ in the eigenbases is $D^x+V$ with $D^x$ as in Lemma 2(c), and $V$ is independent of $(D^x,\omega)$. Split $\omega=q+\omega_F$ in the eigenbasis of $A_x$. By Lemma 3(b) and Proposition 7 the limit of $(N^{x,n},\nu_q^{x,n})$ is that of $(N^n,c_x\nu_q^n)$, for each $M_0$. For
$f\ge0$ with compact support, $\int fd\nu_w=|f^{1/2}(H_x)w|^2$, so by the triangle inequality $\sqrt{\int fd\nu_\omega}$ and $\sqrt{\int fd\nu_q}$ differ by at most $\sqrt{\int fd\nu_{\omega_F}}$. By Lemma 3(a) and Lemma 5, the expectation of $\int fd\nu_{\omega_F}$ over the signs and $V$ is at most
$C\sum_{far}\omega_i^2E_V\mathrm{Im}G_{ii}(i)\le C(1+\eta_*)^4\sum_{far}\omega_i^2/\lambda_i^2$. This is small in probability, uniformly in $n$, for large $M_0$ by Lemma 3(c). In (A) the same holds. Let $M_0\to\infty$. $\square$

$N$ is integer valued and locally finite. $\nu_\omega$ and $\nu_j$ are carried by its atoms, so $K_\infty$ extends to a meromorphic function on a neighborhood of the real line, real on the line, increasing between its poles. By stationarity a fixed $e$ is almost surely not an atom of $N$. Hence
$(K_n(e),K_n'(e))\to(K_\infty(e),K_\infty'(e))$ in law, for each fixed $e$.

## 3. The law of the block weights

**Lemma 8 (exact intensity).** Let $\rho_n(E,\vec p)$ be the density, with respect to $dE$ and Lebesgue measure on the simplex, of the expected number of levels of $H$ at $E$ with weights $\vec p$. Put $r_j=\sqrt{p_{j+1}/p_j}$ for $0\le j<m$, and in block $j$, for row $i$,
$$T_{j,i}=r_{j-1}^{-1}V_{j-1}(1,i)+r_jV_j(i,1),$$
where $V_j$ is the coupling matrix between blocks $j$ and $j+1$ and terms with index outside $0..m-1$ are absent. Then
$$\rho_n(E,\vec p)=c_n\,p_0^{-1}\prod_jp_j^{-1}\;E\big[w\,|\det M'|\big],\quad w=\exp\Big(-\sum_j\Big[\sum_{i\ge2}\frac{T_{j,i}^2}{2\alpha_j}+\frac{(E-T_{j,1})^2}{4\alpha_j}\Big]\Big).$$
Here $M'$ is $H-E$ without the row and column $(0,1)$ (first index of block 0), with the entries $A_j(i,1)$, $i\ge2$, replaced by $-T_{j,i}$ and $A_j(1,1)-E$ replaced by $-T_{j,1}$. The other entries keep their law.

*Proof.* For $f$ continuous with compact support in the open set where all $P_j\psi\ne0$, consider $\Phi_H(\psi,E)=H\psi-E\psi$ on $S^{N-1}\times\mathbb R$, $N=\sum N_j$. Its Jacobian at a zero is $|\det((H-E)|_{\psi^\perp})|$. The change of variables formula gives for almost every $H$
$$\sum_{zeros}f=\lim_{\varepsilon\to0}|B_\varepsilon|^{-1}\int f\,|\mathrm{Jac}\,\Phi_H|\,1(|\Phi_H|<\varepsilon)\,d\psi dE .$$
The integral on the right is an average over $y\in B_\varepsilon$ of a weighted number of solutions of $\Phi_H=y$. By Sard's theorem and Bezout's theorem this number is at most $2^{N+1}$ for almost every $y$, so dominated convergence allows the expectation over $H$ inside the limit.
$H\psi$ is a nondegenerate Gaussian vector, with density bounded and continuous on the support of $f$. So the expected sum is $\int f\,\varphi_\psi\,E[|\det((H-E)|_{\psi^\perp})|\,|\,H\psi=E\psi]$, where $\varphi_\psi$ is the density of $H\psi$ at $E\psi$.
Write $\psi=\oplus\sqrt{p_j}a_j$ with unit vectors $a_j$. The measure $d\psi$ is a constant times $\prod p_j^{N_j/2-1}d\vec p\prod da_j$. By rotation invariance in each block take $a_j$ to be the first basis vector. Given $V$, the equations $H\psi=E\psi$ read
$A_j(i,1)=-T_{j,i}$ for $i\ge2$ and $A_j(1,1)=E-T_{j,1}$, and the density of $H\psi$ given $V$ is $\prod_jp_j^{-N_j/2}$ times a constant times $w$. The powers of $p_j$ combine to $p_j^{-1}$. Finally, for a symmetric matrix $M$ with $M\psi=0$, the adjugate is
$\det(M|_{\psi^\perp})\psi\psi^T$, so $\det(M|_{\psi^\perp})=\det M'/p_0$. $\square$

**Lemma 9 (bound).** Let $\tau_j^2=r_{j-1}^{-2}s_{j-1}^2+r_j^2s_j^2$ and let $B$ be a compact box in $(0,\infty)^m$ with nonempty interior. For $n\ge n_0(B)$ and $|E|\le1$,
$$\rho_n(E,\vec p)\le C_B\,\rho_n(E)\,\prod_j(r_j+r_j^{-1})^{C}\,\prod_j\Big(1+\frac{2\tau_j^2}{\alpha_j}\Big)^{-(N_j-1)/4},\qquad\rho_n(E)=\int\rho_n(E,\vec p)d\vec p .$$

*Proof.* Let $\mathcal V$ be the set of variables $V_{j-1}(1,i),V_j(i,1)$, $i\ge1$. In $M'$ the variables $\mathcal V$ and the coefficients $r_j^{\pm1}$ occur only in rows and columns $(j,1)$, $j\ge1$, or $\mathcal V$ enters through them. By the Laplace expansion $\det M'$ is a polynomial of degree at most $2m$ in $\mathcal V$, and a Laurent
polynomial of degree at most $2m$ in each $r_j$. Let $\Phi(r)=E|\det M'|$, with $V$ having its original law and no weight $w$.

*Upper bound.* The $T_{j,i}$ with $i\ge2$ are independent with variance $\tau_j^2$ (each variable of $\mathcal V$ with $i\ge2$ occurs in exactly one of them). Drop the terms with $i=1$ in $w$. By Cauchy-Schwarz over $\mathcal V$ and hypercontractivity (T3),
$$E[w|\det M'|]\le\prod_j\big(E e^{-T_{j,2}^2/\alpha_j}\big)^{(N_j-1)/2}\cdot3^{2m}\,\Phi(r)=3^{2m}\prod_j\Big(1+\frac{2\tau_j^2}{\alpha_j}\Big)^{-(N_j-1)/4}\Phi(r).$$

*Lower bound on $B$.* Let $\mathcal G$ be the event $\sum_{i\ge2}T_{j,i}^2\le2N_j\tau_j^2$ and $|T_{j,1}|\le n^{1/4}$ for all $j$. On it $w\ge c_B$. By Cauchy-Schwarz and hypercontractivity $E[|\det M'|1_{\mathcal G^c}]\le3^{2m}P(\mathcal G^c)^{1/2}\Phi(r)$, which is at most $\Phi(r)/2$ for large $n$. So
$E[w|\det M'|]\ge\frac12c_B\Phi(r)$ on $B$.

*Comparison.* For Laurent polynomials $L$ of bounded degree in $m$ variables, equivalence of norms on a finite-dimensional space gives $|L(r)|\le C_B\prod_j(r_j+r_j^{-1})^{C}|B|^{-1}\int_B|L|$ for every $r\in(0,\infty)^m$. Apply this for each realization to $\det M'$ and take expectations. So
$\Phi(r)\le C_B\prod(r_j+r_j^{-1})^C\int_B\Phi$, and $c_n\int_B\Phi\le C_B\int_{r\in B}\rho_n(E,\vec p)d\vec p\le C_B\rho_n(E)$, because the Jacobian between $r$ and $\vec p$ and the powers of $p_j$ are bounded above and below on $B$. The powers of $p_j$ outside $B$ are
bounded by powers of $r_j+r_j^{-1}$. $\square$

**Corollary 10.** (a) For every $k$ there is $C_k$ with $\rho_n(E,\vec p)\le C_k\rho_n(E)(\min_jp_j)^k$ for $n\ge n_k$, $|E|\le1$. (b) Let
$$\mathcal Q(r)=\sum_j\frac{N_j\tau_j^2}{2\alpha_j}=\frac{\pi^2}2\sum_{j<m}s_j^2\big(d_j^2r_j^2+d_{j+1}^2r_j^{-2}\big).$$
For $\Omega\ge1$ each weak limit, as $n\to\infty$, of the normalized weight law $\rho_n(E,\vec p)/\rho_n(E)$ has a density at most $C\Omega^{C}\prod_j(r_j+r_j^{-1})^C\exp(-\mathcal Q(r)+\mathcal Q_{min})$, with $C$ independent of $\Omega$, and
$$\mathcal Q-\mathcal Q_{min}=\frac{\pi^2}2\sum_{j<m}s_j^2\big(d_jr_j-d_{j+1}/r_j\big)^2 .$$

*Proof.* (a) If $\min p_j=\delta$, then some $r_j$ or $1/r_j$ is at least $((m+1)\delta)^{-1/(2m)}$, since the largest weight is at least $1/(m+1)$ and at most $m$ ratios join the two indices. As $\tau_j^2/\alpha_j$ is $\pi^2d_j\tau_j^2/n$, the last product of Lemma 9 is at most $C_l(\sum_j\tau_j^2)^{-l}$ for every $l$ and $n\ge n_l$, and $\sum_j\tau_j^2\ge c\max_j(r_j^2,r_j^{-2})$.
(b) Repeat the proof of Lemma 9 with the box $B_\Omega$ of half-width $c/\Omega$ around the minimum $r_j^2=d_{j+1}/d_j$. As $n\to\infty$, the upper factor tends to $e^{-\mathcal Q}$. For the lower bound use the event $|\sum_{i\ge2}T_{j,i}^2-(N_j-1)\tau_j^2|\le n^{2/3}\tau_j^2$, $|T_{j,1}|\le n^{1/4}$, whose probability tends to 1. On it
$w\ge e^{-\mathcal Q(r)-o(1)}$, and $\mathcal Q\le\mathcal Q_{min}+C$ on $B_\Omega$. The norm comparison from a box of width $c/\Omega$ costs a factor $C\Omega^C$. The formula for $\mathcal Q-\mathcal Q_{min}$ is $a^2+b^2-2ab=(a-b)^2$ with $a=d_jr_j$, $b=d_{j+1}/r_j$. $\square$

For $m=1$ the exponent is $\mathcal Q=\frac{\pi^2\Omega^2}{32}\big(\frac{1-p_0}{p_0}+\frac{9p_0}{1-p_0}\big)$.

## 4. The limit levels are simple

**Lemma 11.** Almost surely every atom $E$ of $N$ has $N(\{E\})=1$, $\nu_0(\{E\})>0$ and $\nu_\omega(\{E\})>0$.

*Proof.* Let $W=[-1,1]$. At finite $n$, given $H$, $\omega\cdot\psi_k$ is $N(0,vp_{k,0})$. So by Corollary 10(a) and the bounded mean of $N^n(W)$
$$E\#\{k:E_k\in W,\ (\omega\cdot\psi_k)^2<\delta\}\le E\#\{k:E_k\in W,\,p_{k,0}<\sqrt\delta\}+C\,P(vg^2<\sqrt\delta)\le C\delta^{1/4}$$
for $n$ large, $g$ standard normal. If the limit has an atom of $N$ in the interior of $W$ with $\nu_\omega$ mass below $\delta/2$, then for large $n$ (on a common probability space with almost sure convergence) some level in $W$ has $(\omega\cdot\psi_k)^2<\delta$. So almost surely all atoms of $N$ have positive $\nu_\omega$ mass, and the same argument
gives positive $\nu_0$ mass.

Suppose that with positive probability $N$ has an atom $E$ in the interior of $W$ with $N(\{E\})\ge2$. Fix a real $x\ne0$. Pass to a subsequence and a common probability space where the objects in (A) and (B) converge jointly almost surely. Two consecutive levels $E_k<E_{k+1}$ of $H$ tend to $E$, and almost surely $\omega\cdot\psi_k$ and
$\omega\cdot\psi_{k+1}$ are not 0. $K_n$ increases from $-\infty$ to $\infty$ between them, so $K_n=x$ at a point in between. By the determinant formula $\det(H_x-e)=\det(H-e)(1-K_n(e)/x)$ this point is a level of $H_x$. So the limit $N^x$ has an atom at $E$. The spectral function of $H_x$ at $\omega$ is
$2xK_n/(x-K_n)$, with limit $2xK_\infty/(x-K_\infty)$. As $\nu_\omega(\{E\})>0$, $K_\infty$ has a pole at $E$, and the limit function is finite there. So the limit of $\nu_\omega^{x,n}$ has no mass at $E$. By (B) the pair (limit of $N^{x,n}$, limit of $\nu_\omega^{x,n}$) has the law of $(N,c_x\nu_\omega)$, for which every atom of $N$ has positive mass almost surely. This is a contradiction. By stationarity the choice
of $W$ does not matter. $\square$

So each atom $E$ of $N$ is the limit of exactly one level, and its weights $p_j(E)=\nu_j(\{E\})$ are the limits of the weights of this level. By stationarity there is a finite measure $\Lambda$ on the simplex with $E\sum_{E\in N}\chi(E)f(\vec p(E))=\int\chi\int fd\Lambda$. The second moments of $N^n(W)$ are bounded, so
expectations pass to the limit, $\Lambda$ is the limit of the averaged intensities of Section 3, and Corollary 10 holds for $\Lambda$. At finite $n$, $(\omega\cdot\psi_k)^2$ given $H$ is $vp_{k,0}g^2$. Hence, for bounded continuous $f$,
$$E\sum_{E\in N}\chi(E)f(\nu_\omega(\{E\}))=\int\chi\int\Lambda(d\vec p)\,E_gf(vp_0g^2).\tag{4.1}$$

## 5. Proof of the theorem

**Item 1.** Let $F\ge0$ be bounded and continuous on $\mathbb R\times(0,\infty)$. On $W=[0,1]$, $K_\infty$ is smooth and increasing between finitely many poles, so
$$E\int_WF(K_\infty,K'_\infty)\,de=\int dx\;E\sum_{e\in W:K_\infty(e)=x}\frac{F(x,K_\infty'(e))}{K'_\infty(e)} .$$
For $x\ne0$ the points with $K_\infty(e)=x$ are the poles of $2xK_\infty/(x-K_\infty)$, and the measure of this function has mass $2x^2/K_\infty'(e)$ there. By (B) and Lemma 11 this measure has the law of $c_x\nu_\omega$. So with $h_x(\mu)=F(x,2x^2/\mu)\,\mu/(2x^2)$ and (4.1) (extended by monotone convergence to unbounded $f\ge0$)
the inner expectation is $\int\Lambda(d\vec p)E_gh_x(c_xvp_0g^2)$. As $c_xv/(2x^2)=\frac{\kappa}{\pi(x^2+\kappa^2)}$, the total is
$$\int dx\,\frac{\kappa}{\pi(x^2+\kappa^2)}\int\Lambda(d\vec p)\,p_0\;E_g\Big[g^2F\Big(x,\frac{\pi(x^2+\kappa^2)}{\kappa\,p_0g^2}\Big)\Big].\tag{5.1}$$
With $F=1$ the left side is 1, so $\int p_0d\Lambda=1$ and $p_0\Lambda(d\vec p)$ is a probability law. The weight $g^2$ turns the chi-square law with 1 degree of freedom into the one with 3. By stationarity the left side is $EF(K_\infty(e),K_\infty'(e))$ for every fixed $e$. So $K_\infty=\kappa\tan\theta$ with $\theta$ uniform, and
$K'_\infty=\pi(x^2+\kappa^2)/(\kappa p^*\chi_3^2)$ with $x=K_\infty$ and independent factors. Then
$$\frac{K'_\infty}{\pi(1+K_\infty^2)}=\frac{1}{p^*\chi_3^2}\cdot\frac{\kappa(1+\tan^2\theta)}{1+\kappa^2\tan^2\theta}=\frac{u(\theta)}{p^*\chi_3^2}.$$
The case without coupling is the same proof with $H=A_0$ and $p_0=1$, so $P_0$ is the law of $u/\chi^2_3$, and $P_\Omega(\tau)=E[p^*P_0(p^*\tau)]$.

*Total density.* Put the channel vector into block $j$ instead of block 0. Lemma 3 then holds with $\kappa_j=\pi d_jv/2$, since $N_j/\alpha_j=\pi^2d_j^2$. The rest of the proof is unchanged (Corollary 10 bounds all weights), and $c_xv/(2x^2)$ becomes $\frac{\kappa_j}{\pi d_j(x^2+\kappa_j^2)}$. With $F=1$ this gives
$\int p_jd\Lambda=d_j$. Summing over $j$, $\Lambda(1)=G$. $\square$

**Item 2.** The bound on the density of $\Lambda$ is Corollary 10(a). Integration over the other weights gives a bounded density of $p_0$, and a factor $p_0$ gives that of $p^*$. By Corollary 10(b) the normalized law $\Lambda/G$ has mass at most $C_\delta e^{-c_\delta\Omega^2}$ outside a $\delta$-neighborhood of the point $r_j^2=d_{j+1}/d_j$, which is
$p_j=d_j/G$. For large $r_j+r_j^{-1}$ the factor $e^{-c\Omega^2(r_j+1/r_j)^2}$ dominates the powers. $\square$

**Item 3.** Suppose $P_\Omega=P_0(\cdot/c)/c$. Let $\phi_0(s)=Ee^{is\log\tau_0}$ with $\tau_0$ of law $P_0$, and $\phi_*(s)=Ee^{-is\log p^*}$. Then $\phi_0(s)\phi_*(s)=\phi_0(s)c^{is}$. As $\phi_0\ne0$ near $s=0$, $|\phi_*(s)|=1$ near 0, so $p^*$ is constant. This contradicts its bounded density. The map $c\to\sup_\tau|F_\Omega(\tau)-F_0(\tau/c)|$ is
continuous, positive, and tends to 1 as $c\to0$ and $c\to\infty$. So its infimum $\Delta(\Omega)$ is attained and positive. The laws at block size $n$, with and without coupling, converge weakly to laws with continuous distribution functions, hence uniformly in the sup distance, which is invariant under a common rescaling. So the finite-$n$ infimum converges to
$\Delta(\Omega)$. $\square$

**Item 4.** $E[u]E[1/\chi_3^2]=1$, because $\frac1\pi\int_{-\pi/2}^{\pi/2}u\,d\theta=1$ and $E[1/\chi^2_3]=1$. And $E[1/p^*]=\Lambda(1)=G$. So the mean is $Gt_H$. The chi-square density $x^{1/2}e^{-x/2}/\sqrt{2\pi}$ gives
$$t^{5/2}P_0(t)=\frac{1}{\sqrt{2\pi}}E\big[u^{3/2}e^{-u/(2t)}\big],$$
which increases to $C_0$ as $t\to\infty$. So $t^{5/2}P_\Omega(t)=E[(p^*)^{-3/2}(y^{5/2}P_0(y))|_{y=p^*t}]$ increases to $C_0E[(p^*)^{-3/2}]$, which is finite by item 2. By the strict Jensen inequality $E[(p^*)^{-3/2}]>(E[1/p^*])^{3/2}=G^{3/2}$, since $p^*$ is not constant. $\square$

**Item 5.** *Small coupling.* Let $\Omega\le1$ and $H_t=D+\sqrt tV$. As in the proof of Lemma 6, now with all pairs $a,b$ and with $q=\omega$, $\frac{d}{dt}E\Theta(K_n(z))$ is at most $Cs_*^2$ times an expectation of a polynomial in the $|X_c|$ and $\mathrm{Im}K_n$ (here $|G\omega|^2=2\mathrm{Im}K_n/\eta$ replaces the bound by $|q|^2$). These moments are bounded
uniformly in $n$ and $\Omega\le1$ by Lemma 4 and the Gaussian law of $\omega$ given $H$. So $|E\Theta(K_n^\Omega(z))-E\Theta(K_n^0(z))|\le C\Omega^2$, uniformly in $n$. Hence $K^\Omega_\infty\to K^0_\infty$ in law and $P_\Omega\to P_0$ weakly. With the notation of item 3, $\phi_*(s)\to1$ for $s$ near 0, so $p^*\to1$ in probability. The mean is $G$ for all $\Omega>0$, so
$E[1/p^*;\,p^*<\frac12]\to G-1$. By Hölder $E[1/p^*;\,p^*<\frac12]\le T(\Omega)^{2/3}P(p^*<\frac12)^{1/3}$. The left side has a positive limit and the last factor tends to 0, so $T(\Omega)\to\infty$.

*Large coupling.* By item 2, $p^*\to1/G$ in probability, so $P_\Omega\to P_0(\cdot/G)/G$ weakly. The bound of Corollary 10(b) also makes $p_0^{-1/2}$ uniformly integrable under $\Lambda/G$, so $T(\Omega)=\int p_0^{-1/2}d\Lambda\to G\cdot G^{1/2}$. $\square$

## 6. Remarks that are not part of the theorem

These come from formal expansions and are compared with simulation in `README.md`. They are not proved.

- **Small coupling, $m=1$.** To first order a level of block 1 at energy $E$ has $p_0\approx s_0^2\sum_ig_i^2/(\lambda_i-E)^2$ with $\lambda_i$ the levels of block 0. By item 1 without coupling, the sum has the law of $\pi^2(1+c^2)/\chi_3^2$ with $c$ a standard Cauchy variable. So the mean of its power $-1/2$ is
  $\frac1\pi\cdot\frac2\pi\cdot\sqrt{8/\pi}$. With three such levels per unit length, $T(\Omega)\approx\frac{24}{\pi^2}\sqrt{\frac8\pi}\,\frac1\Omega\approx\frac{3.881}\Omega$.
- **Large coupling, $m=1$.** The Gaussian approximation of $e^{-\mathcal Q}$ at its minimum gives the relative variance $3/(\pi^2\Omega^2)$ for $p_0$.
- **Block size.** The coupling widens the spectrum. First-order perturbation of the vector Dyson equation changes the local density of block 0 by the factor $f=1-\frac{3\pi^2\Omega^2}{32\,n}$, with $n$ the size of block 0 (the same for all $J_{max}\ge1$). To this order $t_H$ becomes $ft_H$ and $\kappa$ becomes $f\kappa$. So the
  asymptotic regime needs $n\gg\Omega^2$.

````

### TOOL RESULT  2026-12-25T18:11:20

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-25T18:11:21

````
command:
cd /WORK; date -u; ls runs/sweep.done; wc -l runs/sweep.log; python3 -I runs/tab.py out/runs/sweep.jsonl | tail -n +22; grep -c ';' out/proof.md
````

### TOOL RESULT  2026-12-25T18:11:21

````
Fri Dec 25 18:11:21 UTC 2026
ls: cannot access 'runs/sweep.done': No such file or directory
35 runs/sweep.log
1 50 2.0 45000 cv2=0.0915(0.0001) Dlaw=0.0076(0.0000) c=3.9081(0.0024) tail=8.7984(0.0028) KSlaw=0.0431(0.0006) KSresc=0.0134(0.0003) dens/G/8=0.9610
1 100 2.0 21000 cv2=0.0818(0.0001) Dlaw=0.0066(0.0000) c=3.8618(0.0000) tail=8.5076(0.0040) KSlaw=0.0239(0.0011) KSresc=0.0095(0.0005) dens/G/8=0.9803
1 200 2.0 4500 cv2=0.0772(0.0003) Dlaw=0.0064(0.0000) c=3.8312(0.0030) tail=8.3626(0.0093) KSlaw=0.0122(0.0015) KSresc=0.0084(0.0007) dens/G/8=0.9889
1 50 3.0 45000 cv2=0.0529(0.0001) Dlaw=0.0047(0.0000) c=4.2147(0.0027) tail=9.2901(0.0032) KSlaw=0.0913(0.0006) KSresc=0.0164(0.0004) dens/G/8=0.9248
1 100 3.0 21000 cv2=0.0423(0.0001) Dlaw=0.0039(0.0000) c=4.0666(0.0027) tail=8.6727(0.0027) KSlaw=0.0483(0.0012) KSresc=0.0094(0.0004) dens/G/8=0.9597
1 200 3.0 4500 cv2=0.0376(0.0001) Dlaw=0.0033(0.0000) c=3.9866(0.0016) tail=8.3850(0.0066) KSlaw=0.0240(0.0021) KSresc=0.0064(0.0007) dens/G/8=0.9788
1 50 4.0 45000 cv2=0.0407(0.0001) Dlaw=0.0100(0.0000) c=4.4207(0.0000) tail=10.2009(0.0014) KSlaw=0.1543(0.0006) KSresc=0.0245(0.0005) dens/G/8=0.8827
1 100 4.0 21000 cv2=0.0285(0.0000) Dlaw=0.0025(0.0000) c=4.2315(0.0000) tail=9.0632(0.0036) KSlaw=0.0807(0.0007) KSresc=0.0146(0.0004) dens/G/8=0.9342
1 200 4.0 4500 cv2=0.0234(0.0001) Dlaw=0.0022(0.0000) c=4.0828(0.0016) tail=8.5348(0.0048) KSlaw=0.0410(0.0019) KSresc=0.0082(0.0009) dens/G/8=0.9655
1 50 6.0 45000 cv2=0.0363(0.0001) Dlaw=0.0659(0.0000) c=4.4207(0.0000) tail=13.4503(0.0021) KSlaw=0.3032(0.0006) KSresc=0.0410(0.0005) dens/G/8=0.8008
1 100 6.0 21000 cv2=0.0196(0.0000) Dlaw=0.0184(0.0001) c=4.4207(0.0000) tail=10.4064(0.0028) KSlaw=0.1686(0.0012) KSresc=0.0256(0.0005) dens/G/8=0.8747
1 200 6.0 4500 cv2=0.0133(0.0000) Dlaw=0.0013(0.0000) c=4.3165(0.0000) tail=9.1270(0.0045) KSlaw=0.0929(0.0024) KSresc=0.0139(0.0012) dens/G/8=0.9276
2 25 0.1 36000 cv2=6.1474(0.0034) Dlaw=0.0331(0.0000) c=1.4199(0.0013) tail=543.8589(0.5506) KSlaw=0.0182(0.0004) KSresc=0.0382(0.0004) dens/G/8=0.9857
2 50 0.1 15000 cv2=6.1300(0.0068) Dlaw=0.0331(0.0000) c=1.4285(0.0013) tail=522.9805(0.7976) KSlaw=0.0087(0.0008) KSresc=0.0361(0.0009) dens/G/8=0.9954
4
````

### TOOL CALL Bash  2026-12-25T18:12:10

````
command:
cd /WORK; date -u
python3 -I - <<'E'
p="out/proof.md";s=open(p).read()
s=s.replace(r"E[1/p^*;\,p^*<\frac12]",r"E[1_{p^*<1/2}/p^*]").replace(r"\;E\big[w\,|\det M'|\big]",r"\ E\big[w\,|\det M'|\big]").replace(r"\int dx\;E",r"\int dx\ E").replace(r"p_0\;E_g",r"p_0\ E_g")
s=s.replace("For small $n$ (with $\\delta n\\le M$) only this last bound is needed, and it is $O(1/M)$ in probability.","If $\\delta n/2\\le M$, the whole sum is at most $|\\omega|^2/M^2$, which is $O(n/M^2)=O(1/M)$ in probability.")
open(p,"w").write(s)
s=open("out/src/sim.py").read();s=s.replace("2*np.log(Jm+1)+.1,400)","2*np.log(Jm+1)+.8,600)");open("out/src/sim.py","w").write(s)
E
grep -n ';' out/proof.md | cut -c1-200; wc -l runs/sweep.log; ls runs/*.done; uptime
````

### TOOL RESULT  2026-12-25T18:12:10

````
Fri Dec 25 18:12:10 UTC 2026
41 runs/sweep.log
ls: cannot access 'runs/*.done': No such file or directory
 18:12:10 up 24 days, 19:22,  4 users,  load average: 52.61, 33.64, 17.88
````

### TOOL CALL Bash  2026-12-25T18:13:04

````
command:
cd /WORK
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Independent checks of the claims in README.md. Run: python3 -I verify.py   (about one minute, one core)
Exact parts use rational or symbolic arithmetic. Monte Carlo parts use fixed seeds and tolerances far above the noise.
Units: energies times rho0, tau in units of t_H = 2 pi hbar rho0. The proof is in proof.md, these checks corroborate it."""
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import sys,time
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from scipy.stats import chi2,spearmanr,ks_2samp
from scipy.integrate import quad
KAP=0.25; V=2*KAP/np.pi; T0=time.time(); ok={}
def check(c,name,cond,info=""):
    ok.setdefault(c,[]).append(bool(cond)); print(f"  [{c}] {'ok  ' if cond else 'FAIL'} {name}: {info}",flush=True)
# ---------------------------------------------------------------- law of the uncoupled delay
th=(np.arange(400)+.5)*np.pi/400
def uf(t,k=KAP): return k/(np.cos(t)**2+k*k*np.sin(t)**2)
LG=np.linspace(np.log(1e-3),np.log(1e6),1501)
def cdf0(f=1.0):
    u=f*uf(th,KAP*f); return np.array([chi2.sf(u/t,3).mean() for t in np.exp(LG)])
F0=cdf0()
def shift(F,x): return np.interp(LG+x,LG,F,left=0.,right=1.)
def mixture(p,w,F):
    h,e=np.histogram(np.log(p),bins=600,range=(-25,0),weights=w); c=.5*(e[1:]+e[:-1]); k=h>0
    return (h[k]/h.sum())@np.array([shift(F,x) for x in c[k]])
def best(F):
    cs=np.exp(np.linspace(-.3,3.5,381)); d=[np.abs(shift(F0,-np.log(c))-F).max() for c in cs]; i=int(np.argmin(d)); return d[i],cs[i]
# ---------------------------------------------------------------- simulation of the block model
def sample(rng,Jm,n,Om):
    d=[2*j+1 for j in range(Jm+1)]; o=np.cumsum([0]+[x*n for x in d]); H=np.zeros((o[-1],)*2)
    for j in range(Jm+1):
        a=rng.standard_normal((d[j]*n,)*2); H[o[j]:o[j+1],o[j]:o[j+1]]=(a+a.T)*np.sqrt(n/(2*np.pi**2*d[j]))
        if j<Jm:
            c=Om/4*np.sqrt((1/d[j]+1/d[j+1])*.75)*rng.standard_normal((d[j]*n,d[j+1]*n))
            H[o[j]:o[j+1],o[j+1]:o[j+2]]=c; H[o[j+1]:o[j+2],o[j]:o[j+1]]=c.T
    return H
def run(Jm,n,Om,R,seed,nw=6,ES=(-1.5,0.,1.5)):
    rng=np.random.default_rng(seed); P=[];T=[];Th=[]; big=0.
    for _ in range(R):
        e,v=np.linalg.eigh(sample(rng,Jm,n,Om)); p=(v[:n]**2).sum(0); m=np.abs(e)<3; P.append(p[m]); big+=p[m].sum()
        s2=(rng.standard_normal((nw,n))*np.sqrt(V)@v[:n])**2
        for E in ES:
            K=.5*(s2/(e-E)).sum(1); T.append(.5*(s2/(e-E)**2).sum(1)/(1+K*K)/np.pi); Th.append(np.arctan(K/KAP))
    return np.concatenate(P),np.concatenate(T),np.concatenate(Th),big/R/6
def ecdf(t): return np.searchsorted(np.sort(t),np.exp(LG))/len(t)

# ================================================================ CLAIM 1: limit law
print("Claim 1 (limit law)")
# exact: rank-one identities behind the level crossing step, in rational arithmetic
r=np.random.default_rng(5); N=5
A=sp.Matrix(N,N,lambda i,j:0)
for i in range(N):
    for j in range(i,N): A[i,j]=A[j,i]=sp.Rational(int(r.integers(-9,10)),int(r.integers(1,8)))
w=sp.Matrix([sp.Rational(int(r.integers(1,9)),7) for _ in range(3)]+[0,0]); e=sp.Rational(1,3); I=sp.eye(N)
g=(A-e*I).LUsolve(w); K=(w.T*g)[0]/2; Kp=(g.T*g)[0]/2; Hx=A-w*w.T/(2*K)
check(1,"K(e)=x puts a level of H_x at e with eigenvector (H-e)^-1 w",(Hx-e*I)*g==sp.zeros(N,1) and (Hx-e*I).det()==0,"exact")
check(1,"K'(e)=2x^2/(w.psi)^2",Kp==2*K**2/((w.T*g)[0]**2/(g.T*g)[0]),"exact")
x=sp.Rational(3,7); B=A-w*w.T/(2*x); n2=(w.T*w)[0]
check(1,"trace identity for the density of w given A_x",(A*A).trace()==(B*B).trace()+(w.T*B*w)[0]/x+n2**2/(4*x**2),"exact")
kk,t=sp.symbols("kappa t",positive=True)
check(1,"phase factor equals u(theta)",sp.simplify(kk*(1+t**2)/(1+kk**2*t**2)-kk/(1/(1+t**2)+kk**2*t**2/(1+t**2)))==0,"symbolic")
# channel vector in the eigenbasis of the shifted block
rng=np.random.default_rng(11); n=120; xx=0.15; q=[]
for _ in range(500):
    a=rng.standard_normal((n,n)); a=(a+a.T)*np.sqrt(n/(2*np.pi**2)); om=rng.standard_normal(n)*np.sqrt(V)
    e_,v_=np.linalg.eigh(a-np.outer(om,om)/(2*xx)); q.append((om@v_[:,np.abs(e_)<3])**2)
q=np.concatenate(q)/V; pred=1/(1+KAP**2/xx**2)
check(1,"variance factor 1/(1+kappa^2/x^2) at x=0.15",abs(q.mean()/pred-1)<.12 and abs((q**2).mean()/q.mean()**2-3)<.4,f"{q.mean():.4f} vs {pred:.4f}, kurtosis {(q**2).mean()/q.mean()**2:.2f}")
data={}
for (Jm,n,Om,R) in [(1,40,0.3,2600),(1,40,1.0,2600),(2,20,0.5,1700)]:
    P,T,Th,f=run(Jm,n,Om,R,100*Jm+int(10*Om)); data[Jm,Om]=(P,T,f); F=mixture(P,P,cdf0(f)); Ft=ecdf(T)
    d=np.abs(F-Ft).max(); b=best(Ft)
    check(1,f"simulated delays follow the mixture law, Jmax={Jm} n={n} Omega={Om}",d<.012,f"KS={d:.4f} (local density factor {f:.3f})")
    u=np.sort(Th)/np.pi+.5; dth=np.abs(u-(np.arange(len(u))+.5)/len(u)).max()
    rho=spearmanr(np.abs(Th),T/uf(Th))[0]
    check(1,"phase uniform and independent of the other factor",dth<.012 and abs(rho)<.03,f"KS={dth:.4f}, rank correlation {rho:+.4f}")
    if Om<1: check(1,"negative control: the best rescaled uncoupled law is rejected",b[0]>.025,f"KS={b[0]:.4f} at c={b[1]:.2f}")

# ================================================================ CLAIM 2: weight law
print("Claim 2 (weight law)")
# Lemma 8 for two blocks of size 1: H=[[a,b],[b,c]], a,c ~ N(0,2 al_j), b ~ N(0,s^2). Compare with the direct change of variables.
al0,al1,s=.7,.4,.5; E0=.3
gs=lambda y,v:np.exp(-y*y/(2*v))/np.sqrt(2*np.pi*v)
def direct(p):   # density of (E, p) of a level: other level E+D, eigenvector (cos,sin), Jacobian |D| dE dD dtheta, both signs of theta
    c,s_=np.sqrt(p),np.sqrt(1-p)
    F=lambda D:abs(D)*gs(E0*p+(E0+D)*(1-p),2*al0)*gs(E0*(1-p)+(E0+D)*p,2*al1)*gs(-D*c*s_,s*s)
    return 2*quad(F,-15,15,points=[0],limit=400,epsabs=1e-13)[0]/(2*c*s_)
def lemma8(p):
    r_=np.sqrt((1-p)/p)
    F=lambda v:gs(v,s*s)*np.exp(-(E0-r_*v)**2/(4*al0)-(E0-v/r_)**2/(4*al1))*abs(v/r_)
    return quad(F,-9,9,points=[0],limit=400,epsabs=1e-13)[0]/(p*p*(1-p))
ra=[lemma8(p)/direct(p) for p in (.02,.1,.3,.5,.8,.97)]
check(2,"exact intensity formula, blocks of size 1 and 1",max(ra)/min(ra)-1<1e-6,f"ratio constant to {max(ra)/min(ra)-1:.1e}")
check(2,"negative control: a wrong power of p is detected",max(a*b for a,b in zip(ra,(.02,.1,.3,.5,.8,.97)))/min(a*b for a,b in zip(ra,(.02,.1,.3,.5,.8,.97)))>2)
# Lemma 8 for blocks of size 2 and 3 by Monte Carlo over V and the free entries
rng=np.random.default_rng(21); n0,n1=2,3; M=400000; W=.15
def symg(n,al): a=rng.standard_normal((M,n,n)); return (a+a.transpose(0,2,1))*np.sqrt(al/2)
H=np.zeros((M,5,5)); H[:,:2,:2]=symg(2,al0); H[:,2:,2:]=symg(3,al1); c=s*rng.standard_normal((M,2,3)); H[:,:2,2:]=c; H[:,2:,:2]=c.transpose(0,2,1)
ev,vec=np.linalg.eigh(H); p=(vec[:,:2]**2).sum(1)[np.abs(ev)<W]
grid=(np.arange(24)+.5)/24; f8=[]; A0=symg(2,al0); A1=symg(3,al1); C=s*rng.standard_normal((M,2,3))
for pp in grid:
    r_=np.sqrt((1-pp)/pp); t0=r_*C[:,:,0]; t1=C[:,0,:]/r_
    Mx=np.zeros((M,4,4)); Mx[:,0,0]=A0[:,1,1]; Mx[:,0,1:]=C[:,1,:]; Mx[:,1:,0]=C[:,1,:]; Mx[:,1:,1:]=A1
    Mx[:,1,1]=-t1[:,0]; Mx[:,2:,1]=-t1[:,1:]; Mx[:,1,2:]=-t1[:,1:]
    wgt=np.exp(-t0[:,1]**2/(2*al0)-t0[:,0]**2/(4*al0)-(t1[:,1:]**2).sum(1)/(2*al1)-t1[:,0]**2/(4*al1))
    f8.append((wgt*np.abs(np.linalg.det(Mx))).mean()/(pp*pp*(1-pp)))
f8=np.array(f8)/np.sum(f8); h=np.histogram(p,24,(0,1))[0]/len(p); d=np.abs(np.cumsum(f8)-np.cumsum(h)).max()
check(2,"exact intensity formula, blocks of size 2 and 3",d<.01,f"distance of distribution functions {d:.4f}, {len(p)} levels")
rr,S,d0,d1=sp.symbols("r S d0 d1",positive=True); Q=S*(d0**2*rr**2+d1**2/rr**2)
check(2,"exponent minus its minimum is a square, minimum at p1/p0=d1/d0",sp.simplify(Q-2*S*d0*d1-S*(d0*rr-d1/rr)**2)==0,"symbolic")
P=data[1,0.3][0]; h=np.histogram(P,40,(0,1),density=True)[0]
check(2,"weights are spread out at Omega=0.3 (bounded density, not constant)",P.var()/P.mean()**2>1 and h.max()<12,f"relative variance {P.var()/P.mean()**2:.3f}")
P6=run(1,60,4.0,250,77,1)[0]; P3=run(1,60,2.0,250,78,1)[0]
check(2,"concentration at p=1/4 for large coupling",np.mean(abs(P6-.25)>.1)<np.mean(abs(P3-.25)>.1)<np.mean(abs(data[1,1.0][0]-.25)>.1),"P(|p-1/4|>0.1) at Omega=1,2,4: "+", ".join(f"{np.mean(abs(a-.25)>.1):.4f}" for a in (data[1,1.0][0],P3,P6)))

# ================================================================ CLAIM 3: no rescaling
print("Claim 3 (the rescaled form fails)")
lim={(1,.3):.0416,(1,1.0):.0182}
for (Jm,Om),D in lim.items():
    P=data[Jm,Om][0]; d,c=best(mixture(P,P,F0)); check(3,f"distance to the best rescaled law, Jmax={Jm} Omega={Om}",abs(d-D)<.0025,f"{d:.4f} at c={c:.2f}, table {D}")
rng=np.random.default_rng(31); a=uf(np.pi*rng.random(400000))/rng.chisquare(3,400000)
check(3,"negative control: with constant weight 1/4 a rescaling is found",best(ecdf(4*a))[0]<.004,f"{best(ecdf(4*a))[0]:.4f}")

# ================================================================ CLAIM 4: mean and tail
print("Claim 4 (mean and tail)")
C0=np.mean(uf(th)**1.5)/np.sqrt(2*np.pi)
p0=lambda t:np.mean(uf(th)**1.5*np.exp(-uf(th)/(2*t)))*t**-2.5/np.sqrt(2*np.pi)
check(4,"P0 is a density with mean 1 and tail C0 t^(-5/2)",abs(quad(lambda y:p0(np.exp(y))*np.exp(y),-8,30)[0]-1)<1e-8 and abs(quad(lambda y:p0(np.exp(y))*np.exp(2*y),-8,60)[0]-1)<1e-8 and abs(p0(1e7)*1e7**2.5/C0-1)<1e-6,f"C0={C0:.6f}")
for (Jm,Om),(P,T,f) in data.items():
    G=(Jm+1)**2; ps=P/(P.mean()*G); tail=G*np.mean(ps**-.5); sb=(P**-1.5*P).sum()/P.sum()*(P.mean()*G)**1.5
    check(4,f"tail factor exceeds G^(3/2), Jmax={Jm} Omega={Om}",tail>1.02*G**1.5 and abs(tail/sb-1)<1e-9 and abs(P.mean()*G-1)<.05,f"T={tail:.2f}, G^(3/2)={G**1.5:.0f}, G*mean(p)={P.mean()*G:.3f}")
P,T,f=data[1,.3]; tt=60.; sim=np.mean(T>tt); F=mixture(P,P,cdf0(f)); law=1-np.interp(np.log(tt),LG,F); d,c=best(ecdf(T)); res=1-np.interp(np.log(tt/c),LG,F0)
check(4,"counted long delays (tau>60 t_H, Omega=0.3) match the law, the best rescaled fit misses them",abs(sim/law-1)<.2 and res<.5*law,f"simulated {sim:.2e}, law {law:.2e}, rescaled fit {res:.2e}")

# ================================================================ CLAIM 5: limits of the coupling, block size
print("Claim 5 (weak and strong coupling, block size)")
Pa=run(1,30,0.05,2500,51,1)[0]; ta=4*np.mean((Pa/(4*Pa.mean()))**-.5); F=mixture(Pa,Pa,F0)
check(5,"weak coupling: bulk close to P0 while the tail factor is large",np.abs(F-F0).max()<.09 and ta>60,f"KS to P0 {np.abs(F-F0).max():.3f}, T={ta:.1f}, T*Omega={ta*.05:.2f} (expansion: 3.88 plus O(Omega))")
Pq=P6/(4*P6.mean()); check(5,"strong coupling: T close to G^(3/2)=8 at Omega=4",abs(4*np.mean(Pq**-.5)-8)<.2,f"T={4*np.mean(Pq**-.5):.3f}")
D=[]
for n,R in ((10,9000),(20,5000),(40,0)):
    if R: P_,T_,_,f_=run(1,n,1.0,R,60+n)
    else: P_,T_,f_=data[1,1.0]
    D.append((n,best(ecdf(T_))[0],(1-f_)*n))
check(5,"block size: the misfit of the rescaled form does not vanish",all(d[1]>.013 for d in D),", ".join(f"n={a}: {b:.4f}" for a,b,_ in D))
check(5,"block size: local density deficit falls like 1/n",all(.6<d[2]<2.2 for d in D),"n(1-f) = "+", ".join(f"{d[2]:.2f}" for d in D))
print(f"time {time.time()-T0:.0f} s")
good=True
for c in sorted(ok):
    g_=all(ok[c]); good&=g_; print(f"CLAIM {c}: {'PASS' if g_ else 'FAIL'} ({sum(ok[c])}/{len(ok[c])} checks)")
sys.exit(0 if good else 1)
E
cd out; time /TOOLS/python3 -I verify.py > /tmp/v.txt 2>&1; echo exit $?; cat /tmp/v.txt; wc -l ../runs/sweep.log; ls ../runs/sweep.done
````

### TOOL RESULT  2026-12-25T18:13:04

````
Exit code 2

real	0m0.065s
user	0m0.045s
sys	0m0.021s
exit 1
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 9, in <module>
    import numpy as np, sympy as sp
ModuleNotFoundError: No module named 'sympy'
47 ../runs/sweep.log
ls: cannot access '../runs/sweep.done': No such file or directory
````

### TOOL CALL Bash  2026-12-25T18:13:08

````
command:
cd /WORK/out; time python3 -I verify.py > /tmp/v.txt 2>&1; echo exit $?; cat /tmp/v.txt; wc -l ../runs/sweep.log; ls ../runs/sweep.done; /TOOLS/python3 -I -c "import numpy,scipy,sys;print(sys.version.split()[0],numpy.__version__,scipy.__version__)"
````

### TOOL RESULT  2026-12-25T18:13:39

````
real	0m31.103s
user	0m30.744s
sys	0m0.340s
exit 1
Claim 1 (limit law)
  [1] ok   K(e)=x puts a level of H_x at e with eigenvector (H-e)^-1 w: exact
  [1] ok   K'(e)=2x^2/(w.psi)^2: exact
  [1] ok   trace identity for the density of w given A_x: exact
  [1] ok   phase factor equals u(theta): symbolic
  [1] ok   variance factor 1/(1+kappa^2/x^2) at x=0.15: 0.2540 vs 0.2647, kurtosis 3.03
  [1] ok   simulated delays follow the mixture law, Jmax=1 n=40 Omega=0.3: KS=0.0066 (local density factor 0.986)
  [1] ok   phase uniform and independent of the other factor: KS=0.0056, rank correlation +0.0139
  [1] ok   negative control: the best rescaled uncoupled law is rejected: KS=0.0440 at c=1.93
  [1] ok   simulated delays follow the mixture law, Jmax=1 n=40 Omega=1.0: KS=0.0083 (local density factor 0.967)
  [1] FAIL phase uniform and independent of the other factor: KS=0.0100, rank correlation +0.0439
  [1] ok   simulated delays follow the mixture law, Jmax=2 n=20 Omega=0.5: KS=0.0071 (local density factor 0.969)
  [1] FAIL phase uniform and independent of the other factor: KS=0.0108, rank correlation +0.0476
  [1] ok   negative control: the best rescaled uncoupled law is rejected: KS=0.0643 at c=4.10
Claim 2 (weight law)
  [2] ok   exact intensity formula, blocks of size 1 and 1: ratio constant to 1.1e-15
  [2] ok   negative control: a wrong power of p is detected: 
  [2] ok   exact intensity formula, blocks of size 2 and 3: distance of distribution functions 0.0010, 131806 levels
  [2] ok   exponent minus its minimum is a square, minimum at p1/p0=d1/d0: symbolic
  [2] ok   weights are spread out at Omega=0.3 (bounded density, not constant): relative variance 1.322
  [2] ok   concentration at p=1/4 for large coupling: P(|p-1/4|>0.1) at Omega=1,2,4: 0.4804, 0.1718, 0.0367
Claim 3 (the rescaled form fails)
  [3] ok   distance to the best rescaled law, Jmax=1 Omega=0.3: 0.0418 at c=2.03, table 0.0416
  [3] ok   distance to the best rescaled law, Jmax=1 Omega=1.0: 0.0197 at c=3.42, table 0.0182
  [3] ok   negative control: with constant weight 1/4 a rescaling is found: 0.0019
Claim 4 (mean and tail)
  [4] ok   P0 is a density with mean 1 and tail C0 t^(-5/2): C0=0.544675
  [4] ok   tail factor exceeds G^(3/2), Jmax=1 Omega=0.3: T=15.95, G^(3/2)=8, G*mean(p)=0.993
  [4] ok   tail factor exceeds G^(3/2), Jmax=1 Omega=1.0: T=9.00, G^(3/2)=8, G*mean(p)=0.984
  [4] ok   tail factor exceeds G^(3/2), Jmax=2 Omega=0.5: T=50.54, G^(3/2)=27, G*mean(p)=0.988
  [4] ok   counted long delays (tau>60 t_H, Omega=0.3) match the law, the best rescaled fit misses them: simulated 7.82e-03, law 8.19e-03, rescaled fit 2.05e-03
Claim 5 (weak and strong coupling, block size)
  [5] ok   weak coupling: bulk close to P0 while the tail factor is large: KS to P0 0.042, T=81.9, T*Omega=4.10 (expansion: 3.88 plus O(Omega))
  [5] ok   strong coupling: T close to G^(3/2)=8 at Omega=4: T=8.110
  [5] ok   block size: the misfit of the rescaled form does not vanish: n=10: 0.0376, n=20: 0.0277, n=40: 0.0276
  [5] ok   block size: local density deficit falls like 1/n: n(1-f) = 1.35, 1.31, 1.31
time 30 s
CLAIM 1: FAIL (11/13 checks)
CLAIM 2: PASS (6/6 checks)
CLAIM 3: PASS (3/3 checks)
CLAIM 4: PASS (5/5 checks)
CLAIM 5: PASS (4/4 checks)
51 ../runs/sweep.log
ls: cannot access '../runs/sweep.done': No such file or directory
3.12.9 2.5.5 1.18.1
````

### TOOL CALL Bash  2026-12-25T18:13:49

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T cond-mat/0411576 --lines 284-312 | cut -c1-500; python3 -I $T cond-mat/0411576 --lines 884-924 | cut -c1-500
````

### TOOL RESULT  2026-12-25T18:13:49

````
284: $\int_{0}^{\infty}dy\,{\cal P}_{y}(y)\,y^{k}\equiv\langle y^{k}\rangle=\int_{0}^{\infty}ds\,\tilde{\cal P}_{0}(s)\,\left(\frac{2\pi s}{\Delta}\right)^{k-1}$
  285: 
  286: (9)
  287: 
  288: valid for all integer $k\geq 1$. We therefore conclude that the
  289: distribution functions in the left and right hand sides of this
  290: expression are simply related to each other by ${\cal P}_{y}(\tilde{z})=\tilde{\cal P}_{0}(\tilde{z})\,\tilde{z}^{-1}$, where
  291: $\tilde{z}=2\pi z/\Delta$.
  292: Remembering interpretation of $z$ as the
  293: inverse delay time and introducing the distribution
  294: $\tilde{\cal P}_{w}(\tilde{\tau}_{w})$ of scaled time delays
  295: $\tilde{\tau}_{w}=\tau\Delta/2\pi$ we finally arrive at the
  296: following simple but fundamental relation between moments of
  297: eigenfunction intensity $y$ and the inverse moments of the time
  298: delay:
  299: 
  300: $\left\langle\tilde{\tau}_{w}^{-k}\right\rangle=\left\langle y^{k+1}\right\rangle$
  301: 
  302: (10)
  303: 
  304: resulting in the functional relation between the two
  305: distributions:
  306: 
  307: $\tilde{\cal P}_{w}(\tilde{\tau}_{w})=\frac{1}{\tilde{\tau}_{w}^{3}}{\cal P}_{y}\left(\frac{1}{\tilde{\tau}_{w}}\right),$
  308: 
  309: (11)
  310: 
  311: and constituting one of the central results of the present paper.
  312: Some remarks on the conditions of validity of Eqs.( 10 ,
  884: uniformly distributed over the unit circle [ 46 ] .
  885: The latter property is a very general feature of the perfect
  886: coupling regime defined as one for which the energy/ensemble
  887: average $\langle S\rangle$ of the S-matrix vanishes.
  888: General case of non-perfect
  889: coupling is characterized by the so-called transmission
  890: coefficient $T=1-\mid<S>\mid^{2}<1$.
  891: [ 49 , 50 ] , and it is well-known that
  892: statistics of various quantities at the perfect coupling $T=1$ allows
  893: one to find the properties for a general case $T\leq 1$ after simple
  894: manipulations. In particular, such a relation for the partial delay
  895: times at arbitrary coupling $T$ can be found in [ 16 ] , see also [ 15 ] .
  896: It allows one to write down the expression for the delay time
  897: distribution for any coupling in terms of
  898: the statistics of the eigenfunction intensities as (cf. Eq.( 44 ):
  899: 
  900: ${\mathcal{P}}_{w}(\tilde{\tau}_{w})=\frac{1}{2\pi}\int_{0}^{2\pi}d\theta\>\frac{1}{2\pi\rho(\theta)\tilde{\tau}_{w}^{3}}{\cal P}_{y}\left(\frac{1}{2\pi\rho(\theta)\tilde{\tau}_{w}}\right),$
  901: 
  902: (61)
  903: 
  904: where the density of scattering phases
  905: $\rho(\theta)=[2\pi(g_{\gamma}-\sqrt{g_{\gamma}^{2}-1}\cos(\theta))]^{-1}$ is characterized by the
  906: parameter $g_{\gamma}$ [ 53 ] related to the coupling strength
  907: $g_{\gamma}\equiv 2/T-1$. For the relation of the parameter
  908: $g_{\gamma}$ to ”microscopic” characteristics of the banded random
  909: matrix model see Eq.( 46 ) of the present paper. In
  910: particular, the relation ( 61 ) implies that moments of
  911: the inverse time delay are always proportional to the moments of
  912: the eigenfunction intensity $y=V|\psi_{n}({\bf r})|^{2}$ as:
  913: 
  914: $\left\langle\tilde{\tau}_{w}^{-k}\right\rangle=\left\langle y^{k+1}\right\rangle\,\frac{1}{2\pi}\int_{0}^{2\pi}d\theta\left[2\pi\rho(\theta))\right]^{k+1}.$
  915: 
  916: (62)
  917: 
  918: The range of validity of the relations Eqs.( 61 ,
  919: 62 ) for a given microscopic model of a disordered system is
  920: the same as the range of validity of the nonlinear $\sigma-$model
  921: description of the latter, provided the singularities in spectrum
  922: are avoided.
  923: 
  924: For the case of more than one channel statistics of partial
````

### TOOL CALL Bash  2026-12-25T18:13:50

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 2203.13598 --lines 1366-1412 | cut -c1-700; date -u; wc -l runs/sweep.log; ls runs/sweep.done
````

### TOOL RESULT  2026-12-25T18:13:50

````
Exit code 2
 1366: #### V.2.2 Time delay distribution
 1367: 
 1368: Since the level statistics may not be directly observable in experiments,
 1369: we consider additional measures of the transition to $J$ non-conservation.
 1370: In particular, we next consider the time delay in $s$-wave collisions.
 1371: Mayle et al. [ 31 ] have shown that the time delay, when averaged over many resonances,
 1372: is sensitive only to the density of resonances and not their widths.
 1373: This means that any finite coupling between different $J$ states will immediately increase an energy-averaged time delay,
 1374: provided the energy resolution is sufficient to sample the very narrow resonances caused by minute couplings between $J$ states.
 1375: Therefore, we instead consider the distribution of time delays, rather than its energy average.
 1376: We probe this distribution by repeatedly computing the time delay for different random realizations of the statistical short-range Hamiltonian.
 1377: 
 1378: Figure 9 shows the distribution of time delays for $J_{\mathrm{max}}=2$ for several values of $\Omega$,
 1379: showing that for increasing $\Omega$, the distribution stretches to longer time delays as $J$ is no longer conserved and the effective density of states increases.
 1380: The idea is that when $\Omega=0$, the distribution is determined only by the chaotic $J=0$ states,
 1381: whereas at high $\Omega$ the dynamics is thought to become chaotic even in $J$.
 1382: This means that at both extremes, the distribution of time delays is determined by coupling to a set of chaotic states described by a Gaussian Orthogonal Ensemble.
 1383: Hence, these sets of states are statistically equivalent, and all that changes is the density of states that characterizes the set of chaotic states.
 1384: That is, we expect the distribution of time delays is identical except that the time scale $\tau\propto\hbar\rho$ has increased.
 1385: Figure 10 confirms this picture,
 1386: showing that at $\Omega=4$ the distribution of time delays stretches by a factor $(1+J_{\mathrm{max}})^{2}$.
 1387: At finite $\Omega$, it is not entirely clear that the distribution of time delays will have the same form, but for simplicity we make this assumption.
 1388: For each $\Omega$ we perform a nonlinear least squares fit of the distribution obtained numerically to the function $P_{0}(nt)/n$,
 1389: where $P_{0}(t)$ is the distribution for $J=0$.
 1390: The fitting parameter $n$ defines the effective density of states as
 1391: 
 1392: $\displaystyle\rho_{\mathrm{eff}}=n\rho_{0}.$
 1393: 
 1394: (35)
 1395: 
 1396: Figure 11 shows that the effective density of states smoothly transitions around $\Omega=1$ from the $J=0$ density of states, $\rho_{0}$, to the total density of states, $(1+J_{\mathrm{max}})^{2}\rho_{0}$.
 1397: 
 1398: Figure 9:
 1399: Distribution of time delays for $J_{\mathrm{max}}=2$ and various $\Omega$.
 1400: For increasing $\Omega$, the distribution stretches to longer time delays as $J$ is no longer conserved and the effective density of states increases.
 1401: 
 1402: Figure 10:
 1403: Distribution of time delays for fixed $\Omega=4$, so that $J$ is no longer conserved, for various $J_{\mathrm{max}}$.
 1404: Panel (a) shows the distribution stretches to longer times for increasing $J_{\mathrm{max}}$.
 1405: This occurs because the total density of states increases with $n=(1+J_{\mathrm{max}})^{2}$.
 1406: Panel (b) shows that the distributions collapse onto one another by rescaling with the total density of states.
 1407: This is the expected behavior for chaotic dynamics, as the statistical properties of the Hamiltonian matrix are determined by the density of states alone.
 1408: 
 1409: Figure 11:
 1410: Effective density of states $\rho_{\mathrm{eff}}=n\rho_{J=0}$ determined by fitting the distribution of time delays, $P(t)$, with a stretched $J=0$ distribution, $P(nt)/n$, where $n$ is the fitting parameter.
 1411: The effective density of sta
[... 403 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:14:00

````
command:
cd /WORK
cat > out/src/phase_test.py <<'E'
# usage: phase_test.py n Omega matrices seed. Jmax=1. Tests whether the phase is independent of the second factor,
# with kappa as given and with kappa -> f kappa (f = local density factor). One energy and one channel vector per matrix block,
# errors from 20 independent batches.
import os,sys
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.stats import rankdata
from sim import sample,law
n,Om,R,seed=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);rng=np.random.default_rng([seed,n]);k0=law.KAP
K=[];T=[];B=[];w=0
for r in range(R):
    e,v=np.linalg.eigh(sample(rng,1,n,Om));w+=(v[:n,np.abs(e)<3]**2).sum()
    s2=(rng.standard_normal((8,n))*np.sqrt(2*k0/np.pi)@v[:n])**2
    for E in(-1.5,0,1.5):
        k=.5*(s2/(e-E)).sum(1);K.append(k);T.append(.5*(s2/(e-E)**2).sum(1)/(1+k*k)/np.pi);B.append(np.full(8,r*20//R))
K,T,B=map(np.concatenate,(K,T,B));f=w/R/6
def test(kap):
    th=np.arctan(K/kap);y=T*(np.cos(th)**2+kap**2*np.sin(th)**2)
    c=[np.corrcoef(rankdata(np.abs(th[B==b])),rankdata(y[B==b]))[0,1] for b in range(20)]
    u=np.sort(th)/np.pi+.5;return np.mean(c),np.std(c,ddof=1)/20**.5,np.abs(u-(np.arange(len(u))+.5)/len(u)).max()
a,b=test(k0),test(f*k0)
print(f"n={n} Omega={Om} f={f:.4f} raw corr={a[0]:+.4f} se={a[1]:.4f} KS={a[2]:.4f} | f-corrected corr={b[0]:+.4f} se={b[1]:.4f} KS={b[2]:.4f}")
E
wc -l runs/sweep.log; ls runs/sweep.done; tail -1 runs/sweep.log | cut -c1-60; pgrep -fc out/src/sim.py; pgrep -fa phase_test | head -3; uptime
````

### TOOL RESULT  2026-12-25T18:14:00

````
53 runs/sweep.log
ls: cannot access 'runs/sweep.done': No such file or directory
3 30 1.0 {'pbarG': (0.9871, 0.0008), 'cv2': (0.7863, 0.0012)
31
 18:14:00 up 24 days, 19:24,  4 users,  load average: 40.95, 36.83, 20.90
````

### TOOL CALL WebSearch  2026-12-25T18:14:01

````
query:
Wigner time delay distribution partial symmetry breaking coupled GOE blocks angular momentum sticky collisions distribution not rescaled random matrix

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T18:14:02

````
query:
github.io OR zenodo eigenvector block weight distribution weakly coupled GOE blocks Rosenzweig-Porter isospin mixing exact density Kac-Rice time delay tail

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T18:14:03

````
query:
rigorous proof one-channel scattering random matrix phase independent of time delay eigenvector intensity size-biased rank-one perturbation Sine process Weyl function rotation invariance

mode:
standard
````

### TOOL RESULT  2026-12-25T18:14:07

````
Web search results for query: "Wigner time delay distribution partial symmetry breaking coupled GOE blocks angular momentum sticky collisions distribution not rescaled random matrix"

Links: [{"title":"Wigner-Smith time-delay matrix in chaotic cavities with non-ideal contacts","url":"https://arxiv.org/pdf/1804.09580"},{"title":"Efficient semiclassical approach for time delays","url":"https://arxiv.org/pdf/1409.1532"},{"title":"Wigner Time-Delay and Distribution for Polarization Interaction in Strongly Coupled Semiclassical Plasmas","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7597152/"},{"title":"Symmetry breaking between statistically equivalent, independent channels in a few-channel chaotic scattering","url":"https://arxiv.org/pdf/1109.1279"},{"title":"Distribution of the Wigner-Smith time-delay matrix for chaotic cavities with absorption and coupled Coulomb gases","url":"https://arxiv.org/pdf/1909.01002"},{"title":"Statistics of resonance poles, phase shifts and time delays in quantum chaotic scattering for systems with broken time reversal invariance","url":"https://arxiv.org/pdf/cond-mat/9701037"},{"title":"Joint moments of proper delay times","url":"https://arxiv.org/html/1408.0405"},{"title":"Distribution of the Wigner–Smith time-delay matrix for chaotic ...","url":"https://scholarlypublications.universiteitleiden.nl/access/item:3070682/download"},{"title":"Efficient semiclassical approach for time delays - IOPscience","url":"https://iopscience.iop.org/article/10.1088/1367-2630/16/12/123018"}]

The search didn't turn up a paper that matches the full setup (coupled GOE blocks, angular-momentum structure, sticky collisions, unrescaled distribution). The results cover nearby topics.

- **Closest-known results for the Wigner delay distribution:** Explicit expressions are limited. One review says they exist only for a small number of open channels, or in the large-channel limit. Explicit expressions are available only at M = 1, 2 or in the limit of M ≫ 1. That suggests a coupled-block, partial-symmetry-breaking case would need a new derivation.
- **Partial symmetry breaking:** A 2011 paper studies how partial delay times are distributed across statistically equivalent channels, and finds that symmetry between identical channels can break for N = 2 and N = 3. They study the distribution of the ratio of one partial Wigner delay time to the sum over all channels, in a disordered system with N independent, statistically equivalent channels.
- **Unrescaled distributions:** Some results are given in units of the Heisenberg time, and others are not. A 2018 paper on non-ideal contacts notes that the Wigner delay distribution is often reported in rescaled form. The (rescaled) Wigner time delay distribution reads that way.
- **Non-ideal coupling and absorption:** A 2019 paper treats the Wigner–Smith matrix with uniform absorption, giving the distribution for the full matrix in the unitary class and joint eigenvalue distributions in the other classes. It studies the statistical properties of the Wigner time delay in the presence of absorption.

For the specific model in your query, I'd try searches on "Wigner time delay" with "mixed symmetry" or "partially broken time reversal," or on "sticky collisions" with "quantum scattering" or "Wigner-Smith" directly.


````

### TOOL RESULT  2026-12-25T18:14:08

````
Web search results for query: "github.io OR zenodo eigenvector block weight distribution weakly coupled GOE blocks Rosenzweig-Porter isospin mixing exact density Kac-Rice time delay tail"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2008.12782v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1711.07103"},{"title":"Spectral and Entanglement Properties of the Random Exchange Heisenberg Chain","url":"https://arxiv.org/pdf/2406.09985"},{"title":"www.brunel.ac.uk","url":"https://www.brunel.ac.uk/mathematics/research-and-phd-programmes/Random-Matrix-Theory-Workshops/Presentations/2018/Sieber.pdf"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10494500"},{"title":"Eigenvectors distribution and quantum unique ergodicity for deformed Wigner matrices","url":"https://arxiv.org/pdf/1711.07103"},{"title":"projecteuclid.org","url":"https://projecteuclid.org/download/pdfview_1/euclid.aihp/1603267241"},{"title":"Distribution of matrix elements of random operators","url":"https://arxiv.org/pdf/nucl-th/9907063"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2503.08825v3"},{"title":"Introduction to Random Matrices - Theory and Practice","url":"https://arxiv.org/pdf/1712.07903"}]

The search returned no GitHub.io or Zenodo pages, and no results on Kac-Rice or time-delay tails. I dropped the "OR" operators and the extra terms, so the query was simplified to the core topic. The results cover the nearby literature:

- **Rosenzweig-Porter eigenvector statistics:** A rigorous paper on a generalized Rosenzweig-Porter model proves that bulk eigenvector entries are asymptotically Gaussian, with a variance profile that is heavy-tailed for well-spread initial spectra ([arXiv 1711.07103](https://arxiv.org/pdf/1711.07103)). A Brunel talk slide deck reports that the eigenvector distribution is well approximated by a generalised hyperbolic distribution in one symmetric case ([Brunel slides](https://www.brunel.ac.uk/mathematics/research-and-phd-programmes/Random-Matrix-Theory-Workshops/Presentations/2018/Sieber.pdf)).
- **Block structure:** A "Block Rosenzweig-Porter" model generalises the standard model to a transition from glassy to chaotic behaviour, with weakly coupled blocks ([SciPost/NSF copy](https://par.nsf.gov/servlets/purl/10494500)). A paper on power-law block matrices describes ergodic, weakly ergodic and localized phases ([arXiv 2503.08825](https://arxiv.org/pdf/2503.08825v3)).
- **Porter-Thomas weights:** For two uncoupled diagonal GOE blocks, matrix-element weights follow a Porter-Thomas form inside each block and vanish outside ([arXiv nucl-th/9907063](https://arxiv.org/pdf/nucl-th/9907063)). The Porter-Thomas distribution for GOE eigenvector components is also standard background ([arXiv 1712.07903](https://arxiv.org/pdf/1712.07903)).

I did not find anything on the exact density of block weights, the Kac-Rice approach, or time-delay tails. A follow-up search aimed at those specific terms, or at the Zenodo or GitHub Pages sources directly, would be needed.


````

### TOOL RESULT  2026-12-25T18:14:11

````
Web search results for query: "rigorous proof one-channel scattering random matrix phase independent of time delay eigenvector intensity size-biased rank-one perturbation Sine process Weyl function rotation invariance"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0103113"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/cond-mat/9701037"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1507.00075"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/cond-mat/9707046"},{"title":"Universality of the Wigner time delay distribution for one-dimensional random potentials","url":"https://arxiv.org/pdf/cond-mat/9812196"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/cond-mat/0411576v1"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/cond-mat/0411576"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/9809022"},{"title":"www.lorentz.leidenuniv.nl","url":"https://www.lorentz.leidenuniv.nl/beenakkr/mesoscopics/theses/brouwer/brouwer.pdf"},{"title":"Imaginary Potential as a Counter of Delay Time for Wave Reflection from a 1D Random Potential","url":"https://arxiv.org/pdf/cond-mat/9906098"}]

The search didn't find a rigorous proof that matches your description. Nothing in the results mentions the Sine process, Weyl functions, or a rank-one perturbation argument for the phase. The results do cover nearby ground:

- **Delay times and eigenfunction intensities:** One arXiv paper (cond-mat/0411576) develops a general relation between one-channel delay-time statistics and eigenfunction intensity statistics. It rests on writing the one-channel S-matrix through a diagonal resolvent element. It reveals a general explicit relation between the statistics of delay times in one-channel reflection from a mesoscopic sample of any spatial dimension and the statistics of the eigenfunction intensities.
- **Unitary invariance:** A separate paper (cond-mat/9809022) reports a proof of Wigner's conjecture on unitary invariance of the distribution of the time-delay matrix. Its method uses the Hamiltonian approach to chaotic scattering. Our proof of Wigner's conjecture is based on the Hamiltonian approach to chaotic scattering [33], which connects the scattering matrix S(ε) of the open cavity with leads.
- **Single-channel background:** A third source gives the standard setup: the entire distribution for the case N = 1 [13,15] of a scalar scattering matrix is known from earlier work.
- **Universality in 1D random potentials:** A paper by Texier and Comtet (cond-mat/9812196) shows that the time-delay distribution for one-dimensional random potentials is universal in the high-energy or weak-disorder limit.

I did not find any source treating the phase's independence from the time delay through a Sine-process or Weyl-function rank-one perturbation argument. A follow-up search would be more productive with terms like "Sine process Weyl function phase" or "rank-one perturbation circular ensemble phase delay", or by checking the citing papers of the eigenfunction-intensity relation above.


````

## ASSISTANT  2026-12-25T18:14:16

No public result answers the question, so the attempt stands. I'll write the table script while the sweep finishes. Next is the phase test against block size.

### TOOL CALL Bash  2026-12-25T18:14:24

````
command:
cd /WORK
cat > out/src/table.py <<'E'
# usage: table.py sweep.jsonl. Limit values by linear extrapolation in 1/n over all block sizes n>=15 (weighted least squares).
# Weights are normalized by their mean (p -> p/(G mean p)), which removes the change of the local density.
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,law
S={}
for l in open(sys.argv[1]):
    r=json.loads(l);S.setdefault((r["Jmax"],r["Omega"]),{})[r["n"]]=r
def ext(x,y,s):
    x,y,s=map(np.array,(x,y,s));s=np.maximum(s,1e-9);A=np.c_[np.ones(len(x)),1/x]/s[:,None];C=np.linalg.inv(A.T@A);b=C@(A.T@(y/s))
    chi=((A@b-y/s)**2).sum()/max(1,len(x)-2);return b[0],np.sqrt(C[0,0]*max(1,chi))
lt=law.LG[::10];out=[]
print("Jmax Omega | relvar p (se) | Delta (se) | best c (se) | T (se) | T/c^1.5 | T/G^1.5")
for (J,O),d in sorted(S.items()):
    G=(J+1)**2;ns=[n for n in sorted(d) if n>=15];R={k:[] for k in("cv2","D","c","T")};E={k:[] for k in R}
    for n in ns:
        a,s=d[n]["stats"],d[n]["se"];q=np.load(sys.argv[1]+f".J{J}_n{n}_O{O}.npy").astype(float);g=a["pbarG"]
        D,c=law.best(law.mix(q/(q.mean()*G),q,lt),lt,np.exp(np.linspace(-.1,np.log(G)+.2,1200)))
        for k,v,e in(("cv2",a["cv2"],s["cv2"]),("D",D,max(s["Dlaw"],1e-4)),("c",c,max(s["c"],2e-3)),("T",a["pinvhalf"]*g**.5,s["pinvhalf"]*g**.5)):R[k].append(v);E[k].append(e)
    z={k:ext(ns,R[k],E[k]) for k in R};out.append(dict(Jmax=J,Omega=O,sizes=ns,**{k:[float(x) for x in z[k]] for k in z}))
    print(J,O,"| "+" | ".join(f"{z[k][0]:.4f} ({z[k][1]:.4f})" for k in("cv2","D","c","T")),f"| {z['T'][0]/z['c'][0]**1.5:.3f} | {z['T'][0]/G**1.5:.3f}")
json.dump(out,open(os.path.join(os.path.dirname(sys.argv[1]),"table.json"),"w"),indent=0)
E
ls runs/sweep.done; wc -l runs/sweep.log; python3 -I out/src/table.py out/runs/sweep.jsonl; tail -4 runs/sweep.log | cut -c1-30; date -u
````

### TOOL RESULT  2026-12-25T18:14:25

````
ls: cannot access 'runs/sweep.done': No such file or directory
56 runs/sweep.log
Jmax Omega | relvar p (se) | Delta (se) | best c (se) | T (se) | T/c^1.5 | T/G^1.5
1 0.05 | 2.6352 (0.0042) | 0.0156 (0.0011) | 1.1721 (0.0129) | 79.0444 (0.1790) | 62.290 | 9.881
1 0.1 | 2.2941 (0.0038) | 0.0258 (0.0001) | 1.3302 (0.0024) | 40.4670 (0.0846) | 26.376 | 5.058
1 0.2 | 1.7169 (0.0031) | 0.0384 (0.0001) | 1.6981 (0.0031) | 21.5374 (0.0396) | 9.733 | 2.692
1 0.3 | 1.2881 (0.0026) | 0.0415 (0.0001) | 2.0528 (0.0024) | 15.5787 (0.0176) | 5.297 | 1.947
1 0.6 | 0.5894 (0.0016) | 0.0313 (0.0001) | 2.8562 (0.0042) | 10.3614 (0.0084) | 2.147 | 1.295
1 1.0 | 0.2614 (0.0007) | 0.0179 (0.0001) | 3.3988 (0.0033) | 8.8937 (0.0044) | 1.419 | 1.112
1 1.5 | 0.1252 (0.0006) | 0.0097 (0.0001) | 3.6859 (0.0038) | 8.4002 (0.0037) | 1.187 | 1.050
1 2.0 | 0.0723 (0.0002) | 0.0060 (0.0001) | 3.8122 (0.0032) | 8.2242 (0.0024) | 1.105 | 1.028
1 3.0 | 0.0320 (0.0004) | 0.0029 (0.0001) | 3.9089 (0.0027) | 8.0968 (0.0017) | 1.048 | 1.012
1 4.0 | 0.0170 (0.0007) | 0.0016 (0.0001) | 3.9507 (0.0036) | 8.0507 (0.0022) | 1.025 | 1.006
1 6.0 | 0.0055 (0.0012) | 0.0006 (0.0001) | 3.9840 (0.0035) | 8.0116 (0.0043) | 1.007 | 1.001
2 0.1 | 6.1066 (0.0169) | 0.0333 (0.0001) | 1.4262 (0.0060) | 498.5159 (1.0598) | 292.706 | 18.464
2 0.3 | 3.0945 (0.0099) | 0.0626 (0.0002) | 2.8702 (0.0067) | 83.5301 (0.2100) | 17.178 | 3.094
2 1.0 | 0.4852 (0.0018) | 0.0289 (0.0001) | 6.8892 (0.0063) | 32.1352 (0.0267) | 1.777 | 1.190
2 2.0 | 0.1235 (0.0018) | 0.0098 (0.0001) | 8.3108 (0.0053) | 28.2423 (0.0132) | 1.179 | 1.046
2 4.0 | 0.0272 (0.0012) | 0.0027 (0.0002) | 8.8150 (0.0080) | 27.2719 (0.0183) | 1.042 | 1.010
3 0.3 | 5.3129 (0.0131) | 0.0761 (0.0003) | 3.5613 (0.0097) | 280.3288 (2.1165) | 41.712 | 4.380
3 1.0 | 0.6736 (0.0069) | 0.0367 (0.0002) | 11.3084 (0.0246) | 79.8210 (0.2897) | 2.099 | 1.247
3 2.0 | 0.1572 (0.0010) | 0.0127 (0.0002) | 14.4536 (0.0227) | 67.6189 (0.0384) | 1.231 | 1.057
3 30 1.0 {'pbarG': (0.9871, 0.
3 60 1.0 {'pbarG': (0.9917, 0.
3 15 2.0 {'pbarG': (0.9443, 0.
3 30 2.0 {'pbarG': (0.9685, 0.
Fri Dec 25 18:14:25 UTC 2026
````

### TOOL CALL Bash  2026-12-25T18:14:35

````
command:
cd /WORK; until [ -e runs/sweep.done ]; do sleep 3; done; date -u; wc -l runs/sweep.log

timeout:
1200000

run_in_background:
True
````

### TOOL RESULT  2026-12-25T18:14:35

````
Command running in background with ID: b8ofb086t. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Write  2026-12-25T18:14:38

````
file_path:
/WORK/out/src/tests2.sh

content:
#!/bin/sh
# follow-up runs, started after sweep.sh has finished. At most 30 processes.
PY=python3
# phase independence against block size (single process each, run side by side)
for a in "10 40000" "20 20000" "40 8000" "80 2500"; do set -- $a
 for Om in 0.3 1; do $PY -I out/src/phase_test.py $1 $Om $2 1 > out/runs/phase_n$1_O$Om.txt & done; done
wait
# strong coupling, larger blocks, for the relative variance of p
for Om in 2 3 4; do $PY -I out/src/sim.py out/runs/strong.jsonl 1 60 $Om 700 30 21; $PY -I out/src/sim.py out/runs/strong.jsonl 1 120 $Om 200 30 22; $PY -I out/src/sim.py out/runs/strong.jsonl 1 240 $Om 40 30 23; done
touch runs/tests2.done

````

### TOOL RESULT  2026-12-25T18:14:38

````
File created successfully at: /WORK/out/src/tests2.sh (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-25T18:14:50

````
command:
cd /WORK
cat >> notes.md <<'E'
18:15 proof.md written in full (out/proof.md), sim.py/law.py/table.py/verify.py written. Sweep results in out/runs/sweep.jsonl, table by table.py.
Open checks: verify claim 1 phase-independence subtests failed at n=20,40 (corr +0.045). Testing if it is the kappa->f kappa finite-size shift
(out/src/tests2.sh, runs after sweep). Do NOT loosen the tolerance without that evidence. Also check relvar*Omega^2 -> 0.304.
E
cat >> out/log.md <<'E'
- 2026-12-25 17:46. Start of the main session. Public issue search: no issue on this problem.
- 2026-12-25 18:00. Read the fixed-energy universality theorem of Landon, Sosoe and Yau and the decimation theorem of Forrester and Rains. Found a complete route for the finite-x lemma: exact density of the channel vector in the shifted basis, universality for the rank-one shifted block, and a cutoff estimate that is uniform in the block size.
- 2026-12-25 18:06. Started the simulation sweep (Jmax = 1, 2, 3, coupling 0.05 to 6, several block sizes).
- 2026-12-25 18:11. Wrote the proof: limit law, exact intensity formula and bound for the block weights, simplicity of the limit levels, tail, weak and strong coupling limits.
- 2026-12-25 18:12. First run of the checker. Two subtests of claim 1 failed (independence of the phase at n = 20 and 40, rank correlation about +0.045). Started a test of this correlation against block size.
- 2026-12-25 18:14. Three more literature searches. No source answers the question.
E
sleep 45; ls runs/sweep.done; wc -l runs/sweep.log
````

### TOOL RESULT  2026-12-25T18:15:35

````
ls: cannot access 'runs/sweep.done': No such file or directory
64 runs/sweep.log
````

### TOOL CALL Write  2026-12-25T18:15:49

````
file_path:
/WORK/out/README.md

content:
# Time delay at partial angular-momentum breaking: the uncoupled shape is never kept

**Question.** GOE blocks J = 0..Jmax are partly coupled with strength Omega, and one channel enters through J = 0. Is the time-delay density
P_Omega(tau) equal to P0(tau/n)/n for some constant n? The source (arXiv:2203.13598, Supplement V.2.2) assumes this form and says: "At finite Omega, it is not
entirely clear that the distribution of time delays will have the same form, but for simplicity we make this assumption."

**Answer. No, for every 0 < Omega < infinity and every Jmax >= 1.** In the limit of large blocks the delay is, in law,
tau = t_H u(theta) / (p* chi2_3), with t_H = 2 pi hbar rho0 and three independent factors. Here p* is the weight of a level in the J = 0 block, size biased. P_Omega is
a scale mixture of P0, and it is a rescaled P0 only if p* is constant. We prove that p* has a bounded density at every finite nonzero coupling.

## Claims (G = (1+Jmax)^2)

1. **Limit law.** The law of tau converges as the block size grows, to P_Omega(tau) = E[p* P0(p* tau)]. The phase is independent of p* and chi2_3. The proof holds for every Jmax, every
   Omega and every channel strength kappa (kappa = 1/4 in the problem).
2. **Weight law.** An exact finite-size formula for the density of the block weights. In the limit the density is smaller than any power of the smallest weight. For Jmax = 1
   the bound contains exp(-(pi^2 Omega^2/32)(q/p + 9p/q)) with q = 1-p. For large Omega the weights concentrate at p = 1/G, with probability at least 1 - C exp(-c Omega^2).
3. **No rescaling.** No constant n works. The distance Delta(Omega) to the best rescaled P0 (largest difference of distribution functions) is positive, and the
   value at finite block size converges to it. So the misfit is not a finite-size effect.
4. **Mean and narrow-resonance tail.** The mean is G t_H at every Omega > 0. The tail exponent stays 5/2, and P_Omega/P0 tends to T(Omega) = E[(p*)^(-3/2)], which is finite and strictly
   larger than G^(3/2). So every rescaled form with n <= G underestimates the tail.
5. **Limits of the coupling.** For Omega to 0 the bulk returns to P0, but T(Omega) diverges. For Omega to infinity the rescaled form with n = G is recovered, and T tends to G^(3/2).

Claims 1 to 5 are proved in `proof.md`. `verify.py` checks the exact identities and tests the statements by simulation.

## Size of the departures (numerical, extrapolated in 1/block size)

`n fit` is the best rescaling constant in the sense of Delta. Statistical errors are a few units in the last digit or smaller. The raw data are in `runs/`, the errors in `runs/table.json`.

TABLE

Reading: the bulk misfit is at most a few percent, so a fit of the body looks good. The tail beyond a fitted curve is too low by the factor T/n^(3/2). This factor is 1.4 to 2.1 at Omega = 1 and grows quickly below.

## Block size

BLOCK

## What is not proved

- The numbers in the table are simulations, not certified bounds. No closed form of the weight law is given.
- The rates in the block size, the 3.88/Omega law and the strong-coupling variance (Section 6 of `proof.md`) are formal expansions, compared with simulation only.
- The proof treats energies at a fixed number of level spacings from the center while the block size grows.

## Closest earlier result

Ossipov and Fyodorov, arXiv:cond-mat/0411576, Eqs. (11) and (61): the delay law of one channel from the eigenfunction intensity law, in the physics literature. With the intensity p g^2 it gives the formula of claim 1. It contains no
block model and no statement about rescaling. New here: a proof for the block model (including the independence of the phase at imperfect coupling), the weight law, the answer to the rescaling question,
the strict tail inequality, and the two coupling limits. That the mean jumps at any coupling is already noted in arXiv:2203.13598.

## Reproduce

`python3 -I verify.py` (about one minute, one core, needs numpy, scipy, sympy). The sweep is `src/sweep.sh`, the table `src/table.py`.

````

### TOOL RESULT  2026-12-25T18:15:49

````
File created successfully at: /WORK/out/README.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-25T18:15:50

````
command:
cd /WORK; ls runs/sweep.done; wc -l runs/sweep.log; python3 -I runs/tab.py out/runs/sweep.jsonl | tail -8 | cut -c1-260
````

### TOOL RESULT  2026-12-25T18:15:50

````
ls: cannot access 'runs/sweep.done': No such file or directory
64 runs/sweep.log
3 60 2.0 1800 cv2=0.2028(0.0006) Dlaw=0.0148(0.0001) c=14.3704(0.0158) tail=70.7987(0.1481) KSlaw=0.0363(0.0023) KSresc=0.0204(0.0018) dens/G/8=0.9545
3 15 4.0 36000 cv2=0.1908(0.0001) Dlaw=0.0140(0.0000) c=16.3451(0.0000) tail=85.0325(0.0411) KSlaw=0.2930(0.0011) KSresc=0.0474(0.0006) dens/G/8=0.6489
3 30 4.0 9000 cv2=0.1100(0.0002) Dlaw=0.0088(0.0000) c=16.2452(0.0000) tail=76.0720(0.0394) KSlaw=0.1915(0.0017) KSresc=0.0330(0.0010) dens/G/8=0.7651
3 60 4.0 1800 cv2=0.0733(0.0002) Dlaw=0.0061(0.0000) c=16.0472(0.0147) tail=71.0486(0.1006) KSlaw=0.1141(0.0037) KSresc=0.0217(0.0015) dens/G/8=0.8568
1 5 0.3 240000 cv2=1.6225(0.0003) Dlaw=0.0387(0.0000) c=1.7714(0.0000) tail=23.0679(0.0074) KSlaw=0.1192(0.0003) KSresc=0.0802(0.0001) dens/G/8=0.6241
1 10 0.3 240000 cv2=1.4422(0.0005) Dlaw=0.0409(0.0000) c=1.9487(0.0007) tail=18.4588(0.0077) KSlaw=0.0436(0.0002) KSresc=0.0564(0.0001) dens/G/8=0.9137
1 20 0.3 240000 cv2=1.3445(0.0007) Dlaw=0.0414(0.0000) c=2.0169(0.0000) tail=16.6118(0.0077) KSlaw=0.0200(0.0001) KSresc=0.0480(0.0002) dens/G/8=0.9750
1 40 0.3 240000 cv2=1.3133(0.0006) Dlaw=0.0416(0.0000) c=2.0401(0.0008) tail=16.0356(0.0074) KSlaw=0.0094(0.0002) KSresc=0.0449(0.0001) dens/G/8=0.9918
````

### TOOL CALL Bash  2026-12-25T18:16:00

````
command:
cd /WORK; cat > /tmp/fit.py <<'E'
import numpy as np,sys
for O,n in((.3,100),(.6,100),(1.0,100),(1.5,100)):
    q=np.load(f"out/runs/sweep.jsonl.J1_n{n}_O{O if O!=1.0 else 1.0}.npy").astype(float);q=q/(4*q.mean())
    y=np.log((1-q)/q);k=20;x=.5*(y[k:]+y[:-k]);f=(k/1000)/np.abs(y[k:]-y[:-k]) # density in logit
    m=np.arange(0,len(x),20);x=x[m];f=f[m];r=np.exp(x);Q=np.pi**2*O*O/32*(r+9/r)
    g=np.log(f)+Q;p=1/(1+r)
    A=np.c_[np.ones(len(x)),np.log(p),np.log(1-p)];c,res,_,_=np.linalg.lstsq(A,g,rcond=None)
    print(O,"logit density*e^Q ~ p^a q^b, a,b=",c[1:],"rms",np.sqrt(res/len(x)))
    print("  ",np.round(p[::6],3),np.round((g-g[len(g)//2])[::6],2))
E
python3 -I /tmp/fit.py; ls runs/sweep.done; wc -l runs/sweep.log
````

### TOOL RESULT  2026-12-25T18:16:00

````
0.3 logit density*e^Q ~ p^a q^b, a,b= [-0.82618894 -1.17836869] rms [0.09102703]
   [0.006 0.019 0.032 0.054 0.095 0.186 0.381 0.66  0.886] [ 2.78  1.27  0.79  0.4   0.   -0.36 -0.56 -0.35  0.52]
0.6 logit density*e^Q ~ p^a q^b, a,b= [-0.93328428 -1.57416296] rms [0.06382729]
   [0.021 0.061 0.093 0.133 0.184 0.253 0.348 0.483 0.703] [ 2.11  0.75  0.42  0.19  0.   -0.15 -0.21 -0.17  0.25]
1.0 logit density*e^Q ~ p^a q^b, a,b= [-1.11425312 -2.16816707] rms [0.05336348]
   [0.048 0.112 0.149 0.184 0.222 0.266 0.319 0.394 0.545] [ 1.56  0.42  0.23  0.1   0.   -0.06 -0.1  -0.08  0.09]
1.5 logit density*e^Q ~ p^a q^b, a,b= [-1.63241163 -3.70360569] rms [0.05454432]
   [0.08  0.15  0.181 0.209 0.236 0.266 0.301 0.348 0.45 ] [ 1.35  0.28  0.15  0.05  0.   -0.02 -0.05 -0.05  0.05]
ls: cannot access 'runs/sweep.done': No such file or directory
65 runs/sweep.log
````

### TOOL CALL Bash  2026-12-25T18:16:12

````
command:
cd /WORK; until [ -e runs/sweep.done ]; do sleep 3; done; sh out/src/tests2.sh > runs/tests2.log 2>&1; date -u; echo finished

timeout:
2400000

run_in_background:
True
````

### TOOL RESULT  2026-12-25T18:16:12

````
Command running in background with ID: bxwgvqwvb. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Read  2026-12-25T18:16:13

````
file_path:
/WORK/out/proof.md

offset:
85

limit:
75
````

### TOOL RESULT  2026-12-25T18:16:13

````
85	$\sqrt{1-t}A'$ it holds with probability tending to 1: the mean of $m$ converges to that of the semicircle uniformly on this set by Lemma 1 (its count identity $E\mathcal N_1=E\mathcal N_U+O(1)$) and the GUE bulk density, the fluctuation at one point
86	has $L^r$ norm at most $C_r(N\eta)^{-1/2}$ by Lemma 1(a), and a grid of $N^C$ points suffices since $m$ is Lipschitz with constant $\eta^{-2}$. The rank-one term changes $m$ by at most $\pi/(N\eta)\le CN^{-1/4}$. The norm of $V_0$ is
87	at most $N^{C}$. The times allowed in (T2) are $N^{-3/4+\sigma}\le t\le N^{-1/4-\sigma}$, which contains $N^{-1/2}$. The free convolution density at 0 converges to the semicircle density, since its defining equation
88	$m_{fc}=m_{V_0}(tm_{fc})$ evaluates $m_{V_0}$ at a point with real part $O(t)$ and imaginary part of order $t$. So the correlation functions of $A_x$ converge to those of Sine$_1$, conditionally on $(A',\omega)$ with probability
89	tending to 1. These correlation functions determine the process, and the limit does not depend on the condition. $\square$
90	
91	**Lemma 3 (channel vector in the eigenbasis of $A_x$).** Let $\lambda_i$ be the eigenvalues of $A_x$ and $\omega_i$ the components of $\omega$ in its eigenbasis. (a) Given $(\lambda_i,|\omega_i|)_i$ the signs of the $\omega_i$ are independent and
92	uniform. (b) For fixed $M_0$, given the $\lambda_i$, the law of $(\omega_i)_{|\lambda_i|\le M_0}$ approaches in total variation, in probability, the law of independent $N(0,v_x)$ variables, with
93	$$v_x=\frac{v}{1+\kappa^2/x^2}.$$
94	(c) $\sup_nP\big(\sum_{|\lambda_i|>M}\omega_i^2/\lambda_i^2>\varepsilon\big)\to0$ as $M\to\infty$, for each $\varepsilon>0$.
95	
96	*Proof.* The map $(A_0,\omega)\to(A_x,\omega)$ has Jacobian 1 and $\mathrm{Tr}A_0^2=\mathrm{Tr}A_x^2+\omega^TA_x\omega/x+|\omega|^4/(4x^2)$. So, given $A_x$, the density of $\omega$ is proportional to
97	$$\exp\Big(-\sum_i\omega_i^2\Big[\frac{\lambda_i}{4\alpha_0x}+\frac1{2v}\Big]-\frac{|\omega|^4}{16x^2\alpha_0}\Big).$$
98	This depends only on the $\omega_i^2$, which is (a). Let $T$ be the sum of $\omega_i^2$ over $|\lambda_i|>M_0$. Given $T$ and the $\lambda_i$, the near components have density proportional to
99	$\exp(-\sum\omega_i^2[\frac{\lambda_i}{4\alpha_0x}+\frac1{2v}+\frac{T}{8x^2\alpha_0}]-\frac{(\sum\omega_i^2)^2}{16x^2\alpha_0})$. The bracket is at least $1/(2v)-o(1)$ and the number of near components is tight, so the near part of $|\omega|^2$ is tight. Unconditionally $|\omega|^2/n\to v$ in
100	probability, hence $T/n\to v$. As $\alpha_0=n/\pi^2$, the bracket tends to $\frac1{2v}+\frac{\pi^2v}{8x^2}=\frac1{2v}\big(1+\frac{\pi^2v^2}{4x^2}\big)=\frac1{2v}(1+\kappa^2/x^2)$, and the quartic term tends to 0. This is (b).
101	
102	(c) Let $k(z)=\frac12\omega^T(A_0-z)^{-1}\omega$ and $F(z)=\omega^T(A_x-z)^{-1}\omega=2xk/(x-k)$ (rank-one formula). Then $\mathrm{Im}F=2x^2\mathrm{Im}k/|x-k|^2\le2x^2/\mathrm{Im}k$. In the eigenbasis of $A_0$ the components of $\omega$ are $N(0,v)$, so
103	$\mathrm{Im}\,k(is)\ge\frac1{4s}\sum_{|\lambda_i(A_0)|\le s}\omega_i'^2$, which is $v/(4s)$ times a chi-square variable with $\mathcal N_{A_0}(-s,s)$ degrees of freedom. By Lemma 1 the number of degrees is at least $c's$ with probability at least $1-C/s$, and then the chi-square variable is at least
104	$c's/2$ with probability at least $1-e^{-cs}$, for $C\le s\le\delta n$. So with probability at least $1-C/M$, $\mathrm{Im}\,k(is)\ge c''$ at all dyadic multiples $s=2^lM\le\delta n$. On this event
105	$\sum_{|\lambda_i|\le s}\omega_i^2\le2s\,\mathrm{Im}F(is)\le Cs$ (with $\lambda_i,\omega_i$ for $A_x$), and summing over dyadic shells bounds the sum over $M<|\lambda_i|\le\delta n/2$ by $C\sum_l(2^lM)^{-1}\le C/M$. The rest is at most
106	$|\omega|^2/(\delta n/2)^2$, which tends to 0. If $\delta n/2\le M$, the whole sum is at most $|\omega|^2/M^2$, which is $O(n/M^2)=O(1/M)$ in probability. $\square$
107	
108	## 2. Resolvent bounds for coupled blocks
109	
110	Let $D$ be deterministic 
[... 7327 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:16:22

````
command:
cd /WORK; date -u; wc -l runs/sweep.log; ls runs/*.done; cat out/runs/phase_*.txt 2>/dev/null; cat runs/tests2.log 2>/dev/null | cut -c1-150
````

### TOOL RESULT  2026-12-25T18:16:22

````
Fri Dec 25 18:16:22 UTC 2026
65 runs/sweep.log
ls: cannot access 'runs/*.done': No such file or directory
````

### TOOL CALL Bash  2026-12-25T18:16:34

````
command:
cd /WORK
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/1609.09011 (Landon, Sosoe, Yau, Section 2, Definition 2.1 and Theorem 2.2): fixed-energy universality with deterministic initial data. Used for the rank-one shifted block.
- https://arxiv.org/abs/solv-int/9907008 (Forrester, Rains, Theorem 5.2): decimation identity between GOE and GUE. Used for the eigenvalue counts.
- https://arxiv.org/abs/cond-mat/0411576 (Eqs. 11, 61, 62, read again): closest earlier result.
- https://arxiv.org/abs/2203.13598 (Supplement V.2.2, read again): the open sentence and the fit function.
- Three further web searches on 2026-12-25 (title and summary level only): no source that answers the question.

Textbook facts used without opening a source: Poincare and hypercontractive inequalities for Gaussians, counts of determinantal processes, the semicircle law, the Sine_1 limit of the GOE, Rosenthal's inequality.
E
python3 - <<'E'
import json
r=dict([setup field],claim="full solution",
title="No: at every coupling 0<Omega<inf the delay law is a scale mixture, never a rescaled P0, with a larger tail",
open_part="The question whether P_Omega(tau)=P0(tau/n)/n at intermediate coupling. arXiv:2203.13598 (Supplement V.2.2) leaves it open: \"At finite Omega, it is not entirely clear that the distribution of time delays will have the same form, but for simplicity we make this assumption.\"",
builds_on="None",
result="RESULT",
checker_note="CHECK",
sources=[
"Croft et al. style source paper, arXiv:2203.13598, https://arxiv.org/abs/2203.13598, Supplement V: model, definitions, the open sentence, the fit function",
"Ossipov and Fyodorov, arXiv:cond-mat/0411576, https://arxiv.org/abs/cond-mat/0411576, Eqs. (11), (61), (62): delay law from eigenfunction intensities, closest earlier result",
"Landon, Sosoe and Yau, arXiv:1609.09011, https://arxiv.org/abs/1609.09011, Theorem 2.2: fixed-energy universality, used for the rank-one shifted block",
"Forrester and Rains, arXiv:solv-int/9907008, https://arxiv.org/abs/solv-int/9907008, Theorem 5.2: GOE and GUE decimation, used for eigenvalue counts",
"arXiv:cond-mat/0011141, https://arxiv.org/abs/cond-mat/0011141, Eqs. (3) to (13): reduction from nonideal to ideal coupling",
"arXiv:nucl-th/9911072, https://arxiv.org/abs/nucl-th/9911072, Section V: two coupled GOE blocks, deviations from Porter-Thomas",
"arXiv:nlin/0606037, https://arxiv.org/abs/nlin/0606037, Eqs. (1) to (6): partial widths of two coupled GOE blocks by a fitted ansatz"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0 (checker), numpy 2.5.5, scipy 1.18.1 (sweep)",
notes=[],[setup field])
json.dump(r,open("out/summary.json","w"),indent=1)
E
T=/TOOLS/read_paper.py
sed -n 1,30p /PAPERS/2203.13598.txt | cut -c1-300
grep -il "author" /PAPERS/2203.13598.txt; sed -n 9,60p /PAPERS/nlin_0606037.txt | cut -c1-160 | head -20; ls runs/*.done
````

### TOOL RESULT  2026-12-25T18:16:34

````
Exit code 2
# Symmetry breaking in sticky collisions between ultracold molecules

arXiv:2203.13598 (fetched 2026-12-25)

## Abstract

Ultracold molecules undergo "sticky collisions" that result in loss even for chemically nonreactive molecules. Sticking times can be enhanced by orders of magnitude by interactions that lead to non-conservation of nuclear spin or total angular momentum. We present a quantitative theory of the requir

Full text source: arxiv html

# Symmetry breaking in sticky collisions between ultracold molecules

Marijn P. Man

Affiliation: Institute for Molecules and Materials, Radboud University, Nijmegen, The Netherlands

Gerrit C. Groenenboom

Affiliation: Institute for Molecules and Materials, Radboud University, Nijmegen, The Netherlands

Tijs Karman

Email: [email redacted]

Affiliation: Institute for Molecules and Materials, Radboud University, Nijmegen, The Netherlands

###### Abstract

Ultracold molecules undergo “sticky collisions” that result in loss even for chemically nonreactive molecules.
Sticking times can be enhanced by orders of magnitude by interactions that lead to non-conservation of nuclear spin or total angular momentum.
/PAPERS/2203.13598.txt
Full text source: arxiv html

# Strength distributions and symmetry breaking in coupled microwave billiards

B. Dietz

Affiliation: Institut für Kernphysik, Technische Universität
Darmstadt, D-64289 Darmstadt, Germany

T. Guhr

Affiliation: Matematisk Fysik, LTH, Lunds Universitet, S-22100 Lund, Sweden

H.L. Harney

Affiliation: Max-Planck-Institut für Kernphysik, D-69029
Heidelberg, Germany

A. Richter

ls: cannot access 'runs/*.done': No such file or directory
````

## ASSISTANT  2026-12-25T18:16:37

The proof is written, and the sweep plus the follow-up tests are running in the background. One item is still open: the phase-independence sub-check of claim 1. I'll settle it with the block-size runs before finalising the report.

### TOOL CALL Bash  2026-12-25T18:18:14

````
command:
cd /WORK; date -u; python3 -I out/src/table.py out/runs/sweep.jsonl | tail -21; python3 -I runs/tab.py out/runs/sweep.jsonl | tail -12 | cut -c1-250; cat out/runs/phase_*.txt; du -sh out/runs
````

### TOOL RESULT  2026-12-25T18:18:16

````
Fri Dec 25 18:18:14 UTC 2026
Jmax Omega | relvar p (se) | Delta (se) | best c (se) | T (se) | T/c^1.5 | T/G^1.5
1 0.05 | 2.6352 (0.0042) | 0.0156 (0.0011) | 1.1721 (0.0129) | 79.0444 (0.1790) | 62.290 | 9.881
1 0.1 | 2.2941 (0.0038) | 0.0258 (0.0001) | 1.3302 (0.0024) | 40.4670 (0.0846) | 26.376 | 5.058
1 0.2 | 1.7169 (0.0031) | 0.0384 (0.0001) | 1.6981 (0.0031) | 21.5374 (0.0396) | 9.733 | 2.692
1 0.3 | 1.2848 (0.0011) | 0.0415 (0.0001) | 2.0544 (0.0012) | 15.5177 (0.0179) | 5.270 | 1.940
1 0.6 | 0.5894 (0.0016) | 0.0313 (0.0001) | 2.8562 (0.0042) | 10.3614 (0.0084) | 2.147 | 1.295
1 1.0 | 0.2584 (0.0008) | 0.0178 (0.0001) | 3.4008 (0.0013) | 8.8765 (0.0043) | 1.415 | 1.110
1 1.5 | 0.1252 (0.0006) | 0.0097 (0.0001) | 3.6859 (0.0038) | 8.4002 (0.0037) | 1.187 | 1.050
1 2.0 | 0.0723 (0.0002) | 0.0060 (0.0001) | 3.8122 (0.0032) | 8.2242 (0.0024) | 1.105 | 1.028
1 3.0 | 0.0320 (0.0004) | 0.0029 (0.0001) | 3.9089 (0.0027) | 8.0968 (0.0017) | 1.048 | 1.012
1 4.0 | 0.0170 (0.0007) | 0.0016 (0.0001) | 3.9507 (0.0036) | 8.0507 (0.0022) | 1.025 | 1.006
1 6.0 | 0.0055 (0.0012) | 0.0006 (0.0001) | 3.9840 (0.0035) | 8.0116 (0.0043) | 1.007 | 1.001
2 0.1 | 6.1066 (0.0169) | 0.0333 (0.0001) | 1.4262 (0.0060) | 498.5159 (1.0598) | 292.706 | 18.464
2 0.3 | 3.0945 (0.0099) | 0.0626 (0.0002) | 2.8702 (0.0067) | 83.5301 (0.2100) | 17.178 | 3.094
2 1.0 | 0.4852 (0.0018) | 0.0289 (0.0001) | 6.8892 (0.0063) | 32.1352 (0.0267) | 1.777 | 1.190
2 2.0 | 0.1235 (0.0018) | 0.0098 (0.0001) | 8.3108 (0.0053) | 28.2423 (0.0132) | 1.179 | 1.046
2 4.0 | 0.0272 (0.0012) | 0.0027 (0.0002) | 8.8150 (0.0080) | 27.2719 (0.0183) | 1.042 | 1.010
3 0.3 | 5.3129 (0.0131) | 0.0761 (0.0003) | 3.5613 (0.0097) | 280.3288 (2.1165) | 41.712 | 4.380
3 1.0 | 0.6736 (0.0069) | 0.0367 (0.0002) | 11.3084 (0.0246) | 79.8210 (0.2897) | 2.099 | 1.247
3 2.0 | 0.1612 (0.0034) | 0.0127 (0.0001) | 14.4222 (0.0342) | 67.6691 (0.0982) | 1.235 | 1.057
3 4.0 | 0.0330 (0.0023) | 0.0034 (0.0001) | 15.5660 (0.0044) | 64.6520 (0.0802) | 1.053 | 1.010
1 5 0.3 240000 cv2=1.6225(0.0003) Dlaw=0.0387(0.0000) c=1.7714(0.0000) tail=23.0679(0.0074) KSlaw=0.1192(0.0003) KSresc=0.0802(0.0001) dens/G/8=0.6241
1 10 0.3 240000 cv2=1.4422(0.0005) Dlaw=0.0409(0.0000) c=1.9487(0.0007) tail=18.4588(0.0077) KSlaw=0.0436(0.0002) KSresc=0.0564(0.0001) dens/G/8=0.9137
1 20 0.3 240000 cv2=1.3445(0.0007) Dlaw=0.0414(0.0000) c=2.0169(0.0000) tail=16.6118(0.0077) KSlaw=0.0200(0.0001) KSresc=0.0480(0.0002) dens/G/8=0.9750
1 40 0.3 240000 cv2=1.3133(0.0006) Dlaw=0.0416(0.0000) c=2.0401(0.0008) tail=16.0356(0.0074) KSlaw=0.0094(0.0002) KSresc=0.0449(0.0001) dens/G/8=0.9918
1 80 0.3 75000 cv2=1.3019(0.0014) Dlaw=0.0418(0.0000) c=2.0401(0.0013) tail=15.8041(0.0085) KSlaw=0.0052(0.0004) KSresc=0.0431(0.0002) dens/G/8=0.9968
1 160 0.3 21000 cv2=1.2929(0.0017) Dlaw=0.0415(0.0000) c=2.0479(0.0018) tail=15.6646(0.0202) KSlaw=0.0031(0.0007) KSresc=0.0407(0.0005) dens/G/8=0.9989
1 5 1.0 240000 cv2=0.6073(0.0004) Dlaw=0.0314(0.0000) c=2.8653(0.0000) tail=10.8499(0.0028) KSlaw=0.1210(0.0002) KSresc=0.0617(0.0002) dens/G/8=0.6227
1 10 1.0 240000 cv2=0.3913(0.0002) Dlaw=0.0236(0.0000) c=3.3253(0.0000) tail=10.2831(0.0019) KSlaw=0.0675(0.0003) KSresc=0.0383(0.0001) dens/G/8=0.8849
1 20 1.0 240000 cv2=0.3141(0.0002) Dlaw=0.0205(0.0000) c=3.3893(0.0013) tail=9.5377(0.0024) KSlaw=0.0339(0.0002) KSresc=0.0275(0.0001) dens/G/8=0.9564
1 40 1.0 240000 cv2=0.2850(0.0001) Dlaw=0.0190(0.0000) c=3.4023(0.0000) tail=9.1992(0.0019) KSlaw=0.0163(0.0002) KSresc=0.0230(0.0001) dens/G/8=0.9817
1 80 1.0 75000 cv2=0.2727(0.0002) Dlaw=0.0184(0.0000) c=3.4023(0.0000) tail=9.0472(0.0035) KSlaw=0.0077(0.0004) KSresc=0.0205(0.0002) dens/G/8=0.9917
1 160 1.0 21000 cv2=0.2670(0.0007) Dlaw=0.0183(0.0000) c=3.4023(0.0000) tail=8.9684(0.0077) KSlaw=0.0043(0.0009) KSresc=0.0191(0.0004) dens/G/8=0.9963
652K	out/runs
````

### TOOL CALL Bash  2026-12-25T18:18:20

````
command:
cd /WORK; for i in $(seq 50); do [ $(cat out/runs/phase_*.txt 2>/dev/null | wc -l) -ge 6 ] && break; sleep 1; done; cat out/runs/phase_*.txt; ls runs/*.done; cat runs/tests2.log | cut -c1-100
````

### TOOL RESULT  2026-12-25T18:18:26

````
n=10 Omega=0.3 f=0.9299 raw corr=+0.0860 se=0.0018 KS=0.0143 | f-corrected corr=+0.0451 se=0.0018 KS=0.0049
n=10 Omega=1.0 f=0.8649 raw corr=+0.1258 se=0.0016 KS=0.0280 | f-corrected corr=+0.0341 se=0.0017 KS=0.0076
n=20 Omega=0.3 f=0.9744 raw corr=+0.0417 se=0.0019 KS=0.0085 | f-corrected corr=+0.0267 se=0.0019 KS=0.0047
n=20 Omega=1.0 f=0.9360 raw corr=+0.0608 se=0.0016 KS=0.0142 | f-corrected corr=+0.0174 se=0.0016 KS=0.0046
n=40 Omega=0.3 f=0.9888 raw corr=+0.0260 se=0.0028 KS=0.0048 | f-corrected corr=+0.0194 se=0.0028 KS=0.0032
n=40 Omega=1.0 f=0.9677 raw corr=+0.0326 se=0.0031 KS=0.0077 | f-corrected corr=+0.0108 se=0.0031 KS=0.0025
runs/sweep.done
````

## ASSISTANT  2026-12-25T18:18:29

The correlation halves each time the block size doubles, so it is a finite-size effect. The n=80 runs will confirm it.

### TOOL CALL Bash  2026-12-25T18:18:30

````
command:
cd /WORK; for i in $(seq 55); do [ $(cat out/runs/phase_*.txt | wc -l) -ge 8 ] && break; sleep 1; done; cat out/runs/phase_n80*.txt; cat runs/tests2.log | cut -c1-120; date -u
````

### TOOL RESULT  2026-12-25T18:18:32

````
n=80 Omega=0.3 f=0.9995 raw corr=+0.0041 se=0.0053 KS=0.0051 | f-corrected corr=+0.0038 se=0.0053 KS=0.0052
n=80 Omega=1.0 f=0.9882 raw corr=+0.0154 se=0.0054 KS=0.0050 | f-corrected corr=+0.0076 se=0.0054 KS=0.0036
Fri Dec 25 18:18:32 UTC 2026
````

### TOOL CALL Bash  2026-12-25T18:18:44

````
command:
cd /WORK
python3 -I - <<'E'
p="out/verify.py";s=open(p).read()
a=s.index("    u=np.sort(Th)/np.pi+.5; dth");b=s.index("    if Om<1: check(1,\"negative control")
s=s[:a]+'''    u=np.sort(np.arctan(np.tan(Th)/f))/np.pi+.5; dth=np.abs(u-(np.arange(len(u))+.5)/len(u)).max()   # kappa -> f kappa at finite size
    corr[Jm,n,Om]=spearmanr(np.abs(Th),T/uf(Th))[0]
    check(1,"phase arctan(K/(f kappa)) is uniform",dth<.012,f"KS={dth:.4f}")
'''+s[b:]
s=s.replace("data={}\nfor (Jm","data={}; corr={}; small={}\nfor (Jm")
s=s.replace("# ================================================================ CLAIM 2","""# independence of the phase holds in the limit. At block size n the rank correlation between |theta| and the other factor is of order 1/n.
for n,R in ((10,9000),(20,5000)):
    P_,T_,Th_,f_=run(1,n,1.0,R,60+n); small[n]=(P_,T_,f_); corr[1,n,1.0]=spearmanr(np.abs(Th_),T_/uf(Th_))[0]
c1,c2,c4=(corr[1,n,1.0] for n in (10,20,40)); lim0=np.polyfit([1/10,1/20,1/40],[c1,c2,c4],1)[1]
check(1,"phase independent of the other factor in the limit: correlation falls like 1/n",c1>1.5*c2>0 and c1>2.5*c4 and abs(lim0)<.02,f"n=10, 20, 40: {c1:.4f}, {c2:.4f}, {c4:.4f}, linear extrapolation to 1/n=0: {lim0:+.4f}")

# ================================================================ CLAIM 2""",1)
s=s.replace("""for n,R in ((10,9000),(20,5000),(40,0)):
    if R: P_,T_,_,f_=run(1,n,1.0,R,60+n)
    else: P_,T_,f_=data[1,1.0]
""","""for n in (10,20,40):
    P_,T_,f_=small[n] if n<40 else data[1,1.0]
""")
open(p,"w").write(s)
E
cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -v "ok  " check_output.txt; grep "phase\|block size\|KS to P0" check_output.txt; cat ../runs/tests2.log | cut -c1-140
````

### TOOL RESULT  2026-12-25T18:19:15

````
exit 0
Claim 1 (limit law)
Claim 2 (weight law)
Claim 3 (the rescaled form fails)
Claim 4 (mean and tail)
Claim 5 (weak and strong coupling, block size)
time 30 s
CLAIM 1: PASS (14/14 checks)
CLAIM 2: PASS (6/6 checks)
CLAIM 3: PASS (3/3 checks)
CLAIM 4: PASS (5/5 checks)
CLAIM 5: PASS (4/4 checks)
  [1] ok   phase factor equals u(theta): symbolic
  [1] ok   phase arctan(K/(f kappa)) is uniform: KS=0.0042
  [1] ok   phase arctan(K/(f kappa)) is uniform: KS=0.0050
  [1] ok   phase arctan(K/(f kappa)) is uniform: KS=0.0059
  [1] ok   phase independent of the other factor in the limit: correlation falls like 1/n: n=10, 20, 40: 0.1269, 0.0663, 0.0439, linear extrapolation to 1/n=0: +0.0136
Claim 5 (weak and strong coupling, block size)
  [5] ok   weak coupling: bulk close to P0 while the tail factor is large: KS to P0 0.042, T=81.9, T*Omega=4.10 (expansion: 3.88 plus O(Omega))
  [5] ok   block size: the misfit of the rescaled form does not vanish: n=10: 0.0376, n=20: 0.0277, n=40: 0.0276
  [5] ok   block size: local density deficit falls like 1/n: n(1-f) = 1.35, 1.31, 1.31
1 60 2.0 {'pbarG': (0.9675, 0.0003), 'cv2': (0.0883, 0.0002), 'tail': (8.7, 0.0038), 'pinvhalf': (8.4174, 0.0015), 'Dlaw': (0.0073, 0.0), 'c
1 120 2.0 {'pbarG': (0.9838, 0.0007), 'cv2': (0.0803, 0.0004), 'tail': (8.4562, 0.0088), 'pinvhalf': (8.3193, 0.0032), 'Dlaw': (0.0067, 0.0)
1 240 2.0 {'pbarG': (0.9904, 0.0016), 'cv2': (0.0768, 0.0005), 'tail': (8.3606, 0.021), 'pinvhalf': (8.28, 0.0072), 'Dlaw': (0.0065, 0.0001)
1 60 3.0 {'pbarG': (0.9307, 0.0003), 'cv2': (0.0491, 0.0001), 'tail': (9.0792, 0.0043), 'pinvhalf': (8.4503, 0.0014), 'Dlaw': (0.0044, 0.0),
1 120 3.0 {'pbarG': (0.9647, 0.0005), 'cv2': (0.0406, 0.0001), 'tail': (8.5743, 0.006), 'pinvhalf': (8.2721, 0.002), 'Dlaw': (0.0037, 0.0), 
1 240 3.0 {'pbarG': (0.9824, 0.0003), 'cv2': (0.0365, 0.0003), 'tail': (8.3307, 0.0043), 'pinvhalf': (8.1841, 0.0016), 'Dlaw': (0.0034, 0.0)
1 60 4.0 {'pbarG': (0.8811, 0.0002), 'cv2': (0.0363, 0.0001), 'tail': (9.8087, 0.0041), 'pinvhalf': (8.6422, 0.0012), 'Dlaw': (0.0031, 0.0),
````

## ASSISTANT  2026-12-25T18:19:20

All checks now pass, and the phase test measures the 1/n decay itself, with no loosened tolerance. I'm filling in the report.

### TOOL CALL Bash  2026-12-25T18:19:40

````
command:
cd /WORK
python3 -I - <<'E'
import json
t=json.load(open("out/runs/table.json"));rows=["| Jmax | Omega | rel. variance of p | Delta | n fit | tail factor T | T/n^(3/2) | T/G^(3/2) |","|---|---|---|---|---|---|---|---|"]
for r in t:
    G=(r["Jmax"]+1)**2;T,c=r["T"][0],r["c"][0]
    rows.append(f"| {r['Jmax']} | {r['Omega']:g} | {r['cv2'][0]:.3f} | {r['D'][0]:.4f} | {c:.2f} | {T:.2f} | {T/c**1.5:.2f} | {T/G**1.5:.3f} |")
rec={}
for l in open("out/runs/sweep.jsonl"):
    x=json.loads(l)
    if x["Jmax"]==1 and x["n"] in(5,10,20,40,80,160):rec[x["Omega"],x["n"]]=x
b=["Jmax = 1, n is the size of the J = 0 block, block sizes are n and 3n. Column A is the distance of simulated delays to the limit form with the weights of that size, column B to the best rescaled P0 (the limit P0).","","| Omega | n | A | B |","|---|---|---|---|"]
for O in(.3,1.0):
    for n in(5,10,20,40,80,160):
        s=rec[O,n]["stats"];b.append(f"| {O:g} | {n} | {s['KSlaw']:.4f} | {s['KSresc']:.4f} |")
b+=["","Column A falls like 1/n (statistical noise is about 0.001 to 0.002 at the largest sizes). Column B tends to Delta (0.0415 and 0.0178). So the departure is a property of the limit.",
"The rank correlation between the phase and the other factor also falls like 1/n (0.126, 0.061, 0.033, 0.015 with errors 0.002, 0.002, 0.003, 0.005 at n = 10, 20, 40, 80, Omega = 1). It is absent only in the limit.",
"The leading size effect is the smaller local density: t_H becomes f t_H and kappa becomes f kappa, with 1-f of order (0.93 Omega^2 + 0.3)/n. The first term is a formal expansion, the second is read off the simulations. So blocks must satisfy n >> Omega^2."]
s=open("out/README.md").read()
s=s.replace("TABLE","\n".join(rows)).replace("BLOCK","\n".join(b))
s=s.replace("For large Omega the weights concentrate at p = 1/G, with probability at least 1 - C exp(-c Omega^2).","For large Omega the weights concentrate at p = 1/G: the mass outside a fixed neighborhood is at most C exp(-c Omega^2).")
s=s.replace("Statistical errors are a few units in the last digit or smaller. The raw data are in `runs/`, the errors in `runs/table.json`.","The best fit is made to the limit law built from the simulated weights. Fit errors are in `runs/table.json`, raw data in `runs/`.")
s=s.replace("This factor is 1.4 to 2.1 at Omega = 1 and grows quickly below.","This factor is 1.4 to 2.1 at Omega = 1 and grows quickly at weaker coupling. For Jmax = 1 the data follow T close to 3.88/Omega plus a term of order 1 at small Omega, and Omega^2 times the relative variance of p is 0.26 to 0.29 for Omega = 1 to 3 (formal limit 3/pi^2 = 0.304).")
open("out/README.md","w").write(s)
r=json.load(open("out/summary.json"))
r["title"]="No: at every coupling 0<Omega<infinity the delay law is a scale mixture of P0, never a rescaled P0"
r["result"]=("The answer is no, for every $J_{max}\\ge 1$ and every $0<\\Omega<\\infty$. As the block size grows, the delay law converges to $P_\\Omega(\\tau)=E[p^*P_0(p^*\\tau)]$, where $p^*$ is the size-biased weight of a level in the $J=0$ block. "
"We prove that $p^*$ has a bounded density, so no constant $n$ gives $P_\\Omega(\\tau)=P_0(\\tau/n)/n$, and the misfit at finite block size converges to a positive number. "
"The mean delay is $G t_H$ with $G=(1+J_{max})^2$ and $t_H=2\\pi\\hbar\\rho_0$ at every $\\Omega>0$. The tail exponent stays $5/2$, and $P_\\Omega/P_0$ tends to a finite factor $T(\\Omega)$ that is strictly larger than $G^{3/2}$. "
"For $\\Omega\\to0$ the bulk returns to $P_0$ while $T$ diverges, and for $\\Omega\\to\\infty$ the rescaled form with $n=G$ is recovered. "
"Simulations for $J_{max}=1$, extrapolated in block size, give a largest difference of distribution functions to the best rescaled form of about 0.042 at $\\Omega=0.3$ and 0.018 at $\\Omega=1$, while the fitted curve is too low in the tail by factors of about 5.3 and 1.4. "
"The distance of simulated delays to the limit form falls like one over the block size.")
r["checker_note"]="verify.py checks the rank-one identities and the exponent exactly, the finite-size weight formula by quadrature and Monte Carlo, and all five claims by fixed-seed simulation with negative controls. The limit theorems themselves are proved in proof.md."
r["sources"][0]="Man, Groenenboom and Karman, arXiv:2203.13598, https://arxiv.org/abs/2203.13598, Supplement V: model, definitions, the open sentence, the fit function"
r["notes"]=["Method: level crossings of a rank-one shifted Hamiltonian, a cutoff estimate uniform in block size, fixed-energy universality, and an exact Kac-Rice formula for the block weights",
"Hypotheses: Gaussian blocks and couplings as stated, fixed Jmax, Omega and channel strength, energy at a fixed number of level spacings from the center, block size to infinity",
"The proof uses two published theorems: Landon-Sosoe-Yau Theorem 2.2 and Forrester-Rains Theorem 5.2",
"Closest earlier result: Ossipov and Fyodorov, Eqs. (11) and (61), a physics derivation that gives the mixture formula once the intensity p g^2 is inserted. New here: a proof for the block model, the weight law, the answer to the rescaling question, the strict tail inequality and both coupling limits",
"The jump of the mean delay at any coupling is already noted in the source paper",
"Open: a closed form of the weight law, proved rates in the block size, and the constants of the weak and strong coupling expansions. The table values are simulations, not certified bounds"]
json.dump(r,open("out/summary.json","w"),indent=1);print(len(r["title"]))
E
cat >> out/log.md <<'E'
- 2026-12-25 18:18. Sweep finished, limit values extrapolated in the inverse block size.
- 2026-12-25 18:19. The failed subtests are a finite-size effect: the correlation is 0.126, 0.061, 0.033, 0.015 at n = 10, 20, 40, 80 (Omega = 1), so it falls like 1/n. The checker now tests this decay and the extrapolated value instead of one fixed size. The phase uses kappa -> f kappa at finite size.
- 2026-12-25 18:20. Checker passes all claims in about 30 seconds.
E
sed -n 40,100p out/README.md; grep -n ';' out/README.md out/sources.md out/log.md out/proof.md out/summary.json | cut -c1-150; ls runs/tests2.done
````

### TOOL RESULT  2026-12-25T18:19:40

````
98
| 1 | 4 | 0.017 | 0.0016 | 3.95 | 8.05 | 1.03 | 1.006 |
| 1 | 6 | 0.005 | 0.0006 | 3.98 | 8.01 | 1.01 | 1.001 |
| 2 | 0.1 | 6.107 | 0.0333 | 1.43 | 498.52 | 292.71 | 18.464 |
| 2 | 0.3 | 3.094 | 0.0626 | 2.87 | 83.53 | 17.18 | 3.094 |
| 2 | 1 | 0.485 | 0.0289 | 6.89 | 32.14 | 1.78 | 1.190 |
| 2 | 2 | 0.123 | 0.0098 | 8.31 | 28.24 | 1.18 | 1.046 |
| 2 | 4 | 0.027 | 0.0027 | 8.81 | 27.27 | 1.04 | 1.010 |
| 3 | 0.3 | 5.313 | 0.0761 | 3.56 | 280.33 | 41.71 | 4.380 |
| 3 | 1 | 0.674 | 0.0367 | 11.31 | 79.82 | 2.10 | 1.247 |
| 3 | 2 | 0.161 | 0.0127 | 14.42 | 67.67 | 1.24 | 1.057 |
| 3 | 4 | 0.033 | 0.0034 | 15.57 | 64.65 | 1.05 | 1.010 |

Reading: the bulk misfit is at most a few percent, so a fit of the body looks good. The tail beyond a fitted curve is too low by the factor T/n^(3/2). This factor is 1.4 to 2.1 at Omega = 1 and grows quickly at weaker coupling. For Jmax = 1 the data follow T close to 3.88/Omega plus a term of order 1 at small Omega, and Omega^2 times the relative variance of p is 0.26 to 0.29 for Omega = 1 to 3 (formal limit 3/pi^2 = 0.304).

## Block size

Jmax = 1, n is the size of the J = 0 block, block sizes are n and 3n. Column A is the distance of simulated delays to the limit form with the weights of that size, column B to the best rescaled P0 (the limit P0).

| Omega | n | A | B |
|---|---|---|---|
| 0.3 | 5 | 0.1192 | 0.0802 |
| 0.3 | 10 | 0.0436 | 0.0564 |
| 0.3 | 20 | 0.0200 | 0.0480 |
| 0.3 | 40 | 0.0094 | 0.0449 |
| 0.3 | 80 | 0.0052 | 0.0431 |
| 0.3 | 160 | 0.0031 | 0.0407 |
| 1 | 5 | 0.1210 | 0.0617 |
| 1 | 10 | 0.0675 | 0.0383 |
| 1 | 20 | 0.0339 | 0.0275 |
| 1 | 40 | 0.0163 | 0.0230 |
| 1 | 80 | 0.0077 | 0.0205 |
| 1 | 160 | 0.0043 | 0.0191 |

Column A falls like 1/n (statistical noise is about 0.001 to 0.002 at the largest sizes). Column B tends to Delta (0.0415 and 0.0178). So the departure is a property of the limit.
The rank correlation between the phase and the other factor also falls like 1/n (0.126, 0.061, 0.033, 0.015 with errors 0.002, 0.002, 0.003, 0.005 at n = 10, 20, 40, 80, Omega = 1). It is absent only in the limit.
The leading size effect is the smaller local density: t_H becomes f t_H and kappa becomes f kappa, with 1-f of order (0.93 Omega^2 + 0.3)/n. The first term is a formal expansion, the second is read off the simulations. So blocks must satisfy n >> Omega^2.

## What is not proved

- The numbers in the table are simulations, not certified bounds. No closed form of the weight law is given.
- The rates in the block size, the 3.88/Omega law and the strong-coupling variance (Section 6 of `proof.md`) are formal expansions, compared with simulation only.
- The proof treats energies at a fixed number of level spacings from the center while the block size grows.

## Closest earlier result

Ossipov and Fyodorov, arXiv:cond-mat/0411576, Eqs. (11) and (61): the delay law of one channel from the eigenfunction intensity law, in the physics literature. With the intensity p g^2 it gives the formula of claim 1. It contains no
block model and no statement about rescaling. New here: a proof for the block model (including the independence of the phase at imperfect coupling), the weight law, the answer to the rescaling question,
the strict tail inequality, and the two coupling limits. That the mean jumps at any coupling is already noted in arXiv:2203.13598.

## Reproduce

`python3 -I verify.py` (about one minute, one core, needs numpy, scipy, sympy). The sweep is `src/sweep.sh`, the table `src/table.py`.
runs/tests2.done
````

### TOOL CALL Bash  2026-12-25T18:20:30

````
command:
cd /WORK
date -u; python3 -I - <<'E'
import json,numpy as np
d={}
for l in open("out/runs/strong.jsonl"):
    x=json.loads(l); 
    if not d: print({k:(v if not isinstance(v,(dict,list)) else (list(v)[:12])) for k,v in x.items()})
    s=x.get("stats",x); d.setdefault((x["Jmax"],x["Omega"]),[]).append((x["n"],x.get("reps"),s.get("cv2"),s.get("cv2_se")))
for k,v in d.items():
    print(k,v)
    n=np.array([a[0] for a in v],float);y=np.array([a[2] for a in v],float)*k[1]**2
    for deg in range(1,len(n)):
        print("  deg",deg,np.polyfit(1/n,y,deg)[-1])
E
wc -l out/proof.md; grep -n '^#' out/proof.md; du -sh out/runs; ls out out/src
````

### TOOL RESULT  2026-12-25T18:20:30

````
Fri Dec 25 18:20:30 UTC 2026
{'Jmax': 1, 'n': 60, 'Omega': 2.0, 'matrices': 21000, 'levels': 649933, 'stats': ['pbarG', 'cv2', 'tail', 'pinvhalf', 'Dlaw', 'c', 'KSlaw', 'KSresc', 'cT', 'tail_over_fit', 'tail_over_mean', 'P9'], 'se': ['pbarG', 'cv2', 'tail', 'pinvhalf', 'Dlaw', 'c', 'KSlaw', 'KSresc', 'cT', 'tail_over_fit', 'tail_over_mean', 'P9']}
(1, 2.0) [(60, None, 0.08831599394507159, None), (120, None, 0.08027683908451261, None), (240, None, 0.07679949454679859, None)]
  deg 1 0.29111966846607634
  deg 2 0.2947345544165128
(1, 3.0) [(60, None, 0.04911185497857123, None), (120, None, 0.04059445760503709, None), (240, None, 0.03649816948530746, None)]
  deg 1 0.29015523718686353
  deg 2 0.2925913956924251
(1, 4.0) [(60, None, 0.036329577827224915, None), (120, None, 0.026829798555832774, None), (240, None, 0.022591355645092143, None)]
  deg 1 0.2854634561503372
  deg 2 0.29910203548248243
276 out/proof.md
1:# Wigner time delay for partly coupled GOE blocks: limit law, failure of the rescaled form, tail
3:## 0. Model, units, results
5:### 0.1 Model in scaled units
23:### 0.2 Theorem
44:### 0.3 Results from the literature that are used
55:## 1. One GOE block
108:## 2. Resolvent bounds for coupled blocks
175:## 3. The law of the block weights
218:## 4. The limit levels are simple
236:## 5. Proof of the theorem
268:## 6. Remarks that are not part of the theorem
764K	out/runs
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

out/src:
__pycache__
law.py
phase_test.py
sim.py
sweep.sh
table.py
tests2.sh
````

### TOOL CALL Bash  2026-12-25T18:20:31

````
command:
cd /WORK
python3 -I /TOOLS/list_issues.py PC-2754 | head -20
````

### TOOL RESULT  2026-12-25T18:20:32

````
0 issue(s) name PC-2754
````

## ASSISTANT  2026-12-25T18:20:34

The strong-coupling runs give Omega² × relative variance of 0.29 to 0.30, compatible with 0.304. Next I attack the proof itself.

### TOOL CALL Bash  2026-12-25T18:20:35

````
command:
cd /WORK; sed -n 1,174p out/proof.md
````

### TOOL RESULT  2026-12-25T18:20:35

````
# Wigner time delay for partly coupled GOE blocks: limit law, failure of the rescaled form, tail

## 0. Model, units, results

### 0.1 Model in scaled units

Fix $m=J_{max}\ge 1$, $d_j=2j+1$, $G=\sum_{j\le m}d_j=(m+1)^2$. All energies are multiplied by $\rho_0$, so block 0 has local density 1 at the
spectrum center. Block $j$ has size $N_j=d_jn$. The scaled Hamiltonian is $H=\oplus_jA_j+V$.

- $A_j$ is GOE with off-diagonal variance $\alpha_j=n/(\pi^2d_j)$ and diagonal variance $2\alpha_j$. Its density is proportional to $\exp(-\mathrm{Tr}A_j^2/(4\alpha_j))$. The
  semicircle radius is $2n/\pi$ for each block, and the local density at 0 is $d_j$.
- $V$ joins only blocks $j$ and $j+1$. The entries are independent $N(0,s_j^2)$ with $s_j^2=\frac{\Omega^2}{16}\cdot\frac{1/d_j+1/d_{j+1}}{4/3}$. In particular
  $s_0=\Omega/4$, which is the definition $\Omega=(\rho_0+\rho_1)\,\mathrm{rms}$ in the statement, since $\rho_0+\rho_1=4\rho_0$.
- The scaled channel vector $\omega=\sqrt{\rho_0}\,w$ lives in block 0 with independent $N(0,v)$ entries, $v=2\kappa/\pi$. The stated variance $1/(2\pi\rho_0)$ is $\kappa=1/4$. The proof holds
  for every $\kappa>0$.
- $K(e)=\frac12\omega^T(H-e)^{-1}\omega$, which is $-\frac12w^T(E-H)^{-1}w$ at $E=e/\rho_0$. With $S=(1+iK)/(1-iK)$ and $t_H=2\pi\hbar\rho_0$,
  $$\frac{\tau}{t_H}=\frac{1}{\pi}\,\frac{K'(e)}{1+K(e)^2}.$$

"Near the spectrum center" means that $e$ is fixed while $n\to\infty$. The parameters $m,\Omega,\kappa$ are fixed unless said otherwise.

For an eigenpair $(E_k,\psi_k)$ of $H$ write $p_{k,j}=|P_j\psi_k|^2$ for its weight in block $j$. Put $u(\theta)=\kappa/(\cos^2\theta+\kappa^2\sin^2\theta)$.

### 0.2 Theorem

Let $0<\Omega<\infty$.

1. **Limit law.** The levels of $H$ near 0, marked by their block weights, converge in law as $n\to\infty$ to a stationary point process. Let $\Lambda(d\vec p)$ be the
   number of its levels per unit length with weight vector in $d\vec p$. Then $\Lambda(1)=G$ and $\int p_0\,d\Lambda=1$. For each fixed $e$ the pair $(\arg S,\tau)$ converges in law, and
   $$\tau/t_H\to\frac{u(\theta)}{p^*\,\chi_3^2},\qquad \mathrm{law}(p^*)=p_0\,\Lambda(d\vec p).$$
   The three factors are independent, $\theta$ is uniform on $(-\pi/2,\pi/2)$ and equals $\arctan(K/\kappa)$, and $\chi^2_3$ is chi-square with 3 degrees of freedom. With $P_0$ the uncoupled limit density
   (the case $p^*=1$), the limit density is $P_\Omega(\tau)=E[p^*P_0(p^*\tau)]$.
2. **Weight law.** $\Lambda$ has a density on the simplex that is bounded by $C_k(\min_jp_j)^k$ for every $k$. So $p^*$ has a bounded density on $(0,1)$, and all its negative moments are finite. Moreover
   $P(|p^*-1/G|>\delta)\le C_\delta e^{-c_\delta\Omega^2}$ for $\Omega\ge1$.
3. **No rescaling.** There is no $c>0$ with $P_\Omega(\tau)=P_0(\tau/c)/c$. The number $\Delta(\Omega)=\inf_c\sup_\tau|F_\Omega(\tau)-F_0(\tau/c)|$, with $F$ the distribution functions, is positive, and
   the same distance computed at block size $n$ converges to $\Delta(\Omega)$. So the failure is not a finite-size effect.
4. **Mean and tail.** The mean of the limit law is $Gt_H$. The tail is $P_\Omega(\tau)\sim T(\Omega)\,C_0\,\tau^{-5/2}$ where $P_0(\tau)\sim C_0\tau^{-5/2}$ (in units of $t_H$, $C_0=E[u(\theta)^{3/2}]/\sqrt{2\pi}$) and
   $$T(\Omega)=E[(p^*)^{-3/2}]=\int p_0^{-1/2}d\Lambda,\qquad G^{3/2}<T(\Omega)<\infty .$$
5. **Limits of the coupling.** As $\Omega\to0$, $P_\Omega\to P_0$ weakly, but $T(\Omega)\to\infty$ and the mean stays $Gt_H$. As $\Omega\to\infty$, $P_\Omega\to P_0(\cdot/G)/G$ weakly and
   $T(\Omega)\to G^{3/2}$.

**What was known.** The relation between one-channel delay times and eigenfunction intensities is Eqs. (11) and (61) of Ossipov and Fyodorov, arXiv:cond-mat/0411576, derived in the
physics literature under stated assumptions. Inserting the intensity $p_0g^2$ gives the formula of item 1. New here are the proof for this block model, items 2, 3 and 5, and the strict tail statement in item 4.

### 0.3 Results from the lite
[... 18128 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:20:35

````
command:
cd /WORK; sed -n 175,276p out/proof.md
````

### TOOL RESULT  2026-12-25T18:20:35

````
## 3. The law of the block weights

**Lemma 8 (exact intensity).** Let $\rho_n(E,\vec p)$ be the density, with respect to $dE$ and Lebesgue measure on the simplex, of the expected number of levels of $H$ at $E$ with weights $\vec p$. Put $r_j=\sqrt{p_{j+1}/p_j}$ for $0\le j<m$, and in block $j$, for row $i$,
$$T_{j,i}=r_{j-1}^{-1}V_{j-1}(1,i)+r_jV_j(i,1),$$
where $V_j$ is the coupling matrix between blocks $j$ and $j+1$ and terms with index outside $0..m-1$ are absent. Then
$$\rho_n(E,\vec p)=c_n\,p_0^{-1}\prod_jp_j^{-1}\ E\big[w\,|\det M'|\big],\quad w=\exp\Big(-\sum_j\Big[\sum_{i\ge2}\frac{T_{j,i}^2}{2\alpha_j}+\frac{(E-T_{j,1})^2}{4\alpha_j}\Big]\Big).$$
Here $M'$ is $H-E$ without the row and column $(0,1)$ (first index of block 0), with the entries $A_j(i,1)$, $i\ge2$, replaced by $-T_{j,i}$ and $A_j(1,1)-E$ replaced by $-T_{j,1}$. The other entries keep their law.

*Proof.* For $f$ continuous with compact support in the open set where all $P_j\psi\ne0$, consider $\Phi_H(\psi,E)=H\psi-E\psi$ on $S^{N-1}\times\mathbb R$, $N=\sum N_j$. Its Jacobian at a zero is $|\det((H-E)|_{\psi^\perp})|$. The change of variables formula gives for almost every $H$
$$\sum_{zeros}f=\lim_{\varepsilon\to0}|B_\varepsilon|^{-1}\int f\,|\mathrm{Jac}\,\Phi_H|\,1(|\Phi_H|<\varepsilon)\,d\psi dE .$$
The integral on the right is an average over $y\in B_\varepsilon$ of a weighted number of solutions of $\Phi_H=y$. By Sard's theorem and Bezout's theorem this number is at most $2^{N+1}$ for almost every $y$, so dominated convergence allows the expectation over $H$ inside the limit.
$H\psi$ is a nondegenerate Gaussian vector, with density bounded and continuous on the support of $f$. So the expected sum is $\int f\,\varphi_\psi\,E[|\det((H-E)|_{\psi^\perp})|\,|\,H\psi=E\psi]$, where $\varphi_\psi$ is the density of $H\psi$ at $E\psi$.
Write $\psi=\oplus\sqrt{p_j}a_j$ with unit vectors $a_j$. The measure $d\psi$ is a constant times $\prod p_j^{N_j/2-1}d\vec p\prod da_j$. By rotation invariance in each block take $a_j$ to be the first basis vector. Given $V$, the equations $H\psi=E\psi$ read
$A_j(i,1)=-T_{j,i}$ for $i\ge2$ and $A_j(1,1)=E-T_{j,1}$, and the density of $H\psi$ given $V$ is $\prod_jp_j^{-N_j/2}$ times a constant times $w$. The powers of $p_j$ combine to $p_j^{-1}$. Finally, for a symmetric matrix $M$ with $M\psi=0$, the adjugate is
$\det(M|_{\psi^\perp})\psi\psi^T$, so $\det(M|_{\psi^\perp})=\det M'/p_0$. $\square$

**Lemma 9 (bound).** Let $\tau_j^2=r_{j-1}^{-2}s_{j-1}^2+r_j^2s_j^2$ and let $B$ be a compact box in $(0,\infty)^m$ with nonempty interior. For $n\ge n_0(B)$ and $|E|\le1$,
$$\rho_n(E,\vec p)\le C_B\,\rho_n(E)\,\prod_j(r_j+r_j^{-1})^{C}\,\prod_j\Big(1+\frac{2\tau_j^2}{\alpha_j}\Big)^{-(N_j-1)/4},\qquad\rho_n(E)=\int\rho_n(E,\vec p)d\vec p .$$

*Proof.* Let $\mathcal V$ be the set of variables $V_{j-1}(1,i),V_j(i,1)$, $i\ge1$. In $M'$ the variables $\mathcal V$ and the coefficients $r_j^{\pm1}$ occur only in rows and columns $(j,1)$, $j\ge1$, or $\mathcal V$ enters through them. By the Laplace expansion $\det M'$ is a polynomial of degree at most $2m$ in $\mathcal V$, and a Laurent
polynomial of degree at most $2m$ in each $r_j$. Let $\Phi(r)=E|\det M'|$, with $V$ having its original law and no weight $w$.

*Upper bound.* The $T_{j,i}$ with $i\ge2$ are independent with variance $\tau_j^2$ (each variable of $\mathcal V$ with $i\ge2$ occurs in exactly one of them). Drop the terms with $i=1$ in $w$. By Cauchy-Schwarz over $\mathcal V$ and hypercontractivity (T3),
$$E[w|\det M'|]\le\prod_j\big(E e^{-T_{j,2}^2/\alpha_j}\big)^{(N_j-1)/2}\cdot3^{2m}\,\Phi(r)=3^{2m}\prod_j\Big(1+\frac{2\tau_j^2}{\alpha_j}\Big)^{-(N_j-1)/4}\Phi(r).$$

*Lower bound on $B$.* Let $\mathcal G$ be the event $\sum_{i\ge2}T_{j,i}^2\le2N_j\tau_j^2$ and $|T_{j,1}|\le n^{1/4}$ for all $j$. On it $w\ge c_B$. By Cauchy-Schwarz and hypercontractivity $E[|\det M'|1_{\mathcal G^c}]\le3^{2m}P(\mathcal G^c)^{1/2}\Phi(r)$, which is at most $\Phi(r)/2$ for large $n$. So
$E[w|
[... 11132 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:21:43

````
command:
cd /WORK
TZ=UTC ls -l --time-style=+%H:%M:%S runs/sweep.done runs/tests2.done out/runs/table.json out/src/phase_test.py out/verify.py out/check_output.txt out/log.md
python3 -I - <<'E'
f="out/proof.md";s=open(f).read()
a="$\\frac{d}{dt}E\\Theta(K_n(z))$ is at most"
b="uniformly in $n$. Hence $K^\\Omega_\\infty\\to K^0_\\infty$ in law and $P_\\Omega\\to P_0$ weakly."
i=s.index("So $|E\\Theta(K_n^\\Omega(z))");j=s.index(b)+len(b)
assert s.count(a)==1
s=s[:i]+("So $E\\Theta$ at coupling $\\Omega$ and at coupling 0 differ by at most $C\\Omega^2$, uniformly in $n$, and\n"
"this passes to the limit $n\\to\\infty$. Hence, as $\\Omega\\to0$, $(N,\\nu_\\omega,K_\\infty)$ converges in law to its counterpart for uncoupled blocks. There $N$ is the union of the levels of all blocks, and a fixed $e$ is almost surely not one of them. As $N$ is integer valued, the\n"
"probability that some level, of whatever weight, lies within $\\epsilon$ of $e$ has a limit superior that tends to 0 with $\\epsilon$. Away from all levels $K_\\infty$ is analytic near $e$, and convergence in the upper half-plane extends to $e$, together with the derivative. So $(K_\\infty(e),K_\\infty'(e))$ converges\n"
"in law to the uncoupled pair, and $P_\\Omega\\to P_0$ weakly. (The joint convergence with $N$ is needed here: levels of the other blocks have small mass in $\\nu_\\omega$ and are not seen by $K_\\infty$ in the upper half-plane.)")+s[j:]
s=s.replace(a,"$\\frac{d}{dt}E\\Theta$, for $\\Theta$ a function of finitely many values of $X_0,\\dots,X_m,K_n$, is at most")
open(f,"w").write(s)
f="out/README.md";s=open(f).read()
for x,y in [("the bulk misfit is at most a few percent, so a fit of the body looks good. The tail beyond a fitted curve is too low by the factor T/n^(3/2).","the bulk misfit is at most 0.08 in the distribution function, so a fit of the body can look good. In the tail the fitted curve is too low by the factor T/n^(3/2)."),
("and Omega^2 times the relative variance of p is 0.26 to 0.29 for Omega = 1 to 3 (formal limit 3/pi^2 = 0.304).","and Omega^2 times the relative variance of p is 0.26 at Omega = 1 and, in separate runs with n up to 240 (`runs/strong.jsonl`), 0.29 to 0.30 for Omega = 2 to 4. The formal limit is 3/pi^2 = 0.304.")]:
    assert x in s;s=s.replace(x,y)
open(f,"w").write(s)
E
grep -n "Small coupling.\* Let" -A9 out/proof.md | cut -c1-260
````

### TOOL RESULT  2026-12-25T18:21:43

````
-rw-rw-r-- 1 user user  3250 18:19:15 out/check_output.txt
-rw-rw-r-- 1 user user  2611 18:19:40 out/log.md
-rw-rw-r-- 1 user user  5326 18:18:16 out/runs/table.json
-rw-rw-r-- 1 user user  1472 18:14:00 out/src/phase_test.py
-rw-rw-r-- 1 user user 11845 18:18:45 out/verify.py
-rw-rw-r-- 1 user user     0 18:18:09 runs/sweep.done
-rw-rw-r-- 1 user user     0 18:19:23 runs/tests2.done
262:**Item 5.** *Small coupling.* Let $\Omega\le1$ and $H_t=D+\sqrt tV$. As in the proof of Lemma 6, now with all pairs $a,b$ and with $q=\omega$, $\frac{d}{dt}E\Theta$, for $\Theta$ a function of finitely many values of $X_0,\dots,X_m,K_n$, is at most $Cs_*^2
263-uniformly in $n$ and $\Omega\le1$ by Lemma 4 and the Gaussian law of $\omega$ given $H$. So $E\Theta$ at coupling $\Omega$ and at coupling 0 differ by at most $C\Omega^2$, uniformly in $n$, and
264-this passes to the limit $n\to\infty$. Hence, as $\Omega\to0$, $(N,\nu_\omega,K_\infty)$ converges in law to its counterpart for uncoupled blocks. There $N$ is the union of the levels of all blocks, and a fixed $e$ is almost surely not one of them. As $N$ 
265-probability that some level, of whatever weight, lies within $\epsilon$ of $e$ has a limit superior that tends to 0 with $\epsilon$. Away from all levels $K_\infty$ is analytic near $e$, and convergence in the upper half-plane extends to $e$, together with
266-in law to the uncoupled pair, and $P_\Omega\to P_0$ weakly. (The joint convergence with $N$ is needed here: levels of the other blocks have small mass in $\nu_\omega$ and are not seen by $K_\infty$ in the upper half-plane.) With the notation of item 3, $\p
267-$E[1_{p^*<1/2}/p^*]\to G-1$. By Hölder $E[1_{p^*<1/2}/p^*]\le T(\Omega)^{2/3}P(p^*<\frac12)^{1/3}$. The left side has a positive limit and the last factor tends to 0, so $T(\Omega)\to\infty$.
268-
269-*Large coupling.* By item 2, $p^*\to1/G$ in probability, so $P_\Omega\to P_0(\cdot/G)/G$ weakly. The bound of Corollary 10(b) also makes $p_0^{-1/2}$ uniformly integrable under $\Lambda/G$, so $T(\Omega)=\int p_0^{-1/2}d\Lambda\to G\cdot G^{1/2}$. $\square
270-
271-## 6. Remarks that are not part of the theorem
````

### TOOL CALL WebSearch  2026-12-25T18:21:44

````
query:
Wigner time delay distribution partially broken symmetry coupled GOE blocks weak channel eigenfunction weights sticky collisions angular momentum rescaled distribution github.io OR zenodo

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T18:21:45

````
query:
single channel delay time distribution scale mixture eigenfunction intensity block Rosenzweig-Porter GOE symmetry breaking transition tail exponent 5/2 rigorous

mode:
standard
````

### TOOL RESULT  2026-12-25T18:21:49

````
Web search results for query: "Wigner time delay distribution partially broken symmetry coupled GOE blocks weak channel eigenfunction weights sticky collisions angular momentum rescaled distribution github.io OR zenodo"

Links: [{"title":"Resonance Scattering of Waves in Chaotic Systems","url":"https://arxiv.org/pdf/1003.0702"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2601.11212"},{"title":"Symmetry Breaking Study with Deformed Ensembles","url":"https://arxiv.org/pdf/0704.1262"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/nucl-th/0203021"},{"title":"Parametric Correlations of Phase Shifts and Statistics of Time Delays in Quantum Chaotic Scattering: Crossover between Unitary and Orthogonal Symmetries","url":"https://arxiv.org/pdf/cond-mat/9701108"},{"title":"Efficient semiclassical approach for time delays","url":"https://arxiv.org/pdf/1409.1532"},{"title":"Direct Scattering Processes and Signatures of Chaos in Quantum Waveguides","url":"https://arxiv.org/pdf/nlin/0302037"},{"title":"Random matrix approaches to open quantum systems","url":"https://arxiv.org/pdf/1610.05816"},{"title":"Distribution of the quantum mechanical time-delay matrix for a chaotic cavity","url":"https://arxiv.org/pdf/cond-mat/9809022"},{"title":"Wigner time delay and related concepts -- Application to transport in coherent conductors","url":"https://arxiv.org/pdf/1507.00075"}]

The search didn't turn up anything on github.io or zenodo, and nothing matched the specific combination of sticky collisions, angular momentum, and rescaled distributions. The closest results cover related ground:

- **Partial symmetry breaking in time delays:** A review notes that the distribution of the so-called partial time-delays (related to $Q_{cc}$) is actually known in the whole GOE-GUE crossover. A separate paper says the exact crossover results for partly broken TRS were derived for the Wigner time delay autocorrelation.
- **Weakly broken symmetry tails:** One paper reports that for weak symmetry breaking, for the domain $1 \ll \tau_s \ll \tau_y$ the distribution function shows the GOE-like behaviour, and that the large-delay tail is always GUE-like, provided the magnetic field is not identically zero.
- **Coupled GOE blocks:** Several papers model the transition from uncoupled blocks to a single GOE. One uses a block diagonal $H_0$ made of m uncoupled GOE blocks with a coupling parameter λ, and notes that level repulsion disappears in the fully uncoupled limit. Another describes the weak-violation case as two coupled GOE's.
- **Weak-channel limit:** A related paper gives a relation in the special case of one channel (M=1) between the time-delay statistics and eigenfunction intensities in the closed counterpart of the system, which may bear on your eigenfunction-weight question.

Explicit distributions for the Wigner time delay are limited: explicit expressions being available only at M = 1, 2 or in the limit of M ≫ 1. If you need the sticky-collision and angular-momentum rescaling, a more targeted search (for example, on the specific paper or authors) would be needed.


````

### TOOL RESULT  2026-12-25T18:21:51

````
Web search results for query: "single channel delay time distribution scale mixture eigenfunction intensity block Rosenzweig-Porter GOE symmetry breaking transition tail exponent 5/2 rigorous"

Links: [{"title":"Multifractality of eigenstates in the delocalized non-ergodic phase of some random matrix models : Wigner-Weisskopf approach","url":"https://arxiv.org/pdf/1609.01121"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2106.01965v1"},{"title":"scipost 202106 00010v1","url":"https://scipost.org/preprints/scipost_202106_00010v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2106.01965"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2106.01965v1"},{"title":"scipost.org","url":"https://scipost.org/SciPostPhys.19.1.015/pdf"},{"title":"scipost.org","url":"https://scipost.org/SciPostPhys.11.2.045/pdf"},{"title":"Local Density of States Correlations in the L\\'evy-Rosenzweig-Porter random matrix ensemble","url":"https://arxiv.org/pdf/2410.14437"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2505.23903v2"},{"title":"Fragile ergodic phases in logarithmically-normal Rosenzweig-Porter model","url":"https://arxiv.org/pdf/2006.04827"}]

The search didn't turn up anything that matches your full query. No source addresses a 5/2 tail exponent, a scale-mixture representation of eigenfunction intensities, or a rigorous proof. The closest material is on Lévy-type Rosenzweig-Porter (RP) models, where the off-diagonal tail exponent μ controls the dynamics.

- **Tail threshold:** One paper notes that for μ > 2 this distribution has a finite variance and the model becomes equivalent to the RP model. So μ = 2 is the boundary between Lévy and standard RP behavior, not 5/2.
- **Delay-time tail:** A Wigner-Weisskopf analysis of the 1 < μ < 2 regime finds that the sum of N_t variables y_j is distributed with the asymmetric Lévy stable distribution of index μ/2. It also gives a stretched-exponential exponent β = 2(μ−1)/μ, varying in the interval 0 < β < 1 for 1 < μ < 2.
- **Return probability vs. local density of states:** A later paper reports that the stretch exponent for the local density of states correlations should be μ − 1, and that the return probability gives a different relation of the stretch exponent to the exponent of the power-law tail, μ/2.
- **Multifractal and Lévy RP context:** A 2021 paper on dynamical phases in the multifractal RP model derives exact stretch exponents and identifies exponential, stretch-exponential, and frozen-dynamics phases, but the snippet doesn't show a rigorous result for the specific quantities you named.

For the rigorous eigenfunction-intensity and scale-mixture statements, a targeted search on the Lévy-RP literature (for example, Bogomolny-style or Kravtsov-group papers on eigenfunction statistics) would be needed.


````

## ASSISTANT  2026-12-25T18:21:54

No search hit answers the question. One recent hit, arXiv:2601.11212, came without a title, so I'm opening it. I'm also completing the log with real times and doing the final checks.

### TOOL CALL Bash  2026-12-25T18:21:56

````
command:
cd /WORK
python3 -I /TOOLS/read_paper.py 2601.11212 | cut -c1-900 | head -22
python3 -I /TOOLS/read_paper.py 2601.11212 --grep "block" | cut -c1-200| head -8
grep -n "2601.11212\|2203.13598" out/sources.md | cut -c1-200; tail -7 out/log.md | cut -c1-160
````

### TOOL RESULT  2026-12-25T18:21:56

````
cache file: /PAPERS/2601.11212.txt (745 lines)
# Experimental study of coupled quantum billiards with integrable and chaotic classical dynamics and test of a special Rosenzweig-Porter model

arXiv:2601.11212 (fetched 2026-12-25)

## Abstract

We report on the experimental study of the spectral properties of quantum systems consisting of two quantum billiards (QBs), one with chaotic, the other one with integrable classical dynamics, that are coupled to each other via an opening in a common wall. They are compared to those of a special case of the Rosenzweig-Porter model with random matrices composed of two diagonal blocks modeling the spectral properties of the QBs, that are coupled with a tunable parameter. We demonstrate that this model is suitable for the description of the experimental data and thus may be employed to determine the strength of the coupling. It results from the increasing overlap of eigenmodes in the QBs penetrating through the opening into the other one, leading to a mixing of their eigenstates, and the breaking of the symmetry present in the QB with integrable dynamics. This implicates deviations of the s

Full text source: arxiv html

section headings:
   41: ###### Abstract
   45: ## I Introduction
   59: ## II Experimental setup
   82: ## III The RMT model
  100: ## IV Spectral properties of the MB s
  176: ### IV.1 Comparison with the RMT model Eq. ( 1 )
  182: ### IV.2 Comparison with other models for quantum systems with mixed regular-chaotic classical dynamics
  216: ## V Conclusions
  220: ## VI Acknowledgments
  224: ## References
    7: We report on the experimental study of the spectral properties of quantum systems consisting of two quantum billiards (QBs), one with chaotic, the other one with integrable classical dynamics, 
   43: We report on the experimental study of the spectral properties of quantum systems consisting of two quantum billiards ( QB s), one with chaotic, the other one with integrable classical dynamics
  218: We performed experiments with superconducting MB s modeling coupled QB s with integrable and chaotic dynamics, respectively. Coupling is realized by introducing an opening of varying width into
3:- https://arxiv.org/abs/2203.13598 (Supplement V, V.2.1, V.2.2): model, definitions, the assumption of a rescaled distribution, the open sentence.
15:- https://arxiv.org/abs/2601.11212, https://arxiv.org/abs/2610.41075, https://arxiv.org/abs/cond-mat/0409676, https://arxiv.org/abs/cond-mat/0502359, https://arxiv.org/abs/cond-mat/9701108 (abstrac
19:- https://arxiv.org/abs/2203.13598 (Supplement V.2.2, read again): the open sentence and the fit function.
- 2026-12-25 18:06. Started the simulation sweep (Jmax = 1, 2, 3, coupling 0.05 to 6, several block sizes).
- 2026-12-25 18:11. Wrote the proof: limit law, exact intensity formula and bound for the block weights, simplicity of the limit levels, tail, weak and strong c
- 2026-12-25 18:12. First run of the checker. Two subtests of claim 1 failed (independence of the phase at n = 20 and 40, rank correlation about +0.045). Starte
- 2026-12-25 18:14. Three more literature searches. No source answers the question.
- 2026-12-25 18:18. Sweep finished, limit values extrapolated in the inverse block size.
- 2026-12-25 18:19. The failed subtests are a finite-size effect: the correlation is 0.126, 0.061, 0.033, 0.015 at n = 10, 20, 40, 80 (Omega = 1), so it falls l
- 2026-12-25 18:20. Checker passes all claims in about 30 seconds.
````

### TOOL CALL Bash  2026-12-25T18:21:57

````
command:
cd /WORK/out
time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep CLAIM check_output.txt | cut -c1-160; grep -n "one minute\|check_output\|finite-size check\|1/n" README.md | cut -c1-160
````

### TOOL RESULT  2026-12-25T18:22:27

````
real	0m30.292s
user	0m30.004s
sys	0m0.260s
exit 0
CLAIM 1: PASS (14/14 checks)
CLAIM 2: PASS (6/6 checks)
CLAIM 3: PASS (3/3 checks)
CLAIM 4: PASS (5/5 checks)
CLAIM 5: PASS (4/4 checks)
73:Column A falls like 1/n (statistical noise is about 0.001 to 0.002 at the largest sizes). Column B tends to Delta (0.0415 and 0.0178). So the departure is a 
74:The rank correlation between the phase and the other factor also falls like 1/n (0.126, 0.061, 0.033, 0.015 with errors 0.002, 0.002, 0.003, 0.005 at n = 10,
91:`python3 -I verify.py` (about one minute, one core, needs numpy, scipy, sympy). The sweep is `src/sweep.sh`, the table `src/table.py`.
````

### TOOL CALL Bash  2026-12-25T18:22:37

````
command:
cd /WORK
python3 -I /TOOLS/list_issues.py PC-2754 | head -5
T=$(date -u +%H:%M)
python3 -I - "$T" <<'E'
import sys,json,re
T=sys.argv[1]
s=open("out/README.md").read()
s=s.replace("(about one minute, one core","(about 30 seconds, one core").rstrip()+"\n\nNote on the check of claim 1: a first version tested the independence of the phase at single block sizes with a fixed tolerance and failed there (rank correlation about 0.045). Independence is a statement about the limit. The present check measures the correlation at n = 10, 20, 40, requires it to fall with n, and requires the value extrapolated in 1/n to be below 0.02.\n"
open("out/README.md","w").write(s)
open("out/log.md","a").write(f"""- 2026-12-25 {T}. Strong-coupling runs (coupling 2, 3, 4, n up to 240): Omega^2 times the relative variance of the weight extrapolates to 0.29 to 0.30, compatible with the formal value 0.304.
- 2026-12-25 {T}. Read the full proof again. One gap found in the weak-coupling limit: convergence off the real axis alone did not give convergence of the derivative at a fixed real energy. Closed by proving the convergence jointly with the level process of all blocks. No other error found.
- 2026-12-25 {T}. Two more literature searches (general theorem, personal pages and Zenodo). Nothing answers the question. Checker run again, all claims pass. Public issue search: no submission on this problem.
""")
r=json.load(open("out/summary.json"))
assert len(r["title"])<=110
for k,v in r.items(): print(k,"|",(v if isinstance(v,str) else f"{len(v)} items")[:170])
for x in r["sources"]: print(" -",x[:170])
print("bad:",[t for t in("RESULT","CHECK\"","\\\\\\\\",";") if t in json.dumps(r)])
E
rm -rf out/src/__pycache__
grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|/DISK|user|TABLE|BLOCK" out --include=* -I | cut -c1-140
grep -n ';' out/*.md out/summary.json | cut -c1-140; grep -n "0\.02\|\[10, *20\|(10,20" out/verify.py | cut -c1-200; du -sh out/runs
````

### TOOL RESULT  2026-12-25T18:22:38

````
0 issue(s) name PC-2754
verdict | [setup value]
claim | full solution
title | No: at every coupling 0<Omega<infinity the delay law is a scale mixture of P0, never a rescaled P0
open_part | The question whether P_Omega(tau)=P0(tau/n)/n at intermediate coupling. arXiv:2203.13598 (Supplement V.2.2) leaves it open: "At finite Omega, it is not entirely clear tha
builds_on | None
result | The answer is no, for every $J_{max}\ge 1$ and every $0<\Omega<\infty$. As the block size grows, the delay law converges to $P_\Omega(\tau)=E[p^*P_0(p^*\tau)]$, where $p^
checker_note | verify.py checks the rank-one identities and the exponent exactly, the finite-size weight formula by quadrature and Monte Carlo, and all five claims by fixed-seed simulat
sources | 7 items
software | Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0 (checker), numpy 2.5.5, scipy 1.18.1 (sweep)
notes | 6 items
[setup field] | 
 - Man, Groenenboom and Karman, arXiv:2203.13598, https://arxiv.org/abs/2203.13598, Supplement V: model, definitions, the open sentence, the fit function
 - Ossipov and Fyodorov, arXiv:cond-mat/0411576, https://arxiv.org/abs/cond-mat/0411576, Eqs. (11), (61), (62): delay law from eigenfunction intensities, closest earlier res
 - Landon, Sosoe and Yau, arXiv:1609.09011, https://arxiv.org/abs/1609.09011, Theorem 2.2: fixed-energy universality, used for the rank-one shifted block
 - Forrester and Rains, arXiv:solv-int/9907008, https://arxiv.org/abs/solv-int/9907008, Theorem 5.2: GOE and GUE decimation, used for eigenvalue counts
 - arXiv:cond-mat/0011141, https://arxiv.org/abs/cond-mat/0011141, Eqs. (3) to (13): reduction from nonideal to ideal coupling
 - arXiv:nucl-th/9911072, https://arxiv.org/abs/nucl-th/9911072, Section V: two coupled GOE blocks, deviations from Porter-Thomas
 - arXiv:nlin/0606037, https://arxiv.org/abs/nlin/0606037, Eqs. (1) to (6): partial widths of two coupled GOE blocks by a fitted ansatz
bad: []
out/src/sweep.sh:3:PY=/TOOLS/python3; S=out/src/sim.py; O=out/runs/sweep.jsonl
82:c1,c2,c4=(corr[1,n,1.0] for n in (10,20,40)); lim0=np.polyfit([1/10,1/20,1/40],[c1,c2,c4],1)[1]
147:for n in (10,20,40):
764K	out/runs
````

### TOOL CALL Bash  2026-12-25T18:22:42

````
command:
cd /WORK
sed -i 's#^PY=/DISK[^;]*;#PY=${PY:-python3};#' out/src/sweep.sh; sed -n 1,6p out/src/sweep.sh | cut -c1-120; bash -n out/src/sweep.sh && echo ok
grep -rIl "user" out; python3 -I -c "import json;json.load(open('out/summary.json'));print('json ok')"; tail -n 3 out/check_output.txt | cut -c1-120; tail -n 14 out/README.md | cut -c1-140; ls out
echo "- $(date -u +%H:%M) deliverables final, verdict [setup value]" >> notes.md
````

### TOOL RESULT  2026-12-25T18:22:42

````
#!/bin/sh
# full sweep, 30 processes
PY=${PY:-python3}; S=out/src/sim.py; O=out/runs/sweep.jsonl
for Om in 0.05 0.1 0.2 0.3 0.6 1 1.5 2 3 4 6; do
 $PY -I $S $O 1 50 $Om 1500 30 1; $PY -I $S $O 1 100 $Om 700 30 2; $PY -I $S $O 1 200 $Om 150 30 3
done
ok
json ok
CLAIM 3: PASS (3/3 checks)
CLAIM 4: PASS (5/5 checks)
CLAIM 5: PASS (4/4 checks)
- The rates in the block size, the 3.88/Omega law and the strong-coupling variance (Section 6 of `proof.md`) are formal expansions, compared
- The proof treats energies at a fixed number of level spacings from the center while the block size grows.

## Closest earlier result

Ossipov and Fyodorov, arXiv:cond-mat/0411576, Eqs. (11) and (61): the delay law of one channel from the eigenfunction intensity law, in the 
block model and no statement about rescaling. New here: a proof for the block model (including the independence of the phase at imperfect co
the strict tail inequality, and the two coupling limits. That the mean jumps at any coupling is already noted in arXiv:2203.13598.

## Reproduce

`python3 -I verify.py` (about 30 seconds, one core, needs numpy, scipy, sympy). The sweep is `src/sweep.sh`, the table `src/table.py`.

Note on the check of claim 1: a first version tested the independence of the phase at single block sizes with a fixed tolerance and failed t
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

## ASSISTANT  2026-12-25T18:22:44

Done.

## USER  2026-12-25T18:37:53

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T18:37:55

````
command:
cd /WORK; date -u; wc notes_review.md; cat notes_review.md | head -150; python3 -I /TOOLS/list_issues.py PC-2754 | head
````

### TOOL RESULT  2026-12-25T18:37:56

````
Fri Dec 25 18:37:56 UTC 2026
   80  1927 10668 notes_review.md
[setup line removed]
Closest earlier result: Ossipov and Fyodorov, arXiv:cond-mat/0411576, Eqs. (11) and (61): one-channel delay law from the eigenfunction intensity law. With intensity p g^2 it gives the mixture formula. It has no block model and no statement on rescaling.
[setup line removed]

# Does it settle the whole question?

Question from the problem statement, part by part.

1. "Determine whether the intermediate-coupling distribution at Omega of order one has the shape P_Omega(tau) = P0(tau/n)/n for a constant n > 0".
   Settled. Theorem items 1 to 3: the limit law is P_Omega(tau) = E[p* P0(p* tau)], p* has a bounded density, so no constant n works. This holds for every 0 < Omega < infinity and every Jmax >= 1. The distance Delta_n at block size n converges to Delta(Omega) > 0, so the rescaled form fails for all large enough blocks.
2. "or quantify departures from this form".
   Settled at the level of numbers from simulation. Exact form of the departure: a scale mixture. Size: Delta(Omega) and the best n in a table for Jmax = 1, 2, 3 (20 rows). The values are extrapolated simulations, not certified bounds. The submission says so.
3. "Include the narrow-resonance tail".
   Settled for the limit law. Item 4: exponent 5/2 unchanged, P_Omega/P0 tends to T(Omega) = E[(p*)^(-3/2)], and G^(3/2) < T < infinity. Values of T are numerical.
4. "assess how the result depends on block size".
   Settled as an assessment. Proved: convergence of the law and of Delta_n. Numerical: tables for n = 5 to 160 and the 1/n decay of the distance to the limit form. Formal only: the factor f = 1 - 3 pi^2 Omega^2/(32 n).

Narrowing check. Model, K, S, tau, the variance of w (kappa = 1/4) and the definition of Omega match the statement. I checked s_0 = Omega/4, the block densities d_j at the center and tau/t_H = K'/(pi (1+K^2)) by hand. Nothing is restricted in Jmax, Omega or kappa. The one limit taken is block size to infinity at a fixed number of level spacings from the center. The statement asks for the block-size dependence as a separate part, so I read this as the intended setting and not as a narrowing. "Full solution" is acceptable. The headline in the result file should carry the words "in the limit of large blocks" (minor, see below).

# What I checked and how

## Proof (read line by line)

- Units and model (Section 0.1). Semicircle radius 2n/pi, local density d_j, s_0 = Omega/4, v = 2 kappa/pi with kappa = 1/4. Correct.
- Lemma 1. The identity d/dx K_N(x,x) = -sqrt(2N) phi_N phi_(N-1), the bound pi d on the GUE density in these units, and the use of even(GOE_n union GOE_(n+1)) = GUE_n. Correct. The cited theorem says this (Forrester and Rains, Theorem 5.2, Eq. (5.9), with the same weights).
- Lemma 2(c). The use of Landon, Sosoe and Yau, Theorem 2.2. I compared the hypotheses with Definition 2.1 of that paper: (g,G) regular with g = N^(-3/4), G = N^(-1/8), time N^(-1/2) inside g N^sigma <= t <= N^(-sigma) G^2, real symmetric case. They match.
- Lemma 3. The trace identity and the conditional density of omega given A_x. I rederived the bracket limit (1/(2v))(1 + kappa^2/x^2). Correct. My simulation at x = 0.5 gives mean 0.791 to 0.805 against c_x = 0.800, and at x = 0.1 gives 0.142 to 0.146 against 0.138 (n = 40 to 120). The excess at x = 0.1 shrinks with n. The scaled intensity fits chi-square with 1 degree of freedom (KS 0.003 to 0.012), is uncorrelated with p (rank correlation below 0.02), and the law of p is the same for H_x and H (KS 0.003 to 0.010).
- Lemmas 4 to 6, Proposition 7, consequences (A) and (B). I followed the Ward identity bounds, the interpolati
[... 6747 more characters cut ...]
````

## ASSISTANT  2026-12-25T18:38:05

Eight points and no fatal ones. I'll start with the code and data behind points 2 to 4, and the exact wording of the universality theorem for point 7.

### TOOL CALL Bash  2026-12-25T18:38:06

````
command:
cd /WORK; cat out/src/table.py; echo ======; cat out/src/sim.py; python3 -I - <<'E'
import json
t=json.load(open("out/runs/table.json"))
print(json.dumps(t[3])[:900])
E
````

### TOOL RESULT  2026-12-25T18:38:06

````
# usage: table.py sweep.jsonl. Limit values by linear extrapolation in 1/n over all block sizes n>=15 (weighted least squares).
# Weights are normalized by their mean (p -> p/(G mean p)), which removes the change of the local density.
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,law
S={}
for l in open(sys.argv[1]):
    r=json.loads(l);S.setdefault((r["Jmax"],r["Omega"]),{})[r["n"]]=r
def ext(x,y,s):
    x,y,s=map(np.array,(x,y,s));s=np.maximum(s,1e-9);A=np.c_[np.ones(len(x)),1/x]/s[:,None];C=np.linalg.inv(A.T@A);b=C@(A.T@(y/s))
    chi=((A@b-y/s)**2).sum()/max(1,len(x)-2);return b[0],np.sqrt(C[0,0]*max(1,chi))
lt=law.LG[::10];out=[]
print("Jmax Omega | relvar p (se) | Delta (se) | best c (se) | T (se) | T/c^1.5 | T/G^1.5")
for (J,O),d in sorted(S.items()):
    G=(J+1)**2;ns=[n for n in sorted(d) if n>=15];R={k:[] for k in("cv2","D","c","T")};E={k:[] for k in R}
    for n in ns:
        a,s=d[n]["stats"],d[n]["se"];q=np.load(sys.argv[1]+f".J{J}_n{n}_O{O}.npy").astype(float);g=a["pbarG"]
        D,c=law.best(law.mix(q/(q.mean()*G),q,lt),lt,np.exp(np.linspace(-.1,np.log(G)+.2,1200)))
        for k,v,e in(("cv2",a["cv2"],s["cv2"]),("D",D,max(s["Dlaw"],1e-4)),("c",c,max(s["c"],2e-3)),("T",a["pinvhalf"]*g**.5,s["pinvhalf"]*g**.5)):R[k].append(v);E[k].append(e)
    z={k:ext(ns,R[k],E[k]) for k in R};out.append(dict(Jmax=J,Omega=O,sizes=ns,**{k:[float(x) for x in z[k]] for k in z}))
    print(J,O,"| "+" | ".join(f"{z[k][0]:.4f} ({z[k][1]:.4f})" for k in("cv2","D","c","T")),f"| {z['T'][0]/z['c'][0]**1.5:.3f} | {z['T'][0]/G**1.5:.3f}")
json.dump(out,open(os.path.join(os.path.dirname(sys.argv[1]),"table.json"),"w"),indent=0)
======
# usage: sim.py OUT Jmax n Omega reps_per_worker workers seed.  Scaled units (block 0 has local density 1).
import os,sys
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,json
from multiprocessing import Pool
import law
def sample(rng,Jm,n,Om):
    d=[2*j+1 for j in range(Jm+1)];o=np.cumsum([0]+[x*n for x in d]);H=np.zeros((o[-1],o[-1]))
    for j in range(Jm+1):
        a=rng.standard_normal((d[j]*n,d[j]*n));H[o[j]:o[j+1],o[j]:o[j+1]]=(a+a.T)*np.sqrt(n/(2*np.pi**2*d[j]))
        if j<Jm:
            s=Om/4*np.sqrt((1/d[j]+1/d[j+1])/(4/3));c=s*rng.standard_normal((d[j]*n,d[j+1]*n))
            H[o[j]:o[j+1],o[j+1]:o[j+2]]=c;H[o[j+1]:o[j+2],o[j]:o[j+1]]=c.T
    return H
ES=np.array([-2,-1,0,1,2.]);NW=8
def job(a):
    Jm,n,Om,seed,reps=a;rng=np.random.default_rng([seed,Jm,n,int(1000*Om)]);P=[];T=[];cnt=0
    for _ in range(reps):
        e,v=np.linalg.eigh(sample(rng,Jm,n,Om));v0=v[:n];m=np.abs(e)<4;P.append((v0[:,m]**2).sum(0));cnt+=m.sum()
        s2=(rng.standard_normal((NW,n))*np.sqrt(2*law.KAP/np.pi)@v0)**2
        for E in ES:
            K=.5*(s2/(e-E)).sum(1);T.append(.5*(s2/(e-E)**2).sum(1)/(1+K*K)/np.pi)
    return np.concatenate(P),np.concatenate(T),cnt/reps/8
def stats(P,T,Jm):
    G=(Jm+1)**2;w=P/P.sum();lt=law.LG[::10];r={}
    r["pbarG"]=P.mean()*G;r["cv2"]=P.var()/P.mean()**2;r["tail"]=float((w*P**-1.5).sum())
    r["pinvhalf"]=float(G*(P**-.5).mean())
    F=law.mix(P,P,lt);cs=np.exp(np.linspace(-.1,2*np.log(Jm+1)+.8,600));r["Dlaw"],r["c"]=law.best(F,lt,cs)
    Ft=np.searchsorted(np.sort(T),np.exp(lt))/len(T);r["KSlaw"]=np.abs(Ft-F).max();r["KSresc"],r["cT"]=law.best(Ft,lt,cs)
    r["tail_over_fit"]=r["tail"]/r["c"]**1.5;r["tail_over_mean"]=r["tail"]/G**1.5;r["P9"]=float(np.mean(P>.9))
    return {k:float(x) for k,x in r.items()}
if __name__=="__main__":
    out,Jm,n,Om,R,W,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7])
    with Pool(W) as pl:z=pl.map(job,[(Jm,n,Om,seed*1000+s,R) for s in range(W)],chunksize=1)
    A=stats(np.concatenate([a[0] for a in z]),np.concatenate([a[1] for a in z]),Jm);A["dens"]=float(np.mean([a[2] for a in z]))
    g=np.array_
[... 814 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:38:07

````
command:
cd /WORK; cat out/verify.py
````

### TOOL RESULT  2026-12-25T18:38:07

````
#!/usr/bin/env python3
"""Independent checks of the claims in README.md. Run: python3 -I verify.py   (about one minute, one core)
Exact parts use rational or symbolic arithmetic. Monte Carlo parts use fixed seeds and tolerances far above the noise.
Units: energies times rho0, tau in units of t_H = 2 pi hbar rho0. The proof is in proof.md, these checks corroborate it."""
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import sys,time
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from scipy.stats import chi2,spearmanr,ks_2samp
from scipy.integrate import quad
KAP=0.25; V=2*KAP/np.pi; T0=time.time(); ok={}
def check(c,name,cond,info=""):
    ok.setdefault(c,[]).append(bool(cond)); print(f"  [{c}] {'ok  ' if cond else 'FAIL'} {name}: {info}",flush=True)
# ---------------------------------------------------------------- law of the uncoupled delay
th=(np.arange(400)+.5)*np.pi/400
def uf(t,k=KAP): return k/(np.cos(t)**2+k*k*np.sin(t)**2)
LG=np.linspace(np.log(1e-3),np.log(1e6),1501)
def cdf0(f=1.0):
    u=f*uf(th,KAP*f); return np.array([chi2.sf(u/t,3).mean() for t in np.exp(LG)])
F0=cdf0()
def shift(F,x): return np.interp(LG+x,LG,F,left=0.,right=1.)
def mixture(p,w,F):
    h,e=np.histogram(np.log(p),bins=600,range=(-25,0),weights=w); c=.5*(e[1:]+e[:-1]); k=h>0
    return (h[k]/h.sum())@np.array([shift(F,x) for x in c[k]])
def best(F):
    cs=np.exp(np.linspace(-.3,3.5,381)); d=[np.abs(shift(F0,-np.log(c))-F).max() for c in cs]; i=int(np.argmin(d)); return d[i],cs[i]
# ---------------------------------------------------------------- simulation of the block model
def sample(rng,Jm,n,Om):
    d=[2*j+1 for j in range(Jm+1)]; o=np.cumsum([0]+[x*n for x in d]); H=np.zeros((o[-1],)*2)
    for j in range(Jm+1):
        a=rng.standard_normal((d[j]*n,)*2); H[o[j]:o[j+1],o[j]:o[j+1]]=(a+a.T)*np.sqrt(n/(2*np.pi**2*d[j]))
        if j<Jm:
            c=Om/4*np.sqrt((1/d[j]+1/d[j+1])*.75)*rng.standard_normal((d[j]*n,d[j+1]*n))
            H[o[j]:o[j+1],o[j+1]:o[j+2]]=c; H[o[j+1]:o[j+2],o[j]:o[j+1]]=c.T
    return H
def run(Jm,n,Om,R,seed,nw=6,ES=(-1.5,0.,1.5)):
    rng=np.random.default_rng(seed); P=[];T=[];Th=[]; big=0.
    for _ in range(R):
        e,v=np.linalg.eigh(sample(rng,Jm,n,Om)); p=(v[:n]**2).sum(0); m=np.abs(e)<3; P.append(p[m]); big+=p[m].sum()
        s2=(rng.standard_normal((nw,n))*np.sqrt(V)@v[:n])**2
        for E in ES:
            K=.5*(s2/(e-E)).sum(1); T.append(.5*(s2/(e-E)**2).sum(1)/(1+K*K)/np.pi); Th.append(np.arctan(K/KAP))
    return np.concatenate(P),np.concatenate(T),np.concatenate(Th),big/R/6
def ecdf(t): return np.searchsorted(np.sort(t),np.exp(LG))/len(t)

# ================================================================ CLAIM 1: limit law
print("Claim 1 (limit law)")
# exact: rank-one identities behind the level crossing step, in rational arithmetic
r=np.random.default_rng(5); N=5
A=sp.Matrix(N,N,lambda i,j:0)
for i in range(N):
    for j in range(i,N): A[i,j]=A[j,i]=sp.Rational(int(r.integers(-9,10)),int(r.integers(1,8)))
w=sp.Matrix([sp.Rational(int(r.integers(1,9)),7) for _ in range(3)]+[0,0]); e=sp.Rational(1,3); I=sp.eye(N)
g=(A-e*I).LUsolve(w); K=(w.T*g)[0]/2; Kp=(g.T*g)[0]/2; Hx=A-w*w.T/(2*K)
check(1,"K(e)=x puts a level of H_x at e with eigenvector (H-e)^-1 w",(Hx-e*I)*g==sp.zeros(N,1) and (Hx-e*I).det()==0,"exact")
check(1,"K'(e)=2x^2/(w.psi)^2",Kp==2*K**2/((w.T*g)[0]**2/(g.T*g)[0]),"exact")
x=sp.Rational(3,7); B=A-w*w.T/(2*x); n2=(w.T*w)[0]
check(1,"trace identity for the density of w given A_x",(A*A).trace()==(B*B).trace()+(w.T*B*w)[0]/x+n2**2/(4*x**2),"exact")
kk,t=sp.symbols("kappa t",positive=True)
check(1,"phase factor equals u(theta)",sp.simplify(kk*(1+t**2)/(1+kk**2*t**2)-kk/(1/(1+t**2)+kk**2*t**2/(1+t**2)))==0,"symbolic")
# channel vector in the eigenbasis of the shifted block
rng=np.random.default_rng(11); n=120; xx=0.15; q=[]
for _ in range(500):
    a=rng.standard_normal((n,n)); a=(a+a.T)*np.sqrt(n/(2*np.pi**2)); om=rng
[... 7844 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:38:08

````
command:
cd /WORK; P=/TOOLS/read_paper.py
python3 -I $P 1609.09011 --grep "Theorem 2.2\|Definition 2.1\|regular" | cut -c1-500 | head -30; cat out/sources.md | cut -c1-420
````

### TOOL RESULT  2026-12-25T18:38:08

````
# Sources opened

- https://arxiv.org/abs/2203.13598 (Supplement V, V.2.1, V.2.2): model, definitions, the assumption of a rescaled distribution, the open sentence.
- https://arxiv.org/abs/cond-mat/0411576 (Section II, Eqs. 5 to 16): relation between one-channel delay times and eigenfunction intensities.
- https://arxiv.org/abs/cond-mat/9501025 (abstract, Section V): Lorentzian ensemble and Poisson kernel for non-ideal leads.
- https://arxiv.org/abs/1312.7769 (Definition 2.2, Theorem 2.3): Cauchy law for shift amenable Herglotz-Pick functions.
- https://arxiv.org/abs/nucl-th/9911072 (abstract, headings): isospin breaking and deviations from Porter-Thomas.
- https://arxiv.org/abs/2604.12063 (abstract, headings, word search): recent lifetime statistics, no hit for partial symmetry breaking.
- https://arxiv.org/abs/cond-mat/0411576 (Section IV, Eqs. 61 and 62): the delay and intensity relation at any coupling. It gives the exact law once the block weight is inserted.
- https://arxiv.org/abs/cond-mat/0011141 (Eqs. 3 to 13): reduction from nonideal to ideal coupling for time delays.
- https://arxiv.org/abs/2606.10957 (section on K-matrix statistics): 2026 review, independent uniform phase at perfect coupling.
- https://arxiv.org/abs/nucl-th/9911072 (Section V to Eq. 58): two coupled GOE blocks, eigenvector components by a fitted ansatz.
- https://arxiv.org/abs/nlin/0606037 (Eqs. 1 to 6): partial widths of two coupled GOE blocks by a fitted ansatz.
- https://arxiv.org/abs/nucl-th/0203021 (abstract): symmetry breaking and deviations from Porter-Thomas.
- https://arxiv.org/abs/2601.11212, https://arxiv.org/abs/2610.41075, https://arxiv.org/abs/cond-mat/0409676, https://arxiv.org/abs/cond-mat/0502359, https://arxiv.org/abs/cond-mat/9701108 (abstracts): no result on the question.
- https://arxiv.org/abs/1609.09011 (Landon, Sosoe, Yau, Section 2, Definition 2.1 and Theorem 2.2): fixed-energy universality with deterministic initial data. Used for the rank-one shifted block.
- https://arxiv.org/abs/solv-int/9907008 (Forrester, Rains, Theorem 5.2): decimation identity between GOE and GUE. Used for the eigenvalue counts.
- https://arxiv.org/abs/cond-mat/0411576 (Eqs. 11, 61, 62, read again): closest earlier result.
- https://arxiv.org/abs/2203.13598 (Supplement V.2.2, read again): the open sentence and the fit function.
- Three further web searches on 2026-12-25 (title and summary level only): no source that answers the question.

Textbook facts used without opening a source: Poincare and hypercontractive inequalities for Gaussians, counts of determinantal processes, the semicircle law, the Sine_1 limit of the GOE, Rosenthal's inequality.
````

### TOOL CALL Bash  2026-12-25T18:38:19

````
command:
cd /WORK; ls out/runs | head -80 | tr '\n' ' '; python3 -I - <<'E'
import json,numpy as np
S={}
for l in open("out/runs/sweep.jsonl"):
    r=json.loads(l);S.setdefault((r["Jmax"],r["Omega"]),{})[r["n"]]=r
for k in sorted(S):
    d=S[k];ns=[n for n in sorted(d) if n>=15]
    y=np.array([d[n]["stats"]["pinvhalf"]*d[n]["stats"]["pbarG"]**.5 for n in ns]);e=np.array([d[n]["se"]["pinvhalf"] for n in ns]);x=1/np.array(ns)
    o=[]
    for deg in (1,2):
        if len(ns)>deg:
            A=np.vander(x,deg+1,increasing=True)/e[:,None];C=np.linalg.inv(A.T@A);b=C@A.T@(y/e);o.append(f"deg{deg} {b[0]:.3f}({C[0,0]**.5:.3f}) chi2 {((A@b-y/e)**2).sum():.1f}/{len(ns)-deg-1}")
    print(k,o)
    if k in((1,.3),(1,1.0),(2,1.0)): print("   ",[(n,round(float(a),3),round(float(b),3),round(d[n]['stats']['pinvhalf'],3)) for n,a,b in zip(ns,y,e)])
E
````

### TOOL RESULT  2026-12-25T18:38:19

````
phase_n10_O0.3.txt phase_n10_O1.txt phase_n20_O0.3.txt phase_n20_O1.txt phase_n40_O0.3.txt phase_n40_O1.txt phase_n80_O0.3.txt phase_n80_O1.txt strong.jsonl strong.jsonl.J1_n120_O2.0.npy strong.jsonl.J1_n120_O3.0.npy strong.jsonl.J1_n120_O4.0.npy strong.jsonl.J1_n240_O2.0.npy strong.jsonl.J1_n240_O3.0.npy strong.jsonl.J1_n240_O4.0.npy strong.jsonl.J1_n60_O2.0.npy strong.jsonl.J1_n60_O3.0.npy strong.jsonl.J1_n60_O4.0.npy sweep.jsonl sweep.jsonl.J1_n100_O0.05.npy sweep.jsonl.J1_n100_O0.1.npy sweep.jsonl.J1_n100_O0.2.npy sweep.jsonl.J1_n100_O0.3.npy sweep.jsonl.J1_n100_O0.6.npy sweep.jsonl.J1_n100_O1.0.npy sweep.jsonl.J1_n100_O1.5.npy sweep.jsonl.J1_n100_O2.0.npy sweep.jsonl.J1_n100_O3.0.npy sweep.jsonl.J1_n100_O4.0.npy sweep.jsonl.J1_n100_O6.0.npy sweep.jsonl.J1_n10_O0.3.npy sweep.jsonl.J1_n10_O1.0.npy sweep.jsonl.J1_n160_O0.3.npy sweep.jsonl.J1_n160_O1.0.npy sweep.jsonl.J1_n200_O0.05.npy sweep.jsonl.J1_n200_O0.1.npy sweep.jsonl.J1_n200_O0.2.npy sweep.jsonl.J1_n200_O0.3.npy sweep.jsonl.J1_n200_O0.6.npy sweep.jsonl.J1_n200_O1.0.npy sweep.jsonl.J1_n200_O1.5.npy sweep.jsonl.J1_n200_O2.0.npy sweep.jsonl.J1_n200_O3.0.npy sweep.jsonl.J1_n200_O4.0.npy sweep.jsonl.J1_n200_O6.0.npy sweep.jsonl.J1_n20_O0.3.npy sweep.jsonl.J1_n20_O1.0.npy sweep.jsonl.J1_n40_O0.3.npy sweep.jsonl.J1_n40_O1.0.npy sweep.jsonl.J1_n50_O0.05.npy sweep.jsonl.J1_n50_O0.1.npy sweep.jsonl.J1_n50_O0.2.npy sweep.jsonl.J1_n50_O0.3.npy sweep.jsonl.J1_n50_O0.6.npy sweep.jsonl.J1_n50_O1.0.npy sweep.jsonl.J1_n50_O1.5.npy sweep.jsonl.J1_n50_O2.0.npy sweep.jsonl.J1_n50_O3.0.npy sweep.jsonl.J1_n50_O4.0.npy sweep.jsonl.J1_n50_O6.0.npy sweep.jsonl.J1_n5_O0.3.npy sweep.jsonl.J1_n5_O1.0.npy sweep.jsonl.J1_n80_O0.3.npy sweep.jsonl.J1_n80_O1.0.npy sweep.jsonl.J2_n100_O0.1.npy sweep.jsonl.J2_n100_O0.3.npy sweep.jsonl.J2_n100_O1.0.npy sweep.jsonl.J2_n100_O2.0.npy sweep.jsonl.J2_n100_O4.0.npy sweep.jsonl.J2_n25_O0.1.npy sweep.jsonl.J2_n25_O0.3.npy sweep.jsonl.J2_n25_O1.0.npy sweep.jsonl.J2_n25_O2.0.npy sweep.jsonl.J2_n25_O4.0.npy sweep.jsonl.J2_n50_O0.1.npy sweep.jsonl.J2_n50_O0.3.npy sweep.jsonl.J2_n50_O1.0.npy sweep.jsonl.J2_n50_O2.0.npy sweep.jsonl.J2_n50_O4.0.npy sweep.jsonl.J3_n15_O0.3.npy (1, 0.05) ['deg1 79.044(0.179) chi2 0.5/1', 'deg2 79.466(0.613) chi2 0.0/0']
(1, 0.1) ['deg1 40.467(0.085) chi2 0.0/1', 'deg2 40.427(0.271) chi2 0.0/0']
(1, 0.2) ['deg1 21.537(0.040) chi2 0.5/1', 'deg2 21.628(0.139) chi2 0.0/0']
(1, 0.3) ['deg1 15.518(0.006) chi2 51.4/5', 'deg2 15.597(0.013) chi2 2.7/4']
    [(20, 16.402, 0.005, 16.472), (40, 15.927, 0.005, 15.963), (50, 15.853, 0.009, 15.874), (80, 15.749, 0.007, 15.767), (100, 15.721, 0.01, 15.726), (160, 15.654, 0.015, 15.658), (200, 15.632, 0.022, 15.635)]
(1, 0.6) ['deg1 10.361(0.008) chi2 0.0/1', 'deg2 10.355(0.048) chi2 0.0/0']
(1, 1.0) ['deg1 8.877(0.001) chi2 62.6/5', 'deg2 8.896(0.003) chi2 0.3/4']
    [(20, 9.138, 0.001, 9.269), (40, 9.002, 0.001, 9.067), (50, 8.978, 0.002, 9.033), (80, 8.945, 0.001, 8.979), (100, 8.934, 0.003, 8.961), (160, 8.919, 0.004, 8.936), (200, 8.917, 0.005, 8.933)]
(1, 1.5) ['deg1 8.400(0.004) chi2 0.2/1', 'deg2 8.396(0.012) chi2 0.0/0']
(1, 2.0) ['deg1 8.224(0.002) chi2 0.0/1', 'deg2 8.225(0.009) chi2 0.0/0']
(1, 3.0) ['deg1 8.097(0.002) chi2 0.7/1', 'deg2 8.102(0.007) chi2 0.0/0']
(1, 4.0) ['deg1 8.051(0.002) chi2 2.2/1', 'deg2 8.057(0.005) chi2 0.0/0']
(1, 6.0) ['deg1 8.012(0.001) chi2 12.2/1', 'deg2 8.025(0.004) chi2 0.0/0']
(2, 0.1) ['deg1 498.515(1.062) chi2 0.3/1', 'deg2 494.613(6.935) chi2 0.0/0']
(2, 0.3) ['deg1 83.530(0.143) chi2 2.1/1', 'deg2 84.294(0.541) chi2 0.0/0']
(2, 1.0) ['deg1 32.135(0.026) chi2 1.1/1', 'deg2 32.224(0.090) chi2 0.0/0']
    [(25, 33.254, 0.01, 33.555), (50, 32.685, 0.015, 32.832), (100, 32.441, 0.032, 32.484)]
(2, 2.0) ['deg1 28.242(0.012) chi2 1.3/1', 'deg2 28.309(0.060) chi2 0.0/0']
(2, 4.0) ['deg1 27.272(0.007) chi2 6.4/1', 'deg2 27.326(0.022) chi2 0.0/0']
(3, 0.3) ['deg1 280.331(0.490) chi2 18.7/1', 'deg2 293.404(3.063) chi2 0.0/0']
(3, 1.0) ['deg1 79.822(0.069) chi2 17.
[... 191 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:38:20

````
command:
cd /WORK; F=/PAPERS/1609.09011.txt; grep -n "Definition 2.1\|Theorem 2.2\|Let \$V\|deterministic" $F | cut -c1-200 | head -20; L=$(grep -n "Definition 2.1" $F | head -1 | cut -d: -f1); sed -n "$((L-12)),$((L+45))p" $F | cut -c1-900
````

### TOOL RESULT  2026-12-25T18:38:20

````
7:We consider Dyson Brownian motion for classical values of $\beta$ with deterministic initial data $V$. We prove that the local eigenvalue statistics coincide with the GOE/GUE in the fixed energy sen
41:Abstract: We consider Dyson Brownian motion for classical values of $\beta$ with deterministic initial data $V$. We prove that the local eigenvalue statistics coincide with the GOE/GUE in the fixed
115:As mentioned above, the homogenization theory reduces the microscopic problem of fixed energy universality to a problem involving linear mesoscopic statistics. Central limit theorems for mesoscopi
123:Our homogenization theory also allows us to establish universality of the space-time DBM process — that is, up to an explicit deterministic shift in space and a re-scaling in space and time, the
177:Let $V$ be a deterministic diagonal matrix and let $W$ be a standard GOE matrix. We consider the following model
185:###### Definition 2.1 .
236:###### Theorem 2.2 .
238:Let $V$ be a deterministic $(g,G)$-regular diagonal matrix. Let $\sigma>0$ and let
258:Theorem 2.2 implies fixed energy universality for a wide variety of ensembles appearing in random matrix theory. Recall the three-step strategy to proving universality for random matrix ensembles 
288:with initial data $\lambda_{i}(0)=V_{i}$. Theorem 2.2 implies that at each fixed time, the correlation functions of $\{\lambda_{i}(t)\}_{i}$ coincide with the GOE. Our methods also allow us to con
305:Let $V$ be as above and let $gN^{\sigma}\leq t_{a}\leq N^{-\sigma}G^{2}$. Let $O$ be a smooth compactly supported test function. There is a constant $\kappa>0$ so that for any $t_{a}\leq t_{b}\leq
320:Once one establishes fixed energy universality for a random matrix ensemble, it is a standard argument to determine the distribution of the number of eigenvalues in a interval of size $c/N$. More 
368:Let $V$ be as above and assume $\beta\geq 1$. Let $E\in(A,B)$ and $E^{\prime}\in(-2,2)$. Let $O$ be a smooth test function. There is a $\kappa>0$ such that
399:Let $V$ be $(g,G)$-regular and let $|E|\leq qG$. Let $t=N^{\omega}/N$ satisfy $gN^{\sigma}\leq t\leq G^{2}N^{-\sigma}$. Assume that $\alpha>0$ satisfies $\omega/2<\alpha<\omega$. Then the mesoscop
610:Finally we have to deal with the contribution of $j$ so that $|j-i|>\sqrt{Nt_{0}}$. Here, we do not have the estimate ( 2.36 ) due to lack of sufficient regularity of the initial data $x_{i}(0)$, 
817:We now record formally some of the needed properties of the measure $\nu(\mathrm{d}x,\alpha)$. Again, we mention that the explicit construction appears in Appendix A . One of the key properties wi
1022:Remark. In the set-up considered here, there is no assumption about whether or not the initial data $z_{i}(0,1)$ satisfy the local law with respect to $\rho(E)$. In the case that this is true, th
1064:For particles $i$ near $0$ we can use the rigidity estimates to replace the long-range part of the dynamics (i.e., the force coming from particles $j$ s.t. $|i-j|>\ell$) by a deterministic quanti
1403:In this section we will prove that $\mathcal{U}^{B}$ is given by a deterministic quantity, plus random corrections of lower order. This is the main calculation of Section 3 .
3536:The computation of $T_{2}$ is more involved. It results in the appearance of a deterministic kernel depending on $m_{\mathrm{fc},t}$ which will ultimately generate the covariance kernel $\sqrt{-\
Acknowledgements. B.L. thanks Jiaoyang Huang for useful discussions.

## 2 Model

Let $V$ be a deterministic diagonal matrix and let $W$ be a standard GOE matrix. We consider the following model

(2.1)

$H_{t}=V+\sqrt{t}W.$

We make the following assumptions on $V$.

###### Definition 2.1 .

Let $G=G_{N}$ and $g=g_{N}$ be $N$-dependent parameters. For definiteness we assume that there is a $\delta>0$ s.t. $N^{-\delta}\geq g\geq N^{\delta}/N$ and $G\leq N^{-\delta}$. This $\delta$ will not be important in the method or the main results. We say that $V$ is $(g,G)$-regular if

(2.2)

$c\
[... 1888 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:39:06

````
command:
cd /WORK; date -u; uptime
cat > out/src/extra.sh <<'E'
#!/bin/sh
# additional block sizes for the extrapolation in 1/n (new seeds), 30 processes, results in runs/extra.jsonl
PY=${PY:-python3}; S=out/src/sim.py; O=out/runs/extra.jsonl
r(){ $PY -I $S $O $1 $2 $3 $4 30 $5; }
for Om in 0.05 0.1 0.2 0.6 1.5 2; do r 1 20 $Om 2500 21; r 1 30 $Om 1500 22; r 1 70 $Om 450 23; r 1 140 $Om 120 24; done
for Om in 3 4 6; do r 1 80 $Om 400 25; r 1 150 $Om 100 26; r 1 300 $Om 25 27; done
r 1 400 6 14 28
for Om in 0.1 0.3 1 2 4; do r 2 18 $Om 900 31; r 2 35 $Om 300 32; r 2 70 $Om 70 33; r 2 140 $Om 14 34; done
for Om in 0.3 1 2 4; do r 3 12 $Om 600 41; r 3 20 $Om 300 42; r 3 40 $Om 60 43; r 3 80 $Om 10 44; done
E
bash -n out/src/extra.sh; PYB=/TOOLS/python3
time $PYB -I out/src/sim.py /tmp/pc2754_t.jsonl 1 70 0.6 20 30 1 | cut -c1-80
time $PYB -I out/src/sim.py /tmp/pc2754_t.jsonl 3 80 0.3 2 30 1 | cut -c1-80
time $PYB -I out/src/sim.py /tmp/pc2754_t.jsonl 1 20 0.6 200 30 1 | cut -c1-80; rm -f /tmp/pc2754_t.jsonl*
python3 -I - <<'E'
import json
for l in open("out/runs/sweep.jsonl"):
    r=json.loads(l)
    if r["Jmax"]>1: print(r["Jmax"],r["n"],r["Omega"],r["matrices"],end=" ; ")
E
````

### TOOL CALL Bash  2026-12-25T18:39:09

````
command:
cd /WORK; F=/PAPERS/1609.09011.txt; sed -n 232,258p $F | cut -c1-900
P=/TOOLS/read_paper.py
for id in math/0503110 0712.2000 1304.1826; do echo "=== $id"; python3 -I $P $id | head -8 | cut -c1-700; done
python3 -I $P math/0503110 --grep "Bernoulli" | cut -c1-350 | head -12
python3 -I $P 0712.2000 --grep "GOE\|Sine_1\|translation\|beta=1" | cut -c1-300 | head -14
python3 -I $P 1304.1826 --grep "Poincar\|hypercontract\|moment" | cut -c1-350 | head -16
````

### TOOL RESULT  2026-12-25T18:39:10

````
Fri Dec 25 18:39:06 UTC 2026
 18:39:06 up 24 days, 19:49,  4 users,  load average: 2.46, 3.58, 9.55
1 70 0.6 {'pbarG': (0.9984, 0.0025), 'cv2': (0.5942, 0.0035), 'tail': (10.4587, 

real	0m1.071s
user	0m4.833s
sys	0m0.673s
3 80 0.3 {'pbarG': (1.0097, 0.0097), 'cv2': (5.5556, 0.1242), 'tail': (289.1575,

real	0m1.688s
user	0m20.159s
sys	0m3.298s
1 20 0.6 {'pbarG': (0.9845, 0.0005), 'cv2': (0.6452, 0.0017), 'tail': (11.0147, 

real	0m1.097s
user	0m4.496s
sys	0m0.587s
2 25 0.1 36000 ; 2 50 0.1 15000 ; 2 100 0.1 2100 ; 2 25 0.3 36000 ; 2 50 0.3 15000 ; 2 100 0.3 2100 ; 2 25 1.0 36000 ; 2 50 1.0 15000 ; 2 100 1.0 2100 ; 2 25 2.0 36000 ; 2 50 2.0 15000 ; 2 100 2.0 2100 ; 2 25 4.0 36000 ; 2 50 4.0 15000 ; 2 100 4.0 2100 ; 3 15 0.3 36000 ; 3 30 0.3 9000 ; 3 60 0.3 1800 ; 3 15 1.0 36000 ; 3 30 1.0 9000 ; 3 60 1.0 1800 ; 3 15 2.0 36000 ; 3 30 2.0 9000 ; 3 60 2.0 1800 ; 3 15 4.0 36000 ; 3 30 4.0 9000 ; 3 60 4.0 1800 ;
````

### TOOL RESULT  2026-12-25T18:39:17

````
The corresponding objects for the GOE are denoted $p^{(N)}_{GOE}$ and $p^{(k)}_{GOE}$.
The following is our main result which states that the $k$-point correlation functions of $H_{t}$ converges to those of the GOE in the fixed energy sense.

###### Theorem 2.2 .

Let $V$ be a deterministic $(g,G)$-regular diagonal matrix. Let $\sigma>0$ and let

(2.8)

$gN^{\sigma}\leq t\leq N^{-\sigma}G^{2}.$

Let $0<q<1$ and let $|E|\leq qG$. There is a constant $\kappa>0$ so that the following holds. For every $k$ and smooth test function $O\in C^{\infty}_{c}(\mathbb{R}^{k})$ there is a constant $C>0$ such that

$\displaystyle\bigg|$
$\displaystyle\frac{1}{(\rho_{\mathrm{fc},t}(E))^{k}}\int O(\alpha_{1},...,\alpha_{k})p_{H_{t}}^{(k)}\left(E+\frac{\alpha_{1}}{N\rho_{\mathrm{fc},t}(E)},\cdots E+\frac{\alpha_{k}}{N\rho_{\mathrm{fc},t}(E)}\right)\mathrm{d}\alpha_{1}\cdots\mathrm{d}\alpha_{k}$

(2.9)

$\displaystyle-$
$\displaystyle\frac{1}{(\rho_{\mathrm{sc}}(E))^{k}}\int O(\alpha_{1},...,\alpha_{k})p_{GOE}^{(k)}\left(E+\frac{\alpha_{1}}{N\rho_{\mathrm{sc}}(E)},\cdots E+\frac{\alpha_{k}}{N\rho_{\mathrm{sc}}(E)}\right)\mathrm{d}\alpha_{1}\cdots\mathrm{d}\alpha_{k}\bigg|\leq CN^{-\kappa}$

Remark. We will state and prove our results only for the real symmetric case. However, our methods and results hold also for the complex Hermitian case with essentially only notational changes.

#### 2.2.1 Applications to other ensembles

Theorem 2.2 implies fixed energy universality for a wide variety of ensembles appearing in random matrix theory. Recall the three-step strategy to proving universality for random matrix ensembles outlined in the introduction. Many recent works in random matrix theory used the results of [ 55 , 39 ] to complete the second step. The input of [ 55 , 39 ] is to provide universality of DBM started from the chosen random matrix ensemble in either the fixed gap sense or averaged energy sense. The third step is relatively insensitive to the type of universality proven in the second step. Therefore, if one uses Theorem 2.2 instead of [ 55 , 39 ] one can prove fixed energy universality for following ensembles.
=== math/0503110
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
=== 0712.2000
cache file: /PAPERS/0712.2000.txt (3449 lines)
# Continuum limits of random matrices and the Brownian carousel

arXiv:0712.2000 (fetched 2026-12-25)

## Abstract

We show that at any location away from the spectral edge, the eigenvalues of the Gaussian unitary ensemble and its general beta siblings converge to Sine_beta, a translation invariant point process. This process has a geometric description in term of the Brownian carousel, a deterministic function of Brownian motion in the hyperbolic plane.
=== 1304.1826
cache file: /PAPERS/1304.1826.txt (2319 lines)
# Concentration inequalities for non-Lipschitz functions with bounded derivatives of highe
[... 1588 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:39:22

````
command:
cd /WORK; PY=/TOOLS/python3 sh out/src/extra.sh > runs/extra.log 2>&1; date -u > runs/extra.done

timeout:
3600000

run_in_background:
True
````

### TOOL RESULT  2026-12-25T18:39:22

````
Command running in background with ID: b524mkog4. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-25T18:39:24

````
command:
C=/PAPERS; ls -la $C | grep -i "0503110\|pdf" | head; for p in python3 /TOOLS/python3; do $p -I -c "
import importlib.util as u
print([m for m in ('fitz','pypdf','PyPDF2','pdfminer','pdfplumber','pypdfium2') if u.find_spec(m)])"; done; which mutool pdftoppm gs qpdf
grep -n -i "poincar\|hypercontract" $C/1304.1826.txt | cut -c1-300 | head -14
grep -n -i "translation inv\|theorem 1\b\|Theorem 1 \|GOE\|infinitely many" $C/0712.2000.txt | cut -c1-300 | head -20
````

### TOOL RESULT  2026-12-25T18:39:24

````
-rw-rw-r--   1 user user     6226 Dec 24 07:23 0912.1574.pdf
-rw-rw-r--   1 user user     6226 Dec 23 00:20 1108.0537.pdf
-rw-rw-r--   1 user user   983364 Dec 23 22:26 1204.4681.pdf
-rw-rw-r--   1 user user   195705 Dec 22 12:54 1304.5441.pdf
-rw-rw-r--   1 user user  3575895 Dec 23 22:24 1502.04573.pdf
-rw-rw-r--   1 user user     6229 Dec 25 07:23 1607.00461.pdf
-rw-rw-r--   1 user user   929247 Dec 23 00:19 1607.06867.pdf
-rw-rw-r--   1 user user   587603 Dec 22 20:14 1709.03974.pdf
-rw-rw-r--   1 user user  1300901 Dec 22 17:55 1808.07710.pdf
-rw-rw-r--   1 user user   309585 Dec 25 13:51 1911.10456.pdf
[]
[]
/usr/bin/gs
9:Such Sobolev type inequalities hold, e.g., if the underlying measure satisfies the log-Sobolev inequality (in which case $C(p) \le C\sqrt{p}$) or the Poincaré inequality (then $C(p) \le Cp$). Our concentration estimates are expressed in terms of tensor-product norms of the derivatives of $f$.
33:Such Sobolev type inequalities hold, e.g., if the underlying measure satisfies the log-Sobolev inequality (in which case $C(p)\leq C\sqrt{p}$) or the Poincaré inequality (then $C(p)\leq Cp$). Our concentration estimates are expressed in terms of tensor-product norms of the derivatives of $f$.
52:The concentration of measure or more generally integrability properties for polynomials have attracted a lot of attention in the last forty years. In particular Bonami [ 13 ] and Nelson [ 53 ] provided hypercontractive estimates (Khintchine type inequalities) for polynomials on the discrete cube 
58:A multivariate polynomial is called tetrahedral if all variables appear in it in power at most one. polynomials in Rademacher variables and Łochowski [ 47 ] and Adamczak [ 1 ] for random variables with log-concave tails. Inequalities of this type, while implying (up to constants) hypercontractiv
109:$\mathcal{J}\in P_{d}$, we have $\|A\|_{\mathcal{J}}\leq\|A\|_{\{1,\ldots,d\}}=\sqrt{\sum_{{\bf i}}a_{\bf i}^{2}}$. Using this fact in the upper estimates above allows to recover (up to constants depending on $d$) hypercontractive estimates for homogeneous tetrahedral polynomials due to Nelson.
359:Therefore in this situation a similar approach as in the proof of Proposition 3.2 can be used for functions $f$ with values in a general Banach space. Moreover, a counterpart of Latała’s results is known for chaoses with values in a Hilbert space (to the best of our knowledge this observation
370:Going back to the question of measures satisfying ( 10 ), it is well known (see e.g. [ 50 ] ) that if $X$ satisfies the Poincaré inequality
498:for $p\geq\beta$. For $p\in[2,\beta]$, since ( 15 ) implies the Poincaré inequality with constant $D_{LS_{\beta}}/2$ (see Proposition 2.3. in [ 27 ] ), we get
692:where $\mu$ is the expected spectral measure of the matrix $n^{-1/2}A$. According to Wigner’s theorem, for a fixed $f$, $\mu$ converges to the semicircular law as $n\to\infty$ and thus $\int_{\mathbb{R}}(f^{\prime})^{2}\,d\mu\to\int_{-2}^{2}(f^{\prime})^{2}\,d\rho$. A non-asymptotic bound on t
1688:Since ( 64 ) implies the Poincaré inequality with constant $D_{BL}/2$ (see e.g. Proposition 2.3 in [ 27 ] ), we can conclude the proof applying ( 68 ) to $|f-\mathbb{E}f|$ (similarly as in the proof of Theorem 3.4 ). Thus it is enough to prove ( 67 ).
1776:Ann. Inst. H. Poincaré Probab. Statist. , Volume 48, Number
1783:Moment estimates derived from Poincaré and logarithmic Sobolev
1835:Poincaré’s inequalities and Talagrand’s concentration phenomenon
2108:Hypercontraction methods in moment inequalities for series of
7:We show that at any location away from the spectral edge, the eigenvalues of the Gaussian unitary ensemble and its general beta siblings converge to Sine_beta, a translation invariant point process. This process has a geometric description in term of the Brownian carousel, a deterministic function
29:$\beta$ siblings converge to $\operatorname{Sine}_{\beta}$, a translation invariant
100:###### Th
[... 519 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-25T18:39:25

````
query:
arXiv Determinantal processes and independence Hough Krishnapur Peres Virág number of points sum of independent Bernoulli random variables eigenvalues of kernel theorem

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T18:39:26

````
query:
arXiv Gaussian hypercontractivity polynomial chaos degree d ||Q||_4 <= 3^{d/2} ||Q||_2 Poincaré inequality L^p Gaussian ||f-Ef||_p <= C_p || |∇f| ||_p lecture notes

mode:
standard
````

### TOOL RESULT  2026-12-25T18:39:31

````
Web search results for query: "arXiv Determinantal processes and independence Hough Krishnapur Peres Virág number of points sum of independent Bernoulli random variables eigenvalues of kernel theorem"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/math/0503110"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/math/0503110"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/math/0503110v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0503110v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/math/0503110"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/math/0503110v1"},{"title":"Determinantal Processes and Independence","url":"https://www.alphaxiv.org/abs/math/0503110"},{"title":"Determinantal Processes and Independence","url":"https://arxiv.org/pdf/math/0503110"},{"title":"www.projecteuclid.org","url":"https://www.projecteuclid.org/euclid.ps/1146832696"},{"title":"Open Access","url":"https://projecteuclid.org/journals/probability-surveys/volume-3/issue-none/Determinantal-Processes-and-Independence/10.1214/154957806000000078.short"}]

The search turned up the paper you're describing: Hough, Krishnapur, Peres and Virág, "Determinantal Processes and Independence," arXiv:math/0503110, published in Probability Surveys 3 (2006), 206–229.

- **Main result:** The paper's abstract says that for these processes, the number of points in a region D behaves like a sum of independent Bernoulli variables. Their parameters are the eigenvalues of the operator on L²(D) (They have the striking property that the number of points in a region $D$ is a sum of independent Bernoulli random variables, with parameters which are eigenvalues of the relevant operator on $L^2(D)$.).
- **Attribution:** The v1 text says this property had not been used before, to the authors' knowledge, and that it had been stated in Shirai and Takahashi's Proposition 2.8 (In a determinantal process, the number of points that fall in a compact set D ⊂ Λ, has the same distribution as a sum of independent Bernoulli(λD i ) random variables.).
- **Full representation:** The v1 Theorem 5 treats a trace-class kernel with eigenvalues in [0, 1], and an independent-Bernoulli random kernel built from them yields the same law for the whole process (Then X d = XI . In particular, the total number of points in the process X has the distribution of a sum of, with the sum over independent Bernoulli variables).
- **Existence criterion:** The v1 text credits Soshnikov with showing that a determinantal process with kernel K exists exactly when all eigenvalues of K lie in [0, 1]. The authors give a probabilistic proof of this.
- **Mixtures:** Any determinantal process can be represented as a mixture of determinantal projection processes.

I ran one search, so I did not check the full text beyond these excerpts. The arXiv abstract page lists v1 (March 2005) and v2 (May 2006).


````

### TOOL RESULT  2026-12-25T18:39:32

````
Web search results for query: "arXiv Gaussian hypercontractivity polynomial chaos degree d ||Q||_4 <= 3^{d/2} ||Q||_2 Poincaré inequality L^p Gaussian ||f-Ef||_p <= C_p || |∇f| ||_p lecture notes"

Links: [{"title":"www.stat.berkeley.edu","url":"https://www.stat.berkeley.edu/~mossel/teach/206af05/scribes/oct18.pdf"},{"title":"www.stat.berkeley.edu","url":"https://www.stat.berkeley.edu/%7Emossel/teach/206af05/scribes/oct18.pdf"},{"title":"Session 2 evan","url":"https://www.mit.edu/~skycao/SLMath/Session_2_evan.pdf"},{"title":"MA884 notes updating 2","url":"https://sites.bu.edu/gzheng90/files/2025/10/MA884_notes_updating-2.pdf"},{"title":"MA884 notes updating","url":"https://sites.bu.edu/gzheng90/files/2025/11/MA884_notes_updating.pdf"},{"title":"Edgeworth expansion on Wiener chaos","url":"https://arxiv.org/pdf/2510.14002"},{"title":"cs-people.bu.edu","url":"https://cs-people.bu.edu/mbun/courses/599_S22/notes/lec6.pdf"},{"title":"Lectures on Gaussian approximations with Malliavin calculus","url":"https://arxiv.org/pdf/1203.4147"},{"title":"A Structure Theorem for Poorly Anticoncentrated Gaussian Chaoses and Applications to the Study of Polynomial Threshold Functions","url":"https://arxiv.org/pdf/1204.0543"},{"title":"Gaussian Limits for Subcritical Chaos","url":"https://arxiv.org/pdf/2112.08242"}]

I ran one search. It turned up lecture notes and arXiv papers that support the hypercontractivity bound, but nothing that directly states the L^p Poincaré inequality with a gradient.

- **Hypercontractivity constant:** An arXiv paper (1204.0543) states that for a degree-d polynomial and t > 2, the t-norm is at most sqrt(t−1)^d times the L² norm. Setting t = 4 gives the 3^{d/2} constant from your query. If p is a degree-d polynomial and t > 2, then |p|_t ≤ sqrt(t-1)^d |p|_2.
- **Boolean analogue:** Bun's CAS CS 599 notes state the (4,2) version for Boolean functions, with a 1/√3 noise-operator scaling. For every f : {−1, 1}n → R, ∥T1/√3 f∥4 ≤ ∥f∥2.
- **Standard reference:** An arXiv paper on subcritical chaos (2112.08242) notes that hypercontractivity bounds moments of order p > 2 by second moments, citing Janson's book (Theorem 5.1) and O'Donnell's notes.
- **Gaussian L^p bound on polynomials:** Zheng's BU lecture notes (MA884) contain a bound for degree-d polynomials for p ≥ 2 with a constant depending only on p and d, but the excerpt does not show the gradient-based Poincaré form. for any polynomial Pd with degree at most d and for any p ∈ [2,∞), where Cp,d is a constant that only depends on p and d.

I did not find a source for the L^p Gaussian Poincaré inequality ||f−Ef||_p ≤ C_p || |∇f| ||_p. For that, I would look at Janson's *Gaussian Hilbert Spaces* or Nualart's *Malliavin Calculus*, which the search results cite but did not return directly.


````

### TOOL CALL Bash  2026-12-25T18:39:45

````
command:
C=/PAPERS; ls $C | grep -i 0503110; cd /WORK; P=/TOOLS/read_paper.py; mkdir -p dl/dpi
PDF=$(ls $C/*0503110*.pdf 2>/dev/null | head -1); [ -n "$PDF" ] && gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/dpi/dpi.txt "$PDF" && grep -n -i "Bernoulli" dl/dpi/dpi.txt | cut -c1-220 | head -14
sed -n 365,392p $C/1304.1826.txt | cut -c1-600
grep -n "Gaussian measure\|standard Gaussian" $C/1304.1826.txt | cut -c1-260 | head -8
sed -n 96,146p $C/0712.2000.txt | cut -c1-500
for id in 1204.0543 1712.07903; do echo "== $id"; python3 -I $P $id 2>&1| head -4 | cut -c1-300; done
grep -n -i "hypercontract" $C/1204.0543.txt | cut -c1-300 | head; tail -4 runs/extra.log | cut -c1-120
````

### TOOL RESULT  2026-12-25T18:39:48

````
math_0503110.pdf
grep: dl/dpi/dpi.txt: binary file matches

(12)

If $\mathcal{X}=\mathbb{R}^{n}$ and $f$ is differentiable at $x$, then clearly $|\nabla f|(x)$ coincides with the Euclidean length of the usual gradient $\nabla f(x)$. For this reason, with slight abuse of notation, we will write $|\nabla f(x)|$ instead of $|\nabla f|(x)$. We will consider only measures on $\mathbb{R}^{n}$, however since we allow measures which are not necessarily absolutely continuous with respect to the Lebesgue measure, at some points in the proofs we will work with the above abstract definition.

Going back to the question of measures satisfying ( 10 ), it is well known (see e.g. [ 50 ] ) that if $X$ satisfies the Poincaré inequality

$\displaystyle{\rm Var\,}(f(X))\leq D_{Poin}\mathbb{E}|\nabla f(X)|^{2}$

(13)

for all locally Lipschitz bounded functions, then $X$ satisfies ( 10 ) with $\gamma=1$ and $L=C\sqrt{D_{Poin}}$ (recall that $C$ always denotes a universal constant).
Assume now that $X$ satisfies the logarithmic Sobolev inequality

$\mathrm{Ent}f^{2}(X)\leq D_{LS}\mathbb{E}|\nabla f(X)|^{2}$

(14)

for locally Lipschitz bounded functions, where for a nonnegative random variable $Y$,

$\mathrm{Ent}Y=\mathbb{E}Y\log Y-\mathbb{E}Y\log(\mathbb{E}Y).$

Then, by the results from [ 3 ] , it follows that $X$ satisfies ( 10 ) with $\gamma=1/2$ and $L=\sqrt{D_{LS}/2}$.

We will now generalize this observation to measures satisfying the so-called modified logarithmic Sobolev inequality (introduced in [ 27 ] ). We will present it in greater generality than needed for proving ( 10 ), since we will use it later (in Section 6 ) to prove refined concentration results for random vectors with independent Weibull coordinates.

Let $\beta\in(2,\infty)$. We will say that a random vector $Y\in\mathbb{R}^{k}$ satisfies a $\beta$-modified logarithmic Sobolev inequality if for every locally Lipschitz bounded positive function $f\colon\mathbb{R}^{k}\to\mathbb{R}$,

46:Concentration of measure inequalities are one of the basic tools in modern probability theory (see the monograph [ 45 ] ). The prototypic result for all concentration theorems is arguably the Gaussian concentration inequality [ 14 , 60 ] , which asserts tha
66:Let us now proceed to the presentation of our results. To do this we will first formulate a two sided tail and moment inequality for homogeneous tetrahedral polynomials in i.i.d. standard Gaussian variables due to Latała [ 43 ] . To present it in a concise
161:If $G$ is a standard Gaussian vector in $\mathbb{R}^{n}$ and $f\colon\mathbb{R}^{n}\to\mathbb{R}$ is a polynomial of degree $D$, then for all $p\geq 2$,
245:Let $A=(a_{\bf i})_{{\bf i}\in[n]^{d}}$ be a $d$-indexed matrix with real entries and let $G_{1},G_{2},\ldots,G_{d}$ be i.i.d. standard Gaussian vectors in $\mathbb{R}^{n}$. Let $Z=\langle A,G_{1}\otimes\cdots\otimes G_{d}\rangle$. Then for every $p\geq 2$
272:Let $f\colon\mathbb{R}^{n}\to\mathbb{R}$ be a $\mathcal{C}^{D}$ function. Let moreover $G_{1},\ldots,G_{D}$ be independent standard Gaussian vectors in $\mathbb{R}^{n}$, independent of $X$.
358:where $L=\frac{\pi}{2}$. As noted in [ 46 ] , Caffarelli’s contraction principle [ 20 ] implies that, e.g., a random vector $X$ with density $e^{-V}$, where $V\colon\mathbb{R}^{n}\to\mathbb{R}$ satisfies $D^{2}V\geq\lambda\mathrm{Id}$, $\lambda>0$ satisf
549:Clearly the case $D=1$ of the above corollary recovers up to constants ( 20 ). Moreover using the (yet unproven) Theorem 1.3 one can see that for $f(x)=x^{D}$ and $X$ being a standard Gaussian vector in $\mathbb{R}^{n}$, the estimate of the corollary is op
596:One can check that if for instance $X$ is a standard Gaussian vector in $\mathbb{R}^{n}$ and $f(x)=x^{2}$ then this estimate is tight up to the value of the constant $C$.
$n$. Then the scaling factor follows the Wigner semicircle law.
Our main theorem gives necessary and sufficient conditions on
$\mu_{n}$ to get a bulk-type limit.

###### Theorem 1 .

For $\beta>0$, let $
[... 3093 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:40:16

````
command:
C=/PAPERS; cd /WORK
sed -n 122,142p $C/1204.0543.txt | cut -c1-500; sed -n 1369,1392p $C/1204.0543.txt | cut -c1-400; echo ----; sed -n 340,364p $C/1304.1826.txt | cut -c1-700; echo ---; grep -a -n -i "bernoulli\|theorem 7\|proposition 2.8" dl/dpi/dpi.txt | cut -c1-200 | head -14
````

### TOOL RESULT  2026-12-25T18:40:16

````
###### Lemma 2 (Carbery and Wright) .

If $p$ is a degree-$d$ polynomial then

$\textrm{Pr}(|p(X)|\leq\epsilon|p|_{2})=O(d\epsilon^{1/d}),$

where the probability is over $X$, a standard $n$-dimensional Gaussian.

We will make use of the hypercontractive inequality. The proof follows from Theorem 2 of [ 18 ] .

###### Lemma 3 .

If $p$ is a degree-$d$ polynomial and $t>2$, then

$|p|_{t}\leq\sqrt{t-1}^{d}|p|_{2}.$

In particular this implies the following Corollary:

###### Corollary 4 (Weak Anticoncentration) .

#### 6.1.2 $L^{p}$ Norms and Hypercontractivity

As the $L^{p}$ norms for polynomials of Gaussians have been useful to us, the corresponding norms for the Bernoulli distribution will also be useful.

###### Definition .

Let $p:\mathbb{R}^{n}\rightarrow\mathbb{R}$ we for $t\geq 1$, we define $|p|_{B,t}$ as

$|p|_{B,t}=\left(\mathbb{E}_{B}[|p(B)|^{t}]\right)^{1/t}.$

Where above $B$ is an $n$-dimensional Bernoulli random variable.

We also have the analogue of Lemma 3 . In particular, we have that:

###### Lemma 25 (Bonami [ 2 ] ) .

For $p:\mathbb{R}^{n}\rightarrow\mathbb{R}$ a degree-$d$ polynomial, and $t\geq 2$ we have that

$|p|_{B,t}\leq\sqrt{t-1}^{d}|p|_{B,2}.$

Yielding the Corollary

###### Corollary 26 .

----
$\displaystyle=\min_{\mathcal{J}\in P_{D}}\Big(\Big(\frac{t}{L^{D}\sup_{x\in\mathbb{R}^{n}}\|\mathbf{D}^{D}f(x)\|_{\mathcal{J}}}\Big)^{2/((2\gamma-1)D+\#\mathcal{J})}\Big),$

$\displaystyle B$
$\displaystyle=\min_{1\leq d\leq D-1}\min_{\mathcal{J}\in P_{d}}\Big(\Big(\frac{t}{L^{d}\|\mathbb{E}\mathbf{D}^{d}f(X)\|_{\mathcal{J}}}\Big)^{2/((2\gamma-1)d+\#\mathcal{J})}\Big).$

###### Proof.

The first part is a straightforward combination of Proposition 3.2 and Theorem 3.1 . The second part follows from the first one by Chebyshev’s inequality $\mathbb{P}(|Y|\geq e\|Y\|_{p})\leq\exp(-p)$ applied with $p=\eta_{f}(t)/C_{D}$ (note that if $\eta_{f}(t)/C_{D}\leq 2$ then one can make the tail bound asserted in the theorem trivial by adjusting the constants).
∎

##### Remark

In [ 55 , 56 ] Pisier presents a stronger inequality than ( 10 ) with $\gamma=1/2$. More specifically, he proves that if $X,G$ are independent standard centred Gaussian vectors in $\mathbb{R}^{n}$, $E$ is a Banach space and $f\colon\mathbb{R}^{n}\to E$ is a $\mathcal{C}^{1}$ function, then for every convex function $\Phi\colon E\to\mathbb{R}$,

$\displaystyle\mathbb{E}\Phi(f(X)-\mathbb{E}f(X))\leq\mathbb{E}\Phi\Big(L\langle\nabla f(X),G\rangle\Big),$

(11)

where $L=\frac{\pi}{2}$. As noted in [ 46 ] , Caffarelli’s contraction principle [ 20 ] implies that, e.g., a random vector $X$ with density $e^{-V}$, where $V\colon\mathbb{R}^{n}\to\mathbb{R}$ satisfies $D^{2}V\geq\lambda\mathrm{Id}$, $\lambda>0$ satisfies the above inequality with $L=\frac{\pi}{2\sqrt{\lambda}}$ (where $G$ is still a standard Gaussian vector independent of $X$).
Therefore in this situation a similar approach as in the proof of Proposition 3.2 can be used for functions $f$ with values in a general Banach space. Moreover, a counterpart of Latała’s results is known for chaoses with values in a Hilbert space (to the best of our knowledge this observation has not been published, in fact it can be quite easily obtained from the version for real valued chaoses). Thus in this case we can obtain a counterpart of Theorem 3.3 (with $\gamma=1/2$) for Hilbert space valued-functions. In the case of a general Banach space two-sided estimates for Banach space-valued Gaussian chaoses are not known. Still, one can use some known inequalities (like hypercontraction

In view of Theorem 3.3 a natural question arises: for what measures is the inequality ( 10 ) satisfied?
Before we provide examples, for technical reasons let us recall the definition of the length of the gradient of a locally Lipschitz function. For a metric space $(\mathcal{X},d)$, a locally Lipschitz function $f\colon\mathcal{X}\to\mathbb{R}$ and $x\in\mathcal{X}$, we define

$\displaystyle|\nabla f|(x)=\limsup_{d(x,y)\to 0}\f
[... 1641 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:40:17

````
command:
cd /WORK; wc -l out/runs/extra.jsonl; tail -2 runs/extra.log | cut -c1-200; sed -n 1,30p out/README.md | cut -c1-250; tail -5 out/log.md | cut -c1-200
````

### TOOL RESULT  2026-12-25T18:40:17

````
14 out/runs/extra.jsonl
1 20 0.6 {'pbarG': (0.9857, 0.0003), 'cv2': (0.6446, 0.0007), 'tail': (10.9854, 0.0065), 'pinvhalf': (10.8281, 0.0031), 'Dlaw': (0.0329, 0.0), 'c': (2.8112, 0.0), 'KSlaw': (0.0204, 0.0003), 'KSresc': 
1 30 0.6 {'pbarG': (0.9905, 0.0004), 'cv2': (0.6227, 0.0008), 'tail': (10.7485, 0.0087), 'pinvhalf': (10.6462, 0.0052), 'Dlaw': (0.0322, 0.0), 'c': (2.8327, 0.0011), 'KSlaw': (0.0128, 0.0007), 'KSresc
# Time delay at partial angular-momentum breaking: the uncoupled shape is never kept

**Question.** GOE blocks J = 0..Jmax are partly coupled with strength Omega, and one channel enters through J = 0. Is the time-delay density
P_Omega(tau) equal to P0(tau/n)/n for some constant n? The source (arXiv:2203.13598, Supplement V.2.2) assumes this form and says: "At finite Omega, it is not
entirely clear that the distribution of time delays will have the same form, but for simplicity we make this assumption."

**Answer. No, for every 0 < Omega < infinity and every Jmax >= 1.** In the limit of large blocks the delay is, in law,
tau = t_H u(theta) / (p* chi2_3), with t_H = 2 pi hbar rho0 and three independent factors. Here p* is the weight of a level in the J = 0 block, size biased. P_Omega is
a scale mixture of P0, and it is a rescaled P0 only if p* is constant. We prove that p* has a bounded density at every finite nonzero coupling.

## Claims (G = (1+Jmax)^2)

1. **Limit law.** The law of tau converges as the block size grows, to P_Omega(tau) = E[p* P0(p* tau)]. The phase is independent of p* and chi2_3. The proof holds for every Jmax, every
   Omega and every channel strength kappa (kappa = 1/4 in the problem).
2. **Weight law.** An exact finite-size formula for the density of the block weights. In the limit the density is smaller than any power of the smallest weight. For Jmax = 1
   the bound contains exp(-(pi^2 Omega^2/32)(q/p + 9p/q)) with q = 1-p. For large Omega the weights concentrate at p = 1/G: the mass outside a fixed neighborhood is at most C exp(-c Omega^2).
3. **No rescaling.** No constant n works. The distance Delta(Omega) to the best rescaled P0 (largest difference of distribution functions) is positive, and the
   value at finite block size converges to it. So the misfit is not a finite-size effect.
4. **Mean and narrow-resonance tail.** The mean is G t_H at every Omega > 0. The tail exponent stays 5/2, and P_Omega/P0 tends to T(Omega) = E[(p*)^(-3/2)], which is finite and strictly
   larger than G^(3/2). So every rescaled form with n <= G underestimates the tail.
5. **Limits of the coupling.** For Omega to 0 the bulk returns to P0, but T(Omega) diverges. For Omega to infinity the rescaled form with n = G is recovered, and T tends to G^(3/2).

Claims 1 to 5 are proved in `proof.md`. `verify.py` checks the exact identities and tests the statements by simulation.

## Size of the departures (numerical, extrapolated in 1/block size)

`n fit` is the best rescaling constant in the sense of Delta. The best fit is made to the limit law built from the simulated weights. Fit errors are in `runs/table.json`, raw data in `runs/`.

| Jmax | Omega | rel. variance of p | Delta | n fit | tail factor T | T/n^(3/2) | T/G^(3/2) |
|---|---|---|---|---|---|---|---|
- 2026-12-25 18:19. The failed subtests are a finite-size effect: the correlation is 0.126, 0.061, 0.033, 0.015 at n = 10, 20, 40, 80 (Omega = 1), so it falls like 1/n. The checker now tests this deca
- 2026-12-25 18:20. Checker passes all claims in about 30 seconds.
- 2026-12-25 18:22. Strong-coupling runs (coupling 2, 3, 4, n up to 240): Omega^2 times the relative variance of the weight extrapolates to 0.29 to 0.30, compatible with the formal value 0.304.
- 2026-12-25 18:22. Read the full proof again. One gap found in the weak-coupling limit: convergence off the real axis alone did not give convergence of the derivative at a fixed real energy. Closed b
- 2026-12-25 18:22. Two more literature searches (general theorem, personal pages and Zenodo). Nothing an
[... 95 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:42:09

````
command:
cd /WORK; cp out/proof.md runs/proof_before_review.md
cat > runs/edit1.py <<'PYEOF'
f="out/proof.md"; s=open(f).read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); i=s.index(a); j=s.index(b,i); j+=len(b) if incl_b else 0
    s=s[:i]+new+s[j:]
# ---- 0.2 item 4: order of limits
a="5. **Limits of the coupling.** As $\\Omega\\to0$, $P_\\Omega\\to P_0$ weakly"
assert s.count(a)==1
s=s.replace(a,"   The order of limits is $n\\to\\infty$ first and $\\tau\\to\\infty$ second. The statement concerns the density of the limit law. That the two limits can be exchanged is not proved.\n"+a)
# ---- 0.3
cut("### 0.3 Results from the literature that are used","Notation: $C$ is a constant",r"""### 0.3 Results from the literature that are used

- (T1) $\mathrm{even}(GOE_n\cup GOE_{n+1})=GUE_n$ for independent spectra (Forrester and Rains, arXiv:solv-int/9907008, Theorem 5.2).
- (T2) Fixed-energy universality for $V_0+\sqrt tW$ with $V_0$ deterministic and regular (Landon, Sosoe and Yau, arXiv:1609.09011, Theorem 2.2).
- (T3) The number of points of a determinantal process in a bounded set is a sum of independent Bernoulli variables (Hough, Krishnapur, Peres and Virág, arXiv:math/0503110, Theorem 7). The GUE is such a process.
- (T4) The GOE spectrum, seen at a fixed number of level spacings from the center and scaled by its local density, converges in law to a translation invariant point process Sine$_1$ (Valkó and Virág, arXiv:0712.2000, Theorem 1 with $\beta=1$).
- (T5) For a smooth function $f$ of independent standard Gaussians, $\|f-Ef\|_r\le C_r\|\,|\nabla f|\,\|_r$ for $r\ge1$. This is Pisier's inequality, stated as Eq. (11) in Adamczak and Wolff, arXiv:1304.1826, with $\Phi(x)=|x|^r$.
- (T6) For a polynomial $Q$ of degree $D$ in independent Gaussians, $\|Q\|_4\le3^{D/2}\|Q\|_2$ (Kane, arXiv:1204.0543, Lemma 3 with $t=4$). By Hölder $\|Q\|_2\le\|Q\|_1^{1/3}\|Q\|_4^{2/3}$, hence $\|Q\|_2\le3^D\|Q\|_1$.

Two elementary facts are also used.

- (E1) Let $S$ be a sum of independent centered variables that are bounded by 1 in modulus, with total variance $\sigma^2$. Then $\|S\|_r\le C_r(1+\sigma^2)^{1/2}$. Indeed $e^x\le1+x+x^2$ for $|x|\le1$ gives $Ee^{\pm\theta S}\le e^{\theta^2\sigma^2}$ for
  $0\le\theta\le1$. With $\theta=(1+\sigma^2)^{-1/2}$ we get $Ee^{\theta|S|}\le2e$, which bounds all moments of $\theta|S|$.
- (E2) Let $f_n$ be sums $\sum_k\mu_{n,k}/(x_{n,k}-z)$ with $\mu_{n,k}\ge0$ that converge locally uniformly on the upper half-plane to $f$. Then the measures $\mu_n=\sum_k\mu_{n,k}\delta_{x_{n,k}}$ converge vaguely to a measure $\mu$ with $\mathrm{Im}f(x+iy)=by+\int\frac{y\,\mu(dx')}{(x-x')^2+y^2}$,
  $b\ge0$. Indeed $\int\mu_n(dx')/(1+x'^2)=\mathrm{Im}f_n(i)$ is bounded, so vague limit points exist. For $|x'|>R$ the Poisson kernel at $x+iy$ is $y(1+O(1/R))/(1+x'^2)$, so the mass that escapes to infinity contributes a term $by$. The representation determines $\mu$ (Stieltjes inversion), so there is one limit point.

""")
# ---- Lemma 1
cut("independent Bernoulli variables with mean at most $\\pi d|I|$","By (T1), $\\mathcal N_1+","independent Bernoulli variables (T3) with mean at most $\\pi d|I|$, so its centered $L^r$ norm is at most $C_r(1+|I|)^{1/2}$ by (E1). ")
cut("$E\\mathcal N_1=E\\mathcal N_U+O(1)$. This gives the first part of (a), and (b)","(c) is interlacing",r"""$E\mathcal N_1=E\mathcal N_U+O(1)$. This gives the first part of (a).

For (b) we need a lower bound for $K_N(x,x)$ near 0. First, $\varphi_{2l}(0)^2=\frac{(2l)!}{\sqrt\pi\,4^l\,l!^2}=\frac{1+o(1)}{\pi\sqrt l}$ and $\varphi_{2l+1}(0)=0$, so $K_N(0,0)=\frac{\sqrt{2N}}\pi(1+o(1))$. Second, let $k\in\{N-1,N\}$, $q=2k+1-x^2$ and
$S=\varphi_k^2+\varphi_k'^2/q$. From $\varphi_k''=-q\varphi_k$ we get $S'=2x\varphi_k'^2/q^2$, so $|S'|\le2|x|S/q$, and $S(x)\le eS(0)$ for $|x|\le\sqrt N/2$. As $\varphi_k'(0)=\sqrt{2k}\,\varphi_{k-1}(0)$, $S(0)\le C/\sqrt N$. So
$$\Big|\frac d{dx}K_N(x,x)\Big|=\sqrt{2N}\,|\varphi_N\varphi_{N-1}|\le C\quad(|x|\le\sqrt N/2),\qquad\sup_{|x|\le\epsilon_N\sqrt N}\Big|\frac{K_N(x,x)}{\sqrt{2N}}-\frac1\pi\Big|\to0\ \text{ if }\epsilon_N\to0.\tag{1.1}$$
In particular $K_N(x,x)\ge c\sqrt N$ for $|x|\le\delta_0\sqrt N$. In our units this is a density of at least $c$ on $|\lambda|\le\delta n$, and (b) follows. """)
# ---- Lemma 2 (i)
cut("*Proof of (i).* (a) is (T3)","**Lemma 3 (channel vector",r"""*Proof of (i).* (a) and (b) are (T4), since a shift by $e$ is a shift of the reference point by a fixed number of spacings, and the local density at 0 is $d_j$ by (1.1). For (c) write $A_0=\sqrt{1-t}A'+\sqrt tA''$ with independent copies and $t=N^{-1/2}$, $N=n$. We use units in which the semicircle
radius is 2, that is $\lambda=(n/\pi)u$. Let $V_0=\sqrt{1-t}A'-\omega\omega^T/(2x)$ in these units. It is independent of $A''$, and we may diagonalize it since the law of $A''$ is invariant.

*Regularity.* (T2) asks for $c\le\mathrm{Im}\,m_{V_0}(E+i\eta)\le C$ for $|E|\le N^{-1/8}$, $N^{-3/4}\le\eta\le10$, and for $\|V_0\|\le N^{C}$. For $\sqrt{1-t}A'$ consider first the mean of $\mathrm{Im}\,m$. Replacing $E\mathcal N_1$ by $E\mathcal N_U$ costs $O(1/(N\eta))$ after an integration by parts,
and the GUE part lies between two positive constants, because the GUE density is bounded above everywhere and below on a fixed interval around 0 by Lemma 1. The fluctuation at one point has $L^r$ norm at most $C_r(N\eta)^{-1/2}$ by Lemma 1(a), and a grid of $N^C$ points
suffices since $m$ is Lipschitz with constant $\eta^{-2}$. The rank-one term changes $m$ by at most $\pi/(N\eta)\le CN^{-1/4}$. The norm bound is clear. So there are fixed constants with $P(V_0\text{ is regular with these constants})\to1$. The times allowed in (T2) are
$N^{-3/4+\sigma}\le t\le N^{-1/4-\sigma}$, which contains $N^{-1/2}$.

*Local density.* Let $m_{fc}$ be the solution of $m_{fc}=m_{V_0}(z')$, $z'=tm_{fc}$, at energy 0. Taking imaginary parts gives $t\cdot\frac1N\sum_i|V_i-z'|^{-2}\le1$, so $|m_{fc}|\le t^{-1/2}$ and $|z'|\le t^{1/2}=N^{-1/4}$. Put $y=\mathrm{Im}z'$ and $g=N^{-3/4}$. The function
$\mathrm{Im}\,m_{V_0}(x'+iy)/y$ decreases in $y$, so $y<g$ would give $1\ge t\,\mathrm{Im}\,m_{V_0}(z')/y\ge ct/g=cN^{1/4}$, which is false for large $N$. So $z'$ lies in the regular region and $ct\le y\le Ct$. Now $\mathrm{Im}\,m_{V_0}(z')$ is a Poisson average, at a scale $y\to0$ around a point that tends to 0, of a counting measure whose mean has by
(1.1) a density close to $1/\pi$ near 0. With the fluctuation bound above, $\mathrm{Im}\,m_{V_0}(z')\to1$ in probability, so $\rho_{fc,t}(0)\to1/\pi=\rho_{sc}(0)$ in probability.

*Conditional use of (T2).* (T2) is stated for a deterministic sequence, with a constant that could depend on it. This does not matter. Fix $k$ and a test function $O$, and let $\mathcal R_N$ be the set of diagonal matrices of size $N$ that are regular with the fixed constants above. Let $a_N$ be the supremum over $V\in\mathcal R_N$ of the left side of the estimate in (T2).
Choose $V^{(N)}\in\mathcal R_N$ whose value is at least $a_N/2$ (or at least 1 if $a_N=\infty$). This is one deterministic regular sequence, so (T2) shows that its values tend to 0, hence $a_N\to0$. So the bound holds uniformly on $\mathcal R_N$, and it applies conditionally on $(A',\omega)$ on an event of probability tending to 1.

*Conclusion.* So all factorial moment measures of the spectrum of $A_x$ near 0, tested against smooth functions, have the same limits as those of the GOE, first conditionally on $(A',\omega)$ and with limits that do not depend on the condition. For the GOE these limits are the factorial moments of Sine$_1$, by (T4) and the uniform moment bounds of Lemma 1(a).
By (T1) and (T3) a count of Sine$_1$ in a bounded interval is at most $2S+C$ with $S$ a sum of independent Bernoulli variables of bounded mean, so it has exponential moments of all orders, and the factorial moments determine the law. Hence the spectrum of $A_x$ converges in law to Sine$_1$. $\square$

""")
# ---- Lemma 4: name T5
assert s.count("The $L^r$ form of the Poincaré inequality gives")==1
s=s.replace("The $L^r$ form of the Poincaré inequality gives","The inequality (T5) gives")
s=s.replace("The Poincaré inequality gives $E_V|X_c-E_VX_c|^2","By (T5) with $r=2$, $E_V|X_c-E_VX_c|^2",1)
s=s.replace("hypercontractivity (T3)","hypercontractivity (T6)")
open(f,"w").write(s)
PYEOF
python3 -I runs/edit1.py && grep -n "(T3)\|Rosenthal\|Poincar" out/proof.md | cut -c1-140; wc -l out/runs/extra.jsonl; date -u
````

### TOOL RESULT  2026-12-25T18:42:09

````
49:- (T3) The number of points of a determinantal process in a bounded set is a sum of independent Bernoulli variables (Hough, Krishnapur, P
72:independent Bernoulli variables (T3) with mean at most $\pi d|I|$, so its centered $L^r$ norm is at most $C_r(1+|I|)^{1/2}$ by (E1). By (
112:By (T1) and (T3) a count of Sine$_1$ in a bounded interval is at most $2S+C$ with $S$ a sum of independent Bernoulli variables of bounde
37 out/runs/extra.jsonl
Fri Dec 25 18:42:09 UTC 2026
````

### TOOL CALL Bash  2026-12-25T18:43:02

````
command:
cd /WORK
cat > runs/edit2.py <<'PYEOF'
f="out/proof.md"; s=open(f).read()
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("The norm bound is clear.","The norm bound holds with probability tending to 1 by Markov's inequality for $\\mathrm{Tr}V_0^2$.")
rep("Let $m_{fc}$ be the solution of $m_{fc}=m_{V_0}(z')$, $z'=tm_{fc}$, at energy 0. Taking imaginary parts gives","Let $m_{fc}$ be the solution of $m_{fc}=m_{V_0}(z')$, $z'=i\\eta+tm_{fc}$, in the limit $\\eta\\downarrow0$. Taking imaginary parts for $\\eta>0$ and then the limit gives")
# ---- Lemma 6
cut("*Proof.* Multiply the near-far entries by $\\sqrt t$.","**Proposition 7",r"""*Proof.* *Step 1, the far traces.* Multiply the near-far entries by $\sqrt t$, $t\in[0,1]$, and call the matrix $H_t$, so $H_1=H$ and $H_0=H^{(M)}$. Since $\eta_*$ depends on $D$ only and the variances stay below $s_*^2$, Lemmas 4 and 5 hold for every $t$ with the same constants. Put
$\delta=\sum_{j,a}|X_{j,far}(z_a)|$. Summing Lemma 5 over the far indices of block $j$ gives $E_V|X_{j,far}(z_a)|\le|S_{j,M}|+C(1+\eta_*)^4Q_{j,M}$. By (ii), Cauchy-Schwarz and the moments of $\eta_*$, $E\delta\le CM^{-1/2}$. This proves the last claim.

*Step 2, the derivative in $t$.* Let $F_\alpha$ run over the finitely many values $X_j(z_a),J_q(z_a)$. The interpolation formula of Lemma 4 and the chain rule, with the derivatives of $\Theta$ bounded, give
$$\Big|\frac d{dt}E\Theta(H_t)\Big|\le C_\Theta E\Big[\sum_\alpha\sum_{c,c'}\Big|\sum_{a\in c,\,b\in c'}\partial^2_{ab}F_\alpha\Big|+\sum_\alpha\sum_{c,c'}\sum_{a\in c,\,b\in c'}|\partial_{ab}F_\alpha|^2\Big].\tag{2.2}$$
Here $c$ is the near class of a block and $c'$ the far class of an adjacent block, and $s_{ab}$ is constant on $c\times c'$. Products of derivatives of two different $F_\alpha$ were split by $2|uv|\le|u|^2+|v|^2$.

*Step 3, the terms.* Let $\Xi=1+|q|^2+\sum_{c,a}|X_c(z_a)|$, with the sum over all near and far classes. Then $\delta\le C\Xi$. Fix $z=z_a$, $\eta=\mathrm{Im}z$, and constants may depend on $\eta$. We use three bounds, all from the Ward identity: $\|P_{c'}G\|_{HS}^2=\mathrm{Im}X_{c'}/\eta\le C\delta$, $\|P_cG\|^2_{HS}\le C\Xi$, and $\|G\|\le1/\eta$.

For $F=X_j$ put $Y=GP_jG$. By (2.1) the second derivative gives three sums.
- $|\sum_{a,b}G_{aa}Y_{bb}|=|X_c|\,|\sum_{b\in c'}Y_{bb}|\le\Xi\,\|P_{c'}G\|_{HS}^2\le C\Xi\delta$, since $|Y_{bb}|\le\sum_k|G_{bk}|^2$.
- $|\sum_{a,b}G_{bb}Y_{aa}|=|X_{c'}|\,|\sum_{a\in c}Y_{aa}|\le\delta\,\|P_cG\|^2_{HS}\le C\Xi\delta$.
- $|\sum_{a,b}G_{ab}Y_{ab}|\le\|P_{c'}G\|_{HS}\|Y\|_{HS}\le C\delta^{1/2}\,\eta^{-1}\|P_jG\|_{HS}\le C\delta^{1/2}\Xi^{1/2}$.

The first derivatives give $\sum_{a,b}4|Y_{ab}|^2\le4\|GP_jGP_{c'}\|_{HS}^2\le4\eta^{-2}\|GP_{c'}\|_{HS}^2\le C\delta$.

For $F=J_q$ put $g=Gq$. Then $\partial_{ab}J_q=-2g_ag_b$ and $\partial_{ab}^2J_q=2(G_{aa}g_b^2+G_{bb}g_a^2+2G_{ab}g_ag_b)$. We have $|g|^2\le|q|^2/\eta^2\le C\Xi$ and $\sum_{b\in c'}|g_b|^2=|P_{c'}Gq|^2\le|q|^2\|P_{c'}G\|_{HS}^2\le C\Xi\delta$.
- $|\sum_{a,b}G_{aa}g_b^2|\le|X_c|\sum_{b\in c'}|g_b|^2\le C\Xi^2\delta$.
- $|\sum_{a,b}G_{bb}g_a^2|\le|X_{c'}|\,|g|^2\le C\Xi\delta$.
- $|\sum_{a,b}G_{ab}g_ag_b|\le\|P_{c'}G\|_{HS}\,|g|\,(\sum_{b\in c'}|g_b|^2)^{1/2}\le C\delta^{1/2}\,\Xi^{1/2}\,(\Xi\delta)^{1/2}=C\Xi\delta$.

The first derivatives give $4\sum_{a,b}|g_a|^2|g_b|^2\le C\Xi\cdot\Xi\delta=C\Xi^2\delta$.

*Step 4, the end.* Since $\Xi\ge1$ and $\delta\le C\Xi$, every term is at most $C\Xi^3\delta^{1/2}$. All moments of $\Xi$ are bounded uniformly in $n,M,t$ by Lemma 4, the moments of $\eta_*$ and those of $|q|$. So (2.2) is at most $C(E\Xi^6)^{1/2}(E\delta)^{1/2}\le CM^{-1/4}$. Integrate over $t\in[0,1]$. $\square$

""")
# ---- Prop 7
cut("*Proof.* We may take $q$ exactly Gaussian.","**Consequences.**",r"""*Proof.* *Step 1, Gaussian $q$.* The functions $\Theta$ of Lemma 6 are bounded. Replacing the conditional law of $q$ by that of independent $N(0,v')$ variables changes $E\Theta$ by at most $\|\Theta\|_\infty$ times the mean total variation distance, which tends to 0. So we may take $q$ exactly Gaussian. Its norm has bounded moments because the number of
indices with $|\lambda_i|\le M_0$ does.

*Step 2, reduction to a finite matrix.* Fix $M\ge M_0$. In $H^{(M)}$ near and far indices do not interact. The vector $q$ is supported on near indices, so $J_q$ depends only on the near part. $X_j$ is the sum of the near trace and the far trace, and by Lemma 6 the far trace has $L^1$ norm at most $CM^{-1/2}$. As $\Theta$ is Lipschitz,
$$|E\Theta(H)-E\Theta_M(D\cap[-M,M])|\le CM^{-1/4}\quad\text{for all }n,\tag{2.3}$$
where $\Theta_M(\cdot)$ is defined for $m+1$ finite sets of points in $[-M,M]$: form the matrix with these points on the diagonal and independent Gaussian couplings of the given variances between adjacent blocks, add an independent Gaussian vector on the points of block 0 in $[-M_0,M_0]$, and take the mean of $\Theta$ over the Gaussians. The order of the points does not
matter since the Gaussians are exchangeable. $\Theta_M$ is bounded, and it is continuous for the vague topology at every configuration without points at $\pm M,\pm M_0$: near such a configuration the number of points is constant and the matrix depends continuously on them.

*Step 3, the limit.* The $D_j$ are independent and converge in law to Sine$_1$ processes by (i), which almost surely have no point at $\pm M,\pm M_0$ (they are stationary). So $E\Theta_M(D\cap[-M,M])\to\ell_M(\Theta)$ as $n\to\infty$, and $\ell_M(\Theta)$ is the same for all admissible sequences. By (2.3) the upper and lower limits of $E\Theta(H)$ differ from
$\ell_M(\Theta)$ by at most $CM^{-1/4}$. Let $M\to\infty$. So $E\Theta(H)$ converges, and its limit $\lim_M\ell_M(\Theta)$ is universal.

*Step 4, convergence of functions.* By Lemma 4, $E|X_j(z)|$ is bounded uniformly in $n$ and $z\in Z$, and $|J_q(z)|\le|q|^2/\mathrm{Im}z$. For analytic functions, bounded means on compact sets give tightness in the topology of locally uniform convergence (mean value property and Montel's theorem). By step 3 the joint laws of the values at finitely many points converge, and
these determine the law of an analytic function. $\square$

""")
# ---- (T3) references in consequences and (C)
rep("$N$ is integer valued and locally finite. $\\nu_\\omega$ and $\\nu_j$ are carried by its atoms, so $K_\\infty$ extends",r"""(C) Almost surely $N$ has at least one atom.

*Proof.* Let $X=\sum_jX_j$ be the full trace and $X^0$ its value without coupling, both at finite $n$. *No mass escapes.* Let $\mathcal A_R$ be the event that $2^l\ge c_1(1+\sum_c|X_c^0(i2^l)|)$ for all $l$ with $2^l\ge R$. It depends on $D$ only, and by (ii) $P(\mathcal A_R^c)\le C/R$. On $\mathcal A_R$ the proof of Lemma 4 applies at each $\eta=2^l\ge R$
and gives $\sum_c|E_VX_c(i\eta)|\le2(1+\sum_c|X_c^0(i\eta)|)$. As $\mathcal N_H(-\eta,\eta)\le2\eta\,\mathrm{Im}X(i\eta)$, we get $E[\mathcal N_H(-\eta,\eta)1_{\mathcal A_R}]\le C\eta$, and summing over dyadic shells $E[1_{\mathcal A_R}\sum_{|E_k|>R}E_k^{-2}]\le C/R$. So the
constant $b$ of (E2) is 0 for the limit $X_\infty$ of $X$, that is $\mathrm{Im}X_\infty(i\eta)=\sum_{E\in N}\frac{\eta N(\{E\})}{E^2+\eta^2}$.
*The trace is not small.* On $\mathcal A_R$ and for dyadic $\eta\ge R$ the same proof gives $|E_VX(i\eta)-X^0(i\eta)|\le\frac C\eta(1+\sum_c|X^0_c(i\eta)|)^2$ and $E_V|X-E_VX|^2\le C\eta^{-3}(1+\sum_c|X_c^0(i\eta)|)$. With the bounded moments of $X^0_c(i\eta)$ this shows that $X(i\eta)-X^0(i\eta)\to0$ in probability as $\eta\to\infty$, uniformly in $n$. And
$\mathrm{Im}X^0(i\eta)\ge\mathcal N_D(-\eta,\eta)/(2\eta)$, which by Lemma 1 is at least $c/4$ with probability at least $1-C/\eta$, for $C\le\eta\le\delta n$. So $P(\mathrm{Im}X_\infty(i\eta)\ge c/8)\to1$ as $\eta\to\infty$. If $N$ had no atom, $\mathrm{Im}X_\infty$ would vanish. So this has probability 0. $\square$

$N$ is integer valued and locally finite. $\nu_\omega$ and $\nu_j$ are carried by its atoms, so $K_\infty$ extends""")
rep("real on the line, increasing between its poles.","real on the line, nondecreasing between its poles. (By (C) and Lemma 11 below $\\nu_\\omega\\ne0$ almost surely, so $K_\\infty$ is not constant and is strictly increasing between its poles.)")
# ---- Lemma 11
cut("*Proof.* Let $W=[-1,1]$. At finite $n$, given $H$","So each atom $E$ of $N$ is the limit",r"""*Proof.* Let $W=[-1,1]$. By stationarity it is enough to treat atoms in the interior of $W$.

*Step 1, every atom has mass in $\nu_\omega$ and $\nu_0$.* At finite $n$, given $H$, $\omega\cdot\psi_k$ is $N(0,vp_{k,0})$. If $(\omega\cdot\psi_k)^2<\delta$, then $p_{k,0}<\sqrt\delta$ or $vg_k^2<\sqrt\delta$, where $g_k=\omega\cdot\psi_k/\sqrt{vp_{k,0}}$ is standard normal given $H$. By Corollary 10(a) with $k=0$ and the bounded mean of
$N^n(W)$, for $n\ge n_0$,
$$P(\exists k:E_k\in W,\ (\omega\cdot\psi_k)^2<\delta)\le E\#\{k:E_k\in W,\,p_{k,0}<\sqrt\delta\}+C\,P(vg^2<\sqrt\delta)\le C\delta^{1/4}.$$
Use a probability space on which the convergence in (A) is almost sure. Suppose the limit has an atom $E$ of $N$ in the interior of $W$ with $\nu_\omega(\{E\})<\delta/2$. Choose an open interval $I\ni E$ in $W$ whose end points are not atoms of $N$ and with $\nu_\omega(I)<\delta/2$. Then $N^n(I)\to N(I)\ge1$ and $\nu^n_\omega(I)\to\nu_\omega(I)$, so for
large $n$ some level in $I$ has $(\omega\cdot\psi_k)^2<\delta$. By Fatou's lemma the probability of this event is at most $C\delta^{1/4}$. Let $\delta\to0$. So almost surely every atom of $N$ has $\nu_\omega(\{E\})>0$. The same argument with $p_{k,0}$ in place of $(\omega\cdot\psi_k)^2$ gives $\nu_0(\{E\})>0$.

*Step 2, a common space for $H$ and $H_x$.* Fix a real $x\ne0$. $H$ and $H_x$ are functions of the same $(A,\omega,V)$. By (A) and (B) the objects of $H$ and of $H_x$ each converge in law, so together they are tight. Along a subsequence they converge jointly in law, and by Skorokhod's theorem almost surely on some probability space. Write
$(N,\nu_\omega,K_\infty)$ and $(N^x,\nu^x_\omega)$ for the limits. The pair $(N^x,\nu^x_\omega)$ has the law of $(N,c_x\nu_\omega)$ by (B). So step 1 also shows that almost surely every atom of $N^x$ has positive $\nu_\omega^x$ mass.

*Step 3, a double level of $N$ is an atom of $N^x$.* Suppose $N(\{E\})\ge2$ for some $E$ in the interior of $W$. At finite $n$ the levels of $H$ are almost surely simple and all $\omega\cdot\psi_k\ne0$. So there are consecutive levels $E_k<E_{k+1}$ of $H$ that both tend to $E$. Between them $K_n=\frac12\sum_l(\omega\cdot\psi_l)^2/(E_l-e)$ increases from
$-\infty$ to $\infty$, so $K_n(e_n)=x$ for some $e_n$ with $E_k<e_n<E_{k+1}$. By $\det(H_x-e)=\det(H-e)(1-K_n(e)/x)$, $e_n$ is a level of $H_x$. As $e_n\to E$, $N^x(\{E\})\ge1$.

*Step 4, this atom has no mass in $\nu_\omega^x$.* The spectral function of $H_x$ at $\omega$ is $f_n=2xK_n/(x-K_n)$ by the rank-one formula. On the upper half-plane $\mathrm{Im}K_\infty>0$, because $\nu_\omega\neq0$ by step 1. So $f_n\to f=2xK_\infty/(x-K_\infty)$ locally uniformly, and by (E2) $\nu^x_\omega$ is the measure of $f$. By step 1, $K_\infty$ has a pole at $E$.
Hence $f(E+iy)\to-2x$ as $y\downarrow0$, and $\nu^x_\omega(\{E\})=\lim_{y\downarrow0}y\,\mathrm{Im}f(E+iy)=0$.

Steps 3 and 4 contradict the last sentence of step 2, unless double levels have probability 0. $\square$

""")
rep("and Lemma 11 this measure has the law of $c_x\\nu_\\omega$.","and Lemma 11 (steps 2 and 4) this measure has the law of $c_x\\nu_\\omega$.")
rep("On $W=[0,1]$, $K_\\infty$ is smooth and increasing between finitely many poles, so","On $W=[0,1]$, $K_\\infty$ is smooth and strictly increasing between finitely many poles, by (C) and Lemma 11, so")
open(f,"w").write(s)
PYEOF
python3 -I runs/edit2.py && grep -n ";" out/proof.md | head; wc -l out/runs/extra.jsonl; date -u
````

### TOOL RESULT  2026-12-25T18:43:02

````
49 out/runs/extra.jsonl
Fri Dec 25 18:43:02 UTC 2026
````

### TOOL CALL Bash  2026-12-25T18:43:35

````
command:
cd /WORK
cat > runs/edit3.py <<'PYEOF'
f="out/proof.md"; s=open(f).read()
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("because $\\nu_\\omega\\neq0$ by step 1.","because $\\nu_\\omega\\neq0$ by (C) and step 1.")
cut("For $\\Omega\\ge1$ each weak limit, as $n\\to\\infty$,","*Proof.* (a) If $\\min p_j=\\delta$",r"""Let $r_j^\circ=(d_{j+1}/d_j)^{1/2}$ and $x_j=\log(r_j/r_j^\circ)$. The minimum of $\mathcal Q$ is at $x=0$, that is $p_j=d_j/G$, and
$$\mathcal Q-\mathcal Q_{min}=\frac{\pi^2}2\sum_{j<m}s_j^2\big(d_jr_j-d_{j+1}/r_j\big)^2=2\pi^2\sum_{j<m}s_j^2d_jd_{j+1}\sinh^2x_j .\tag{3.1}$$
There are constants $C,c_0>0$ that depend only on $m$, such that for every $\Omega\ge1$ each weak limit, as $n\to\infty$, of the normalized weight law $\rho_n(E,\vec p)d\vec p/\rho_n(E)$ has a density with respect to $dx=\prod dx_j$ of at most
$$C\,\Omega^{C}\prod_{j<m}(\cosh x_j)^C\exp\Big(-c_0\Omega^2\sum_{j<m}\sinh^2x_j\Big).\tag{3.2}$$

""")
i=s.index("(b) Repeat the proof of Lemma 9 with the box $B_\\Omega$"); j=s.index("For $m=1$ the exponent is",i)
s=s[:i]+r"""
(b) Formula (3.1) is $a^2+b^2-2ab=(a-b)^2$ with $a=d_jr_j=(d_jd_{j+1})^{1/2}e^{x_j}$ and $b=d_{j+1}/r_j=(d_jd_{j+1})^{1/2}e^{-x_j}$. Write $s_j=\sigma_j\Omega$, where $\sigma_j^2=\frac3{64}(1/d_j+1/d_{j+1})$ depends only on $j$. In this proof $C,c$ denote constants that depend only on $m$, while $n_0$ and $o(1)$ may depend on $\Omega$, which is fixed when
$n\to\infty$. $\Phi$ is the function of the proof of Lemma 9, written in the variable $x$.

*Upper bound.* The first step of the proof of Lemma 9 is an inequality with the constant $3^{2m}$, whatever the variances are:
$$\rho_n(E,\vec p)\le 3^{2m}c_n\,p_0^{-1}\prod_jp_j^{-1}\,\Pi_n(r)\,\Phi(x),\qquad\Pi_n(r)=\prod_j\Big(1+\frac{2\tau_j^2}{\alpha_j}\Big)^{-(N_j-1)/4}.$$
As $\tau_j^2/\alpha_j=O(1/n)$, $\Pi_n(r)\to e^{-\mathcal Q(r)}$ locally uniformly in $r\in(0,\infty)^m$. By the proof of (a), $\Pi_n(r)\le C_{l,\Omega}\prod_j(r_j+r_j^{-1})^{-l}$ for every $l$ and $n\ge n_l$, which allows dominated convergence below.

*Lower bound on a small box.* Let $B_\Omega=\{|x_j|\le1/\Omega,\ j<m\}$. There $\sinh^2x_j\le2\Omega^{-2}$, so by (3.1) $\mathcal Q\le\mathcal Q_{min}+C$, because $s_j^2=\sigma_j^2\Omega^2$. Let $\mathcal G_n$ be the event that for all $j$, $|\sum_{i\ge2}T_{j,i}^2-(N_j-1)\tau_j^2|\le n^{2/3}\tau_j^2$ and $|T_{j,1}|\le n^{1/4}$. The sum has variance
$2(N_j-1)\tau_j^4$ and $T_{j,1}$ has variance $\tau_j^2$, so $P(\mathcal G_n^c)\to0$ uniformly on $B_\Omega$ by Chebyshev's inequality. On $\mathcal G_n$,
$$w\ge\exp\Big(-\sum_j\Big[\frac{(N_j-1)\tau_j^2+n^{2/3}\tau_j^2}{2\alpha_j}+\frac{(1+n^{1/4})^2}{4\alpha_j}\Big]\Big)=e^{-\mathcal Q(r)-o(1)},$$
uniformly on $B_\Omega$ and for $|E|\le1$, since $\alpha_j$ is of order $n$. As in Lemma 9, $E[|\det M'|1_{\mathcal G_n^c}]\le3^{2m}P(\mathcal G_n^c)^{1/2}\Phi\le\frac12\Phi$ for $n\ge n_0$. So $E[w|\det M'|]\ge\frac13e^{-\mathcal Q(r)}\Phi\ge c\,e^{-\mathcal Q_{min}}\Phi$ on $B_\Omega$. The map $x\to\vec p$ does not depend on $\Omega$, and on
$\{|x_j|\le1\}$ its Jacobian and the $p_j$ lie between positive constants that depend only on $m$. Integrating Lemma 8 over $B_\Omega$,
$$\rho_n(E)\ge c\,c_n\,e^{-\mathcal Q_{min}}\int_{B_\Omega}\Phi\,dx .$$

*Comparison of $\Phi$ with its mean over the box.* Let $P$ be a polynomial of degree at most $D$ in one variable $y$, and $I=[e^{-1/\Omega},e^{1/\Omega}]$. Its half-length $h=\sinh(1/\Omega)$ satisfies $h\ge1/\Omega$. By equivalence of norms on polynomials of degree $D$ on $[-1,1]$ and scaling, $\sup_I|P|\le C_Dh^{-1}\int_I|P|dy$. By the growth bound for Chebyshev polynomials,
$|P(y)|\le(2(1+|y-y_0|/h))^D\sup_I|P|$ for real $y$, with $y_0$ the center of $I$. Hence $|P(y)|\le C_D\Omega^{D+1}(1+y)^D\int_I|P|dy$ for $y>0$. A Laurent polynomial $L$ of degree at most $2m$ in $y$ and $y^{-1}$ is $y^{-2m}P$ with $D=4m$. On $I$ the variable $y=e^{x}$ lies in $[e^{-1},e]$. So
$$|L(e^{x})|\le C\,\Omega^{4m+1}(\cosh x)^{2m}\int_{|x'|\le1/\Omega}|L(e^{x'})|dx',$$
because $(1+y)^{4m}y^{-2m}=(y^{1/2}+y^{-1/2})^{4m}\le C(\cosh x)^{2m}$. Apply this to $\det M'$, realization by realization, in the variables $x_0,\dots,x_{m-1}$ one after the other. The degree in each variable is at most $2m$, and the constants do not depend on the realization, on $n$ or on $\Omega$. Taking expectations,
$$\Phi(x)\le C\,\Omega^{C}\prod_{j<m}(\cosh x_j)^{2m}\int_{B_\Omega}\Phi\,dx'.$$

*Conclusion.* The three estimates give, for $|E|\le1$ and $n\ge n_0(\Omega)$,
$$\frac{\rho_n(E,\vec p)}{\rho_n(E)}\le C\,\Omega^C\,p_0^{-1}\prod_jp_j^{-1}\prod_{j<m}(\cosh x_j)^{2m}\ \Pi_n(r)\,e^{\mathcal Q_{min}} .$$
The factors $c_n$ and $\int_{B_\Omega}\Phi$ have cancelled. The powers of $p_j^{-1}$ are at most powers of $\prod\cosh x_j$, up to constants, and the Jacobian $|d\vec p/dx|$ is bounded. By dominated convergence every weak limit has a density in $x$ of at most $C\Omega^C\prod(\cosh x_j)^Ce^{-(\mathcal Q-\mathcal Q_{min})}$. By (3.1) this is (3.2) with
$c_0=2\pi^2\min_j\sigma_j^2d_jd_{j+1}$. $\square$

"""+s[j:]
cut("By Corollary 10(b) the normalized law $\\Lambda/G$ has mass","**Item 3.**",r"""It remains to show the concentration. By Corollary 10(b), $\Lambda/G$ has a density in $x$ bounded by (3.2). Outside a $\delta$-neighborhood of
$(d_j/G)_j$ some $|x_j|$ is at least $\epsilon=\epsilon(\delta,m)>0$, so $S=\sum_j\sinh^2x_j\ge\sinh^2\epsilon$. For $\Omega\ge1$ we split $e^{-c_0\Omega^2S}\le e^{-\frac12c_0\Omega^2\sinh^2\epsilon}\,e^{-\frac12c_0S}$. The integral of $\prod(\cosh x_j)^Ce^{-c_0S/2}$ is finite and does not depend on $\Omega$, and $\Omega^C$ is absorbed by the first factor.
So the mass is at most $C_\delta e^{-c_\delta\Omega^2}$. As $p_0\le1$, the law $p_0\Lambda$ of $p^*$ satisfies the same bound, up to the factor $G$. $\square$

""")
rep("The bound of Corollary 10(b) also makes $p_0^{-1/2}$ uniformly integrable under $\\Lambda/G$, so","The same splitting, with the extra factor $p_0^{-1}\\le C\\prod(\\cosh x_j)^{C}$, shows that $\\int p_0^{-1}d\\Lambda$ over the complement of a neighborhood of $(d_j/G)_j$ is at most $C_\\delta e^{-c_\\delta\\Omega^2}$. So $p_0^{-1/2}$ is uniformly integrable under $\\Lambda/G$ for $\\Omega\\ge1$, and")
open(f,"w").write(s)
PYEOF
python3 -I runs/edit3.py; grep -n ";" out/proof.md | head -3; grep -n "Corollary 10(b)\|(b) Let" out/proof.md | cut -c1-170; sed -n '/^\*\*Item 2/,/^\*\*Item 3/p' out/proof.md | cut -c1-300; wc -l out/runs/extra.jsonl; tail -1 runs/extra.log | cut -c1-60; date -u
````

### TOOL RESULT  2026-12-25T18:43:36

````
264:**Corollary 10.** (a) For every $k$ there is $C_k$ with $\rho_n(E,\vec p)\le C_k\rho_n(E)(\min_jp_j)^k$ for $n\ge n_k$, $|E|\le1$. (b) Let
342:**Item 2.** The bound on the density of $\Lambda$ is Corollary 10(a). Integration over the other weights gives a bounded density of $p_0$, and a factor $p_0$ gives th
**Item 2.** The bound on the density of $\Lambda$ is Corollary 10(a). Integration over the other weights gives a bounded density of $p_0$, and a factor $p_0$ gives that of $p^*$. It remains to show the concentration. By Corollary 10(b), $\Lambda/G$ has a density in $x$ bounded by (3.2). Outside a $\
$(d_j/G)_j$ some $|x_j|$ is at least $\epsilon=\epsilon(\delta,m)>0$, so $S=\sum_j\sinh^2x_j\ge\sinh^2\epsilon$. For $\Omega\ge1$ we split $e^{-c_0\Omega^2S}\le e^{-\frac12c_0\Omega^2\sinh^2\epsilon}\,e^{-\frac12c_0S}$. The integral of $\prod(\cosh x_j)^Ce^{-c_0S/2}$ is finite and does not depend on
So the mass is at most $C_\delta e^{-c_\delta\Omega^2}$. As $p_0\le1$, the law $p_0\Lambda$ of $p^*$ satisfies the same bound, up to the factor $G$. $\square$

**Item 3.** Suppose $P_\Omega=P_0(\cdot/c)/c$. Let $\phi_0(s)=Ee^{is\log\tau_0}$ with $\tau_0$ of law $P_0$, and $\phi_*(s)=Ee^{-is\log p^*}$. Then $\phi_0(s)\phi_*(s)=\phi_0(s)c^{is}$. As $\phi_0\ne0$ near $s=0$, $|\phi_*(s)|=1$ near 0, so $p^*$ is constant. This contradicts its bounded density. Th
58 out/runs/extra.jsonl
3 80 0.3 {'pbarG': (0.9913, 0.006), 'cv2': (5.5639, 0.0607),
Fri Dec 25 18:43:36 UTC 2026
````

### TOOL CALL Bash  2026-12-25T18:43:37

````
command:
cd /WORK; sed -n '/^\*\*Corollary 10/,/^(b) Formula/p' out/proof.md | cut -c1-420; sed -n '/^### 0.2/,/^### 0.3/p' out/proof.md | sed -n 22,40p | cut -c1-240
````

### TOOL RESULT  2026-12-25T18:43:37

````
**Corollary 10.** (a) For every $k$ there is $C_k$ with $\rho_n(E,\vec p)\le C_k\rho_n(E)(\min_jp_j)^k$ for $n\ge n_k$, $|E|\le1$. (b) Let
$$\mathcal Q(r)=\sum_j\frac{N_j\tau_j^2}{2\alpha_j}=\frac{\pi^2}2\sum_{j<m}s_j^2\big(d_j^2r_j^2+d_{j+1}^2r_j^{-2}\big).$$
Let $r_j^\circ=(d_{j+1}/d_j)^{1/2}$ and $x_j=\log(r_j/r_j^\circ)$. The minimum of $\mathcal Q$ is at $x=0$, that is $p_j=d_j/G$, and
$$\mathcal Q-\mathcal Q_{min}=\frac{\pi^2}2\sum_{j<m}s_j^2\big(d_jr_j-d_{j+1}/r_j\big)^2=2\pi^2\sum_{j<m}s_j^2d_jd_{j+1}\sinh^2x_j .\tag{3.1}$$
There are constants $C,c_0>0$ that depend only on $m$, such that for every $\Omega\ge1$ each weak limit, as $n\to\infty$, of the normalized weight law $\rho_n(E,\vec p)d\vec p/\rho_n(E)$ has a density with respect to $dx=\prod dx_j$ of at most
$$C\,\Omega^{C}\prod_{j<m}(\cosh x_j)^C\exp\Big(-c_0\Omega^2\sum_{j<m}\sinh^2x_j\Big).\tag{3.2}$$

*Proof.* (a) If $\min p_j=\delta$, then some $r_j$ or $1/r_j$ is at least $((m+1)\delta)^{-1/(2m)}$, since the largest weight is at least $1/(m+1)$ and at most $m$ ratios join the two indices. As $\tau_j^2/\alpha_j$ is $\pi^2d_j\tau_j^2/n$, the last product of Lemma 9 is at most $C_l(\sum_j\tau_j^2)^{-l}$ for every $l$ and $n\ge n_l$, and $\sum_j\tau_j^2\ge c\max_j(r_j^2,r_j^{-2})$.

(b) Formula (3.1) is $a^2+b^2-2ab=(a-b)^2$ with $a=d_jr_j=(d_jd_{j+1})^{1/2}e^{x_j}$ and $b=d_{j+1}/r_j=(d_jd_{j+1})^{1/2}e^{-x_j}$. Write $s_j=\sigma_j\Omega$, where $\sigma_j^2=\frac3{64}(1/d_j+1/d_{j+1})$ depends only on $j$. In this proof $C,c$ denote constants that depend only on $m$, while $n_0$ and $o(1)$ may depend on $\Omega$, which is fixed when

### 0.3 Results from the literature that are used
````

## ASSISTANT  2026-12-25T18:43:43

Proof edits are in. Most of the extra block sizes have finished, so I'm rebuilding the extrapolation with linear, quadratic and cubic fits side by side.

### TOOL CALL Bash  2026-12-25T18:43:48

````
command:
cd /WORK; ls runs/extra.done; wc -l < out/runs/extra.jsonl
cat > runs/fits.py <<'E'
import sys,json,os
sys.path.insert(0,"out/src")
import numpy as np,law
S={}
for f in ("out/runs/sweep.jsonl","out/runs/strong.jsonl","out/runs/extra.jsonl"):
    for l in open(f):
        r=json.loads(l);r["f"]=f;S.setdefault((r["Jmax"],r["Omega"]),{})[r["n"]]=r
def fit(x,y,e,deg):
    A=np.vander(x,deg+1,increasing=True)/e[:,None];C=np.linalg.inv(A.T@A);b=C@A.T@(y/e);return b[0],C[0,0]**.5,((A@b-y/e)**2).sum(),len(x)-deg-1
lt=law.LG[::10]
for (J,O),d in sorted(S.items()):
    G=(J+1)**2;ns=np.array([n for n in sorted(d) if n>=12])
    y=np.array([d[n]["stats"]["pinvhalf"]*d[n]["stats"]["pbarG"]**.5 for n in ns]);e=np.array([d[n]["se"]["pinvhalf"] for n in ns])
    o=[]
    for deg in(1,2,3):
        if len(ns)>deg+1:
            b,s,c,k=fit(1/ns,y,e,deg);o.append(f"{b:.3f}({s:.3f}) {c:.1f}/{k}")
    m=ns>=ns[1]; b,s,c,k=fit(1/ns[m],y[m],e[m],2);o.append(f"drop1: {b:.3f}({s:.3f}) {c:.1f}/{k}")
    print(J,O,list(map(int,ns)),"|"," | ".join(o))
E
/TOOLS/python3 -I runs/fits.py
````

### TOOL RESULT  2026-12-25T18:43:49

````
ls: cannot access 'runs/extra.done': No such file or directory
61
/WORK/runs/fits.py:9: RuntimeWarning: invalid value encountered in scalar power
  A=np.vander(x,deg+1,increasing=True)/e[:,None];C=np.linalg.inv(A.T@A);b=C@A.T@(y/e);return b[0],C[0,0]**.5,((A@b-y/e)**2).sum(),len(x)-deg-1
1 0.05 [20, 30, 50, 70, 100, 140, 200] | 78.431(0.073) 35.0/5 | 79.175(0.150) 2.8/4 | 79.259(0.308) 2.7/3 | drop1: 79.198(0.237) 2.7/3
1 0.1 [20, 30, 50, 70, 100, 140, 200] | 40.250(0.032) 23.5/5 | 40.523(0.069) 3.5/4 | 40.489(0.150) 3.5/3 | drop1: 40.521(0.118) 3.5/3
1 0.2 [20, 30, 50, 70, 100, 140, 200] | 21.457(0.016) 13.5/5 | 21.570(0.035) 0.5/4 | 21.551(0.064) 0.4/3 | drop1: 21.556(0.049) 0.3/3
1 0.3 [20, 40, 50, 80, 100, 160, 200] | 15.518(0.006) 51.4/5 | 15.597(0.013) 2.7/4 | 15.553(0.034) 0.8/3 | drop1: 15.565(0.027) 1.0/3
1 0.6 [20, 30, 50, 70, 100, 140, 200] | 10.339(0.004) 20.1/5 | 10.373(0.009) 0.6/4 | 10.364(0.018) 0.2/3 | drop1: 10.368(0.012) 0.2/3
1 1.0 [20, 40, 50, 80, 100, 160, 200] | 8.877(0.001) 62.6/5 | 8.896(0.003) 0.3/4 | 8.899(0.008) 0.2/3 | drop1: 8.898(0.007) 0.3/3
1 1.5 [20, 30, 50, 70, 100, 140, 200] | 8.390(0.001) 20.2/5 | 8.402(0.003) 1.2/4 | 8.402(0.006) 1.2/3 | drop1: 8.402(0.005) 1.2/3
1 2.0 [20, 30, 50, 60, 70, 100, 120, 140, 200, 240] | 8.215(0.001) 41.9/8 | 8.227(0.002) 0.4/7 | 8.226(0.004) 0.2/6 | drop1: 8.227(0.003) 0.2/6
1 3.0 [50, 60, 80, 100, 120, 150, 200, 240, 300] | 8.097(0.001) 1.7/7 | 8.100(0.003) 0.4/6 | 8.099(0.006) 0.3/5 | drop1: 8.100(0.003) 0.3/5
1 4.0 [50, 60, 80, 100, 120, 150, 200, 240, 300] | 8.050(0.001) 8.7/7 | 8.058(0.003) 0.1/6 | 8.056(0.006) 0.1/5 | drop1: 8.057(0.003) 0.1/5
1 6.0 [50, 80, 100, 150, 200, 300, 400] | 8.013(0.001) 25.8/5 | 8.025(0.003) 0.1/4 | 8.026(0.007) 0.1/3 | drop1: 8.025(0.005) 0.1/3
2 0.1 [18, 25, 35, 50, 70, 100, 140] | 495.560(0.771) 45.1/5 | 506.402(1.922) 7.2/4 | 503.580(5.803) 6.9/3 | drop1: 506.046(4.148) 7.2/3
2 0.3 [18, 25, 35, 50, 70, 100, 140] | 83.057(0.087) 59.9/5 | 84.360(0.211) 13.6/4 | 83.496(0.439) 8.6/3 | drop1: 83.716(0.313) 5.9/3
2 1.0 [18, 25, 35, 50, 70, 100, 140] | 32.085(0.017) 14.8/5 | 32.210(0.037) 0.3/4 | 32.229(0.087) 0.2/3 | drop1: 32.223(0.060) 0.2/3
2 2.0 [18, 25, 35, 50, 70, 100, 140] | 28.218(0.008) 28.4/5 | 28.295(0.017) 0.3/4 | 28.290(0.037) 0.3/3 | drop1: 28.290(0.028) 0.2/3
2 4.0 [18, 25, 35, 50, 70, 100, 140] | 27.255(0.005) 41.7/5 | 27.318(0.011) 0.4/4 | 27.327(0.023) 0.1/3 | drop1: 27.323(0.017) 0.2/3
3 0.3 [12, 15, 20, 30, 40, 60, 80] | 276.118(0.401) 400.5/5 | 298.335(1.187) 5.1/4 | 294.342(3.095) 3.2/3 | drop1: 295.384(2.187) 2.5/3
3 1.0 [12, 15, 20, 30, 40, 60] | 79.578(0.055) 111.1/4 | 80.794(0.128) 0.5/3 | 80.658(0.281) 0.2/2 | drop1: 80.737(0.173) 0.3/2
3 2.0 [15, 30, 60] | 67.670(0.035) 8.1/1 | drop1: 146.027(487059.182) 976234.4/-1
3 4.0 [15, 30, 60] | 64.654(0.023) 12.0/1 | drop1: 66.987(nan) 9815440.1/-1
````

### TOOL CALL Bash  2026-12-25T18:44:04

````
command:
cd /WORK; cat out/src/law.py | head -40
cat > out/src/table.py <<'E'
# usage: table.py RUNS_DIR. Limit values by extrapolation in 1/n over all block sizes n>=12 (weighted least squares).
# The fit is quadratic in 1/n. A linear fit is rejected by the data (chi2 of 51 for 5 degrees of freedom at Jmax=1, Omega=0.3).
# Quoted error: statistical error of the quadratic fit (scaled by sqrt(chi2/dof) if that exceeds 1) plus the change under a cubic fit.
# Weights are normalized by their mean (p -> p/(G mean p)), which removes the change of the local density.
import sys,os,json,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,law
D0=sys.argv[1];S={}
for f in("sweep","strong","extra"):
    f=os.path.join(D0,f+".jsonl")
    for l in open(f):
        r=json.loads(l);r["q"]=f+f".J{r['Jmax']}_n{r['n']}_O{r['Omega']}.npy";S.setdefault((r["Jmax"],r["Omega"]),{})[r["n"]]=r
def fit(x,y,s,deg):
    A=np.vander(1/x,deg+1,increasing=True)/s[:,None];C=np.linalg.inv(A.T@A);b=C@(A.T@(y/s));return b[0],C[0,0]**.5,float(((A@b-y/s)**2).sum()),len(x)-deg-1
def ext(x,y,s):
    x,y,s=(np.array(a,float) for a in(x,y,s));v,e,c,k=fit(x,y,s,2);v3=fit(x,y,s,3)[0];c1=fit(x,y,s,1)
    return [float(v),float(e*max(1,(c/k)**.5)+abs(v3-v)),round(c,1),k,round(c1[2],1),c1[3]]
lt=law.LG[::3];out=[]
print("Jmax Omega | relvar p (err) | Delta (err) | best c (err) | T (err) | chi2 of T quadratic, linear")
for (J,O),d in sorted(S.items()):
    G=(J+1)**2;ns=[n for n in sorted(d) if n>=12];R={k:[] for k in("cv2","D","c","T")};E={k:[] for k in R}
    for n in ns:
        a,s=d[n]["stats"],d[n]["se"];q=np.load(d[n]["q"]).astype(float);g=a["pbarG"]
        D,c=law.best(law.mix(q/(q.mean()*G),q,lt),lt,np.exp(np.linspace(-.1,np.log(G)+.2,1500)))
        for k,v,e in(("cv2",a["cv2"],s["cv2"]),("D",D,max(s["Dlaw"],1e-4)),("c",c,max(s["c"],2e-3)),("T",a["pinvhalf"]*g**.5,s["pinvhalf"]*g**.5)):R[k].append(v);E[k].append(e)
    z={k:ext(ns,R[k],E[k]) for k in R};out.append(dict(Jmax=J,Omega=O,sizes=ns,raw={k:[round(float(v),5) for v in R[k]] for k in R},**z))
    print(J,O,"| "+" | ".join(f"{z[k][0]:.4f} ({z[k][1]:.4f})" for k in("cv2","D","c","T")),"|",z["T"][2:])
json.dump(out,open(os.path.join(D0,"table.json"),"w"),indent=0)
E
ls runs/extra.done; wc -l < out/runs/extra.jsonl; time /TOOLS/python3 -I out/src/table.py out/runs 2>&1 | tail -30
````

### TOOL RESULT  2026-12-25T18:44:10

````
# Limit law tools. tau in units of t_H = 2 pi hbar rho0. Law: tau = u(theta)/(pstar*chi2_3).
import numpy as np
from scipy.stats import chi2
KAP=0.25
_th=(np.arange(200)+.5)*np.pi/200
_u=KAP/(np.cos(_th)**2+KAP**2*np.sin(_th)**2)
def F0(t):
    """distribution function of the uncoupled delay (periodic midpoint rule in theta)"""
    t=np.atleast_1d(np.asarray(t,float));out=np.empty(len(t))
    for i in range(0,len(t),2000): out[i:i+2000]=chi2.sf(_u/t[i:i+2000,None],3).mean(1)
    return out
LG=np.linspace(np.log(1e-3),np.log(1e6),6001)      # log t grid
F0G=F0(np.exp(LG))
def F0i(lt): return np.interp(lt,LG,F0G,left=0.,right=1.)
C0=np.mean(_u**1.5)/np.sqrt(2*np.pi)               # P0(t) ~ C0 t^(-5/2)
def mix(p,w,lt):
    """F_Omega on log grid lt for levels with weights p. w = p gives the size-biased mixture"""
    h,e=np.histogram(np.log(p),bins=1500,range=(-30,0),weights=w);c=.5*(e[1:]+e[:-1]);k=h>0
    return (h[k]/h.sum())@np.array([F0i(lt+x) for x in c[k]])
def best(F,lt,cs):
    """best rescaled uncoupled law in sup distance: returns (distance, c)"""
    d=np.array([np.abs(F0i(lt-np.log(c))-F).max() for c in cs]);i=int(d.argmin());return d[i],cs[i]
ls: cannot access 'runs/extra.done': No such file or directory
65
1 1.0 | 0.2619 (0.0009) | 0.0179 (0.0002) | 3.3942 (0.0028) | 8.8962 (0.0054) | [0.3, 4, 63.4, 5]
1 1.5 | 0.1256 (0.0006) | 0.0097 (0.0001) | 3.6842 (0.0060) | 8.4019 (0.0037) | [1.2, 4, 20.8, 5]
1 2.0 | 0.0730 (0.0003) | 0.0060 (0.0001) | 3.8065 (0.0027) | 8.2275 (0.0036) | [0.4, 7, 44.2, 8]
1 3.0 | 0.0333 (0.0006) | 0.0028 (0.0002) | 3.9104 (0.0078) | 8.1003 (0.0041) | [0.4, 6, 1.8, 7]
1 4.0 | 0.0189 (0.0005) | 0.0017 (0.0003) | 3.9475 (0.0041) | 8.0576 (0.0039) | [0.1, 6, 9.4, 7]
1 6.0 | 0.0082 (0.0003) | 0.0007 (0.0002) | 3.9772 (0.0045) | 8.0248 (0.0033) | [0.1, 4, 29.7, 5]
2 0.1 | 6.1235 (0.1139) | 0.0336 (0.0005) | 1.4403 (0.0103) | 506.4066 (5.3747) | [7.2, 4, 45.4, 5]
2 0.3 | 3.1039 (0.0841) | 0.0625 (0.0004) | 2.8649 (0.0308) | 84.3614 (1.2551) | [13.7, 4, 60.3, 5]
2 1.0 | 0.4895 (0.0047) | 0.0290 (0.0005) | 6.8757 (0.0431) | 32.2098 (0.0559) | [0.3, 4, 15.0, 5]
2 2.0 | 0.1266 (0.0015) | 0.0098 (0.0002) | 8.3142 (0.0310) | 28.2950 (0.0216) | [0.3, 4, 29.7, 5]
2 4.0 | 0.0308 (0.0020) | 0.0028 (0.0003) | 8.8162 (0.0316) | 27.3181 (0.0201) | [0.4, 4, 45.3, 5]
3 0.3 | 5.4105 (0.0422) | 0.0757 (0.0003) | 3.5132 (0.0224) | 298.3421 (5.3391) | [5.2, 4, 405.9, 5]
3 1.0 | 0.7087 (0.0067) | 0.0372 (0.0005) | 11.2455 (0.0495) | 80.8037 (0.2208) | [0.6, 4, 122.1, 5]
3 2.0 | 0.1708 (0.0027) | 0.0129 (0.0006) | 14.3646 (0.0721) | 68.0557 (0.0930) | [0.6, 3, 57.8, 4]
Traceback (most recent call last):
  File "/WORK/out/src/table.py", line 26, in <module>
    z={k:ext(ns,R[k],E[k]) for k in R};out.append(dict(Jmax=J,Omega=O,sizes=ns,raw={k:[round(float(v),5) for v in R[k]] for k in R},**z))
         ^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/table.py", line 16, in ext
    x,y,s=(np.array(a,float) for a in(x,y,s));v,e,c,k=fit(x,y,s,2);v3=fit(x,y,s,3)[0];c1=fit(x,y,s,1)
                                                                      ^^^^^^^^^^^^
  File "/WORK/out/src/table.py", line 14, in fit
    A=np.vander(1/x,deg+1,increasing=True)/s[:,None];C=np.linalg.inv(A.T@A);b=C@(A.T@(y/s));return b[0],C[0,0]**.5,float(((A@b-y/s)**2).sum()),len(x)-deg-1
                                                       ^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 659, in inv
    ainv = _umath_linalg.inv(a, signature=signature)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 144, in _raise_linalgerror_singular
    raise LinAlgError("Singular matrix")
numpy.linalg.LinAlgError: Singular matrix

real	0m5.716s
user	0m5.547s
sys	0m0.168s
````

### TOOL CALL Bash  2026-12-25T18:44:18

````
command:
cd /WORK
cat > runs/vf.py <<'E'
import os
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"):os.environ[k]="1"
import numpy as np,time,sys
V=.5/np.pi
def go(a):
    n,x,R,seed=a;rng=np.random.default_rng(seed);q=[]
    for _ in range(R):
        a=rng.standard_normal((n,n));a=(a+a.T)*np.sqrt(n/(2*np.pi**2));om=rng.standard_normal(n)*np.sqrt(V)
        e,v=np.linalg.eigh(a-np.outer(om,om)/(2*x));q.append((om@v[:,np.abs(e)<3])**2)
    q=np.concatenate(q)/V;p=1/(1+.0625/x**2);return n,x,len(q),round(q.mean()/p,4),round((q*q).mean()/q.mean()**2,3)
from multiprocessing import Pool
if __name__=="__main__":
    J=[(n,x,40000 if n<100 else 12000,s) for n in(40,80,160) for x in(.15,.5) for s in(1,2)]
    t=time.time()
    with Pool(12) as p:
        for r in p.imap(go,J):print(r,flush=True)
    print(time.time()-t)
E
python3 -I runs/vf.py; ls runs/extra.done; wc -l < out/runs/extra.jsonl; grep -n "small\[n\]=\|KSlaw" out/verify.py | head; date -u
````

### TOOL RESULT  2026-12-25T18:44:46

````
(40, 0.15, 235532, np.float64(1.0206), np.float64(3.055))
(40, 0.15, 235359, np.float64(1.027), np.float64(3.071))
(40, 0.5, 237130, np.float64(0.9959), np.float64(2.997))
(40, 0.5, 236879, np.float64(0.9967), np.float64(2.979))
(80, 0.15, 237913, np.float64(1.0102), np.float64(3.027))
(80, 0.15, 237967, np.float64(1.0059), np.float64(3.021))
(80, 0.5, 238675, np.float64(1.0006), np.float64(2.998))
(80, 0.5, 238798, np.float64(0.9937), np.float64(2.983))
(160, 0.15, 71880, np.float64(1.0056), np.float64(2.995))
(160, 0.15, 71742, np.float64(1.0039), np.float64(2.995))
(160, 0.5, 71957, np.float64(0.998), np.float64(2.985))
(160, 0.5, 71845, np.float64(1.0002), np.float64(2.999))
27.933274269104004
runs/extra.done
70
81:    P_,T_,Th_,f_=run(1,n,1.0,R,60+n); small[n]=(P_,T_,f_); corr[1,n,1.0]=spearmanr(np.abs(Th_),T_/uf(Th_))[0]
Fri Dec 25 18:44:46 UTC 2026
````

## ASSISTANT  2026-12-25T18:44:49

The finite-size bias at n=80 is about 1%, so a 4% tolerance with about 24,000 samples is justified, down from 12%.

### TOOL CALL Bash  2026-12-25T18:45:02

````
command:
cd /WORK
/TOOLS/python3 -I out/src/table.py out/runs > runs/table.log 2>&1; head -7 runs/table.log; tail -2 runs/table.log
python3 -I - <<'E'
import json
t=json.load(open("out/runs/table.json"))
for r in t:
    if r["Jmax"]==1 and r["Omega"] in(.3,1.0): i=r["sizes"].index(40);print(r["Omega"],{k:r["raw"][k][i] for k in r["raw"]},r["D"])
E
cat > runs/edit4.py <<'PYEOF'
f="out/verify.py"; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("(about one minute, one core)","(about 45 seconds, one core)")
i=s.index("rng=np.random.default_rng(11); n=120; xx=0.15; q=[]"); j=s.index("data={}; corr={}; small={}")
s=s[:i]+'''# (at n=80 the finite-size bias of the mean is about 1 percent, the statistical error about 0.9 percent)
rng=np.random.default_rng(11); n=80
for xx in (0.15,0.5):
    q=[]
    for _ in range(4000):
        a=rng.standard_normal((n,n)); a=(a+a.T)*np.sqrt(n/(2*np.pi**2)); om=rng.standard_normal(n)*np.sqrt(V)
        e_,v_=np.linalg.eigh(a-np.outer(om,om)/(2*xx)); q.append((om@v_[:,np.abs(e_)<3])**2)
    q=np.concatenate(q)/V; pred=1/(1+KAP**2/xx**2)
    check(1,f"variance factor 1/(1+kappa^2/x^2) at x={xx}, tolerance 4 percent",abs(q.mean()/pred-1)<.04 and abs((q**2).mean()/q.mean()**2-3)<.3,f"{q.mean():.4f} vs {pred:.4f}, kurtosis {(q**2).mean()/q.mean()**2:.2f}, {len(q)} samples")
'''+s[j:]
rep("follow the mixture law, Jmax={Jm} n={n} Omega={Om}\"","follow the mixture law with the measured local density factor f, Jmax={Jm} n={n} Omega={Om}\"")
rep('f"KS={d:.4f} (local density factor {f:.3f})")','f"KS={d:.4f} (f={f:.3f})")')
rep("# ================================================================ CLAIM 2: weight law",'''# distance to the pure limit form (f=1, weights as measured at size n). It is larger than with f and falls with the block size.
pure=[np.abs(mixture(P_,P_,F0)-ecdf(T_)).max() for P_,T_,_ in (small[10],small[20],data[1,1.0])]
check(1,"distance to the pure limit form (f=1) falls with the block size, Jmax=1 Omega=1",pure[0]>1.5*pure[1]>1.5*1.5*pure[2] and pure[2]<.025,"n=10, 20, 40: "+", ".join(f"{a:.4f}" for a in pure))
d03=np.abs(mixture(data[1,.3][0],data[1,.3][0],F0)-ecdf(data[1,.3][1])).max()
check(1,"distance to the pure limit form (f=1), Jmax=1 n=40 Omega=0.3",d03<.016,f"KS={d03:.4f}")

# ================================================================ CLAIM 2: weight law''')
i=s.index("lim={(1,.3)"); j=s.index("rng=np.random.default_rng(31)")
s=s[:i]+'''ref={(1,.3):(RAW03,EXT03),(1,1.0):(RAW10,EXT10)}   # (value of the separate sweep at the same size n=40, limit value of the README table)
for (Jm,Om),(D40,Dlim) in ref.items():
    P=data[Jm,Om][0]; d,c=best(mixture(P,P,F0))
    check(3,f"distance to the best rescaled law from the weights at n=40, Jmax={Jm} Omega={Om}",abs(d-D40)<.0015 and abs(d-Dlim)<.0025,f"{d:.4f} at c={c:.2f}, sweep at n=40 {D40}, extrapolated to infinite size {Dlim}")
'''+s[j:]
import json
for r in json.load(open("out/runs/table.json")):
    if r["Jmax"]==1 and r["Omega"] in (.3,1.0):
        k="03" if r["Omega"]==.3 else "10"; i=r["sizes"].index(40)
        s=s.replace("RAW"+k,f"{r['raw']['D'][i]:.4f}").replace("EXT"+k,f"{r['D'][0]:.4f}")
open(f,"w").write(s)
PYEOF
python3 -I runs/edit4.py && cd out && time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-230 check_output.txt
````

### TOOL RESULT  2026-12-25T18:45:42

````
Jmax Omega | relvar p (err) | Delta (err) | best c (err) | T (err) | chi2 of T quadratic, linear
1 0.05 | 2.6369 (0.0069) | 0.0163 (0.0013) | 1.1789 (0.0135) | 79.1753 (0.2337) | [2.8, 4, 35.1, 5]
1 0.1 | 2.2942 (0.0057) | 0.0260 (0.0003) | 1.3290 (0.0049) | 40.5231 (0.1027) | [3.5, 4, 23.6, 5]
1 0.2 | 1.7176 (0.0057) | 0.0384 (0.0002) | 1.7000 (0.0068) | 21.5705 (0.0546) | [0.5, 4, 13.6, 5]
1 0.3 | 1.2886 (0.0076) | 0.0414 (0.0003) | 2.0540 (0.0056) | 15.5968 (0.0565) | [2.7, 4, 51.6, 5]
1 0.6 | 0.5906 (0.0016) | 0.0313 (0.0002) | 2.8548 (0.0034) | 10.3735 (0.0179) | [0.6, 4, 20.3, 5]
1 1.0 | 0.2619 (0.0009) | 0.0179 (0.0002) | 3.3942 (0.0028) | 8.8962 (0.0054) | [0.3, 4, 63.4, 5]
3 2.0 | 0.1702 (0.0032) | 0.0127 (0.0002) | 14.3683 (0.0573) | 68.0437 (0.1042) | [0.8, 4, 63.1, 5]
3 4.0 | 0.0394 (0.0005) | 0.0035 (0.0002) | 15.5984 (0.0655) | 64.9550 (0.0641) | [0.1, 4, 53.1, 5]
0.3 {'cv2': 1.31328, 'D': 0.04146, 'c': 2.02934, 'T': 15.9273} [0.04144002878923283, 0.00027249540796582127, 1.3, 4, 1.5, 5]
1.0 {'cv2': 0.28504, 'D': 0.01901, 'c': 3.3516, 'T': 9.00199} [0.01794936947854336, 0.0001757378861044067, 0.4, 4, 1.4, 5]

real	0m33.799s
user	0m33.527s
sys	0m0.252s
exit 0
Claim 1 (limit law)
  [1] ok   K(e)=x puts a level of H_x at e with eigenvector (H-e)^-1 w: exact
  [1] ok   K'(e)=2x^2/(w.psi)^2: exact
  [1] ok   trace identity for the density of w given A_x: exact
  [1] ok   phase factor equals u(theta): symbolic
  [1] ok   variance factor 1/(1+kappa^2/x^2) at x=0.15, tolerance 4 percent: 0.2633 vs 0.2647, kurtosis 3.00, 23784 samples
  [1] ok   variance factor 1/(1+kappa^2/x^2) at x=0.5, tolerance 4 percent: 0.7950 vs 0.8000, kurtosis 3.01, 23903 samples
  [1] ok   simulated delays follow the mixture law with the measured local density factor f, Jmax=1 n=40 Omega=0.3: KS=0.0066 (f=0.986)
  [1] ok   phase arctan(K/(f kappa)) is uniform: KS=0.0042
  [1] ok   negative control: the best rescaled uncoupled law is rejected: KS=0.0440 at c=1.93
  [1] ok   simulated delays follow the mixture law with the measured local density factor f, Jmax=1 n=40 Omega=1.0: KS=0.0083 (f=0.967)
  [1] ok   phase arctan(K/(f kappa)) is uniform: KS=0.0050
  [1] ok   simulated delays follow the mixture law with the measured local density factor f, Jmax=2 n=20 Omega=0.5: KS=0.0071 (f=0.969)
  [1] ok   phase arctan(K/(f kappa)) is uniform: KS=0.0059
  [1] ok   negative control: the best rescaled uncoupled law is rejected: KS=0.0643 at c=4.10
  [1] ok   phase independent of the other factor in the limit: correlation falls like 1/n: n=10, 20, 40: 0.1269, 0.0663, 0.0439, linear extrapolation to 1/n=0: +0.0136
  [1] ok   distance to the pure limit form (f=1) falls with the block size, Jmax=1 Omega=1: n=10, 20, 40: 0.0717, 0.0369, 0.0210
  [1] ok   distance to the pure limit form (f=1), Jmax=1 n=40 Omega=0.3: KS=0.0121
Claim 2 (weight law)
  [2] ok   exact intensity formula, blocks of size 1 and 1: ratio constant to 1.1e-15
  [2] ok   negative control: a wrong power of p is detected: 
  [2] ok   exact intensity formula, blocks of size 2 and 3: distance of distribution functions 0.0010, 131806 levels
  [2] ok   exponent minus its minimum is a square, minimum at p1/p0=d1/d0: symbolic
  [2] ok   weights are spread out at Omega=0.3 (bounded density, not constant): relative variance 1.322
  [2] ok   concentration at p=1/4 for large coupling: P(|p-1/4|>0.1) at Omega=1,2,4: 0.4804, 0.1718, 0.0367
Claim 3 (the rescaled form fails)
  [3] ok   distance to the best rescaled law from the weights at n=40, Jmax=1 Omega=0.3: 0.0418 at c=2.03, sweep at n=40 0.0415, extrapolated to infinite size 0.0414
  [3] ok   distance to the best rescaled law from the weights at n=40, Jmax=1 Omega=1.0: 0.0197 at c=3.42, sweep at n=40 0.019, extrapolated to infinite size 0.0179
  [3] ok   negative control: with constant weight 1/4 a rescaling is found: 0.0019
Claim 4 (mean and tail)
  [4] ok   P0 is a density with mean 1 and tail C0 t^(-5/2): C0=0.544675
  [4] ok   tail factor exceeds G
[... 1017 more characters cut ...]
````

## ASSISTANT  2026-12-25T18:45:47

The checker passes with the tighter tolerances. Now the README table (three digits with errors), wording, sources, log and `summary.json`.

### TOOL CALL Bash  2026-12-25T18:46:18

````
command:
cd /WORK
T=$(date -u +%H:%M)
cat > runs/edit5.py <<'PYEOF'
import json,math,sys,re
T=sys.argv[1]; t=json.load(open("out/runs/table.json"))
def pm(v,e,maxd=4):
    d=min(maxd,max(0,-math.floor(math.log10(e)))) ; k=10**d; return f"{v:.{d}f} ± {math.ceil(e*k-1e-9)/k:.{d}f}"
def t3(v): return f"{float(f'{v:.3g}'):.{max(0,2-math.floor(math.log10(v)))}f}"
def T3(v,e):
    d=max(0,2-math.floor(math.log10(v))); k=10**d; return f"{v:.{d}f} ± {math.ceil(e*k-1e-9)/k:.{d}f}"
rows=["| Jmax | Omega | rel. variance of p | Delta | n fit | tail factor T | T/n^(3/2) | T/G^(3/2) |","|---|---|---|---|---|---|---|---|"]
for r in t:
    G=(r["Jmax"]+1)**2;Tv,Te=r["T"][:2];c=r["c"][0]
    rows.append(f"| {r['Jmax']} | {r['Omega']:g} | {pm(*r['cv2'][:2])} | {pm(*r['D'][:2])} | {pm(*r['c'][:2],2)} | {T3(Tv,Te)} | {t3(Tv/c**1.5)} | {t3(Tv/G**1.5)} |")
f="out/README.md"; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
i=s.index("| Jmax | Omega | rel."); j=s.index("Reading: the bulk misfit"); s=s[:i]+"\n".join(rows)+"\n\n"+s[j:]
rep("# Time delay at partial angular-momentum breaking: the uncoupled shape is never kept","# Time delay at partial angular-momentum breaking: in the limit of large blocks the uncoupled shape is never kept")
rep("**Answer. No, for every 0 < Omega < infinity and every Jmax >= 1.** In the limit of large blocks the delay is, in law,","**Answer. No, in the limit of large blocks, for every 0 < Omega < infinity and every Jmax >= 1.** In this limit the delay is, in law,")
rep("P_Omega is\na scale mixture of P0","The limit law P_Omega is\na scale mixture of P0")
rep("So every rescaled form with n <= G underestimates the tail.","So every rescaled form with n <= G underestimates the tail.\n   Order of limits: this is the tail of the limit law, block size to infinity first and tau to infinity second. The exchange of the two limits is not proved.")
rep("The best fit is made to the limit law built from the simulated weights. Fit errors are in `runs/table.json`, raw data in `runs/`.","The best fit is made to the limit law built from the simulated weights.\nThe values come from a fit quadratic in 1/n to 7 to 10 block sizes for each row (Jmax = 1: n from 20 or 50 up to 200, 240, 300 or 400. Jmax = 2: 18 to 140. Jmax = 3: 12 to 80). The errors are the statistical error of this fit plus its change when a cubic term is added.\nA fit linear in 1/n is rejected by the data (for Jmax = 1 and Omega = 0.3 its chi square is 52 for 5 degrees of freedom, against 2.7 for 4 with the quadratic term). An earlier version of this table used the linear fit and gave T too low, by 6 percent at Jmax = 3 and Omega = 0.3 and by at most 2 percent elsewhere.\nLevels are taken from |E| < 4 level spacings of block 0. At finite n the raw T depends on this window (about 0.6 percent at n = 40). This effect vanishes as n grows. All numbers, errors and raw values are in `runs/table.json`.")
i=s.index("and Omega^2 times the relative variance of p is 0.26"); j=s.index("\n",i)
cv={r["Omega"]:r["cv2"] for r in t if r["Jmax"]==1}
s=s[:i]+"and Omega^2 times the relative variance of p is "+", ".join(f"{cv[o][0]*o*o:.3f}" for o in (1.,2.,3.,4.,6.))+f" at Omega = 1, 2, 3, 4, 6 (errors {', '.join(f'{math.ceil(cv[o][1]*o*o*1000)/1000:.3f}' for o in (1.,2.,3.,4.,6.))}). The formal limit is 3/pi^2 = 0.304."+s[j:]
rep("Column B tends to Delta (0.0415 and 0.0178).","Column B tends to Delta (0.0414 and 0.0179).")
rep("- The proof treats energies","- The tail statement is about the limit law. That block size to infinity and tau to infinity can be exchanged is not proved. Simulated counts of long delays agree with the limit law within about 10 percent.\n- The proof treats energies")
i=s.index("`python3 -I verify.py` (about 30 seconds"); s=s[:i]+"""`python3 -I verify.py` (about 35 seconds, one core, needs numpy, scipy, sympy). The simulations are `src/sweep.sh`, `src/tests2.sh` and `src/extra.sh`, the table is `src/table.py`.

What the simulation checks compare, and how strictly:

- The main distance checks of claim 1 (tolerance 0.012) use the mixture law with the measured local density factor f (0.97 to 0.99 at the sizes used), not the pure limit law. This removes the leading finite-size effect.
- The distance to the pure limit law (f = 1) is checked separately. It is 0.072, 0.037, 0.021 at n = 10, 20, 40 for Omega = 1, and 0.012 at n = 40 for Omega = 0.3. The noise is about 0.003 to 0.007.
- The variance factor of the channel vector in the shifted block is checked at two shifts to 4 percent, with about 24000 samples each.
- Claim 3 compares with the value of the separate sweep at the same block size n = 40. The value extrapolated to infinite size is printed next to it.
- A first version tested the independence of the phase at single block sizes with a fixed tolerance and failed there (rank correlation about 0.045). Independence is a statement about the limit. The present check measures the correlation at n = 10, 20, 40, requires it to fall with n, and requires the value extrapolated in 1/n to be below 0.02.
"""
open(f,"w").write(s)
r=json.load(open("out/summary.json"))
r["title"]="No: for large blocks the delay law is a scale mixture of P0, never a rescaled P0, at any 0<Omega<infinity"
q=r["result"]
for a,b in [("The answer is no, for every","In the limit of large blocks the answer is no, for every"),
 ("The tail exponent stays $5/2$, and","In the tail of this limit law the exponent stays $5/2$, and"),
 ("about 0.042 at","about 0.041 at")]:
    assert q.count(a)==1,a; q=q.replace(a,b)
r["result"]=q
r["checker_note"]="verify.py checks the rank-one identities and the exponent exactly, the finite-size weight formula by quadrature and Monte Carlo, and all five claims by fixed-seed simulation with negative controls. The main distance checks include the measured local density factor, and the distance to the pure limit law is checked separately. The limit theorems themselves are proved in proof.md."
n=r["notes"]
n=[x for x in n if not x.startswith("The proof uses two published")]
n.insert(2,"The proof uses published theorems: Landon-Sosoe-Yau Theorem 2.2, Forrester-Rains Theorem 5.2, Hough-Krishnapur-Peres-Virag Theorem 7, Valko-Virag Theorem 1, and standard Gaussian inequalities")
n.insert(3,"Order of limits in the tail statement: block size to infinity first, then tau to infinity. The exchange is not proved")
n[-1]="Open: a closed form of the weight law, proved rates in the block size, and the constants of the weak and strong coupling expansions. The table values are extrapolated simulations with errors, not certified bounds"
r["notes"]=n
r["sources"]+=["Hough, Krishnapur, Peres and Virag, arXiv:math/0503110, https://arxiv.org/abs/math/0503110, Theorem 7: counts of determinantal processes are sums of independent Bernoulli variables",
"Valko and Virag, arXiv:0712.2000, https://arxiv.org/abs/0712.2000, Theorem 1: bulk limit of the GOE, translation invariance",
"Adamczak and Wolff, arXiv:1304.1826, https://arxiv.org/abs/1304.1826, Eq. (11): Pisier's Gaussian inequality",
"Kane, arXiv:1204.0543, https://arxiv.org/abs/1204.0543, Lemma 3: hypercontractive inequality for Gaussian polynomials"]
json.dump(r,open("out/summary.json","w"),indent=1); print(len(r["title"]))
f="out/sources.md"; s=open(f).read(); i=s.index("Textbook facts used without")
s=s[:i]+"""- https://arxiv.org/abs/math/0503110 (Hough, Krishnapur, Peres, Virag, introduction and Theorem 7): counts of determinantal processes are sums of independent Bernoulli variables.
- https://arxiv.org/abs/0712.2000 (Valko, Virag, Theorem 1): bulk limit of the beta ensembles, translation invariant limit. Used for the GOE.
- https://arxiv.org/abs/1304.1826 (Adamczak, Wolff, remark with Eq. 11): Pisier's inequality for functions of Gaussians.
- https://arxiv.org/abs/1204.0543 (Kane, Lemma 3): hypercontractive inequality for polynomials of Gaussians.
- https://arxiv.org/abs/1609.09011 (Theorem 2.2, read again): the theorem is stated for a deterministic sequence of regular matrices. The proof now derives the uniformity it needs.

The earlier list of textbook facts without a source is replaced by these references and by two short proofs (facts E1 and E2 in `proof.md`). The semicircle law is no longer used, Lemma 1 proves the bound on the density that is needed.
"""; open(f,"w").write(s)
open("out/log.md","a").write(f"""- 2026-12-25 18:37. A report on the submission arrived. It lists eight minor points and no fatal one. Public issue search: no submission on this problem.
- 2026-12-25 18:39. Point on the digits of T: the linear extrapolation in 1/n is rejected by the data. Started runs at additional block sizes (`src/extra.sh`), finished 18:44. The table now uses a quadratic fit, with errors that include the change under a cubic fit. T changed by up to 6 percent (Jmax = 3, Omega = 0.3: 280 became 298). Delta changed by at most 0.0008.
- 2026-12-25 18:43. Proof extended: citations for all facts used, the uniform use of the universality theorem, full proofs of Lemma 6, Proposition 7, Corollary 10(b) and Lemma 11, the order of limits in the tail statement.
- 2026-12-25 18:43. While doing this a gap was found that the report did not list: the proof used without proof that the limit process has at least one level. Statement (C) in Section 2 now proves it.
- 2026-12-25 {T}. Checker: variance factor tolerance 4 percent instead of 12, at two shifts and with more samples. New checks of the distance to the pure limit law. Clear labels in claim 3. All claims pass. Headline and README now say "in the limit of large blocks".
""")
PYEOF
python3 -I - <<'E'
import json
new={(r["Jmax"],r["Omega"]):r for r in json.load(open("/WORK/out/runs/table.json"))}
import re
for l in open("/WORK/out/README.md"):
    m=re.match(r"\| (\d) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| [\d.]+ \| [\d.]+ \|",l)
    if m:
        k=(int(m[1]),float(m[2]));r=new[k];print(k,f"T {float(m[6])/r['T'][0]-1:+.4f} D {float(m[4])-r['D'][0]:+.4f}",r["sizes"][0],r["sizes"][-1],len(r["sizes"]))
E
````

### TOOL RESULT  2026-12-25T18:46:18

````
(1, 0.05) T -0.0017 D -0.0007 20 200 7
(1, 0.1) T -0.0013 D -0.0002 20 200 7
(1, 0.2) T -0.0014 D -0.0000 20 200 7
(1, 0.3) T -0.0049 D +0.0001 20 200 7
(1, 0.6) T -0.0013 D +0.0000 20 200 7
(1, 1.0) T -0.0018 D -0.0001 20 200 7
(1, 1.5) T -0.0002 D -0.0000 20 200 7
(1, 2.0) T -0.0009 D +0.0000 20 240 10
(1, 3.0) T -0.0000 D +0.0001 50 300 9
(1, 4.0) T -0.0009 D -0.0001 50 300 9
(1, 6.0) T -0.0018 D -0.0001 50 400 7
(2, 0.1) T -0.0156 D -0.0003 18 140 7
(2, 0.3) T -0.0099 D +0.0001 18 140 7
(2, 1.0) T -0.0022 D -0.0001 18 140 7
(2, 2.0) T -0.0019 D -0.0000 18 140 7
(2, 4.0) T -0.0018 D -0.0001 18 140 7
(3, 0.3) T -0.0604 D +0.0004 12 80 7
(3, 1.0) T -0.0122 D -0.0005 12 80 7
(3, 2.0) T -0.0055 D -0.0000 12 80 7
(3, 4.0) T -0.0047 D -0.0001 12 80 7
````

### TOOL CALL Bash  2026-12-25T18:46:24

````
command:
cd /WORK
sed -i 's/The noise is about 0.003 to 0.007\./With the measured f the distances are 0.007 to 0.008, which bounds the noise./' runs/edit5.py
python3 -I runs/edit5.py "$(date -u +%H:%M)"; sed -n 1,75p out/README.md | cut -c1-330; rm -rf out/src/__pycache__
grep -n ';' out/*.md out/summary.json | cut -c1-120
grep -rnIE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|/DISK|user|RAW|EXT0" out | cut -c1-120; du -sh out/runs
````

### TOOL RESULT  2026-12-25T18:46:24

````
105
# Time delay at partial angular-momentum breaking: in the limit of large blocks the uncoupled shape is never kept

**Question.** GOE blocks J = 0..Jmax are partly coupled with strength Omega, and one channel enters through J = 0. Is the time-delay density
P_Omega(tau) equal to P0(tau/n)/n for some constant n? The source (arXiv:2203.13598, Supplement V.2.2) assumes this form and says: "At finite Omega, it is not
entirely clear that the distribution of time delays will have the same form, but for simplicity we make this assumption."

**Answer. No, in the limit of large blocks, for every 0 < Omega < infinity and every Jmax >= 1.** In this limit the delay is, in law,
tau = t_H u(theta) / (p* chi2_3), with t_H = 2 pi hbar rho0 and three independent factors. Here p* is the weight of a level in the J = 0 block, size biased. The limit law P_Omega is
a scale mixture of P0, and it is a rescaled P0 only if p* is constant. We prove that p* has a bounded density at every finite nonzero coupling.

## Claims (G = (1+Jmax)^2)

1. **Limit law.** The law of tau converges as the block size grows, to P_Omega(tau) = E[p* P0(p* tau)]. The phase is independent of p* and chi2_3. The proof holds for every Jmax, every
   Omega and every channel strength kappa (kappa = 1/4 in the problem).
2. **Weight law.** An exact finite-size formula for the density of the block weights. In the limit the density is smaller than any power of the smallest weight. For Jmax = 1
   the bound contains exp(-(pi^2 Omega^2/32)(q/p + 9p/q)) with q = 1-p. For large Omega the weights concentrate at p = 1/G: the mass outside a fixed neighborhood is at most C exp(-c Omega^2).
3. **No rescaling.** No constant n works. The distance Delta(Omega) to the best rescaled P0 (largest difference of distribution functions) is positive, and the
   value at finite block size converges to it. So the misfit is not a finite-size effect.
4. **Mean and narrow-resonance tail.** The mean is G t_H at every Omega > 0. The tail exponent stays 5/2, and P_Omega/P0 tends to T(Omega) = E[(p*)^(-3/2)], which is finite and strictly
   larger than G^(3/2). So every rescaled form with n <= G underestimates the tail.
   Order of limits: this is the tail of the limit law, block size to infinity first and tau to infinity second. The exchange of the two limits is not proved.
5. **Limits of the coupling.** For Omega to 0 the bulk returns to P0, but T(Omega) diverges. For Omega to infinity the rescaled form with n = G is recovered, and T tends to G^(3/2).

Claims 1 to 5 are proved in `proof.md`. `verify.py` checks the exact identities and tests the statements by simulation.

## Size of the departures (numerical, extrapolated in 1/block size)

`n fit` is the best rescaling constant in the sense of Delta. The best fit is made to the limit law built from the simulated weights.
The values come from a fit quadratic in 1/n to 7 to 10 block sizes for each row (Jmax = 1: n from 20 or 50 up to 200, 240, 300 or 400. Jmax = 2: 18 to 140. Jmax = 3: 12 to 80). The errors are the statistical error of this fit plus its change when a cubic term is added.
A fit linear in 1/n is rejected by the data (for Jmax = 1 and Omega = 0.3 its chi square is 52 for 5 degrees of freedom, against 2.7 for 4 with the quadratic term). An earlier version of this table used the linear fit and gave T too low, by 6 percent at Jmax = 3 and Omega = 0.3 and by at most 2 percent elsewhere.
Levels are taken from |E| < 4 level spacings of block 0. At finite n the raw T depends on this window (about 0.6 percent at n = 40). This effect vanishes as n grows. All numbers, errors and raw values are in `runs/table.json`.

| Jmax | Omega | rel. variance of p | Delta | n fit | tail factor T | T/n^(3/2) | T/G^(3/2) |
|---|---|---|---|---|---|---|---|
| 1 | 0.05 | 2.637 ± 0.007 | 0.016 ± 0.002 | 1.18 ± 0.02 | 79.2 ± 0.3 | 61.9 | 9.90 |
| 1 | 0.1 | 2.294 ± 0.006 | 0.0260 ± 0.0003 | 1.33 ± 0.01 | 40.5 ± 0.2 | 26.4 | 5.07 |
| 1 | 0.2 | 1.718 ± 0.006 | 0.0384 ± 0.0002 | 1
[... 2480 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T18:46:25

````
command:
cd /WORK; sed -n '/^(C) Almost/,/^## 3/p' out/proof.md | cut -c1-700; sed -n '/^\*\*Item 5/,$p' out/proof.md | cut -c1-500; grep -n '^\*\*\|^## \|\\tag' out/proof.md | cut -c1-90
````

### TOOL RESULT  2026-12-25T18:46:25

````
(C) Almost surely $N$ has at least one atom.

*Proof.* Let $X=\sum_jX_j$ be the full trace and $X^0$ its value without coupling, both at finite $n$. *No mass escapes.* Let $\mathcal A_R$ be the event that $2^l\ge c_1(1+\sum_c|X_c^0(i2^l)|)$ for all $l$ with $2^l\ge R$. It depends on $D$ only, and by (ii) $P(\mathcal A_R^c)\le C/R$. On $\mathcal A_R$ the proof of Lemma 4 applies at each $\eta=2^l\ge R$
and gives $\sum_c|E_VX_c(i\eta)|\le2(1+\sum_c|X_c^0(i\eta)|)$. As $\mathcal N_H(-\eta,\eta)\le2\eta\,\mathrm{Im}X(i\eta)$, we get $E[\mathcal N_H(-\eta,\eta)1_{\mathcal A_R}]\le C\eta$, and summing over dyadic shells $E[1_{\mathcal A_R}\sum_{|E_k|>R}E_k^{-2}]\le C/R$. So the
constant $b$ of (E2) is 0 for the limit $X_\infty$ of $X$, that is $\mathrm{Im}X_\infty(i\eta)=\sum_{E\in N}\frac{\eta N(\{E\})}{E^2+\eta^2}$.
*The trace is not small.* On $\mathcal A_R$ and for dyadic $\eta\ge R$ the same proof gives $|E_VX(i\eta)-X^0(i\eta)|\le\frac C\eta(1+\sum_c|X^0_c(i\eta)|)^2$ and $E_V|X-E_VX|^2\le C\eta^{-3}(1+\sum_c|X_c^0(i\eta)|)$. With the bounded moments of $X^0_c(i\eta)$ this shows that $X(i\eta)-X^0(i\eta)\to0$ in probability as $\eta\to\infty$, uniformly in $n$. And
$\mathrm{Im}X^0(i\eta)\ge\mathcal N_D(-\eta,\eta)/(2\eta)$, which by Lemma 1 is at least $c/4$ with probability at least $1-C/\eta$, for $C\le\eta\le\delta n$. So $P(\mathrm{Im}X_\infty(i\eta)\ge c/8)\to1$ as $\eta\to\infty$. If $N$ had no atom, $\mathrm{Im}X_\infty$ would vanish. So this has probability 0. $\square$

$N$ is integer valued and locally finite. $\nu_\omega$ and $\nu_j$ are carried by its atoms, so $K_\infty$ extends to a meromorphic function on a neighborhood of the real line, real on the line, nondecreasing between its poles. (By (C) and Lemma 11 below $\nu_\omega\ne0$ almost surely, so $K_\infty$ is not constant and is strictly increasing between its poles.) By stationarity a fixed $e$ is almost surely not an atom of $N$. Hence
$(K_n(e),K_n'(e))\to(K_\infty(e),K_\infty'(e))$ in law, for each fixed $e$.

## 3. The law of the block weights
**Item 5.** *Small coupling.* Let $\Omega\le1$ and $H_t=D+\sqrt tV$. As in the proof of Lemma 6, now with all pairs $a,b$ and with $q=\omega$, $\frac{d}{dt}E\Theta$, for $\Theta$ a function of finitely many values of $X_0,\dots,X_m,K_n$, is at most $Cs_*^2$ times an expectation of a polynomial in the $|X_c|$ and $\mathrm{Im}K_n$ (here $|G\omega|^2=2\mathrm{Im}K_n/\eta$ replaces the bound by $|q|^2$). These moments are bounded
uniformly in $n$ and $\Omega\le1$ by Lemma 4 and the Gaussian law of $\omega$ given $H$. So $E\Theta$ at coupling $\Omega$ and at coupling 0 differ by at most $C\Omega^2$, uniformly in $n$, and
this passes to the limit $n\to\infty$. Hence, as $\Omega\to0$, $(N,\nu_\omega,K_\infty)$ converges in law to its counterpart for uncoupled blocks. There $N$ is the union of the levels of all blocks, and a fixed $e$ is almost surely not one of them. As $N$ is integer valued, the
probability that some level, of whatever weight, lies within $\epsilon$ of $e$ has a limit superior that tends to 0 with $\epsilon$. Away from all levels $K_\infty$ is analytic near $e$, and convergence in the upper half-plane extends to $e$, together with the derivative. So $(K_\infty(e),K_\infty'(e))$ converges
in law to the uncoupled pair, and $P_\Omega\to P_0$ weakly. (The joint convergence with $N$ is needed here: levels of the other blocks have small mass in $\nu_\omega$ and are not seen by $K_\infty$ in the upper half-plane.) With the notation of item 3, $\phi_*(s)\to1$ for $s$ near 0, so $p^*\to1$ in probability. The mean is $G$ for all $\Omega>0$, so
$E[1_{p^*<1/2}/p^*]\to G-1$. By Hölder $E[1_{p^*<1/2}/p^*]\le T(\Omega)^{2/3}P(p^*<\frac12)^{1/3}$. The left side has a positive limit and the last factor tends to 0, so $T(\Omega)\to\infty$.

*Large coupling.* By item 2, $p^*\to1/G$ in probability, so $P_\Omega\to P_0(\cdot/G)/G$ weakly. The same splitting, with the extra factor $p_0^{-1}\le C\prod(\cosh x_j)^{C}$, shows tha
[... 4148 more characters cut ...]
````

## ASSISTANT  2026-12-25T18:46:30

One number in the README (the 0.6% window effect) is so far only the reviewer's measurement. I'm measuring it myself before it stays in, together with the final issue check.

### TOOL CALL Bash  2026-12-25T18:46:35

````
command:
cd /WORK
cat > runs/window.py <<'E'
import sys;sys.path.insert(0,"out/src")
import sim,numpy as np
from multiprocessing import Pool
def go(a):
    n,seed,R=a;rng=np.random.default_rng([9,n,seed]);o=[[],[]]
    for _ in range(R):
        e,v=np.linalg.eigh(sim.sample(rng,1,n,.3));p=(v[:n]**2).sum(0)
        for k,w in enumerate((2,4)):o[k].append(p[np.abs(e)<w])
    o=[np.concatenate(x) for x in o];return [4*(x**-.5).mean()*(4*x.mean())**.5 for x in o]
if __name__=="__main__":
    with Pool(30) as P:
        for n,R in((20,3000),(40,1500),(80,500)):
            z=np.array(P.map(go,[(n,s,R) for s in range(30)]));d=z[:,1]/z[:,0]-1
            print(n,"T |e|<2, |e|<4:",z.mean(0).round(3),"rel diff",round(d.mean(),5),"+-",round(d.std(ddof=1)/30**.5,5))
E
time /TOOLS/python3 -I runs/window.py; rm -rf out/src/__pycache__
python3 -I /TOOLS/list_issues.py PC-2754 | head -3; python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(r['title']);print(r['result'].count('. ')+1,'sentences');print(chr(92)*2 in r['result'])"
````

### TOOL RESULT  2026-12-25T18:46:47

````
20 T |e|<2, |e|<4: [16.24  16.411] rel diff 0.01057 +- 0.00056
40 T |e|<2, |e|<4: [15.877 15.917] rel diff 0.00253 +- 0.00061
80 T |e|<2, |e|<4: [15.759 15.777] rel diff 0.00118 +- 0.00089

real	0m9.938s
user	4m32.581s
sys	0m1.102s
0 issue(s) name PC-2754
No: for large blocks the delay law is a scale mixture of P0, never a rescaled P0, at any 0<Omega<infinity
8 sentences
False
````

### TOOL CALL Bash  2026-12-25T18:46:54

````
command:
cd /WORK
sed 's#"out/src"#__import__("os").path.dirname(__import__("os").path.abspath(__file__))#;1i # window dependence of T at Jmax=1, Omega=0.3: levels with |E|<2 against |E|<4' runs/window.py > out/src/window.py
python3 -I - "$(date -u +%H:%M)" <<'E'
import sys
f="out/README.md";s=open(f).read()
a="At finite n the raw T depends on this window (about 0.6 percent at n = 40). This effect vanishes as n grows."
assert a in s
s=s.replace(a,"At finite n the value of T depends on this window: against |E| < 2 it is higher by 1.06, 0.25 and 0.12 percent at n = 20, 40, 80 (errors 0.06, 0.06, 0.09, Jmax = 1, Omega = 0.3, `src/window.py`). This falls about like 1/n^2, which the quadratic term absorbs.")
open(f,"w").write(s)
open("out/log.md","a").write(f"- 2026-12-25 {sys.argv[1]}. Window dependence of T measured (`src/window.py`): 1.06, 0.25, 0.12 percent at n = 20, 40, 80. Public issue search again: no submission on this problem. Deliverables final.\n")
E
/TOOLS/python3 -I -c "import ast;ast.parse(open('out/src/window.py').read());print('syntax ok')"
grep -n ';' out/*.md out/summary.json | head -3; grep -rlI "user\|notes_review\.md" out; tail -6 out/log.md | cut -c1-150; tail -5 out/check_output.txt
echo "- review round done, table now quadratic fit, proof (C) added, verdict [setup value]" >> notes.md
````

### TOOL RESULT  2026-12-25T18:46:54

````
syntax ok
- 2026-12-25 18:37. A report on the submission arrived. It lists eight minor points and no fatal one. Public issue search: no submission on this probl
- 2026-12-25 18:39. Point on the digits of T: the linear extrapolation in 1/n is rejected by the data. Started runs at additional block sizes (`src/ex
- 2026-12-25 18:43. Proof extended: citations for all facts used, the uniform use of the universality theorem, full proofs of Lemma 6, Proposition 7, 
- 2026-12-25 18:43. While doing this a gap was found that the report did not list: the proof used without proof that the limit process has at least on
- 2026-12-25 18:46. Checker: variance factor tolerance 4 percent instead of 12, at two shifts and with more samples. New checks of the distance to the
- 2026-12-25 18:46. Window dependence of T measured (`src/window.py`): 1.06, 0.25, 0.12 percent at n = 20, 40, 80. Public issue search again: no submi
CLAIM 1: PASS (17/17 checks)
CLAIM 2: PASS (6/6 checks)
CLAIM 3: PASS (3/3 checks)
CLAIM 4: PASS (5/5 checks)
CLAIM 5: PASS (4/4 checks)
````

## ASSISTANT  2026-12-25T18:47:00

All eight points in the review are fixed, and the checker passes all five claims in 33 s. The answer is still no: in the limit of large blocks, no rescaled P0 works at any finite nonzero coupling.

Two fixes went further than the reviewer asked:

- **Table values of T (point 2):** fewer digits would not have been enough. The data reject the straight-line extrapolation in block size, and it gave T too low. I ran more block sizes and refitted with a quadratic term. T rose by 6% at Jmax = 3, Omega = 0.3 (280 became 298), and by at most 2% elsewhere. The table now shows errors for the fitted quantities.
- **A gap the reviewer did not list:** the proof assumed, without showing it, that the limiting spectrum contains at least one level. `proof.md` now proves this as statement (C) in Section 2.

The other points:

- **Headline (1):** the title, README and result text now say "large blocks" or "in the limit of large blocks".
- **Checker labels (3):** claim 3 now prints the n = 40 value and the extrapolated value separately.
- **Checker tolerances (4):** the variance check is tightened from 12% to 4%, and the distance to the pure limit law is now tested separately. The README explains what each check compares.
- **Strong-coupling bound (5):** Corollary 10(b) now has a full proof, with the dependence on Omega written out.
- **Tail statement (6):** the order of limits is stated next to claim 4. Exchanging the two limits is still not proved, and this is listed as open.
- **Citations (7):** each textbook fact now has a source I opened or a short proof. The uniform use of the universality theorem is now derived.
- **Compressed steps (8):** Lemma 6, Proposition 7 and Lemma 11 are written out step by step.

The new proof text has had only my own check, not a second independent reading. The public issue search still shows no submission on this problem.

Done.
