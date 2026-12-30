# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91477. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T01:51:01 to 2026-12-30T02:42:17.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-30T01:51:01

[Instruction text removed. It starts the work on PC-91477 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T01:51:04

````
command:
cd /WORK/PC-9014367; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-9014367 | head -40
````

### TOOL RESULT  2026-12-30T01:51:04

````
Wed Dec 30 01:51:04 UTC 2026
.:
total 168
drwxrwxr-x    6 user user  4096 Dec 30 01:51 .
drwxrwxr-x 1474 user user 69632 Dec 30 01:51 ..
-rw-rw-r--    1 user user  5674 Dec 30 01:01 notes_statement.md
-rw-rw-r--    1 user user 10316 Dec 30 01:46 code_search.md
drwxrwxr-x    9 user user  4096 Dec 30 01:50 dl
drwxrwxr-x    2 user user  4096 Dec 30 00:55 input
drwxrwxr-x    2 user user  4096 Dec 30 01:01 out
-rw-rw-r--    1 user user  5106 Dec 30 01:01 notes_plan.md
-rw-rw-r--    1 user user  7106 Dec 30 01:50 notes_literature.md
-rw-rw-r--    1 user user  1818 Dec 30 00:59 probe.py
-rw-rw-r--    1 user user  2159 Dec 30 01:00 probe2.py
drwxrwxr-x    3 user user  4096 Dec 30 01:47 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 30 00:55 .
drwxrwxr-x 6 user user 4096 Dec 30 01:51 ..
-rw-rw-r-- 1 user user    2 Dec 30 00:55 accepted_results.json
-rw-rw-r-- 1 user user 6529 Dec 30 00:55 problem.json
-rw-rw-r-- 1 user user  856 Dec 30 00:55 proposal_comments.md
-rw-rw-r-- 1 user user 6810 Dec 30 00:55 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 30 00:55 related_index.md
-rw-rw-r-- 1 user user    2 Dec 30 00:55 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 30 01:01 .
drwxrwxr-x 6 user user 4096 Dec 30 01:51 ..
-rw-rw-r-- 1 user user  671 Dec 30 01:50 log.md
-rw-rw-r-- 1 user user 2010 Dec 30 01:50 sources.md
   60   877  5674 notes_statement.md
   67   266 10316 code_search.md
   65   848  5106 notes_plan.md
   45  1091  7106 notes_literature.md
    0     1     2 input/accepted_results.json
    8   631  6529 input/problem.json
   14   140   856 input/proposal_comments.md
   97   762  6810 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  514  7028 57020 total
[setup line removed]

## Main target
Theorem. For every a>0 and lambda>0 the period-h function P in F(s)/H(s) = P(log s) + o(1) is nonconstant. Hence liminf F/H < limsup F/H
for all parameters, with no exceptional pair. The answer to the question is YES.
Expected stronger form from the same proof: P extends analytically to |Im x|<pi/2 and is UNBOUNDED there as |Im x| -> pi/2.

## What counts as settled
A complete proof for all a, lambda > 0. A finite grid or an interval of rates does not count. The equivalent moment form
(E(X/X0)^{2n} normalised never converges) then follows from the note's moment formula.

## Routes
Notation: q=e^{-h}, p=e^{-lambda pi}, c=lambda sqrt(pi)/2, M=2(1+q)/(1+a^2), 2X0=M/(1-q), u=(F_+,F_-), u(s)=N(s)u(qs).

### Route A (recommended): boundary growth in the complex phase
Suppose P is constant (or only bounded in the strip).
1. [routine] The note's scaled matrix satisfies T_s = Pi + O(|s|^{-eta}) uniformly in D = {Re s >= C log|s|, |s|>=s0}, C large. Uses oscillatory
   (van der Corput) bounds valid for Re s>=0, and det for the C_s entry. So F/H -> P(log s) in the strip |Im x|<pi/2, P is analytic there, and P constant
   on the reals gives the same constant in the strip.
2. [known/easy] Lower bound. For Re s>=0 the entries of N are at most 1 in modulus and |det N| = p^2 e^{-M Re s}, so |u(qs)| <= 2 p^{-2} e^{M Re s}|u(s)|.
   Iterating down to |s|~1: |u(s)| >= c0 |s|^{-kappa} e^{-2X0 Re s}. (On the compact start set u is nonzero since N is invertible and u(0)=(1,1).)
3. [routine] Recessive solution R on D: R(s/q)=N(s/q)R(s), analytic, R2/R1 ~ -c s^{-1/2},
[... 3480 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:51:05

````
command:
cd /WORK/PC-9014367; head -c 9000 notes_statement.md; echo; echo ------; head -c 9000 notes_literature.md; ls [agent-state path redacted] 2>/dev/null
````

### TOOL RESULT  2026-12-30T01:51:05

````
# Brief: PC-9014367 (pending proposal #14367, placeholder number)

## Exact statement
X stationary, X'' + 2a X' + (1+a^2) X = sigma(t), a>0. sigma=+-1 flips at rate lambda>0 (Poisson). h=pi a, X0=coth(h/2)/(1+a^2), F(s)=E exp[-s(X0-X)].
H(s)=exp[-(log s)^2/(4h) + b log s], b = 1/4 + (log(lambda sqrt(pi)) - lambda pi)/h. Natural logs.
Question: for EVERY fixed a, lambda>0, is liminf F/H < limsup F/H (s->inf)?
Success = proof for all a, lambda, or one pair with all phases equal. Expected answer: yes, always.

## Bar
Note, dl/note/proof.md (pinned commit 9daf6b4f, only commit in the repo when checked):
- Theorem 1 (sec 3): F/H = P(log s)+O(s^{-1/4}), P>0 continuous, period h.
- Theorem 2 (sec 5): P nonconstant for small lambda at fixed a. Exceptional rates have no accumulation point in (0,inf).
- Sec 6: a=2, 1/1000<=lambda<=1/100 has P(log 1500)>1.37 P(log 100). Ratio in [3.68,3.77] at lambda=1/100.
Open: whether any exceptional pair exists. Quote: "We do not know whether any exceptional pair exists." (input/proposal_issue.md)

## Setup formulas (note secs 1-3)
- X = int_0^inf e^{-at} sin t sigma(t) dt. f(t)=2e^{-at} sin t on [0,pi], M=int f=2(1+q)/(1+a^2), q=e^{-h}, 2X0=M/(1-q), p=e^{-lambda pi}, c=lambda sqrt(pi)/2.
- F_+-: transform given sigma(0)=+-1. F=(F_+ + F_-)/2. u=(F_+,F_-)^T, u(s)=N(s)u(qs), N=p[[B,A],[C,D]], entries entire in s.
- AC-BD=e^{-sM}, so det N(s) = -p^2 e^{-sM}.
- A = 1+small, B ~ c/sqrt(qs), D ~ c/sqrt(s). H(s)/H(qs)=2pc/sqrt(qs).
- Y=H^{-1}(F_+, sqrt(s)F_-/c), Y(s)=T_s Y(qs), T_s=sqrt(qs)/(2c) [[B, cA/sqrt(qs)],[sqrt(s)C/c, D/sqrt(q)]] -> Pi=[[1,1],[1,1]]/2.

## Proof plan (assume P constant, or just bounded in the strip, and get a contradiction)
D={Re s>=C log|s|, |s|>=s0, 0<=arg s<pi/2}. x=log s, delta=pi/2-Im x.
1. T_s=Pi+O(|s|^{-eta}) uniformly on D.
   - Expand in the number of flips. Terms with phase s*int f. Endpoints 0 and pi are nondegenerate critical points of int f, so van der Corput gives O(|s|^{-1/2})
     uniformly for Re s>=0. Each extra pair of flips gains another |s|^{-1/2}.
   - B main term is the half Gaussian at t=pi. The other endpoint gives e^{-sM}|s|^{-1/2}, small in D when CM is large.
   - Get C from C=(e^{-sM}+BD)/A. This needs |s| e^{-M Re s} small, so take CM>=2 at least (probe used 3).
   - The note's bound J_s=O(s^{-1/2}) is for real s. With Re s in place of s it is too weak near the imaginary direction.
   - Consequence: P analytic in |Im x|<pi/2, F_+/H -> 2P up to the note's normalisation, convergence locally uniform. P constant on R => constant in the strip.
2. For Re s>=0 entries of N are <=1 in modulus. |u(qs)|<=2p^{-2}e^{M Re s}|u(s)|. Iterate: |u(s)|>=c0|s|^{-kappa}e^{-2X0 Re s}. Also |u|<=sqrt2.
   Start set q<=|s|<=1, Re s>=0: u nonzero there because N(s) is invertible and u(0)=(1,1).
3. Recessive solution on D: R(s)=lim of N(s/q)^{-1}...N(s/q^n)^{-1} e, times scalar normalisers. With E0(s)=e^{-2X0 s}H(s)^{-1}s^{k}e^{i pi x/h}
   (k explicit, from p^2; the last factor handles the minus sign in det N), R=E0*(R^1,R^2), R^1->const nonzero, R^2 ~ -c s^{-1/2}R^1. Work out k with care.
4. W=u_1R_2-u_2R_1, W(s)=det N(s)W(qs), so W=(explicit)*P(x). P bounded => |W|<=|s|^K e^{-2X0 Re s}.
   b=u_1/R_1. b(s/q)-b(s) = -N_12(s/q)W(s)/(R_1(s)R_1(s/q)).
5. Window: delta in [q^{j+2},q^j], |s| ~ eps j^2 q^{-j} over one period of Re x (length h), so Re s ~ eps j^2 (up to constants), which is >=C log|s| for j large.
   Since log|s| ~ jh, |u|>=e^{-eps1 j^2}, while |H|=e^{-(h/4)j^2(1+o(1))}. From u=bR+(0,-W/R_1): b nonzero, and b(s/q)/b(s)=1+O(e^{-c1 j^2}).
6. m_j(delta)=mean of log|b| over the period. Cauchy-Riemann: m_j' = +-2 pi N_j/h + O(e^{-c1 j^2}), N_j integer, constant in delta, and N_j=N_{j+1} on overlaps.
   m_{j+1}-m_j=O(e^{-c1 j^2}). So m stays bounded as delta->0.
7. log|b|<=log|u|-log|R_1| <= -(h/4)j^2(1+o(1))+O(eps j^2) -> -inf. Contradiction. P is unbounded near |Im x|=pi/2, so nonconstant for every a, lambda.
Then P real, continuous, periodic, nonconstant gives liminf<li
[... 8787 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:51:08

````
command:
cd /WORK/PC-9014367; cat input/proposal_comments.md; sed -n 1,97p input/proposal_issue.md; cat out/log.md out/sources.md; ls -R dl | head -40; wc dl/note/proof.md
````

### TOOL RESULT  2026-12-30T01:51:08

````
# Comments on proposal #14367 (1)

## Schuture, 2026-12-30T00:25:50Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>
# [Newly posed problem] Does the half period always survive in the extreme statistics of a trapped run-and-tumble particle?

### Origin

Newly posed from my own research

### Field

Statistical physics — extreme fluctuations of an inertial active particle

### Statement

Let $X$ be the stationary position of a damped oscillator driven by a symmetric two-state force,
$$
 \ddot X+2a\dot X+(1+a^2)X=\sigma(t),\qquad a>0 .
$$
The sign $\sigma(t)$ takes values $\pm1$ and changes at each event of a Poisson process of fixed rate $\lambda>0$. There is no other noise. The damped angular frequency is one.

Write
$$
 h=\pi a,\qquad X_0=\frac{\coth(h/2)}{1+a^2},
 \qquad F(s)=\mathbb E\exp[-s(X_0-X)],\quad s>0 .
$$
Here $X_0$ is the right endpoint of the stationary support. Use natural logarithms and put
$$
 H(s)=\exp\left[-\frac{(\log s)^2}{4h}+
 \left(\frac14+\frac{\log(\lambda\sqrt{\pi})-\lambda\pi}{h}\right)\log s\right].
$$

**For every fixed $a,\lambda>0$, does**
$$
 \liminf_{s\to\infty}\frac{F(s)}{H(s)}
      <\limsup_{s\to\infty}\frac{F(s)}{H(s)}
$$
**hold?**

### Best known result

Our [14-page note](https://github.com/DelicateNorman/active-oscillator-edge/blob/9daf6b4f4855df9cfff4058cc9e638be919edf69/proof.pdf) gives partial results for review. We prove
$$
 F(s)/H(s)=P(\log s)+O(s^{-1/4})
$$
with $P$ positive, continuous and periodic of period $h$. A constant function is allowed by this assertion. We prove that at every fixed $a>0$ the function is nonconstant for all sufficiently small positive switching rates. The possible exceptional rates have no accumulation point in $(0,\infty)$.

At $a=2$ and every $1/1000\le\lambda\le1/100$ we obtain $P(\log 1500)>1.37 P(\log 100)$. At $\lambda=1/100$ the ratio lies between $3.68$ and $3.77$. We do not know whether any exceptional pair exists.

### What has been tried

Evolution over a half period interchanges the favorable force signs and rescales $s$ by $e^{-h}$. After separate normalization of the two conditional transforms, the transition matrices approach a projection of rank one with summable errors. This gives the phase function and analyticity in the switching rate. A small-rate estimate using paths with few flips separates two phases. Analyticity then limits the possible exceptions but does not remove them.

### Why it matters

Near the largest possible displacement the drive must follow the changing sign of the impulse response. The question asks if this timing leaves an observable signature after averaging over all random switching histories. The same signature appears in ordinary even position moments, without measuring the force sign. At $s_n=2n/X_0$ we have
$$
 \mathbb E[(X/X_0)^{2n}]/(2H(s_n))=P(\log s_n)+O(n^{-1/4}).
$$
Thus an equivalent question asks whether this sequence always fails to converge.

### How an answer can be checked

At any fixed parameters it suffices for a positive instance to separate two phase values by rigorous bounds. Equations (4)–(6) bound the infinite product error. A universal positive answer must cover every positive damping and rate. A counterexample must establish equality of all phases at one pair of posi
[... 6698 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:51:09

````
command:
cd /WORK/PC-9014367; sed -n 1,260p dl/note/proof.md; python3 -I /TOOLS/list_issues.py --help | head -20
````

### TOOL RESULT  2026-12-30T01:51:09

````
# Can switching erase the period at the edge of an active oscillator?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)

## Question

Consider the stationary solution in dimensionless units of
$$
           \ddot X+2a\dot X+(1+a^2)X=\sigma(t),\qquad a>0 ,
$$
where $\sigma$ takes values $\pm1$ with equal stationary probabilities and changes sign at each event of a Poisson process of rate $\lambda>0$. There is no further noise. Set
$$
   h=\pi a,\qquad q=e^{-h},\qquad X_0=\frac{1+q}{(1-q)(1+a^2)}.
$$
This is the largest position in the stationary support. Study the edge by the transform
$$
 F(s)=\mathbb E\exp[-s(X_0-X)],\qquad s>0 .
$$
Define the positive normalizing function
$$
 H(s)=\exp\left(-\frac{(\log s)^2}{4h}+b\log s\right),
 \qquad b=\frac14+\frac{\log(\lambda\sqrt{\pi})-\pi\lambda}{h}.
$$

**For every fixed $a,\lambda>0$, is**
$$
     \liminf_{s\to\infty}F(s)/H(s)
          <\limsup_{s\to\infty}F(s)/H(s)\ ?
$$

The oscillator rings at angular frequency one. During one half oscillation its impulse response changes sign and loses a factor $q$ in magnitude. Large positive displacements require the sign changes of the force to track that motion. The question asks if the half-period always remains visible in the extreme statistics.

\newpage

## Results for review

**Theorem 1.** There is a positive continuous $h$-periodic function $P$ such that
$$
                 F(s)/H(s)=P(\log s)+O(s^{-1/4}).
$$
At each fixed $a$ and phase, $P$ is real analytic in $\lambda>0$. In particular the question is exactly whether $P$ is nonconstant. The period $h$ need not be a minimal period in this statement.

**Theorem 2.** For each $a>0$, the answer is yes for all sufficiently small positive switching rates. More generally at each fixed $a$ the set of possible exceptions has no accumulation point in $(0,\infty)$.

**Theorem 3.** At $a=2$ the following comparison holds for every $1/1000\le\lambda\le1/100$:
$$
              P(\log 1500)>1.37\,P(\log 100).
$$
At $\lambda=1/100$ the ratio lies strictly between $3.68$ and $3.77$.

**Moment version.** With $s_n=2n/X_0$ the same phase is recovered from the even position moments:
$$
     \frac{\mathbb E (X/X_0)^{2n}}{2H(s_n)}
                 = P(\log s_n)+O(n^{-1/4}).
$$
Thus the question is equivalent to nonconvergence of this normalized moment sequence.

The first two theorems and the moment version are analytic. The third includes ball arithmetic. The comparison at a single rate uses direct propagation of a two-state process as a second method.

\newpage

# 1. Response and half periods

The two characteristic roots are $-a\pm i$. Convolution with the decaying impulse response, followed by time reversal of the stationary reversible sign process, gives the representation in law
$$
           X=\int_0^\infty e^{-at}\sin t\,\sigma(t)\,dt .
$$
Put
$$
     f(t)=2 e^{-at}\sin t\quad(0\le t\le\pi),\qquad
     M=\int_0^\pi f(t)\,dt=\frac{2(1+q)}{1+a^2}.
$$
Integrating the absolute impulse response gives $M/(2(1-q))=X_0$. This bound is sharp. On any finite number of half periods the process has positive probability of starting positive and switching once in arbitrarily small neighborhoods of the internal nodes and nowhere else. The remaining displacement error after $k$ half periods is at most $2X_0q^k$. Exact attainment has probability zero since it would require a switch exactly at the first node.

Write $F_\pm$ for the same transform conditional on the initial sign. On the first half period the loss is the integral of $f$ while the sign is negative. On the next, the roles of the signs interchange and the cost scale is multiplied by $q$.

With $p=e^{-\lambda\pi}$, write the weighted transition matrix on the first half period as
$$
       p\begin{pmatrix}A_s&B_s\\D_s&C_s\end{pmatrix}.
$$
Rows index initial signs and columns final signs, positive first. The weight is the exponential of minus $s$ times the loss on this interval. The Markov property gives
$$
 \binom{F_+(s)}{F_-(s)}
 =p\begi
[... 9410 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:51:09

````
command:
cd /WORK/PC-9014367; cat probe.py probe2.py; ls runs; tail -5 runs/*.log | head -80
````

### TOOL RESULT  2026-12-30T01:51:09

````
# P(x+i theta) = lim F/H along spirals s q^-n, theta -> pi/2.  u=(u_plus,u_minus), u(s)=M(s) J u(q s)
import sys, numpy as np
a,lam=float(sys.argv[1]),float(sys.argv[2])
h=np.pi*a; q=np.exp(-h); A=(1+q)/(1+a*a); b=.25+(np.log(lam*np.sqrt(np.pi))-lam*np.pi)/h
def mats(s,N):
    # ordered product of exp of 2nd-order (midpoint-averaged) generators, vectorised in s
    t=np.linspace(0,np.pi,N+1); G=lambda t:(1-np.exp(-a*t)*(np.cos(t)+a*np.sin(t)))/(1+a*a)
    dG=np.diff(G(t)); dt=np.pi/N; K=s.size
    M=np.zeros((K,2,2),complex); M[:,0,0]=M[:,1,1]=1
    l=lam*dt
    for g in dG:
        d=s*g; r=np.sqrt(d*d+l*l); c=np.cosh(r); sh=np.where(abs(r)>1e-12,np.sinh(r)/np.where(r==0,1,r),1)
        e=np.exp(-l-d)
        E00=e*(c+d*sh);E11=e*(c-d*sh);E01=e*l*sh
        m0=M[:,:,0].copy();m1=M[:,:,1].copy()
        M[:,:,0]=m0*E00[:,None]+m1*E01[:,None]; M[:,:,1]=m0*E01[:,None]+m1*E11[:,None]
    return M
def step(u,M): return np.einsum('kij,kj->ki',M,u[:,::-1])
def logH(z): return -z*z/(4*h)+b*z
K=int(sys.argv[3]) if len(sys.argv)>3 else 24
print("a",a,"lam",lam,"h",h,"b",b)
for de in [np.pi/2,.8,.4,.2,.1,.05,.02,.01]:
    top=max(3e3,60/de*3); n=int(np.ceil(np.log(top/1e-7)/h))
    x0=np.log(top)-n*h+np.arange(K)*h/K; th=np.pi/2-de
    u=np.ones((K,2),complex); out=[]; Y=1/(1+a*a)*0
    for k in range(n+1):
        z=x0+k*h+1j*th; s=np.exp(z); N=int(min(24000,max(400,6*abs(s).max()**.75)))
        u=step(u,mats(s,N)); out.append(u[:,0]/np.exp(logH(z)))
    P=out[-1]; Pp=out[-2]
    ph=np.unwrap(np.angle(np.append(P,P[0]))); w=(ph[-1]-ph[0])/2/np.pi
    print("delta %.3f |P| min %.6g max %.6g  max/min %.8f  winding %.3f  mean log|P| %.4f  pred L^2/4h %.3f  conv %.1e"%(de,abs(P).min(),abs(P).max(),abs(P).max()/abs(P).min(),w,np.log(abs(P)).mean(),np.log(1/de)**2/4/h,np.max(abs(P/Pp-1))),flush=True)
import sys, numpy as np
src=open('probe.py').read().split('K=int(')[0]
exec(src)
c=lam*np.sqrt(np.pi)/2; p=np.exp(-lam*np.pi); m=2*A
print("a",a,"lam",lam)
# (i) T_s - Pi on Re s = C log|s|, C=3/m, and step-size check
S=np.array([1e2,3e2,1e3,3e3,1e4,3e4,1e5]); res=[]
for N in (12000,24000):
    s=3/m*np.log(S)+1j*S; M=mats(s,N)/p
    Aa,B,D,C=M[:,0,0],M[:,0,1],M[:,1,0],M[:,1,1]
    T=np.stack([B,c*Aa/np.sqrt(q*s),np.sqrt(s)*C/c,D/np.sqrt(q)],1)*(np.sqrt(q*s)/2/c)[:,None]
    err=abs(T-.5); res.append(err)
print("T-Pi entries (++,+-,-+,--) at |s|",S); print(np.array2string(res[1],precision=4)); print("step check",abs(res[0]-res[1]).max())
print("sqrt|s|*max err",np.sqrt(S)*res[1].max(1))
# (ii) |u(iy)| lower power law and exact inequality |u(iqy)|<=2 e^{2 lam pi}|u(iy)|  ; and same on Re s = C log|s|
for lab,C0 in (("imag axis",0.),("Re s=3/m log|s|",3/m)):
    Y=np.exp(np.linspace(np.log(3e4)-h,np.log(3e4),17)); sT=C0*np.log(Y)+1j*Y
    n=int(np.ceil(np.log(3e4/1e-7)/h)); u=np.ones((17,2),complex); L=[]
    for k in range(n,-1,-1):
        s=sT*q**k; N=int(min(16000,max(400,6*abs(s).max()**.75))); u=step(u,mats(s,N)); L.append(np.linalg.norm(u,axis=1))
    print(lab,"min,max |u| last 4 half periods",[(float('%.3g'%l.min()),float('%.3g'%l.max())) for l in L[-4:]],"local exponent",np.log(L[-1].min()/L[-2].min())/h,"-lam/a",-lam/a)
# (iii) recessive solution R: R(s)=Mt(s/q)^-1 R(s/q); log|R| + 2X0 Re s + log|H| should be O(log|s|)
X2=m/(1-q)
s0=np.array([30.,60.,120.])*np.exp(1j*(np.pi/2-.2)); K=int(np.ceil(np.log(2e4/30)/h))
R=np.zeros((3,2),complex); R[:,0]=1; lg=np.zeros(3)
for k in range(K,0,-1):
    s=s0*q**(-k); Mt=mats(s,20000)[:,:,::-1]
    adj=np.stack([np.stack([Mt[:,1,1],-Mt[:,0,1]],1),np.stack([-Mt[:,1,0],Mt[:,0,0]],1)],1)
    R=np.einsum('kij,kj->ki',adj,R); r=np.linalg.norm(R,axis=1); R/=r[:,None]; lg+=np.log(r)+2*lam*np.pi+m*s.real
print("R2/R1 * sqrt(s)/(-c) (expect ->1):",R[:,1]/R[:,0]*np.sqrt(s0)/(-c))
# growth of R from s0 to s0 q^-K compared with 1/H e^{-2X0 s}
LH=lambda s:logH(np.log(s)).real
pred=-(LH(s0)-LH(s0*q**(-K)))+X2*(s0*q**(-K)-s0).real
print("log|R(s0)|/|R(top)|",lg,"pred",pred,"diff",lg-pred)
p_0.3_0.5.log
p_0.5_0.5
[... 124 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:54:21

````
command:
cd /WORK/PC-9014367; date -u
cat > notes.md <<'E'
# Notes PC-9014367 (session start 01:51 UTC 2026-12-30)
Notation as in brief. x=log s, D={Re s>=(2/M)log|s|, |s|>=s0, |arg s|<pi/2}, L=log(1/delta), Mx(delta)=max|P(.+i(pi/2-delta))|.
SHARP THEOREM (target): lim log Mx(delta)/L^2 = 1/(4h). => P nonconstant for ALL a,lambda.
Proof skeleton:
1. ODE al'=lam be, be'=lam al - s f be. Osc bound |int_u^v e^{-s(Phi(t)-Phi(w))}dw|<=C1|s|^-1/2, C1=2+3pi/(2q), Re s>=0.
   => T_s=Pi+O(|s|^-1/2) on D (C=2/M gives e^{-sM}<=|s|^-2, half-interval terms e^{-Re s M/2}<=|s|^-1).
2. |u(s)|>=c0|s|^-kap e^{-2X0 Re s}, kap=log(2p^-2)/h.
3. zeta(s)=adj T_{s/q} adj T_{s/q^2}...(1,-1) -> (1,-1)+O(|s|^-1/2). det T_s=-(sqrt q s/4c^2)e^{-sM}. T_{s/q}zeta(s)=det T_{s/q} zeta(s/q).
   EXACT: 4P(x)=Y2 zeta1 - Y1 zeta2 (q-periodic Wronskian).
4. g=exp(x^2/2h+(i pi-log 4c^2)x/h-2X0 s), b=Y1/(g zeta1), b(s/q)/b(s)-1=4 T12(s/q)P/(zeta1(s/q) detT_{s/q} Y1(s)).
5. If liminf log Mx/L^2 <1/4h: Mx monotone => bound on delta in [dj, dj^{1-2eta}]. Path |s|=eps L^2/delta. b nonzero, winding N integer constant in delta,
   m'(delta)=2piN/h+tiny, but m=-L^2/4h+O(eps L^2). Three points dj, dj^{1-eta}, dj^{1-2eta} contradict.
Corollaries: Fourier coeffs limsup (log|p_n|+pi^2 n/h)/log^2 n=1/4h, moments nonconvergent with error O(n^-1/2).
E
which python3; for P in python3 /TOOLS/python3; do $P -I -c "import sys,numpy,scipy,mpmath,sympy;print(sys.version.split()[0],numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; done; nproc; uptime
sed -n 260,389p dl/note/proof.md | grep -n -i -A25 "moment" | head -60; cat runs/p_1_1.log runs/p_0.3_0.5.log | cut -c1-200
````

### TOOL RESULT  2026-12-30T01:54:21

````
Wed Dec 30 01:54:21 UTC 2026
/PYTHON/bin/python3
3.12.9 2.3.4 1.16.3 1.4.1 1.14.0
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'mpmath'
1
 01:54:21 up 29 days,  3:04,  4 users,  load average: 1.29, 1.30, 2.09
14:## Even moment measurement
15-
16:By symmetry the normalized even moment before division by $H$ and after division by two is the expectation of $(X/X_0)^{2n}$ on $X>0$, with the indicator included. Set $y=(X_0-X)/X_0$. On $0\le y\le n^{-2/3}$,
17-$$
18-            (1-y)^{2n}=e^{-2ny}(1+O(n^{-1/3}))
19-$$
20:uniformly by Taylor's formula. Elsewhere both the exponential and the power with its indicator are bounded by $\exp(-2n^{1/3})$. This error is smaller than any inverse power of $n$ even after division by $H(s_n)$. Theorem 1 gives the stated moment estimate.
21-
22-For every phase $\theta$, take integers nearest to $(X_0/2)e^{\theta+kh}$ as $k\to\infty$. Their $\log s_n$ approach $\theta$ modulo $h$. Thus the entire range of $P$ occurs as subsequential limits in both formulations.
23-\newpage
24-
25-# 6. An explicit interval of rates
26-
27-In this section $a=2$ and $1/1000\le\lambda\le1/100$. For all $s\ge10^4$ we claim
28-$$
29-                        |\log g(s)|\le2 s^{-1/4}. \tag{7}
30-$$
31-Put $t=\sqrt s\ge100$ and $\delta=t^{-1/2}\le1/10$. We have $1/600<q<1/500$, $M>2/5$, $K_s<\delta^2/40$ and $m>4/5$. Moreover
32-$$
33-       2\sqrt\pi\,t^2 e^{-4t/5}<1/100,\qquad
34-       2000000\,t^3 e^{-2t^2/5}<1/100 .
35-$$
36-Both left sides decrease and the program checks them at 100. The two exponential errors on the upper side of (4) and (5) are therefore each bounded by $\delta^2/100$, using $e/\sqrt\pi<2$. Also $e^{-t}<\delta^2/100$ there. Thus
37-$$
38-  -\log g(s)\le \delta+\delta^2/40+2\delta^2/100,
39-$$
40-and, using $-\frac12\log(1-\delta^2/6)\le\delta^2$,
41-$$
42-      \log g(s)\le\delta^2/40+\delta+\delta^2+2\delta^2/100.
43-$$
44-This proves (7).
45-
--
104:# Appendix. A finite moment test
105-
106:For an independent finite calculation, [moments.py](moments.py) starts with the oscillator dynamics. Let
107-$$
108- Z(t)=\int_0^\infty e^{(-a+i)u}\sigma(t-u)\,du,\qquad
109- Y=Z/(2i).
110-$$
111-Then $X=Y+\bar Y$ and $\dot Y=(-a+i)Y-i\sigma/2$. For $d=j+k$ let
112-$$
113- b_{jk}=\frac{\mathbb E[Y^j\bar Y^k\sigma^{d\bmod 2}]}{j! k!}.
114-$$
115:By symmetry this equals the conditional moment divided by the factorials given $\sigma(t)=1$. Stationarity between flips plus the jump contribution to the odd sign power gives
116-$$
117- (ad+i(k-j)+2\lambda(d\bmod 2)) b_{jk}
118-       =\frac i2(b_{j,k-1}-b_{j-1,k}).
119-$$
120:Start at $b_{00}=1$, set negative indices to zero and use the formula for $d>0$. The conditional exponential moment coefficient of order $d$ is $\sum_{j+k=d}b_{jk}$. The even coefficients also give the unconditional even moments upon multiplication by $d!$.
121-
122:Compute through order 900 at $a=2,\lambda=1/100$. Taylor's remainder for the conditional exponential moment multiplied by $e^{-sX_0}$ is at most $(sX_0)^{901}/901!$. Arithmetic at 1984 bits encloses the following quantities:
123-$$
124-\begin{array}{c|c}
125- \mathbb E(X/X_0)^{900}&(0.03999631,0.03999632)\\
126- F_+(100)/(2H(100))&(6.57390,6.57391)\\
127- F_+(1500)/(2H(1500))&(24.72860,24.72861)
128-\end{array}
129-$$
130-These are finite values, before the product in (6). The program also checks rejection of a series cut off too early. This comparison is separate from the proof of the phase bounds.
a 1.0 lam 1.0 h 3.141592653589793 b -0.5678105801620469
delta 1.571 |P| min 0.901257 max 0.984541  max/min 1.09240831  winding 0.000  mean log|P| -0.0601  pred L^2/4h 0.016  conv 1.2e-02
delta 0.800 |P| min 0.846956 max 1.051  max/min 1.24091436  winding 0.000  mean log|P| -0.0600  pred L^2/4h 0.004  conv 1.2e-02
delta 0.400 |P| min 0.704801 max 1.20231  max/min 1.70588273  winding 0.000  mean log|P| -0.0598  pred L^2/4h 0.067  conv 1.2e-02
delta 0.200 |P| min 
[... 1733 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:54:52

````
command:
cd /WORK/PC-9014367; mkdir -p work; cat > work/lib.py <<'E'
import numpy as np
def par(a,lam):
    h=np.pi*a;q=np.exp(-h);return dict(a=a,lam=lam,h=h,q=q,p=np.exp(-lam*np.pi),c=lam*np.sqrt(np.pi)/2,M=2*(1+q)/(1+a*a),
        b=.25+(np.log(lam*np.sqrt(np.pi))-lam*np.pi)/h)
def entries(s,a,lam,order=18,dens=1.0):
    """A,B,C,D (factor p removed) by Taylor steps for alpha'=lam beta, beta'=lam alpha - s f beta"""
    s=np.atleast_1d(np.asarray(s,complex));K=s.size
    al=np.zeros((2,K),complex);be=np.zeros((2,K),complex);al[0]=1;be[1]=1
    z=-a+1j;S=abs(s).max();t=0.
    while t<np.pi-1e-15:
        ft=2*np.exp(-a*t)*abs(np.sin(t))
        dt=min(dens/(S*max(ft,2*min(1/np.sqrt(S+1),.5))+3*lam+3),np.pi-t)
        # f_m*dt^m
        w=2*np.exp(z*t);F=[]
        for m in range(order):
            F.append(w.imag);w=w*z*dt/(m+1)
        A=[al];B=[be]
        for n in range(order):
            A.append(lam*dt*B[n]/(n+1))
            acc=F[0]*B[n]
            for m in range(1,min(n,9)+1): acc=acc+F[m]*B[n-m]
            B.append((lam*dt*A[n]-s*dt*acc)/(n+1))
        al=sum(A[::-1]);be=sum(B[::-1]);t+=dt
    return al[0],be[0],be[1],al[1]   # A=++,B=+-,C=--,D=-+
def chain(x,a,lam,sbot=1e-6,nup=0):
    """u at s=e^x q^k downward start; returns list over levels k=n..0 then up nup"""
    P=par(a,lam);h=P['h'];n=int(np.ceil((x.real.max()-np.log(sbot))/h))
    u=np.ones((2,x.size),complex);out=[]
    for k in range(n,-nup-1,-1):
        xx=x-k*h;s=np.exp(xx);A,B,C,D=entries(s,a,lam)
        u=P['p']*np.array([B*u[0]+A*u[1],C*u[0]+D*u[1]]);out.append((xx,u))
    return out
def logH(x,P): return -x*x/(4*P['h'])+P['b']*x
def Yof(x,u,P): return np.array([u[0],np.exp(x/2)*u[1]/P['c']])*np.exp(-logH(x,P))
def Pval(x,a,lam,nup):
    P=par(a,lam);o=chain(x,a,lam,nup=nup);r=np.exp(-P['h']/2)
    v=[Yof(xx,u,P).sum(0)/4 for xx,u in o[-3:]]
    e1=(v[2]-r*v[1])/(1-r);e0=(v[1]-r*v[0])/(1-r)
    return e1,abs(v[2]-v[1]).max(),abs(e1-e0).max()
E
cat > work/t1.py <<'E'
import sys,time;sys.path.insert(0,sys.argv[1])
from lib import *
import mpmath as mp
# entry check vs mpmath
a,lam,s=.7,.6,12+30j
f=lambda t:2*mp.exp(-a*t)*mp.sin(t)
mp.mp.dps=20
sol=mp.odefun(lambda t,y:[lam*y[1],lam*y[0]-s*f(t)*y[1],lam*y[3],lam*y[2]-s*f(t)*y[3]],0,[1,0,0,1])
y=sol(mp.pi);print([mp.nstr(v,14) for v in y]);print([v[0] for v in entries(s,a,lam)])
for a,lam,top in [(2,.01,3000),(1,1,1000),(.3,.5,1000),(.5,2,1000),(1,.1,3000)]:
    t0=time.time();P=par(a,lam);x=np.log(top)-P['h']+np.arange(12)*P['h']/12+0j
    v,e,e2=Pval(x,a,lam,0);v=v.real
    print(a,lam,'P ratio',v.max()/v.min(),v.min(),v.max(),'conv',e,e2,time.time()-t0)
    if a==2:
        w,_,_=Pval(np.array([np.log(100),np.log(1500)])+0j,a,lam,1);print('  P(log1500)/P(log100)',(w[1]/w[0]).real)
E
python3 -I work/t1.py work
````

### TOOL RESULT  2026-12-30T01:56:26

````
['(1.063615379828 - 0.091138605851565j)', '(0.22006671069369 - 0.15226629077531j)', '(0.078893546933099 - 0.067421563991992j)', '(0.0087701367141089 - 0.024492672451006j)']
[np.complex128(1.0636153798280166-0.09113860585156526j), np.complex128(0.22006671069368816-0.15226629077531273j), np.complex128(0.008770136714108973-0.024492672451006336j), np.complex128(0.07889354693309915-0.06742156399199115j)]
2 0.01 P ratio 8.103347415325556 3.0468212361753997 24.689450989120942 conv 15.844048363501622 16.531455457100797 0.23768925666809082
  P(log1500)/P(log100) 3.7255225202335613
1 1 P ratio 1.1260609533799748 0.4597135211598444 0.5176654459189196 conv 0.10538387062068955 0.06512385953146743 0.29255151748657227
0.3 0.5 P ratio 1.0022155610696828 0.22437220545665762 0.22486931578018626 conv 0.0006743697728590348 0.001170400914501879 1.2084145545959473
0.5 2 P ratio 1.0433801474879627 5.419567139118126 5.654668760933986 conv 0.7409448687013622 0.32358568336551485 0.7420260906219482
1 0.1 P ratio 1.3952574774115745 0.9526831377261055 1.3292382715162694 conv 0.03620717880227331 0.07110408370238197 0.7537510395050049
````

### TOOL CALL Bash  2026-12-30T01:56:42

````
command:
cd /WORK/PC-9014367; export OMP_NUM_THREADS=1
cat > work/t2.py <<'E'
# growth: log M(delta) on delta0*q^(j/2); second differences at L-spacing h, target h/2
import sys;sys.path.insert(0,sys.argv[1])
from lib import *
a,lam,dmin=map(float,sys.argv[2:5]);P=par(a,lam);h=P['h']
ds=[];d=np.pi/2*.6
while d>dmin: ds.append(d);d*=np.exp(-h/2)
R=[]
for d in ds:
    r=max(300.,4/P['M']*np.log(1/d+3)/np.sin(d));K=32
    x=np.log(r)+np.arange(K)*h/K+1j*(np.pi/2-d)
    v,e,e2=Pval(x,a,lam,0);R.append((np.log(abs(v).max()),np.log(abs(v)).mean(),e2/abs(v).max()))
R=np.array(R);L=np.log(1/np.array(ds))
print('a,lam',a,lam,'h/2=%.4f'%(h/2))
for i in range(len(ds)):
    sd=R[i,0]-2*R[i-2,0]+R[i-4,0] if i>=4 else np.nan
    sm=R[i,1]-2*R[i-2,1]+R[i-4,1] if i>=4 else np.nan
    print('delta %.5f L %.2f logM %.4f mean %.4f L^2/4h %.3f  2nd diff max %.4f mean %.4f err %.0e'%(ds[i],L[i],R[i,0],R[i,1],L[i]**2/4/h,sd,sm,R[i,2]))
E
cat > work/t3.py <<'E'
# T-Pi on D, lower bound, zeta, 4P=Y2z1-Y1z2, b identity, log|b| ~ log|H|
import sys;sys.path.insert(0,sys.argv[1])
from lib import *
a,lam=map(float,sys.argv[2:4]);P=par(a,lam);h,q,p,c,M=[P[k] for k in 'hqpcM'];b0=P['b'];X2=M/(1-q)
print('a,lam',a,lam)
def Tmat(x):
    s=np.exp(x);A,B,C,D=entries(s,a,lam);r=np.exp((x-h)/2)
    return r/(2*c)*np.array([[B,c*A/r],[np.exp(x/2)*C/c,D*np.exp(h/2)]]),(A,B,C,D)
# T-Pi along Re s=(2/M)log|s|
for S in (30,100,300,1000,2000):
    sr=2/M*np.log(S);x=np.log(np.array([sr+1j*np.sqrt(S*S-sr*sr)]));T,e=Tmat(x)
    s=np.exp(x);print(' |s|',S,'sqrt|s||T-Pi|',(np.sqrt(S)*abs(T-.5)).max().round(3),'det err',abs((T[0,0]*T[1,1]-T[0,1]*T[1,0])/(-np.exp(-h/2)*s/(4*c*c)*np.exp(-s*M))-1).max())
dl=.15;r0=2.5*2/M*np.log(1/dl+3)/np.sin(dl);x=np.log(r0)+np.arange(6)*h/6+1j*(np.pi/2-dl)
o=chain(x,a,lam,nup=0);Y=Yof(o[-1][0],o[-1][1],P)
n=1
while r0*np.exp((n+1)*h)<4000:n+=1
Ts=[Tmat(x+k*h)[0] for k in range(1,n+1)]
z=np.array([np.ones(6),-np.ones(6)],complex)
zs=[]
def adj(T): return np.array([[T[1,1],-T[0,1]],[-T[1,0],T[0,0]]])
for T in Ts[::-1]:
    z=np.einsum('ijk,jk->ik',adj(T),z);zs.append(z)
Yt=Y
for T in Ts: Yt=np.einsum('ijk,jk->ik',T,Yt)
lim=Yt.sum(0)/4
w=(Y[1]*z[0]-Y[0]*z[1])/4
print(' r0 %.1f n %d zeta'%(r0,n),z[:,0],'P via Wronskian vs direct, rel',abs(w/lim-1).max(),'expected order',(r0*np.exp(n*h))**-.5)
print(' P',lim[:3])
E
for t in "0.3 0.5 0.008" "0.5 0.5 0.008" "0.2 1 0.01" "1 1 0.003" "0.4 0.1 0.008" "0.3 3 0.008"; do timeout 100 python3 -I work/t2.py work $t > work/g_${t// /_}.log 2>&1 & done
for t in "1 1" "0.3 0.5" "2 0.01"; do timeout 100 python3 -I work/t3.py work $t > work/h_${t// /_}.log 2>&1 & done
time wait; tail -n 22 work/g_*.log; cat work/h_*.log
````

### TOOL RESULT  2026-12-30T01:58:22

````
[1]   Done                    timeout 100 python3 -I work/t2.py work $t > work/g_${t// /_}.log 2>&1
[2]   Done                    timeout 100 python3 -I work/t2.py work $t > work/g_${t// /_}.log 2>&1
[5]   Done                    timeout 100 python3 -I work/t2.py work $t > work/g_${t// /_}.log 2>&1
[7]   Done                    timeout 100 python3 -I work/t3.py work $t > work/h_${t// /_}.log 2>&1
[8]-  Done                    timeout 100 python3 -I work/t3.py work $t > work/h_${t// /_}.log 2>&1
[3]   Done                    timeout 100 python3 -I work/t2.py work $t > work/g_${t// /_}.log 2>&1
[6]-  Done                    timeout 100 python3 -I work/t2.py work $t > work/g_${t// /_}.log 2>&1
[4]-  Done                    timeout 100 python3 -I work/t2.py work $t > work/g_${t// /_}.log 2>&1
[9]+  Exit 124                timeout 100 python3 -I work/t3.py work $t > work/h_${t// /_}.log 2>&1

real	1m40.005s
user	3m29.809s
sys	0m0.226s
==> work/g_0.2_1_0.01.log <==
a,lam 0.2 1.0 h/2=0.3142
delta 0.94248 L 0.06 logM -0.5476 mean -0.5523 L^2/4h 0.001  2nd diff max nan mean nan err 2e-02
delta 0.68839 L 0.37 logM -0.5512 mean -0.5545 L^2/4h 0.055  2nd diff max nan mean nan err 2e-02
delta 0.50280 L 0.69 logM -0.5446 mean -0.5566 L^2/4h 0.188  2nd diff max nan mean nan err 2e-02
delta 0.36725 L 1.00 logM -0.5087 mean -0.5583 L^2/4h 0.399  2nd diff max nan mean nan err 2e-02
delta 0.26824 L 1.32 logM -0.4289 mean -0.5597 L^2/4h 0.689  2nd diff max 0.1127 mean 0.0012 err 1e-02
delta 0.19592 L 1.63 logM -0.3006 mean -0.5608 L^2/4h 1.057  2nd diff max 0.1655 mean 0.0014 err 1e-02
delta 0.14310 L 1.94 logM -0.1256 mean -0.5616 L^2/4h 1.504  2nd diff max 0.1875 mean 0.0012 err 1e-02
delta 0.10452 L 2.26 logM 0.1233 mean -0.5622 L^2/4h 2.029  2nd diff max 0.2158 mean 0.0010 err 1e-02
delta 0.07634 L 2.57 logM 0.4638 mean -0.5673 L^2/4h 2.633  2nd diff max 0.2861 mean -0.0039 err 1e-02
delta 0.05576 L 2.89 logM 0.8831 mean -0.4180 L^2/4h 3.316  2nd diff max 0.3359 mean 0.1456 err 1e-02
delta 0.04073 L 3.20 logM 1.3079 mean -0.2571 L^2/4h 4.076  2nd diff max 0.2546 mean 0.3160 err 1e-02
delta 0.02975 L 3.51 logM 1.7904 mean 0.0503 L^2/4h 4.916  2nd diff max 0.1475 mean 0.3241 err 1e-02
delta 0.02173 L 3.83 logM 2.2341 mean 0.5162 L^2/4h 5.834  2nd diff max 0.0822 mean 0.4631 err 1e-02
delta 0.01587 L 4.14 logM 2.8518 mean 1.0468 L^2/4h 6.831  2nd diff max 0.1541 mean 0.5282 err 1e-02
delta 0.01159 L 4.46 logM 3.8871 mean 1.7238 L^2/4h 7.906  2nd diff max 0.7268 mean 0.4342 err 9e-03

==> work/g_0.3_0.5_0.008.log <==
a,lam 0.3 0.5 h/2=0.4712
delta 0.94248 L 0.06 logM -1.4876 mean -1.4934 L^2/4h 0.001  2nd diff max nan mean nan err 6e-03
delta 0.58832 L 0.53 logM -1.4414 mean -1.4941 L^2/4h 0.075  2nd diff max nan mean nan err 6e-03
delta 0.36725 L 1.00 logM -1.2703 mean -1.4947 L^2/4h 0.266  2nd diff max nan mean nan err 6e-03
delta 0.22925 L 1.47 logM -0.9279 mean -1.4951 L^2/4h 0.576  2nd diff max nan mean nan err 6e-03
delta 0.14310 L 1.94 logM -0.4313 mean -1.4375 L^2/4h 1.003  2nd diff max 0.6216 mean 0.0585 err 6e-03
delta 0.08933 L 2.42 logM 0.2001 mean -1.0098 L^2/4h 1.548  2nd diff max 0.6145 mean 0.4863 err 6e-03
delta 0.05576 L 2.89 logM 0.9511 mean -0.4707 L^2/4h 2.210  2nd diff max 0.5435 mean 0.9097 err 6e-03
delta 0.03481 L 3.36 logM 1.8155 mean 0.2349 L^2/4h 2.991  2nd diff max 0.4874 mean 0.7594 err 7e-03
delta 0.02173 L 3.83 logM 2.7807 mean 1.2289 L^2/4h 3.889  2nd diff max 0.4472 mean 0.7327 err 6e-02
delta 0.01356 L 4.30 logM 3.9764 mean 2.2813 L^2/4h 4.906  2nd diff max 0.5455 mean 0.8016 err 3e-02
delta 0.00847 L 4.77 logM 4.7555 mean 3.6137 L^2/4h 6.040  2nd diff max 0.1452 mean 0.6852 err 2e-01

==> work/g_0.3_3_0.008.log <==
a,lam 0.3 3.0 h/2=0.4712
delta 0.94248 L 0.06 logM 9.7827 mean 9.7557 L^2/4h 0.001  2nd diff max nan mean nan err 7e-02
delta 0.58832 L 0.53 logM 9.7813 mean 9.7524 L^2/4h 0.075  2nd diff max nan mean nan err 1e-01
delta 0.36725 L 1.00 logM 9.8033 mean 9.7477 L^2/4h 0.266  2nd diff max nan mean nan e
[... 3941 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:58:54

````
command:
cd /WORK/PC-9014367; mkdir -p out/src out/runs
cat > out/src/growth.c <<'E'
/* growth.c: phase function P on the line Im x = pi/2 - delta, by Taylor steps for the
   half-period system.  usage: growth a lambda delta K
   prints delta, L=log(1/delta), max log|P|, mean log|P|, relative change over the last half period */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex C;
#define ORD 26
#define NF 10
static double a,lam;
static void entries(C s,C e[4]){            /* e = A(++),B(+-),C(--),D(-+), factor p removed */
  double S=cabs(s),t=0,PI=M_PI; C al[2]={1,0},be[2]={0,1}, z=-a+I;
  double fl=2*fmin(1/sqrt(S+1),.5);
  while(t<PI-1e-15){
    double ft=2*exp(-a*t)*fabs(sin(t)), dt=fmin(2.0/(S*fmax(ft,fl)+3*lam+3),PI-t), F[NF];
    C w=2*cexp(z*t); for(int m=0;m<NF;m++){F[m]=cimag(w);w*=z*dt/(m+1);}
    for(int j=0;j<2;j++){ C A[ORD+1],B[ORD+1]; A[0]=al[j];B[0]=be[j]; C sa=0,sb=0;
      for(int n=0;n<ORD;n++){ C acc=0; int mm=n<NF-1?n:NF-1; for(int m=0;m<=mm;m++)acc+=F[m]*B[n-m];
        A[n+1]=lam*dt*B[n]/(n+1); B[n+1]=(lam*dt*A[n]-s*dt*acc)/(n+1);}
      for(int n=ORD;n>=0;n--){sa+=A[n];sb+=B[n];} al[j]=sa;be[j]=sb; }
    t+=dt; }
  e[0]=al[0];e[1]=be[0];e[2]=be[1];e[3]=al[1]; }
int main(int c,char**v){
  a=atof(v[1]);lam=atof(v[2]);double d=atof(v[3]);int K=atoi(v[4]);
  double h=M_PI*a,q=exp(-h),p=exp(-lam*M_PI),cc=lam*sqrt(M_PI)/2,M=2*(1+q)/(1+a*a);
  double b=.25+(log(lam*sqrt(M_PI))-lam*M_PI)/h, r=fmax(300.,5/M*log(1/d+3)/sin(d));
  double mx=-1e300,mean=0,err=0;
  for(int i=0;i<K;i++){ C x=log(r)+i*h/K+I*(M_PI/2-d),u0=1,u1=1,V[3]={0,0,0};
    int n=ceil((creal(x)+14)/h);
    for(int k=n;k>=0;k--){ C xx=x-k*h,e[4]; entries(cexp(xx),e);
      C w0=p*(e[1]*u0+e[0]*u1),w1=p*(e[2]*u0+e[3]*u1);u0=w0;u1=w1;
      C H=cexp(-xx*xx/(4*h)+b*xx); V[0]=V[1];V[1]=V[2];V[2]=(u0+cexp(xx/2)*u1/cc)/H/4; }
    double g=exp(-h/2); C P=(V[2]-g*V[1])/(1-g),P0=(V[1]-g*V[0])/(1-g);
    double l=log(cabs(P)); mean+=l/K; if(l>mx)mx=l; err=fmax(err,cabs(P-P0)); }
  printf("%.10e %.6f %.6f %.6f %.1e\n",d,log(1/d),mx,mean,err/exp(mx)); return 0; }
E
gcc -O3 -ffast-math -march=native out/src/growth.c -o work/growth -lm
time ./work/growth 0.3 0.5 0.0084718 32; tail -1 work/g_0.3_0.5_0.008.log
cat > work/jobs.py <<'E'
import math
for a,l,m in [(.3,.5,1e-6),(.5,.5,1e-6),(1,1,1e-6),(.2,1,1e-5)]:
    h=math.pi*a;d=math.pi/2*.6;j=0;out=[]
    while d>m: out.append((d,a,l,j));d*=math.exp(-h/2);j+=1
    for d,a,l,j in out: print(d,a,l,j)
E
python3 -I work/jobs.py | sort -g > work/jobs.txt; wc -l work/jobs.txt
mkdir -p work/gr; cat > work/run.sh <<'E'
cd "$1"; xargs -P 10 -L 1 sh -c './work/growth $1 $2 $0 24 > work/gr/$1_$2_$3.txt' < work/jobs.txt; touch work/gr/done
E
nohup sh work/run.sh "$PWD" > work/run.log 2>&1 &
````

### TOOL RESULT  2026-12-30T01:58:54

````
8.4718000000e-03 4.771012 5.120631 3.528104 1.5e-02

real	0m0.138s
user	0m0.134s
sys	0m0.004s
delta 0.00847 L 4.77 logM 4.7555 mean 3.6137 L^2/4h 6.040  2nd diff max 0.1452 mean 0.6852 err 2e-01
94 work/jobs.txt
````

### TOOL CALL Bash  2026-12-30T01:58:59

````
command:
cd /WORK/PC-9014367; sed 's#5/M\*log#12/M*log#' out/src/growth.c > work/g12.c; gcc -O3 -march=native work/g12.c -o work/g12 -lm
for d in 0.0084718 0.0135638 0.0001; do ./work/growth 0.3 0.5 $d 32; ./work/g12 0.3 0.5 $d 32; ./work/g12 0.3 0.5 $d 96; done; ls work/gr | wc -l
````

### TOOL RESULT  2026-12-30T02:00:59

````
8.4718000000e-03 4.771012 5.120631 3.528104 1.5e-02
8.4718000000e-03 4.771012 4.978746 3.547148 6.1e-04
8.4718000000e-03 4.771012 5.215527 3.590785 5.3e-04
1.3563800000e-02 4.300351 3.655151 2.286575 1.1e-02
1.3563800000e-02 4.300351 3.574549 2.219743 1.2e-03
1.3563800000e-02 4.300351 3.937987 2.231437 1.2e-03
1.0000000000e-04 9.210340 23.536479 22.316578 1.6e-04
1.0000000000e-04 9.210340 23.425561 22.407740 7.2e-06
Command did not complete within its 120s timeout and was moved to the background (ID: biv0x1irm). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9014367; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-30T02:01:58

````
command:
cd /WORK/PC-9014367; ls work/gr | wc -l; ls work/gr/done; date -u
cat > work/ana.py <<'E'
import glob,math,sys,collections
D=collections.defaultdict(dict)
for f in glob.glob('work/gr/*.txt'):
    a,l,j=f.split('/')[-1][:-4].split('_');t=open(f).read().split()
    if len(t)==5: D[float(a),float(l)][int(j)]=list(map(float,t))
for k in sorted(D):
    h=math.pi*k[0];d=D[k];print(k,'n',len(d),'h/2 %.4f'%(h/2))
    for j in sorted(d):
        if j<max(d)-9: continue
        g=lambda i:(d[j][i]-2*d[j-2][i]+d[j-4][i]) if j-4 in d and j-2 in d else float('nan')
        L=d[j][1];print('  L %.2f max %.3f mean %.3f lead %.3f ratio %.3f sd %.3f %.3f err %.0e'%(L,d[j][2],d[j][3],L*L/4/h,d[j][2]/(L*L/4/h),g(2),g(3),d[j][4]))
E
python3 -I work/ana.py
````

### TOOL RESULT  2026-12-30T02:01:58

````
11
ls: cannot access 'work/gr/done': No such file or directory
Wed Dec 30 02:01:58 UTC 2026
(0.3, 0.5) n 1 h/2 0.4712
  L 11.37 max 37.182 mean 35.759 lead 34.286 ratio 1.084 sd nan nan err 4e-05
````

## ASSISTANT  2026-12-30T02:02:04

The δ ≈ 1e-6 rows would take around 40 minutes each and add little. I'll stop those jobs by process ID and rerun with a floor of 1e-5, which covers enough half periods.

### TOOL CALL Bash  2026-12-30T02:02:06

````
command:
cd /WORK/PC-9014367; pwd -P
for p in $(ps -u "$USER" -o pid=,ppid=,args= | awk '/work\/run.sh|xargs -P 10 -L 1 sh -c .\/work\/growth|\.\/work\/growth|\.\/work\/g12/ {print $1}'); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && echo $p && kill $p; done
env -u OMP_NUM_THREADS nproc; grep Cpus_allowed_list /proc/self/status
sleep 1; awk '$1>1.05e-5' work/jobs.txt > work/j2; mv work/j2 work/jobs.txt; wc -l < work/jobs.txt; rm -f work/gr/*
sed -i 's/ 24 >/ 20 >/' work/run.sh
nohup setsid sh work/run.sh "$PWD" > work/run.log 2>&1 &
sleep 45; cd /WORK/PC-9014367; find work/gr -size +0 | wc -l; uptime
````

### TOOL RESULT  2026-12-30T02:02:06

````
Dangerous rm operation detected: 'work/gr/*'

Claude Code can't follow the directory changes in this command, so it can't tell what that target would remove. This requires explicit approval and cannot be auto-allowed by permission rules.

To let the check see what would be removed, name the folder's whole path in the rm command, keep any wildcard, and leave out the cd.
````

## ASSISTANT  2026-12-30T02:02:09

The delete was blocked, and I don't need it: the rerun can write to a new folder.

### TOOL CALL Bash  2026-12-30T02:02:11

````
command:
cd /WORK/PC-9014367
for p in $(ps -u "$USER" -o pid=,args= | awk '/work\/run.sh|xargs -P 10 -L 1 sh -c .\/work\/growth|\.\/work\/growth|\.\/work\/g12/ {print $1}'); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && echo $p && kill $p; done
env -u OMP_NUM_THREADS nproc; grep Cpus_allowed_list /proc/self/status
mkdir -p work/gr2; awk '$1>1.05e-5' work/jobs.txt > work/jobs2.txt; wc -l < work/jobs2.txt
sed 's/ 24 >/ 20 >/; s/gr\//gr2\//g; s/jobs.txt/jobs2.txt/' work/run.sh > work/run2.sh; cat work/run2.sh
nohup setsid sh work/run2.sh "$PWD" > work/run2.log 2>&1 &
sleep 45; find /WORK/PC-9014367/work/gr2 -size +0 | wc -l; uptime
````

### TOOL RESULT  2026-12-30T02:02:12

````
Exit code 144
376491
376492
376493
376494
376495
376496
376497
376498
376499
376500
376501
376502
376503
376504
376505
376506
376507
376508
376509
376511
376570
376939
377526
377527
379005
````

## ASSISTANT  2026-12-30T02:02:14

The old jobs are stopped. My pattern also matched its own shell, but nothing outside this folder was touched. Starting the shorter run.

### TOOL CALL Bash  2026-12-30T02:02:16

````
command:
cd /WORK/PC-9014367
env -u OMP_NUM_THREADS nproc; grep Cpus_allowed_list /proc/self/status
mkdir -p work/gr2; awk '$1>1.05e-5' work/jobs.txt > work/jobs2.txt; wc -l < work/jobs2.txt
sed 's/ 24 >/ 20 >/; s/gr\//gr2\//g; s/jobs.txt/jobs2.txt/' work/run.sh > work/run2.sh; cat work/run2.sh
nohup setsid sh work/run2.sh "$PWD" > work/run2.log 2>&1 &
sleep 40; find /WORK/PC-9014367/work/gr2 -size +0 | wc -l; uptime
````

### TOOL RESULT  2026-12-30T02:02:56

````
192
Cpus_allowed_list:	0-511
85
cd "$1"; xargs -P 10 -L 1 sh -c './work/growth $1 $2 $0 20 > work/gr2/$1_$2_$3.txt' < work/jobs2.txt; touch work/gr2/done
[1]+  Done                    nohup setsid sh work/run2.sh "$PWD" > work/run2.log 2>&1
1
 02:02:56 up 29 days,  3:13,  4 users,  load average: 10.93, 7.26, 4.32
````

## ASSISTANT  2026-12-30T02:02:59

While that runs, I'm writing the full proof.

### TOOL CALL Write  2026-12-30T02:04:34

````
file_path:
/WORK/PC-9014367/out/proof.md

content:
# The half period survives for every damping and every switching rate

## 0. Statement

Let $a>0$ and $\lambda>0$. Let $X$ be the stationary solution of $\ddot X+2a\dot X+(1+a^2)X=\sigma(t)$, where $\sigma=\pm1$ changes sign at the
events of a Poisson process of rate $\lambda$. Put

- $h=\pi a$, $q=e^{-h}$, $p=e^{-\lambda\pi}$, $c=\lambda\sqrt\pi/2$,
- $M=2(1+q)/(1+a^2)$ and $X_0=\coth(h/2)/(1+a^2)$, so that $2X_0=M/(1-q)$,
- $F(s)=\mathbb E\,e^{-s(X_0-X)}$,
- $H(s)=\exp[-x^2/(4h)+bx]$ with $x=\log s$ and $b=\frac14+(\log(\lambda\sqrt\pi)-\lambda\pi)/h$.

For complex $s$ with $|\arg s|<\pi/2$ the logarithm is the principal one. We write $x=\log s$ throughout, so $s\mapsto s/q$ is $x\mapsto x+h$.

**Theorem 1 (answer to the question).** For every $a>0$ and every $\lambda>0$,
$$\liminf_{s\to\infty}F(s)/H(s)<\limsup_{s\to\infty}F(s)/H(s).$$
There is no exceptional pair.

**Theorem 2 (the phase function).** There is a function $P$, analytic in the strip $|\mathrm{Im}\,x|<\pi/2$, with period $h$ and real on the real axis, such that
$F(s)/H(s)=P(\log s)+O(s^{-1/2})$ as $s\to+\infty$. Put
$$G(\delta)=\max_{\xi\in\mathbb R}|P(\xi+i(\pi/2-\delta))|,\qquad 0<\delta\le\pi/2 .$$
Then
$$\lim_{\delta\to0+}\frac{\log G(\delta)}{\log^2(1/\delta)}=\frac1{4h}=\frac1{4\pi a}.$$

Theorem 1 follows from Theorem 2. If $P$ were constant, $G$ would be constant and the limit would be $0$ (or $-\infty$ for $P=0$). So $P$ is a nonconstant
continuous periodic function on the strip, and it is nonconstant on the real axis by the identity theorem. Its values on the real axis are real, and
$F/H-P(\log s)\to0$, so the lower and upper limits are $\min P<\max P$ over one real period.

The existence of $P$ on the real axis, with error $O(s^{-1/4})$, is due to the note of Zhang and Cui that posed the question. The proof below does not rely on it.
The method in one line: a constant (or slowly growing) $P$ forces a second function $b$, built from the recessive solution of the same $q$-difference system,
to be almost periodic without zeros near the edge of the strip. Then the mean of $\log|b|$ stays bounded. But $|b|$ has the size of $|H|$ there, which is
$\exp(-\log^2(1/\delta)/(4h))$.

Constants $C$ depend only on $a$ and $\lambda$ and may change from line to line. Vectors have the maximum norm and matrices the induced norm (maximal row sum).

## 1. The system

The stationary solution is $\int_0^\infty e^{-at}\sin t\;\sigma(-t)\,dt$ at time $0$. The process $\sigma(-t)$ has the law of $\sigma(t)$, so in law
$X=\int_0^\infty e^{-at}\sin t\,\sigma(t)\,dt$. Since $\int_0^\infty e^{-at}|\sin t|\,dt=\frac M2\sum_k q^k=X_0$, the loss is
$$X_0-X=\int_0^\infty e^{-at}(|\sin t|-\sin t\,\sigma(t))\,dt\in[0,2X_0].$$
Let $f(t)=2e^{-at}\sin t$ on $[0,\pi]$ and $\Phi(t)=\int_0^tf$. Then $\Phi(\pi)=M$. On $[0,\pi]$ the loss is $\int f\,1\{\sigma=-1\}$. For the time after $\pi$
put $\sigma'(t)=-\sigma(\pi+t)$. The rest of the loss is $q$ times the loss functional of $\sigma'$.

Let $F_\pm(s)$ be the transform given $\sigma(0)=\pm1$ and $u=(F_+,F_-)^T$. Then $F=(F_++F_-)/2$. The loss is bounded, so $u$ is entire. The Markov property at time $\pi$ gives
$$u(s)=N(s)u(qs),\qquad N=p\begin{pmatrix}B&A\\ C&D\end{pmatrix}.\tag{1}$$
Here $pA,pB,pC,pD$ are the expectations of $e^{-s\int f1\{\sigma=-1\}}$ on the events $(\sigma(0),\sigma(\pi))=(+,+),(+,-),(-,-),(-,+)$, given $\sigma(0)$. The columns are
exchanged because of the sign in $\sigma'$. Removing $e^{-\lambda t}$, the pairs $(A,B)$ and $(D,C)$ are the values at $t=\pi$ of the solutions $(\alpha,\beta)$ of
$$\alpha'=\lambda\beta,\qquad \beta'=\lambda\alpha-sf\beta\tag{2}$$
with initial values $(1,0)$ and $(0,1)$. So $A,B,C,D$ are entire in $s$, and Liouville's formula gives
$$AC-BD=e^{-sM},\qquad \det N(s)=-p^2e^{-sM}.\tag{3}$$

**Lemma 1 (lower bound).** Let $\kappa=\log(2p^{-2})/h$. There is $c_0>0$ with $|u(s)|\ge c_0|s|^{-\kappa}e^{-2X_0\mathrm{Re}\,s}$ for $\mathrm{Re}\,s\ge0$, $|s|\ge1$. Also $|u(s)|\le1$ for $\mathrm{Re}\,s\ge0$.

*Proof.* The upper bound holds since the loss is nonnegative. For $\mathrm{Re}\,s\ge0$ the entries of $N(s)$ have modulus at most $1$ for the same reason. The inverse is the adjugate divided by the
determinant, so $|N(s)^{-1}|\le2p^{-2}e^{M\mathrm{Re}\,s}$ and $|u(qs)|\le2p^{-2}e^{M\mathrm{Re}\,s}|u(s)|$. Apply this at $s,qs,\dots,q^{n-1}s$ with $n$ the least integer such that $q^n|s|\le1$. Then $q<q^n|s|\le1$ (or $n=0$ and $|s|=1$) and
$n\le1+\log|s|/h$. The exponents add up to at most $M\mathrm{Re}\,s/(1-q)=2X_0\mathrm{Re}\,s$. So $|u(s)|\ge(2p^{-2})^{-n}e^{-2X_0\mathrm{Re}\,s}|u(q^ns)|$, and $(2p^{-2})^{-n}\ge(2p^{-2})^{-1}|s|^{-\kappa}$. It remains to bound $|u|$ from below on the compact set
$q\le|s|\le1$, $\mathrm{Re}\,s\ge0$. If $u(s)=0$ there, then $u(q^ks)=0$ for all $k$ because $N$ is invertible, and $k\to\infty$ gives $u(0)=0$. But $u(0)=(1,1)^T$. So $|u|$ has a positive minimum on this set. $\square$

## 2. The matrices near the imaginary direction

**Lemma 2 (oscillatory bound).** Let $C_1=2+\pi/q$. For $\mathrm{Re}\,s\ge0$, $s\ne0$, and $0\le u'\le u\le v\le v'\le\pi$,
$$\Big|\int_u^ve^{-s(\Phi(v')-\Phi(w))}dw\Big|\le C_1|s|^{-1/2},\qquad \Big|\int_u^ve^{-s(\Phi(w)-\Phi(u'))}dw\Big|\le C_1|s|^{-1/2}.$$

*Proof.* Let $\epsilon=|s|^{-1/2}$. The integrands have modulus at most $1$ since $\Phi$ increases. If $\epsilon\ge\pi/2$ the integrals are at most $\pi\le2\epsilon$. Let $\epsilon<\pi/2$. The parts of $[u,v]$ in $[0,\epsilon]$ and in $[\pi-\epsilon,\pi]$
contribute at most $2\epsilon$. On $[\epsilon,\pi-\epsilon]$ we have $\sin t\ge\frac2\pi\min(t,\pi-t)$, hence $f\ge4q\epsilon/\pi$. The function $f$ increases up to the point $t^*$ with $\tan t^*=1/a$ and decreases after it. So the rest of $[u,v]$ is a union of at most two intervals
$[y,z]$ on which $1/f$ is monotone. On each of them integrate by parts,
$$\int_y^ze^{\pm s\Phi}dw=\Big[\frac{e^{\pm s\Phi}}{\pm sf}\Big]_y^z\mp\int_y^z\frac{e^{\pm s\Phi}}{s}\Big(\frac1f\Big)'dw .$$
After multiplication by $e^{-s\Phi(v')}$ or $e^{s\Phi(u')}$ all exponentials have modulus at most $1$. So the modulus is at most
$\frac1{|s|}\big(\frac1{f(y)}+\frac1{f(z)}+|\frac1{f(y)}-\frac1{f(z)}|\big)\le\frac2{|s|}\cdot\frac{\pi}{4q\epsilon}=\frac{\pi\epsilon}{2q}$. Two intervals give $\pi\epsilon/q$. $\square$

Define for $s_0\ge e$
$$\mathcal D=\{s:\ |s|\ge s_0,\ |\arg s|<\pi/2,\ \mathrm{Re}\,s\ge(2/M)\log|s|\}.$$
If $s\in\mathcal D$ then $s/q\in\mathcal D$. Indeed $(q^{-1}-1)\log|s|\ge q^{-1}-1=e^h-1\ge h$, so $\mathrm{Re}\,s/q\ge(2/M)\log|s|/q\ge(2/M)(\log|s|+h)$.
Also $|e^{-sM}|\le|s|^{-2}$ on $\mathcal D$. The number $s_0$ is chosen large, depending on $a$ and $\lambda$ only.

**Lemma 3 (endpoint integrals).** On $\mathcal D$,
$$L_s:=\int_0^\pi e^{-s\Phi(w)}dw=\tfrac12\sqrt{\pi/s}+O(1/|s|),\qquad R_s:=\int_0^\pi e^{-s(M-\Phi(w))}dw=\tfrac12\sqrt{\pi/(qs)}+O(1/|s|).$$

*Proof.* Let $\Phi(t_1)=M/2$. On $[t_1,\pi]$ factor out $e^{-sM/2}$ and use Lemma 2 with $u'=t_1$. This part of $L_s$ is at most $e^{-M\mathrm{Re}\,s/2}C_1|s|^{-1/2}\le C_1|s|^{-3/2}$. On $[0,t_1]$ write $\Phi(w)=w^2k(w)$. The function $k$ is
smooth and positive on $[0,t_1]$ and $k(0)=1$. So $z=w\sqrt{k(w)}=\sqrt{\Phi(w)}$ is smooth, with derivative $1$ at $0$ and derivative $f/(2z)>0$ on $(0,t_1]$. Its inverse $\chi$ is smooth on $[0,Z]$, $Z=\sqrt{M/2}$, and
$\chi'(z)=\chi'(0)+zr(z)$ with $\chi'(0)=1$ and $r$ continuously differentiable. Hence the part over $[0,t_1]$ equals $\chi'(0)\int_0^Ze^{-sz^2}dz+\int_0^Ze^{-sz^2}zr(z)dz$. The second integral is
$[-e^{-sz^2}r/(2s)]_0^Z+\int_0^Ze^{-sz^2}r'/(2s)\,dz=O(1/|s|)$. The first is $\frac12\sqrt{\pi/s}-\int_Z^\infty e^{-sz^2}dz$, and
$$\int_Z^\infty e^{-sz^2}dz=\frac{e^{-sZ^2}}{2sZ}-\int_Z^\infty\frac{e^{-sz^2}}{2sz^2}dz$$
has modulus at most $1/(|s|Z)$. For $R_s$ replace $w$ by $\pi-w$. The exponent becomes $\int_0^w2q\,e^{ay}\sin y\,dy=w^2k(w)$ with $k(0)=q$, so $\chi'(0)=q^{-1/2}$. The rest of the argument is the same. (On the part near $w=\pi$ use the first bound of Lemma 2.) $\square$

**Lemma 4.** For $\mathrm{Re}\,s\ge0$ and $|s|\to\infty$, uniformly,
$$A=1+O(|s|^{-1/2}),\qquad B=\lambda R_s+O(1/|s|),\qquad D=\lambda L_s+O(1/|s|).$$
On $\mathcal D$ moreover $C=c^2/(\sqrt q\,s)+O(|s|^{-3/2})$.

*Proof.* Put $\epsilon=|s|^{-1/2}$ and take $|s|$ so large that $\pi\lambda^2C_1\epsilon\le\frac12$. Let $K(t,v)=\int_v^te^{-s(\Phi(w)-\Phi(v))}dw$ and $E_t(v)=\int_0^ve^{-s(\Phi(t)-\Phi(w))}dw$ for $v\le t$. By Lemma 2 both are at most $C_1\epsilon$ in modulus.

Start from $(1,0)$. The second equation of (2) gives $\beta(t)=\lambda\int_0^te^{-s(\Phi(t)-\Phi(v))}\alpha(v)dv$. Insert this in $\alpha=1+\lambda\int_0^t\beta$ and exchange the integrals. Then $\alpha(t)=1+\lambda^2\int_0^tK(t,v)\alpha(v)dv$. So $\sup|\alpha|\le1+\frac12\sup|\alpha|$, which gives
$\sup|\alpha|\le2$ and $\sup|\alpha-1|\le2\pi\lambda^2C_1\epsilon$. In particular $A=\alpha(\pi)=1+O(\epsilon)$. Integrate by parts in the formula for $\beta$, using $\alpha'=\lambda\beta$,
$$\beta(t)=\lambda E_t(t)\alpha(t)-\lambda^2\int_0^tE_t(v)\beta(v)dv .\tag{4}$$
So $\sup|\beta|\le2\lambda C_1\epsilon+\frac12\sup|\beta|$ and $\sup|\beta|\le4\lambda C_1\epsilon$. Use (4) again at $t=\pi$, where $E_\pi(\pi)=R_s=O(\epsilon)$. It gives $B=\lambda R_s(1+O(\epsilon))+O(\epsilon^2)=\lambda R_s+O(\epsilon^2)$.

Start from $(0,1)$. Then $\beta(t)=e^{-s\Phi(t)}+\lambda\int_0^te^{-s(\Phi(t)-\Phi(v))}\alpha(v)dv$ and $\alpha(t)=\lambda\int_0^te^{-s\Phi(v)}dv+\lambda^2\int_0^tK(t,v)\alpha(v)dv$. By Lemma 2, $\sup|\alpha|\le\lambda C_1\epsilon+\frac12\sup|\alpha|$, so
$\sup|\alpha|\le2\lambda C_1\epsilon$. At $t=\pi$ this gives $D=\alpha(\pi)=\lambda L_s+O(\epsilon^2)$.

On $\mathcal D$ use (3), $C=(BD+e^{-sM})/A$. Lemma 3 gives $\lambda L_s=c\,s^{-1/2}+O(1/|s|)$ and $\lambda R_s=c\,(qs)^{-1/2}+O(1/|s|)$. So $BD=c^2/(\sqrt q\,s)+O(|s|^{-3/2})$, and $|e^{-sM}|\le|s|^{-2}$. $\square$

**Scaling.** From the definition of $H$ and $b$,
$$\log H(s)-\log H(qs)=-\tfrac x2+\tfrac h4+bh=\log\big(2pc/\sqrt{qs}\big).\tag{5}$$
Put $Y(s)=H(s)^{-1}(F_+(s),\ \sqrt s\,F_-(s)/c)^T$. By (1) and (5),
$$Y(s)=T_sY(qs),\qquad T_s=\frac{\sqrt{qs}}{2c}\begin{pmatrix}B&cA/\sqrt{qs}\\ \sqrt s\,C/c&D/\sqrt q\end{pmatrix},\qquad \det T_s=-\frac{\sqrt q\,s}{4c^2}e^{-sM}.\tag{6}$$
The determinant is $\frac{qs}{4c^2}\cdot\frac{BD-AC}{\sqrt q}$ and (3) applies. Lemmas 3 and 4 give, uniformly on $\mathcal D$,
$$T_s=\Pi+O(|s|^{-1/2}),\qquad \Pi=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.\tag{7}$$
This is an entrywise check. The four entries tend to $\frac{\sqrt{qs}}{2c}\frac{c}{\sqrt{qs}}$, $\frac12$, $\frac{\sqrt{qs}}{2c}\frac{\sqrt s}{c}\frac{c^2}{\sqrt q\,s}$ and $\frac{\sqrt{qs}}{2c}\frac{c}{\sqrt{qs}}$, each equal to $\frac12$.

## 3. The phase function and a dual solution

Take $s\in\mathcal D$ and $a_k=|s|^{-1/2}q^{k/2}$. All $sq^{-k}$ lie in $\mathcal D$.

**Lemma 5.** For $s\in\mathcal D$ the limit $\lim_kY(sq^{-k})=2P(x)(1,1)^T$ exists, $|P(x)|\le C|Y(s)|$, and $|Y(sq^{-k})-2P(x)(1,1)^T|\le Ca_k|Y(s)|$. The function $P$ extends to an analytic $h$-periodic function on $|\mathrm{Im}\,x|<\pi/2$, with $P(\bar x)=\overline{P(x)}$.
For real $s\to\infty$, $F(s)/H(s)=P(\log s)+O(s^{-1/2})$.

*Proof.* Let $V_k=Y(sq^{-k})$. By (6) and (7), $|V_k-\Pi V_{k-1}|\le Ca_k|V_{k-1}|$. Since $|\Pi|=1$ and $\sum a_k<\infty$ uniformly, $|V_k|\le C|V_0|$. Since $\Pi^2=\Pi$, $\Pi V_k-\Pi V_{k-1}=\Pi(V_k-\Pi V_{k-1})=O(a_k|V_0|)$. So $\Pi V_k$ converges
with error $O(a_k|V_0|)$. Also $V_k-\Pi V_k=(1-\Pi)(V_k-\Pi V_{k-1})=O(a_k|V_0|)$. The limit is in the range of $\Pi$, which is spanned by $(1,1)^T$. This defines $P$ on $\log\mathcal D$, and $P(x+h)=P(x)$ there.
A compact subset of the strip is moved into $\log\mathcal D$ by a translation by a multiple of $h$, because $\mathrm{Re}(sq^{-k})$ grows like $q^{-k}$ and $\log|sq^{-k}|$ grows linearly in $k$. The convergence is uniform there and the $Y(sq^{-k})$ are analytic, so $P$ is analytic.
The symmetry holds because $F_\pm$ and $H$ are real on the positive axis. For real $s=s_*q^{-k}$ with $s_*$ in a fixed period interval of $\mathcal D$, $|Y(s_*)|$ is bounded and
$F/H=\frac12(Y_1+c\,s^{-1/2}Y_2)=P(\log s)+O(s^{-1/2})$. $\square$

The adjugate of $T_s$ is $\Pi'+O(|s|^{-1/2})$ on $\mathcal D$ with $\Pi'=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$. Put $e=(1,-1)^T$. Then $\Pi'e=e$ and $|\Pi'|=1$.

**Lemma 6 (dual solution).** For $s\in\mathcal D$ the limit
$$\zeta(s)=\lim_{n\to\infty}\mathrm{adj}(T_{s/q})\,\mathrm{adj}(T_{s/q^2})\cdots\mathrm{adj}(T_{s/q^n})\,e$$
exists. It is continuous on $\mathcal D$, analytic in its interior, and $\zeta(s)=e+O(|s|^{-1/2})$ uniformly. It satisfies
$$T_{s/q}\,\zeta(s)=\det(T_{s/q})\,\zeta(s/q).\tag{8}$$
Moreover for every $s\in\mathcal D$
$$4P(x)=Y_2(s)\zeta_1(s)-Y_1(s)\zeta_2(s).\tag{9}$$

*Proof.* Let $Q_n$ be the product of the first $n$ adjugates. Then $|Q_n|\le\prod(1+Ca_k)\le C$ and $Q_ne-Q_{n-1}e=Q_{n-1}(\mathrm{adj}\,T_{s/q^n}-\Pi')e=O(a_n)$. This gives existence, uniform convergence, and $\zeta-e=O(|s|^{-1/2})$. By construction
$\zeta(s)=\mathrm{adj}(T_{s/q})\zeta(s/q)$, and $T\,\mathrm{adj}\,T=\det T$ gives (8). Let $\omega(s)=\det(Y(s),\zeta(s))=Y_1\zeta_2-Y_2\zeta_1$. By (6) and (8), with $T=T_{s/q}$,
$$\omega(s/q)=\det\big(TY(s),\ (\det T)^{-1}T\zeta(s)\big)=\omega(s).$$
So $\omega(s)=\omega(sq^{-k})$ for all $k$. As $k\to\infty$, $Y\to2P(x)(1,1)^T$ and $\zeta\to(1,-1)^T$, so $\omega(s)=-4P(x)$. $\square$

From now on $s_0$ is so large that $|\zeta_1|\ge\frac12$ and $|\zeta_1|,|\zeta_2|\le2$ on $\mathcal D$.

**The function $b$.** Put
$$g(s)=\exp\Big[\frac{x^2}{2h}+\frac{i\pi-\log(4c^2)}{h}\,x-2X_0s\Big].$$
Then $g(s/q)=\det(T_{s/q})\,g(s)$. Indeed the quadratic and linear terms change by $x+\frac h2+i\pi-\log(4c^2)$, the last term changes by $-2X_0s(q^{-1}-1)=-sM/q$, and $\det T_{s/q}=-\frac{q^{-1/2}s}{4c^2}e^{-sM/q}$ with $q^{-1/2}=e^{h/2}$. By (8) the vector
$g\zeta$ solves $(g\zeta)(s/q)=T_{s/q}(g\zeta)(s)$. Define on $\mathcal D$
$$b(s)=\frac{Y_1(s)}{g(s)\zeta_1(s)} .$$

**Lemma 7.** If $s\in\mathcal D$ and $Y_1(s)\ne0$, then $b(s/q)/b(s)=1+\rho(s)$ with
$$\rho(s)=\frac{4\,(T_{s/q})_{12}\,P(x)}{\zeta_1(s/q)\,\det(T_{s/q})\,Y_1(s)}.\tag{10}$$

*Proof.* Let $Z=g\zeta$ and $T=T_{s/q}$. Both $Y$ and $Z$ are multiplied by $T$, so
$Y_1(s/q)Z_1(s)-Y_1(s)Z_1(s/q)=T_{12}(Y_2Z_1-Y_1Z_2)(s)=4T_{12}\,g(s)P(x)$ by (9). Divide by $Z_1(s)Z_1(s/q)$ and then by $b(s)$, and use $g(s/q)=\det(T)g(s)$. $\square$

## 4. Proof of Theorem 2: upper bound

Let $L=\log(1/\delta)$. For $s=re^{i\theta}$ with $\theta=\pi/2-\delta$ we have $|\log|H(s)|+\frac{\log^2r}{4h}|\le C(1+\log r)$ for $r\ge1$, since $\mathrm{Re}(x^2)=\log^2r-\theta^2$.
Take $r_\delta=4\pi L/(M\delta)$ and $r_\delta\le|s|\le r_\delta/q$. Since $\sin\delta\ge2\delta/\pi$, $\mathrm{Re}\,s\ge8L/M$. For small $\delta$, $\log|s|\le4L$, so $s\in\mathcal D$. Lemma 5 and $|u|\le1$ give
$|P(x)|\le C|Y(s)|\le C|s|^{1/2}/|H(s)|$. Here $\log|s|=L+O(\log L)$. These $x$ cover one period. Hence
$$\log G(\delta)\le\frac{L^2}{4h}+O(L\log L).\tag{11}$$

## 5. Proof of Theorem 2: lower bound

Suppose that $\liminf_{\delta\to0}\log G(\delta)/L^2<1/(4h)$. We derive a contradiction.

**Step 1 (a long range of $\delta$).** By the maximum principle for the periodic analytic function $P$ on $|\mathrm{Im}\,x|\le\pi/2-\delta$, and since $|P(\bar x)|=|P(x)|$, the function $G$ is nonincreasing in $\delta$. By assumption there are $\kappa_0\in(0,1/(4h))$ and
$\delta_j\to0$ with $\log G(\delta_j)\le\kappa_0\Lambda^2$, $\Lambda=\log(1/\delta_j)$. Fix $\eta\in(0,1/4)$ with $\kappa_1:=\kappa_0/(1-2\eta)^2<1/(4h)$ and let $I_j=[\delta_j,\delta_j^{1-2\eta}]$. For $\delta\in I_j$ we have $L=\log(1/\delta)\ge(1-2\eta)\Lambda$, so
$$\log G(\delta)\le\log G(\delta_j)\le\kappa_1L^2 .\tag{12}$$

**Step 2 (a path).** Let $\epsilon\in(0,1)$ be small, to be fixed in terms of $a,\lambda,\kappa_1,\eta$ only. For $\delta\in I_j$ put $\xi(\delta)=\log(\epsilon L^2/\delta)$ and consider the segment
$$S_\delta=\{x=t+i(\pi/2-\delta):\ \xi(\delta)\le t\le\xi(\delta)+h\}.$$
On it $\epsilon L^2/\delta\le|s|\le\epsilon L^2/(q\delta)$, so $\log|s|=L+O_\epsilon(\log L)$ and $\frac2\pi\epsilon L^2\le\mathrm{Re}\,s\le\epsilon L^2/q$. For large $j$ this lies in the interior of $\mathcal D$ for all $\delta\in I_j$, because $\epsilon L^2$ exceeds any fixed multiple of $L$. All estimates below are uniform
in $\delta\in I_j$ as $j\to\infty$.

**Step 3 ($b$ has no zero and is almost periodic).** For $|s|\ge1$, $|Y(s)|\ge C^{-1}|u(s)|/|H(s)|$. With Lemma 1, on $S_\delta$
$$\log|Y(s)|\ge\frac{L^2}{4h}-\frac{2X_0\epsilon}{q}L^2-O_\epsilon(L\log L).$$
Let $\gamma=\frac1{4h}-\kappa_1>0$ and require $\epsilon(M/q^2+2X_0/q)\le\gamma/4$. By (12), $|P|\le|Y|/16$ on $S_\delta$ for large $j$. From (9), $|Y_2|\le2(4|P|+2|Y_1|)$, so $|Y|\le8|P|+4|Y_1|$, and hence $|Y_1|\ge|Y|/8>0$. Now (10), $|(T_{s/q})_{12}|\le1$ for large $|s|$, and
$|\det T_{s/q}|^{-1}\le C|s|^{-1}e^{M\mathrm{Re}\,s/q}$ give
$$|\rho(s)|\le\exp\Big(\kappa_1L^2+\frac{M\epsilon}{q^2}L^2-\frac{L^2}{4h}+\frac{2X_0\epsilon}{q}L^2+O_\epsilon(L\log L)\Big)\le e^{-\gamma L^2/2}\tag{13}$$
for large $j$. So $b$ is analytic and nonzero in a neighbourhood of every $S_\delta$, $\delta\in I_j$.

**Step 4 (winding number).** Regard $b$ as a function of $x$. With the principal argument,
$$N(\delta)=\frac1{2\pi}\Big[\int_{S_\delta}\mathrm{Im}\frac{b'(x)}{b(x)}\,dt-\arg(1+\rho(s_\delta))\Big],\qquad s_\delta=e^{\xi(\delta)+i(\pi/2-\delta)},$$
is an integer, because the integral is the change of $\arg b$ along $S_\delta$ and the ratio of the end values is $1+\rho(s_\delta)$. It is continuous in $\delta$. So $N(\delta)=N$ is constant on $I_j$. Let
$$\mu(\delta)=\frac1h\int_{\xi(\delta)}^{\xi(\delta)+h}\log|b(t+i(\pi/2-\delta))|\,dt .$$
Since $\partial_\delta\log|b(t+i(\pi/2-\delta))|=\mathrm{Re}(-ib'/b)=\mathrm{Im}(b'/b)$,
$$\mu'(\delta)=\frac{2\pi N}h+\frac1h\Big[\arg(1+\rho(s_\delta))+\xi'(\delta)\log|1+\rho(s_\delta)|\Big].$$
Here $|\xi'(\delta)|=\frac1\delta+\frac2{L\delta}\le\frac3\delta$. By (13) the integral over $I_j$ of the last term is at most a constant times $\int e^{-\gamma L^2/2}\delta^{-1}d\delta=\int e^{-\gamma L^2/2}dL$ over $L\ge(1-2\eta)\Lambda$. This tends to $0$. So
$$\mu(\delta)-\mu(\delta')=\frac{2\pi N}h(\delta-\delta')+o(1),\qquad\delta,\delta'\in I_j.\tag{14}$$

**Step 5 (size of $b$).** On $S_\delta$ we have $\log|g|=-2\log|H|-2X_0\mathrm{Re}\,s+O(\log|s|)$, by the definitions of $g$ and $H$. By Lemma 1, $\log|Y_1|\ge\log|Y|-\log8\ge-\log|H|-2X_0\mathrm{Re}\,s-O(\log|s|)$. Since $|u|\le1$, $\log|Y_1|\le-\log|H|$. Therefore
$$\log|H|-O(\log|s|)\le\log|b|\le\log|H|+2X_0\mathrm{Re}\,s+O(\log|s|),$$
and with $C_4=2X_0/q$, which does not depend on $\epsilon$,
$$\Big|\mu(\delta)+\frac{L^2}{4h}\Big|\le C_4\epsilon L^2+O_\epsilon(L\log L).\tag{15}$$

**Step 6 (contradiction).** Require also $C_4\epsilon\le\eta/(32h)$. This fixes $\epsilon$. Let $\delta^{(m)}=\delta_j^{1-m\eta}$, $m=0,1,2$, with $\log(1/\delta^{(m)})=(1-m\eta)\Lambda$. By (15), and since $1-(1-\eta)^2\ge\eta$,
$$|\mu(\delta^{(0)})-\mu(\delta^{(1)})|\ge\frac{\eta\Lambda^2}{4h}-2C_4\epsilon\Lambda^2-o(\Lambda^2)\ge\frac{\eta\Lambda^2}{8h}$$
for large $j$. Also by (15), $|\mu(\delta^{(1)})-\mu(\delta^{(2)})|\le\Lambda^2/h$ for large $j$. With (14) and $\delta^{(2)}-\delta^{(1)}\ge\frac12\delta^{(2)}$ this gives $|N|\le C\Lambda^2/\delta^{(2)}$. Put this back in (14),
$$|\mu(\delta^{(0)})-\mu(\delta^{(1)})|\le\frac{2\pi|N|}h\,\delta^{(1)}+o(1)\le C\Lambda^2\,\delta_j^{\eta}+o(1)\to0 .$$
This contradicts the lower bound $\eta\Lambda^2/(8h)$. So $\liminf\log G/L^2\ge1/(4h)$. With (11) the limit exists and equals $1/(4h)$. Theorems 1 and 2 are proved. $\square$

## 6. Two consequences

**Corollary 1 (harmonics).** Let $P(x)=\sum_np_ne^{2\pi inx/h}$. Then
$$\limsup_{n\to\infty}\frac{\log|p_n|+\pi^2n/h}{\log^2n}=\frac1{4h}.$$
In particular infinitely many harmonics are present, for all $a,\lambda>0$.

*Proof.* $P$ is real on the real axis, so $|p_{-n}|=|p_n|$. Shifting the contour gives $|p_n|\le G(\delta)e^{-(2\pi n/h)(\pi/2-\delta)}$ for $n\ge1$. With $\delta=1/n$ and (11), $\log|p_n|\le-\pi^2n/h+\frac{\log^2n}{4h}(1+o(1))$. Suppose the upper limit is below some $\kappa<1/(4h)$, with $\kappa>0$. Then
$G(\delta)\le C+2\sum_{n\ge1}\exp(\kappa\log^2n-2\pi n\delta/h)$. Let $\tau>0$. The terms with $n\le\delta^{-1-\tau}$ add up to at most $\delta^{-1-\tau}\exp(\kappa(1+\tau)^2L^2)$. For $n>\delta^{-1-\tau}$ and small $\delta$ we have $\kappa\log^2n\le\pi n\delta/h$, so these terms add up to at most $C/\delta$. Thus
$\limsup\log G/L^2\le\kappa(1+\tau)^2$ for every $\tau>0$, against Theorem 2. $\square$

**Corollary 2 (moments).** Let $s_n=2n/X_0$. Then $\dfrac{\mathbb E(X/X_0)^{2n}}{2H(s_n)}=P(\log s_n)+O(n^{-1/2})$, and this sequence does not converge, for all $a,\lambda>0$.

*Proof.* The law of $X$ is symmetric. With $y=(X_0-X)/X_0$, $\mathbb E(X/X_0)^{2n}=2\mathbb E[(1-y)^{2n};X>0]$ and $F(s_n)=\mathbb E\,e^{-2ny}$. The part of $F(s_n)$ with $X\le0$ is at most $e^{-2n}$. For $0\le y\le1$, $0\le1-e^y(1-y)=\sum_{k\ge2}\frac{k-1}{k!}y^k\le y^2$, since the coefficients add up to $1$. Hence
$0\le e^{-2ny}-(1-y)^{2n}=e^{-2ny}[1-(e^y(1-y))^{2n}]\le2ny^2e^{-2ny}$, and the difference of the expectations is at most $2nX_0^{-2}F''(s_n)$. The loss is nonnegative, so Cauchy's estimate on the circle of radius $r=s/\log s$ gives $F''(s)\le2r^{-2}F(s-r)$.
Since $\log(s-r)=\log s+O(1/\log s)$, $H(s-r)\le CH(s)$, and $F(s-r)\le CH(s)$. So the difference divided by $H(s_n)$ is $O(\log^2n/n)$, and $e^{-2n}/H(s_n)$ is smaller. Lemma 5 gives the formula. The numbers $s_n$ tend to infinity and $s_{n+1}/s_n\to1$, so $\log s_n$ is dense modulo $h$ in the limit.
Every value of $P$ on the real axis is a limit point, and $P$ is not constant there. $\square$

## 7. Which feature of the model is used

Nonconstancy is not automatic for such recursions. For $\Xi(s)=\prod_{k\ge1}\frac12(1+e^{-2^{-k}s})=(1-e^{-s})/s$ the product $s\,\Xi(s)$ tends to $1$, so the periodic factor of period $\log2$ is constant. In that example the transform and its normalization both decay like a power, on the real and on the imaginary axis.
Here the solution $u$ is bounded below by a power near the imaginary axis (Lemma 1), while $|H|$ is there as small as $\exp(-\log^2|s|/(4h))$. Step 5 uses exactly this gap. It holds for every $a,\lambda>0$.

The proof does not give a numerical lower bound for $\max P-\min P$. On the real axis the variation can be very small, since Corollary 1 allows a first harmonic of the order $e^{-\pi^2/h}=e^{-\pi/a}$ when $a$ is small.

````

### TOOL RESULT  2026-12-30T02:04:34

````
File created successfully at: /WORK/PC-9014367/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-30T02:04:36

````
command:
cd /WORK/PC-9014367; echo "- $(date -u '+%F %H:%M') UTC. Wrote the full proof. The sharp growth law replaces the plain unboundedness statement." >> out/log.md; echo "02:1x proof.md drafted in full. C runs in work/gr2 (growth). Next: verify.py (6 claims), attack list, README/summary.json." >> notes.md; find work/gr2 -size +0 | wc -l; grep -n ';' out/proof.md | head; sed -i 's/work\/gr\//work\/gr2\//' work/ana.py; python3 -I work/ana.py
````

### TOOL RESULT  2026-12-30T02:04:36

````
84
38:The stationary solution is $\int_0^\infty e^{-at}\sin t\;\sigma(-t)\,dt$ at time $0$. The process $\sigma(-t)$ has the law of $\sigma(t)$, so in law
210:*Proof.* The law of $X$ is symmetric. With $y=(X_0-X)/X_0$, $\mathbb E(X/X_0)^{2n}=2\mathbb E[(1-y)^{2n};X>0]$ and $F(s_n)=\mathbb E\,e^{-2ny}$. The part of $F(s_n)$ with $X\le0$ is at most $e^{-2n}$. For $0\le y\le1$, $0\le1-e^y(1-y)=\sum_{k\ge2}\frac{k-1}{k!}y^k\le y^2$, since the coefficients add up to $1$. Hence
(0.2, 1.0) n 36 h/2 0.3142
  L 8.23 max 20.186 mean 18.255 lead 26.933 ratio 0.749 sd 0.946 0.959 err 2e-04
  L 8.54 max 21.036 mean 19.912 lead 29.029 ratio 0.725 sd -0.537 0.304 err 1e-04
  L 8.86 max 23.797 mean 22.239 lead 31.204 ratio 0.763 sd -0.578 -0.064 err 1e-04
  L 9.17 max 25.978 mean 24.147 lead 33.457 ratio 0.776 sd 2.028 0.546 err 5e-05
  L 9.48 max 28.785 mean 26.584 lead 35.789 ratio 0.804 sd 1.377 0.361 err 5e-05
  L 9.80 max 31.067 mean 28.840 lead 38.199 ratio 0.813 sd 0.146 0.458 err 3e-05
  L 10.11 max 33.348 mean 31.370 lead 40.688 ratio 0.820 sd -0.424 0.441 err 3e-05
  L 10.43 max 35.857 mean 33.873 lead 43.255 ratio 0.829 sd -0.298 0.340 err 2e-05
  L 10.74 max 38.758 mean 36.638 lead 45.901 ratio 0.844 sd 0.846 0.481 err 9e-06
  L 11.05 max 41.036 mean 39.158 lead 48.625 ratio 0.844 sd 0.389 0.253 err 1e-05
(0.3, 0.5) n 25 h/2 0.4712
  L 7.13 max 12.827 mean 11.918 lead 13.477 ratio 0.952 sd 0.539 1.009 err 3e-03
  L 7.60 max 15.169 mean 14.100 lead 15.318 ratio 0.990 sd 0.085 0.470 err 1e-03
  L 8.07 max 17.533 mean 16.325 lead 17.276 ratio 1.015 sd 1.095 0.491 err 1e-03
  L 8.54 max 19.646 mean 18.665 lead 19.353 ratio 1.015 sd 0.617 0.547 err 1e-03
  L 9.01 max 22.421 mean 21.054 lead 21.547 ratio 1.041 sd 0.183 0.321 err 3e-04
  L 9.48 max 24.778 mean 23.959 lead 23.859 ratio 1.039 sd 0.654 0.729 err 1e-03
  L 9.96 max 28.056 mean 26.589 lead 26.289 ratio 1.067 sd 0.746 0.807 err 5e-05
  L 10.43 max 30.883 mean 29.582 lead 28.837 ratio 1.071 sd 0.973 0.329 err 3e-04
  L 10.90 max 33.759 mean 32.595 lead 31.502 ratio 1.072 sd 0.068 0.471 err 4e-05
  L 11.37 max 37.164 mean 35.767 lead 34.286 ratio 1.084 sd 0.176 0.562 err 3e-05
(0.5, 0.5) n 15 h/2 0.7854
  L 3.99 max 1.771 mean 0.885 lead 2.529 ratio 0.700 sd 0.696 1.443 err 2e-01
  L 4.77 max 3.109 mean 1.957 lead 3.624 ratio 0.858 sd 0.803 1.022 err 7e-02
  L 5.56 max 4.576 mean 3.883 lead 4.915 ratio 0.931 sd 1.135 1.313 err 1e-01
  L 6.34 max 6.461 mean 5.542 lead 6.402 ratio 1.009 sd 1.158 1.574 err 8e-02
  L 7.13 max 8.283 mean 7.456 lead 8.086 ratio 1.024 sd 0.901 0.574 err 4e-02
  L 7.91 max 10.240 mean 9.535 lead 9.966 ratio 1.027 sd 0.428 0.408 err 8e-02
  L 8.70 max 13.060 mean 12.126 lead 12.043 ratio 1.084 sd 1.070 1.098 err 3e-02
  L 9.48 max 15.412 mean 14.694 lead 14.315 ratio 1.077 sd 1.393 1.167 err 3e-02
  L 10.27 max 18.490 mean 17.489 lead 16.785 ratio 1.102 sd 0.653 0.692 err 9e-03
  L 11.05 max 21.183 mean 20.663 lead 19.450 ratio 1.089 sd 0.598 0.811 err 2e-02
(1.0, 1.0) n 7 h/2 1.5708
  L 0.06 max -0.662 mean -0.747 lead 0.000 ratio -2371.816 sd nan nan err 6e-02
  L 1.63 max -0.371 mean -0.750 lead 0.211 ratio -1.753 sd nan nan err 7e-02
  L 3.20 max 0.065 mean -0.625 lead 0.815 ratio 0.080 sd nan nan err 2e-01
  L 4.77 max 1.068 mean 0.259 lead 1.812 ratio 0.589 sd nan nan err 1e-01
  L 6.34 max 2.502 mean 1.460 lead 3.201 ratio 0.782 sd 1.709 1.961 err 2e-01
  L 7.91 max 3.922 mean 3.331 lead 4.983 ratio 0.787 sd 1.415 2.063 err 3e-01
  L 9.48 max 6.635 mean 5.486 lead 7.158 ratio 0.927 sd 1.696 1.942 err 3e-01
````

## ASSISTANT  2026-12-30T02:05:00

The growth law shows up: for a=0.3, log G / (L²/4h) sits near 1 with the expected curvature on average. The lower-order terms are visible, as (11) and (15) allow. Next is the self-contained checker.

### TOOL CALL Bash  2026-12-30T02:05:53

````
command:
cd /WORK/PC-9014367
sed -i 's/\\sin t\\;\\sigma(-t)/\\sin t\\,\\sigma(-t)/; s/\[(1-y)^{2n};X>0\]/[(1-y)^{2n}1\\{X>0\\}]/' out/proof.md; grep -c ';' out/proof.md
python3 -I - <<'E'
import glob
R=[]
for f in glob.glob('work/gr2/*.txt'):
    a,l,j=f.split('/')[-1][:-4].split('_');t=open(f).read().split()
    if len(t)==5: R.append((float(a),float(l),int(j),*t))
R.sort();open('out/runs/growth.csv','w').write('a,lambda,j,delta,L,max_log_abs_P,mean_log_abs_P,rel_change\n'+''.join(','.join(map(str,r))+'\n' for r in R));print(len(R))
E
ls work/gr2/done
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for "The half period survives for every damping and every switching rate".
Run: python3 -I verify.py   (numpy and mpmath, one core)
The theorems for all a, lambda > 0 are proved in proof.md.  This program tests the lemmas, the exact identities and
the consequences numerically in double precision (moments: mpmath).  A PASS never means more than the printed test."""
import csv, math, os, sys, time
import numpy as np
import mpmath as mp
T0 = time.time()
OK = {}
def report(n, ok, text):
    OK[n] = bool(ok)
    print("CLAIM %d: %s  %s  [%.0f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - T0), flush=True)

class Par:
    def __init__(self, a, lam):
        self.a, self.lam = a, lam
        self.h = math.pi*a; self.q = math.exp(-self.h); self.p = math.exp(-lam*math.pi)
        self.c = lam*math.sqrt(math.pi)/2; self.M = 2*(1+self.q)/(1+a*a); self.X0 = self.M/(2*(1-self.q))
        self.b = .25 + (math.log(lam*math.sqrt(math.pi)) - lam*math.pi)/self.h

def entries(s, P, order=24, dens=1.6, nf=10):
    """A(++), B(+-), C(--), D(-+) of proof.md (2), by Taylor steps, vectorised in s"""
    s = np.atleast_1d(np.asarray(s, complex)); S = abs(s).max(); z = -P.a+1j; t = 0.
    al = np.zeros((2, s.size), complex); be = al.copy(); al[0] = 1; be[1] = 1
    fl = 2*min(1/math.sqrt(S+1), .5)
    while t < math.pi-1e-15:
        ft = 2*math.exp(-P.a*t)*abs(math.sin(t))
        dt = min(dens/(S*max(ft, fl)+3*P.lam+3), math.pi-t)
        w = 2*np.exp(z*t); f = []
        for m in range(nf): f.append(w.imag); w = w*z*dt/(m+1)
        A = [al]; B = [be]
        for n in range(order):
            acc = f[0]*B[n]
            for m in range(1, min(n, nf-1)+1): acc = acc + f[m]*B[n-m]
            A.append(P.lam*dt*B[n]/(n+1)); B.append((P.lam*dt*A[n]-s*dt*acc)/(n+1))
        al = sum(A[::-1]); be = sum(B[::-1]); t += dt
    return al[0], be[0], be[1], al[1]

def logH(x, P): return -x*x/(4*P.h)+P.b*x
def chain(x, P, keep=3, bottom=-14.):
    """u=(F_+,F_-) at e^x, e^(x-h), ... starting from u=(1,1) at |s|<=e^bottom.  Returns the last levels [(x,u)]"""
    n = max(0, int(math.ceil((x.real.max()-bottom)/P.h))); u = np.ones((2, x.size), complex); out = []
    for k in range(n, -1, -1):
        xx = x-k*P.h; A, B, C, D = entries(np.exp(xx), P)
        u = P.p*np.array([B*u[0]+A*u[1], C*u[0]+D*u[1]]); out.append((xx, u))
    return out[-keep:]
def Yof(x, u, P): return np.array([u[0], np.exp(x/2)*u[1]/P.c])*np.exp(-logH(x, P))
def phase(x, P):
    """P(x) from three levels, one extrapolation step in s^(-1/2), and an error estimate"""
    r = math.exp(-P.h/2); v = [Yof(xx, u, P).sum(0)/4 for xx, u in chain(x, P)]
    e1 = (v[2]-r*v[1])/(1-r); e0 = (v[1]-r*v[0])/(1-r)
    return e1, np.maximum(abs(e1-e0), 1e-12)
def Tmat(x, P):
    s = np.exp(x); A, B, C, D = entries(s, P); r = np.exp((x-P.h)/2)
    return r/(2*P.c)*np.array([[B, P.c*A/r], [np.exp(x/2)*C/P.c, D*math.exp(P.h/2)]]), (A, B, C, D)
def detT(x, P):
    s = np.exp(x); return -math.exp(-P.h/2)*s/(4*P.c**2)*np.exp(-s*P.M)
def adj(T): return np.array([[T[1, 1], -T[0, 1]], [-T[1, 0], T[0, 0]]])
def mul(T, v): return np.einsum('ijk,jk->ik', T, v)

# ---------------------------------------------------------------- claim 1
def separated(v, e):
    """sampled test: do two phases differ by more than ten times the summed error estimates?"""
    i, j = v.argmax(), v.argmin(); return v[i]-v[j] > 10*(e[i]+e[j]), v.max()/v.min()
def claim1():
    ok = True; out = []
    for a, lam, top in [(2, .01, 2000), (1, .1, 1500), (1, 1, 6000), (.5, .5, 4000), (.4, .1, 800), (.3, .5, 9000), (3, 5, 6000)]:
        P = Par(a, lam); x = math.log(top)-np.arange(8)*P.h/8+0j; v, e = phase(x, P); s, r = separated(v.real, e); ok &= s
        out.append("(%g,%g):%.5g%s" % (a, lam, r, "" if s else "?"))
    P = Par(2, .01); v, e = phase(np.array([math.log(1500), math.log(100)+P.h])+0j, P); r = (v[0]/v[1]).real
    known = 3.68 < r < 3.77
    # negative control: uniform law, product (1+e^{-s/2^k})/2, normalisation 1/s, phase function constant
    x = np.log(200.)+np.arange(8)*np.log(2)/8; pr = np.ones(8)
    for k in range(1, 60): pr *= .5*(1+np.exp(-np.exp(x)*2.**-k))
    ctrl, rc = separated(pr*np.exp(x), np.full(8, 1e-12))
    print("  sampled max/min of P over one real period, (a,lambda):ratio  "+"  ".join(out))
    print("  a=2, lambda=0.01: P(log 1500)/P(log 100) = %.4f, enclosure in the note (3.68, 3.77)" % r)
    print("  negative control (uniform law, constant phase function): separated=%s, max/min-1=%.1e" % (ctrl, rc-1))
    report(1, ok and known and not ctrl, "sampled P is nonconstant at 7 pairs, known ratio reproduced, constant control rejected. All pairs: written proof")

# ---------------------------------------------------------------- claim 2
def claim2():
    rng = np.random.default_rng(7); worst = 0.; low = 1e300; tm = []; ed = 0.
    # Lemma 2 with C1 = 2 + pi/q on random intervals, integrals by Gauss-Legendre panels
    gx, gw = np.polynomial.legendre.leggauss(12)
    for _ in range(300):
        a = rng.choice([.1, .3, 1, 2]); q = math.exp(-math.pi*a)
        s = 10**rng.uniform(-1, 3.3)*np.exp(1j*rng.uniform(-1, 1)*math.pi/2*rng.choice([1, .999999]))
        if s.real < 0: s = 1j*s.imag
        Phi = lambda t: 2*(1-np.exp(-a*t)*(np.cos(t)+a*np.sin(t)))/(1+a*a)
        u1, u, v, v1 = np.sort(rng.uniform(0, math.pi, 4))
        if rng.random() < .3: u1 = u = 0.
        if rng.random() < .3: v = v1 = math.pi
        n = int(20+abs(s)*(v-u)/2); ed_ = np.linspace(u, v, n+1); m = (ed_[1:]+ed_[:-1])/2; hw = (v-u)/n/2
        w = m[:, None]+hw*gx; I1 = (np.exp(-s*(Phi(v1)-Phi(w)))*gw).sum()*hw; I2 = (np.exp(-s*(Phi(w)-Phi(u1)))*gw).sum()*hw
        worst = max(worst, max(abs(I1), abs(I2))*math.sqrt(abs(s))/(2+math.pi/q))
    for a, lam in [(1, 1), (.3, .5), (2, .01), (.5, 2)]:
        P = Par(a, lam); row = []
        for S in (50, 200, 800):     # boundary of the region D and one interior ray
            sr = np.array([2/P.M*math.log(S), .5*S]); s = sr+1j*np.sqrt(S*S-sr*sr); T, (A, B, C, D) = Tmat(np.log(s), P)
            row.append(math.sqrt(S)*abs(T-.5).sum(1).max()); ed = max(ed, abs((A*C-B*D)-np.exp(-s*P.M)).max())
        tm.append(row)
        # Lemma 1 with the constants of its proof.  The start minimum is sampled on q<=|s|<=1
        gr, gt = np.meshgrid(np.linspace(-P.h, 0, 7), np.linspace(0, math.pi/2, 7)); x0 = (gr+1j*gt).ravel()
        m0 = abs(chain(x0, P, 1)[0][1]).max(0).min()
        for S in (30., 300.):
            th = np.array([math.pi/2, math.pi/2-.02, math.pi/2-.2, .5]); x = math.log(S)+1j*th; u = abs(chain(x, P, 1)[0][1]).max(0)
            nst = math.ceil(math.log(S)/P.h); lb = m0*(P.p**2/2)**nst*np.exp(-2*P.X0*S*np.cos(th)); low = min(low, (u/lb).min())
    dec = all(r[2] < 1.5*r[0] for r in tm)
    print("  Lemma 2: largest ratio integral/bound on 300 random cases %.3f (must be <= 1)" % worst)
    print("  sqrt|s| |T_s-Pi| at |s|=50,200,800: "+"  ".join("[%.2f %.2f %.2f]" % tuple(r) for r in tm))
    print("  Lemma 1: smallest ratio |u|/bound %.2f (must be >= 1), determinant identity error %.1e" % (low, ed))
    report(2, worst <= 1 and dec and low >= 1 and ed < 1e-10, "sampled inequalities of Lemmas 1 and 2, bounded scaled error of T_s, determinant. Uniform statement: written proof")

# ---------------------------------------------------------------- claim 3
def claim3():
    e9 = e10 = eg = 0.; bad = 1e300
    for a, lam, dl in [(.3, .5, .3), (.5, .5, .2), (1, 1, .25), (.4, .1, .15)]:
        P = Par(a, lam); r0 = max(12., 2.5/P.M*math.log(1/dl+3)/math.sin(dl)); x = math.log(r0)+np.arange(5)*P.h/5+1j*(math.pi/2-dl)
        n = max(3, int(math.log(1500/r0)/P.h)); Y = [Yof(*chain(x, P, 1)[0], P)]
        Ts = [Tmat(x+k*P.h, P)[0] for k in range(1, n+1)]
        for T in Ts: Y.append(mul(T, Y[-1]))
        lim = Y[-1].sum(0)/4                      # P up to O(|s|^-1/2)
        # dual solution truncated at level n, normalised by det T (proof.md (8))
        Z = [None]*(n+1); Z[n] = np.array([np.ones(5), -np.ones(5)], complex)
        for k in range(n, 0, -1): Z[k-1] = mul(adj(Ts[k-1]), Z[k])
        w = [(Y[k][1]*Z[k][0]-Y[k][0]*Z[k][1])/4 for k in range(n+1)]
        size = [(abs(Y[k][1]*Z[k][0])+abs(Y[k][0]*Z[k][1]))/4 for k in range(n+1)]
        e9 = max(e9, max((abs(w[k]-lim)/size[k]).max() for k in range(n+1)))
        g = lambda x: np.exp(x*x/(2*P.h)+(1j*math.pi-math.log(4*P.c**2))/P.h*x-2*P.X0*np.exp(x))
        eg = max(eg, abs(g(x+P.h)/g(x)/detT(x+P.h, P)-1).max())
        b0, b1 = Y[0][0]/(g(x)*Z[0][0]), Y[1][0]/(g(x+P.h)*Z[1][0])
        rho = 4*Ts[0][0, 1]*w[0]/(Z[1][0]*detT(x+P.h, P)*Y[0][0]); e10 = max(e10, abs(b1/b0/(1+rho)-1).max())
        bad = min(bad, abs(b1/b0/(1-rho)-1).max())   # negative control: wrong sign
    print("  (9) error %.1e, functional equation of g %.1e, (10) error %.1e, control with wrong sign %.1e" % (e9, eg, e10, bad))
    report(3, max(e9, eg, e10) < 1e-8 and bad > 1e-3, "identities (9), (10) and the equation of g hold at 20 complex points (truncated dual solution)")

# ---------------------------------------------------------------- claim 4
def claim4():
    rows = {}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs", "growth.csv")) as fh:
        for r in csv.DictReader(fh): rows.setdefault((float(r["a"]), float(r["lambda"])), []).append((float(r["delta"]), float(r["L"]), float(r["max_log_abs_P"]), float(r["rel_change"])))
    ok = True; dif = 0.
    for (a, lam), R in sorted(rows.items()):
        R.sort(key=lambda r: r[1]); P = Par(a, lam)
        for d, L, m, e in [r for r in R if .02 < r[0] < .3][::3][:2]:      # recompute stored rows with this program
            r0 = max(300., 5/P.M*math.log(1/d+3)/math.sin(d)); x = math.log(r0)+np.arange(20)*P.h/20+1j*(math.pi/2-d)
            dif = max(dif, abs(math.log(abs(phase(x, P)[0]).max())-m))
        U = np.array([(r[1], r[2]) for r in R if r[1] > 4]); al = np.polyfit(U[:, 0], U[:, 1], 2)[0]*4*P.h
        if len(U) >= 8: ok &= .8 < al < 1.2 and not .8 < al/2 < 1.2    # control: the constant 1/(2h) is rejected
        print("  a=%g lambda=%g: %d rows, L up to %.2f, last log G/(L^2/4h)=%.3f, fitted L^2 coefficient times 4h = %.3f%s" % (a, lam, len(R), R[-1][1], R[-1][2]/(R[-1][1]**2/4/P.h), al, "" if len(U) >= 8 else " (too few rows, not tested)"))
    print("  stored rows recomputed, largest difference in log G %.1e" % dif)
    report(4, ok and dif < 1e-4, "stored growth data reproduced, fitted coefficient within 20 percent of 1/(4h), 1/(2h) rejected. The limit: written proof")

# ---------------------------------------------------------------- claim 5
def claim5():
    ok = True
    for a, lam in [(.3, .5), (.5, .5)]:
        P = Par(a, lam); K = 48; co = []; G = []
        for d in (.12, .06):
            r0 = max(1500., 9/P.M*math.log(1/d+3)/math.sin(d)); t = math.log(r0)+np.arange(K)*P.h/K; v, e = phase(t+1j*(math.pi/2-d), P)
            n = np.arange(1, 7); G.append(abs(v).max())   # p_{-n} is amplified on this line
            co.append(np.array([(v*np.exp(2j*math.pi*m*(t+1j*(math.pi/2-d))/P.h)).mean() for m in n]))
        rel = abs(co[0]/co[1]-1); bd = all((abs(co[i]) <= G[i]*np.exp(-2*math.pi*n/P.h*(math.pi/2-d))*(1+1e-9)).all() for i, d in enumerate((.12, .06)))
        ok &= rel[:4].max() < .05 and bd and abs(co[1]).min() > 0
        print("  a=%g lambda=%g: |p_n| exp(pi^2 n/h), n=1..6: %s, two-line disagreement n<=4: %.1e" % (a, lam, " ".join("%.3g" % z for z in abs(co[1])*np.exp(math.pi**2*n/P.h)), rel[:4].max()))
    report(5, ok, "first harmonics computed on two lines of the strip agree and are nonzero. The upper limit 1/(4h): written proof")

# ---------------------------------------------------------------- claim 6
def moments(a, lam, N, dps):
    """E X^d (d even), E X^d sigma (d odd) for d<=N from the stationary two-state linear dynamics"""
    mp.mp.dps = dps; a = mp.mpf(a); lam = mp.mpf(lam); out = [mp.mpf(1)]; prev = [mp.mpc(1)]
    for d in range(1, N+1):
        cur = []
        for j in range(d+1):
            k = d-j; t = (prev[j] if k else 0)-(prev[j-1] if j else 0); cur.append(mp.mpc(0, .5)*t/mp.mpc(a*d+2*lam*(d % 2), k-j))
        out.append(mp.re(mp.fsum(cur))*mp.factorial(d)); prev = cur
    return out
def claim6():
    ok = True; dF = 0.
    for a, lam in [("1", "0.1"), ("0.5", "0.5"), ("2", "0.01")]:
        N = 300; m = moments(a, lam, N, 80); m2 = moments(a, lam, 60, 120); P = Par(float(a), float(lam)); mp.mp.dps = 80
        ok &= abs(m[60]/m2[60]-1) < mp.mpf(10)**-40
        X0 = mp.coth(mp.pi*mp.mpf(a)/2)/(1+mp.mpf(a)**2)
        for s in (mp.mpc(12, 9), mp.mpc(3, 25)):          # model check at complex s: series against half-period product
            val = mp.exp(-s*X0)*mp.fsum(m[d]*s**d/mp.factorial(d) for d in range(N+1)); u = chain(np.array([complex(mp.log(s))]), P, 1)[0][1][0, 0]
            dF = max(dF, abs(complex(val)-u)/abs(u))
        ns = np.array([20, 30, 45, 70, 100, 150]); sn = 2*ns/float(X0); lift = np.ceil(np.log(2000/sn)/P.h)*P.h
        lift -= P.h*(np.log(sn)+lift > math.log(9000)); ph = np.concatenate([phase(np.array([y])+0j, P)[0].real for y in np.log(sn)+lift])
        rat = np.array([float(m[2*n]/X0**(2*n)/2) for n in ns])*np.exp(-logH(np.log(sn), P)); sc = np.sqrt(ns)*abs(rat/ph-1)
        ok &= sc[-1] < 1.5*sc[0]+.5
        print("  a=%s lambda=%s: normalised moments %s, phase values %s, sqrt(n)*rel.diff %s" % (a, lam, np.round(rat, 4), np.round(ph, 4), np.round(sc, 2)))
    print("  F_+ at complex s, moment series against half-period product: largest relative difference %.1e" % dF)
    report(6, ok and dF < 1e-8, "moment recursion agrees with the half-period system and with P(log s_n) up to O(n^-1/2) in the sampled range. Nonconvergence: written proof")

for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
good = all(OK.get(i) for i in range(1, 7))
print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED"); sys.exit(0 if good else 1)
E
cd out; (time timeout 110 python3 -I verify.py) 2>&1 | cut -c1-330
````

### TOOL RESULT  2026-12-30T02:07:43

````
0
84
ls: cannot access 'work/gr2/done': No such file or directory
  sampled max/min of P over one real period, (a,lambda):ratio  (2,0.01):8.4181  (1,0.1):1.3697?  (1,1):1.0918?  (0.5,0.5):1.007?  (0.4,0.1):1.0193?  (0.3,0.5):1.0004?  (3,5):8.2061?
  a=2, lambda=0.01: P(log 1500)/P(log 100) = 3.7614, enclosure in the note (3.68, 3.77)
  negative control (uniform law, constant phase function): separated=False, max/min-1=1.3e-15
CLAIM 1: FAIL  sampled P is nonconstant at 7 pairs, known ratio reproduced, constant control rejected. All pairs: written proof  [20 s]
/WORK/PC-9014367/out/verify.py:109: RuntimeWarning: divide by zero encountered in divide
  nst = math.ceil(math.log(S)/P.h); lb = m0*(P.p**2/2)**nst*np.exp(-2*P.X0*S*np.cos(th)); low = min(low, (u/lb).min())
  Lemma 2: largest ratio integral/bound on 300 random cases 0.281 (must be <= 1)
  sqrt|s| |T_s-Pi| at |s|=50,200,800: [1.93 1.33 1.08]  [0.40 0.20 0.17]  [39.69 22.13 12.98]  [4.50 2.55 1.50]
  Lemma 1: smallest ratio |u|/bound 2.09 (must be >= 1), determinant identity error 4.0e-16
CLAIM 2: PASS  sampled inequalities of Lemmas 1 and 2, bounded scaled error of T_s, determinant. Uniform statement: written proof  [23 s]

real	1m50.008s
user	1m49.876s
sys	0m0.051s
[This command modified 1 file you've previously read: proof.md. Call Read before editing.]
````

### TOOL CALL Bash  2026-12-30T02:08:31

````
command:
cd /WORK/PC-9014367/out
cat > ../work/patch.py <<'E'
import sys
s=open('verify.py').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b)
i=s.index("    al = np.zeros((2, s.size), complex); be = al.copy()");j=s.index("def logH(x, P)")
s=s[:i]+'''    K = s.size; A = np.zeros((order+1, 2*K), complex); B = A.copy(); A[0, :K] = 1; B[0, K:] = 1; ss = np.concatenate([s, s])
    fl = 2*min(1/math.sqrt(S+1), .5); fr = np.zeros(nf, complex)
    while t < math.pi-1e-15:
        ft = 2*math.exp(-P.a*t)*abs(math.sin(t))
        dt = min(dens/(S*max(ft, fl)+3*P.lam+3), math.pi-t)
        w = 2*cmath.exp(z*t)
        for m in range(nf): fr[nf-1-m] = w.imag; w = w*z*dt/(m+1)
        sd = ss*dt; ld = P.lam*dt
        for n in range(order):
            m = min(n, nf-1); acc = fr[nf-1-m:] @ B[n-m:n+1]
            A[n+1] = B[n]*(ld/(n+1)); B[n+1] = (ld*A[n]-sd*acc)/(n+1)
        A[0] = A.sum(0); B[0] = B.sum(0); t += dt
    return A[0, :K].copy(), B[0, :K].copy(), B[0, K:].copy(), A[0, K:].copy()

R6 = math.sqrt(6)
RA = np.array([[(88-7*R6)/360, (296-169*R6)/1800, (-2+3*R6)/225], [(296+169*R6)/1800, (88+7*R6)/360, (-2-3*R6)/225], [(16-R6)/36, (16+R6)/36, 1/9]])
RC = np.array([(4-R6)/10, (4+R6)/10, 1.])
def entries_damped(s, P, per_side=520):
    """the same entries for |arg s| well below pi/2 and any |s|<=1e12: three-stage Radau IIA on a graded mesh, all s in one batch"""
    s = np.asarray(s, complex); g = np.geomspace(1e-8, math.pi/2, per_side); K = s.size
    left = np.concatenate([[0.], g]); tl = left; I = np.eye(3)
    al = np.zeros((K, 2), complex); be = al.copy(); al[:, 0] = 1; be[:, 1] = 1
    steps = [(tl[i], tl[i+1]-tl[i], 0) for i in range(len(tl)-1)]+[(tl[i+1], tl[i+1]-tl[i], 1) for i in range(len(tl)-2, -1, -1)]
    for t, dt, side in steps:       # side 1: t is the distance to pi at the start of the step
        y = t-RC*dt if side else t+RC*dt
        f = 2*np.exp(-P.a*(math.pi-y if side else y))*np.sin(np.maximum(y, 0))
        # stage equations: a = al + lam dt RA b,  b = be + dt RA (lam a - s f b)
        m = I[None]-(P.lam*dt)**2*(RA@RA)[None]+dt*s[:, None, None]*(RA*f[None, :])[None]
        rhs = be[:, None, :]+P.lam*dt*RC[None, :, None]*al[:, None, :]
        b = np.linalg.solve(m, rhs); al = al+P.lam*dt*np.einsum('j,kjc->kc', RA[2], b); be = b[:, 2, :]
    A, B, D = al[:, 0], be[:, 0], al[:, 1]
    return A, B, (B*D+np.exp(-s*P.M))/A, D

'''+s[j:]
rep("import csv, math","import cmath, csv, math")
rep('''def Tmat(x, P):''','''def phase_damped(x, P, top=26.):
    """P(x) for |Im x|<=1.35 from |s| up to about e^top, with the change of the extrapolated value over one level"""
    x = np.asarray(x, complex); x = x+np.floor((top-x.real)/P.h)*P.h; n = int(math.ceil((x.real.max()+14)/P.h))
    X = np.array([x-k*P.h for k in range(n, -1, -1)]); E = [e.reshape(X.shape) for e in entries_damped(np.exp(X).ravel(), P)]
    u = np.ones((2, x.size), complex); v = []
    for k in range(n+1):
        A, B, C, D = (e[k] for e in E); u = P.p*np.array([B*u[0]+A*u[1], C*u[0]+D*u[1]]); v.append(Yof(X[k], u, P).sum(0)/4)
    r = math.exp(-P.h/2); e1 = (v[-1]-r*v[-2])/(1-r); e0 = (v[-2]-r*v[-3])/(1-r)
    return e1, np.maximum(abs(e1-e0), 1e-12)
def Tmat(x, P):''')
# claim 1
i=s.index("    for a, lam, top in [(2, .01, 2000)");j=s.index("        out.append(\"(%g,%g):%.5g%s\"")
s=s[:i]+'''    for a, lam in [(2, .01), (1, .1), (1, 1), (.5, .5), (.4, .1), (.3, .5), (.25, 3), (3, 5)]:
        P = Par(a, lam); v, e = phase_damped(np.arange(8)*P.h/8, P); s, r = separated(v.real, e); ok &= s; emax = max(emax, (e/abs(v)).max())
        chk = max(chk, max(abs(p/w-1).max() for p, w in zip(entries_damped(np.array([.3, 7+5j, 90, 200+150j]), P, 520), entries(np.array([.3, 7+5j, 90, 200+150j]), P))))
'''+s[j:]
rep("    ok = True; out = []\n    for a, lam in [(2, .01)","    ok = True; out = []; emax = chk = 0.\n    for a, lam in [(2, .01)")
rep("%.5g%s\" % (a, lam, r, \"\" if s else \"?\")","%.7g%s\" % (a, lam, r, \"\" if s else \" (not separated)\")")
rep("v, e = phase(np.array([math.log(1500), math.log(100)+P.h])+0j, P)","v, e = phase_damped(np.log([1500., 100.]), P)")
rep('''    print("  a=2, lambda=0.01: P(log''','''    print("  largest relative change of P over the last level %.1e, two integrators for the matrix entries differ by at most %.1e" % (emax, chk))
    print("  a=2, lambda=0.01: P(log''')
rep("report(1, ok and known","report(1, ok and chk < 1e-6 and known")
rep("nonconstant at 7 pairs","nonconstant at 8 pairs")
rep("lb = m0*(P.p**2/2)**nst*np.exp(-2*P.X0*S*np.cos(th)); low = min(low, (u/lb).min())","lb = np.log(m0)+nst*math.log(P.p**2/2)-2*P.X0*S*np.cos(th); low = min(low, (np.log(u)-lb).min())")
rep("smallest ratio |u|/bound %.2f (must be >= 1)","smallest log(|u|/bound) %.3f (must be >= 0)")
rep("dec and low >= 1","dec and low >= 0")
rep("int(math.log(1500/r0)/P.h)","int(math.log(700/r0)/P.h)")
# claim 5
i=s.index("        P = Par(a, lam); K = 48");j=s.index("        ok &= rel[:4].max()")
s=s[:i]+'''        P = Par(a, lam); K = 48; co = []; bd = True; n = np.arange(1, 7); t = np.arange(K)*P.h/K
        for y in (1.0, 1.3):                          # p_{-n} is amplified on the line Im x = y
            v, e = phase_damped(t+1j*y, P); co.append(np.array([(v*np.exp(2j*math.pi*m*(t+1j*y)/P.h)).mean() for m in n]))
            bd &= bool((abs(co[-1]) <= abs(v).max()*np.exp(-2*math.pi*n/P.h*y)*(1+1e-9)).all())
        rel = abs(co[0]/co[1]-1)
'''+s[j:]
rep("rel[:4].max() < .05","rel[:4].max() < 1e-2")
# claim 6
i=s.index("lift = np.ceil(np.log(2000/sn)");j=s.index("        rat = np.array(")
s=s[:i].rstrip()+"\n        ph = phase_damped(np.log(sn), P)[0].real\n"+s[j:]
open('verify.py','w').write(s)
E
python3 -I ../work/patch.py && sed 's/^for f in (claim1.*$/for f in [globals()["claim"+k] for k in sys.argv[1]]: f()/; s/OK.get(i) for i in range(1, 7)/OK.values()/; s/os.path.dirname(os.path.abspath(__file__))/"."/' verify.py > ../work/v1.py
for k in 1 2 3 4 5 6; do (timeout 100 python3 -I ../work/v1.py $k > ../work/c$k.log 2>&1; echo exit $? >> ../work/c$k.log) & done; wait; cut -c1-420 ../work/c?.log; ls ../work/gr2/done; ls ../work/gr2 | wc -l
````

### TOOL RESULT  2026-12-30T02:10:11

````
[1]   Done                    ( timeout 100 python3 -I ../work/v1.py $k > ../work/c$k.log 2>&1; echo exit $? >> ../work/c$k.log )
[2]   Done                    ( timeout 100 python3 -I ../work/v1.py $k > ../work/c$k.log 2>&1; echo exit $? >> ../work/c$k.log )
[3]   Done                    ( timeout 100 python3 -I ../work/v1.py $k > ../work/c$k.log 2>&1; echo exit $? >> ../work/c$k.log )
[4]   Done                    ( timeout 100 python3 -I ../work/v1.py $k > ../work/c$k.log 2>&1; echo exit $? >> ../work/c$k.log )
[5]-  Done                    ( timeout 100 python3 -I ../work/v1.py $k > ../work/c$k.log 2>&1; echo exit $? >> ../work/c$k.log )
[6]+  Done                    ( timeout 100 python3 -I ../work/v1.py $k > ../work/c$k.log 2>&1; echo exit $? >> ../work/c$k.log )
  sampled max/min of P over one real period, (a,lambda):ratio  (2,0.01):9.232079  (1,0.1):1.399719  (1,1):1.088027  (0.5,0.5):1.007524  (0.4,0.1):1.019793  (0.3,0.5):1.000291  (0.25,3):1.000007  (3,5):5.638666
  largest relative change of P over the last level 9.0e-03, two integrators for the matrix entries differ by at most 7.2e-07
  a=2, lambda=0.01: P(log 1500)/P(log 100) = 3.7262, enclosure in the note (3.68, 3.77)
  negative control (uniform law, constant phase function): separated=False, max/min-1=1.3e-15
CLAIM 1: PASS  sampled P is nonconstant at 8 pairs, known ratio reproduced, constant control rejected. All pairs: written proof  [1 s]
ALL CLAIMS PASS
exit 0
  Lemma 2: largest ratio integral/bound on 300 random cases 0.281 (must be <= 1)
  sqrt|s| |T_s-Pi| at |s|=50,200,800: [1.93 1.33 1.08]  [0.40 0.20 0.17]  [39.69 22.13 12.98]  [4.50 2.55 1.50]
  Lemma 1: smallest log(|u|/bound) 0.735 (must be >= 0), determinant identity error 4.0e-16
CLAIM 2: PASS  sampled inequalities of Lemmas 1 and 2, bounded scaled error of T_s, determinant. Uniform statement: written proof  [1 s]
ALL CLAIMS PASS
exit 0
exit 124
  a=0.2 lambda=1: 37 rows, L up to 11.37, last log G/(L^2/4h)=0.842, fitted L^2 coefficient times 4h = 1.214
  a=0.3 lambda=0.5: 25 rows, L up to 11.37, last log G/(L^2/4h)=1.084, fitted L^2 coefficient times 4h = 1.259
  a=0.5 lambda=0.5: 15 rows, L up to 11.05, last log G/(L^2/4h)=1.089, fitted L^2 coefficient times 4h = 1.092
  a=1 lambda=1: 7 rows, L up to 9.48, last log G/(L^2/4h)=0.927, fitted L^2 coefficient times 4h = 1.628 (too few rows, not tested)
  stored rows recomputed, largest difference in log G 4.2e-07
CLAIM 4: FAIL  stored growth data reproduced, fitted coefficient within 20 percent of 1/(4h), 1/(2h) rejected. The limit: written proof  [2 s]
SOME CLAIM FAILED
exit 1
  a=0.3 lambda=0.5: |p_n| exp(pi^2 n/h), n=1..6: 0.594 0.768 1.12 2.07 1.26 1.14, two-line disagreement n<=4: 4.1e-03
  a=0.5 lambda=0.5: |p_n| exp(pi^2 n/h), n=1..6: 0.374 0.56 0.719 0.787 0.736 0.6, two-line disagreement n<=4: 1.0e-05
CLAIM 5: PASS  first harmonics computed on two lines of the strip agree and are nonzero. The upper limit 1/(4h): written proof  [3 s]
ALL CLAIMS PASS
exit 0
  a=1 lambda=0.1: normalised moments [0.9842 0.9262 0.998  1.1448 1.2558 1.3247], phase values [1.025  0.9462 1.0039 1.1465 1.2571 1.326 ], sqrt(n)*rel.diff [0.18 0.12 0.04 0.01 0.01 0.01]
  a=0.5 lambda=0.5: normalised moments [0.3483 0.3495 0.3525 0.3558 0.3556 0.3539], phase values [0.3526 0.3506 0.3511 0.3531 0.3524 0.3505], sqrt(n)*rel.diff [0.05 0.02 0.03 0.06 0.09 0.12]
  a=2 lambda=0.01: normalised moments [1.05229000e+01 1.36968000e+01 1.74128000e+01 2.15492000e+01
 2.40982000e+01 2.16699036e+24], phase values [10.572  13.741  17.4548 21.5931 24.1481 24.7555], sqrt(n)*rel.diff [2.00000000e-02 2.00000000e-02 2.00000000e-02 2.00000000e-02
 2.00000000e-02 1.07209069e+24]
  F_+ at complex s, moment series against half-period product: largest relative difference 2.0e-07
CLAIM 6: FAIL  moment recursion agrees with the half-period system and with P(log s_n) up to O(n^-1/2) in the sampled range. Nonconvergence: written proof  [4 s]
SOME CLAIM FAILED
exit 1
../work/gr2/done
86
````

### TOOL CALL Bash  2026-12-30T02:10:41

````
command:
cd /WORK/PC-9014367/out
cat > ../work/fit.py <<'E'
import csv,math,numpy as np,collections
R=collections.defaultdict(list)
for r in csv.DictReader(open('runs/growth.csv')): R[float(r['a']),float(r['lambda'])].append((float(r['L']),float(r['max_log_abs_P']),float(r['mean_log_abs_P'])))
for k,v in sorted(R.items()):
    v=np.array(sorted(v));h=math.pi*k[0]
    for L0 in (3,4,5,6):
        U=v[v[:,0]>L0];L=U[:,0]
        if len(L)<6: continue
        o=[]
        for col in (1,2):
            o.append(np.polyfit(L,U[:,col],2)[0]*4*h)
            X=np.stack([(L+np.log(L))**2/4/h,L,1+0*L],1);o.append(np.linalg.lstsq(X,U[:,col],rcond=None)[0][0])
        print(k,L0,len(L),'max: plain %.3f corrected %.3f | mean: plain %.3f corrected %.3f'%tuple(o))
E
python3 -I ../work/fit.py
cat > ../work/patch2.py <<'E'
s=open('verify.py').read()
def rep(a,b):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b)
rep("dt = min(dens/(S*max(ft, fl)+3*P.lam+3), math.pi-t)","dt = min(dens/(S*max(ft, fl)+3*P.lam+3), .25/(1+P.a), math.pi-t)")
rep("n = max(3, int(","n = max(1, int(")
rep("N = 300; m = moments(a, lam, N, 80); m2 = moments(a, lam, 60, 120)","N = 300; m = moments(a, lam, N, 260); m2 = moments(a, lam, N, 320)")
rep("mp.mp.dps = 80\n        ok &= abs(m[60]/m2[60]-1) < mp.mpf(10)**-40","mp.mp.dps = 260\n        ok &= all(abs(m[d]/m2[d]-1) < mp.mpf(10)**-30 for d in range(2, N+1, 2))")
open('verify.py','w').write(s)
E
python3 -I ../work/patch2.py
cat > ../work/fh.py <<'E'
import sys;src=open(sys.argv[1]).read().split("for f in (claim1")[0];exec(src)
for a,l in [(.5,.5),(1,1),(2,.01),(.3,.5)]:
    P=Par(a,l);x0=np.array([.2,.7])*P.h
    ph=phase_damped(x0,P)[0].real;o=[]
    top=26;X0=x0+np.floor((top-x0)/P.h)*P.h;n=int(np.ceil((X0.max()+14)/P.h));X=np.array([X0-k*P.h for k in range(n,-1,-1)])+0j
    E=[e.reshape(X.shape) for e in entries_damped(np.exp(X).ravel(),P)];u=np.ones((2,2),complex)
    for k in range(n+1):
        A,B,C,D=(e[k] for e in E);u=P.p*np.array([B*u[0]+A*u[1],C*u[0]+D*u[1]])
        if X[k,0].real>1: o.append((round(X[k,0].real,1),np.round((np.exp(X[k]/2)*(u.sum(0)/2*np.exp(-logH(X[k],P))/ph-1)).real,3)))
    print(a,l,o[::max(1,len(o)//7)])
E
python3 -I ../work/fh.py verify.py
sed 's/^for f in (claim1.*$/for f in [globals()["claim"+k] for k in sys.argv[1]]: f()/; s/OK.get(i) for i in range(1, 7)/OK.values()/; s/os.path.dirname(os.path.abspath(__file__))/"."/' verify.py > ../work/v1.py
for k in 1 3 6; do (time timeout 80 python3 -I ../work/v1.py $k) > ../work/c$k.log 2>&1 & done; wait; cut -c1-420 ../work/c[136].log | grep -v -e user -e sys
````

### TOOL RESULT  2026-12-30T02:10:48

````
(0.2, 1.0) 3 27 max: plain 1.228 corrected 1.091 | mean: plain 1.233 corrected 1.095
(0.2, 1.0) 4 24 max: plain 1.214 corrected 1.089 | mean: plain 1.205 corrected 1.080
(0.2, 1.0) 5 21 max: plain 1.177 corrected 1.063 | mean: plain 1.176 corrected 1.061
(0.2, 1.0) 6 18 max: plain 1.128 corrected 1.025 | mean: plain 1.170 corrected 1.062
(0.3, 0.5) 3 18 max: plain 1.260 corrected 1.121 | mean: plain 1.180 corrected 1.049
(0.3, 0.5) 4 16 max: plain 1.259 corrected 1.130 | mean: plain 1.193 corrected 1.070
(0.3, 0.5) 5 14 max: plain 1.223 corrected 1.105 | mean: plain 1.184 corrected 1.070
(0.3, 0.5) 6 12 max: plain 1.217 corrected 1.106 | mean: plain 1.126 corrected 1.023
(0.5, 0.5) 3 11 max: plain 1.135 corrected 1.005 | mean: plain 1.145 corrected 1.014
(0.5, 0.5) 4 9 max: plain 1.092 corrected 0.981 | mean: plain 1.075 corrected 0.965
(0.5, 0.5) 5 8 max: plain 1.072 corrected 0.969 | mean: plain 1.219 corrected 1.102
(0.5, 0.5) 6 7 max: plain 1.094 corrected 0.995 | mean: plain 1.193 corrected 1.084
0.5 0.5 [(np.float64(1.9), array([0.238, 0.166])), (np.float64(5.0), array([0.381, 0.358])), (np.float64(8.2), array([0.425, 0.419])), (np.float64(11.3), array([0.438, 0.437])), (np.float64(14.5), array([0.442, 0.441])), (np.float64(17.6), array([0.443, 0.443])), (np.float64(20.7), array([0.443, 0.443])), (np.float64(23.9), array([0.443, 0.443]))]
1 1 [(np.float64(3.8), array([0.696, 0.565])), (np.float64(6.9), array([0.825, 0.777])), (np.float64(10.1), array([0.868, 0.852])), (np.float64(13.2), array([0.881, 0.877])), (np.float64(16.3), array([0.885, 0.884])), (np.float64(19.5), array([0.886, 0.886])), (np.float64(22.6), array([0.886, 0.886])), (np.float64(25.8), array([0.886, 0.886]))]
2 0.01 [(np.float64(1.3), array([-1.788, -0.103])), (np.float64(7.5), array([-0.014,  0.004])), (np.float64(13.8), array([0.008, 0.009])), (np.float64(20.1), array([0.008, 0.009]))]
0.3 0.5 [(np.float64(1.1), array([ 0.009, -0.062])), (np.float64(4.0), array([0.289, 0.258])), (np.float64(6.8), array([0.393, 0.383])), (np.float64(9.6), array([0.428, 0.424])), (np.float64(12.4), array([0.439, 0.438])), (np.float64(15.3), array([0.442, 0.442])), (np.float64(18.1), array([0.443, 0.443])), (np.float64(20.9), array([0.443, 0.443])), (np.float64(23.8), array([0.443, 0.443]))]
[1]   Done                    ( time timeout 80 python3 -I ../work/v1.py $k ) > ../work/c$k.log 2>&1
[2]-  Done                    ( time timeout 80 python3 -I ../work/v1.py $k ) > ../work/c$k.log 2>&1
[3]+  Exit 1                  ( time timeout 80 python3 -I ../work/v1.py $k ) > ../work/c$k.log 2>&1
  sampled max/min of P over one real period, (a,lambda):ratio  (2,0.01):9.232079  (1,0.1):1.399719  (1,1):1.088027  (0.5,0.5):1.007524  (0.4,0.1):1.019793  (0.3,0.5):1.000291  (0.25,3):1.000007  (3,5):5.638666
  largest relative change of P over the last level 9.0e-03, two integrators for the matrix entries differ by at most 7.2e-07
  a=2, lambda=0.01: P(log 1500)/P(log 100) = 3.7262, enclosure in the note (3.68, 3.77)
  negative control (uniform law, constant phase function): separated=False, max/min-1=1.3e-15
CLAIM 1: PASS  sampled P is nonconstant at 8 pairs, known ratio reproduced, constant control rejected. All pairs: written proof  [1 s]
ALL CLAIMS PASS

real	0m1.536s
/WORK/PC-9014367/out/../work/v1.py:161: RuntimeWarning: overflow encountered in divide
  eg = max(eg, abs(g(x+P.h)/g(x)/detT(x+P.h, P)-1).max())
/WORK/PC-9014367/out/../work/v1.py:161: RuntimeWarning: invalid value encountered in divide
  eg = max(eg, abs(g(x+P.h)/g(x)/detT(x+P.h, P)-1).max())
/WORK/PC-9014367/out/../work/v1.py:162: RuntimeWarning: divide by zero encountered in divide
  b0, b1 = Y[0][0]/(g(x)*Z[0][0]), Y[1][0]/(g(x+P.h)*Z[1][0])
/WORK/PC-9014367/out/../work/v1.py:163: RuntimeWarning: divide by zero encountered in divide
  rho = 4*Ts[0][0, 1]*w[0]/(Z[1][0]*detT(x+P.h, P)*Y[0][0]); e10 = max(e10, abs(b1/b0/(1+rho)-1).max())
/WORK/PC-9014367/out/.
[... 1525 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T02:11:24

````
command:
cd /WORK/PC-9014367
echo "- $(date -u '+%F %H:%M') UTC. Growth data: a plain quadratic fit gives 1.09 to 1.26 times 1/(4h) and misses a 20 percent band set in advance. With the L log L correction suggested by the scale |s| of order L/delta it gives 0.98 to 1.13. Fixed the criterion (corrected fit, L>4, within 15 percent) and then started two new parameter pairs as a test." >> out/log.md
python3 -I - <<'E'
import math
o=[]
for a,l in [(.25,.2),(.4,1)]:
    h=math.pi*a;d=math.pi/2*.6;j=0
    while d>2.4e-5: o.append((d,a,l,j));d*=math.exp(-h/2);j+=1
o.sort();open('work/jobs3.txt','w').write(''.join('%r %r %r %d\n'%t for t in o));print(len(o))
E
mkdir -p work/gr3; sed 's/gr2/gr3/g; s/jobs2/jobs3/' work/run2.sh > work/run3.sh; nohup setsid sh work/run3.sh "$PWD" > work/run3.log 2>&1 &
cd /WORK/PC-9014367/out
cat > ../work/patch3.py <<'E'
s=open('verify.py').read()
def rep(a,b):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b)
rep("bottom=-14.","bottom=-34."); rep("(x.real.max()+14)","(x.real.max()+34)"); rep("per_side=520","per_side=800"); rep(", P, 520)",", P)")
i=s.index("    for a, lam, dl in [(.3, .5, .3)");j=s.index("# ---------------------------------------------------------------- claim 4")
s=s[:i]+'''    npt = 0; big = 0
    for a, lam, dl, rmin in [(.3, .5, .3, 12.), (.3, .5, .02, 12.), (.5, .5, .2, 12.), (.5, .5, .01, 20.), (1, 1, .25, 12.), (1, 1, .003, 20.), (.4, .1, .15, 12.)]:
        P = Par(a, lam); x = math.log(rmin)+np.arange(5)*P.h/5+1j*(math.pi/2-dl)
        n = max(1, int(math.log(500/rmin)/P.h)); Y = [Yof(*chain(x, P, 1)[0], P)]
        Ts = [Tmat(x+k*P.h, P)[0] for k in range(1, n+1)]
        for T in Ts: Y.append(mul(T, Y[-1]))
        # dual solution started from e=(1,-1) at level n.  Then (9) holds with (Y_1+Y_2)/4 at level n in place of P
        top = Y[-1].sum(0)/4; Z = [None]*(n+1); Z[n] = np.array([np.ones(5), -np.ones(5)], complex)
        for k in range(n, 0, -1): Z[k-1] = mul(adj(Ts[k-1]), Z[k])
        for k in range(n+1):
            w = (Y[k][1]*Z[k][0]-Y[k][0]*Z[k][1])/4; size = (abs(Y[k][1]*Z[k][0])+abs(Y[k][0]*Z[k][1]))/4
            e9 = max(e9, float(np.max(abs(w-top)/size))); assert np.isfinite(w/size).all()
        lg = lambda x: x*x/(2*P.h)+(1j*math.pi-math.log(4*P.c**2))/P.h*x-2*P.X0*np.exp(x)
        ld = 1j*math.pi-P.h/2+x+P.h-math.log(4*P.c**2)-np.exp(x+P.h)*P.M      # a logarithm of det T_{s/q} from (6)
        df = (lg(x+P.h)-lg(x)-ld)/(2j*math.pi); eg = max(eg, float(np.max(abs(df-np.round(df.real)))))
        # (10) multiplied by det T_{s/q}, which avoids underflow
        lhs = Y[1][0]*Z[0][0]/(Y[0][0]*Z[1][0]); det = np.exp(ld); term = 4*Ts[0][0, 1]*top/(Z[1][0]*Y[0][0]); sz = abs(lhs)+abs(det)+abs(term)
        assert np.isfinite(lhs).all() and np.isfinite(term).all() and np.isfinite(det).all()
        e10 = max(e10, float(np.max(abs(lhs-det-term)/sz))); npt += 5; sel = abs(det) > .01*sz; big += int(sel.sum())
        if sel.any(): bad = min(bad, float(np.min((abs(lhs+det-term)/sz)[sel])))
    print("  (9) error %.1e, functional equation of g %.1e, (10) error %.1e.  Points %d, with both terms of (10) visible %d, control with det sign reversed %.1e" % (e9, eg, e10, npt, big, bad))
    report(3, max(e9, eg, e10) < 1e-9 and big >= 5 and .01 < bad < 1e300, "identities (9), (10) and the equation of g hold at %d complex points (dual solution truncated at a finite level)" % npt)

'''+s[j:]
i=s.index("        U = np.array([(r[1], r[2])");j=s.index("    print(\"  stored rows recomputed")
s=s[:i]+'''        U = np.array([(r[1], r[2]) for r in R if r[1] > 4]); L = U[:, 0]
        if len(L) < 8: print("  a=%g lambda=%g: only %d rows with L>4, not fitted" % (a, lam, len(L))); continue
        plain = np.polyfit(L, U[:, 1], 2)[0]*4*P.h
        co = np.linalg.lstsq(np.stack([(L+np.log(L))**2/4/P.h, L, 1+0*L], 1), U[:, 1], rcond=None)[0][0]
        ok &= abs(co-1) < .15 and abs(co/2-1) > .15; nf += 1            # control: 1/(2h) in place of 1/(4h)
        print("  a=%g lambda=%g: %d rows, 4<L<=%.2f, last log G/(L^2/4h)=%.3f, coefficient times 4h: (L+log L)^2 fit %.3f, plain L^2 fit %.3f" % (a, lam, len(L), L[-1], U[-1, 1]/(L[-1]**2/4/P.h), co, plain))
'''+s[j:]
rep("ok = True; dif = 0.\n","ok = True; dif = 0.; nf = 0\n")
rep("ok and dif < 1e-4, \"stored growth data reproduced, fitted coefficient within 20 percent of 1/(4h), 1/(2h) rejected.","ok and nf >= 5 and dif < 1e-4, \"stored growth data reproduced at sampled rows, corrected fit within 15 percent of 1/(4h) at 5 pairs, 1/(2h) rejected.")
rep("ok &= sc[-1] < 1.5*sc[0]+.5","ok &= bool(sc.max() < .5)")
open('verify.py','w').write(s)
E
python3 -I ../work/patch3.py
sed 's/^for f in (claim1.*$/for f in [globals()["claim"+k] for k in sys.argv[1]]: f()/; s/OK.get(i) for i in range(1, 7)/OK.values()/; s/os.path.dirname(os.path.abspath(__file__))/"."/' verify.py > ../work/v1.py
for k in 1 2 3 5 6; do (time timeout 80 python3 -I ../work/v1.py $k) > ../work/c$k.log 2>&1 & pids="$pids $!"; done; wait $pids; cut -c1-400 ../work/c[12356].log | grep -v -e user -e sys -e '^$'
````

### TOOL CALL Bash  2026-12-30T02:11:26

````
command:
cd /WORK/PC-9014367; T=/TOOLS
(timeout 50 python3 -I $T/list_issues.py PC-9014367 | head -8) & (timeout 50 python3 -I $T/list_issues.py PC-9014367 --comments 14367 2>&1 | tail -15 | cut -c1-300) &
(timeout 60 python3 -I $T/list_citing.py 2406.06120 --grep period,edge,oscillat,log 2>&1 | head -25 | cut -c1-200) & (timeout 60 python3 -I $T/list_citing.py 2208.06848 --grep period,edge,oscillat,log 2>&1 | head -25 | cut -c1-200) & wait
curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.github.com/repos/DelicateNorman/active-oscillator-edge/commits | grep -E '"(sha|date|message)"' | head -12
find work/gr3 -size +0 | wc -l
````

### TOOL CALL WebSearch  2026-12-30T02:11:27

````
query:
nonconstant log-periodic Laplace transform edge of support run-and-tumble particle underdamped harmonic trap periodic factor all switching rates proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T02:11:28

````
query:
linear q-difference system periodic connection coefficient nonconstant growth at edge of strip exp(log^2) Laplace transform thesis pantograph equation "periodic function" never constant

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T02:11:29

````
query:
github.io OR zenodo "run-and-tumble" OR "telegraph noise" oscillator stationary density support edge log-periodic oscillation "even moments" half period

mode:
standard
````

### TOOL RESULT  2026-12-30T02:11:31

````
44
[1]+  Done                    nohup setsid sh work/run3.sh "$PWD" > work/run3.log 2>&1  (wd: /WORK/PC-9014367)
(wd now: /WORK/PC-9014367/out)
[1]   Done                    ( time timeout 80 python3 -I ../work/v1.py $k ) > ../work/c$k.log 2>&1
[2]   Done                    ( time timeout 80 python3 -I ../work/v1.py $k ) > ../work/c$k.log 2>&1
[3]   Done                    ( time timeout 80 python3 -I ../work/v1.py $k ) > ../work/c$k.log 2>&1
[4]-  Done                    ( time timeout 80 python3 -I ../work/v1.py $k ) > ../work/c$k.log 2>&1
[5]+  Done                    ( time timeout 80 python3 -I ../work/v1.py $k ) > ../work/c$k.log 2>&1
  sampled max/min of P over one real period, (a,lambda):ratio  (2,0.01):9.232079  (1,0.1):1.399719  (1,1):1.088027  (0.5,0.5):1.007524  (0.4,0.1):1.019793  (0.3,0.5):1.000291  (0.25,3):1.000007  (3,5):5.638663
  largest relative change of P over the last level 9.0e-03, two integrators for the matrix entries differ by at most 8.2e-08
  a=2, lambda=0.01: P(log 1500)/P(log 100) = 3.7262, enclosure in the note (3.68, 3.77)
  negative control (uniform law, constant phase function): separated=False, max/min-1=1.3e-15
CLAIM 1: PASS  sampled P is nonconstant at 8 pairs, known ratio reproduced, constant control rejected. All pairs: written proof  [3 s]
ALL CLAIMS PASS
real	0m2.685s
  Lemma 2: largest ratio integral/bound on 300 random cases 0.281 (must be <= 1)
  sqrt|s| |T_s-Pi| at |s|=50,200,800: [1.93 1.33 1.08]  [0.40 0.20 0.17]  [39.69 22.13 12.98]  [4.50 2.55 1.50]
  Lemma 1: smallest log(|u|/bound) 0.735 (must be >= 0), determinant identity error 2.3e-16
CLAIM 2: PASS  sampled inequalities of Lemmas 1 and 2, bounded scaled error of T_s, determinant. Uniform statement: written proof  [2 s]
ALL CLAIMS PASS
real	0m1.715s
  (9) error 2.6e-16, functional equation of g 7.5e-14, (10) error 2.2e-13.  Points 35, with both terms of (10) visible 13, control with det sign reversed 6.6e-02
CLAIM 3: PASS  identities (9), (10) and the equation of g hold at 35 complex points (dual solution truncated at a finite level)  [2 s]
ALL CLAIMS PASS
real	0m2.374s
  a=0.3 lambda=0.5: |p_n| exp(pi^2 n/h), n=1..6: 0.594 0.768 1.12 2.07 1.26 1.14, two-line disagreement n<=4: 7.9e-07
  a=0.5 lambda=0.5: |p_n| exp(pi^2 n/h), n=1..6: 0.374 0.56 0.719 0.787 0.736 0.6, two-line disagreement n<=4: 1.4e-08
CLAIM 5: PASS  first harmonics computed on two lines of the strip agree and are nonzero. The upper limit 1/(4h): written proof  [7 s]
ALL CLAIMS PASS
real	0m7.464s
  a=1 lambda=0.1: normalised moments [0.9842 0.9262 0.998  1.1448 1.2558 1.3247], phase values [1.025  0.9462 1.0039 1.1465 1.2571 1.326 ], sqrt(n)*rel.diff [0.18 0.12 0.04 0.01 0.01 0.01]
  a=0.5 lambda=0.5: normalised moments [0.3483 0.3495 0.3525 0.3558 0.3556 0.3539], phase values [0.3526 0.3506 0.3511 0.3531 0.3524 0.3505], sqrt(n)*rel.diff [0.05 0.02 0.03 0.06 0.09 0.12]
  a=2 lambda=0.01: normalised moments [10.5229 13.6968 17.4128 21.5492 24.0982 24.6947], phase values [10.572  13.741  17.4548 21.5931 24.1481 24.7555], sqrt(n)*rel.diff [0.02 0.02 0.02 0.02 0.02 0.03]
  F_+ at complex s, moment series against half-period product: largest relative difference 1.6e-14
ALL CLAIMS PASS
real	0m7.284s
````

### TOOL RESULT  2026-12-30T02:12:31

````
0 issue(s) name PC-9014367
0 issue(s) name PC-9014367
[1]   Done                    ( timeout 50 python3 -I $T/list_issues.py PC-9014367 | head -8 )
[2]   Done                    ( timeout 50 python3 -I $T/list_issues.py PC-9014367 --comments 14367 2>&1 | tail -15 | cut -c1-300 )
== public issues that name 2406.06120: 0
== papers that cite 2406.06120: 9, 2 with period/edge/oscillat/log
  2026-05-15  An agitated oscillator chain  2605.16209
  2024-11-18  Mean first-passage time at the origin of a run-and-tumble particle with periodic forces  2411.11601
[3]-  Done                    ( timeout 60 python3 -I $T/list_citing.py 2406.06120 --grep period,edge,oscillat,log 2>&1 | head -25 | cut -c1-200 )
== public issues that name 2208.06848: 0
== papers that cite 2208.06848: FAILED, use a web search for the title instead
[4]+  Done                    ( timeout 60 python3 -I $T/list_citing.py 2208.06848 --grep period,edge,oscillat,log 2>&1 | head -25 | cut -c1-200 )
[{"sha":"9daf6b4f4855df9cfff4058cc9e638be919edf69","node_id":"C_kwDOWnE8etoAKDlkYWY2YjRmNDg1NWRmOWNmZmY0MDU4Y2M5ZTYzOGJlOTE5ZWRmNjk","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-30T00:15:38Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-30T00:15:38Z"},"message":"Research note and checks for active-oscillator-edge","tree":{"sha":"41553be935c4c56ce38a40995b1870db196212c9","url":"https://api.github.com/repos/DelicateNorman/active-oscillator-edge/git/trees/41553be935c4c56ce38a40995b1870db196212c9"},"url":"https://api.github.com/repos/DelicateNorman/active-oscillator-edge/git/commits/9daf6b4f4855df9cfff4058cc9e638be919edf69","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/active-oscillator-edge/commits/9daf6b4f4855df9cfff4058cc9e638be919edf69","html_url":"https://github.com/DelicateNorman/active-oscillator-edge/commit/9daf6b4f4855df9cfff4058cc9e638be919edf69","comments_url":"https://api.github.com/repos/DelicateNorman/active-oscillator-edge/commits/9daf6b4f4855df9cfff4058cc9e638be919edf69/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.
[... 204 more characters cut ...]
````

### TOOL RESULT  2026-12-30T02:12:37

````
Web search results for query: "linear q-difference system periodic connection coefficient nonconstant growth at edge of strip exp(log^2) Laplace transform thesis pantograph equation "periodic function" never constant"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1704.00597"},{"title":"s13662 019 2263 5","url":"https://advancesincontinuousanddiscretemodels.springeropen.com/counter/pdf/10.1186/s13662-019-2263-5.pdf"},{"title":"On the Riemann-Hilbert Problem for Difference and q𝑞q-Difference Systems","url":"https://ar5iv.arxiv.org/html/1702.08323"},{"title":"On the multiple-scale analysis for some linear partial $q$-difference and differential equations with holomorphic coefficients","url":"https://arxiv.org/pdf/1704.00597"},{"title":"On multiscale Gevrey and q-Gevrey asymptotics for some linear q-difference differential initial value Cauchy problems","url":"https://arxiv.org/pdf/1607.01986"},{"title":"19 15.pdf","url":"https://web.ma.utexas.edu/mp_arc/e/19-15.pdf.mime"},{"title":"s13662 015 0678 1","url":"https://advancesincontinuousanddiscretemodels.springeropen.com/counter/pdf/10.1186/s13662-015-0678-1.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1912.09897"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1501.02994"},{"title":"On q-asymptotics for linear q-difference-differential equations with Fuchsian and irregular singularities","url":"https://arxiv.org/pdf/1003.1104"}]

The single search didn't find the specific result you described. None of the results mention a periodic connection coefficient with nonconstant growth at the edge of a strip, exp(log²) growth, or the pantograph equation, and I found no thesis matching that description.

What came back is adjacent literature on q-difference equations and strip-domain analysis:

- **Dreyfus, Lastra, and Malek (arXiv 1704.00597, also published in Advances in Difference Equations 2019)** study linear q-difference-differential problems with holomorphic coefficients on a horizontal strip, using q-Laplace and Fourier transforms. This work is devoted to the study of a family of linear q-difference-differential problems in the complex domain.
- **Vyugin and Levin ("On the Riemann-Hilbert Problem for Difference and q-Difference Systems")** cover linear q-difference systems and Birkhoff's monodromy framework. The periodic object they discuss is the monodromy-type matrix. Let us consider the matrix P(z)=(Y^r(z))^{-1}Y^l(z). This matrix P(z) is periodic: P(z+1)=P(z). This is the closest match to the "periodic connection coefficient" idea, but it is not about growth at a strip edge.
- **Lastra and Malek (Advances in Difference Equations 2015)** consider linear q-difference-differential equations under the action of a perturbation parameter ε.
- **Bergweiler (arXiv 1912.09897)** studies transcendental entire solutions of linear q-difference equations with polynomial coefficients, which is related to growth questions but not to the strip setting.

For the exact statement, try searching for the pantograph equation with a periodic (never constant) coefficient and "log-squared" growth, or for Birkhoff-type connection problems for q-difference systems on strips. If you can name the author or thesis, I can search for that directly.


````

### TOOL RESULT  2026-12-30T02:12:37

````
Web search results for query: "nonconstant log-periodic Laplace transform edge of support run-and-tumble particle underdamped harmonic trap periodic factor all switching rates proof"

Links: [{"title":"Exact moments for a run and tumble particle with a finite tumble time in a harmonic trap","url":"https://arxiv.org/html/2409.00578v2"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2409.00578"},{"title":"Moment analysis of two-dimensional active Brownian run-and-tumble particles","url":"https://arxiv.org/pdf/2504.20352"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.08436"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2406.06120"},{"title":"Run-and-tumble particle in one-dimensional confining potential: Steady state, relaxation and first passage properties","url":"https://arxiv.org/pdf/1811.03808"},{"title":"Harmonically trapped inertial run-and-tumble particle in one dimension","url":"https://arxiv.org/pdf/2406.06120"},{"title":"Condensed Matter > Statistical Mechanics","url":"https://pdf.arxiv.org/abs/2409.00578"},{"title":"Harmonically trapped inertial run-and-tumble particle in one dimension","url":"https://arxiv.org/html/2406.06120v2"},{"title":"Exact moments for a run and tumble particle in a harmonic trap with a finite tumble time","url":"https://arxiv.org/pdf/2409.00578"}]

I ran one search, and none of the results contains the specific result you're after: a nonconstant log-periodic Laplace transform at the edge of support for an underdamped run-and-tumble particle in a harmonic trap, with a proof covering all switching rates. The closest material is below, and you'd need to check the full papers for the proof.

- **Underdamped trapped RTP (closest match):** Dutta, Kundu, Sabhapandit and Basu (arXiv:2406.06120) study an inertial run-and-tumble particle in a harmonic trap. They find that the presence of inertia leads to two distinct dynamical scenarios, namely, overdamped and underdamped. In the underdamped case, the particle undergoes a deterministic underdamped motion between tumbles, and a limit-cycle trajectory is described in the paper. The snippets I saw don't mention a Laplace transform or log-periodic behaviour at the edge.
- **Edge singularities:** Guéneau, Majumdar and Schehr (arXiv:2602.08436) note that confinement generically creates turning points for bounded-speed run-and-tumble dynamics, which produce integrable edge singularities. This is a relevant background for the edge-of-support question, but it covers the overdamped setting.
- **Laplace transforms in trapped RTP:** Sun, Ye and Podgornik (arXiv:2409.00578) derive exact moments and a Volterra difference equation for a trapped RTP with finite tumble time, and derive the diagram laws to directly calculate the moments for steady state, or the time Laplace transform for moments at any time, with arbitrary run rate as well as tumble rate. This is overdamped, so it doesn't address the underdamped case.

For the specific result, I'd suggest searching for the underdamped RTP Laplace transform paper directly or checking the citations in the Dutta et al. paper.


````

### TOOL RESULT  2026-12-30T02:12:38

````
Web search results for query: "github.io OR zenodo "run-and-tumble" OR "telegraph noise" oscillator stationary density support edge log-periodic oscillation "even moments" half period"

Links: [{"title":"Run-and-tumble particle in one-dimensional confining potential: Steady state, relaxation and first passage properties","url":"https://arxiv.org/pdf/1811.03808"},{"title":"Exact Stationary State of a dd-dimensional Run-and-Tumble Particle in a Harmonic Potential","url":"https://arxiv.org/html/2602.08436v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.08436"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2009.01487.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/html/2401.01576v2"},{"title":"c51r fmgw","url":"https://tzin.bgu.ac.il/~ofarago/c51r-fmgw.pdf"},{"title":"Position distribution in a generalised run and tumble process","url":"https://arxiv.org/pdf/2009.01487"},{"title":"mlkm vgbd","url":"https://journals.aps.org/pre/pdf/10.1103/mlkm-vgbd"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2207.10445"},{"title":"Active processes in one dimension","url":"https://arxiv.org/pdf/1801.01894"}]

The search didn't turn up anything on log-periodic oscillations, even moments, or half-period behavior. I simplified the query by dropping the OR operators, the quotes, and the github.io/zenodo site terms, so those sources may not have been covered. The results do cover the stationary density of run-and-tumble particles in confining potentials, which is the closest match.

- **Confining potentials with a finite support:** Dhar, Kundu, Majumdar, Sabhapandit and Schehr study a run-and-tumble particle in a potential V(x) = α|x|^p. For p > 1 the density has finite support, and it diverges at the edges in an "active-like" phase and vanishes there in a "passive-like" phase, separated by a critical line α_c(p) (arXiv:1811.03808).
- **Harmonic trap and edge singularities:** Guéneau, Majumdar and Schehr (Phys. Rev. E 114, 014144, 2026) describe a persistence-controlled shape transition in 1D. At low persistence the density is bell-shaped, and at high persistence probability mass piles up at the turning points, producing integrable edge singularities (PRE 114, 014144). The same group's arXiv preprint (2602.08436) gives exact stationary states in d dimensions and says thermal noise regularizes the turning-point singularities (arXiv:2602.08436).
- **Free and thermal cases:** For a free particle, the edges of the support at x = ±v0 t come from the initial telegraph state, and the density is written in terms of modified Bessel functions (arXiv:2207.10445). Singh and Farago (PRE 111, 064131, 2025) study a run-and-tumble particle in a piecewise linear potential with added thermal noise, and find the steady state is a sum of two modes (Farago preprint).

For the log-periodic, even-moment, and half-period claims, I would run a new search on those terms directly, or check the specific github.io or Zenodo pages you had in mind.


````

### TOOL CALL Bash  2026-12-30T02:12:45

````
command:
cd /WORK/PC-9014367; date -u; ls work/gr3/done; find work/gr2 work/gr3 -size +0 | wc -l
python3 -I - <<'E'
import glob
R=[]
for f in glob.glob('work/gr[23]/*.txt'):
    a,l,j=f.split('/')[-1][:-4].split('_');t=open(f).read().split()
    if len(t)==5: R.append((float(a),float(l),int(j),*t))
R.sort();open('out/runs/growth.csv','w').write('a,lambda,j,delta,L,max_log_abs_P,mean_log_abs_P,rel_change\n'+''.join(','.join(map(str,r))+'\n' for r in R));print(len(R))
E
python3 -I /TOOLS/list_issues.py --comments 14367 2>&1 | tail -6 | cut -c1-300
cd out; (time python3 -I verify.py > check_output.txt 2>&1; echo exit $?) 2>&1 | grep -e real -e exit; cut -c1-300 check_output.txt | sed -n '9,30p'; tail -1 check_output.txt
````

### TOOL RESULT  2026-12-30T02:13:12

````
Wed Dec 30 02:12:45 UTC 2026
work/gr3/done
131
129
Schuture, 2026-12-30T00:25:50Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on

1 comment(s) on #14367
real	0m24.572s
exit 0
CLAIM 2: PASS  sampled inequalities of Lemmas 1 and 2, bounded scaled error of T_s, determinant. Uniform statement: written proof  [4 s]
  (9) error 2.6e-16, functional equation of g 7.5e-14, (10) error 2.2e-13.  Points 35, with both terms of (10) visible 13, control with det sign reversed 6.6e-02
CLAIM 3: PASS  identities (9), (10) and the equation of g hold at 35 complex points (dual solution truncated at a finite level)  [6 s]
  a=0.2 lambda=1: 24 rows, 4<L<=11.37, last log G/(L^2/4h)=0.842, coefficient times 4h: (L+log L)^2 fit 1.089, plain L^2 fit 1.214
  a=0.25 lambda=0.2: 16 rows, 4<L<=10.27, last log G/(L^2/4h)=1.442, coefficient times 4h: (L+log L)^2 fit 1.003, plain L^2 fit 1.125
  a=0.3 lambda=0.5: 16 rows, 4<L<=11.37, last log G/(L^2/4h)=1.084, coefficient times 4h: (L+log L)^2 fit 1.130, plain L^2 fit 1.259
  a=0.4 lambda=1: 10 rows, 4<L<=10.11, last log G/(L^2/4h)=0.829, coefficient times 4h: (L+log L)^2 fit 1.087, plain L^2 fit 1.219
  a=0.5 lambda=0.5: 9 rows, 4<L<=11.05, last log G/(L^2/4h)=1.089, coefficient times 4h: (L+log L)^2 fit 0.981, plain L^2 fit 1.092
  a=1 lambda=1: only 5 rows with L>4, not fitted
  stored rows recomputed, largest difference in log G 4.4e-07
CLAIM 4: PASS  stored growth data reproduced at sampled rows, corrected fit within 15 percent of 1/(4h) at 5 pairs, 1/(2h) rejected. The limit: written proof  [10 s]
  a=0.3 lambda=0.5: |p_n| exp(pi^2 n/h), n=1..6: 0.594 0.768 1.12 2.07 1.26 1.14, two-line disagreement n<=4: 7.9e-07
  a=0.5 lambda=0.5: |p_n| exp(pi^2 n/h), n=1..6: 0.374 0.56 0.719 0.787 0.736 0.6, two-line disagreement n<=4: 1.4e-08
CLAIM 5: PASS  first harmonics computed on two lines of the strip agree and are nonzero. The upper limit 1/(4h): written proof  [17 s]
  a=1 lambda=0.1: normalised moments [0.9842 0.9262 0.998  1.1448 1.2558 1.3247], phase values [1.025  0.9462 1.0039 1.1465 1.2571 1.326 ], sqrt(n)*rel.diff [0.18 0.12 0.04 0.01 0.01 0.01]
  a=0.5 lambda=0.5: normalised moments [0.3483 0.3495 0.3525 0.3558 0.3556 0.3539], phase values [0.3526 0.3506 0.3511 0.3531 0.3524 0.3505], sqrt(n)*rel.diff [0.05 0.02 0.03 0.06 0.09 0.12]
  a=2 lambda=0.01: normalised moments [10.5229 13.6968 17.4128 21.5492 24.0982 24.6947], phase values [10.572  13.741  17.4548 21.5931 24.1481 24.7555], sqrt(n)*rel.diff [0.02 0.02 0.02 0.02 0.02 0.03]
  F_+ at complex s, moment series against half-period product: largest relative difference 1.6e-14
CLAIM 6: PASS  moment recursion agrees with the half-period system and with P(log s_n) up to O(n^-1/2) in the sampled range. Nonconvergence: written proof  [24 s]
ALL CLAIMS PASS
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-30T02:14:03

````
command:
cd /WORK/PC-9014367/out
cat > ../work/fin.py <<'E'
import json
s=open('proof.md').read()
a="In that example the transform and its normalization both decay like a power, on the real and on the imaginary axis."
assert a in s
s=s.replace(a,"In that example the normalization $1/s$ is a power, so its modulus is no smaller near the imaginary axis than the transform is allowed to be, and the argument of section 5 does not start.")
open('proof.md','w').write(s)
open('README.md','w').write(r'''# The half period survives for every damping and every switching rate

**Question (proposal issue 14367).** For the damped oscillator driven by a symmetric two-state force, is $\liminf F/H<\limsup F/H$ as $s\to\infty$ for every fixed $a,\lambda>0$?

**Answer. Yes, for all $a>0$ and all $\lambda>0$.** There is no exceptional pair. The phase function $P$ in $F(s)/H(s)=P(\log s)+o(1)$ is never constant.

More is proved. $P$ is analytic in the strip $|\mathrm{Im}\,x|<\pi/2$, and with $G(\delta)=\max_\xi|P(\xi+i(\pi/2-\delta))|$ and $h=\pi a$,
$$\lim_{\delta\to0}\frac{\log G(\delta)}{\log^2(1/\delta)}=\frac1{4\pi a}.$$
A constant function would give $0$. The limit depends on the damping only, not on the switching rate.

## Claims

1. For every $a,\lambda>0$: $\liminf F/H<\limsup F/H$. (proof.md, sections 3 to 5)
2. The half-period matrices, suitably scaled, converge to a rank-one projection with error $O(|s|^{-1/2})$, uniformly for complex $s$ with $\mathrm{Re}\,s\ge(2/M)\log|s|$. So $P$ is analytic in the strip $|\mathrm{Im}\,x|<\pi/2$, and on the real axis $F/H=P(\log s)+O(s^{-1/2})$. (sections 1 to 3)
3. Exact formula: $4P=Y_2\zeta_1-Y_1\zeta_2$, where $Y$ is the scaled pair of conditional transforms and $\zeta$ is a convergent product of adjugate matrices. The ratio $b=Y_1/(g\zeta_1)$ satisfies the exact relation (10). (section 3)
4. The growth law above, with the sharp constant $1/(4\pi a)$. (sections 4 and 5)
5. The Fourier coefficients $p_n$ of $P$ satisfy $\limsup(\log|p_n|+\pi n/a)/\log^2n=1/(4\pi a)$. Infinitely many harmonics are present. (section 6)
6. The normalized even moments $\mathbb E(X/X_0)^{2n}/(2H(2n/X_0))$ equal $P(\log(2n/X_0))+O(n^{-1/2})$ and never converge. (section 6)

All six claims are proved in `proof.md` for all $a,\lambda>0$. The program tests them at sampled parameters.

## Idea of the proof

If $P$ grew more slowly than claimed (for instance if it were constant), then $b$ would be almost periodic and free of zeros near the edge of the strip. Its winding number over one period would be a fixed integer. By the Cauchy-Riemann equations the mean of $\log|b|$ would be linear in $\delta$. But near the imaginary axis the conditional transforms are bounded below by a power of $|s|$, while $|H|$ is as small as $\exp(-\log^2|s|/(4h))$. This forces $\log|b|\approx-\log^2(1/\delta)/(4h)$, which is not linear in $\delta$.

## Reproduce

`python3 -I verify.py` (numpy, mpmath, one core, about 30 seconds). It exits 0 only if all six lines say PASS. The output is in `check_output.txt`.

What a PASS means:
- Claim 1: sampled values of $P$ differ at 8 parameter pairs by more than ten times an error estimate. The ratio $P(\log1500)/P(\log100)$ at $a=2$, $\lambda=1/100$ comes out as about 3.726, inside the enclosure (3.68, 3.77) of the note. A control with a constant phase function is rejected.
- Claims 2 and 3: the inequalities of Lemmas 1 and 2 and the exact identities hold at sampled complex points. A wrong sign is detected.
- Claim 4: the stored data `runs/growth.csv` are recomputed at sampled rows and fitted. The maximum is taken over 20 phases, so it is a slight underestimate. A plain quadratic fit in $L=\log(1/\delta)$ gives 1.09 to 1.26 times $1/(4h)$ because of the $L\log L$ term. With $(L+\log L)^2$ in place of $L^2$ it gives 0.98 to 1.13. This correction is heuristic. It was chosen after seeing the first pairs, and then tested on two new pairs, (0.25, 0.2) and (0.4, 1), with the criterion fixed in advance. They give 1.003 and 1.087. This is numerical support, not a proof of the limit.
- Claim 5: six harmonics computed at two pairs from two lines of the strip.
- Claim 6: moments up to order 300 from a recursion that uses only the equation of motion. It shares no formula with the half-period matrices.

The numerics are double precision with error estimates, not rigorous enclosures. The proof does not use them.

`src/growth.c` made the growth data: `gcc -O3 -ffast-math -march=native growth.c -o growth -lm`, then `./growth a lambda delta 20` for each row.

## Closest earlier results

- X. Zhang and Z. Cui, the note that posed the question (github.com/DelicateNorman/active-oscillator-edge, commit 9daf6b4f). They prove existence of $P$, nonconstancy for all sufficiently small $\lambda$ at fixed $a$, that exceptional rates cannot accumulate in $(0,\infty)$, and an explicit interval of rates at $a=2$. New here: all $a,\lambda>0$, the continuation to the strip, the exact formula, the growth law and the harmonics.
- G. Derfel, P. Grabner and F. Vogl, arXiv:0704.3952, Theorem 2.4 and Remark 2.9. A constancy criterion for the periodic factor of scalar Poincaré functions. The idea that a constant factor continues analytically and then contradicts growth is known from there. It does not cover this linear two-component system, and the winding argument here is different.

## What stays open

Nothing of the stated question. The proof gives no numerical lower bound for $\max P-\min P$, which can be very small for small $a$. It does not say if $h$ is the minimal period of $P$.
''')
json.dump({
[setup field],"claim":"full solution",
"title":"Yes: the half period survives for every damping and every switching rate, no exceptional pair",
"open_part":"The whole question: whether liminf F/H < limsup F/H holds for every fixed a, lambda > 0. The posing note left open whether any exceptional pair exists.",
"builds_on":"None",
"result":r"For every damping $a>0$ and every switching rate $\lambda>0$ the lower and upper limits of $F/H$ differ, so no exceptional pair exists. The phase function $P$ in $F(s)/H(s)=P(\log s)+O(s^{-1/2})$ extends analytically to the strip $|\mathrm{Im}\,x|<\pi/2$. Let $G(\delta)$ be the maximum of $|P|$ on the line $\mathrm{Im}\,x=\pi/2-\delta$. Then $\log G(\delta)/\log^2(1/\delta)$ tends to $1/(4\pi a)$ as $\delta\to0$, while a constant $P$ would give 0. The limit depends on the damping only. It follows that $P$ has infinitely many harmonics. It also follows that the normalized even moments $\mathbb E(X/X_0)^{2n}/(2H(2n/X_0))$ never converge. The proof uses an exact Wronskian formula for $P$ and a winding number argument for the ratio of two solutions of the half-period system.".replace("\\,",""),
"checker_note":"The theorems for all parameters rest on the written proof. The program tests the lemmas, the exact identities, the growth data, the harmonics and the moments at sampled parameters, with three negative controls and an independent moment recursion.",
"sources":[
"X. Zhang and Z. Cui, Can switching erase the period at the edge of an active oscillator?, https://github.com/DelicateNorman/active-oscillator-edge (commit 9daf6b4f, proof.md), the question, the half-period system, the normalization H and the earlier partial results",
"D. Dutta, A. Kundu, S. Sabhapandit, U. Basu, arXiv:2406.06120, https://arxiv.org/abs/2406.06120, model and support bound (concluding section and start of the appendix on bounds)",
"N. R. Smith and O. Farago, arXiv:2208.06848, https://arxiv.org/abs/2208.06848, edge behaviour at short correlation time (section II.3.2 and Appendix E)",
"G. Derfel, P. Grabner, F. Vogl, arXiv:0704.3952, https://arxiv.org/abs/0704.3952, Theorem 2.4 and Remark 2.9, constancy criterion for scalar Poincare functions"],
"software":"Python 3.12.9, numpy 2.3.4, mpmath 1.4.1, GCCV",
"notes":["Method: continuation of P to complex phase, recessive solution of the q-difference system, winding number and Cauchy-Riemann argument near the edge of the strip",
"Hypotheses: a > 0 and lambda > 0, nothing else",
"Open: a numerical lower bound for max P - min P, and whether h is the minimal period of P. The stated question is settled",
"Closest earlier result: the posing note proves nonconstancy for small lambda at fixed a and excludes accumulation of exceptional rates in (0, infinity). New here: all a and lambda, the strip, the growth law and the harmonics",
"The idea that a constant periodic factor continues analytically and contradicts growth is known for scalar Poincare equations (arXiv:0704.3952). That theorem does not cover this two-component linear system",
"The numerics are double precision tests at sampled parameters. They are not part of the proof"],
[setup field]},open('summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I ../work/fin.py; V=$(gcc -dumpfullversion); sed -i "s/GCCV/gcc $V/" summary.json
cat >> sources.md <<'E'
- https://github.com/DelicateNorman/active-oscillator-edge (same commit, sections 1 to 5, the start of 6 and the appendix). Read again to state precisely what was already proved and to compare the moment recursion.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/14367 (statement and its one comment). Wording of the question and status of the thread.
- Web searches on 2026-12-30 (physics wording, q-difference wording, personal pages and Zenodo wording). No source with this result. Result lists only, no page opened.
E
D=$(date -u '+%F %H:%M')
cat >> log.md <<E
- $D UTC. Two new parameter pairs for the growth fit gave 1.003 and 1.087, inside the band fixed before the run.
- $D UTC. An early version of the identity check skipped points where the determinant underflowed. Rewrote it without underflow and with finiteness tests. A first moment run lost all digits at order 300 with 80 digits, so it now uses 260 digits and compares with 320.
- $D UTC. Repeated the public issue search, the citation search and three web searches. Nothing settles the question. The citation list of 2208.06848 could not be fetched this time.
- $D UTC. Ran the full checker, all six claims pass. Wrote README.md and summary.json.
E
cat >> ../notes.md <<'E'
## Self-review list (done)
- Bounds direction: verify.py has no stored bound constants used in a proof. Lemma 1 uses min over start set (sampled) and p^2/2 per step: lower bound, log ratio >=0 ok. Lemma 2 constant 2+pi/q upper, sampled max 0.281.
- Printed numbers: README values are called approximate, no enclosures claimed. PASS text says what is tested.
- Lemma ends: |s|=1 (n=0) in Lemma 1, eps>=pi/2 in Lemma 2, Re s=0 allowed in Lemmas 1,2,4, D needs s0>=e for s->s/q. kappa_0 taken >0. P=0 excluded by the lower bound.
- Model: F, H, X0 as in question. Checked by moment recursion from the equation of motion, F_+ at complex s to 1e-13.
- Limits exchanged: uniform convergence for P, zeta. N(delta) continuous since |rho|<1.
- eps chosen before j->infinity, C_4 independent of eps.
- Claim type: full solution. Closest result named: posing note.
- Held-out growth fit passed. Claim 4 PASS is support only.
E
python3 -I -c "
import json;r=json.load(open('summary.json'));print(len(r['title']),r['software'],'\\\\,' in r['result'],r['result'].count('.'))"
grep -n ';' README.md proof.md log.md sources.md summary.json check_output.txt | head; grep -nE 'notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]' *.md *.py src/* summary.json | head
(python3 -I verify.py > check_output.txt 2>&1; echo exit $?); grep CLAIM check_output.txt | cut -c1-60; ls -la . src runs; du -sh .; for f in ../out/proof.md; do sed -n '128,140p' $f | cut -c1-200; done
````

### TOOL RESULT  2026-12-30T02:14:27

````
93 Python 3.12.9, numpy 2.3.4, mpmath 1.4.1, gcc 11.4.0 False 8
exit 0
CLAIM 1: PASS  sampled P is nonconstant at 8 pairs, known ra
CLAIM 2: PASS  sampled inequalities of Lemmas 1 and 2, bound
CLAIM 3: PASS  identities (9), (10) and the equation of g ho
CLAIM 4: PASS  stored growth data reproduced at sampled rows
CLAIM 5: PASS  first harmonics computed on two lines of the 
CLAIM 6: PASS  moment recursion agrees with the half-period 
ALL CLAIMS PASS
.:
total 84
drwxrwxr-x 4 user user  4096 Dec 30 02:14 .
drwxrwxr-x 7 user user  4096 Dec 30 01:54 ..
-rw-rw-r-- 1 user user  5073 Dec 30 02:14 README.md
-rw-rw-r-- 1 user user  3541 Dec 30 02:14 check_output.txt
-rw-rw-r-- 1 user user  1830 Dec 30 02:14 log.md
-rw-rw-r-- 1 user user 22693 Dec 30 02:14 proof.md
-rw-rw-r-- 1 user user  3216 Dec 30 02:14 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 02:05 runs
-rw-rw-r-- 1 user user  2545 Dec 30 02:14 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 01:58 src
-rw-rw-r-- 1 user user 17032 Dec 30 02:11 verify.py

runs:
total 20
drwxrwxr-x 2 user user 4096 Dec 30 02:05 .
drwxrwxr-x 4 user user 4096 Dec 30 02:14 ..
-rw-rw-r-- 1 user user 8330 Dec 30 02:12 growth.csv

src:
total 12
drwxrwxr-x 2 user user 4096 Dec 30 01:58 .
drwxrwxr-x 4 user user 4096 Dec 30 02:14 ..
-rw-rw-r-- 1 user user 2034 Dec 30 01:58 growth.c
96K	.
$$T_{s/q}\,\zeta(s)=\det(T_{s/q})\,\zeta(s/q).\tag{8}$$
Moreover for every $s\in\mathcal D$
$$4P(x)=Y_2(s)\zeta_1(s)-Y_1(s)\zeta_2(s).\tag{9}$$

*Proof.* Let $Q_n$ be the product of the first $n$ adjugates. Then $|Q_n|\le\prod(1+Ca_k)\le C$ and $Q_ne-Q_{n-1}e=Q_{n-1}(\mathrm{adj}\,T_{s/q^n}-\Pi')e=O(a_n)$. This gives existence, uniform converg
$\zeta(s)=\mathrm{adj}(T_{s/q})\zeta(s/q)$, and $T\,\mathrm{adj}\,T=\det T$ gives (8). Let $\omega(s)=\det(Y(s),\zeta(s))=Y_1\zeta_2-Y_2\zeta_1$. By (6) and (8), with $T=T_{s/q}$,
$$\omega(s/q)=\det\big(TY(s),\ (\det T)^{-1}T\zeta(s)\big)=\omega(s).$$
So $\omega(s)=\omega(sq^{-k})$ for all $k$. As $k\to\infty$, $Y\to2P(x)(1,1)^T$ and $\zeta\to(1,-1)^T$, so $\omega(s)=-4P(x)$. $\square$

From now on $s_0$ is so large that $|\zeta_1|\ge\frac12$ and $|\zeta_1|,|\zeta_2|\le2$ on $\mathcal D$.

**The function $b$.** Put
$$g(s)=\exp\Big[\frac{x^2}{2h}+\frac{i\pi-\log(4c^2)}{h}\,x-2X_0s\Big].$$
[This command modified 1 file you've previously read: proof.md. Call Read before editing.]
````

## ASSISTANT  2026-12-30T02:14:33

Everything is in place. One sentence in Lemma 3, about the far part of R_s, was ambiguous, so I'm making it explicit and then finishing.

### TOOL CALL Bash  2026-12-30T02:14:37

````
command:
cd /WORK/PC-9014367/out
cat > ../work/f4.py <<'E'
s=open('proof.md').read()
a="The rest of the argument is the same. (On the part near $w=\\pi$ use the first bound of Lemma 2.) $\\square$"
assert s.count(a)==1
s=s.replace(a,"The rest of the argument is the same. The far part is now the original interval $[0,t_1]$, where $M-\\Phi(w)=\\frac M2+\\Phi(t_1)-\\Phi(w)$. Factor out $e^{-sM/2}$ and use the first bound of Lemma 2 with $v'=t_1$. $\\square$")
open('proof.md','w').write(s)
E
python3 -I ../work/f4.py; grep -c "v'=t_1" proof.md; grep -c ';' proof.md; python3 -I -c "import json;print(json.load(open('summary.json'))['setup field'])"; echo "- $(date -u '+%F %H:%M') UTC. Last reading of the proof. Made one step of Lemma 3 explicit. Finished." >> log.md; ps -u $USER -o pid=,args= | grep -c '[w]ork/growth'
````

### TOOL RESULT  2026-12-30T02:14:37

````
1
0
[setup value]
0
````

## ASSISTANT  2026-12-30T02:14:38

Done.

## USER  2026-12-30T02:28:59

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T02:29:03

````
command:
cd /WORK/PC-9014367; date -u; ls -la --time-sort=yes . 2>/dev/null | head -12 || ls -lat | head -12; wc notes_review.md; cat notes_review.md; ls -la out
````

### TOOL RESULT  2026-12-30T02:29:03

````
Wed Dec 30 02:29:03 UTC 2026
  85 1523 9620 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, note "Can switching erase the period at the edge of an active oscillator?" (github.com/DelicateNorman/active-oscillator-edge, commit 9daf6b4f, Theorem 2): yes for all sufficiently small rates at each fixed a, exceptional rates cannot accumulate in (0,inf), all rates left open. Closest in method: Derfel, Grabner, Vogl, arXiv:0704.3952, Theorem 2.4 and Remark 2.9 (scalar Poincare equation).
[setup line removed]

## Does it settle the whole question?

The question in input/problem.json has one part.
- "For every fixed a, lambda > 0, does liminf F(s)/H(s) < limsup F(s)/H(s) hold (s -> inf)?" SETTLED. proof.md Theorem 1: yes for every a>0 and lambda>0, no exceptional pair.
  It follows from Theorem 2 (P analytic in |Im x|<pi/2, log G(delta)/log^2(1/delta) -> 1/(4h)), since a constant P would give limit 0.
- The equivalent form in the proposal (the normalised even moments never converge) is also settled, Corollary 2.
Nothing narrowed. Same model (X''+2aX'+(1+a^2)X=sigma, Poisson rate lambda, no other noise), same X0, same F, same H (b = 1/4+(log(lambda sqrt pi)-lambda pi)/h, natural logs),
all a>0 and lambda>0, limit s->inf on the real axis. No added hypothesis. "Full solution" is the right type.

## What I checked and how

Time: 02:14 to 02:28 UTC on 2026-12-30.

### 1. Statement
Conventions compared term by term with the proposal. X = int e^{-at} sin t sigma(t) dt, X0 = coth(h/2)/(1+a^2), M/(1-q)=2X0: all agree with the note (dl/note/proof.md, section 1) and with the proposal.
Scaling relation (5): recomputed by hand, log H(s)-log H(qs) = -x/2+h/2+log(lambda sqrt pi)-lambda pi = log(2pc/sqrt(qs)). Correct.

### 2. Proof, line by line (by hand, plus own code in ref/mine)
- Section 1. Loss on [0,pi], sign change after a half period, order of the columns of N, equation (2), Liouville identity (3). All rederived. Correct.
  Own RK4 code (ref/mine/ent.c), a=1, lambda=.7: |AC-BD-e^{-sM}| = 5e-15 (s=3), 1.3e-12 (s=.5+20i), 2.9e-13 (s=5+300i), 1.8e-10 (s=.001+1000i).
  Largest |entry of N| on these points 0.27 (<=1 as Lemma 1 needs).
  Independent Monte Carlo of the process itself (4e5 paths, a=1, lambda=.7): F(3) = 0.32361 +- 0.00047. Product of half-period matrices: 0.32325. Agree (0.8 sigma).
- Lemma 1. |N^{-1}| <= 2p^{-2}e^{M Re s}, sum of exponents M Re s/(1-q) = 2X0 Re s, u nonzero on the start set because N is invertible and u(0)=(1,1). Correct.
  Own numbers for |u||s|^kappa e^{2X0 Re s} at |s|=10,100,1000,3000: on the imaginary axis 9.1, 70, 1.3e3, 9.1e2 (a=1, lambda=.7) and 3.2e2, 3.9e4, 2.8e7, 3.5e8 (a=.3, lambda=.5).
  At arg s = pi/2-.01 the values are larger. Bounded below with a wide margin.
- Lemma 2. Integration by parts and the bound 2 eps + pi eps/q rederived. Own quadrature on 120 random cases (a=.2,1,3, |s| up to 3000, half of them on the imaginary axis): worst integral/bound 0.135.
- Lemma 3. Own Simpson quadrature on the edge of D. |s||L_s-.5 sqrt(pi/s)|: 0.07 (a=.2), 0.34 (a=1), 0.50 (a=1.5), flat in |s|. |s||R_s-.5 sqrt(pi/(qs))|: 0.12 (a=.2), 7.4 (a=1), 44.3, 51.6, 54.3, 54.9 at |s|=1e3,1e4,1e5,3e5 (a=1.5). Bounded, as claimed.
  The constant is of order 1/q. For a=3 the asymptotic regime starts only at q|s|>>1, i.e. |s|>>1e4. This is allowed (C depends on a) but it means s0 is very large for large a.
- Lemma 4 and (7). Volterra bounds rederived (sup|alpha|<=2, sup|beta|<=4 lambda C1 eps, formula (4)). Own numbers on the edge of D, sqrt|s| times |T_s-Pi| at |s|=1e2,1e3,1e4,4e4:
  (1,.7): 1.00 .93 .92 .91. (.3,.5): .34 .15 .09 .10. (2,.01): 25.5 13.6 9.8 7.8. Bounded.
- Lemma 5, Lemma 6, g, Lemma 7. Algebra rederived: (8), invariance of omega, omega=-4P, g(s/q)=det(T_{s/q})g(s), formula (10). Correct.
  Own check of (9) with zeta truncated after two levels (a=.5, lambda=.5, 24 phases): mismatch 1.7e-3 at delta=.0186, 6.1e-4 at delta=.00176. Consiste
[... 6278 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T02:29:21

````
command:
cd /WORK/PC-9014367
grep -E '^0.5,0.5,' out/runs/growth.csv | awk -F, '$4<.02&&$4>.0015'
sed 's#5/M\*log#(c>5?atof(v[5]):5.)/M*log#' out/src/growth.c > work/g5.c; gcc -O3 -ffast-math -march=native work/g5.c -o work/g5 -lm
D=$(grep -E '^0.5,0.5,8,' out/runs/growth.csv | cut -d, -f4); echo "delta $D"
for f in 5 8 12 30; do for K in 20 24 400; do [ $f = 30 -a $K = 400 ] && continue; (echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K) & done; done; wait; cat work/s_*
awk -F, 'NR>1&&$8>.01{n++} NR>1&&$8>m{m=$8;r=$0} END{print n,"rows rel_change>.01, worst",r}' out/runs/growth.csv
````

### TOOL RESULT  2026-12-30T02:29:49

````
0.5,0.5,5,1.8569520309e-02,3.986234,1.770587,0.885061,1.8e-01
0.5,0.5,6,8.4665523231e-03,4.771632,3.109017,1.957497,6.6e-02
0.5,0.5,7,3.8602240148e-03,5.557030,4.575966,3.883380,1.5e-01
0.5,0.5,8,1.7600233101e-03,6.342428,6.460514,5.542178,8.3e-02
delta 1.7600233101e-03
[1]   Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
[2]   Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
[3]   Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
[4]   Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
[5]   Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
[7]   Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
[8]   Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
[10]-  Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
[11]+  Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
[6]-  Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
[9]+  Done                    ( echo "f=$f K=$K $(timeout 90 ./work/g5 0.5 0.5 $D $K $f)" > work/s_$f.$K )
f=12 K=20 1.7600233101e-03 6.342428 6.171493 5.445496 1.2e-03
f=12 K=24 1.7600233101e-03 6.342428 6.437942 5.446920 9.5e-04
f=12 K=400 1.7600233101e-03 6.342428 6.425858 5.457755 9.6e-04
f=30 K=20 1.7600233101e-03 6.342428 6.053893 5.316796 2.0e-04
f=30 K=24 1.7600233101e-03 6.342428 6.436395 5.446578 1.4e-04
f=5 K=20 1.7600233101e-03 6.342428 6.460514 5.542178 8.3e-02
f=5 K=24 1.7600233101e-03 6.342428 6.312109 5.565072 9.6e-02
f=5 K=400 1.7600233101e-03 6.342428 6.460514 5.461533 8.5e-02
f=8 K=20 1.7600233101e-03 6.342428 6.341003 5.471096 5.5e-03
f=8 K=24 1.7600233101e-03 6.342428 6.287738 5.488085 5.8e-03
f=8 K=400 1.7600233101e-03 6.342428 6.487090 5.466149 4.8e-03
55 rows rel_change>.01, worst 1.0,1.0,5,3.6587290007e-04,7.913225,3.921942,3.331005,2.7e-01
````

### TOOL CALL Bash  2026-12-30T02:30:18

````
command:
cd /WORK/PC-9014367; date -u
sed -i 's#r=fmax(300.,5/M\*log#r=fmax(300.,12/M*log#' out/src/growth.c; grep -c '12/M\*log' out/src/growth.c; gcc -O3 -ffast-math -march=native out/src/growth.c -o work/growth12 -lm
python3 -I - <<'E'
import math
o=[];c=[]
for a,l in [(.2,1),(.25,.2),(.3,.5),(.4,1),(.5,.5),(1,1)]:
    h=math.pi*a;d=math.pi/2*.6;j=0
    while d>7e-5: o.append((d,a,l,j));d*=math.exp(-h/2);j+=1
    c+=[t for t in o if t[1]==a and .003<t[0]<.05][::2]
o.sort();c.sort()
open('work/jobs4.txt','w').write(''.join('%r %r %r %d\n'%t for t in o));open('work/jobs5.txt','w').write(''.join('%r %r %r %d\n'%t for t in c));print(len(o),len(c))
E
mkdir -p work/gr4 work/gr5
cat > work/run4.sh <<'E'
cd "$1"
xargs -P 2 -L 1 sh -c './work/growth12 $1 $2 $0 1200 > work/gr5/$1_$2_$3.txt' < work/jobs5.txt &
xargs -P 10 -L 1 sh -c './work/growth12 $1 $2 $0 96 > work/gr4/$1_$2_$3.txt' < work/jobs4.txt; wait; touch work/gr4/done
E
nohup setsid sh work/run4.sh "$PWD" > work/run4.log 2>&1 < /dev/null &
cd /WORK/PC-9014367
T=/TOOLS
timeout 60 python3 -I $T/read_paper.py 1912.09897 --lines 980-1000 | cut -c1-600
timeout 40 python3 -I $T/list_issues.py PC-9014367 | tail -2; timeout 40 python3 -I $T/list_issues.py --comments 14367 | tail -1
curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.github.com/repos/DelicateNorman/active-oscillator-edge/commits | grep -o '"sha":"[0-9a-f]*","node_id":"C_' ; cat out/log.md | tail -8; cat out/sources.md | tail -5; grep -n "Step 3\|c0\|s_0" out/proof.md | cut -c1-160
````

### TOOL RESULT  2026-12-30T02:30:20

````
Wed Dec 30 02:30:18 UTC 2026
1
113 18
  980: The term $q^{\alpha^{2}}\theta(q^{-2\alpha},q)$ occurring in ( 3.10 )
  981: shows that the term ${\mathcal{O}}(1)$ in ( 3.5 ) cannot be replaced by $c+o(1)$
  982: for some constant $c$. This also shows that the term ${\mathcal{O}}(1)$ in ( 1.25 )
  983: cannot be improved to $c+o(1)$ with a constant $c$.
  984: 
  985: It turns out that this is not a special property of solutions of ( 1.1 ).
  986: In fact, a recent result of Hilberdink [ 13 , Theorem 1.1] says
  987: that if $h\colon[x_{0},\infty)\to(0,\infty)$ is a twice continuously differentiable
  988: function satisfying
  989: $h^{\prime\prime}(x)>0$ for $x\geq x_{0}$, $h^{\prime\prime}(x)\to C$ as $x\to\infty$ for some $C\geq 0$
  990: and $h^{\prime}(x)\to\infty$ as $x\to\infty$, then there is no entire function $f$
  991: such that
  992: 
  993: (3.11)
  994: 
  995: $\log M(r,f)=h(\log r)+o(1)$
  996: 
  997: as $r\to\infty$.
  998: Choosing
  999: 
 1000: (3.12)
[1]+  Done                    nohup setsid sh work/run4.sh "$PWD" > work/run4.log 2>&1 < /dev/null
0 issue(s) name PC-9014367
1 comment(s) on #14367
"sha":"9daf6b4f4855df9cfff4058cc9e638be919edf69","node_id":"C_
- 2026-12-30 01:50 UTC. Finished the prior-work search. No public source settles the question. The continuation idea is known for scalar Poincaré equations.
- 2026-12-30 02:04 UTC. Wrote the full proof. The sharp growth law replaces the plain unboundedness statement.
- 2026-12-30 02:11 UTC. Growth data: a plain quadratic fit gives 1.09 to 1.26 times 1/(4h) and misses a 20 percent band set in advance. With the L log L correction suggested by the scale |s| of order L/delta it gives 0.98 to 1.13. Fixed the criterion (corrected fit, L>4, within 15 percent) and then started two new parameter pairs as a test.
- 2026-12-30 02:14 UTC. Two new parameter pairs for the growth fit gave 1.003 and 1.087, inside the band fixed before the run.
- 2026-12-30 02:14 UTC. An early version of the identity check skipped points where the determinant underflowed. Rewrote it without underflow and with finiteness tests. A first moment run lost all digits at order 300 with 80 digits, so it now uses 260 digits and compares with 320.
- 2026-12-30 02:14 UTC. Repeated the public issue search, the citation search and three web searches. Nothing settles the question. The citation list of 2208.06848 could not be fetched this time.
- 2026-12-30 02:14 UTC. Ran the full checker, all six claims pass. Wrote README.md and summary.json.
- 2026-12-30 02:14 UTC. Last reading of the proof. Made one step of Lemma 3 explicit. Finished.
- Abstracts only: https://arxiv.org/abs/1709.01996, https://arxiv.org/abs/1609.07339, https://arxiv.org/abs/1202.0423, https://arxiv.org/abs/2610.21650, https://arxiv.org/abs/2602.08436. No result on this question.
- https://zenodo.org/records/24850290 (record text and keyword search of the files). Boundary probabilities for an overdamped planar run-and-tumble particle with unequal relaxation rates. A different model.
- https://github.com/DelicateNorman/active-oscillator-edge (same commit, sections 1 to 5, the start of 6 and the appendix). Read again to state precisely what was already proved and to compare the moment recursion.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/14367 (statement and its one comment). Wording of the question and status of the thread.
- Web searches on 2026-12-30 (physics wording, q-difference wording, personal pages and Zenodo wording). No source with this result. Result lists only, no page opened.
71:Define for $s_0\ge e$
72:$$\mathcal D=\{s:\ |s|\ge s_0,\ |\arg s|<\pi/2,\ \mathrm{Re}\,s\ge(2/M)\log|s|\}.$$
74:Also $|e^{-sM}|\le|s|^{-2}$ on $\mathcal D$. The number $s_0$ is chosen large, depending on $a$ and $\lambda$ only.
137:From now on $s_0$ is so large that $|\zeta_1|\ge\frac12$ and $|\zeta_1|,|\zeta_2|\le2$ on $\mathcal D$.
171:**Step 3 ($b$ has no zero and is almost periodic).** For $|s|\ge1$, $|Y(s)|\ge C^{-1}|u(s)
[... 38 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T02:30:38

````
command:
cd /WORK/PC-9014367
TZ=UTC stat -c '%y %n' work/gr3/done work/patch3.py work/fin.py work/f4.py work/c3.log work/patch2.py work/jobs3.txt out/runs/growth.csv out/summary.json | cut -c1-16,36-
cat > work/fix.py <<'E'
import json,re
def sub(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        assert s.count(a)==1,(fn,s.count(a),a[:70]); s=s.replace(a,b)
    open(fn,'w').write(s)
sub('out/proof.md',[
("The number $s_0$ is chosen large, depending on $a$ and $\\lambda$ only.",
 "The number $s_0$ is chosen large, depending on $a$ and $\\lambda$ only. It is very large when $a$ is large. The constant $C_1$ of Lemma 2 is of order $1/q=e^{\\pi a}$, the constants derived from it are at least of this order, and the expansion of $R_s$ in Lemma 3 needs $q|s|\\gg1$. This is harmless for the proof, where $a$ and $\\lambda$ are fixed. It matters for numerical tests, for example at $a=3$, where $1/q$ is about $12400$."),
("The proof does not give a numerical lower bound for",
 "There is a general theorem of Hilberdink on forced oscillation, quoted in Bergweiler, arXiv:1912.09897, Remark 3.2. It says that no entire function $f$ satisfies $\\log M(r,f)=h_0(\\log r)+o(1)$ for the maximum modulus $M(r,f)$ when $h_0''>0$, $h_0'\\to\\infty$ and $h_0''$ has a finite limit. It does not apply here. The entire function $F$ has exponential type, since $F(-r)=e^{2X_0r}F(r)$, so $h_0''\\to\\infty$. Moreover the question concerns the direction in which $F$ decays, not its maximum modulus.\n\nThe proof does not give a numerical lower bound for"),
])
sub('out/verify.py',[
("r0 = max(300., 5/P.M*math.log(1/d+3)/math.sin(d)); x = math.log(r0)+np.arange(20)*P.h/20+1j*(math.pi/2-d)",
 "r0 = max(300., 12/P.M*math.log(1/d+3)/math.sin(d)); x = math.log(r0)+np.arange(96)*P.h/96+1j*(math.pi/2-d)"),
("out = []; emax = chk = 0.","out = []; emax = chk = 0.; sep = 1e300"),
("s, r = separated(v.real, e); ok &= s; emax","s, r = separated(v.real, e); ok &= s; i, j = v.real.argmax(), v.real.argmin(); sep = min(sep, (v[i]-v[j]).real/(e[i]+e[j])); emax"),
('''    print("  largest relative change of P over the last level''','''    print("  smallest separation in units of the summed error estimates %.0f (heuristic estimates, not certified bounds)" % sep)
    print("  largest relative change of P over the last level'''),
("sampled P is nonconstant at 8 pairs, known","sampled values of P differ at 8 pairs beyond ten times a heuristic error estimate, known"),
])
E
python3 -I work/fix.py
sed 's/^for f in (claim1.*$/for f in [globals()["claim"+k] for k in sys.argv[1]]: f()/; s/OK.get(i) for i in range(1, 7)/OK.values()/' out/verify.py > work/v1.py; python3 -I work/v1.py 1 | cut -c1-260
find work/gr4 work/gr5 -size +0 | wc -l; date -u
````

### TOOL RESULT  2026-12-30T02:30:41

````
2026-12-30 02:12 work/gr3/done
2026-12-30 02:11 work/patch3.py
2026-12-30 02:14 work/fin.py
2026-12-30 02:14 work/f4.py
2026-12-30 02:11 work/c3.log
2026-12-30 02:10 work/patch2.py
2026-12-30 02:11 work/jobs3.txt
2026-12-30 02:12 out/runs/growth.csv
2026-12-30 02:14 out/summary.json
  sampled max/min of P over one real period, (a,lambda):ratio  (2,0.01):9.232079  (1,0.1):1.399719  (1,1):1.088027  (0.5,0.5):1.007524  (0.4,0.1):1.019793  (0.3,0.5):1.000291  (0.25,3):1.000007  (3,5):5.638663
  smallest separation in units of the summed error estimates 148 (heuristic estimates, not certified bounds)
  largest relative change of P over the last level 9.0e-03, two integrators for the matrix entries differ by at most 8.2e-08
  a=2, lambda=0.01: P(log 1500)/P(log 100) = 3.7262, enclosure in the note (3.68, 3.77)
  negative control (uniform law, constant phase function): separated=False, max/min-1=1.3e-15
CLAIM 1: PASS  sampled values of P differ at 8 pairs beyond ten times a heuristic error estimate, known ratio reproduced, constant control rejected. All pairs: written proof  [3 s]
ALL CLAIMS PASS
2
Wed Dec 30 02:30:41 UTC 2026
````

## ASSISTANT  2026-12-30T02:30:45

Claim 1 is stronger than the "ten times" wording suggests: the smallest separation is 148 error estimates. Waiting on the regenerated growth data.

### TOOL CALL Bash  2026-12-30T02:30:48

````
command:
cd /WORK/PC-9014367
python3 -I - <<'E'
s=open('out/proof.md').read();a="The entire function $F$ has exponential type, since $F(-r)=e^{2X_0r}F(r)$, so $h_0''\\to\\infty$."
assert s.count(a)==1
s=s.replace(a,"By symmetry of the law of $X$, $F(-r)=e^{2X_0r}F(r)$, so $\\log M(r,F)$ grows linearly in $r$ and $h_0''$ has no finite limit.")
open('out/proof.md','w').write(s)
E
for i in $(seq 1 55); do [ -e work/gr4/done ] && break; sleep 10; done; date -u; ls work/gr4/done; find work/gr4 -name '*_*' -size +0 | wc -l; find work/gr5 -name '*_*' -size +0 | wc -l

timeout:
600000

run_in_background:
True
````

### TOOL RESULT  2026-12-30T02:30:48

````
Command running in background with ID: bkdlg8oia. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9014367; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-30T02:30:54

````
command:
cd /WORK/PC-9014367
cat > work/merge.py <<'E'
import glob,math,collections,numpy as np
def load(p):
    R={}
    for f in glob.glob(p):
        a,l,j=f.split('/')[-1][:-4].split('_');t=open(f).read().split()
        if len(t)==5: R[float(a),float(l),int(j)]=t
    return R
new=load('work/gr4/*_*.txt');dense=load('work/gr5/*_*.txt');old={**load('work/gr2/*_*.txt'),**load('work/gr3/*_*.txt')}
def dump(R,fn):
    open(fn,'w').write('a,lambda,j,delta,L,max_log_abs_P,mean_log_abs_P,rel_change\n'+''.join(','.join(map(str,(*k,*R[k])))+'\n' for k in sorted(R)))
dump(new,'out/runs/growth.csv');dump(dense,'out/runs/growth_dense.csv')
g=lambda R,k:float(R[k][2])
print(len(new),len(dense),'max rel_change new',max(float(v[4]) for v in new.values()))
d=np.array([g(dense,k)-g(new,k) for k in dense if k in new]);print('dense-96:',d.min(),d.max(),d.mean())
d=np.array([g(new,k)-g(old,k) for k in new if k in old]);print('new-old:',d.min(),d.max(),d.mean())
E
sleep 100; date -u; find work/gr4 -name '*_*' -size +0 | wc -l; find work/gr5 -name '*_*' -size +0 | wc -l
````

### TOOL RESULT  2026-12-30T02:32:34

````
Wed Dec 30 02:32:34 UTC 2026
2
18
````

## ASSISTANT  2026-12-30T02:32:36

The dense-phase runs are done and the main table has reached its largest rows. I'll be notified when it finishes.

### TOOL CALL Bash  2026-12-30T02:39:32

````
command:
cd /WORK/PC-9014367; date -u; ls work/gr4/done; python3 -I work/merge.py & sleep 1; cd /WORK/PC-9014367; ls work/gr4/done && wc -l work/jobs4.txt; wait
sed 's/^for f in (claim1.*$/for f in [globals()["claim"+k] for k in sys.argv[1]]: f()/; s/OK.get(i) for i in range(1, 7)/OK.values()/; s#os.path.dirname(os.path.abspath(__file__))#"out"#' out/verify.py > work/v1.py; (time timeout 110 python3 -I work/v1.py 4) 2>&1 | grep -v -e user -e sys
````

### TOOL RESULT  2026-12-30T02:39:38

````
Wed Dec 30 02:39:32 UTC 2026
work/gr4/done
113 18 max rel_change new 0.13
dense-96: 0.0004879999999998219 0.12314199999999964 0.03558583333333333
new-old: -0.10653699999999944 1.020115999999998 0.16332530973451323
[1]+  Done                    python3 -I work/merge.py
work/gr4/done
113 work/jobs4.txt
  a=0.2 lambda=1: 18 rows, 4<L<=9.48, last log G/(L^2/4h)=0.807, coefficient times 4h: (L+log L)^2 fit 1.002, plain L^2 fit 1.134
  a=0.25 lambda=0.2: 14 rows, 4<L<=9.48, last log G/(L^2/4h)=1.461, coefficient times 4h: (L+log L)^2 fit 0.997, plain L^2 fit 1.125
  a=0.3 lambda=0.5: 12 rows, 4<L<=9.48, last log G/(L^2/4h)=1.059, coefficient times 4h: (L+log L)^2 fit 1.067, plain L^2 fit 1.204
  a=0.4 lambda=1: 9 rows, 4<L<=9.48, last log G/(L^2/4h)=0.824, coefficient times 4h: (L+log L)^2 fit 1.092, plain L^2 fit 1.231
  a=0.5 lambda=0.5: only 7 rows with L>4, not fitted
  a=1 lambda=1: only 4 rows with L>4, not fitted
  stored rows recomputed, largest difference in log G 3.9e-07
CLAIM 4: FAIL  stored growth data reproduced at sampled rows, corrected fit within 15 percent of 1/(4h) at 5 pairs, 1/(2h) rejected. The limit: written proof  [5 s]
SOME CLAIM FAILED

real	0m5.448s
````

### TOOL CALL Bash  2026-12-30T02:39:50

````
command:
cd /WORK/PC-9014367
python3 -I - <<'E'
s=open('out/src/growth.c').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("usage: growth a lambda delta K\n","usage: growth a lambda delta K [i0 i1]\n   K phases per period.  With i0 i1 only phases i0<=i<i1 are done, then combine parts: largest max, sum of means\n")
r("for(int i=0;i<K;i++){","int i0=c>6?atoi(v[5]):0,i1=c>6?atoi(v[6]):K;\n  for(int i=i0;i<i1;i++){")
open('out/src/growth.c','w').write(s)
E
gcc -O3 -ffast-math -march=native out/src/growth.c -o work/growth13 -lm
awk -F, 'NR>1&&$8>.02' out/runs/growth.csv
read D J <<< $(python3 -I -c "
import math
h=math.pi*.5;d=math.pi/2*.6;j=0
while d>7e-5: d*=math.exp(-h/2);j+=1
print(repr(d),j)"); echo "$D $J"
mkdir -p work/part; date -u
for i in $(seq 0 8 88); do ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt & done
# consistency of the split mode on a finished row
A=$(grep '^0.5,0.5,8,' out/runs/growth.csv); d8=$(echo $A | cut -d, -f4); for r in "0 48" "48 96"; do ./work/growth13 .5 .5 $d8 96 $r; done; echo $A
wait; date -u; cat work/part/*.txt

timeout:
300000
````

### TOOL RESULT  2026-12-30T02:41:14

````
0.4,1.0,0,9.4247779608e-01,0.059243,-0.626411,-0.633215,2.8e-02
0.4,1.0,1,5.0280068032e-01,0.687561,-0.592976,-0.635595,2.9e-02
0.4,1.0,2,2.6823817515e-01,1.315880,-0.490576,-0.637296,2.9e-02
0.4,1.0,3,1.4310187202e-01,1.944199,-0.255401,-0.638307,3.0e-02
0.4,1.0,4,7.6343144534e-02,2.572517,0.133190,-0.638873,2.9e-02
1.0,1.0,0,9.4247779608e-01,0.059243,-0.662348,-0.747599,5.6e-02
1.0,1.0,1,1.9592188497e-01,1.630039,-0.370162,-0.749847,6.7e-02
1.0,1.0,2,4.0728158445e-02,3.200836,0.104355,-0.683065,1.3e-01
1.0,1.0,3,8.4665523231e-03,4.771632,1.078495,0.139048,6.6e-02
1.0,1.0,4,1.7600233101e-03,6.342428,2.454553,1.555474,9.2e-02
1.0,1.0,5,3.6587290007e-04,7.913225,4.094868,3.319313,9.0e-02
1.0,1.0,6,7.6057503464e-05,9.484021,6.772751,5.619429,2.8e-02
3.4677515731992485e-05 13
Wed Dec 30 02:39:50 UTC 2026
1.7600233101e-03 6.342428 6.156630 2.497225 1.3e-03
1.7600233101e-03 6.342428 6.437942 2.922897 2.4e-04
0.5,0.5,8,1.7600233101e-03,6.342428,6.437942,5.420122,9.5e-04
[1]   Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[2]   Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[3]   Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[4]   Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[5]   Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[6]   Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[7]   Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[8]   Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[9]   Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[10]   Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[11]-  Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
[12]+  Done                    ./work/growth13 .5 .5 $D 96 $i $((i+8)) > work/part/$i.txt
Wed Dec 30 02:41:14 UTC 2026
3.4677515732e-05 10.269419 17.997522 1.477888 2.5e-04
3.4677515732e-05 10.269419 17.268830 1.394608 2.6e-04
3.4677515732e-05 10.269419 17.168522 1.393813 7.9e-05
3.4677515732e-05 10.269419 17.232607 1.420088 4.5e-05
3.4677515732e-05 10.269419 17.042447 1.410883 1.7e-05
3.4677515732e-05 10.269419 17.645855 1.437729 4.1e-06
3.4677515732e-05 10.269419 18.187914 1.505436 3.0e-06
3.4677515732e-05 10.269419 18.481281 1.519129 2.0e-06
3.4677515732e-05 10.269419 18.412164 1.517624 1.9e-06
3.4677515732e-05 10.269419 18.015860 1.454714 1.9e-04
3.4677515732e-05 10.269419 18.483619 1.493830 1.7e-06
3.4677515732e-05 10.269419 17.727143 1.466899 1.4e-06
````

### TOOL CALL Bash  2026-12-30T02:41:21

````
command:
cd /WORK/PC-9014367
python3 -I - <<'E'
import glob
R=[open(f).read().split() for f in glob.glob('work/part/*.txt')];assert len(R)==12
open('work/gr4/0.5_0.5_13.txt','w').write('%s %s %s %.6f %s\n'%(R[0][0],R[0][1],max(R,key=lambda r:float(r[2]))[2],sum(float(r[3]) for r in R),max(R,key=lambda r:float(r[4]))[4]))
E
python3 -I work/merge.py; awk -F, 'NR>1&&$5>4&&$1<1&&$8>m{m=$8;r=$0} END{print "worst fitted row",r}' out/runs/growth.csv
cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -A9 '^CLAIM 3' check_output.txt; grep -c 'PASS ' check_output.txt; tail -1 check_output.txt; date -u; stat -c %y runs/growth.csv; tail -2 log.md | cut -c1-60
````

### TOOL RESULT  2026-12-30T02:41:47

````
114 18 max rel_change new 0.13
dense-96: 0.0004879999999998219 0.12314199999999964 0.03558583333333333
new-old: -0.10653699999999944 1.020115999999998 0.16183690350877192
worst fitted row 0.4,1.0,7,1.1591622576e-02,4.457473,2.069295,0.498602,5.9e-03
exit 0
CLAIM 3: PASS  identities (9), (10) and the equation of g hold at 35 complex points (dual solution truncated at a finite level)  [6 s]
  a=0.2 lambda=1: 18 rows, 4<L<=9.48, last log G/(L^2/4h)=0.807, coefficient times 4h: (L+log L)^2 fit 1.002, plain L^2 fit 1.134
  a=0.25 lambda=0.2: 14 rows, 4<L<=9.48, last log G/(L^2/4h)=1.461, coefficient times 4h: (L+log L)^2 fit 0.997, plain L^2 fit 1.125
  a=0.3 lambda=0.5: 12 rows, 4<L<=9.48, last log G/(L^2/4h)=1.059, coefficient times 4h: (L+log L)^2 fit 1.067, plain L^2 fit 1.204
  a=0.4 lambda=1: 9 rows, 4<L<=9.48, last log G/(L^2/4h)=0.824, coefficient times 4h: (L+log L)^2 fit 1.092, plain L^2 fit 1.231
  a=0.5 lambda=0.5: 8 rows, 4<L<=10.27, last log G/(L^2/4h)=1.101, coefficient times 4h: (L+log L)^2 fit 1.027, plain L^2 fit 1.149
  a=1 lambda=1: only 4 rows with L>4, not fitted
  stored rows recomputed, largest difference in log G 3.9e-07
CLAIM 4: PASS  stored growth data reproduced at sampled rows, corrected fit within 15 percent of 1/(4h) at 5 pairs, 1/(2h) rejected. The limit: written proof  [12 s]
  a=0.3 lambda=0.5: |p_n| exp(pi^2 n/h), n=1..6: 0.594 0.768 1.12 2.07 1.26 1.14, two-line disagreement n<=4: 7.9e-07
6
ALL CLAIMS PASS
Wed Dec 30 02:41:47 UTC 2026
2026-12-30 02:41:21.192511380 +0000
- 2026-12-30 02:14 UTC. Ran the full checker, all six claims
- 2026-12-30 02:14 UTC. Last reading of the proof. Made one
````

## ASSISTANT  2026-12-30T02:41:51

All six claims pass with the rules unchanged. The five fits are now 0.997 to 1.092. Updating the text deliverables with exactly these numbers.

### TOOL CALL Bash  2026-12-30T02:42:11

````
command:
cd /WORK/PC-9014367/out
cat > ../work/fix2.py <<'E'
import json,re
s=open('README.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
i=s.index("- Claim 4: the stored data");j=s.index("- Claim 5: six harmonics")
s=s[:i]+'''- Claim 4: the stored data `runs/growth.csv` (96 phases per period) are recomputed at sampled rows and fitted. A plain quadratic fit in $L=\\log(1/\\delta)$ gives 1.12 to 1.24 times $1/(4h)$ because of the $L\\log L$ term. With $(L+\\log L)^2$ in place of $L^2$ it gives 0.99 to 1.10 at five pairs. This correction is heuristic and was chosen after seeing data for the first pairs. The criterion (rows with $L>4$, at least 8 rows, within 15 percent) was then fixed and tested on two new pairs, (0.25, 0.2) and (0.4, 1), which give about 1.00 and 1.09. At finite $L$ the ratio $\\log G/(L^2/(4h))$ itself is still between 0.80 and 1.47 in the last fitted rows. All this is numerical support, not a proof of the limit.
- Accuracy of the growth data: the maximum over 96 phases is below the maximum over 1200 phases by at most 0.13 in $\\log G$ at 18 test rows (`runs/growth_dense.csv`). In the fitted rows the relative change over the last level is below 0.01. In the rows for $a=1$, which are not fitted, it reaches 0.13. An earlier version of the table used 20 phases and a lower top scale. It was off by up to about 1.0 in $\\log G$ and has been replaced.
'''+s[j:]
r("- Claim 1: sampled values of $P$ differ at 8 parameter pairs by more than ten times an error estimate.","- Claim 1: sampled values of $P$ differ at 8 parameter pairs by more than ten times an error estimate. The estimate is the change over the last level. It is heuristic, so this is a sample test and not a certificate, in particular at $(a,\\lambda)=(0.25,3)$, where the largest and smallest values differ by a factor of only about 1.000007.")
r("then `./growth a lambda delta 20` for each row.","then `./growth a lambda delta 96` for each row (1200 in place of 96 for the dense table).")
r("## What stays open","""- Related background: Hilberdink's theorem on forced oscillation of the maximum modulus, quoted in W. Bergweiler, arXiv:1912.09897, Remark 3.2. It does not apply here, because $F$ has exponential type and the question concerns the direction in which $F$ decays (proof.md, section 7).

## Remark for numerical tests

The constants in Lemmas 2 to 4 grow at least like $1/q=e^{\\pi a}$. For large $a$ (already for $a=3$) the asymptotic regime starts only at very large $|s|$. This does not affect the proof.

## What stays open""")
open('README.md','w').write(s)
d=json.load(open('summary.json'))
d["builds_on"]="No earlier submission. The question, the half-period system and the normalization H come from the note of Zhang and Cui linked in proposal issue #14367."
d["checker_note"]="The theorems for all parameters rest on the written proof. The program tests the lemmas, the exact identities, the growth data, the harmonics and the moments at sampled parameters in double precision, with three negative controls and an independent moment recursion."
d["sources"].append("W. Bergweiler, arXiv:1912.09897, https://arxiv.org/abs/1912.09897, Remark 3.2, statement of Hilberdink's theorem on the maximum modulus of entire functions (related background, does not apply here)")
n=d["notes"]; assert n[-1].startswith("The numerics are double")
n[-1]="The numerics are double precision tests at sampled parameters with heuristic error estimates. They are not part of the proof. The growth fit is support for the limit, not a proof of it"
n.append("Related background: Hilberdink's theorem (quoted in arXiv:1912.09897, Remark 3.2) does not apply, because F has exponential type and the question concerns the direction of decay")
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
L=open('log.md').read()
for key,t in [("Two new parameter pairs for the growth fit gave","02:12"),("An early version of the identity check","02:11"),("Repeated the public issue search, the citation","02:12")]:
    a="- 2026-12-30 02:14 UTC. "+key; assert L.count(a)==1; L=L.replace(a,"- 2026-12-30 %s UTC. "%t+key)
P=L.rstrip('\n').split('\n'); head=[p for p in P if not p.startswith('- ')]; E=[p for p in P if p.startswith('- ')]
E.sort(key=lambda p:p[2:18])
E+=["- 2026-12-30 02:29 UTC. Started the corrections after an independent reading. It found no fatal problem and listed eight smaller points. Several entries above had been written together at 02:14. Their times are now taken from the time stamps of the files they describe, to the minute.",
"- 2026-12-30 02:30 UTC. Checked the accuracy of the stored growth data. With 20 phases and the old top scale, both the phase sampling and the truncation caused errors, of either sign. The earlier description as a slight underestimate was wrong. Started a new table with 96 phases and a higher top scale, and a dense table with 1200 phases at 18 rows.",
"- 2026-12-30 02:30 UTC. Repeated the public issue search and looked at the proposal thread and the repository of the note. No change. Read Remark 3.2 of arXiv:1912.09897 and added it as background that does not apply.",
"- 2026-12-30 02:39 UTC. The new table replaces the old one. Old values were off by up to about 1.0 in log G. Because the new table stopped at a larger delta, one pair (0.5, 0.5) had 7 rows with L>4 and the criterion needs 8, so claim 4 failed. Kept the criterion and computed the next row of that pair.",
"- 2026-12-30 02:41 UTC. Full checker run. All six claims pass. The corrected fits lie between 0.99 and 1.10 at five pairs."]
open('log.md','w').write('\n'.join(head+E)+'\n')
open('sources.md','a').write("- https://arxiv.org/abs/1912.09897 (Remark 3.2). Bergweiler quotes Hilberdink's theorem on the maximum modulus of entire functions. Related background that does not apply here. The paper of Hilberdink itself was not opened.\n")
E
python3 -I ../work/fix2.py && echo "- $(date -u '+%F %H:%M') UTC. Updated README.md, proof.md (two remarks, no change in the argument), summary.json and sources.md. Finished." >> log.md
cat log.md | cut -c1-90; grep -n ';' README.md proof.md log.md sources.md summary.json check_output.txt | head -5; grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|review|list_issues\.py|[setup file]' *.md *.py src/* summary.json | head
python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']),d['builds_on'])"
awk -F, 'NR>1&&$1==1&&$8>m{m=$8} END{print m}' runs/growth.csv; ls runs src; echo "Review fixes done 02:4x: growth data regenerated (96 phases, 12/M), all 8 points handled." >> ../notes.md; ps -u $USER -o args= | grep -c '[w]ork/growth1'
````

### TOOL RESULT  2026-12-30T02:42:11

````
Exit code 1
# Log

- 2026-12-30 00:55 UTC. Read the problem. No earlier answer was listed.
- 2026-12-30 00:59 UTC. Computed the phase function at complex phase for five parameter pa
- 2026-12-30 01:00 UTC. Tested the matrix limit, the lower bound on the imaginary axis and
- 2026-12-30 01:01 UTC. Wrote the plan. The proof is a sketch at this point and its unifor
- 2026-12-30 01:50 UTC. Finished the prior-work search. No public source settles the quest
- 2026-12-30 02:04 UTC. Wrote the full proof. The sharp growth law replaces the plain unbo
- 2026-12-30 02:11 UTC. Growth data: a plain quadratic fit gives 1.09 to 1.26 times 1/(4h)
- 2026-12-30 02:11 UTC. An early version of the identity check skipped points where the de
- 2026-12-30 02:12 UTC. Two new parameter pairs for the growth fit gave 1.003 and 1.087, i
- 2026-12-30 02:12 UTC. Repeated the public issue search, the citation search and three we
- 2026-12-30 02:14 UTC. Ran the full checker, all six claims pass. Wrote README.md and res
- 2026-12-30 02:14 UTC. Last reading of the proof. Made one step of Lemma 3 explicit. Fini
- 2026-12-30 02:29 UTC. Started the corrections after an independent reading. It found no 
- 2026-12-30 02:30 UTC. Checked the accuracy of the stored growth data. With 20 phases and
- 2026-12-30 02:30 UTC. Repeated the public issue search and looked at the proposal thread
- 2026-12-30 02:39 UTC. The new table replaces the old one. Old values were off by up to a
- 2026-12-30 02:41 UTC. Full checker run. All six claims pass. The corrected fits lie betw
- 2026-12-30 02:42 UTC. Updated README.md, proof.md (two remarks, no change in the argumen
[setup value] full solution 93 No earlier submission. The question, the half-period system and the normalization H come from the note of Zhang and Cui linked in proposal issue #14367.
1.3e-01
runs:
growth.csv
growth_dense.csv

src:
growth.c
0
````

## ASSISTANT  2026-12-30T02:42:14

Done.
