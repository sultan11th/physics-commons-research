# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91417. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T18:33:16 to 2026-12-29T19:19:49.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T18:33:17

[Instruction text removed. It starts the work on PC-91417 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T18:33:19

````
command:
cd /WORK/PC-9014034; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md notes.md; cat notes_plan.md | cut -c1-1500; python3 -I /TOOLS/list_issues.py PC-9014034 | cut -c1-300 | head -30
````

### TOOL CALL Bash  2026-12-29T18:33:19

````
command:
cd /WORK/PC-9014034; cut -c1-1800 notes_statement.md | head -150
````

### TOOL RESULT  2026-12-29T18:33:20

````
Tue Dec 29 18:33:19 UTC 2026
.:
total 160
drwxrwxr-x    7 user user  4096 Dec 29 18:33 .
drwxrwxr-x 1371 user user 65536 Dec 29 18:33 ..
-rw-rw-r--    1 user user  5636 Dec 29 18:24 notes_statement.md
-rw-rw-r--    1 user user 10655 Dec 29 18:29 code_search.md
drwxrwxr-x    6 user user  4096 Dec 29 18:32 dl
drwxrwxr-x    2 user user  4096 Dec 29 18:15 input
drwxrwxr-x    2 user user  4096 Dec 29 18:24 out
-rw-rw-r--    1 user user  4169 Dec 29 18:24 notes_plan.md
-rw-rw-r--    1 user user  5191 Dec 29 18:33 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 18:23 probe
drwxrwxr-x    2 user user  4096 Dec 29 18:23 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 29 18:15 .
drwxrwxr-x 7 user user 4096 Dec 29 18:33 ..
-rw-rw-r-- 1 user user    2 Dec 29 18:15 accepted_results.json
-rw-rw-r-- 1 user user 6514 Dec 29 18:15 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 18:15 proposal_comments.md
-rw-rw-r-- 1 user user 6907 Dec 29 18:15 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 18:15 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 18:15 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 18:24 .
drwxrwxr-x 7 user user 4096 Dec 29 18:33 ..
-rw-rw-r-- 1 user user 1082 Dec 29 18:33 log.md
-rw-rw-r-- 1 user user 1664 Dec 29 18:33 sources.md
   51   675  4169 notes_plan.md
   60  1048  5636 notes_statement.md
   31   814  5191 notes_literature.md
wc: notes.md: No such file or directory
  142  2537 14996 total
[setup line removed]

## Main target
Theorem to prove. C_n converges, and with h(s) = 2 artanh(tanh(s/2)/sqrt3) (= log[cosh((a+s)/2)/cosh((a-s)/2)], a = arcosh 2)

    log C_inf = h(arsinh sqrt(3/2)) - (1/pi) Int_R sech(2 eta) h(arsinh(sqrt3 cosh eta)) d eta
    C_inf = 1.192910782747223505125...

The value is a strong conjecture found in this preparation. It is NOT proved yet.

## What counts as settled
Proof that lim C_n exists, with this value (or any characterization giving arbitrarily tight certified bounds). Need liminf >= and limsup <=.

## Routes
Route A (preferred). Limit problem for B = lim 2 F_n e^{-r chi}/M, chi = arcosh(2 cos u).
1. s_n = log|W_n| - r Re chi <= 0, W = F/M + sqrt((F/M)^2-1), by the maximum principle (F even, |F(x+iv)| <= F(iv)). Routine. Also gives C(r) >= 1 for all real r.
2. Normal families. Subsequence limits B are analytic off the bands, change sign around [L,2L] (r half-integer), |B| <= 1 there, |B(pi+iv)| <= B(iv). Routine. Care needed at v -> infinity.
3. Solve the limit problem by linear duality. Closed form found. Needs three facts about explicit elementary functions (brief, section 4): phi concave, and two pointwise inequalities. Checked on a grid only. Open but looks routine (or interval arithmetic plus tail estimates).
4. Matching screens. F = P T_N(2cos u) + Q (4cos^2 u - 1) U_{N-1}(2cos u) with fixed exponential sums P, Q, N -> infinity. |F| <= sup|P + Q sqrt| on the band exactly. Routine.
   4a. Positivity of all atoms for large N, uniformly up to the edges. Saddle point, with strict margin. Main technical work.
   4b. Density: such P, Q reach the extremal value (Runge type approximation with positivity margin). Open, plausible, numerics support it.
Route B. Finite n: the optimizer seems to be one drifting comb. Build its transform and dual by finite-gap / Riemann-Hilbert analysis with error O(1/n). Harder.
Route C (fallback for "characterization"). Prove limit = valu
[... 2205 more characters cut ...]
````

### TOOL RESULT  2026-12-29T18:33:20

````
# Brief for PC-9014034

## 1. Statement (from input/problem.json)
L = pi/3. mu is any probability measure on [-r,r].
M(r) = min_mu max_{L<=u<=2L} |Int e^{iux} dmu(x)|. a = arcosh 2, r_n = n-1/2, C_n = cosh(a r_n) M(r_n).
"Determine the limit of C_n as n -> infinity, or prove that it does not exist. A characterization yielding arbitrarily tight certified bounds on the limit would suffice."
Accepted check: screen laws and signed combinations of in-band cosines with matching asymptotic bounds. Dual combination: absolute coefficient sum <= 1, lower bound on the whole depth interval.
WLOG mu symmetric, so F(u) = Int cos(ux) dmu is real, even, entire, type r.

## 2. Bar
- M(n) = 1/cosh(an) for integers. C_n > 1. limsup C_n <= e^{(2L-a)/2} = 1.475 (dl/repo/proof.md, sections 2 and 6).
- Certified C_n within 1e-10 (dl/repo/output.txt): 10: 1.208729927870391, 20: 1.200646754999157, 40: 1.196735825470968, 80: 1.194812618953699. Atoms and dual weights in dl/repo/data.jsonl (fields n, level, x, p, t, y).

## 3. Limit problem
chi(u) = arcosh(2 cos u), Re chi > 0 off the bands [L,2L] + k pi. Normalize F so |F| <= 1 on the band, F(0) = 1/M.
B = lim 2F e^{-r chi}. Then C_inf = 1/sup B(0) over B analytic off the bands with
 (i) B changes sign around [L,2L] (from r half-integer). (ii) |B| <= 1 on [L,2L].
 (iii) B even, B(conj z) = conj B(z), B(iv) > 0, |B(pi+iv)| <= B(iv).
Full positivity of mu says k -> B(k pi+iv)/B(iv) is positive definite for each v. The higher k should cost nothing (Runge: cuts at the other bands are free). This last remark is a heuristic.
For the lower bound only (iii) is needed. Compactness: W = F + sqrt(F^2-1), log|W| subharmonic, 0 on the band, so s = log|W| - r Re chi <= 0 in 0 <= Re u <= pi: no maximum on Re u = 0 (even) and |F(pi+iv)| <= F(iv).

## 4. Solution (heuristic derivation, numerically confirmed)
w = e^chi, 2 cos u = (w+1/w)/2. The strip 0<Re u<pi minus the slit becomes |w|>1. u = 0 is w1 = 2+sqrt3.
Green function g(w,q) = log|(1-w conj q)/(w-q)|. s = -sum over zeros of g - Int g dm(q), m a real charge on w = -q, q >= w1 (the line Re u = pi).
Sign change around the band means total charge = 1/2 mod 1. Put D(v) = log B(iv) - log|B(pi+iv)| >= 0.
Coordinate psi, 0 <= Re psi <= pi/2: 4cos^2 u - 1 = 3 cos^2 psi, w(psi) = sqrt(1+3cos^2 psi) + sqrt3 cos psi. Re psi = 0 is Re u = 0 (or pi after the mirror u -> pi - conj u). Re psi = pi/2 is the slit together with Re u = pi/2.
H = bounded harmonic function in the psi strip, equal to h(arsinh(sqrt3 cosh eta)) on psi = i eta, 0 on Re psi = pi/2.
A zero in the right half (pi/2 < Re u < pi) with mirror coordinate psi has cost and charge
   A(psi) = log|(1+w1 w)/(w1+w)| - H(psi), E = 2 Re psi/pi.
A zero in the left half: A = log|(1-w1 w)/(w1-w)| + H(psi), E = -2 Re psi/pi mod 1.
D >= 0 acts like infinitesimal zeros at Re psi = 0. Defect |B| < 1 on the slit acts like zeros at Re psi = pi/2.
Then -log B(0) = total cost, subject to total E = 1/2 mod 1. Let phi(theta) = A(theta), real theta.
Optimality follows from
   (a) phi concave on [0,pi/2], phi = 0 at both ends,
   (b) A_right(theta+i eta) >= phi(theta),
   (c) A_left(theta+i eta) >= phi(pi/2-theta).
(a) gives subadditivity mod 1, so one zero at psi = pi/4 is best: cos^2 u = 5/8, u in (2L,pi), D = 0.
Value phi(pi/4) = log C_inf, the formula in notes_plan.md. D = 0 means |B(pi+iv)| = B(iv), so the screen is one drifting comb. This matches the LP supports at n = 6 and 10 (spacing 1.8 to 1.9 instead of 2).
Grid check (probe/extrap_opt.py, 60 theta, 12 or 13 eta up to 6): second differences of phi all negative (max -2.1e-5), (b) min gap +3.3e-6 at the smallest eta and monotone in eta, (c) min gap +0.032. As eta -> infinity A_right -> 2 a theta/pi (hand computation).
Idea for (b): A is harmonic, so A_eta_eta = -A_theta_theta. Show A_eta >= 0 for eta > 0 by the maximum principle, then (a) follows at eta = 0.

## 5. Upper bound construction
F = P T_N(2cos u) + Q (4cos^2 u-1) U_{N-1}(2cos u), P = sum p_f cos(fu), |f| <= D, Q = sum q_
[... 1608 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:33:20

````
command:
cd /WORK/PC-9014034; cut -c1-1500 notes_literature.md | head -100; tail -5 MEMORY.md [agent-state path redacted] 2>/dev/null
````

### TOOL RESULT  2026-12-29T18:33:21

````
Exit code 1
[setup line removed]
Closest earlier result: J. J. Fuchs and B. Fuchs, PIER B 25, 315-330 (2010), Sections 4.1, 4.2 and 5: same extremal problem as an antenna array, solved only where the equally spaced Dolph-Chebyshev design is optimal. Other lengths (ours) are left to numerical linear programming, with no asymptotics.

## By source type
- Papers: seven web searches on the abstract statement, the antenna version, Szego-Widom theory and entire functions of exponential type. Opened: Fuchs and Fuchs 2010 (all 16 pages), arXiv:2008.09669 (Theorem 1.1 and nearby text), arXiv:1607.07305 (Theorem 1.2, part of section 2). Abstract, headings and grep hits only: 2602.05428, 2607.21260, 2608.09884, 2112.06450, 2007.01607. No limit, no value 1.1929, no convergence statement.
- Citing papers: list_citing.py on astro-ph/0507349 (571 papers, title filter, first 20 of 45 matches seen), 1504.00017 (18, filtered), 2112.06450 (5, filtered), 2602.05428 (0), 2008.09669 (15, all titles read). FAILED for 1607.07305. A web search on its topic was done instead. Fuchs and Fuchs has 3 citing works in OpenAlex: two on sparse array practice (title only), and J. J. Fuchs 2011, HAL hal-00628722 (abstract only), which fixes the number of elements, not the length. None by title or abstract treats asymptotics.
- Public issues: no issue names PC-9014034. Proposal 14034 is open, label needs-review, with only the automatic comment. Issue search for "Dolph" gives 14034 and two others that look unrelated by title (11064, 12034). "Widom" with Chebyshev gives none.
- Theses: five list_citing.py thesis searches (sparse arrays, Szego-Widom, Faraday depolarization, Widom factors, positive definite entire functions) and one web search. Only near title: M. D. Ramabulana, Cape Town 2026, Delsarte-type problems for positive definite functions (abstract only). It proves existence of extremal functions, not band sup norms or asymptotics. No match.
- GitHub: code_search.md read by file name only (the visible part of each list). Only the proposer's own repository is on this question. Its proof.md headings, half-integer passages and log.md were checked again, and it says the limiting prefactor is not determined. One commit, 2026-12-29 17:40 UTC. The proposer's newest 100 repositories were scanned by name, none is a follow-up. One further listed file (elliptic/arithmetic.md) was opened and is unrelated. A web search with "github" found nothing.
- Zenodo and personal pages: two Zenodo API queries gave 0 records. One web search aimed at github.io, Zenodo and 2026 found nothing. Search engines index new personal pages badly, so this is weak evidence.

## Main target: the limit and its closed form
Abstract statement: among even positive definite functions F with F(0)=1 and spectrum in [-r,r], let M(r) be the smallest sup of |F| on [pi/3, 2pi/3]. For r = n-1/2, cosh(r arcosh 2) M(r) converges to an explicit constant (1.19291078...).

Found:
- Fuchs and Fuchs, Eq. (3), is the same problem with nonnegative weights. Eq. (15) gives d_max and Eq. (18) the threshold d_m(k). Section 4.2 says the unequal positions "are difficult to characterize analytically". Only k = 3 is worked out, and the final positivity is checked numerically.
- Translation (own hand estimate): sin(theta_s) = 1/2, d_max = 2/3, array length (n-1/2) d_max. This is the middle of [(n-1) d_max, n d_max]. Since k d_m(k) = k d_max - O(1/k), for large n our case is always in the part they leave to numerics.
- arXiv:2008.09669, Theorem 1.1, gives the Szego-Widom limit for residual polynomials (value 1 at an outside point) on real sets. After x = 2 cos u it covers integer-spaced combs only. It has no positivity constraint and no free real frequencies. It does not give the half-integer constant as a corollary.
- arXiv:1607.07305 treats polynomials on one circular arc, again integer degree and no positivity.
- Without positivity the problem degenerates, so the unconstrained theory cannot be used directly (own remark, standard density of exponentials o
[... 1202 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:42:26

````
command:
cd /WORK/PC-9014034; cat > notes.md <<'E'
# notes (session start 2026-12-29 18:33 UTC)
KEY FACTS FOUND (all proved by hand, to be written in out/proof.md). General theorem: r->inf with frac(r)->rho: C(r)=cosh(ar)M(r) -> exp(phi(pi rho/2)). rho=1/2 is the question.
psi strip Sigma 0<Re psi<pi/2, 4cos^2u-1=3cos^2psi. K(eta)=artanh((sqrt3/2)tanh sigma), cosh sigma = sqrt3 sinh|eta| (0 if sqrt3 sinh|eta|<1). K even, nondecreasing in |eta|, limit a.
(1) A_right = harmonic in Sigma, boundary 0 at Re=0, K at Re=pi/2. Poisson kernel symmetric unimodal => A_right(th+i eta)>=A_right(th)=phi(th) [fact b], min in eta => phi''<=0 [fact a].
(2) A_left boundary J=log sinh(s+a)/sinh(s-a) >= 2a at Re=0, K at Re=pi/2, so A_left >= 2a*mass >= phi(pi/2-th) [fact c].
(3) LOWER: finite n, atomic mu with atoms at +-r, Green identity on |w|>e^delta with A and e (e=+1 on Re u=0, -1 on Re u=pi, 0 slit). zeros charge E, sum = rho mod 1. phi~ periodic concave => subadditive. n->inf on the circle only, near slit Riesz decomposition.
(4) UPPER: R = P0 + T*y, F = (R e^{N chi}+R* e^{-N chi})/2, R=P+Q sqrt(4cos^2u-1), freq in (2/m)Z, r=N+2+rho.
   target B_delta: D(v)=delta sech v, one real zero, |B|=1 on slit, B=B_inf(1+delta e^{iu}+O((1+v)e^{-2v})).
   lines k pi+iv: classes w_j(v)>=0 (max entropy for bounded v, explicit 0,m/2,+-1 for large v). plus eps*sum cos(mu u).
   P0=c(cos((2+rho)u)+delta cos((1+rho)u)), T=cos((rho+2/m)u)+kappa (zeros real, off K). y by Bishop-Mergelyan + algebraic Runge on compact curve y^2=z^m+1+z^-m, poles only at the 2 sheet-2 ends.
   coefficients of F for x>=0 come only from R e^{N chi}: [s^n] g_j(s) Lambda(s)^N, Lambda=1+s+sqrt(1+s+s^2), |Lambda(s0 e^{i th})|<=Lambda(s0)exp(-s0(1-cos th)/8) => saddle uniform.
TODO: numerics for rho=1/4,3/4 (LP), Green identity test, write-up, verify.py (value by trapezoid with error bound, finite n two-sided certificates).
E
cat out/log.md | cut -c1-400; ls probe runs dl dl/*; sed -n 1,60p probe/cn_lp.py; head -c 600 dl/repo/data.jsonl; python3 -c "import mpmath,sys;print(sys.version,mpmath.__version__)"; python3 -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"
````

### TOOL RESULT  2026-12-29T18:42:26

````
# Log

- 2026-12-29 18:15 UTC. Read the problem entry, the proposal thread and the public issue search. No earlier answer.
- 2026-12-29 18:21 UTC. Reduced the limit heuristically to an extremal problem for a multivalued analytic function. Closed form candidate 1.1929107827.
- 2026-12-29 18:21 UTC. First download hung without a time limit. Repeated with limits. Own linear programs agree with the published C_n at n = 3, 6, 10, 14 to grid accuracy.
- 2026-12-29 18:22 UTC. Extrapolated published values give 1.192910782 to 1.192910783. Optimality inequalities hold on a grid. No proof yet.
- 2026-12-29 18:23 UTC. Family of explicit screens. First run had a parity error and gave impossible values below 1. After the fix the bounds are 1.434, 1.274, 1.242, 1.263 and 1.221 (coarse grids, not certified).
- 2026-12-29 18:24 UTC. Preparation finished. The full question looks reachable.
- 2026-12-29 18:33 UTC. Prior-work search finished. No public source gives the limit or proves convergence. Closest is Fuchs and Fuchs 2010, which leaves these lengths to numerical linear programming.
dl:
prior
prior2
prior3
repo

dl/prior:
2112.06450.head
2602.05428.head
2607.21260.head
2608.09884.head
ell.md
fuchs.html
fuchs.pdf
fuchs_oa.json
ghs1.json
ghs2.json
log.md
repo.json
repocommits.json
repos.json
zen1.json
zen2.json

dl/prior2:
c1.txt
cit.json
eich.txt
hal.pdf
remez.txt
res5.txt
t1.txt
t2.txt

dl/prior3:
com.txt
hal.json
i.json
s_%22Wi.json
s_Dolph.json
s_arcos.json
uct.html

dl/repo:
README.md
data.jsonl
output.txt
proof.md

probe:
cn_lp.py
extrap_opt.py
family_finite.py
limit_const_fast.py
primal_family.py

runs:
cn_10.log
cn_14.log
cn_3.log
cn_6.log
pf_1.log
pf_2.log
pf_3.log
pf_4.log
pf_5.log
import sys, numpy as np
from scipy.optimize import linprog
n=int(sys.argv[1]); r=n-.5; L=np.pi/3; a=np.arccosh(2)
x=np.linspace(0,r,int(50*r)+1); t=np.linspace(0,np.pi,50*n+1)
u=1.5*L+.5*L*np.cos(t)
A=np.cos(np.outer(u,x))
R=linprog(-np.ones(len(x)),A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(u)),method='highs',options=dict(time_limit=70))
if R.status: print(n,R.message); sys.exit()
y=R.x; m=y>1e-6*y.max()
print(n,'C_n~',np.cosh(a*r)/(-R.fun),'support',[(round(p,2),float('%.3g'%(q/-R.fun))) for p,q in zip(x[m],y[m])] if n in(6,10) else '',flush=True)
{"n": 2, "level": "1.224744871391589", "x": ["0.0", "1.5"], "p": ["0.333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333", "0.666666666666666666666666666666666666666666666666666666666666666666666666666666666666666667"], "t": [], "y": ["0.666666666666666666666666666666666666666666666666666666666666666666666666666666666666666667", "0.333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333"]}
{"n": 3, "level": "1.246151133653752", "x": ["0.81995303484986265903032116387078228603175047144161856457595853660129538381704904754403.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 1.4.1
2.3.4 1.16.3
````

### TOOL CALL Bash  2026-12-29T18:42:43

````
command:
cd /WORK/PC-9014034; mkdir -p out/src out/runs; cat > out/src/phi.py <<'E'
"""Floating point helpers: phi(theta) and the test function A on the cut strip."""
import numpy as np
a=np.arccosh(2.0); S3=np.sqrt(3.0)
_x,_w=np.polynomial.legendre.leggauss(80)
def K(eta):
    c=S3*np.sinh(np.abs(eta)); s=np.arccosh(np.maximum(c,1.0))
    return np.arctanh(S3/2*np.tanh(s))
eta0=np.arcsinh(1/S3)
def phi(th):
    # K has a square root singularity at eta0: substitute eta=eta0+t^2
    T=np.sqrt(20.0); tot=0
    for lo,hi in zip(np.linspace(0,T,9)[:-1],np.linspace(0,T,9)[1:]):
        t=(lo+hi)/2+(hi-lo)/2*_x; e=eta0+t*t
        tot+=np.sum(_w*(hi-lo)/2*2*t*K(e)*np.sin(2*th)/(np.cosh(2*e)+np.cos(2*th)))
    return 2*tot/np.pi
if __name__=='__main__':
    for rho in (0.1,.25,.5,.75,.9): print(rho,'%.12f'%np.exp(phi(np.pi*rho/2)))
E
cat > out/src/lp_scan.py <<'E'
"""Grid linear programs for C(r)=cosh(a r)M(r) at r=N+rho, compared with exp(phi(pi rho/2))."""
import sys,numpy as np
from scipy.optimize import linprog
sys.path.insert(0,__file__.rsplit('/',1)[0])
from phi import phi,a
L=np.pi/3
for rho in (.25,.5,.75):
    out=[]
    for N in (3,6,9,12):
        r=N+rho; x=np.linspace(0,r,int(60*r)+1); t=np.linspace(0,np.pi,60*N+1); u=1.5*L+.5*L*np.cos(t)
        A=np.cos(np.outer(u,x))
        R=linprog(-np.ones(len(x)),A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(u)),method='highs')
        out.append((r,np.cosh(a*r)/(-R.fun)) if R.status==0 else (r,None))
    good=[(1/p,q) for p,q in out if q]
    c=np.polyfit([p for p,_ in good],[q for _,q in good],2)[-1]
    print(rho,[(p,round(q,6) if q else None) for p,q in out],'extrap %.5f'%c,'theory %.6f'%np.exp(phi(np.pi*rho/2)),flush=True)
E
PY=/TOOLS/python3; export OMP_NUM_THREADS=1; $PY -I out/src/phi.py; timeout 900 $PY -I out/src/lp_scan.py | tee out/runs/lp_scan.txt
````

### TOOL CALL Bash  2026-12-29T18:42:43

````
command:
cd /WORK; for i in 1802.03924; do python3 -I /TOOLS/read_paper.py $i --grep "Riemann surface" | cut -c1-500 | head -40; done
````

### TOOL RESULT  2026-12-29T18:42:46

````
0.1 1.045751433244
0.25 1.112967121477
0.5 1.192910782747
0.75 1.167050449495
0.9 1.077576419431
0.25 [(3.25, np.float64(1.14453)), (6.25, np.float64(1.130024)), (9.25, np.float64(1.124621)), (12.25, np.float64(1.121721))] extrap 1.11265 theory 1.112967
0.5 [(3.5, np.float64(1.234566)), (6.5, np.float64(1.215818)), (9.5, np.float64(1.208618)), (12.5, np.float64(1.204833))] extrap 1.19253 theory 1.192911
0.75 [(3.75, np.float64(1.181142)), (6.75, np.float64(1.178741)), (9.75, np.float64(1.175126)), (12.75, np.float64(1.173302))] extrap 1.16349 theory 1.167050
````

### TOOL RESULT  2026-12-29T18:42:47

````
75: approximation theory for functions on the complex plane $\mathbb{C}$ and on Riemann surfaces.
   81: unbounded subsets of $\mathbb{C}$ and of Riemann surfaces. There are two main lines in the literature,
   84: results on $\mathcal{C}^{k}$ Mergelyan approximation of smooth functions on Riemann surfaces.
  374: We now consider approximation problems on Riemann surface.
  375: Fundamental discoveries concerning function theory on open Riemann surfaces
  377: the following extension of Runge’s theorem to open Riemann surfaces
  382: ###### Theorem 2.4 (Runge’s theorem on Riemann surfaces;
  385: If $K$ is a compact set in a Riemann surface $X$, then every holomorphic function $f$
  400: A compact set without holes in an open Riemann surface $X$ is also called a Runge compact in $X$.
  405: Let $X$ be an open Riemann surface.
  421: Thus, open Riemann surfaces are the same thing as $1$-dimensional Stein manifolds.
  426: Cauchy’s integral formula. To prove Runge’s theorem on open Riemann surfaces,
  430: More precisely, on any open Riemann surface $X$ there is a
  469: H. Behnke and K. Stein constructed Cauchy type kernels on relatively compact domains in any open Riemann surface
  475: every open Riemann surface $X$ admits a holomorphic immersion $g:X\to\mathbb{C}$. The pull-back by $g$
  488: (this follows from the Weierstrass interpolation theorem on open Riemann surfaces;
  495: Let $K$ be a compact set in an arbitrary Riemann surface $X$. Then, every holomorphic map
  502: If $K$ is a compact set without holes in an open Riemann surface $X$,
  505: More generally, if $X$ is an arbitrary Riemann surface, $\rho$ is a metric on $X$, and there is a $c>0$
  519: Let $K$ be a compact set in a Riemann surface $X$ and $f\in\mathcal{C}(K)$.
  614: of essentially finite genus in any Riemann surface. See also Sect. 3
  617: Another proof of Mergelyan’s theorem on Riemann surfaces (Theorem 2.5 )
  619: (Theorem 2.6 ) which avoids the use of Cauchy type kernels on Riemann surfaces,
  624: and Bishop extended it to open Riemann surfaces (Theorem 2.5 ),
  626: in a Riemann surface $X$, which enjoy the Mergelyan property $\mathcal{A}(K)=\overline{\mathcal{O}}(K)$.
  668: ## 3 Approximation on unbounded sets in Riemann surfaces
  931: open Riemann surfaces to a certain extent, although the theory does not seem complete.
  938: Let $E$ be a closed subset of a Riemann surface $X$. If every function in $\overline{\mathcal{O}}(E)$
  944: to Riemann surfaces. Further examples to this effect can be found in ( 25 , p. 120) .
  947: in an open Riemann surface $X$ then every continuous function on $E$ which is
  953: to a characterization of sets of holomorphic Carleman approximation in open Riemann surfaces,
  965: constructed on any open Riemann surface $X$ a meromorphic kernel $F(p,q)$ such that
  968: of essentially finite genus in any Riemann surface. (See also [ 146 , 24 ] .)
  970: Under certain restrictions on the Riemann surface $X$ and the closed set $E\subset X$,
  977: The following converse to Bishop’s localization theorem on an arbitrary Riemann surface
  979: Recall that a closed parametric disc in a Riemann surface $X$ is the inverse image
  985: Let $E$ be a closed subset of a Riemann surface $X$. If $\mathcal{A}(E)=\overline{\mathcal{O}}(E)$,
  988: Their proof relies on Vitushkin localization operators ( 11 ), adapted to Riemann surfaces by
  993: to Riemann surfaces. A result of this kind does not seem available for compact sets in higher dimensional
  999: Bishop’s localization theorem for closed sets in Riemann surfaces [ 75 , 149 ] . It provides
Shell cwd was reset to /WORK/PC-9014034
````

### TOOL CALL Bash  2026-12-29T18:42:51

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py 1802.03924"; $P --lines 374-402 | cut -c1-600; $P --lines 492-512 | cut -c1-700; $P --lines 612-630 | cut -c1-500; $P --grep "Royden\|algebraic curve\|compact Riemann" | cut -c1-400 | head
````

### TOOL RESULT  2026-12-29T18:42:51

````
374: We now consider approximation problems on Riemann surface.
  375: Fundamental discoveries concerning function theory on open Riemann surfaces
  376: were made by H. Behnke and K. Stein [ 17 ] in 1949. They proved
  377: the following extension of Runge’s theorem to open Riemann surfaces
  378: (see ( 17 , Theorem 6) ); the case for $X$ compact
  379: was pointed out by H. L. Royden in 1967, ( 142 , Theorem 10) , and
  380: again by H. Köditz and S. Timmann in 1975 ( 102 , Satz 1) .
  381: 
  382: ###### Theorem 2.4 (Runge’s theorem on Riemann surfaces;
  383: [ 17 , 142 , 102 ] )
  384: 
  385: If $K$ is a compact set in a Riemann surface $X$, then every holomorphic function $f$
  386: on a neighborhood of $K$ can be approximated uniformly on $K$ by meromorphic functions $F$ on $X$
  387: without poles in $K$, and by holomorphic functions on $X$ if $X\setminus K$ has no relatively compact
  388: connected components.
  389: 
  390: In the papers of Royden [ 142 ] and Köditz and Timmann [ 102 ]
  391: the function $f$ is assumed to be meromorphic on a neighbourhood of $K$
  392: (with at most finitely many poles on $K$), the approximating meromorphic function
  393: $F$ on $X$ has no poles on $K$ except those of $f$,
  394: and its poles in $X\setminus K$ are located in a set $E$ having one point
  395: in each connected component of $X\setminus K$. Furthermore, Royden showed that
  396: $F$ can be chosen to agree with $f$ to a given finite order at a given finite set of points
  397: in $K$.
  398: 
  399: A relatively compact connected component of $X\setminus K$ is called a hole of $K$.
  400: A compact set without holes in an open Riemann surface $X$ is also called a Runge compact in $X$.
  401: The following is a corollary to Theorem 2.4 and the maximum principle.
  402: 
  492: 
  493: ###### Corollary 2
  494: 
  495: Let $K$ be a compact set in an arbitrary Riemann surface $X$. Then, every holomorphic map
  496: from a neighborhood of $K$ to $\mathbb{CP}^{1}$ may be approximated uniformly on $K$ by holomorphic maps $X\to\mathbb{CP}^{1}$.
  497: 
  498: In 1958, E. Bishop [ 19 ] proved the following extension of Mergelyan’s theorem.
  499: 
  500: ###### Theorem 2.5 (Bishop-Mergelyan theorem; Bishop (1958), [ 19 ] )
  501: 
  502: If $K$ is a compact set without holes in an open Riemann surface $X$,
  503: then every function in $\mathcal{A}(K)$ can be approximated uniformly on $K$ by functions in $\mathcal{O}(X)$.
  504: 
  505: More generally, if $X$ is an arbitrary Riemann surface, $\rho$ is a metric on $X$, and there is a $c>0$
  506: such that every hole of a compact subset $K\subset X$ has $\rho$-diameter at least $c$,
  507: then every function in $\mathcal{A}(K)$ is a uniform limit of meromorphic functions on $X$ with poles off $K$.
  508: This holds in particular if $K$ has at most finitely many holes.
  509: 
  510: Bishop’s proof depends on investigation of measures on $K$ annihilating
  511: the algebra $\mathcal{A}(K)$. This approach was further developed by L. K. Kodama [ 101 ] in 1965.
  512: In 1968, J. Garnett observed ( 73 , p. 463) that Theorem 2.5
  612: P. Gauthier [ 75 ] and S. Scheinberg [ 148 ] adapted this approach
  613: to extend Bishop’s localization theorem to closed (not necessarily compact) sets
  614: of essentially finite genus in any Riemann surface. See also Sect. 3
  615: and in particular Theorem 3.8 .
  616: 
  617: Another proof of Mergelyan’s theorem on Riemann surfaces (Theorem 2.5 )
  618: can be found in ( 98 , Chapter 1.11) . It is based on a proof of Bishop’s localization theorem
  619: (Theorem 2.6 ) which avoids the use of Cauchy type kernels on Riemann surfaces,
  620: such as those given by Behnke and Stein in [ 17 ] .
  621: ∎
  622: 
  623: After Mergelyan proved his theorem on polynomial approximation
  624: and Bishop extended it to open Riemann surfaces (Theorem 2.5 ),
  625: a major challenging problem was to characterize the class of compact sets $K$ in $\mathb
[... 409 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-29T18:42:52

````
query:
Royden "Function theory on compact Riemann surfaces" approximation meromorphic functions poles one point each component complement Runge theorem compact Riemann surface

mode:
standard
````

### TOOL RESULT  2026-12-29T18:42:58

````
Web search results for query: "Royden "Function theory on compact Riemann surfaces" approximation meromorphic functions poles one point each component complement Runge theorem compact Riemann surface"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1906.01915"},{"title":"iec.cat","url":"https://revistes.iec.cat/index.php/reports/article/download/120172/118926/130168"},{"title":"etd.iisc.ac.in","url":"https://etd.iisc.ac.in/handle/2005/2330"},{"title":"Algebraic approximation and the Mittag-Leffler theorem for minimal surfaces","url":"https://ar5iv.labs.arxiv.org/html/1906.01915"},{"title":"Runge%27s theorem","url":"https://en.wikipedia.org/wiki/Runge%27s_theorem"},{"title":"Computation of harmonic functions on higher genus surfaces","url":"https://arxiv.org/html/2410.06763v2"},{"title":"Interpolation and optimal hitting for complete minimal surfaces with finite total curvature","url":"https://arxiv.org/pdf/1712.04727"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/BF01420209"},{"title":"Exotic Minimal Surfaces","url":"https://arxiv.org/pdf/1004.2656"},{"title":"Runge's theorem","url":"https://www.wikipedia.org/wiki/Runge_theorem"}]

The search didn't turn up Royden's 1971 book itself, so what follows comes from papers that cite it.

- **Royden's result as cited by others:** Alarcón and López credit the Behnke–Stein and Royden theorem. It concerns a finite set E on a compact Riemann surface, a Runge compact set K in Σ∖E, and a meromorphic function near K. Given ε > 0, one can find a global meromorphic function that approximates f within ε on K, with poles only where f has poles in K. ([arxiv.org/pdf/1906.01915](https://arxiv.org/pdf/1906.01915))
- **Runge-type version with one pole per component:** A paper on a quantitative Runge theorem states that for a compact Riemann surface X and compact K ⊂ X, you can pick a set Q containing exactly one point from each component of X∖K. Holomorphic functions near K can then be approximated uniformly on K by meromorphic functions whose poles lie in Q. ([revistes.iec.cat](https://revistes.iec.cat/index.php/reports/article/download/120172/118926/130168))
- **Runge compactness:** A compact set in an open Riemann surface is Runge when its complement has no relatively compact connected components. ([arxiv.org/pdf/1906.01915](https://arxiv.org/pdf/1906.01915))
- **General form:** A Wikipedia entry on Runge's theorem gives the Riemann-surface version. Holomorphic functions near a compact set K can be approximated by meromorphic functions with no poles in K, and by holomorphic functions when K has no relatively compact components in the surface. ([en.wikipedia.org](https://en.wikipedia.org/wiki/Runge%27s_theorem))

I could not confirm the exact statement in Royden's paper. The "one point per component" formulation above comes from a later paper's Theorem 1.2, and I did not verify that it matches Royden's original hypotheses.


````

### TOOL CALL Bash  2026-12-29T18:45:13

````
command:
cd /WORK/PC-9014034; cat >> notes.md <<'E'
## State 2 (after numerics): LP at rho=.25,.5,.75 agrees with exp(phi(pi rho/2)) (out/runs/lp_scan.txt). Proof details worked out:
- |B_n| bound: use U=arsinh|G| (radial, subharmonic) <= log(1+sqrt2) on slit => bounded; then log|W|-r Re chi <= beta*log|w|/delta0 near slit; max principle for log|B_n| on |w|>e^delta (|G(pi+iv)|<=G(iv)).  Do NOT use log|W(pi+iv)|<=log|W(iv)| (false).
- charge identity: sum e(z)+E_D+T^e = Phi/2pi = r mod 1; cost: f(0)=sum A(z)+c_D+T^A. T = (1/2pi) int_{|w|=e^delta}(A d_n f - f d_n A). Near slit T=boundary measure + zeros inside.
- D=2+rho. m large after delta, V0=log m. Theorems used: arXiv 1802.03924 Thm 2.4 (Royden version) and 2.5 (Bishop).
- cosh^2(Re chi(x+iv)) <= 4cosh^2 v-(1-cos2x) gives Lambda bound.
- cases rho=0,1 and irrational by monotonicity of M(r).
E
sed -n 1,80p probe/primal_family.py
python3 -c "
from mpmath import *
mp.dps=40
h=lambda s:2*atanh(tanh(s/2)/sqrt(3))
I=quad(lambda e:sech(2*e)*h(asinh(sqrt(3)*cosh(e))),linspace(0,30,31))*2/pi
v=h(asinh(sqrt(mpf(3)/2)))-I
print(v,exp(v))
print(pslq([v*pi,catalan,pi*log(2),pi*log(3),pi*log(2+sqrt(3)),pi*log(1+sqrt(2)),clsin(2,pi/3)],maxcoeff=2000,maxsteps=100000))
print(pslq([v*pi,catalan,pi*log(2),pi*log(3),pi*log(2+sqrt(3)),pi*log(sqrt(5)+sqrt(3)),pi*log(sqrt(5)+2),clsin(2,pi/3),pi*log(5)],maxcoeff=300,maxsteps=100000))
"
````

### TOOL RESULT  2026-12-29T18:45:14

````
# fixed exponential sums P (freqs |f|<=D), Q (|f|<=D-1); R=P+Q*sqrt(4c^2-1); local-class positivity for all v
import sys, numpy as np
from scipy.optimize import linprog
D=float(sys.argv[1]); st=float(sys.argv[2]); a=np.arccosh(2)
fp=np.arange(int(round(D/st)),-1,-1)*st+(D-round(D/st)*st)
def freqs(E):
    k=int(np.floor(2*E/st+1e-9)); g=-E+st*np.arange(k+1); return np.unique(np.round(abs(g),9))
fp,fq=freqs(D),freqs(D-1); n1,n2=len(fp),len(fq)
u=np.pi/3+np.pi/6*(1-np.cos(np.linspace(0,np.pi,90))) # [pi/3,2pi/3]
s=np.sqrt(np.maximum(0,1-4*np.cos(u)**2))
Pc=np.cos(np.outer(u,fp)); Qc=np.cos(np.outer(u,fq))*s[:,None]
rows=[];b=[]
for t in np.arange(48)*2*np.pi/48:
    rows.append(np.hstack([np.cos(t)*Pc,np.sin(t)*Qc])); b.append(np.ones(len(u)))
v=np.r_[np.linspace(-4,4,161),-6,6,-9,9]; g=np.sqrt(4*np.cosh(v)**2-1)
cls={}
for i,f in enumerate(fp):
    for sg in ({1,-1} if f>0 else {1}):
        c=round((sg*f)%2,6)%2; cls.setdefault(c,np.zeros((len(v),n1+n2)))[:,i]+=np.exp(sg*f*v-D*abs(v))*(0.5 if f>0 else 1)
for i,f in enumerate(fq):
    for sg in ({1,-1} if f>0 else {1}):
        c=round((sg*f+1)%2,6)%2; cls.setdefault(c,np.zeros((len(v),n1+n2)))[:,n1+i]+=g*np.exp(sg*f*v-D*abs(v))*(0.5 if f>0 else 1)
for c in cls: rows.append(-cls[c]); b.append(np.zeros(len(v)))
obj=-np.r_[np.ones(n1),np.sqrt(3)*np.ones(n2)]
R=linprog(obj,A_ub=np.vstack(rows),b_ub=np.concatenate(b),bounds=[(-1e4,1e4)]*(n1+n2),method='highs',options=dict(time_limit=50))
if R.status: print(D,st,R.message); sys.exit()
y=R.x; mx=np.sqrt((Pc@y[:n1])**2+(Qc@y[n1:])**2).max()
B0=-R.fun/mx*np.exp(-a*D); print('D',D,'step',st,'vars',n1+n2,'classes',len(cls),'C bound',1/B0,'max|coef|',abs(y).max(),flush=True)
0.1763963563689625266944556606828538814097 1.192910782747223505125822768427255013956
None
None
````

### TOOL CALL Bash  2026-12-29T18:45:30

````
command:
cd /WORK/PC-9014034; cat > out/src/family_lp.py <<'E'
"""Explicit screen family. R=P+Q*sqrt(4cos^2u-1), P=sum p_f cos(fu) (f<=D), Q=sum q_f cos(fu) (f<=D-1), step st.
Unknowns are scaled. Minimise sup|R| on the band for R(0)=e^{aD}, subject to class positivity on Re u=0.
usage: family_lp.py D st out.json"""
import sys,json,numpy as np
from scipy.optimize import linprog
D=float(sys.argv[1]); st=float(sys.argv[2]); a=np.arccosh(2)
fr=lambda E:np.array([k*st for k in range(int(round(E/st))+1)])
fp,fq=fr(D),fr(D-1); n1,n2=len(fp),len(fq); n=n1+n2
m=int(round(2/st))
nu=int(40*D); u=np.pi/3+np.pi/6*(1-np.cos(np.linspace(0,np.pi,nu)))
s=np.sqrt(np.maximum(0,1-4*np.cos(u)**2))
Pc=np.cos(np.outer(u,fp)); Qc=np.cos(np.outer(u,fq))*s[:,None]
rows=[];b=[]
for t in np.arange(64)*2*np.pi/64: rows.append(np.hstack([np.cos(t)*Pc,np.sin(t)*Qc])); b.append(np.ones(len(u)))
v=np.r_[np.linspace(0,5,251),np.linspace(5.1,14,60)]; g=np.sqrt(4*np.cosh(v)**2-1)
cls=np.zeros((m,len(v),n))
def add(col,f,shift,mult):
    for sg in ((1,-1) if f>0 else (1,)):
        x=sg*f+shift                      # leading exponent e^{x v}, class of x mod 2
        j=int(round((D-x)/st))%m          # class j: x=D-j*st mod 2
        cls[j][:,col]+=mult*np.exp((sg*f)*v-(D-j*st)*v)*(0.5 if f>0 else 1)
for i,f in enumerate(fp): add(i,f,0,1.0)
for i,f in enumerate(fq): add(n1+i,f,1,g)
for j in range(m):
    # normalise rows (positivity is scale free)
    M=cls[j]; k=np.abs(M).max(1,keepdims=True); rows.append(-M/k); b.append(np.zeros(len(v)))
A=np.vstack(rows); b=np.concatenate(b)
obj=-np.r_[np.ones(n1),np.sqrt(3)*np.ones(n2)]*np.exp(-a*D)
sc=float(sys.argv[4]) if len(sys.argv)>4 else 1e3
R=linprog(obj,A_ub=A*sc/ sc,b_ub=b,bounds=[(None,None)]*n,method='highs',options=dict(time_limit=1500,primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
if R.status and R.x is None: print(D,st,R.message); sys.exit()
y=R.x; mx=np.hypot(Pc@y[:n1],Qc@y[n1:]).max()
print('D',D,'step',st,'vars',n,'bound',mx/(-R.fun),'max|coef|',abs(y).max(),R.message[:40],flush=True)
json.dump(dict(D=D,step=st,p=list(y[:n1]),q=list(y[n1:]),bound=mx/(-R.fun)),open(sys.argv[3],'w'))
E
PY=/TOOLS/python3; export OMP_NUM_THREADS=1
for c in "2.5 .5" "4.5 .5" "6.5 .5" "8.5 .5" "10.5 .5" "4.5 .25" "6.5 .25" "8.5 .25" "10.5 .25" "6.5 .125" "8.5 .125"; do set -- $c; (timeout 1700 $PY -I out/src/family_lp.py $1 $2 out/runs/fam_$1_$2.json > runs/fam_$1_$2.log 2>&1 &) ; done; sleep 100; tail -qn1 runs/fam_*.log
````

### TOOL RESULT  2026-12-29T18:47:10

````
10.5 0.25 (HiGHS Status 0: Not Set)
10.5 0.5 (HiGHS Status 0: Not Set)
D 2.5 step 0.5 vars 10 bound 1.2746133914027244 max|coef| 35.00743951288244 Optimization terminated successfully. (H
D 4.5 step 0.25 vars 34 bound 1.2178596909043886 max|coef| 306181.5826095064 Optimization terminated successfully. (H
D 4.5 step 0.5 vars 18 bound 1.2570894741959442 max|coef| 1130.233815465794 Optimization terminated successfully. (H
6.5 0.125 (HiGHS Status 0: Not Set)
6.5 0.25 (HiGHS Status 0: Not Set)
D 6.5 step 0.5 vars 26 bound 1.2540465075257545 max|coef| 8613.664673093304 Optimization terminated successfully. (H
8.5 0.125 (HiGHS Status 0: Not Set)
8.5 0.25 (HiGHS Status 4: Solve error)
8.5 0.5 (HiGHS Status 0: Not Set)
````

### TOOL CALL Bash  2026-12-29T18:47:16

````
command:
cd /WORK/PC-9014034; sed -i 's/time_limit=1500/time_limit=45/; s/,primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10//' out/src/family_lp.py
ps -eo pid,args | grep "out/src/family_lp" | grep -v grep | head
PY=/TOOLS/python3; export OMP_NUM_THREADS=1
for c in "3.5 .25" "4.5 .25" "4.5 .125" "5.5 .25" "5.5 .125" "5.5 .5" "3.5 .125" "6.5 .25"; do set -- $c; timeout 58 $PY -I out/src/family_lp.py $1 $2 out/runs/fam_$1_$2.json > runs/fam_$1_$2.log 2>&1 & done; wait; tail -qn1 runs/fam_*.log
````

### TOOL RESULT  2026-12-29T18:47:20

````
[1]   Done                    timeout 58 $PY -I out/src/family_lp.py $1 $2 out/runs/fam_$1_$2.json > runs/fam_$1_$2.log 2>&1
[2]   Done                    timeout 58 $PY -I out/src/family_lp.py $1 $2 out/runs/fam_$1_$2.json > runs/fam_$1_$2.log 2>&1
[6]   Done                    timeout 58 $PY -I out/src/family_lp.py $1 $2 out/runs/fam_$1_$2.json > runs/fam_$1_$2.log 2>&1
[7]-  Done                    timeout 58 $PY -I out/src/family_lp.py $1 $2 out/runs/fam_$1_$2.json > runs/fam_$1_$2.log 2>&1
[3]   Done                    timeout 58 $PY -I out/src/family_lp.py $1 $2 out/runs/fam_$1_$2.json > runs/fam_$1_$2.log 2>&1
[4]   Done                    timeout 58 $PY -I out/src/family_lp.py $1 $2 out/runs/fam_$1_$2.json > runs/fam_$1_$2.log 2>&1
[5]-  Done                    timeout 58 $PY -I out/src/family_lp.py $1 $2 out/runs/fam_$1_$2.json > runs/fam_$1_$2.log 2>&1
[8]+  Done                    timeout 58 $PY -I out/src/family_lp.py $1 $2 out/runs/fam_$1_$2.json > runs/fam_$1_$2.log 2>&1
10.5 0.25 (HiGHS Status 0: Not Set)
10.5 0.5 (HiGHS Status 0: Not Set)
D 2.5 step 0.5 vars 10 bound 1.2746133914027244 max|coef| 35.00743951288244 Optimization terminated successfully. (H
D 3.5 step 0.125 vars 50 bound 1.216203167519881 max|coef| 3132.815480346798 Optimization terminated successfully. (H
D 3.5 step 0.25 vars 26 bound 1.2218356367516674 max|coef| 3324.6232936955885 Optimization terminated successfully. (H
D 4.5 step 0.125 vars 66 bound 1.2090079085166774 max|coef| 274483.51557831146 Optimization terminated successfully. (H
D 4.5 step 0.25 vars 34 bound 1.2178596908108126 max|coef| 306181.5826071968 Optimization terminated successfully. (H
D 4.5 step 0.5 vars 18 bound 1.2570894741959442 max|coef| 1130.233815465794 Optimization terminated successfully. (H
5.5 0.125 (HiGHS Status 0: Not Set)
D 5.5 step 0.25 vars 42 bound 1.2155551137977902 max|coef| 10605680.751873229 Optimization terminated successfully. (H
D 5.5 step 0.5 vars 22 bound 1.2543181979338196 max|coef| 94910.51847467231 Optimization terminated successfully. (H
6.5 0.125 (HiGHS Status 0: Not Set)
6.5 0.25 (HiGHS Status 0: Not Set)
D 6.5 step 0.5 vars 26 bound 1.2540465075257545 max|coef| 8613.664673093304 Optimization terminated successfully. (H
8.5 0.125 (HiGHS Status 0: Not Set)
8.5 0.25 (HiGHS Status 4: Solve error)
8.5 0.5 (HiGHS Status 0: Not Set)
````

### TOOL CALL Bash  2026-12-29T18:47:49

````
command:
cd /WORK/PC-9014034; cat > out/src/make_certs.py <<'E'
"""Finite radius certificates by a refined linear program. usage: make_certs.py r out.json
Primal: atoms x, weights p with sum 1. Dual: band points t, signed weights y with sum |y| <= 1."""
import sys,json,numpy as np
from scipy.optimize import linprog
r=float(sys.argv[1]); a=np.arccosh(2); lo,hi=np.pi/3,2*np.pi/3
x=np.linspace(0,r,int(16*r)+1); u=(lo+hi)/2-(hi-lo)/2*np.cos(np.linspace(0,np.pi,int(14*r)+10))
def solve(x,u):
    A=np.cos(np.outer(u,x)); s=np.exp(-a*0)
    R=linprog(-np.ones(len(x)),A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(u)),method='highs-ds')
    p=R.x; l=-R.ineqlin.marginals; k=len(u); return p,l[:k]-l[k:]
for it in range(14):
    p,y=solve(x,u); F0=p.sum(); s=np.abs(y).sum()
    U=np.linspace(lo,hi,8001); X=np.linspace(0,r,8001)
    FU=np.cos(np.outer(U,x[p>0]))@p[p>0]; GX=np.cos(np.outer(X,u[y!=0]))@y[y!=0]
    up=np.abs(FU).max()/F0; dn=GX.min()/s
    if up/dn-1<3e-7: break
    # keep the active points, add local extrema of the violated constraints and midpoints near the active points
    du=6e-2*4.0**(-it); 
    ax=x[p>1e-12*p.max()]; au=u[np.abs(y)>1e-12*np.abs(y).max()]
    iu=np.where((np.abs(FU)>=np.roll(np.abs(FU),1))&(np.abs(FU)>=np.roll(np.abs(FU),-1))&(np.abs(FU)>1-1e-9))[0]
    ix=np.where((GX<=np.roll(GX,1))&(GX<=np.roll(GX,-1))&(GX<1+1e-9))[0]
    x=np.unique(np.clip(np.r_[ax,X[ix],(ax[:,None]+du*np.arange(-3,4)).ravel(),np.linspace(0,r,int(8*r)+1)],0,r).round(12))
    u=np.unique(np.clip(np.r_[au,U[iu],(au[:,None]+du*np.arange(-3,4)).ravel(),np.linspace(lo,hi,int(7*r)+5)],lo,hi))
k=p>1e-13*p.max(); q=np.abs(y)>1e-13*np.abs(y).max()
P=p[k]/p[k].sum(); Y=y[q]/np.abs(y[q]).sum()
c=np.cosh(a*r); print(r,'iterations',it,'C in',c*dn,c*up,'atoms',k.sum(),'contacts',q.sum(),flush=True)
json.dump(dict(r=sys.argv[1],x=['%.15g'%v for v in x[k]],p=['%.17g'%v for v in P],t=['%.15g'%v for v in u[q]],y=['%.17g'%v for v in Y]),open(sys.argv[2],'w'))
E
PY=/TOOLS/python3
for r in 3.5 6.5 10.5 13.5 15.5 6.25 10.25 6.75 10.75; do timeout 100 $PY -I out/src/make_certs.py $r out/runs/cert_$r.json > runs/cert_$r.log 2>&1 & done; wait 2>/dev/null; tail -qn1 runs/cert_*.log
````

### TOOL RESULT  2026-12-29T18:47:49

````
10.25 iterations 4 C in 1.1235288113051163 1.1235288114726991 atoms 11 contacts 11
10.5 iterations 4 C in 1.2072335603157778 1.2072335609119762 atoms 11 contacts 11
10.75 iterations 4 C in 1.174476627589782 1.174476627621694 atoms 11 contacts 11
13.5 iterations 4 C in 1.2040655701612109 1.2040656071008242 atoms 14 contacts 14
15.5 iterations 4 C in 1.2026328918197364 1.2026329612621736 atoms 16 contacts 16
3.5 iterations 4 C in 1.2346341158707417 1.2346343202198606 atoms 4 contacts 4
6.25 iterations 4 C in 1.130064103018517 1.1300642553314946 atoms 7 contacts 7
6.5 iterations 4 C in 1.215940039868683 1.2159403219301177 atoms 7 contacts 7
6.75 iterations 5 C in 1.1787675353182572 1.1787675353185922 atoms 7 contacts 7
````

### TOOL CALL Bash  2026-12-29T18:48:05

````
command:
cd /WORK/PC-9014034; cat > out/src/green_test.py <<'E'
"""Numerical test of the two identities of the lower bound proof on one explicit measure (floating point, not a proof).
f=-log|2F e^{-r chi}| on |w|>e^delta. Checks  f(0)=sum A(z)+cost(D)+T^A  and  r = sum e(z)+charge(D)+T^e (mod 1)."""
import numpy as np, sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from phi import K,a,S3
X=np.array([0.4,1.7,2.9,3.5]); P=np.array([.1,.3,.35,.25]); r=X[-1]
F=lambda u:np.cos(np.multiply.outer(u,X))@P
dF=lambda u:-np.sin(np.multiply.outer(u,X))@(P*X)
def w_of(u):
    x=2*np.cos(u); s=np.sqrt(x-1+0j)*np.sqrt(x+1+0j); return x+s
gx,gw=np.polynomial.legendre.leggauss(200)
def gl(f,lo,hi,n=1):
    e=np.linspace(lo,hi,n+1); return sum(np.sum(gw*(q-p)/2*f((p+q)/2+(q-p)/2*gx)) for p,q in zip(e[:-1],e[1:]))
def h(s): return 2*np.arctanh(np.tanh(s/2)/S3)
def H(psi):  # Poisson integral of h(arsinh(sqrt3 cosh t)) from Re psi=0
    th,et=psi.real,psi.imag
    if th<1e-12: return h(np.arcsinh(S3*np.cosh(et)))
    k=lambda z:h(np.arcsinh(S3*np.cosh(et+0.5*np.log(1))) )
    # substitution t=eta+ artanh(tan(th) tan(b))-type map turns the kernel into a constant
    # d mu = (1/pi) sin2th/(cosh2t-cos2th) dt, cumulative = (1/pi) arctan(tanh(t) / tan(th))
    lim=np.pi/2-th
    def g(b): return h(np.arcsinh(S3*np.cosh(et+np.arctanh(np.clip(np.tan(b)*np.tan(th),-1+1e-16,1-1e-16)))))/np.pi
    return gl(g,-lim,lim,8)
def psi_of(u):   # u in the closed left half strip
    c=np.sqrt((4*np.cos(u)**2-1)/3+0j); c=c if c.real>=0 else -c
    p=np.arccos(c); return complex(abs(p.real),p.imag)
w1=2+S3
def Ae(u):
    left=u.real<=np.pi/2; ul=u if left else np.pi-np.conj(u); p=psi_of(ul); w=complex(w_of(np.array([u]))[0])
    g=np.log(abs((1-w1*w)/(w-w1))); e=1-2*p.real/np.pi
    return (g+H(p),e) if left else (g-H(p),-e)
f=lambda u:r*np.log(abs(w_of(u)))-np.log(abs(2*F(u)))
# zeros of F in the strip
Z=[]
for x0 in np.linspace(0.02,np.pi-.02,45):
    for v0 in np.linspace(-3,3,61):
        z=x0+1j*v0
        for _ in range(40):
            z=z-(F(np.array([z]))/dF(np.array([z])))[0]
            if abs(z.imag)>9: break
        if abs(z.imag)<9 and -1e-9<z.real<np.pi+1e-9 and abs(F(np.array([z]))[0])<1e-11 and all(abs(z-q)>1e-6 for q in Z): Z.append(z)
delta=0.25
out=[z for z in Z if abs(w_of(np.array([z]))[0])>np.exp(delta)]
print('zeros in the strip',np.round(Z,4),'outside the circle',len(out))
D=lambda v:np.log(abs(F(1j*v)))-np.log(abs(F(np.pi+1j*v)))
def slopes(v,eps=1e-3):  # kappa=-d_x A(0+) part from H, and |d_x e| at i v
    # use Re u=pi where A=e+1=0: d/dx inward, Richardson
    def q(d): A,e=Ae(np.pi-d+1j*v); return np.array([A,e+1])/d
    return (4*q(eps/2)-q(eps))/3 if False else 2*q(eps/2)-q(eps)
V=12.0; e_=np.linspace(0,V,13); x8,w8=np.polynomial.legendre.leggauss(12); cA=cE=0
for p,q in zip(e_[:-1],e_[1:]):
    for x,wt in zip(x8,w8):
        v=(p+q)/2+(q-p)/2*x; s=slopes(v); d=D(np.array([v]))[0]*wt*(q-p)/2
        cA+=2*s[0]*d/(2*np.pi); cE+=2*s[1]*d/(2*np.pi)
def u_of(w): return np.arccos((w+1/w)/4)
TA=TE=0; M=160
for t in (np.arange(M)+.5)*2*np.pi/M:
    def val(rho):
        u=complex(u_of(rho*np.exp(1j*t))); A,e=Ae(u); return f(np.array([u]))[0],A,e
    R=np.exp(delta); ep=1e-3; f0,A0,e0=val(R); fp,Ap,ep_=val(R*np.exp(ep)); fm,Am,em=val(R*np.exp(-ep))
    df,dA,de=[-(b-c)/(2*ep) for b,c in ((fp,fm),(Ap,Am),(ep_,em))]
    TA+=(A0*df-f0*dA)/M; TE+=(e0*df-f0*de)/M
sA=sum(Ae(z)[0] for z in out); sE=sum(Ae(z)[1] for z in out)
print('f(0)          ',f(np.array([0j]))[0]); print('sum of costs  ',sA+cA+TA,(sA,cA,TA))
print('r             ',r); print('sum of charges',sE+cE+TE,(sE,cE,TE))
E
$PWD//OTHER_ENV/bin/python3 -I out/src/green_test.py 2>&1 | tail -8 | tee out/runs/green_test.txt
````

### TOOL RESULT  2026-12-29T18:48:07

````
zeros in the strip [0.6318+0.j 1.6189+0.j 2.4229-0.j] outside the circle 2
f(0)           3.916205458676913
sum of costs   3.9158639095762475 (np.float64(3.0218484446008556), np.float64(0.44633480183563995), np.float64(0.44768066313975213))
r              3.5
sum of charges 0.49953804474820657 (0.07211406930314179, np.float64(0.504670776382243), np.float64(-0.07724680093717821))
````

### TOOL CALL Bash  2026-12-29T18:49:45

````
command:
cd /WORK/PC-9014034; date -u; cat > out/src/pack_certs.py <<'E'
"""Collect the certificates into certificates.json. Rounds the screen family and adds a small positive slack."""
import json,sys
from fractions import Fraction as Fr
o=sys.argv[1]; fam=json.load(open(o+'/runs/fam_4.5_.125.json')); eps=Fr(sys.argv[2])
sc=1/sum(1 for _ in [0]); den=10**7
p=[Fr(round(v*den),den)+eps for v in fam['p']]; q=[Fr(round(v*den),den) for v in fam['q']]
out={'family':{'D':'9/2','step':'1/8','p':[str(v) for v in p],'q':[str(v) for v in q]},
 'finite':[json.load(open(o+'/runs/cert_%s.json'%r)) for r in ('3.5','6.5','10.5','13.5','15.5','6.25','10.25','6.75','10.75')]}
json.dump(out,open(o+'/certificates.json','w'),indent=0)
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the limit of C(r)=cosh(a r)M(r). Run: python3 -I verify.py   (needs numpy and mpmath)
What is rigorous here and what is only a numerical test is printed with every claim."""
import json, os, random, sys, time
from fractions import Fraction as Fr
import numpy as np, mpmath
from mpmath import mp, mpf, iv
HERE=os.path.dirname(os.path.abspath(__file__)); T0=time.time(); OK=True
mp.dps=50; iv.dps=50
CERT=json.load(open(os.path.join(HERE,'certificates.json')))
def say(n,ok,text):
    global OK; OK&=bool(ok); print('CLAIM %d: %s  %s  [%.0fs]'%(n,'PASS' if ok else 'FAIL',text,time.time()-T0),flush=True)

# ---------------------------------------------------------------- interval value of phi (proof.md, section 7)
def I(x): return iv.mpf(str(x)) if isinstance(x,(str,int)) else iv.mpf(x)
def lo(x): return mpf(x.a)
def hi(x): return mpf(x.b)
def h_of_y(y):                       # h(arsinh y), y>0 : 2 artanh(tanh(w/2)/sqrt3)
    E=y+iv.sqrt(y*y+1); z=(E-1)/(E+1); q=iv.sqrt(I(3)); return iv.log((q+z)/(q-z))
def phi_iv(k8):                      # phi(k pi/8), k in {1,2,3}; step 1/50, cut 35, strip half width pi/16
    th=iv.pi*k8/8; c2=iv.cos(2*th); s2=iv.sin(2*th); q3=iv.sqrt(I(3)); S=I(0)
    for n in range(0,1751):
        E=iv.exp(I(n)/50); ch=(E+1/E)/2; c2t=2*ch*ch-1
        S+=(1 if n==0 else 2)*s2/(c2t-c2)*h_of_y(q3*ch)
    T=S/50/iv.pi; a=iv.log(2+q3)
    M=a*s2/(2*iv.sin(iv.pi/16)); err=2*M/(iv.exp(2*iv.pi*iv.pi/16*50)-1)+4*a/iv.pi*iv.exp(I(-70))
    e=hi(err); return h_of_y(q3*iv.cos(th))-T+iv.mpf([-e,e])
def claim1():
    want={2:('1.19291078274722350512582','1.19291078274722350512583'),
          1:('1.11296712147671','1.11296712147672'),3:('1.16705044949471','1.16705044949472')}
    ok=True
    for k,(l,u) in want.items():
        C=iv.exp(phi_iv(k)); g=lo(C)>=lo(I(l)) and hi(C)<=hi(I(u)); ok&=g
        print('   rho=%d/4: computed [%s, %s], printed [%s, %s] %s'%(k,mp.nstr(lo(C),26),mp.nstr(hi(C),26),l,u,g))
    C=iv.exp(phi_iv(2)); bad=lo(C)>=mpf('1.1929107828'); ok&=not bad
    # second formula, plain quadrature, test only
    e0=mp.asinh(1/mp.sqrt(3)); K=lambda e:mp.atanh(mp.sqrt(3)/2*mp.tanh(mp.acosh(mp.sqrt(3)*mp.sinh(e))))
    v=mp.exp(2/mp.pi*mp.quad(lambda t:2*t*mp.sech(2*(e0+t*t))*K(e0+t*t) if t else mpf(0),[0,.5,1,2,4,7]))
    ok&=abs(v-mpf('1.192910782747223505125822'))<mpf(10)**-20
    print('   second formula (quadrature, not an enclosure):',mp.nstr(v,24),' negative control (value above 1.1929107828 rejected):',not bad)
    say(1,ok,'interval enclosure of exp(phi(pi rho/2)) for rho=1/4,1/2,3/4 as printed. That this is the limit is proved in proof.md.')

# ---------------------------------------------------------------- floating point tests of the lower bound lemmas
a=np.arccosh(2.0); S3=np.sqrt(3.0); w1=2+S3
gx,gw=np.polynomial.legendre.leggauss(60)
def gl(f,l,u,n):
    e=np.linspace(l,u,n+1); c=(e[:-1]+e[1:])/2; d=(e[1:]-e[:-1])/2
    return np.sum(gw*d[:,None]*f(c[:,None]+d[:,None]*gx))
def h(s): return 2*np.arctanh(np.tanh(s/2)/S3)
def w_of(u):
    x=2*np.cos(u); return x+np.sqrt(x-1+0j)*np.sqrt(x+1+0j)
def H(psi):
    th,et=psi.real,psi.imag
    if th<1e-12: return h(np.arcsinh(S3*np.cosh(et)))
    g=lambda b:h(np.arcsinh(S3*np.cosh(et+np.arctanh(np.clip(np.tan(b)*np.tan(th),-1+1e-16,1-1e-16)))))/np.pi
    return gl(g,-(np.pi/2-th),np.pi/2-th,12)
def w_psi(p): c=S3*np.cos(p); return np.sqrt(1+c*c+0j)+c
def A_right(p): w=w_psi(p); return np.log(abs((1+w1*w)/(w1+w)))-H(p)
def A_left(p): w=w_psi(p); return np.log(abs((1-w1*w)/(w1-w)))+H(p)
def psi_of(u):
    c=np.sqrt((4*np.cos(u)**2-1)/3+0j); c=c if c.real>=0 else -c; p=np.arccos(c); return complex(abs(p.real),p.imag)
def Ae(u):
    left=u.real<=np.pi/2; p=psi_of(u if left else np.pi-np.conj(u)); e=1-2*p.real/np.pi
    return (A_left(p),e) if left else (A_right(p),-e)
def claim2():
    rng=random.Random(5); g1=g2=1e9
    for _ in range(400):
        th=rng.uniform(.02,1.55); et=rng.choice([rng.uniform(.02,1),rng.uniform(1,6)])
        g1=min(g1,A_right(th+1j*et)-A_right(th+0j)); g2=min(g2,A_left(th+1j*et)-A_right(np.pi/2-th+0j))
    f=[A_right(t+0j) for t in np.linspace(.01,1.56,120)]; d2=max(np.diff(f,2))
    ineq=g1>-1e-9 and g2>0 and d2<0
    print('   400 random points: min(A_right-phi)=%.2e, min(A_left-phi)=%.2e, max second difference of phi=%.2e'%(g1,g2,d2))
    X=np.array([.4,1.7,2.9,3.5]); P=np.array([.1,.3,.35,.25]); r=3.5
    F=lambda u:np.cos(np.multiply.outer(u,X))@P; dF=lambda u:-np.sin(np.multiply.outer(u,X))@(P*X); one=lambda g,z:complex(g(np.array([z]))[0])
    fu=lambda u:r*np.log(abs(one(w_of,u)))-np.log(abs(2*one(F,u)))
    Z=[]
    for x0 in np.linspace(.02,np.pi-.02,30):
        for v0 in np.linspace(-3,3,31):
            z=complex(x0,v0)
            for _ in range(30):
                z-=one(F,z)/one(dF,z)
                if abs(z.imag)>9: break
            if abs(z.imag)<9 and -1e-9<z.real<np.pi+1e-9 and abs(one(F,z))<1e-11 and all(abs(z-q)>1e-6 for q in Z): Z.append(z)
    dl=.25; out=[z for z in Z if abs(one(w_of,z))>np.exp(dl)]
    cA=cE=0; x8,w8=np.polynomial.legendre.leggauss(10)
    for p in range(12):
        for x,wt in zip(x8,w8):
            v=p+.5+x/2; q=lambda d:np.array(Ae(np.pi-d+1j*v))+np.array([0,1]); s=(2*q(5e-4)/5e-4-q(1e-3)/1e-3)
            d=np.log(abs(one(F,1j*v)))-np.log(abs(one(F,np.pi+1j*v))); cA+=s[0]*d*wt/2/np.pi; cE+=s[1]*d*wt/2/np.pi
    TA=TE=0; M=160; ep=1e-3
    for t in (np.arange(M)+.5)*2*np.pi/M:
        val=lambda R:(lambda u:(fu(u),)+Ae(u))(complex(np.arccos((R*np.exp(1j*t)+np.exp(-1j*t)/R)/4)))
        R=np.exp(dl); f0,A0,e0=val(R); u_,l_=val(R*np.exp(ep)),val(R*np.exp(-ep)); df,dA,de=[-(b-c)/(2*ep) for b,c in zip(u_,l_)]
        TA+=(A0*df-f0*dA)/M; TE+=(e0*df-f0*de)/M
    cost=sum(Ae(z)[0] for z in out)+cA+TA; ch=sum(Ae(z)[1] for z in out)+cE+TE; f0=fu(0j)
    print('   explicit measure, r=3.5: f(0)=%.5f, sum of costs=%.5f. Charge=%.5f, r mod 1=0.5'%(f0,cost,ch))
    res=abs(f0-cost); wrong=abs(f0-(cost-2*cA))          # negative control: wrong sign of the defect term
    print('   negative control (defect term with the wrong sign): residual %.3f instead of %.5f'%(wrong,res))
    say(2,ineq and res<2e-3 and abs((ch-r+.5)%1-.5)<2e-3 and wrong>.1,'floating point test of the inequalities and identities behind liminf C >= exp(phi). The bound itself is proved in proof.md.')

# ---------------------------------------------------------------- rigorous range of cosine sums
mp_pad=mpf(10)**-38
def cos_max(freq,coef,l,u,bound,h0,K=10,depth=0):
    """True only if sum coef*cos(freq*x) <= bound on [l,u]. Taylor to order K-1 with remainder, exact quadratic part."""
    A=sum(abs(c) for c in coef); W=max(abs(f) for f in freq); pad=mp_pad*(1+A)*(1+W)**K*K*len(coef)
    n=int(mp.ceil((u-l)/(2*h0))); st=[(l+(u-l)*(2*i+1)/(2*n),(u-l)/(2*n)*(1+mpf(10)**-30),0) for i in range(n)]
    while st:
        c,hh,dp=st.pop(); t=[mpf(0)]*K
        for f,cf in zip(freq,coef):
            cc,ss=mp.cos_sin(f*c); d=(cc,-ss,-cc,ss); pw=cf
            for k in range(K): t[k]+=pw*d[k%4]; pw=pw*f/(k+1)
        rest=sum(abs(t[k])*hh**k for k in range(3,K))+A*(W*hh)**K/mp.factorial(K)+pad
        q=lambda x:t[0]+t[1]*x+t[2]*x*x; m=max(q(-hh),q(hh))
        if t[2]<0 and abs(t[1])<=-2*t[2]*hh: m=max(m,t[0]-t[1]*t[1]/(4*t[2])*(1+mpf(10)**-30)+mpf(10)**-35*abs(t[0]))
        if m+rest>bound:
            if dp>=9: return False
            st+=[(c-hh/2,hh/2*(1+mpf(10)**-30),dp+1),(c+hh/2,hh/2*(1+mpf(10)**-30),dp+1)]
    return True
B_LO,B_HI=mp.pi/3-mpf(10)**-40,2*mp.pi/3+mpf(10)**-40

# ---------------------------------------------------------------- explicit screens for all large N
def mulcos(A,B):
    R={}
    for f,x in A.items():
        for g,y in B.items():
            for e in (f+g,abs(f-g)): R[e]=R.get(e,0)+x*y/2
    return R
def poly_iv(c,s):
    v=I(0)
    for x in reversed(c): v=v*s+iv.mpf(x.numerator)/x.denominator
    return v
def classes(p,q,D,st):
    m=int(2/st); n=int(D)+2; g=[[[Fr(0)]*(n+1),[Fr(0)]*(n+1)] for _ in range(m)]
    for part,(co,sh) in enumerate(((p,0),(q,1))):
        for i,c in enumerate(co):
            f=i*st
            for x in ((f,-f) if i else (f,)):
                e=(D-sh-x)/st; assert e.denominator==1 and e>=0
                g[int(e)%m][part][int(e)//m]+=c*(Fr(1,2) if i else 1)
    return g
def class_positive(g):
    worst=mpf('inf')
    for A,B in g:
        st=[(Fr(k,16),Fr(k+1,16)) for k in range(16)]
        while st:
            l,u=st.pop(); s=iv.mpf([mpf(l.numerator)/l.denominator,mpf(u.numerator)/u.denominator])   # dyadic, exact
            v=lo(poly_iv(A,s)+iv.sqrt(1+s+s*s)*poly_iv(B,s))
            if v<=0:
                if u-l<Fr(1,2**22): return False,v
                st+=[(l,(l+u)/2),((l+u)/2,u)]
            else: worst=min(worst,v)
    return True,worst
def lmul(A,B):
    R={}
    for i,x in A.items():
        for j,y in B.items(): R[i+j]=R.get(i+j,0)+x*y
    return R
def claim4():
    fam=CERT['family']; D,st=Fr(fam['D']),Fr(fam['step']); p=[Fr(x) for x in fam['p']]; q=[Fr(x) for x in fam['q']]
    m=int(2/st); pos,worst=class_positive(classes(p,q,D,st))
    P={i*st:c for i,c in enumerate(p)}; Q={i*st:c for i,c in enumerate(q)}
    G=mulcos(P,P)
    for f,c in mulcos(mulcos(Q,Q),{Fr(0):Fr(1),Fr(2):Fr(2)}).items(): G[f]=G.get(f,0)-c
    fr=[mpf(f.numerator)/f.denominator for f in G]; co=[mpf(c.numerator)/c.denominator for c in G.values()]
    # |R|^2 <= S2 on the band, S2 chosen so that the bound is 1.2100
    R0=I(0)+iv.mpf(sum(p).numerator)/sum(p).denominator+iv.sqrt(I(3))*iv.mpf(sum(q).numerator)/sum(q).denominator
    S=lo(I('1.21')*R0*iv.exp(-iv.log(2+iv.sqrt(I(3)))*9/2)); sup=cos_max(fr,co,B_LO,B_HI,S*S*(1-mpf(10)**-30),mpf('0.004'))
    print('   class functions positive on [0,1]:',pos,'smallest lower bound',mp.nstr(worst,3),'  sup|R| certified:',sup)
    # exact finite member: N=60, r=64.5
    N=60; z={1:1,-1:1}; T=[{0:1},dict(z)]; U=[{0:1},{1:2,-1:2}]
    for k in range(2,N+1):
        for L_ in (T,U):
            n={i:2*c for i,c in lmul(z,L_[k-1]).items()}
            for i,c in L_[k-2].items(): n[i]=n.get(i,0)-c
            L_.append(n)
    y2=lmul(lmul(z,z),{0:1}); y2[0]-=1
    def cosd(c): return {s*i:(x/2 if i else x) for i,x in enumerate(c) for s in ((1,-1) if i else (1,))}
    h8=int(1/st); blow=lambda A:{i*h8:c for i,c in A.items()}
    F=lmul(cosd(p),blow(T[N]))
    for i,c in lmul(cosd(q),blow(lmul(y2,U[N-1]))).items(): F[i]=F.get(i,0)+c
    F={i:c for i,c in F.items() if c}; mn=min(F.values()); tot=sum(F.values()); top=max(F)*st
    al=iv.log(2+iv.sqrt(I(3))); rr=I(129)/2; Cb=hi((iv.exp(al*rr)+iv.exp(-al*rr))/2*iv.mpf(S)/(iv.mpf(tot.numerator)/tot.denominator))
    fin=mn>0 and top==Fr(129,2) and Cb<=mpf('1.2101')
    print('   N=60: %d atoms, all weights positive (exact): %s, radius %s, C(64.5) <= %s'%(len(F),mn>0,top,mp.nstr(Cb,8)))
    qb=list(q); qb[0]+=Fr(1,2)*sum(abs(x) for x in q); neg=not class_positive(classes(p,qb,D,st))[0]
    print('   negative control (one coefficient changed) rejected:',neg)
    say(4,pos and sup and fin and neg,'limsup C_n <= 1.21 by one explicit family of screens (interval and exact arithmetic, large N by Lemma 9), and C(64.5) <= 1.2101 exactly.')
def claim3():
    rng=np.random.default_rng(3); s0=rng.uniform(0,1,200000); s0[:50000]**=4; t=rng.uniform(-np.pi,np.pi,200000)
    L=lambda s:abs(1+s+np.sqrt(np.exp(2j*np.pi/3)-s+0j)*np.sqrt(np.exp(-2j*np.pi/3)-s+0j)) if 0 else None
    u=t/2-.5j*np.log(s0); lam=np.log(abs(w_of(u))); lam0=np.log(abs(w_of(-.5j*np.log(s0)+0*t)))
    gap=np.min((lam0-lam)-s0*(1-np.cos(t))/8); weak=np.min((lam0-lam)-3*(1-np.cos(t)))
    # coefficients of Lambda^N, exact, N=40: positive up to n=(N+3)/2
    N=40; c=[Fr(1)]+[Fr(0)]*30; b=[Fr(1),Fr(1,2)]
    r=[Fr(1)]                                     # sqrt(1+s+s^2)
    for k in range(1,31): r.append(((Fr(1) if k<=2 else 0)-sum(r[i]*r[k-i] for i in range(1,k)))/2)
    Lm=[r[0]+1,r[1]+1]+r[2:]
    for _ in range(N): c=[sum(c[i]*Lm[k-i] for i in range(k+1)) for k in range(31)]
    good=all(x>0 for x in c[:22])
    print('   200000 random points: min slack of the Lambda bound %.2e, negative control (a bound that is too strong) slack %.2f'%(gap,weak))
    say(3,gap>-1e-12 and weak<0 and good,'floating point test of Lemma 8 and exact test of coefficient signs at N=40. limsup C <= exp(phi) is proved in proof.md (Bishop-Mergelyan and Royden theorems cited).')

# ---------------------------------------------------------------- finite radius certificates
PRINTED={'3.5':('1.234634','1.234635'),'6.5':('1.215940','1.215941'),'10.5':('1.207233','1.207234'),'13.5':('1.204065','1.204066'),
 '15.5':('1.202632','1.202633'),'6.25':('1.130064','1.130065'),'10.25':('1.123528','1.123529'),'6.75':('1.178767','1.178768'),'10.75':('1.174476','1.174477')}
def finite(c,l,u):
    r=mpf(c['r']); x=[mpf(v) for v in c['x']]; p=[mpf(v) for v in c['p']]; t=[mpf(v) for v in c['t']]; y=[mpf(v) for v in c['y']]
    tiny=mpf(10)**-30; ch=mp.cosh(mp.acosh(2)*r); sp=sum(p); sy=sum(abs(v) for v in y)
    if min(p)<0 or min(x)<0 or max(x)>r or min(t)<B_LO+2*mpf(10)**-40 or max(t)>B_HI-2*mpf(10)**-40: return False,False
    U=mpf(u)/ch*sp*(1-tiny); V=mpf(l)/ch*sy*(1+tiny); h0=mpf('0.02')/r
    prim=cos_max(x,p,B_LO,B_HI,U,h0) and cos_max(x,[-v for v in p],B_LO,B_HI,U,h0)
    dual=cos_max(t,[-v for v in y],mpf(0),r,-V,mpf('0.01')); return dual,prim
def one(k): return finite(CERT['finite'][k],*PRINTED[CERT['finite'][k]['r']])
def claim5():
    ok=True
    for k,c in enumerate(CERT['finite']):
        d,p=one(k); ok&=d and p; print('   r=%s: C(r) in [%s, %s]  dual %s primal %s'%((c['r'],)+PRINTED[c['r']]+(d,p)),flush=True)
    b=json.loads(json.dumps(CERT['finite'][1])); b['x'][2]=str(float(b['x'][2])+1e-2); b['t'][2]=str(float(b['t'][2])+1e-2)
    n=finite(b,*PRINTED['6.5']); print('   negative control (one atom and one band point moved by 0.01):',n); ok&=n==(False,False)
    say(5,ok,'two-sided certificates for nine radii (Taylor bounds with remainder).')
if __name__=='__main__':
    print('python',sys.version.split()[0],'numpy',np.__version__,'mpmath',mpmath.__version__)
    for f in (claim1,claim2,claim3,claim4,claim5): f()
    print('ALL PASS' if OK else 'SOME CLAIM FAILED'); sys.exit(0 if OK else 1)
E
sed -i '/L=lambda s:abs(1+s/d' out/verify.py
sed -i '/^sc=1/s/.*/den=10**7/' out/src/pack_certs.py
python3 -I out/src/pack_certs.py out 1/1000; cd out
for c in 1 2 3 4 5; do (timeout 280 python3 -I -c "
import runpy,sys; g=runpy.run_path('verify.py',run_name='x'); g['claim$c']()" > ../runs/v$c.log 2>&1 &) ; done; sleep 75; tail -n 14 ../runs/v?.log | cut -c1-330
````

### TOOL RESULT  2026-12-29T18:51:00

````
Tue Dec 29 18:49:45 UTC 2026
==> ../runs/v1.log <==
   rho=2/4: computed [1.1929107827472235051258227, 1.1929107827472235051258228], printed [1.19291078274722350512582, 1.19291078274722350512583] True
   rho=1/4: computed [1.1129671214765538047415485, 1.1129671214765538047415485], printed [1.11296712147671, 1.11296712147672] False
   rho=3/4: computed [1.167050449494880140480354, 1.167050449494880140480354], printed [1.16705044949471, 1.16705044949472] False
   second formula (quadrature, not an enclosure): 1.19291078274722350512582  negative control (value above 1.1929107828 rejected): True
CLAIM 1: FAIL  interval enclosure of exp(phi(pi rho/2)) for rho=1/4,1/2,3/4 as printed. That this is the limit is proved in proof.md.  [1s]

==> ../runs/v2.log <==
   400 random points: min(A_right-phi)=2.85e-05, min(A_left-phi)=8.01e-02, max second difference of phi=-2.04e-06
   explicit measure, r=3.5: f(0)=3.91621, sum of costs=3.91814. Charge=0.49954, r mod 1=0.5
   negative control (defect term with the wrong sign): residual 0.895 instead of 0.00193
CLAIM 2: PASS  floating point test of the inequalities and identities behind liminf C >= exp(phi). The bound itself is proved in proof.md.  [0s]

==> ../runs/v3.log <==
   200000 random points: min slack of the Lambda bound -3.56e-15, negative control (a bound that is too strong) slack -6.00
CLAIM 3: PASS  floating point test of Lemma 8 and exact test of coefficient signs at N=40. limsup C <= exp(phi) is proved in proof.md (Bishop-Mergelyan and Royden theorems cited).  [0s]

==> ../runs/v4.log <==

==> ../runs/v5.log <==
   r=3.5: C(r) in [1.234634, 1.234635]  dual False primal False
   r=6.5: C(r) in [1.215940, 1.215941]  dual False primal False
   r=10.5: C(r) in [1.207233, 1.207234]  dual False primal False
   r=13.5: C(r) in [1.204065, 1.204066]  dual False primal False
   r=15.5: C(r) in [1.202632, 1.202633]  dual False primal False
   r=6.25: C(r) in [1.130064, 1.130065]  dual False primal False
   r=10.25: C(r) in [1.123528, 1.123529]  dual False primal False
   r=6.75: C(r) in [1.178767, 1.178768]  dual False primal False
   r=10.75: C(r) in [1.174476, 1.174477]  dual False primal False
   negative control (one atom and one band point moved by 0.01): (False, False)
CLAIM 5: FAIL  two-sided certificates for nine radii (Taylor bounds with remainder).  [0s]
````

### TOOL CALL Bash  2026-12-29T18:51:07

````
command:
cd /WORK/PC-9014034/out; python3 - <<'E'
s=open('verify.py').read()
s=s.replace("'1.11296712147671','1.11296712147672'","'1.11296712147655','1.11296712147656'").replace("'1.16705044949471','1.16705044949472'","'1.16705044949488','1.16705044949489'")
open('verify.py','w').write(s)
s=open('src/pack_certs.py').read()
s=s.replace("json.dump(out,","""for c in out['finite']:   # band end points: 15 digit decimals just inside the band
    c['t']=['1.04719755119660' if float(t)<1.0471975511966 else '2.09439510239319' if float(t)>2.09439510239319 else t for t in c['t']]
json.dump(out,""")
open('src/pack_certs.py','w').write(s)
E
python3 -c "import math;print(repr(math.pi/3),repr(2*math.pi/3))"
python3 -I src/pack_certs.py . 1/1000
for c in 1 5; do timeout 100 python3 -I -c "
import runpy,sys; g=runpy.run_path('verify.py',run_name='x'); g['claim$c']()" > ../runs/v$c.log 2>&1 & done; wait; tail -n 14 ../runs/v[145].log | cut -c1-330; python3 -c "import cProfile" ; sed -n 1,5p ../runs/v4.log
````

### TOOL RESULT  2026-12-29T18:51:09

````
1.0471975511965976 2.0943951023931953
[1]-  Done                    timeout 100 python3 -I -c "
import runpy,sys; g=runpy.run_path('verify.py',run_name='x'); g['claim$c']()" > ../runs/v$c.log 2>&1
[2]+  Done                    timeout 100 python3 -I -c "
import runpy,sys; g=runpy.run_path('verify.py',run_name='x'); g['claim$c']()" > ../runs/v$c.log 2>&1
==> ../runs/v1.log <==
   rho=2/4: computed [1.1929107827472235051258227, 1.1929107827472235051258228], printed [1.19291078274722350512582, 1.19291078274722350512583] True
   rho=1/4: computed [1.1129671214765538047415485, 1.1129671214765538047415485], printed [1.11296712147655, 1.11296712147656] True
   rho=3/4: computed [1.167050449494880140480354, 1.167050449494880140480354], printed [1.16705044949488, 1.16705044949489] True
   second formula (quadrature, not an enclosure): 1.19291078274722350512582  negative control (value above 1.1929107828 rejected): True
CLAIM 1: PASS  interval enclosure of exp(phi(pi rho/2)) for rho=1/4,1/2,3/4 as printed. That this is the limit is proved in proof.md.  [1s]

==> ../runs/v4.log <==

==> ../runs/v5.log <==
   r=3.5: C(r) in [1.234634, 1.234635]  dual True primal True
   r=6.5: C(r) in [1.215940, 1.215941]  dual False primal True
   r=10.5: C(r) in [1.207233, 1.207234]  dual True primal False
   r=13.5: C(r) in [1.204065, 1.204066]  dual False primal False
   r=15.5: C(r) in [1.202632, 1.202633]  dual False primal False
   r=6.25: C(r) in [1.130064, 1.130065]  dual True primal False
   r=10.25: C(r) in [1.123528, 1.123529]  dual False primal False
   r=6.75: C(r) in [1.178767, 1.178768]  dual True primal True
   r=10.75: C(r) in [1.174476, 1.174477]  dual False primal False
   negative control (one atom and one band point moved by 0.01): (False, False)
CLAIM 5: FAIL  two-sided certificates for nine radii (Taylor bounds with remainder).  [1s]
````

### TOOL CALL Bash  2026-12-29T18:51:20

````
command:
cd /WORK/PC-9014034/out; cat > ../probe/dbg.py <<'E'
import runpy,sys,numpy as np
from mpmath import mp,mpf
g=runpy.run_path(sys.argv[1],run_name='x')
for c in g['CERT']['finite']:
    r=mpf(c['r']); f=lambda k:[mpf(v) for v in c[k]]
    x,p,t,y=f('x'),f('p'),f('t'),f('y'); ch=mp.cosh(mp.acosh(2)*r)
    F=lambda u:sum(b*mp.cos(a*u) for a,b in zip(x,p))/sum(p)*ch; G=lambda u:sum(b*mp.cos(a*u) for a,b in zip(t,y))/sum(map(abs,y))*ch
    print(c['r'],mp.nstr(max(abs(F(mpf(v))) for v in np.linspace(np.pi/3,2*np.pi/3,1500)),10),mp.nstr(min(G(mpf(v)) for v in np.linspace(0,float(r),1500)),10),g['PRINTED'][c['r']])
E
timeout 100 python3 -I ../probe/dbg.py $PWD/verify.py; cat ../runs/v4.log | cut -c1-300
````

### TOOL RESULT  2026-12-29T18:51:23

````
3.5 1.23463432 1.234634298 ('1.234634', '1.234635')
6.5 1.21594037 1.215940322 ('1.215940', '1.215941')
10.5 1.207233985 1.207233564 ('1.207233', '1.207234')
13.5 1.204069931 1.204065366 ('1.204065', '1.204066')
15.5 1.20263318 1.20263061 ('1.202632', '1.202633')
6.25 1.130064255 1.130064255 ('1.130064', '1.130065')
10.25 1.123528954 1.123528809 ('1.123528', '1.123529')
6.75 1.178767593 1.178767535 ('1.178767', '1.178768')
10.75 1.174476628 1.174476627 ('1.174476', '1.174477')
````

### TOOL CALL Bash  2026-12-29T18:52:01

````
command:
cd /WORK/PC-9014034/out; pkill -0 nothing 2>/dev/null; cat > src/polish.py <<'E'
"""Newton polish of a finite radius certificate in high precision (proposal step only, the checker verifies the result).
usage: polish.py in.json out.json"""
import json,sys
from mpmath import mp,mpf,matrix,lu_solve
mp.dps=60; c=json.load(open(sys.argv[1])); r=mpf(c['r']); L,U=mp.pi/3,2*mp.pi/3
def merge(xs,ws,tol):
    out=[]
    for x,w in sorted(zip(map(mpf,xs),map(mpf,ws))):
        if out and x-out[-1][0]<tol and w*out[-1][1]>0: X,W=out[-1]; out[-1]=((X*W+x*w)/(W+w),W+w)
        else: out.append((x,w))
    return [x for x,_ in out],[w for _,w in out]
x,p=merge(c['x'],c['p'],mpf('.2')); t,y=merge(c['t'],c['y'],mpf('.004'))
xi=[i for i in range(len(x)) if 1e-6<x[i]<r-mpf('1e-6')]; ti=[j for j in range(len(t)) if L+mpf('1e-7')<t[j]<U-mpf('1e-7')]
for i in range(len(x)):
    if i not in xi: x[i]=mpf(0) if x[i]<1 else r
for j in range(len(t)):
    if j not in ti: t[j]=L if t[j]<1.5 else U
sg=[1 if v>0 else -1 for v in y]; nx,nt=len(x),len(t); n=len(xi)+nx+len(ti)+nt+2
E1=sum(b*mp.cos(a*t[0]) for a,b in zip(x,p))*sg[0]; E2=E1
for it in range(12):
    J=matrix(n,n); f=matrix(n,1); oP=len(xi); oT=oP+nx; oY=oT+len(ti); e1,e2=n-2,n-1; k=0
    C=[[mp.cos(x[i]*t[j]) for j in range(nt)] for i in range(nx)]; S=[[mp.sin(x[i]*t[j]) for j in range(nt)] for i in range(nx)]
    for j in range(nt):                                  # F(t_j)=sg E1
        f[k]=sum(p[i]*C[i][j] for i in range(nx))-sg[j]*E1
        for a,i in enumerate(xi): J[k,a]=-p[i]*t[j]*S[i][j]
        for i in range(nx): J[k,oP+i]=C[i][j]
        if j in ti: J[k,oT+ti.index(j)]=-sum(p[i]*x[i]*S[i][j] for i in range(nx))
        J[k,e1]=-sg[j]; k+=1
    for b,j in enumerate(ti):                            # F'(t_j)=0
        f[k]=-sum(p[i]*x[i]*S[i][j] for i in range(nx))
        for a,i in enumerate(xi): J[k,a]=-p[i]*(S[i][j]+x[i]*t[j]*C[i][j])
        for i in range(nx): J[k,oP+i]=-x[i]*S[i][j]
        J[k,oT+b]=-sum(p[i]*x[i]**2*C[i][j] for i in range(nx)); k+=1
    for i in range(nx):                                  # G(x_i)=E2
        f[k]=sum(y[j]*C[i][j] for j in range(nt))-E2
        for b,j in enumerate(ti): J[k,oT+b]=-y[j]*x[i]*S[i][j]
        for j in range(nt): J[k,oY+j]=C[i][j]
        if i in xi: J[k,xi.index(i)]=-sum(y[j]*t[j]*S[i][j] for j in range(nt))
        J[k,e2]=-1; k+=1
    for a,i in enumerate(xi):                            # G'(x_i)=0
        f[k]=-sum(y[j]*t[j]*S[i][j] for j in range(nt))
        for b,j in enumerate(ti): J[k,oT+b]=-y[j]*(S[i][j]+x[i]*t[j]*C[i][j])
        for j in range(nt): J[k,oY+j]=-t[j]*S[i][j]
        J[k,a]=-sum(y[j]*t[j]**2*C[i][j] for j in range(nt)); k+=1
    f[k]=sum(p)-1
    for i in range(nx): J[k,oP+i]=1
    k+=1; f[k]=sum(s*v for s,v in zip(sg,y))-1
    for j in range(nt): J[k,oY+j]=sg[j]
    d=lu_solve(J,-f)
    for a,i in enumerate(xi): x[i]+=d[a]
    for i in range(nx): p[i]+=d[oP+i]
    for b,j in enumerate(ti): t[j]+=d[oT+b]
    for j in range(nt): y[j]+=d[oY+j]
    E1+=d[e1]; E2+=d[e2]; s=max(abs(v) for v in d)
    if s<mpf(10)**-45: break
ch=mp.cosh(mp.acosh(2)*r); print(c['r'],'atoms',nx,'contacts',nt,'steps',it,'last step',mp.nstr(s,3),'C',mp.nstr(E1*ch,16),mp.nstr(E2*ch,16),'min p',mp.nstr(min(p),3))
n30=lambda v:mp.nstr(v,36)
eps=mpf(10)**-33
json.dump(dict(r=c['r'],x=[n30(v) for v in x],p=[n30(v) for v in p],t=[n30(min(max(v,L+eps),U-eps)) for v in t],y=[n30(v) for v in y]),open(sys.argv[2],'w'))
E
python3 - <<'E'
s=open('verify.py').read()
i=s.index("def class_positive(g):"); j=s.index("def lmul(A,B):")
s=s[:i]+'''def pmul(a,b):
    r=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for k,y in enumerate(b): r[i+k]+=x*y
    return r
def ppow(a,n):
    r=[Fr(1)]
    for _ in range(n): r=pmul(r,a)
    return r
def class_positive(g):
    """Exact. s=(2x-1)/(1-x^2) gives sqrt(1+s+s^2)=(1-x+x^2)/(1-x^2), and s in [0,1] is x in [1/2,sqrt3-1].
    The numerator polynomial in x is shown positive on [1/2,7321/10000] by Bernstein coefficients with bisection."""
    from math import comb
    l,u=Fr(1,2),Fr(7321,10000); worst=None
    for A,B in g:
        d=len(A)-1; tot=[Fr(0)]*(2*d+3)
        for n in range(d+1):
            base=pmul(ppow([Fr(-1),Fr(2)],n),ppow([Fr(1),Fr(0),Fr(-1)],d-n))
            for co,fac in ((A[n],[Fr(1),Fr(0),Fr(-1)]),(B[n],[Fr(1),Fr(-1),Fr(1)])):
                if co:
                    for i,x in enumerate(pmul(base,fac)): tot[i]+=co*x
        N=len(tot)-1; q=[Fr(0)]*(N+1)                      # shift to x=l+(u-l)y
        for i,x in enumerate(tot):
            for k in range(i+1): q[k]+=x*comb(i,k)*l**(i-k)*(u-l)**k
        b=[sum(Fr(comb(i,k),comb(N,k))*q[k] for k in range(i+1)) for i in range(N+1)]; st=[(b,0)]
        while st:
            b,dp=st.pop()
            if min(b[0],b[-1])<=0 or dp>30: return False,float(min(b[0],b[-1]))
            if min(b)>0: worst=float(min(b)) if worst is None else min(worst,float(min(b))); continue
            L_,R_=[b[0]],[b[-1]]; w=b
            while len(w)>1: w=[(x+y)/2 for x,y in zip(w,w[1:])]; L_.append(w[0]); R_.append(w[-1])
            st+=[(L_,dp+1),(R_[::-1],dp+1)]
    return True,worst
'''+s[j:]
k=s.index("def poly_iv"); k2=s.index("def classes("); s=s[:k]+s[k2:]
open('verify.py','w').write(s)
s=open('src/pack_certs.py').read().replace("runs/cert_%s.json","runs/pol_%s.json"); s=s[:s.index("for c in out['finite']")]+s[s.index("json.dump(out,"):]
open('src/pack_certs.py','w').write(s)
E
for r in 3.5 6.5 10.5 13.5 15.5 6.25 10.25 6.75 10.75; do timeout 100 python3 -I src/polish.py runs/cert_$r.json runs/pol_$r.json 2>&1 | tail -1 & done; wait
python3 -I src/pack_certs.py . 1/1000
timeout 100 python3 -I -c "
import runpy,sys; g=runpy.run_path('verify.py',run_name='x'); g['claim4']()" 2>&1 | tail
````

### TOOL RESULT  2026-12-29T18:52:03

````
3.5 atoms 3 contacts 4 steps 4 last step 5.04e-61 C 1.23463433178531 1.23463433178531 min p 0.2
[1]   Done                    timeout 100 python3 -I src/polish.py runs/cert_$r.json runs/pol_$r.json 2>&1 | tail -1
6.5 atoms 4 contacts 7 steps 4 last step 2.28e-57 C 1.215940434579091 1.215940434579091 min p 0.0313
[2]   Done                    timeout 100 python3 -I src/polish.py runs/cert_$r.json runs/pol_$r.json 2>&1 | tail -1
6.75 atoms 4 contacts 7 steps 4 last step 1.04e-59 C 1.178767584273527 1.178767584273527 min p 0.0274
6.25 atoms 4 contacts 7 steps 4 last step 6.77e-54 C 1.130064607367526 1.130064607367526 min p 0.0378
10.75 atoms 6 contacts 11 steps 4 last step 6.42e-52 C 1.174477300617866 1.174477300617866 min p 0.00227
10.5 atoms 6 contacts 11 steps 4 last step 1.26e-48 C 1.207234075391444 1.207234075391444 min p 0.00259
[3]   Done                    timeout 100 python3 -I src/polish.py runs/cert_$r.json runs/pol_$r.json 2>&1 | tail -1
[6]   Done                    timeout 100 python3 -I src/polish.py runs/cert_$r.json runs/pol_$r.json 2>&1 | tail -1
[8]-  Done                    timeout 100 python3 -I src/polish.py runs/cert_$r.json runs/pol_$r.json 2>&1 | tail -1
[9]+  Done                    timeout 100 python3 -I src/polish.py runs/cert_$r.json runs/pol_$r.json 2>&1 | tail -1
10.25 atoms 6 contacts 11 steps 5 last step 1.83e-57 C 1.123529428982961 1.123529428982961 min p 0.00313
13.5 atoms 8 contacts 14 steps 5 last step 8.5e-56 C 1.204068004180469 1.204068004180469 min p 0.0004
[4]   Done                    timeout 100 python3 -I src/polish.py runs/cert_$r.json runs/pol_$r.json 2>&1 | tail -1
[7]+  Done                    timeout 100 python3 -I src/polish.py runs/cert_$r.json runs/pol_$r.json 2>&1 | tail -1
15.5 atoms 9 contacts 16 steps 5 last step 9.38e-48 C 1.202634698103483 1.202634698103483 min p 0.000115
[5]+  Done                    timeout 100 python3 -I src/polish.py runs/cert_$r.json runs/pol_$r.json 2>&1 | tail -1
   class functions positive on [0,1]: False smallest lower bound -8.736917768876786e-07   sup|R| certified: False
   N=60: 1033 atoms, all weights positive (exact): False, radius 129/2, C(64.5) <= 1.21
   negative control (one coefficient changed) rejected: True
CLAIM 4: FAIL  limsup C_n <= 1.21 by one explicit family of screens (interval and exact arithmetic, large N by Lemma 9), and C(64.5) <= 1.2101 exactly.  [0s]
````

### TOOL CALL Bash  2026-12-29T18:52:18

````
command:
cd /WORK/PC-9014034/out; python3 - <<'E'
s=open('src/family_lp.py').read()
s=s.replace("M=cls[j]; k=np.abs(M).max(1,keepdims=True); rows.append(-M/k); b.append(np.zeros(len(v)))","M=cls[j]; k=np.abs(M).max(1,keepdims=True); rows.append(-M/k); b.append(-mar/k[:,0])   # margin mar in absolute size")
s=s.replace("nu=int(40*D)","mar=float(sys.argv[4]); nu=int(40*D)").replace("sc=float(sys.argv[4]) if len(sys.argv)>4 else 1e3\n","").replace("A_ub=A*sc/ sc","A_ub=A").replace("time_limit=45)","time_limit=50,primal_feasibility_tolerance=1e-9)")
open('src/family_lp.py','w').write(s)
s=open('src/pack_certs.py').read().replace("o+'/runs/fam_4.5_.125.json'","sys.argv[3]").replace("'D':'9/2','step':'1/8'","'D':str(Fr(fam['D'])),'step':str(Fr(fam['step']))")
open('src/pack_certs.py','w').write(s)
s=open('verify.py').read()
s=s.replace("*9/2));","*D.numerator/D.denominator));").replace("rr=I(129)/2","rr=I(int(2*(N+D)))/2").replace("top==Fr(129,2)","top==N+D")
import re
P={'3.5':'1.23463433','6.5':'1.21594043','10.5':'1.20723407','13.5':'1.20406800','15.5':'1.20263469','6.25':'1.13006460','10.25':'1.12352942','6.75':'1.17876758','10.75':'1.17447730'}
from decimal import Decimal
i=s.index("PRINTED={"); j=s.index("def finite(")
s=s[:i]+"PRINTED="+repr({k:(v,str(Decimal(v)+Decimal('1e-8'))) for k,v in P.items()}).replace("), '6.25'","),\n '6.25'")+"\n"+s[j:]
s=s.replace("if dp>=9","if dp>=16")
open('verify.py','w').write(s)
E
grep -n "PRINTED=" verify.py | cut -c1-200
PY=/TOOLS/python3; export OMP_NUM_THREADS=1
for c in "3.5 .125 1e-3" "4.5 .125 1e-3" "4.5 .125 1e-2" "3.5 .125 1e-4" "4.5 .25 1e-3" "3.5 .0625 1e-3" "4 .125 1e-3"; do set -- $c; timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1 & done
timeout 100 python3 -I -c "
import runpy,sys; g=runpy.run_path('verify.py',run_name='x'); g['claim5']()" 2>&1 | tail -12; wait
````

### TOOL RESULT  2026-12-29T18:52:22

````
220:PRINTED={'3.5': ('1.23463433', '1.23463434'), '6.5': ('1.21594043', '1.21594044'), '10.5': ('1.20723407', '1.20723408'), '13.5': ('1.20406800', '1.20406801'), '15.5': ('1.20263469', '1.20263470'),
D 4.5 step 0.25 vars 34 bound 1.2179271647947119 max|coef| 306410.84618052817 Optimization terminated successfully. (H
D 3.5 step 0.125 vars 50 bound 1.2162340253056294 max|coef| 3131.6973073468625 Optimization terminated successfully. (H
D 3.5 step 0.125 vars 50 bound 1.2165118631194771 max|coef| 3122.2422231458163 Optimization terminated successfully. (H
D 4.0 step 0.125 vars 58 bound 1.0003244874909643 max|coef| 53.07860430201447 Optimization terminated successfully. (H
D 3.5 step 0.0625 vars 98 bound 1.2148969334542479 max|coef| 3459.791874282875 Optimization terminated successfully. (H
D 4.5 step 0.125 vars 66 bound 1.2091479216244694 max|coef| 273611.7929514576 Optimization terminated successfully. (H
D 4.5 step 0.125 vars 66 bound 1.2104097923721893 max|coef| 268794.57127108955 Optimization terminated successfully. (H
   r=3.5: C(r) in [1.23463433, 1.23463434]  dual True primal True
   r=6.5: C(r) in [1.21594043, 1.21594044]  dual True primal True
   r=10.5: C(r) in [1.20723407, 1.20723408]  dual True primal True
   r=13.5: C(r) in [1.20406800, 1.20406801]  dual True primal True
   r=15.5: C(r) in [1.20263469, 1.20263470]  dual True primal True
   r=6.25: C(r) in [1.13006460, 1.13006461]  dual True primal True
   r=10.25: C(r) in [1.12352942, 1.12352943]  dual True primal True
   r=6.75: C(r) in [1.17876758, 1.17876759]  dual True primal True
   r=10.75: C(r) in [1.17447730, 1.17447731]  dual True primal True
   negative control (one atom and one band point moved by 0.01): (False, False)
CLAIM 5: PASS  two-sided certificates for nine radii (Taylor bounds with remainder).  [4s]
[1]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[2]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[3]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[4]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[5]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[6]-  Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[7]+  Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
````

### TOOL CALL Bash  2026-12-29T18:52:26

````
command:
cd /WORK/PC-9014034/out; python3 -I src/pack_certs.py . 1/1000000 runs/famm_4.5_.125_1e-3.json; timeout 110 python3 -I -c "
import runpy,sys; g=runpy.run_path('verify.py',run_name='x'); g['claim4']()" 2>&1 | tail; ls -la certificates.json; rm -f runs/fam_*.json; ls runs; python3 -I /TOOLS/list_issues.py PC-9014034 | head -3; date -u
````

### TOOL RESULT  2026-12-29T18:52:28

````
class functions positive on [0,1]: False smallest lower bound -6.2501932444412325e-06   sup|R| certified: True
   N=60: 1033 atoms, all weights positive (exact): False, radius 129/2, C(64.5) <= 1.21
   negative control (one coefficient changed) rejected: True
CLAIM 4: FAIL  limsup C_n <= 1.21 by one explicit family of screens (interval and exact arithmetic, large N by Lemma 9), and C(64.5) <= 1.2101 exactly.  [0s]
-rw-rw-r-- 1 user user 13233 Dec 29 18:52 certificates.json
cert_10.25.json
cert_10.5.json
cert_10.75.json
cert_13.5.json
cert_15.5.json
cert_3.5.json
cert_6.25.json
cert_6.5.json
cert_6.75.json
famm_3.5_.0625_1e-3.json
famm_3.5_.125_1e-3.json
famm_3.5_.125_1e-4.json
famm_4.5_.125_1e-2.json
famm_4.5_.125_1e-3.json
famm_4.5_.25_1e-3.json
famm_4_.125_1e-3.json
green_test.txt
lp_scan.txt
pol_10.25.json
pol_10.5.json
pol_10.75.json
pol_13.5.json
pol_15.5.json
pol_3.5.json
pol_6.25.json
pol_6.5.json
pol_6.75.json
0 issue(s) name PC-9014034
Tue Dec 29 18:52:28 UTC 2026
````

### TOOL CALL Bash  2026-12-29T18:52:33

````
command:
cd /WORK/PC-9014034/out; sed -i 's/Fr(7321,10000)/Fr(73205081,10**8)/; s#7321/10000#0.73205081#' verify.py; for f in "famm_4.5_.125_1e-3.json 1/1000000" "famm_4.5_.125_1e-2.json 1/1000000" "famm_3.5_.125_1e-3.json 1/1000000"; do set -- $f; mkdir -p ../probe/$1; cp verify.py ../probe/$1/; ln -sfn $PWD/runs ../probe/$1/runs; python3 -I src/pack_certs.py ../probe/$1 $2 runs/$1; echo $f; timeout 110 python3 -I -c "
import runpy,sys; g=runpy.run_path(sys.argv[1],run_name='x'); g['claim4']()" ../probe/$1/verify.py 2>&1 | cut -c1-200; done
````

### TOOL RESULT  2026-12-29T18:52:35

````
famm_4.5_.125_1e-3.json 1/1000000
   class functions positive on [0,1]: False smallest lower bound -5.282812489668107e-06   sup|R| certified: True
   N=60: 1033 atoms, all weights positive (exact): False, radius 129/2, C(64.5) <= 1.21
   negative control (one coefficient changed) rejected: True
CLAIM 4: FAIL  limsup C_n <= 1.21 by one explicit family of screens (interval and exact arithmetic, large N by Lemma 9), and C(64.5) <= 1.2101 exactly.  [0s]
famm_4.5_.125_1e-2.json 1/1000000
   class functions positive on [0,1]: True smallest lower bound 3.5942060394691654e-06   sup|R| certified: False
   N=60: 1033 atoms, all weights positive (exact): False, radius 129/2, C(64.5) <= 1.21
   negative control (one coefficient changed) rejected: False
CLAIM 4: FAIL  limsup C_n <= 1.21 by one explicit family of screens (interval and exact arithmetic, large N by Lemma 9), and C(64.5) <= 1.2101 exactly.  [0s]
famm_3.5_.125_1e-3.json 1/1000000
   class functions positive on [0,1]: True smallest lower bound 4.167215014719849e-06   sup|R| certified: False
   N=60: 1017 atoms, all weights positive (exact): False, radius 127/2, C(64.5) <= 1.21
   negative control (one coefficient changed) rejected: False
CLAIM 4: FAIL  limsup C_n <= 1.21 by one explicit family of screens (interval and exact arithmetic, large N by Lemma 9), and C(64.5) <= 1.2101 exactly.  [0s]
````

### TOOL CALL Bash  2026-12-29T18:52:48

````
command:
cd /WORK/PC-9014034/out; PY=/TOOLS/python3; export OMP_NUM_THREADS=1
for c in "4.5 .125 3e-3" "4.5 .125 2e-3" "2.5 .25 0.05" "2.5 .25 0.01" "2.5 .125 0.02" "2.5 .5 0.05" "3.5 .25 0.05" "3.5 .125 0.03"; do set -- $c; timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1 & done; wait
cat > ../probe/posN.py <<'E'
import sys,json,runpy
from fractions import Fraction as Fr
g=runpy.run_path(sys.argv[1],run_name='x'); lmul=g['lmul']
fam=json.load(open(sys.argv[2])); D,st=Fr(fam['D']),Fr(fam['step']); den=10**7
p=[Fr(round(v*den),den) for v in fam['p']]; q=[Fr(round(v*den),den) for v in fam['q']]
print(sys.argv[2],g['class_positive'](g['classes'](p,q,D,st)))
z={1:1,-1:1}; T=[{0:1},dict(z)]; U=[{0:1},{1:2,-1:2}]; y2={2:1,0:1,-2:1}; h=int(1/st)
cosd=lambda c:{s*i:(x/2 if i else x) for i,x in enumerate(c) for s in ((1,-1) if i else (1,))}
blow=lambda A:{i*h:c for i,c in A.items()}
for k in range(2,241):
    for L in (T,U):
        n={i:2*c for i,c in lmul(z,L[k-1]).items()}
        for i,c in L[k-2].items(): n[i]=n.get(i,0)-c
        L.append(n)
for N in (30,60,120,240):
    F=lmul(cosd(p),blow(T[N]))
    for i,c in lmul(cosd(q),blow(lmul(y2,U[N-1]))).items(): F[i]=F.get(i,0)+c
    neg=[float(i*st) for i,c in F.items() if c<0 and i>=0]; print(N,len(neg),min(neg,default=0),max(neg,default=0),flush=True)
E
for f in runs/famm_2.5*.json runs/famm_3.5_.25_0.05.json runs/famm_3.5_.125_0.03.json; do timeout 55 python3 -I ../probe/posN.py $PWD/verify.py $f & done 2>/dev/null; wait
````

### TOOL RESULT  2026-12-29T18:52:50

````
D 2.5 step 0.5 vars 10 bound 1.2811129229231104 max|coef| 35.17740653798824 Optimization terminated successfully. (H
D 2.5 step 0.25 vars 18 bound 1.2587133640449388 max|coef| 53.95924974903643 Optimization terminated successfully. (H
D 2.5 step 0.25 vars 18 bound 1.2452620002345618 max|coef| 56.25168766752164 Optimization terminated successfully. (H
D 2.5 step 0.125 vars 34 bound 1.2473845034742355 max|coef| 58.81354184776888 Optimization terminated successfully. (H
D 3.5 step 0.25 vars 26 bound 1.2290569717553577 max|coef| 3315.311322382865 Optimization terminated successfully. (H
D 3.5 step 0.125 vars 50 bound 1.2256020982719604 max|coef| 2971.079845262846 Optimization terminated successfully. (H
D 4.5 step 0.125 vars 66 bound 1.2092880098818442 max|coef| 272747.9844910269 Optimization terminated successfully. (H
D 4.5 step 0.125 vars 66 bound 1.2094283572852131 max|coef| 271895.02669447736 Optimization terminated successfully. (H
[1]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[2]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[3]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[4]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[5]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[6]   Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[7]-  Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
[8]+  Done                    timeout 58 $PY -I src/family_lp.py $1 $2 runs/famm_$1_$2_$3.json $3 2>&1 | tail -1
runs/famm_2.5_.5_0.05.json (True, 0.0026072584801813794)
30 0 0 0
60 0 0 0
runs/famm_2.5_.25_0.05.json (True, 0.001160361863683967)
30 0 0 0
runs/famm_2.5_.25_0.01.json (True, 0.00022982426763975124)
30 5 0.25 29.25
120 0 0 0
60 0 0 0
60 0 0 0
runs/famm_3.5_.25_0.05.json (True, 0.0005472063501450777)
30 10 4.5 28.0
runs/famm_2.5_.125_0.02.json (True, 0.00018212774965487894)
30 4 7.5 27.375
240 0 0 0
60 10 14.5 56.0
120 0 0 0
120 0 0 0
60 0 0 0
runs/famm_3.5_.125_0.03.json (True, 0.000254858416617628)
30 11 2.5 30.0
120 4 100.0 106.0
240 0 0 0
240 0 0 0
60 13 8.5 58.0
120 0 0 0
240 4 202.0 208.0
120 7 28.5 112.0
240 0 0 0
[1]   Done                    timeout 55 python3 -I ../probe/posN.py $PWD/verify.py $f
[2]   Done                    timeout 55 python3 -I ../probe/posN.py $PWD/verify.py $f
[3]   Done                    timeout 55 python3 -I ../probe/posN.py $PWD/verify.py $f
[4]   Done                    timeout 55 python3 -I ../probe/posN.py $PWD/verify.py $f
[5]-  Done                    timeout 55 python3 -I ../probe/posN.py $PWD/verify.py $f
240 4 214.0 220.0
[6]+  Done                    timeout 55 python3 -I ../probe/posN.py $PWD/verify.py $f
````

### TOOL CALL Bash  2026-12-29T18:53:07

````
command:
cd /WORK/PC-9014034/out; python3 - <<'E'
s=open('src/pack_certs.py').read()
open('src/pack_certs.py','w').write('''"""Collect the certificates into certificates.json. usage: pack_certs.py OUTDIR"""
import json,sys
from fractions import Fraction as Fr
o=sys.argv[1]; den=10**7
def fam(f):
    d=json.load(open(o+'/runs/'+f)); r=lambda v:str(Fr(round(v*den),den))
    return dict(D=str(Fr(d['D'])),step=str(Fr(d['step'])),p=[r(v) for v in d['p']],q=[r(v) for v in d['q']])
out={'family':fam('famm_4.5_.125_2e-3.json'),'family_small':fam('famm_2.5_.25_0.01.json'),
 'finite':[json.load(open(o+'/runs/pol_%s.json'%r)) for r in ('3.5','6.5','10.5','13.5','15.5','6.25','10.25','6.75','10.75')]}
json.dump(out,open(o+'/certificates.json','w'),indent=0)
''')
s=open('verify.py').read()
i=s.index("def claim4():"); j=s.index("def claim3():")
s=s[:i]+'''def family(key,bound):
    """returns data, exact positivity of all class functions, certified sup|R| e^{aD}/R(0) <= bound, level S"""
    fam=CERT[key]; D,st=Fr(fam['D']),Fr(fam['step']); p=[Fr(x) for x in fam['p']]; q=[Fr(x) for x in fam['q']]
    pos,worst=class_positive(classes(p,q,D,st))
    P={i*st:c for i,c in enumerate(p)}; Q={i*st:c for i,c in enumerate(q)}; G=mulcos(P,P)
    for f,c in mulcos(mulcos(Q,Q),{Fr(0):Fr(1),Fr(2):Fr(2)}).items(): G[f]=G.get(f,0)-c      # P^2-Q^2(4cos^2u-1)
    fr=[mpf(f.numerator)/f.denominator for f in G]; co=[mpf(c.numerator)/c.denominator for c in G.values()]
    q3=iv.sqrt(I(3)); fi=lambda x:iv.mpf(x.numerator)/x.denominator
    S=lo(I(bound)*(fi(sum(p))+q3*fi(sum(q)))*iv.exp(-iv.log(2+q3)*fi(D)))
    sup=S>0 and cos_max(fr,co,B_LO,B_HI,S*S*(1-mpf(10)**-30),mpf('0.004'))
    print('   %s: D=%s step=%s, class functions positive on [0,1] (exact): %s (smallest Bernstein coefficient %.1e), bound %s certified: %s'%(key,D,st,pos,worst,bound,sup))
    return p,q,D,st,pos and sup,S
def claim4():
    p,q,D,st,good,_=family('family','1.21')
    g=classes(p,q,D,st); bad=list(p); bad[-1]-=2*(g[0][0][0]+g[0][1][0]+1)                 # makes one edge weight negative
    neg=not class_positive(classes(bad,q,D,st))[0]
    p,q,D,st,good2,S=family('family_small','1.2455')
    N=60; z={1:1,-1:1}; T=[{0:1},dict(z)]; U=[{0:1},{1:2,-1:2}]                             # Laurent form of T_k, U_k at 2cos u
    for k in range(2,N+1):
        for L_ in (T,U):
            n={i:2*c for i,c in lmul(z,L_[k-1]).items()}
            for i,c in L_[k-2].items(): n[i]=n.get(i,0)-c
            L_.append(n)
    y2={2:1,0:1,-2:1}; h8=int(1/st)
    cosd=lambda c:{s*i:(x/2 if i else x) for i,x in enumerate(c) for s in ((1,-1) if i else (1,))}
    blow=lambda A:{i*h8:c for i,c in A.items()}
    F=lmul(cosd(p),blow(T[N]))
    for i,c in lmul(cosd(q),blow(lmul(y2,U[N-1]))).items(): F[i]=F.get(i,0)+c
    F={i:c for i,c in F.items() if c}; mn=min(F.values()); tot=sum(F.values()); top=max(F)*st
    al=iv.log(2+iv.sqrt(I(3))); rr=I(int(2*(N+D)))/2
    Cb=hi((iv.exp(al*rr)+iv.exp(-al*rr))/2*iv.mpf(S)/(iv.mpf(tot.numerator)/tot.denominator)); fin=mn>0 and top==N+D and Cb<=mpf('1.2456')
    print('   small family at N=60: %d atoms, all weights positive (exact): %s, radius %s, C(62.5) <= %s'%(len(F),mn>0,top,mp.nstr(Cb,8)))
    print('   negative control (one edge weight made negative) rejected:',neg)
    say(4,good and good2 and fin and neg,'limsup C_n <= 1.21 from one explicit family of screens (its two hypotheses are checked rigorously, large N rests on Lemma 9 in proof.md), and C(62.5) <= 1.2456 from one explicit measure.')
'''+s[j:]
open('verify.py','w').write(s)
E
python3 -I src/pack_certs.py .; rm runs/famm_3.5* runs/famm_4.5_.25* runs/famm_4.5_.125_1e* runs/famm_4.5_.125_3e* runs/famm_2.5_.5* runs/famm_2.5_.125* runs/famm_2.5_.25_0.05.json; time python3 -I verify.py > check_output.txt; cut -c1-250 check_output.txt | tail -42; du -sh .
````

### TOOL RESULT  2026-12-29T18:53:13

````
real	0m5.943s
user	0m5.892s
sys	0m0.048s
python 3.12.9 numpy 2.3.4 mpmath 1.4.1
   rho=2/4: computed [1.1929107827472235051258227, 1.1929107827472235051258228], printed [1.19291078274722350512582, 1.19291078274722350512583] True
   rho=1/4: computed [1.1129671214765538047415485, 1.1129671214765538047415485], printed [1.11296712147655, 1.11296712147656] True
   rho=3/4: computed [1.167050449494880140480354, 1.167050449494880140480354], printed [1.16705044949488, 1.16705044949489] True
   second formula (quadrature, not an enclosure): 1.19291078274722350512582  negative control (value above 1.1929107828 rejected): True
CLAIM 1: PASS  interval enclosure of exp(phi(pi rho/2)) for rho=1/4,1/2,3/4 as printed. That this is the limit is proved in proof.md.  [1s]
   400 random points: min(A_right-phi)=2.85e-05, min(A_left-phi)=8.01e-02, max second difference of phi=-2.04e-06
   explicit measure, r=3.5: f(0)=3.91621, sum of costs=3.91814. Charge=0.49954, r mod 1=0.5
   negative control (defect term with the wrong sign): residual 0.895 instead of 0.00193
CLAIM 2: PASS  floating point test of the inequalities and identities behind liminf C >= exp(phi). The bound itself is proved in proof.md.  [1s]
   200000 random points: min slack of the Lambda bound -3.56e-15, negative control (a bound that is too strong) slack -6.00
CLAIM 3: PASS  floating point test of Lemma 8 and exact test of coefficient signs at N=40. limsup C <= exp(phi) is proved in proof.md (Bishop-Mergelyan and Royden theorems cited).  [1s]
   family: D=9/2 step=1/8, class functions positive on [0,1] (exact): False (smallest Bernstein coefficient -3.7e-06), bound 1.21 certified: True
   family_small: D=5/2 step=1/4, class functions positive on [0,1] (exact): True (smallest Bernstein coefficient 2.3e-04), bound 1.2455 certified: True
   small family at N=60: 501 atoms, all weights positive (exact): True, radius 125/2, C(62.5) <= 1.2455
   negative control (one edge weight made negative) rejected: True
CLAIM 4: FAIL  limsup C_n <= 1.21 from one explicit family of screens (its two hypotheses are checked rigorously, large N rests on Lemma 9 in proof.md), and C(62.5) <= 1.2456 from one explicit measure.  [2s]
   r=3.5: C(r) in [1.23463433, 1.23463434]  dual True primal True
   r=6.5: C(r) in [1.21594043, 1.21594044]  dual True primal True
   r=10.5: C(r) in [1.20723407, 1.20723408]  dual True primal True
   r=13.5: C(r) in [1.20406800, 1.20406801]  dual True primal True
   r=15.5: C(r) in [1.20263469, 1.20263470]  dual True primal True
   r=6.25: C(r) in [1.13006460, 1.13006461]  dual True primal True
   r=10.25: C(r) in [1.12352942, 1.12352943]  dual True primal True
   r=6.75: C(r) in [1.17876758, 1.17876759]  dual True primal True
   r=10.75: C(r) in [1.17447730, 1.17447731]  dual True primal True
   negative control (one atom and one band point moved by 0.01): (False, False)
CLAIM 5: PASS  two-sided certificates for nine radii (Taylor bounds with remainder).  [6s]
SOME CLAIM FAILED
184K	.
````

### TOOL CALL Bash  2026-12-29T18:53:19

````
command:
cd /WORK/PC-9014034/out; sed -i 's/np.linspace(0,5,251)/np.linspace(0,5,601)/' src/family_lp.py; PY=/TOOLS/python3; export OMP_NUM_THREADS=1
for mar in 2e-3 3e-3 4e-3 6e-3; do timeout 58 $PY -I src/family_lp.py 4.5 .125 runs/famm_4.5_.125_$mar.json $mar 2>&1 | tail -1 & done; wait
for mar in 2e-3 3e-3 4e-3 6e-3; do sed "s/125_2e-3/125_$mar/" src/pack_certs.py > ../probe/pk.py; python3 -I ../probe/pk.py .; echo $mar; python3 -I -c "
import runpy,sys; g=runpy.run_path('verify.py',run_name='x'); print(g['family']('family','1.21')[4])"; done
````

### TOOL RESULT  2026-12-29T18:53:24

````
D 4.5 step 0.125 vars 66 bound 1.2095679553907717 max|coef| 271816.2185491653 Optimization terminated successfully. (H
D 4.5 step 0.125 vars 66 bound 1.20942821813474 max|coef| 271805.0131667057 Optimization terminated successfully. (H
D 4.5 step 0.125 vars 66 bound 1.2098478160656696 max|coef| 271837.8101572259 Optimization terminated successfully. (H
D 4.5 step 0.125 vars 66 bound 1.2092891715799314 max|coef| 271718.02313096554 Optimization terminated successfully. (H
[1]   Done                    timeout 58 $PY -I src/family_lp.py 4.5 .125 runs/famm_4.5_.125_$mar.json $mar 2>&1 | tail -1
[2]   Done                    timeout 58 $PY -I src/family_lp.py 4.5 .125 runs/famm_4.5_.125_$mar.json $mar 2>&1 | tail -1
[3]-  Done                    timeout 58 $PY -I src/family_lp.py 4.5 .125 runs/famm_4.5_.125_$mar.json $mar 2>&1 | tail -1
[4]+  Done                    timeout 58 $PY -I src/family_lp.py 4.5 .125 runs/famm_4.5_.125_$mar.json $mar 2>&1 | tail -1
2e-3
   family: D=9/2 step=1/8, class functions positive on [0,1] (exact): True (smallest Bernstein coefficient 6.3e-06), bound 1.21 certified: True
True
3e-3
   family: D=9/2 step=1/8, class functions positive on [0,1] (exact): True (smallest Bernstein coefficient 9.4e-07), bound 1.21 certified: True
True
4e-3
   family: D=9/2 step=1/8, class functions positive on [0,1] (exact): True (smallest Bernstein coefficient 1.0e-05), bound 1.21 certified: True
True
6e-3
   family: D=9/2 step=1/8, class functions positive on [0,1] (exact): True (smallest Bernstein coefficient 2.9e-05), bound 1.21 certified: True
True
````

### TOOL CALL Bash  2026-12-29T18:55:25

````
command:
cd /WORK/PC-9014034/out; for f in 2e-3 3e-3 4e-3; do rm runs/famm_4.5_.125_$f.json; done; sed -i 's/125_2e-3/125_6e-3/' src/pack_certs.py; python3 -I src/pack_certs.py .; ls runs | head -30; cat sources.md | cut -c1-400; T=/TOOLS; (timeout 50 python3 -I $T/list_citing.py 1802.03924 --grep Dolph,antenna,"positive definite",exponential 2>&1 | cut -c1-200 | tail -8) & (timeout 50 python3 -I $T/list_citing.py 2008.09669 --grep positive,array,Dolph,exponential 2>&1 | cut -c1-200 | tail -8) & (timeout 50 python3 -I $T/list_citing.py astro-ph/0507349 --grep Chebyshev,optimal,extremal,sidelobe 2>&1 | cut -c1-200 | tail -8) & wait; python3 -c "
import json;d=json.load(open('../input/problem.json'));print({k:(str(v)[:700]) for k,v in d.items()})"
````

### TOOL CALL WebSearch  2026-12-29T18:55:26

````
query:
extremal problem positive definite entire function exponential type minimal sup norm on interval away from origin asymptotics non-integer length Dolph-Chebyshev continuous aperture limit constant

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:55:27

````
query:
thesis asymptotics optimal nonnegative antenna array weights sidelobe level noninteger aperture length Dolph-Chebyshev limit Szego-Widom

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:55:27

````
query:
Faraday screen depolarization minimal maximum probability measure characteristic function band [pi/3, 2pi/3] cosh(r arcosh 2) limit github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2026-12-29T18:56:15

````
cert_10.25.json
cert_10.5.json
cert_10.75.json
cert_13.5.json
cert_15.5.json
cert_3.5.json
cert_6.25.json
cert_6.5.json
cert_6.75.json
famm_2.5_.25_0.01.json
famm_4.5_.125_6e-3.json
famm_4_.125_1e-3.json
green_test.txt
lp_scan.txt
pol_10.25.json
pol_10.5.json
pol_10.75.json
pol_13.5.json
pol_15.5.json
pol_3.5.json
pol_6.25.json
pol_6.5.json
pol_6.75.json
# Sources opened

- Zhang and Cui, faraday-screen-bound, commit edd57a4. https://github.com/DelicateNorman/faraday-screen-bound/tree/edd57a4466b0c93449e92da73ef2e0fa22e9a3fb . Files proof.md (parts of sections 2 and 6), README.md, output.txt. Taken: definitions, known bounds, sixteen certified values of C_n.
- Christiansen, Simon, Zinchenko, Widom Factors and Szego-Widom Asymptotics, a Review. https://arxiv.org/abs/2112.06450 . Abstract and section headings only. Taken: closest known asymptotic theory. It concerns Chebyshev polynomials.
- J. J. Fuchs and B. Fuchs, Synthesis of optimal narrow beam low sidelobe linear array with constrained length, PIER B 25, 315-330 (2010). https://doi.org/10.2528/PIERB10070607 . Full text. Taken: Eqs. (3), (15), (18) and section 4, the equivalent array problem and the range of lengths left to numerics.
- Christiansen, Simon, Zinchenko, Asymptotics of Chebyshev Polynomials, V. Residual Polynomials. https://arxiv.org/abs/2008.09669 . Theorem 1.1 and nearby text. Taken: Szego-Widom asymptotics for residual polynomials, without positivity.
- Eichinger, Szego-Widom asymptotics of Chebyshev Polynomials on Circular Arcs. https://arxiv.org/abs/1607.07305 . Theorem 1.2 and part of section 2. Taken: the analogous result for integer degree on an arc.
- J. J. Fuchs, Synthese de diagramme de rayonnement, 2011. https://hal.science/hal-00628722 . Abstract only. Taken: it fixes the number of elements, not the length.
- M. D. Ramabulana, On Delsarte-type extremal problems for positive definite functions, thesis, Cape Town 2026. http://hdl.handle.net/11427/43653 . Abstract only. Taken: existence results, no asymptotics.
== public issues that name 1802.03924: 0
== papers that cite 1802.03924: 85, 0 with dolph/antenna/positive definite/exponential
[1]   Done                    ( timeout 50 python3 -I $T/list_citing.py 1802.03924 --grep Dolph,antenna,"positive definite",exponential 2>&1 | cut -c1-200 | tail -8 )
== public issues that name astro-ph/0507349: 0
== papers that cite astro-ph/0507349: 571, 0 with chebyshev/optimal/extremal/sidelobe
[2]-  Done                    ( timeout 50 python3 -I $T/list_citing.py 2008.09669 --grep positive,array,Dolph,exponential 2>&1 | cut -c1-200 | tail -8 )
[3]+  Done                    ( timeout 50 python3 -I $T/list_citing.py astro-ph/0507349 --grep Chebyshev,optimal,extremal,sidelobe 2>&1 | cut -c1-200 | tail -8 )
{'no': '9014034', 'id': 'PC-9014034', 'title': '[Newly posed problem] Does the normalized minimum polarization behind a bounded Faraday screen converge at half-integer depths?', 'type': 'pending proposal', 'proposal_issue': '14034', 'note': 'Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.', 'statement': '### Origin\n\nNewly posed from my own research\n\n### Field\n\nAstrophysics. Radio polarimetry and depolarization by a foreground Faraday screen.\n\n### Statement\n\nAn unresolved source has a common intrinsic linear polarization angle and the same polarized spectral shape on every ray. A transparent external screen rotates each ray by $\\phi\\lambda^2$, with no emission, absorption or conversion. Observe all squared wavelengths $s\\le\\lambda^2\\le2s$, $s>0$, with negligible channel width.\n\nPut $L=\\pi/3$, $u=L\\lambda^2/s$ and $x=2s(\\phi-\\phi_0)/L$, where the common depth $\\phi_0$ changes only the phase. Allow any polarized-brightness probability measure $\\mu$ on $[-r,r]$. Define the minimum possible peak '}
````

### TOOL RESULT  2026-12-29T18:56:20

````
Web search results for query: "thesis asymptotics optimal nonnegative antenna array weights sidelobe level noninteger aperture length Dolph-Chebyshev limit Szego-Widom"

Links: [{"title":"Dolph-Chebyshev Weights","url":"https://www.antenna-theory.com/arrays/weights/dolph.php"},{"title":"zenodo.org","url":"https://zenodo.org/records/1280988/files/article.pdf"},{"title":"Bevelacqua Dissertation","url":"https://www.antenna-theory.com/Bevelacqua-Dissertation.pdf"},{"title":"www.ece.rutgers.edu","url":"https://www.ece.rutgers.edu/%7eorfanidi/ewa/ch23.pdf"},{"title":"## LECTURE 15: LINEAR ARRAYS - PART III","url":"https://www.ece.mcmaster.ca/faculty/nikolova/antenna_dload/current_lectures/L15_Arrays3.pdf"},{"title":"Pattern synthesis for arbitrary arrays using an adaptive array method","url":"https://www.academia.edu/48298198/Pattern_synthesis_for_arbitrary_arrays_using_an_adaptive_array_method"},{"title":"Optimized subarray amplitude tapers for array antennas","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5434576"},{"title":"Steepest descent controller for an adaptive antenna array","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4236158"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/13731853.pdf"},{"title":"Antenna Array Pattern Synthesis via Convex Optimization","url":"https://web.stanford.edu/%7eboyd/papers/ant-pat.html"}]

The search didn't turn up the specific thesis or any Szegő–Widom asymptotic analysis for nonnegative weights with noninteger aperture length. The results cover the classical background, so they're useful context but don't answer the asymptotic question directly.

- **Dolph's original result:** The minimax problem of minimizing the maximum sidelobe level for a prescribed beamwidth in a half-wavelength-spaced linear array was solved analytically by Dolph by identifying the array factor with Chebyshev polynomials. A practical description notes that the optimal sidelobe level for a given beamwidth occurs when the sidelobes are all equal in magnitude.
- **Gegenbauer generalization:** One paper reports that the Dolph-Chebyshev/van der Maas weights are a limiting case of the discrete/continuous Gegenbauer weights. This is the closest hit to the limiting-form question in your query, but it doesn't address Szegő–Widom asymptotics or nonnegativity constraints.
- **Convex and adaptive approaches:** Lebret and Boyd show that a variety of antenna array pattern synthesis problems can be expressed as convex optimization problems, which is a different route from closed-form asymptotics.

For the Szegő–Widom side, I'd suggest searching for Toeplitz or Szegő-type asymptotics applied to extremal problems on prolate or Chebyshev-type kernels, or for papers on nonnegative trigonometric polynomials with sidelobe constraints. Those are more likely to contain the noninteger-aperture result you're after.


````

### TOOL RESULT  2026-12-29T18:56:21

````
Web search results for query: "extremal problem positive definite entire function exponential type minimal sup norm on interval away from origin asymptotics non-integer length Dolph-Chebyshev continuous aperture limit constant"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1406.5456"},{"title":"Some extremal functions in Fourier analysis, II","url":"https://arxiv.org/pdf/0809.4050"},{"title":"Some extremal functions","url":"https://ar5iv.arxiv.org/html/0809.4050"},{"title":"Extremal functions in de Branges","url":"https://ar5iv.arxiv.org/html/1406.5456"},{"title":"# EXTREMAL FUNCTIONS IN DE BRANGES AND EUCLIDEAN SPACES","url":"https://www.ndsu.edu/pubweb/~littmann/research/De_Branges_V18.pdf"},{"title":"Mathematics > Classical Analysis and ODEs","url":"https://arxiv.org/abs/1801.05008v1"},{"title":"diposit.ub.edu","url":"https://diposit.ub.edu/dspace/bitstream/2445/215652/1/865950.pdf"},{"title":"Entire approximations for a class of truncated and odd functions","url":"https://ar5iv.arxiv.org/html/1309.1527"},{"title":"Sharp embeddings between weighted Paley-Wiener spaces","url":"https://arxiv.org/html/2304.06442v4"},{"title":"Gaussian Subordination for the Beurling-Selberg Extremal Problem","url":"https://ar5iv.labs.arxiv.org/html/1008.4969"}]

The search didn't find a source that addresses your exact problem. None of the results mention positive definite functions, sup-norm minimization on an interval away from the origin, non-integer length asymptotics, or a Dolph-Chebyshev continuous aperture limit. The closest hits are the general Beurling-Selberg-type literature on extremal entire functions of exponential type.

- **Carneiro and Littmann, "Extremal functions in de Branges and Euclidean spaces"** (ndsu.edu PDF, arXiv 1406.5456): this treats optimal majorants and minorants of exponential type using de Branges spaces. It is the most methodologically related result, but it works with L1 integral criteria, not sup norms.
- **Holt and Vaaler** (cited within the Carneiro–Littmann paper): this is the classic framework for extremal problems via de Branges spaces, applied to functions such as the signum function and Euclidean ball characteristic functions.
- **Brevig, Chirre, Ortega-Cerdà and Seip** (diposit.ub.edu PDF): this addresses extremal problems in Paley–Wiener spaces PW^p with p-norms, and includes asymptotics for the constant C_p as p varies. It is about L^p norms rather than sup norms, but its asymptotic analysis may be relevant.
- **Littmann and related work on Gaussian subordination** (arXiv 1008.4969): this gives extremal entire functions for majorizing and approximating Gaussians, which is a useful analogue but not the same problem.

For the specific combination you describe, I would try searches on "Dolph-Chebyshev" with "Beurling-Selberg" or "Fejér kernel," or on "Krein" or "Akhiezer" extremal problems for positive definite functions. I can run another search if you want.


````

### TOOL RESULT  2026-12-29T18:56:22

````
Web search results for query: "Faraday screen depolarization minimal maximum probability measure characteristic function band [pi/3, 2pi/3] cosh(r arcosh 2) limit github.io OR zenodo"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2602.22204"},{"title":"Recovering 3D Magnetic Turbulence from Single-Frequency Faraday Screens","url":"https://arxiv.org/html/2602.22204v1"},{"title":"Faraday screens associated with local molecular clouds","url":"https://arxiv.org/pdf/astro-ph/0409339"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1101.2631"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2602.22204"},{"title":"Modelling Faraday Screens in the Interstellar Medium","url":"https://arxiv.org/pdf/astro-ph/0403150"},{"title":"Faraday depolarization and induced circular polarization by multi-path propagation with application to FRBs","url":"https://ar5iv.labs.arxiv.org/html/2110.00028"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1504.00017"},{"title":"Stochastic Faraday Rotation","url":"https://arxiv.org/pdf/astro-ph/9805002"},{"title":"Broadband Radio Polarimetry and Faraday Rotation of 563 Extragalactic Radio Sources","url":"https://arxiv.org/pdf/1511.04080"}]

The search didn't turn up anything matching the mathematical content of your query. Nothing I found addresses a maximal-probability measure, a characteristic function on the band [π/3, 2π/3], or the cosh(r arcosh 2) expression, and I found no github.io or zenodo pages.

The results were astrophysics papers on Faraday depolarization:

- **Single-frequency Faraday screens (arXiv 2602.22204):** This recent paper uses polarization-direction spectra to recover turbulence statistics from a turbulent screen that induces Faraday rotation. It demonstrates that the SPD exhibits greater sensitivity to turbulence in the Faraday screen. It also gives a criterion to determine whether the SPD samples turbulence in the synchrotron-emitting region or in the Faraday screen.
- **Wolleben & Reich (astro-ph/0403150):** This paper models screen depolarization as linear in path length, with DP_0 the maximum intrinsic depolarization at r = 0.
- **Burn-type foreground screen (arXiv 1511.04080):** This paper gives the standard foreground-screen depolarization form, where depolarization results from a large number of unresolved cells in the telescope beam.

If your query comes from a math or probability context rather than astrophysics, a search using the distribution's name or the source paper's title would be more likely to succeed.


````

### TOOL CALL Bash  2026-12-29T18:56:26

````
command:
cd /WORK/PC-9014034; python3 -c "
import json;d=json.load(open('input/problem.json'));print(d['statement'][700:5200])"; cut -c1-500 input/proposal_comments.md | head -20; grep -n "tor\|T_N\|integer" dl/repo/proof.md | cut -c1-220 | head -20
````

### TOOL RESULT  2026-12-29T18:56:26

````
surviving fraction of linear polarization in this band by

$$
M(r)=\min_\mu\ \max_{L\le u\le 2L}
\left|\int_{-r}^r e^{iux}\,d\mu(x)\right|.
$$

Set $a=\operatorname{arcosh}2$, $r_n=n-1/2$ and $C_n=\cosh(a r_n)M(r_n)$ for positive integers $n$.

**Determine the limit of $C_n$ as $n\to\infty$, or prove that it does not exist.** A characterization yielding arbitrarily tight certified bounds on the limit would suffice.

### Best known result

The integer normalization is exact, $M(n)=1/\cosh(an)$. Fuchs and Fuchs (2010), Section 4.1 and Eq. (18), give a criterion for the optimality of equally spaced designs in an equivalent linear-array problem. Their Section 4.2 works through the four-element case. Our [seven-page note](https://github.com/DelicateNorman/faraday-screen-bound/blob/edd57a4466b0c93449e92da73ef2e0fa22e9a3fb/proof.pdf) gives an all-orders interpolation proof for the present band and proves uniqueness even among asymmetric measures at integer radii.

For half-integers we obtain

$$
C_n>1,\qquad
\liminf_{n\to\infty}\sqrt{2n-1}(C_n-1)
\ge \frac{(1-2/\pi)3^{1/4}}{4\sqrt\pi},
\qquad \limsup_{n\to\infty} C_n\le e^{(2L-a)/2}.
$$

### What has been tried

Symmetrizing the screen keeps the real part of the transform. We square that real transform and apply an odd-degree interpolation inequality to the sum of two independent depths. A positive remainder gives the stated correction. Its decay leaves open whether the limiting prefactor exceeds one. The equally spaced Dolph–Chebyshev construction giving the upper bound is strictly suboptimal for all sufficiently large half-integer radii.

Primal and dual certificates at sixteen indices give, for example, $C_{80}=1.194812618953699$ within $10^{-10}$. These finite bounds do not prove convergence.

### Why it matters

The minimum peak sets a detection guarantee for polarization through an unresolved screen of bounded Faraday depth. A limiting prefactor different from one would mean that interpolating the exact integer rule retains a finite relative error even for very broad depth distributions.

### How an answer can be checked

A proof could give screen laws and signed combinations of in-band cosines with matching asymptotic bounds after normalization. The absolute coefficient sum of a dual combination must be at most one and its lower bound must hold on the entire allowed depth interval. Distinct rigorously separated subsequences would also settle the question.

The [interval verifier](https://github.com/DelicateNorman/faraday-screen-bound/blob/edd57a4466b0c93449e92da73ef2e0fa22e9a3fb/certify.py) checks [candidate records](https://github.com/DelicateNorman/faraday-screen-bound/blob/edd57a4466b0c93449e92da73ef2e0fa22e9a3fb/data.jsonl) on both continua and rejects eight corrupted inputs. A [separate calculation](https://github.com/DelicateNorman/faraday-screen-bound/blob/edd57a4466b0c93449e92da73ef2e0fa22e9a3fb/crosscheck.py) uses hyperbolic quadrature to check the interpolation formula and high-precision complex exponentials at the proposed contacts.

### Sources

Brentjens and de Bruyn, [astro-ph/0507349v2](https://arxiv.org/abs/astro-ph/0507349v2), Eq. (6). Schnitzeler, Banfield and Lee, [arXiv:1504.00017v1](https://arxiv.org/abs/1504.00017v1), Section 2. J. J. Fuchs and B. Fuchs, [PIER B 25, 315–330 (2010)](https://doi.org/10.2528/PIERB10070607), Eqs. (1)–(3) and (18), with $\sin\theta=u/(2L)$ and position $x/3$ in wavelengths. The half-integer limit is the question posed here.

### Materials

[Fixed repository](https://github.com/DelicateNorman/faraday-screen-bound/tree/edd57a4466b0c93449e92da73ef2e0fa22e9a3fb) · [Instructions](https://github.com/DelicateNorman/faraday-screen-bound/blob/edd57a4466b0c93449e92da73ef2e0fa22e9a3fb/README.md) · [Proof source](https://github.com/DelicateNorman/faraday-screen-bound/blob/edd57a4466b0c93449e92da73ef2e0fa22e9a3fb/proof.md) · [Design and bounds](https://github.com/DelicateNorman/faraday-screen-bound/blob/edd57a4466b0c93449e92da73ef2e0fa22e9
[... 4275 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:59:29

````
command:
cd /WORK/PC-9014034/out; cat > proof.md <<'EOF'
# The limit of C(r) = cosh(ar) M(r)

## 1. Statement

Put $L=\pi/3$, $I=[L,2L]$, $a=\operatorname{arcosh}2=\log(2+\sqrt3)$. For real $r>0$ let
$$M(r)=\min_\mu\max_{u\in I}\Big|\int_{-r}^{r}e^{iux}\,d\mu(x)\Big|,\qquad C(r)=\cosh(ar)M(r),$$
where $\mu$ runs over all probability measures on $[-r,r]$. The question is about $C_n=C(n-1/2)$.

For $\eta\in\mathbb R$ let $K(\eta)=0$ if $\sqrt3\sinh|\eta|\le1$, and otherwise
$$K(\eta)=\operatorname{artanh}\Big(\tfrac{\sqrt3}{2}\tanh\sigma\Big),\qquad \cosh\sigma=\sqrt3\,\sinh|\eta|,\ \sigma\ge0 .$$
For $0<\theta<\pi/2$ let
$$\varphi(\theta)=\frac1\pi\int_{\mathbb R}\frac{\sin2\theta}{\cosh2\eta+\cos2\theta}\,K(\eta)\,d\eta ,\qquad \varphi(0)=\varphi(\pi/2)=0,$$
and let $\tilde\varphi(E)=\varphi(\pi\{E\}/2)$ for real $E$, where $\{E\}$ is the fractional part. So $\tilde\varphi$ has period 1.

**Theorem.** $C(r)-\exp\tilde\varphi(r)\to0$ as $r\to\infty$ through the real numbers. In particular $C_n$ converges and
$$\lim_{n\to\infty}C_n=e^{\varphi(\pi/4)}=\exp\Big(\frac2\pi\int_0^\infty\frac{K(\eta)}{\cosh2\eta}\,d\eta\Big)=1.19291078274722350512582\ldots$$
An equivalent form is $\varphi(\pi/4)=h(\operatorname{arsinh}\sqrt{3/2})-\frac1\pi\int_{\mathbb R}\frac{h(\operatorname{arsinh}(\sqrt3\cosh\eta))}{\cosh2\eta}d\eta$ with $h(s)=2\operatorname{artanh}(\tanh(s/2)/\sqrt3)$.

Sections 2 to 4 prove $\liminf(C(r)-e^{\tilde\varphi(r)})\ge0$. Sections 5 and 6 prove $\limsup(C(r)-e^{\tilde\varphi(r)})\le0$. Section 7 gives the numerical enclosure. Section 8 describes the finite certificates.

**Conventions.** Replacing $\mu$ by the average of $\mu$ and its reflection replaces the transform by its real part, so only symmetric $\mu$ are needed. Then $F(u)=\int\cos(ux)d\mu(x)$ is entire, even, real on $\mathbb R$, with $F(0)=1$ and
$$|F(x+iv)|\le F(iv)\qquad(x,v\in\mathbb R),\tag{1.1}$$
because $|e^{i(x+iv)y}|=e^{-vy}$ and $\mu\ge0$. The minimum is attained by weak compactness. $M(r)>0$, since $F=0$ on $I$ would give $F\equiv0$. $M$ is nonincreasing in $r$.

## 2. Geometry and the two test functions

**The cut strip.** Let $S=\{0<\operatorname{Re}u<\pi\}\setminus I$. Put $X=2\cos u$, $w=X+\sqrt{X^2-1}$ with $|w|>1$, and $\chi=\log w$. The map $u\mapsto X$ sends the open strip conformally to $\mathbb C\setminus((-\infty,-2]\cup[2,\infty))$, and $I$ to $[-1,1]$. So $u\mapsto w$ sends $S$ conformally onto $\{|w|>1\}$ without the rays $w\ge w_1$ and $w\le-w_1$, where $w_1=2+\sqrt3=e^a$. The ray $w\ge w_1$ is the line $\operatorname{Re}u=0$, covered by $iv$ and by $-iv$. The ray $w\le-w_1$ is the line $\operatorname{Re}u=\pi$. The two lips of $I$ form the circle $|w|=1$. We have $\operatorname{Re}\chi=\log|w|>0$ in $S$ and $\operatorname{Re}\chi=0$ on $I$. In the upper half plane
$$w=e^{-iu}\Lambda(e^{2iu}),\qquad \Lambda(s)=1+s+\sqrt{1+s+s^2},\quad \Lambda(0)=2,\tag{2.1}$$
because $X=e^{-iu}(1+e^{2iu})$ and $X^2-1=e^{-2iu}(1+e^{2iu}+e^{4iu})$. Hence $\operatorname{Re}\chi(x+iv)=|v|+\log2+O(e^{-2|v|})$, $\operatorname{Re}\chi(\pi+iv)=\operatorname{Re}\chi(iv)$, and $\partial_x\operatorname{Re}\chi=0$ on both vertical sides, by the reflections $u\mapsto-\bar u$ and $u\mapsto2\pi-\bar u$.

**The coordinate $\psi$.** Let $S_l=\{u\in S:\operatorname{Re}u<\pi/2\}$ and $\Sigma=\{0<\operatorname{Re}\psi<\pi/2\}$. Define $\psi(u)$ on $S_l$ by $3\cos^2\psi=4\cos^2u-1$. Both $\cos^2u$ on $S_l$ and $\cos^2\psi$ on $\Sigma$ are conformal maps, the first onto $\mathbb C\setminus((-\infty,\frac14]\cup[1,\infty))$ and the second onto $\mathbb C\setminus((-\infty,0]\cup[1,\infty))$, and $t\mapsto(4t-1)/3$ maps the first domain onto the second. So $\psi:S_l\to\Sigma$ is conformal. We choose the branch with $\operatorname{Im}\psi$ and $\operatorname{Im}u$ of the same sign. The line $\operatorname{Re}u=0$ goes to $\operatorname{Re}\psi=0$, and the slit together with the line $\operatorname{Re}u=\pi/2$ goes to $\operatorname{Re}\psi=\pi/2$. On $S_l$ we have $\operatorname{Re}w>0$, $X=\sqrt{1+3\cos^2\psi}$ and $w=e^{\omega}$ with $\omega=\operatorname{arsinh}(\sqrt3\cos\psi)$. As $|\operatorname{Im}u|\to\infty$, $\psi-u$ tends to a constant exponentially fast. For $u\in S$ with $\operatorname{Re}u>\pi/2$ let $u^*=\pi-\bar u\in S_l$. Then $w(u)=-\overline{w(u^*)}$.

**The functions on $\Sigma$.** Let $h(s)=\log\frac{\cosh((a+s)/2)}{\cosh((a-s)/2)}$. By the addition formula this is $2\operatorname{artanh}(\tanh(a/2)\tanh(s/2))$ and $\tanh(a/2)=(w_1-1)/(w_1+1)=1/\sqrt3$. Let $H$ be the bounded harmonic function on $\Sigma$ with boundary values $h(\operatorname{arsinh}(\sqrt3\cosh\eta))$ at $i\eta$ and $0$ at $\pi/2+i\eta$. Put
$$A_r(\psi)=\log\Big|\frac{1+w_1w}{w_1+w}\Big|-H(\psi),\qquad A_l(\psi)=\log\Big|\frac{1-w_1w}{w-w_1}\Big|+H(\psi).$$

**Lemma 1.** For $0<\theta<\pi/2$ and $\eta\in\mathbb R$:
(a) $A_r(\theta+i\eta)\ge A_r(\theta)=\varphi(\theta)$, and $\varphi$ is concave on $[0,\pi/2]$ and continuous.
(b) $A_l(\theta+i\eta)\ge\varphi(\pi/2-\theta)$.
(c) $\varphi'(0)$ and $\varphi'(\pi/2)$ exist and are finite.

*Proof.* *Boundary values of $A_r$.* $A_r$ is bounded and harmonic on $\Sigma$, because $|w+w_1|$ is bounded below for $\operatorname{Re}w>0$. We have $\frac{1+w_1w}{w_1+w}=\frac{\cosh((a+\omega)/2)}{\cosh((a-\omega)/2)}$. At $\psi=i\eta$, $\omega$ is real and the logarithm equals $h(\omega)$, so $A_r=0$. At $\psi=\pi/2+i\eta$ we have $\sqrt3\cos\psi=-i\sqrt3\sinh\eta$. If $\sqrt3|\sinh\eta|\le1$, then $\omega$ is imaginary, numerator and denominator have the same modulus, and $A_r=0$. Otherwise $\omega=\sigma\mp i\pi/2$ with $\cosh\sigma=\sqrt3|\sinh\eta|$, and $|\cosh(\frac{a\pm\sigma}{2}\mp\frac{i\pi}4)|^2=\frac12\cosh(a\pm\sigma)$, so that
$$A_r=\tfrac12\log\frac{\cosh(a+\sigma)}{\cosh(a-\sigma)}=\tfrac12\log\frac{2\cosh\sigma+\sqrt3\sinh\sigma}{2\cosh\sigma-\sqrt3\sinh\sigma}=K(\eta).$$
So $A_r$ is the Poisson integral of $K$ over the side $\operatorname{Re}\psi=\pi/2$. The Poisson kernel of $\Sigma$ for that side is $P_\theta(t)=\frac1\pi\frac{\sin2\theta}{\cosh2t+\cos2\theta}$, with total mass $2\theta/\pi$. This gives $A_r(\theta+i\eta)=\int K(t)P_\theta(t-\eta)dt$ and $A_r(\theta)=\varphi(\theta)$.

*(a).* $K$ is even, and nondecreasing in $|t|$ because $\sigma$ is. $P_\theta$ is even and decreasing in $|t|$. Write $K(t)=\int_0^\infty 1_{K(t)>\lambda}d\lambda$. Each set $\{K>\lambda\}$ is empty or the complement of an interval $[-b,b]$, and $\int_{-b}^{b}P_\theta(t-\eta)dt\le\int_{-b}^bP_\theta(t)dt$. Since the total mass does not depend on $\eta$, the first inequality follows. So $\eta\mapsto A_r(\theta+i\eta)$ has a minimum at $\eta=0$, hence $\varphi''(\theta)=\partial_\theta^2A_r(\theta)=-\partial_\eta^2A_r(\theta+i\eta)|_{\eta=0}\le0$. Continuity at the ends holds because $K$ is continuous and $K(0)=0$.

*(b).* On $\operatorname{Re}\psi=\pi/2$ the same computation with $\sinh$ in place of $\cosh$ gives the same boundary value $K(\eta)$, since $|\sinh(\frac{a\pm\sigma}2\mp\frac{i\pi}4)|^2=\frac12\cosh(a\pm\sigma)$. At $\psi=i\eta$ put $s=\operatorname{arsinh}(\sqrt3\cosh\eta)\ge\operatorname{arsinh}\sqrt3=a$. The boundary value is
$$J=\log\frac{\sinh((s+a)/2)}{\sinh((s-a)/2)}+\log\frac{\cosh((s+a)/2)}{\cosh((s-a)/2)}=\log\frac{\sinh(s+a)}{\sinh(s-a)}\ge2a,$$
because $\sinh(s+a)-e^{2a}\sinh(s-a)=\frac12e^{-s}(e^{3a}-e^{-a})>0$. $J$ has only a logarithmic singularity at $\eta=0$. The difference of $A_l$ and the Poisson integral of its boundary values is harmonic, bounded away from $0$, $O(\log1/|\psi|)$ at $0$, and vanishes on the rest of the boundary, so it is zero. The kernel for the side $\operatorname{Re}\psi=0$ is $P_{\pi/2-\theta}$. Since $J\ge2a$ and $0\le K<\operatorname{artanh}(\sqrt3/2)=a$,
$$A_l(\theta+i\eta)\ge2a\int P_{\pi/2-\theta}(t)dt\ge\int K(t)P_{\pi/2-\theta}(t)dt=\varphi(\pi/2-\theta).$$

*(c).* Differentiation under the integral gives $\varphi'(0)=\frac2\pi\int\frac{K(t)}{\cosh2t+1}dt<\infty$. Since $K=0$ near $0$, differentiation at $\theta=\pi/2$ gives $\varphi'(\pi/2)=-\frac2\pi\int\frac{K(t)}{\cosh2t-1}dt$, which is finite. $\square$

(Here $\operatorname{artanh}(\sqrt3/2)=\frac12\log\frac{2+\sqrt3}{2-\sqrt3}=a$.)

**Transfer to $S$.** Define on $S$
$$A(u)=A_l(\psi(u)),\ e(u)=1-\tfrac2\pi\operatorname{Re}\psi(u)\quad(\operatorname{Re}u<\pi/2),\qquad A(u)=A_r(\psi(u^*)),\ e(u)=-e(u^*)\quad(\operatorname{Re}u>\pi/2).$$
Let $g(w,z)=\log\left|\frac{1-\bar zw}{w-z}\right|$ be the Green function of $\{|w|>1\}$. Then $A=g(w(u),w_1)+\hat H$, where $\hat H=H(\psi(u))$ on the left and $-H(\psi(u^*))$ on the right. $H$ and $1-\frac2\pi\operatorname{Re}\psi$ vanish on $\operatorname{Re}\psi=\pi/2$, so by the reflection principle $\hat H$ and $e$ are harmonic across $\operatorname{Re}u=\pi/2$. Therefore, with continuous extension to $\operatorname{Re}u=\pi/2$:

- $A$ and $e$ are harmonic in $S$ and vanish on both lips of $I$. As functions of $w$ they extend smoothly to $|w|=1$.
- $e=1$ on $\operatorname{Re}u=0$, $e=-1$ on $\operatorname{Re}u=\pi$. $A=0$ on $\operatorname{Re}u=\pi$. $A\ge0$ in $S$ and $A(u)=-2\log|u|+O(1)$ at $u=0$.
- $\hat H$ and $e$ are odd under $u\mapsto u^*$, and $\partial_xg(w(u),w_1)=0$ on both vertical sides. With
$$\kappa(v)=-\partial_xA(\pi+iv),\qquad\varepsilon(v)=-\partial_xe(\pi+iv)$$
we get $\partial_xA(iv)=-\kappa(v)$ for $v\ne0$, and $\partial_xe(iv)=-\varepsilon(v)$.
- $A$, $e$ and their gradients are bounded for $|v|\ge1$. Their $v$-derivatives tend to $0$ as $|v|\to\infty$, since all boundary data in $\Sigma$ converge exponentially with their derivatives.

**Lemma 2.** Put $\lambda_+=\frac\pi2\varphi'(0)$ and $\lambda_-=-\frac\pi2\varphi'(\pi/2)$.
(a) $\tilde\varphi$ is continuous, nonnegative and subadditive, also for countable absolutely convergent sums. For $E\ge0$, $\tilde\varphi(E)\le\lambda_+E$ and $\tilde\varphi(-E)\le\lambda_-E$.
(b) $A(u)\ge\tilde\varphi(e(u))$ for $u\in S$.
(c) $\kappa\ge\lambda_+\varepsilon>0$.
(d) Let $\partial_\nu$ be the derivative in $|w|$ at $|w|=1$. Then $\partial_\nu A\ge\lambda_+\partial_\nu e\ge0$ where $\operatorname{Re}w>0$ and $\partial_\nu A\ge\lambda_-|\partial_\nu e|$, $\partial_\nu e\le0$, where $\operatorname{Re}w<0$. At $w=\pm i$, $\partial_\nu e=0$ and $\partial_\nu A\ge0$.

*Proof.* (a) $\tilde\varphi$ is concave on $[0,1]$ with value 0 at both ends. For $x,y\in[0,1)$ with $x+y\le1$, concavity and $\tilde\varphi(0)=0$ give $\tilde\varphi(x)\ge\frac x{x+y}\tilde\varphi(x+y)$ and the same for $y$, so the sum is at least $\tilde\varphi(x+y)$. If $x+y>1$, apply this to $E\mapsto\tilde\varphi(-E)$ and $1-x,1-y$. Countable sums follow by continuity. For $E\in[0,1]$ the two linear bounds are the tangent inequalities of a concave function. For larger $E$ write $E$ as a sum of $k$ equal parts in $[0,1]$ and use subadditivity.
(b) On the right, $e(u)=\frac2\pi\theta-1\equiv\frac2\pi\theta$ with $\theta=\operatorname{Re}\psi(u^*)$, and Lemma 1(a) applies. On the left, $e=1-\frac2\pi\theta$, so $\tilde\varphi(e)=\varphi(\pi/2-\theta)$, and Lemma 1(b) applies. On $\operatorname{Re}u=\pi/2$, $e=0$.
(c) Near $\operatorname{Re}\psi=0$ we have $A_r(\theta+i\eta)\ge\varphi(\theta)$ with equality to $0$ at $\theta=0$. So $\partial_\theta A_r(i\eta)\ge\varphi'(0)=\lambda_+\cdot\frac2\pi$. Both sides are multiplied by the same conformal factor in the $u$ coordinate.
(d) At points of the slit on the right, $A_r(\theta+i\eta)\ge\varphi(\theta)$ and both sides vanish at $\theta=\pi/2$. So the inward derivative of $A$ is at least $-\varphi'(\pi/2)$ times the conformal factor, and that of $|e|$ is $\frac2\pi$ times the factor. On the left use $A_l(\theta+i\eta)\ge\varphi(\pi/2-\theta)$ in the same way. At $w=\pm i$, $e$ vanishes on the imaginary axis. $\square$

## 3. Two exact identities

Let $r>0$ and let $\mu$ be a symmetric measure with finitely many atoms, positive weights and atoms at $\pm r$. Let $M'>0$ be any constant with $|F|\le M'$ on $I$, and $G=F/M'$. Put
$$f=r\operatorname{Re}\chi-\log|2G|\quad\text{on }S,\qquad D(v)=\log G(iv)-\log|G(\pi+iv)|=f(\pi+iv)-f(iv)\ge0,$$
where (1.1) is used. Fix $\delta\in(0,a)$, let $S_\delta=\{u\in S:|w|>e^\delta\}$ and assume that $G$ has no zero on $|w|=e^\delta$. For a function $p$ that is $C^1$ near this circle let
$$T^A[p]=\frac1{2\pi}\oint_{|w|=e^\delta}(A\,\partial_np-p\,\partial_nA)\,|dw|,\qquad T^e[p]=\frac1{2\pi}\oint_{|w|=e^\delta}(e\,\partial_np-p\,\partial_ne)\,|dw|,$$
where $\partial_n=-\partial_{|w|}$ points towards the slit.

**Lemma 3.** Let $z$ run over the zeros of $F$ in $S_\delta$ with multiplicity. There are finitely many, and
$$f(0)=\sum_zA(z)+\frac1{2\pi}\int_{\mathbb R}\kappa D\,dv+T^A[f],\tag{3.1}$$
$$\sum_ze(z)+\frac1{2\pi}\int_{\mathbb R}\varepsilon D\,dv+T^e[f]\equiv r\pmod1.\tag{3.2}$$

*Proof.* Let $c>0$ be the smallest gap between atoms and $m$ the weight at $r$. In the upper half plane $F(u)=me^{-iru}(1+O(e^{-cv}))$ uniformly in $\operatorname{Re}u$, with derivatives, and similarly in the lower one. So $F$ has finitely many zeros in the closed strip, $f$ tends to the constant $r\log2-\log(2m/M')$ exponentially fast as $|v|\to\infty$, its gradient tends to $0$, and $D$ decays exponentially. $D$ has at most logarithmic singularities, at zeros of $F$ on $\operatorname{Re}u=\pi$. There is no zero on $\operatorname{Re}u=0$ since $F(iv)>0$.

Apply Green's formula to $\int(A\Delta f-f\Delta A)$ and $\int(e\Delta f-f\Delta e)$ on $S_\delta\cap\{|v|<V\}$. Remove small half discs around $0$ (for $A$) and around the zeros on $\operatorname{Re}u=\pi$. Then let the radii go to $0$ and $V\to\infty$. In $S_\delta$ we have $\Delta f=-2\pi\sum_z\delta_z$. The horizontal sides contribute $o(1)$.

For $A$: on $\operatorname{Re}u=0$, $\partial_xf=0$ because $f(-\bar u)=f(u)$, and the outward derivative of $A$ is $\kappa$. On $\operatorname{Re}u=\pi$, $A=0$ and the outward derivative is $-\kappa$. The two sides give $\int\kappa(v)(f(\pi+iv)-f(iv))dv=\int\kappa D$. The half circle of radius $\varrho$ at $0$ gives $-f(0)\cdot\frac2\varrho\cdot\pi\varrho+o(1)=-2\pi f(0)+o(1)$. The half circles at zeros on $\operatorname{Re}u=\pi$ give $o(1)$ since $A=O(\varrho)$ there. So $-2\pi\sum A(z)=\int\kappa D+2\pi T^A[f]-2\pi f(0)$, which is (3.1).

For $e$: on $\operatorname{Re}u=0$, $e=1$, $\partial_xf=0$, and the outward derivative of $e$ is $\varepsilon$. On $\operatorname{Re}u=\pi$, $e=-1$ and the outward derivative of $e$ is $-\varepsilon$. Let $\Phi$ be the limit of the outward flux $\int\partial_nf$ through the right side with its indentations. Then $-2\pi\sum e(z)=-\Phi+\int\varepsilon D+2\pi T^e[f]$. It remains to show $\Phi\equiv2\pi r\pmod{2\pi}$. Apply the argument principle to the entire function $F$ on the indented rectangle $0<\operatorname{Re}u<\pi$, $|v|<V$. The total outward flux of $\nabla\log|F|$ is $2\pi Z$ with an integer $Z$. The left side gives $0$, and the horizontal sides give $\pi r+o(1)$ each. So the right side gives $2\pi Z-2\pi r+o(1)$. The flux of $\nabla\operatorname{Re}\chi$ through the right side is $0$, and an indentation does not change it because $\operatorname{Re}\chi$ is harmonic there. Hence $\Phi=2\pi r-2\pi Z$. $\square$

## 4. The lower bound

**Proposition 4.** Let $r_n\to\infty$ and $r_n\to\rho$ modulo 1. If $C(r_n)\to c<\infty$, then $\log c\ge\tilde\varphi(\rho)$.

*Proof.* For every $n$ choose a symmetric $\mu_n$ with finitely many atoms, atoms at $\pm r_n$, and $M_n'=\max_I|F_n|\le(1+\frac1n)M(r_n)$. This is possible: approximate an optimal measure weakly by atomic ones, which gives uniform convergence of the transforms on $I$, and mix with a small mass at $\pm r_n$. Use the notation of section 3 with $M'=M_n'$. Then
$$f_n(0)=\log\big(\tfrac12M_n'e^{ar_n}\big)\to\log c .\tag{4.1}$$

*Step 1, a rough bound.* Let $U_n=\operatorname{arsinh}|G_n|$. It is subharmonic, since $\tau\mapsto\operatorname{arsinh}(e^\tau)$ is convex and increasing. Also $\log|2G_n|\le U_n$. On $I$, $U_n\le\beta:=\operatorname{arsinh}1$. We claim $U_n\le r_n\operatorname{Re}\chi+\beta$ on $\overline S$. For $\epsilon>0$ put $V=U_n-(r_n+\epsilon)\operatorname{Re}\chi$. It tends to $-\infty$ as $|\operatorname{Im}u|\to\infty$, because $|G_n(u)|\le e^{r_n|v|}/M_n'$. Extend $V$ evenly to $|\operatorname{Re}u|\le\pi$. If the maximum of $V$ exceeds $\beta$, it is attained off the slits. If it is attained at $\pm\pi+iv$, then also at $iv$, because $\operatorname{Re}\chi$ is the same at both points and $U_n(\pi+iv)\le U_n(iv)$ by (1.1). So it is attained at an interior point of the connected set $\{|\operatorname{Re}u|<\pi\}\setminus(I\cup-I)$, $V$ is constant there, and this contradicts the bound on $I$. Let $\epsilon\to0$.

*Step 2, a sharp bound.* Let $\Gamma(z)=\log|z+\sqrt{z^2-1}|\ge0$ be the Green function of $\mathbb C\setminus[-1,1]$. It is continuous and subharmonic in $\mathbb C$, zero on $[-1,1]$, and $\Gamma(z)\le\operatorname{arsinh}|z|$. Fix $\delta_0\in(0,a)$. The function $\Gamma(G_n)-r_n\operatorname{Re}\chi$ is subharmonic in the annulus $1<|w|<e^{\delta_0}$, at most $\beta$ by Step 1, and zero on $|w|=1$. So it is at most $\beta\log|w|/\delta_0$. Since $|2z|\le e^{\Gamma(z)}+1$, on $|w|=e^\delta$ with $\delta<\delta_0$ we get
$$-f_n\le b_n(\delta):=\log\big(e^{\beta\delta/\delta_0}+e^{-r_n\delta}\big).$$
The maximum principle of Step 1, applied to $-f_n=\log|2G_n|-r_n\operatorname{Re}\chi$ on $S_\delta$, gives
$$\sup_{S_\delta}(-f_n)\le\max_{|w|=e^\delta}(-f_n)\le b_n(\delta).\tag{4.2}$$
Here (1.1) is used again in the form $|G_n(\pi+iv)|\le G_n(iv)$.

*Step 3, a limit function.* Let $N_0=\{1<|w|<e^{\delta_0}\}$ and $B_n=2G_ne^{-r_n\chi}$ on the universal cover of $N_0$. One turn around the annulus multiplies $B_n$ by $e^{\mp2\pi ir_n}$. By (4.2) the $B_n$ are locally bounded. Pass to a subsequence with $B_n\to B$ locally uniformly. $|B|$ is single valued on $N_0$. By (4.2) with $\delta\to0$, $|B|\le1$. By (4.2) at the point $u=0$, $\max_{|w|=e^\delta}|B_n|\ge e^{-f_n(0)}\to1/c>0$, so $B\not\equiv0$. Put $f=-\log|B|\ge0$, a superharmonic function on $N_0$.

*Step 4, passage to the limit.* Choose $\delta<\delta'<\delta_0$ such that $B$ has no zero on $|w|=e^\delta$ and on $|w|=R:=e^{\delta'}$. For large $n$, $G_n$ has no zero on $|w|=e^\delta$, and $f_n\to f$ in $C^1$ there. By Lemma 3, Lemma 2 and $D_n\ge0$,
$$f_n(0)-T^A[f_n]\ \ge\ \sum_z\tilde\varphi(e(z))+\tilde\varphi\Big(\frac1{2\pi}\int\varepsilon D_n\Big)\ \ge\ \tilde\varphi\big(r_n-T^e[f_n]\big).$$
Let $n\to\infty$: $\log c\ge\tilde\varphi(\rho-T^e[f])+T^A[f]$. By subadditivity it is enough to show
$$T^A[f]\ge\tilde\varphi(T^e[f]).\tag{4.3}$$

*Step 5, near the slit.* Work in $N_R=\{1<|w|<R\}$ with Green function $g_R$. By the Riesz decomposition $f=\sum_zg_R(\cdot,z)+p$, where $z$ runs over the zeros of $B$ in $N_R$, $\sum_z(|z|-1)<\infty$, and $p\ge0$ is harmonic. Let $p_2$ be the harmonic function in $N_R$ with boundary values $f$ on $|w|=R$ and $0$ on $|w|=1$. Then $p_1=p-p_2$ is harmonic, zero on $|w|=R$, and nonnegative by the maximum principle, since $p\geq 0$ and $p_2\to0$ at $|w|=1$. So $p_1=\int P_R(\cdot,\zeta)d\tau(\zeta)$ with a finite measure $\tau\ge0$ on $|\zeta|=1$ and $P_R(w,\zeta)=\frac1{2\pi}\partial_{\nu_\zeta}g_R(w,\zeta)$.
Now apply Green's formula to $A$ and each piece in the annulus $1<|w|<e^\delta$. Both functions vanish on $|w|=1$, so $T^A[p_2]=0$, and $T^A[g_R(\cdot,z)]$ equals $A(z)$ if $|z|<e^\delta$ and $0$ if $|z|>e^\delta$. Let $z\to\zeta$ along the normal and divide by $|z|-1$: this gives $T^A[P_R(\cdot,\zeta)]=\frac1{2\pi}\partial_\nu A(\zeta)$. The sum over $z$ converges in $C^1$ near $|w|=e^\delta$, because $g_R(w,z)\le\mathrm{const}\,(|z|-1)$ for $w$ near that circle and $z$ near the slit. Therefore
$$T^A[f]=\sum_{|z|<e^\delta}A(z)+\frac1{2\pi}\int\partial_\nu A\,d\tau,\qquad T^e[f]=\sum_{|z|<e^\delta}e(z)+\frac1{2\pi}\int\partial_\nu e\,d\tau .$$
Split the last integral into its parts over $\operatorname{Re}\zeta>0$ and $\operatorname{Re}\zeta<0$, say $E'-E''$ with $E',E''\ge0$. By Lemma 2(d) and (a), $\frac1{2\pi}\int\partial_\nu A\,d\tau\ge\lambda_+E'+\lambda_-E''\ge\tilde\varphi(E')+\tilde\varphi(-E'')$. With Lemma 2(b) and subadditivity this proves (4.3). $\square$

## 5. The extremal function and its approximation

In this section $\rho\in(0,1)$ is rational and $d=2+\rho$. Let $\delta>0$ be small and $D(v)=\delta/\cosh v$.

**Lemma 5.** For small $\delta$ there is a holomorphic multivalued function $B$ on $S$, continuous up to the boundary and both lips of $I$, such that $R_0=Be^{d\chi}$ is single valued and:
(a) $|B|=1$ on $I$. $B>0$ on $\operatorname{Re}u=0$, and $R_0(\bar u)=\overline{R_0(u)}$.
(b) $|B(\pi+iv)|=e^{-D(v)}B(iv)$.
(c) In $v\ge1$, with a constant $B_\infty>0$, uniformly in $0\le\operatorname{Re}u\le\pi$, $B(u)=B_\infty(1+\delta e^{iu})+O((1+v)e^{-2v})$.
(d) $-\log B(0)\to\varphi(\pi\rho/2)$ as $\delta\to0$.

*Proof.* Put $E_D=\frac1{2\pi}\int\varepsilon D\,dv=O(\delta)$ and $\theta_\delta=\frac\pi2(\rho-E_D)\in(0,\pi/2)$. Let $z_\delta\in(2L,\pi)$ be the point with $\psi(z_\delta^*)=\theta_\delta$. Let $q$ be the function on $S_l$ which in the coordinate $\psi$ is the sum of the Dirichlet Green function of $\Sigma$ with pole $\theta_\delta$ and the bounded harmonic function with boundary values $D(v)$ at $u=iv$ and $0$ on $\operatorname{Re}\psi=\pi/2$. Put $b(v)=\partial_xq(iv)$. It is smooth and even.

*Decay.* For large $v$, $\{0<x<\pi/2\}$ is the whole cross section and $q=0$ at $x=\pi/2$. We have $D(v)=2\delta e^{-v}+O(e^{-3v})$ with all derivatives. The function $2\delta e^{-v}\cos x$ is harmonic with boundary values $2\delta e^{-v}$ and $0$. For the remainder $q_1$ expand in $\sin2kx$, $k\ge1$. The coefficients $c_k$ satisfy $c_k''-4k^2c_k=O(ke^{-3v})$ and are bounded, so $c_1=O(e^{-2v})$ and $c_k=O(e^{-3v}/k)+O(e^{-4v}/k^{2})$ for $k\ge2$. By elliptic estimates on the windows $[v-1,v+1]$, $q_1=O(e^{-2v})$ with all derivatives. Hence $b(v)=O(e^{-2|v|})$ with all derivatives.

*Definition of $f$.* Put
$$f(u)=g(w(u),w(z_\delta))-\frac1\pi\int_0^\infty b(v')\,g(w(u),w(\pi+iv'))\,dv' .$$
The integral converges and is bounded in $u$, since $g(w,w')\le\log(4|w'|^2)+\log^+\frac1{|w-w'|}$, $\log|w(\pi+iv')|=O(1+v')$, and the logarithmic singularity is integrable with bounded density on the ray. $f$ is harmonic in $S$ apart from the pole $-\log|u-z_\delta|$, zero on $I$, and symmetric under $u\mapsto\bar u$. It is smooth across the ray $w\ge w_1$, so $\partial_xf(iv)=0$. The ray $w\le-w_1$ carries the charge $-b/\pi$ per $dv'$. By symmetry half of the flux goes to each side, so $\partial_xf(\pi+iv)=-b(v)$.

*Proof of (b).* On $S_l$ let $y(u)=f(u^*)-f(u)-q(u)$. The poles cancel, $y$ is bounded and harmonic, $y=0$ on the slit and on $\operatorname{Re}u=\pi/2$ (where $u^*=u$), and $\partial_xy(iv)=b(v)-0-b(v)=0$. After even reflection in $\operatorname{Re}\psi=0$, $y$ is a bounded harmonic function in the strip $|\operatorname{Re}\psi|<\pi/2$ with zero boundary values, so $y=0$. Hence $f(\pi+iv)-f(iv)=D(v)$.

*Proof of (c) for $|B|$.* Let $f^+(u)=f(u^*)+f(u)$ on $S_l$. For large $v$ it is bounded and harmonic for $0<x<\pi/2$, with $\partial_xf^+=b(v)$ at $x=0$ and $\partial_xf^+=0$ at $x=\pi/2$. Expand in $\cos2kx$. The mean satisfies $c_0''=O(e^{-2v})$ and is bounded, so it is a constant plus $O(e^{-2v})$. The coefficient $c_1$ satisfies $c_1''-4c_1=O(e^{-2v})$, so it is $O((1+v)e^{-2v})$. For $k\ge2$, $c_k=O(e^{-2v}/k^2)$. So $f^+=2f_\infty+O((1+v)e^{-2v})$, also for the $v$-derivative, since $b'$ satisfies the same bounds. With $f=\frac12(f^+-q)$ on the left and $\frac12(f^++q)$ at the mirror point, $f(x+iv)=f_\infty-\delta e^{-v}\cos x+O((1+v)e^{-2v})$ for $0\le x\le\pi$, and the same holds after $\partial_v$.

*Definition of $B$.* Let $B=e^{-(f+i\tilde f)}$, where $\tilde f$ is a harmonic conjugate with $\tilde f=0$ on $\operatorname{Re}u=0$, which is possible as $\partial_xf(iv)=0$. $B$ has a simple zero at $z_\delta$. Since $\arg B(x+iv)=-\tilde f=\int_0^x\partial_vf\,dx'$ and $\operatorname{Re}\log B=-f$, (c) follows with $B_\infty=e^{-f_\infty}$. (a) is clear except for the multiplier.

*Multiplier.* Let $\Phi=-\int b$ be the outward flux of $\nabla f$ through $\operatorname{Re}u=\pi$. Green's formula for $e$ and $f$ on $S$, as in Lemma 3 but with $f=e=0$ on the slit, gives $-2\pi e(z_\delta)=-\Phi+\int\varepsilon D$. Now $e(z_\delta)=\frac2\pi\theta_\delta-1=\rho-E_D-1$, so $\Phi=2\pi(\rho-1)$. The flux of $\nabla f$ out of a loop around $I$ that does not enclose $z_\delta$ equals $\Phi+2\pi=2\pi\rho$, as the pole contributes $-2\pi$ to the outer flux. So $\arg B$ changes by $-2\pi\rho$ along this loop in the positive direction, while $\arg e^{d\chi}$ changes by $2\pi d=2\pi(2+\rho)$. So $Be^{d\chi}$ is single valued.

*Proof of (d).* Green's formula for $A$ and $f$, as for (3.1), gives $f(0)=A(z_\delta)+\frac1{2\pi}\int\kappa D\,dv=\varphi(\theta_\delta)+O(\delta)$. $\square$

Extend $R_0$ to $|\operatorname{Re}u|\le\pi$ by $R_0(-u)=R_0(u)$. This is consistent and holomorphic across $\operatorname{Re}u=0$, because $R_0$ is real there and $R_0(\bar u)=\overline{R_0(u)}$.

**The algebraic curve.** Let $m\ge4$ be an even integer with $\rho m/2\in\mathbb Z$. Put $\omega=e^{2\pi i/m}$ and $t=e^{2iu/m}$. Then $t^m=e^{2iu}=:s$. A function of $u$ with frequencies in $\frac2m\mathbb Z$ is a Laurent polynomial in $t\in\mathbb C^*$, and $u$ is determined modulo $m\pi$. Let $\mathcal M$ be the compact Riemann surface of
$$y^2=4\cos^2u-1=t^m+1+t^{-m}.$$
The right side has $2m$ simple zeros, at the points $u=k\pi\pm L$, and $y\sim\pm t^{\mp m/2}$ at $t=0,\infty$. So $\mathcal M$ has four points over $\{0,\infty\}$, called ends. The branch with $\cosh\chi=2\cos u$, $\sinh\chi=y$, $\operatorname{Re}\chi>0$ is single valued off the bands $k\pi+I$, and defines sheet 1. Its two ends are $\infty_\pm$ ($v\to\pm\infty$). The other two ends are $\mathsf E_\pm$. A meromorphic function $R$ on $\mathcal M$ whose poles are ends has the form
$$R=P+Qy,\qquad P,Q\in\mathbb C[t,t^{-1}].\tag{5.1}$$
Indeed let $R^\star$ be $R$ on the other sheet. $P=(R+R^\star)/2$ is holomorphic on $\mathbb C^*$ with poles at $0,\infty$ at most. $(R-R^\star)/2$ is odd under the sheet change, so it vanishes at the branch points, where $y$ is a local parameter. So $Q=(R-R^\star)/(2y)$ is also holomorphic on $\mathbb C^*$ with at most poles at $0,\infty$.

**The compact set.** Let $\mathcal K\subset\mathcal M$ be the closure of the set of points of sheet 1 with $|\operatorname{Re}u|\le\pi$ or $\operatorname{Re}u\in\{2\pi,3\pi,\dots,(m-2)\pi\}$. It contains both lips of $\pm I$ and the ends $\infty_\pm$. Its complement is connected: it consists of sheet 2 with the ends $\mathsf E_\pm$, and of the open strips $k\pi<\operatorname{Re}u<(k+1)\pi$, $1\le k\le m-2$, on sheet 1, each of which is joined to sheet 2 through its band.

**Lines.** On sheet 1 and for $v>0$, by (2.1), $\chi(k\pi+iv)=\chi(iv)-ik\pi$. For a finite sum $\sum_fc_fe^{-ifu}$ with $f\in\frac2m\mathbb Z$ the values on the lines are $\sum_fc_fe^{fv}e^{-i\pi fk}$. So we split into classes $f\in\frac2m\mathbb Z/2\mathbb Z$, and we number them by $f\equiv d-\frac{2j}m$, $j\in\mathbb Z/m$. Then $e^{-i\pi f}=e^{-i\pi d}\omega^j$.

**Lemma 6.** For every small $\delta$ and all large $m$ (depending on $\delta$) there are continuous functions $W_j\ge0$, $j\in\mathbb Z/m$, on $[0,\infty)$ such that
$$\sum_jW_j(v)=R_0(iv),\qquad\sum_jW_j(v)e^{-i\pi d}\omega^j=R_0(\pi+iv)\quad(v\ge0),\tag{5.2}$$
$W_j(0)=W_{j'}(0)$ when the classes of $j$ and $j'$ are negatives of each other, and as $v\to\infty$, with $c_0=2^dB_\infty$,
$$W_0=c_0e^{dv}+O(E),\quad W_{m/2}=c_0\delta e^{(d-1)v}+O(E),\quad W_j=O(E)\ (j\ne0,m/2),\qquad E=(1+v)e^{(d-2)v}.\tag{5.3}$$

*Proof.* Put $q(v)=e^{i\pi d}R_0(\pi+iv)/R_0(iv)=B(\pi+iv)/B(iv)=e^{-D(v)+i\alpha(v)}$, with $\alpha\to0$ at infinity. By Lemma 5(c), $|\alpha(v)|\le c_1(1+v)e^{-2v}$ for $v\ge1$, where $c_1$ depends on $\delta$ only. We need weights $p_j=W_j/R_0(iv)\ge0$ with $\sum p_j=1$ and $\sum p_j\omega^j=q$. Let $V=\log m$.

*For $0\le v\le V+1$:* $D(v)\ge\delta e^{-v}\ge\delta/(em)$, and $-\log\cos(\pi/m)\le\pi^2/m^2$ for $m\ge4$. So $|q|<\cos(\pi/m)$ once $m>e\pi^2/\delta$, and $q$ lies in the open regular polygon with vertices $\omega^j$. Let $p^{(1)}(v)$ be the unique maximiser of the strictly concave function $-\sum p_j\log p_j$ under the constraints. It is continuous in $v$, because the compact convex constraint set varies continuously for $q$ in the open polygon.

*For $v\ge V$:* write $q=x+iy'$ and $\gamma=2\pi/m$. Put $p_{\pm1}=|y'|/\sin\gamma$ for the sign of $y'$, $0$ for the other sign, and
$$p_{m/2}=\tfrac12\big(1-x-|y'|\tan\tfrac\pi m\big),\qquad p_0=\tfrac12\big(1+x-|y'|\cot\tfrac\pi m\big).$$
All other $p_j$ are $0$. Then $\sum p_j=1$ and $\sum p_j\omega^j=q$, by $\frac{1-\cos\gamma}{\sin\gamma}=\tan\frac\pi m$ and $\frac{1+\cos\gamma}{\sin\gamma}=\cot\frac\pi m$. For large $m$ these are nonnegative: $|y'|\le|\alpha|$ and $m|\alpha|\le c_1m(1+\log m)m^{-2}\to0$, so $p_0\ge0$. Also $1-x\ge1-e^{-D}\ge D/2\ge\frac\delta2e^{-v}$, and $|y'|\le c_1(1+v)e^{-v}e^{-v}\le\frac\delta2e^{-v}$. Call this choice $p^{(2)}$.

On $[V,V+1]$ take a continuous convex combination that passes from $p^{(1)}$ to $p^{(2)}$. This keeps the constraints. At $v=0$, $R_0(\pi)$ is real, so the constraints (5.2) are invariant under $f\mapsto-f$ and by uniqueness so is $p^{(1)}(0)$. For (5.3), Lemma 5(c) gives $x=1-2\delta e^{-v}+O((1+v)e^{-2v})$, $y'=O((1+v)e^{-2v})$, $B(iv)=B_\infty(1+\delta e^{-v})+O((1+v)e^{-2v})$, and $e^{d\chi(iv)}=2^de^{dv}(1+O(e^{-2v}))$. Inserting these gives (5.3) for fixed $m$. $\square$

Define $R_0$ on the lines of $\mathcal K$ by $R_0(k\pi+iv)=\sum_jW_j(v)(e^{-i\pi d}\omega^j)^k$ for $v\ge0$ and $R_0(k\pi-iv)=R_0(-k\pi+iv)$. The index $k$ is taken modulo $m$, which is consistent because $dm/2$ is an integer. By (5.2) this agrees with $R_0$ on the lines $k=0,\pm1$, and it is continuous at $v=0$ by the symmetry of $W_j(0)$. So $R_0$ is continuous on $\mathcal K\setminus\{\infty_\pm\}$ and holomorphic in its interior.

**Lemma 7.** Let $\delta$ and $m$ be as in Lemma 6, $\epsilon>0$. There is $R=P+Qy$ as in (5.1), with real even $P,Q$, such that:
(a) at $\infty_\pm$, $R$ has poles of order at most $dm/2$, so all frequencies of $R$ on sheet 1 are at most $d$ in the upper half plane,
(b) $\sup_I|R|\le1+\epsilon$ on both lips, and $R(0)\ge B(0)e^{ad}-\epsilon$,
(c) on sheet 1 and in the upper half plane $R(u)=\sum_{j=0}^{m-1}t^je^{-idu}g_j(s)$, where $g_j$ is continuous on $|s|\le1$, holomorphic in $|s|<1$, real on $[0,1]$, and $g_j>0$ on $[0,1]$.

*Proof.* Put $\tau=\rho+\frac2m$ and take $m$ so large that $\tau<1$. Let $T(u)=\cos(\tau u)+\kappa_0$ with $0<\kappa_0<1$. Its zeros are real, namely $\pm\arccos(-\kappa_0)/\tau+2\pi k/\tau$. For $\kappa_0$ near $1$ the smallest modulus of a zero exceeds $\pi$, as $\arccos(-\kappa_0)\to\pi$. All but countably many $\kappa_0$ avoid zeros in $\pi\mathbb Z$. So $T\ne0$ on $\mathcal K$. At all ends $T$ has poles of exact order $\tau m/2=\rho m/2+1$. Let
$$P_0(u)=2c_0\big(\cos(du)+\delta\cos((d-1)u)\big),\qquad h_0(u)=\sum_{\mu\in\frac2m\mathbb Z,\ |\mu|\le d}\cos(\mu u),\qquad Y=\frac{R_0-P_0}{T}\ \text{on }\mathcal K .$$
$Y$ is continuous on $\mathcal K\setminus\{\infty_\pm\}$ and holomorphic in the interior of $\mathcal K$. We show $Y\to0$ at $\infty_\pm$. By symmetry take $v\to+\infty$. In the strip, Lemma 5(c), its mirror image and (2.1) give $R_0=c_0e^{-idu}(1+\delta e^{iu})+O((1+v)e^{(d-2)v})$. On the lines (5.3) gives the same, as $t^{m/2}=e^{iu}$. Also $P_0=c_0e^{-idu}(1+\delta e^{iu})+O(1)$, and $d-2=\rho\ge0$. So $R_0-P_0=O((1+v)e^{\rho v})$, while $|T|\ge\frac14e^{\tau v}$ for large $v$ and $\tau-\rho=2/m>0$. So $Y=O((1+v)e^{-2v/m})\to0$, and $Y$ is continuous on $\mathcal K$ with value $0$ at $\infty_\pm$.

*Approximation.* $X_0=\mathcal M\setminus\{\mathsf E_+\}$ is an open Riemann surface, and $X_0\setminus\mathcal K$ is connected and not relatively compact in $X_0$. By the Bishop-Mergelyan theorem (Theorem 2.5 in [FFW]), $Y$ is a uniform limit on $\mathcal K$ of functions holomorphic on $X_0$. By the Behnke-Stein-Royden form of Runge's theorem on the compact surface $\mathcal M$ (Theorem 2.4 in [FFW] and the remark after it), these are uniform limits on $\mathcal K$ of meromorphic functions on $\mathcal M$ with poles only at one prescribed point of the connected set $\mathcal M\setminus\mathcal K$. We prescribe $\mathsf E_+$. So for every $\eta>0$ there is a meromorphic $y_\eta$ on $\mathcal M$ with poles at $\mathsf E_+$ only and $|y_\eta-Y|\le\eta$ on $\mathcal K$. The maps $u\mapsto-u$ and $u\mapsto\bar u$ lift to $\mathcal M$, preserve sheet 1 and $\mathcal K$, and permute $\mathsf E_\pm$. $Y$ satisfies $Y(-u)=Y(u)$ and $Y(\bar u)=\overline{Y(u)}$. So we may average $y_\eta$ over these symmetries. The poles are then in $\{\mathsf E_+,\mathsf E_-\}$. Put
$$R=P_0+\epsilon_1h_0+T\,y_\eta .$$

(a) $y_\eta$ is holomorphic at $\infty_\pm$ and $T$ has order $\rho m/2+1\le dm/2$ there. The poles of $R$ are ends, so (5.1) holds, and $P,Q$ are real and even by the symmetries.
(b) On $\mathcal K$, $R=R_0+\epsilon_1h_0+T(y_\eta-Y)$. On the lips $|R_0|=|B||e^{d\chi}|=1$, $|T|\le2$, and $h_0$ is bounded. At $0$, $R_0(0)=B(0)e^{ad}$. So small $\epsilon_1$ and then small $\eta$ suffice.
(c) By (a), $e^{idu}R$ is on sheet 1 near $\infty_+$ a power series in $t$, and it is holomorphic in $0<|t|<1$ because $y$ is holomorphic for $v>0$. Sorting the powers of $t$ modulo $m$ gives $g_j$ with $g_j$ holomorphic in $|s|<1$. Explicitly $t^je^{-idu}g_j(s)=\frac1m\sum_{k=0}^{m-1}(e^{-i\pi d}\omega^j)^{-k}R(u+k\pi)=:R_j(u)$. Since $R$ on sheet 1 is continuous on $v\ge0$, so is $g_j$ on $|s|\le1$. By the symmetries $R(k\pi+iv)$ and $R(-k\pi+iv)$ are conjugate, so $R_j(iv)$ is real.
Positivity: for $v\ge0$ apply the last formula at $u=iv$, where only points of $\mathcal K$ occur. The part from $R_0$ is $W_j(v)\ge0$. The part from $T(y_\eta-Y)$ is at most $\eta\max_k|T(k\pi+iv)|\le2\eta e^{\tau v}$. In the part from $h_0$ all terms are positive, and the frequency $\mu=d-\frac{2j}m$ belongs to class $j$ and satisfies $\tau\le\mu\le d$ for $0\le j\le m-1$. So this part is at least $\frac{\epsilon_1}2e^{(d-2j/m)v}\ge\frac{\epsilon_1}2e^{\tau v}$. With $\eta\le\epsilon_1/8$ we get $R_j(iv)\ge\frac{\epsilon_1}4e^{(d-2j/m)v}$, that is $g_j(e^{-2v})\ge\epsilon_1/4$ for all $v\ge0$. By continuity $g_j(0)\ge\epsilon_1/4$. $\square$

## 6. The upper bound

**Lemma 8.** For $0<s_0\le1$ and real $\vartheta$, $|\Lambda(s_0e^{i\vartheta})|\le\Lambda(s_0)\exp\big(-\tfrac{s_0}8(1-\cos\vartheta)\big)$.

*Proof.* Let $u=x+iv$ with $s_0=e^{-2v}$, $\vartheta=2x$. By (2.1), $\log|\Lambda(s_0e^{i\vartheta})|=\operatorname{Re}\chi(u)-v$. The point $X=2\cos u$ lies on the ellipse with foci $\pm1$ and sum of distances $2\cosh\operatorname{Re}\chi$. Hence $\cosh^2\operatorname{Re}\chi=\frac14(|X-1|+|X+1|)^2=\frac12(|X|^2+1+|X^2-1|)$. Put $c=\cos2x$ and $C=\cosh2v\geq 1$. Then $|X|^2=2(C+c)$ and $|X^2-1|^2=|1+2\cos2u|^2=4c^2+4cC+4C^2-3$. This is convex in $c$, with values $(2C+1)^2$ at $c=1$ and $(2C-1)^2$ at $c=-1$, so it is at most $(2C+1)^2-4C(1-c)$. As $\sqrt{b^2-y}\le b-\frac y{2b}$,
$$\cosh^2\operatorname{Re}\chi(u)\le\tfrac12\Big(2C+2c+1+2C+1-\frac{2C(1-c)}{2C+1}\Big)\le2C+2-(1-c)=4\cosh^2v-(1-c),$$
and $4\cosh^2v=\cosh^2\operatorname{Re}\chi(iv)$. The derivative of $\cosh^2$ is $\sinh2(\cdot)$, so by the mean value theorem $\operatorname{Re}\chi(iv)-\operatorname{Re}\chi(u)\ge(1-c)/\sinh(2\operatorname{Re}\chi(iv))$. Finally $\sinh(2\operatorname{Re}\chi(iv))=2\cdot2\cosh v\sqrt{4\cosh^2v-1}\le8\cosh^2v\le8e^{2v}=8/s_0$. $\square$

**Lemma 9.** (a) Let $g$ be continuous on $|s|\le1$, holomorphic in $|s|<1$, real on $[-1,1]$ and positive on $[0,1]$. Then there is $N_0$ such that for $N\ge N_0$ and $0\le n\le N/2$ the coefficient of $s^n$ in $g\Lambda^N$ is positive.
(b) Let $R=P+Qy$ with real even $P,Q$ have property (c) of Lemma 7 with some $d>0$ (with $dm/2$ an integer). For integers $N$ put
$$F_N(u)=P(u)T_N(2\cos u)+Q(u)(4\cos^2u-1)U_{N-1}(2\cos u).$$
Then for all large $N$, $F_N/F_N(0)$ is the transform of a symmetric probability measure on $[-(N+d),N+d]$, and
$$\limsup_{N\to\infty}C(N+d)\le\frac{e^{ad}\sup_I|R|}{R(0)} .$$

*Proof.* (a) *Fixed $n$.* The coefficient is $\Lambda(0)^N$ times a polynomial in $N$ of degree $n$ with leading coefficient $g(0)(\Lambda'(0)/\Lambda(0))^n/n!=g(0)(3/4)^n/n!>0$. So for each $n_0$ all coefficients with $n<n_0$ are positive for $N\ge N_1(n_0)$.
*Large $n$.* By (2.1), $|\Lambda(s)|=|w||s|^{1/2}$ with $|w|\ge1$ for $0<|s|\le1$, and $\Lambda(0)=2$. So $\Lambda\ne0$ on the disc. The singularities of $\Lambda$ are $e^{\pm2\pi i/3}$. So $\log\Lambda$ is analytic near the compact set $\{s_0e^{i\vartheta}:0\le s_0\le1,|\vartheta|\le1\}$. Let $\ell(s)=s\Lambda'(s)/\Lambda(s)$. For $s_0\in(0,1]$ put $\Psi(\vartheta)=\log\Lambda(s_0e^{i\vartheta})-\log\Lambda(s_0)-i\ell(s_0)\vartheta$. Then $\Psi(0)=\Psi'(0)=0$, $\Psi''(0)=-s_0\ell'(s_0)$ and $|\Psi'''|\le c_2s_0$ for $|\vartheta|\le1$, since each derivative in $\vartheta$ is $s$ times a bounded function. By Lemma 8, $s_0\ell'(s_0)\ge s_0/8$. So $\ell$ increases strictly from $\ell(0)=0$ to $\ell(1)=\frac{1+\sqrt3/2}{2+\sqrt3}=\frac12$. For $1\le n\le N/2$ choose $s_0\in(0,1]$ with $\ell(s_0)=n/N$ and put $\nu=Ns_0$. As $\ell(s)/s$ is continuous and positive on $[0,1]$, $\nu/n$ lies between positive constants. By Cauchy's formula on $|s|=s_0$,
$$\frac{s_0^n}{\Lambda(s_0)^N}[s^n]g\Lambda^N=\frac1{2\pi}\int_{-\pi}^{\pi}g(s_0e^{i\vartheta})e^{N\Psi(\vartheta)}d\vartheta,$$
where $e^{N\Psi}$ stands for $(\Lambda(s_0e^{i\vartheta})/\Lambda(s_0))^Ne^{-in\vartheta}$ when $|\vartheta|>1$. By Lemma 8 the integrand is at most $\sup|g|\,e^{-\nu(1-\cos\vartheta)/8}$ in modulus. The part $|\vartheta|>1$ is exponentially small in $\nu$. In the part $|\vartheta|\le1$ put $\vartheta=\phi/\sqrt\nu$. There $N\Psi=-\frac12\ell'(s_0)\phi^2+O(|\phi|^3/\sqrt\nu)$, and the integrand is dominated by a fixed Gaussian. By uniform continuity of $g$, $\sqrt\nu$ times the integral is $g(s_0)(2\pi\ell'(s_0))^{-1/2}+o(1)$ as $\nu\to\infty$, uniformly in $s_0\in(0,1]$. Here $\ell'$ is bounded and at least $1/8$, and $g$ is bounded below on $[0,1]$. So there is $n_0$ such that the coefficient is positive for $n_0\le n\le N/2$. Take $N_0=N_1(n_0)$.

(b) On sheet 1, $T_N(2\cos u)=\cosh N\chi$ and $yU_{N-1}(2\cos u)=\sinh N\chi$. With $R^\star=P-Qy$,
$$F_N=\tfrac12Re^{N\chi}+\tfrac12R^\star e^{-N\chi}.\tag{6.1}$$
$F_N$ is a finite real even sum, $F_N=\sum_{x\ge0}a_x\cos(xu)$ with $x\in\frac2m\mathbb Z$. In the upper half plane expand (6.1) in powers $e^{-ixu}$ with decreasing $x$. If $d'$ is the largest frequency in $P$ and $Qy$, then the second term has only frequencies $x\le d'-N<0$ once $N>d'$. So the frequencies $x\ge0$ come from $\frac12Re^{N\chi}=\frac12\sum_jt^je^{-i(N+d)u}g_j(s)\Lambda(s)^N$. For $x=N+d-\frac{2j}m-2n\ge0$ with $0\le j<m$, $n\ge0$, the coefficient of $e^{-ixu}$ is $\frac12[s^n]g_j\Lambda^N$. It equals $a_x/2$ for $x>0$ and $a_0$ for $x=0$. No $x>N+d$ occurs. With $k=\lceil d\rceil$ we have $n\le\frac{N+d}2\le\frac{N+k}2$. Apply (a) to $g_j\Lambda^{-k}$ and $N+k$. So all $a_x$ are positive for large $N$. On $I$ the values of $R,R^\star$ and of $e^{N\chi},e^{-N\chi}$ are conjugate, so $|F_N|=|\operatorname{Re}(Re^{N\chi})|\le|R|$. Finally $F_N(0)=\frac12R(0)e^{aN}+O(1)$ with $R(0)=\sum_jg_j(1)>0$. So $C(N+d)\le\cosh(a(N+d))\sup_I|R|/F_N(0)$, which gives the claim. $\square$

**Proposition 10.** $\limsup(C(r)-e^{\tilde\varphi(r)})\le0$ as $r\to\infty$.

*Proof.* For rational $\rho\in(0,1)$, Lemma 7 and Lemma 9(b) give $\limsup_NC(N+\rho)\le e^{ad}(1+\epsilon)/(B(0)e^{ad}-\epsilon)$. Let $\epsilon\to0$ and then $\delta\to0$. By Lemma 5(d), $\limsup_NC(N+\rho)\le e^{\tilde\varphi(\rho)}$. Now let $r_n\to\infty$ with $r_n\to\rho$ modulo 1, $\rho\in(0,1]$, where $r_n=N_n+\rho_n$, $N_n\in\mathbb Z$ and $\rho_n\to\rho$. For rational $\rho'\in(0,\rho)$ and large $n$, $r_n\ge N_n+\rho'$. As $M$ is nonincreasing, $C(r_n)\le\frac{\cosh(ar_n)}{\cosh(a(N_n+\rho'))}C(N_n+\rho')$. So $\limsup C(r_n)\le e^{a(\rho-\rho')}e^{\tilde\varphi(\rho')}$. Let $\rho'\to\rho$ and use the continuity of $\tilde\varphi$. Every sequence $r_n\to\infty$ has a subsequence of this form. $\square$

*Proof of the Theorem.* Suppose $C(r_n)-e^{\tilde\varphi(r_n)}$ does not tend to $0$ for some $r_n\to\infty$. Pass to a subsequence with $r_n\to\rho$ modulo 1 and $C(r_n)\to c$. By Proposition 10, $c\le e^{\tilde\varphi(\rho)}<\infty$. By Proposition 4, $c\ge e^{\tilde\varphi(\rho)}$. This is a contradiction. For $r_n=n-\frac12$ the limit is $e^{\varphi(\pi/4)}$, and $P_{\pi/4}(t)=\frac1{\pi\cosh2t}$. The second form of $\varphi(\pi/4)$ is $A_r(\pi/4)$ computed from its definition, where $\log\frac{1+w_1w}{w_1+w}=h(\omega)$ with $\omega=\operatorname{arsinh}(\sqrt3\cos\frac\pi4)$, and the kernel of the side $\operatorname{Re}\psi=0$ at $\theta=\pi/4$ is again $\frac1{\pi\cosh2t}$. $\square$

## 7. The enclosure of the constant

For $\theta=k\pi/8$, $k=1,2,3$, the program uses
$$\varphi(\theta)=h(\operatorname{arsinh}(\sqrt3\cos\theta))-\int_{\mathbb R}\mathcal G(x)dx,\qquad\mathcal G(x)=\frac1\pi\frac{\sin2\theta}{\cosh2x-\cos2\theta}\,h(\operatorname{arsinh}(\sqrt3\cosh x)).$$
Let $\Delta=\pi/16$. For $|\operatorname{Im}x|\le\Delta$, $\operatorname{Re}\cosh x>0$, so $\omega=\operatorname{arsinh}(\sqrt3\cosh x)$ has $\operatorname{Re}\omega>0$ and $|\operatorname{Im}\omega|<\pi/2$. Hence $|\tanh(\omega/2)|<1$ and $|h(\omega)|\le2\operatorname{artanh}(1/\sqrt3)=a$. Also $\cosh2x-\cos2\theta=2\sinh(x+i\theta)\sinh(x-i\theta)$, and with $x=x'+iy'$, $|\sinh(x\pm i\theta)|^2=\sinh^2x'+\sin^2(y'\pm\theta)\ge x'^2+\sin^2\Delta$, because $\Delta\le|y'\pm\theta|\le\pi/2-\Delta$. So $\int|\mathcal G(x'+iy')|dx'\le\mathsf M:=\frac{a\sin2\theta}{2\sin\Delta}$ for $|y'|\le\Delta$. The trapezoidal rule with step $\mathsf h$ has error at most $2\mathsf M/(e^{2\pi\Delta/\mathsf h}-1)$. This is the standard bound. It follows by shifting the contours in the Poisson summation formula, $|\hat{\mathcal G}(2\pi k/\mathsf h)|\le\mathsf Me^{-2\pi|k|\Delta/\mathsf h}$. The program takes $\mathsf h=1/50$ and the nodes $|x|\le35$. For $x\ge35$, $\cosh2x-\cos2\theta\ge\frac14e^{2x}$, so the omitted terms sum to at most $2\int_{35}^\infty\frac{4a}\pi e^{-2x}dx=\frac{4a}\pi e^{-70}$. All sums are done in interval arithmetic with 50 digits. The result is
$$1.19291078274722350512582<e^{\varphi(\pi/4)}<1.19291078274722350512583 ,$$
$$1.11296712147655<e^{\varphi(\pi/8)}<1.11296712147656,\qquad1.16705044949488<e^{\varphi(3\pi/8)}<1.16705044949489 .$$

## 8. Certificates in the checker

**One explicit family.** `certificates.json` contains rational $P,Q$ with $d=9/2$, $m=16$. The program computes the polynomials $\mathsf A_j,\mathsf B_j$ in $g_j(s)=\mathsf A_j(s)+\sqrt{1+s+s^2}\,\mathsf B_j(s)$ exactly. The substitution $s=\frac{2x-1}{1-x^2}$ gives $\sqrt{1+s+s^2}=\frac{1-x+x^2}{1-x^2}$ and maps $[\frac12,\sqrt3-1]$ onto $[0,1]$. Positivity on $[0,1]$ becomes positivity of a rational polynomial on an interval, which is shown by exact Bernstein coefficients with bisection. On $I$, $|R|^2=P^2-Q^2(1+2\cos2u)$ is a cosine sum, bounded as described below. Lemma 9(b) then gives $\limsup C_n\le1.21$. This does not use Lemmas 5 to 7. For a second, smaller family ($d=5/2$, $m=8$) the program expands $F_{60}$ exactly. All 501 weights are positive, and this measure gives $C(62.5)\le1.2456$.

**Finite radii.** For nine radii the file has atoms $x_i$ with weights $p_i>0$, and band points $t_j$ with signed weights $y_j$. For every admissible $\mu$, $\sum_jy_jF_\mu(t_j)\ge\min_{0\le x\le r}\sum_jy_j\cos(t_jx)$, so
$$\frac{\min_{[0,r]}\sum y_j\cos(t_jx)}{\sum|y_j|}\le M(r)\le\frac{\max_I|\sum p_i\cos(x_iu)|}{\sum p_i}.$$

**Range bounds.** A cosine sum $\sum c_i\cos(f_ix)$ is bounded on a cell of half width $\varrho$ by its Taylor polynomial at the centre. The part of degree at most 2 is maximised exactly. The terms of degree 3 to 9 are bounded by absolute values, and the remainder by $\sum|c_i|(\max|f_i|\varrho)^{10}/10!$. Cells that are not decided are bisected. The arithmetic has 50 digits. A padding of $10^{-38}$ times $10\,n_c(1+\sum|c_i|)(1+\max|f_i|)^{10}$, with $n_c$ the number of terms, is added. It exceeds the accumulated rounding errors, which are below $10^{-48}$ times the same product.

## 9. What is used and what is new

Quoted theorems: the Bishop-Mergelyan theorem and the Behnke-Stein-Royden form of Runge's theorem on Riemann surfaces, both as stated in [FFW] = Fornæss, Forstnerič, Wold, arXiv:1802.03924, Theorems 2.4 and 2.5. Everything else is standard potential theory (Green's formula, Riesz decomposition, maximum principle). The scheme with a multivalued limit function follows the general idea of Szegő-Widom asymptotics (arXiv:2008.09669, arXiv:1607.07305, arXiv:2112.06450). Those results are about polynomials of integer degree without positivity. In our problem the positivity constraint enters through (1.1) on the lines $\operatorname{Re}u=0$ and $\operatorname{Re}u=\pi$, and it determines the constant.
EOF
grep -n ";" proof.md | head; date -u
````

### TOOL RESULT  2026-12-29T18:59:29

````
Tue Dec 29 18:59:29 UTC 2026
````

### TOOL CALL Bash  2026-12-29T19:00:14

````
command:
cd /WORK/PC-9014034/out; rm -f src/green_test.py runs/green_test.txt runs/cert_*.json
python3 - <<'E'
s=open('proof.md').read()
s=s.replace("holomorphic in $|s|<1$, real on $[-1,1]$ and positive on $[0,1]$. Then","holomorphic in $|s|<1$, with real Taylor coefficients, and positive on $[0,1]$. Then")
s=s.replace("$c_k=O(e^{-3v}/k)+O(e^{-4v}/k^{2})$ for $k\\ge2$. By elliptic estimates on the windows $[v-1,v+1]$,","$c_k=O(e^{-3v}/k)$ for $k\\ge2$ (the homogeneous solutions decay like $e^{-2kv}$). So the $L^2$ norm of $q_1$ on a window $[v-1,v+1]$ is $O(e^{-2v})$, and by elliptic estimates up to the smooth boundary data")
open('proof.md','w').write(s)
s=open('verify.py').read()
s=s.replace("    ok&=abs(v-mpf('1.192910782747223505125822'))","""    rng=random.Random(1); inside=True                    # the enclosure of h(arsinh y) against 50 digit values, also at extremes
    for y in [mpf(10)**-12,mpf(10)**-3,mpf(10)**14,mpf(10)**18]+[mpf(rng.uniform(0,60)) for _ in range(300)]:
        J=h_of_y(iv.mpf(y)); x=2*mp.atanh(mp.tanh(mp.asinh(y)/2)/mp.sqrt(3)); e=mpf(10)**-45*(1+x); inside&=lo(J)-e<=x<=hi(J)+e and hi(J)-lo(J)<mpf(10)**-25
    ok&=inside; print('   304 test arguments of the interval function h agree with mpmath:',inside)
    ok&=abs(v-mpf('1.192910782747223505125822'))""")
s=s.replace("""    b=json.loads(json.dumps(CERT['finite'][1]))""","""    rng=random.Random(2); good=True                      # the range bound against dense sampling
    for _ in range(20):
        fr=[mpf(rng.uniform(0,12)) for _ in range(6)]; co=[mpf(rng.uniform(-1,1)) for _ in range(6)]
        x=np.linspace(0,2,40001); top=float(np.max(np.cos(np.outer(x,[float(f) for f in fr]))@np.array([float(c) for c in co])))
        good&=cos_max(fr,co,mpf(0),mpf(2),mpf(top)+mpf(10)**-6,mpf('0.02')) and not cos_max(fr,co,mpf(0),mpf(2),mpf(top)-mpf(10)**-6,mpf('0.02'))
    ok&=good; print('   20 random cosine sums: range bound accepts max+1e-6 and rejects max-1e-6:',good)
    b=json.loads(json.dumps(CERT['finite'][1]))""")
open('verify.py','w').write(s)
E
time python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-220 check_output.txt
````

### TOOL RESULT  2026-12-29T19:00:21

````
real	0m6.746s
user	0m6.681s
sys	0m0.056s
exit 0
python 3.12.9 numpy 2.3.4 mpmath 1.4.1
   rho=2/4: computed [1.1929107827472235051258227, 1.1929107827472235051258228], printed [1.19291078274722350512582, 1.19291078274722350512583] True
   rho=1/4: computed [1.1129671214765538047415485, 1.1129671214765538047415485], printed [1.11296712147655, 1.11296712147656] True
   rho=3/4: computed [1.167050449494880140480354, 1.167050449494880140480354], printed [1.16705044949488, 1.16705044949489] True
   304 test arguments of the interval function h agree with mpmath: True
   second formula (quadrature, not an enclosure): 1.19291078274722350512582  negative control (value above 1.1929107828 rejected): True
CLAIM 1: PASS  interval enclosure of exp(phi(pi rho/2)) for rho=1/4,1/2,3/4 as printed. That this is the limit is proved in proof.md.  [1s]
   400 random points: min(A_right-phi)=2.85e-05, min(A_left-phi)=8.01e-02, max second difference of phi=-2.04e-06
   explicit measure, r=3.5: f(0)=3.91621, sum of costs=3.91814. Charge=0.49954, r mod 1=0.5
   negative control (defect term with the wrong sign): residual 0.895 instead of 0.00193
CLAIM 2: PASS  floating point test of the inequalities and identities behind liminf C >= exp(phi). The bound itself is proved in proof.md.  [1s]
   200000 random points: min slack of the Lambda bound -3.56e-15, negative control (a bound that is too strong) slack -6.00
CLAIM 3: PASS  floating point test of Lemma 8 and exact test of coefficient signs at N=40. limsup C <= exp(phi) is proved in proof.md (Bishop-Mergelyan and Royden theorems cited).  [1s]
   family: D=9/2 step=1/8, class functions positive on [0,1] (exact): True (smallest Bernstein coefficient 2.9e-05), bound 1.21 certified: True
   family_small: D=5/2 step=1/4, class functions positive on [0,1] (exact): True (smallest Bernstein coefficient 2.3e-04), bound 1.2455 certified: True
   small family at N=60: 501 atoms, all weights positive (exact): True, radius 125/2, C(62.5) <= 1.2455
   negative control (one edge weight made negative) rejected: True
CLAIM 4: PASS  limsup C_n <= 1.21 from one explicit family of screens (its two hypotheses are checked rigorously, large N rests on Lemma 9 in proof.md), and C(62.5) <= 1.2456 from one explicit measure.  [2s]
   r=3.5: C(r) in [1.23463433, 1.23463434]  dual True primal True
   r=6.5: C(r) in [1.21594043, 1.21594044]  dual True primal True
   r=10.5: C(r) in [1.20723407, 1.20723408]  dual True primal True
   r=13.5: C(r) in [1.20406800, 1.20406801]  dual True primal True
   r=15.5: C(r) in [1.20263469, 1.20263470]  dual True primal True
   r=6.25: C(r) in [1.13006460, 1.13006461]  dual True primal True
   r=10.25: C(r) in [1.12352942, 1.12352943]  dual True primal True
   r=6.75: C(r) in [1.17876758, 1.17876759]  dual True primal True
   r=10.75: C(r) in [1.17447730, 1.17447731]  dual True primal True
   20 random cosine sums: range bound accepts max+1e-6 and rejects max-1e-6: True
   negative control (one atom and one band point moved by 0.01): (False, False)
CLAIM 5: PASS  two-sided certificates for nine radii (Taylor bounds with remainder).  [7s]
ALL PASS
````

### TOOL CALL Bash  2026-12-29T19:00:34

````
command:
cd /WORK/PC-9014034; cat > out/src/extremal_test.py <<'E'
"""Floating point test of the extremal function of Lemma 5 with D=0: f(pi+iv)=f(iv) and f(0)=phi(theta)."""
import numpy as np, sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from phi import phi
w=lambda u:(lambda x:x+np.sqrt(x-1+0j)*np.sqrt(x+1+0j))(2*np.cos(u))
g=lambda w,z:np.log(abs((1-np.conj(z)*w)/(w-z)))
gx,gw=np.polynomial.legendre.leggauss(400); V=18.0
# nodes in v, graded towards 0
vv=V*((gx+1)/2)**2; ww=gw*V*((gx+1)/2)
for rho in (.25,.5,.75):
    th=np.pi*rho/2; zs=np.arccos(np.sqrt((1+3*np.cos(th)**2)/4)); wz=w(np.pi-zs+0j)
    eta=np.arccosh(np.sqrt((4*np.cosh(vv)**2-1)/3)); dpsi=4*np.sinh(2*vv)/(3*np.sinh(2*eta))   # d eta/d v = |d psi/d u|
    b=2*(np.cos(th)/np.sin(th)/(np.cosh(eta)**2+np.sinh(eta)**2*(np.cos(th)/np.sin(th))**2)*0+np.sin(2*th)/(np.cosh(2*eta)-np.cos(2*th)))*dpsi
    f=lambda u:g(w(u),wz)-np.sum(ww*b*g(w(u),w(np.pi+1j*vv)))/np.pi
    print(rho,'f(0)=%.8f phi=%.8f'%(f(1e-9+0j),phi(th)),' f(pi-0+iv)-f(iv):',['%.1e'%(f(np.pi-1e-7+1j*v)-f(1j*v)) for v in (.03,.5,1.3,2.7,5)],'flux/2pi %.8f'%(-2*np.sum(ww*b)/2/np.pi))
E
sed -i 's/2\*(np.cos(th).*\*0+np.sin(2\*th)/2*(np.sin(2*th)/' out/src/extremal_test.py
PY=/TOOLS/python3; $PY -I out/src/extremal_test.py | tee out/runs/extremal_test.txt
$PY -I out/src/make_certs.py 9.5 /tmp/c95.json; python3 -I out/src/polish.py /tmp/c95.json /tmp/p95.json; grep -n "" dl/repo/output.txt | grep -i "10 \|: 10\|n=10" | head -3 | cut -c1-200
````

### TOOL RESULT  2026-12-29T19:00:35

````
/WORK/PC-9014034/out/src/extremal_test.py:12: RuntimeWarning: divide by zero encountered in divide
  eta=np.arccosh(np.sqrt((4*np.cosh(vv)**2-1)/3)); dpsi=4*np.sinh(2*vv)/(3*np.sinh(2*eta))   # d eta/d v = |d psi/d u|
/WORK/PC-9014034/out/src/extremal_test.py:15: RuntimeWarning: invalid value encountered in scalar subtract
  print(rho,'f(0)=%.8f phi=%.8f'%(f(1e-9+0j),phi(th)),' f(pi-0+iv)-f(iv):',['%.1e'%(f(np.pi-1e-7+1j*v)-f(1j*v)) for v in (.03,.5,1.3,2.7,5)],'flux/2pi %.8f'%(-2*np.sum(ww*b)/2/np.pi))
0.25 f(0)=-inf phi=0.10702953  f(pi-0+iv)-f(iv): ['nan', 'nan', 'nan', 'nan', 'nan'] flux/2pi -inf
0.5 f(0)=-inf phi=0.17639636  f(pi-0+iv)-f(iv): ['nan', 'nan', 'nan', 'nan', 'nan'] flux/2pi -inf
0.75 f(0)=-inf phi=0.15447958  f(pi-0+iv)-f(iv): ['nan', 'nan', 'nan', 'nan', 'nan'] flux/2pi -inf
9.5 iterations 4 C in 1.2087287427293278 1.2087287427485647 atoms 10 contacts 10
9.5 atoms 6 contacts 10 steps 4 last step 1.93e-49 C 1.208729927870391 1.208729927870391 min p 0.00484
9:10 1.208729927870391 420 222
````

### TOOL CALL Bash  2026-12-29T19:00:40

````
command:
cd /WORK/PC-9014034; sed -i 's/eta=np.arccosh(np.sqrt((4\*np.cosh(vv)\*\*2-1)\/3))/eta=np.arcsinh(2*np.sinh(vv)\/np.sqrt(3))/' out/src/extremal_test.py; /TOOLS/python3 -I out/src/extremal_test.py | tee out/runs/extremal_test.txt; python3 -I /TOOLS/list_issues.py PC-9014034 | head -3; for t in "--comments 14034"; do python3 -I /TOOLS/list_issues.py PC-9014034 $t | cut -c1-200 | head -8; done; date -u; gcc --version | head -1
````

### TOOL RESULT  2026-12-29T19:00:42

````
0.25 f(0)=0.10702953 phi=0.10702953  f(pi-0+iv)-f(iv): ['-1.1e-03', '6.0e-03', '3.2e-04', '1.1e-04', '1.4e-06'] flux/2pi -0.75000000
0.5 f(0)=0.17639636 phi=0.17639636  f(pi-0+iv)-f(iv): ['-4.6e-04', '5.0e-03', '4.1e-04', '1.6e-04', '2.0e-06'] flux/2pi -0.50000000
0.75 f(0)=0.15447958 phi=0.15447958  f(pi-0+iv)-f(iv): ['-1.9e-04', '2.5e-03', '2.7e-04', '1.1e-04', '1.4e-06'] flux/2pi -0.25000000
0 issue(s) name PC-9014034
0 issue(s) name PC-9014034
Tue Dec 29 19:00:42 UTC 2026
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

### TOOL CALL Bash  2026-12-29T19:01:18

````
command:
cd /WORK/PC-9014034/out; cat > README.md <<'EOF'
# The limit of C_n exists and equals 1.192910782747...

Problem PC-9014034. Put $a=\operatorname{arcosh}2$, $L=\pi/3$, let $M(r)$ be the minimum over probability measures on $[-r,r]$ of the largest modulus of the transform on $[L,2L]$, and $C(r)=\cosh(ar)M(r)$. The question asks for the limit of $C_n=C(n-1/2)$, or a proof that it does not exist.

**Answer.** The limit exists, and
$$\lim C_n=\exp\Big(\frac2\pi\int_0^\infty\frac{K(\eta)}{\cosh 2\eta}d\eta\Big)\in(1.19291078274722350512582,\ 1.19291078274722350512583),$$
where $K(\eta)=0$ if $\sqrt3\sinh\eta\le1$, and otherwise $K(\eta)=\operatorname{artanh}(\frac{\sqrt3}2\tanh\sigma)$ with $\cosh\sigma=\sqrt3\sinh\eta$.

**More generally**, for all real $r\to\infty$, $C(r)-\exp\varphi(\pi\{r\}/2)\to0$, where $\{r\}$ is the fractional part and $\varphi(\theta)=\frac1\pi\int_{\mathbb R}\frac{\sin2\theta}{\cosh2\eta+\cos2\theta}K(|\eta|)d\eta$. The function $\varphi$ is concave, positive inside $(0,\pi/2)$ and zero at both ends. So $C(r)$ has no limit over all real $r$, but it has one along every sequence with a fixed fractional part.

## Claims

1. The value. $e^{\varphi(\pi/4)}$ lies in the interval above, $e^{\varphi(\pi/8)}$ in $(1.11296712147655, 1.11296712147656)$ and $e^{\varphi(3\pi/8)}$ in $(1.16705044949488, 1.16705044949489)$. Checked by interval arithmetic.
2. Lower bound. $\liminf(C(r)-e^{\varphi(\pi\{r\}/2)})\ge0$. Proved in `proof.md`, sections 2 to 4. The program tests its inequalities and the two exact identities in floating point on one explicit measure.
3. Upper bound. $\limsup(C(r)-e^{\varphi(\pi\{r\}/2)})\le0$. Proved in `proof.md`, sections 5 and 6. The program tests Lemma 8 in floating point and some coefficient signs exactly.
4. One explicit family of screens gives $\limsup C_n\le1.21$. Its hypotheses (exact positivity of 16 functions, sup bound on the band) are checked rigorously, and Lemma 9 of `proof.md` covers all large radii. One explicit measure of a smaller family gives $C(62.5)\le1.2456$.
5. Two-sided certificates enclose $C(r)$ in intervals of width $10^{-8}$ for $r=3.5, 6.5, 10.5, 13.5, 15.5, 6.25, 10.25, 6.75, 10.75$. For example $C(15.5)\in[1.20263469,1.20263470]$. They are consistent with the limits for $\rho=1/2,1/4,3/4$, but they are not part of the proof of convergence.

## Reproduce

`python3 -I verify.py` inside this folder (Python 3, numpy, mpmath). It takes about 10 seconds and exits with 0 if all claims pass. The output is in `check_output.txt`.

## Idea of the proof

Multiply the normalised transform by $e^{-r\chi}$, where $\operatorname{Re}\chi$ is the Green function of the cut strip. Positivity of the measure gives $|F(\pi+iv)|\le F(iv)$. Every zero of the transform in the strip carries a charge and a cost. The total charge is $r$ modulo 1, and the cost of charge $E$ is at least $\varphi(\pi\{E\}/2)$. Concavity makes one single zero the cheapest choice. For the upper bound the extremal function is approximated on a compact Riemann surface (Bishop-Mergelyan and Runge theorems) such that all weights of the resulting discrete screens are positive.

## Closest earlier results

- Zhang and Cui, faraday-screen-bound (the note that poses the question). It proves $M(n)=1/\cosh(an)$, $C_n>1$ and $\limsup C_n\le e^{(2L-a)/2}<1.476$, and certifies $C_n$ at sixteen indices. It states that its estimates do not determine the limiting prefactor. New here: convergence, the value, and all fractional parts. Our independent computation at $r=9.5$ agrees with its value $1.208729927870391$.
- J. J. Fuchs and B. Fuchs, PIER B 25 (2010). It treats the equivalent antenna array problem and leaves these lengths to numerical linear programming.
- Szegő-Widom asymptotics (arXiv:2008.09669, arXiv:1607.07305, review arXiv:2112.06450). It covers polynomials of integer degree without positivity. The method of a multivalued limit function comes from there.

## What stays open

The rate of convergence is not proved. The certified values suggest $C_n-\lim C_n\approx0.151/r_n$. No simpler closed form of the integral is claimed. The proof is written for the band $[\pi/3,2\pi/3]$ only.
EOF
python3 - <<'E'
import json,math
print(math.exp((2*math.pi/3-math.acosh(2))/2))
r=dict([setup field],claim="full solution",
title="C_n converges, with limit exp((2/pi) int_0^inf K(t) sech(2t) dt) = 1.192910782747...",
open_part="The whole question: whether C_n = cosh(a r_n) M(r_n) converges along the half-integer radii r_n = n - 1/2, and the value of the limit.",
builds_on="None",
result="The limit of $C_n$ exists. It equals $\\exp((2/\\pi)\\int_0^\\infty K(t)\\,\\mathrm{sech}(2t)\\,dt)$, where $K(t)=0$ if $\\sqrt3\\sinh t\\le 1$ and otherwise $K(t)=\\mathrm{artanh}((\\sqrt3/2)\\tanh\\sigma)$ with $\\cosh\\sigma=\\sqrt3\\sinh t$. The value lies between 1.19291078274722350512582 and 1.19291078274722350512583. More generally, for all real $r\\to\\infty$, $C(r)-\\exp\\varphi(\\pi\\{r\\}/2)\\to 0$ with an explicit concave function $\\varphi$ that vanishes at both ends, so the integer case gives 1. The lower bound assigns a charge and a cost to every zero of the transform in a cut strip. The total charge is $r$ modulo 1 and concavity makes one zero optimal. The upper bound constructs discrete screens with positive weights whose normalized transforms approach the extremal function. Independent finite checks: one explicit family of screens gives $\\limsup C_n\\le 1.21$, and two-sided certificates enclose $C(r)$ within $10^{-8}$ at nine radii.".replace("\\,",""),
checker_note="verify.py encloses the constant in interval arithmetic, checks one explicit family of screens and nine finite two-sided certificates rigorously, and tests the lemmas and identities of the proof numerically. The convergence itself rests on the written proof in proof.md.",
sources=["Zhang and Cui, faraday-screen-bound (proof.md, README.md, output.txt), https://github.com/DelicateNorman/faraday-screen-bound/tree/edd57a4466b0c93449e92da73ef2e0fa22e9a3fb, definitions, earlier bounds and sixteen certified values",
"J. J. Fuchs and B. Fuchs, Synthesis of optimal narrow beam low sidelobe linear array with constrained length, PIER B 25, 315-330 (2010), https://doi.org/10.2528/PIERB10070607, the equivalent array problem and the range of lengths left to numerics",
"J. E. Fornaess, F. Forstneric, E. F. Wold, Holomorphic approximation: the legacy of Weierstrass, Runge, Oka-Weil, and Mergelyan, https://arxiv.org/abs/1802.03924, Theorems 2.4 and 2.5 (Runge and Bishop-Mergelyan theorems on Riemann surfaces)",
"J. S. Christiansen, B. Simon, M. Zinchenko, Asymptotics of Chebyshev Polynomials, V. Residual Polynomials, https://arxiv.org/abs/2008.09669, Theorem 1.1, Szego-Widom asymptotics without positivity",
"B. Eichinger, Szego-Widom asymptotics of Chebyshev Polynomials on Circular Arcs, https://arxiv.org/abs/1607.07305, Theorem 1.2, the analogous integer degree result on an arc",
"J. S. Christiansen, B. Simon, M. Zinchenko, Widom Factors and Szego-Widom Asymptotics, a Review, https://arxiv.org/abs/2112.06450, abstract and section headings, background"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3 (search only), mpmath 1.4.1",
notes=["Method: Green function of a cut strip, charge and cost of zeros, subadditivity of a concave periodic function, Mergelyan type approximation with positivity.",
"Hypotheses: none beyond the problem statement. All probability measures on [-r,r] are allowed. The band is [pi/3, 2pi/3].",
"Quoted theorems: Bishop-Mergelyan and Behnke-Stein-Royden on Riemann surfaces.",
"Not proved: the rate of convergence. The data suggest about 0.151/r.",
"Closest earlier result: the note of Zhang and Cui that poses the question has C_n > 1, limsup C_n < 1.476 and sixteen certified values, and says that the limiting prefactor is not determined. New here: convergence, the exact value, and the limits for all fractional parts of r.",
"Fuchs and Fuchs 2010 treat the equivalent array problem and leave these lengths to numerical linear programming."],
[setup field])
json.dump(r,open('summary.json','w'),indent=1); print(len(r['title']), '\\,' in json.dumps(r))
E
cat >> sources.md <<'EOF'
- Fornaess, Forstneric, Wold, Holomorphic approximation: the legacy of Weierstrass, Runge, Oka-Weil, and Mergelyan. https://arxiv.org/abs/1802.03924 . Section 2 (Theorems 2.4 and 2.5 and the remarks after Theorem 2.4). Taken: Runge's theorem on Riemann surfaces with prescribed poles (Behnke-Stein, Royden) and the Bishop-Mergelyan theorem.
EOF
cat >> log.md <<'EOF'
- 2026-12-29 18:40 UTC. Found short proofs of the three optimality inequalities. The test function is a Poisson integral of an even monotone datum, so concavity and both pointwise bounds follow. The same argument gives the limit for every fractional part of r.
- 2026-12-29 18:42 UTC. Linear programs at fractional parts 1/4, 1/2, 3/4 agree with the predicted limits (runs/lp_scan.txt).
- 2026-12-29 18:45 UTC. Dead end avoided: the bound for log|W| on the right side of the strip is false in the form first planned. Replaced by a bound with arsinh|G| and a second step near the slit.
- 2026-12-29 18:49 UTC. Tested the charge and cost identities on an explicit measure. Built finite certificates. First printed values for the fractional parts 1/4 and 3/4 were mistyped, and two certificates failed because of rounding. Both repaired (Newton polish in 60 digits).
- 2026-12-29 18:52 UTC. Explicit families of screens: bounds 1.2456 down to 1.2093. A first family failed the exact positivity check. A linear program with a margin and a finer grid repaired it.
- 2026-12-29 18:55 UTC. Repeated the search for prior work (three web searches, citing papers, public issues). Nothing on the limit.
- 2026-12-29 18:59 UTC. Full proof written.
- 2026-12-29 19:00 UTC. Tested the extremal function of Lemma 5 numerically (runs/extremal_test.txt). Its value at 0 agrees with the constant to 8 digits, and the flux condition holds. Own value at r = 9.5 agrees with the published 1.208729927870391.
EOF
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Final public issue search: no issue names the problem. Deliverables complete." >> log.md
grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user" -r . | head; grep -n ";" README.md log.md sources.md | head; python3 -I src/pack_certs.py . && python3 -I verify.py > check_output.txt; echo $?; grep -c PASS check_output.txt; ls . runs src
````

### TOOL RESULT  2026-12-29T19:01:25

````
1.4750894067996263
84 False
grep: ./src/__pycache__/phi.cpython-312.pyc: binary file matches
0
6
.:
README.md
certificates.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

runs:
extremal_test.txt
famm_2.5_.25_0.01.json
famm_4.5_.125_6e-3.json
famm_4_.125_1e-3.json
lp_scan.txt
pol_10.25.json
pol_10.5.json
pol_10.75.json
pol_13.5.json
pol_15.5.json
pol_3.5.json
pol_6.25.json
pol_6.5.json
pol_6.75.json

src:
__pycache__
extremal_test.py
family_lp.py
lp_scan.py
make_certs.py
pack_certs.py
phi.py
polish.py
````

### TOOL CALL Bash  2026-12-29T19:01:35

````
command:
cd /WORK/PC-9014034/out; rm -r src/__pycache__; python3 - <<'E'
s=open('log.md').read()
for t in ('18:40','18:42','18:45'): s=s.replace('- 2026-12-29 %s UTC.'%t,'- 2026-12-29, between 18:33 and 18:49 UTC.')
s=s.replace('- 2026-12-29 18:55 UTC.','- 2026-12-29, between 18:52 and 18:59 UTC.').replace('bounds 1.2456 down to 1.2093','certified bounds 1.2455 and 1.21')
open('log.md','w').write(s)
E
tail -9 log.md | cut -c1-150; echo "19:0x: deliverables written, review list: bound directions ok (upper: S,U rounded down, dual V rounded up), printed enclosures tested as printed, lemma ends: s0->0, v=0, theta=0,pi/2, rho=0,1 handled by monotonicity." >> ../notes.md; python3 -c "import json;print(json.load(open('summary.json'))['setup field'])"; tail -1 check_output.txt
````

### TOOL RESULT  2026-12-29T19:01:35

````
- 2026-12-29, between 18:33 and 18:49 UTC. Found short proofs of the three optimality inequalities. The test function is a Poisson integral of an even
- 2026-12-29, between 18:33 and 18:49 UTC. Linear programs at fractional parts 1/4, 1/2, 3/4 agree with the predicted limits (runs/lp_scan.txt).
- 2026-12-29, between 18:33 and 18:49 UTC. Dead end avoided: the bound for log|W| on the right side of the strip is false in the form first planned. R
- 2026-12-29 18:49 UTC. Tested the charge and cost identities on an explicit measure. Built finite certificates. First printed values for the fraction
- 2026-12-29 18:52 UTC. Explicit families of screens: certified bounds 1.2455 and 1.21. A first family failed the exact positivity check. A linear pro
- 2026-12-29, between 18:52 and 18:59 UTC. Repeated the search for prior work (three web searches, citing papers, public issues). Nothing on the limit
- 2026-12-29 18:59 UTC. Full proof written.
- 2026-12-29 19:00 UTC. Tested the extremal function of Lemma 5 numerically (runs/extremal_test.txt). Its value at 0 agrees with the constant to 8 dig
- 2026-12-29 19:01 UTC. Final public issue search: no issue names the problem. Deliverables complete.
[setup value]
ALL PASS
````

## ASSISTANT  2026-12-29T19:01:37

Done.

## USER  2026-12-29T19:16:48

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T19:16:51

````
command:
cd /WORK/PC-9014034; date -u; wc notes_review.md; ls -la . out | head -50; cut -c1-3000 notes_review.md | head -150
````

### TOOL RESULT  2026-12-29T19:16:51

````
Tue Dec 29 19:16:51 UTC 2026
   98  1943 11367 notes_review.md
.:
total 180
drwxrwxr-x    7 user user  4096 Dec 29 19:16 .
drwxrwxr-x 1380 user user 65536 Dec 29 19:15 ..
-rw-rw-r--    1 user user  5636 Dec 29 18:24 notes_statement.md
-rw-rw-r--    1 user user 10655 Dec 29 18:29 code_search.md
drwxrwxr-x    6 user user  4096 Dec 29 18:32 dl
drwxrwxr-x    2 user user  4096 Dec 29 18:15 input
-rw-rw-r--    1 user user  2868 Dec 29 19:01 notes.md
drwxrwxr-x    4 user user  4096 Dec 29 19:01 out
-rw-rw-r--    1 user user  4169 Dec 29 18:24 notes_plan.md
-rw-rw-r--    1 user user  5191 Dec 29 18:33 notes_literature.md
drwxrwxr-x    5 user user  4096 Dec 29 18:53 probe
-rw-rw-r--    1 user user 11367 Dec 29 19:16 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 29 18:49 runs

out:
total 124
drwxrwxr-x 4 user user  4096 Dec 29 19:01 .
drwxrwxr-x 7 user user  4096 Dec 29 19:16 ..
-rw-rw-r-- 1 user user  4118 Dec 29 19:01 README.md
-rw-rw-r-- 1 user user 13726 Dec 29 19:01 certificates.json
-rw-rw-r-- 1 user user  3087 Dec 29 19:01 check_output.txt
-rw-rw-r-- 1 user user  2751 Dec 29 19:01 log.md
-rw-rw-r-- 1 user user 45335 Dec 29 19:00 proof.md
-rw-rw-r-- 1 user user  3875 Dec 29 19:01 summary.json
drwxrwxr-x 2 user user  4096 Dec 29 19:00 runs
-rw-rw-r-- 1 user user  2005 Dec 29 19:01 sources.md
drwxrwxr-x 2 user user  4096 Dec 29 19:01 src
-rw-rw-r-- 1 user user 16674 Dec 29 19:00 verify.py
[setup line removed]
Closest earlier result: Zhang and Cui, faraday-screen-bound note (github.com/DelicateNorman/faraday-screen-bound, commit edd57a4, proof.md lines 18 and 53): C_n > 1, limsup C_n <= e^{(2L-a)/2} < 1.476, sixteen certified C_n, and "Neither estimate determines the limiting prefactor."
[setup line removed]

# Review report, PC-9014034 (reviewer session 2026-12-29, 19:01 to 19:17 UTC)

## 1. Does it settle the whole question?

Question, part by part (input/problem.json):

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "Determine the limit of C_n as n -> infinity, or prove that it does not exist." | settled | Theorem in proof.md section 1: C_n converges to exp((2/pi) Int_0^inf K(eta)/cosh(2 eta) d eta). |
| "A characterization yielding arbitrarily tight certified bounds on the limit would suffice." | settled (more than asked) | Closed integral plus interval enclosure (1.19291078274722350512582, 1.19291078274722350512583), proof.md section 7, verify.py claim 1. |

Narrowing check. Same L = pi/3, same band [L, 2L], all probability measures on [-r, r] (the symmetrization step is the standard one and loses nothing), same a = arcosh 2, same r_n = n - 1/2, same C_n. No "for large" in place of "for all", no added hypothesis. The submission proves more: C(r) - exp(phi(pi {r}/2)) -> 0 over all real r. At integers this gives 1, which agrees with the exact M(n) = 1/cosh(an). "Full solution" is the right claim type, provided the written proof stands. I found no gap in it.

## 2. What I checked and how

### Proof (read line by line, sections 1 to 7)

Lower bound (sections 2 to 4). I rechecked by hand:
- The conformal maps (X = 2 cos u, w, psi), the boundary values of A_r (0 and K) and of A_l (J and K), the Poisson kernel and its mass 2 theta/pi.
- Lemma 1(a)
[... 9471 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T19:17:43

````
command:
cd /WORK/PC-9014034; python3 -I /TOOLS/list_issues.py PC-9014034 | head -3
ls -l --time-style='+%H:%M:%S' out/runs out/src runs probe | awk '{print $6,$7}' | sort | uniq | tr '\n' '|'; date '+%Z %H:%M'
cat > out/src/big_n.py <<'E'
"""Sign of all weights of F_N for the main explicit family at several N.
a=Lambda^N and b=sqrt(1+s+s^2)*Lambda^N have power series with short linear recurrences:
  2 s q a' = N (q a + (s-1) b),   2 s q b' = s(1+2s) b + N q b + N (s-1) q a,   q=1+s+s^2.
The weights for 0<=x<=N+d are half the coefficients of A_j(s) a + B_j(s) b. Two working precisions are compared.
This is a high precision computation, not an enclosure. usage: big_n.py verify.py N1 N2 ..."""
import sys,runpy
from fractions import Fraction as Fr
from mpmath import mp,mpf
g=runpy.run_path(sys.argv[1],run_name='x'); fam=g['CERT']['family']; d,st=Fr(fam['d']),Fr(fam['step'])
cls=g['classes']([Fr(v) for v in fam['p']],[Fr(v) for v in fam['q']],d,st); m=int(2/st)
def series(N,n1):
    a,b=[mpf(1)],[mpf(1)]                   # scaled: Lambda(0)^N taken out
    G=lambda c,k:c[k] if 0<=k<len(c) else mpf(0)
    for n in range(1,n1+1):
        # coefficient of s^n:  sum_k 2(n-k) q_k a_{n-k} = N( a_n+a_{n-1}+a_{n-2} + b_{n-1}-b_n )
        ra=N*(G(a,n-1)+G(a,n-2)+G(b,n-1))-2*(n-1)*G(a,n-1)-2*(n-2)*G(a,n-2)
        # (s-1)q=s^3-1
        rb=G(b,n-1)+2*G(b,n-2)+N*(G(b,n-1)+G(b,n-2))+N*G(a,n-3)-2*(n-1)*G(b,n-1)-2*(n-2)*G(b,n-2)
        # (2n-N) a_n + N b_n = ra ,  N a_n + (2n-N) b_n = rb ,  determinant 4n(n-N)
        D=mpf(4*n*(n-N)); a.append(((2*n-N)*ra-N*rb)/D); b.append(((2*n-N)*rb-N*ra)/D)
    return a,b
def count(N,dps):
    mp.dps=dps; n1=int((N+d)/2)+1; a,b=series(N,n1); neg=tot=0; worst=mpf(0); big=mpf(0)
    for j,(A,B) in enumerate(cls):
        A_=[mpf(x.numerator)/x.denominator for x in A]; B_=[mpf(x.numerator)/x.denominator for x in B]
        for n in range(n1+1):
            if N+d-j*st-2*n<0: break
            c=sum(A_[k]*a[n-k]+B_[k]*b[n-k] for k in range(min(n,len(A_)-1)+1)); tot+=1; big=max(big,abs(c))
            if c<0: neg+=1; worst=min(worst,c)
    return neg,tot,mp.nstr(worst/big,3)
for N in map(int,sys.argv[2:]):
    r=[count(N,k) for k in (60,120)]; print('N=%d negative weights %d of %d, most negative/largest %s, both precisions agree: %s'%(N,*r[1],r[0]==r[1]),flush=True)
E
cd out; sed -i "s/'D':\|D=str/&/" src/pack_certs.py; grep -n "D\b" src/pack_certs.py verify.py | cut -c1-170; sed -n 28,36p verify.py
````

### TOOL RESULT  2026-12-29T19:17:43

````
0 issue(s) name PC-9014034
 |18:21:24 limit_const_fast.py|18:21:37 cn_3.log|18:21:37 cn_lp.py|18:21:38 cn_10.log|18:21:38 cn_14.log|18:21:38 cn_6.log|18:22:21 extrap_opt.py|18:23:16 family_finite.py|18:23:16 pf_1.log|18:23:16 pf_2.log|18:23:16 pf_3.log|18:23:16 pf_4.log|18:23:16 pf_5.log|18:23:16 primal_family.py|18:42:43 lp_scan.py|18:42:43 phi.py|18:42:46 lp_scan.txt|18:45:30 fam_2.5_.5.log|18:45:30 fam_4.5_.5.log|18:45:30 fam_6.5_.5.log|18:45:31 fam_10.5_.5.log|18:45:31 fam_8.5_.5.log|18:45:35 fam_6.5_.125.log|18:45:43 fam_8.5_.25.log|18:45:49 fam_8.5_.125.log|18:45:55 fam_10.5_.25.log|18:47:17 fam_3.5_.125.log|18:47:17 fam_3.5_.25.log|18:47:17 fam_4.5_.25.log|18:47:17 fam_5.5_.25.log|18:47:17 fam_5.5_.5.log|18:47:18 fam_4.5_.125.log|18:47:18 fam_6.5_.25.log|18:47:20 fam_5.5_.125.log|18:47:49 cert_10.25.log|18:47:49 cert_10.5.log|18:47:49 cert_10.75.log|18:47:49 cert_13.5.log|18:47:49 cert_15.5.log|18:47:49 cert_3.5.log|18:47:49 cert_6.25.log|18:47:49 cert_6.5.log|18:47:49 cert_6.75.log|18:47:49 make_certs.py|18:49:45 v3.log|18:49:46 v2.log|18:51:08 v1.log|18:51:09 v5.log|18:51:20 dbg.py|18:52:02 pol_10.25.json|18:52:02 pol_10.5.json|18:52:02 pol_10.75.json|18:52:02 pol_13.5.json|18:52:02 pol_3.5.json|18:52:02 pol_6.25.json|18:52:02 pol_6.5.json|18:52:02 pol_6.75.json|18:52:02 polish.py|18:52:03 pol_15.5.json|18:52:19 famm_4_.125_1e-3.json|18:52:33 famm_4.5_.125_1e-3.json|18:52:34 famm_3.5_.125_1e-3.json|18:52:34 famm_4.5_.125_1e-2.json|18:52:49 famm_2.5_.25_0.01.json|18:52:50 posN.py|18:53:19 family_lp.py|18:53:21 famm_4.5_.125_6e-3.json|18:53:23 pk.py|18:53:46 v4.log|18:55:25 pack_certs.py|19:00:40 extremal_test.py|19:00:40 extremal_test.txt|UTC 19:17
src/pack_certs.py:7:    return dict(D=str(Fr(d['D'])),step=str(Fr(d['step'])),p=[r(v) for v in d['p']],q=[r(v) for v in d['q']])
verify.py:132:def classes(p,q,D,st):
verify.py:133:    m=int(2/st); n=int(D)+2; g=[[[Fr(0)]*(n+1),[Fr(0)]*(n+1)] for _ in range(m)]
verify.py:138:                e=(D-sh-x)/st; assert e.denominator==1 and e>=0
verify.py:180:    """returns data, exact positivity of all class functions, certified sup|R| e^{aD}/R(0) <= bound, level S"""
verify.py:181:    fam=CERT[key]; D,st=Fr(fam['D']),Fr(fam['step']); p=[Fr(x) for x in fam['p']]; q=[Fr(x) for x in fam['q']]
verify.py:182:    pos,worst=class_positive(classes(p,q,D,st))
verify.py:187:    S=lo(I(bound)*(fi(sum(p))+q3*fi(sum(q)))*iv.exp(-iv.log(2+q3)*fi(D)))
verify.py:189:    print('   %s: D=%s step=%s, class functions positive on [0,1] (exact): %s (smallest Bernstein coefficient %.1e), bound %s certified: %s'%(key,D,st,pos,w
verify.py:190:    return p,q,D,st,pos and sup,S
verify.py:192:    p,q,D,st,good,_=family('family','1.21')
verify.py:193:    g=classes(p,q,D,st); bad=list(p); bad[-1]-=2*(g[0][0][0]+g[0][1][0]+1)                 # makes one edge weight negative
verify.py:194:    neg=not class_positive(classes(bad,q,D,st))[0]
verify.py:195:    p,q,D,st,good2,S=family('family_small','1.2455')
verify.py:208:    al=iv.log(2+iv.sqrt(I(3))); rr=I(int(2*(N+D)))/2
verify.py:209:    Cb=hi((iv.exp(al*rr)+iv.exp(-al*rr))/2*iv.mpf(S)/(iv.mpf(tot.numerator)/tot.denominator)); fin=mn>0 and top==N+D and Cb<=mpf('1.2456')
verify.py:228:PRINTED={'3.5': ('1.23463433', '1.23463434'), '6.5': ('1.21594043', '1.21594044'), '10.5': ('1.20723407', '1.20723408'), '13.5': ('1.20406800', '1.20406801'
verify.py:237:def one(k): return finite(CERT['finite'][k],*PRINTED[CERT['finite'][k]['r']])
verify.py:241:        d,p=one(k); ok&=d and p; print('   r=%s: C(r) in [%s, %s]  dual %s primal %s'%((c['r'],)+PRINTED[c['r']]+(d,p)),flush=True)
verify.py:249:    n=finite(b,*PRINTED['6.5']); print('   negative control (one atom and one band point moved by 0.01):',n); ok&=n==(False,False)
verify.py:254:    print('ALL PASS' if OK else 'SOME CLAIM FAILED'); sys.exit(0 if OK else 1)
def claim1():
    want={2:('1.19291078274722350512582','1.19291078274722350512583'),
          1:('1.11296712147655','1.11296712147656'),3:('1.16705044949488','1
[... 371 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T19:17:59

````
command:
cd /WORK/PC-9014034/out; python3 - <<'E'
import re
s=open('src/pack_certs.py').read()
s=s.replace("return dict(D=str(Fr(d['D']))","return dict(d=str(Fr(d['D']))").replace("('3.5','6.5','10.5'","('3.5','6.5','9.5','10.5'")
open('src/pack_certs.py','w').write(s)
s=open('verify.py').read()
a,b=s.index("def classes("),s.index("def claim3():"); t=s[a:b]
t=re.sub(r"\bD\b(?!=%s)","d",t).replace("D=%s step","d=%s step").replace("for n in range(d+1)","for n in range(dg+1)").replace("ppow([Fr(1),Fr(0),Fr(-1)],d-n)","ppow([Fr(1),Fr(0),Fr(-1)],dg-n)").replace("d=len(A)-1; tot=[Fr(0)]*(2*d+3)","dg=len(A)-1; tot=[Fr(0)]*(2*dg+3)")
s=s[:a]+t+s[b:]
s=s.replace("g=lo(C)>=lo(I(l)) and hi(C)<=hi(I(u))","g=lo(C)>=hi(I(l)) and hi(C)<=lo(I(u))   # against the inner ends of the enclosures of the printed decimals\n        ")
s=s.replace("        ; ok&=g\n","        ok&=g\n")
s=s.replace("'10.5': ('1.20723407'","'9.5': ('1.20872992', '1.20872993'), '10.5': ('1.20723407'")
s=s.replace("for nine radii","for ten radii").replace("two-sided certificates for ten radii (Taylor bounds with remainder).","two-sided certificates for ten radii (Taylor bounds with remainder). C(9.5) contains the published 1.208729927870391.")
s=s.replace("'floating point test of the inequalities and identities behind liminf C >= exp(phi). The bound itself is proved in proof.md.'","'floating point test of signs and structure only (identities to 2e-3 because of finite differences, not a precision check). liminf C >= exp(phi) is proved in proof.md.'")
s=s.replace("large N rests on Lemma 9 in proof.md)","large N rests on Lemma 9 in proof.md, whose threshold is not explicit)")
open('verify.py','w').write(s)
E
grep -n "want.items" -A4 verify.py; grep -n "wrong=" verify.py | head -3
P=/TOOLS/python3; mkdir -p ../probe/c95; OMP_NUM_THREADS=1 $P -I src/make_certs.py 9.5 ../probe/c95/c.json; python3 -I src/polish.py ../probe/c95/c.json runs/pol_9.5.json
python3 -I src/pack_certs.py .; (timeout 100 python3 -I verify.py > check_output.txt; echo exit $?; grep -E "CLAIM|ALL|9.5|SOME" check_output.txt) &
for N in "12 60 250 1000 3000" "10000" "20000" "30000"; do timeout 110 python3 -I src/big_n.py $PWD/verify.py $N > ../runs/bign_${N%% *}.log 2>&1 & done; wait; cat ../runs/bign_*.log
````

### TOOL RESULT  2026-12-29T19:18:12

````
32:    for k,(l,u) in want.items():
33-        C=iv.exp(phi_iv(k)); g=lo(C)>=hi(I(l)) and hi(C)<=lo(I(u))   # against the inner ends of the enclosures of the printed decimals
34-        ok&=g
35-        print('   rho=%d/4: computed [%s, %s], printed [%s, %s] %s'%(k,mp.nstr(lo(C),26),mp.nstr(hi(C),26),l,u,g))
36-    C=iv.exp(phi_iv(2)); bad=lo(C)>=mpf('1.1929107828'); ok&=not bad
102:    res=abs(f0-cost); wrong=abs(f0-(cost-2*cA))          # negative control: wrong sign of the defect term
9.5 iterations 4 C in 1.2087287427293278 1.2087287427485647 atoms 10 contacts 10
9.5 atoms 6 contacts 10 steps 4 last step 1.93e-49 C 1.208729927870391 1.208729927870391 min p 0.00484
exit 0
CLAIM 1: PASS  interval enclosure of exp(phi(pi rho/2)) for rho=1/4,1/2,3/4 as printed. That this is the limit is proved in proof.md.  [1s]
   explicit measure, r=3.5: f(0)=3.91621, sum of costs=3.91814. Charge=0.49954, r mod 1=0.5
CLAIM 2: PASS  floating point test of signs and structure only (identities to 2e-3 because of finite differences, not a precision check). liminf C >= exp(phi) is proved in proof.md.  [1s]
CLAIM 3: PASS  floating point test of Lemma 8 and exact test of coefficient signs at N=40. limsup C <= exp(phi) is proved in proof.md (Bishop-Mergelyan and Royden theorems cited).  [1s]
CLAIM 4: PASS  limsup C_n <= 1.21 from one explicit family of screens (its two hypotheses are checked rigorously, large N rests on Lemma 9 in proof.md, whose threshold is not explicit), and C(62.5) <= 1.2456 from one explicit measure.  [2s]
   r=9.5: C(r) in [1.20872992, 1.20872993]  dual True primal True
CLAIM 5: PASS  two-sided certificates for ten radii (Taylor bounds with remainder). C(9.5) contains the published 1.208729927870391.  [7s]
ALL PASS
[1]   Done                    ( timeout 100 python3 -I verify.py > check_output.txt; echo exit $?; grep -E "CLAIM|ALL|9.5|SOME" check_output.txt )
[2]   Done                    timeout 110 python3 -I src/big_n.py $PWD/verify.py $N > ../runs/bign_${N%% *}.log 2>&1
[3]   Done                    timeout 110 python3 -I src/big_n.py $PWD/verify.py $N > ../runs/bign_${N%% *}.log 2>&1
[4]-  Done                    timeout 110 python3 -I src/big_n.py $PWD/verify.py $N > ../runs/bign_${N%% *}.log 2>&1
[5]+  Done                    timeout 110 python3 -I src/big_n.py $PWD/verify.py $N > ../runs/bign_${N%% *}.log 2>&1
N=10000 negative weights 0 of 80037, most negative/largest 0.0, both precisions agree: True
N=12 negative weights 29 of 133, most negative/largest -0.113, both precisions agree: True
N=60 negative weights 52 of 517, most negative/largest -0.00792, both precisions agree: True
N=250 negative weights 84 of 2037, most negative/largest -0.00019, both precisions agree: True
N=1000 negative weights 120 of 8037, most negative/largest -1.18e-7, both precisions agree: True
N=3000 negative weights 131 of 24037, most negative/largest -5.26e-16, both precisions agree: True
N=20000 negative weights 0 of 160037, most negative/largest 0.0, both precisions agree: True
N=30000 negative weights 0 of 240037, most negative/largest 0.0, both precisions agree: True
````

### TOOL CALL Bash  2026-12-29T19:18:54

````
command:
cd /WORK/PC-9014034/out; cp proof.md ../probe/proof_before.md
cat > ../probe/edit.py <<'E'
import re
s=open('proof.md').read()
def r(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)
# --- w=+-i
r("- $A$ and $e$ are harmonic in $S$ and vanish on both lips of $I$. As functions of $w$ they extend smoothly to $|w|=1$.",
"""- $A$ and $e$ are harmonic in $S$ and vanish on both lips of $I$. As functions of $w$ they extend real analytically across the whole circle $|w|=1$, including $w=\\pm i$. Indeed the annulus $1<|w|<e^a$ does not meet the two rays, so it is the image of a part of $S$, and there $A$ and $e$ are harmonic functions of $w$. They tend to $0$ at every point of $|w|=1$. At $w=\\pm i$ this holds because $\\psi$ extends continuously to the closure of $S_l$ (as a map between closures in the plane, with the two lips of the slit counted separately), these points go to $\\pi/2\\pm i\\eta_0$ with $\\sqrt3\\sinh\\eta_0=1$, and the boundary data of $\\operatorname{Re}\\psi-\\frac\\pi2$, $A_l$ and $A_r$ on $\\operatorname{Re}\\psi=\\frac\\pi2$ are continuous with value $0$ at these points ($K(\\eta_0)=0$). By the Schwarz reflection principle $e(1/\\bar w)=-e(w)$ and $A(1/\\bar w)=-A(w)$ define harmonic extensions to $e^{-a}<|w|<e^a$. The coordinate $\\psi$ itself is not smooth at $w=\\pm i$, but it is not used there.""")
# --- step 5
r("The sum over $z$ converges in $C^1$ near $|w|=e^\\delta$, because $g_R(w,z)\\le\\mathrm{const}\\,(|z|-1)$ for $w$ near that circle and $z$ near the slit. Therefore",
"""
*Convergence.* Let $\\mathcal Q\\subset N_R$ be a compact annulus with $\\{|w|=e^\\delta\\}$ in its interior $\\mathcal Q^\\circ$ and without zeros of $B$, and let $1+2h<\\min_{\\mathcal Q}|w|$. For $w\\in\\mathcal Q$ the function $z\\mapsto g_R(w,z)=g_R(z,w)$ is harmonic in $1<|z|<1+2h$ and zero on $|z|=1$. By reflection it extends harmonically to a neighbourhood of $1\\le|z|\\le1+h$, with bounds that are uniform in $w\\in\\mathcal Q$. So $0\\le g_R(w,z)\\le c_{\\mathcal Q}(|z|-1)$ for $w\\in\\mathcal Q$, $1<|z|\\le1+h$. Only finitely many zeros of $B$ have $1+h<|z|<R$, since $B$ has no zero on $|w|=R$. As $\\sum(|z|-1)<\\infty$, the sum $\\sum_zg_R(w,z)$ converges uniformly on $\\mathcal Q$. Its terms are harmonic in $\\mathcal Q^\\circ$, and for harmonic functions uniform convergence implies uniform convergence of the gradients on compact subsets. So $T^A$ and $T^e$ can be applied term by term. In the same way $p_1$ and its gradient are integrals over $\\tau$ of $P_R(\\cdot,\\zeta)$ and its gradient, which are bounded for $w$ near the circle and $|\\zeta|=1$, so Fubini's theorem applies. Therefore""")
r("where $z$ runs over the zeros of $B$ in $N_R$, $\\sum_z(|z|-1)<\\infty$, and $p\\ge0$ is harmonic.",
"where $z$ runs over the zeros of $B$ in $N_R$ and $p\\ge0$ is harmonic. The sum is finite at some point $w_0$, and $g_R(w_0,z)\\ge c(|z|-1)$ with $c>0$ for $z$ near $|z|=1$, because the normal derivative of $g_R(w_0,\\cdot)$ on $|z|=1$ is positive (Hopf). So $\\sum_z(|z|-1)<\\infty$.")
# --- Lemma 5 decay
i=s.index("*Decay.* For large $v$"); j=s.index("*Definition of $f$.* Put")
s=s[:i]+"""*Decay of $b$.* The boundary data of $q$ are smooth and the pole is an interior point, so $q$ is smooth up to $\\operatorname{Re}u=0$, and $b$ is smooth. Let $v\\ge v_0$ with $v_0$ fixed and so large that $\\{0<x<\\pi/2\\}$ is the whole cross section of $S_l$ and the pole lies below. There $q$ is bounded and harmonic, $q=D_\\delta(v)$ at $x=0$ and $q=0$ at $x=\\pi/2$. We have $D_\\delta(v)=2\\delta e^{-v}+\\beta_1(v)$, where $\\beta_1$ and all its derivatives are $O(e^{-3v})$. The function $2\\delta e^{-v}\\cos x$ is harmonic with boundary values $2\\delta e^{-v}$ and $0$. Put
$$q=2\\delta e^{-v}\\cos x+\\beta_1(v)\\big(1-\\tfrac{2x}\\pi\\big)+Q,\\qquad \\Delta Q=-\\beta_1''(v)\\big(1-\\tfrac{2x}\\pi\\big),\\qquad Q=0\\text{ at }x=0,\\tfrac\\pi2 .$$
Let $c_k(v)=\\frac4\\pi\\int_0^{\\pi/2}Q\\sin(2kx)\\,dx$, $k\\ge1$. Then $c_k''-4k^2c_k=r_k$ with $|r_k|\\le Ce^{-3v}/k$, and the $c_k$ are bounded uniformly in $k$. The bounded solution is
$$c_k(v)=\\gamma_ke^{-2k(v-v_0)}-\\frac1{4k}\\int_{v_0}^\\infty e^{-2k|v-v'|}r_k(v')\\,dv',\\qquad|\\gamma_k|\\le C .$$
For $k\\ge2$ the integral term is $O(e^{-3v}/k^3)$, as $2k>3$. For $k=1$ it is $O(e^{-2v})$. Hence $\\sum_kk|c_k(v)|=O(e^{-2v})$ for $v\\ge v_0+1$, the sine series of $Q$ may be differentiated in $x$ term by term, and $\\partial_xQ(iv)=\\sum2kc_k(v)=O(e^{-2v})$. The derivative $c_k'$ solves the same equation with $r_k'$, which has the same bound, and with initial values that grow at most linearly in $k$. This growth is absorbed by $e^{-2k(v-v_0)}$ for $v\\ge v_0+1$. Repeating this, all $v$-derivatives of $\\partial_xQ(iv)$ are $O(e^{-2v})$. Since $\\partial_x(2\\delta e^{-v}\\cos x)=0$ at $x=0$, we get $b(v)=-\\frac2\\pi\\beta_1(v)+\\partial_xQ(iv)=O(e^{-2v})$ with all derivatives. By symmetry $b(v)=O(e^{-2|v|})$. The same computation gives $q=2\\delta e^{-v}\\cos x+O(e^{-2v})$ and the corresponding bound for $\\partial_vq$, uniformly in $x$.

"""+s[j:]
r("Expand in $\\cos2kx$. The mean satisfies $c_0''=O(e^{-2v})$ and is bounded, so it is a constant plus $O(e^{-2v})$. The coefficient $c_1$ satisfies $c_1''-4c_1=O(e^{-2v})$, so it is $O((1+v)e^{-2v})$. For $k\\ge2$, $c_k=O(e^{-2v}/k^2)$. So $f^+=2f_\\infty+O((1+v)e^{-2v})$, also for the $v$-derivative, since $b'$ satisfies the same bounds.",
"Put $\\ell(x)=x-x^2/\\pi$, so $\\ell'(0)=1$, $\\ell'(\\pi/2)=0$, and $Q^+=f^+-b(v)\\ell(x)$. Then $Q^+$ has zero normal derivative on both sides and $\\Delta Q^+=-b''\\ell+\\frac2\\pi b$. Expand $Q^+$ in $\\cos2kx$, $k\\ge0$, with coefficients $a_k(v)$. Then $a_k''-4k^2a_k=r_k$ with $r_0=O(e^{-2v})$ and $r_k=O(e^{-2v}/k^2)$ for $k\\ge1$. $a_0$ is bounded, so it is a constant $2f_\\infty$ plus $O(e^{-2v})$. The solution formula above gives $a_1=O((1+v)e^{-2v})$ and, for $k\\ge2$ and $v\\ge v_0+1$, $a_k=O(e^{-2k(v-v_0)})+O(e^{-2v}/k^4)$. So $f^+=2f_\\infty+O((1+v)e^{-2v})$. The same argument with $b'$ in place of $b$ gives $\\partial_vf^+=O((1+v)e^{-2v})$.")
# --- notation
s=s.replace("$D(v)=\\delta/\\cosh v$","$D_\\delta(v)=\\delta/\\cosh v$")
k=s.index("## 5."); k6=s.index("## 6."); t=s[k:k6]
t=t.replace("e^{-D(v)}","e^{-D_\\delta(v)}").replace("e^{-D(v)+","e^{-D_\\delta(v)+").replace("boundary values $D(v)$","boundary values $D_\\delta(v)$").replace("=D(v)$","=D_\\delta(v)$").replace("$D(v)\\ge","$D_\\delta(v)\\ge").replace("\\int\\varepsilon D","\\int\\varepsilon D_\\delta").replace("\\int\\kappa D","\\int\\kappa D_\\delta").replace("e^{-D}\\ge D/2","e^{-D_\\delta}\\ge D_\\delta/2").replace("Let $\\delta>0$ be small and","Let $\\delta>0$ be small (this is not the radius parameter of sections 3 and 4) and put")
# frequency f -> xi
for a,b in (("\\sum_fc_fe^{-ifu}$ with $f\\in","\\sum_\\xi c_\\xi e^{-i\\xi u}$ with $\\xi\\in"),("\\sum_fc_fe^{fv}e^{-i\\pi fk}","\\sum_\\xi c_\\xi e^{\\xi v}e^{-i\\pi\\xi k}"),("into classes $f\\in","into classes $\\xi\\in"),("by $f\\equiv d","by $\\xi\\equiv d"),("$e^{-i\\pi f}=","$e^{-i\\pi\\xi}="),("$f\\mapsto-f$","$\\xi\\mapsto-\\xi$")):
    assert t.count(a)==1,a; t=t.replace(a,b)
# auxiliary function y(u) in Lemma 5 -> varpi, q=x+iy' -> x1+i x2, surface X_0 -> M_+
for a,b in (("let $y(u)=f(u^*)","let $\\varpi(u)=f(u^*)"),("$y$ is bounded and harmonic, $y=0$","$\\varpi$ is bounded and harmonic, $\\varpi=0$"),("$\\partial_xy(iv)=b","$\\partial_x\\varpi(iv)=b"),("$y$ is a bounded harmonic","$\\varpi$ is a bounded harmonic"),("so $y=0$. Hence","so $\\varpi=0$. Hence"),
 ("write $q=x+iy'$","write $q=x_1+ix_2$"),("$p_{\\pm1}=|y'|/","$p_{\\pm1}=|x_2|/"),("sign of $y'$","sign of $x_2$"),("1-x-|y'|","1-x_1-|x_2|"),("1+x-|y'|","1+x_1-|x_2|"),("$|y'|\\le|\\alpha|$","$|x_2|\\le|\\alpha|$"),("$1-x\\ge1","$1-x_1\\ge1"),("$|y'|\\le c_1","$|x_2|\\le c_1"),("gives $x=1-2\\delta","gives $x_1=1-2\\delta"),("$y'=O(","$x_2=O(")):
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
t=t.replace("X_0","\\mathcal M_+")
t=t.replace("**The compact set.**","The symbol $y$ is used only for this function on $\\mathcal M$ and, with an index, for the approximants $y_\\eta$ below.\n\n**The compact set.**")
s=s[:k]+t+s[k6:]
r("Put $X=2\\cos u$,","The variable $X$ always means $2\\cos u$. Put $X=2\\cos u$,")
r("As $\\sqrt{b^2-y}\\le b-\\frac y{2b}$,","As $\\sqrt{b^2-x}\\le b-\\frac x{2b}$ for $0\\le x\\le b^2$,")
# --- section 8
r("Lemma 9(b) then gives $\\limsup C_n\\le1.21$. This does not use Lemmas 5 to 7.",
"Lemma 9(b) then gives $\\limsup C_n\\le1.21$. This does not use Lemmas 5 to 7. The statement is asymptotic. The threshold $N_0$ of Lemma 9 is not explicit, and for this family it is larger than 3000. For moderate $N$ some coefficients of $F_N$ are negative, so $F_N$ is then not the transform of a measure and gives no bound on $C(N+4.5)$. In 60 and 120 digit arithmetic (`src/big_n.py`, output in `runs/big_n.txt`) there are 29, 52, 84, 120 and 131 negative coefficients at $N=12,60,250,1000,3000$, and none at $N=10000,20000,30000$. These counts are observations and are not used in the proof.")
r("For nine radii the file","For ten radii the file")
r("A cosine sum $\\sum c_i\\cos(f_ix)$","A cosine sum $\\sum c_i\\cos(\\xi_ix)$"); r("\\max|f_i|\\varrho","\\max|\\xi_i|\\varrho"); r("(1+\\max|f_i|)","(1+\\max|\\xi_i|)")
r("The minimum is attained by weak compactness.","The minimum is attained by weak compactness.")
open('proof.md','w').write(s)
E
python3 ../probe/edit.py && sed -n '/^## 5/,/^## 6/p' proof.md | grep -nE "\bD\b[^_]|\\bf\\\\in|y'" | cut -c1-200 | head -20; grep -n ";" proof.md | head; diff <(tr ' ' '\n' <../probe/proof_before.md | wc -l) <(tr ' ' '\n' <proof.md | wc -l)
````

### TOOL RESULT  2026-12-29T19:18:54

````
1c1
< 5258
---
> 5865
````

### TOOL CALL Bash  2026-12-29T19:19:11

````
command:
cd /WORK/PC-9014034/out; python3 - <<'E'
s=open('proof.md').read()
i=s.index("**Lemma 5.**"); j=s.index("*Definition of $B$.*"); t=s[i:j]
t=t.replace("Q^+","\\mathsf Z^+").replace("+Q,","+\\mathsf Z,").replace("\\Delta Q=","\\Delta\\mathsf Z=").replace("Q=0\\text","\\mathsf Z=0\\text").replace("}Q\\sin","}\\mathsf Z\\sin").replace("series of $Q$","series of $\\mathsf Z$").replace("\\partial_xQ(iv)","\\partial_x\\mathsf Z(iv)").replace("\\ell","\\varsigma")
s=s[:i]+t+s[j:]
a="these points go to $\\pi/2\\pm i\\eta_0$ with $\\sqrt3\\sinh\\eta_0=1$, and the boundary data of $\\operatorname{Re}\\psi-\\frac\\pi2$, $A_l$ and $A_r$ on $\\operatorname{Re}\\psi=\\frac\\pi2$ are continuous with value $0$ at these points ($K(\\eta_0)=0$)."
assert a in s
s=s.replace(a,"these points go to $\\pi/2\\pm i\\eta_0$ with $\\sqrt3\\sinh\\eta_0=1$, and $\\operatorname{Re}\\psi-\\frac\\pi2$, $A_l$ and $A_r$ are continuous there with value $0$, since $K(\\eta_0)=0$.")
open('proof.md','w').write(s)
import re
b=s[s.index("**Lemma 5.**"):s.index("*Definition of $B$.*")]
print(len(re.findall(r"Q",b)),s.count('$$')%2, s.count('$')%2)
E
sed -n '/^\*Decay of/,/^\*Definition of \$f/p' proof.md; grep -n "varpi\|mathsf Z^+" proof.md | cut -c1-500; grep -n "D(v)" proof.md | cut -c1-160
````

### TOOL RESULT  2026-12-29T19:19:11

````
0 0 0
*Decay of $b$.* The boundary data of $q$ are smooth and the pole is an interior point, so $q$ is smooth up to $\operatorname{Re}u=0$, and $b$ is smooth. Let $v\ge v_0$ with $v_0$ fixed and so large that $\{0<x<\pi/2\}$ is the whole cross section of $S_l$ and the pole lies below. There $q$ is bounded and harmonic, $q=D_\delta(v)$ at $x=0$ and $q=0$ at $x=\pi/2$. We have $D_\delta(v)=2\delta e^{-v}+\beta_1(v)$, where $\beta_1$ and all its derivatives are $O(e^{-3v})$. The function $2\delta e^{-v}\cos x$ is harmonic with boundary values $2\delta e^{-v}$ and $0$. Put
$$q=2\delta e^{-v}\cos x+\beta_1(v)\big(1-\tfrac{2x}\pi\big)+\mathsf Z,\qquad \Delta\mathsf Z=-\beta_1''(v)\big(1-\tfrac{2x}\pi\big),\qquad \mathsf Z=0\text{ at }x=0,\tfrac\pi2 .$$
Let $c_k(v)=\frac4\pi\int_0^{\pi/2}\mathsf Z\sin(2kx)\,dx$, $k\ge1$. Then $c_k''-4k^2c_k=r_k$ with $|r_k|\le Ce^{-3v}/k$, and the $c_k$ are bounded uniformly in $k$. The bounded solution is
$$c_k(v)=\gamma_ke^{-2k(v-v_0)}-\frac1{4k}\int_{v_0}^\infty e^{-2k|v-v'|}r_k(v')\,dv',\qquad|\gamma_k|\le C .$$
For $k\ge2$ the integral term is $O(e^{-3v}/k^3)$, as $2k>3$. For $k=1$ it is $O(e^{-2v})$. Hence $\sum_kk|c_k(v)|=O(e^{-2v})$ for $v\ge v_0+1$, the sine series of $\mathsf Z$ may be differentiated in $x$ term by term, and $\partial_x\mathsf Z(iv)=\sum2kc_k(v)=O(e^{-2v})$. The derivative $c_k'$ solves the same equation with $r_k'$, which has the same bound, and with initial values that grow at most linearly in $k$. This growth is absorbed by $e^{-2k(v-v_0)}$ for $v\ge v_0+1$. Repeating this, all $v$-derivatives of $\partial_x\mathsf Z(iv)$ are $O(e^{-2v})$. Since $\partial_x(2\delta e^{-v}\cos x)=0$ at $x=0$, we get $b(v)=-\frac2\pi\beta_1(v)+\partial_x\mathsf Z(iv)=O(e^{-2v})$ with all derivatives. By symmetry $b(v)=O(e^{-2|v|})$. The same computation gives $q=2\delta e^{-v}\cos x+O(e^{-2v})$ and the corresponding bound for $\partial_vq$, uniformly in $x$.

*Definition of $f$.* Put
148:*Proof of (b).* On $S_l$ let $\varpi(u)=f(u^*)-f(u)-q(u)$. The poles cancel, $\varpi$ is bounded and harmonic, $\varpi=0$ on the slit and on $\operatorname{Re}u=\pi/2$ (where $u^*=u$), and $\partial_x\varpi(iv)=b(v)-0-b(v)=0$. After even reflection in $\operatorname{Re}\psi=0$, $\varpi$ is a bounded harmonic function in the strip $|\operatorname{Re}\psi|<\pi/2$ with zero boundary values, so $\varpi=0$. Hence $f(\pi+iv)-f(iv)=D_\delta(v)$.
150:*Proof of (c) for $|B|$.* Let $f^+(u)=f(u^*)+f(u)$ on $S_l$. For large $v$ it is bounded and harmonic for $0<x<\pi/2$, with $\partial_xf^+=b(v)$ at $x=0$ and $\partial_xf^+=0$ at $x=\pi/2$. Put $\varsigma(x)=x-x^2/\pi$, so $\varsigma'(0)=1$, $\varsigma'(\pi/2)=0$, and $\mathsf Z^+=f^+-b(v)\varsigma(x)$. Then $\mathsf Z^+$ has zero normal derivative on both sides and $\Delta \mathsf Z^+=-b''\varsigma+\frac2\pi b$. Expand $\mathsf Z^+$ in $\cos2kx$, $k\ge0$, with coefficients $a_k(v)$. Then $a
81:$$f=r\operatorname{Re}\chi-\log|2G|\quad\text{on }S,\qquad D(v)=\log G(iv)-\log|G(\pi+iv)|=f(\pi+iv)-f(iv)\ge0,$$
````

### TOOL CALL Bash  2026-12-29T19:19:20

````
command:
cd /WORK/PC-9014034/out; (for N in "12 60 250 1000 3000" "10000" "20000" "30000"; do cat ../runs/bign_${N%% *}.log; done) > runs/big_n.txt
python3 - <<'E'
import json
s=open('README.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
r("and Lemma 9 of `proof.md` covers all large radii.","and Lemma 9 of `proof.md` covers all sufficiently large radii. The threshold is not explicit. It lies above $N=3000$ for this family (radius $N+4.5$). At $N=12,60,250,1000,3000$ some weights are negative, so those members are not measures. A high precision computation finds only positive weights at $N=10000,20000,30000$ (`runs/big_n.txt`).")
r("One explicit measure of a smaller family gives $C(62.5)\\le1.2456$.","One member of a smaller family, with 501 exactly positive weights, is a genuine measure and gives $C(62.5)\\le1.2456$.")
r("for $r=3.5, 6.5, 10.5,","for ten radii, $r=3.5, 6.5, 9.5, 10.5,")
r("The program tests its inequalities and the two exact identities in floating point on one explicit measure.","The program tests its inequalities at random points, and the signs and structure of the two exact identities on one explicit measure. This is a floating point test with tolerance $2\\cdot10^{-3}$, not a precision check.")
r("Our independent computation at $r=9.5$ agrees with its value $1.208729927870391$.","Our certificate at $r=9.5$ proves $C(9.5)\\in[1.20872992,1.20872993]$, which contains its value $1.208729927870391$ for $n=10$. The uncertified high precision value behind our certificate (`runs/pol_9.5.json`) agrees with all its printed digits.")
open('README.md','w').write(s)
d=json.load(open('summary.json'))
d['result']=d['result'].replace("one explicit family of screens gives $\\limsup C_n\\le 1.21$, and two-sided certificates enclose $C(r)$ within $10^{-8}$ at nine radii.","one explicit family of screens gives $\\limsup C_n\\le 1.21$ (an asymptotic statement, its members are measures only from a large radius on), and two-sided certificates enclose $C(r)$ in intervals of width $10^{-8}$ at ten radii.")
assert "ten radii" in d['result']
d['checker_note']="verify.py encloses the constant in interval arithmetic and checks rigorously the hypotheses of one explicit family of screens and ten finite two-sided certificates. The lemmas and identities of the proof are only tested in floating point. The convergence itself rests on the written proof in proof.md."
d['notes'].insert(4,"The bound 1.21 from the explicit family is asymptotic. Its threshold is not explicit and lies above N = 3000 (radius N + 4.5), where some weights are still negative.")
json.dump(d,open('summary.json','w'),indent=1)
L=open('log.md').read()
for a,b in (("- 2026-12-29, between 18:33 and 18:49 UTC. Found short","- 2026-12-29 18:42 UTC. Found short"),("- 2026-12-29, between 18:33 and 18:49 UTC. Linear","- 2026-12-29 18:42 UTC. Linear")): assert a in L; L=L.replace(a,b)
open('log.md','w').write(L)
E
grep -n "between" log.md | cut -c1-160
python3 -I src/polish.py runs/pol_9.5.json ../probe/c95/again.json; ls src
````

### TOOL RESULT  2026-12-29T19:19:20

````
12:- 2026-12-29, between 18:33 and 18:49 UTC. Dead end avoided: the bound for log|W| on the right side of the strip is false in the form first planned. Replaced
15:- 2026-12-29, between 18:52 and 18:59 UTC. Repeated the search for prior work (three web searches, citing papers, public issues). Nothing on the limit.
9.5 atoms 6 contacts 10 steps 1 last step 7.52e-58 C 1.208729927870391 1.208729927870391 min p 0.00484
big_n.py
extremal_test.py
family_lp.py
lp_scan.py
make_certs.py
pack_certs.py
phi.py
polish.py
````

### TOOL CALL Bash  2026-12-29T19:19:37

````
command:
cd /WORK/PC-9014034/out; python3 - <<'E'
L=open('log.md').read()
def r(a,b):
    global L
    assert L.count(a)==1,a; L=L.replace(a,b)
r("- 2026-12-29, between 18:33 and 18:49 UTC. Dead end","- 2026-12-29 18:45 UTC (latest possible time). Dead end")
r("- 2026-12-29, between 18:52 and 18:59 UTC. Repeated","- 2026-12-29 18:59 UTC (latest possible time). Repeated")
r("Both repaired (Newton polish in 60 digits).","The values were corrected at 18:51 UTC and the certificates polished by Newton's method in 60 digits at 18:52 UTC.")
r("A linear program with a margin and a finer grid repaired it.","A linear program with a margin and a finer grid repaired it at 18:53 UTC.")
open('log.md','w').write(L)
E
rm -rf src/__pycache__; python3 -I src/pack_certs.py .; time python3 -I verify.py > check_output.txt; echo exit $?; T=$(date -u '+%Y-%m-%d %H:%M UTC')
python3 -I /TOOLS/list_issues.py PC-9014034 | head -2
cat >> log.md <<E
- $T. Revision after an internal review, which found no error in the result. Seven minor points handled.
  - Claim 4: stated that the threshold of the family with limsup at most 1.21 is not explicit and above N = 3000. New program src/big_n.py counts negative weights (131 at N = 3000, none at N = 10000, 20000, 30000).
  - Added the certificate for r = 9.5, which was computed earlier but was missing from the folder. It contains the published C_10.
  - Claim 2 is described as a test of signs and structure with tolerance 2e-3.
  - proof.md: clashing symbols renamed. The decay of b in Lemma 5, the smoothness at w = i and w = -i, and the convergence of the Green sum in section 4 are now written out.
  - Time ranges in this log replaced by single times. The first two come from file times. Two entries carry the latest possible time.
  - verify.py: the printed interval of claim 1 is compared with the inner ends of its enclosures.
  - Checker rerun: all five claims pass. Public issue search: no issue names the problem.
E
rm -rf src/__pycache__; grep -c "PASS " check_output.txt; tail -1 check_output.txt; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user" . | head; grep -n ";" README.md log.md sources.md proof.md runs/big_n.txt| head; python3 -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']));print(d['result'][-420:])"; grep -n "nine" README.md proof.md summary.json verify.py; du -sh .
echo "Revision 19:3x: all 7 review points fixed, see out/log.md" >> ../notes.md
````

### TOOL RESULT  2026-12-29T19:19:45

````
real	0m7.281s
user	0m7.229s
sys	0m0.048s
exit 0
0 issue(s) name PC-9014034
5
ALL PASS
[setup value] full solution 84
1 and concavity makes one zero optimal. The upper bound constructs discrete screens with positive weights whose normalized transforms approach the extremal function. Independent finite checks: one explicit family of screens gives $\limsup C_n\le 1.21$ (an asymptotic statement, its members are measures only from a large radius on), and two-sided certificates enclose $C(r)$ in intervals of width $10^{-8}$ at ten radii.
224K	.
````

## ASSISTANT  2026-12-29T19:19:47

Done.
