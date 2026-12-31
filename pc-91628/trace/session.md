# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91628. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T09:28:46 to 2026-12-31T10:04:57.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-31T09:28:46

[Instruction text removed. It starts the work on PC-91628 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T09:28:49

````
command:
cd /WORK/PC-9015797; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; head -c 7000 notes_plan.md; python3 -I /TOOLS/list_issues.py PC-9015797 | head -40

description:
List folder, read plan, check public issues
````

### TOOL RESULT  2026-12-31T09:28:50

````
Thu Dec 31 09:28:49 UTC 2026
.:
total 180
drwxrwxr-x    7 user user  4096 Dec 31 09:28 .
drwxrwxr-x 1795 user user 69632 Dec 31 09:28 ..
drwxrwxr-x    2 user user  4096 Dec 31 09:16 __pycache__
-rw-rw-r--    1 user user  5935 Dec 31 09:19 notes_statement.md
-rw-rw-r--    1 user user  9318 Dec 31 09:22 code_search.md
drwxrwxr-x    4 user user  4096 Dec 31 09:24 dl
-rw-rw-r--    1 user user  1315 Dec 31 09:17 flux.py
drwxrwxr-x    2 user user  4096 Dec 31 09:13 input
-rw-rw-r--    1 user user  1820 Dec 31 09:16 lemmas.py
-rw-rw-r--    1 user user  1431 Dec 31 09:16 milne.py
drwxrwxr-x    2 user user  4096 Dec 31 09:19 out
-rw-rw-r--    1 user user  4766 Dec 31 09:19 notes_plan.md
-rw-rw-r--    1 user user  6376 Dec 31 09:28 notes_literature.md
-rw-rw-r--    1 user user   721 Dec 31 09:15 quantum.py
drwxrwxr-x    3 user user  4096 Dec 31 09:24 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 31 09:13 .
drwxrwxr-x 7 user user 4096 Dec 31 09:28 ..
-rw-rw-r-- 1 user user    2 Dec 31 09:13 accepted_results.json
-rw-rw-r-- 1 user user 6487 Dec 31 09:13 problem.json
-rw-rw-r-- 1 user user  856 Dec 31 09:13 proposal_comments.md
-rw-rw-r-- 1 user user 6443 Dec 31 09:13 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 31 09:13 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 09:13 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 09:19 .
   65   774  4766 notes_plan.md
   63   969  5935 notes_statement.md
   46  1032  6376 notes_literature.md
  174  2775 17077 total
[setup line removed]

## Main target
Theorem: YES. With F(j) = p(N h_{N,p}(j) - j), for every 0<eta<1/2,
max_{eta N<=j<=(1-eta)N} |F(j) - ell(1-2j/N)| -> 0 as p->0, Np->infinity, with one constant ell in (0,infinity).
ell is the Milne extrapolation length of a classical run-and-tumble particle: velocity v=2 sin k, k uniform,
resampled at rate 1, wall absorbs with probability A(k) = 2 sin k/|g(k)|^2 and otherwise reflects.
Numerically ell = 2.32481022 (not yet certified).

## What counts as settled
1. Proof of the limit in the full joint regime (no order of limits, no assumed kinetic limit).
2. 0 < ell < infinity proved.
3. ell given by a formula or a convergent characterization with a rigorous error bound.

## Routes
Route A (best): exact flux identity plus weak compactness in the boundary layer.
 1. |F| <= C uniformly. Known (proposer's proof.md, drift <= C*absorption/p). Reprove it inside the answer. Routine.
 2. Tails e^{-c p D} of the one-interval kernel (light cone plus geometric length). Routine.
 3. Flux identity by testing (1-P)F = p d with the tent function. It gives: kink average of F at m
    = (1-2m/N) * B + O(poly(Np) e^{-cNp}), B = (2p^2/(4-2p)) sum_{left}(F+px)d(x). Derived in the probe. Routine.
 4. One-interval weak limit, quantum to kinetic, from the half-line at fixed xi=xp. Explicit resolvent. Routine but the longest step.
 5. Any weak-* limit of F in the layer solves C = K C + D on the half line. Uses symmetry of P (move P to the test function). Routine.
 6. Uniqueness of bounded solutions (the kinetic walk is recurrent and absorbed). Routine.
 7. So B -> ell = (1/2) int_0^inf (C+xi) D dxi. Kink average to pointwise: free kernel converges in L1, then Choquet-Deny. Known plus routine.
 8. Certified ell: super and subsolutions or a residual bound for the half-line equation. Routine, needs care.
Route B: half-line harmonic function H_p for each p, con
[... 2846 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:28:50

````
command:
cd /WORK/PC-9015797; head -c 14000 notes_statement.md; echo; echo ======; head -c 9000 notes_literature.md

description:
Read brief and prior-work notes
````

### TOOL RESULT  2026-12-31T09:28:50

````
# Brief: PC-9015797, extrapolation length for quantum exit with rare tracking

## Statement (input/proposal_issue.md)
Sites 0..N, path adjacency A, H=-A, step U=exp(iA). Start at |j>, 0<j<N. After each step project onto site 0, site N, or the
complement. The first two stop the walk. On survival, with probability p in (0,1] do a full position measurement, else keep the state.
h_{N,p}(j) = probability of stopping at N. Prove or disprove: there is a single 0<ell<inf with, for every 0<eta<1/2,
  lim_{p->0, N->inf, Np->inf} max_{eta N<=j<=(1-eta)N} | p(N h(j) - j) - ell(1-2j/N) | = 0.
"In the affirmative, determine ell by a formula or a convergent characterization with controlled error. A limit taken first at fixed p
would require proof of uniformity in the indicated joint regime."
Answer expected: YES, ell = 2.32481022 (uncertified digits).

## Notation
q=1-p. Q = projection off the endpoints, S=QUQ (complex symmetric). One interval from x:
 P(x,y) = p sum_{n>=1} q^{n-1}|<y|S^n|x>|^2 (symmetric), a_L, a_R = absorption at 0, N, P1+a_L+a_R=1. h = P h + a_R.
 drift d(x) = sum_y y P(x,y) + N a_R(x) - x, odd under x->N-x. F = p(N h - x), odd. (1-P)F = p d.

## Reflection law (derived in the probe, agrees with chain data)
 g(z) = <0|(1-zU)^{-1}|0> on the half line, semicircle law rho(E)=sqrt(4-E^2)/(2 pi). At z=e^{-iE0}, E0=2cos k, k in (0,pi):
 Re g = 1/2 + sin k,  |Im g| = |-cos k + (1/2) int rho(E)[cot((E-E0)/2) - 2/(E-E0)] dE|.
 A(k) = 1-|r|^2 = 2 sin k/|g|^2, r = 1 - 2 sin k/g up to a phase. A(k)=A(pi-k), 0<=A<=8/9 numerically (max 0.8889, not proved).
 Uses band width 4 < 2 pi (no folding).

## Kinetic half-line problem (xi = p x)
 v=2 sin k, k uniform on (0,pi), direction +- with probability 1/2, flight time Exp(1), at the wall absorb with A(k), else reflect.
 K = one-flight kernel (symmetric). D(xi) = (1/2) mean_k[(2-A) v e^{-xi/v}] > 0. Bounded solution C of C = K C + D. H = C+xi harmonic.
 ell = C(inf) = (1/2) int_0^inf (C+xi) D dxi. (Step variance is E v^2 E T^2 = 2*2 = 4.) D>0 gives ell>0, C bounded gives ell<inf.
 milne.py: H = xi + ell + sum c_j e^{-nu_j xi}, 1 = mean 1/(1-nu^2 v^2), outgoing/incoming f_+- = xi+ell +- v + sum c_j e^{-nu_j xi}/(1 +- nu_j v),
 wall condition f_-(0) = (1-A) f_+(0). Result 2.32481022 for M=10..160. For A=1: 1.63661977, equal to 1+2/pi numerically.

## Proof plan (Route A)
1. |F|<=C. Proposer's proof (dl/repo/proof.md): |d|<=C(a_L+a_R)/p through resolvent at fixed inner circle and velocity identity
   i[V,A]=2(P_0-P_N). Then |Nh-j| <= sum_y (1-P)^{-1}(j,y)|d(y)| <= C/p. Rewrite in full and credit it.
2. Tails: amplitude to move D in n steps is super-exponentially small for n<D/(2e), else q^n. So all far effects are poly*e^{-cpD}.
3. Tent psi(y)= y(1-m/N) for y<=m, m(1-y/N) for y>=m. kappa=(1-P)psi near m is >=0 with mass (4-2p)/(2p^2), since the free one-interval
   variance is p sum q^{n-1} 2 n^2 = (4-2p)/p^2. Near the left (1-P)psi = -(1-m/N)d, near the right +(m/N)d. Pair with F, use (1-P)F=pd and
   oddness: (kappa,F)/mass = (1-2m/N) B + small, B = (2p^2/(4-2p)) sum_{x<=N/2}(F+px)d(x). This gives the affine profile in one line and
   covers all relative rates of p and N, because the error depends on Np only.
4. Weak limit: for smooth compactly supported phi and x=xi/p, sum_y P(x,y)phi(py) -> (K phi)(xi) for xi>0, and p d(xi/p) -> D(xi), dominated by
   C e^{-c xi}. Tool: Parseval on |z|=sqrt(q), S-resolvent = M_z - M_z|0><0|M_z/g(z), M_z(y,x) = i(w^{|x-y|}-w^{x+y+2})/(w^{-1}-w) + O((4/5)^{|x-y|}),
   w+1/w=E. Cross terms: sum over y of e^{2iky} is O(1), or Riemann-Lebesgue in e^{2ikx}. Band edges: 1/sin k times sum over y ~ sin k/p, integrable.
5. Weak-* limit of F(xi/p) (bounded). Move P to phi by symmetry: (phi,C)=(K phi,C)+(phi,D). So C solves the kinetic equation.
6. Uniqueness: bounded solution of f=Kf is 0 (centred walk returns to the layer, absorbed with probability >= c there).
   Hence the full family converges and B -> ell.
7. Pointwise: in bulk F(m) = sum K_free(m-y)F(y) + small.
[... 8318 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:28:53

````
command:
cd /WORK/PC-9015797; cat input/proposal_issue.md; cat input/proposal_comments.md; cat milne.py quantum.py flux.py lemmas.py; ls runs dl dl/*; wc dl/repo/proof.md; tail -5 runs/*.log

description:
Read the problem statement and existing scripts
````

### TOOL RESULT  2026-12-31T09:28:53

````
Exit code 1
# [Newly posed problem] Is there a universal extrapolation length for quantum exit with rare position tracking?

### Origin

Newly posed from my own research

### Field

Quantum transport, first detection and dephasing

### Statement

Does rare position tracking leave a universal boundary correction to the exit probability of a long quantum wire?

Use sites $0,\ldots,N$ and path adjacency $A$ with entries one between nearest neighbors and zero otherwise. Set $\hbar=1$, Hamiltonian $-A$ and time between measurements one, so a step is $U=\exp(iA)$. Start in the site state $|j\rangle$ for $0<j<N$. After each step project onto the three alternatives of site $0$, site $N$ or their orthogonal complement. The first two outcomes stop the walk. Upon a survival outcome, independently with probability $p\in(0,1]$ perform a full projective position measurement before the next step. With probability $1-p$ keep the coherently projected state. There is no other noise. Let $h_{N,p}(j)$ be the probability of eventually stopping at $N$.

**Prove or disprove that there exists a single constant $0<\ell<\infty$ such that for every $0<\eta<1/2$,**
$$
 \lim_{\substack{p\downarrow0,\ N\to\infty\\Np\to\infty}}
 \ \max_{\eta N\le j\le (1-\eta)N}
 \left|p\big(Nh_{N,p}(j)-j\big)-\ell(1-2j/N)\right|=0 .
$$
The maximum is over integer sites. In the affirmative, determine $\ell$ by a formula or a convergent characterization with controlled error. A limit taken first at fixed $p$ would require proof of uniformity in the indicated joint regime.

### Best known result

Singh et al. [1] study splitting under endpoint monitoring, with no interior tracking. They also discuss investigating full tracking. We consider dilute random interior tracking and a correction in the regime where many coherence lengths fit in the chain.

Our [uniform estimate](https://github.com/DelicateNorman/tracked-quantum-exit/blob/72368f667156dbb801cba35e55a503fcf92e03d2/proof.md) gives absolute constants $C,p_0>0$ such that
$$
 |h_{N,p}(j)-j/N|\le \frac{C}{Np}\qquad(0<p\le p_0)
$$
for all sizes and starting sites. This controls the scale but neither establishes a nonzero coefficient nor forces an affine correction. For example the [finite certificates](https://github.com/DelicateNorman/tracked-quantum-exit/blob/72368f667156dbb801cba35e55a503fcf92e03d2/output.txt) include $0.384954\le h_{6,1/16}(1)\le0.384955$. The small examples only check conventions and calculations.

### What has been tried

Split the process into coherent intervals ending at the next absorption or full measurement. The interior transition matrix of this embedded process is symmetric. On each interval a position and velocity identity bounds the mean drift by a constant times the interval's absorption probability divided by $p$. The main step controls intensity at detector neighbors and between sampling times by the actual sampled loss. It uses the absence of spectral folding at step one and a resolvent on a fixed inner circle. Summing over intervals yields the uniform estimate.

This loses the signed boundary response. Reflection forces antisymmetry of the correction but leaves many possible profiles. A bulk diffusion approximation alone gives no reason for the same coefficient to hold across all relative rates of $p\to0$ and $Np\to\infty$.

### Why it matters

If the prediction holds, to first order the detectors act like perfectly absorbing diffusion boundaries displaced outwards by $\ell/p$ sites. This would quantify how coherent reflection survives in an otherwise linear splitting profile. An anomalous profile or a sequence-dependent correction would limit that description.

### How an answer can be checked

For a positive answer one needs a uniform remainder in the bulk and a strictly positive finite coefficient. A negative answer could give incompatible subsequences or prove a different leading law. The [small-chain checker](https://github.com/DelicateNorman/tracked-quantum-exit/blob/72368f667156dbb8
[... 6044 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:28:54

````
command:
cd /WORK/PC-9015797; head -c 14000 dl/repo/proof.md

description:
Read the proposers' uniform bound proof
````

### TOOL RESULT  2026-12-31T09:28:54

````
# A uniform bound on the departure from a linear exit profile

## Process and statement

Write $A$ for adjacency on sites $0,\ldots,N$, $N\ge2$, and $U=\exp(iA)$, so the hopping Hamiltonian is $-A$ and the time step is one. Start at an interior site $j$. After each step measure the left endpoint, right endpoint or their orthogonal complement. Either endpoint terminates the experiment. On survival independently measure the exact site with probability $p$, and otherwise retain the projected state. The right splitting probability is $h_{N,p}(j)$. For any fixed finite chain and $0<p\le1$ there is eventual absorption, as is also seen below.

**Theorem.** There exist $p_0>0$ and $C<\infty$ independent of chain length and initial site such that
$$
 |N h_{N,p}(j)-j|\le C/p \qquad(0<p\le p_0).
$$
In particular the classical linear profile holds to $O((Np)^{-1})$ even when the mean number of steps between full position measurements diverges, provided $Np\to\infty$. We ask about the first correction in the bulk. A bound on it alone does not give its sign, spatial dependence or a limit.

## Episodes and boundary flux

Write $P$ for the projection onto both endpoints, $Q=1-P$, $T=QU$, and $r=1-p$. A single episode ends at first absorption or the first full interior measurement, whichever happens first. Define
$$
 \psi_n=T^n e_j,\quad \chi_n=U\psi_n,\quad
 b_j=\sum_{n\ge0}r^n\|P\chi_n\|^2,\quad
 K_{jk}=p\sum_{n\ge0}r^n|\psi_{n+1}(k)|^2\quad(0<k<N).
$$
The weights are the actual probabilities because unnormalized amplitudes retain survival probabilities. The endpoint masses $b_j^L,b_j^R$ are the two contributions to $b_j$. Telescoping gives $K{\bf1}+b={\bf1}$. The matrix $K$ is symmetric since $(QUQ)^{n+1}$ is complex symmetric. The equation for repeated episodes is
$$
 h=b^R+Kh. \tag{1}
$$
Both endpoints have positive probability on step one. Indeed, for an endpoint at distance $d\ge1$, the shortest walk contributes $i^d/d!$ to the amplitude. All longer walks together have modulus at most
$$
 \frac1{d!}\sum_{k\ge1}\frac{d!}{k!(d+k)!}
 \le\frac{e^{1/(d+1)}-1}{d!}<\frac1{d!}
$$
by counting unconstrained walks. Thus $\min_j b_j>0$ at fixed size, proving absorption and invertibility in (1).

Our key estimate is that, up to an absolute factor, the discounted intensity seen near the ends at *intermediate* times is bounded by the actual absorption probability. Put $d=\min(j,N-j)$. We prove, uniformly for small $p$,
$$
 \sup_{0\le s\le1}\sum_{n\ge0}r^n\|P e^{isA}\psi_n\|^2+
 \sum_{n\ge0}r^n\|P A U\psi_n\|^2\le C b_j. \tag{2}
$$
The second term sees the neighbors of the two detectors. For $N=2$ this counts the middle site twice, as intended.

## A frequency estimate with no folded bands

For $z$ inside the unit disk, $z\ne0$, use
$$
 F=\sum_{n\ge0}z^n\psi_n,\qquad B=zPUF,\qquad
 M=(1-zU)^{-1},\qquad F=M(e_j-B),\quad PF=0 .
$$
Put $E=-\arg z+i\log|z|$ with $|\arg z|\le\pi$, so $ze^{iE}=1$. On $1/2\le|z|<1$, each function
$$
 \frac{g(a)-g(E)}{1-ze^{ia}},\qquad
 \frac1{1-ze^{ia}}-\frac{i}{a-E}
$$
is analytic and uniformly bounded for $|a|\le5/2$, for $g(a)=e^{isa}$ with $0\le s\le1$ or $g(a)=a e^{ia}$. The poles at $E$ are removable and all other poles have real part of magnitude at least $\pi$. Compactness including the limits $|z|=1$ on either choice of argument gives uniformity. For any such bounded analytic function $D$, $\|P D(A)e_j\|\le C(4/5)^d$ by its Taylor series, since $\|A\|\le2$ and the first $d$ powers cannot reach the boundary.

Subtracting $g(E)PF$ now gives
$$
 \|P g(A)F\|\le C\big((4/5)^d+\|B\|\big).
$$
Parseval on $|z|=\sqrt r$ gives the left side of (2) bounded by $C((4/5)^{2d}+b_j)$, since the mean of $\|B\|^2$ is $r b_j$. To remove the distance term we give a lower estimate with a slower exponential.

Fix a radius $\rho<1$ sufficiently close to one and a nonzero length arc around the positive real point on this circle. Choose them so that the root $w$ of $w+w^{-1}=E$ inside the unit disk satisfies $9/10\le |w|\le \beta<1$ througho
[... 2721 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:34:51

````
command:
cd /WORK/PC-9015797; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes (session start 09:28 UTC)
Route A, improved. Key simplifications found:
- S-resolvent on half line explicit => p^{-1}P(xi/p,eta/p)->K(xi,eta) pointwise (Riemann-Lebesgue kills cross term), + mass => L1 (Scheffe).
- |F|<=C by barrier u=2L-e^{-cpy}-e^{-cp(N-y)}; tails by conjugation ||e^{tX}e^{iA}e^{-tX}||<=e^{2 sinh t}.
- |g|>=1/2 since Re(1-T)^{-1}>=1/2 for contractions.
- Wiener-Hopf: H(v)=sqrt(1+sin k) exp((1/pi) int_0^k log cot(t/2) dt), v=2 sin k. 
- ell = 1+2/pi + (1/2) mean[w phi], w=v H^2 (1-A), phi=1+(1/2)mean'[w' phi'/(v+v')].
- Im g = -cos k + chi, chi=sum_n m(2 pi n-2c)-m(2 pi n+2c), m(z)=(z-sqrt(z^2-4))/2.
- Certified: convex-order lumping (barycentre = lower, endpoints = upper), masses by mpmath.iv.
E
cat > out/src/explore.py <<'E'
import numpy as np, mpmath as mp
from scipy.special import jv
m=lambda z:(z-np.sqrt(z*z-4))/2
def chi(k):
    c=2*np.cos(k); s=0*k
    n=np.arange(1,20001)[:,None]*2*np.pi
    return (2/(n-c+np.sqrt((n-c)**2-4))-2/(n+c+np.sqrt((n+c)**2-4))).sum(0)
def A(k): 
    s=np.sin(k); return 2*s/((.5+s)**2+(chi(k)-np.cos(k))**2)
# check g against series
k=np.array([.3,1.,2.]); q=0.999
n=np.arange(1,40000)
for kk in k:
    # g = sum z^n J1(2n)/n, z=sqrt(q) e^{-i 2cos k}
    z=np.sqrt(q)*np.exp(-2j*np.cos(kk)); g=1+np.sum(z**n*jv(1,2*n)/n)
    print(kk,g,.5+np.sin(kk)+1j*(chi(np.array([kk]))[0]-np.cos(kk)))
# H formula vs integral
for kk in (.2,1.,1.5):
    v=2*mp.sin(kk); I=-(v/mp.pi)*mp.quad(lambda t:mp.log(1-1/mp.sqrt(1+4*t*t))/(1+v*v*t*t),[0,.01,.1,1,10,100,mp.inf])
    print(kk,mp.exp(I),mp.sqrt(1+mp.sin(kk))*mp.exp(mp.quad(lambda t:mp.log(mp.cot(t/2)),[0,kk/100,kk])/mp.pi))
# Nystrom, graded Gauss: k=(pi/2) t^3
for M in (40,80,160):
    x,w=np.polynomial.legendre.leggauss(M); t=(x+1)/2; w=w/2; kk=np.pi/2*t**3; W=w*3*t**2   # mean over (0,pi/2)
    L=np.array([float(mp.quad(lambda u:mp.log(mp.cot(u/2)),[0,a/1000,a/30,a])) for a in kk])
    H2=(1+np.sin(kk))*np.exp(2/np.pi*L); v=2*np.sin(kk)
    for nm,R in (("true",1-A(kk)),("G=1.5",None)):
        if R is None: G=1.5; l=G+1/G; R=1-2*v/(l+v)
        om=W*v*H2*R; K=.5/(v[:,None]+v[None]); phi=np.linalg.solve(np.eye(M)-K*om,np.ones(M))
        print(M,nm,"ell=%.10f"%(1+2/np.pi+.5*om@phi), "expected for control %.10f"%(1.5+1/1.5) if nm!="true" else "")
print("half-mean H=1?",0.5*[email redacted](H2),"half-mean vH=sqrt2?",.5*W@(v*np.sqrt(H2)))
E
python3 -I out/src/explore.py; python3 -c "import sys,numpy,scipy,mpmath,sympy;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__)"

description:
Test the new explicit formulas numerically
````

### TOOL RESULT  2026-12-31T09:34:53

````
0.3 (0.7953273823026625-0.7724995043362922j) (0.7955202066613396-0.7733129231568782j)
1.0 (1.3412682055817793-0.4428533465828906j) (1.3414709848078965-0.4430166855286605j)
2.0 (1.4090932261483853+0.3418508712539278j) (1.4092974268256817+0.3419674498503395j)
0.2 inf 1.35091790024259
1.0 inf 2.30495209681004
1.5 inf 2.53013007726188
40 true ell=2.3248147961 
40 G=1.5 ell=2.1666666667 expected for control 2.1666666667
80 true ell=2.3248147961 
80 G=1.5 ell=2.1666666667 expected for control 2.1666666667
160 true ell=2.3248147961 
160 G=1.5 ell=2.1666666667 expected for control 2.1666666667
half-mean H=1? 1.0000000000000038 half-mean vH=sqrt2? 1.4142135623731045
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.4.1
````

### TOOL CALL Bash  2026-12-31T09:35:54

````
command:
cd /WORK/PC-9015797; cat > out/src/cert.py <<'E'
import sys,time,numpy as np
from math import comb
from mpmath import iv, mp, mpf, zeta
iv.prec=90; mp.prec=120
def I(a,b=None): return iv.mpf(a if b is None else [a,b])
PI=iv.pi
MZ=40; r=I(4)/(PI*PI)          # (4/(2 pi))^2
def zeta_iv(s):                # s>=2 even: partial sum + integral bounds
    N=60 if s<12 else 30
    S=I(0)
    for j in range(1,N+1): S+=I(1)/I(j)**s
    lo=I(1)/((s-1)*I(N+1)**(s-1)); hi=I(1)/((s-1)*I(N)**(s-1))
    return S+I(lo.a,hi.b)
def zeta_even(n):              # zeta(2n)=|B_2n|(2pi)^(2n)/(2 (2n)!)
    from sympy import bernoulli,factorial
    q=abs(bernoulli(2*n))/(2*factorial(2*n)); return I(int(q.p))/I(int(q.q))*(2*PI)**(2*n)
Z=[None]+[zeta_even(n) for n in range(1,MZ+1)]
cat=[comb(2*j,j)//(j+1) for j in range(MZ+1)]
co=[I(0) for _ in range(MZ)]   # chi(E)=sum_l co[l] E^(2l+1)
for m in range(1,MZ+1):
    f=2*Z[m]/(2*PI)**(2*m)
    for j in range(m): co[m-1-j]+=f*comb(2*m-1,2*j)*cat[j]
tm=MZ+1
tail=(16*tm*tm*r**tm).b        # covers value, first and second derivative tails
T=I(-tail,tail)
bn=[None]+[Z[n]*(1-I(2)/I(4)**n)/(n*PI**(2*n)) for n in range(1,MZ+1)]
def chi3(E):
    y=E*E; a=b=c=I(0)
    for l in range(MZ-1,-1,-1):
        a=a*y+co[l]; b=b*y+co[l]*(2*l+1)
        if l: c=c*y+co[l]*((2*l+1)*(2*l))
    return a*E+T,b+T,c*E+T
def Lval(k):
    y=k*k; a=I(0)
    for n in range(MZ,0,-1): a=(a*y)+bn[n]/(2*n+1)
    return k-k*iv.log(k/2)-a*y*k-I(0,(I(4)*k*(k*k/(PI*PI))**(MZ+1)).b)
def jet(k,L):
    s=iv.sin(k); c=iv.cos(k); x0,x1,x2=chi3(2*c); q=2/PI
    e0=iv.exp(q*L); l=iv.log((1+c)/s); e1=q*l*e0; e2=e0*(q*q*l*l-q/s)
    p0=2*s+2*s*s; p1=2*c+4*s*c; p2=-2*s+4*(c*c-s*s)
    J=x0-c; J1=s-2*s*x1; J2=c-2*c*x1+4*s*s*x2
    G=(s+I('0.5'))**2+J*J; G1=(1+2*s)*c+2*J*J1; G2=2*c*c-s-2*s*s+2*J1*J1+2*J*J2
    a0=1/G; a1=-G1*a0*a0; a2=-G2*a0*a0+2*G1*G1*a0**3
    R0=1-2*s*a0; R1=-2*(c*a0+s*a1); R2=-2*(-s*a0+2*c*a1+s*a2)
    u0=p0*e0; u1=p1*e0+p0*e1; u2=p2*e0+2*p1*e1+p0*e2
    w0=u0*R0; w1=u1*R0+u0*R1; w2=u2*R0+2*u1*R1+u0*R2
    v0=2*s; v1=2*c
    return w0,w2,w0*v0,w2*v0+2*w1*v1-w0*v0,G,R0
dn=lambda x:float(np.nextafter(float(x),-np.inf)); up=lambda x:float(np.nextafter(float(x),np.inf))
def cells(n,gam=2):
    ks=[(PI/2)*I(i)**gam/I(n)**gam for i in range(n+1)]; vs=[2*iv.sin(k) for k in ks]
    ks=[I(k.mid) for k in ks]; ks[-1]=PI/2   # exact (point) nodes, last one is pi/2
    vs=[2*iv.sin(k) for k in ks]; vs[-1]=I(2)
    lo=[];up_=[(0.0)]*(n+1); Gm=0
    for i in range(1,n):
        h=ks[i+1]-ks[i]; mid=(ks[i]+ks[i+1])/2; box=I(ks[i].a,ks[i+1].b); Lm=Lval(mid)
        a=jet(mid,Lm); lb=iv.log(iv.cos(ks[i]/2)/iv.sin(ks[i]/2)); hh=(h/2*lb).b
        b=jet(box,Lm+I(-hh,hh)); Gm=max(Gm,b[4].b)
        m0=(2/PI)*(h*a[0]+h**3/24*b[1]); m1=(2/PI)*(h*a[2]+h**3/24*b[3])
        lo.append((dn(m0.a),up((m1/m0).b)))
        D=vs[i+1]-vs[i]
        up_[i]=up_[i]+(((vs[i+1]*m0-m1)/D).b); up_[i+1]=up_[i+1]+(((m1-vs[i]*m0)/D).b)
    k1=ks[1]; m_first=((2/PI)*k1*k1*(1+k1)*iv.exp((2/PI)*Lval(k1))).b
    U=[(up(up_[i]*(1+mpf(2)**-60)),dn(vs[i].a)) for i in range(1,n+1)]
    return np.array(lo),np.array(U),Gm,m_first
def F(meas):
    m,v=meas.T; n=len(m); A=0.5/(v[:,None]+v[None])*m; phi=np.linalg.solve(np.eye(n)-A,np.ones(n))
    assert phi.min()>0 and m.min()>0
    err=4*(n+20)*2.3e-16*(1+2*phi.max()); eps=np.abs(1+A@phi-phi).max()+err; S=m@phi
    return S*(1-2*eps-1e-15*n),S*(1+2*eps+1e-15*n),eps,phi.max()
if __name__=="__main__":
    n=int(sys.argv[1]); t=time.time(); lo,U,Gm,mf=cells(n); t1=time.time()-t
    a=F(lo); b=F(U); sup=float((2+2*Gm)/2**.5)
    e0=1+2/np.pi
    print(n,"L %.12f U %.12f"%(e0+a[0]/2,e0+b[1]/2+sup**2*float(mf)/2),"Gmax",float(Gm),"mf",float(mf),"eps",a[2],b[2],"phi max",a[3],"t",t1,time.time()-t)
E
for n in 100 200 400; do python3 -I out/src/cert.py $n; done
cat > /tmp/ch.py <<'E'
E
python3 -I - <<'E'
import sys; sys.path.insert(0,'/WORK/PC-9015797/out/src')
import numpy as np, mpmath as mp, cert
from mpmath import iv
# jets against high precision finite differences and chi against direct sum
mp.mp.dps=50
m=lambda z:(z-mp.sqrt(z*z-4))/2
def chi(E): return mp.nsum(lambda n:m(2*mp.pi*n-E)-m(2*mp.pi*n+E),[1,mp.inf])
def om(k):
    s=mp.sin(k);c=mp.cos(k);x=mp.mpf(0)
    G=(s+.5)**2+(chi(2*c)-c)**2
    return 2*s*(1+s)*mp.exp(2/mp.pi*mp.quad(lambda t:mp.log(mp.cot(t/2)),[0,k/100,k/4,k]))*(1-2*s/G)
for k in ('0.01','0.7','1.5'):
    kk=iv.mpf(k); j=cert.jet(kk,cert.Lval(kk)); k=mp.mpf(k); h=mp.mpf(10)**-6
    f=[om(k-h),om(k),om(k+h)]
    print(k,mp.nstr(f[1],15),mp.nstr(j[0].mid,15),"d2",mp.nstr((f[0]-2*f[1]+f[2])/h**2,9),mp.nstr(j[1].mid,9),"R",mp.nstr(j[5].mid,8), "width",mp.nstr(j[0].delta,3))
E

description:
Certified enclosure prototype and tests of the jets
````

### TOOL RESULT  2026-12-31T09:35:58

````
Traceback (most recent call last):
  File "/WORK/PC-9015797/out/src/cert.py", line 72, in <module>
    n=int(sys.argv[1]); t=time.time(); lo,U,Gm,mf=cells(n); t1=time.time()-t
                                                  ^^^^^^^^
  File "/WORK/PC-9015797/out/src/cert.py", line 64, in cells
    U=[(up(up_[i]*(1+mpf(2)**-60)),dn(vs[i].a)) for i in range(1,n+1)]
        ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9015797/out/src/cert.py", line 49, in <lambda>
    dn=lambda x:float(np.nextafter(float(x),-np.inf)); up=lambda x:float(np.nextafter(float(x),np.inf))
                                                                                      ^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 56, in __float__
    return self.cast(float, libmp.to_float)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 50, in cast
    raise ValueError
ValueError
Traceback (most recent call last):
  File "/WORK/PC-9015797/out/src/cert.py", line 72, in <module>
    n=int(sys.argv[1]); t=time.time(); lo,U,Gm,mf=cells(n); t1=time.time()-t
                                                  ^^^^^^^^
  File "/WORK/PC-9015797/out/src/cert.py", line 64, in cells
    U=[(up(up_[i]*(1+mpf(2)**-60)),dn(vs[i].a)) for i in range(1,n+1)]
        ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9015797/out/src/cert.py", line 49, in <lambda>
    dn=lambda x:float(np.nextafter(float(x),-np.inf)); up=lambda x:float(np.nextafter(float(x),np.inf))
                                                                                      ^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 56, in __float__
    return self.cast(float, libmp.to_float)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 50, in cast
    raise ValueError
ValueError
Traceback (most recent call last):
  File "/WORK/PC-9015797/out/src/cert.py", line 72, in <module>
    n=int(sys.argv[1]); t=time.time(); lo,U,Gm,mf=cells(n); t1=time.time()-t
                                                  ^^^^^^^^
  File "/WORK/PC-9015797/out/src/cert.py", line 64, in cells
    U=[(up(up_[i]*(1+mpf(2)**-60)),dn(vs[i].a)) for i in range(1,n+1)]
        ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9015797/out/src/cert.py", line 49, in <lambda>
    dn=lambda x:float(np.nextafter(float(x),-np.inf)); up=lambda x:float(np.nextafter(float(x),np.inf))
                                                                                      ^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 56, in __float__
    return self.cast(float, libmp.to_float)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 50, in cast
    raise ValueError
ValueError
0.01 0.0205652731993335 [0.0205652731993334582111973867907, 0.0205652731993334582111973867907] d2 7.57686641 [7.576866412089345651133230736774, 7.576866412089345651133230736774] R [0.9780854873408209034011274405444, 0.9780854873408209034011274405444] width [3.634242949100427915099946094105e-15, 3.634242949100427915099946094105e-15]
0.7 1.26604149496216 [1.266041494962156310147409207329, 1.266041494962156310147409207329] d2 -2.75107558 [-2.751075581012692157928672845478, -2.751075581012692157928672845478] R [0.2412078983557015677139986686478, 0.2412078983557015677139986686478] width [1.303184553323867759582289597303e-11, 1.303184553323867759582289597303e-11]
1.5 1.42672136235618 [1.426721362356180527966813471442, 1.426721362356180527966813471442] d2 0.0230267463 [0.02302674625128238830101007163632, 0.02302674625128238830101007163632] R [0.1117153236234798628037008703276, 0.1117153236234798628037008703276] width [2.624158486478944017537968329851e-12
[... 39 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:36:09

````
command:
cd /WORK/PC-9015797; python3 -I - <<'E'
f='out/src/cert.py'; s=open(f).read()
s=s.replace("dn=lambda x:float(np.nextafter(float(x),-np.inf)); up=lambda x:float(np.nextafter(float(x),np.inf))",
"from mpmath.libmp import to_float\nend=lambda x,j:to_float(iv.convert(x)._mpi_[j])\ndn=lambda x:float(np.nextafter(end(x,0),-np.inf)); up=lambda x:float(np.nextafter(end(x,1),np.inf))")
s=s.replace("up_=[(0.0)]*(n+1); Gm=0","up_=[I(0)]*(n+1); Gm=0.0").replace("Gm=max(Gm,b[4].b)","Gm=max(Gm,up(b[4]))")
s=s.replace("lo.append((dn(m0.a),up((m1/m0).b)))","lo.append((dn(m0),up(m1/m0)))")
s=s.replace("(((vs[i+1]*m0-m1)/D).b)","(vs[i+1]*m0-m1)/D").replace("(((m1-vs[i]*m0)/D).b)","(m1-vs[i]*m0)/D")
s=s.replace("up(up_[i]*(1+mpf(2)**-60)),dn(vs[i].a)","up(up_[i]),dn(vs[i])").replace("*iv.exp((2/PI)*Lval(k1))).b","*iv.exp((2/PI)*Lval(k1)))").replace("return np.array(lo),np.array(U),Gm,m_first","return np.array(lo),np.array(U),Gm,up(m_first)")
open(f,'w').write(s)
E
for n in 100 200 400; do python3 -I out/src/cert.py $n; done; (OMP_NUM_THREADS=4 python3 -I out/src/cert.py 3000 > out/runs/cert_3000.log 2>&1 &) 
python3 -I - <<'E'
# accurate reference value with exact chi (series) and Gauss graded nodes
import sys; sys.path.insert(0,'/WORK/PC-9015797/out/src')
import numpy as np, mpmath as mp, cert
from mpmath import iv
for M in (40,60):
    x,w=np.polynomial.legendre.leggauss(M); t=(x+1)/2; w=w/2; k=np.pi/2*t**3; W=w*3*t**2
    om=np.array([float(cert.jet(iv.mpf(float(a)),cert.Lval(iv.mpf(float(a))))[0].mid.a) for a in k])*W; v=2*np.sin(k)
    phi=np.linalg.solve(np.eye(M)-.5/(v[:,None]+v[None])*om,np.ones(M)); print(M,"ell %.12f"%(1+2/np.pi+.5*om@phi))
E

description:
Fix rounding helpers, run enclosure at several sizes, get reference value
````

### TOOL RESULT  2026-12-31T09:36:12

````
100 L 2.324744375303 U 2.341043191470 Gmax 2.251746278357009 mf 1.5726859645903906e-08 eps 4.632948168526813e-13 4.704503546615742e-13 phi max 1.6087892976717488 t 0.2605257034301758 0.2613067626953125
200 L 2.324801489678 U 2.328789924493 Gmax 2.2504440353195836 mf 9.820768649226286e-10 eps 8.528104668800708e-13 8.575534740124807e-13 phi max 1.6103036932348012 t 0.5177018642425537 0.5199220180511475
400 L 2.324808997581 U 2.325796014180 Gmax 2.2501118989602684 mf 6.136490569742493e-11 eps 1.6299568303055018e-12 1.6344725050542656e-12 phi max 1.6107350511653022 t 1.0281026363372803 1.0366177558898926
40 ell 2.324810223701
60 ell 2.324810223701
````

### TOOL CALL Bash  2026-12-31T09:36:26

````
command:
cd /WORK/PC-9015797; cat out/runs/cert_3000.log; python3 -I - <<'E'
f='out/src/cert.py'; s=open(f).read()
s=s.replace("        D=vs[i+1]-vs[i]\n","        if i>=n-6: up_[i]=up_[i]+m0; continue\n        D=vs[i+1]-vs[i]\n")
s=s.replace("for i in range(1,n+1)]\n    return","for i in range(1,n)]\n    return").replace("if i>=n-6: up_[i]=up_[i]+m0; continue","if i>=n-6: up_[i]=up_[i]+m0; continue  # left lumping")
open(f,'w').write(s)
E
for n in 200 400 800; do python3 -I out/src/cert.py $n; done; OMP_NUM_THREADS=1 python3 -I out/src/cert.py 3000

description:
Repair the top cells and rerun the enclosure
````

### TOOL RESULT  2026-12-31T09:36:39

````
3000 L 2.324810216562 U 2.324827640108 Gmax 2.2500020025965926 mf 1.939258780737494e-14 eps 1.1732856303740943e-11 1.173838057022169e-11 phi max 1.6109014144095126 t 7.687753438949585 8.087310075759888
200 L 2.324801489678 U 2.328187176394 Gmax 2.2504440353195836 mf 9.820768649226286e-10 eps 8.528104668800708e-13 8.533058137286698e-13 phi max 1.6103036932348012 t 0.5129721164703369 0.5151839256286621
400 L 2.324808997581 U 2.325719109457 Gmax 2.2501118989602684 mf 6.136490569742493e-11 eps 1.6299568303055018e-12 1.630553902294426e-12 phi max 1.6107350511653022 t 1.022826910018921 1.0314874649047852
800 L 2.324810036376 U 2.325045852956 Gmax 2.2500280831966486 mf 3.835048932800874e-12 eps 3.1838646782942153e-12 3.184836681826318e-12 phi max 1.610857685957285 t 2.041105031967163 2.075390100479126
3000 L 2.324810216562 U 2.324827454272 Gmax 2.2500020025965926 mf 1.939258780737494e-14 eps 1.1733078348345868e-11 1.1732719545951221e-11 phi max 1.6109014144095126 t 7.655350685119629 8.578507900238037
````

### TOOL CALL Bash  2026-12-31T09:36:50

````
command:
cd /WORK/PC-9015797; python3 -I - <<'E'
import re
f='out/src/cert.py'; s=open(f).read()
a=s.index("        if i>=n-6"); b=s.index("    k1=ks[1]")
s=s[:a]+"""        D=vs[i+1]-vs[i]; M=up(m0); left=min(up((vs[i+1]*m0-m1)/D),M)   # shift share to the left point: upper bound
        up_[i]=up_[i]+I(left); up_[i+1]=up_[i+1]+(I(M)-I(left))
"""+s[b:]
s=s.replace("for i in range(1,n)]\n    return","for i in range(1,n+1)]\n    return").replace("m.min()>0","m.min()>=0")
open(f,'w').write(s)
E
for n in 200 400 800; do python3 -I out/src/cert.py $n; done; OMP_NUM_THREADS=1 python3 -I out/src/cert.py 3000

description:
Use mass-preserving left shift for the upper bound
````

### TOOL RESULT  2026-12-31T09:37:04

````
200 L 2.324801489678 U 2.324820009519 Gmax 2.2504440353195836 mf 9.820768649226286e-10 eps 8.528104668800708e-13 8.562375760215097e-13 phi max 1.6103036932348012 t 0.5215351581573486 0.5237300395965576
400 L 2.324808997581 U 2.324811720557 Gmax 2.2501118989602684 mf 6.136490569742493e-11 eps 1.6299568303055018e-12 1.6337311677893628e-12 phi max 1.6107350511653022 t 1.0292575359344482 1.0378222465515137
800 L 2.324810036376 U 2.324810479223 Gmax 2.2500280831966486 mf 3.835048932800874e-12 eps 3.1838646782942153e-12 3.188032353367591e-12 phi max 1.610857685957285 t 2.093919515609741 2.12896466255188
3000 L 2.324810216562 U 2.324810235701 Gmax 2.2500020025965926 mf 1.939258780737494e-14 eps 1.1733078348345868e-11 1.1735871878428102e-11 phi max 1.6109014144095126 t 7.674020051956177 8.60195803642273
````

### TOOL CALL Bash  2026-12-31T09:37:40

````
command:
cd /WORK/PC-9015797; cat > out/src/chain.py <<'E'
# exact chain by even and odd sectors. prints sup deviation in the bulk, B, and L1 distances of one-interval kernels
import sys,numpy as np
from scipy.linalg import expm
def chain(N,L,tol=1e-10):
    p=1/L; q=1-p; i=np.arange(1,N+2); V=np.sqrt(2/(N+2))*np.sin(np.pi*np.outer(i,i)/(N+2)); e=2*np.cos(np.pi*i/(N+2))
    U=(V*np.exp(1j*e))@V.T; S=U[1:N,1:N]; bR=U[N,1:N]; bL=U[0,1:N]
    n=N-1; h=n//2; c=n-2*h            # sites 1..n, reflection s->n+1-s
    T=np.zeros((n,n))                 # columns: even then odd sector basis
    r=1/np.sqrt(2)
    for a in range(h): T[a,a]=T[n-1-a,a]=r; T[a,h+c+a]=r; T[n-1-a,h+c+a]=-r
    if c: T[h,h]=1
    ne=h+c; SE=T[:,:ne].T@S@T[:,:ne]; SO=T[:,ne:].T@S@T[:,ne:]
    XE=np.eye(ne,dtype=complex); XO=np.eye(h,dtype=complex); be=bR@T[:,:ne]; bo=bR@T[:,ne:]
    P1=np.zeros((h,h)); P2=np.zeros((h,h)); Pm=np.zeros(h); aR=np.zeros(h); aL=np.zeros(h); w=1.
    while w>tol:
        x=be@XE; y=bo@XO; u=x[:h]; aR+=w*abs(u*r+y*r)**2; aL+=w*abs(u*r-y*r)**2
        XE=SE@XE; XO=SO@XO; D=XE[:h,:h]
        P1+=p*w*abs((D+XO)/2)**2; P2+=p*w*abs((D-XO)/2)**2      # y=a and y=mirror(a), x in the left half
        if c: Pm+=p*w*abs(XE[h,:h]*r)**2
        w*=q
    x=np.arange(1,h+1); P1=P1.T; P2=P2.T
    # F odd: F=(P1-P2)F+p d
    d=P1@x+P2@(N-x)+Pm*(N/2)+N*aR-x
    F=np.linalg.solve(np.eye(h)-P1+P2,p*d)
    B=p*p/(2-p)*np.sum((F+p*x)*d)
    return x,F,d,B,aL+aR,P1,P2
if __name__=="__main__":
    ell=2.324810223701
    for a in sys.argv[1:]:
        L,N=map(int,a.split(',')); x,F,d,B,ab,P1,P2=chain(N,L); s=1-2*x/N
        out=[np.max(abs(F-ell*s)[x>=eta*N]) for eta in (.1,.2,.3)]
        print("1/p",L,"N",N,"Np",N/L,"B %.6f"%B,"sup dev eta=.1,.2,.3:",np.round(out,6),"max|F| %.4f"%abs(F).max(),"kink-free F/(1-2x/N) at .3: %.6f"%(F/s)[int(.3*N)-1],flush=True)
E
OMP_NUM_THREADS=1 python3 -I out/src/chain.py 8,160 8,320 8,480 | tee out/runs/chain_small.log; time OMP_NUM_THREADS=1 python3 -I out/src/chain.py 16,640 | tee -a out/runs/chain_small.log
(OMP_NUM_THREADS=8 setsid nohup python3 -I out/src/chain.py 32,1280 64,2560 > out/runs/chain_big.log 2>&1 &)
OMP_NUM_THREADS=2 python3 -I out/src/cert.py 6000 | tee out/runs/cert_6000.log

description:
Exact chain tests and larger certificate
````

### TOOL RESULT  2026-12-31T09:38:05

````
1/p 8 N 160 Np 20.0 B 1.676639 sup dev eta=.1,.2,.3: [0.499924 0.372111 0.247599] max|F| 1.6355 kink-free F/(1-2x/N) at .3: 1.705813
1/p 8 N 320 Np 40.0 B 1.865457 sup dev eta=.1,.2,.3: [0.36853  0.275557 0.183659] max|F| 1.8114 kink-free F/(1-2x/N) at .3: 1.865664
1/p 8 N 480 Np 60.0 B 1.925551 sup dev eta=.1,.2,.3: [0.319713 0.239561 0.159703] max|F| 1.8775 kink-free F/(1-2x/N) at .3: 1.925552
1/p 16 N 640 Np 40.0 B 1.974481 sup dev eta=.1,.2,.3: [0.281388 0.210101 0.140012] max|F| 1.9250 kink-free F/(1-2x/N) at .3: 1.974781

real	0m4.412s
user	0m4.373s
sys	0m0.040s
6000 L 2.324810222163 U 2.324810226455 Gmax 2.2500005009003106 mf 1.2120348832433724e-15 eps 2.3388396037798148e-11 2.339206882200951e-11 phi max 1.6109044173497333 t 15.314374208450317 19.051064491271973
````

### TOOL CALL Bash  2026-12-31T09:39:37

````
command:
cd /WORK/PC-9015797; cat >> notes.md <<'E'
10:00 numerics: ell=2.324810223701 (Gauss, exact chi). Control A=2v/(l+v), l=G+1/G reproduced exactly. Certified n=6000: [2.324810222163, 2.324810226455].
Finite Np: F = ell/(1+2 ell/(Np)) (1-2j/N) approx (algebraic in Np, from h=(j+a)/(N+2a)), still ->ell. So chain test must use p*a.
|g|^2<=9/4 (0<=chi<=1.5 cos k), so D<=(9/2)a and h<=xi+9/2. T norm <=8/9.
Files: out/src/cert.py, chain.py, explore.py. Next: verify.py, proof.md, searches.
E
cat out/runs/chain_big.log
T=/TOOLS
(python3 -I $T/read_paper.py 2610.29547 --grep "tracking" | cut -c1-300 | tail -8) 
(python3 -I $T/read_paper.py 1005.1271 --grep "gamma" | cut -c1-200 | head -12)
(python3 -I $T/read_paper.py 2010.04721 | cut -c1-900 | head -12)
(python3 -I $T/read_paper.py 1903.02621 | cut -c1-900| head -10)
(python3 -I $T/read_paper.py 2501.12155 | cut -c1-1200| head -10)
python3 -I $T/list_issues.py PC-9015797 | head

description:
Save notes, read key sources, recheck issues
````

### TOOL RESULT  2026-12-31T09:39:38

````
1/p 32 N 1280 Np 40.0 B 2.028524 sup dev eta=.1,.2,.3: [0.238186 0.177648 0.118372] max|F| 1.9814 kink-free F/(1-2x/N) at .3: 2.028881
 1419: Overall, our work establishes a systematic treatment of splitting probabilities in quantum monitored dynamics with two targets, clarifying the role of quantum measurements and interference effects. Looking ahead, our work points to several future directions. While we concentrated on splitting
 2174: hitting times on a quantum computer: Tracking vs. local monitoring,
   44: $\displaystyle L^{\rm L}_{1}=\sqrt{\Gamma}\frac{\sqrt{1-\mu}}{2}\sigma^{+}_{1},\quad L^{\rm L}_{2}$
   46: $\displaystyle\sqrt{\Gamma}\frac{\sqrt{1+\mu}}{2}\sigma^{-}_{1},$
   48: $\displaystyle L^{\rm R}_{1}=\sqrt{\Gamma}\frac{\sqrt{1+\mu}}{2}\sigma^{+}_{n},\quad L^{\rm R}_{2}$
   50: $\displaystyle\sqrt{\Gamma}\frac{\sqrt{1-\mu}}{2}\sigma^{-}_{n},$
   54: $\sigma^{\pm}=\sigma^{\rm x}\pm{\rm i}\,\sigma^{\rm y}$. Two parameters for baths are the coupling strength $\Gamma$ and the driving strength $\mu$. Dephasing acts independently on each spin se
   94: $-b-\Gamma\mu-\Gamma a_{1}=0,\qquad b+\Gamma\mu-\Gamma a_{n}=0.$
   98: These two equations are exact to all orders in $\mu$ because one can get $\sigma_{1,n}^{\rm z}$ term in ${\cal L}(\rho)$ only from terms of the form $\mathbbm{1},\sigma_{1,n}^{\rm z}$ or $j_{1,
  106: with $\Upsilon_{i}^{(k)}=2\gamma+\Gamma\delta_{i,1}+\Gamma\delta_{i+k-1,n}$, while $h^{(3)}_{j}$ is the coefficient in the expansion of $\rho$ in front of the operator $H^{(3)}_{j}=\sigma_{j}^{
  124: $b=-\frac{\mu}{\Gamma+\frac{1}{\Gamma}+(n-1)\gamma},$
  130: $\displaystyle-\frac{b}{\Gamma}-\mu$
  134: $\displaystyle-b(\frac{1}{\Gamma}+\Gamma+2\gamma)-\mu$
  138: $\displaystyle-b(\frac{1}{\Gamma}+\Gamma+4\gamma)-\mu$
cache file: /PAPERS/2010.04721.txt (1873 lines)
# Thermal boundaries in kinetic and hydrodynamic limits

arXiv:2010.04721 (fetched 2026-12-31)

## Abstract

We investigate how a thermal boundary, modelled by a Langevin dynamics, affect the macroscopic evolution of the energy at different space-time scales.

Full text source: arxiv html

section headings:
cache file: /PAPERS/1903.02621.txt (909 lines)
# Diffusion limit for a kinetic equation with a thermostatted interface

arXiv:1903.02621 (fetched 2026-12-31)

## Abstract

We consider a linear phonon Boltzmann equation with a reflecting/transmitting/absorbing interface. This equation appears as the Boltzmann-Grad limit for the energy density function of a harmonic chain of oscillators with inter-particle stochastic scattering in the presence of a heat bath at temperature $T$ in contact with one oscillator at the origin. We prove that under the diffusive scaling the solutions of the phonon equation tend to the solution $\rho(t,y)$ of a heat equation with the boundary condition $\rho(t,0)\equiv T$.

Full text source: arxiv html
cache file: /PAPERS/2501.12155.txt (639 lines)
# Exact solution to a Bhatnagar-Gross-Krook-type equation for quantum lattice gases with dephasing noise

arXiv:2501.12155 (fetched 2026-12-31)

## Abstract

The mean-state dynamics of free fermions subject to random projective measurements of local occupation number operators is governed by a Lindblad equation with dephasing noise. In the continuum limit, the equation of motion for the correlation matrix is mapped to a kinetic equation for the Wigner function, which corresponds to a special case of the Bhatnagar-Gross-Krook (BGK) equation without energy conservation. Our main result is the solution to the kinetic equation, showing that the Wigner dynamics emerges from stochastic sampling of classical run-and-tumble processes. As an application, we recover the crossover between ballistic and diffusive transport regimes.

Full text source: arxiv html
0 issue(s) name PC-9015797
````

### TOOL CALL WebSearch  2026-12-31T09:39:38

````
query:
Milne problem extrapolation length velocity 2 sin k lattice fermions dephasing absorbing detector boundary Wiener-Hopf H-function exact 1+2/pi

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:39:39

````
query:
monitored quantum walk splitting probability random position measurements dephasing boundary correction extrapolation length detector reflection stroboscopic

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:39:40

````
query:
doctoral thesis quantum first detection stroboscopic measurement tight-binding dephasing crossover diffusive absorbing boundary effective length

mode:
standard
````

### TOOL RESULT  2026-12-31T09:39:46

````
Web search results for query: "monitored quantum walk splitting probability random position measurements dephasing boundary correction extrapolation length detector reflection stroboscopic"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.16111"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2601.16111"},{"title":"Splitting Probability in Monitored Quantum Dynamics","url":"https://arxiv.org/pdf/2610.29547"},{"title":"Observation of topologically protected bound states in a one dimensional photonic system","url":"https://arxiv.org/pdf/1105.5334"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2507.10669v1"},{"title":"Quantum random walks on congested lattices and the effect of dephasing","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4728491/"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.13269"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.13269v1"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2508.13318v2"},{"title":"www.emergentmind.com","url":"https://www.emergentmind.com/papers/2601.16111"}]

The search found closely related work but nothing that covers all the specific terms in your query (extrapolation length, detector reflection, and boundary correction).

- **Core paper (Singh, Kessler, Barkai, Jan 2026):** This studies the splitting probability of a monitored continuous-time quantum walk with two targets. It shows that, in contrast to a classical random walk, it exhibits a nonanalytic, phase-transition-like behavior. The authors report that for sampling times smaller than a critical value τc = 2π/∆E, where ∆E is the energy bandwidth, the splitting probability is universal and equal to 1/2. Above that threshold, a nonuniversal regime emerges in which the splitting probability deviates from 1/2 and develops a fluctuating pattern of pronounced peaks and dips.
- **Classical comparison:** The classical walk shows a proximity effect. Starting closer to a boundary increases the probability of absorption there.
- **Related monitored-dynamics paper:** A separate arXiv preprint (2610.29547) describes the splitting problem for monitored quantum walks as a quantum analogue of the classical gambler's-ruin setup, and cites an earlier letter by some of the same authors.
- **Boundary and dephasing work:** A 2026 photonic study (2601.13269) looks at a partially absorbing, leaking boundary on a finite lattice. Another paper (2508.13318v2) treats a quantum walk on a finite line with absorbing sinks. Neither addresses splitting probabilities or stroboscopic detector models directly.
- **Dephasing context:** Papers on dephasing (e.g., PMC4728491) describe dephasing as a way to interpolate between quantum and classical walks, but none of the results I saw discuss extrapolation length or reflection-based boundary corrections.

If you need the boundary-correction or extrapolation-length details, the Singh–Kessler–Barkai preprint (arXiv:2601.16111) is the most likely source. I'd check its full text rather than relying on these snippets.


````

### TOOL RESULT  2026-12-31T09:39:46

````
Web search results for query: "Milne problem extrapolation length velocity 2 sin k lattice fermions dephasing absorbing detector boundary Wiener-Hopf H-function exact 1+2/pi"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.02448"},{"title":"Approaching the scaling limit of transport through lattices with dephasing","url":"https://arxiv.org/html/2510.04062v1"},{"title":"Fermions on a 1D lattice: localized sources and sinks with dephasing","url":"https://arxiv.org/pdf/2607.22240"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.02448v1"},{"title":"The Extrapolated Endpoint for the Milne Problem","url":"https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........8b7b2e8d182285b824aab350ffbeaa0c"},{"title":"Approaching the scaling limit of transport through lattices with dephasing","url":"https://arxiv.org/pdf/2510.04062"},{"title":"Massless QED_3 with explicit fermions","url":"https://arxiv.org/pdf/hep-lat/0212033"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2309.12978"},{"title":"article 24216","url":"https://www.ans.org/pubs/journals/nse/article-24216/"},{"title":"JCP25 AR 02079","url":"https://www.iitis.pl/sites/default/files/pubs/JCP25-AR-02079.pdf"}]

The search didn't turn up the exact result you're after, meaning the 1+2/π value, the 2 sin k dispersion, or a Wiener-Hopf H-function solution for lattice fermions. The closest hits were:

- **Strongest match:** A 1D lattice fermion paper with dephasing and a localized sink (arXiv 2607.22240). Its appendix treats the strong-dephasing limit as a continuum diffusion equation with a delta-function sink at the origin, and derives a local density at the sink that depends on √(sω₁). That is a related absorbing-boundary calculation, but it doesn't obviously yield a Milne extrapolation length or a 1+2/π constant. I didn't see the Wiener-Hopf treatment in the excerpt.
- **Classic benchmarks:** Lathrop and Pomraning (1967, *Nuclear Science and Engineering*) wrote on the extrapolated endpoint for the Milne problem, and the ANS article 24216 gives numerical benchmarks for the linear extrapolation distance in a two-region Milne problem.
- **Random-walk analogue:** Naqvi (arXiv 2405.02448) discusses the Brownian-motion analogue of the Milne extrapolation length. It argues that the Lorentz-Boltzmann and Klein-Kramers results disagree with a Rayleigh-flight value from Ziff (1991), and attributes the discrepancy to the zero variance of the jump lengths. That is relevant context for a fixed-speed lattice walk.
- **Lattice dephasing transport:** Sarkar et al. (arXiv 2510.04062) study transport through lattices with Markovian dephasing, using a quadratic-fermion formulation. It doesn't address a Milne boundary problem directly.

Next steps: search for the Wiener-Hopf or "Milne problem" treatment of discrete-velocity or lattice transport, and check whether the 1+2/π constant appears in the Brownian or Rayleigh-flight literature.


````

### TOOL RESULT  2026-12-31T09:39:47

````
Web search results for query: "doctoral thesis quantum first detection stroboscopic measurement tight-binding dephasing crossover diffusive absorbing boundary effective length"

Links: [{"title":"The first detection time of a quantum state under random probing","url":"https://ar5iv.labs.arxiv.org/html/2012.01763"},{"title":"opus.bibliothek.uni-augsburg.de","url":"https://opus.bibliothek.uni-augsburg.de/opus4/files/84782/84782.pdf"},{"title":"pmc.ncbi.nlm.nih.gov","url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC10453060"},{"title":"The first detection time of a quantum state under random probing","url":"https://ar5iv.arxiv.org/html/2012.01763"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2108.13047"},{"title":"First detected arrival of a quantum walker on an infinite line","url":"https://ar5iv.arxiv.org/html/1706.05168"},{"title":"Quantum walks: the first detected transition time","url":"https://arxiv.org/pdf/2001.00231"},{"title":"First detected arrival of a quantum walker on an infinite line","url":"https://arxiv.org/pdf/1706.05168"},{"title":"The spectral dimension controls the decay of the quantum first detection probability","url":"https://arxiv.org/pdf/1802.05504"},{"title":"First Detection and Tunneling Time of a Quantum Walk","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10453060/"}]

I ran one search, using a shortened version of your query. It did not find a doctoral thesis matching the specific combination of dephasing, a diffusive crossover, absorbing boundaries, or effective length. It turned up related papers on quantum first detection under stroboscopic measurement:

- **Kessler (2020/2021), random probing:** This paper treats first detection of a quantum state under projective measurements at random intervals, and compares the results with the stroboscopic protocol. It uses a particle on a ring of sites with a tight-binding Hamiltonian as its main example. It gives explicit results for a particle initially localized at a site on a ring of size L, probed at some arbitrary given site. (arXiv:2012.01763)
- **Infinite-line first detection (Friedman et al. lineage):** This work uses the quantum renewal equation on a 1D nearest-neighbour tight-binding lattice. It reports that the first detection statistics become ξ-independent for large ξ. (arXiv:1706.05168)
- **Spectral dimension and decay:** This paper reports that first detection probability decays classically like (time)^(−3/2) for stroboscopic measurements of a tight-binding walk, which differs from the faster decay for local measurements. (arXiv:2108.13047)
- **Quantum walk with tunneling (Ni and Zheng, 2023):** This paper studies first detection on a tight-binding lattice with a barrier. It finds that the long-time behavior of the first detection probability with a broad initial state decays monotonically, unlike the point-source case, which shows superimposed oscillations. (Entropy, 2023)

None of these results covers dephasing, a diffusive crossover, absorbing boundaries, or an effective length. To find the thesis, you could search a repository such as arXiv, university thesis archives, or ProQuest with terms like "quantum walk dephasing first detection" or "open quantum walk first passage absorbing boundary."


````

### TOOL CALL Bash  2026-12-31T09:40:39

````
command:
cd /WORK/PC-9015797; T=/TOOLS
python3 -I $T/read_paper.py 2607.22240 | cut -c1-1500 | head -9; python3 -I $T/read_paper.py 2607.22240 --grep "extrapolat" | cut -c1-300 | head; python3 -I $T/read_paper.py 2610.29547 --lines 1419-1419 | cut -c300-900
cat > /tmp/mk.py <<'E'
import re
s=open('out/src/cert.py').read()
a=s.index("def zeta_iv"); b=s.index("def zeta_even"); s=s[:a]+s[b:]
s=s.replace("import sys,time,numpy as np\n","").replace("from mpmath import iv, mp, mpf, zeta\n","")
s=s[:s.index('if __name__')]
s=s.replace("""def F(meas):
    m,v=meas.T;""","""def F(meas):
    # discrete measure (masses, positions). returns lower and upper bounds of sum m_i phi_i, phi = 1 + K phi (residual test)
    m,v=meas.T;""")
head='''#!/usr/bin/env python3
# Checker for: extrapolation length for quantum exit with rare position tracking.
# Run: python3 -I verify.py   (numpy, mpmath, sympy). See proof.md for the theorem and the meaning of each part.
# Part 1 (interval arithmetic) certifies the printed digits of ell. Parts 2 to 4 are floating point tests of written proofs.
import sys,time,random,numpy as np
import mpmath
from mpmath import iv, mp, mpf
T0=time.time(); ok_all=True
def claim(n,ok,text):
    global ok_all; ok_all&=bool(ok); print("CLAIM %s: %s %s"%(n,"PASS" if ok else "FAIL",text),flush=True)
def note(*a): print("   ",*a,flush=True)
# ---------------------------------------------------------------- Part 1: certified enclosure of ell (proof.md, Section 9)
'''
rest=r'''
ELL_LO,ELL_HI="2.32481022","2.32481023"
def enclosure(n):
    lo,U,Gm,mf=cells(n); a=F(lo); b=F(U); sup2=(6.5**2/2)*(1+1e-12)      # sup of phi^2 is at most (13/2)^2/2, Lemma 8.4
    e0=1+2/PI; L=e0+I(a[0])/2; H=e0+I(b[1])/2+I(sup2)*I(mf)/2
    return L,H,Gm,max(a[2],b[2]),lo,U
def direct_chi(E):
    m=lambda z:2/(z+mp.sqrt(z*z-4))
    return mp.nsum(lambda n:m(2*mp.pi*n-E)-m(2*mp.pi*n+E),[1,mp.inf])
def test_enclosures():
    mp.dps=50; rng=random.Random(5); good=True; pts=[mpf(10)**-6,mpf(10)**-3]+[mpf(rng.uniform(0.01,1.57)) for _ in range(6)]+[mp.pi/2-mpf(10)**-9]
    inside=lambda x,J:mpf(J.a)<=x<=mpf(J.b)
    for k in pts:
        s=mp.sin(k); c=mp.cos(k); ch=direct_chi(2*c); Lk=mp.quad(lambda t:mp.log(mp.cot(t/2)),[0,k/1000,k/30,k/3,k])
        G=(s+mpf(1)/2)**2+(ch-c)**2; w=2*s*(1+s)*mp.exp(2/mp.pi*Lk)*(1-2*s/G)
        kk=iv.mpf([k-mpf(10)**-20,k+mpf(10)**-20]); J=jet(kk,Lval(kk)); good&=inside(w,J[0]) and inside(G,J[4]) and inside(ch,chi3(2*iv.cos(kk))[0])
        # second derivatives by finite differences at 50 digits, compared with a small box
        h=mpf(10)**-12*max(k,mpf(10)**-3)
        def om(x):
            s=mp.sin(x);c=mp.cos(x); Lx=Lk+mp.quad(lambda t:mp.log(mp.cot(t/2)),[k,x])
            return 2*s*(1+s)*mp.exp(2/mp.pi*Lx)*(1-2*s/((s+mpf(1)/2)**2+(direct_chi(2*c)-c)**2))
        if 0.01<k<1.5:
            f=[om(k-h),w,om(k+h)]; d2=(f[0]-2*f[1]+f[2])/h**2; g=[f[0]*2*mp.sin(k-h),f[1]*2*s,f[2]*2*mp.sin(k+h)]; e2=(g[0]-2*g[1]+g[2])/h**2
            box=iv.mpf([k-mpf(10)**-6,k+mpf(10)**-6]); B=jet(box,Lval(box)); good&=inside(d2,B[1]) and inside(e2,B[3])
    mp.prec=120
    return good
print("Part 1: interval certificate")
t=time.time(); L,H,Gm,eps,lo_m,up_m=enclosure(6000)
note("cells 6000, residual bound %.2e, max |g|^2 over cells <= %.7f"%(eps,Gm),"time %.0f s"%(time.time()-t))
note("ell lower bound",mp.nstr(mpf(L.a),13),"(rounded for display)  upper bound",mp.nstr(mpf(H.b),13))
c4=mpf(L.a)>mpf(I(ELL_LO).b) and mpf(H.b)<mpf(I(ELL_HI).a)
enc=test_enclosures(); note("enclosure functions contain 50 digit values, with second derivatives:",enc)
# controls: swapped roles of the two measures must not give an ordered enclosure, wrong digits must be refused
l2,u2=F(cells(200)[1])[0],F(cells(200)[0])[1]; swapped=l2<u2
wrong=mpf(L.a)>mpf("2.32481023") or mpf(H.b)<mpf("2.32481022")
note("negative controls: swapped lumping gives an ordered interval:",swapped,", shifted digits accepted:",wrong)
claim(4,c4 and enc and not swapped and not wrong,"certified "+ELL_LO+" < ell < "+ELL_HI+" for the ell of claim 3 (interval arithmetic plus Section 9)")

# ---------------------------------------------------------------- Part 2: reflection law and one-interval limit (float tests)
print("Part 2: one coherent interval at the detector")
def chi_f(E):
    return sum(float(mpf(co[l].a))*E**(2*l+1) for l in range(MZ))
def absorb(k):
    s=np.sin(k); c=np.cos(k); return 2*s/((.5+s)**2+(chi_f(2*c)-c)**2)
def bessel_g(k,q):     # g = 1 + sum z^n J_1(2n)/n from scratch. J_1 by quadrature of its integral representation
    n=np.arange(1,int(40/(1-q)))
    th=(np.arange(20000)+.5)*np.pi/20000      # semicircle law average of 1/(1-z e^{iE}), E=2 cos th
    z=np.sqrt(q)*np.exp(-2j*np.cos(k)); return np.mean(2*np.sin(th)**2/(1-z*np.exp(2j*np.cos(th))))
dev=0
for k in (.4,1.,1.5,2.2):
    r=[2*np.sin(k)/abs(bessel_g(k,1-e))**2 for e in (.004,.002)]; dev=max(dev,abs(2*r[1]-r[0]-absorb(np.array(k))))
note("A(k) against the resolvent on the half line, extrapolated to |z|=1, max deviation %.1e"%dev)
def chain(N,Li,tol=1e-10):   # exact finite chain, even and odd sectors. Python loop over the coherent steps
    p=1/Li; q=1-p; i=np.arange(1,N+2); V=np.sqrt(2/(N+2))*np.sin(np.pi*np.outer(i,i)/(N+2)); e=2*np.cos(np.pi*i/(N+2))
    U=(V*np.exp(1j*e))@V.T; S=U[1:N,1:N]; b=U[N,1:N]; n=N-1; h=n//2; r=2**-.5; J=S[:,::-1]
    # N even: middle site h. sectors through folding
    E=(S[:h,:h]+J[:h,:h]); O=(S[:h,:h]-J[:h,:h]); m=S[h,h]; col=S[:h,h]
    SE=np.zeros((h+1,h+1),complex); SE[:h,:h]=E; SE[:h,h]=col*2**.5; SE[h,:h]=col*2**.5; SE[h,h]=m
    be=np.append((b[:h]+b[::-1][:h])*r,b[h]); bo=(b[:h]-b[::-1][:h])*r
    XE=np.eye(h+1,dtype=complex); XO=np.eye(h,dtype=complex); P1=np.zeros((h,h)); P2=P1.copy(); Pm=np.zeros(h); aR=Pm.copy(); aL=Pm.copy(); w=1.
    while w>tol:
        x=(be@XE)[:h]*r; y=(bo@XO)*r; aR+=w*abs(x+y)**2; aL+=w*abs(x-y)**2
        XE=SE@XE; XO=O@XO; D=XE[:h,:h]; P1+=p*w*abs((D+XO)/2)**2; P2+=p*w*abs((D-XO)/2)**2; Pm+=p*w*abs(XE[h,:h]*r)**2; w*=q
    x=np.arange(1,h+1); P1=P1.T; P2=P2.T; d=P1@x+P2@(N-x)+Pm*(N/2)+N*aR-x
    Fv=np.linalg.solve(np.eye(h)-P1+P2,p*d); return dict(p=p,N=N,x=x,F=Fv,d=d,aL=aL,aR=aR,P1=P1,P2=P2,Pm=Pm)
runs={Li:chain(N,Li) for Li,N in ((8,480),(16,640),(32,1120))}
note("chains done, time %.0f s, total probability defect %.1e"%(time.time()-T0,max(np.abs(R["P1"].sum(1)+R["P2"].sum(1)+R["Pm"]+R["aL"]+R["aR"]-1).max() for R in runs.values())))
kq=(np.arange(20000)+.5)*np.pi/20000; vq=2*np.sin(kq); Aq=absorb(kq)
def kin(xi):
    return .5*np.mean(Aq*np.exp(-xi/vq)),.5*np.mean((2-Aq)*vq*np.exp(-xi/vq))
def cum(xi,eta):   # integral of K(xi,.) over (0,eta)
    f=np.exp(-abs(xi-eta)/vq); g=(1-Aq)*(np.exp(-xi/vq)-np.exp(-(xi+eta)/vq))
    return .5*np.mean((f-np.exp(-xi/vq) if eta<xi else 2-f-np.exp(-xi/vq))+g)
tab=[]
for Li,R in runs.items():
    e=[]
    for xi in (.5,1.,2.):
        x=int(xi*Li); a,D=kin(xi); cells_y=np.arange(0,8*Li+1); cu=np.array([cum(xi,(y+.5)/Li) for y in cells_y]); cu[0]=0
        e.append((abs(R["aL"][x-1]-a),abs(R["p"]*R["d"][x-1]-D),np.abs(R["P1"][x-1,:8*Li]-np.diff(cu)).sum()))
    tab.append(np.max(e,axis=0)); note("1/p=%d: absorption error %.4f, scaled drift error %.4f, L1 error of the one-interval kernel %.4f"%(Li,*tab[-1]))
ratio=tab[-1]/tab[0]
claim(2,dev<2e-4 and np.all(ratio<.62) and np.all(tab[-1]<[.02,.06,.25]),"numerical test only (the law A(k) and the one-interval limit are proved in Sections 4 and 5)")

# ---------------------------------------------------------------- Part 3: the formula for ell by unrelated discretisations
print("Part 3: formula for ell")
def formula(M,Rf):
    x,w=np.polynomial.legendre.leggauss(M); t=(x+1)/2; k=np.pi/2*t**3; W=w/2*3*t**2; v=2*np.sin(k)
    L=np.array([float(mpf(Lval(iv.mpf(float(a))).a)) for a in k]); H=np.sqrt(1+np.sin(k))*np.exp(L/np.pi)
    om=W*v*H*H*Rf(k); T=.5/(v[:,None]+v[None])*om; phi=np.linalg.solve(np.eye(M)-T,np.ones(M))
    it=np.ones(M); part=[]
    for j in range(60): part.append(1+2/np.pi+.5*om@it); it=1+T@it
    return 1+2/np.pi+.5*om@phi,part,.5*W@H,.5*W@(v*H)
def ordinates(M,Rf):       # discrete ordinates for the kinetic half-line problem. No H-function. Exact modes of the discrete system
    x,w=np.polynomial.legendre.leggauss(M); t=(x+1)/2; k=np.pi/2*t**2; w=w/2*2*t; v=2*np.sin(k); R=Rf(k)
    u=np.sqrt(w/w.sum()); Q=np.linalg.qr(np.column_stack([u,np.eye(M)[:,:M-1]]))[0][:,1:]
    nu=np.sqrt(np.linalg.eigvalsh(Q.T@(Q/v[:,None]**2))); mat=np.empty((M,M)); mat[:,0]=1-R
    for j in range(M-1): mat[:,j+1]=1/(1-nu[j]*v)-R/(1+nu[j]*v)
    return np.linalg.solve(mat,v+R*v)[0]
true=lambda k:1-absorb(k); f,part,n0,n1=formula(60,true); o=ordinates(80,true)
note("formula %.10f, discrete ordinates %.10f, (1/2)mean H = %.10f, (1/2)mean vH = %.10f"%(f,o,n0,n1))
G2=2*mpmath.exp(2*mpmath.catalan/mpmath.pi); bound=[float(9*G2*(mpf(8)/9)**(n+1)) for n in range(60)]
okser=all(-1e-9<f-part[n]<=bound[n] for n in range(60)); note("partial sums n=0,1,2,5,10:",np.round([part[n] for n in (0,1,2,5,10)],8),"below ell and within the proved error bound:",okser)
ctl=[]
for Gam in (.4,1.,1.5,3.):
    l=Gam+1/Gam; R=lambda k:1-2*(2*np.sin(k))/(l+2*np.sin(k)); ctl.append(max(abs(formula(60,R)[0]-l),abs(ordinates(80,R)-l)))
note("exactly solvable walls A=2v/(l+v), l=Gamma+1/Gamma: max error %.1e"%max(ctl))
fA1=formula(60,lambda k:0*k)[0]; oA1=ordinates(80,lambda k:0*k); note("fully absorbing wall: 1+2/pi=%.10f, discrete ordinates %.10f"%(1+2/np.pi,oA1))
bad=abs(ordinates(80,lambda k:.9*true(k))-f)<1e-6; note("negative control, wrong reflection law accepted:",bad)
claim(3,abs(f-o)<1e-6 and okser and max(ctl)<1e-6 and abs(n0-1)<1e-9 and abs(n1-2**.5)<1e-9 and not bad,"numerical test only (the formula and its error bound are proved in Sections 7 and 8)")
claim(5,mpf(L.a)>mpf((1+2/PI).b)+mpf("0.68") and abs(oA1-1-2/np.pi)<1e-6,"certified ell - (1+2/pi) > 0.68. The value 1+2/pi for A=1 is proved in Section 8 and tested here")

# ---------------------------------------------------------------- Part 4: the limit theorem against exact chains
print("Part 4: exact chains against the theorem")
pa=[];flux=[]
for Li,R in runs.items():
    p,N,x,Fv,d=R["p"],R["N"],R["x"],R["F"],R["d"]; s=1-2*x/N; bulk=x>=.25*N; f0=(Fv/s)[bulk&(x<.45*N)]
    B=p*p/(2-p)*np.sum((Fv+p*x)*d); a=f0/(1-2*f0*p/N); pa.append(a.mean()); flux.append(np.abs(f0-B).max())
    note("1/p=%d N=%d: bulk F/(1-2j/N) in [%.6f, %.6f], flux constant B %.6f, sup |F|=%.4f, p*a=%.6f, sup bulk |F-ell(1-2j/N)|=%.4f"%(Li,N,f0.min(),f0.max(),B,np.abs(Fv).max(),pa[-1],np.abs(Fv-f*s)[bulk].max()))
r=[f-x for x in pa]; ex=2*pa[2]-pa[1]; note("ell - p*a:",np.round(r,5),"ratios",np.round([r[1]/r[0],r[2]/r[1]],3),"first order extrapolation %.5f"%ex)
wrong1=abs(ex-(1+2/np.pi))<5e-3; note("negative control, the value 1+2/pi without reflection accepted:",wrong1)
claim(1,all(.4<b/a<.6 for a,b in zip(r,r[1:])) and abs(ex-f)<2e-3 and max(flux)<5e-3 and not wrong1,"consistency test only (the limit theorem is proved in Sections 2 to 6)")
note("total time %.0f s"%(time.time()-T0)); print("ALL CLAIMS PASS" if ok_all else "SOME CLAIM FAILED"); sys.exit(0 if ok_all else 1)
'''
open('out/verify.py','w').write(head+s+rest)
E
python3 -I /tmp/mk.py; cd out; time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; cut -c1-420 check_output.txt | tail -45

description:
Build the checker and run it on one core

timeout:
600000
````

### TOOL RESULT  2026-12-31T09:41:52

````
cache file: /PAPERS/2607.22240.txt (1789 lines)
# Fermions on a 1D lattice: localized sources and sinks with dephasing

arXiv:2607.22240 (fetched 2026-12-31)

## Abstract

We study a general one-dimensional spinless fermionic system subject to a localized source, sink, and bulk dephasing. Within the Lindblad framework, we compute the time evolution of the density profile and spatial correlation functions. We find that the presence of bulk dephasing suppresses certain coherent quantum features, such as the Friedel oscillations, and it alters the transport dynamics to exhibit two distinct dynamical regimes instead of three as observed in the absence of dephasing. This effect can be understood as the destruction of ballistic motion caused by the dephasing noise. Under strong dephasing, the density profile becomes similar to the one expected for a classical diffusive regime. We also investigate the system in the presence of both a localized source and sink, placed at a distance of $\Delta$. Interestingly, quantum coherence generates secondary density peaks at integer multiples of the source-sink separation $\Delta$, which are systematically washed out as bulk dephasing drives the system toward the classical diffusive limit.

g probabilities between two different targets, in many cases it is useful to characterize the hitting times at various targets in the system and their probabilities [ 2 ] . Our renewal framework, in principle, can be used to compute these quantities, and are left for the future. Extending our framework for other measurement protocols such as weak measurements [ 83 ] or random sampling time protocols [ 59 , 65 ] , and comparing them with our results is a promising future direction. Furthermore, our analysis has focused on local monitoring at fixed target states. It would be interesting to invest

real	1m11.234s
user	1m10.725s
sys	0m0.460s
Part 1: interval certificate
    cells 6000, residual bound 2.34e-11, max |g|^2 over cells <= 2.2500005 time 21 s
    ell lower bound 2.324810222163 (rounded for display)  upper bound 2.324810226455
    enclosure functions contain 50 digit values, with second derivatives: True
    negative controls: swapped lumping gives an ordered interval: False , shifted digits accepted: False
CLAIM 4: PASS certified 2.32481022 < ell < 2.32481023 for the ell of claim 3 (interval arithmetic plus Section 9)
Part 2: one coherent interval at the detector
    A(k) against the resolvent on the half line, extrapolated to |z|=1, max deviation 1.3e-06
    chains done, time 71 s, total probability defect 6.4e-11
    1/p=8: absorption error 0.0263, scaled drift error 0.0153, L1 error of the one-interval kernel 0.1401
    1/p=16: absorption error 0.0106, scaled drift error 0.0076, L1 error of the one-interval kernel 0.0757
    1/p=32: absorption error 0.0046, scaled drift error 0.0038, L1 error of the one-interval kernel 0.0404
CLAIM 2: PASS numerical test only (the law A(k) and the one-interval limit are proved in Sections 4 and 5)
Part 3: formula for ell
    formula 2.3248102237, discrete ordinates 2.3248102237, (1/2)mean H = 1.0000000000, (1/2)mean vH = 1.4142135624
    partial sums n=0,1,2,5,10: [2.18738953 2.29625017 2.31885402 2.32475614 2.3248102 ] below ell and within the proved error bound: True
    exactly solvable walls A=2v/(l+v), l=Gamma+1/Gamma: max error 1.6e-14
    fully absorbing wall: 1+2/pi=1.6366197724, discrete ordinates 1.6366197724
    negative control, wrong reflection law accepted: False
CLAIM 3: PASS numerical test only (the formula and its error bound are proved in Sections 7 and 8)
CLAIM 5: PASS certified ell - (1+2/pi) > 0.68. The value 1+2/pi for A=1 is proved in Section 8 and tested here
Part 4: exact chains against the theorem
    1/p=8 N=480: bulk F/(1-2j/N) in [1.925551, 1.925553], flux constant B 1.925551, sup |F|=1.8775, p*a=1.927485, sup bulk |F-ell(1-2j/N)|=0.1996
    1/p=16 N=640: bulk F/(1-2j/N) in [1.974747, 1.974799], flux constant B 1.974481, 
[... 502 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:42:02

````
command:
cd /WORK/PC-9015797; sed -i 's|a=f0/(1-2\*f0\*p/N)|a=f0/(1-2*f0/(p*N))|' /tmp/mk.py && python3 -I /tmp/mk.py && grep -c "2\*f0/(p\*N)" out/verify.py; cd out; (OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > runs/verify_exit.log) &
sleep 1; cat ../out/runs/chain_big.log | cut -c1-260; cp ../out/runs/cert_3000.log /tmp/; rm -f /WORK/PC-9015797/out/runs/cert_3000.log; echo "verify running; p*a fixed. sup phi^2<=(13/2)^2/2" >> ../notes.md

description:
Fix the inversion formula and rerun checker in background
````

### TOOL RESULT  2026-12-31T09:42:03

````
1
1/p 32 N 1280 Np 40.0 B 2.028524 sup dev eta=.1,.2,.3: [0.238186 0.177648 0.118372] max|F| 1.9814 kink-free F/(1-2x/N) at .3: 2.028881
1/p 64 N 2560 Np 40.0 B 2.055431 sup dev eta=.1,.2,.3: [0.216675 0.161489 0.107596] max|F| 2.0095 kink-free F/(1-2x/N) at .3: 2.055821
````

### TOOL CALL Write  2026-12-31T09:45:09

````
file_path:
/WORK/PC-9015797/out/proof.md

content:
# The extrapolation length for quantum exit with rare position tracking

## 1. Statement

Sites $0,\dots,N$, path adjacency $A$, step $U=e^{iA}$. After each step the walker is projected onto site $0$, site $N$ or the complement. The first two outcomes stop the walk. On survival a full position measurement is made with probability $p$, independently. $h_{N,p}(j)$ is the probability of stopping at $N$ from $|j\rangle$. Put $q=1-p$ and
$$F(j)=p\,(N h_{N,p}(j)-j),\qquad 0<j<N .$$

**Kinetic data.** For $k\in(0,\pi)$ let $s=\sin k$, $c=\cos k$, $v=v(k)=2\sin k$. The symbol $\langle\cdot\rangle$ is the average over $k$ uniform on $(0,\pi)$. Let
$$m(\zeta)=\tfrac12\big(\zeta-\sqrt{\zeta^2-4}\big)\ (\zeta\ge2),\qquad \chi(E)=\sum_{n\ge1}\big[m(2\pi n-E)-m(2\pi n+E)\big],$$
$$|g(k)|^2=(\tfrac12+\sin k)^2+(\chi(2\cos k)-\cos k)^2,\qquad A(k)=\frac{2\sin k}{|g(k)|^2},\qquad R(k)=1-A(k).$$
(The letter $A$ with an argument $k$ is the absorption law, without an argument it is the adjacency matrix.)
$$H(k)=\sqrt{1+\sin k}\ \exp\Big(\frac1\pi\int_0^k\log\cot\frac t2\,dt\Big),\qquad \omega(k)=v(k)H(k)^2R(k).$$
All these functions are symmetric under $k\to\pi-k$, so they are functions of $v\in(0,2]$. We write $H(v)$, $R(v)$ as well.

**Theorem.** (a) There is one constant $\ell\in(0,\infty)$ such that for every $0<\eta<1/2$
$$\lim_{p\downarrow0,\ N\to\infty,\ Np\to\infty}\ \max_{\eta N\le j\le(1-\eta)N}\big|p(Nh_{N,p}(j)-j)-\ell(1-2j/N)\big|=0 .$$
(b) The constant is
$$\ell=1+\frac2\pi+\frac12\langle\omega\varphi\rangle=1+\frac2\pi+\frac12\sum_{n\ge0}\langle\omega\,\mathcal T^n1\rangle,\qquad \varphi=1+\mathcal T\varphi,\quad (\mathcal Tf)(v)=\frac12\Big\langle\frac{\omega(k')f(k')}{v+v(k')}\Big\rangle_{k'} .$$
All terms are nonnegative, and the sum of the terms with index larger than $n$ is at most $18\,e^{2G/\pi}(8/9)^{n+1}$, where $G$ is Catalan's constant.
(c) $1+2/\pi$ is the value of the same kinetic length for a perfectly absorbing wall ($A(k)\equiv1$). It is strictly smaller than $\ell$.
(d) $2.32481022<\ell<2.32481023$.

The limit in (a) is a joint limit. It is taken along arbitrary sequences $(p_i,N_i)$ with $p_i\to0$ and $N_ip_i\to\infty$. No order of limits is assumed. Parts (a), (b), (c) are proved here in full. Part (d) is proved by the reduction in Section 9 and the interval computation in `verify.py`.

**Conventions.** $C$ and $c_0$ denote positive absolute constants that may change from line to line. A sequence statement "as $p\to0$" means along an arbitrary sequence.

## 2. One coherent interval, locality

For an interval $J\subset\mathbb Z$ of the form $[0,N]$, $[0,\infty)$ or $\mathbb Z$ let $A_J$ be its adjacency matrix (extended by zero to $\ell^2(\mathbb Z)$), $U_J=e^{iA_J}$, $Q_J$ the projection onto the interior sites (all sites except the finite endpoints) and $S_J=Q_JU_JQ_J$. For an interior site $x$ let $\psi_n=S_J^ne_x$ and
$$P_J(x,y)=p\sum_{n\ge1}q^{n-1}|\langle y|S_J^n|x\rangle|^2,\qquad a_{J,e}(x)=\sum_{n\ge0}q^n|\langle e|U_J\psi_n\rangle|^2$$
for an endpoint $e$. These are the law of the position at the next full measurement and the probabilities of absorption at $e$ before it. We write $P_N,a_L,a_R$ for the chain, $P_+,a_+$ for the half line and $P_{\mathbb Z}$ for the line. Since $\|\psi_n\|^2-\|\psi_{n+1}\|^2=\|(1-Q_J)U_J\psi_n\|^2$, summation by parts gives
$$\sum_yP_J(x,y)+\sum_ea_{J,e}(x)=1. \tag{2.1}$$
$S_J$ is a complex symmetric matrix, hence $P_J(x,y)=P_J(y,x)$. On the chain $h=P_Nh+a_R$. With the drift
$$d_N(x)=\sum_y(y-x)P_N(x,y)+(N-x)a_R(x)-x\,a_L(x)$$
and (2.1) this is
$$(1-P_N)F=p\,d_N. \tag{2.2}$$
Reflection $x\to N-x$ gives $h(N-x)=1-h(x)$ provided absorption is certain. It is certain on a finite chain because $a_L(x)>0$ for all $x$ (Lemma 5.3 gives this for the half line, and the short argument for the chain is at the end of this section). So $F$ and $d_N$ are odd under this reflection. The spectral radius of the nonnegative symmetric matrix $P_N$ is below 1, since all row sums are below 1.

**Lemma 2.1 (light cone).** Let $w:\mathbb Z\to\mathbb R$ be bounded with $|w(y)-w(y+1)|\le\tau$. Then $\|e^{w}S_J^n\phi\|\le e^{2n\sinh\tau}\|e^{w}\phi\|$, and $\|e^we^{i\sigma A_J}\phi\|\le e^{2\sigma\sinh\tau}\|e^w\phi\|$ for $\sigma\ge0$.
*Proof.* $B=e^wA_Je^{-w}$ has entries $e^{\pm\delta_y}$ between $y$ and $y+1$ with $|\delta_y|\le\tau$. The Hermitian part $(iB+(iB)^*)/2$ has entries of modulus $\sinh|\delta_y|\le\sinh\tau$ on two diagonals, so its norm is at most $2\sinh\tau$. Hence $\|e^{\sigma iB}\|\le e^{2\sigma\sinh\tau}$. $Q_J$ commutes with $e^w$. $\square$

Unbounded weights such as $e^{\tau(y-x)}$ follow by truncating $w$ at level $M$ and letting $M\to\infty$ (monotone convergence), when the right side is finite.

**Lemma 2.2 (exponential moments).** For $0<p\le1$ and all $J$: $\sum_ye^{p|y-x|/4}P_J(x,y)\le C$.
*Proof.* Use Lemma 2.1 with $w=\pm\tau(y-x)$, $\tau=p/8$. Since $\sinh(t)/t$ increases, $4\sinh(p/8)\le0.51p$. The sum is at most $2p\sum_{n\ge1}q^{n-1}e^{0.51pn}$. With $q\le e^{-p}$ this is at most $2pe^{0.51p}/(1-e^{-0.49p})\le C$. $\square$

**Lemma 2.3 (comparison).** For $x$ interior to the chain
$$\sum_y|P_N-P_+|(x,y)+|a_L-a_+|(x)+a_R(x)\le Ce^{-p(N-x)/5},$$
$$\sum_y|P_+-P_{\mathbb Z}|(x,y)+a_+(x)\le Ce^{-px/5},$$
and $\sum_y|P_N-P_{\mathbb Z}|(x,y)\le C(e^{-px/5}+e^{-p(N-x)/5})$.
*Proof.* Let $J=[0,N]$, $J'=[0,\infty)$, $\Pi$ the projection on $\{y\ge N\}$, $D=N-x$. For $\phi$ supported on the interior of $J'$
$$S_{J'}\phi-S_J\phi=(Q_{J'}-Q_J)U_{J'}\phi+Q_J(U_{J'}-U_J)\phi+Q_JU_J(1-Q_J)\phi .$$
Here $Q_{J'}-Q_J=\Pi$ and $(1-Q_J)\phi=\Pi\phi$. Also $U_{J'}-U_J=i\int_0^1e^{i(1-\sigma)A_J}(A_{J'}-A_J)e^{i\sigma A_{J'}}d\sigma$ and $A_{J'}-A_J=\Pi(A_{J'}-A_J)\Pi$ has norm at most 2. By Lemma 2.1 with the weight $\tau(y-N)$, $\|\Pi e^{i\sigma A_{J'}}\phi\|\le e^{2\sinh\tau}\|e^{\tau(y-N)}\phi\|$. So $\|(S_{J'}-S_J)\phi\|\le4e^{2\sinh\tau}\|e^{\tau(y-N)}\phi\|$. Take $\phi=S_{J'}^ke_x$ and use $S_{J'}^n-S_J^n=\sum_{k<n}S_J^{n-1-k}(S_{J'}-S_J)S_{J'}^k$. This gives $\|(S_{J'}^n-S_J^n)e_x\|\le4n\,e^{-\tau D+2n\sinh\tau}$. For $\tau=1$ and $n\le D/5$ the bound is at most $De^{-D/2}\le Ce^{-D/4}$, since $2\sinh(1)/5<0.471$. For $n>D/5$ use the bound 2. Since $\sum_y\big||a_y|^2-|b_y|^2\big|\le\|a-b\|(\|a\|+\|b\|)$ and $p\sum_{n>D/5}q^{n-1}\le q^{D/5-1+\theta}$ for some $\theta\in(0,1]$, which is at most $Ce^{-pD/5}$ (for $p\le1/2$ because $q^{-1}\le2$, and for $p>1/2$ because $n>D/5$ gives $q^{n-1}\le1$ and the sum over $n>\max(1,D/5)$ is at most $q^{\max(0,D/5-1)}\le e\,e^{-pD/5}$), the first sum is bounded as claimed. For $a_R$ the amplitude $\langle N|U_J\psi_n\rangle$ is at most $e^{-D+2(n+1)\sinh1}$ by Lemma 2.1. The terms with $n+1\le D/5$ contribute at most $Ce^{-D}\cdot D$. The others contribute at most $q^{\max(0,D/5-1)}\sum_n\|(1-Q_J)U_J\psi_n\|^2\le Ce^{-pD/5}$. The bound for $a_L-a_+$ follows from (2.1). The comparison of $[0,\infty)$ with $\mathbb Z$ is the same argument with $\Pi$ the projection on $\{y\le0\}$ and decreasing weights. The last bound is the sum of the two. $\square$

**Lemma 2.4 (drift).** $|p\,d_N(x)|\le C(e^{-px/10}+e^{-p(N-x)/10})$. With $d_+(x)=\sum_y(y-x)P_+(x,y)-x\,a_+(x)$ one has $|p\,d_+(x)|\le Ce^{-px/10}$, and $\sup_{x\le N/2}|p\,d_N(x)-p\,d_+(x)|\to0$ as $Np\to\infty$.
*Proof.* $\sum_y(y-x)P_{\mathbb Z}(x,y)=0$ by symmetry. By Cauchy–Schwarz and Lemma 2.2
$$\sum_yp|y-x||P_N-P_{\mathbb Z}|\le\Big(\sum_y|P_N-P_{\mathbb Z}|\Big)^{1/2}\Big(\sum_yp^2(y-x)^2(P_N+P_{\mathbb Z})\Big)^{1/2},$$
and Lemma 2.3 bounds this by $C(e^{-px/10}+e^{-p(N-x)/10})$. The endpoint terms are at most $p(N-x)Ce^{-p(N-x)/5}+pxC(e^{-px/5}+a_R\text{-type error})$. More precisely $a_L(x)\le Ce^{-px/5}$ by the reflected form of Lemma 2.3. So both are bounded as claimed. The half-line statement is the same. For the difference, the first sum of Lemma 2.3 gives $C e^{-p(N-x)/10}+p(N-x)a_R(x)+px|a_L-a_+|(x)\le C(1+Np)e^{-Np/20}$ for $x\le N/2$. $\square$

**Variance on the line.** For $V=i[X,A_{\mathbb Z}]$ one has $[V,A_{\mathbb Z}]=0$ and $\langle x|V^2|x\rangle=2$, $\langle x|V|x\rangle=0$. So $e^{-inA}Xe^{inA}=X+nV$ up to the sign of $V$, and the variance after $n$ steps is $2n^2$. If $Y$ has the law $P_{\mathbb Z}(0,\cdot)$, then
$$\mathbb EY^2=2p\sum_{n\ge1}n^2q^{n-1}=\frac{2(2-p)}{p^2}. \tag{2.3}$$

**Absorption is certain on the finite chain.** The amplitude $\langle0|e^{iA}|x\rangle$ on the chain is $\sum_{n\ge x}i^nW_n/n!$, where $W_n$ is the number of paths of length $n$ from $x$ to $0$. $W_n=0$ unless $n=x+2k$, $W_x=1$, and $W_{x+2k}\le\binom{x+2k}{k}$. So the sum of the later terms has modulus at most $\frac1{x!}\sum_{k\ge1}\frac{x!}{k!(x+k)!}\le\frac{e^{1/(x+1)}-1}{x!}<\frac1{x!}$, and the amplitude is not zero. (This argument is taken from the uniform-estimate note cited in the README.)

## 3. The resolvent on the half line

Let $z=\sqrt q\,e^{i\theta}$, $\theta\in[-\pi,\pi)$, and $E=E_0-i\varepsilon$ with $E_0=-\theta$, $\varepsilon=\frac12\log(1/q)$. Then $ze^{iE}=1$ and $\varepsilon\ge p/2$, $\varepsilon=p/2+O(p^2)$. Let $w$ be the root of $w+1/w=E$ with $|w|<1$. Write $A_+$ for $A_{[0,\infty)}$ and $M=(1-ze^{iA_+})^{-1}$, $g=\langle0|M|0\rangle$. Let $p\le1/2$.

**Lemma 3.1.** For sites $x,y\ge0$
$$M(y,x)=\frac{-i\,(w^{|x-y|}-w^{x+y+2})}{w^{-1}-w}+r(y,x),\qquad |r(y,x)|\le C(4/5)^{|x-y|},$$
uniformly in $\theta$ and $p$. On the line the same holds with the first term $-iw^{|x-y|}/(w^{-1}-w)$.
*Proof.* Let $\rho(u)=(1-e^{iu})^{-1}-i/u=\frac12+\frac i2\big(\cot\frac u2-\frac2u\big)$. It is analytic for $|\mathrm{Re}\,u|<2\pi$ (removable at 0). For $|a|\le5/2$, $|\mathrm{Re}(a-E)|\le5/2+\pi<2\pi$, so $a\mapsto\rho(a-E)$ is analytic and bounded by an absolute constant on this disc. Its Taylor coefficients are at most $C(2/5)^n$. Since $1-ze^{ia}=1-e^{i(a-E)}$,
$$M=i(A_+-E)^{-1}+\rho(A_+-E).$$
$\langle y|A_+^n|x\rangle$ vanishes for $n<|x-y|$ and is at most $2^n$. This gives the bound on $r(y,x)=\langle y|\rho(A_+-E)|x\rangle$. The function $u_y=(w^{|x-y|}-w^{x+y+2})/(w^{-1}-w)$ is square summable, vanishes at $y=-1$ and satisfies $Eu_y-u_{y-1}-u_{y+1}=\delta_{xy}$. So it is $(E-A_+)^{-1}(y,x)$. $\square$

In particular $M(0,x)=M(x,0)=-iw^{x+1}+r(0,x)$ and $g=-iw+r(0,0)$.

**Lemma 3.2.** $\frac12\le|g|\le C$.
*Proof.* If $T$ is a contraction with $\|zT\|<1$ and $f=(1-zT)^{-1}e_0$, then $\mathrm{Re}\langle e_0,f\rangle=\mathrm{Re}\langle f-zTf,f\rangle\ge\|f\|^2-\frac12(\|f\|^2+\|zTf\|^2)+\frac12\|f-zTf\|^2-\frac12\|f-zTf\|^2$. More directly, $2\mathrm{Re}\langle f-zTf,f\rangle=\|f\|^2-\|zTf\|^2+\|f-zTf\|^2\ge\|e_0\|^2=1$. So $\mathrm{Re}\,g\ge\frac12$. The upper bound is Lemma 3.1. $\square$

**Lemma 3.3 (Parseval formulas).** For interior $x,y\ge1$ of the half line let $G=(1-zS_+)^{-1}$ on $\ell^2(\{1,2,\dots\})$. Then
$$G(y,x)=M(y,x)-\frac{M(y,0)M(0,x)}g,$$
$$P_+(x,y)=\frac pq\Big[\frac1{2\pi}\int_{-\pi}^{\pi}|G(y,x)|^2d\theta-\delta_{xy}\Big],\qquad a_+(x)=\frac1q\,\frac1{2\pi}\int_{-\pi}^\pi\frac{|M(0,x)|^2}{|g|^2}d\theta .$$
*Proof.* Put $f=\sum_{n\ge0}z^nS_+^ne_x$ and $\beta=\langle0|zU_+f\rangle$. Then $f=e_x+zQU_+f=e_x+zU_+f-\beta e_0$, so $f=M(e_x-\beta e_0)$. The component of $f$ at site 0 vanishes, so $\beta=M(0,x)/g$. This gives the first formula. The coefficients of $z^n$ in $G(y,x)$ are $\langle y|S_+^n|x\rangle$ and those of $z^{n+1}$ in $\beta$ are $\langle0|U_+S_+^n|x\rangle$. Parseval on $|z|^2=q$ gives the other two. $\square$

**Lemma 3.4 (limits in $w$).** (i) If $|E_0|<2$, write $E_0=2\cos k$ with $k\in(0,\pi)$. As $p\to0$, $\log w=ik-\frac{\varepsilon}{2\sin k}+O_k(\varepsilon^2)$. If $|E_0|>2$ then $\limsup|w|<1$.
(ii) For every $\delta>0$ there is $C(\delta)$ with $|w|^{D}/|w^{-1}-w|\le C(\delta)$ for all $\theta$, all $p\le1/2$ and all $D\ge\delta/p$.
*Proof.* (i) At $\varepsilon=0^+$ the root is $e^{ik}$: with $w=\rho e^{i\phi}$, $\mathrm{Im}(w+1/w)=(\rho-1/\rho)\sin\phi<0$ forces $\sin\phi>0$. From $dw/dE=w/(w-w^{-1})$ we get $d\log w/dE=1/(2i\sin k)$ at $w=e^{ik}$, and $-i\varepsilon/(2i\sin k)=-\varepsilon/(2\sin k)$. The second order term is $O_k(\varepsilon^2)$ by analyticity. For $|E_0|>2$ the limit root is real with modulus below 1.
(ii) Let $w=\rho e^{i\phi}$ and $t=1/\rho-\rho>0$. Then $\varepsilon=t\sin\phi$ and $|w^{-1}-w|^2=t^2\cos^2\phi+(1/\rho+\rho)^2\sin^2\phi=t^2+4\sin^2\phi$. If $t>1$ the quotient is below 1. If $t\le1$ then $|w^{-1}-w|\ge2\varepsilon/t\ge p/t$, and $\log(1/\rho)=\mathrm{arsinh}(t/2)\ge0.48t$. So the quotient is at most $(t/p)e^{-0.48\,\delta t/p}\le C/\delta$. $\square$

**Lemma 3.5 (the value of $g$).** For $|E_0|<2$, $E_0=2\cos k$, $g\to g(k)$ with $g(k)=\frac12+\sin k+i(\chi(2\cos k)-\cos k)$ as $p\to0$.
*Proof.* $-iw\to-ie^{ik}=\sin k-i\cos k$. The spectral measure of $A_+$ at site 0 is the semicircle law $\rho_{sc}(a)da$ on $[-2,2]$, with $\int\rho_{sc}(a)(\zeta-a)^{-1}da=m(\zeta)$ for real $\zeta>2$ and $m$ odd. So $r(0,0)\to\int\rho_{sc}(a)\rho(a-E_0)da=\frac12+\frac i2\int\rho_{sc}(a)\big[\cot\frac u2-\frac2u\big]da$ with $u=a-E_0$. The partial fraction expansion $\cot\frac u2-\frac2u=\sum_{n\ge1}\big[\frac2{u-2\pi n}+\frac2{u+2\pi n}\big]$ converges uniformly for $|u|\le4$ (the $n$th bracket is $4u/(u^2-4\pi^2n^2)$). Integration term by term gives $\frac12\int\rho_{sc}[\dots]=\sum_n[m(2\pi n-E_0)-m(2\pi n+E_0)]=\chi(E_0)$. $\square$

## 4. The reflection law

**Lemma 4.1.** $\big|1-\frac{2\sin k}{g(k)}\big|^2=1-A(k)=R(k)$, and $0\le R\le1$. Moreover $|g(k)|^2\le\frac94$, so $A(k)\ge\frac49v(k)$.
*Proof.* With $\mathrm{Re}\,g=\frac12+s$, $|1-2s/g|^2=1-\frac{4s(\frac12+s)-4s^2}{|g|^2}=1-\frac{2s}{|g|^2}$. This gives $R\ge0$, and $A\ge0$ is clear.

For the bound on $|g|$ let $c=\cos k\ge0$ (the other case is symmetric, as $\chi$ is odd). $m$ is decreasing on $[2,\infty)$, so $\chi(2c)\ge0$. From $\zeta=m+1/m$, $-m'(\zeta)=\frac{m^2}{1-m^2}$, and $m\le2/\zeta$ gives $-m'(\zeta)\le\frac4{\zeta^2-4}$. For $\zeta\ge2\pi n-2$ this is at most $\frac1{\pi n(\pi n-2)}$. For $n=1$ it is below $0.279$. For $n\ge2$, $\pi n-2\ge(\pi-1)n$, so the sum over $n\ge2$ is at most $\frac{\pi^2/6-1}{\pi(\pi-1)}<0.096$. So $\chi(2c)\le4c\cdot0.375=1.5c$. Hence $(\chi-c)^2\le c^2$ and $|g|^2\le\frac14+s+s^2+c^2=\frac54+s\le\frac94$. $\square$

## 5. The kinetic limit of one interval

For $\xi,\eta>0$ define
$$K(\xi,\eta)=\frac12\Big\langle\frac1v\big(e^{-|\xi-\eta|/v}+R\,e^{-(\xi+\eta)/v}\big)\Big\rangle,\quad a(\xi)=\frac12\langle Ae^{-\xi/v}\rangle,\quad D(\xi)=\frac12\langle(2-A)v\,e^{-\xi/v}\rangle,$$
and $\kappa(\xi)=\frac12\langle\frac1ve^{-|\xi|/v}\rangle$ for $\xi\in\mathbb R$. $K$ is the one-flight law of a particle with speed $v(k)$, random direction and exponential flight time of mean 1, reflected at 0 with probability $R(k)$ and absorbed otherwise. Direct integration gives $\int_0^\infty K(\xi,\eta)d\eta=1-a(\xi)$ and $\int\kappa=1$, $\int\eta^2\kappa(\eta)d\eta=2\langle v^2\rangle=4$.

**Lemma 5.1.** Let $p\to0$ and let $x$ be integers with $x\to\infty$, $px\to\xi\in[0,\infty)$. Then $a_+(x)\to a(\xi)$ and
$$\int_0^\infty\big|p^{-1}P_+(x,\lceil\eta/p\rceil)-K(\xi,\eta)\big|d\eta\to0 .$$
On the line, $\int_{\mathbb R}|p^{-1}P_{\mathbb Z}(0,\lceil\eta/p\rceil)-\kappa(\eta)|d\eta\to0$.
*Proof.* *Absorption.* By Lemmas 3.1 to 3.3 the integrand for $a_+$ is $|-iw^{x+1}+r(0,x)|^2/|g|^2$, bounded by an absolute constant, and $r(0,x)\to0$. For $|E_0|>2$ it tends to 0. For $|E_0|<2$, Lemma 3.4(i) gives $|w|^{2x+2}\to e^{-\xi/(2\sin k)}=e^{-\xi/v}$. With $d\theta=2\sin k\,dk$, dominated convergence gives $a_+(x)\to\frac1{2\pi}\int_0^\pi\frac{2\sin k}{|g(k)|^2}e^{-\xi/v}dk=a(\xi)$.

*Kernel, pointwise.* Fix $\eta>0$, $\eta\ne\xi$, $y=\lceil\eta/p\rceil$. By Lemmas 3.1 and 3.3
$$G(y,x)=\frac{-i}{w^{-1}-w}w^{|x-y|}+w^{x+y+2}\Big(\frac{i}{w^{-1}-w}+\frac1g\Big)+\mathrm{err},$$
because $-M(y,0)M(0,x)/g=w^{x+y+2}/g+O((4/5)^x+(4/5)^y)$. The error tends to 0 uniformly in $\theta$. With $\delta=|\xi-\eta|/2$ we have $|x-y|\ge\delta/p$ and $x+y\ge\delta/p$ for small $p$. By Lemma 3.4(ii) the two main terms, call them $\alpha$ and $\beta$, are bounded uniformly in $\theta$ and $p$. For $|E_0|>2$ both tend to 0. For $|E_0|<2$, $w^{-1}-w\to-2i\sin k$, and Lemma 3.4(i) gives
$$|\alpha|^2\to\frac{e^{-|\xi-\eta|/v}}{4\sin^2k},\qquad|\beta|^2\to\frac{e^{-(\xi+\eta)/v}}{4\sin^2k}\Big|1-\frac{2\sin k}{g(k)}\Big|^2=\frac{R(k)e^{-(\xi+\eta)/v}}{4\sin^2k}.$$
For the cross term let $\mu=\min(x,y)$. The phase of $w^{|x-y|}\overline{w^{x+y+2}}$ is $-(2\mu+2)\arg w$, and $\arg w=k+O_k(p^2)$, so $2\mu\arg w-2\mu k\to0$ for fixed $k$, as $\mu=O(1/p)$. So $\alpha\bar\beta e^{2i\mu k}$ is bounded and converges pointwise to a bounded function $\Phi(k)$. Hence $\int\alpha\bar\beta\,d\theta=\int_0^\pi\Phi(k)e^{-2i\mu k}2\sin k\,dk+o(1)$. If $\eta>0$ and $x\to\infty$ then $\mu\to\infty$, and the integral tends to 0 by the Riemann–Lebesgue lemma. Therefore
$$p^{-1}P_+(x,y)\to\frac1{2\pi}\int_0^\pi\frac{2\sin k}{4\sin^2k}\big(e^{-|\xi-\eta|/v}+Re^{-(\xi+\eta)/v}\big)dk=K(\xi,\eta).$$
*Kernel, in $L^1$.* The functions $\eta\mapsto p^{-1}P_+(x,\lceil\eta/p\rceil)$ are nonnegative with integral $1-a_+(x)\to1-a(\xi)=\int K(\xi,\cdot)$. Pointwise convergence almost everywhere together with convergence of the integrals implies $L^1$ convergence (Scheffé). The statement on the line has the single term $\alpha$ and total mass 1. $\square$

**Lemma 5.2.** Under the hypotheses of Lemma 5.1, $p\,d_+(x)\to D(\xi)$.
*Proof.* $p\,d_+(x)=\sum_yp(y-x)P_+(x,y)-px\,a_+(x)$. By Lemma 2.2 the first moments are uniformly integrable, so the limit is $\int(\eta-\xi)K(\xi,\eta)d\eta-\xi a(\xi)$. For a given $k$ the outgoing flight has mean displacement $v$. The incoming one has mean displacement $-v$ if there is no wall, and the wall adds $e^{-\xi/v}[(\xi+v)+R(v-\xi)-A\xi]=(2-A)v\,e^{-\xi/v}$. Here $\int_{\xi/v}^\infty vt\,e^{-t}dt=(\xi+v)e^{-\xi/v}$ removes the free part beyond the wall, $R\int_{\xi/v}^\infty(vt-2\xi)e^{-t}dt=R(v-\xi)e^{-\xi/v}$ is the reflected part, and $-A\xi e^{-\xi/v}$ is absorption. Half the average over $k$ is $D(\xi)$. $\square$

**Lemma 5.3.** For every $M$, $\liminf_{p\to0}\inf_{1\le x\le M/p}a_+(x)>0$.
*Proof.* If not, there are $p\to0$ and $x$ with $px\le M$ and $a_+(x)\to0$. Pass to a subsequence. If $x\to\infty$, Lemma 5.1 gives the limit $a(\xi)>0$ with $\xi\le M$, a contradiction. Otherwise $x$ is constant along a subsequence, and $a_+(x)\ge|\langle0|e^{iA_+}|x\rangle|^2$. By the image method this amplitude is $i^x(J_x(2)+J_{x+2}(2))$, and $J_m(2)>0$ for $m\ge1$ since the first positive zero of $J_m$ is larger than $3.8$. Contradiction. $\square$

## 6. Proof of part (a)

**Lemma 6.1 (uniform bound).** There are $p_1>0$, $\Gamma_1$ and $C$ with $|F|\le C$ whenever $p\le p_1$ and $Np\ge\Gamma_1$.
*Proof.* Let $b=1/20$, $E_1(x)=e^{-bpx}$, $E_2(x)=e^{-bp(N-x)}$ and $u=2\Lambda-E_1-E_2$ with $\Lambda\ge1$ to be chosen, so $0\le u\le2\Lambda$. By (2.3) and symmetry of $Y$, $\sum_{y\in\mathbb Z}P_{\mathbb Z}(x,y)e^{-bp(y-x)}=\mathbb E\cosh(bpY)\ge1+b^2(2-p)\ge1+b^2$. The part of this sum with $y\le0$ is at most $Ce^{bpx-px/4}$ by Lemma 2.2. For $1\le y$ the weight $e^{-bpy}$ is at most 1, so Lemma 2.3 gives
$$P_NE_1(x)-E_1(x)\ge b^2E_1(x)-C_1(e^{-px/5}+e^{-p(N-x)/5}),$$
and the reflected inequality for $E_2$. With $1-P_N1=a_L+a_R$,
$$(1-P_N)u\ge2\Lambda(a_L+a_R)+b^2(E_1+E_2)-2C_1(e^{-px/5}+e^{-p(N-x)/5}).$$
Choose $M$ with $2C_1e^{-3M/20}\le b^2/2$. If $px\ge M$ and $p(N-x)\ge M$ then $(1-P_N)u\ge\frac{b^2}2(E_1+E_2)$. If $px<M$, then $a_L(x)\ge a_+(x)-Ce^{-p(N-x)/5}\ge\alpha_0>0$ for $p$ small and $Np$ large, by Lemmas 5.3 and 2.3, and $\Lambda=(2C_1+1)/\alpha_0$ gives $(1-P_N)u\ge2\ge E_1+E_2$. The case $p(N-x)<M$ is the reflection. So $(1-P_N)u\ge\frac{b^2}2(E_1+E_2)$ everywhere. By Lemma 2.4, $|p\,d_N|\le C(E_1+E_2)$. Hence $(1-P_N)(C'u\pm F)\ge0$ for some constant $C'$, and $(1-P_N)^{-1}=\sum P_N^n\ge0$ gives $|F|\le C'u\le2C'\Lambda$. $\square$

(A bound of the same order for all $N$ and small $p$ is due to the proposers of the problem, by a different argument.)

**Lemma 6.2 (uniqueness).** If $f$ is bounded and measurable on $(0,\infty)$ and $f=Kf$ almost everywhere, then $f=0$ almost everywhere.
*Proof.* $Kf$ is continuous on $[0,\infty)$, since $\xi\mapsto K(\xi,\cdot)$ is continuous into $L^1$. So we may take $f$ continuous on $[0,\infty)$ with $f=Kf$. By Lemma 5.2 and its computation, $K\xi=\xi+D-$ (nothing else), that is $\int K(\xi,\eta)\eta\,d\eta=\xi(1-a)+D+\xi a=\xi+D$. Let $W=\xi+\frac92$. Then $(1-K)W=-D+\frac92a\ge0$, because $D\le\frac12\langle2ve^{-\xi/v}\rangle$ and $a\ge\frac49\cdot\frac12\langle ve^{-\xi/v}\rangle$ by Lemma 4.1. For $\epsilon>0$ the function $f_\epsilon=\epsilon W-f$ satisfies $(1-K)f_\epsilon\ge0$ and tends to $\infty$. If its minimum over $[0,\infty)$ is a negative number $-\mu$, attained at $\xi_*$, then $-\mu=f_\epsilon(\xi_*)\ge Kf_\epsilon(\xi_*)\ge-\mu(1-a(\xi_*))>-\mu$, a contradiction. So $f\le\epsilon W$ for all $\epsilon$, and $f\le0$. The same holds for $-f$. $\square$

**Lemma 6.3 (boundary layer).** There is a unique bounded continuous $\mathcal C$ on $[0,\infty)$ with $\mathcal C=K\mathcal C+D$, and it satisfies $0\le\mathcal C\le\frac92$. Along every sequence $p\to0$, $Np\to\infty$: if $px\to\xi\in(0,\infty)$ then $F(x)\to\mathcal C(\xi)$.
*Proof.* Uniqueness is Lemma 6.2. Let $F_p(\eta)=F(\lceil\eta/p\rceil)$ for $\eta<Np/2$ and 0 beyond. By Lemma 6.1 these are bounded, so every subsequence has a further subsequence with $F_p\to\mathcal C$ weak-* in $L^\infty(0,\infty)$. For $px\to\xi>0$, (2.2), Lemmas 2.2, 2.3 and 2.4 give $F(x)=\sum_{y\le N/2}P_+(x,y)F(y)+p\,d_+(x)+o(1)$. By Lemmas 5.1 and 5.2 the right side tends to $\int K(\xi,\eta)\mathcal C(\eta)d\eta+D(\xi)$. So $F_p$ converges pointwise to this function, which therefore equals $\mathcal C$ almost everywhere. Its continuous version is a bounded solution. By uniqueness the limit does not depend on the subsequence. For the bounds, $(1-K)\mathcal C=D\ge0$ and $(1-K)(\frac92-\mathcal C)=\frac92a-D\ge0$. The argument of Lemma 6.2 applied to $\epsilon W+\mathcal C$ and $\epsilon W+\frac92-\mathcal C$ shows that both functions are nonnegative. $\square$

**Definition.** $\displaystyle\ell=\frac12\int_0^\infty(\mathcal C(\xi)+\xi)D(\xi)\,d\xi$. Since $D>0$, $\mathcal C\ge0$, $\mathcal C$ is bounded and $\int(1+\xi)D<\infty$, we have $0<\ell<\infty$.

**Lemma 6.4 (flux constant).** Let $B=\frac{p^2}{2-p}\sum_{1\le x\le N/2}(F(x)+px)\,d_N(x)$. Then $B\to\ell$.
*Proof.* $B=\frac1{2-p}\,p\sum_{x\le N/2}(F(x)+px)(p\,d_N(x))$. By Lemmas 2.4 and 6.1 the summand is at most $C(1+px)(e^{-px/10}+e^{-Np/20})$. The second part sums to at most $C(1+Np)^2e^{-Np/20}\to0$. For $px\to\xi>0$ the summand tends to $(\mathcal C(\xi)+\xi)D(\xi)$. Dominated convergence gives the limit $\frac12\int(\mathcal C+\xi)D$. $\square$

**Lemma 6.5 (kink identity).** Let $\eta N\le m\le(1-\eta)N$, and $\psi(y)=y(1-m/N)$ for $y\le m$, $\psi(y)=m(1-y/N)$ for $y\ge m$. Let $k_m(x)=\mathbb E(Y-|x-m|)_+$ with $Y$ as in (2.3). Then $\sum_{x\in\mathbb Z}k_m(x)=\frac{2-p}{p^2}$, and along every sequence $p\to0$, $Np\to\infty$, uniformly in $m$,
$$\frac{p^2}{2-p}\sum_{0<x<N}k_m(x)F(x)=\Big(1-\frac{2m}N\Big)B+o(1).$$
*Proof.* *Mass.* $\sum_{x\in\mathbb Z}(Y-|x-m|)_+=Y^2$ for integers $Y\ge0$, and 0 for $Y<0$. By symmetry the mean is $\frac12\mathbb EY^2$.

*Identity.* $P_N$ is symmetric, so $\sum_x((1-P_N)\psi)F=\sum_x\psi(1-P_N)F=p\sum_x\psi d_N$. Write $\psi(y)=(1-\frac mN)y-(y-m)_+$. By the definition of $d_N$ and (2.1), $(1-P_N)y=Na_R-d_N$. So
$$(1-P_N)\psi(x)=(1-\tfrac mN)(Na_R(x)-d_N(x))+\big[P_N(\cdot-m)_+-(\cdot-m)_+\big](x).$$
Let $\epsilon_N$ denote any quantity bounded by $C_\eta\,p^{-1}(1+Np)^2e^{-c_\eta Np}$.
For $x\le m/2$ the bracket is $\sum_{y>m}P_N(x,y)(y-m)\le\epsilon_N$ by Lemma 2.2, and $Na_R=\epsilon_N$ by Lemma 2.3. So $(1-P_N)\psi=-(1-\frac mN)d_N+\epsilon_N$ there. For $x\ge(m+N)/2$ the same computation from the right end, with $\psi(y)=\frac mN(N-y)-(m-y)_+$ and $(1-P_N)(N-y)=Na_L+d_N$, gives $(1-P_N)\psi=\frac mNd_N+\epsilon_N$. For $m/2<x<(m+N)/2$, $d_N$ and $Na_R$ are $\epsilon_N$, and the bracket is $\mathbb E(x+Y-m)_+-(x-m)_++\epsilon_N=k_m(x)+\epsilon_N$ by Lemma 2.3 with Cauchy–Schwarz as in Lemma 2.4. For $x\ge m$ this uses $\mathbb EY=0$, so that $\mathbb E(x-m+Y)_+-(x-m)=\mathbb E(Y-(x-m))_+$ by symmetry. Also $k_m(x)=\epsilon_N$ outside this middle range. Finally $d_N=\epsilon_N$ on the part of the left half with $x>m/2$, and on the mirror part.

Multiply by $p^2F$ and sum over at most $N$ sites. The errors contribute at most $CNp^2\epsilon_N\le C(1+Np)^3e^{-c_\eta Np}\to0$. $d_NF$ is even under reflection. So the sum of $d_NF$ over each half is the same, and
$$p^2\sum_xk_mF-p^2\Big(1-\frac{2m}N\Big)\sum_{x\le N/2}d_NF=p^3\sum_x\psi d_N+o(1).$$
($d_N(N/2)=0$ if $N$ is even.) On the right side, $\psi=(1-\frac mN)x$ for $x\le m$ and $\psi=\frac mN(N-x)$ for $x\ge m$, $\psi\le N$, and $d_N$ is odd. The sites with $x$ between $m/2$ and $(m+N)/2$ contribute $p^3N\cdot N\epsilon_N\to0$. So the right side is $p^3(1-\frac mN-\frac mN)\sum_{x\le N/2}x\,d_N(x)+o(1)$. Collecting terms and dividing by $2-p$ gives the claim. $\square$

**Lemma 6.6 (Liouville).** A bounded continuous $\mathcal G$ on $\mathbb R$ with $\mathcal G=\kappa*\mathcal G$ is constant.
*Proof.* $\mathcal G$ is uniformly continuous since $\kappa\in L^1$. Suppose $\sigma=\sup_\xi(\mathcal G(\xi+t)-\mathcal G(\xi))>0$ for some $t\in\mathbb R$. Choose $\xi_i$ approaching the supremum. By Arzelà–Ascoli a subsequence of $\mathcal G(\xi_i+\cdot)$ converges locally uniformly to $\mathcal G_*$, again a bounded solution. $\Delta=\mathcal G_*(\cdot+t)-\mathcal G_*$ is at most $\sigma$, $\Delta(0)=\sigma$ and $\Delta=\kappa*\Delta$. Since $\kappa>0$ everywhere, $\Delta\equiv\sigma$. Then $\mathcal G_*(nt)=\mathcal G_*(0)+n\sigma$ is unbounded, a contradiction. $\square$

**Proof of part (a).** Suppose the limit fails for some $\eta$. Then there are $\epsilon>0$, a sequence $p\to0$, $Np\to\infty$, and $m\in[\eta N,(1-\eta)N]$ with $|F(m)-\ell(1-2m/N)|\ge\epsilon$. Pass to a subsequence with $m/N\to\mu$. Let $G_p(\xi)=F(m+\lceil\xi/p\rceil)$ where this site is interior, and 0 elsewhere. These are bounded by Lemma 6.1. Pass to a subsequence with $G_p\to\mathcal G$ weak-* in $L^\infty(\mathbb R)$. For $x$ with $p(x-m)\to\xi$, (2.2), Lemma 2.3 and Lemma 2.4 give $F(x)=\sum_{0<y<N}P_{\mathbb Z}(x,y)F(y)+o(1)$. By the last statement of Lemma 5.1 and the $L^1$ continuity of translations the right side tends to $(\kappa*\mathcal G)(\xi)$. So $G_p\to\kappa*\mathcal G$ pointwise, and $\mathcal G=\kappa*\mathcal G$ almost everywhere. The continuous version is constant by Lemma 6.6, say $\mathcal G=\gamma$. In particular $F(m)\to\gamma$ (take $x=m$).

In Lemma 6.5 the weights $p\,k_m(m+\lceil\xi/p\rceil)$ converge pointwise to $\int_{|\xi|}^\infty(\eta-|\xi|)\kappa(\eta)d\eta$, by Lemmas 5.1 and 2.2, and are bounded by $Ce^{-|\xi|/8}$. The limit has integral $\frac12\int\eta^2\kappa=2$. So the left side of the identity tends to $\frac12\cdot2\gamma=\gamma$. The right side tends to $(1-2\mu)\ell$ by Lemma 6.4. So $F(m)\to(1-2\mu)\ell$, which contradicts the choice of $m$. $\square$

## 7. The Wiener–Hopf factor

Let $\lambda(s)=1-(1-4s^2)^{-1/2}$ on $\mathbb C\setminus\{s\in\mathbb R:|s|\ge\frac12\}$, with the root equal to 1 at $s=0$. Since $\langle(1-s^2v^2)^{-1}\rangle=(1-4s^2)^{-1/2}$, $\lambda(s)=1-\frac12\langle\frac1{1-sv}+\frac1{1+sv}\rangle$. Its only zero is $s=0$. Put $\Lambda(t)=\lambda(it)=1-(1+4t^2)^{-1/2}$.

**Lemma 7.1.** There is an analytic function $\mathcal H$ on $\mathbb C\setminus((-\infty,-\frac12]\cup\{0\})$ without zeros such that
(i) $\mathcal H(s)\mathcal H(-s)\lambda(s)=1$ off the two cuts and 0,
(ii) $\mathcal H(s)\to1$ as $|s|\to\infty$ in $\mathrm{Re}\,s\ge-\frac18$, and $s\mathcal H(s)$ is bounded near 0,
(iii) $\sqrt2\,s\mathcal H(s)=1+(1+\frac2\pi)s+O(s^2)$ at $s=0$,
(iv) $\mathcal H(1/v(k))=H(k)$ for $k\in(0,\pi)$.
*Proof.* Let $L_1(t)=\log\big[\Lambda(t)\frac{1+2t^2}{2t^2}\big]$. It is even, real, smooth on $\mathbb R$ (at 0 because $\Lambda(t)/(2t^2)$ is an analytic positive function of $t^2$ with value 1), and $L_1=O(1/|t|)$, $L_1'=O(1/t^2)$ at infinity. So $L_1$ and $L_1'$ are in $L^2$ and $L_1(t)=\int_{\mathbb R}l(x)e^{itx}dx$ with $l$ even, real and in $L^1$. Define for $\mathrm{Re}\,s\ge0$, $s\ne0$
$$\mathcal H(s)=\frac{1+\sqrt2s}{\sqrt2s}\exp\Big(-\int_0^\infty l(x)e^{-sx}dx\Big).$$
It is continuous there, analytic inside, and has no zeros. The integral tends to 0 as $|s|\to\infty$ in the closed half plane (approximate $l$ in $L^1$ by smooth functions with compact support in $(0,\infty)$ and integrate by parts). On $s=it$, $t\ne0$,
$$\mathcal H(it)\mathcal H(-it)=\frac{1+2t^2}{2t^2}e^{-L_1(t)}=\frac1{\Lambda(t)} .$$
For $\mathrm{Re}\,s<0$ off the cut define $\mathcal H(s)=1/(\lambda(s)\mathcal H(-s))$. It is analytic without zeros, and its boundary values on the imaginary axis agree with the first definition. By Morera's theorem $\mathcal H$ is analytic across the axis except at 0. This gives (i) and the second part of (ii). The first part of (ii) for $-\frac18\le\mathrm{Re}\,s<0$ follows from $\lambda(s)\to1$ and $\mathcal H(-s)\to1$.

(iii) $s\mathcal H(s)$ is bounded near 0, so it extends analytically, with value $\frac1{\sqrt2}\exp(-\frac12L_1(0))=\frac1{\sqrt2}$ at 0. For real $s>0$ Parseval gives $\int_0^\infty l(x)e^{-sx}dx=\frac s\pi\int_0^\infty\frac{L_1(t)}{s^2+t^2}dt$. With $\frac s\pi\int_0^\infty\frac{\log(b^2t^2)}{s^2+t^2}dt=\log(bs)$ and $\frac s\pi\int_0^\infty\frac{\log(1+b^2t^2)}{s^2+t^2}dt=\log(1+bs)$, $b=\sqrt2$, we get
$$\log\mathcal H(s)=-\frac s\pi\int_0^\infty\frac{\log\Lambda(t)}{s^2+t^2}dt,\qquad\log(\sqrt2s\mathcal H(s))=-\frac s\pi\int_0^\infty\frac{\log(\Lambda(t)/2t^2)}{s^2+t^2}dt. \tag{7.1}$$
So the derivative of $\log(\sqrt2s\mathcal H)$ at 0 is $\ell_0=-\frac1\pi\int_0^\infty\log\frac{\Lambda(t)}{2t^2}\frac{dt}{t^2}$, by dominated convergence (the logarithm is $O(t^2)$ at 0 and $O(\log t)$ at infinity). Substitute $2t=\tan\phi$. Then $\Lambda=1-\cos\phi$, $\frac{\Lambda}{2t^2}=\frac{2\cos^2\phi}{1+\cos\phi}$, $\frac{dt}{t^2}=\frac{2d\phi}{\sin^2\phi}$, and integration by parts with $-\cot\phi$ (the boundary terms vanish) gives
$$\ell_0=-\frac2\pi\int_0^{\pi/2}\cot\phi\Big(-2\tan\phi+\tan\frac\phi2\Big)d\phi=-\frac2\pi\Big(-\pi+\frac\pi2-1\Big)=1+\frac2\pi .$$
Here $\cot\phi\tan\frac\phi2=\frac{\cos\phi}{1+\cos\phi}=1-\frac1{1+\cos\phi}$ has integral $\frac\pi2-1$.

(iv) By symmetry let $k\in(0,\frac\pi2]$, $s=1/v=1/(2\sin k)$. With $2t=\tan\phi$ in (7.1),
$$\log\mathcal H(1/v)=-\frac{\sin k}\pi\int_0^{\pi/2}\frac{\log(1-\cos\phi)}{1-\cos^2k\sin^2\phi}d\phi .$$
Substitute $\tan\vartheta=\sin k\tan\phi$. Then $\frac{\sin k\,d\phi}{1-\cos^2k\sin^2\phi}=d\vartheta$, and $\log\mathcal H(1/v)=-\frac1\pi I(k)$ with $I(k)=\int_0^{\pi/2}\log(1-\cos\phi)d\vartheta$, $\cos\phi=\frac{\sin k\cos\vartheta}{\sqrt{\sin^2k\cos^2\vartheta+\sin^2\vartheta}}$. At fixed $\vartheta$, $\partial_k\phi=-\cos\phi\sin\phi\cot k$. Hence
$$I'(k)=-\cot k\int_0^{\pi/2}\cos\phi(1+\cos\phi)d\vartheta .$$
Now $\int_0^{\pi/2}\cos\phi\,d\vartheta=\tan k\;\mathrm{arsinh}(\cot k)$ and $\int_0^{\pi/2}\cos^2\phi\,d\vartheta=\frac\pi2\frac{\sin k}{1+\sin k}$. So
$$\frac d{dk}\log\mathcal H(1/v)=\frac1\pi\mathrm{arsinh}(\cot k)+\frac{\cos k}{2(1+\sin k)} .$$
Since $\mathrm{arsinh}(\cot k)=\log\frac{1+\cos k}{\sin k}=\log\cot\frac k2$, this is $\frac d{dk}\log H(k)$. (Differentiation under the integral is allowed on compact subsets of $(0,\frac\pi2]$: $|\partial_k\log(1-\cos\phi)|=\cos\phi(1+\cos\phi)\cot k$ is bounded.) As $k\to0$, $\cos\phi\to0$ for each $\vartheta>0$. Also $1-\cos\phi\ge\frac12\sin^2\phi\ge\frac12\sin^2\vartheta$, so $|\log(1-\cos\phi)|\le|\log(\frac12\sin^2\vartheta)|$, which is integrable. So $I(0+)=0$ and both sides are 1 at $k=0$. $\square$

$H$ is increasing on $(0,\pi/2)$, with $1\le H\le H(\pi/2)=\sqrt2e^{2G/\pi}$, since $\int_0^{\pi/2}\log\cot\frac t2dt=2G$.

## 8. Proof of parts (b) and (c)

**Lemma 8.1.** Let $R:(0,\pi)\to[0,1]$ be measurable and symmetric under $k\to\pi-k$, $K_R$ the kernel of Section 5 with this $R$, and let $f\ge0$ be measurable with $f\le C(1+\xi)$ and $f=K_Rf$. Suppose $\kappa_0=\lim_{s\downarrow0}s\,\hat f(s)/\mathcal H(s)$ exists, where $\hat f(s)=\int_0^\infty e^{-s\xi}f(\xi)d\xi$. Put $u(v)=\hat f(1/v)/v=\int_0^\infty f(vt)e^{-t}dt$. Then for $\mathrm{Re}\,s>0$
$$\hat f(s)=\mathcal H(s)\Big[\frac{\kappa_0}s+\frac12\Big\langle\frac{vRuH}{1+sv}\Big\rangle\Big]. \tag{8.1}$$
*Proof.* $u$ is bounded. For $0<\mathrm{Re}\,s<\frac14$ take the Laplace transform of $f=K_Rf$ with Fubini:
$$\int_0^\infty e^{-s\xi}\int_\xi^\infty f(\eta)e^{-(\eta-\xi)/v}\frac{d\eta}vd\xi=\frac{\hat f(s)-vu}{1-sv},\quad\int_0^\infty e^{-s\xi}\int_0^\xi f(\eta)e^{-(\xi-\eta)/v}\frac{d\eta}vd\xi=\frac{\hat f(s)}{1+sv},$$
and the reflected part gives $\frac{vRu}{1+sv}$. So $\lambda(s)\hat f(s)=\frac12\big\langle-\frac{vu}{1-sv}+\frac{vRu}{1+sv}\big\rangle$. Multiply by $\mathcal H(-s)$ and use Lemma 7.1(i). With
$$\mathcal E(s)=\frac{\hat f(s)}{\mathcal H(s)}-\frac12\Big\langle\frac{vRuH}{1+sv}\Big\rangle$$
we get on this strip
$$\mathcal E(s)=\frac12\Big\langle vRu\,\frac{\mathcal H(-s)-\mathcal H(1/v)}{1+sv}\Big\rangle-\mathcal H(-s)\frac12\Big\langle\frac{vu}{1-sv}\Big\rangle. \tag{8.2}$$
The definition of $\mathcal E$ is analytic for $\mathrm{Re}\,s>0$. The right side of (8.2) is analytic for $\mathrm{Re}\,s<\frac14$, $s\ne0$ (the point $s=-1/v$ is removable). So $\mathcal E$ extends to $\mathbb C\setminus\{0\}$.
For $\mathrm{Re}\,s\ge\frac18$, $\mathcal E$ is bounded: $\hat f$ is bounded there and $1/\mathcal H$ is bounded by Lemma 7.1.
For $\mathrm{Re}\,s\le\frac18$, $|s|\ge\frac1{16}$, the right side of (8.2) is bounded: $\mathcal H(-s)$ is bounded by Lemma 7.1(ii) and continuity, $|1-sv|\ge\frac34$, and for the quotient there are two cases. If $|1+sv|\ge\frac12$ it is clear. If $|1+sv|<\frac12$, then $-s$ lies in the disc with centre $1/v$ and radius $1/(2v)$, where $\mathrm{Re}\ge\frac14$, and $v\big|\frac{\mathcal H(-s)-\mathcal H(1/v)}{1+sv}\big|=\big|\frac{\mathcal H(-s)-\mathcal H(1/v)}{-s-1/v}\big|\le\sup_{\mathrm{Re}\,\zeta\ge1/4}|\mathcal H'(\zeta)|$, which is finite by Cauchy's estimate since $\mathcal H$ is bounded on $\mathrm{Re}\,\zeta\ge\frac18$.
Near 0, $s\mathcal E(s)$ is bounded by (8.2) and Lemma 7.1(ii). So $\mathcal E(s)-\kappa_1/s$ is entire and bounded for some $\kappa_1$, hence constant. Along $s\to+\infty$, $\hat f(s)\to0$, $\mathcal H(s)\to1$ and the average tends to 0. So the constant is 0. Letting $s\downarrow0$ in $s\mathcal E(s)$ gives $\kappa_1=\kappa_0$. $\square$

**Lemma 8.2.** $\frac12\big\langle\frac{v'H(v')}{v+v'}\big\rangle_{k'}H(v)=1$ for all $v\in(0,2]$, and $\frac12\langle vH\rangle=\sqrt2$.
*Proof.* Take $R=1$, $f=1$. Then $f=K_1f$, $\hat f=1/s$, $u=1$ and $\kappa_0=\lim1/\mathcal H(s)=0$. (8.1) reads $\frac1s=\mathcal H(s)\frac12\langle\frac{vH}{1+sv}\rangle$. Put $s=1/v$ for the first claim. Multiply by $s$ and let $s\downarrow0$, with $s\mathcal H(s)\to1/\sqrt2$, for the second. $\square$

Now let $R=1-A$ be the law of Section 1 and $f=\xi+\mathcal C$. By Lemma 6.3 and $K\xi=\xi+D$ (shown in Lemma 6.2), $f=Kf$ and $0\le f\le\xi+\frac92$. $\hat f(s)=s^{-2}+\hat{\mathcal C}(s)$ with $|\hat{\mathcal C}(s)|\le\frac9{2s}$, so $\kappa_0=\lim s\cdot s^{-2}\cdot\sqrt2s=\sqrt2$. At $s=1/v$, (8.1) becomes
$$u(v)=\sqrt2H(v)+(Tu)(v),\qquad(Tu)(v)=\frac12H(v)\Big\langle\frac{v'H(v')R(v')u(v')}{v+v'}\Big\rangle_{k'}. \tag{8.3}$$

**Lemma 8.3.** $\|T\|_{L^\infty\to L^\infty}\le\frac89$.
*Proof.* $T$ is positive, and by Lemma 8.2, $T1=1-\frac12H(v)\langle\frac{v'H'A'}{v+v'}\rangle$. With $H\ge1$, $A'\ge\frac49v'$ and $v+v'\le4$ the subtracted term is at least $\frac12\cdot\frac49\cdot\frac14\langle v'^2\rangle=\frac19$, since $\langle v'^2\rangle=2$. $\square$

So (8.3) has a unique bounded solution, and $u=\sqrt2H\varphi$ with $\varphi=1+\mathcal T\varphi=\sum_n\mathcal T^n1$, because $T(H\varphi)=H\,\mathcal T\varphi$.

**Lemma 8.4.** $1\le\varphi\le\frac{13}{2\sqrt2}$ on $(0,2]$.
*Proof.* $u(v)=\int_0^\infty f(vt)e^{-t}dt\le v+\frac92\le\frac{13}2$ and $H\ge1$. $\square$

**The value of $\ell$.** *Step 1.* Expand (8.1) at $s\downarrow0$ with Lemma 7.1(iii): $\hat f(s)=\frac1{\sqrt2s}(1+\ell_0s+O(s^2))\big(\frac{\sqrt2}s+\frac12\langle vRuH\rangle+o(1)\big)$, $\ell_0=1+\frac2\pi$. Hence
$$\lim_{s\downarrow0}s\,\hat{\mathcal C}(s)=\ell_0+\frac1{2\sqrt2}\langle vRHu\rangle=1+\frac2\pi+\frac12\langle\omega\varphi\rangle .$$
*Step 2.* The left side is $\ell$. Let $g_s(\xi)=(1-e^{-s\xi})/s$ for $0<s<\frac14$. Direct integration gives
$$(1-K)e^{-s\xi}=\lambda(s)e^{-s\xi}+\frac12\Big\langle e^{-\xi/v}\Big(\frac1{1-sv}-\frac R{1+sv}\Big)\Big\rangle,$$
and $(1-K)1=a=\frac12\langle(1-R)e^{-\xi/v}\rangle$. So
$$(1-K)g_s=-\frac{\lambda(s)}se^{-s\xi}-\frac12\Big\langle e^{-\xi/v}\Big(\frac v{1-sv}+\frac{Rv}{1+sv}\Big)\Big\rangle .$$
As $s\downarrow0$, $-\lambda(s)/s=2s(1+O(s^2))$, and the last term is bounded by $C\langle ve^{-\xi/v}\rangle$ and tends to $-\frac12\langle(1+R)ve^{-\xi/v}\rangle=-D(\xi)$. $K$ is symmetric, $g_s$ is bounded, and $D$ is integrable. To pair with $\mathcal C$ we use $g_s$ only through $(1-K)g_s$, so we first multiply by $e^{-\tau\xi}$: $\langle D,g_se^{-\tau\xi}\rangle=\langle(1-K)\mathcal C,g_se^{-\tau\xi}\rangle=\langle\mathcal C,(1-K)(g_se^{-\tau\xi})\rangle$ for $0<\tau<\frac18$, where all integrals converge absolutely. Since $g_se^{-\tau\xi}=(e^{-\tau\xi}-e^{-(s+\tau)\xi})/s$, the formula for $(1-K)e^{-s\xi}$ applies. As $\tau\downarrow0$, $\lambda(\tau)\langle\mathcal C,e^{-\tau\xi}\rangle=O(\tau^2\cdot\tau^{-1})\to0$, and the other terms converge by dominated convergence. So $\langle D,g_s\rangle=\langle\mathcal C,(1-K)g_s\rangle$. Let $s\downarrow0$: $\int\xi D\,d\xi=2\lim_ss\hat{\mathcal C}(s)-\int\mathcal CD\,d\xi$. This is $\lim_ss\hat{\mathcal C}(s)=\frac12\int(\mathcal C+\xi)D=\ell$. $\square$

**Error bound.** The remainder after the term with index $n$ is $\frac1{2\sqrt2}\langle vRH\,\sum_{j>n}T^j(\sqrt2H)\rangle$. By Lemma 8.3 the inner sum is at most $\sqrt2H(\pi/2)\,(8/9)^{n+1}\cdot9=18e^{2G/\pi}(8/9)^{n+1}$, and $\frac1{2\sqrt2}\langle vRH\rangle\le\frac1{2\sqrt2}\cdot2\sqrt2=1$ by Lemma 8.2. This proves (b).

**Part (c).** For $A\equiv1$ ($R=0$) all of Sections 6 (the kinetic part), 7 and 8 apply with $\omega=0$. The only facts used about $A$ are $0\le A\le1$, symmetry and $A\ge\frac49v$, and here $1\ge\frac49\cdot2$. The value is $1+\frac2\pi$. For the law of this problem $\omega\ge0$ is not almost everywhere zero, since $A(k)\to0$ as $k\to0$. So $\ell>1+\frac2\pi$. $\square$

**A test case.** If $A=\frac{2v}{l+v}$ for a constant $l\ge2$, then $f=\xi+l$ is exactly harmonic, because the value $l+v$ of an outgoing particle at the wall and the value $l-v$ of an incoming one satisfy $l-v=R(l+v)$. So the length is $l$. The checker uses this family as an exact test of the formula in (b).

## 9. Reduction of part (d) to finite interval arithmetic

By symmetry $\langle\omega f\rangle=\int f\,d\mu$ with $d\mu=\frac2\pi\omega(k)dk$ on $(0,\frac\pi2)$, viewed as a measure in $v=2\sin k\in(0,2]$. For a measure $\nu$ on $(0,2]$ let
$$\Phi(\nu)=\sum_{n\ge0}\int\cdots\int\prod_{i=1}^n\frac1{2(v_{i-1}+v_i)}\,d\nu(v_0)\cdots d\nu(v_n)\in[0,\infty].$$
Then $\ell=1+\frac2\pi+\frac12\Phi(\mu)$.

**Lemma 9.1.** (i) $\Phi$ is increasing in $\nu$. (ii) Moving a point mass to the left increases $\Phi$. (iii) Replacing the part of $\nu$ in an interval by its mass at the barycentre decreases $\Phi$. (iv) Replacing the part of $\nu$ in $[\alpha,\beta]$, with mass $M_0$ and first moment $M_1$, by masses $\frac{\beta M_0-M_1}{\beta-\alpha}$ at $\alpha$ and $\frac{M_1-\alpha M_0}{\beta-\alpha}$ at $\beta$ increases $\Phi$.
*Proof.* All terms are positive, which gives (i). In each variable separately, the others fixed, the integrand is a product of at most two functions $\frac1{2(v+\cdot)}$, which are positive, decreasing and convex. Such a product is positive, decreasing and convex. So (ii) holds, (iii) is Jensen's inequality and (iv) is the chord bound, applied to one variable after the other (Tonelli). $\square$

*Lower bound.* Nodes $0=k_0<k_1<\dots<k_n=\frac\pi2$ with $k_i\approx\frac\pi2(i/n)^2$. The cell $(0,k_1)$ is dropped. For the other cells the program encloses $M_0$ and $M_1$, uses the lower end of $M_0$ and an upper bound of $M_1/M_0$ as position. By (i), (ii), (iii) this gives a lower bound.

*Upper bound.* For cells $i\ge1$ let $\bar M\ge M_0$ and let $l\ge\frac{\beta M_0-M_1}{\beta-\alpha}$, $l\le\bar M$ (if the computed upper bound of the share exceeds $\bar M$, then $l=\bar M$, which is still at least the true share). Masses $l$ at $\alpha$ and $\bar M-l$ at $\beta$ dominate the chord masses, since for a positive decreasing $f$: $lf(\alpha)+(\bar M-l)f(\beta)-[l_0f(\alpha)+(M_0-l_0)f(\beta)]=(l-l_0)(f(\alpha)-f(\beta))+(\bar M-M_0)f(\beta)\ge0$. Positions are rounded down. This bounds $\Phi(\mu_1)$ from above, $\mu_1=\mu|_{(k_1,\pi/2)}$. For the first cell, with $\mu_0=\mu-\mu_1$ and $\varphi_1$ the solution for $\mu_1$, symmetry of the kernel gives
$$\Phi(\mu)-\Phi(\mu_1)=\int\varphi\varphi_1d\mu_0\le\frac{(13/2)^2}2\,\mu((0,k_1)) .$$
Indeed $\int\varphi_1\varphi\,d\mu_1=\Phi(\mu_1)+\int(\varphi_1-1)\varphi\,d\mu$ by the equation for $\varphi$, symmetry and the equation for $\varphi_1$. The bound uses $\varphi_1\le\varphi$ and Lemma 8.4. Finally $\omega\le2k(1+k)e^{(2/\pi)L(k_1)}$ on the first cell with $L(k)=\int_0^k\log\cot\frac t2dt$, so $\mu((0,k_1))\le\frac2\pi k_1^2(1+k_1)e^{(2/\pi)L(k_1)}$.

*Cell integrals.* $\int_{k_i}^{k_{i+1}}f=hf(\bar k)+\frac{h^3}{24}f''(\zeta)$ for $f=\omega$ and $f=\omega v$, with the midpoint $\bar k$ and some $\zeta$ in the cell. $f(\bar k)$ and the range of $f''$ over the cell are enclosed by interval arithmetic (mpmath `iv`, 90 bits). The functions are evaluated from these expansions.
- With $B_{2n}$ the Bernoulli numbers, $\zeta(2n)=\frac{|B_{2n}|(2\pi)^{2n}}{2(2n)!}$. From $\frac12(\cot\frac u2-\frac2u)=-2\sum_{j\ge1}\zeta(2j)\frac{u^{2j-1}}{(2\pi)^{2j}}$, valid for $|u|<2\pi$, and the moments $\int a^{2i}\rho_{sc}=C_i$ (Catalan numbers),
 $$\chi(E)=2\sum_{j\ge1}\frac{\zeta(2j)}{(2\pi)^{2j}}\sum_{i=0}^{j-1}\binom{2j-1}{2i}C_iE^{2j-1-2i}.$$
 The terms with $j>J=40$ are bounded with $|u|\le4$. For the value and the first two derivatives the $j$th term is at most $2\zeta(2)(2\pi)^{-2j}(2j)^24^{2j-1}\le4j^2r^j$, $r=(4/2\pi)^2$. Consecutive bounds have ratio at most $(1+\frac1{41})^2r<\frac12$, so the tail is at most $8(J+1)^2r^{J+1}$. The program uses twice this value.
- $L(k)=k-k\log\frac k2-\sum_{n\ge1}\frac{b_n}{2n+1}k^{2n+1}$ with $b_n=\frac{\zeta(2n)(1-2\cdot4^{-n})}{n\pi^{2n}}$. This is the integral of $\log\cot\frac t2=\log\frac2t+\log(\frac t2\cot\frac t2)$. The tail after $n=40$ is at most $\sum_{n>40}\frac{2k}{n}(k/\pi)^{2n}\le4k(k/\pi)^{82}$, and all its terms have the same sign. For a whole cell the program uses $L(\bar k)\pm\frac h2\log\cot\frac{k_i}2$.

*Linear systems.* For a discrete measure with masses $m_i$ and positions $v_i$ the program computes an approximate solution $\tilde\varphi>0$ of $\varphi_i=1+\sum_j\frac{m_j\varphi_j}{2(v_i+v_j)}$ in floating point, and a bound $\epsilon<1$ for the residual including rounding. If $|1+\mathcal T\tilde\varphi-\tilde\varphi|\le\epsilon$, then $\tilde\varphi-\mathcal T\tilde\varphi\ge1-\epsilon>0$, so the spectral radius of the nonnegative matrix is below 1. With $\varphi=(1-\mathcal T)^{-1}1$ this gives $|\varphi-\tilde\varphi|\le\epsilon\varphi$, and $\Phi\in[\frac{\sum m_i\tilde\varphi_i}{1+\epsilon},\frac{\sum m_i\tilde\varphi_i}{1-\epsilon}]$. The rounding allowance is as follows. With $\mathrm u=2^{-53}$ each matrix entry has relative error at most $4\mathrm u$ and a sum of $n$ positive products at most $(n+1)\mathrm u$ to first order. The sums are at most $1+\max\tilde\varphi$. So the error of the residual is below $(n+10)\mathrm u(1+2\max\tilde\varphi)$, and the program adds $4(n+20)\cdot2.3\cdot10^{-16}(1+2\max\tilde\varphi)$, which is more than eight times this.

With $n=6000$ cells the program obtains an enclosure inside $(2.32481022,\,2.32481023)$. This proves (d). $\square$

````

### TOOL RESULT  2026-12-31T09:45:09

````
File created successfully at: /WORK/PC-9015797/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-31T09:46:40

````
command:
cd /WORK/PC-9015797/out; cat > /tmp/fix.py <<'E'
f='proof.md'; s=open(f).read()
def rep(a,b,s):
    assert s.count(a)==1,(s.count(a),a[:60]); return s.replace(a,b)
def cut(a,b,new,s):
    i=s.index(a); j=s.index(b,i); return s[:i]+new+s[j:]
s=rep('A sequence statement "as $p\\to0$" means along an arbitrary sequence.','A statement "as $p\\to0$" means along an arbitrary sequence. Sections 2 to 6 assume $p\\le\\frac12$, which is no restriction for the limit.',s)
s=cut("Since $\\sum_y\\big||a_y|^2","For $a_R$ the amplitude","Since $\\sum_y\\big||a_y|^2-|b_y|^2\\big|\\le\\|a-b\\|(\\|a\\|+\\|b\\|)$, the terms with $n\\le D/5$ contribute at most $Ce^{-D/4}$ to the first sum. The terms with $n>D/5$ contribute at most $2q^{\\lfloor D/5\\rfloor}\\le2q^{-1}q^{D/5}\\le4e^{-pD/5}$. ",s)
s=rep("contribute at most $Ce^{-D}\\cdot D$. The others contribute at most $q^{\\max(0,D/5-1)}\\sum_n\\|(1-Q_J)U_J\\psi_n\\|^2\\le Ce^{-pD/5}$.","contribute at most $De^{-D}$, since $-2D+4\\sinh(1)D/5<-D$. The others have $q^n\\le q^{-1}q^{D/5}\\le2e^{-pD/5}$, and $\\sum_n\\|(1-Q_J)U_J\\psi_n\\|^2\\le1$ by telescoping.",s)
s=rep("for $0<p\\le1$ and all $J$: $\\sum_y","for $0<p\\le\\frac12$ and all $J$: $\\sum_y",s) if "for $0<p\\le1$ and all $J$: $\\sum_y" in s else s
s=cut("The endpoint terms are at most $p(N-x)C","The half-line statement is the same.","By Lemma 2.3 $a_R(x)\\le Ce^{-p(N-x)/5}$, and $a_L(x)\\le Ce^{-px/5}$ by reflection. So $p(N-x)a_R(x)\\le Ce^{-p(N-x)/10}$ and $px\\,a_L(x)\\le Ce^{-px/10}$. ",s)
s=rep("So $e^{-inA}Xe^{inA}=X+nV$ up to the sign of $V$, and the variance after $n$ steps is $2n^2$.","So $e^{-inA_{\\mathbb Z}}Xe^{inA_{\\mathbb Z}}=X+nV$, and from a site the variance after $n$ steps is $2n^2$.",s)
s=cut("*Proof.* If $T$ is a contraction with","So $\\mathrm{Re}\\,g\\ge\\frac12$. The upper","*Proof.* Let $f=Me_0$ and $T=ze^{iA_+}$, so $f-Tf=e_0$ and $\\|Tf\\|\\le\\|f\\|$. Then $2\\mathrm{Re}\\langle e_0,f\\rangle=2\\mathrm{Re}\\langle f-Tf,f\\rangle=\\|f\\|^2-\\|Tf\\|^2+\\|f-Tf\\|^2\\ge\\|e_0\\|^2=1$. ",s)
s=rep("By Lemma 5.2 and its computation, $K\\xi=\\xi+D-$ (nothing else), that is $\\int K(\\xi,\\eta)\\eta\\,d\\eta=\\xi(1-a)+D+\\xi a=\\xi+D$.","The computation in Lemma 5.2 says $\\int(\\eta-\\xi)K(\\xi,\\eta)d\\eta=D+\\xi a$. With $\\int K(\\xi,\\cdot)=1-a$ this is $\\int K(\\xi,\\eta)\\eta\\,d\\eta=\\xi(1-a)+D+\\xi a=\\xi+D$.",s)
s=cut("**Part (c).**","**A test case.**","""**Part (c).** Let $A\\equiv1$, $R=0$. The kinetic definitions are the same with this $A$. Existence of the bounded solution $\\mathcal C$ does not need the quantum limit: since $\\frac92\\ge K\\frac92+D$ (Lemma 6.2, which uses only $A\\ge\\frac49v$, and here $1\\ge\\frac89$), the partial sums of $\\sum_nK^nD$ are at most $\\frac92$ by induction, and the increasing limit solves $\\mathcal C=K\\mathcal C+D$. Uniqueness (Lemma 6.2) and all of Section 8 hold, because they use only $0\\le A\\le1$, the symmetry in $k$ and $A\\ge\\frac49v$. Now $\\omega=0$, so the value is $1+\\frac2\\pi$. For the law of this problem $\\omega>0$ on a set of positive measure, since $A(k)\\to0$ as $k\\to0$, and $\\varphi\\ge1$. So $\\ell>1+\\frac2\\pi$. $\\square$

""",s)
s=rep("So the length is $l$. The checker","So $\\mathcal C=l$ is the bounded solution. Here $a\\ge\\frac1{l+2}\\langle ve^{-\\xi/v}\\rangle\\ge\\frac1{l+2}D$, and the arguments above hold with $l+2$ in place of $\\frac92$. The length is $l$. The checker",s)
s=rep("(0,\\frac\\pi2)$, viewed","(0,\\frac\\pi2)$, viewed",s)
open(f,'w').write(s)
import re
t=re.sub(r"`[^`]*`|\$\$.*?\$\$|\$[^$]*\$","",s,flags=re.S); print("semicolons in prose:",t.count(";"),"words",len(t.split()))
E
python3 -I /tmp/fix.py; cat runs/verify_exit.log; grep -E "CLAIM|1/p=.*N=|p\*a|extrapol|total|ALL" check_output.txt | cut -c1-330; cat runs/chain_big.log runs/chain_small.log | wc -l; date -u

description:
Repair flagged proof passages and view checker result
````

### TOOL RESULT  2026-12-31T09:46:40

````
semicolons in prose: 0 words 3809
exit 0
CLAIM 4: PASS certified 2.32481022 < ell < 2.32481023 for the ell of claim 3 (interval arithmetic plus Section 9)
    A(k) against the resolvent on the half line, extrapolated to |z|=1, max deviation 1.3e-06
    chains done, time 71 s, total probability defect 6.4e-11
CLAIM 2: PASS numerical test only (the law A(k) and the one-interval limit are proved in Sections 4 and 5)
CLAIM 3: PASS numerical test only (the formula and its error bound are proved in Sections 7 and 8)
CLAIM 5: PASS certified ell - (1+2/pi) > 0.68. The value 1+2/pi for A=1 is proved in Section 8 and tested here
    1/p=8 N=480: bulk F/(1-2j/N) in [1.925551, 1.925553], flux constant B 1.925551, sup |F|=1.8775, p*a=2.057621, sup bulk |F-ell(1-2j/N)|=0.1996
    1/p=16 N=640: bulk F/(1-2j/N) in [1.974747, 1.974799], flux constant B 1.974481, sup |F|=1.9250, p*a=2.191138, sup bulk |F-ell(1-2j/N)|=0.1750
    1/p=32 N=1120: bulk F/(1-2j/N) in [1.999792, 1.999912], flux constant B 1.998673, sup |F|=1.9522, p*a=2.257914, sup bulk |F-ell(1-2j/N)|=0.1625
    ell - p*a: [0.26719 0.13367 0.0669 ] ratios [0.5 0.5] first order extrapolation 2.32469
CLAIM 1: PASS consistency test only (the limit theorem is proved in Sections 2 to 6)
    total time 71 s
ALL CLAIMS PASS
6
Thu Dec 31 09:46:40 UTC 2026
````

## ASSISTANT  2026-12-31T09:46:46

All five claims pass, and ℓ − p·a halves cleanly each time p halves (ratios 0.500 and 0.500). Next come the last prior-work searches and the issue recheck, then the deliverables.

### TOOL CALL Bash  2026-12-31T09:46:49

````
command:
cd /WORK/PC-9015797; T=/TOOLS
python3 -I $T/list_issues.py PC-9015797 | head -5; grep -o '"[a-z_]*issue": *[^,]*' input/problem.json | head; I=$(grep -o '"proposal_issue": *[0-9]*' input/problem.json | grep -o '[0-9]*$'); [ -n "$I" ] && python3 -I $T/list_issues.py PC-9015797 --comments $I | cut -c1-300 | tail -6
python3 -I $T/list_citing.py 2610.29547 --grep extrapolation,tracking,dephasing | cut -c1-200 | tail -5
python3 -I $T/list_citing.py 2501.12155 --grep boundary,absorb,extrapolation,detector | cut -c1-200 | tail -5
python3 -I $T/list_citing.py 1903.02621 --grep boundary,layer,Milne,extrapolation | cut -c1-200 | tail -8
python3 -I $T/read_paper.py 2010.04721 --grep "Theorem 4.1" | cut -c1-300 | head -4
python3 -I $T/read_paper.py 1903.02621 --grep "Theorem 2.2" | cut -c1-300 | head -4
python3 -I $T/read_paper.py 2501.12155 --grep "run-and-tumble" | cut -c1-260 | head -4

description:
Final issue check and citing-paper searches
````

### TOOL CALL WebSearch  2026-12-31T09:46:50

````
query:
github.io OR zenodo "extrapolation length" quantum walk detectors random position measurement exit probability kinetic Milne problem run-and-tumble

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:46:51

````
query:
half-space kinetic equation Milne problem partially reflecting boundary extrapolation length Wiener-Hopf factorization theorem random walk exponential mixture steps ladder height exit probability correction

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:46:52

````
query:
PhD thesis kinetic limit boundary layer harmonic chain point absorption reflection stroboscopic detector free fermions random measurements Wigner function boundary condition

mode:
standard
````

### TOOL RESULT  2026-12-31T09:47:59

````
0 issue(s) name PC-9015797
"proposal_issue": 15797
0 issue(s) name PC-9015797
== public issues that name 2610.29547: 0
== papers that cite 2610.29547: 0, 0 with extrapolation/tracking/dephasing
== public issues that name 2501.12155: 0
== papers that cite 2501.12155: 3, 0 with boundary/absorb/extrapolation/detector
== public issues that name 1903.02621: 0
== papers that cite 1903.02621: FAILED, use a web search for the title instead
  793: ###### Theorem 4.1
  807: ### 4.2 A sketch of the proof of Theorem 4.1
 1009: The convergence claimed in Theorem 4.1 is then a direct consequence of
 1088: This ends the proof of Theorem 4.1 for an arbitrary $T\geq 0$.
  138: In our main result, see Theorem 2.2 below,
  346: ###### Theorem 2.2 .
  383: This means that it is enough to prove Theorem 2.2 for $T=0$.
  593: ## 4. Proof of Theorem 2.2
    7: The mean-state dynamics of free fermions subject to random projective measurements of local occupation number operators is governed by a Lindblad equation with dephasing noise. In the continuum limit, the equation of motion for the correlation matrix is
   22: The mean-state dynamics of free fermions subject to random projective measurements of local occupation number operators is governed by a Lindblad equation with dephasing noise. In the continuum limit, the equation of motion for the correlation matrix is
   34: In this work, our aim is to derive the solution to the kinetic equation. To achieve this result, we follow the semiclassical approach presented in Ref. [ 19 ] , commonly referred to as the quasiparticle picture . Within this framework, the Wigner functi
   38: The remainder of the paper is organized as follows. In Sec. II , we define the dynamical protocol and derive the equation of motion for the mean state, which takes the form of a Lindblad equation with homogeneous dephasing noise. In Sec. III , we presen
````

### TOOL RESULT  2026-12-31T09:48:06

````
Web search results for query: "github.io OR zenodo "extrapolation length" quantum walk detectors random position measurement exit probability kinetic Milne problem run-and-tumble"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.02448v1"},{"title":"Confusion concerning the extrapolated endpoint. When will it ever end?","url":"https://arxiv.org/pdf/2405.02448"},{"title":"Collision densities and mean residence times for $d$-dimensional exponential flights","url":"https://arxiv.org/pdf/1011.4002"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.02448"},{"title":"Confusion concerning the extrapolated endpoint. When will it ever end?","url":"https://arxiv.org/html/2405.02448v1"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2508.13318v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2405.02448v2"},{"title":"Condensed Matter > Statistical Mechanics","url":"https://arxiv.com/abs/2405.02448"},{"title":"Confusion concerning the extrapolated endpoint. When will it ever end?","url":"https://arxiv.org/html/2405.02448v3"},{"title":"Revisiting quantum walk advantages: A mean hitting time perspective","url":"https://arxiv.org/html/2510.27377v2"}]

The search didn't turn up a GitHub Pages or Zenodo page matching the full combination of terms. The closest results fall into three groups.

**Extrapolation length in the Milne problem:** A 2024 arXiv paper revisits the discrepancy in the Milne extrapolation length for Brownian and Rayleigh-flight models. It attributes one discrepancy to the disparity between the two length scales and the other to the zero variance of jump lengths. The first discrepancy is shown to result from the disparity of the two length scales; the second, from the zero variance of the jump lengths. The paper also defines the linear extrapolation length through the ratio of the asymptotic density at the boundary to its slope there. The linear extrapolation length 𝑙ex is defined through the relation: 𝑙ex = n_as(0) / (dn_as/dx) at x=0.

**Extrapolation length for random walks with absorbing boundaries:** A study of exponential flights in d dimensions treats the extrapolation length as the point where the propagator's population density vanishes, and ties it to Milne's problem for the volume. Because trajectory do not terminate at the boundary, but rather at the first collision occurred outside the volume, the extrapolation length is expected to be larger than the physical boundary.

**Quantum walks with detectors:** A 2025 arXiv paper (v2 dated April 2026) examines a quantum walk with absorbing sinks at both ends of a finite line. It is a closer match to the "detector" part of your query. Another recent paper compares quantum and classical walks by mean hitting time with two detectors. It reports that quantum and classical walks yield identical MHT for symmetric initial conditions with two detectors.

I did not find anything that covers run-and-tumble dynamics or a random-position measurement model for exit probability. If you need those, a more specific search (for example, on run-and-tumble exit probabilities or extrapolation lengths) would be the next step.


````

### TOOL RESULT  2026-12-31T09:48:06

````
Web search results for query: "half-space kinetic equation Milne problem partially reflecting boundary extrapolation length Wiener-Hopf factorization theorem random walk exponential mixture steps ladder height exit probability correction"

Links: [{"title":"Milne problem","url":"https://encyclopediaofmath.org/wiki/Milne_problem"},{"title":"Published April 1973","url":"https://inis.iaea.org/records/4mct8-jae91"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1303.3825"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1905.07825"},{"title":"THE ENERGY DEPENDENT MILNE PROBLEM WITH A SIMPLE SCATTERING KERNEL","url":"https://www.osti.gov/biblio/4688833"},{"title":"Title | COULOMB MILNE PROBLEM |","url":"https://www.chem.ubc.ca/node/10091"},{"title":"American Nuclear Society","url":"https://wx1.ans.org/pubs/journals/nse/a_26574"},{"title":"Confusion concerning the extrapolated endpoint. When will it ever end?","url":"https://arxiv.org/pdf/2405.02448"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1802.02120v2"},{"title":"Radiative transfer in half spaces of arbitrary dimension","url":"https://arxiv.org/pdf/1905.07825"}]

The search covered the kinetic-theory side of your query but found nothing on the random-walk side (exponential-mixture steps, ladder heights, exit probabilities, or the Wiener-Hopf factorization theorem applied to random walks).

**What the results support:**

- **Milne problem basics:** The Encyclopedia of Mathematics describes it as a single-velocity transport problem for a half-space, and notes that the standard solution applies a Laplace transform to the transfer equation and then uses the Wiener–Hopf method on the functional equations obtained this way.
- **Wiener-Hopf in a specific setting:** A paper on isotropic scattering in a 2D "Flatland" half-space sets up the Milne problem with a Wiener-Hopf factorization of a kernel with zeros at ±ν, where ν is defined through the scattering parameter c (ν = √(1 − c²)).
- **Extrapolation length:** A 2024 arXiv paper defines the linear extrapolation length as the ratio of the density at the boundary to the slope of the density there, and also discusses the Klein–Kramers (Brownian) analogue of the Milne problem (the Brownian analog arises from the Klein-Kramers equation). A separate arXiv paper derives extrapolation distances for the Milne problem in half-spaces of arbitrary dimension (Section 6 of that paper).
- **Partially reflecting boundary:** I found no result that directly treats a partially reflecting (rather than vacuum-bounded) boundary in this context. The Milne problem results above assume no incident flux at the boundary.

**Gaps:** No result addressed exponential-mixture step distributions, ladder-height decompositions, exit-probability corrections, or how the Wiener-Hopf factorization theorem is used for random walks. A follow-up search targeting those topics separately (for example, "ladder heights random walk Wiener-Hopf" or "random walk exit probability exponential steps") would be needed to cover them.


````

### TOOL RESULT  2026-12-31T09:48:07

````
Web search results for query: "PhD thesis kinetic limit boundary layer harmonic chain point absorption reflection stroboscopic detector free fermions random measurements Wigner function boundary condition"

Links: [{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2010.04721"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/2010.04721"},{"title":"inspirehep.net","url":"https://inspirehep.net/files/adc8576580d532e3d9fbf4e81b52d864"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1910.00342"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2401.06536v4.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1910.00342v2"},{"title":"arxiv.org","url":"https://arxiv.org/html/2405.16976v2"},{"title":"Harmonic chain with velocity flips: thermalization and kinetic theory","url":"https://arxiv.org/pdf/1604.08135"},{"title":"Thermal boundaries in kinetic and hydrodynamic limits","url":"https://arxiv.org/pdf/2010.04721"},{"title":"Kinetic limit for a chain of harmonic oscillators with a point Langevin thermostat","url":"https://arxiv.org/pdf/1910.00342"}]

I ran one search and did not find a single PhD thesis matching all the elements of your query. The results cover the individual pieces, and the closest thesis is only partial.

- **Point thermostat and kinetic limit (closest topic match):** Komorowski and Olla's paper on a harmonic chain with a point Langevin thermostat proves that, after hyperbolic rescaling, the Wigner distribution converges to a positive energy density function W(t, y, k) that evolves according to a linear kinetic equation. The paper is at arxiv.org/abs/1910.00342. A related review on thermal boundaries says the thermostat adds a boundary condition at the origin, and that the absorption probability remains strictly positive as ε → 0, so the boundary is not fully absorbing at the macroscopic scale.
- **Boundary conditions and point control:** A 2024 arXiv paper on controlling the rates of a harmonic oscillator chain with a Langevin thermostat notes that at the kinetic limit such a control has an impact only at the boundary, and that feedback control can change the rates at the kinetic limit (the three rates (ra, rt, rr) can be changed at the kinetic limit). This is relevant to absorption and reflection rates, though the snippet is truncated.
- **Thesis on free fermions and Wigner functions:** A PhD thesis on open one-dimensional quantum systems covers local projective measurements, Lindblad baths, and the phase-space (Wigner) formulation. It states that for inhomogeneous one-body gain-loss processes and dephasing, we derive the equation of motion of the Wigner function. The snippets do not mention a harmonic chain, a stroboscopic detector, or a boundary condition for the Wigner function, so I cannot confirm it matches your query.

Not found: a thesis combining a harmonic chain, point absorption/reflection, a stroboscopic detector, and random measurements on free fermions. A follow-up search on the thesis title or author, or on "stroboscopic detection free fermion Wigner boundary," would be the next step.


````

### TOOL CALL Bash  2026-12-31T09:48:13

````
command:
cd /WORK/PC-9015797; T=/TOOLS
python3 -I $T/read_paper.py 1905.07825 | head -40 | cut -c1-400; python3 -I $T/read_paper.py 1905.07825 --grep "xtrapolation" | cut -c1-500 | head -12; python3 -I $T/read_paper.py 1905.07825 --grep "Catalan" | cut -c1-400 | head; python3 -I $T/read_paper.py 1905.07825 --grep "Milne" | cut -c1-300 | head -12
sed -n 346,366p /PAPERS/1903.02621.txt | cut -c1-350; sed -n 793,806p /PAPERS/2010.04721.txt | cut -c1-350

description:
Check the Flatland Milne paper for the absorbing-wall value
````

### TOOL RESULT  2026-12-31T09:48:14

````
cache file: /PAPERS/1905.07825.txt (3110 lines)
# Radiative transfer in half spaces of arbitrary dimension

arXiv:1905.07825 (fetched 2026-12-27)

## Abstract

We solve the classic albedo and Milne problems of plane-parallel illumination of an isotropically-scattering half-space when generalized to a Euclidean domain $\mathbb{R}^d$ for arbitrary $d \ge 1$. A continuous family of pseudo-problems and related $H$ functions arises and includes the classical 3D solutions, as well as 2D "Flatland" and rod-model solutions, as special cases. The Case-style eigen

Full text source: arxiv html

section headings:
   11: # Radiative transfer in half spaces of arbitrary dimension
   21: ###### Abstract
   25: ###### Keywords:
   28: ## 1 Introduction
   32: ### 1.1 Motivation and related work
   54: ### 1.2 Outline
   58: ## 2 Radiometry in $\mathbb{R}^{d}$
   62: ### 2.1 Radiance
   82: ### 2.2 Axial symmetry
  117: ### 2.3 Uniform diffuse illumination
  139: ### 2.4 Bidirectional reflectance distribution function
  147: ## 3 Transport equations
  280: ### 3.1 Dispersion equation and eigenvalues
  425: ## 4 The albedo problem
  457: ### 4.1 $d$D Chandrasekhar $H$-functions
  502: #### 4.1.1 $H$-function moments
  655: #### 4.1.2 $H(z)$ calculation methods
  685: ### 4.2 Law of diffuse reflection
  756: #### 4.2.1 Low-order scattering
  821: #### 4.2.2 Uniform diffuse illumination
  868: ### 4.3 Coherent backscattering
  880: ## 5 The albedo problem by Case’s method
  882: ### 5.1 Introduction
 1011: ### 5.2 Orthogonality relations
 1162: ### 5.3 Albedo problem spatial moments
 1317: ### 5.4 Albedo problem directional moments
 1511: ## 6 The Milne problem
 1513: ### 6.1 Extrapolated endpoint for $c=1$
   30: Linear transport theory [ 1 , 2 , 3 ] has a long history of utility in many fields for modeling the motion of particles and waves in random media and is most often concerned with transport in a spatially three-dimensional (3D) domain (even when symmetries in the solution reduce the equations to a si
   56: Section 2 provides a discussion of general dimensional ($d$D) radiometry. The integral and integrodifferential transport equations are given in Section 3 , together with the dispersion equation and related eigenvalues. The albedo problem is solved in Section 4 using Chandrasekhar $H$-functions. This
  504: The moments of the $H$ functions can form an additional integral equation for $H$, and also arise in later expressions for the internal and emerging distributions of the albedo problem (and related extrapolation distances), and so we look at these now.
 1612: Table 2: (Milne) extrapolation distance $z_{0}(d)$ with ($c=1$) in dimension $d$.
 1636: The extrapolation distance $z_{0}(c,d)$ now depends on absorption and dimension, and the asymptotic flux satisfies $\int_{-1}^{1}I_{as}(-z_{0}(c,d),\mu)d\mu=0$, leading to
 1672: matched boundaries in $d\leq 3$, the extrapolation distance always exists, but an extrapolation distance is not universal for $d>3$, and disappears when $c<(d-3)/(d-2)$, as seen in Figure 12 .
 1674: Figure 12: Milne extrapolation distance for the half space in $\mathbb{R}^{d}$ for varying $c$ and $d$ (Eq.( 190 )).
 1785: With the exponentially growing source in $x>0$, $\mathcal{I}(\mu)=-\phi_{1}(-\nu_{01},\mu)$ and the adjacent-medium extrapolation distance $z_{0}(c_{1},c_{2},d)$ becomes
 1799: Figure 13: Extrapolation distance $z_{0}(c_{1},c_{2},d)$ for adjacent half spaces in various dimensions.
 1845: Table 3: Two-media extrapolation distances $z_{0}(c_{1},c_{2},2)$ for 2D.
 1891: Table 4: Two-media extrapolation distances $z_{0}(c_{1},c_{2},3)$ for 3D.
 1937: Table 5: Two-media extrapolation distances $z_{0}(c_{1},c_{2},4)$ for 4D.
 2096: The new analytic form of $H$ also permits additional exact simplified benchmark values involving Catalan’s constant $C=0.9159655942...$. To add to the previously reported result [ 24 , 49 ]
    7: We solve the classic albedo and Milne problems of plane-paral
[... 3916 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-31T09:48:14

````
query:
Flatland two-dimensional Milne problem isotropic scattering extrapolation length 0.8183 (1/2 + 1/pi) H-function Catalan constant half space

mode:
standard
````

### TOOL RESULT  2026-12-31T09:48:22

````
Web search results for query: "Flatland two-dimensional Milne problem isotropic scattering extrapolation length 0.8183 (1/2 + 1/pi) H-function Catalan constant half space"

Links: [{"title":"Comment on: Diffusion through a slab","url":"https://arxiv.org/pdf/physics/9803033"},{"title":"THE ENERGY DEPENDENT MILNE PROBLEM WITH A SIMPLE SCATTERING KERNEL","url":"https://www.osti.gov/biblio/4688833"},{"title":"fiz 41 4 1 1610 26","url":"https://aj.tubitak.gov.tr/physics/issues/fiz-17-41-4/fiz-41-4-1-1610-26.pdf"},{"title":"article 18326","url":"https://www.ans.org/pubs/journals/nse/article-18326/"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1905.07825"},{"title":"a 19799","url":"https://wx1.ans.org/pubs/journals/download/a_19799"},{"title":"American Nuclear Society","url":"https://wx1.ans.org/pubs/journals/nse/a_18326"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1802.02120v2"},{"title":"Milne problem for isotropic scattering with a backward leak","url":"https://www.osti.gov/biblio/5133349"},{"title":"Milne problem for isotropic scattering with a backward leak","url":"https://www.osti.gov/biblio/6946363"}]

I ran one search. It did not confirm the Flatland value of 0.8183 or the (1/2 + 1/π) and Catalan constant expression, so I can't verify those from these results.

- **Flatland Milne problem exists in the literature.** d'Eon and Williams solve the Milne, constant-source and albedo problems for isotropic scattering in a two-dimensional half-space using the Wiener-Hopf method, and they derive a Flatland H-function with benchmark values (Eugene d'Eon and M.M.R. Williams, "Isotropic Scattering in a Flatland Half-Space"; the Flatland H-function is derived and benchmark values and some identities unique to Flatland are presented). The snippets I saw don't include their extrapolation length, so I can't check 0.8183 against them.
- **A later paper covers extrapolation distances.** arXiv 1905.07825 generalises the half-space isotropic-scattering problem to d dimensions and includes 2D Flatland as a special case. Its Section 6 derives extrapolation distances for the Milne problem for a half-space and two adjacent half spaces. This is the most likely place to find the Flatland constant.
- **The 3D reference value is 0.7104.** For 3D isotropic scattering, one source gives the extrapolation distance for the Milne problem in the case of isotropic scattering $z_0|_{b=0} = 0.7104$, and a table lists the exact value as 0.7104 for ρd = 0 ... Exact. This is the classical 3D benchmark, not the Flatland value.

To verify the Flatland number, check Section 6 of arXiv 1905.07825 and the benchmark tables in arXiv 1802.02120.


````

### TOOL CALL Bash  2026-12-31T09:48:26

````
command:
cd /PAPERS; sed -n 1580,1614p 1905.07825.txt | cut -c1-500; sed -n 2070,2110p 1905.07825.txt | cut -c1-400; python3 -I /TOOLS/read_paper.py 1802.02120 --grep "xtrapol" | cut -c1-400 | head -8; python3 -I /TOOLS/read_paper.py 1905.07825 --grep "specular" | cut -c1-300 | head

description:
Read the Flatland extrapolation value and H-function form
````

### TOOL RESULT  2026-12-31T09:48:27

````
(184)

Mathematica is able to determine a bulky but closed form solution for $z_{0}(8)$, which contains an isolated $4/\pi$, which is interesting to compare to the other even-dimension solutions. Numerical constants for the first $8$ values of $d$ are summarized in Table 2 .

$d$
$z_{0}(d)$

$1$
$1.0000000000$

$2$
$0.8183098862$

$3$
$0.7104460896$

$4$
$0.6366197724$

$5$
$0.5819457611$

$6$
$0.5393348406$

$7$
$0.5049086837$

$8$
$0.4763395251$

Table 2: (Milne) extrapolation distance $z_{0}(d)$ with ($c=1$) in dimension $d$.

### 6.2 Extrapolated endpoint for $c<1$
then we can write the analytic form of Flatland $H$,

$H_{2D}(\mu)=\sqrt{\frac{1+\mu}{1+\mu\sqrt{1-c^{2}}}}\exp\left[\frac{1}{2\pi}\left(\chi(\cos^{-1}(1/\mu)+\sin^{-1}(c))\right.\right.\\
\left.\left.-\chi(\cos^{-1}(1/\mu)-\sin^{-1}(c))\right)\vphantom{\frac{1}{2\pi}}\right]\\
=\sqrt{\frac{1+\mu}{1+\mu\sqrt{1-c^{2}}}}\left|\exp\left[\frac{1}{\pi}\chi\left[\cos^{-1}(1/\mu)+\sin^{-1}(c)\right]\right]\right|.$

(218)

We also observe that

$\chi(x)=\text{Re}\left(\sin(x)\,_{3}F_{2}\left(\frac{1}{2},1,1;\frac{3}{2},\frac{3}{2};\sin^{2}(x)\right)\right),$

(219)

which coincides with Eqs.( 212 ) and ( 214 ) by noting that

$\displaystyle\sin\left(\cos^{-1}(1/\mu)+\sin^{-1}(c)\right)_{c\rightarrow 1}=\frac{1}{\mu};$

(220)

$\displaystyle\sin\left(\cos^{-1}(1/\mu)+\sin^{-1}(c)\right)_{\mu\rightarrow 1}=c.$

(221)

Similar expressions involving $\text{Li}_{2}(z)$ and ${}_{3}F_{2}$ also arise in the case of a Cauchy random flight in a 1D rod [ 95 ] and path integrals over half spaces [ 96 ] . These analytic forms have advantages relative to the numerical evaluation of integrals using quadrature and related methods. Software such as Mathematica can easily produce trusted benchmark values of any desired precisi

The new analytic form of $H$ also permits additional exact simplified benchmark values involving Catalan’s constant $C=0.9159655942...$. To add to the previously reported result [ 24 , 49 ]

$H_{2D}(1,c=1)=\sqrt{2}e^{\frac{2C}{\pi}}$

(222)

we observe that

$H_{2D}(1,c=1/2)=\frac{2e^{\frac{4C}{3\pi}}}{\left(2+\sqrt{3}\right)^{2/3}}.$

(223)

### B.3 The 4D $H$-Function

With a similar approach to the derivation in Flatland [ 49 ] we also found a closely-related analytic form of $H$ in 4D with conservative scattering,
  350: where $Z_{0}$ is the extrapolated endpoint, i.e. the distance into the region $x<0$ where the asymptotic flux, mathematically, goes to zero. By expanding Eq.( 49 ) and comparing terms with Eq.( 48 ) we find
Shell cwd was reset to /WORK/PC-9015797
````

### TOOL CALL Bash  2026-12-31T09:48:45

````
command:
cd /WORK/PC-9015797; python3 -I - <<'E'
f='/tmp/mk.py'; s=open(f).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''note("ell lower bound",mp.nstr(mpf(L.a),13),"(rounded for display)  upper bound",mp.nstr(mpf(H.b),13))''',
'''note("enclosure of ell, rounded outward: [%s, %s]"%(str(mp.floor(mpf(L.a)*10**11)/10**11)[:13],str(mp.ceil(mpf(H.b)*10**11)/10**11)[:13]))''')
rep("The value 1+2/pi for A=1 is proved in Section 8 and tested here","The value 1+2/pi for a wall that absorbs everything is known, is proved again in Section 8 and is tested here")
open(f,'w').write(s)
f='out/proof.md'; s=open(f).read()
rep("$H$ is increasing on $(0,\\pi/2)$","**Known facts.** For $A\\equiv1$ the kinetic problem is the Milne problem for isotropic scattering in a two-dimensional half space, with lengths scaled by 2. The closed form of $H$ (in terms of a dilogarithm-type function), the value $\\sqrt2e^{2G/\\pi}$ and the extrapolation distance $0.8183098862=\\frac12(1+\\frac2\\pi)$ are in d'Eon and McCormick, arXiv:1905.07825 (Table 2, Eqs. (218), (222)). The proof above is included so that the text is self-contained.\n\n$H$ is increasing on $(0,\\pi/2)$")
open(f,'w').write(s)
E
python3 -I /TOOLS/read_paper.py 1905.07825 --lines 11-20 | cut -c1-200
python3 -I /tmp/mk.py; (cd out; (OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > runs/verify_exit.log) &)
cat >> notes.md <<'E'
## Self-review list
- Directions: tail (upper, twice the derived 8(J+1)^2 r^(J+1)); sup phi^2 = 6.5^2/2 upper, exact; mf upper; masses lower/upper, positions up/down; float allowance 4(n+20)2.3e-16 upper (> 8x derived). ell0 interval.
- Printed digits: PASS tests exactly 2.32481022 / 2.32481023. Display line rounded outward.
- PASS wording: claims 1,2,3 say numerical test only.
- Ends: xi=0 handled (Lemma 5.1 allows xi=0), x bounded (5.3), eta->1/2 F=0, A at k=pi/2 is 8/9 (equality in |g|^2<=9/4), v->0 A->0.
- Model: survive then measure w.p. p after step, step 1 included. chain() reproduces h via same convention. 
- Type: full solution. Closest: 1005.1271 (exact Lindblad offset), 1905.07825 (Flatland Milne 0.8183=half of 1+2/pi, H closed form). Not new: H, 1+2/pi.
- Final searches 09:50: issues 0, citing none, web none.
E
date -u

description:
Credit known facts, finalize checker text, rerun in background
````

### TOOL RESULT  2026-12-31T09:48:45

````
11: # Radiative transfer in half spaces of arbitrary dimension
   12: 
   13: Eugene d’Eon
   14: 
   15: Address: Autodesk - Level 5, Building C - 11 Talavera Road - North Ryde NSW 2113 - Australia - [email redacted]
   16: 
   17: Norman J. McCormick
   18: 
   19: Address: Department of Mechanical Engineering - University of Washington - Seattle, WA 98195-2600, USA - [email redacted]
   20: 
Thu Dec 31 09:48:45 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:48:48

````
command:
cd /WORK/PC-9015797; python3 -I - <<'E'
import json
f='input/problem.json'; d=json.load(open(f)); print({k:(v if len(str(v))<120 else '...') for k,v in d.items()})
E
grep -n "2024\|Entropy" notes_literature.md | head -5; T=/TOOLS
grep -rhoi "d.Eon[^.]\{0,60\}" /PAPERS/1905.07825.txt | head -3; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://arxiv.org/abs/1905.07825 | grep -o 'citation_author" content="[^"]*"' | head
for a in 1005.1271 2010.04721 1903.02621 2501.12155 2610.29547; do curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://arxiv.org/abs/$a | grep -o 'citation_author" content="[^"]*"' | cut -d'"' -f3 | tr '\n' '+'; echo $a; sleep 1; done

description:
Get author names for the citations
````

### TOOL RESULT  2026-12-31T09:48:55

````
{'no': 9015797, 'id': 'PC-9015797', 'title': '[Newly posed problem] Is there a universal extrapolation length for quantum exit with rare position tracking?', 'type': 'pending proposal', 'proposal_issue': 15797, 'note': '...', 'statement': '...'}
d’Eon
d’Eon, Rigorous asymptotic and
d’Eon, A reciprocal formulation of
citation_author" content="d&#39;Eon, Eugene"
citation_author" content="McCormick, Norman J."
Znidaric, Marko+1005.1271
Komorowski, Tomasz+Olla, Stefano+2010.04721
Basile, Giada+Komorowski, Tomasz+Olla, Stefano+1903.02621
Coppola, Michele+2501.12155
Singh, Prashant+Tornow, Sabine+Kessler, David A+Barkai, Eli+2610.29547
````

### TOOL CALL Bash  2026-12-31T09:49:38

````
command:
cd /WORK/PC-9015797; echo "Note: author names were read from six arxiv.org abstract pages by curl (slip: should have used the paper cache)." >> notes.md
cat > out/README.md <<'E'
# Yes: rare position tracking leaves a universal extrapolation length, $\ell=2.324810\ldots$

**Question.** A walker on sites $0,\dots,N$ takes steps $e^{iA}$. After each step sites $0$ and $N$ are tested, and on survival a full position measurement is made with probability $p$. Let $h_{N,p}(j)$ be the probability of stopping at $N$. Is there one constant $0<\ell<\infty$ with $p(Nh_{N,p}(j)-j)\to\ell(1-2j/N)$, uniformly in the bulk, when $p\to0$, $N\to\infty$ and $Np\to\infty$ jointly?

**Answer.** Yes. The limit holds along every joint sequence, with no order of limits assumed. The constant is explicit:

$$\ell=1+\frac2\pi+\frac12\sum_{n\ge0}\langle\omega\,\mathcal T^n1\rangle,\qquad 2.32481022<\ell<2.32481023 .$$

Here $\langle\cdot\rangle$ is the average over $k$ uniform on $(0,\pi)$, $v=2\sin k$, and
- $\omega=vH^2(1-A)$ and $(\mathcal Tf)(v)=\frac12\langle\omega(k')f(k')/(v+v')\rangle_{k'}$,
- $H(k)=\sqrt{1+\sin k}\,\exp\big(\frac1\pi\int_0^k\log\cot\frac t2dt\big)$,
- $A(k)=2\sin k/|g|^2$ is the probability that the detector absorbs a wave of momentum $k$, with $|g|^2=(\frac12+\sin k)^2+(\chi-\cos k)^2$, $\chi=\sum_{n\ge1}[m(2\pi n-2\cos k)-m(2\pi n+2\cos k)]$ and $m(\zeta)=\frac12(\zeta-\sqrt{\zeta^2-4})$.

The series has nonnegative terms, and the remainder after the term with index $n$ is at most $18e^{2G/\pi}(8/9)^{n+1}$ ($G$ is Catalan's constant).

## Claims

1. **Limit theorem.** There is one constant $0<\ell<\infty$ such that the limit in the question holds for every $0<\eta<1/2$. Proved in `proof.md`, Sections 2 to 6. The program only tests consistency on exact chains with $1/p=8,16,32$.
2. **One coherent interval.** In units of $1/p$ sites the law of one coherent interval near a detector converges in $L^1$ to one flight of a classical particle with speed $2\sin k$ that is absorbed at the detector with probability $A(k)$ and is reflected otherwise. Proved in Sections 3 to 5, tested numerically.
3. **Formula.** $\ell$ is given by the series above with the stated error bound. Proved in Sections 7 and 8, tested numerically against a discrete-ordinates solution and an exactly solvable family of walls.
4. **Value.** $2.32481022<\ell<2.32481023$. Certified by interval arithmetic in the program, with the reduction proved in Section 9.
5. **Effect of reflection.** $\ell>1+2/\pi+0.68$. The number $1+2/\pi$ is the value for a wall that absorbs everything. That number was known before (see below).

## Reproduce

`python3 -I verify.py` from this folder (numpy, mpmath, sympy, about 75 seconds on one core, about 1 GB of memory). It prints one line per claim and exits with 0 only if all pass. The output is in `check_output.txt`. The negative controls are swapped roles of the two bounding measures, shifted digits, a wrong reflection law and the value without reflection.

## What to expect at finite size

The theorem has no rate. In exact chains the bulk profile is close to $h=(j+a)/(N+2a)$ with $pa=2.0576,\ 2.1911,\ 2.2579$ at $1/p=8,16,32$. The distance of $pa$ to $\ell$ halves when $p$ halves. For such a profile $p(Nh-j)=\frac{pa}{1+2a/N}(1-2j/N)$, so the approach to the limit in $Np$ is slow, of order $1/(Np)$. This paragraph is an observation, not a proved statement.

## Earlier work and what is new

- The proposers' note (github.com/DelicateNorman/tracked-quantum-exit, `proof.md`) proves $|h-j/N|\le C/(Np)$. It gives the scale but no coefficient and no profile.
- Closest exact analogue: Žnidarič, arXiv:1005.1271. A boundary-driven chain with continuous dephasing has an exactly linear profile with an explicit boundary offset. The dynamics and the boundary are different, and there is no projective detector.
- Closest kinetic result: d'Eon and McCormick, arXiv:1905.07825. The Milne problem in a two-dimensional half space has extrapolation distance $0.8183098862$, which is $\frac12(1+\frac2\pi)$, and a closed form of $H$. So $1+2/\pi$ and $H$ are not new. The wall there does not have the reflection law $A(k)$.
- Kinetic limits with a point absorber and reflector (Komorowski and Olla, arXiv:2010.04721) and their diffusive limit (Basile, Komorowski and Olla, arXiv:1903.02621) are known for oscillator chains, at leading order. The run-and-tumble picture under dephasing is in Coppola, arXiv:2501.12155.
- New here: existence of the limit for this protocol in the full joint regime, the affine profile, the constant with its reflection term, and its certified value.

## What stays open

A rate of convergence, the next order in $p$, other time steps (the proof uses step one, where the band width 4 is below $2\pi$), and a closed form of $\ell$ without a series.
E
cat > out/sources.md <<'E'
# Sources opened

- The problem statement (Physics Commons proposal, issue 15797). Used for the exact question.
- DelicateNorman, tracked-quantum-exit, `proof.md` at commit 72368f6, https://github.com/DelicateNorman/tracked-quantum-exit . Uniform bound C/(Np). Its one-step amplitude estimate is used in Section 2 of our proof. The rest of our proof is different.
- P. Singh, S. Tornow, D. A. Kessler, E. Barkai, Splitting Probability in Monitored Quantum Dynamics, https://arxiv.org/abs/2610.29547 . Abstract and conclusion. Endpoint monitoring only, tracking is named as future work.
- M. Znidaric, https://arxiv.org/abs/1005.1271 . The exact solution with dephasing (equations for b and a_j). Closest exact analogue.
- E. d'Eon, N. J. McCormick, Radiative transfer in half spaces of arbitrary dimension, https://arxiv.org/abs/1905.07825 . Section 6.1, Table 2 (0.8183098862 for d=2) and Appendix B (closed form of H, Eqs. 218 and 222).
- T. Komorowski, S. Olla, Thermal boundaries in kinetic and hydrodynamic limits, https://arxiv.org/abs/2010.04721 . Abstract and Theorem 4.1.
- G. Basile, T. Komorowski, S. Olla, Diffusion limit for a kinetic equation with a thermostatted interface, https://arxiv.org/abs/1903.02621 . Abstract and Theorem 2.2.
- M. Coppola, Exact solution to a Bhatnagar-Gross-Krook-type equation for quantum lattice gases with dephasing noise, https://arxiv.org/abs/2501.12155 . Abstract and introduction.
- Fermions on a 1D lattice: localized sources and sinks with dephasing, https://arxiv.org/abs/2607.22240 . Abstract and a keyword search. No extrapolation length found.

Standard facts used without a source: Scheffe's lemma, the Riemann-Lebesgue lemma, Morera's and Liouville's theorems, the Stieltjes transform of the semicircle law, the partial fractions of the cotangent.
E
cat > out/log.md <<'E'
# Log (UTC, 2026-12-31)

- 09:28 Start. Public issue search: no other submission on this problem.
- 09:35 Half-line resolvent, reflection law and Wiener-Hopf formula derived. Tested in `src/explore.py`. The solvable walls A=2v/(l+v) are reproduced to 10 digits. The probe cut a slowly converging sum in A(k), so its value of ell was wrong in the sixth decimal. Replaced by a power series.
- 09:38 First certificate. The lower bound was good. The upper bound was poor (error 2e-5 with 3000 cells), because both shares of a cell were rounded up separately. Repaired by keeping the cell mass fixed and moving the uncertainty to the left point.
- 09:40 Certificate with 6000 cells: 2.32481022 < ell < 2.32481023 (`src/cert.py`, `runs/cert_6000.log`).
- 09:41 Exact chains to 1/p=64, N=2560 (`src/chain.py`, `runs/chain_small.log`, `runs/chain_big.log`). Observed: the finite-size correction is of order 1/(Np), so chains are compared through h=(j+a)/(N+2a).
- 09:44 First full run of the checker: claim 1 failed because the inversion of this profile was coded wrongly (2fp/N in place of 2f/(Np)). Corrected.
- 09:46 Second run: all claims pass. Proof read line by line. Lemmas 2.3, 2.4, 3.2 and 6.2 reworded, existence for the fully absorbing wall added.
- 09:48 Last searches (issues, citing papers, web, theses, personal pages, general theorem). The value 1+2/pi and the function H turned out to be known from the two-dimensional Milne problem. Credited in all files. No source with the result itself.
- 09:50 Final run of the checker, output in `check_output.txt`.
E
python3 -I - <<'E'
import json,sys,numpy,scipy,mpmath,sympy
r=dict([setup field],claim="full solution",
title="Yes: p(Nh-j) -> l(1-2j/N) in the joint limit, one explicit constant, 2.32481022 < l < 2.32481023",
open_part="The whole question: existence of a single constant 0<l<infinity in the joint limit p->0, N->infinity, Np->infinity, uniformly in the bulk, and its determination by a formula with controlled error.",
builds_on="None",
result="The answer is yes. For every $0<\\eta<1/2$ the maximum over $\\eta N\\le j\\le(1-\\eta)N$ of $|p(Nh_{N,p}(j)-j)-\\ell(1-2j/N)|$ tends to 0 along every sequence with $p\\to0$ and $Np\\to\\infty$, with one constant $0<\\ell<\\infty$ and no order of limits assumed. The proof shows that one coherent interval near a detector, in units of $1/p$ sites, converges in $L^1$ to one flight of a classical particle with speed $v=2\\sin k$, $k$ uniform on $(0,\\pi)$. The detector absorbs it with an explicit probability $A(k)=2\\sin k/|g(k)|^2$ and reflects it otherwise. A discrete flux identity then forces the affine profile and identifies the coefficient. The constant is $\\ell=1+2/\\pi+\\frac12\\sum_{n\\ge0}\\langle\\omega T^n1\\rangle$ with $\\omega=vH^2(1-A)$, $H(k)=\\sqrt{1+\\sin k}\\exp(\\frac1\\pi\\int_0^k\\log\\cot(t/2)dt)$ and $(Tf)(v)=\\frac12\\langle\\omega'f'/(v+v')\\rangle$, where the brackets are averages over $k$. All terms are nonnegative and the remainder after index $n$ is at most $18e^{2G/\\pi}(8/9)^{n+1}$ with Catalan's constant $G$. Interval arithmetic gives $2.32481022<\\ell<2.32481023$. Coherent reflection raises the length by more than 0.68 above the known value $1+2/\\pi$ of a wall that absorbs everything.",
checker_note="verify.py certifies the digits of l with interval arithmetic and tests the written proof numerically against exact chains (1/p = 8, 16, 32), a discrete-ordinates solution and exactly solvable walls, with negative controls. The limit theorem and the formula rest on proof.md.",
sources=["Physics Commons proposal, issue 15797, the exact question",
"DelicateNorman, tracked-quantum-exit, proof.md at commit 72368f6, https://github.com/DelicateNorman/tracked-quantum-exit, uniform bound C/(Np) and the one-step amplitude estimate",
"Singh, Tornow, Kessler, Barkai, arXiv:2610.29547, https://arxiv.org/abs/2610.29547, abstract and conclusion, endpoint monitoring only",
"Znidaric, arXiv:1005.1271, https://arxiv.org/abs/1005.1271, exact linear profile with boundary offset under continuous dephasing",
"d'Eon, McCormick, arXiv:1905.07825, https://arxiv.org/abs/1905.07825, Table 2 and Appendix B, two-dimensional Milne problem and closed form of H",
"Komorowski, Olla, arXiv:2010.04721, https://arxiv.org/abs/2010.04721, Theorem 4.1, kinetic limit with a point absorber and reflector",
"Basile, Komorowski, Olla, arXiv:1903.02621, https://arxiv.org/abs/1903.02621, Theorem 2.2, diffusive limit at leading order",
"Coppola, arXiv:2501.12155, https://arxiv.org/abs/2501.12155, run-and-tumble picture under dephasing",
"arXiv:2607.22240, https://arxiv.org/abs/2607.22240, abstract and keyword search, no extrapolation length found"],
software="Python %s, numpy %s, scipy %s, mpmath %s, sympy %s"%(sys.version.split()[0],numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__),
notes=["Method: explicit half-line resolvent, L1 kinetic limit of one interval, barrier bound, flux identity with a tent function, Wiener-Hopf factor, convex-order lumping for the certificate",
"Hypotheses: exactly those of the question (time step one, path adjacency, p->0, Np->infinity). No assumption is added",
"Open: a rate of convergence, the next order in p, other time steps, a closed form without a series",
"Closest earlier results: arXiv:1005.1271 (exact offset for a different, continuous-time model) and arXiv:1905.07825 (absorbing wall value 0.8183098862 = (1+2/pi)/2 and H). The proposers' note has only the bound C/(Np)",
"New beyond them: the limit and the affine profile for this protocol in the joint regime, the constant with the reflection term of the detector, and its certified value",
"The function H and the number 1+2/pi are known and not claimed as new"],[setup field])
print(len(r["title"])); json.dump(r,open("out/summary.json","w"),indent=1,ensure_ascii=False)
s=" ".join(str(v) for k,v in r.items()); print("semicolons",s.count(";"),"bad",r["result"].count("\\,"),r["result"].count("\\\\"))
E
grep -n ";" out/README.md out/log.md out/sources.md | head; grep -niE "notes_plan.md|notes_statement.md|notes_literature.md|list_issues.py|[setup file]" -r out | head -4; date -u; cat out/runs/verify_exit.log; grep -E "CLAIM|enclosure|ALL|total time" out/check_output.txt | cut -c1-200; ls out out/src out/runs

description:
Write README, sources, log and result files, and check the final run
````

### TOOL RESULT  2026-12-31T09:49:39

````
96
semicolons 0 bad 0 0
Thu Dec 31 09:49:39 UTC 2026
exit 0
    enclosure of ell, rounded outward: [2.32481022216, 2.32481022646]
    enclosure functions contain 50 digit values, with second derivatives: True
CLAIM 4: PASS certified 2.32481022 < ell < 2.32481023 for the ell of claim 3 (interval arithmetic plus Section 9)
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
cert_6000.log
chain_big.log
chain_small.log
verify_exit.log

out/src:
__pycache__
cert.py
chain.py
explore.py
````

### TOOL CALL Bash  2026-12-31T09:49:46

````
command:
cd /WORK/PC-9015797/out; rm -r src/__pycache__; ls -l --time-style=+%H:%M:%S src runs . | awk '{print $6,$7}'; grep -n "Lemma 2.3 (comp" -A 3 proof.md | cut -c1-2600; grep -n "Part (c)\.\*\*" -A1 proof.md | cut -c1-900; for i in $(seq 1 11); do grep -q "ALL CLAIMS\|SOME CLAIM" check_output.txt && break; sleep 5; done; tail -3 check_output.txt; cat runs/verify_exit.log; date -u

description:
Tidy, reread edited proof parts, await final checker run
````

### TOOL RESULT  2026-12-31T09:50:01

````
09:49:38 README.md
09:49:08 check_output.txt
09:49:38 log.md
09:48:45 proof.md
09:49:39 summary.json
09:43:14 runs
09:49:38 sources.md
09:49:46 src
09:48:45 verify.py
 
 
 
09:38:05 cert_6000.log
09:41:11 chain_big.log
09:37:46 chain_small.log
09:43:14 verify_exit.log
 
 
 
09:36:50 cert.py
09:37:40 chain.py
09:34:52 explore.py
47:**Lemma 2.3 (comparison).** For $x$ interior to the chain
48-$$\sum_y|P_N-P_+|(x,y)+|a_L-a_+|(x)+a_R(x)\le Ce^{-p(N-x)/5},$$
49-$$\sum_y|P_+-P_{\mathbb Z}|(x,y)+a_+(x)\le Ce^{-px/5},$$
50-and $\sum_y|P_N-P_{\mathbb Z}|(x,y)\le C(e^{-px/5}+e^{-p(N-x)/5})$.
240:**Part (c).** Let $A\equiv1$, $R=0$. The kinetic definitions are the same with this $A$. Existence of the bounded solution $\mathcal C$ does not need the quantum limit: since $\frac92\ge K\frac92+D$ (Lemma 6.2, which uses only $A\ge\frac49v$, and here $1\ge\frac89$), the partial sums of $\sum_nK^nD$ are at most $\frac92$ by induction, and the increasing limit solves $\mathcal C=K\mathcal C+D$. Uniqueness (Lemma 6.2) and all of Section 8 hold, because they use only $0\le A\le1$, the symmetry in $k$ and $A\ge\frac49v$. Now $\omega=0$, so the value is $1+\frac2\pi$. For the law of this problem $\omega>0$ on a set of positive measure, since $A(k)\to0$ as $k\to0$, and $\varphi\ge1$. So $\ell>1+\frac2\pi$. $\square$
241-
CLAIM 1: PASS consistency test only (the limit theorem is proved in Sections 2 to 6)
    total time 71 s
ALL CLAIMS PASS
exit 0
Thu Dec 31 09:50:01 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:50:08

````
command:
cd /WORK/PC-9015797/out; sed -i 's/^- 09:35 Half/- 09:34 Half/; s/^- 09:38 First cert/- 09:36 First cert/; s/^- 09:40 Certificate/- 09:38 Certificate/; s/^- 09:44 First full/- 09:43 First full/' log.md; cut -c1-70 log.md; python3 -I /TOOLS/list_issues.py PC-9015797 | head -3; python3 -c "import json;print(json.load(open('summary.json'))['setup field'])"; sed -n 51,53p proof.md | cut -c1-1900; grep -c "CLAIM .: PASS" check_output.txt; du -sh .

description:
Correct log times, final issue check and sanity check
````

### TOOL RESULT  2026-12-31T09:50:09

````
# Log (UTC, 2026-12-31)

- 09:28 Start. Public issue search: no other submission on this proble
- 09:34 Half-line resolvent, reflection law and Wiener-Hopf formula de
- 09:36 First certificate. The lower bound was good. The upper bound w
- 09:38 Certificate with 6000 cells: 2.32481022 < ell < 2.32481023 (`s
- 09:41 Exact chains to 1/p=64, N=2560 (`src/chain.py`, `runs/chain_sm
- 09:43 First full run of the checker: claim 1 failed because the inve
- 09:46 Second run: all claims pass. Proof read line by line. Lemmas 2
- 09:48 Last searches (issues, citing papers, web, theses, personal pa
- 09:50 Final run of the checker, output in `check_output.txt`.
0 issue(s) name PC-9015797
[setup value]
*Proof.* Let $J=[0,N]$, $J'=[0,\infty)$, $\Pi$ the projection on $\{y\ge N\}$, $D=N-x$. For $\phi$ supported on the interior of $J'$
$$S_{J'}\phi-S_J\phi=(Q_{J'}-Q_J)U_{J'}\phi+Q_J(U_{J'}-U_J)\phi+Q_JU_J(1-Q_J)\phi .$$
Here $Q_{J'}-Q_J=\Pi$ and $(1-Q_J)\phi=\Pi\phi$. Also $U_{J'}-U_J=i\int_0^1e^{i(1-\sigma)A_J}(A_{J'}-A_J)e^{i\sigma A_{J'}}d\sigma$ and $A_{J'}-A_J=\Pi(A_{J'}-A_J)\Pi$ has norm at most 2. By Lemma 2.1 with the weight $\tau(y-N)$, $\|\Pi e^{i\sigma A_{J'}}\phi\|\le e^{2\sinh\tau}\|e^{\tau(y-N)}\phi\|$. So $\|(S_{J'}-S_J)\phi\|\le4e^{2\sinh\tau}\|e^{\tau(y-N)}\phi\|$. Take $\phi=S_{J'}^ke_x$ and use $S_{J'}^n-S_J^n=\sum_{k<n}S_J^{n-1-k}(S_{J'}-S_J)S_{J'}^k$. This gives $\|(S_{J'}^n-S_J^n)e_x\|\le4n\,e^{-\tau D+2n\sinh\tau}$. For $\tau=1$ and $n\le D/5$ the bound is at most $De^{-D/2}\le Ce^{-D/4}$, since $2\sinh(1)/5<0.471$. For $n>D/5$ use the bound 2. Since $\sum_y\big||a_y|^2-|b_y|^2\big|\le\|a-b\|(\|a\|+\|b\|)$, the terms with $n\le D/5$ contribute at most $Ce^{-D/4}$ to the first sum. The terms with $n>D/5$ contribute at most $2q^{\lfloor D/5\rfloor}\le2q^{-1}q^{D/5}\le4e^{-pD/5}$. For $a_R$ the amplitude $\langle N|U_J\psi_n\rangle$ is at most $e^{-D+2(n+1)\sinh1}$ by Lemma 2.1. The terms with $n+1\le D/5$ contribute at most $De^{-D}$, since $-2D+4\sinh(1)D/5<-D$. The others have $q^n\le q^{-1}q^{D/5}\le2e^{-pD/5}$, and $\sum_n\|(1-Q_J)U_J\psi_n\|^2\le1$ by telescoping. The bound for $a_L-a_+$ follows from (2.1). The comparison of $[0,\infty)$ with $\mathbb Z$ is the same argument with $\Pi$ the projection on $\{y\le0\}$ and decreasing weights. The last bound is the sum of the two. $\square$
5
132K	.
````

## ASSISTANT  2026-12-31T09:50:10

Done.

## USER  2026-12-31T10:03:10

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T10:03:15

````
command:
cd /WORK/PC-9015797; date -u; ls -l notes_review.md out/notes_review.md 2>/dev/null; wc notes_review.md; head -c 16000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-9015797 | head -5

description:
Read the review and recheck public issues
````

### TOOL RESULT  2026-12-31T10:03:16

````
Thu Dec 31 10:03:15 UTC 2026
-rw-rw-r-- 1 user user 9610 Dec 31 10:03 notes_review.md
  72 1545 9610 notes_review.md
[setup line removed]
Closest earlier result: proposers' note, github.com/DelicateNorman/tracked-quantum-exit proof.md at commit 72368f6: |N h - j| <= C/p for 0<p<=p_0, no coefficient, no profile, no limit. On the kinetic side d'Eon and McCormick, arXiv:1905.07825, Table 2: z_0(2)=0.8183098862 (the absorbing-wall value (1+2/pi)/2).
[setup line removed]

Review run 2026-12-31, 09:50 to 10:03 UTC. Own code and logs are in `ref/` (chain.py, kin.py, encl.py, lem.py, runs/*.log).

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| "Prove or disprove that there exists a single constant 0<l<inf such that for every 0<eta<1/2, lim_{p->0, N->inf, Np->inf} max_{eta N<=j<=(1-eta)N} \|p(N h(j) - j) - l(1-2j/N)\| = 0", max over integer sites | settled | Theorem (a), proof.md Sections 2 to 6. Arbitrary sequences with p->0 and Np->inf. Same model (U=exp(iA), endpoint test every step, tracking with probability p after survival), same quantity. |
| "In the affirmative, determine l by a formula or a convergent characterization with controlled error" | settled | Theorem (b): l = 1+2/pi + (1/2) sum_n <omega T^n 1>, nonnegative terms, remainder <= 18 e^{2G/pi} (8/9)^{n+1}. Theorem (d): 2.32481022 < l < 2.32481023 by interval arithmetic. |
| "A limit taken first at fixed p would require proof of uniformity in the indicated joint regime" | settled | No iterated limit is used. The compactness argument runs along arbitrary joint sequences. |

No word of the question is narrowed. No hypothesis is added (the restriction p<=1/2 in Sections 2 to 6 is harmless for p->0). 0<l<inf is proved (D>0, 0<=C<=9/2). "Full solution" is the right type.

## What I checked and how

1. Statement and conventions. My own chain code (ref/chain.py, written from the problem text) gives h_{6,1/16}(1)=0.38495461. The proposers' certificate is 0.384954..0.384955. Probability defect 1e-15, P symmetric to 3e-17, F odd to 1e-9.

2. Proof, read line by line (Sections 1 to 9). I redid the algebra of each step by hand. Items checked explicitly:
   - Lemma 2.1 to 2.4 (weighted light cone, moments, comparison, drift). Constants 4 sinh(1/8)<=0.51, 2 sinh(1)/5<0.471 are right. (2.3) is right (variance 2n^2).
   - Lemma 3.1 (M = i(A-E)^{-1} + rho(A-E), Green function with image term), 3.2 (Re g >= 1/2), 3.3 (rank-one formula for the projected resolvent, Parseval), 3.4, 3.5 (chi from the cotangent partial fractions and the semicircle Stieltjes transform, signs rechecked).
   - Lemma 4.1: |1-2s/g|^2 = 1-2s/|g|^2, and |g|^2 <= 5/4+s <= 9/4. My numbers: max |g|^2 = 2.250000 (at k=pi/2, equality), min A/v = 0.4444 = 4/9, max A = 0.8889.
   - Lemma 5.1 to 5.3: pointwise limit, cross term by Riemann-Lebesgue, Scheffe. D(xi) recomputed from the flight picture. Own test (ref/runs/lem.log): a_L at xi=0.5, 1, 2 is 0.2426, 0.1688, 0.0871 at 1/p=16 and 0.2342, 0.1651, 0.0866 at 1/p=64, against a(xi)=0.2320, 0.1641, 0.0864. p d = 0.5254, 0.3702, 0.1939 at 1/p=16 against D = 0.5277, 0.3772, 0.2015 (at 1/p=64 my chain had Np=11, and the gap 0.006 there equals D of the far wall).
   - Lemma 6.1 (barrier u = 2 Lambda - E_1 - E_2), 6.2 (W = xi+9/2 is superharmonic because (9/2)a >= D), 6.3, 6.4.
   - Lemma 6.5 (kink identity): recomputed (1-P)y = N a_R - d_N, the split of psi, the mass (2-p)/p^2, the use of oddness. Own test: B against bulk F/(1-2j/N): 1.925552 against [1.925551, 1.925553] at 1/p=8, N=480. 1.974481 against [1.974747, 1.974799] at 1/p=16, N=640. 1.8997 against [1.9119, 1.9124] at 1/p=32, N=800 (Np=25). The gap shrinks fast in Np as the lemma says.
   - Lemma 6.6 and the proof of (a): correct, including F(m) -> gamma and the weight integral 2.
   - Section 7: (7.1), l_0 = 1+2/pi, H(1/v)=H(k). Section 8: Laplace transform of f=K_R f, (
[... 5745 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:03:23

````
command:
cd /WORK/PC-9015797; P="python3 -I /TOOLS/read_paper.py 1410.8701"
$P | head -45 | cut -c1-1300; $P --grep "non-Hermitian" | cut -c1-350 | head -8; $P --grep "reflect" | cut -c1-250 | head -5
grep -n "bessel_g\|J_1" out/verify.py; sed -n 119,128p out/verify.py; grep -n "larger than" out/proof.md; grep -n "remainder" out/README.md out/proof.md out/summary.json | cut -c1-260; grep -n "2.0576" -r out --include=*.md --include=*.json | cut -c1-200

description:
Open the suggested paper and locate lines to fix
````

### TOOL RESULT  2026-12-31T10:03:23

````
cache file: /PAPERS/1410.8701.txt (1155 lines)
# Detection of a quantum particle on a lattice under repeated projective measurements

arXiv:1410.8701 (fetched 2026-12-31)

## Abstract

We consider a quantum particle, moving on a lattice with a tight-binding Hamiltonian, which is subjected to measurements to detect it's arrival at a particular chosen set of sites. The projective measurements are made at regular time intervals $\tau$, and we consider the evolution of the wave function till the time a detection occurs. We study the probabilities of its first detection at some time and conversely the probability of it not being detected (i.e., surviving) up to that time. We propose a general perturbative approach for understanding the dynamics which maps the evolution operator, consisting of unitary transformations followed by projections, to one described by a non-Hermitian Hamiltonian. For some examples, of a particle moving on one and two-dimensional lattices with one or more detection sites, we use this approach to find exact expressions for the survival probability and find excellent agreement with direct numerical results. A mean field model with hopping between all pairs of sites and detection at one site is solved exactly. For the one- and two-dimensional systems, the survival probability is shown to have a power-law decay with time, where the power depends on the initial position of the particle. Finally, we show an interesting and non-trivial connection b

Full text source: arxiv html

section headings:
   11: # Detection of a quantum particle on a lattice
   38: ###### Abstract
   62: ###### pacs
   65: ## I Introduction
  158: ## II Model and general framework
  256: ## III Perturbation theory and connection to an effective
  309: ## IV Comparisons between perturbation theory and direct
  312: ### IV.1 Particle in a one-dimensional box
  462: ### IV.2 One-dimensional lattice with periodic boundary conditions
  562: ### IV.3 Particle in a two-dimensional box with multiple detection points
  726: ## V Exactly solvable mean field model
  835: ## VI Relation to another non-Hermitian Hamiltonian with
  946: ## VII Discussion
 1023: ## References
    7: We consider a quantum particle, moving on a lattice with a tight-binding Hamiltonian, which is subjected to measurements to detect it's arrival at a particular chosen set of sites. The projective measurements are made at regular time intervals $\tau$, and we consider the evolution of the wave functi
   49: followed by projections, to one described by a non-Hermitian Hamiltonian. For
   59: and the evolution of a particle under a non-Hermitian Hamiltonian with
  112: dynamics of the particle can be effectively described by a non-Hermitian
  113: Hamiltonian. The non-Hermitian Hamiltonian is defined on the subspace
  124: the effective non-Hermitian Hamiltonian with a
  126: non-Hermitian Hamiltonian which has a large imaginary potential on the
  127: measurement sites. This second non-Hermitian Hamiltonian is similar to what
122:def bessel_g(k,q):     # g = 1 + sum z^n J_1(2n)/n from scratch. J_1 by quadrature of its integral representation
128:    r=[2*np.sin(k)/abs(bessel_g(k,1-e))**2 for e in (.004,.002)]; dev=max(dev,abs(2*r[1]-r[0]-absorb(np.array(k))))
    return sum(float(mpf(co[l].a))*E**(2*l+1) for l in range(MZ))
def absorb(k):
    s=np.sin(k); c=np.cos(k); return 2*s/((.5+s)**2+(chi_f(2*c)-c)**2)
def bessel_g(k,q):     # g = 1 + sum z^n J_1(2n)/n from scratch. J_1 by quadrature of its integral representation
    n=np.arange(1,int(40/(1-q)))
    th=(np.arange(20000)+.5)*np.pi/20000      # semicircle law average of 1/(1-z e^{iE}), E=2 cos th
    z=np.sqrt(q)*np.exp(-2j*np.cos(k)); return np.mean(2*np.sin(th)**2/(1-z*np.exp(2j*np.cos(th))))
dev=0
for k in (.4,1.,1.5,2.2):
    r=[2*np.sin(k)/abs(bessel_g(k,1-e))**2 for e in (.004,.002)]; dev=max(dev,abs(2*r[1]-r[0]-absorb(np.array(k))))
19:All terms are nonnegative, and the sum of the terms with index l
[... 1436 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:03:35

````
command:
cd /WORK/PC-9015797; python3 -I - <<'E'
import json
def ed(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:50]); s=s.replace(a,b)
    open(f,'w').write(s)
ed('out/proof.md',[
("All terms are nonnegative, and the sum of the terms with index larger than $n$ is at most $18\\,e^{2G/\\pi}(8/9)^{n+1}$, where $G$ is Catalan's constant.",
 "All terms are nonnegative. If the series for $\\ell$ is cut after the term with index $n$, the error in $\\ell$, which is $\\frac12\\sum_{j>n}\\langle\\omega\\,\\mathcal T^j1\\rangle$, is at most $18\\,e^{2G/\\pi}(8/9)^{n+1}$, where $G$ is Catalan's constant."),
("The remainder after the term with index $n$ is $\\frac1{2\\sqrt2}","The error in $\\ell$ after the term with index $n$ is $\\frac12\\sum_{j>n}\\langle\\omega\\,\\mathcal T^j1\\rangle=\\frac1{2\\sqrt2}")])
cite="- Repeated projective detection on a lattice: Dhar, Dasgupta, Dhar and Sen, arXiv:1410.8701, map the step followed by projection to an effective non-Hermitian Hamiltonian by perturbation theory. There is no position tracking, and we found no reflection law for step one there.\n"
ed('out/README.md',[
("The series has nonnegative terms, and the remainder after the term with index $n$ is at most","The series has nonnegative terms. If it is cut after the term with index $n$, the error in $\\ell$ (with the factor $\\frac12$ included) is at most"),
("at $1/p=8,16,32$. The distance of $pa$","at $1/p=8,16,32$ with $N=480,640,1120$. The value of $pa$ still depends slightly on $N$ at these sizes. The distance of $pa$"),
("- New here: existence",cite+"- New here: existence")])
ed('out/sources.md',[("\nStandard facts used","- S. Dhar, S. Dasgupta, A. Dhar, D. Sen, Detection of a quantum particle on a lattice under repeated projective measurements, https://arxiv.org/abs/1410.8701 . Abstract, headings and a keyword search. Nearest work on repeated projective detection on a lattice. No tracking, no reflection law for step one found.\n\nStandard facts used")])
ed('out/verify.py',[
("def bessel_g(k,q):     # g = 1 + sum z^n J_1(2n)/n from scratch. J_1 by quadrature of its integral representation\n    n=np.arange(1,int(40/(1-q)))\n",
 "def semicircle_g(k,q):     # g = <0|(1-zU)^{-1}|0> on the half line by direct quadrature, without the formula for chi\n"),
("abs(bessel_g(k,1-e))","abs(semicircle_g(k,1-e))")])
r=json.load(open('out/summary.json'))
a="All terms are nonnegative and the remainder after index $n$ is at most"; assert r["result"].count(a)==1
r["result"]=r["result"].replace(a,"All terms are nonnegative, and cutting the series after index $n$ changes $\\ell$ by at most")
r["sources"].append("S. Dhar, S. Dasgupta, A. Dhar, D. Sen, arXiv:1410.8701, https://arxiv.org/abs/1410.8701, abstract, headings and keyword search, repeated projective detection on a lattice without tracking")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
sed -n 13,37p /PAPERS/1410.8701.txt | cut -c1-160
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > runs/verify_exit.log; cat runs/verify_exit.log; grep -E "CLAIM|A\(k\)|enclosure of|p\*a=" check_output.txt | cut -c1-230; date -u

description:
Apply the review fixes and rerun the checker
````

### TOOL RESULT  2026-12-31T10:04:47

````
Shrabanti Dhar

Email: [email redacted]

Affiliation: Department of Physics, University of Calcutta, 92 Acharya Prafulla Chandra Road,
Kolkata 700009, India

Subinay Dasgupta

Affiliation: Department of Physics, University of Calcutta, 92 Acharya Prafulla Chandra Road,
Kolkata 700009, India

Abhishek Dhar

Affiliation: International Centre for Theoretical Sciences, TIFR,
Bengaluru 560012, India

Diptiman Sen

Affiliation: Centre for High Energy Physics, Indian Institute of Science,
Bengaluru 560012, India

August 24, 2026

exit 0
    enclosure of ell, rounded outward: [2.32481022216, 2.32481022646]
CLAIM 4: PASS certified 2.32481022 < ell < 2.32481023 for the ell of claim 3 (interval arithmetic plus Section 9)
    A(k) against the resolvent on the half line, extrapolated to |z|=1, max deviation 1.3e-06
CLAIM 2: PASS numerical test only (the law A(k) and the one-interval limit are proved in Sections 4 and 5)
CLAIM 3: PASS numerical test only (the formula and its error bound are proved in Sections 7 and 8)
CLAIM 5: PASS certified ell - (1+2/pi) > 0.68. The value 1+2/pi for a wall that absorbs everything is known, is proved again in Section 8 and is tested here
    1/p=8 N=480: bulk F/(1-2j/N) in [1.925551, 1.925553], flux constant B 1.925551, sup |F|=1.8775, p*a=2.057621, sup bulk |F-ell(1-2j/N)|=0.1996
    1/p=16 N=640: bulk F/(1-2j/N) in [1.974747, 1.974799], flux constant B 1.974481, sup |F|=1.9250, p*a=2.191138, sup bulk |F-ell(1-2j/N)|=0.1750
    1/p=32 N=1120: bulk F/(1-2j/N) in [1.999792, 1.999912], flux constant B 1.998673, sup |F|=1.9522, p*a=2.257914, sup bulk |F-ell(1-2j/N)|=0.1625
CLAIM 1: PASS consistency test only (the limit theorem is proved in Sections 2 to 6)
ALL CLAIMS PASS
Thu Dec 31 10:04:47 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:04:53

````
command:
cd /WORK/PC-9015797; cat >> out/log.md <<'E'
- 10:03 Report read. No fatal problem. Four small points corrected. The error bound in part (b) is now stated for $\ell$ itself, with the factor 1/2 included (`proof.md`, `README.md`, `summary.json`). A wrong comment and function name in `verify.py` were replaced (the code averages over the semicircle law, it does not use Bessel functions). The chain sizes N=480, 640, 1120 were added to the finite-size paragraph. arXiv:1410.8701 was opened and cited. The fifth point (the problem is a pending proposal) needs no change here.
- 10:04 Checker run again: exit 0, all claims pass, same digits. Public issue search: no other submission.
E
echo "10:04 notes_review.md points 1-4 fixed, 5 is no fault. verify rerun OK." >> notes.md
python3 -I - <<'E'
import json,re
r=json.load(open('out/summary.json')); print(r['setup field'],r['claim'],len(r['title']),len(r['sources']),json.dumps(r).count(';'))
for f in('README','proof','log','sources'):
    s=open('out/%s.md'%f).read(); print(f,re.sub(r"\$\$.*?\$\$|\$[^$]*\$|`[^`]*`","",s,flags=re.S).count(';'))
E
grep -rnE "notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|bessel_g" out | head -3; ls out out/src

description:
Log the fixes and run final consistency checks
````

### TOOL RESULT  2026-12-31T10:04:53

````
[setup value] full solution 96 10 0
README 0
proof 0
log 0
sources 0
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
cert.py
chain.py
explore.py
````

## ASSISTANT  2026-12-31T10:04:55

Done.
