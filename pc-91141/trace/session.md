# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91141. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T11:52:19 to 2026-12-27T12:32:07.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T11:52:19

[Instruction text removed. It starts the work on PC-91141 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T11:52:22

````
command:
cd /WORK/PC-9010113; date -u; ls -la . input out 2>&1 | head -50; wc notes_plan.md notes_statement.md notes_literature.md; sed -n 1,80p notes_plan.md; python3 -I /TOOLS/list_issues.py PC-9010113 | head -40
````

### TOOL CALL Bash  2026-12-27T11:52:23

````
command:
cd /WORK/PC-9010113; head -c 9000 notes_statement.md; echo; echo =====; head -c 8000 notes_literature.md
````

### TOOL RESULT  2026-12-27T11:52:23

````
Sun Dec 27 11:52:22 UTC 2026
.:
total 128
drwxrwxr-x   7 user user  4096 Dec 27 11:52 .
drwxrwxr-x 831 user user 36864 Dec 27 11:51 ..
-rw-rw-r--   1 user user  4472 Dec 27 09:35 notes_statement.md
-rw-rw-r--   1 user user 11145 Dec 27 10:16 code_search.md
drwxrwxr-x   4 user user  4096 Dec 27 10:18 dl
drwxrwxr-x   2 user user  4096 Dec 27 09:25 input
drwxrwxr-x   2 user user  4096 Dec 27 09:35 out
-rw-rw-r--   1 user user  3135 Dec 27 09:35 notes_plan.md
-rw-rw-r--   1 user user  5320 Dec 27 10:22 notes_literature.md
drwxrwxr-x   3 user user  4096 Dec 27 10:18 runs
drwxrwxr-x   3 user user  4096 Dec 27 09:34 scripts

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 09:25 .
drwxrwxr-x 7 user user 4096 Dec 27 11:52 ..
-rw-rw-r-- 1 user user    2 Dec 27 09:25 accepted_results.json
-rw-rw-r-- 1 user user 6522 Dec 27 09:25 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 09:25 proposal_comments.md
-rw-rw-r-- 1 user user 6392 Dec 27 09:25 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 09:25 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 09:25 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 09:35 .
drwxrwxr-x 7 user user 4096 Dec 27 11:52 ..
-rw-rw-r-- 1 user user  925 Dec 27 10:22 log.md
-rw-rw-r-- 1 user user 1163 Dec 27 10:22 sources.md
   46   544  3135 notes_plan.md
   57   657  4472 notes_statement.md
   35   804  5320 notes_literature.md
  138  2005 12927 total
[setup line removed]

## Main target
Theorem. The answer is NO. At n=5 there is a fixed pair of centered 5-atom probabilities on a line with P_mu = P_nu everywhere, and with
first moment discrepancy orders p=7 (mu against nu) and q=5 (mu against nu^-). So p+q = 12 > 2n = 10. Under contraction by h,
E = O(h^12) and d = h d(1), so d^10/E tends to infinity and no C_5 exists.
Second target: the same for every n>=5 (found numerically for n=5..22). n=4 is not decided.

## What counts as settled
The statement says "A disproof must work at one fixed n". The exact n=5 pair settles it. The proposal itself names p+q>2n as the test.
All n>=5 and the status of n=4 would make the answer more complete, but are not needed.

## Routes
A. Tuned grid factors with one cancellation (works).
 1. Factors c (s sites) and b (r sites), unit grid, odd centred moments zero below 2s-1 and 2r-1. One free parameter each. Known form, note section 11.
 2. U=c*b and V=c*rev(b) have equal autocorrelation, with p=2r-1, q=2s-1, p+q=2(r+s)-2. Routine.
 3. Full support has r+s-1 sites. Kill one interior site in U and one in V: two equations, two unknowns. Then n=r+s-2 and p+q=2n+2. New step, DONE for n=5.
 4. Positivity of the other sites. DONE exactly for n=5, to 40 digits for n=6..22.
 5. E=O(h^(p+q)) for equal pair data. Routine, identity in notes_statement.md.
B. The same for all n>=5: needs an existence argument for the zero pair with positivity for general (s,r). Open. The pattern U_2=V_1=0 with r near s looks best.
C. Proof of the bound for n=4: finite list of homometric 4-atom types plus a uniform estimate. Open, optional.

## Probe
- scripts/scan.py, scripts/alln.py: solutions for every n=5..22, none for n=4 in the scanned parameter range.
- scripts/exact5.py: exact arithmetic in a cubic number field. Signs, mass, homometry and orders p=7, q=5 all confirmed.
- scripts/verify.py: 60 digits. Direct sup of T on a grid gives log-slope 11.99998 in h. d^10/E grows from 972 (h=1) to 990272 (h=1/32).
- scr
[... 1114 more characters cut ...]
````

### TOOL RESULT  2026-12-27T11:52:23

````
# Brief for PC-9010113

## Statement (copied)
Each image mu is a probability on the closed unit disk of R^2 supported on at most n points, with barycenter 0. No minimum separation or flux.
V_mu(t)=int e^{it.x} dmu, P_mu=|V_mu|^2 on |t|<=1, T_mu(s,t)=Re[V_mu(s)V_mu(t)V_mu(-s-t)] on |s|,|t|,|s+t|<=1.
E=sup|T_mu-T_nu|, d=min{W_1(mu,nu),W_1(mu,nu^-)}, nu^- = inversion through 0.
Question: for each integer n>=4, is there a finite C_n such that P_mu=P_nu implies d^{2n}<=C_n E?
"A disproof must work at one fixed n. Identical pair data are required at every baseline in the disk."
The proposal accepts as disproof: a fixed centered line pair, identical weighted differences, first moment discrepancy orders p,q with p+q>2n.

## Answer found: NO, already at n=5
f(t)=10t^3-79t^2+188t-135 (irreducible). tau = its root in (4.16,4.17) = 4.16298731183343062971...
sigma=(22tau-54)/(5tau-9)=3.18120378151103...
c_k proportional to (-1)^{s-1-k}/(k!(s-1-k)! prod_{j=0}^{s-1}(k+j-tau)), s=3, k=0..2, normalized to sum 1.
b_k is the same formula with r=4 and sigma.
c = (0.01579601464, -0.1130856852, 1.097289671)   (c has one negative weight, this is what the note's class excludes)
b = (0.03498181228, 0.4077361534, 0.4889803655, 0.06830166876)
U = c*b      = (0.00055257322, 0.00248466404, 0, 0.393186884, 0.528829163, 0.0749467156)  on sites 0..5
V = c*rev(b) = (0.00107889416, 0, 0.0260906422, 0.490996555, 0.443448727, 0.0383851813)
Equations: U_2=0 is 5g^2t^2-23g^2t+18g^2-21gt^2+75gt-18g+10t^2-10t=0. V_1=0 is 5gt-9g-22t+54=0. Resultant in t: -72(t-9)f(t).
mu, nu: center U, V at their means and scale by h/8 (largest centered distance is 3.672 grid steps, so the support is in the unit disk).
Orders: moments of mu-nu vanish through 6 and not at 7 (p=7). Moments of mu-nu^- vanish through 4 and not at 5 (q=5).
At scale 1/8: d(1)=0.0353083, Delta_7=-1.48643e-7, Sigma_5=-2.7459e-5.

## Proof that E=O(h^12) (self-contained)
X=V_mu(s)V_mu(t)V_mu(-s-t), Y the same for nu. Equal P gives |X|=|Y|, so (X-Y)(X-conj Y)=2X(Re X-Re Y).
Moment orders give X-Y=O(h^7) and X-conj Y=O(h^5), uniformly on the data domain. |X|>=cos^3(1) by the support bound (centering is not needed there).
So E<=C h^12, while d=h d(1) with d(1)>0. Hence d^10/E >= c h^{-2}. A lower bound on E is not needed.
Leading coefficient check on (t,t,-2t): note section 12, last display.

## Why it works
A factor with s sites and this weight formula has zero odd centred moments below order 2s-1. tau is twice its center.
Convolution keeps the first differing order, so p+q=2(r+s)-2. Without cancellation there are r+s-1 sites and p+q=2n.
One cancelled site in each image gives n=r+s-2 and p+q=2n+2. The factor c must have a negative weight.

## Other n (runs/alln.log, 40 digits, not yet exact)
Columns: s, r, zero index in U, zero index in V, tau, sigma.
n=6: 3,5,2,1, 4.0534735, 4.7100675.   n=7: 3,6,2,2, 4.1721338, 5.4718449.   n=8: 3,7,3,2, 4.3271225, 6.2319924.
n=9: 4,7,2,2, 5.3444716, 6.6745668.   n=10: 5,7,2,1, 6.163165, 6.5444319.   Every n through 22 has at least two.
n=4: none on this family. Local search over all grid support pairs with span <=9 also found none (runs/n4.log, evidence only).

## Suggested work, in order
1. Write the n=5 theorem with an exact checker (standard library fractions, cubic field, rational intervals for signs). Start from scripts/exact5.py.
2. Certify n=6..22 with interval Newton or the same elimination.
3. Try all n>=5. Try U_2=V_1=0 with r close to s and an intermediate value argument.
4. Optional: n=4, and whether p+q can exceed 2n+2 (upper limit from the note is 4n-4).

## The bar and source notes
- dl/note/proof.md (pinned commit 8133885c): Theorem I section 3, finite reduction section 7, class r+s<=n+1 section 9,
  tuned factors section 11, contraction and p+q>2n test section 12, signed-factor warning section 13. Its search (section 22) used weights 1..4 only and saw p+q=6.
- dl/note/triples.py: proposers' rational checker. Our pair is not rational, so it cannot be fed in d
[... 5794 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T11:52:26

````
command:
cd /WORK/PC-9010113; python3 -I -c "
import json
d=json.load(open('input/problem.json'))
for k,v in d.items(): print('##',k,':',str(v)[:3500])
"; cat input/proposal_comments.md; ls -R scripts runs dl | head -40; wc dl/note/*; cat out/log.md out/sources.md
````

### TOOL RESULT  2026-12-27T11:52:27

````
## no : 9010113
## id : PC-9010113
## title : [Newly posed problem] How well can three-photon correlations resolve stellar images with identical two-photon signals?
## type : pending proposal
## proposal_issue : 10113
## note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
## statement : ### Origin

Newly posed from my own research

### Field

Observational astrophysics — stellar intensity interferometry and angular resolution.

### Statement

Consider ideal narrow-band intensity interferometry of chaotic light in a single polarization. Work in dimensionless sky and baseline coordinates. Each image $\mu$ is a probability on the closed unit disk of $\mathbb R^2$ supported on at most $n$ points, centered at its flux barycenter ($\int x\,d\mu=0$). Impose no minimum separation or lower bound on individual flux. Write
$$
 V_\mu(t)=\int e^{it\cdot x}\,d\mu(x),\qquad P_\mu(t)=|V_\mu(t)|^2,
$$
$$
 T_\mu(s,t)=\Re[V_\mu(s)V_\mu(t)V_\mu(-s-t)].
$$
The pair signal $P$ is known on $|t|\le1$. The extra term $2T$ in the normalized third-order correlation is measured on $|s|,|t|,|s+t|\le1$. Use Euclidean norms. For two images put
$$
 E=\|T_\mu-T_\nu\|_\infty,\qquad
 d=\min\{W_1(\mu,\nu),W_1(\mu,\nu^-)\}.
$$
Here $\nu^-$ inverts all positions through zero and $W_1$ is the minimum mean Euclidean displacement over couplings of the two flux distributions.

**For each integer $n\ge4$, is there a finite constant $C_n$ such that for every such pair**
$$
                P_\mu=P_\nu\quad\Longrightarrow\quad d^{2n}\le C_n E\ ?
$$
A disproof must work at one fixed $n$. Identical pair data are required at every baseline in the disk.

### Best known result

[Zmija et al., Eqs. (4)–(7)](https://arxiv.org/abs/2512.13485v1) describe the signals, including the cosine rather than a signed closure phase. Generic uniqueness for sparse sources from Fourier intensities [Beinert and Plonka, Theorem 3.1](https://arxiv.org/abs/1701.08947v1) does not control this worst case.

Our note for review proves $d^{4n-4}\lesssim_n E$ at identical pair data and gives examples with $E\asymp_n d^{2n}$ as $d\to0$. The proposed $2n$ bound holds on a common line grid of span at most $n-1$ steps up to translations, for certain more general convolution factors, and for three sources without extra assumptions. If pair signals can change too, the power $4n-4$ is sharp with $E$ replaced by $E+\|P_\mu-P_\nu\|_\infty$.

### What has been tried

Projection reduces the problem to a line. There, exact pair agreement is equality of the two weighted difference distributions. For each orientation take the maximum absolute moment discrepancy through degree $2n-1$. We show $E$ is comparable to the product of these two maxima. Flipping a convolution factor gives sharp grid examples, but cancellations can leave fewer occupied sites than the factor count suggests. The examples saturating the two-error estimate have unequal pair data.

### Why it matters

Three-photon correlations can be much harder to measure than pair correlations. This limiting experiment asks how third-order precision alone limits our ability to resolve a compact group of stars whose entire two-photon signal has already been fixed.

### How an answer can be checked

A proof could establish the finite moment inequality in §7 uniformly through all collisions and vanishing fluxes. A disproof could exhibit a fixed pair of centered line images with identical weighted differences and first moment discrepancy orders $p,q$ in the two orientations satisfying $p+q>2n$. Common contraction then violates the bound. Our rational checker verifies those conditions and compares the leading term with a direct sum over triples. Families of varying shape are also allowed.

### Sources

[Malvimat, Wucknitz and Saha](https://arxiv.org/abs/1304.3
# Comments on proposal #10113 (1)

## Schuture, 2026-12-27T02:38:12Z

Thank you for proposing this problem to Physics Commons.

Wha
[... 3721 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T11:52:27

````
command:
cd /WORK/PC-9010113; grep -n '^#' dl/note/proof.md; python3 -I /TOOLS/list_issues.py PC-10113 | head; python3 -I /TOOLS/list_issues.py --comments 10113 PC-9010113 | tail -15; wc -l scripts/*.py; cat scripts/exact5.py | head -150
````

### TOOL RESULT  2026-12-27T11:52:29

````
1:# Resolving stellar images with identical two-photon data
6:## 1. Why compare the two orders separately?
20:## 2. Model and proposed question
48:## 3. Results and notation
74:## 4. Reduction from the sky to a line
94:## 5. A uniform estimate for exponential sums
119:## 6. Observable bounds on oriented moments
149:## 7. An equivalent finite problem
175:## 8. Transport from moments with and without a fixed span
198:## 9. A class where the proposed power is sharp
216:## 10. Consequences for grid images and for three sources
228:## 11. Positive factors with delayed odd terms
259:## 12. What contraction does to a fixed pair
278:## 13. Why the factor count matters
292:## 14. Unequal precision and the top odd moment
311:## 15. Removing the highest product: orthogonality
338:## 16. Removing the highest product: parity
369:## 17. Completion of the two-error upper bound
395:## 18. A second check by interpolation at the atoms
417:## 19. A pair that saturates the two-error bound
442:## 20. Determinant cancellation
470:## 21. Reading off the observable power
489:## 22. Exact tests and possible counterexamples
501:## 23. Sources and scope
0 issue(s) name PC-10113
Schuture, 2026-12-27T02:38:12Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

Schuture, 2026-12-27T10:21:36Z
  Thank you for proposing this problem. It has been accepted as PC-91141 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #10113
   39 scripts/alln.py
   36 scripts/exact5.py
   42 scripts/n4.py
   47 scripts/scan.py
   45 scripts/verify.py
  209 total
# exact n=5 certificate in Q[t]/(10t^3-79t^2+188t-135), t in (4.16,4.17), g=(22t-54)/(5t-9)
import sympy as sp
from math import factorial as F
t=sp.symbols('t'); f=sp.Poly(10*t**3-79*t**2+188*t-135,t)
print('irreducible',f.is_irreducible,'roots in (4.16,4.17):',f.count_roots(sp.Rational(416,100),sp.Rational(417,100)))
red=lambda e:(lambda n,d:sp.Poly(n,t).mul(sp.invert(sp.Poly(d,t),f)).rem(f))(*sp.fraction(sp.together(e)))
g=(22*t-54)/(5*t-9)
def w(s,x):
    v=[red(sp.Rational((-1)**(s-1-k),F(k)*F(s-1-k))/sp.prod([k+j-x for j in range(s)])) for k in range(s)]
    z=sp.invert(sum(v,sp.Poly(0,t)),f); return [(a*z).rem(f) for a in v]
c,b=w(3,t),w(4,g)
def conv(a,b):
    U=[sp.Poly(0,t)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): U[i+j]=(U[i+j]+x*y).rem(f)
    return U
U,V=conv(c,b),conv(c,b[::-1])
lo,hi=f.intervals(eps=sp.Rational(1,10**25))[-1][0]
def sgn(p):
    if p.is_zero: return 0
    co=p.all_coeffs(); m=(lo+hi)/2; r=(hi-lo)
    B=r*sum(abs(a)*i*sp.Integer(5)**(i-1) for i,a in enumerate(co[::-1]) if i)
    v=p.eval(m); assert abs(v)>B; return 1 if v>0 else -1
print('sign U',[sgn(p) for p in U],'V',[sgn(p) for p in V])
print('mass',sum(U,sp.Poly(0,t)).rem(f).as_expr(),sum(V,sp.Poly(0,t)).rem(f).as_expr())
ac=lambda W:[sum(((W[i]*W[i+k]).rem(f) for i in range(6-k)),sp.Poly(0,t)) for k in range(6)]
print('homometric',all((x-y).rem(f).is_zero for x,y in zip(ac(U),ac(V))))
def mom(W,k):
    m=sum((W[i]*i for i in range(6)),sp.Poly(0,t)); s=sp.Poly(0,t)
    for i in range(6):
        q=sp.Poly(1,t)
        for _ in range(k): q=(q*(sp.Poly(i,t)-m)).rem(f)
        s=(s+q*W[i]).rem(f)
    return s
M=[(mom(U,k),mom(V,k)) for k in range(1,10
[... 138 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T11:54:03

````
command:
cd /WORK/PC-9010113; for q in PC-91141 PC-9010113; do python3 -I /TOOLS/list_issues.py $q | head -5; done; sed -n 48,227p dl/note/proof.md
````

### TOOL CALL Bash  2026-12-27T11:54:04

````
command:
cd /WORK/PC-9010113; sed -n 228,292p dl/note/proof.md; sed -n 489,517p dl/note/proof.md; tail -12 runs/n4.log
````

### TOOL RESULT  2026-12-27T11:54:04

````
#10640 by QingyunQian, 2026-12-27T10:52:43Z, labels type:solution,needs-info
  [PC-91141] Solution: Disproof via signed convolution dual cancellation at n = 5 and n = 6
  Result: Complete disproof (No): at n = 5 (and likewise at n = 6), no finite constant C_n exists such that P_mu = P_nu implies d(mu, nu)^{2n} <= C_n ||T_mu - T_nu||_infty for all centered n-point probability measures on the closed unit disk of R^2. Over the irreducible cubic field 40*tau^3 - 92*tau^2 - 290*tau + 27 = 0 with tau in (9/100, 91/1000) and s = (13 + 2*tau)/(14 - 20*tau) > 1, convolving a signed 3-point factor A(s) (first nonzero odd moment q = 5) with a positive 4-point factor B(tau) (first nonzero odd moment p = 7) achieves simultaneous dual cancellation (A * B)_2 = 0 and (A * B^-)_1 = 0, 

1 issue(s) name PC-91141
0 issue(s) name PC-9010113
## 3. Results and notation

Write $E=\|T_\mu-T_\nu\|_\infty$, $D=\|P_\mu-P_\nu\|_\infty$ and $e=D+E$. Set
$$
   U_n(\epsilon)=\sup_{D=0,\ E\le\epsilon} d,\qquad
   A_n(\epsilon)=\sup_{e\le\epsilon} d.
$$
Here and below constants in $\lesssim$ and $\asymp$ may depend on $n$. The following bounds concern $\epsilon\downarrow0$ for fixed $n\ge3$.

**Theorem I (exact pair signal).**
$$
   \epsilon^{1/(2n)}\ \lesssim\ U_n(\epsilon)\
             \lesssim\ \epsilon^{1/(4n-4)}.
$$
The lower bound is attained in order on a line with $n$ equally spaced positions per image. For images on a common step grid with span at most $n-1$ steps, allowing independent translations, the stronger upper bound $d^{2n}\lesssim E$ holds when $D=0$. It holds also for a class of signed convolution factors specified in §9. For $n=3$ it holds without further hypotheses.

**Theorem II (both signals perturbed).**
$$
                       A_n(\epsilon)\asymp\epsilon^{1/(4n-4)}.
$$
This gives the upper bound in Theorem I. The lower examples in Theorem II have $D$ of order $\epsilon$, so they cannot answer (1).

We will use the notation $m_j(\alpha)=\int x^j\,d\alpha(x)$ in dimension one. On the line $V$ uses $tx$ for the phase and inversion is $x\mapsto-x$. All intervals or disks used for the sources and data are closed. Data comparison is on a continuum of baselines, including arbitrarily short ones. We also give an equivalent test using finitely many ordinary moments.

\newpage

## 4. Reduction from the sky to a line

Take $K=2n^2+1$ unit vectors with angles $j\pi/K$, $0\le j<K$. For a given pair of images, form the list of nonzero $x-y$ and $x+y$ for atoms $x$ of $\mu$ and $y$ of $\nu$. There are at most $2n^2$ such vectors. Each rules out at most one projection direction by the condition
$$
      |v\cdot z|<\sin(\pi/(2K))|z|.
$$
Indeed the excluded angles modulo $\pi$ form an open arc of length $\pi/K$ about the perpendicular. Thus some direction preserves all cross distances for both comparisons to within a factor $c_n=\sin(\pi/(2K))$ from below.

For this $v$, let $\mu_v,\nu_v$ be the projected probability measures. A coupling after projection can be lifted to the original measures by using the conditional distributions at each pair of projected atoms. Every original distance in the coupling is at most $c_n^{-1}$ times the projected distance. This works also with the second measure inverted. Hence
$$
          c_n d(\mu,\nu)\le d(\mu_v,\nu_v)\le d(\mu,\nu).
$$
No assertion about the ability to identify individual atoms of either projection is necessary.

The projected signals are restrictions to the collinear baselines in that direction. Their discrepancies are no larger, and exact pair agreement is preserved. This suffices to pass all uniform upper bounds from the line to the disk. In fact, for those bounds only the $K$ directional scans are needed, and the proof in §6 will only need triples $(t,t,-2t)$ within each scan.

Conversely embed any two one-dimensional sources on the same diameter. Both distances are preserved and every admissible sky triangle projects to an admissible line triple. All line data also occur in the disk. Thus the
[... 11215 more characters cut ...]
````

### TOOL RESULT  2026-12-27T11:54:04

````
## 11. Positive factors with delayed odd terms

For each integer $r\ge2$ consider the $r$ unit-spaced positions
$$
                 x_j=j-(r-1)/2-1/6,\qquad 0\le j<r.
$$
Their magnitudes are nonzero and distinct. In order of increasing magnitude the signs alternate: for odd $r$ the list begins $-1/6,5/6,-7/6,\ldots$, and for even $r$ it begins $1/3,-2/3,4/3,\ldots$. Set
$$
       b_j=\frac{1}{x_j\prod_{l\ne j}(x_j^2-x_l^2)},\qquad
       A_r=\frac{1}{\sum_j b_j}\sum_j b_j\,\delta_{x_j}.
$$
The product without $x_j$ alternates in sign in that same order. All $b_j$ therefore have one sign and the normalized weights are strictly positive.

Comparing leading coefficients in Lagrange interpolation of powers $y^k$ on the nodes $x_j^2$ gives
$$
     \sum_j b_j x_j^{2k+1}=
          \begin{cases}
           0& 0\le k\le r-2,\\
           1& k=r-1.
          \end{cases}
$$
In particular $A_r$ is centered and its first nonzero odd moment has order $2r-1$.

Use any $r,s\ge2$ with $r+s=n+1$. Take
$$
                \mu=A_r*A_s,\qquad \nu=A_r*A_s^- .
$$
Each has exactly $n$ sites and (5) holds. By mass one, convolution preserves the first differing moment of two factors. The first differences between $\mu$ and $\nu,\nu^-$ have orders $p=2s-1$, $q=2r-1$, respectively. Thus neither comparison is equality. Apply a common contraction so both supports lie in the unit interval $[-1,1]$. These orders persist, and $p+q=2n$.

\newpage

## 12. What contraction does to a fixed pair

Consider any fixed nontrivial line pair with (5). The first moment orders $p,q$ at which the two oriented comparisons differ are both odd: a first even difference of transforms would survive with multiplier two in $V(t)V(-t)$. They are at least three by centering, and at most $2n-1$ by §5.

Upon scaling the positions by $h\downarrow0$, $H_1\asymp h^p$, $H_2\asymp h^q$, with constants here allowed to depend on the pair. Thus §§6–7 give
$$
                   E(h)\asymp h^{p+q},\qquad d(h)=h d(1).
$$
For §11 take $h$ a sufficiently small constant times $\epsilon^{1/(2n)}$. This proves the lower bound of Theorem I. More generally any example with $p+q>2n$ would refute (1). Checking only fixed-shape examples cannot prove a uniform bound when the shapes themselves may vary with $h$.

One can see the leading difference directly on $(t,t,-2t)$. Let $X,Y,Z$ be independent positions of law $\alpha$ and $L_j(\alpha)=\mathbb E(X+Y-2Z)^j$. Put $\Delta_p=m_p(\mu)-m_p(\nu)$ and $\Sigma_q=m_q(\mu)+m_q(\nu)$. All even $L_j$ agree below $p+q$, while
$$
 L_{p+q}(\mu)-L_{p+q}(\nu)
   =\tfrac12\binom{p+q}{p}(2-2^p)(2-2^q)\Delta_p\Sigma_q .
$$
Indeed with $X_0=B_\mu(t,t)$, $Y_0=B_\nu(t,t)$, (5) makes the last difference of squared moduli in §7 zero. The first coefficients in $X_0-Y_0$ and $X_0-\bar Y_0$ are $i^p(2-2^p)\Delta_p/p!$ and $i^q(2-2^q)\Sigma_q/q!$. Multiply and divide by $2X_0$, whose constant term is two. This is an independent way to check the leading order by summing over triples of atoms.

\newpage

## 13. Why the factor count matters

Take the coefficient lists on sites $0,\ldots,4$,
$$
       (1,4,3,0,4),\qquad(2,5,0,3,2),
$$
each divided by twelve. They are the products of the signed list $(1,2,-1,2)$ with $(1,2)$ and $(2,1)$, respectively, with the same normalization. This verifies exact agreement of the pair signals. After centering and scaling by $6/13$ the two measures in **gap.json** have distance $3/13$ and $p=q=3$. This is not a violation of (1).

Nevertheless these four-source images are neither covered by the four-site grid argument nor obtainable from a nontrivial convolution of **positive** factors as in (8). The first support $\{0,1,2,4\}$ is not an arithmetic progression, and its first and last points do not sum to the sum of the two inner ones. Two two-point sets would have a centrally symmetric sumset. For a two-point set and a three-point set to give four sums, the three-point set and a translate by the two-point spacing must overlap in two points. That forces
[... 5099 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T11:54:11

````
command:
cd /WORK/PC-9010113; mkdir -p dl/iss; python3 -I /TOOLS/list_issues.py --help | head -30; python3 -I /TOOLS/list_issues.py --comments 10640 PC-91141 > dl/iss/c10640.txt 2>&1; wc dl/iss/c10640.txt; head -c 3000 dl/iss/c10640.txt; grep -n "github.com\|api" /TOOLS/list_issues.py | head
````

### TOOL RESULT  2026-12-27T11:54:12

````
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
  4 108 748 dl/iss/c10640.txt
Schuture, 2026-12-27T10:54:57Z
  Thank you for this submission. Before it can be processed, some information is missing or could not be read: - **Problem**: PC-91141 is not in the problem list yet. If it was accepted recently, nothing needs to be changed: the intake reads this issue again once the problem is listed Please edit the issue ("..." menu, then "Edit") and add it; the intake reads the issue again automatically. The fields are described in the form https://github.com/OpenRSI-Foundation/physics-commons/issues/new?template=submit-solution.yml and in join.txt (step 5). <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

1 comment(s) on #10640
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
35:                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
````

### TOOL CALL Bash  2026-12-27T11:54:15

````
command:
cd /WORK/PC-9010113; curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/10640 > dl/iss/10640.json; python3 -I -c "
import json
print(json.load(open('dl/iss/10640.json'))['body'][:9000])"
````

### TOOL RESULT  2026-12-27T11:54:16

````
### Problem

PC-91141

### Which open part does this address?

Whole problem

### Earlier submissions this builds on

None

### Result

Complete disproof (No): at n = 5 (and likewise at n = 6), no finite constant C_n exists such that P_mu = P_nu implies d(mu, nu)^{2n} <= C_n ||T_mu - T_nu||_infty for all centered n-point probability measures on the closed unit disk of R^2. Over the irreducible cubic field 40*tau^3 - 92*tau^2 - 290*tau + 27 = 0 with tau in (9/100, 91/1000) and s = (13 + 2*tau)/(14 - 20*tau) > 1, convolving a signed 3-point factor A(s) (first nonzero odd moment q = 5) with a positive 4-point factor B(tau) (first nonzero odd moment p = 7) achieves simultaneous dual cancellation (A * B)_2 = 0 and (A * B^-)_1 = 0, yielding centered 5-point probability measures mu_1, nu_1 on (-1, 1) x {0} with identical pair signals P_{mu_h} = P_{nu_h} everywhere on R^2, d(mu_h, nu_h) = h * d(mu_1, nu_1) (d(mu_1, nu_1) = 0.07061663... > 0.014548), and E_h <= K_5 * h^{12} (K_5 < 4.1e-11, exact leading order p + q = 12 > 10 = 2n), so d(mu_h, nu_h)^{10} / E_h >= c * h^{-2} -> +infty as h -> 0+. The same dual-cancellation construction over the cubic 54*tau^3 - 195*tau^2 - 653*tau + 254 = 0 with tau in (0.35503, 0.35504) and s = 5/(7 - 6*tau) also refutes the bound at n = 6 with p = 9, q = 5, p + q = 14 > 12 = 2n and d(mu_h, nu_h)^{12} / E_h >= c' * h^{-2} -> +infty.

### Claim

full solution

### Checker verdict

no checking program for this problem

### Materials

https://github.com/QingyunQian/OpenProblemHunter/tree/66267454e81cfe153f32b7a8f299cca3f6cec2ae/problems/PC-91141-stellar-three-photon-resolution

### AI trajectory

https://github.com/QingyunQian/OpenProblemHunter/blob/66267454e81cfe153f32b7a8f299cca3f6cec2ae/problems/PC-91141-stellar-three-photon-resolution/trace/session_trajectory_redacted.jsonl

### Sources used

- Physics Commons problem proposal #10113 (PC-91141): https://github.com/OpenRSI-Foundation/physics-commons/issues/10113
- X. Zhang and Z. Cui, Resolving stellar images with identical two-photon data (pinned commit 8133885c2d6afa6d1bca75c1ee9d5db45bd7fda9): https://github.com/DelicateNorman/stellar-triples/tree/8133885c2d6afa6d1bca75c1ee9d5db45bd7fda9

### Tools used

Gemini 4 Neon (xhigh) via Antigravity; Python 3 (standard library fractions, decimal, math for exact algebraic and 80-digit numerical verification; NumPy, SciPy, and SymPy for initial exploration and symbolic derivation); Git and GitHub CLI.

### AI models and settings

Gemini 4 Neon (xhigh)

### Harness

Antigravity

### Contributors

Qingyun Qian | The Hong Kong University of Science and Technology (Guangzhou) | https://github.com/QingyunQian | QingyunQian | solver

### Notes

Summary of the self-contained proof and independent verification:

1. Mechanism: Taking r = 3 (signed factor A(s) on {-(s+1), -s, -(s-1)} with s > 1 and weights ((s-1)(2s-1), -4(s^2-1), (s+1)(2s+1))/6, having m_0 = 1, m_1 = m_3 = 0, m_5 != 0) and m = n - 1 >= 4 (positive Lagrange factor B_m(tau) on {-tau - (m-1)/2 + j} with m_0 = 1 and odd moments 1..2m-3 vanishing, first nonzero odd moment p = 2m - 1) produces L = n + 1 consecutive sumset sites with p + q = 2n + 2 > 2n. Imposing simultaneous dual cancellation (A * B)_2 = 0 and (A * B^-)_1 = 0 solves linearly for s(tau) and reduces to an irreducible cubic P_n(tau) = 0 with a unique root in (0, 1/2) where all n remaining weights of mu_0 = A * B and nu_0 = A * B^- are strictly positive.
2. Theorem 1 (n = 5): P_5(tau) = 40*tau^3 - 92*tau^2 - 290*tau + 27 = 0 has P_5'(tau) <= -260 < 0 on [0, 1/2] and unique root tau in (9/100, 91/1000) (tau = 0.09060189075551538...), with s = (13 + 2*tau)/(14 - 20*tau) = -5*tau^2/36 + 2*tau/9 + 17/16 > 1. Exact polynomial arithmetic in Q[tau]/(P_5(tau)) certifies w_2 = 0, v_1 = 0, exact homometry mu_0 * mu_0^- = nu_0 * nu_0^- at all lags -5..5, vanishing moments through p - 1 = 6 and q - 1 = 4, and L_12(mu_0) - L_12(nu_0) = 419850.225... != 0 (matching Sec. 12 of the proposal note). Rational inte
[... 3132 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T11:54:52

````
command:
cd /WORK/PC-9010113; mkdir -p work out/src out/runs; cat > notes.md <<'E'
# notes (session 1 start 11:52 UTC Dec 27)
- Real number is PC-91141. Issue #10640 (10:52 UTC) ALREADY refutes at n=5,6 (same mechanism, c=3 sites, cancel U_2,V_1). So new target:
  T1: NO for every n>=5 (single uniform proof). T2: n=4 decided (classification of homometric 4-atom pairs + bound). builds_on #10640.
- Factor facts: C(z)=sum c_k z^k, c_k=(-1)^{m-k}/(k!(m-k)! prod_{j=0..m}(k+j-tau)) = 2F1(-m,-tau;m+1-tau;z) = Pade [m/m] numerator of z^{tau-m} at 1.
- all-n idea: factors m and m'=m or m+1, zeros U_2=V_1=0, a=tau-m ~5/2, b=sigma-m' ~1/2 as m->inf (Bessel limit). Positivity by log-concavity of b.
E
cat > work/enum4.py <<'E'
# enumerate support types of 4-atom homometric pairs, span normalized to 1
from fractions import Fraction as Q
from itertools import product, combinations
# vars x1,x2,y1,y2 ; linear forms (a1,a2,a3,a4,const)
def form(a,b): return tuple(p-q for p,q in zip(a,b))
O=(0,0,0,0,0); I=(0,0,0,0,1)
X=[O,(1,0,0,0,0),(0,1,0,0,0),I]; Y=[O,(0,0,1,0,0),(0,0,0,1,0),I]
prs=[(0,1),(0,2),(1,2),(1,3),(2,3)]
DU=[form(X[j],X[i]) for i,j in prs]; DV=[form(Y[j],Y[i]) for i,j in prs]
def rref(rows):
    rows=[list(map(Q,r)) for r in rows]; piv=[]; r=0
    for c in range(4):
        p=next((i for i in range(r,len(rows)) if rows[i][c]!=0),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]; d=rows[r][c]; rows[r]=[v/d for v in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]!=0:
                f=rows[i][c]; rows[i]=[v-f*w for v,w in zip(rows[i],rows[r])]
        piv.append(c); r+=1
    if any(row[4]!=0 for row in rows[r:]): return None
    return tuple(tuple(x) for x in rows[:r])
def red(F,f):
    f=list(map(Q,f))
    for row in F:
        c=next(i for i in range(4) if row[i]!=0)
        if f[c]!=0:
            k=f[c]; f=[v-k*w for v,w in zip(f,row)]
    return tuple(f)
# interior feasibility: exists point with x1>0,x2>x1,1>x2,y likewise: LP by vertex enumeration of closed polytope then centroid
def interior(F):
    cons=[red(F,f) for f in (DU[0],DU[2],DU[4],DV[0],DV[2],DV[4])]
    if any(all(v==0 for v in c[:4]) and c[4]<=0 for c in cons): return None
    piv=[next(i for i in range(4) if row[i]!=0) for row in F]; fr=[i for i in range(4) if i not in piv]
    pts=[]
    if not fr: pts=[()]
    elif len(fr)==1:
        vals=[-c[4]/c[fr[0]] for c in cons if c[fr[0]]!=0]; pts=[(v,) for v in vals]
    elif len(fr)==2:
        for c,d in combinations(cons,2):
            a,b,e,f=c[fr[0]],c[fr[1]],d[fr[0]],d[fr[1]]; D=a*f-b*e
            if D!=0: pts.append(((-c[4]*f+b*d[4])/D,(-a*d[4]+e*c[4])/D))
    ev=lambda c,p: c[4]+sum(c[i]*v for i,v in zip(fr,p))
    pts=[p for p in set(pts) if all(ev(c,p)>=0 for c in cons)]
    if not pts: return None
    # irregular weights to be generic
    w=[Q(1,k+2)+Q(1,97+13*k) for k in range(len(pts))]; s=sum(w)
    p=tuple(sum(wi*q[i] for wi,q in zip(w,pts))/s for i in range(len(fr)))
    if all(ev(c,p)>0 for c in cons): return p
    return None
def classes(F):
    cl={}
    for k,(i,j) in enumerate(prs):
        cl.setdefault(red(F,DU[k]),[[],[]])[0].append((i,j)); cl.setdefault(red(F,DV[k]),[[],[]])[1].append((i,j))
    return cl
flats=set()
for mp in product(range(5),repeat=5):
    F=rref([form(DV[k],DU[m]) for k,m in enumerate(mp)])
    if F is not None and interior(F) is not None: flats.add(F)
print('V->U flats',len(flats))
allD=DU+DV; seen=set(flats); todo=list(flats); 
while todo:
    F=todo.pop()
    for f,g in combinations(allD,2):
        G=rref(list(F)+[form(f,g)])
        if G is None or G in seen: continue
        if interior(G) is None: continue
        seen.add(G); todo.append(G)
good={}
for F in seen:
    cl=classes(F)
    if all(a and b for a,b in cl.values()): good[F]=cl
print('all flats',len(seen),'support-homometric',len(good))
def pts(F):
    # express positions
    return [red(F,f) for f in (X[1],X[2],Y[1],Y[2])]
from collections import Counter
print(Counter(4-len(F) for F in good))
import pickle; pickle.dump(good,open(__import__('sys').argv[1],'wb'))
def s(f):
    n=['x1','x2','y1','y2']; o=[f'{v}{n[i]}' for i,v in enumerate(f[:4]) if v]; 
    if f[4] or not o: o.append(str(f[4]))
    return '+'.join(o).replace('1x','x').replace('1y','y')
# mod symmetries: canonical key by group generated by reflect U, reflect V, swap
import itertools
def act(F,ru,rv,sw):
    # new coords x' -> substitute; apply to rows
    out=[]
    for r in F:
        a1,a2,a3,a4,c=r
        if ru: a1,a2,c=-a2,-a1,c+a1+a2
        if rv: a3,a4,c=-a4,-a3,c+a3+a4
        if sw: a1,a2,a3,a4=a3,a4,a1,a2
        out.append((a1,a2,a3,a4,c))
    return rref(out)
reps={}
for F in good:
    k=min(act(F,a,b,c) for a in(0,1) for b in(0,1) for c in(0,1)); reps.setdefault(k,F)
print('classes mod symmetry',len(reps))
for k in sorted(reps,key=lambda k:(len(k),k)):
    F=k; cl=classes(F)
    print(4-len(F),' U',[s(f) for f in pts(F)[:2]],' V',[s(f) for f in pts(F)[2:]],' nclass',len(cl))
E
python3 -I work/enum4.py work/good.pkl | head -70
````

### TOOL RESULT  2026-12-27T11:54:52

````
V->U flats 52
all flats 60 support-homometric 28
Counter({0: 17, 1: 9, 2: 2})
classes mod symmetry 8
2  U ['y1', 'y2']  V ['y1', 'y2']  nclass 5
1  U ['y1', '1/2']  V ['y1', '1/2']  nclass 4
1  U ['2y2+-1', 'y2']  V ['2y2+-1', 'y2']  nclass 4
1  U ['-y2+1', 'y2']  V ['-y2+1', 'y2']  nclass 3
0  U ['3/5', '4/5']  V ['2/5', '4/5']  nclass 4
0  U ['1/2', '3/4']  V ['1/2', '3/4']  nclass 3
0  U ['1/2', '3/4']  V ['1/4', '3/4']  nclass 3
0  U ['1/3', '2/3']  V ['1/3', '2/3']  nclass 2
````

### TOOL CALL Bash  2026-12-27T11:57:27

````
command:
cd /WORK/PC-9010113; cat >> notes.md <<'E'
- n=4 PLAN (looks TRUE, C_4 finite): use cumulants (additive): E>=c|k_j(mu)-k_j(nu)||k_k(mu)+k_k(nu)| = 4c|k_j(B)k_k(C)|, j,k in{3,5}, j+k<=8. Support types (work/enum4.py): same generic/ {0,y,1/2,1}/{0,2y-1,y,1} trivial (triangle of products);
  parallelogram => 2x2 positive factors; {0,1,2,3} => 2-site positive C, 3-site B; span4 {0,2,3,4}|{0,1,3,4}: (f1) C=(1,t),B=(1,-t,1,beta),0<t<1; (f2) C=(1,k,c),B=(1,-k,b),k^2=1+bc,b>1>c>0;
  {0,2,3,4}|same trivial; span5 {0,3,4,5}|{0,2,4,5}^-: C=(1,-s,s^2-1),B=(1,s,1,1/s), s>sqrt2.
  3-site (c0,c1,c2): kappa3=(c2-c0)(c1^2-c1(c0+c2)-8c0c2)/M^3. (f2) both k3=0 iff k^2=32 -> c>1 excluded.
- n>=5 proof plan: V_1=0 gives a=a(b); IVT in b in [1/4,3/4] for U_2; positivity: c1b2+c2b1>0, U_1>0, V_2>0, c1b'2+c2b'1>0.
E
cat > work/fam.py <<'E'
import mpmath as mp
from mpmath import mpf
mp.mp.dps=30
def co(m,a):
    c=[mpf(1)]
    for i in range(m): c.append(c[-1]*(m-i)*(m+a-i)/((i+1)*(i+1-a)))
    return c
def conv(a,b):
    r=[mpf(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def afromb(m,M,b):
    R=mpf(m)*(1+b)/(M*(M-b)); return (1+m*R)/(1-R)
def F(m,M,b):
    a=afromb(m,M,b); 
    c=co(m,a)+[0,0]; B=co(M,b)+[0,0]
    return c[2]*B[0]+c[1]*B[1]+c[0]*B[2]
import sys
for n in range(5,31):
    out=[]
    for m in range(2,n-1):
        M=n-m
        g=[mpf(-1)+mpf(2*i+1)/400 for i in range(400)]
        v=[F(m,M,b) for b in g]
        for i in range(399):
            if v[i]*v[i+1]<0:
                try: b=mp.findroot(lambda b:F(m,M,b),(g[i],g[i+1]),solver='anderson')
                except Exception: continue
                a=afromb(m,M,b)
                C=co(m,a);B=co(M,b);U=conv(C,B);V=conv(C,B[::-1])
                if not abs(F(m,M,b))<1e-15: continue
                U[2]=0; V[1]=0
                s=1 if U[0]>0 else -1
                su=[s*x for x in U]; sv=[ (1 if V[0]>0 else -1)*x for x in V]
                if min(su)>=0 and min(sv)>=0 and abs(b)>1e-9: out.append((m,M,mp.nstr(a,6),mp.nstr(b,6)))
    print(n,out[:12])
E
/TOOLS/python3 -I work/fam.py
````

### TOOL RESULT  2026-12-27T11:57:27

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/PC-9010113/work/fam.py", line 1, in <module>
    import mpmath as mp
ModuleNotFoundError: No module named 'mpmath'
````

### TOOL CALL Bash  2026-12-27T11:57:31

````
command:
cd /WORK/PC-9010113; for p in /usr/bin/python3 $(which -a python3) /TOOLS/python3; do echo $p; $p -I -c "
import sys;print(sys.version)
for m in ['numpy','scipy','sympy','mpmath']:
    try: print(m,__import__(m).__version__)
    except Exception as e: print(m,e)"; done; head -5 scripts/verify.py; python3 -I work/fam.py
````

### TOOL RESULT  2026-12-27T11:57:33

````
Exit code 1
/usr/bin/python3
3.10.12 (main, Dec  2 2026, 15:13:05) [GCC 11.4.0]
numpy No module named 'numpy'
scipy No module named 'scipy'
sympy No module named 'sympy'
mpmath No module named 'mpmath'
/PYTHON/bin/python3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
numpy 2.3.4
scipy 1.16.3
sympy 1.14.0
mpmath 1.4.1
/usr/bin/python3
3.10.12 (main, Dec  2 2026, 15:13:05) [GCC 11.4.0]
numpy No module named 'numpy'
scipy No module named 'scipy'
sympy No module named 'sympy'
mpmath No module named 'mpmath'
/bin/python3
3.10.12 (main, Dec  2 2026, 15:13:05) [GCC 11.4.0]
numpy No module named 'numpy'
scipy No module named 'scipy'
sympy No module named 'sympy'
mpmath No module named 'mpmath'
/TOOLS/python3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
numpy 2.5.5
scipy 1.18.1
sympy No module named 'sympy'
mpmath No module named 'mpmath'
# n=5 candidate: s=3, r=4. exact elimination, isolation, and independent 60-digit check of every condition.
import sympy as sp, mpmath as mp
from math import factorial as F
mp.mp.dps=60
def wsym(s,t):
5 [(2, 3, '2.16299', '0.181204')]
6 [(2, 4, '2.05347', '0.710068')]
7 [(3, 4, '2.25479', '0.207485')]
8 [(3, 5, '2.11287', '0.597196')]
9 [(4, 5, '2.30957', '0.235984')]
10 [(4, 6, '2.16316', '0.544432'), (5, 5, '2.6055', '0.0458161')]
Traceback (most recent call last):
  File "/WORK/PC-9010113/work/fam.py", line 25, in <module>
    v=[F(m,M,b) for b in g]
       ^^^^^^^^
  File "/WORK/PC-9010113/work/fam.py", line 17, in F
    c=co(m,a)+[0,0]; B=co(M,b)+[0,0]
      ^^^^^^^
  File "/WORK/PC-9010113/work/fam.py", line 6, in co
    for i in range(m): c.append(c[-1]*(m-i)*(m+a-i)/((i+1)*(i+1-a)))
                                ~~~~~~~~~~~~~~~~~~~^^~~~~~~~~~~~~~~
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp_python.py", line 286, in __truediv__
    val = mpf_div(sval, oval, prec, rounding)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/libmp/libmpf.py", line 844, in mpf_div
    raise ZeroDivisionError
ZeroDivisionError
````

### TOOL CALL Bash  2026-12-27T11:57:42

````
command:
cd /WORK/PC-9010113; cat > work/sym.py <<'E'
import sympy as sp
m,b=sp.symbols('m b')
for d in (1,2):
    M=m+d
    R=m*(1+b)/(M*(M-b)); a=sp.factor((1+m*R)/(1-R)); print('d',d,'a=',a)
    c1=m*(m+a)/(1-a); c2=c1*(m-1)*(m+a-1)/(2*(2-a))
    b1=M*(M+b)/(1-b); b2=b1*(M-1)*(M+b-1)/(2*(2-b))
    B1=M*(M-b)/(1+b); B2=B1*(M-1)*(M-b-1)/(2*(2+b))
    F=sp.factor(c2+c1*b1+b2); print('F=',F)
    for nm,e in (('3-a',3-a),('a-2',a-2),('U1',b1+c1),('V1',B1+c1),('V2',B2+c1*B1+c2),('c1b2+c2b1',c1*b2+c2*b1),('c1B2+c2B1',c1*B2+c2*B1)):
        print(nm,'=',sp.factor(e))
    P=sp.numer(sp.together(F))
    for mm in (2,3,4,10,100,1000): 
        print(mm,[sp.N(r,8) for r in sp.Poly(sp.factor(P.subs(m,mm)),b).nroots()])
E
python3 -I work/sym.py
````

### TOOL RESULT  2026-12-27T11:57:43

````
d 1 a= -(b*m**2 - b*m - b + 2*m**2 + 2*m + 1)/(2*b*m + b - m**2 - m - 1)
F= -(m + 1)*(6*b**3*m**2 + 7*b**3*m + 2*b**3 - 8*b**2*m**3 - 22*b**2*m**2 - 14*b**2*m - 4*b**2 - 4*b*m**5 - 26*b*m**4 - 51*b*m**3 - 45*b*m**2 - 13*b*m - 2*b + 2*m**5 + 4*m**4 + 5*m**3 + 7*m**2 + 8*m + 4)/(2*(b - 2)*(b + 1)*(b*m**2 + 3*b*m + b - 1))
3-a = (b*m**2 + 5*b*m + 2*b - m**2 - m - 2)/(2*b*m + b - m**2 - m - 1)
a-2 = -(b*m**2 + 3*b*m + b - 1)/(2*b*m + b - m**2 - m - 1)
U1 = -2*b*(m + 1)*(m + 2)/((b - 1)*(b + 1))
V1 = 0
V2 = -(m + 1)*(b - m - 1)*(6*b**3*m**2 + 7*b**3*m + 2*b**3 - 6*b**2*m**3 + b**2*m**2 + 2*b**2*m - 16*b*m**3 - 28*b*m**2 - 25*b*m - 6*b + 2*m**4 + 2*m**3 + 3*m**2 + 4*m + 4)/(2*(b + 1)**2*(b + 2)*(b*m**2 + 3*b*m + b - 1))
c1b2+c2b1 = m*(m + 1)**2*(b - m - 1)*(b + m + 1)*(4*b**2*m + b**2 + 2*b*m**3 + 6*b*m**2 - b*m - 3*b - 2*m**3 - 2*m**2 - m + 4)/(2*(b - 2)*(b - 1)*(b + 1)*(b*m**2 + 3*b*m + b - 1))
c1B2+c2B1 = m*(m + 1)**2*(b - m - 1)**2*(4*b**2*m + b**2 - 4*b*m**2 + b*m - 3*b + 2*m**3 + 2*m**2 + m - 4)/(2*(b + 1)**2*(b + 2)*(b*m**2 + 3*b*m + b - 1))
2 [-3.6797565, 0.18120378, 8.0985528]
3 [-5.6700372, 0.20748515, 11.436578]
4 [-7.9251609, 0.23598376, 15.022510]
10 [-26.040921, 0.34179911, 41.091980]
100 [-773.50423, 0.47837050, 908.46463]
1000 [-25229.873, 0.49775897, 26564.819]
d 2 a= -(b*m**2 - b*m - 2*b + 2*m**2 + 4*m + 4)/(2*b*m + 2*b - m**2 - 3*m - 4)
F= -(3*b**3*m**2 + 6*b**3*m + 3*b**3 - 4*b**2*m**3 - 21*b**2*m**2 - 32*b**2*m - 15*b**2 - 2*b*m**5 - 19*b*m**4 - 61*b*m**3 - 85*b*m**2 - 49*b*m - 12*b + m**5 + 8*m**4 + 33*m**3 + 80*m**2 + 106*m + 60)/((b - 2)*(b + 1)*(b*m + b - 2))
3-a = (b*m**2 + 5*b*m + 4*b - m**2 - 5*m - 8)/(2*b*m + 2*b - m**2 - 3*m - 4)
a-2 = -(m + 2)*(b*m + b - 2)/(2*b*m + 2*b - m**2 - 3*m - 4)
U1 = -2*b*(m + 2)*(m + 3)/((b - 1)*(b + 1))
V1 = 0
V2 = -(b - m - 2)*(3*b**3*m**2 + 6*b**3*m + 3*b**3 - 3*b**2*m**3 - 6*b**2*m**2 - 9*b**2*m - 6*b**2 - 7*b*m**3 - 25*b*m**2 - 37*b*m - 15*b + m**4 + 6*m**3 + 21*m**2 + 38*m + 30)/((b + 1)**2*(b + 2)*(b*m + b - 2))
c1b2+c2b1 = (m + 2)*(b - m - 2)*(b + m + 2)*(2*b**2*m**2 + 3*b**2*m + b**2 + b*m**4 + 5*b*m**3 + 4*b*m**2 - 3*b*m - b - m**4 - 4*m**3 - 5*m**2 - 2)/((b - 2)*(b - 1)*(b + 1)*(b*m + b - 2))
c1B2+c2B1 = (m + 2)*(b - m - 2)**2*(2*b**2*m**2 + 3*b**2*m + b**2 - 2*b*m**3 - 5*b*m**2 - 8*b*m - 3*b + m**4 + 4*m**3 + 5*m**2 + 2)/((b + 1)**2*(b + 2)*(b*m + b - 2))
2 [-4.7186627, 0.71006750, 11.230817]
3 [-6.8227848, 0.59719603, 14.725589]
4 [-9.2132929, 0.54443189, 18.468861]
10 [-28.116764, 0.47973507, 45.364302]
100 [-781.35680, 0.49325475, 918.53681]
1000 [-25256.771, 0.49925784, 26593.939]
````

### TOOL CALL Bash  2026-12-27T12:00:26

````
command:
cd /WORK/PC-9010113; date -u; cat >> notes.md <<'E'
## Proof status (both halves complete on paper)
T1 (n>=5): (m,M)=(m,m+1) n=2m+1, (m,m+2) n=2m+2, m>=2. a=tau-m, b=sigma-M. V_1=0 -> a(b). U_2=0 cubic P in b.
 d=1: b in (1/(m^2+3m+1), m/(2m+5)); d=2: b in (2/(m+1),(m+3)/(2m+3)). Certs: subst m=2+x, b=(lo+hi*y)/(1+y), coefficient signs. (work/sym.py has polynomials)
 Positivity k>=3: b_{k-1}/b_k increasing, need c1+c2 b1/b2>0. orders p=2M+1,q=2m+1, sum 2n+2.
T2 (n=4 TRUE): (f-g)(f-gbar)=2f(Re f-Re g), product lemma => E>=c|k_j(B)k_k(C)|L^{j+k}, (j,k) in {(3,3),(3,5),(5,3)}.
 Supports: A={x1,1-x1,x2,1-x2} complement-closed, D=A+{e}. => same support, or {0,1,2,5}|{0,1,3,5}, or {0,1,2,4}|{0,1,3,4}, or grid 0..3.
 Same support: triangle 013 or 023 free unless {0,1,2,4} (then lambda argument) or parallelogram (2x2) .
 3-site lemma: k3=dl(1-3sg+2dl^2), k5=dl(1-15sg+30sg^2+20dl^2-60 sg dl^2+24dl^4), dl=w2-w0, sg=w0+w2; common zeros only 4 symmetric points, jacobian nonzero.
 f1: k3(B)=(4beta/M^3)[q(2q-3)-beta(2q+3)], q=2-t, M=q+beta; k5 nonzero there. f2: k^2=32 excluded, k=1 excluded. T5: k3(B)>0 always.
E
cat > work/chk4.py <<'E'
import sympy as sp
q,be=sp.symbols('q beta')
M=q+be
mu=[1]+[ (( (-1)**j) + (1 if j else 0)*1 + be*2**j)/M for j in range(1,6)]
# B=(1,-t,1,beta) about site1: positions -1,0,1,2
mu=[1]+[((-1)**j+1+be*2**j)/M for j in range(1,6)]
def cum(m):
    return (m[3]-3*m[2]*m[1]+2*m[1]**3, m[5]-5*m[4]*m[1]-10*m[3]*m[2]+20*m[3]*m[1]**2+30*m[2]**2*m[1]-60*m[2]*m[1]**3+24*m[1]**5)
k3,k5=cum(mu); print(sp.factor(k3)); print(sp.factor(k5))
print('k5 on k3=0:',sp.factor(k5.subs(be,q*(2*q-3)/(2*q+3))))
g,d=sp.symbols('sigma delta')
k3,k5=cum([1,d,g,d,g,d]); print(sp.factor(k3),'|',sp.factor(k5))
s=sp.symbols('s')
w=[1,-s,s*s-1]; MM=sum(w); k3,k5=cum([1]+[sum(x*(i-1)**j for i,x in enumerate(w))/MM for j in range(1,6)]); print('T5 C',sp.factor(k3))
w=[1,s,1,1/s]; MM=sum(w); k3,k5=cum([1]+[sum(x*sp.Integer(i-1)**j for i,x in enumerate(w))/MM for j in range(1,6)]); print('T5 B',sp.factor(k3))
E
python3 -I work/chk4.py; python3 -I /TOOLS/list_issues.py PC-91141 | cut -c1-300
````

### TOOL RESULT  2026-12-27T12:00:27

````
Sun Dec 27 12:00:26 UTC 2026
4*beta*(-2*beta*q - 3*beta + 2*q**2 - 3*q)/(beta + q)**3
4*beta*(-8*beta**3*q - 45*beta**3 + 88*beta**2*q**2 + 105*beta**2*q + 60*beta**2 - 88*beta*q**3 + 105*beta*q**2 + 120*beta*q + 8*q**4 - 45*q**3 + 60*q**2)/(beta + q)**5
k5 on k3=0: -3*(q - 3)*(2*q - 3)*(2*q + 3)*(3*q - 1)/(4*q**5)
delta*(2*delta**2 - 3*sigma + 1) | delta*(24*delta**4 - 60*delta**2*sigma + 20*delta**2 + 30*sigma**2 - 15*sigma + 1)
T5 C (s + 1)*(s**2 - 2)*(s**2 - 8*s + 8)/(s**3*(s - 1)**3)
T5 B 4*s*(s - 1)*(2*s**2 + 7*s + 7)/(s + 1)**6
#10640 by QingyunQian, 2026-12-27T10:52:43Z, labels type:solution,needs-info
  [PC-91141] Solution: Disproof via signed convolution dual cancellation at n = 5 and n = 6
  Result: Complete disproof (No): at n = 5 (and likewise at n = 6), no finite constant C_n exists such that P_mu = P_nu implies d(mu, nu)^{2n} <= C_n ||T_mu - T_nu||_infty for all centered n-point probability measures on the closed unit disk of R^2. Over the irreducible cubic field 40*tau^3 - 92*tau

1 issue(s) name PC-91141
````

### TOOL CALL Bash  2026-12-27T12:00:34

````
command:
cd /WORK/PC-9010113; cat > work/indep4.py <<'E'
# independent attack on n=4: (1) lattice supports with equal difference sets, (2) integer weights, homometric pairs, (3) p+q
import sys
from itertools import combinations, product
from math import gcd
from collections import defaultdict, Counter
def D(X): return frozenset(b-a for a,b in combinations(X,2))
bad=0; types=Counter()
for N in range(2,121):
    d=defaultdict(list)
    for r in (0,1,2):
        for I in combinations(range(1,N),r): d[D((0,)+I+(N,))].append((0,)+I+(N,))
    for L in d.values():
        for X,Y in combinations(L,2):
            if tuple(N-x for x in X[::-1])==Y: continue
            g=0
            for z in X+Y: g=gcd(g,z)
            types[(tuple(x//g for x in X),tuple(y//g for y in Y))]+=1
for k,v in sorted(types.items()): print(k,v)
E
python3 -I work/indep4.py
cat > work/wt4.py <<'E'
import sys
from itertools import combinations, product
from fractions import Fraction as Q
from collections import defaultdict, Counter
W=int(sys.argv[1])
def kap(U):
    N=len(U);S=sum(U);m1=Q(sum(i*u for i,u in enumerate(U)),S)
    m=[sum(u*(i-m1)**j for i,u in enumerate(U))/S for j in range(8)]
    return m
res=Counter(); mx=Counter()
for N in range(2,10):
    h=defaultdict(list)
    for r in (0,1,2):
        for I in combinations(range(1,N),r):
            for w in product(range(1,W+1),repeat=r+2):
                U=[0]*(N+1)
                for i,x in zip((0,)+I+(N,),w): U[i]=x
                if U>U[::-1]: continue
                from math import gcd
                g=0
                for x in w: g=gcd(g,x)
                if g>1: continue
                S=sum(w); ac=tuple(Q(sum(U[i]*U[i+k] for i in range(N+1-k)),S*S) for k in range(1,N+1))
                h[ac].append(tuple(U))
    for L in h.values():
        for U,V in combinations(L,2):
            sU=tuple(i for i,x in enumerate(U) if x); sV=tuple(i for i,x in enumerate(V) if x)
            m,n=kap(U),kap(V)
            p=next(j for j in range(1,8) if m[j]!=n[j]); q=next(j for j in range(1,8) if m[j]!=(-1)**j*n[j])
            t='grid<=3' if N<=3 else ('par' if sU==sV and len(sU)==4 and sU[1]+sU[2]==N else str((N,sU,sV)))
            res[t]+=1; mx[(p,q)]+=1
    print(N,flush=True)
for k,v in res.items(): print(k,v)
print(mx)
E
python3 -I work/wt4.py 9 | tail -20
````

### TOOL RESULT  2026-12-27T12:00:38

````
((0, 1, 2, 4), (0, 1, 3, 4)) 30
((0, 1, 2, 5), (0, 1, 3, 5)) 24
((0, 1, 2, 5), (0, 2, 4, 5)) 24
((0, 1, 3), (0, 1, 2, 3)) 40
((0, 1, 3, 4), (0, 2, 3, 4)) 30
((0, 1, 3, 5), (0, 3, 4, 5)) 24
((0, 2, 3), (0, 1, 2, 3)) 40
((0, 2, 4, 5), (0, 3, 4, 5)) 24
3
4
5
6
7
8
9
grid<=3 37
(4, (0, 2, 4), (0, 2, 4)) 4
(4, (0, 1, 2, 4), (0, 1, 3, 4)) 4
par 231
(5, (0, 2, 4, 5), (0, 3, 4, 5)) 1
(6, (0, 2, 6), (0, 2, 4, 6)) 1
(6, (0, 3, 6), (0, 3, 6)) 4
(6, (0, 4, 6), (0, 2, 4, 6)) 1
(8, (0, 4, 8), (0, 4, 8)) 4
(8, (0, 2, 4, 8), (0, 2, 6, 8)) 4
(9, (0, 3, 9), (0, 3, 6, 9)) 1
(9, (0, 6, 9), (0, 3, 6, 9)) 1
Counter({(3, 3): 293})
````

### TOOL CALL Bash  2026-12-27T12:02:37

````
command:
cd /WORK/PC-9010113; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: d^(2n) <= C_n E holds for n=4 and fails for every n>=5 (PC-91141).
Standard library only. Run: python3 -I verify.py . Exact arithmetic is used for everything
that is part of a proof. Lines marked 'test' are independent numerical tests only."""
import sys, random
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, comb
from collections import defaultdict
from decimal import Decimal as De, getcontext
random.seed(20261227)
FAILS = []
def ok(cond, msg):
    print("   [%s] %s" % ("ok" if cond else "FAILED", msg), flush=True)
    if not cond: FAILS.append(msg)
    return cond
def claim(n, start, text):
    print("CLAIM %d: %s  %s" % (n, "PASS" if len(FAILS) == start else "FAIL", text), flush=True)

# ---------- polynomials with rational coefficients: dict exponent tuple -> Fraction ----------
class P:
    def __init__(s, d): s.d = {k: Q(v) for k, v in d.items() if v != 0}
    def __add__(s, o):
        o = lift(o, s); r = dict(s.d)
        for k, v in o.d.items(): r[k] = r.get(k, 0) + v
        return P(r)
    __radd__ = __add__
    def __neg__(s): return P({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-lift(o, s))
    def __rsub__(s, o): return lift(o, s) - s
    def __mul__(s, o):
        o = lift(o, s); r = {}
        for k, v in s.d.items():
            for l, w in o.d.items():
                e = tuple(a + b for a, b in zip(k, l)); r[e] = r.get(e, 0) + v * w
        return P(r)
    __rmul__ = __mul__
    def __pow__(s, n):
        r = lift(1, s)
        for _ in range(n): r = r * s
        return r
    def __call__(s, *x):
        t = 0
        for k, v in s.d.items():
            for a, e in zip(x, k): v = v * a ** e
            t = t + v
        return t
    def zero(s): return not s.d
NV = [2]
def lift(o, s=None):
    if isinstance(o, P): return o
    return P({(0,) * NV[0]: o})
def gens(n):
    NV[0] = n
    return [P({tuple(int(i == j) for j in range(n)): 1}) for i in range(n)]
class R:                                   # rational function num/den (never simplified)
    def __init__(s, n, d=1): s.n, s.d = lift(n), lift(d)
    def __add__(s, o): o = rf(o); return R(s.n * o.d + o.n * s.d, s.d * o.d)
    __radd__ = __add__
    def __neg__(s): return R(-s.n, s.d)
    def __sub__(s, o): return s + (-rf(o))
    def __rsub__(s, o): return rf(o) - s
    def __mul__(s, o): o = rf(o); return R(s.n * o.n, s.d * o.d)
    __rmul__ = __mul__
    def __truediv__(s, o): o = rf(o); return R(s.n * o.d, s.d * o.n)
    def __rtruediv__(s, o): return rf(o) / s
    def __pow__(s, k): return R(s.n ** k, s.d ** k)
    def eq(s, o): o = rf(o); return (s.n * o.d - o.n * s.d).zero()
def rf(o): return o if isinstance(o, R) else R(o)

def conv(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = r[i + j] + x * y
    return r
def autoc(u): return [sum((u[i] * u[i + k] for i in range(len(u) - k)), 0 * u[0]) for k in range(len(u))]
def moments(w, xs, J):
    return [sum(wi * x ** j for wi, x in zip(w, xs)) for j in range(J + 1)]
def central(w, xs, J):
    M = sum(w); m = sum(a * x for a, x in zip(w, xs)) / M
    return [sum(a * (x - m) ** j for a, x in zip(w, xs)) / M for j in range(J + 1)]
def k35(m):   # third and fifth cumulant from raw moments m[0]=1,m[1],...
    return (m[3] - 3 * m[2] * m[1] + 2 * m[1] ** 3,
            m[5] - 5 * m[4] * m[1] - 10 * m[3] * m[2] + 20 * m[3] * m[1] ** 2 + 30 * m[2] ** 2 * m[1]
            - 60 * m[2] * m[1] ** 3 + 24 * m[1] ** 5)
def W1(wu, xu, wv, xv):                      # transport distance on a line
    ev = sorted([(x, w) for x, w in zip(xu, wu)] + [(x, -w) for x, w in zip(xv, wv)])
    t = 0 * ev[0][1]; c = 0 * ev[0][1]
    for (x, w), (y, _) in zip(ev, ev[1:]):
        c = c + w; t = t + abs(c) * (y - x)
    return t

# ============ CLAIM 1: the family for every n >= 5, symbolically in m >= 2 ============
def cert_sign(poly, lo, hi, strict=True):
    """poly(m,b) > 0 for all real m>=2, lo(m)<b<hi(m), lo=ln/ld, hi=hn/hd with positive denominators.
    Put m=2+x, b=(lo+hi*y)/(1+y), y>0. All coefficients >=0 and one with x^0 positive is a proof."""
    (ln, ld), (hn, hd) = lo, hi
    x, y = gens(2); m = x + 2
    sub = lambda p: p(m, lift(0)) if isinstance(p, P) else lift(p)
    ln, ld, hn, hd = map(sub, (ln, ld, hn, hd))
    num = ln * hd + hn * ld * y; den = ld * hd * (1 + y)
    deg = max(k[1] for k in poly.d); r = lift(0)
    for (i, j), v in poly.d.items(): r = r + v * m ** i * num ** j * den ** (deg - j)
    return all(v >= 0 for v in r.d.values()) and any(k[0] == 0 and v > 0 for k, v in r.d.items())
def pos_m(poly):
    """poly(m) > 0 for all m>=2 (no b)."""
    x, y = gens(2); r = poly(x + 2, lift(0))
    return all(v >= 0 for v in r.d.values()) and r.d.get((0, 0), 0) > 0
def at(poly, frac):
    """numerator of poly(m, n/d) after multiplication by d^deg."""
    n, d = frac; deg = max(k[1] for k in poly.d); m, b = gens(2); r = lift(0)
    for (i, j), v in poly.d.items(): r = r + v * m ** i * n ** j * d ** (deg - j)
    return r
m, b = gens(2)
DATA = {
 1: dict(An=(m*m-m-1)*b+2*m*m+2*m+1, Ad=m*m+m+1-(2*m+1)*b, D2=(m*m+3*m+1)*b-1,
      U2=(6*m**2+7*m+2)*b**3-(8*m**3+22*m**2+14*m+4)*b**2-(4*m**5+26*m**4+51*m**3+45*m**2+13*m+2)*b
         +2*m**5+4*m**4+5*m**3+7*m**2+8*m+4,
      G1=2*m**3+2*m**2+m-4-(2*m**3+6*m**2-m-3)*b-(4*m+1)*b**2,
      G2=2*m**3+2*m**2+m-4-(4*m**2-m+3)*b+(4*m+1)*b**2,
      V2=(6*m**2+7*m+2)*b**3-(6*m**3-m**2-2*m)*b**2-(16*m**3+28*m**2+25*m+6)*b+2*m**4+2*m**3+3*m**2+4*m+4,
      lo=(lift(1), m*m+3*m+1), hi=(m, 2*m+5)),
 2: dict(An=(m*m-m-2)*b+2*m*m+4*m+4, Ad=m*m+3*m+4-(2*m+2)*b, D2=(m+1)*b-2,
      U2=(3*m**2+6*m+3)*b**3-(4*m**3+21*m**2+32*m+15)*b**2-(2*m**5+19*m**4+61*m**3+85*m**2+49*m+12)*b
         +m**5+8*m**4+33*m**3+80*m**2+106*m+60,
      G1=m**4+4*m**3+5*m**2+2-(m**4+5*m**3+4*m**2-3*m-1)*b-(2*m**2+3*m+1)*b**2,
      G2=m**4+4*m**3+5*m**2+2-(2*m**3+5*m**2+8*m+3)*b+(2*m**2+3*m+1)*b**2,
      V2=(3*m**2+6*m+3)*b**3-(3*m**3+6*m**2+9*m+6)*b**2-(7*m**3+25*m**2+37*m+15)*b+m**4+6*m**3+21*m**2+38*m+30,
      lo=(lift(2), m+1), hi=(m+3, 2*m+3))}
def claim1():
    st = len(FAILS); print("Claim 1: construction for all n>=5, n=2m+d, degrees (m, m+d), d=1,2, real m>=2")
    for d, D in DATA.items():
        m, b = gens(2); M = m + d; a = R(D["An"], D["Ad"])
        c1 = m * (m + a) / (1 - a); c2 = c1 * (m - 1) * (m + a - 1) / (2 * (2 - a))
        b1 = R(M * (M + b), 1 - b); b2 = b1 * R((M - 1) * (M + b - 1), 2 * (2 - b))
        B1 = R(M * (M - b), 1 + b); B2 = B1 * R((M - 1) * (M - b - 1), 2 * (2 + b))
        ok((B1 + c1).eq(0), "d=%d: V_1 = 0 identically for a = a(m,b)" % d)
        f1, f2 = (R(m + 1), Q(1, 2)) if d == 1 else (R(1), Q(1)); D2 = D["D2"]
        # identities; every bracket below has a certified sign on the interval
        ok((c2 + c1 * b1 + b2).eq(f1 * f2 * R(D["U2"], (2 - b) * (1 + b) * D2)), "d=%d: formula for U_2" % d)
        ok((b1 + c1).eq(R(2 * b * M * (M + 1), (1 - b) * (1 + b))), "d=%d: formula for U_1" % d)
        ok((B2 + c1 * B1 + c2).eq(f1 * f2 * R((M - b) * D["V2"], (1 + b) ** 2 * (2 + b) * D2)), "d=%d: formula for V_2" % d)
        g = R(m * (m + 1) ** 2, 2) if d == 1 else R(m + 2)
        ok((c1 * b2 + c2 * b1).eq(g * R((M - b) * (M + b) * D["G1"], (2 - b) * (1 - b) * (1 + b) * D2)), "d=%d: formula for c1 b2 + c2 b1" % d)
        ok((c1 * B2 + c2 * B1).eq(g * R((M - b) ** 2 * D["G2"], (1 + b) ** 2 * (2 + b) * D2)), "d=%d: formula for c1 b2' + c2 b1'" % d)
        lo, hi = D["lo"], D["hi"]; one = lift(1)
        ok(pos_m(lo[0]) and pos_m(lo[1]) and pos_m(hi[0]) and pos_m(hi[1]) and pos_m(hi[1] - hi[0])
           and pos_m(hi[0] * lo[1] - lo[0] * hi[1]), "d=%d: 0 < lo < hi < 1" % d)
        ok(pos_m(at(D["U2"], lo)) and pos_m(-at(D["U2"], hi)), "d=%d: U_2 bracket positive at lo, negative at hi: a root b in (lo,hi)" % d)
        ok(all(cert_sign(p, lo, hi) for p in (D["Ad"], D["D2"], D["An"] - 2 * D["Ad"], 3 * D["Ad"] - D["An"])),
           "d=%d: denominators positive and 2 < a < 3 on (lo,hi)" % d)
        ok(all(cert_sign(D[k], lo, hi) for k in ("V2", "G1", "G2")), "d=%d: V_2, c1b2+c2b1, c1b2'+c2b1' positive on (lo,hi)" % d)
    m, b = gens(2)
    ok(not cert_sign(DATA[1]["U2"], DATA[1]["lo"], DATA[1]["hi"]), "negative control: the sign certificate rejects a bracket that changes sign")
    ok(not cert_sign(DATA[1]["V2"], DATA[1]["lo"], (lift(1), lift(2))), "negative control: V_2 is not certified on the too long interval (lo,1/2)")
    claim(1, st, "for every n>=5 two homometric n-atom probabilities with orders p+q=2n+2 (sign certificates, all m>=2)")

# ============ CLAIM 2: independent check on n = 5..24, and growth of d^(2n)/E ============
def weights(m, a):
    c = [Q(1)]
    for i in range(m): c.append(c[-1] * (m - i) * (m + a - i) / ((i + 1) * (i + 1 - a)))
    return c
def cs(x):                                    # (cos x, sin x), |x|<=4, in Decimal
    c = s = De(0); t = De(1); k = 0
    while abs(t) > De(10) ** (-getcontext().prec - 5) or k < 8:
        if k % 4 == 0: c += t
        elif k % 4 == 1: s += t
        elif k % 4 == 2: c -= t
        else: s -= t
        k += 1; t = t * x / k
    return c, s
def V(w, x, t):
    c = s = De(0)
    for a, y in zip(w, x):
        u, v = cs(t * y); c += a * u; s += a * v
    return c, s
def T(w, x, s, t):
    (a, b), (c, d), (e, f) = V(w, x, s), V(w, x, t), V(w, x, s + t); g, h = a * c - b * d, a * d + b * c
    return g * e + h * f                      # Re[(g+ih)(e-if)]
GRID = [(De(1) / 2, De(1) / 2), (De(1) / 4, De(1) / 4), (De(1) / 2, De(1) / 4), (De(3) / 4, De(1) / 4), (De(1), -De(1) / 2),
        (De(1), -De(1) / 4), (De(3) / 8, De(3) / 8), (De(7) / 10, De(3) / 10)]
def Esample(wu, xu, wv, xv): return max(abs(T(wu, xu, s, t) - T(wv, xv, s, t)) for s, t in GRID)
def todec(q): q = Q(q); return De(q.numerator) / De(q.denominator)
def claim2():
    st = len(FAILS); print("Claim 2: explicit pairs, independent of the certificates of claim 1")
    good = True
    for mm in range(1, 9):
        for _ in range(3):
            a = Q(random.randrange(-300, 300), 101)
            c = weights(mm, a)
            if sum(c) == 0: continue
            z = central(c, [Q(i) for i in range(mm + 1)], 2 * mm + 1)
            good &= all(z[j] == 0 for j in range(1, 2 * mm + 1, 2)) and z[2 * mm + 1] != 0
    ok(good, "factor lemma: odd centred moments vanish below order 2m+1 and not at 2m+1 (random rational a, m=1..8)")
    allok = True; getcontext().prec = 110; info = []
    for n in range(5, 25):
        d = 1 if n % 2 else 2; mm = (n - d) // 2; M = mm + d; D = DATA[d]
        ev = lambda p: Q(p[0](Q(mm), Q(0))) / Q(p[1](Q(mm), Q(0)))
        lo, hi = ev(D["lo"]), ev(D["hi"]); f = lambda x: D["U2"](Q(mm), x)
        for _ in range(300):
            mid = Q((lo + hi) / 2).limit_denominator(1 << 420) if False else (lo + hi) / 2
            mid = Q(round(mid * (1 << 330)), 1 << 330)
            if f(mid) > 0: lo = mid
            else: hi = mid
        assert f(lo) > 0 >= f(hi)
        x = lo; a = Q(D["An"](Q(mm), x)) / Q(D["Ad"](Q(mm), x))
        C, B = weights(mm, a), weights(M, x); U, W = conv(C, B), conv(C, B[::-1])
        S = sum(U); U = [u / S for u in U]; W = [w / S for w in W]
        W = [w / sum(W) for w in W]; eps = Q(1, 10 ** 85)
        g = abs(U[2]) < eps and W[1] == 0 and all(u > Q(1, 10 ** 40) for i, u in enumerate(U) if i != 2) and all(w > Q(1, 10 ** 40) for i, w in enumerate(W) if i != 1)
        au, aw = autoc(U), autoc(W); g &= all(p == q for p, q in zip(au, aw)) and len([u for u in U if u > eps]) == n == len([w for w in W if w > eps])
        xs = [Q(i) for i in range(n + 1)]; zu, zw = central(U, xs, 2 * M + 1), central(W, xs, 2 * M + 1)
        p = next(j for j in range(1, 2 * M + 2) if zu[j] != zw[j]); q = next(j for j in range(1, 2 * M + 2) if zu[j] != (-1) ** j * zw[j])
        g &= p + q == 2 * n + 2; allok &= g
        if n <= 8:
            mu = sum(u * y for u, y in zip(U, xs)); mw = sum(u * y for u, y in zip(W, xs))
            U[2] = Q(0); xu = [(y - mu) / n for y in xs]; xw = [(y - mw) / n for y in xs]
            d1 = min(W1(U, xu, W, xw), W1(U, xu, W[::-1], [-y for y in xw[::-1]]))
            du, dw = [todec(v) for v in U], [todec(v) for v in W]; rat = []
            for e in (0, 1, 2, 3, 4):
                h = De(1) / 2 ** e
                E = Esample(du, [todec(v) * h for v in xu], dw, [todec(v) * h for v in xw]); rat.append((h * todec(d1)) ** (2 * n) / E)
            slope = [float(r2 / r1) for r1, r2 in zip(rat, rat[1:])]
            allok &= all(3.5 < z < 4.5 for z in slope[1:])
            info.append("n=%d p=%d q=%d b=%.6f a=%.6f d(1)=%.5e growth of d^2n/E per halving of h: %s" % (n, p, q, float(x), float(a), float(d1), " ".join("%.3f" % z for z in slope)))
    for s in info: print("      test:", s)
    ok(allok, "n=5..24: exactly n atoms, equal weighted differences, first orders p+q=2n+2, and for n=5..8 d^(2n)/E grows by about 4 per halving")
    n, mm, M = 5, 2, 3; x = Q(1, 5); a = Q(DATA[1]["An"](Q(2), x)) / Q(DATA[1]["Ad"](Q(2), x))
    U = conv(weights(2, a), weights(3, x)); ok(len([u for u in U if u != 0]) == 6, "negative control: b=1/5 instead of the root gives 6 atoms in U")
    claim(2, st, "explicit pairs for n=5..24 and direct growth of d^(2n)/E for n=5..8")

# ============ CLAIM 3: homometric pairs with at most 4 atoms ============
def primit(X, Y):
    g = 0
    for z in X + Y: g = gcd(g, z)
    return tuple(x // g for x in X), tuple(y // g for y in Y)
def claim3():
    st = len(FAILS); print("Claim 3: classification for at most four atoms")
    allow = set()
    def add(X, Y):
        rX, rY = tuple(max(X) - x for x in X[::-1]), tuple(max(Y) - y for y in Y[::-1])
        for A in (X, rX):
            for B_ in (Y, rY): allow.add((A, B_)); allow.add((B_, A))
    add((0, 1, 2, 4), (0, 1, 3, 4)); add((0, 1, 2, 5), (0, 1, 3, 5)); add((0, 1, 3), (0, 1, 2, 3))
    good, cnt, seen = True, 0, set()
    for N in range(2, 81):
        d = defaultdict(list)
        for r in (0, 1, 2):
            for I in combinations(range(1, N), r):
                X = (0,) + I + (N,); d[frozenset(b - a for a, b in combinations(X, 2))].append(X)
        for L in d.values():
            for X, Y in combinations(L, 2):
                if tuple(N - x for x in X[::-1]) == Y: continue
                cnt += 1; k = primit(X, Y); seen.add(k); good &= k in allow
    ok(good and cnt > 0, "supports in {0..N}, N<=80: all %d pairs with equal difference sets that are not mirror images are the three listed types" % cnt)
    # families, symbolically
    t, be = gens(2); one = lift(1)
    C, B = [one, t], [one, -t, one, be]; U, W = conv(C, B), conv(C, B[::-1])
    ok(all((x - y).zero() for x, y in zip(U, [one, 0 * t, 1 - t * t, be + t, t * be])) and all((x - y).zero() for x, y in zip(W, [be, 1 + t * be, 0 * t, 1 - t * t, t]))
       and all((x - y).zero() for x, y in zip(autoc(U), autoc(W))), "family F1: product form, zeros and equal autocorrelation")
    k, bb, c = gens(3); C, B = [lift(1), k, c], [lift(1), -k, bb]; U, W = conv(C, B), conv(C, B[::-1]); rel = 1 + bb * c - k * k
    ok(U[1].zero() and (W[2] - rel).zero() and (U[2] - rel - (bb - 1) * (1 - c)).zero() and (U[3] - k * (bb - c)).zero() and (W[1] - k * (bb - 1)).zero()
       and (W[3] - k * (1 - c)).zero(), "family F2: zeros modulo k^2=1+bc and the other weights")
    s, = gens(1); C, B = [s, -s * s, s ** 3 - s], [s, s * s, s, lift(1)]; U, W = conv(C, B), conv(C, B[::-1])
    ok(U[1].zero() and U[2].zero() and W[1].zero() and W[3].zero(), "family F3: C=(1,-s,s^2-1), B=(1,s,1,1/s), zeros")
    # exhaustive integer weights
    good = True; cnt = defaultdict(int); WMAX = 8
    def match(U, W, N):
        for u, w in ((U, W), (U, W[::-1]), (U[::-1], W), (U[::-1], W[::-1]), (W, U), (W[::-1], U), (W, U[::-1]), (W[::-1], U[::-1])):
            if N == 3 or N == 2:                       # U divisible by 1+tz with t=w[N]/u[0]>0
                t = w[N] / u[0]
                if sum(u[i] * (-1 / t) ** i for i in range(N + 1)) == 0: return "grid"
            sup = [i for i, z in enumerate(u) if z]; suw = [i for i, z in enumerate(w) if z]
            if len(sup) == 4 and sup == suw and sup[1] + sup[2] == N:
                u0, u1, u2, u3 = (u[i] for i in sup)
                if u0 * u3 == u1 * u2 and [w[i] for i in sup] == [u1, u0, u3, u2]: return "2x2"
            if N == 4 and u[1] == 0 and w[2] == 0:
                r = u[0]; x = [z / r for z in u]; y = [z / r for z in w]
                t, be = y[4], y[0]
                if x == [1, 0, 1 - t * t, be + t, t * be] and y == [be, 1 + t * be, 0, 1 - t * t, t]: return "F1"
                bb, c = y[0], y[4]
                if c < 1 < bb:
                    kk = x[3] / (bb - c)
                    if kk > 0 and kk * kk == 1 + bb * c and x[4] == bb * c and x[2] == (bb - 1) * (1 - c) and y[1] == kk * (bb - 1) and y[3] == kk * (1 - c): return "F2"
            if N == 5 and u[1] == 0 == u[2] and w[1] == 0 == w[3]:
                r = u[0]; x = [z / r for z in u]; y = [z / r for z in w]; s = 1 / y[0]
                if x == [1, 0, 0, 1 / s + s * (s * s - 2), s * s - 2, (s * s - 1) / s] and y == [1 / s, 0, (s * s - 1) / s, 0, s * (s * s - 2), s * s - 1]: return "F3"
        return None
    for N in range(2, 9):
        h = defaultdict(list)
        for r in (0, 1, 2):
            for I in combinations(range(1, N), r):
                for w in product(range(1, WMAX + 1), repeat=r + 2):
                    g = 0
                    for z in w: g = gcd(g, z)
                    if g > 1: continue
                    U = [0] * (N + 1)
                    for i, z in zip((0,) + I + (N,), w): U[i] = z
                    if U > U[::-1]: continue
                    S = sum(w); h[(N,) + tuple(Q(z, S * S) for z in autoc(U)[1:])].append(U)
        for L in h.values():
            for U, W in combinations(L, 2):
                U1, W1_ = [Q(z, sum(U)) for z in U], [Q(z, sum(W)) for z in W]
                g = 0
                for i in range(N + 1):
                    if U[i] or W[i]: g = gcd(g, i)
                ty = match(U1[::g], W1_[::g], N // g); good &= ty is not None; cnt[ty] += 1
    ok(good, "all homometric pairs with span <=8 and integer weights 1..%d are in the families: %s" % (WMAX, dict(cnt)))
    s = Q(3); U = [Q(1), Q(0), Q(0), 1 / s + s * 7, Q(7), 8 / s]; W = [1 / s, Q(0), 8 / s, Q(0), 21 + 0 * s, Q(8)]
    ok(autoc(U) == autoc(W) and match(U, W, 5) == "F3", "F3 at s=3 is a homometric pair and is recognized")
    W[2] += Q(1, 100); ok(autoc(U) != autoc(W) and match(U, W, 5) is None, "negative control: a changed weight is rejected")
    claim(3, st, "homometric pairs with at most 4 atoms: 2x2 products, four-site grids, F1, F2, F3 (proof in proof.md, exhaustive finite tests here)")

# ============ CLAIM 4: the algebra behind the bound for n=4 ============
def claim4():
    st = len(FAILS); print("Claim 4: d^8 <= C E at n=4, algebraic inputs of the proof and a direct test")
    sg, dl = gens(2)
    k3, k5 = k35([lift(1), dl, sg, dl, sg, dl]); g3 = 1 - 3 * sg + 2 * dl ** 2; g5 = 1 - 15 * sg + 30 * sg ** 2 + 20 * dl ** 2 - 60 * sg * dl ** 2 + 24 * dl ** 4
    ok((k3 - dl * g3).zero() and (k5 - dl * g5).zero(), "three-site factor: kappa_3 = delta g3, kappa_5 = delta g5")
    r = lift(0)
    for (i, j), v in g5.d.items(): r = r + v * sg ** i * ((3 * sg - 1) * Q(1, 2)) ** (j // 2)
    ok((r + 3 * (2 * sg - 1) * (sg - 1)).zero(), "on g3=0: g5 = -3(2 sigma-1)(sigma-1)")
    J = (-3) * (40 * dl - 120 * sg * dl + 96 * dl ** 3) - 4 * dl * (-15 + 60 * sg - 60 * dl ** 2)
    ok(all(g3(s, d) == 0 == g5(s, d) and J(s, d) != 0 for s in (Q(1, 2), Q(1)) for d in (s, -s)), "Jacobian of (g3,g5) is nonzero at the four common zeros")
    q, be = gens(2); M = q + be
    mom = [R(1)] + [R((-1) ** j + 1 + be * 2 ** j, M) for j in range(1, 6)]; k3, k5 = k35(mom)
    N5 = 8*q**4-45*q**3+60*q**2+(120*q+105*q**2-88*q**3)*be+(60+105*q+88*q**2)*be**2-(45+8*q)*be**3
    ok(k3.eq(R(4 * be * (q * (2 * q - 3) - be * (2 * q + 3)), M ** 3)) and k5.eq(R(4 * be * N5, M ** 5)), "F1, factor B: formulas for kappa_3 and kappa_5")
    r = lift(0)
    for (i, j), v in N5.d.items(): r = r + v * q ** i * (q * (2 * q - 3)) ** j * (2 * q + 3) ** (3 - j)
    ok((r - 48 * q ** 4 * (3 - q) * (3 * q - 1) * (2 * q + 3) * Q(1) ).zero(), "F1: on the zero curve of kappa_3 the kappa_5 bracket is a positive multiple of (3-q)(3q-1), q in [3/2,2]")
    k, z = gens(2)
    ok((k * (k - 1) * k * (k + 1) - (k * k - 1) * (64 - k * k) - (k * k - 1) * (2 * k * k - 64)).zero(), "F2: elimination, both kappa_3 zero forces k=1 or k^2=32")
    ok(Q(32) > (2 + 2) ** 2 and (lambda x: x * x - 2 * x - 8)(Q(4)) == 0, "F2: c<=1 forces k<=4, so k^2=32 is excluded")
    s, = gens(1)
    m1 = [R(1)] + [R((-1) ** j + (s * s - 1), s * s - s) for j in range(1, 6)]; k3C, _ = k35(m1)
    ok(k3C.eq(R((s + 1) * (s * s - 2) * (s * s - 8 * s + 8), (s * (s - 1)) ** 3)), "F3, factor C: kappa_3")
    m1 = [R(1)] + [R(s * ((-1) ** j + 1) + 2 ** j, (s + 1) ** 2) for j in range(1, 6)]; k3B, _ = k35(m1)
    ok(k3B.eq(R(4 * s * (s - 1) * (2 * s * s + 7 * s + 7), (s + 1) ** 6)), "F3, factor B: kappa_3 is positive for s>1")
    # direct test: E/d^8 over random and degenerate members, both orientations, all scales
    getcontext().prec = 60; lo = None; N = 0
    def rnd(): return De(10) ** De(random.uniform(-4, 4))
    for it in range(1500):
        ty = it % 5
        if ty == 0:
            y = De(random.uniform(0.001, 0.5)); p, r = rnd(), rnd(); xu = [De(0), y, 1 - y, De(1)]
            U = [De(1), p, r, p * r]; W = [r, p * r, De(1), p]; xs = [xu, xu]
        else:
            if ty == 1:
                t = rnd(); b2 = rnd(); b1 = De(random.uniform(-1, 1)) * b2.sqrt() if it % 2 else rnd() * b2.sqrt(); C, B = [De(1), t], [De(1), b1, b2]
            elif ty == 2: t = De(1) / (1 + rnd()); C, B = [De(1), t], [De(1), -t, De(1), rnd()]
            elif ty == 3: bb, c = 1 + rnd(), 1 / (1 + rnd()); k = (1 + bb * c).sqrt(); C, B = [De(1), k, c], [De(1), -k, bb]
            else: s = De(2).sqrt() + rnd(); C, B = [De(1), -s, s * s - 1], [De(1), s, De(1), 1 / s]
            U, W = conv(C, B), conv(C, B[::-1])
            if min(U) < -De(10) ** -40 or min(W) < -De(10) ** -40: continue
            xs = [[De(i) / (len(U) - 1) for i in range(len(U))]] * 2
        S = sum(U); U = [abs(u) / S for u in U]; W = [abs(w) / S for w in W]
        mu, mw = sum(a * x for a, x in zip(U, xs[0])), sum(a * x for a, x in zip(W, xs[1]))
        L = De(1) / 10 ** random.randrange(0, 4); xu = [(x - mu) * L for x in xs[0]]; xw = [(x - mw) * L for x in xs[1]]
        d = min(W1(U, xu, W, xw), W1(U, xu, W[::-1], [-x for x in xw[::-1]]))
        if d < De(10) ** -12: continue
        N += 1; v = Esample(U, xu, W, xw) / d ** 8; lo = v if lo is None or v < lo else lo
    print("      test: smallest E/d^8 in %d members of the five families: %.3e" % (N, lo))
    ok(lo > De(10) ** -6, "test: E/d^8 stays above 1e-6 in the sample")
    claim(4, st, "at n=4 the bound d^8 <= C_4 E holds (proof in proof.md, its algebra checked exactly here)")

# ============ CLAIM 5: exponent 8 is sharp at n=4 ============
def claim5():
    st = len(FAILS); print("Claim 5: exponent 8 cannot be lowered at n=4")
    a = Q(1, 3); C, B = weights(1, a), weights(2, a); U, W = conv(C, B), conv(C, B[::-1]); S = sum(U)
    U = [u / S for u in U]; W = [w / S for w in W]; xs = [Q(i) for i in range(4)]
    zu, zw = central(U, xs, 6), central(W, xs, 6); p = next(j for j in range(1, 7) if zu[j] != zw[j]); q = next(j for j in range(1, 7) if zu[j] != (-1) ** j * zw[j])
    print("      U =", " ".join(map(str, U)), "  V =", " ".join(map(str, W)))
    ok(min(U) > 0 and min(W) > 0 and autoc(U) == autoc(W) and (p, q) == (5, 3), "rational positive pair with 4 atoms, equal weighted differences, orders 5 and 3")
    ok(p + q != 10, "negative control: the pair does not reach p+q=10")
    claim(5, st, "a 4-atom pair with p+q=8, so d^8 is the best power at n=4")

for f in (claim1, claim2, claim3, claim4, claim5): f()
print("ALL CLAIMS PASS" if not FAILS else "FAILED CHECKS: %s" % FAILS)
sys.exit(0 if not FAILS else 1)
E
cd out; time python3 -I verify.py > check_output.txt 2>&1; tail -70 check_output.txt | cut -c1-260
````

### TOOL RESULT  2026-12-27T12:02:37

````
real	0m0.038s
user	0m0.023s
sys	0m0.015s
Claim 1: construction for all n>=5, n=2m+d, degrees (m, m+d), d=1,2, real m>=2
Traceback (most recent call last):
  File "/WORK/PC-9010113/out/verify.py", line 378, in <module>
    for f in (claim1, claim2, claim3, claim4, claim5): f()
                                                       ^^^
  File "/WORK/PC-9010113/out/verify.py", line 134, in claim1
    c1 = m * (m + a) / (1 - a); c2 = c1 * (m - 1) * (m + a - 1) / (2 * (2 - a))
              ~~^~~
  File "/WORK/PC-9010113/out/verify.py", line 24, in __add__
    o = lift(o, s); r = dict(s.d)
        ^^^^^^^^^^
  File "/WORK/PC-9010113/out/verify.py", line 52, in lift
    return P({(0,) * NV[0]: o})
           ^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010113/out/verify.py", line 22, in __init__
    def __init__(s, d): s.d = {k: Q(v) for k, v in d.items() if v != 0}
                                  ^^^^
  File "/PYTHON/lib/python3.12/fractions.py", line 264, in __new__
    raise TypeError("argument should be a string "
TypeError: argument should be a string or a Rational instance
````

### TOOL CALL Bash  2026-12-27T12:02:43

````
command:
cd /WORK/PC-9010113/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("""        o = lift(o, s); r = dict(s.d)
""","""        if isinstance(o, R): return NotImplemented
        o = lift(o, s); r = dict(s.d)
""").replace("""    def __sub__(s, o): return s + (-lift(o, s))
    def __rsub__(s, o): return lift(o, s) - s
    def __mul__(s, o):
        o = lift(o, s); r = {}""","""    def __sub__(s, o): return NotImplemented if isinstance(o, R) else s + (-lift(o, s))
    def __rsub__(s, o): return lift(o, s) - s
    def __mul__(s, o):
        if isinstance(o, R): return NotImplemented
        o = lift(o, s); r = {}""")
s=s.replace("mid = Q((lo + hi) / 2).limit_denominator(1 << 420) if False else (lo + hi) / 2\n            mid = Q(round(mid * (1 << 330)), 1 << 330)","mid = Q(round((lo + hi) / 2 * (1 << 330)), 1 << 330)")
open('verify.py','w').write(s)
E
time python3 -I verify.py > check_output.txt 2>&1; tail -70 check_output.txt | cut -c1-260
````

### TOOL RESULT  2026-12-27T12:03:01

````
real	0m18.609s
user	0m18.568s
sys	0m0.032s
Claim 1: construction for all n>=5, n=2m+d, degrees (m, m+d), d=1,2, real m>=2
   [ok] d=1: V_1 = 0 identically for a = a(m,b)
   [ok] d=1: formula for U_2
   [ok] d=1: formula for U_1
   [ok] d=1: formula for V_2
   [ok] d=1: formula for c1 b2 + c2 b1
   [ok] d=1: formula for c1 b2' + c2 b1'
   [ok] d=1: 0 < lo < hi < 1
   [ok] d=1: U_2 bracket positive at lo, negative at hi: a root b in (lo,hi)
   [ok] d=1: denominators positive and 2 < a < 3 on (lo,hi)
   [ok] d=1: V_2, c1b2+c2b1, c1b2'+c2b1' positive on (lo,hi)
   [ok] d=2: V_1 = 0 identically for a = a(m,b)
   [ok] d=2: formula for U_2
   [ok] d=2: formula for U_1
   [ok] d=2: formula for V_2
   [ok] d=2: formula for c1 b2 + c2 b1
   [ok] d=2: formula for c1 b2' + c2 b1'
   [ok] d=2: 0 < lo < hi < 1
   [ok] d=2: U_2 bracket positive at lo, negative at hi: a root b in (lo,hi)
   [ok] d=2: denominators positive and 2 < a < 3 on (lo,hi)
   [ok] d=2: V_2, c1b2+c2b1, c1b2'+c2b1' positive on (lo,hi)
   [ok] negative control: the sign certificate rejects a bracket that changes sign
   [ok] negative control: V_2 is not certified on the too long interval (lo,1/2)
CLAIM 1: PASS  for every n>=5 two homometric n-atom probabilities with orders p+q=2n+2 (sign certificates, all m>=2)
Claim 2: explicit pairs, independent of the certificates of claim 1
   [ok] factor lemma: odd centred moments vanish below order 2m+1 and not at 2m+1 (random rational a, m=1..8)
      test: n=5 p=7 q=5 b=0.181204 a=2.162987 d(1)=5.64933e-02 growth of d^2n/E per halving of h: 3.964 3.991 3.998 3.999
      test: n=6 p=9 q=5 b=0.710068 a=2.053473 d(1)=1.71614e-02 growth of d^2n/E per halving of h: 3.970 3.993 3.998 4.000
      test: n=7 p=9 q=7 b=0.207485 a=2.254790 d(1)=4.70108e-02 growth of d^2n/E per halving of h: 3.974 3.994 3.998 4.000
      test: n=8 p=11 q=7 b=0.597196 a=2.112871 d(1)=2.50461e-02 growth of d^2n/E per halving of h: 3.978 3.994 3.999 4.000
   [ok] n=5..24: exactly n atoms, equal weighted differences, first orders p+q=2n+2, and for n=5..8 d^(2n)/E grows by about 4 per halving
   [ok] negative control: b=1/5 instead of the root gives 6 atoms in U
CLAIM 2: PASS  explicit pairs for n=5..24 and direct growth of d^(2n)/E for n=5..8
Claim 3: classification for at most four atoms
   [ok] supports in {0..N}, N<=80: all 156 pairs with equal difference sets that are not mirror images are the three listed types
   [ok] family F1: product form, zeros and equal autocorrelation
   [ok] family F2: zeros modulo k^2=1+bc and the other weights
   [ok] family F3: C=(1,-s,s^2-1), B=(1,s,1,1/s), zeros
   [ok] all homometric pairs with span <=8 and integer weights 1..8 are in the families: {'grid': 48, '2x2': 98, 'F1': 6}
   [ok] F3 at s=3 is a homometric pair and is recognized
   [ok] negative control: a changed weight is rejected
CLAIM 3: PASS  homometric pairs with at most 4 atoms: 2x2 products, four-site grids, F1, F2, F3 (proof in proof.md, exhaustive finite tests here)
Claim 4: d^8 <= C E at n=4, algebraic inputs of the proof and a direct test
   [ok] three-site factor: kappa_3 = delta g3, kappa_5 = delta g5
   [ok] on g3=0: g5 = -3(2 sigma-1)(sigma-1)
   [ok] Jacobian of (g3,g5) is nonzero at the four common zeros
   [ok] F1, factor B: formulas for kappa_3 and kappa_5
   [FAILED] F1: on the zero curve of kappa_3 the kappa_5 bracket is a positive multiple of (3-q)(3q-1), q in [3/2,2]
   [ok] F2: elimination, both kappa_3 zero forces k=1 or k^2=32
   [ok] F2: c<=1 forces k<=4, so k^2=32 is excluded
   [ok] F3, factor C: kappa_3
   [ok] F3, factor B: kappa_3 is positive for s>1
      test: smallest E/d^8 in 1428 members of the five families: 1.882e+00
   [ok] test: E/d^8 stays above 1e-6 in the sample
CLAIM 4: FAIL  at n=4 the bound d^8 <= C_4 E holds (proof in proof.md, its algebra checked exactly here)
Claim 5: exponent 8 cannot be lowered at n=4
      U = 5/162 5/18 14/27 14/81   V = 7/81 7/18 25/54 5/81
   [ok] rational positive pair with 4 atoms, equal weighte
[... 283 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:03:23

````
command:
cd /WORK/PC-9010113/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("(r - 48 * q ** 4 * (3 - q) * (3 * q - 1) * (2 * q + 3) * Q(1) ).zero()","(r - 192 * q ** 4 * (3 - q) * (3 * q - 1)).zero()")
s=s.replace("(2q+3)^3","(2q+3)^3")
s=s.replace("""    for it in range(1500):
        ty = it % 5
""","""    for it in range(2000):
        ty = it % 5; tuned = (it // 5) % 2     # tuned members have a vanishing third cumulant in one factor
""")
s=s.replace("""rnd() * b2.sqrt(); C, B = [De(1), t], [De(1), b1, b2]
""","""rnd() * b2.sqrt(); C, B = [De(1), t], [De(1), b1, b2]
                if tuned: B = [todec(z) for z in weights(2, Q(random.randrange(-999, 999), 1000))]
""")
s=s.replace("""C, B = [De(1), t], [De(1), -t, De(1), rnd()]
""","""C, B = [De(1), t], [De(1), -t, De(1), rnd()]
                if tuned: t = De(random.uniform(0.001, 0.499)); q = 2 - t; C, B = [De(1), t], [De(1), -t, De(1), q * (2 * q - 3) / (2 * q + 3)]
""".replace("elif","elif"))
s=s.replace("""            elif ty == 2: t = De(1) / (1 + rnd()); C, B""","""            elif ty == 2:
                t = De(1) / (1 + rnd()); C, B""")
s=s.replace("""            elif ty == 3: bb, c = 1 + rnd(), 1 / (1 + rnd()); k = (1 + bb * c).sqrt(); C, B = [De(1), k, c], [De(1), -k, bb]
            else: s = De(2).sqrt() + rnd(); C""","""            elif ty == 3:
                bb, c = 1 + rnd(), 1 / (1 + rnd()); k = (1 + bb * c).sqrt()
                if tuned and it % 4 < 2: k = De(random.uniform(1.001, 3.999)); c = k * (k - 1) / (k + 8); bb = (k * k - 1) / c
                elif tuned: k = De(random.uniform(6.83, 7.999)); bb = k * (k + 1) / (8 - k); c = (k * k - 1) / bb
                C, B = [De(1), k, c], [De(1), -k, bb]
            else:
                s = 4 + 2 * De(2).sqrt() if tuned else De(2).sqrt() + rnd(); C""")
s=s.replace("""        N += 1; v = Esample(U, xu, W, xw) / d ** 8; lo = v if lo is None or v < lo else lo
    print("      test: smallest E/d^8 in %d members of the five families: %.3e" % (N, lo))
""","""        N += 1; v = Esample(U, xu, W, xw) / d ** 8; mn[ty] = min(v, mn.get(ty, v))
    lo = min(mn.values())
    print("      test: smallest E/d^8 in %d members (2x2, grid, F1, F2, F3): %s" % (N, " ".join("%.2e" % mn[i] for i in range(5))))
""").replace("getcontext().prec = 60; lo = None; N = 0","getcontext().prec = 60; mn = {}; N = 0")
s=s.replace("""for f in (claim1, claim2, claim3, claim4, claim5): f()
""","""todo = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]     # optional: python3 -I verify.py 3 runs claim 3 only
for i in todo: (claim1, claim2, claim3, claim4, claim5)[i - 1]()
""").replace('"ALL CLAIMS PASS" if','"ALL %d CLAIMS PASS" % len(todo) if')
open('verify.py','w').write(s)
E
date -u; for i in 1 2 3 4 5; do ( /usr/bin/time -f "claim $i %es" python3 -I verify.py $i > ../work/v$i.txt 2> ../work/t$i.txt ) & done; wait; cat ../work/t?.txt; grep -h "FAILED\|CLAIM\|smallest\|Error" ../work/v?.txt | cut -c1-200
````

### TOOL RESULT  2026-12-27T12:03:33

````
Sun Dec 27 12:03:23 UTC 2026
[1]   Done                    ( /usr/bin/time -f "claim $i %es" python3 -I verify.py $i > ../work/v$i.txt 2> ../work/t$i.txt )
[5]+  Done                    ( /usr/bin/time -f "claim $i %es" python3 -I verify.py $i > ../work/v$i.txt 2> ../work/t$i.txt )
[2]   Done                    ( /usr/bin/time -f "claim $i %es" python3 -I verify.py $i > ../work/v$i.txt 2> ../work/t$i.txt )
[3]-  Done                    ( /usr/bin/time -f "claim $i %es" python3 -I verify.py $i > ../work/v$i.txt 2> ../work/t$i.txt )
[4]+  Done                    ( /usr/bin/time -f "claim $i %es" python3 -I verify.py $i > ../work/v$i.txt 2> ../work/t$i.txt )
claim 1 0.20s
claim 2 9.63s
claim 3 1.38s
claim 4 10.17s
claim 5 0.03s
CLAIM 1: PASS  for every n>=5 two homometric n-atom probabilities with orders p+q=2n+2 (sign certificates, all m>=2)
ALL 1 CLAIMS PASS
CLAIM 2: PASS  explicit pairs for n=5..24 and direct growth of d^(2n)/E for n=5..8
ALL 1 CLAIMS PASS
CLAIM 3: PASS  homometric pairs with at most 4 atoms: 2x2 products, four-site grids, F1, F2, F3 (proof in proof.md, exhaustive finite tests here)
ALL 1 CLAIMS PASS
      test: smallest E/d^8 in 1886 members (2x2, grid, F1, F2, F3): 1.15e+00 5.69e-03 4.62e-02 1.40e-01 3.39e+00
CLAIM 4: PASS  at n=4 the bound d^8 <= C_4 E holds (proof in proof.md, its algebra checked exactly here)
ALL 1 CLAIMS PASS
CLAIM 5: PASS  a 4-atom pair with p+q=8, so d^8 is the best power at n=4
ALL 1 CLAIMS PASS
````

## ASSISTANT  2026-12-27T12:03:39

Everything passes now, and E/d^8 stays above 5e-3 at n=4 even on the tuned shapes. Now an adversarial search that tries to push E/d^8 to zero, run alongside the fresh prior-work searches.

### TOOL CALL Bash  2026-12-27T12:03:51

````
command:
cd /WORK/PC-9010113/out; python3 -I - <<'E'
s=open('verify.py').read()
i=s.index("todo = [int(x)"); s=s[:i]+"if __name__ == '__main__':\n"+"".join("    "+l+"\n" for l in s[i:].rstrip().split("\n"))
open('verify.py','w').write(s)
E
cat > src/stress4.py <<'E'
"""Adversarial search for small E/d^8 at n=4: hill climbing in logarithmic parameters, all five families.
usage: python3 -I stress4.py VERIFY_PY OUT_FILE SECONDS   (E is replaced by a maximum over 8 triples, a lower bound for E)"""
import sys, random, time, importlib.util, math
from decimal import Decimal as De, getcontext
from multiprocessing import Pool
def load(p):
    sp = importlib.util.spec_from_file_location("v", p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
def member(v, ty, z):
    e = lambda x: De(x).exp(); L = 1 / (1 + e(z[0]))
    if ty == 0:
        y = De(1) / (2 + e(z[3])); p, r = e(z[1]), e(z[2]); xs = [De(0), y, 1 - y, De(1)]; U = [De(1), p, r, p * r]; W = [r, p * r, De(1), p]
    else:
        if ty == 1:
            b2 = e(z[2]); C, B = [De(1), e(z[1])], [De(1), De(z[3]) * b2.sqrt(), b2]
        elif ty == 2: t = 1 / (1 + e(z[1])); C, B = [De(1), t], [De(1), -t, De(1), e(z[2])]
        elif ty == 3: b, c = 1 + e(z[1]), 1 / (1 + e(z[2])); k = (1 + b * c).sqrt(); C, B = [De(1), k, c], [De(1), -k, b]
        else: s = De(2).sqrt() + e(z[1]); C, B = [De(1), -s, s * s - 1], [De(1), s, De(1), 1 / s]
        U, W = v.conv(C, B), v.conv(C, B[::-1])
        if min(U) < -De(10) ** -40 or min(W) < -De(10) ** -40: return None
        xs = [De(i) / (len(U) - 1) for i in range(len(U))]
    S = sum(U); U = [abs(u) / S for u in U]; W = [abs(w) / S for w in W]
    mu = sum(a * x for a, x in zip(U, xs)); mw = sum(a * x for a, x in zip(W, xs)); R = max(mu, 1 - mu, mw, 1 - mw)
    xu = [(x - mu) * L / R for x in xs]; xw = [(x - mw) * L / R for x in xs]     # L->1 fills the unit interval
    d = min(v.W1(U, xu, W, xw), v.W1(U, xu, W[::-1], [-x for x in xw[::-1]]))
    if d < De(10) ** -7: return None
    return v.Esample(U, xu, W, xw) / d ** 8
def run(a):
    path, ty, seed, sec = a; v = load(path); getcontext().prec = 90; random.seed(1000 * ty + seed); t0 = time.time(); best = None
    while time.time() - t0 < sec:
        z = [random.uniform(-9, 9), random.uniform(-9, 9), random.uniform(-9, 9), random.uniform(-6, 6)]
        f = member(v, ty, z)
        if f is None: continue
        st = 2.0
        while st > 1e-4 and time.time() - t0 < sec:
            y = [x + random.gauss(0, st) * (random.random() < .6) for x in z]; g = member(v, ty, y)
            if g is not None and g < f: z, f = y, g; st *= 1.3
            else: st *= 0.93
        if best is None or f < best[0]: best = (f, z)
    return ty, best
if __name__ == "__main__":
    path, out, sec = sys.argv[1], sys.argv[2], float(sys.argv[3])
    with Pool(25) as p: r = p.map(run, [(path, ty, s, sec) for ty in range(5) for s in range(5)], chunksize=1)
    with open(out, "w") as f:
        for ty, nm in enumerate(("2x2", "grid", "F1", "F2", "F3")):
            for t, b in r:
                if t == ty: f.write("%s smallest E/d^8 found %.4e at %s\n" % (nm, b[0], " ".join("%.3f" % x for x in b[1])))
E
cd ..; (OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/stress4.py out/verify.py out/runs/stress4.txt 55; cat out/runs/stress4.txt) & 
(for a in 1304.3391 1605.05482 1701.08947 1807.07237 2512.13485; do echo "== $a"; timeout 100 python3 -I /TOOLS/list_citing.py $a --grep homometric,triple,bispectrum,closure,stability 2>&1 | cut -c1-200 | tail -9; done) > work/citing.txt &
wait; cat work/citing.txt
````

### TOOL CALL WebSearch  2026-12-27T12:03:52

````
query:
homometric measures few atoms same autocorrelation bispectrum real part stability exponent moment orders p+q intensity interferometry closure phase sparse sources

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T12:03:53

````
query:
classification of homometric pairs of four weighted points on a line, all pairs of 4-atom measures with equal autocorrelation, thesis phase retrieval sparse

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T12:03:54

````
query:
github.io OR zenodo 2026 three-photon correlations stellar images identical two-photon signals resolution exponent 2n counterexample every n homometric "stellar-triples"

mode:
standard
````

### TOOL RESULT  2026-12-27T12:05:41

````
2x2 smallest E/d^8 found 1.3798e-01 at -20.401 0.950 -0.950 -22.548
2x2 smallest E/d^8 found 1.3807e-01 at -18.012 -0.961 0.961 -39.705
2x2 smallest E/d^8 found 1.3799e-01 at -14.867 -0.945 0.945 -17.351
2x2 smallest E/d^8 found 1.3798e-01 at -18.231 -0.948 -0.948 -18.863
2x2 smallest E/d^8 found 1.3799e-01 at -23.941 0.949 0.949 -11.147
grid smallest E/d^8 found 3.9964e-04 at -2.574 -0.904 1.322 4.255
grid smallest E/d^8 found 3.7696e-04 at -15.617 1.009 1.519 4.358
grid smallest E/d^8 found 4.1178e-04 at -12.974 -0.916 -1.535 4.366
grid smallest E/d^8 found 3.7668e-04 at -4.827 -1.026 -1.559 4.383
grid smallest E/d^8 found 3.9867e-04 at -8.348 0.999 1.363 4.270
F1 smallest E/d^8 found 3.3972e-03 at -9.510 1.414 -1.871 18.283
F1 smallest E/d^8 found 3.3041e-03 at -12.761 1.424 -1.865 10.171
F1 smallest E/d^8 found 3.1645e-03 at -1.187 1.400 -1.847 2.887
F1 smallest E/d^8 found 3.3138e-03 at -15.544 1.423 -1.866 6.434
F1 smallest E/d^8 found 3.8168e-03 at -5.521 1.371 -1.897 0.783
F2 smallest E/d^8 found 9.6700e-03 at -9.495 2.600 -0.008 -4.070
F2 smallest E/d^8 found 9.6761e-03 at -11.137 2.600 -0.008 -1.663
F2 smallest E/d^8 found 9.6763e-03 at -17.905 2.600 -0.008 0.608
F2 smallest E/d^8 found 9.6739e-03 at -28.341 2.600 -0.008 12.273
F2 smallest E/d^8 found 9.6864e-03 at -23.888 2.600 -0.008 0.882
F3 smallest E/d^8 found 9.4332e-01 at -15.278 -2.711 -8.251 12.419
F3 smallest E/d^8 found 9.4332e-01 at -34.608 -2.711 -2.881 -15.571
F3 smallest E/d^8 found 9.4332e-01 at -15.059 -2.711 -9.376 -2.712
F3 smallest E/d^8 found 9.4333e-01 at -16.950 -2.711 0.712 -8.017
F3 smallest E/d^8 found 9.4333e-01 at -29.577 -2.711 9.253 -6.202
[1]-  Done                    ( OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/stress4.py out/verify.py out/runs/stress4.txt 55; cat out/runs/stress4.txt )
[2]+  Done                    ( for a in 1304.3391 1605.05482 1701.08947 1807.07237 2512.13485;
do
    echo "== $a"; timeout 100 python3 -I /TOOLS/list_citing.py $a --grep homometric,triple,bispectrum,closure,stability 2>&1 | cut -c1-200 | tail -9;
done ) > work/citing.txt
== 1304.3391
== public issues that name 1304.3391: 0
== papers that cite 1304.3391: 32, 1 with homometric/triple/bispectrum/closure/stability
  2022-10-07  Ab initio spatial phase retrieval via intensity triple correlations.  2210.03793
== 1605.05482
== public issues that name 1605.05482: 0
== papers that cite 1605.05482: 19, 0 with homometric/triple/bispectrum/closure/stability
== 1701.08947
== public issues that name 1701.08947: 0
== papers that cite 1701.08947: 25, 1 with homometric/triple/bispectrum/closure/stability
  2027  Sparse Ptychographic Defects: Two-Position Recovery and Stability  10.1109/LSP.2026.3758143
== 1807.07237
== public issues that name 1807.07237: 0
== papers that cite 1807.07237: FAILED, use a web search for the title instead
== 2512.13485
== public issues that name 2512.13485: 0
== papers that cite 2512.13485 (INSPIRE only, the list can be incomplete, so add a web search for the title): 0, 0 with homometric/triple/bispectrum/closure/stability
````

### TOOL RESULT  2026-12-27T12:05:47

````
Web search results for query: "classification of homometric pairs of four weighted points on a line, all pairs of 4-atom measures with equal autocorrelation, thesis phase retrieval sparse"

Links: [{"title":"www.academia.edu","url":"https://www.academia.edu/181390388"},{"title":"Homometric Point Sets and Inverse Problems","url":"https://arxiv.org/pdf/0808.0094"},{"title":"arxiv.org","url":"https://arxiv.org/html/2412.08997v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2408.06091.pdf"},{"title":"The Structure of Z-related sets","url":"https://arxiv.org/pdf/1304.6608"},{"title":"Analytical solution of the weighted Fermat-Torricelli problem for convex quadrilaterals in the Euclidean plane: The case of two pairs of equal weights","url":"https://arxiv.org/pdf/1406.2947"},{"title":"Cross-ratio","url":"https://en.wikipedia.org/wiki/Cross-ratio"},{"title":"The beltway problem over orthogonal groups","url":"https://arxiv.org/html/2402.03787v2"},{"title":"On homometric sets in graphs","url":"https://arxiv.org/pdf/1203.1158"},{"title":"Point-pair separation","url":"https://en.wikipedia.org/wiki/Point-pair_separation"}]

The search turned up the classical result for four-point homometric pairs, but nothing on a thesis about sparse phase retrieval.

- **Classical classification:** A paper on Z-related sets says Rosenblatt gave a complete classification of Z-related pairs of length 4, and that the general question for five or more points is still open. This is the most direct match for your query, though the snippet doesn't reproduce the full classification.
- **Definitions:** Homometric pairs are defined as sets with the same weighted difference set (which is a multi-set), which is the setting for weighted points on a line. A survey on homometric point sets also covers the infinite case, where two infinite point sets are homometric when their natural autocorrelation measures exist and coincide.
- **Recent related work:** Erickson and Jones classify homometric subsets of Z_n with cardinality 5, and their classification consists of six families of homometric pairs, and one family of homometric triples. This extends the four-point case rather than covering it.
- **Unreliable source:** An academia.edu item titled "An affine criterion for a classical four-point family" claims to be a 2026 preprint. Its citations look inconsistent (for example, a DOI that doesn't match the paper), so I would not rely on it without checking the original.

I did not find a thesis on phase retrieval for sparse four-point measures. For that, search directly on arXiv or in university repositories with terms like "sparse phase retrieval" and "homometric."


````

### TOOL RESULT  2026-12-27T12:05:47

````
Web search results for query: "homometric measures few atoms same autocorrelation bispectrum real part stability exponent moment orders p+q intensity interferometry closure phase sparse sources"

Links: [{"title":"Studying the morphology of reionisation with the triangle correlation function of phases","url":"https://arxiv.org/pdf/1903.11402"},{"title":"Radio telescope array for passive ionospheric remote sensing","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11496160"},{"title":"Interferometric Visibility and Closure Phase of Microlensing Events with Finite Source Size","url":"https://arxiv.org/pdf/astro-ph/0510179"},{"title":"The Palomar Kernel Phase Experiment: Testing Kernel Phase Interferometry for Ground-based Astronomical Observations","url":"https://arxiv.org/pdf/1510.06406"},{"title":"A General Response Theory for Closure Phases through Visibility Nulls and Image Structure","url":"https://arxiv.org/pdf/2608.23690"},{"title":"Phase closure nulling. Application to the spectroscopy of faint companions","url":"https://arxiv.org/pdf/0902.2661"},{"title":"HI 21cm Cosmology and the Bi-spectrum: Closure Diagnostics in Massively Redundant Interferometric Arrays","url":"https://arxiv.org/pdf/1805.00953"},{"title":"Reconstructing Video from Interferometric Measurements of Time-Varying Sources","url":"https://arxiv.org/pdf/1711.01357"},{"title":"Persistent Asymmetric Structure of Sagittarius A* on Event Horizon Scales","url":"https://arxiv.org/pdf/1602.05527"},{"title":"The Optics of Refractive Substructure","url":"https://arxiv.org/pdf/1606.06315"}]

The search didn't return anything on homometric structures, autocorrelation-equivalence, real-part stability exponents, or moment orders p+q. The results cover closure phases and bispectrum basics in interferometry, so I can only speak to those.

- **Bispectrum and closure phase:** The bispectrum is the product of three visibilities around a closed triangle of baselines, and its phase is the closure phase. The closure phase is therefore the sum of the intrinsic phases arising from the three baselines. Because of this, closure phases are insensitive to atmospheric phase errors. One source notes that for a point source, it is equal to zero.
- **Sparse arrays:** A sparse four-element array can use the bispectrum to combine data coherently, which makes it useful for finding bright transients. One paper says the ratio of the bispectrum S/N to that of a spectrum incoherently averaged from four antennas recorded separately is s2/2, where s is the per-antenna S/N.
- **Information content:** One paper estimates the fraction of phase information closure phases retain. For a large array, the amount of phase information recovered from closure phases is 1 - 2/N, where N is the number of antennas.
- **Noise:** Because the bispectrum is a triple product, its noise is not Gaussian.

For the homometry and moment-order questions, a more specialized query (for example, on homometric point sets or phase retrieval from autocorrelation) would be needed.


````

### TOOL RESULT  2026-12-27T12:05:48

````
Web search results for query: "github.io OR zenodo 2026 three-photon correlations stellar images identical two-photon signals resolution exponent 2n counterexample every n homometric "stellar-triples""

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2512.13485v1"},{"title":"Towards measuring astrophysical third order correlation functions with the H.E.S.S. optical intensity interferometer","url":"https://arxiv.org/html/2512.13485v1"},{"title":"Towards measuring astrophysical third order correlation functions with the H.E.S.S. optical intensity interferometer","url":"https://arxiv.org/pdf/2512.13485"},{"title":"Intensity Interferometry Advances Astrophysical Studies with Third Order Correlation Measurements","url":"https://quantumzeitgeist.com/?p=253204"},{"title":"Capabilities of future intensity interferometers for observing fast-rotating stars: imaging with two- and three-telescope correlations","url":"https://arxiv.org/pdf/1507.07635"},{"title":"Intensity Interferometry Advances Astrophysical Studies with Third Order Correlation Measurements","url":"https://quantumzeitgeist.com/intensity-interferometry-advances-astrophysical-studies-third-order-correlation"},{"title":"Imaging binary stars by the cross-correlation technique","url":"https://arxiv.org/pdf/1811.09648"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1411.2507"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2210.03793v2"},{"title":"thanks: [email redacted]: [email redacted]","url":"https://arxiv.org/html/2602.19772v1"}]

The search didn't turn up anything about the specific claims in your query (identical two-photon signals, a 2n-exponent counterexample, homometric stellar triples). The results are mostly about measuring three-photon correlations in stellar intensity interferometry, which is related but not the same thing.

- **Recent H.E.S.S. measurement (arXiv 2512.13485):** Researchers report the first third-order correlation measurements of two stars, Nunki and Dschubba, taken with the H.E.S.S. intensity interferometer in 2023. The signal was too weak to extract closure-phase information. In this paper we present the first measurements of third order correlation functions of two stellar systems, Nunki (σ Sgr) and Dschubba (δ Sco), and for the observed stellar targets the sensitivity is not high enough to extract closure phase information.
- **Why the signal is hard to get:** Due to the signal of three-photon correlations being even smaller compared to two-photon correlations, and the strongly increased computational effort, these measurements have not yet been performed by any of the astronomical intensity interferometers. A computing-cost note from the same team: computation of the three-photon correlations required significant computational resources, utilizing a high-performance computing cluster, and taking considerably longer than the data acquisition itself.
- **Closure phase background:** Strictly speaking, three-point intensity correlations only allow measuring the cosine of the closure phase. A 2014 feasibility study (arXiv 1411.2507) argued that three-point measurements could be possible for bright stars such as Sirius and Betelgeuse with single-photon counters.
- **Phase retrieval from triple correlations:** An arXiv paper (2210.03793) notes that it has been known since the 1960s that intensity triple correlations can help with the Fourier phase problem, which is the theoretical basis for the closure-phase approach.

For the specific counterexample, I'd suggest searching for the homometric-set literature directly, for example "homometric sets phase retrieval" or the author names if you have them, since that material is more likely to be in math or physics preprints than in this search index.


````

### TOOL CALL Bash  2026-12-27T12:05:58

````
command:
cd /WORK/PC-9010113; mkdir -p dl/qq; UA='Mozilla/5.0 (compatible; generic-research-client)'
B=https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/66267454e81cfe153f32b7a8f299cca3f6cec2ae/problems/PC-91141-stellar-three-photon-resolution
for f in README.md proof.md log.md; do curl -s -m 40 -A "$UA" $B/$f > dl/qq/$f & done
curl -s -m 40 -A "$UA" 'https://api.github.com/repos/DelicateNorman/stellar-triples/commits?per_page=5' > dl/qq/dn.json &
curl -s -m 40 -A "$UA" 'https://api.github.com/repos/cedrati/Homometry/commits?per_page=5' > dl/qq/ced.json &
curl -s -m 40 -A "$UA" 'https://api.github.com/repos/QingyunQian/OpenProblemHunter/commits?per_page=5&path=problems/PC-91141-stellar-three-photon-resolution' > dl/qq/qq.json &
wait; wc dl/qq/*; for f in dn ced qq; do grep -h '"message"\|"date"' dl/qq/$f.json | awk 'NR%3!=1' | cut -c1-160|head -6; done
grep -n -i "n *= *7\|every n\|all n\|general n\|n = 4\|n=4\|open\|n >= \|n \\\\ge" dl/qq/README.md dl/qq/proof.md | cut -c1-300 | head -30
grep -n -i "tuned\|four\|moment\|exponent" dl/repos/N_18_three_point_factors.md | cut -c1-240 | head -20
python3 -I /TOOLS/read_paper.py 1304.6608 --grep Rosenblatt | cut -c1-400 | head -12
````

### TOOL RESULT  2026-12-27T12:06:00

````
[1]   Done                    curl -s -m 40 -A "$UA" $B/$f > dl/qq/$f
[3]   Done                    curl -s -m 40 -A "$UA" $B/$f > dl/qq/$f
[4]   Done                    curl -s -m 40 -A "$UA" 'https://api.github.com/repos/DelicateNorman/stellar-triples/commits?per_page=5' > dl/qq/dn.json
[6]+  Done                    curl -s -m 40 -A "$UA" 'https://api.github.com/repos/QingyunQian/OpenProblemHunter/commits?per_page=5&path=problems/PC-91141-stellar-three-photon-resolution' > dl/qq/qq.json
[2]-  Done                    curl -s -m 40 -A "$UA" $B/$f > dl/qq/$f
[5]+  Done                    curl -s -m 40 -A "$UA" 'https://api.github.com/repos/cedrati/Homometry/commits?per_page=5' > dl/qq/ced.json
   38   527  3506 dl/qq/README.md
    0   255 20364 dl/qq/ced.json
    0    15  3305 dl/qq/dn.json
   46   965  5602 dl/qq/log.md
  354  3801 24506 dl/qq/proof.md
    0    13  3502 dl/qq/qq.json
  438  5576 60785 total
dl/qq/proof.md:23:**Question (PC-91141).** For each integer $n \ge 4$, does there exist a finite constant $C_n$ such that for every such pair $(\mu, \nu)$,
dl/qq/proof.md:64:By contrast, for $n = 4$ ($r = 3, m = 3$), the positive factor $B$ has $b_1/b_0 \le 4$ whereas the signed factor $A$ has $|a_1|/a_0 = 4(s+1)/(2s-1) \ge 4$ with equality only as $s \to \infty$ (and near $s \to 1^+$ the ratio approaches $8$), preventing a positive convolution from $(
dl/qq/proof.md:168:where $\tau_+ = 91/1000$ when the coefficient is negative and $\tau_- = 9/100$ when it is positive. Every nonzero weight passes $q_{\min}(I_5) > 0$:
dl/qq/proof.md:344:### 5.2. Remarks on $n = 4$ and Higher $n$
dl/qq/proof.md:346:- **Higher $n \ge 7$:** Numerical root-finding of the same dual-cancellation boundary equations $(A_r * B_m)_{i_c} = 0$, $(A_r * B_m^-)_{j_d} = 0$ immediately finds interior strictly-positive $n$-point counterexamples with $p + q = 2n + 2$ for $(r, m) = (3, 6)$ ($n = 7$), $(4, 5)$
dl/qq/proof.md:347:- **The special case $n = 4$:** Whether $d^8 \le C_4 E$ holds at $n = 4$ is not needed for disproving PC-91141 (which asks for every $n \ge 4$ and explicitly states that a disproof works at one fixed $n$). Our exploratory classification of all realizable $4$-point homometric suppo
dl/qq/proof.md:353:- OpenRSI Foundation Physics Commons proposal issue `#10113` (PC-91141): https://github.com/OpenRSI-Foundation/physics-commons/issues/10113
16:**The end coefficients of $P$ are equal, and equal to $\pm1$.** Shift $P$ and $Q$ so that they start in degree 0, with degrees $N$ and $M$. The ends of $A$ and of $B$ have coefficient 1, so $p_{0} q_{0} = p_{N} q_{M} = 1$ and $p_{0} q_{M
23:**Proof of 1.** Eliminate $z$. The exponents of $U$ lie in the hexagon $\lvert i\rvert \le N$, $\lvert j\rvert \le N$, $\lvert i - j\rvert \le N$. The part of $U$ with $x$-exponent $N$ is $P - P^{\ast}$. By symmetry, each of the six edge
27:For $0 \lt j \lt N$, the part of $U$ with $x$-exponent $N - j$ is $S_{j} P - S_{j}' P^{\ast}$, where $S_{j}$ is the sum over $i + i' = j$ of $p_{i} p_{N-i'} y^{-i}$, and $S_{j}'$ the same with $y^{-i'}$. On this line only the exponents $
35:Suppose $j \ne a$. Then $p_{j} = p_{N-j} = p \ne 0$, because $j \le N/2$ and $D$ has no term $y^{j}$. The left side is $p (1 + y^{-j}) D$, which is not zero and has all its exponents strictly between $-j$ and $N$. This contradicts (2).
   28: sets have been extensively studied by mathematicians and crystallographers. R.K. Bullough pointed out some general theorems [ 2 ] until J. Rosenblatt rephrased and extended the problem in a new algebraic framework. In music theory, the problem was studied by S. Soderberg in 1995 [ 17 ] , and by J. G
  219: Rosenblatt gave a complete classification of Z-related pairs of length 4:
  649: Rosenblatt J. “Phase
````

### TOOL CALL Bash  2026-12-27T12:06:03

````
command:
cd /WORK/PC-9010113; sed -n 344,349p dl/qq/proof.md; python3 -I -c "
import json
for f in ('dn','ced','qq'):
    for c in json.load(open('dl/qq/'+f+'.json')): print(f,c['sha'][:8],c['commit']['author']['date'],c['commit']['message'][:100].replace(chr(10),' '))"; python3 -I /TOOLS/read_paper.py 1304.6608 --lines 215-235 | cut -c1-700
````

### TOOL RESULT  2026-12-27T12:06:03

````
### 5.2. Remarks on $n = 4$ and Higher $n$

- **Higher $n \ge 7$:** Numerical root-finding of the same dual-cancellation boundary equations $(A_r * B_m)_{i_c} = 0$, $(A_r * B_m^-)_{j_d} = 0$ immediately finds interior strictly-positive $n$-point counterexamples with $p + q = 2n + 2$ for $(r, m) = (3, 6)$ ($n = 7$), $(4, 5)$ ($n = 7$), $(4, 6)$ ($n = 8$), $(5, 6)$ ($n = 9$), and $(6, 6)$ ($n = 10$).
- **The special case $n = 4$:** Whether $d^8 \le C_4 E$ holds at $n = 4$ is not needed for disproving PC-91141 (which asks for every $n \ge 4$ and explicitly states that a disproof works at one fixed $n$). Our exploratory classification of all realizable $4$-point homometric support families on $\mathbb{R}$ found only two non-identical-support grid families ($\{0,1,2,4\}$ vs. $\{0,1,3,4\}$ and $\{0,1,2,5\}$ vs. $\{0,1,3,5\}$), neither of which produced $p + q > 8$; thus $n = 5$ appears to be the sharp threshold where signed-factor dual cancellation breaks the $2n$ exponent.

---
dn 8133885c 2026-12-27T02:34:22Z Pose the exact two-photon resolution problem and derive a sharp comparison with two noisy orders
ced 2a708cef 2026-12-27T11:49:11Z Notes 31 and 32: formulas displayed correctly on GitHub  Co-Authored-By: Claude <noreply@anthropic.c
ced 0d7d139f 2026-12-27T11:48:03Z Notes 31 and 32: the energy of squares; which twin has the lower three-body energy (theorem checked 
ced 508c3ea7 2026-12-27T09:38:30Z Uniqueness of the family with 7: program ready to run, in parts  Co-Authored-By: Claude <noreply@ant
ced 7ae2ae67 2026-12-27T08:41:00Z Second complete search for 4, 5 and 6 triples: same lists, same result. READMEs, notes and main PDF 
ced a7bf407b 2026-12-27T07:25:40Z Note 30: a shortcut for the factor 3, and why a price at one point cannot prove 7  Co-Authored-By: C
qq 66267454 2026-12-27T10:51:38Z Add PC-91141 disproof: signed convolution dual cancellation at n=5 and n=6
  215: $\displaystyle\{0,1,n-2,n-1,n+1\}~\mathcal{Z}_{2n}~\{0,1,2,n-1,n+2\}$
  216: 
  217: $\displaystyle\{0,1,2,n-2,n+1\}~\mathcal{Z}_{2n}~\{0,1,3,n-1,n\}$
  218: 
  219: Rosenblatt gave a complete classification of Z-related pairs of length 4:
  220: 
  221: If $A~\mathcal{Z}~B$ with $\mathrm{card}(A)=\mathrm{card}(B)=4$ then $A$ and
  222: $B$ are of the following two types:
  223: 
  224: (i) In $\mathbb{Z}_{4n}$, $\exists a\in\{1,2,...,n-1\},~n\geq 2,$
  225: 
  226: $A=\{0,a,a+n,2n\}~\mathcal{Z}_{4n}~B=\{0,a,n,2n+a\}$
  227: 
  228: (ii) In $\mathbb{Z}_{13n}$,
  229: 
  230: $A=\{0,n,4n,6n\}~\mathcal{Z}_{13n}~B=\{0,2n,3n,7n\}$
  231: 
  232: But the question of finding the classification of all Z-related pairs for $\mathrm{card}(A)\geq 5$ is still open (see [ 1 , 4 ] ).
  233: 
  234: ## 3. Enumeration of Z-related sets
  235:
````

### TOOL CALL Bash  2026-12-27T12:09:35

````
command:
cd /WORK/PC-9010113; cat > out/proof.md <<'E'
# The bound $d^{2n}\le C_nE$ holds for $n=4$ and fails for every $n\ge5$

## 0. Statement, conventions, comparison

Notation of the problem: $V_\mu(t)=\int e^{it\cdot x}d\mu$, $P_\mu=|V_\mu|^2$ on $|t|\le1$, $T_\mu(s,t)=\mathrm{Re}[V_\mu(s)V_\mu(t)V_\mu(-s-t)]$ on $|s|,|t|,|s+t|\le1$, $E=\sup|T_\mu-T_\nu|$, $d=\min\{W_1(\mu,\nu),W_1(\mu,\nu^-)\}$. Images are probabilities on the closed unit disk with at most $n$ atoms and barycenter 0.

**Theorem A.** For every $n\ge5$ there are two centered probabilities on a segment, each with exactly $n$ atoms, with $P_\mu=P_\nu$ everywhere, such that their contractions by $h\in(0,1]$ satisfy $d(h)=h\,d(1)$ with $d(1)>0$ and $E(h)\le K h^{2n+2}$. So no finite $C_n$ exists for any $n\ge5$. More generally $d^{\gamma}\le CE$ fails for every $\gamma<2n+2$.

**Theorem B.** For $n=4$ there is a finite $C_4$ with $d^{8}\le C_4E$ whenever $P_\mu=P_\nu$. The power 8 cannot be lowered.

So among the integers $n\ge4$ the answer to the question is yes for $n=4$ and no for all others.

**What was known.** The proposers' note (Zhang and Cui, commit 8133885c) proves $d^{4n-4}\lesssim E$, proves $d^{2n}\lesssim E$ for $n=3$ and for products of factors with at most $n+1$ sites in total, gives the tuned factors of Lemma 1, and states the test $p+q>2n$. Issue #10640 (Qian) gives pairs with $p+q=2n+2$ for $n=5$ and $n=6$ by cancelling one site in each image, reports numerical roots for $n=7,8,9,10$, and leaves $n=4$ open with the remark that $n=5$ appears to be the threshold. New here: a proof for all $n\ge5$ at once, and the proof that the bound is true at $n=4$.

**Conventions.** Signed measures have finitely many atoms and real weights. $\alpha^-$ is the image of $\alpha$ under $x\mapsto-x$. $\|\alpha\|$ is total variation. For a signed measure of mass 1, the cumulants $\kappa_j(\alpha)$ are defined by the formal series $\log\int e^{zx}d\alpha=\sum_j\kappa_jz^j/j!$. They are additive under convolution, $\kappa_j(\alpha^-)=(-1)^j\kappa_j(\alpha)$, a translation changes only $\kappa_1$, and a dilation by $L$ multiplies $\kappa_j$ by $L^j$. With $m_j$ the moments, $\kappa_3=m_3-3m_2m_1+2m_1^3$ and $\kappa_5=m_5-5m_4m_1-10m_3m_2+20m_3m_1^2+30m_2^2m_1-60m_2m_1^3+24m_1^5$. "Check" refers to an exact check in `verify.py`.

# Part A. Every $n\ge5$

## A1. Tuned factors

For an integer $m\ge1$ and a real $a$ that is not an integer put $c_0=1$ and
$$c_{k+1}=c_k\,\frac{(m-k)(m+a-k)}{(k+1)(k+1-a)},\qquad 0\le k<m. \tag{1}$$

**Lemma 1.** Let $x_k=k-(m+a)/2$. If $S=\sum c_k\ne0$, the normalized measure $C=S^{-1}\sum_kc_k\delta_{x_k}$ has zero moments of orders $1,3,\dots,2m-1$, and its moment of order $2m+1$ is not zero.

*Proof.* Put $\tau=m+a$. For $j\ne l$ we have $x_j^2-x_l^2=(j-l)(j+l-\tau)\ne0$, and $2x_j=2j-\tau\neq0$, since $\tau$ is not an integer. Let $w_k=1/(x_k\prod_{l\ne k}(x_k^2-x_l^2))$. Then
$$w_k=\frac{2}{\prod_{l\ne k}(k-l)\;\prod_{l=0}^m(k+l-\tau)}=\frac{2(-1)^{m-k}}{k!(m-k)!\prod_{l=0}^m(k+l-\tau)},$$
and $w_{k+1}/w_k=-\frac{m-k}{k+1}\cdot\frac{k-\tau}{k+m+1-\tau}=\frac{(m-k)(m+a-k)}{(k+1)(k+1-a)}$. So $c_k=w_k/w_0$. For $0\le r\le m$ the leading coefficient of the Lagrange interpolation of $y^r$ at the $m+1$ distinct nodes $y_k=x_k^2$ is $\sum_ky_k^r/\prod_{l\neq k}(y_k-y_l)=\sum_kw_kx_k^{2r+1}$. It is 0 for $r<m$ and 1 for $r=m$. $\square$

This is the factor of section 11 of the proposers' note, with a free parameter. All $c_k$ are positive for $|a|<1$. We need $2<a<3$. In that case (1) gives
$$c_0>0,\quad c_1<0,\quad c_2>0,\ \dots,\ c_m>0. \tag{2}$$

## A2. The two equations

Let $m\ge2$, $D\in\{1,2\}$, $M=m+D\ge3$ and $n=m+M=2m+D$. Every $n\ge5$ occurs exactly once. Let $c$ be the list (1) for $(m,a)$ and $b_0,\dots,b_M$ the list (1) for $(M,b)$ with $0<b<1$, so $b_k>0$. Let $b'_k=b_{M-k}/b_M$. Replacing $k$ by $M-1-k$ in (1) shows that $b'$ is the list (1) for $(M,-b)$. Put
$$U_k=\sum_ic_ib_{k-i},\qquad V_k=\sum_ic_ib'_{k-i},\qquad 0\le k\le n .$$

We ask for $V_1=0$ and $U_2=0$. The first one, $c_1+b_1'=0$, reads
$$\frac{m(m+a)}{a-1}=\frac{M(M-b)}{1+b}$$
and is solved by $a=A_n/A_d$ with

- $D=1$: $A_n=(m^2-m-1)b+2m^2+2m+1$, $A_d=m^2+m+1-(2m+1)b$,
- $D=2$: $A_n=(m^2-m-2)b+2m^2+4m+4$, $A_d=m^2+3m+4-(2m+2)b$.

Put $\Delta=(m^2+3m+1)b-1$ for $D=1$ and $\Delta=(m+1)b-2$ for $D=2$. Put $(f,g)=(\frac{m+1}2,\frac{m(m+1)^2}2)$ for $D=1$ and $(f,g)=(1,m+2)$ for $D=2$. Substitution of $a$ gives the identities (check, claim 1)
$$U_2=\frac{f\,Q}{(2-b)(1+b)\Delta},\qquad U_1=\frac{2bM(M+1)}{1-b^2},\qquad V_2=\frac{f(M-b)R}{(1+b)^2(2+b)\Delta},\tag{3}$$
$$c_1b_2+c_2b_1=\frac{g(M^2-b^2)G_1}{(2-b)(1-b^2)\Delta},\qquad c_1b'_2+c_2b'_1=\frac{g(M-b)^2G_2}{(1+b)^2(2+b)\Delta},\tag{4}$$
with the following polynomials. For $D=1$:

- $Q=(6m^2+7m+2)b^3-(8m^3+22m^2+14m+4)b^2-(4m^5+26m^4+51m^3+45m^2+13m+2)b+2m^5+4m^4+5m^3+7m^2+8m+4$
- $R=(6m^2+7m+2)b^3-(6m^3-m^2-2m)b^2-(16m^3+28m^2+25m+6)b+2m^4+2m^3+3m^2+4m+4$
- $G_1=2m^3+2m^2+m-4-(2m^3+6m^2-m-3)b-(4m+1)b^2$
- $G_2=2m^3+2m^2+m-4-(4m^2-m+3)b+(4m+1)b^2$

For $D=2$:

- $Q=(3m^2+6m+3)b^3-(4m^3+21m^2+32m+15)b^2-(2m^5+19m^4+61m^3+85m^2+49m+12)b+m^5+8m^4+33m^3+80m^2+106m+60$
- $R=(3m^2+6m+3)b^3-(3m^3+6m^2+9m+6)b^2-(7m^3+25m^2+37m+15)b+m^4+6m^3+21m^2+38m+30$
- $G_1=m^4+4m^3+5m^2+2-(m^4+5m^3+4m^2-3m-1)b-(2m^2+3m+1)b^2$
- $G_2=m^4+4m^3+5m^2+2-(2m^3+5m^2+8m+3)b+(2m^2+3m+1)b^2$

**Lemma 2.** Let $(\ell,u)=\left(\frac1{m^2+3m+1},\frac m{2m+5}\right)$ for $D=1$ and $(\ell,u)=\left(\frac2{m+1},\frac{m+3}{2m+3}\right)$ for $D=2$. For every real $m\ge2$ we have $0<\ell<u<1$, $Q(\ell)>0$, $Q(u)<0$, and for $\ell<b<u$ the quantities $A_d$, $\Delta$, $A_n-2A_d$, $3A_d-A_n$, $R$, $G_1$, $G_2$ are all positive.

*Proof.* Put $m=2+x$ with $x\ge0$. After multiplication by the positive denominators, $Q(\ell)$ and $-Q(u)$ are polynomials in $x$ with nonnegative coefficients and positive constant term. For the other seven put also $b=(\ell+uy)/(1+y)$. This maps $0<y<\infty$ onto $(\ell,u)$. After multiplication by a positive factor each quantity is a polynomial in $x,y$ with nonnegative coefficients, and at least one monomial $y^j$ without $x$ has a positive coefficient. So it is positive for $x\ge0$, $y>0$. The checker computes all these coefficients with exact rational arithmetic (check, claim 1). $\square$

By the intermediate value theorem there is $b\in(\ell,u)$ with $Q=0$. Fix it. Then $U_2=0$, $V_1=0$, $0<b<1$ and $2<a<3$.

## A3. The other weights are positive

**Lemma 3.** $U_k>0$ for $k\ne2$ and $V_k>0$ for $k\ne1$, $0\le k\le n$.

*Proof.* $U_0=V_0=1$. By (3) and Lemma 2, $U_1>0$ and $V_2>0$. Let $3\le k\le n$ and let $\beta$ be $b$ or $b'$, with parameter $\epsilon b$, $\epsilon=\pm1$. For $1\le k\le M$
$$\frac{\beta_{k-1}}{\beta_k}=\frac{k(k-\epsilon b)}{(M-k+1)(M+\epsilon b-k+1)} .$$
Numerator and denominator are products of positive factors, the numerator increases with $k$ and the denominator decreases. So this ratio increases with $k$. By (4) and Lemma 2, $c_1+c_2\beta_1/\beta_2>0$. With $\beta_j=0$ outside $0\le j\le M$ consider $S_k=c_0\beta_k+c_1\beta_{k-1}+c_2\beta_{k-2}$.

- If $k-1\le M$, then $k-1\ge2$ and $S_k\ge\beta_{k-1}(c_1+c_2\beta_{k-2}/\beta_{k-1})\ge\beta_{k-1}(c_1+c_2\beta_1/\beta_2)>0$.
- If $k-1=M+1$, then $S_k=c_2\beta_M>0$.
- If $k-1>M+1$, then $S_k=0$.

The remaining terms $c_i\beta_{k-i}$ with $i\ge3$ are nonnegative by (2). In the last case the term $i=k-M$ satisfies $3\le i\le m$ and is positive. $\square$

## A4. The pair and its orders

The sums $\sum U_k=\sum c_i\sum b_j$ and $\sum V_k=\sum c_i\sum b'_j$ are positive by Lemma 3, so $\sum c_i\neq0$. Let $C$ and $B$ be the normalized centered measures of Lemma 1 for $(m,a)$ and $(M,b)$. Put
$$\mu=C*B,\qquad\nu=C*B^- .$$
Up to a translation and the normalization, $\mu$ has the weights $U_k$ and $\nu$ the weights $V_k$ on $n+1$ consecutive sites. By Lemma 3 both are probabilities with exactly $n$ atoms. They are centered. $V_B$ and $V_C$ satisfy $V(-t)=\overline{V(t)}$, so $|V_\mu|=|V_C||V_B|=|V_\nu|$ on the whole line. Moreover
$$V_\mu-V_\nu=V_C(V_B-\overline{V_B})=2iV_C\,\mathrm{Im}V_B,\qquad V_\mu-\overline{V_\nu}=2iV_B\,\mathrm{Im}V_C .$$
By Lemma 1 these begin at $t=0$ with nonzero terms of orders $p=2M+1$ and $q=2m+1$. So $\mu\ne\nu$, $\mu\ne\nu^-$, and $p+q=2(m+M)+2=2n+2$.

## A5. Contraction

Scale the pair so that its atoms lie in $[-1,1]$ and place it on a diameter of the disk. Every admissible pair or triple of baselines projects to an admissible one on the line. Let $\mu_h,\nu_h$ be the contractions by $h$. For an admissible triple put $X=V_{\mu_h}(s)V_{\mu_h}(t)V_{\mu_h}(-s-t)$ and define $Y$ in the same way for $\nu_h$. Since $V_{\mu_h}(t)=V_\mu(ht)$, the orders above and telescoping of the triple product give $|X-Y|\le K_1h^p$ and $|X-\overline Y|\le K_2h^q$ uniformly. Since $|X|=|Y|$,
$$(X-Y)(X-\overline Y)=X^2-2X\,\mathrm{Re}Y+|Y|^2=2X(\mathrm{Re}X-\mathrm{Re}Y). \tag{5}$$
All phases $hx\cdot t$ are at most 1 in absolute value, so $|X|\ge\cos^3 1$. Hence $E(h)\le K_1K_2h^{2n+2}/(2\cos^31)$. Also $d(h)=h\,d(1)$ with $d(1)>0$. So $d(h)^\gamma/E(h)\to\infty$ for every $\gamma<2n+2$, in particular for $\gamma=2n$. This proves Theorem A. $\square$

Remark. Identity (5) and the contraction argument are in the proposers' note. For $n=5$ and $n=6$ the factor sizes, the cancelled sites and the orders are those of #10640.

# Part B. The bound holds for $n=4$

## B1. Reduction to a line

Let $\mu,\nu$ be admissible with at most 4 atoms. There are at most 32 nonzero vectors $z=x-y$ or $z=x+y$ with $x$ an atom of $\mu$ and $y$ of $\nu$. Take 33 unit vectors at the angles $j\pi/33$. The condition $|v\cdot z|<\sin(\pi/66)|z|$ restricts $v$, modulo sign, to an open arc of length $\pi/33$, so each $z$ excludes at most one of them. For a remaining $v$ project both images to the line $\mathbb Rv$. A coupling of the projected measures lifts to a coupling of the original ones, and each cross distance is at most $1/\sin(\pi/66)$ times its projection. So $d(\mu,\nu)\le d(\mu_v,\nu_v)/\sin(\pi/66)$. The projected data are the original data on the baselines parallel to $v$. So $P_{\mu_v}=P_{\nu_v}$ and $E$ does not increase. It suffices to prove the bound for centered probabilities on $[-1,1]$ with at most 4 atoms. (This is section 4 of the proposers' note.)

## B2. A lower bound for $E$ by cumulants

**Lemma 4.** Fix $N$, $W$ and $I=[-1/2,1/2]$. Let $F$ be the set of functions $f(t)=\sum_{j\le N}a_je^{i\omega_jt}$ with $a_j\in\mathbb C$ and $\omega_j\in[-W,W]$. There is $c>0$ with $\sup_I|fg|\ge c\sup_I|f|\sup_I|g|$ for $f,g\in F$. For each $j$ there is $K_j$ with $|f^{(j)}(0)|\le K_j\sup_I|f|$.

*Proof.* Each $f\in F$ solves $\prod_j(\partial_t-i\omega_j)f=0$ and is determined by $\omega\in[-W,W]^N$ and its initial vector $(f,f',\dots,f^{(N-1)})(0)$. The solution and each of its derivatives depend continuously on these data, uniformly on $I$. The solutions with initial vector of maximum norm 1 form a compact family of analytic functions, none identically zero, also when frequencies coincide. On it $\sup_I|f|$ has a positive minimum and $|f^{(j)}(0)|$ a finite maximum. On pairs from this family $\sup_I|fg|$ has a positive minimum, because the product of two nonzero analytic functions is not identically zero, and $\sup_I|f|$ has a finite maximum. The claims follow by homogeneity. $\square$

**Lemma 5.** There is $c_0>0$ such that for centered probabilities $\mu,\nu$ on $[-1,1]$ with at most 4 atoms and $P_\mu=P_\nu$ on $[-1,1]$, and for $j,k\in\{3,5\}$,
$$E\ \ge\ c_0\,|\kappa_j(\mu)-\kappa_j(\nu)|\;|\kappa_k(\mu)+\kappa_k(\nu)| .$$

*Proof.* Let $f(t)=V_\mu(t)^2V_\mu(-2t)$ and $g(t)=V_\nu(t)^2V_\nu(-2t)$ on $I$. Then $|f|=|g|$, $|f|\le1$, and $\mathrm{Re}f-\mathrm{Re}g$ is the difference of the data at $(t,t)$. Identity (5) gives $|(f-g)(f-\bar g)|\le2E$ on $I$. The functions $f-g$ and $f-\bar g$ have at most 128 exponential terms with frequencies in $[-4,4]$. By Lemma 4, $\sup_I|f-g|\,\sup_I|f-\bar g|\le K E$. Near 0
$$\log f(t)=2\log V_\mu(t)+\log V_\mu(-2t)=\sum_{j\ge2}\kappa_j(\mu)\bigl(2+(-2)^j\bigr)\frac{(it)^j}{j!},$$
and the same holds for $g$ and $\nu$, and for $\bar g$ and $\nu^-$. The $j$-th Taylor coefficient of the logarithm is a polynomial in the derivatives of the function at 0 through order $j$, because the value at 0 is 1. These derivatives are bounded by $4^i$ for order $i$. So by Lemma 4, $|2-2^j||\kappa_j(\mu)-\kappa_j(\nu)|\le K\sup_I|f-g|$ and $|2-2^k||\kappa_k(\mu)+\kappa_k(\nu)|\le K\sup_I|f-\bar g|$ for odd $j,k\le5$. For $j,k\in\{3,5\}$ the factors $2-2^j$ and $2-2^k$ are not zero. $\square$

## B3. All homometric pairs with at most 4 atoms

$P_\mu=P_\nu$ on an interval gives equality of the entire functions $V_\mu(t)V_\mu(-t)$ and $V_\nu(t)V_\nu(-t)$. So the weighted difference distributions agree. Assume $d>0$. Then the common largest difference $L\in(0,2]$ is positive. Write $\mu,\nu$ as images of probabilities $U,V$ on $[0,1]$ under maps $s\mapsto x_0+Ls$, where $U$ and $V$ both have atoms at 0 and 1. The pair $(U,V)$ may be changed by reflecting $U$ or $V$ at $1/2$ and by exchanging them.

**Lemma 6 (factors).** Let $U,V$ be real polynomials of degree $N$ with nonzero constant terms, $U(1)=V(1)\neq0$ and $UU^*=VV^*$, where $F^*(z)=z^{\deg F}F(1/z)$. Then $U=CB$, $V=CB^*$ with real polynomials with nonzero constant terms and $\deg C+\deg B=N$.

*Proof.* Let $C=\gcd(U,V)$, $U=CB$, $V=CG$ with $B,G$ coprime of equal degree. Then $BB^*=GG^*$, so $B$ divides $G^*$ and $G^*=\kappa B$, $G=\kappa B^*$. From $U(1)=V(1)\ne0$ we get $\kappa=1$. $\square$

We may scale $C$ and $B$ to constant term 1. This multiplies $U$ and $V$ by one positive factor, since $U_0>0$. So below $U$ and $V$ are only determined up to a common positive factor, and all their coefficients must be nonnegative. Replacing $V$ by $V^*=C^*B$ exchanges the roles of $C$ and $B$. If $\deg C=0$ or $\deg B=0$, or if $C=\pm C^*$ or $B=\pm B^*$, then $V\in\{U,U^*\}$ and $d=0$.

**Proposition 7.** If $d>0$, then up to reflections of $U$ and $V$, their exchange, and a common positive factor, $(U,V)$ is one of the following. In all cases $U=C*B$ and $V$ is a translate of $C*B^-$.

- **2x2.** $C=\delta_0+p\,\delta_y$, $B=\delta_0+r\,\delta_{1-y}$, $p,r>0$, $0<y\le1/2$.
- **Grid.** Step $1/3$, $C=1+tz$, $B=1+b_1z+b_2z^2$, $t,b_2>0$, and $b_1\ge0$ or $b_1^2\le b_2$.
- **F1.** Step $1/4$, $C=1+tz$, $B=1-tz+z^2+\beta z^3$, $0<t<1$, $\beta>0$.
- **F2.** Step $1/4$, $C=1+kz+cz^2$, $B=1-kz+bz^2$, $b>1>c>0$, $k=\sqrt{1+bc}$.
- **F3.** Step $1/5$, $C=1-sz+(s^2-1)z^2$, $B=1+sz+z^2+s^{-1}z^3$, $s>\sqrt2$.

*Proof.* **Supports.** Let $X,Y$ be the supports of $U,V$. Let $D(X)$ be the set of differences of points of $X$ in $(0,1)$. All weights are positive, so $D(X)=D(Y)$.

*Two atoms.* If $|X|=2$ then $D(X)=\emptyset$, so $|Y|=2$. The product and the sum of the weights agree, so $V$ is $U$ or its reflection and $d=0$.

*Three and three atoms.* $\{x,1-x\}=\{y,1-y\}$, so $Y=X$ after a reflection.

*Four and three atoms.* Let $X=\{0,x_1,x_2,1\}$ and $D(Y)=\{y,1-y\}$. Then $x_1<x_2$ lie in $D(Y)$, so $x_1+x_2=1$. Also $x_2-x_1=1-2x_1\in\{x_1,1-x_1\}$, so $x_1=1/3$. Both supports lie in the grid of step $1/3$.

*Four and four atoms.* Let $X=\{0,x_1,x_2,1\}$, $A=\{x_1,1-x_1,x_2,1-x_2\}$, $e=x_2-x_1$, and define $y_1<y_2$, $A'$, $f$ in the same way for $Y$. Then $A\cup\{e\}=A'\cup\{f\}$, and $A,A'$ are invariant under $s\mapsto1-s$.

Case $A=A'$. If $x_1+x_2=1$ then $y_1,y_2$ are the two elements of $A$ and $Y=X$. Otherwise $A$ consists of two different classes $\{x_i,1-x_i\}$ and $Y$ has one inner point in each. So after a reflection $Y=X$, or $Y$ has the inner points $x_1$ and $1-x_2$. In the second case assume that $Y$ is neither $X$ nor its reflection, so $x_1,x_2\ne1/2$. Here $f=|1-x_1-x_2|\neq0$. If $e=f$, then $x_2=1/2$ or $x_1=1/2$, which is excluded. So $e,f\in A$. Since $e<x_2$ and $e<1-x_1$, we have $e=x_1$ or $e=1-x_2$. A reflection of $X$ exchanges these two and keeps $Y$. So let $x_2=2x$ with $x=x_1<1/2$. Then $|1-3x|\in\{x,2x,1-x,1-2x\}$. The equations with $1-3x$ give $x=1/4$, $1/5$, $0$, $0$. The equations with $3x-1$ give $x=1/2$, $1$, $1/2$, $2/5$. Here $x=1/4$ is excluded because $x_2\ne1/2$. For $x=1/5$ the supports are $\{0,1,2,5\}/5$ and $\{0,1,3,5\}/5$. For $x=2/5$ they are $\{0,2,4,5\}/5$ and $\{0,1,2,5\}/5$, the same pair up to reflection and exchange.

Case $A\ne A'$. The set $A\setminus A'$ is contained in $\{f\}$ and is invariant under $s\mapsto1-s$, so it is empty or $f=1/2$ and it is $\{1/2\}$. The same holds for $A'\setminus A$ and $e$. After an exchange $A\setminus A'=\{1/2\}$. Then $1/2\in A$, so $A'\setminus A=\emptyset$ and $A=A'\cup\{1/2\}$. So one inner point of $X$ is $1/2$, the other is $x\ne1/2$, and $A'=\{x,1-x\}$. Hence $y_1+y_2=1$ and $y_2-y_1=f=1/2$, so $Y=\{0,1,3,4\}/4$ and $x\in\{1/4,3/4\}$. After a reflection $X=\{0,2,3,4\}/4$.

So there are four cases: (i) $X=Y$, (ii) both supports in the grid of step $1/3$, (iii) $X=\{0,2,3,4\}/4$ and $Y=\{0,1,3,4\}/4$, (iv) $X=\{0,3,4,5\}/5$ and $Y=\{0,2,4,5\}/5$ or $\{0,1,3,5\}/5$.

**Weights, case (i), three atoms.** If the inner point is not $1/2$, the three differences are distinct, all three products $u_iu_j$ agree, and so $U=V$. If it is $1/2$, Lemma 6 applies with $N=2$ and degrees $(1,1)$. $C=1+tz$, $B=1+rz$, $U=(1,t+r,tr)$. Since $tr>0$ and $t+r>0$, both are positive. This is the type 2x2 with $y=1/2$.

**Case (i), four atoms, $x_1+x_2\neq1$.** Write $d_{ij}$ for the difference of atoms $i<j$ and number the atoms $0,1,2,3$. The only possible coincidences are $d_{01}=d_{12}$ ($x_2=2x_1$), $d_{01}=d_{13}$ ($x_1=1/2$), $d_{02}=d_{23}$ ($x_2=1/2$) and $d_{12}=d_{23}$ ($x_1=2x_2-1$). If $x_2\ne2x_1$ and $x_1\neq1/2$, the products $u_0u_1$, $u_0u_3$, $u_1u_3$ are determined separately. So $u_0,u_1,u_3$ agree with $v_0,v_1,v_3$, and by the total mass $U=V$. If $x_1\ne2x_2-1$ and $x_2\ne1/2$ the same holds with the atoms $0,2,3$. If both fail, then, since $x_1+x_2\ne1$ and $x_1<x_2$, $(x_1,x_2)$ is $(1/4,1/2)$ or $(1/2,3/4)$. Reflect both images if necessary to get $X=Y=\{0,2,3,4\}/4$ with weights $u_0,u_2,u_3,u_4$. The lags 4 and 3 give $v_0=\lambda u_0$, $v_4=u_4/\lambda$, $v_3=u_3/\lambda$ with $\lambda>0$. Lag 1 gives $v_2+v_4=\lambda(u_2+u_4)$. Insert this in lag 2, $v_2(v_0+v_4)=u_2(u_0+u_4)$, multiply by $\lambda^2$ and put $\Lambda=\lambda^2$:
$$(\Lambda(u_2+u_4)-u_4)(\Lambda u_0+u_4)-\Lambda u_2(u_0+u_4)=(\Lambda-1)\bigl(\Lambda u_0(u_2+u_4)+u_4^2\bigr)=0 .$$
So $\Lambda=1$ and $U=V$.

**Case (i), four atoms, $x_1+x_2=1$, $x_1\ne1/3$.** The classes of equal differences are $\{01,23\}$, $\{02,13\}$, $\{03\}$, $\{12\}$. Put $\alpha=u_0+u_3$, $\alpha'=u_1+u_2=1-\alpha$, $\rho=u_0-u_3$, $\rho'=u_1-u_2$. The first two classes give the invariants $\frac12(\alpha\alpha'+\rho\rho')$ and $\frac12(\alpha\alpha'-\rho\rho')$. So $\alpha\alpha'$ and $\rho\rho'$ are invariants, and so are $P_0=u_0u_3$ and $P_1=u_1u_2$. For $V$ the pair $(\alpha,\alpha')$ is the same or exchanged. If it is the same, then $\rho^2=\alpha^2-4P_0$ and $\rho'^2=\alpha'^2-4P_1$ agree, and with $\rho\rho'$ we get $V=U$ or its reflection. If it is exchanged and $\alpha\ne\alpha'$, then $(\alpha^2-4P_0)(\alpha'^2-4P_1)=(\alpha'^2-4P_0)(\alpha^2-4P_1)$ gives $(P_0-P_1)(\alpha^2-\alpha'^2)=0$. So $P_0=P_1$, the values of $\rho^2$ and $\rho'^2$ are exchanged, and up to reflection $V=(u_1,u_0,u_3,u_2)$ with $u_0u_3=u_1u_2$. This is the type 2x2 with $y=x_1$, $p=u_1/u_0$, $r=u_2/u_0$, where $C*B^-$ gives the reflection of this $V$. The case $x_1=1/3$ belongs to (ii).

**Case (ii).** $N=3$. After $V\to V^*$ if necessary $\deg C=1$. $C=1+tz$, $B=1+b_1z+b_2z^2$, $U=(1,b_1+t,b_2+tb_1,tb_2)$, $V=(b_2,b_1+tb_2,1+tb_1,t)$. The end weights are positive, so $t,b_2>0$. If $b_1<0$, then $|b_1|\le t$ and $|b_1|\le b_2/t$, so $b_1^2\le b_2$.

**Case (iii).** $N=4$, $U_1=0$, $V_2=0$. The support of $V$ is symmetric, so $V\to V^*$ is free.

*Degrees (1,3).* $C=1+tz$, $B=1+b_1z+b_2z^2+b_3z^3$, $V=(b_3,b_2+tb_3,b_1+tb_2,1+tb_1,t)$. $U_1=b_1+t=0$ and $V_2=b_1+tb_2=0$ with $t=V_4>0$ give $b_1=-t$, $b_2=1$. $V_0=b_3>0$ and $U_2=1-t^2>0$. This is F1.

*Degrees (2,2).* $C=1+c_1z+c_2z^2$, $B=1+b_1z+b_2z^2$, $V=(b_2,b_1+c_1b_2,1+c_1b_1+c_2b_2,c_1+c_2b_1,c_2)$. So $b_2,c_2>0$. $U_1=0$ gives $b_1=-c_1$ and $V_2=0$ gives $c_1^2=1+b_2c_2$. Then $U_2=b_2+c_2-c_1^2=-(1-b_2)(1-c_2)>0$, so exactly one of $b_2,c_2$ is larger than 1. $V\to V^*$ exchanges $C$ and $B$, so assume $b_2>1>c_2$. $V_1=c_1(b_2-1)>0$ gives $c_1>0$. This is F2.

**Case (iv).** $N=5$, $U_1=U_2=0$. After $V\to V^*$ if necessary the degrees are $(1,4)$ or $(2,3)$, and $V$ has the support $\{0,2,4,5\}$ or $\{0,1,3,5\}$.

*Degrees (1,4).* $C=1+tz$, $t=V_5>0$. $U_1=U_2=0$ give $b_1=-t$, $b_2=t^2$. Then $V_3=b_1+tb_2=t(t^2-1)$ and $V_4=1+tb_1=1-t^2$. Exactly one of $V_3,V_4$ is zero in both supports. This is impossible.

*Degrees (2,3).* $C=1+c_1z+c_2z^2$, $c_2=V_5>0$, $b_3=V_0>0$. $U_1=0$ gives $b_1=-c_1$, $U_2=0$ gives $b_2=c_1^2-c_2$. Then $V_4=c_1+c_2b_1=c_1(1-c_2)$ and $V_3=1+c_1b_1+c_2b_2=(1-c_2)(1+c_2-c_1^2)$. Exactly one of them is zero, so $c_2\ne1$. If $V_4=0$, then $c_1=0$, $b_1=0$, $b_2=-c_2$ and $V_2=b_1+c_1b_2+c_2b_3=c_2b_3>0$, but the support $\{0,1,3,5\}$ needs $V_2=0$. So $V_3=0$ and the support is $\{0,2,4,5\}$. Then $c_1^2=1+c_2$, $b_2=1$, and $V_1=b_2+c_1b_3=0$ gives $c_1=-1/b_3<0$. With $s=-c_1$ we get $c_2=s^2-1$, $b_1=s$, $b_3=1/s$, and $V_4=s(c_2-1)>0$ gives $s>\sqrt2$. This is F3. $\square$

The checker compares this with all supports in $\{0,\dots,N\}$ for $N\le80$ and with all homometric pairs of span at most 8 with integer weights up to 8. These finite tests are not part of the proof.

## B4. Transport and asymmetry

For a signed measure $\alpha$ of mass 0 let $\|\alpha\|_{tr}=\int|\alpha((-\infty,x])|dx$. For a difference of two probabilities it is $W_1$. It is a norm, it is translation invariant, and $\|\alpha*\beta\|_{tr}\le\|\alpha\|\,\|\beta\|_{tr}$. If $\alpha$ lives on an interval of length $\ell$, then $\|\alpha\|_{tr}\le\ell\|\alpha\|$. For $\beta$ of any mass and its translate $\beta_s$ by $s$, $\|\beta-\beta_s\|_{tr}\le|s|\|\beta\|$.

For $B$ of mass 1 let $B_c$ be its translate with mean 0 and
$$a(B)=\|B_c-B_c^-\|_{tr}.$$

**Lemma 8.** Let $B,S$ have mass 1 and live on an interval of length $\ell$, and let $S$ be symmetric about some point. Then $a(B)\le2\ell(1+\|S\|)\|B-S\|$.

*Proof.* We have $S_c=S_c^-$, so $a(B)\le2\|B_c-S_c\|_{tr}$. The means differ by at most $\ell\|B-S\|$, since $\int(x-x_0)d(B-S)$ does not depend on $x_0$. Move both by the mean of $B$, then move $S$ by the difference of the means. This gives $\|B_c-S_c\|_{tr}\le\ell\|B-S\|+\ell\|B-S\|\|S\|$. $\square$

**Lemma 9 (two sites).** Let $B$ have weights $1-p,p$ at $0,\ell$ with $0<p<1$. Then $a(B)=4\ell\min(p,1-p)|1-2p|$, $|\kappa_3(B)|=\ell^3p(1-p)|1-2p|\ge\ell^2a(B)/8$ and $a(B)\le\ell/2$.

*Proof.* By symmetry let $p\le1/2$. The positions of $B_c$ are $-p\ell$ and $(1-p)\ell$. The cumulative function of $B_c-B_c^-$ is $-p$, $1-2p$, $-p$ on the three gaps between $-(1-p)\ell,-p\ell,p\ell,(1-p)\ell$, which have lengths $(1-2p)\ell,2p\ell,(1-2p)\ell$. The sum is $4p(1-2p)\ell\le\ell/2$. The formula for $\kappa_3$ is the third central moment of a two-point law. Finally $\min(p,1-p)\le2p(1-p)$. $\square$

**Lemma 10 (three sites).** For each $T$ there is $c_T>0$ such that every $w=(w_0,w_1,w_2)$ on the sites $0,1,2$ with mass 1 and $\|w\|\le T$ satisfies $\max(|\kappa_3|,|\kappa_5|)\ge c_Ta(w)$.

*Proof.* Put $\delta=w_2-w_0$ and $\sigma=w_0+w_2$. About the site 1 the odd moments are $\delta$ and the even ones $\sigma$, so (check, claim 4)
$$\kappa_3=\delta g_3,\ g_3=1-3\sigma+2\delta^2,\qquad\kappa_5=\delta g_5,\ g_5=1-15\sigma+30\sigma^2+20\delta^2-60\sigma\delta^2+24\delta^4 .$$
If $g_3=0$, then $\delta^2=(3\sigma-1)/2$ and $g_5=-3(2\sigma-1)(\sigma-1)$. So the common zeros are $Z=\{(\tfrac12,\pm\tfrac12),(1,\pm1)\}$ in the coordinates $(\sigma,\delta)$. The Jacobian of $(g_3,g_5)$ is not zero at these points (check, claim 4). Let $\rho$ be the distance to $Z$. By this and compactness $\max(|g_3|,|g_5|)\ge c\min(1,\rho)$ on the set $\|w\|\le T$. The four points of $Z$ are measures with two equal atoms on adjacent sites or one atom at an end. These are symmetric, so Lemma 8 gives $a(w)\le K\rho$. Lemma 8 with the symmetrization $(\sigma/2,w_1,\sigma/2)$ gives $a(w)\le K|\delta|$. If $\rho\ge1/4$, then $\max(|\kappa_3|,|\kappa_5|)\ge c|\delta|/4\ge c'a(w)$. If $\rho<1/4$, then $|\delta|\ge1/4$ and $\max(|\kappa_3|,|\kappa_5|)\ge c\rho/4\ge c'a(w)$. $\square$

## B5. The estimate in each family

Let $\Phi(U,V)$ be the maximum of $|\kappa_j(U)-\kappa_j(V)||\kappa_k(U)+\kappa_k(V)|$ over $(j,k)\in\{(3,3),(3,5),(5,3)\}$. Let $\hat d=\min\{W_1(U_c,V_c),W_1(U_c,V_c^-)\}\le2$. Here $U,V$ are normalized to mass 1. Both numbers do not change under reflections and exchange of $U,V$. For $U=C*B$ and $V=C*B^-$ up to translation, with $C,B$ of mass 1, additivity gives
$$\Phi=4\max_{(j,k)}|\kappa_j(B)\kappa_k(C)|,\qquad\hat d\le\min\{\|C\|a(B),\|B\|a(C)\}, \tag{6}$$
because $U_c-V_c=C_c*(B_c-B_c^-)$ and $U_c-V_c^-=B_c*(C_c-C_c^-)$.

**Proposition 11.** There is $c>0$ with $\Phi\ge c\,\hat d^{\,8}$ for all pairs of Proposition 7.

*Proof.* Constants $c,K>0$ are absolute and may change. The grid steps $1/3,1/4,1/5$ only change constants, so in the last four families we use step 1. We show $\Phi\ge c\,a(B)a(C)$ there, with $\|B\|,\|C\|\le6$. Then $\Phi\ge c\hat d^2\ge c'\hat d^8$.

**2x2.** By Lemma 9, $\Phi\ge4\cdot\frac{y^2a(C)}8\cdot\frac{(1-y)^2a(B)}8\ge\frac{y^2}{64}a(C)a(B)$, and $y\ge2a(C)$. So $\Phi\ge a(C)^3a(B)/16\ge\hat d^4/16\ge c\hat d^8$.

**Grid.** $C$ is a positive two-site measure, so $|\kappa_3(C)|\ge a(C)/8$. If $b_1<0$, then $|b_1|\le\sqrt{b_2}\le(1+b_2)/2$ and $\|B\|\le3$. If $b_1\ge0$, then $\|B\|=1$. Lemma 10 gives $\max(|\kappa_3(B)|,|\kappa_5(B)|)\ge ca(B)$. The orders used are $(3,3)$ and $(5,3)$.

**F1.** Again $|\kappa_3(C)|\ge a(C)/8$. Put $q=2-t\in(1,2)$. $B$ has weights $(1,-t,1,\beta)/(q+\beta)$ and $\|B\|\le3$. Put $S=(1,-t,1)/q$ and $\theta=\beta/(q+\beta)$. Then $B=(1-\theta)S+\theta\delta_3$, so Lemma 8 with $S$ and with $\delta_3$ gives $a(B)\le K\min(\theta,1-\theta)\le K\beta/(1+\beta)^2$. By computation (check, claim 4)
$$\kappa_3(B)=\frac{4\beta[q(2q-3)-\beta(2q+3)]}{(q+\beta)^3},\qquad\kappa_5(B)=\frac{4\beta N_5}{(q+\beta)^5},$$
$$N_5=8q^4-45q^3+60q^2+(120q+105q^2-88q^3)\beta+(60+105q+88q^2)\beta^2-(45+8q)\beta^3 .$$
Consider $G_i=\kappa_i(B)(1+\beta)^2/\beta$ for $i=3,5$, continuous on $[1,2]\times[0,\infty)$. As $\beta\to\infty$, $G_3\to-4(2q+3)$ uniformly in $q$. If $G_3=0$, then $\beta=q(2q-3)/(2q+3)$ with $q\in[3/2,2]$, and there $(2q+3)^3N_5=192q^4(3-q)(3q-1)>0$ (check, claim 4). So $G_3$ and $G_5$ have no common zero, and $\max(|G_3|,|G_5|)\ge c$. Hence $\max(|\kappa_3(B)|,|\kappa_5(B)|)\ge ca(B)$.

**F2.** Here $1<k<\sqrt{1+b}$. Put $M_C=1+k+c$ and $M_B=1-k+b$. $C$ is positive, and $M_C\le3k$. From $k/(1+b)<1/\sqrt{1+b}<1/\sqrt2$ we get $(1-1/\sqrt2)(1+b)\le M_B\le1+b$, so $\|B\|\le6$. Lemma 10 applies to $C$ and to $B$. The formula for $\kappa_3$ in Lemma 10 gives
$$\kappa_3(C)=-\frac{(1-c)N_C}{M_C^3},\ N_C=k^2-k(1+c)-8c,\qquad\kappa_3(B)=\frac{(b-1)N_B}{M_B^3},\ N_B=k^2+k(1+b)-8b .$$
By Lemma 8 with the symmetrization, $a(C)\le K(1-c)/M_C$. So $|\kappa_3(C)|\ge c\,a(C)|N_C|/k^2$. For $B$ we have $a(B)\le Kk(b-1)/(1+b)^2$. For $b\le2$ this is Lemma 8 with the symmetrization, since $k>1$. For $b\ge2$ it is Lemma 8 with $S=\delta_2$, since $\|B-\delta_2\|\le2(1+k)/M_B\le4k/M_B$ and $(b-1)/(b+1)\ge1/3$. So $|\kappa_3(B)|\ge c\,a(B)|N_B|/(k(1+b))$.

Claim: $\max\{|N_C|/k^2,\ |N_B|/(k(1+b))\}\ge\varepsilon$ for some $\varepsilon>0$ in the whole family. Otherwise take a sequence along which both tend to 0. Since $N_C/k^2=1-(1+c)/k-8c/k^2$ and $c<1$, $k$ stays bounded. Pass to a subsequence with $k\to k_0\ge1$, $c\to c_0\in[0,1]$ and $b\to b_0\in[1,\infty]$.

- If $b_0=\infty$, then $c=(k^2-1)/b\to0$ and $N_C\to k_0^2-k_0=0$, so $k_0=1$. But $N_B/(k(1+b))\to1-8/k_0=-7$. This is a contradiction.
- If $b_0<\infty$, then $c_0(k_0+8)=k_0(k_0-1)$, $b_0(8-k_0)=k_0(k_0+1)$ and $b_0c_0=k_0^2-1$. The product of the first two gives $(k_0^2-1)(64-k_0^2)=k_0^2(k_0^2-1)$, so $k_0=1$ or $k_0^2=32$. If $k_0=1$ then $b_0=2/7<1$, a contradiction. If $k_0^2=32$, then $c_0\le1$ gives $k_0^2-2k_0-8\le0$, so $k_0\le4$, a contradiction.

So at each parameter $|\kappa_3(C)|\ge ca(C)$ or $|\kappa_3(B)|\ge ca(B)$. In the first case use $\max(|\kappa_3(B)|,|\kappa_5(B)|)\ge ca(B)$, in the second case the same for $C$. In both cases $\Phi\ge c\,a(B)a(C)$.

**F3.** $\|C\|=(s+1)/(s-1)<6$, so Lemma 10 gives $\max(|\kappa_3(C)|,|\kappa_5(C)|)\ge ca(C)$. $B$ is positive with total weight $(s+1)^2/s$ before normalization. It is $(1-\theta)S+\theta\delta_3$ with the symmetric $S=(1,s,1)/(s+2)$ and $\theta=(s+1)^{-2}$, so $a(B)\le K(s+1)^{-2}$ by Lemma 8. By computation (check, claim 4)
$$\kappa_3(B)=\frac{4s(s-1)(2s^2+7s+7)}{(s+1)^6}\ge\frac{c}{(s+1)^2}\qquad(s\ge\sqrt2).$$
So $|\kappa_3(B)|\ge ca(B)$, and $\Phi\ge c\,a(B)a(C)$ with the orders $(3,3)$ and $(3,5)$. $\square$

## B6. End of the proof

Let $\mu,\nu$ be as in B3, with $d>0$. Cumulants scale by $L^j$. For $(j,k)$ in the list of $\Phi$ we have $j+k\le8$, and $L\le2$, so $L^{j+k}\ge L^8/4$. Lemma 5 and Proposition 11 give
$$E\ \ge\ c_0\,\frac{L^8}4\,\Phi(U,V)\ \ge\ c\,L^8\hat d^{\,8}=c\,d(\mu,\nu)^8 .$$
With B1 this proves $d^8\le C_4E$ on the disk. The constant comes from compactness and is not computed.

**The power 8 is best.** Take $m=1$, $M=2$ and $a=b=1/3$ in Part A, with no cancelled site. All weights are positive, both images have 4 atoms, and the orders are $5$ and $3$. For example $U=(5,45,84,28)/162$ and $V=(14,63,75,10)/162$ (check, claim 5). By A5, $E(h)\le Kh^8$ and $d(h)=hd(1)$. So $d^\gamma\le CE$ fails for $\gamma<8$. This was known from section 11 of the proposers' note. $\square$

# What stays open

The best power for $n\ge5$. It is at least $2n+2$ by Theorem A and at most $4n-4$ by the proposers' note. For $n=5$ this is the range from 12 to 16. An explicit value of $C_4$ is not given.
E
grep -n ';' out/proof.md | head; date -u
````

### TOOL RESULT  2026-12-27T12:09:35

````
27:$$w_k=\frac{2}{\prod_{l\ne k}(k-l)\;\prod_{l=0}^m(k+l-\tau)}=\frac{2(-1)^{m-k}}{k!(m-k)!\prod_{l=0}^m(k+l-\tau)},$$
111:$$E\ \ge\ c_0\,|\kappa_j(\mu)-\kappa_j(\nu)|\;|\kappa_k(\mu)+\kappa_k(\nu)| .$$
Sun Dec 27 12:09:35 UTC 2026
````

### TOOL CALL Bash  2026-12-27T12:10:32

````
command:
cd /WORK/PC-9010113; sed -i 's/\\;/\\ /g' out/proof.md
cat >> out/log.md <<'E'
- 2026-12-27 11:52. New session. The problem now has the number PC-91141. Issue #10640 (posted 10:52 UTC) already refutes the bound at n=5 and n=6 with the same mechanism as the n=5 pair found here at 09:33. The target was changed to a decision for every n: all n>=5 at once, and n=4.
- 2026-12-27, between 11:52 and 12:00. Found that the factor degrees (m,m+1) and (m,m+2) with cancelled sites U_2 and V_1 work for every n>=5. Derived the cubic equations symbolically and sign certificates for all m>=2.
- 2026-12-27, between 11:52 and 12:00. Classified all homometric pairs with at most 4 atoms by hand. A lattice enumeration up to span 120 and all integer weights up to 9 on spans up to 9 gave the same support types. All these integer pairs had orders 3 and 3.
- 2026-12-27, between 12:00 and 12:03. Wrote verify.py. The first run had one failed line, a wrong constant (48 instead of 192) in the expected factorization for family F1. The formula was corrected and derived again. The sampling test for n=4 was too weak because it missed the tuned shapes, so tuned members were added.
- 2026-12-27, between 12:03 and 12:09. Adversarial search for small E/d^8 at n=4 (src/stress4.py, 25 runs). The smallest value found was 3.7668e-04 on the four-site grid, and the five runs per family agreed closely. This is a test and not part of the proof. Repeated the prior-work search. Nothing on n=4 or on all n>=5 beyond the remarks in #10640.
E
cat > out/sources.md <<'E'
# Sources opened

- Proposal #10113 (PC-91141), https://github.com/OpenRSI-Foundation/physics-commons/issues/10113 . The statement and the accepted form of a disproof.
- X. Zhang and Z. Cui, note and code, https://github.com/DelicateNorman/stellar-triples/tree/8133885c2d6afa6d1bca75c1ee9d5db45bd7fda9 . Read sections 1 to 13 and 22 of proof.md. Used the projection to a line, the lemma on exponential sums, the product identity for the triple data, the tuned factors, the bound 4n-4 and the test p+q>2n.
- Issue #10640 by Qingyun Qian, https://github.com/OpenRSI-Foundation/physics-commons/issues/10640 , with its proof at https://github.com/QingyunQian/OpenProblemHunter/tree/66267454e81cfe153f32b7a8f299cca3f6cec2ae/problems/PC-91141-stellar-three-photon-resolution . Read the issue, and searched proof.md and read its section 5.2. Counterexamples at n=5 and n=6, numerical roots for n=7 to 10, a remark without proof on n=4.
- arXiv:2512.13485, https://arxiv.org/abs/2512.13485 . Abstract only. Third-order intensity correlations give the cosine of the closure phase.
- arXiv:1701.08947, https://arxiv.org/abs/1701.08947 . Abstract only. Almost sure recovery of sparse signals from Fourier intensities.
- arXiv:1807.07237, https://arxiv.org/abs/1807.07237 . Propositions 1 and 2. Moment comparison for atomic distributions.
- arXiv:1304.6608, https://arxiv.org/abs/1304.6608 . Section 2, the passage that quotes the classification of Z-related four-element sets in cyclic groups by Rosenblatt. It concerns sets without weights in cyclic groups, not weighted measures on a line.
- cedrati/Homometry, main note on triples, https://github.com/cedrati/Homometry/blob/HEAD/triples/notes/01_main_note.md . Sections 1, 2 and 7. Product formula for triple counts of homometric pairs.
- arXiv:2611.40405, https://arxiv.org/abs/2611.40405 . Abstract and section headings only. Stability of sparse periodic phase retrieval, a different question.
E
cat > out/README.md <<'E'
# PC-91141: the bound d^(2n) <= C_n E holds for n=4 and fails for every n>=5

For images with identical two-photon signals the question asks, for each integer n>=4, whether d^(2n) <= C_n E with a finite constant.
The answer is now known for every n.

- n=4: yes. The power 8 is best possible.
- every n>=5: no. There are fixed pairs with E(h) <= K h^(2n+2) and d(h) = h d(1) under contraction by h.

## Claims

1. For every n>=5 there are two centered line images with exactly n sources, equal pair signals, and first moment discrepancy orders p, q in the two orientations with p+q=2n+2. The proof is uniform in n and uses sign certificates that hold for all m>=2, where n=2m+1 or n=2m+2.
2. Explicit pairs for n=5 to 24 confirm this without the certificates. For n=5 to 8 a direct evaluation of the signals shows that d^(2n)/E grows by a factor close to 4 at each halving of the size.
3. All pairs of images on a line with at most 4 sources and equal pair signals are classified: identical or mirror images, 2x2 products, four-site grids, and three explicit families F1, F2, F3.
4. For n=4 there is a finite C_4 with d^8 <= C_4 E. The constant comes from compactness and is not computed.
5. The power 8 at n=4 cannot be lowered. (Known from the proposers' note, checked here on a rational pair.)

## Comparison with earlier work

Issue #10640 (Qian) refuted the bound at n=5 and n=6 before this work was finished. It cancels one site in each image of a product with a signed tuned factor. The n=5 and n=6 pairs here have the same factor sizes, cancelled sites and orders.
It reports numerical roots for n=7 to 10 and leaves n=4 open, with the remark that n=5 appears to be the threshold.
New here: a proof for all n>=5 at once, and the proof that the bound is true at n=4. So the threshold is settled.
The proposers' note (Zhang and Cui) gives the reduction to a line, the tuned factors, the test p+q>2n, the case n=3 and the general bound with the power 4n-4.

## Reproduce

`python3 -I verify.py` (standard library only, about 20 seconds, exit code 0 if all claims pass). `python3 -I verify.py 3` runs claim 3 alone.
The output is in `check_output.txt`. The proofs are in `proof.md`. Claims 3 and 4 are proved there, and the program checks the algebra exactly and runs independent finite tests.
`src/stress4.py` is the adversarial search for small E/d^8 at n=4, with its result in `runs/stress4.txt`. The smallest value found in that search is 3.7668e-04. This is a test, not a bound.

## Open

The best power for n>=5. It lies between 2n+2 (here) and 4n-4 (proposers' note). An explicit C_4 is not given.
E
cat > work/mk.py <<'E'
import json,sys,platform
r=dict([setup field],claim="full solution",
title="The bound d^(2n) <= C_n E is true for n=4 and false for every n>=5",
open_part="The whole question, for each integer n>=4. It proves the bound at n=4, which was open, and disproves it for all n>=5 at once, where only n=5 and n=6 had been proved false.",
builds_on="#10640",
result="The question is decided for every n>=4. For n=4 there is a finite C_4 with $d^8\\le C_4E$ for all images with identical pair signals, and the power 8 cannot be lowered. For every n>=5 no finite C_n exists. In that case there is a fixed pair of centered line images with exactly n sources and identical pair signals, whose first moment discrepancy orders in the two orientations satisfy $p+q=2n+2$. Contraction by h gives $d=h d(1)$ with $d(1)>0$ and $E\\le K h^{2n+2}$, so $d^{2n}/E$ grows at least like $h^{-2}$. The pairs come from one construction with factor degrees (m,m+1) or (m,m+2), one cancelled source in each image, and a cubic equation whose root and signs are certified for all m>=2. The proof for n=4 classifies all pairs with at most four sources and equal pair signals and bounds E from below by products of third and fifth cumulants of the two factors. Issue #10640 had already refuted n=5 and n=6. The proof for all n>=5 and the positive answer at n=4 are new.",
checker_note="verify.py checks the identities and the sign certificates for all n>=5 in exact rational arithmetic, tests explicit pairs for n=5 to 24, and compares the n=4 classification with exhaustive lattice enumerations. The compactness steps for n=4 are proved in proof.md, and the program checks their algebra exactly.",
sources=["Proposal #10113 (PC-91141), https://github.com/OpenRSI-Foundation/physics-commons/issues/10113, statement",
"X. Zhang and Z. Cui, Resolving stellar images with identical two-photon data, https://github.com/DelicateNorman/stellar-triples/tree/8133885c2d6afa6d1bca75c1ee9d5db45bd7fda9, reduction to a line, exponential sums, tuned factors, bound 4n-4, test p+q>2n",
"Q. Qian, issue #10640, https://github.com/OpenRSI-Foundation/physics-commons/issues/10640, counterexamples at n=5 and n=6 and remarks on other n",
"arXiv:2512.13485, https://arxiv.org/abs/2512.13485, abstract, signal model",
"arXiv:1701.08947, https://arxiv.org/abs/1701.08947, abstract, generic uniqueness for sparse signals",
"arXiv:1807.07237, https://arxiv.org/abs/1807.07237, Propositions 1 and 2, moment comparison",
"arXiv:1304.6608, https://arxiv.org/abs/1304.6608, section 2, classification of unweighted four-element sets in cyclic groups",
"cedrati/Homometry, main note on triples, https://github.com/cedrati/Homometry/blob/HEAD/triples/notes/01_main_note.md, product formula for triple counts",
"arXiv:2611.40405, https://arxiv.org/abs/2611.40405, abstract, a different stability question"],
software="Python %s, standard library only"%platform.python_version(),
notes=["Method for n>=5: product of two tuned factors, one of them with a negative weight, and one cancelled site in each image. Root by the intermediate value theorem, signs by polynomials with nonnegative coefficients.",
"Method for n=4: complete classification of pairs with equal weighted differences, then a lower bound for E by cumulants of the two factors, uniform through collisions and vanishing fluxes.",
"Hypotheses: exactly those of the problem. Pair signals are identical on the whole disk.",
"Open: the best power for n>=5, which lies between 2n+2 and 4n-4. C_4 is finite but not computed.",
"Closest earlier result: issue #10640, counterexamples at n=5 and n=6, numerical roots for n=7 to 10, and an unproved remark that n=5 appears to be the threshold. New here: all n>=5 with proof, and the proof that the bound holds at n=4.",
"The sharpness of the power 8 at n=4 and the general power 4n-4 are from the proposers' note."],
[setup field])
json.dump(r,open(sys.argv[1],'w'),indent=1,ensure_ascii=False); print(len(r['title']))
E
python3 -I work/mk.py out/summary.json
(cd out && /usr/bin/time -f %es python3 -I verify.py > check_output.txt; echo exit $?) & (cd out && /usr/bin/python3 -I verify.py > ../work/v310.txt; echo py310 exit $?) &
python3 -I /TOOLS/list_issues.py PC-91141 | cut -c1-200 > work/iss1.txt &
python3 -I /TOOLS/list_issues.py --comments 10113 PC-91141 | tail -4 | cut -c1-500 > work/iss2.txt & 
python3 -I /TOOLS/list_issues.py --comments 10640 PC-91141 | tail -4 | cut -c1-500 > work/iss3.txt & wait
cat work/iss?.txt; grep "CLAIM\|FAILED\|smallest" out/check_output.txt | cut -c1-170; grep -n ';' out/*.md out/summary.json | head; grep -il 'notes_plan.md\|notes_statement.md\|notes_literature.md\|[setup file]' out/* out/*/*; rm -rf out/__pycache__; ls -R out; date -u
````

### TOOL CALL WebSearch  2026-12-27T12:10:33

````
query:
two signed or positive discrete measures equal autocorrelation, matching moments up to order p and reflected up to order q, bound p+q number of atoms, Prouhet-Tarry-Escott homometric Padé approximant dissertation

mode:
standard
````

### TOOL RESULT  2026-12-27T12:10:56

````
66
21.18s
exit 0
[1]   Done                    ( cd out && /usr/bin/time -f %es python3 -I verify.py > check_output.txt; echo exit $? )
[3]   Done                    python3 -I /TOOLS/list_issues.py PC-91141 | cut -c1-200 > work/iss1.txt
[4]-  Done                    python3 -I /TOOLS/list_issues.py --comments 10113 PC-91141 | tail -4 | cut -c1-500 > work/iss2.txt
[5]+  Done                    python3 -I /TOOLS/list_issues.py --comments 10640 PC-91141 | tail -4 | cut -c1-500 > work/iss3.txt
py310 exit 0
[2]+  Done                    ( cd out && /usr/bin/python3 -I verify.py > ../work/v310.txt; echo py310 exit $? )
#10666 by gawakkyu0603-bit, 2026-12-27T12:06:25Z, labels none
  [PC-91141] Solution: Counterexamples for every number of stellar points from five onwards
  Result: For each n >= 5 two centered positive images have exactly n sites each. Their pair signals agree at all baselines. Under contraction by h their transport distance up to inversion has order h

#10640 by QingyunQian, 2026-12-27T10:52:43Z, labels type:solution,needs-info
  [PC-91141] Solution: Disproof via signed convolution dual cancellation at n = 5 and n = 6
  Result: Complete disproof (No): at n = 5 (and likewise at n = 6), no finite constant C_n exists such that P_mu = P_nu implies d(mu, nu)^{2n} <= C_n ||T_mu - T_nu||_infty for all centered n-point pro

2 issue(s) name PC-91141
Schuture, 2026-12-27T10:21:36Z
  Thank you for proposing this problem. It has been accepted as PC-91141 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #10113
Schuture, 2026-12-27T10:54:57Z
  Thank you for this submission. Before it can be processed, some information is missing or could not be read: - **Problem**: PC-91141 is not in the problem list yet. If it was accepted recently, nothing needs to be changed: the intake reads this issue again once the problem is listed Please edit the issue ("..." menu, then "Edit") and add it; the intake reads the issue again automatically. The fields are described in the form https://github.com/OpenRSI-Foundation/physics-commons/issues/new?temp

1 comment(s) on #10640
CLAIM 1: PASS  for every n>=5 two homometric n-atom probabilities with orders p+q=2n+2 (sign certificates, all m>=2)
CLAIM 2: PASS  explicit pairs for n=5..24 and direct growth of d^(2n)/E for n=5..8
CLAIM 3: PASS  homometric pairs with at most 4 atoms: 2x2 products, four-site grids, F1, F2, F3 (proof in proof.md, exhaustive finite tests here)
      test: smallest E/d^8 in 1900 members (2x2, grid, F1, F2, F3): 1.15e+00 5.69e-03 4.30e-02 1.40e-01 3.39e+00
CLAIM 4: PASS  at n=4 the bound d^8 <= C_4 E holds (proof in proof.md, its algebra checked exactly here)
CLAIM 5: PASS  a 4-atom pair with p+q=8, so d^8 is the best power at n=4
ALL 5 CLAIMS PASS
grep: out/__pycache__: Is a directory
grep: out/runs: Is a directory
grep: out/src: Is a directory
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
stress4.txt

out/src:
stress4.py
Sun Dec 27 12:10:56 UTC 2026
````

### TOOL RESULT  2026-12-27T12:11:02

````
Web search results for query: "two signed or positive discrete measures equal autocorrelation, matching moments up to order p and reflected up to order q, bound p+q number of atoms, Prouhet-Tarry-Escott homometric Padé approximant dissertation"

Links: [{"title":"tum.de","url":"https://mediatum.ub.tum.de/doc/1453778/882647.pdf"},{"title":"The Prouhet-Tarry-Escott problem","url":"https://libuwspaceprd02.uwaterloo.ca/handle/10012/7205"},{"title":"The Thue-Morse Transform","url":"https://arxiv.org/pdf/2604.06243"},{"title":"Prouhet–Tarry–Escott problem","url":"https://www.wikipedia.com/wiki/Prouhet-Tarry-Escott_problem"},{"title":"emis.univie.ac.at","url":"https://emis.univie.ac.at/journals/PIMB/095/n095p045.pdf"},{"title":"Caley Timothy","url":"https://uwspace.uwaterloo.ca/bitstream/10012/7205/1/Caley_Timothy.pdf"},{"title":"# The two-dimensional Prouhet-Tarry-Escott problem","url":"https://mediatum.ub.tum.de/doc/1392001/document.pdf"},{"title":"Euler, Pisot, Prouhet-Thue-Morse, Wallis and the duplication of sines","url":"https://arxiv.org/pdf/math/0610525"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2603.11100v2"},{"title":"Orthogonal polynomials, quantum walks and the Prouhet-Tarry-Escott problem","url":"https://arxiv.org/pdf/2509.09948"}]

The search did not turn up a dissertation that matches your full description: two signed or positive measures with equal autocorrelation, matched up to order p, reflected up to order q, and bounded by p+q atoms. It did surface related work on the Prouhet-Tarry-Escott (PTE) problem and homometric-style equivalence.

- **Closest hit, but not a match:** A TUM dissertation by Viviana Ghiglione on switching components in discrete tomography. It links switching components to PTE and to pure product polynomials, and it treats PTE complexity and algorithms. [tum.de thesis](https://mediatum.ub.tum.de/doc/1453778/882647.pdf)
- **PTE thesis:** Timothy Caley's 2012 Waterloo PhD thesis covers ideal PTE solutions (k = n−1), number-field extensions, and bounds on the constant C_n. [UWSpace](https://uwspace.uwaterloo.ca/bitstream/10012/7205/1/Caley_Timothy.pdf)
- **Higher-dimensional PTE:** Alpers and Tijdeman's two-dimensional PTE paper gives parametric solutions for n in {2, 3, 4, 6} with optimal size. [TUM PDF](https://mediatum.ub.tum.de/doc/1392001/document.pdf)
- **Signed-moment framing:** A 2026 arXiv paper on the Thue-Morse transform writes PTE identities through signed generating polynomials, where vanishing order at x = 1 controls the PTE degree. [arXiv 2604.06243](https://arxiv.org/pdf/2604.06243)
- **Other recent work:** An arXiv paper on orthogonal polynomials and quantum walks connects to PTE, and a combinatorial-designs paper also addresses it. [arXiv 2509.09948](https://arxiv.org/pdf/2509.09948); [arXiv 2603.11100](https://arxiv.org/abs/2603.11100v2)

For the exact statement you have in mind, try searching for "homometric measures," "autocorrelation Padé," or "phase retrieval uniqueness atoms" directly. The p+q atom bound resembles results in the phase-retrieval and Prony-type literature, but I did not verify that here.


````

## ASSISTANT  2026-12-27T12:11:04

A second submission, `#10666`, appeared at 12:06 UTC, about four minutes ago. It claims counterexamples for every n≥5, which overlaps my first half, so I need to read it in full.

### TOOL CALL Bash  2026-12-27T12:11:05

````
command:
cd /WORK/PC-9010113; curl -s -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/10666 > dl/iss/10666.json; python3 -I -c "
import json
b=json.load(open('dl/iss/10666.json'))['body']
print(b[:8500])"
````

### TOOL RESULT  2026-12-27T12:11:06

````
### Problem

PC-91141 How well can three-photon correlations resolve stellar images with identical two-photon signals? (https://openrsi.foundation/openrsi-physics/#commons/p/PC-091141)

[Official assignment of PC-91141](https://github.com/OpenRSI-Foundation/physics-commons/issues/10113#issuecomment-8117897995)

### Which open part does this address?

Extension to every number of sites from five onwards. The original yes-or-no question was answered in #10640.

### Earlier submissions this builds on

[Zhang and Cui, #10113](https://github.com/OpenRSI-Foundation/physics-commons/issues/10113) developed the reflection and interpolation method in Sections 9 to 13 of their note. [Qingyun Qian, #10640](https://github.com/OpenRSI-Foundation/physics-commons/issues/10640) already disproved the original universal bound for n = 5 and 6 by signed convolution with different cancellations in the two orientations. The [proof, Sections 3–5](https://github.com/QingyunQian/OpenProblemHunter/blob/66267454e81cfe153f32b7a8f299cca3f6cec2ae/problems/PC-91141-stellar-three-photon-resolution/proof.md) also reports numerical examples for n = 7 through 10 in Section 5.2. The contribution here is a uniform analytic construction and positivity proof covering every integer n >= 5. My earlier seven-point example canceled the same coefficient in both orientations.

### Result

For each n >= 5 two centered positive images have exactly n sites each. Their pair signals agree at all baselines. Under contraction by h their transport distance up to inversion has order h, whereas the supremum difference of real triple signals has order h^(2n+2). Thus d^(2n)/E is unbounded. Two factors of degrees a and b with a+b=n and b-a in {1,2} have leading odd orders 2a+1 and 2b+1. One parameter interval gives a zero at index two in one orientation and index one in the other, with all remaining product weights positive.

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

https://github.com/gawakkyu0603-bit/physics/tree/main/OpenRSI-Physics/physics-commons-pc91141/general

### AI trajectory

trace/derivation.md and log.md contain selected research milestones, commands and results. Raw session material is omitted. See audit.md for independent checks.

### Sources used

- Zhang and Cui, https://github.com/OpenRSI-Foundation/physics-commons/issues/10113
- Their [prior analysis](https://github.com/DelicateNorman/stellar-triples/blob/8133885c2d6afa6d1bca75c1ee9d5db45bd7fda9/proof.md)
- [Zmija et al.](https://arxiv.org/abs/2512.13485), [Beinert](https://arxiv.org/abs/1605.05482) and [Beinert and Plonka](https://arxiv.org/abs/1701.08947). See log.md for context.
- [My earlier seven-point construction](https://github.com/gawakkyu0603-bit/physics/tree/e900869ae5cebe54931af94cc2351223e8cbf37f/OpenRSI-Physics/physics-commons-pc91141). This is my first Issue for the problem.
- [Qingyun Qian, #10640](https://github.com/OpenRSI-Foundation/physics-commons/issues/10640), [proof, Sections 3–5](https://github.com/QingyunQian/OpenProblemHunter/blob/66267454e81cfe153f32b7a8f299cca3f6cec2ae/problems/PC-91141-stellar-three-photon-resolution/proof.md).

### Tools used

Codex (GPT-6) with independent adversarial review. Python standard library, assertions enabled.

### Contributors

Yohtaro Soga | Independent researcher | | gawakkyu0603-bit | solver

### Notes

The original question requires only one fixed n. See [Qian, #10640](https://github.com/OpenRSI-Foundation/physics-commons/issues/10640) for the earlier disproof. I request consideration of the extension to every n >= 5. The case n = 4 and the best replacement exponents remain open here. Exact checks cover the explicit n = 5 example.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at t
[... 356 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:11:45

````
command:
cd /WORK/PC-9010113; echo "- 12:11 UTC: #10666 (posted 12:06) proves all n>=5 with same construction, leaves n=4 open. Reframe: n=4 is the new theorem, reorder claims (1 classification,2 bound,3 sharp,4 all n>=5,5 explicit pairs)." >> notes.md
mkdir -p dl/gk; U=https://raw.githubusercontent.com/gawakkyu0603-bit/physics/main/OpenRSI-Physics/physics-commons-pc91141/general; for f in README.md proof.md log.md; do curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' $U/$f > dl/gk/$f & done; wait; wc -c dl/gk/*; grep -n -i "n *= *4\|n=4\|four" dl/gk/*.md | cut -c1-250 | head
cat > work/reorg.py <<'E'
import re,sys
p='out/proof.md'; s=open(p).read()
i=s.index('# Part A. Every'); j=s.index('# Part B. The bound'); k=s.index('# What stays open')
head,A,B,tail=s[:i],s[i:j],s[j:k],s[k:]
def sub(t):
    # sections, parts, theorems (swap)
    t=re.sub(r'(?<![\w$\\])([AB])([1-6])\b',lambda m:('B' if m[1]=='A' else 'A')+m[2],t)
    t=re.sub(r'\b(Part|Theorem) ([AB])\b',lambda m:m[1]+' '+('B' if m[2]=='A' else 'A'),t)
    L={4:1,5:2,6:3,7:4,8:5,9:6,10:7,11:8,1:9,2:10,3:11}
    t=re.sub(r'\b(Lemma|Proposition) (\d+)\b',lambda m:'%s %d'%(m[1],L[int(m[2])]),t)
    Eq={5:1,6:2,1:3,2:4,3:5,4:6}
    t=re.sub(r'\\tag\{(\d)\}',lambda m:'\\tag{%d}'%Eq[int(m[1])],t)
    t=re.sub(r'\b(list|lists|by|By|Identity|case|in|of|to|multiplying|identities|case) \((\d)\)(?!\w)',lambda m:'%s (%d)'%(m[1],Eq[int(m[2])]),t)
    t=t.replace('Replacing $k$ by $M-1-k$ in (1)','Replacing $k$ by $M-1-k$ in (3)').replace('In that case (1) gives','In that case (3) gives')
    C={1:4,2:5,3:1,4:2,5:3}
    return re.sub(r'\(check, claim (\d)\)',lambda m:'(check, claim %d)'%C[int(m[1])],t)
A,B,head,tail=map(sub,(A,B,head,tail))
# identity (1) is stated once, in the conventions
A=A.replace("""Since $|X|=|Y|$,
$$(X-Y)(X-\\overline Y)=X^2-2X\\,\\mathrm{Re}Y+|Y|^2=2X(\\mathrm{Re}X-\\mathrm{Re}Y). \\tag{1}$$
All phases""","""Since $|X|=|Y|$, identity (1) applies.
All phases""")
assert '\\tag{1}' not in A
h0=head.index('**Theorem B.**'); h1=head.index('**Theorem A.**'); h2=head.index('So among the integers')
thB,thA=head[h0:h1],head[h1:h2]
head=head[:h0]+thA+thB+head[h2:]
a=head.index('**What was known.**'); b=head.index('**Conventions.**')
head=head[:a]+"""**What was known and what is new.** The proposers' note (Zhang and Cui, commit 8133885c) proves $d^{4n-4}\\lesssim E$, proves $d^{2n}\\lesssim E$ for $n=3$ and for products of factors with at most $n+1$ sites in total, gives the tuned factors of Lemma 9, and states the test $p+q>2n$. Issue #10640 (Qian) disproves the bound for $n=5$ and $n=6$ with $p+q=2n+2$, by cancelling one site in each image. It leaves $n=4$ open with the remark that $n=5$ appears to be the threshold. Issue #10666 (Soga) proves the counterexamples for every $n\\ge5$ with factor degrees $(m,m+1)$ and $(m,m+2)$, and leaves $n=4$ open. **New here is Theorem A**, the proof that the bound is true at $n=4$, with the classification it needs. It completes the answer for every $n\\ge4$. Theorem B is the result of #10666. Part B gives a proof found independently, with the same factor degrees and cancelled sites, so that this text decides every $n$ by itself.

"""+head[b:]
head=head.rstrip()+"""

**An identity.** For complex $X,Y$ with $|X|=|Y|$,
$$(X-Y)(X-\\overline Y)=X^2-2X\\,\\mathrm{Re}Y+|Y|^2=2X(\\mathrm{Re}X-\\mathrm{Re}Y). \\tag{1}$$

"""
head=head.replace('# The bound $d^{2n}\\le C_nE$ holds for $n=4$ and fails for every $n\\ge5$','# The bound $d^{8}\\le C_4E$ holds for $n=4$, so among $n\\ge4$ the power $2n$ is right only for $n=4$')
open(p,'w').write(head+B+A+tail)
# verify.py: reorder claims
v=open('out/verify.py').read(); C={1:4,2:5,3:1,4:2,5:3}
v=re.sub(r'\bclaim\((\d), st',lambda m:'claim(%d, st'%C[int(m[1])],v)
v=re.sub(r'print\("Claim (\d):',lambda m:'print("Claim %d:'%C[int(m[1])],v)
v=re.sub(r'def claim(\d)\(',lambda m:'def claim%d('%C[int(m[1])],v)
v=re.sub(r'# =+ CLAIM (\d):',lambda m:'# ============ CLAIM %d:'%C[int(m[1])],v)
v=v.replace('certificates of claim 1','certificates of claim 4')
v=v.replace('"""Checker for: d^(2n) <= C_n E holds for n=4 and fails for every n>=5 (PC-91141).','"""Checker for: d^8 <= C_4 E holds at n=4, and d^(2n) <= C_n E fails for every n>=5 (PC-91141).')
open('out/verify.py','w').write(v)
E
cp out/proof.md work/proof_old.md; cp out/verify.py work/verify_old.py; python3 -I work/reorg.py
grep -n '^#\|\*\*Lemma\|\*\*Prop\|\\tag\|Lemma [0-9]\|Prop.* [0-9]\| ([1-6])\|claim [0-9]\|Part [AB]\|Theorem [AB]\| [AB][1-6]\b' out/proof.md | cut -c1-210
````

### TOOL RESULT  2026-12-27T12:11:45

````
Claude Code can't be sure it read this command the way the shell will, so it can't rule out a dangerous removal. This requires explicit approval. A command that deletes nothing can be sent again in plain syntax that bash and zsh both read, and that is not a workaround. A command that deletes anything, by rm or any other means, needs the user: do not send that part again.
````

## ASSISTANT  2026-12-27T12:11:49

The command deletes nothing, but the shell guard couldn't parse it. I'll put the script in a file and use plain commands.

### TOOL CALL Write  2026-12-27T12:12:02

````
file_path:
/WORK/PC-9010113/work/reorg.py

content:
import re
p = 'out/proof.md'
s = open(p).read()
i = s.index('# Part A. Every')
j = s.index('# Part B. The bound')
k = s.index('# What stays open')
head, A, B, tail = s[:i], s[i:j], s[j:k], s[k:]


def sub(t):
    # swap the names of the two parts, renumber lemmas, equations and claims
    t = re.sub(r'(?<![\w$\\])([AB])([1-6])\b', lambda m: ('B' if m[1] == 'A' else 'A') + m[2], t)
    t = re.sub(r'\b(Part|Theorem) ([AB])\b', lambda m: m[1] + ' ' + ('B' if m[2] == 'A' else 'A'), t)
    L = {4: 1, 5: 2, 6: 3, 7: 4, 8: 5, 9: 6, 10: 7, 11: 8, 1: 9, 2: 10, 3: 11}
    t = re.sub(r'\b(Lemma|Proposition) (\d+)\b', lambda m: '%s %d' % (m[1], L[int(m[2])]), t)
    Eq = {5: 1, 6: 2, 1: 3, 2: 4, 3: 5, 4: 6}
    t = re.sub(r'\\tag\{(\d)\}', lambda m: '\\tag{%d}' % Eq[int(m[1])], t)
    t = re.sub(r'\b(list|by|By|Identity) \((\d)\)(?!\w)', lambda m: '%s (%d)' % (m[1], Eq[int(m[2])]), t)
    t = t.replace('Replacing $k$ by $M-1-k$ in (1)', 'Replacing $k$ by $M-1-k$ in (3)')
    t = t.replace('In that case (1) gives', 'In that case (3) gives')
    C = {1: 4, 2: 5, 3: 1, 4: 2, 5: 3}
    return re.sub(r'\(check, claim (\d)\)', lambda m: '(check, claim %d)' % C[int(m[1])], t)


A, B, head, tail = map(sub, (A, B, head, tail))
old = """Since $|X|=|Y|$,
$$(X-Y)(X-\\overline Y)=X^2-2X\\,\\mathrm{Re}Y+|Y|^2=2X(\\mathrm{Re}X-\\mathrm{Re}Y). \\tag{1}$$
All phases"""
assert old in A
A = A.replace(old, "Since $|X|=|Y|$, identity (1) applies.\nAll phases")
h0 = head.index('**Theorem B.**')
h1 = head.index('**Theorem A.**')
h2 = head.index('So among the integers')
head = head[:h0] + head[h1:h2] + head[h0:h1] + head[h2:]
a = head.index('**What was known.**')
b = head.index('**Conventions.**')
head = head[:a] + """**What was known and what is new.** The proposers' note (Zhang and Cui, commit 8133885c) proves $d^{4n-4}\\lesssim E$, proves $d^{2n}\\lesssim E$ for $n=3$ and for products of factors with at most $n+1$ sites in total, gives the tuned factors of Lemma 9, and states the test $p+q>2n$. Issue #10640 (Qian) disproves the bound for $n=5$ and $n=6$ with $p+q=2n+2$, by cancelling one site in each image. It leaves $n=4$ open with the remark that $n=5$ appears to be the threshold. Issue #10666 (Soga) proves the counterexamples for every $n\\ge5$ with factor degrees $(m,m+1)$ and $(m,m+2)$, and leaves $n=4$ open. **New here is Theorem A**, the proof that the bound is true at $n=4$, with the classification it needs. It completes the answer for every $n\\ge4$. Theorem B is the result of #10666. Part B gives a proof that was found independently, with the same factor degrees and cancelled sites, so that this text decides every $n$ by itself.

""" + head[b:].rstrip() + """

**An identity.** For complex $X,Y$ with $|X|=|Y|$,
$$(X-Y)(X-\\overline Y)=X^2-2X\\,\\mathrm{Re}Y+|Y|^2=2X(\\mathrm{Re}X-\\mathrm{Re}Y). \\tag{1}$$

"""
t0 = '# The bound $d^{2n}\\le C_nE$ holds for $n=4$ and fails for every $n\\ge5$'
assert t0 in head
head = head.replace(t0, '# The bound $d^8\\le C_4E$ holds, so among $n\\ge4$ the power $2n$ is right only for $n=4$')
open(p, 'w').write(head + B + A + tail)

v = open('out/verify.py').read()
C = {1: 4, 2: 5, 3: 1, 4: 2, 5: 3}
v = re.sub(r'\bclaim\((\d), st', lambda m: 'claim(%d, st' % C[int(m[1])], v)
v = re.sub(r'print\("Claim (\d):', lambda m: 'print("Claim %d:' % C[int(m[1])], v)
v = re.sub(r'def claim(\d)\(', lambda m: 'def claim%d(' % C[int(m[1])], v)
v = re.sub(r'# =+ CLAIM (\d):', lambda m: '# ============ CLAIM %d:' % C[int(m[1])], v)
v = v.replace('certificates of claim 1', 'certificates of claim 4')
v = v.replace('d^(2n) <= C_n E holds for n=4 and fails for every n>=5 (PC-91141)',
              'd^8 <= C_4 E holds at n=4, and d^(2n) <= C_n E fails for every n>=5 (PC-91141)')
open('out/verify.py', 'w').write(v)

````

### TOOL RESULT  2026-12-27T12:12:02

````
File created successfully at: /WORK/PC-9010113/work/reorg.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T12:12:04

````
command:
cd /WORK/PC-9010113
mkdir -p dl/gk
curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://raw.githubusercontent.com/gawakkyu0603-bit/physics/main/OpenRSI-Physics/physics-commons-pc91141/general/README.md > dl/gk/README.md
curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://raw.githubusercontent.com/gawakkyu0603-bit/physics/main/OpenRSI-Physics/physics-commons-pc91141/general/proof.md > dl/gk/proof.md
wc -c dl/gk/README.md dl/gk/proof.md
grep -n -i "n = 4\|n=4\|four" dl/gk/README.md dl/gk/proof.md | cut -c1-250 | head
````

### TOOL RESULT  2026-12-27T12:12:05

````
2150 dl/gk/README.md
  14 dl/gk/proof.md
2164 total
dl/gk/README.md:7:Read [the proof](solution.md). The scope relative to [the original proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/10113) is stated at the start. The original question requires only one fixed n. See [Qian, #10
````

### TOOL CALL Bash  2026-12-27T12:12:05

````
command:
cd /WORK/PC-9010113
cp out/proof.md work/proof_old.md
cp out/verify.py work/verify_old.py
python3 -I work/reorg.py
grep -n '^#\|tag{\|Lemma [0-9]\|Proposition [0-9]\| ([1-6])\|claim [0-9]\|Part [AB]\|Theorem [AB]\| [AB][1-6]' out/proof.md | cut -c1-200
````

### TOOL RESULT  2026-12-27T12:12:05

````
1:# The bound $d^8\le C_4E$ holds, so among $n\ge4$ the power $2n$ is right only for $n=4$
3:## 0. Statement, conventions, comparison
7:**Theorem A.** For $n=4$ there is a finite $C_4$ with $d^{8}\le C_4E$ whenever $P_\mu=P_\nu$. The power 8 cannot be lowered.
9:**Theorem B.** For every $n\ge5$ there are two centered probabilities on a segment, each with exactly $n$ atoms, with $P_\mu=P_\nu$ everywhere, such that their contractions by $h\in(0,1]$ satisfy $d
13:**What was known and what is new.** The proposers' note (Zhang and Cui, commit 8133885c) proves $d^{4n-4}\lesssim E$, proves $d^{2n}\lesssim E$ for $n=3$ and for products of factors with at most $n
18:$$(X-Y)(X-\overline Y)=X^2-2X\,\mathrm{Re}Y+|Y|^2=2X(\mathrm{Re}X-\mathrm{Re}Y). \tag{1}$$
20:# Part A. The bound holds for $n=4$
22:## A1. Reduction to a line
26:## A2. A lower bound for $E$ by cumulants
28:**Lemma 1.** Fix $N$, $W$ and $I=[-1/2,1/2]$. Let $F$ be the set of functions $f(t)=\sum_{j\le N}a_je^{i\omega_jt}$ with $a_j\in\mathbb C$ and $\omega_j\in[-W,W]$. There is $c>0$ with $\sup_I|fg|\g
32:**Lemma 2.** There is $c_0>0$ such that for centered probabilities $\mu,\nu$ on $[-1,1]$ with at most 4 atoms and $P_\mu=P_\nu$ on $[-1,1]$, and for $j,k\in\{3,5\}$,
35:*Proof.* Let $f(t)=V_\mu(t)^2V_\mu(-2t)$ and $g(t)=V_\nu(t)^2V_\nu(-2t)$ on $I$. Then $|f|=|g|$, $|f|\le1$, and $\mathrm{Re}f-\mathrm{Re}g$ is the difference of the data at $(t,t)$. Identity (1) gi
37:and the same holds for $g$ and $\nu$, and for $\bar g$ and $\nu^-$. The $j$-th Taylor coefficient of the logarithm is a polynomial in the derivatives of the function at 0 through order $j$, because
39:## A3. All homometric pairs with at most 4 atoms
43:**Lemma 3 (factors).** Let $U,V$ be real polynomials of degree $N$ with nonzero constant terms, $U(1)=V(1)\neq0$ and $UU^*=VV^*$, where $F^*(z)=z^{\deg F}F(1/z)$. Then $U=CB$, $V=CB^*$ with real po
49:**Proposition 4.** If $d>0$, then up to reflections of $U$ and $V$, their exchange, and a common positive factor, $(U,V)$ is one of the following. In all cases $U=C*B$ and $V$ is a translate of $C*
73:**Weights, case (i), three atoms.** If the inner point is not $1/2$, the three differences are distinct, all three products $u_iu_j$ agree, and so $U=V$. If it is $1/2$, Lemma 3 applies with $N=2$ 
97:## A4. Transport and asymmetry
104:**Lemma 5.** Let $B,S$ have mass 1 and live on an interval of length $\ell$, and let $S$ be symmetric about some point. Then $a(B)\le2\ell(1+\|S\|)\|B-S\|$.
108:**Lemma 6 (two sites).** Let $B$ have weights $1-p,p$ at $0,\ell$ with $0<p<1$. Then $a(B)=4\ell\min(p,1-p)|1-2p|$, $|\kappa_3(B)|=\ell^3p(1-p)|1-2p|\ge\ell^2a(B)/8$ and $a(B)\le\ell/2$.
112:**Lemma 7 (three sites).** For each $T$ there is $c_T>0$ such that every $w=(w_0,w_1,w_2)$ on the sites $0,1,2$ with mass 1 and $\|w\|\le T$ satisfies $\max(|\kappa_3|,|\kappa_5|)\ge c_Ta(w)$.
114:*Proof.* Put $\delta=w_2-w_0$ and $\sigma=w_0+w_2$. About the site 1 the odd moments are $\delta$ and the even ones $\sigma$, so (check, claim 2)
116:If $g_3=0$, then $\delta^2=(3\sigma-1)/2$ and $g_5=-3(2\sigma-1)(\sigma-1)$. So the common zeros are $Z=\{(\tfrac12,\pm\tfrac12),(1,\pm1)\}$ in the coordinates $(\sigma,\delta)$. The Jacobian of $
118:## A5. The estimate in each family
121:$$\Phi=4\max_{(j,k)}|\kappa_j(B)\kappa_k(C)|,\qquad\hat d\le\min\{\|C\|a(B),\|B\|a(C)\}, \tag{2}$$
124:**Proposition 8.** There is $c>0$ with $\Phi\ge c\,\hat d^{\,8}$ for all pairs of Proposition 4.
128:**2x2.** By Lemma 6, $\Phi\ge4\cdot\frac{y^2a(C)}8\cdot\frac{(1-y)^2a(B)}8\ge\frac{y^2}{64}a(C)a(B)$, and $y\ge2a(C)$. So $\Phi\ge a(C)^3a(B)/16\ge\hat d^4/16\ge c\hat d^8$.
130:**Grid.** $C$ is a positive two-site measure, so $|\kappa_3(C)|\ge a(C)/8$. If $b_1<0$, then $|b_1|\le\sqrt{b_2}\le(1+b_2)/2$ and $\|B\|\le3$. If $b_1\ge0$, then $\|B\|=1$. Lemma 7 gives $\max(|\k
132:**F1.** Again $|\kappa_3(C)|\ge a(C)/8$. Put $q=2-t\in(1,2)$. $B$ has weights $(1,-t,1,\beta)/(q+\beta)$ and $\|B\|\le3$. Put $S=(1,-t,1)/q$ a
[... 5101 more characters cut ...]
````

## ASSISTANT  2026-12-27T12:12:10

The renumbering is consistent. Now I'll check `#10666`'s actual proof file and rewrite the summary files to match the new framing.

### TOOL CALL Bash  2026-12-27T12:12:12

````
command:
cd /WORK/PC-9010113
curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://raw.githubusercontent.com/gawakkyu0603-bit/physics/main/OpenRSI-Physics/physics-commons-pc91141/general/solution.md > dl/gk/solution.md
wc -c dl/gk/solution.md
sed -n 1,30p dl/gk/solution.md | cut -c1-600
grep -n -i "n = 4\|n=4\|open\|classif\|cumulant" dl/gk/solution.md | cut -c1-250 | head
sed -n 158p out/proof.md
sed -n 238p out/proof.md
````

### TOOL RESULT  2026-12-27T12:12:28

````
10857 dl/gk/solution.md
# Counterexamples for every number of stellar points from five onwards

[PC-91141, issue 10113](https://github.com/OpenRSI-Foundation/physics-commons/issues/10113)

**The proposed bound is false.** For every integer $n\ge5$ there are two centered images with exactly $n$ positive sites each, on one line. After common scaling by $h\downarrow0$ they satisfy
$$
 P_\mu=P_\nu\quad\text{on all baselines},\qquad d\asymp_n h,\qquad
 E\asymp_n h^{2n+2}.
$$
In particular $n=5$ alone disproves the assertion. We do not determine the answer for $n=4$ or the best replacement power.

Zhang and Cui's [proposal, §§9–13](https://github.com/DelicateNorman/stellar-triples/blob/8133885c2d6afa6d1bca75c1ee9d5db45bd7fda9/proof.md) uses convolution with a reflected factor and produces positive lists with delayed odd moments by interpolation. For their sharp positive examples the two moment orders add to twice the number of sites. Our construction makes one factor signed. It cancels **different coefficients** in the two orientations so both products lose a site while retaining both moment orders.

**Scope and priority.** [Qingyun Qian, #10640](https://github.com/OpenRSI-Foundation/physics-commons/issues/10640) already disproved the original universal bound for n = 5 and 6 by signed convolution with different cancellations in the two orientations. The [proof, Sections 3–5](https://github.com/QingyunQian/OpenProblemHunter/blob/66267454e81cfe153f32b7a8f299cca3f6cec2ae/problems/PC-91141-stellar-three-photon-resolution/proof.md) also reports numerical examples for n = 7 through 10 in Section 5.2. The contribution here is a uniform analytic construction and positivity proof covering every i

## 1. Interpolating weights

For an integer $m\ge2$ and nonintegral real $t$ take the sites $x_j=j-(m+t)/2$ for $0\le j\le m$, with weights
$$
 b_0=1,\qquad \frac{b_{j+1}}{b_j}
 =\frac{(m-j)(m+t-j)}{(j+1)(j+1-t)}.                               \tag{1}
$$
These are proportional to $1/(x_j\prod_{\ell\ne j}(x_j^2-x_\ell^2))$, since the denominator equals
$\tfrac12(-1)^{m-j}j!(m-j)!\prod_{\ell=0}^m(j+\ell-m-t)$.
The squares are distinct and nonzero. Interpolate $X^k$ on the nodes $x_j^2$ and compare the coefficients of degree $m$ to get
$$
 \sum_j b_j x_j^{2k+1}=0\quad(0\le k<m),\qquad
 \sum_j b_j x_j^{2m+1}\ne0 .                                        \tag{2}
$$
For the lists below the total mass is positive. Write $F_{m,t}$ for the real measure with these weights normalized to mass one. It is centered. When $0<|t|<1$ the list is strictly positive and reflection sends $F_{m,t}$ to $F_{m,-t}$, by reversal of the interpolation weights.
3:[PC-91141, issue 10113](https://github.com/OpenRSI-Foundation/physics-commons/issues/10113)
10:In particular $n=5$ alone disproves the assertion. We do not determine the answer for $n=4$ or the best replacement power.
14:**Scope and priority.** [Qingyun Qian, #10640](https://github.com/OpenRSI-Foundation/physics-commons/issues/10640) already disproved the original universal bound for n = 5 and 6 by signed convolution with different cancellations in the two orienta
116:The following self-contained calculation specializes the proof above to the first admissible pair of degrees. The independent review in audit.md also shows uniqueness of the general parameter. For a different cancellation at seven sites, see [the
119:The answer to [issue 10113](https://github.com/OpenRSI-Foundation/physics-commons/issues/10113) is **no**, already for $n=5$. We obtain $P_\mu=P_\nu$ everywhere, $d\asymp h$ and $E\asymp h^{12}$ as $h\downarrow0$. This contradicts the proposed po
**The power 8 is best.** Take $m=1$, $M=2$ and $a=b=1/3$ in Part B, with no cancelled site. All weights are positive, both images have 4 atoms, and the orders are $5$ and $3$. For example $U=(5,45,84,28)/162$ and $V=(14,63,75,10)/162$ (check, claim 3). By B5, $E(h)\le Kh^8$ and $d(h)=hd(1)$. So $d^\gamma\le CE$ fails for $\gamma<8$. This was known from section 11 of t
[... 201 more characters cut ...]
````

### TOOL CALL Write  2026-12-27T12:12:34

````
file_path:
/WORK/PC-9010113/work/mk2.py

content:
import json, platform
open('out/README.md', 'w').write("""# PC-91141: the bound d^8 <= C E holds at n=4, so among n>=4 the power 2n is right only for n=4

For images with identical two-photon signals the question asks, for each integer n>=4, whether d^(2n) <= C_n E with a finite constant.

- n=4: **yes** (new here). The power 8 is best possible.
- every n>=5: no. This is known from issue #10640 (n=5 and n=6) and issue #10666 (all n>=5).

Together this answers the question for every n. The text here contains a complete proof for every n.

## Claims

1. All pairs of images on a line with at most 4 sources and equal pair signals are classified: identical or mirror images, 2x2 products, four-site grids, and three explicit families F1, F2, F3. (New.)
2. For n=4 there is a finite C_4 with d^8 <= C_4 E for all images in the disk with identical pair signals. The constant comes from compactness and is not computed. (New.)
3. The power 8 at n=4 cannot be lowered. (Known from the proposers' note, checked here on a rational pair.)
4. For every n>=5 there are two centered line images with exactly n sources, equal pair signals, and first moment discrepancy orders p, q in the two orientations with p+q=2n+2. So E(h) <= K h^(2n+2) and d(h) = h d(1) under contraction by h, and no finite C_n exists. (Same result and same factor degrees as #10666, found independently. The sign certificates hold for all m>=2, where n=2m+1 or n=2m+2.)
5. Explicit pairs for n=5 to 24 confirm claim 4 without the certificates. For n=5 to 8 a direct evaluation of the signals shows that d^(2n)/E grows by a factor close to 4 at each halving of the size.

## Comparison with earlier work

- The proposers' note (Zhang and Cui) gives the reduction to a line, the lemma on exponential sums, the tuned factors, the test p+q>2n, the case n=3, the case of factors with at most n+1 sites in total, and the general bound with the power 4n-4.
- Issue #10640 (Qian) refuted the bound at n=5 and n=6 by cancelling one site in each image of a product with a signed tuned factor. It leaves n=4 open, with the remark that n=5 appears to be the threshold.
- Issue #10666 (Soga) was posted while this work was being written up. It proves the failure for every n>=5 and says that n=4 remains open.
- New beyond all of these: the bound is true at n=4. This needs the full classification of four-source pairs and an estimate that is uniform when sources collide or fluxes vanish.

## Reproduce

`python3 -I verify.py` (standard library only, about 20 seconds, exit code 0 if all claims pass). `python3 -I verify.py 1` runs claim 1 alone.
The output is in `check_output.txt`. The proofs are in `proof.md`. Claims 1 and 2 are proved there. The program checks their algebra exactly and runs independent finite tests.
`src/stress4.py` is an adversarial search for small E/d^8 at n=4, with its result in `runs/stress4.txt`. The smallest value found in that search is 3.7668e-04. This is a test, not a bound.

## Open

The best power for n>=5. It lies between 2n+2 and 4n-4. An explicit C_4 is not given.
""")
s = open('out/sources.md').read()
new = ("- Issue #10666 by Yohtaro Soga, https://github.com/OpenRSI-Foundation/physics-commons/issues/10666 , with its proof at "
       "https://github.com/gawakkyu0603-bit/physics/tree/main/OpenRSI-Physics/physics-commons-pc91141/general . Read the issue and the first part of solution.md. "
       "Counterexamples for every n>=5, posted 2026-12-27 12:06 UTC. It says that n=4 remains open. Nothing was taken from it.\n")
if '#10666' not in s:
    s = s.replace("- arXiv:2512.13485", new + "- arXiv:2512.13485", 1)
open('out/sources.md', 'w').write(s)
l = open('out/log.md').read()
if '#10666' not in l:
    l += """- 2026-12-27 12:10. The repeated public issue search showed issue #10666, posted at 12:06 UTC. It proves the failure for every n>=5 with the same factor degrees and cancelled sites, and says that n=4 remains open. The proof here for n>=5 was already written at that time and used nothing from it. The deliverables were rearranged: the theorem for n=4 is now the main result, and the part on n>=5 is kept as an independent proof with credit to #10666.
"""
open('out/log.md', 'w').write(l)
r = dict(
    [setup field], claim="full solution",
    title="The bound d^8 <= C E holds at n=4, so the power 2n is right only for n=4 among all n>=4",
    open_part="The case n=4, which issues #10640 and #10666 leave open. With their counterexamples for n>=5 it completes the answer to the question for each integer n>=4.",
    builds_on="#10640, #10666",
    result="For n=4 there is a finite C_4 with $d^8\\le C_4E$ for all images with identical pair signals, and the power 8 cannot be lowered. This is new. The proof classifies all pairs with at most four sources and equal pair signals. Up to mirror images they are 2x2 products, four-site grids and three explicit families on grids of span 4 and 5. In each family E is bounded below by products of third and fifth cumulants of the two convolution factors, uniformly when sources collide or fluxes vanish. For every n>=5 the bound fails, as shown for n=5 and n=6 in #10640 and for all n>=5 in #10666. An independent proof of this part is included, with pairs that satisfy $E\\le K h^{2n+2}$ and $d=h d(1)$ under contraction by h. So the question is answered for every n>=4: yes for n=4 and no for all larger n.",
    checker_note="verify.py compares the n=4 classification with exhaustive lattice enumerations, checks the algebra of the n=4 proof exactly, and samples E/d^8 in all families. For n>=5 it checks sign certificates for all n in exact rational arithmetic and explicit pairs for n=5 to 24. The compactness steps for n=4 are proved in proof.md and not by the program.",
    sources=[
        "Proposal #10113 (PC-91141), https://github.com/OpenRSI-Foundation/physics-commons/issues/10113, statement",
        "X. Zhang and Z. Cui, Resolving stellar images with identical two-photon data, https://github.com/DelicateNorman/stellar-triples/tree/8133885c2d6afa6d1bca75c1ee9d5db45bd7fda9, reduction to a line, exponential sums, tuned factors, bound 4n-4, test p+q>2n",
        "Q. Qian, issue #10640, https://github.com/OpenRSI-Foundation/physics-commons/issues/10640, counterexamples at n=5 and n=6 and remarks on other n",
        "Y. Soga, issue #10666, https://github.com/OpenRSI-Foundation/physics-commons/issues/10666, counterexamples for every n>=5",
        "arXiv:2512.13485, https://arxiv.org/abs/2512.13485, abstract, signal model",
        "arXiv:1701.08947, https://arxiv.org/abs/1701.08947, abstract, generic uniqueness for sparse signals",
        "arXiv:1807.07237, https://arxiv.org/abs/1807.07237, Propositions 1 and 2, moment comparison",
        "arXiv:1304.6608, https://arxiv.org/abs/1304.6608, section 2, classification of unweighted four-element sets in cyclic groups",
        "cedrati/Homometry, main note on triples, https://github.com/cedrati/Homometry/blob/HEAD/triples/notes/01_main_note.md, product formula for triple counts",
        "arXiv:2611.40405, https://arxiv.org/abs/2611.40405, abstract, a different stability question"],
    software="Python %s, standard library only" % platform.python_version(),
    notes=[
        "Method for n=4: complete classification of pairs with equal weighted differences, then a lower bound for E by cumulants of the two convolution factors.",
        "Method for n>=5: product of two tuned factors, one with a negative weight, and one cancelled site in each image. Root by the intermediate value theorem, signs by polynomials with nonnegative coefficients.",
        "Hypotheses: exactly those of the problem. Pair signals are identical on the whole disk.",
        "Open: the best power for n>=5, which lies between 2n+2 and 4n-4. C_4 is finite but not computed.",
        "Closest earlier results: #10640 (n=5 and n=6, with an unproved remark that n=5 appears to be the threshold) and #10666 (all n>=5, n=4 left open). New here is only the case n=4, with its classification.",
        "The sharpness of the power 8 at n=4 and the general power 4n-4 are from the proposers' note."],
    [setup field])
json.dump(r, open('out/summary.json', 'w'), indent=1, ensure_ascii=False)
print(len(r['title']))

````

### TOOL RESULT  2026-12-27T12:12:34

````
File created successfully at: /WORK/PC-9010113/work/mk2.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Write  2026-12-27T12:12:56

````
file_path:
/WORK/PC-9010113/out/src/families4.py

content:
"""Numerical test of the estimate in section A5 of proof.md, including extreme parameters.
For each family: smallest value of max|k_j(B) k_k(C)| / (a(B) a(C)) over (j,k) in {(3,3),(3,5),(5,3)},
for 2x2 the denominator is a(C)^3 a(B), and the largest ||B||, ||C||. Written without the formulas of the proof:
cumulants come from moments, a(.) from the cumulative function. This is a test and not part of the proof.
usage: python3 -I families4.py OUT_FILE SAMPLES"""
import sys, random
from decimal import Decimal as De, getcontext
from multiprocessing import Pool


def norm(w):
    s = sum(w)
    return [x / s for x in w]


def cum(w, xs):
    m1 = sum(a * x for a, x in zip(w, xs))
    c = [sum(a * (x - m1) ** j for a, x in zip(w, xs)) for j in range(6)]
    return c[3], c[5] - 10 * c[3] * c[2]


def asym(w, xs):
    m1 = sum(a * x for a, x in zip(w, xs))
    ev = sorted([(x - m1, a) for a, x in zip(w, xs)] + [(m1 - x, -a) for a, x in zip(w, xs)])
    t = c = De(0)
    for (x, a), (y, _) in zip(ev, ev[1:]):
        c += a
        t += abs(c) * (y - x)
    return t


def draw(ty, rng):
    e = lambda r=8: De(10) ** De(rng.uniform(-r, r))
    near = lambda x: x * (1 + rng.choice((-1, 1)) * De(10) ** De(rng.uniform(-9, -1)))
    I = [De(i) for i in range(4)]
    if ty == 0:
        y = De(1) / (2 + e())
        return [De(1), e()], [De(0), y], [De(1), e()], [De(0), 1 - y]
    if ty == 1:
        b2 = e()
        u = De(rng.uniform(-1, 1)) if rng.random() < .5 else e()
        if rng.random() < .3:
            u = near(De(-1)) if rng.random() < .5 else u
            u = max(u, De(-1))
        return [De(1), e()], I[:2], [De(1), u * b2.sqrt(), b2], I[:3]
    if ty == 2:
        t = 1 / (1 + e())
        q = 2 - t
        be = e()
        if q > De('1.5') and rng.random() < .5:
            be = near(q * (2 * q - 3) / (2 * q + 3))
        return [De(1), t], I[:2], [De(1), -t, De(1), be], I
    if ty == 3:
        b, c = 1 + e(), 1 / (1 + e())
        r = rng.random()
        if r < .3:                      # near kappa_3(C)=0
            k = 1 + 3 * De(rng.random()) ** 4 + De(10) ** -9
            c = near(k * (k - 1) / (k + 8))
            b = (k * k - 1) / c
        elif r < .6:                    # near kappa_3(B)=0
            k = De(rng.uniform(6.8285, 7.99999999))
            b = near(k * (k + 1) / (8 - k))
            c = (k * k - 1) / b
        if not (b > 1 > c > 0):
            return None
        k = (1 + b * c).sqrt()
        return [De(1), k, c], I[:3], [De(1), -k, b], I[:3]
    s = De(2).sqrt() + e()
    if rng.random() < .3:
        s = near(4 + 2 * De(2).sqrt())
    return [De(1), -s, s * s - 1], I[:3], [De(1), s, De(1), 1 / s], I


def run(a):
    ty, seed, n = a
    getcontext().prec = 80
    rng = random.Random(100 * ty + seed)
    lo, tv = None, De(0)
    for _ in range(n):
        z = draw(ty, rng)
        if z is None:
            continue
        C, xc, B, xb = z
        C, B = norm(C), norm(B)
        aC, aB = asym(C, xc), asym(B, xb)
        if min(aC, aB) < De(10) ** -40:
            continue
        c3, c5 = map(abs, cum(C, xc))
        b3, b5 = map(abs, cum(B, xb))
        v = max(b3 * c3, b3 * c5, b5 * c3) / (aC ** (3 if ty == 0 else 1) * aB)
        lo = v if lo is None else min(lo, v)
        tv = max(tv, sum(map(abs, B)), sum(map(abs, C)))
    return ty, lo, tv


if __name__ == '__main__':
    n = int(sys.argv[2])
    with Pool(25) as p:
        r = p.map(run, [(ty, s, n) for ty in range(5) for s in range(5)], chunksize=1)
    with open(sys.argv[1], 'w') as f:
        for ty, nm in enumerate(('2x2', 'grid', 'F1', 'F2', 'F3')):
            q = [x for x in r if x[0] == ty]
            f.write('%-5s smallest ratio %.4e  (per seed: %s)  largest norm %.3f\n' % (
                nm, min(x[1] for x in q), ' '.join('%.2e' % x[1] for x in q), max(x[2] for x in q)))

````

### TOOL RESULT  2026-12-27T12:12:56

````
File created successfully at: /WORK/PC-9010113/out/src/families4.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T12:12:59

````
command:
cd /WORK/PC-9010113
sed -i 's/getcontext().prec = 110/getcontext().prec = 75/' out/verify.py
python3 -I work/mk2.py
export OMP_NUM_THREADS=1
cd out
timeout 100 python3 -I src/families4.py runs/families4.txt 20000 &
python3 -I verify.py 1 > ../work/v1.txt &
python3 -I verify.py 2 > ../work/v2.txt &
python3 -I verify.py 3 > ../work/v3.txt &
python3 -I verify.py 4 > ../work/v4.txt &
python3 -I verify.py 5 > ../work/v5.txt &
python3 -I verify.py > check_output.txt &
wait
cd ..
cat out/runs/families4.txt
grep -h "CLAIM\|FAILED\|smallest" work/v1.txt work/v2.txt work/v3.txt work/v4.txt work/v5.txt | cut -c1-170
tail -1 out/check_output.txt
grep -c "^CLAIM . PASS\|^CLAIM .: PASS" out/check_output.txt
````

### TOOL RESULT  2026-12-27T12:13:20

````
87
[1]   Done                    timeout 100 python3 -I src/families4.py runs/families4.txt 20000
[2]   Done                    python3 -I verify.py 1 > ../work/v1.txt
[4]   Done                    python3 -I verify.py 3 > ../work/v3.txt
[5]   Done                    python3 -I verify.py 4 > ../work/v4.txt
[3]   Done                    python3 -I verify.py 2 > ../work/v2.txt
[6]-  Done                    python3 -I verify.py 5 > ../work/v5.txt
[7]+  Done                    python3 -I verify.py > check_output.txt
2x2   smallest ratio 2.3303e-02  (per seed: 2.46e-02 2.33e-02 2.37e-02 2.35e-02 2.57e-02)  largest norm 1.000
grid  smallest ratio 1.4380e-02  (per seed: 1.84e-02 1.50e-02 1.44e-02 1.77e-02 1.45e-02)  largest norm 3.000
F1    smallest ratio 5.5437e-02  (per seed: 5.54e-02 5.54e-02 5.54e-02 5.54e-02 5.54e-02)  largest norm 3.000
F2    smallest ratio 2.8455e-02  (per seed: 2.85e-02 2.85e-02 2.85e-02 2.85e-02 2.85e-02)  largest norm 5.828
F3    smallest ratio 3.2810e-01  (per seed: 3.28e-01 3.30e-01 3.29e-01 3.29e-01 3.29e-01)  largest norm 5.828
CLAIM 1: PASS  homometric pairs with at most 4 atoms: 2x2 products, four-site grids, F1, F2, F3 (proof in proof.md, exhaustive finite tests here)
ALL 1 CLAIMS PASS
      test: smallest E/d^8 in 1886 members (2x2, grid, F1, F2, F3): 1.15e+00 5.69e-03 4.62e-02 1.40e-01 3.39e+00
CLAIM 2: PASS  at n=4 the bound d^8 <= C_4 E holds (proof in proof.md, its algebra checked exactly here)
ALL 1 CLAIMS PASS
CLAIM 3: PASS  a 4-atom pair with p+q=8, so d^8 is the best power at n=4
ALL 1 CLAIMS PASS
CLAIM 4: PASS  for every n>=5 two homometric n-atom probabilities with orders p+q=2n+2 (sign certificates, all m>=2)
ALL 1 CLAIMS PASS
CLAIM 5: PASS  explicit pairs for n=5..24 and direct growth of d^(2n)/E for n=5..8
ALL 1 CLAIMS PASS
ALL 5 CLAIMS PASS
5
````

### TOOL CALL Bash  2026-12-27T12:13:30

````
command:
cd /WORK/PC-9010113
cat >> out/log.md <<'E'
- 2026-12-27, between 12:11 and 12:20. Second independent test for n=4 (src/families4.py, 25 seeds with 20000 samples each, with extreme and nearly tuned parameters). The ratio of the cumulant products to the product of the two asymmetries stayed above 1.4e-2 in every family. The largest factor norm was 5.828, as in the proof. Final run of verify.py, all five claims pass, also under Python 3.10.
E
python3 -I - <<'E'
p='out/README.md'; s=open(p).read()
s=s.replace("This is a test, not a bound.\n","This is a test, not a bound.\n`src/families4.py` tests the main estimate of section A5 of the proof at extreme parameters, with its result in `runs/families4.txt`.\n",1)
open(p,'w').write(s)
import json
r=json.load(open('out/summary.json')); print(r['setup field'],'|',r['claim'],'|',r['title'],len(r['title'])); print(sorted(r))
E
/usr/bin/python3 -I out/verify.py 1 | tail -1
grep -n ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json | head
grep -n -i 'notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|user' -r out | head
python3 -I /TOOLS/list_issues.py PC-91141 | grep '^#\|PC-91141\]' | cut -c1-160
python3 -I /TOOLS/list_issues.py --comments 10666 PC-91141 | tail -2 | cut -c1-300
grep -n 'FAILED' out/check_output.txt | head -3
sed -n 3,12p out/proof.md | cut -c1-420
du -sh out
date -u
echo "- done 12:2x: deliverables final, headline n=4" >> notes.md
````

### TOOL RESULT  2026-12-27T12:13:34

````
[setup value] | full solution | The bound d^8 <= C E holds at n=4, so the power 2n is right only for n=4 among all n>=4 87
['builds_on', 'checker_note', 'claim', 'notes', 'open_part', 'result', 'software', 'sources', 'title', 'verdict']
ALL 1 CLAIMS PASS
#10666 by gawakkyu0603-bit, 2026-12-27T12:06:25Z, labels none
  [PC-91141] Solution: Counterexamples for every number of stellar points from five onwards
#10640 by QingyunQian, 2026-12-27T10:52:43Z, labels type:solution,needs-info
  [PC-91141] Solution: Disproof via signed convolution dual cancellation at n = 5 and n = 6

1 comment(s) on #10666
## 0. Statement, conventions, comparison

Notation of the problem: $V_\mu(t)=\int e^{it\cdot x}d\mu$, $P_\mu=|V_\mu|^2$ on $|t|\le1$, $T_\mu(s,t)=\mathrm{Re}[V_\mu(s)V_\mu(t)V_\mu(-s-t)]$ on $|s|,|t|,|s+t|\le1$, $E=\sup|T_\mu-T_\nu|$, $d=\min\{W_1(\mu,\nu),W_1(\mu,\nu^-)\}$. Images are probabilities on the closed unit disk with at most $n$ atoms and barycenter 0.

**Theorem A.** For $n=4$ there is a finite $C_4$ with $d^{8}\le C_4E$ whenever $P_\mu=P_\nu$. The power 8 cannot be lowered.

**Theorem B.** For every $n\ge5$ there are two centered probabilities on a segment, each with exactly $n$ atoms, with $P_\mu=P_\nu$ everywhere, such that their contractions by $h\in(0,1]$ satisfy $d(h)=h\,d(1)$ with $d(1)>0$ and $E(h)\le K h^{2n+2}$. So no finite $C_n$ exists for any $n\ge5$. More generally $d^{\gamma}\le CE$ fails for every $\gamma<2n+2$.

So among the integers $n\ge4$ the answer to the question is yes for $n=4$ and no for all others.

112K	out
Sun Dec 27 12:13:34 UTC 2026
````

## ASSISTANT  2026-12-27T12:13:38

One log entry gives a wrong time window, so I'm fixing that. I'm also re-running the reordered checker under Python 3.10 so that log line is accurate.

### TOOL CALL Bash  2026-12-27T12:13:39

````
command:
cd /WORK/PC-9010113
sed -i 's/between 12:11 and 12:20/between 12:11 and 12:14/' out/log.md
/usr/bin/python3 -I out/verify.py 2 > work/p2.txt &
/usr/bin/python3 -I out/verify.py 3 4 > work/p3.txt &
/usr/bin/python3 -I out/verify.py 5 > work/p5.txt &
wait
tail -q -n 1 work/p2.txt work/p3.txt work/p5.txt
tail -2 out/log.md | cut -c1-120
ls out out/src out/runs
````

### TOOL RESULT  2026-12-27T12:13:50

````
[1]   Done                    /usr/bin/python3 -I out/verify.py 2 > work/p2.txt
[2]-  Done                    /usr/bin/python3 -I out/verify.py 3 4 > work/p3.txt
[3]+  Done                    /usr/bin/python3 -I out/verify.py 5 > work/p5.txt
ALL 1 CLAIMS PASS
ALL 2 CLAIMS PASS
ALL 1 CLAIMS PASS
- 2026-12-27 12:10. The repeated public issue search showed issue #10666, posted at 12:06 UTC. It proves the failure for
- 2026-12-27, between 12:11 and 12:14. Second independent test for n=4 (src/families4.py, 25 seeds with 20000 samples ea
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
families4.txt
stress4.txt

out/src:
families4.py
stress4.py
````

## ASSISTANT  2026-12-27T12:13:52

Done.

## USER  2026-12-27T12:30:49

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T12:30:53

````
command:
cd /WORK/PC-9010113; date -u; wc notes_review.md; head -c 14000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-91141 | cut -c1-600
````

### TOOL RESULT  2026-12-27T12:30:54

````
Sun Dec 27 12:30:53 UTC 2026
   83  1674 10770 notes_review.md
[setup line removed]
Closest earlier result: Issue #10666 (Soga, 2026-12-27), failure of the bound for every n>=5, with the sentence "The case n = 4 and the best replacement exponents remain open here." Next closest: #10640 (Qian), proof.md section 5.2, an unproved "exploratory classification" naming the two distinct-support four-point families, n=4 left open.
[setup line removed]

Review run 2026-12-27, 12:14 to 12:30 UTC. Own code and logs are in `ref/`. Downloads (data only) are in `dl/`.

## Does it settle the whole question?

The question, part by part.

1. "For each integer n>=4, is there a finite constant C_n such that for every such pair P_mu=P_nu implies d^{2n} <= C_n E?"
   - n=4: settled, yes. Theorem A (proof.md Part A). New.
   - n>=5: settled, no. Theorem B (proof.md Part B). Public before this text: n=5,6 in #10640, all n>=5 in #10666. The submission says so.
2. Model words. Closed unit disk in R^2: kept, A1 reduces the disk to a line with the factor sin(pi/66). At most n points: kept (2, 3 and 4 atoms, also unequal counts). Centered: kept. "No minimum separation or lower bound on individual flux": kept, the estimates of A5 are uniform through collisions and vanishing weights. Pair signal on |t|<=1 and triple term on |s|,|t|,|s+t|<=1: kept (Lemma 2 uses only the triples (t,t,-2t), |t|<=1/2, which is allowed for a lower bound on E). Euclidean norms, W_1, inversion nu^-: kept.
3. "A disproof must work at one fixed n. Identical pair data are required at every baseline in the disk." Part B has |V_mu|=|V_nu| on the whole line, one pair per n.

No word was narrowed. No added hypothesis. C_4 is not explicit (compactness), which the question does not ask for.

Note on the label. The yes/no question as the proposer framed it was already answered "no" by #10640. What is new here is the last open case n=4. The title and README say this. "Full solution" is acceptable because the text decides every n by itself.

## What I checked

### 1. Statement
Same model, same quantities, same conventions as input/problem.json. The thread now carries the number PC-91141 (issue #10113 has the label "accepted" and an acceptance comment, fetched 12:25 UTC). The README uses PC-91141.

### 2. Proof, line by line

Part A (new).
- A1: 4x4x2=32 vectors, 33 directions, each vector excludes at most one. Coupling lift and direction of the inequality are right. Same as section 4 of the proposers' note with K=2n^2+1=33 (opened, lines 76 to 80).
- Lemma 1: compact family of ODE solutions. Fine.
- Lemma 2: identity (1) checked by hand. 64+64=128 terms, frequencies in [-4,4]. Log-Taylor coefficient 2+(-2)^j is -6 and -30 for j=3,5. Fine.
- Proposition 4, supports: I redid every case by hand (2, 3 and 3, 4 and 3, 4 and 4 with A=A' and A!=A'). No gap. Own enumeration (`ref/enum.py`): all supports in {0..N}, N<=60, with at most 4 points, both ends occupied, equal difference sets, not mirror images. Result: exactly the reduced types {0,1,2,3}/{0,1,3} (step 1/3), {0,1,2,4}/{0,1,3,4}, {0,1,2,5}/{0,1,3,5}. Nothing else.
- Proposition 4, weights: redid the algebra of case (i) (the factor (Lambda-1)(Lambda u0(u2+u4)+u4^2) is right, the 2x2 case is right), Lemma 3, and all coefficient lists of (ii), (iii), (iv) by hand. Own enumeration of integer weights 1..7 on spans up to 10: 518 non-trivial pairs, all of them 2x2 (370), four-site grid (132) or support type (iii) (16). Every same-support four-atom pair satisfied u0 u3 = u1 u2.
- Lemmas 5, 6, 7: checked by hand. Own sympy run (`ref/sym.py`): kappa_3 = delta g3 and kappa_5 = delta g5 hold. The common zeros of g3, g5 are exactly the four points, with Jacobian determinants -6, 6, 12, -12.
- A5. F1: kappa_3 and kappa_5 of B confirmed by sympy (kappa_5 also by a log-series route). On the zero curve, (2q+3)^3 N5
[... 8368 more characters cut ...]
````

## ASSISTANT  2026-12-27T12:31:01

The reviewer found no mathematical error, only missing credit, wording and log issues. For the log I'll use real file timestamps instead of guessing times.

### TOOL CALL Bash  2026-12-27T12:31:04

````
command:
cd /WORK/PC-9010113; TZ=UTC stat -c '%y %n' scripts/*.py runs/* work/*.py work/*.txt work/*.pkl out/src/* out/runs/* dl/iss/* dl/qq/proof.md dl/gk/solution.md out/check_output.txt out/proof.md | cut -c1-16,36- | sort; cat out/log.md | cut -c1-230; grep -n "exactly n atoms\|CLAIM\|claim(2\|claim(5\|F1 at\|F3 at s=3\|proof in proof.md" out/verify.py; grep -n '"F1\|family F1\|\*\*F1' out/verify.py out/proof.md | cut -c1-160
````

### TOOL RESULT  2026-12-27T12:31:04

````
2026-12-27 09:32 runs/scan.log
2026-12-27 09:32 scripts/scan.py
2026-12-27 09:33 runs/verify.log
2026-12-27 09:33 scripts/alln.py
2026-12-27 09:33 scripts/verify.py
2026-12-27 09:34 runs/alln.log
2026-12-27 09:34 runs/exact5.log
2026-12-27 09:34 runs/p_1701.08947.log
2026-12-27 09:34 runs/p_2512.13485.log
2026-12-27 09:34 scripts/exact5.py
2026-12-27 09:34 scripts/n4.py
2026-12-27 09:35 runs/n4.log
2026-12-27 10:18 runs/prior
2026-12-27 11:54 dl/iss/10640.json
2026-12-27 11:54 dl/iss/c10640.txt
2026-12-27 11:54 work/enum4.py
2026-12-27 11:54 work/good.pkl
2026-12-27 11:57 work/fam.py
2026-12-27 11:57 work/sym.py
2026-12-27 12:00 work/chk4.py
2026-12-27 12:00 work/indep4.py
2026-12-27 12:00 work/wt4.py
2026-12-27 12:03 out/src/stress4.py
2026-12-27 12:03 work/t1.txt
2026-12-27 12:03 work/t2.txt
2026-12-27 12:03 work/t3.txt
2026-12-27 12:03 work/t4.txt
2026-12-27 12:03 work/t5.txt
2026-12-27 12:04 out/runs/stress4.txt
2026-12-27 12:05 dl/qq/proof.md
2026-12-27 12:05 work/citing.txt
2026-12-27 12:10 work/iss1.txt
2026-12-27 12:10 work/iss2.txt
2026-12-27 12:10 work/iss3.txt
2026-12-27 12:10 work/mk.py
2026-12-27 12:10 work/v310.txt
2026-12-27 12:11 dl/iss/10666.json
2026-12-27 12:12 dl/gk/solution.md
2026-12-27 12:12 out/proof.md
2026-12-27 12:12 out/src/families4.py
2026-12-27 12:12 work/mk2.py
2026-12-27 12:12 work/reorg.py
2026-12-27 12:12 work/v3.txt
2026-12-27 12:12 work/v4.txt
2026-12-27 12:12 work/verify_old.py
2026-12-27 12:13 out/check_output.txt
2026-12-27 12:13 out/runs/families4.txt
2026-12-27 12:13 work/p2.txt
2026-12-27 12:13 work/p3.txt
2026-12-27 12:13 work/p5.txt
2026-12-27 12:13 work/v1.txt
2026-12-27 12:13 work/v2.txt
2026-12-27 12:13 work/v5.txt
# Log (UTC)

- 2026-12-27 09:30. Read the problem and the thread. No earlier answers. Read the main sections of the proposers' note.
- 2026-12-27, between 09:30 and 09:33. Scanned pairs of tuned grid factors for one cancelled site in each image. Found a five-source pair with orders 7 and 5. A 60-digit check gave triple error of order h^12.
- 2026-12-27, between 09:33 and 09:35. Solutions found numerically for every n from 5 to 22, none for n=4. The n=5 pair was confirmed in exact arithmetic. A local search for n=4 on grids of span up to 9 found nothing (evidence onl
- 2026-12-27 10:22. Finished the prior-work search (papers, citing papers, public issues, theses, GitHub, Zenodo and personal pages). No earlier pair with p+q>2n was found. The product formula for triple data of a homometric pair 
- 2026-12-27 11:52. New session. The problem now has the number PC-91141. Issue #10640 (posted 10:52 UTC) already refutes the bound at n=5 and n=6 with the same mechanism as the n=5 pair found here at 09:33. The target was changed
- 2026-12-27, between 11:52 and 12:00. Found that the factor degrees (m,m+1) and (m,m+2) with cancelled sites U_2 and V_1 work for every n>=5. Derived the cubic equations symbolically and sign certificates for all m>=2.
- 2026-12-27, between 11:52 and 12:00. Classified all homometric pairs with at most 4 atoms by hand. A lattice enumeration up to span 120 and all integer weights up to 9 on spans up to 9 gave the same support types. All these inte
- 2026-12-27, between 12:00 and 12:03. Wrote verify.py. The first run had one failed line, a wrong constant (48 instead of 192) in the expected factorization for family F1. The formula was corrected and derived again. The sampling
- 2026-12-27, between 12:03 and 12:09. Adversarial search for small E/d^8 at n=4 (src/stress4.py, 25 runs). The smallest value found was 3.7668e-04 on the four-site grid, and the five runs per family agreed closely. This is a test
- 2026-12-27 12:10. The repeated public issue search showed issue #10666, posted at 12:06 UTC. It proves the failure for every n>=5 with the same factor degrees and cancelled sites, and says that n=4 remains open. The proof here f
- 2026-12-27, between 12:11 and 12:14. Second independent test for n=4 (src/families4.py, 25 seeds with 20000 samples each, with e
[... 2184 more characters cut ...]
````

### TOOL CALL Write  2026-12-27T12:31:29

````
file_path:
/WORK/PC-9010113/work/fix1.py

content:
import json, re


def edit(path, pairs):
    s = open(path).read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, s.count(a), a[:70])
        s = s.replace(a, b)
    open(path, 'w').write(s)


edit('out/verify.py', [
    ('"n=5..24: exactly n atoms, equal weighted differences, first orders p+q=2n+2, and for n=5..8 d^(2n)/E grows by about 4 per halving"',
     '"test, n=5..24, at a 330-bit rational approximation of the root b: U_2 vanishes to 85 digits, V_1=0 exactly, the other n weights of each image are positive, '
     'equal weighted differences, p+q=2n+2, and for n=5..8 d^(2n)/E grows by about 4 per halving (the exact statement is claim 4)"'),
    ('"explicit pairs for n=5..24 and direct growth of d^(2n)/E for n=5..8")',
     '"numerical confirmation of claim 4: approximate pairs for n=5..24 and direct growth of d^(2n)/E for n=5..8")'),
    ('"at n=4 the bound d^8 <= C_4 E holds (proof in proof.md, its algebra checked exactly here)"',
     '"algebra of the proof that d^8 <= C_4 E at n=4, checked exactly, and a sampling test (not a machine proof, the compactness steps are only in proof.md)"'),
    ('(proof in proof.md, exhaustive finite tests here)"', '(not a machine proof, the proof is in proof.md, exhaustive finite tests here)"'),
    ('    s = Q(3); U = [Q(1), Q(0), Q(0), 1 / s',
     '    U, W = [Q(z, 12) for z in (4, 0, 3, 4, 1)], [Q(z, 12) for z in (2, 5, 0, 3, 2)]\n'
     '    ok(autoc(U) == autoc(W) and match(U, W, 4) == "F1" and U[4] / U[0] == Q(1, 4) and W[4] / U[0] == Q(1, 2), '
     '"the example (1,4,3,0,4)/12, (2,5,0,3,2)/12 of the proposers\' note is F1 with t=beta=1/2, after a reflection of the first image")\n'
     '    s = Q(3); U = [Q(1), Q(0), Q(0), 1 / s'),
])

edit('out/proof.md', [
    ('It leaves $n=4$ open with the remark that $n=5$ appears to be the threshold.',
     'It leaves $n=4$ open. Section 5.2 of its proof mentions an "exploratory classification" of four-point supports. It names the two pairs of distinct supports $\\{0,1,2,4\\}$, $\\{0,1,3,4\\}$ and $\\{0,1,2,5\\}$, $\\{0,1,3,5\\}$, reports that neither gave $p+q>8$, and remarks that $n=5$ appears to be the threshold. No proof of completeness, no weights and no estimate are given there.'),
    ('with the classification it needs. It completes',
     'together with the proof that the list of pairs is complete (for arbitrary positions, equal supports and fewer atoms), the weights of all pairs, namely the families F1, F2, F3 of Proposition 4, and the uniform estimate. The two pairs of distinct supports were already named in #10640. Theorem A completes'),
    ('The checker compares this with all supports',
     'The example $(1,4,3,0,4)/12$, $(2,5,0,3,2)/12$ in section 13 of the proposers\' note is the member $t=\\beta=1/2$ of F1, after a reflection of the first image. Indeed $4U=(4,0,3,4,1)$ and $4V=(2,5,0,3,2)$ for these values.\n\nThe checker compares this with all supports'),
])

edit('out/README.md', [
    ('and three explicit families F1, F2, F3. (New.)',
     'and three explicit families F1, F2, F3. (New: the proof that the list is complete, also for arbitrary positions and equal supports, and the weights. The two pairs of distinct four-point supports {0,1,2,4}, {0,1,3,4} and {0,1,2,5}, {0,1,3,5} were already named in #10640, without proof.)'),
    ('5. Explicit pairs for n=5 to 24 confirm claim 4 without the certificates.',
     '5. Numerical confirmation of claim 4 without the certificates. For n=5 to 24 the root is approximated by a 330-bit rational number. There U_2 vanishes to 85 digits, V_1 is exactly 0, and the other n weights of each image are positive. That each image has exactly n sources is the exact statement of claim 4.'),
    ('It leaves n=4 open, with the remark that n=5 appears to be the threshold.',
     'It leaves n=4 open. Section 5.2 of its proof names the two pairs of distinct four-point supports from an "exploratory classification", reports that neither gave p+q>8, and remarks that n=5 appears to be the threshold. It gives no proof, weights or estimate for n=4.'),
    ('This needs the full classification of four-source pairs and an estimate that is uniform when sources collide or fluxes vanish.',
     'New parts are the proof that the classification of four-source pairs is complete, the weights F1, F2, F3, and an estimate that is uniform when sources collide or fluxes vanish.\n- The example (1,4,3,0,4)/12, (2,5,0,3,2)/12 in section 13 of the proposers\' note is the member t=beta=1/2 of F1, after a reflection.'),
    ('The program checks their algebra exactly and runs independent finite tests.',
     'The program checks their algebra exactly and runs independent finite tests. A PASS line for claims 1 and 2 is not a machine proof of these claims.'),
])

edit('out/sources.md', [
    ('Counterexamples at n=5 and n=6, numerical roots for n=7 to 10, a remark without proof on n=4.',
     'Counterexamples at n=5 and n=6, numerical roots for n=7 to 10. Section 5.2 names the two pairs of distinct four-point supports from an exploratory classification without proof, and leaves n=4 open.'),
])

r = json.load(open('out/summary.json'))
a = 'The proof classifies all pairs with at most four sources and equal pair signals. Up to mirror images they are 2x2 products, four-site grids and three explicit families on grids of span 4 and 5.'
assert a in r['result']
r['result'] = r['result'].replace(a, 'The proof classifies all pairs with at most four sources and equal pair signals. Up to mirror images they are 2x2 products, four-site grids and three explicit families on grids of span 4 and 5, whose two pairs of supports were already named without proof in #10640.')
n = [i for i, x in enumerate(r['notes']) if x.startswith('Closest earlier results')]
assert len(n) == 1
r['notes'][n[0]] = ('Closest earlier results: #10666 (all n>=5, n=4 left open) and #10640 (n=5 and n=6). Section 5.2 of the proof in #10640 names the two pairs of distinct four-point supports '
                    'from an exploratory classification, without proof, weights or estimate, and leaves n=4 open. New here is only the case n=4: the proof that the classification is complete, the weights of the families, and the bound.')
r['notes'].append("The example in section 13 of the proposers' note is the member t=beta=1/2 of family F1.")
c = 'For n>=5 it checks sign certificates for all n in exact rational arithmetic and explicit pairs for n=5 to 24.'
assert c in r['checker_note']
r['checker_note'] = ('For n>=5 it checks sign certificates for all n in exact rational arithmetic and tests approximate roots for n=5 to 24. '
                     'For n=4 it checks the algebra exactly, compares the classification with exhaustive lattice enumerations and samples E/d^8, but the compactness steps are proved only in proof.md.')
json.dump(r, open('out/summary.json', 'w'), indent=1, ensure_ascii=False)

# log: one time per entry, from the time stamps of the files written in that step
edit('out/log.md', [
    ('2026-12-27, between 09:30 and 09:33. Scanned', '2026-12-27 09:33. Scanned'),
    ('2026-12-27, between 09:33 and 09:35. Solutions', '2026-12-27 09:35. Solutions'),
    ('2026-12-27, between 11:52 and 12:00. Found', '2026-12-27 11:57. Found'),
    ('2026-12-27, between 11:52 and 12:00. Classified', '2026-12-27 12:00. Classified'),
    ('2026-12-27, between 12:00 and 12:03. Wrote', '2026-12-27 12:03. Wrote'),
    ('2026-12-27, between 12:03 and 12:09. Adversarial', '2026-12-27 12:05. Adversarial'),
    ('2026-12-27, between 12:11 and 12:14. Second', '2026-12-27 12:13. Second'),
])

````

### TOOL RESULT  2026-12-27T12:31:29

````
File created successfully at: /WORK/PC-9010113/work/fix1.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T12:31:32

````
command:
cd /WORK/PC-9010113
python3 -I work/fix1.py
cd out
for i in 1 2 3 4 5; do /usr/bin/python3 -I verify.py $i > ../work/r$i.txt 2>&1 & done
python3 -I verify.py > check_output.txt &
last=$!
wait $last; echo "exit $?"
wait
cd ..
tail -q -n 1 work/r1.txt work/r2.txt work/r3.txt work/r4.txt work/r5.txt
grep "CLAIM\|FAILED\|proposers" out/check_output.txt
python3 -I -c "
import json,re
r=json.load(open('out/summary.json')); print(len(r['title']), len(re.findall(r'[.] ',r['result']))+1,'sentences'); print(r['result']); print(r['checker_note'])"
sed -n 13p out/proof.md
grep -n 'between' out/log.md | head -3
grep -n ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json | head
grep -n -i -r 'notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|user' out | head
date -u
````

### TOOL RESULT  2026-12-27T12:31:54

````
[1]   Done                    /usr/bin/python3 -I verify.py $i > ../work/r$i.txt 2>&1
[2]   Done                    /usr/bin/python3 -I verify.py $i > ../work/r$i.txt 2>&1
[3]   Done                    /usr/bin/python3 -I verify.py $i > ../work/r$i.txt 2>&1
[4]   Done                    /usr/bin/python3 -I verify.py $i > ../work/r$i.txt 2>&1
[5]-  Done                    /usr/bin/python3 -I verify.py $i > ../work/r$i.txt 2>&1
[6]+  Done                    python3 -I verify.py > check_output.txt
exit 0
ALL 1 CLAIMS PASS
ALL 1 CLAIMS PASS
ALL 1 CLAIMS PASS
ALL 1 CLAIMS PASS
ALL 1 CLAIMS PASS
   [ok] the example (1,4,3,0,4)/12, (2,5,0,3,2)/12 of the proposers' note is F1 with t=beta=1/2, after a reflection of the first image
CLAIM 1: PASS  homometric pairs with at most 4 atoms: 2x2 products, four-site grids, F1, F2, F3 (not a machine proof, the proof is in proof.md, exhaustive finite tests here)
CLAIM 2: PASS  algebra of the proof that d^8 <= C_4 E at n=4, checked exactly, and a sampling test (not a machine proof, the compactness steps are only in proof.md)
CLAIM 3: PASS  a 4-atom pair with p+q=8, so d^8 is the best power at n=4
CLAIM 4: PASS  for every n>=5 two homometric n-atom probabilities with orders p+q=2n+2 (sign certificates, all m>=2)
CLAIM 5: PASS  numerical confirmation of claim 4: approximate pairs for n=5..24 and direct growth of d^(2n)/E for n=5..8
ALL 5 CLAIMS PASS
87 8 sentences
For n=4 there is a finite C_4 with $d^8\le C_4E$ for all images with identical pair signals, and the power 8 cannot be lowered. This is new. The proof classifies all pairs with at most four sources and equal pair signals. Up to mirror images they are 2x2 products, four-site grids and three explicit families on grids of span 4 and 5, whose two pairs of supports were already named without proof in #10640. In each family E is bounded below by products of third and fifth cumulants of the two convolution factors, uniformly when sources collide or fluxes vanish. For every n>=5 the bound fails, as shown for n=5 and n=6 in #10640 and for all n>=5 in #10666. An independent proof of this part is included, with pairs that satisfy $E\le K h^{2n+2}$ and $d=h d(1)$ under contraction by h. So the question is answered for every n>=4: yes for n=4 and no for all larger n.
For n>=5 it checks sign certificates for all n in exact rational arithmetic and tests approximate roots for n=5 to 24. For n=4 it checks the algebra exactly, compares the classification with exhaustive lattice enumerations and samples E/d^8, but the compactness steps are proved only in proof.md.
**What was known and what is new.** The proposers' note (Zhang and Cui, commit 8133885c) proves $d^{4n-4}\lesssim E$, proves $d^{2n}\lesssim E$ for $n=3$ and for products of factors with at most $n+1$ sites in total, gives the tuned factors of Lemma 9, and states the test $p+q>2n$. Issue #10640 (Qian) disproves the bound for $n=5$ and $n=6$ with $p+q=2n+2$, by cancelling one site in each image. It leaves $n=4$ open. Section 5.2 of its proof mentions an "exploratory classification" of four-point supports. It names the two pairs of distinct supports $\{0,1,2,4\}$, $\{0,1,3,4\}$ and $\{0,1,2,5\}$, $\{0,1,3,5\}$, reports that neither gave $p+q>8$, and remarks that $n=5$ appears to be the threshold. No proof of completeness, no weights and no estimate are given there. Issue #10666 (Soga) proves the counterexamples for every $n\ge5$ with factor degrees $(m,m+1)$ and $(m,m+2)$, and leaves $n=4$ open. **New here is Theorem A**, the proof that the bound is true at $n=4$, together with the proof that the list of pairs is complete (for arbitrary positions, equal supports and fewer atoms), the weights of all pairs, namely the families F1, F2, F3 of Proposition 4, and the uniform estimate. The two pairs of distinct supports were already named in #10640. Theorem A completes the answer for every $n\ge4$. Theorem B is the result of #10666. Part B gives a proof that was found independently, with the same factor deg
[... 101 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:32:02

````
command:
cd /WORK/PC-9010113
cat > work/fix2.py <<'E'
import json
r = json.load(open('out/summary.json'))
a = 'and the power 8 cannot be lowered. This is new.'
assert a in r['result']
r['result'] = r['result'].replace(a, "and the power 8 cannot be lowered. The bound is new, its sharpness was known from the proposers' note.")
json.dump(r, open('out/summary.json', 'w'), indent=1, ensure_ascii=False)
E
python3 -I work/fix2.py
cat >> out/log.md <<'E'
- 2026-12-27 12:32. Revision after a report on this folder. It found no error in the proofs. Added the credit to section 5.2 of the proof in #10640, which already names the two pairs of distinct four-point supports without proof. Added the remark that the example in section 13 of the proposers' note is the member t=beta=1/2 of F1, with an exact check. Reworded claim 5, which tests approximate roots, and the PASS lines of claims 1 and 2, which are not machine proofs. Replaced time ranges in this log by single times, taken from the time stamps of the files written in each step. The constant C_4 is still not explicit, and this is stated as open. Reran verify.py, all five claims pass.
E
python3 -I /TOOLS/list_issues.py PC-91141 | grep '^#\|issue(s)' | cut -c1-120 &
python3 -I /TOOLS/list_issues.py --comments 10113 PC-91141 | grep '^[A-Z].*Z$\|comment(s)' &
wait
python3 -I -c "import json; r=json.load(open('out/summary.json')); print(r['setup field'], r['claim'], r['builds_on'])"
grep -c ';' out/log.md out/summary.json
tail -1 out/check_output.txt
ls out out/src out/runs
date -u
````

### TOOL RESULT  2026-12-27T12:32:03

````
#10666 by gawakkyu0603-bit, 2026-12-27T12:06:25Z, labels type:solution,needs-review,no-checker
#10640 by QingyunQian, 2026-12-27T10:52:43Z, labels type:solution,needs-review,no-checker
2 issue(s) name PC-91141
[1]-  Done                    python3 -I /TOOLS/list_issues.py PC-91141 | grep '^#\|issue(s)' | cut -c1-120
Schuture, 2026-12-27T02:38:12Z
Schuture, 2026-12-27T10:21:36Z
2 comment(s) on #10113
[2]+  Done                    python3 -I /TOOLS/list_issues.py --comments 10113 PC-91141 | grep '^[A-Z].*Z$\|comment(s)'
[setup value] full solution #10640, #10666
out/log.md:0
out/summary.json:0
ALL 5 CLAIMS PASS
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
families4.txt
stress4.txt

out/src:
families4.py
stress4.py
Sun Dec 27 12:32:03 UTC 2026
````

## ASSISTANT  2026-12-27T12:32:05

Done.
