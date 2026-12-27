# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91150. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T12:15:40 to 2026-12-27T13:15:00.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T12:15:40

[Instruction text removed. It starts the work on PC-91150 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T12:15:43

````
command:
cd /WORK/PC-9010222; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-9010222 | head -40

description:
List folder, read plan, check public issues
````

### TOOL RESULT  2026-12-27T12:15:44

````
Sun Dec 27 12:15:43 UTC 2026
.:
total 128
drwxrwxr-x   7 user user  4096 Dec 27 12:15 .
drwxrwxr-x 848 user user 36864 Dec 27 12:15 ..
-rw-rw-r--   1 user user  5134 Dec 27 12:06 notes_statement.md
-rw-rw-r--   1 user user  6346 Dec 27 12:10 code_search.md
drwxrwxr-x  11 user user  4096 Dec 27 12:14 dl
drwxrwxr-x   2 user user  4096 Dec 27 08:03 input
drwxrwxr-x   2 user user  4096 Dec 27 08:13 out
-rw-rw-r--   1 user user  5178 Dec 27 08:13 notes_plan.md
-rw-rw-r--   1 user user  5430 Dec 27 12:15 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 08:12 runs
drwxrwxr-x   3 user user  4096 Dec 27 08:12 work

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 08:03 .
drwxrwxr-x 7 user user 4096 Dec 27 12:15 ..
-rw-rw-r-- 1 user user    2 Dec 27 08:03 accepted_results.json
-rw-rw-r-- 1 user user 6531 Dec 27 08:03 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 08:03 proposal_comments.md
-rw-rw-r-- 1 user user 7647 Dec 27 08:03 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 08:03 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 08:03 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 08:13 .
drwxrwxr-x 7 user user 4096 Dec 27 12:15 ..
-rw-rw-r-- 1 user user  852 Dec 27 12:15 log.md
-rw-rw-r-- 1 user user 1299 Dec 27 12:15 sources.md
   47   847  5178 notes_plan.md
   60   745  5134 notes_statement.md
   37   880  5430 notes_literature.md
  144  2472 15742 total
[setup line removed]

## Main target
Prove that Phi(c) = lim M_N(c N^{-9/2})/(c^{1/3}N^{-1/2}) exists for every c>0 and equals an explicit N-independent, essentially finite-dimensional maximum (formula in notes_statement.md, section 3). Consequences to prove with it:
- Phi(c)=K exactly for c <= c*, Phi(c)>K for c>c*, with candidate c* = [ (3 k0)^{1/4} / (2 sqrt2 q) ]^6 = 0.005733, k0=729K/1024, q=d/dx log(D(x)/(1+x)^3) at x=8.
- Phi(c) -> about 1.5857 K as c -> infinity (slightly below 2^{2/3} K because of the small yield cost near x=1).

## What counts as settled
Upper estimate for arbitrary pairs of nonnegative unit-yield fits AND matching nonnegative unit-yield sequences, for every fixed c. The statement says an explicit limiting variational problem independent of N is acceptable. A two-sided order bound or a better lower bound alone is not.

## Routes
Route A (chosen): split the endpoint budget into plateaus and transport.
1. Exact identities F'''=12T, F''''=48S, jump of F''=-2H, bin formula Y-Y~=2[9^3J(9)-8^3J(8)]+o(L). Known (proposer's note, sections 4-7, re-derive).
2. k=(1+x)^3 J/L is bounded in BV, and its limit is piecewise constant with only atomic jumps. Routine: |jump mass on I| <= C nu(I) s(I)^{2/3}, which is superadditive, so diffuse parts vanish.
3. Plateau cost: jump of k at x with amplitude s and list fraction nu is at most (1+x)^2 C nu s^{2/3}, yield cost s D(x). S>0 uses list 1, S<0 uses list 2. Known (note, sections 9-11, holds at any x).
4. Transport cost where k is constant and nonzero. Blow up at scale 1/N. Limit: f''''=48 sigma, |f|<=1. An endpoint in one list only gives a signed jump of f''. A cluster holding both lists costs at least one from each and, by splitting the pair by O(N^{-2}), gives free jumps of f', f'' and f'''. Upper side: compactness on typical windows (routine but needs care, main writing work). Lower side: gluing cells that end at +1 (routine, tested).
5. So the allowed (rate1, rate2) set is the convex hull of (1+m1,1+m2)/h(m1,m2) plus 
[... 3154 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:15:44

````
command:
cd /WORK/PC-9010222; head -c 14000 notes_statement.md; echo; echo =======; head -c 10000 notes_literature.md

description:
Read the brief and prior-work notes
````

### TOOL RESULT  2026-12-27T12:15:44

````
# Brief for PC-9010222

## 1. Exact statement
Full text: input/problem.json, field `statement` (LaTeX). Electron kinetic energy x, antineutrino energy y, endpoint z=x+y, P(x)=x(x+2), W(x)=(1+x)^2.
A fit = nonnegative atomic measures A,B on [1,12], at most N distinct endpoints in the union of supports.
E(x)=W(x) int_{z>=x}(z-x)^2[dA+(P(x)+(z-x)^2)dB], V(y)=y^2 int_{z>=y}W(z-y)[dA+(P(z-y)+y^2)dB].
Yield int_0^12 E=1. Y=int_8^9 V. M_N(eps)=sup{|Y-Y~|: sup_[0,12]|E-E~|<=eps}.
Task: for each fixed c>0 find Phi(c)=lim M_N(c N^{-9/2})/(c^{1/3}N^{-1/2}). Prove existence and give the value (explicit N-independent variational problem is acceptable), or show a c with no limit.
Success = upper estimate for arbitrary pairs + matching nonnegative unit-yield sequences.

## 2. Bar (dl/note/proof.md, pinned commit a161477)
D(z)=z^4(11z^3+77z^2+217z+175)/210, C=(6 sqrt3)^{1/3}, K=2*8^3*C/(9(2D(8))^{2/3})=0.0401402544, L=N eps^{1/3}.
Sec 3: M_N ~ min(1,L). Limit K if N^{9/2}eps->0. liminf>=K always, >=1.3K for large fixed c.
Useful sections: 4-7 identities and coarse bounds, 8-12 upper bound, 13-16 plateau construction and top-up, 18-20 transport construction.

## 3. Candidate answer (derived here, upper bound not yet written)
Signed A,B = system 1 minus system 2. H=A+PB, S(x)=B((x,12]), J=int_x^12 S, T=(1+x)S-3J, F=(E-E~)/W.
F'''=12T and F''''=48S off endpoints, jump F''=-2H({x}), ((1+x)^3J)'=-(1+x)^2T, Y-Y~=2[9^3J(9)-8^3J(8)]+o(L).
Let k(x)=(1+x)^3 J/L. In the limit k is piecewise constant on [1,12], zero outside.
Costs (fractions of N, lists 1 and 2):
- Plateau at x, sign +/-: |jump of k|=(1+x)^2 C nu s^{2/3}. nu charged to list 1 if S>0, list 2 if S<0. k increases going left through S>0. Yield: sum of s D(x) over all plateaus <= 1.
- Transport over [a,b] with constant k: (r1,r2)*(3|k| c^{-2/3})^{1/4}*2(sqrt(1+b)-sqrt(1+a)), with (r1,r2) in R (swap lists if k<0, R is symmetric by reflection).
- R = conv{(1+m1,1+m2)/h(m1,m2)} + quadrant. h(m1,m2)=e^{-1/4}, e=min sup norm on [0,1] of 2u^4+cubic with m1 downward and m2 upward jumps of f''.
- Each list total <= 1.
Phi(c)=max 2|9^3 J(9)-8^3 J(8)|/L, where J at a bin edge may take any value reached inside a plateau cluster there.
Why: local scaling u=N(x-x0), f=F W/eps, sigma=S W/(eps N^4)=3|k|c^{-2/3}(1+x)^{-2}, rate scales as sigma^{1/4}.
Best family found: plateau S>0 just right of 8 (list 1), S<0 at one x1<8 (list 2), k constant between:
nu8=1-r1 I, nu1=1-r2 I, I=(3k c^{-2/3})^{1/4}*2(3-sqrt(1+x1)),
(k/((1+x1)^2 C nu1))^{3/2}D(x1)+(k/(81 C nu8))^{3/2}D(8)=1, Phi/K=1024k/(729K), maximise over x1 and R.
Threshold: c*=[(3k0)^{1/4}2^{-1/2}/(2q)]^6=0.005733, k0=729K/1024=0.028576, q=D'/D(8)-3/9=0.452209. At c<=c* Phi=K.

## 4. Why both-list clusters matter
One-list endpoint: A,B same sign and H~N^{-5/2}, so B is negligible against T~N^{-3/2}, only a signed f'' jump.
Endpoint in both lists: any jump of f'' and f'''. Splitting the pair by tau~N^{-2} adds H*tau, a free f' jump of either sign.
Pieces between such clusters are free quartics (plus signed f'' jumps), so counts are bounded below cell by cell. Chebyshev pieces end at +1 on both sides, so they glue.

## 5. Computed (scripts in work/, logs in runs/)
- cell.py, cellm.py: h(0,0)=2.828427, h(1,0)=3.92096, h(2,0)=4.87505, h(3,0)=5.74905, h(4,0)=6.56628, h(5,0)=7.29976, h(6,0)=8.0122, h(1,1)=5.01334, h(2,1)=5.96786, h(2,2)=6.92103, h(3,1)=6.3378. m>=4 values are local minima only. h(7,0)=8.807 is suspect (check on a finer grid).
- march.py n: real atoms with feedback on [2,7]. Ratio to theory 1.168 (n=20), 1.053 (n=60), no sign violations.
- atoms.py: same without feedback, fails (error grows like n^2). Do not reuse.
- phi.py, phi2.py: 8-site optimisation. Phi/K = 1.306 (c=10), 1.377 (30), 1.430 (100), 1.484 (1e3), 1.537 (1e5), 1.570 (1e8).
- cstar.py: threshold formula against search, agrees.

## 6. Next steps
1. Write the upper bound: BV limit of k, atomic jumps, window compactness, cell lower bound, sum of budgets. Treat clusters with large oppo
[... 6572 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:15:47

````
command:
cd /WORK/PC-9010222; python3 -I /TOOLS/list_issues.py PC-91150 | head -20; python3 -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:4500]);print()
"; cat out/log.md; ls dl dl/note work runs; wc dl/note/*

description:
Check issues, read problem statement, list work files
````

### TOOL CALL Bash  2026-12-27T12:15:48

````
command:
cd /WORK/PC-9010222; f=$(ls dl/note/proof.md); wc $f; head -c 24000 $f

description:
Read the proposer's note
````

### TOOL RESULT  2026-12-27T12:15:48

````
0 issue(s) name PC-91150
no : 9010222

id : PC-9010222

title : [Newly posed problem] How accurately can a finite beta-branch fit predict an antineutrino bin at the transition between two error regimes?

type : pending proposal

proposal_issue : 10222

note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.

statement : ### Origin

Newly posed from my own research

### Field

Nuclear and neutrino physics — beta-spectrum conversion and spectral uncertainty.

### Statement

One beta branch gives a reflected electron and antineutrino spectrum. For an aggregate spectrum, how well does a finite list of possible endpoints constrain the antineutrino count in a fixed bin?

Measure energy in electron rest energies. Let $x$ be electron kinetic energy, $y$ massless antineutrino energy, and $z=x+y$ the kinetic endpoint. Set $P(x)=x(x+2)$ and $W(x)=(1+x)^2$. Use shapes 1 and $P(x)+y^2$ (allowed and plane-wave unique first-forbidden). For the common electron weight replace the Coulomb factor in $p_e E_e F$ by $E_e/p_e$ to retain finite nonzero threshold density. This is a prescribed surrogate. Omit recoil, other corrections and instrumental response.

A fit consists of nonnegative atomic measures $A,B$ on $[1,12]$ with at most $N$ distinct endpoints in the union of their supports. Weights include branch strengths and normalization. Both shapes may occur at one endpoint. For nonnegative arguments the spectra are
$$
 E(x)=W(x)\int_{z\ge x}(z-x)^2
 [dA(z)+(P(x)+(z-x)^2)dB(z)],
$$
$$
 V(y)=y^2\int_{z\ge y} W(z-y)
 [dA(z)+(P(z-y)+y^2)dB(z)] .
$$
Require $\int_0^{12}E(x)\,dx=1$. Set $Y=\int_8^9V(y)\,dy$. For two such fits (independent endpoint lists, no spacing condition) let
$$
 M_N(\epsilon)=\sup\{|Y-\tilde Y|:\ \|E-\tilde E\|_{\infty,[0,12]}\le\epsilon\}.
$$

**For each fixed $c>0$, determine the critical limit**
$$
 \Phi(c)=\lim_{N\to\infty}\frac{M_N(c N^{-9/2})}{c^{1/3}N^{-1/2}} .
$$
Prove existence and give the value (an explicit limiting variational problem independent of $N$ is acceptable), or exhibit a fixed $c$ where the limit fails to exist.

### Best known result

[Vogel, §II](https://arxiv.org/abs/0708.0556v1) discusses single-branch reflection and threshold behavior. [Huber, §III](https://arxiv.org/abs/1106.0687) discusses inversion with virtual branches. [Li and Zhang, Eq. (1) and Table 1](https://arxiv.org/abs/1904.07791v2) give the phase space and shape factors motivating this model.

In our note for review, write $L=N\epsilon^{1/3}$. We obtain $M_N(\epsilon)\asymp\min(1,L)$ uniformly for large $N$ and small $\epsilon$. As $N\to\infty$ with $N^{9/2}\epsilon\to0$ we get
$$
 M_N(\epsilon)/L\to K=\frac{2\cdot8^3(6\sqrt3)^{1/3}}{9(2D)^{2/3}},
 \qquad D=8513536/35,\quad K=0.0401402544\ldots .
$$
At the critical scaling in the question we obtain a lower limit at least $K$ for every fixed $c$, and at least $1.3K$ for all sufficiently large fixed $c$.

### What has been tried

The reduced electron error is piecewise quartic. Its third derivative between endpoints controls the signed imbalance between the two shape channels. A four-point contrast charges the two signs against separate endpoint counts. For very accurate data the leading bin difference comes from concentrations near a bin edge and can be attained with adjoining groups of endpoints. At the critical scaling, weak compensating differences can extend to remote energies. A staircase and local quadrature give a strict gain for large $c$, but we lack a sharp cost for that compensation.

Two rational examples have electron sup discrepancy at most $1.15\cdot 10^{-15}$ and $9\cdot10^{-9}$, with bin differences at least $4.095\cdot10^{-5}$ and $3.41\cdot10^{-4}$, respectively. The second illustrates remote compensation; the asymptotic gain is proved separately.

### Why it matters

A good fit of an aggregate electron spectrum need not guarantee a comparably accurate reflected bin. The coefficient would quantif
[... 2228 more characters cut ...]
````

### TOOL RESULT  2026-12-27T12:15:48

````
543  4919 33921 dl/note/proof.md
# How accurate must the electron spectrum be?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A new problem in beta-spectrum conversion, with partial results for review.

## 1. An ambiguity in a finite energy bin

For one known beta branch, energy conservation reflects the electron spectrum into an antineutrino spectrum. If only an aggregate electron spectrum is available, different endpoint lists and different mixtures of decay shapes may fit. How much can the predicted number of antineutrinos in a fixed energy bin change between two such fits?

We study an idealized two-shape model with at most $N$ distinct endpoints in each fit. The electron spectrum is observed with uniform error tolerance $\epsilon$, without binning. Endpoint spacing is unrestricted. We ask for the **sharp coefficient** in the transition where
$$
                    \epsilon=c N^{-9/2},\qquad 0<c<\infty .
$$

We get a simple order estimate for the worst bin discrepancy: it is comparable to $\min(1,N\epsilon^{1/3})$. But even when that discrepancy tends to zero, its ratio to $N\epsilon^{1/3}$ need not approach a universal constant. We prove a sharp coefficient on the high-precision side of the transition and construct a strictly larger effect on the other side.

The mechanism is a competition between narrow clusters near a bin edge and weak differences spread across a macroscopic range of endpoints. The sharp tradeoff at the transition is open to us. This is a deterministic conditioning question, not a fit or proposed explanation of an observed reactor anomaly.

\newpage

## 2. Precisely specified conversion model

Measure energies in electron rest energies. Use electron kinetic energy $x$, massless antineutrino energy $y$ and kinetic endpoint $z=x+y$. Put
$$
 P(x)=x(x+2),\qquad W(x)=(1+x)^2 .
$$
We use the allowed shape 1 and the plane-wave unique first-forbidden shape $P(x)+y^2$. The common electron weight is a **surrogate**: replace the Coulomb factor in $p_e E_e F$ by $E_e/p_e$, taking the continuous threshold value of the product. This retains nonzero electron density at zero kinetic energy. No recoil, instrumental response, additional corrections or other transition types enter.

A system consists of two nonnegative atomic measures $A_0,B_0$ on $[1,12]$, with at most $N$ points in the **union** of their supports. Both shapes may occur at one endpoint. Weights absorb branch normalization and strengths. The differential spectra for nonnegative arguments are
$$
 \begin{aligned}
 E(x)&=W(x)\int_{z\ge x}(z-x)^2
   \big[dA_0(z)+(P(x)+(z-x)^2)dB_0(z)\big],\\
 V(y)&=y^2\int_{z\ge y} W(z-y)
   \big[dA_0(z)+(P(z-y)+y^2)dB_0(z)\big].
 \end{aligned}
$$
Require $\int_0^{12} E(x)\,dx=1$, so $\int_0^{12} V(y)\,dy=1$ by reflection branch by branch. Use the bin count $Y=\int_8^9 V(y)\,dy$.

For a second system with its own endpoints use tildes. Define
$$
 M_N(\epsilon)=\sup\{|Y-\tilde Y|:\ \|E-\tilde E\|_{\infty,[0,12]}\le\epsilon\}.
$$
This compares two admissible fits directly. No extra factor of two for an intermediate data set is implicit.

\newpage

## 3. Question and results

Set $\delta=\epsilon^{1/3}$ and $L=N\delta$.

**Question.** For each fixed $c>0$, determine
$$
 \boxed{\displaystyle \Phi(c)=\lim_{N\to\infty}
   \frac{M_N(c N^{-9/2})}{c^{1/3} N^{-1/2}} .}
$$
Prove existence and give the value, for instance as a limiting variational problem independent of $N$, or exhibit a $c$ where the limit fails to exist. Two-sided order bounds alone are not the requested result.

**Theorem for review.** Let
$$
 D(z)=\frac{z^4(11z^3+77z^2+217z+175)}{210},
 \qquad C=(6\sqrt3)^{1/3},
$$
$$
 K=\frac{2\cdot8^3 C}{9(2D(8))^{2/3}}
     =0.0401402544\ldots .
$$

1. For all sufficiently large $N$ and small positive $\epsilon$, uniformly,
   $M_N(\epsilon)\asymp\min(1,L)$.
2. If $N\to\infty$ and $N^{9/2}\epsilon\to0$, then $M_N(\epsilon)/L\to K$.
3. Whenever $N\to\infty$ and $L\to0$, $\liminf M_N(\epsi
[... 20025 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:25:13

````
command:
cd /WORK/PC-9010222; cat > notes.md <<'E'
# notes (2026-12-27 12:4x UTC) KEY IDEAS
1. Half-cell: f'''=48u, f_inf on [0,inf): 2u^4-4u^2+1, first min v0=1, then one f'' down-knot per rise, touching +1 at w, -1 at next min.
   a(m)= point where the piece from v_m (no more knots) reaches +1. h(m1,m2)=a(m1)+a(m2) EXACT. Proof: scaled competitor g, G=f*-g has >=4+2m strict
   sign changes (5+2m alternations), G'' is linear slope c0 + jumps, +to- changes only at down-jumps (<=m) => <=2m+1 changes of G''. contradiction.
   Period existence: IVT (D(w)=max(r_w-q)). a(m) sublinear, a(m)<= sqrt2+1.32m by d^3*(48 mid)/192<=1.
2. psi(r1,r2)=rmin*(sqrt2+ahat(rmax/rmin-1)), ahat=least concave majorant. concave, homogeneous. Transport feasible iff psi(1-n1,1-n2)>=Theta,
   Theta=(3c^{-2/3})^{1/4} int |k|^{1/4}(1+x)^{-1/2}dx. (optimal q=min since ahat(0)>ahat'(0))
3. Plateaus: yield list = (sum (jump/(C w(x)))^{3/5})^{5/2} n^{-3/2}, w=(1+x)^2/D^{2/3}.
4. Reduction to 2 sites: s=sqrt(1+x), G(s)=[D/(1+x)^3]/[same at 8], g=G^{2/5} convex in s => mean s of the drops works. Cases B (k9>0>k8), C (k9 only) dominated by A.
   rho=Phi/K = max rho: rho^{3/2}(n1^{-3/2}+G(s)n2^{-3/2})<=2, 2(3k0 rho)^{1/4}c^{-1/6}(3-s)<=psi(1-n1,1-n2), k0=729K/1024.
5. Constraint int(E-E~)=0 needs compensation: |mean f*|<=0.6 (theta>=1/2 since gamma>=kappa), capacity 4+8/15 > 4.2.
6. Recovery: cells with S_j=3J(z_j)/(1+z_j), S_j l_j^4=e, F=e f*((x-z)/l) exact; cluster p<q with y=N^{-9/4}: F-Fr=A0(x-q)^2, list1 at p (a1>=0,B=beta), list2 A at q.
7. Upper: weak limits of counting measures, yield measure, P,Q; windows of length 2R/N by compactness.
E
which python3; PY=/TOOLS/python3; python3 -I -c "import numpy,scipy,mpmath,sympy;print('sys ok')"
mkdir -p out/src out/runs
cat > work/half.py <<'E'
from mpmath import mp,mpf,findroot,sqrt
mp.dps=30
# rise from min at v with f''=kap ; next max at w, next min at w+d2: 4 w d^3+2 d^4=2, gam=24 w d+8 d^2
def d2(w): return findroot(lambda d:4*w*d**3+2*d**4-2, min(mpf(1),(mpf(1)/(2*w))**(mpf(1)/3)) if w>0 else mpf(1))
def end(v,k): return v+findroot(lambda r:k*r*r/2+8*v*r**3+2*r**4-2, min(mpf(1),(mpf(2)/(8*v))**(mpf(1)/3)*0.8))
def step(v,k):
    A=end(v,k)
    # r-q quadratic: compute coefficients around x=w: r=1-g y^2/2+8w y^3+2y^4 ; q in y: value, slope, second at w
    def disc(w):
        r=w-v; d=d2(w); g=24*w*d+8*d*d
        q0=-1+k*r*r/2+8*v*r**3+2*r**4; q1=k*r+24*v*r*r+8*r**3; q2=k+48*v*r+24*r*r
        a=(-g-q2)/2; b=-q1; c=1-q0
        return b*b-4*a*c, -b/(2*a)
    lo=A; hi=A+1
    while disc(hi)[0]>0: hi+=1
    for _ in range(100):
        m=(lo+hi)/2
        if disc(m)[0]>0: lo=m
        else: hi=m
    w=lo; d=d2(w); t=w+disc(w)[1]
    v2=w+d; k2=24*w*d+16*d*d
    J=k+48*v*(w-v)+24*(w-v)**2+24*w*d+8*d*d
    return v2,k2,w,t,J
if __name__=="__main__":
    v,k=mpf(1),mpf(16); prev=None;inc=None
    for m in range(0,41):
        a=end(v,k)
        s=step(v,k)
        th=(s[3]-v)/(s[2]-v)
        i2=a-prev if prev else None
        if m<12 or m%10==0: print(m,mp.nstr(a,14),'inc',mp.nstr(i2,8) if i2 else '', 'concave' if inc is None or i2<inc else 'NOTCONC','theta',mp.nstr(th,6),'h(m,0)',mp.nstr(a+sqrt(2),9))
        elif inc and i2>=inc: print('NOTCONC',m)
        if prev: inc=i2
        prev=a; v,k=s[0],s[1]
E
$PY -I work/half.py; grep -h "" runs/cellm.log | head -12; tail -8 runs/phi2.log

description:
Save key ideas, compute half-cell lengths, compare to earlier numerics
````

### TOOL RESULT  2026-12-27T12:25:14

````
/PYTHON/bin/python3
sys ok
Traceback (most recent call last):
  File "/WORK/PC-9010222/work/half.py", line 1, in <module>
    from mpmath import mp,mpf,findroot,sqrt
ModuleNotFoundError: No module named 'mpmath'
(1, 0) e=0.004230864 h=3.92096 r1=0.51008 r2=0.25504 [0.699]
(1, 1) e=0.001583043 h=5.01334 r1=0.39894 r2=0.39894 [0.7646 0.2354]
(2, 0) e=0.001770446 h=4.87505 r1=0.61538 r2=0.20513 [0.5622 0.7888]
(2, 1) e=0.0007883618 h=5.96786 r1=0.50269 r2=0.33513 [0.6424 0.8275 0.1978]
(2, 2) e=0.0004358304 h=6.92103 r1=0.43346 r2=0.43346 [0.6919 0.8516 0.3085 0.1488]
(3, 0) e=0.0009154097 h=5.74905 r1=0.69577 r2=0.17394 [0.4768 0.669  0.8361]
(3, 1) e=0.00061979 h=6.33780 r1=0.63113 r2=0.31557 [0.5254 0.6997 0.8514 0.1061]
(4, 0) e=0.0005379244 h=6.56628 r1=0.76147 r2=0.15229 [0.4175 0.5855 0.7318 0.8656]
(5, 0) e=0.0003521811 h=7.29976 r1=0.82195 r2=0.13699 [0.3755 0.5269 0.6564 0.7743 0.885 ]
(6, 0) e=0.0002426572 h=8.01220 r1=0.87367 r2=0.12481 [0.3325 0.4664 0.5878 0.6983 0.8016 0.8995]
(7, 0) e=0.000166197 h=8.80733 r1=0.90833 r2=0.11354 [0.3112 0.4367 0.5456 0.6451 0.7387 0.8273 0.9121]
full c=100 1.42860
  y [0.0238 0.     0.9762 0.     0.     0.     0.     0.    ] nu [0.3165 0.     0.9145 0.     0.     0.     0.     0.    ]
full c=1000 1.48254
  y [0.0116 0.     0.9884 0.     0.     0.     0.     0.    ] nu [0.53   0.     0.9413 0.     0.     0.     0.     0.    ]
full c=100000 1.53690
  y [0.0037 0.     0.9963 0.     0.     0.     0.     0.    ] nu [0.7648 0.     0.9706 0.     0.     0.     0.     0.    ]
full c=1e+08 1.57019
  y [0.001 0.    0.999 0.    0.    0.    0.    0.   ] nu [0.9183 0.     0.9898 0.     0.     0.     0.     0.    ]
````

### TOOL CALL Bash  2026-12-27T12:25:16

````
command:
cd /WORK/PC-9010222; time python3 -I work/half.py

description:
Compute half-cell lengths by recursion
````

### TOOL RESULT  2026-12-27T12:25:18

````
0 1.4142135623731 inc  concave theta 0.589101 h(m,0) 2.82842712
1 2.5064330864828 inc 1.0922195 concave theta 0.535744 h(m,0) 3.92064665
2 3.46018230547 inc 0.95374922 concave theta 0.522661 h(m,0) 4.87439587
3 4.3332997319792 inc 0.87311743 concave theta 0.516612 h(m,0) 5.74751329
4 5.1512934165904 inc 0.81799368 concave theta 0.513117 h(m,0) 6.56550698
5 5.9280777501034 inc 0.77678433 concave theta 0.510839 h(m,0) 7.34229131
6 6.6723031164235 inc 0.74422537 concave theta 0.509235 h(m,0) 8.08651668
7 7.3898192090607 inc 0.71751609 concave theta 0.508045 h(m,0) 8.80403277
8 8.0848205711053 inc 0.69500136 concave theta 0.507127 h(m,0) 9.49903413
9 8.7604477650684 inc 0.67562719 concave theta 0.506397 h(m,0) 10.1746613
10 9.4191316302369 inc 0.65868387 concave theta 0.505803 h(m,0) 10.8333452
11 10.062803886667 inc 0.64367226 concave theta 0.50531 h(m,0) 11.4770174
20 15.371861681917 inc 0.55626211 concave theta 0.503009 h(m,0) 16.7860752
30 20.621814678766 inc 0.50336558 concave theta 0.502031 h(m,0) 22.0360282
40 25.455073845802 inc 0.46877407 concave theta 0.501533 h(m,0) 26.8692874

real	0m1.120s
user	0m1.103s
sys	0m0.016s
````

## ASSISTANT  2026-12-27T12:25:30

The recursion matches the old grid numbers, so the half-cell structure holds. Next I'll check the reduced problem, the threshold and the reduction inequalities numerically.

### TOOL CALL Bash  2026-12-27T12:25:41

````
command:
cd /WORK/PC-9010222; cat > work/red.py <<'E'
import sys; sys.path.insert(0,'work')
import numpy as np, math
from half import end,step,mpf,mp
mp.dps=20
v,k=mpf(1),mpf(16); a=[]
for m in range(400):
    a.append(float(end(v,k))); s=step(v,k); v,k=s[0],s[1]
a=np.array(a); np.save('work/a.npy',a)
print('concave 400:',np.all(np.diff(a,2)<0), a[-1])
D=lambda x:x**4*(11*x**3+77*x*x+217*x+175)/210
Gx=lambda x:(D(x)/(1+x)**3)/(D(8.)/729)
G=lambda s:Gx(s*s-1)
C=(6*3**.5)**(1/3); K=2*512*C/(9*(2*D(8.))**(2/3)); k0=729*K/1024
ah=lambda mu:np.interp(mu,np.arange(400),a)
S=np.linspace(2**.5,3,801); q=np.concatenate([np.linspace(1,12,1101),np.geomspace(12,395,400)])
psi1=2**.5+ah(q-1)
SS=S[:,None];GG=G(SS)
def rho(c,S=S,q=q):
    SS=S[:,None];GG=G(SS); p1=2**.5+ah(q-1)
    def cost(r):
        tau=2*(3*k0*r)**.25*c**(-1/6)*(3-SS); r1=tau/p1; r2=q*r1
        n1=1-r1;n2=1-r2; ok=(n1>0)&(n2>0)
        with np.errstate(all='ignore'):
            v=np.where(ok,r**1.5*(n1**-1.5+GG*n2**-1.5),np.inf)
        return v
    lo,hi=1.,2**(2/3)
    for _ in range(45):
        m=(lo+hi)/2
        if cost(m).min()<=2: lo=m
        else: hi=m
    v=cost(lo+1e-12); i=np.unravel_index(v.argmin(),v.shape); return lo,S[i[0]]**2-1,q[i[1]]
qd=11.5  # placeholder
h=1e-5; Gs=(G(3+h)-G(3-h))/(2*h); kap=Gs*2**.5/3; cs=(3*k0)**1.5/kap**6
print('c*',cs, 'Kinf ratio',2**(2/3)*(1+G(2**.5))**(-2/3),'G(sqrt2)',G(2**.5))
for c in [cs*.99,cs*1.01,.01,.03,.1,.3,1,3,10,100,1e3,1e5,1e8,1e12]: print('%.6g'%c,rho(c))
# convexity of g
s=np.linspace(2**.5,10**.5,4001); g=G(s)**.4; print('min g2',np.diff(g,2).min()/(s[1]-s[0])**2)
# inequality B*
eps=(729/1000)/(512/729)-1; g9=G(10**.5)**.4
t=np.concatenate([np.geomspace(1e-9,1e-2,300),np.linspace(1e-2,1,500)])[:,None]; g1=np.linspace(g[0],1,400)[None,:]
lam=((1-t)/(1+eps*t))**.25; P=(t**.6*g9+(1-t)**.6*g1)**2.5; Gp=(lam*g1+1-lam)**2.5
lhs=P-(1+eps*t)**1.5*Gp; rhs=((1+eps*t)**1.5-1)*np.maximum(1,P)**.6
print('B* min ratio',(lhs/rhs).min(), np.unravel_index((lhs/rhs).argmin(),lhs.shape),'eps',eps,'g9',g9,'G9',g9**2.5)
# case C
sb=np.linspace(2**.5,3,2000); sp=3-(1+eps)**-.25*(10**.5-sb); m=sp>2**.5
print('C min', (G(sb[m])**.4/((1+eps)**.6*G(sp[m])**.4)).min())
E
python3 -I - <<'E'
import runpy,sys
sys.path.insert(0,'work')
runpy.run_path('work/red.py',run_name='x')
E

description:
Evaluate the reduced problem, threshold, and reduction inequalities
````

### TOOL RESULT  2026-12-27T12:26:12

````
concave 400: True 140.86108201428794
c* 0.00573307376025265 Kinf ratio 1.5864955212609702 G(sqrt2) 0.0008562834526100565
0.00567574 (1.0, np.float64(8.0), np.float64(1.0))
0.0057904 (1.0, np.float64(8.0), np.float64(1.0))
0.01 (1.0019653538440751, np.float64(7.705120822852928), np.float64(1.0))
0.03 (1.0160434262754963, np.float64(7.152720887206588), np.float64(1.0))
0.1 (1.048847252265829, np.float64(6.165772266200885), np.float64(2.0))
0.3 (1.0945041458314266, np.float64(5.361905658525073), np.float64(2.31))
1 (1.1602905895131919, np.float64(4.392038333336303), np.float64(3.0300000000000002))
3 (1.2289763695729283, np.float64(3.5444941774590175), np.float64(4.01))
10 (1.3075497364842863, np.float64(2.700419532900573), np.float64(5.69))
100 (1.443515087005911, np.float64(1.411715434724361), np.float64(11.6))
1000 (1.529749712031699, np.float64(1.0000000000000004), np.float64(30.09547529336374))
100000 (1.5775653658928628, np.float64(1.0000000000000004), np.float64(208.43691991998776))
1e+08 (1.585001755896601, np.float64(1.0000000000000004), np.float64(395.0))
1e+12 (1.5862004292161407, np.float64(1.0000000000000004), np.float64(395.0))
min g2 0.34196898557852806
B* min ratio 6.412644181039188 (np.int64(799), np.int64(0)) eps 0.03797070312500006 g9 1.1867042870080842 G9 1.534109213375031
C min 1.1704872479919377
````

### TOOL CALL Bash  2026-12-27T12:27:21

````
command:
cd /WORK/PC-9010222; cat >> notes.md <<'E'
# 13:0x UTC numerics OK (work/half.py, work/red.py): a(m)=1.41421,2.50643,3.46018,4.33330,5.15129,.. concave to m=400. c*=0.00573307, limit ratio 1.586496 (x1=1).
 Phi/K: c=.1:1.04885 1:1.16029 10:1.30755 100:1.44352 1e3:1.52975 1e5:1.57757. B* min lhs/rhs 6.4, C ok 1.17, g''>=0.34 on [sqrt2,sqrt10].
 No blocks needed: e_l=(1-kap)eps/W(p), cut left cell's right end where e_l f(u)=e_r. Finite construction: out/src/construct.py
E
cat > out/src/construct.py <<'E'
"""Explicit pair of nonnegative unit-yield fits for the critical regime (two plateaus plus transport)."""
import sys
from mpmath import mp, mpf, sqrt, findroot
mp.dps = 60
P = lambda x: x*(x+2)
W = lambda x: (1+x)**2
D = lambda x: x**4*(11*x**3+77*x**2+217*x+175)/210

def bis(f, lo, hi, n=210):
    """root of f with f(lo)>0>f(hi)"""
    for _ in range(n):
        m = (lo+hi)/2
        if f(m) > 0: lo = m
        else: hi = m
    return (lo+hi)/2

def halfcell(M):
    """pieces of f with f'''=48u: list of (v,kappa), knots (t,J)"""
    v, k, st, kn = mpf(1), mpf(16), [(mpf(1), mpf(16))], []
    for _ in range(M):
        q = lambda x: -1+k*(x-v)**2/2+8*v*(x-v)**3+2*(x-v)**4
        d2 = lambda w: bis(lambda d: 2-4*w*d**3-2*d**4, mpf(0), mpf(1), 200)
        def tang(w):
            r = w-v; d = d2(w); g = 24*w*d+8*d*d
            a = (-g-(k+48*v*r+24*r*r))/2; b = -(k*r+24*v*r*r+8*r**3); c = 1-q(w)
            return b*b-4*a*c, w-b/(2*a), d, g
        A = v+bis(lambda r: 2-(k*r*r/2+8*v*r**3+2*r**4), mpf(0), mpf(2))
        w = bis(lambda w: tang(w)[0], A, A+2, 190)
        _, t, d, g = tang(w)
        kn.append((t, k+48*v*(w-v)+24*(w-v)**2+g))
        v, k = w+d, 24*w*d+16*d*d
        st.append((v, k))
    return st, kn

class Half:
    def __init__(s, M):
        s.st, s.kn = halfcell(M)
        s.a = [v+bis(lambda r: 2-(k*r*r/2+8*v*r**3+2*r**4), mpf(0), mpf(2)) for v, k in s.st]
    def ev(s, m, u):
        """value, slope, curvature of the last piece of the half-cell with m knots"""
        v, k = s.st[m]; y = u-v
        return (-1+k*y*y/2+8*v*y**3+2*y**4, k*y+24*v*y*y+8*y**3, k+48*v*y+24*y*y)

def build(N, c, x1, n1, n2, mu, kap=mpf(1)/100, y8=None, H=None):
    N0 = N; eps = mpf(c)*mpf(N)**(-mpf(9)/2); C3 = 6*sqrt(mpf(3))
    nu = mpf(1)/10
    H = H or Half(int(mu)+2)
    pieces = []   # right to left: (left, right, S, F''(left+), F''(right-), interior [(x,Hatom)])
    def cap(p, q, S, J_q, F0, G0, F1, G1):
        """F with value/slope (F0,G0) at p and (F1,G1) at q, S constant, one interior knot"""
        l = q-p; Jp = J_q+S*l; T0 = (1+p)*S-3*Jp
        # F'''=12(T0+4S s): particular 2T0 s^3+2S s^4
        r0 = F1-F0-G0*l-2*T0*l**3-2*S*l**4
        r1 = (G1-G0-6*T0*l**2-8*S*l**3)*l
        # c0+c1/4=r0, 2c0+c1=r1 (scaled by l^2)
        c0 = 2*(r0-r1/4); c1 = 2*(r1-2*r0)
        c0 /= l*l; c1 /= l*l
        pieces.append((p, q, S, 2*c0, 2*c0+2*c1+12*T0*l+24*S*l*l, [((p+q)/2, -c1)]))
        return Jp
    def plateau(right, M, S, h, J):
        """M ripples and two caps, F=F'=0 at the outer ends"""
        q = right; p = q-nu*h; J0 = J
        T = lambda x: (1+x)*S-3*(J0+S*(right-x))
        J = cap(p, q, S, J, mpf(0), h*h*T(p), mpf(0), mpf(0))
        b = p; a = b-M*h
        # (9): F''(left+) = -6hT-3h^2T' +..., use exact second derivatives of the ripple at z=0 and z=1
        def ends(x0):
            t0, t1, dT = T(x0), T(x0+h), 4*S
            # F=2h^3 T B3 - 1.5 h^4 T' B4 ; second derivatives at z=0,1
            f2 = lambda t, z: (2*h**3*(2*h*dT*(3*z*z-3*z+mpf(1)/2)+t*(6*z-3))-mpf(3)/2*h**4*dT*(2-12*z+12*z*z))/h**2
            return f2(t0, 0), f2(t1, 1)
        inner = []
        for i in range(1, M):
            x = a+i*h; inner.append((x, -(ends(x)[0]-ends(x-h)[1])/2))
        pieces.append((a, b, S, ends(a)[0], ends(b-h)[1], inner))
        J = J+S*(b-a)
        J = cap(a-nu*h, a, S, J, mpf(0), mpf(0), mpf(0), h*h*T(a))
        return a-nu*h, J
    # plateau S>0 above 8
    M1 = int(n1*N)-8; s8 = y8/D(mpf(8)); L1 = mpf(0)
    for _ in range(60):
        Tm = (9+L1)*s8; h = (C3*(1-kap)*eps/W(8+L1)/Tm)**(mpf(1)/3); L1 = (M1+2*nu)*h
    x, J = plateau(8+L1, M1, s8, h, mpf(0))
    # transport
    a0 = H.a[0]; g0 = None; er = (1-kap)*eps/W(x); acc = mpf(0); ncell = 0; mul = nu
    first = True; prev = None; stop = mpf(x1)
    while True:
        p0 = x if first else None
        acc += mu; m = int(acc); acc -= m
        if first:
            p = x; el = er; uR = a0; ext = mul
        else:
            zr, lr, Sr, erp, mr = prev
            # left end of the right cell, moved left by yy
            fv = H.ev(mr, H.a[mr]); gr = erp/lr*fv[1]
            nom = zr-lr*H.a[mr]
            beta = Sr*4*lr*(H.a[mr]+a0)/(1+nom)
            gl = erp/lr*H.ev(0, a0)[1]
            yy = min((gl+gr)**2/(4*gr*mpf('1.5')*P(nom)*beta), lr/20)
            p = nom-yy; el = (1-kap)*eps/W(p)
            uR = bis(lambda u: erp/el-H.ev(0, u)[0], mpf(1), a0); ext = mpf(0)
            Jp = J+Sr*(x-p)
            J = Jp; x = p
        # solve for l: J = S((1+z)/3-(p-z)), S=el/l^4, p-z=l(uR+ext)
        fJ = lambda l: el/l**4*((1+x)/3-mpf(4)/3*l*(uR+ext))-J
        l = bis(fJ, mpf(1)/N/1000, (1+x)/(8*(uR+ext)))
        S = el/l**4; z = x-l*(uR+ext)
        if first:
            fe = H.ev(0, uR)
            J = cap(x-l*ext, x, S, J, el, el/l*fe[1], mpf(0), mpf(0)); x = x-l*ext
            first = False
        else:
            fl = H.ev(0, uR); Fr = H.ev(mr, (zr-p)/lr)
            # F-Fr = A0 (x-q)^2 on [p,q]
            dv = el*fl[0]-erp*Fr[0]; ds = el/l*fl[1]+erp/lr*Fr[1]
            tau = -2*dv/ds; A0 = dv/tau**2; q = p+tau
            Fq = erp/lr**2*H.ev(mr, (zr-q)/lr)[2]
            left = pieces.pop()              # trim the right cell to start at q
            pieces.append((q,)+left[1:3]+(Fq,)+left[4:])
            pieces.append((p, q, Sr, erp/lr**2*Fr[2]+2*A0, Fq+2*A0, []))
        fl = H.ev(0, uR); aL = H.a[m]
        kn = [(z-l*t, -el/l**2*Jm/2) for t, Jm in H.kn[:m]]
        lend = z-l*aL
        pieces.append((lend, x, S, el/l**2*H.ev(m, aL)[2], el/l**2*fl[2], kn))
        ncell += 1
        prev = (z, l, S, el, m)
        if lend < stop+l*(aL+a0+mu/2):
            # closing cap on the left
            J = J+S*(x-lend); q = lend; p = q-l*mul
            J = cap(p, q, S, J, mpf(0), mpf(0), el, -el/l*H.ev(m, aL)[1]); x = p
            break
        J = J+S*(x-lend); x = lend
    kJ = (1+x)**3*J; xt = x
    # plateau S<0
    M2 = int(n2*N)-8; e1 = (1-kap)*eps/W(x)
    def g(h):
        l = (M2+2*nu)*h; s = J/l
        return C3*e1-h**3*((1+x)*s+3*J)
    h = bis(g, mpf(0)+mpf(10)**-20, mpf(1))
    l2 = (M2+2*nu)*h; s1 = J/l2
    if x-l2 < 1: raise ValueError('plateau leaves [1,12]')
    x, J = plateau(x, M2, -s1, h, J)
    # atoms
    at = {}
    def add(x, HH, B):
        a, b = at.get(x, (mpf(0), mpf(0))); at[x] = (a+HH, b+B)
    prevp = None
    for pc in pieces:
        p, q, S, fl, fr, inn = pc
        if prevp is None: add(q, fr/2, S)
        else: add(q, -(prevp[3]-fr)/2, S-prevp[2])
        for (xx, HH) in inn: add(xx, HH, mpf(0))
        prevp = pc
    add(prevp[0], -prevp[3]/2, -prevp[2])
    atoms = sorted((x, h-P(x)*b, b) for x, (h, b) in at.items())
    return atoms, dict(eps=eps, cells=ncell, k=kJ, xt=xt, s1=s1, J_end=J, M1=M1, M2=M2, l1=L1, l2=l2)

def dA(z): return z**3*(z*z+5*z+10)/30
def dB(z): return D(z)-P(z)*dA(z)

def finish(atoms, eps, kap):
    """compensate the signed yield above 8 and top up at 12; returns {x: (a1,b1,a2,b2)} and shared top-up"""
    mis = sum(a*dA(x)+b*dB(x) for x, a, b in atoms)
    lo, hi, r = mpf('8.6'), mpf('11.9'), mpf('0.4')
    def bump(A):
        c = 2*A/r**2
        # F''=2c,-2c on the first ramp, mirrored on the second. H=-jump/2
        return [(lo, -c), (lo+r/2, 2*c), (lo+r, -c), (hi-r, c*1), (hi-r/2, -2*c), (hi, c)]
    def b2(A):
        c = 2*A/r**2
        return [(lo, -c), (lo+r/2, 2*c), (lo+r, -c), (hi-r, c), (hi-r/2, -2*c), (hi, c)]
    unit = [(lo, -2/r**2), (lo+r/2, 4/r**2), (lo+r, -2/r**2), (hi-r, 2/r**2), (hi-r/2, -4/r**2), (hi, 2/r**2)]
    y = sum(h*dA(x) for x, h in unit)
    return mis, y, unit
E
echo ok

description:
Write the finite construction program and update notes
````

### TOOL RESULT  2026-12-27T12:27:21

````
ok
````

### TOOL CALL Bash  2026-12-27T12:27:42

````
command:
cd /WORK/PC-9010222; python3 -I - <<'E'
p='out/src/construct.py'; s=open(p).read()
i=s.index('def finish(')
s=s[:i]+'''def finish(atoms):
    """add an allowed bump above 8 that makes the signed yield zero, then split by sign and top up at 12"""
    mis = sum(a*dA(x)+b*dB(x) for x, a, b in atoms)
    lo, hi, r = mpf('8.6'), mpf('11.9'), mpf('0.4')
    u = 2/r**2
    unit = [(lo, -u), (lo+r/2, 2*u), (lo+r, -u), (hi-r, u), (hi-r/2, -2*u), (hi, u)]
    amp = -mis/sum(h*dA(x) for x, h in unit)
    d = {}
    for x, a, b in atoms+[(x, amp*h, mpf(0)) for x, h in unit]:
        a0, b0 = d.get(x, (mpf(0), mpf(0))); d[x] = (a0+a, b0+b)
    sg = sorted((x, a, b) for x, (a, b) in d.items())
    y1 = sum(max(a, 0)*dA(x)+max(b, 0)*dB(x) for x, a, b in sg)
    n1 = sum(1 for x, a, b in sg if a > 0 or b > 0)+1
    n2 = sum(1 for x, a, b in sg if a < 0 or b < 0)+1
    return sg, amp, y1, n1, n2

def measure(sg, per=6):
    """sup|E-E~| on a grid and Y-Y~, straight from the defining formulas (signed atoms)"""
    # E/W = sum_{z>=x} (z-x)^2 (a + (P(x)+(z-x)^2) b)
    M = [mpf(0)]*8; sup = mpf(0); where = None
    xs = [mpf(0)]+[x for x, _, _ in sg]
    for i in range(len(sg), 0, -1):
        z, a, b = sg[i-1]
        M[0] += a; M[1] += a*z; M[2] += a*z*z
        zz = mpf(1)
        for j in range(5): M[3+j] += b*zz; zz *= z
        l, r = xs[i-1], xs[i]
        n = per if l > 0 else 40
        for t in range(n):
            x = l+(r-l)*(mpf(t)+mpf(1)/2)/n
            sA = M[2]-2*x*M[1]+x*x*M[0]
            b2 = M[5]-2*x*M[4]+x*x*M[3]
            b4 = M[7]-4*x*M[6]+6*x*x*M[5]-4*x**3*M[4]+x**4*M[3]
            e = abs(W(x)*(sA+P(x)*b2+b4))
            if e > sup: sup, where = e, x
    # Gauss-Legendre with 5 nodes is exact for degree 9
    from mpmath import legendre, polyroots, taylor
    nodes = [mpf(0), sqrt(5-2*sqrt(mpf(10)/7))/3, sqrt(5+2*sqrt(mpf(10)/7))/3]
    wt = [mpf(128)/225, (322+13*sqrt(mpf(70)))/900, (322-13*sqrt(mpf(70)))/900]
    pts = [(nodes[0], wt[0])]+[(s*nodes[i], wt[i]) for i in (1, 2) for s in (1, -1)]
    Y = mpf(0)
    for z, a, b in sg:
        if z <= 8: continue
        hi = min(z, mpf(9))
        for u, w in pts:
            y = (8+hi)/2+(hi-8)/2*u; x = z-y
            Y += (hi-8)/2*w*y*y*W(x)*(a+(P(x)+y*y)*b)
    return sup, where, Y

if __name__ == "__main__":
    N, c, x1, n1, n2, mu, y8 = int(sys.argv[1]), *[mpf(v) for v in sys.argv[2:8]]
    at, info = build(N, c, x1, n1, n2, mu, y8=y8)
    sg, amp, y1, k1, k2 = finish(at)
    sup, where, Y = measure(sg)
    n = max(k1, k2); ceff = sup*mpf(n)**(mpf(9)/2)
    f = lambda v: mp.nstr(v, 7)
    print('N', N, 'lists', k1, k2, 'cells', info['cells'], 'sup/eps', f(sup/info['eps']), 'at', f(where), 'yield', f(y1),
          'xt', f(info['xt']), 'amp*W/eps', f(amp*W(mpf('11.9'))/info['eps']), 'ceff', f(ceff), 'ratio/K', f(abs(Y)/(sup**(mpf(1)/3)*n)/mpf('0.0401402544')))
'''
open(p,'w').write(s)
E
cat > work/par.py <<'E'
# optimal parameters at c
import sys,numpy as np
from scipy.optimize import brentq
a=np.load('work/a.npy')
D=lambda x:x**4*(11*x**3+77*x*x+217*x+175)/210
G=lambda s:(D(s*s-1)/s**6)/(D(8.)/729)
C=(6*3**.5)**(1/3); K=2*512*C/(9*(2*D(8.))**(2/3)); k0=729*K/1024
c=float(sys.argv[1]); S=np.linspace(2**.5,3,801)[:,None]; q=np.linspace(1,40,3901)[None]
p1=2**.5+np.interp(q-1,np.arange(400),a); lo,hi=1.,1.5874
def cost(r):
    r1=2*(3*k0*r)**.25*c**(-1/6)*(3-S)/p1; n1=1-r1;n2=1-q*r1
    with np.errstate(all='ignore'): return np.where((n1>0)&(n2>0),r**1.5*(n1**-1.5+G(S)*n2**-1.5),9e9),n1,n2
for _ in range(40):
    m=(lo+hi)/2
    if cost(m)[0].min()<=2: lo=m
    else: hi=m
v,n1,n2=cost(lo+1e-9); i=np.unravel_index(v.argmin(),v.shape)
g=G(S[i[0],0]); y8=n1[i]**-1.5/(n1[i]**-1.5+g*n2[i]**-1.5)
print(lo,'x1',S[i[0],0]**2-1,'n1',n1[i],'n2',n2[i],'mu',q[0,i[1]]-1,'y8',y8)
E
for c in 1 10 100; do python3 -I work/par.py $c & done; wait
(time timeout 100 python3 -I out/src/construct.py 100 10 2.7 0.62 0.5 2 0.8) 2>&1 | tail -12

description:
Finish the construction script, get optimal parameters, run a small case
````

### TOOL RESULT  2026-12-27T12:27:48

````
1.4435150870057436 x1 1.411715434724361 n1 0.9289872352568537 n2 0.17625192897950248 mu 10.6 y8 0.9684726828687225
1.3075497364839848 x1 2.700419532900573 n1 0.880500718433513 n2 0.3200490878866886 mu 4.69 y8 0.9048211812572883
1.1602905895131546 x1 4.392038333336303 n1 0.8446231087473811 n2 0.5292080195045648 mu 2.0300000000000002 y8 0.8050553120277079
[1]   Done                    python3 -I work/par.py $c
[2]-  Done                    python3 -I work/par.py $c
[3]+  Done                    python3 -I work/par.py $c
N 100 lists 80 96 cells 14 sup/eps 1.07088 at 7.992141 yield 2.337433 xt 2.804228 amp*W/eps 0.07704715 ceff 8.911717 ratio/K 0.2941068

real	0m2.045s
user	0m2.015s
sys	0m0.028s
````

### TOOL CALL Bash  2026-12-27T12:27:51

````
command:
cd /WORK/PC-9010222; for N in 300 1000 3000 10000; do (/usr/bin/time -f %es timeout 110 python3 -I out/src/construct.py $N 10 2.7 0.8805 0.32 4.69 0.8) > runs/cons_$N.log 2>&1 & done; wait; tail -n 3 runs/cons_*.log

description:
Run the finite construction at four sizes in parallel
````

### TOOL RESULT  2026-12-27T12:28:14

````
[1]   Done                    ( /usr/bin/time -f %es timeout 110 python3 -I out/src/construct.py $N 10 2.7 0.8805 0.32 4.69 0.8 ) > runs/cons_$N.log 2>&1
[2]   Done                    ( /usr/bin/time -f %es timeout 110 python3 -I out/src/construct.py $N 10 2.7 0.8805 0.32 4.69 0.8 ) > runs/cons_$N.log 2>&1
[3]-  Done                    ( /usr/bin/time -f %es timeout 110 python3 -I out/src/construct.py $N 10 2.7 0.8805 0.32 4.69 0.8 ) > runs/cons_$N.log 2>&1
[4]+  Done                    ( /usr/bin/time -f %es timeout 110 python3 -I out/src/construct.py $N 10 2.7 0.8805 0.32 4.69 0.8 ) > runs/cons_$N.log 2>&1
==> runs/cons_1000.log <==
N 1000 lists 997 966 cells 113 sup/eps 1.155798 at 2.738889 yield 1.543991 xt 2.73848 amp*W/eps 0.05569733 ceff 11.40277 ratio/K 1.035348
4.70s

==> runs/cons_10000.log <==
N 10000 lists 9971 9815 cells 1162 sup/eps 1.174855 at 2.702701 yield 1.078621 xt 2.702661 amp*W/eps 0.05645461 ceff 11.59601 ratio/K 1.103444
22.92s

==> runs/cons_300.log <==
N 300 lists 300 282 cells 32 sup/eps 1.112104 at 2.863588 yield 2.179985 xt 2.862143 amp*W/eps 0.05354221 ceff 11.12104 ratio/K 0.5180184
3.27s

==> runs/cons_3000.log <==
N 3000 lists 2990 2927 cells 345 sup/eps 1.182828 at 2.714663 yield 1.249637 xt 2.71453 amp*W/eps 0.05620849 ceff 11.65189 ratio/K 1.072228
8.73s
````

## ASSISTANT  2026-12-27T12:29:49

The construction behaves as predicted: yield excess falls and the ratio rises with N. I'll run larger N in the background and write the verifier at the same time.

### TOOL CALL Bash  2026-12-27T12:30:02

````
command:
cd /WORK/PC-9010222; date -u; cat >> notes.md <<'E'
# finite construction works (runs/cons_*.log): c=10 ratio/K .52(N=300) 1.035(1e3) 1.07(3e3) 1.10(1e4) but yield 1.08 at 1e4 (O(N^-1/2) excess, D(8+l)); lower y8 to get yield<=1.
# Proof tricks: n1/n2<=max(1,P/Q)^{2/5} at minimiser (psi symmetric concave). Case B t<=.01 by hand, rest by boxes. c*: near s=3 exact polynomial
 1-G<=(1+G)(x/2+5x^2/24), x=G'(3)(3-s), valid while G>=B0/A0 (=.629); below that box search in (s,q=r2/r1).
 piece bound: mid*d^3<=4 => a(m)-a(M)<=(m-M)(4/v_M)^{1/3}, a(m)<(m+1)sqrt2.
E
sed -i 's/        p = q-l\*mul$/        p = q-l*mul/; s/q = lend; p = q-l\*mul/q = lend; p = q-l*mul\/4/' out/src/construct.py
for a in "3000 0.60" "10000 0.72" "40000 0.80"; do set -- $a; (setsid nohup timeout 900 python3 -I out/src/construct.py $1 10 2.7 0.8805 0.32 4.69 $2 > runs/consb_$1.log 2>&1 &) ; done
cat > work/ivtest.py <<'E'
# enclosures of half-cell data
from mpmath import mp, iv, mpf
import time
mp.dps=60; iv.dps=60
def lohi(I): return mpf(I.a), mpf(I.b)
def mk(a,b): return iv.mpf([a,b])
def dec_root(f, x, r):
    """f decreasing in x with interval data: return [x-r', x+r'] with f(lo)>0>f(hi)"""
    while True:
        if f(iv.mpf(x-r)).a>0 and f(iv.mpf(x+r)).b<0: return mk(x-r,x+r), r
        r*=2
def newton(f, x):
    from mpmath import findroot
    return findroot(f,x)
def run(M):
    v=iv.mpf(1);k=iv.mpf(16);out=[];r0=mpf(10)**-52
    for m in range(M+1):
        vm,km=mpf(v.mid),mpf(k.mid)
        e0=newton(lambda r:2-(km*r*r/2+8*vm*r**3+2*r**4), (mpf(1)/(4*vm))**(mpf(1)/3)*.9)
        E,_=dec_root(lambda r:2-(k*r*r/2+8*v*r**3+2*r**4), e0, r0)
        out.append((v+E,v,k))
        def dd(w): return newton(lambda d:2-4*w*d**3-2*d**4,(1/(2*w))**(mpf(1)/3)*.95)
        def coef(w,v,k,d):
            r=w-v; g=24*w*d+8*d*d
            return (g+k+48*v*r+24*r*r)/2, k*r+24*v*r*r+8*r**3, k*r*r/2+8*v*r**3+2*r**4-2
        # r-q = -(al y^2 + be y + ga), y=x-w. disc=be^2-4 al ga
        def disc(w):
            al,be,ga=coef(w,vm,km,dd(w)); return be*be-4*al*ga
        w0=newton(disc,(vm+e0+(mpf(1)/vm)**(mpf(1)/3)*mpf('.1'))) if m else newton(disc,mpf('1.6'))
        rr=r0
        while True:
            ok=True
            for sg in (-1,1):
                w=w0+sg*rr; D,_=dec_root(lambda d:2-4*iv.mpf(w)*d**3-2*d**4, dd(w), r0)
                al,be,ga=coef(iv.mpf(w),v,k,D); q=be*be-4*al*ga
                ok=ok and ((q.a>0) if sg<0 else (q.b<0))
            if ok: break
            rr*=2
            if rr>1e-3: raise ValueError(m)
        w=mk(w0-rr,w0+rr); D,_=dec_root(lambda d:2-4*w*d**3-2*d**4, dd(w0), r0)
        al,be,ga=coef(w,v,k,D); y=-be/(2*al); t=w+y
        assert t.a>v.b and t.b<w.a and al.a>0
        out[-1]+= (t,w,2*al)
        v=w+D; k=24*w*D+16*D*D
    return out
if __name__=="__main__":
    t0=time.time(); o=run(130)
    for m in (0,1,2,5,20,60,130): print(m,mp.nstr(o[m][0].mid,18),mp.nstr(mpf(o[m][0].delta),3))
    print(time.time()-t0)
E
timeout 100 python3 -I work/ivtest.py

description:
Start larger background runs and test interval enclosures of half-cells
````

### TOOL RESULT  2026-12-27T12:30:07

````
Exit code 1
Sun Dec 27 12:30:02 UTC 2026
Traceback (most recent call last):
  File "/WORK/PC-9010222/work/ivtest.py", line 47, in <module>
    t0=time.time(); o=run(130)
                      ^^^^^^^^
  File "/WORK/PC-9010222/work/ivtest.py", line 39, in run
    if rr>1e-3: raise ValueError(m)
                ^^^^^^^^^^^^^^^^^^^
ValueError: 54
````

### TOOL CALL Bash  2026-12-27T12:30:11

````
command:
cd /WORK/PC-9010222; sed -i 's/mp.dps=60; iv.dps=60/mp.dps=160; iv.dps=160/; s/\*\*-52/**-145/' work/ivtest.py; timeout 100 python3 -I work/ivtest.py; tail -n 2 runs/consb_*.log

description:
Retry the interval enclosures with higher precision
````

### TOOL RESULT  2026-12-27T12:30:41

````
0 [1.41421356237309504880168872420969807856967187537694807317667973799073247846210703885038753432764157273501384623091229702492483605585073721264412149709993583141321797, 1.41421356237309504880168872420969807856967187537694807317667973799073247846210703885038753432764157273501384623091229702492483605585073721264412149709993583141321797] 2.0e-145
1 [2.50643308648283391215309194052423467250142921023089601133178547305510758957290569664227281135742364528479420349290993033630175603683627325680663106655904618334312925, 2.50643308648283391215309194052423467250142921023089601133178547305510758957290569664227281135742364528479420349290993033630175603683627325680663106655904618334312925] 6.0e-145
2 [3.46018230547003914169647667617095421913393251425305619911571175459197857953759716555995605476605649911435262788682908714467654113765007285990233837252024684791143691, 3.46018230547003914169647667617095421913393251425305619911571175459197857953759716555995605476605649911435262788682908714467654113765007285990233837252024684791143691] 3.6e-144
5 [5.92807775010341878292462834928843336443302060176623176909212663089127755556375341521789120672048284440192593931171971835346736199506412100367520137527873810649966142, 5.92807775010341878292462834928843336443302060176623176909212663089127755556375341521789120672048284440192593931171971835346736199506412100367520137527873810649966142] 1.74e-141
20 [15.3718616819170768228887637023830392301143614539237613623213062608561987504690815631638838593833675726921588241206365288765612708626822086981886642739024708209406203, 15.3718616819170768228887637023830392301143614539237613623213062608561987504690815631638838593833675726921588241206365288765612708626822086981886642739024708209406203] 5.85e-128
60 [34.3218692754359978063446691184163295818952549352505900527309282466978627234047413506401763948986002366376991654173857920705168662846084969988483639703320876280001794, 34.3218692754359978063446691184163295818952549352505900527309282466978627234047413506401763948986002366376991654173857920705168662846084969988483639703320876280001794] 7.72e-92
130 [60.9468171666641879868466453310311279169905108012204001973795108534920575175709491371811533141008241857690858687299179720576398255884579471130167067883697828067281734, 60.9468171666641879868466453310311279169905108012204001973795108534920575175709491371811533141008241857690858687299179720576398255884579471130167067883697828067281734] 1.27e-28
29.892207860946655
==> runs/consb_10000.log <==
N 10000 lists 9950 9696 cells 1141 sup/eps 1.072736 at 7.99993 yield 0.97737 xt 2.704145 amp*W/eps 0.05644805 ceff 10.4881 ratio/K 1.061313

==> runs/consb_3000.log <==
N 3000 lists 2974 2836 cells 329 sup/eps 1.072695 at 7.999759 yield 0.9662412 xt 2.707039 amp*W/eps 0.05632379 ceff 10.3149 ratio/K 0.9145104

==> runs/consb_40000.log <==
````

## ASSISTANT  2026-12-27T12:31:12

The enclosures are tight, and exact-data fits with yield below 1 already give 1.061 K at N = 10000. Now I'll write the verifier, with each claim runnable on its own so I can run them in parallel.

### TOOL CALL Bash  2026-12-27T12:32:36

````
command:
cd /WORK/PC-9010222; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the critical limit Phi(c) of the finite-branch conversion problem.
Run:  python3 -I verify.py          (all claims, one core)
      python3 -I verify.py 2 5      (only the listed claims)
Exact rationals, multiprecision intervals (mpmath.iv) and outward-rounded float intervals are used for every
inequality that enters the proof."""
import sys, os, json, time, random
from fractions import Fraction as Fr
import numpy as np
from mpmath import mp, iv, mpf, findroot
HERE = os.path.dirname(os.path.abspath(__file__))
mp.dps = 160; iv.dps = 160

# ---------------------------------------------------------------- exact polynomials (lists of Fractions)
def pad(p, q): n = max(len(p), len(q)); return p+[Fr(0)]*(n-len(p)), q+[Fr(0)]*(n-len(q))
def add(p, q): p, q = pad(p, q); return [a+b for a, b in zip(p, q)]
def scl(c, p): return [Fr(c)*a for a in p]
def mul(p, q):
    r = [Fr(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i+j] += a*b
    return r
def der(p): return [i*a for i, a in enumerate(p)][1:] or [Fr(0)]
def integ(p): return [Fr(0)]+[a/(i+1) for i, a in enumerate(p)]
def ev(p, x):
    r = Fr(0)
    for a in reversed(p): r = r*x+a
    return r
def power(p, n):
    r = [Fr(1)]
    for _ in range(n): r = mul(r, p)
    return r
def compose(p, q):
    r = [Fr(0)]
    for a in reversed(p): r = add(mul(r, q), [a])
    return r
def bern(p, l, r):
    """Bernstein coefficients of p on [l,r]: their range encloses the range of p"""
    q = compose(p, [Fr(l), Fr(r)-Fr(l)]); n = len(q)-1
    from math import comb
    return [sum(Fr(comb(i, j), comb(n, j))*q[j] for j in range(i+1)) for i in range(n+1)]
def positive(p, l, r, depth=0):
    b = bern(p, l, r)
    if min(b) > 0: return True
    if depth > 14 or b[0] <= 0 or b[-1] <= 0: return False
    m = (Fr(l)+Fr(r))/2
    return positive(p, l, m, depth+1) and positive(p, m, r, depth+1)

F = lambda *a: [Fr(x) for x in a]
Dpoly = scl(Fr(1, 210), mul(power(F(0, 1), 4), F(175, 217, 77, 11)))     # D(x)
Wp = F(1, 2, 1); Pp = F(0, 2, 1)

# ---------------------------------------------------------------- outward-rounded float intervals (numpy)
class I:
    """interval arrays. Every operation is widened by 2e-15 relative plus 1e-300, more than its rounding error"""
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = np.asarray(lo if hi is None else hi, float)
    @staticmethod
    def out(lo, hi):
        return I(lo-np.abs(lo)*2e-15-1e-300, hi+np.abs(hi)*2e-15+1e-300)
    @staticmethod
    def c(o): return o if isinstance(o, I) else I.out(np.asarray(o, float), np.asarray(o, float))
    def __add__(s, o): o = I.c(o); return I.out(s.lo+o.lo, s.hi+o.hi)
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): return s+(-I.c(o))
    def __rsub__(s, o): return I.c(o)+(-s)
    def __mul__(s, o):
        o = I.c(o); a = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]
        return I.out(np.minimum.reduce(a), np.maximum.reduce(a))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = I.c(o); assert np.all(o.lo > 0); return s*I.out(1/o.hi, 1/o.lo)
    def pw(s, e):
        """real power of a nonnegative interval, e a float exponent that is exact or whose error is below 1e-16"""
        assert np.all(s.lo >= 0)
        with np.errstate(divide='ignore'):
            a, b = s.lo**e, s.hi**e
        lo, hi = (a, b) if e > 0 else (b, a)
        return I(lo*(1-1e-13), hi*(1+1e-13))
def ivf(x):
    """float interval that contains an mpmath interval or number"""
    a, b = (mpf(x.a), mpf(x.b)) if hasattr(x, 'a') else (mpf(x), mpf(x))
    return I(np.nextafter(float(a), -np.inf), np.nextafter(float(b), np.inf))

def Gfl(s):
    """G(s)=[D(x)/(1+x)^3]/[D(8)/729], x=s^2-1, for s inside [sqrt2,sqrt10]. All coefficients positive in x."""
    x = s*s-1.0
    d = x*x*x*x*(x*(x*(11.0*x+77.0)+217.0)+175.0)
    g = d/((s*s)*(s*s)*(s*s))
    return g*(729.0/(8**4*(11*512+77*64+217*8+175.0)))
SQ2 = ivf(iv.sqrt(2))

# ---------------------------------------------------------------- half-cells
def mk(a, b): return iv.mpf([a, b])
def bracket(f, x, r):
    """zero of a decreasing function with interval data"""
    while True:
        if f(iv.mpf(x-r)).a > 0 and f(iv.mpf(x+r)).b < 0: return mk(x-r, x+r)
        r *= 2
        if r > 1e-3: raise ValueError('no bracket')
def halfcells(M):
    """enclosures (a(m), v_m, kappa_m, t_{m+1}, w_{m+1}, J_{m+1}) for m=0..M"""
    v, k, out, r0 = iv.mpf(1), iv.mpf(16), [], mpf(10)**-145
    third = mpf(1)/3
    dd = lambda w: findroot(lambda d: 2-4*w*d**3-2*d**4, (1/(2*w))**third*mpf('.95'))
    def coef(w, v, k, d):
        r = w-v; g = 24*w*d+8*d*d
        return (g+k+48*v*r+24*r*r)/2, k*r+24*v*r*r+8*r**3, k*r*r/2+8*v*r**3+2*r**4-2
    for m in range(M+1):
        vm, km = mpf(v.mid), mpf(k.mid)
        e0 = findroot(lambda r: 2-(km*r*r/2+8*vm*r**3+2*r**4), (1/(4*vm))**third*mpf('.9'))
        E = bracket(lambda r: 2-(k*r*r/2+8*v*r**3+2*r**4), e0, r0)
        def disc(w):
            al, be, ga = coef(w, vm, km, dd(w)); return be*be-4*al*ga
        w0 = findroot(disc, vm+e0+(1/vm)**third*mpf('.1') if m else mpf('1.6'))
        rr = r0
        while True:
            ok = True
            for sg in (-1, 1):
                w = w0+sg*rr
                d = bracket(lambda d: 2-4*iv.mpf(w)*d**3-2*d**4, dd(w), r0)
                al, be, ga = coef(iv.mpf(w), v, k, d); q = be*be-4*al*ga
                ok = ok and ((q.a > 0) if sg < 0 else (q.b < 0))
            if ok: break
            rr *= 2
            if rr > 1e-3: raise ValueError('tangency not bracketed')
        w = mk(w0-rr, w0+rr); d = bracket(lambda d: 2-4*w*d**3-2*d**4, dd(w0), r0)
        al, be, ga = coef(w, v, k, d); t = w-be/(2*al)
        if not (t.a > v.b and t.b < w.a and al.a > 0): raise ValueError('knot outside the rise')
        out.append((v+E, v, k, t, w, 2*al))
        v = w+d; k = 24*w*d+16*d*d
    return out
_H = {}
def HC(M):
    if not any(k >= M for k in _H): _H[M] = halfcells(M)
    return _H[max(_H)][:M+1]

# ---------------------------------------------------------------- claims
def claim1():
    """polynomial identities and the plateau functional"""
    ok = True; rnd = random.Random(1)
    # kernels as polynomials in x for fixed rational z
    dA = lambda z: ev(integ(mul(Wp, power(F(z, -1), 2))), Fr(z))
    dB = lambda z: ev(integ(mul(Wp, mul(power(F(z, -1), 2), add(Pp, power(F(z, -1), 2))))), Fr(z))
    for z in range(1, 13):     # both sides are polynomials of degree at most 7 in z
        ok &= dB(z)+z*(z+2)*dA(z) == ev(Dpoly, Fr(z))
    for z in (Fr(rnd.randint(8, 96), 8) for _ in range(30)):
        # unit B atom at z: s^2(P(x)+s^2) = s^2 P(z) - 6 int_x^z (t-x)^2 (z+1-4(z-t)) dt
        for x in (Fr(rnd.randint(0, 8), 8)*z for _ in range(4)):
            s = z-x
            rhs = s*s*z*(z+2)-6*ev(integ(mul(power(F(0, 1), 2), F(x+z+1-4*z+x*0+3*x, 4))), s) if False else \
                s*s*z*(z+2)-6*ev(integ(mul(power(F(0, 1), 2), F(1-3*z+4*x, 4))), s)
            ok &= s*s*(x*(x+2)+s*s) == rhs
        # antineutrino density of a unit B atom with its compensating density: d/dy(2 y^3 J)+rest zero
        for y in (Fr(rnd.randint(0, 8), 8)*z for _ in range(4)):
            s = z-y; wt = lambda a: (1+a)**2
            direct = y*y*wt(s)*(s*(s+2)+y*y-z*(z+2))
            comp = 6*y*y*ev(integ(mul(Wp, F(y+s+1-4*s, 4))), s)
            ok &= direct+comp == -2*y**3+6*y*y*s      # S=1, J=s
    # functional a=(1-1/sqrt3)/2 : kills quadratics, 1/(6 sqrt3) on x^3
    r3 = iv.sqrt(3); a = (1-1/r3)/2
    val = lambda n: a**n-(1-a)**n+(1-(1 if n == 0 else 0))/r3
    ok &= all(abs(mpf(val(n).mid)) < 1e-150 and 0 in val(n) for n in (0, 1, 2))
    ok &= abs(mpf((val(3)-1/(6*r3)).mid)) < 1e-150
    # negative control: a wrong D must fail
    bad = add(Dpoly, F(0, 0, 0, 0, Fr(1, 210)))
    neg = all(dB(z)+z*(z+2)*dA(z) == ev(bad, Fr(z)) for z in range(1, 13))
    return ok and not neg, 'spectral identities exact, control with altered D rejected: %s' % (not neg)

MH, Q0 = 110, 50
def table_ok():
    h = HC(MH); ok = True
    inc = [h[m+1][0]-h[m][0] for m in range(MH)]
    ok &= all((inc[m]-inc[m+1]).a > 0 for m in range(MH-1))
    delta = (4/h[MH][1])**(iv.mpf(1)/3)          # piece length bound beyond the last tabulated half-cell
    ok &= (inc[Q0]-delta).a > 0
    return ok, h, inc

def claim2():
    ok, h, inc = table_ok()
    names = ' '.join('a(%d)=%s' % (m, mp.nstr(mpf(h[m][0].mid), 10)) for m in range(6))
    ok &= (h[0][0]-iv.sqrt(2)).a > -1e-140 and max(mpf(x[0].delta) for x in h) < 1e-30
    # sign-change lemma on random competitors: f* - g has at most 2m+3 sign changes, f* alternates 5+2m times
    rnd = np.random.default_rng(3); worst = -9
    fl = [[float(mpf(q.mid)) for q in x] for x in h[:4]]
    def half(m, u):
        y = 2*u**4-4*u**2+1
        for i in range(m): y = y-fl[i][5]/2*np.maximum(u-fl[i][3], 0)**2
        return y
    for m1 in range(4):
        for m2 in range(4):
            L, R = -fl[m2][0], fl[m1][0]; u = np.linspace(L, R, 20001)
            fs = np.where(u >= 0, half(m1, np.abs(u)), half(m2, np.abs(u)))
            # alternation of f*
            ext = [-1]+[1]*0
            pts = sorted([-fl[i][1] for i in range(m2+1)]+[-fl[i][4] for i in range(m2)]+[0.]+[fl[i][1] for i in range(m1+1)]
                         +[fl[i][4] for i in range(m1)]+[L, R])
            va = np.array([half(m1, p) if p >= 0 else half(m2, -p) for p in pts])
            ok &= len(pts) == 5+2*(m1+m2) and np.allclose(va, [(-1)**i for i in range(len(pts))], atol=1e-9)
            ok &= np.max(np.abs(fs)) < 1+1e-9
            for _ in range(150):
                shift = rnd.normal()*0.7; m = m1+m2
                g = 2*(u-shift)**4+np.polyval(rnd.normal(size=3)*[3, 3, 1], u)
                for _ in range(m1): g = g-abs(rnd.normal())*20*np.maximum(u-rnd.uniform(L, R), 0)**2
                for _ in range(m2): g = g+abs(rnd.normal())*20*np.maximum(u-rnd.uniform(L, R), 0)**2
                d = np.sign(fs-g); d = d[d != 0]; worst = max(worst, int(np.sum(d[1:] != d[:-1]))-(2*m+3))
    ok &= worst <= 0
    # negative control: a(1) must not be compatible with 2.51
    neg = (h[1][0]-iv.mpf('2.51')).a <= 0 <= (h[1][0]-iv.mpf('2.51')).b
    return ok and not neg, names+', increments decrease up to m=%d, control a(1)=2.51 rejected: %s' % (MH, not neg)

EPS = Fr(729, 1000)/Fr(512, 729)-1
def gconvex():
    X = F(0, 1); Y = F(-1, 1)
    N = mul(power(Y, 4), compose(F(175, 217, 77, 11), Y)); N1 = der(N); N2 = der(N1)
    # G=N/X^3 with X=s^2. Condition G G'' - (3/5) G'^2 > 0 multiplied by X^7
    GX = add(mul(N1, X), scl(-3, N))                                   # G_X X^4
    GXX = add(add(mul(N2, power(X, 2)), scl(-6, mul(N1, X))), scl(12, N))  # G_XX X^5
    lhs = add(mul(N, add(scl(2, GX), scl(4, GXX))), scl(Fr(-12, 5), power(GX, 2)))
    return positive(lhs, Fr(2), Fr(10)) and positive(GX, Fr(2), Fr(10))

def claim3():
    ok = gconvex()
    e = float(EPS); G9 = Gfl(ivf(iv.sqrt(10))); g9 = G9.pw(.4); gmin = Gfl(SQ2).pw(.4)
    G2 = Gfl(SQ2)
    # case B on boxes t in [0.01,1], g1 in [gmin,1]
    def caseB(g9lo, nt=1500, ng=500):
        t = np.linspace(.01, 1, nt+1); g = np.linspace(float(gmin.lo)*(1-1e-12), 1, ng+1)
        T = I(t[:-1, None]*(1-1e-15), np.minimum(t[1:, None]*(1+1e-15), 1.0)); g1 = I(g[None, :-1], g[None, 1:])
        om = I(np.maximum((1.0-T).lo, 0), np.maximum((1.0-T).hi, 0))
        P = (T.pw(.6)*g9lo+om.pw(.6)*g1).pw(2.5)
        z = (1.0+e*T); lam = (om/z).pw(.25)
        Gp = (1.0-lam*(1.0-I(g1.lo))).hi, (1.0-lam*(1.0-I(g1.hi))).hi
        Gp = I(np.maximum(*Gp)).pw(2.5)
        lhs = P-z.pw(1.5)*Gp; rhs = (z.pw(1.5)-1.0)*I(np.maximum(P.hi, 1)).pw(.6)
        return bool(np.all(lhs.lo > rhs.hi))
    ok &= caseB(g9)
    neg = caseB(I(0.9))                     # control: a cheaper site 9 would break the comparison
    # constants of the hand argument for t<=0.01
    ok &= gmin.lo > .0592 and g9.lo > 1.18 and g9.hi < 1.187 and .0592**1.5*2.125*.01**-.4 > .135
    # case C
    e1 = I(1+e).pw(1.5)-1.0; ok &= (2.0*(1.0+e1)).hi < (G9+1.0).lo
    q4 = I(1+e).pw(-.25); s10 = ivf(iv.sqrt(10))
    s = np.linspace(1.55, 3, 4001); sb = I(s[:-1], s[1:]); sp = 3.0-q4*(s10-sb)
    sp = I(np.maximum(sp.lo, 1.414), np.maximum(sp.hi, SQ2.hi))
    ok &= bool(np.all((I(1+e).pw(.6)*Gfl(sp).pw(.4)).hi[s[:-1] >= 1.5625] < Gfl(sb).pw(.4).lo[s[:-1] >= 1.5625]))
    ok &= (3.0-q4*(s10-I(1.5625))).hi < 1.4155 and (I(1+e).pw(1.5)*Gfl(I(1.4155))).hi < .00093
    ok &= (e1*G2*(G9/G2).pw(.6)).hi < (G9-1.0-e1).lo and .00093*float(((G9/G2).pw(.6)).hi) < float((G9-1.0-e1).lo)
    return ok and not neg, 'g convex and increasing, cases B and C dominated, control with cheap site 9 rejected: %s' % (not neg)

# C, K, k0, G'(3)
def consts():
    C = (6*iv.sqrt(3))**(iv.mpf(1)/3); D8 = iv.mpf(8513536)/35
    K = 1024*C/(9*(2*D8)**(iv.mpf(2)/3)); return C, K, 729*K/1024
def G1at3():
    X = Fr(9); N = mul(power(F(-1, 1), 4), compose(F(175, 217, 77, 11), F(-1, 1)))
    return 6*(ev(der(N), X)/ev(N, X)-Fr(3)/X)      # dG/ds=2s G_X with G(3)=1

def upper(rho, tauc, smax, a_up, ns=1200, nq=900, rounds=7):
    """True if rho^{3/2}(n1^{-3/2}+G n2^{-3/2})>2 on s in [sqrt2,smax], r2=q r1, q>=1, r1>=tau/(sqrt2+ahat(q-1)), tau=tauc(3-s)"""
    r32 = I.c(rho).pw(1.5)
    def cost(sl, sh, ql, qh, tail=False):
        tau = I(np.maximum((tauc*(3.0-I(sh))).lo, 0)); G = I(np.maximum(Gfl(I(np.maximum(sl, SQ2.lo))).lo, 0))
        den = SQ2+I(np.interp(np.asarray(qh)-1, np.arange(Q0+1), a_up)*(1+1e-14))
        if tail:
            r1 = I(np.zeros_like(sl)); r2 = I(np.maximum((I(ql)*tau/den).lo, 0))
        else:
            r1 = I((tau/den).lo); r2 = I((I(ql)*r1).lo)
        bad = (r1.lo >= 1) | (r2.lo >= 1)
        n1 = I(np.where(bad, .5, 1-r1.lo)*(1+1e-15)); n2 = I(np.where(bad, .5, 1-r2.lo)*(1+1e-15))
        c = r32*(n1.pw(-1.5)+G*n2.pw(-1.5))
        return np.where(bad, 9., c.lo)
    s = np.linspace(float(SQ2.lo), smax, ns+1)
    # q>=Q0: q/(sqrt2+ahat(q-1)) increases with q
    if not np.all(cost(s[:-1], s[1:], np.full(ns, float(Q0)), np.full(ns, float(Q0)), True) > 2): return False
    q = np.concatenate([np.linspace(1, 12, nq//2+1), np.geomspace(12, Q0, nq//2+1)[1:]]); q[-1] = Q0
    A, B = [z.ravel() for z in np.meshgrid(s[:-1], q[:-1])]; A2, B2 = [z.ravel() for z in np.meshgrid(s[1:], q[1:])]
    for _ in range(rounds):
        f = cost(A, A2, B, B2) <= 2
        if not f.any(): return True
        if f.sum() > 4e5: return False
        A, A2, B, B2 = A[f], A2[f], B[f], B2[f]; m, n = (A+A2)/2, (B+B2)/2
        A, A2, B, B2 = [np.concatenate(z) for z in ((A, m, A, m), (m, A2, m, A2), (B, B, n, n), (n, n, B2, B2))]
    return False

def a_upper(h): return np.array([float(ivf(h[m][0]).hi) for m in range(Q0+1)])

def claim4():
    ok, h, inc = table_ok(); C, K, k0 = consts(); g1 = G1at3()
    kap = iv.sqrt(2)/3*iv.mpf(g1.numerator)/g1.denominator
    cstar = (3*k0)**(iv.mpf(3)/2)/kap**6
    ok &= mpf(cstar.a) > mpf('0.00573307') and mpf(cstar.b) < mpf('0.00573308')
    # near s=3: (1+G)(x/2+5x^2/24)-(1-G) = (3-s)^2 * positive, G=N(s)/s^6, exact
    s2 = F(0, 0, 1); N = mul(power(add(s2, F(-1)), 4), compose(F(175, 217, 77, 11), add(s2, F(-1))))
    N = scl(Fr(729)/ev(N, Fr(3)), N); s6 = power(F(0, 1), 6)
    def near(g1, sa):
        x = scl(g1, F(3, -1)); br = add(scl(Fr(1, 2), x), scl(Fr(5, 24), mul(x, x)))
        p = add(mul(add(s6, N), br), scl(-1, add(s6, scl(-1, N))))
        for _ in range(2):                         # divide by (s-3)
            if ev(p, Fr(3)) != 0: return False
            q = [Fr(0)]*(len(p)-1); r = Fr(0)
            for i in range(len(p)-1, 0, -1): r = p[i]+3*r; q[i-1] = r
            p = q
        return positive(p, sa, Fr(3))
    sa = Fr(71, 25)
    ratio = inc[0]/(2*iv.sqrt(2)-inc[0]); Ga = ev(N, sa)/ev(s6, sa)
    ok &= near(g1, sa) and (iv.mpf(Ga.numerator)/Ga.denominator-ratio).a > 0
    # rest of the range: cost>2 at rho=1 with the load constant 2 kappa*
    far = upper(1.0, ivf(2*kap), float(sa), a_upper(h)); ok &= far
    neg = upper(1.0, ivf(2*kap)*I(.8), 2.9, a_upper(h))      # control: a load below the threshold must fail
    # limit c->infinity
    G2 = Fr(729)*Fr(16, 7)/8/Fr(8513536, 35); lim = (2/(1+iv.mpf(G2.numerator)/G2.denominator))**(iv.mpf(2)/3)
    ok &= mpf(lim.a) > mpf('1.586495') and mpf(lim.b) < mpf('1.586496')
    return ok and not neg, 'c* in [0.00573307,0.00573308], Phi=K up to c*, limit ratio %s, control with 0.8 load rejected: %s' % (mp.nstr(mpf(lim.mid), 9), not neg)

TABLE = [  # c, rho lower, rho upper, s, n1, q (feasible point for the lower value)
]
def claim5():
    ok, h, inc = table_ok(); C, K, k0 = consts(); out = []; au = a_upper(h)
    for c, lo, hi, s, r1, q in json.load(open(os.path.join(HERE, 'table.json'))):
        ci = iv.mpf(c); load = lambda rho: 2*(3*k0*iv.mpf(rho))**(iv.mpf(1)/4)*ci**(-iv.mpf(1)/6)
        # feasible point
        S, R1, Q = iv.mpf(s), iv.mpf(r1), iv.mpf(q); mu = Q-1; j = int(mpf(q)-1); th = mu-j
        psi = R1*(iv.sqrt(2)+(1-th)*h[j][0]+th*h[j+1][0])
        x = S*S-1; G = x**4*(11*x**3+77*x**2+217*x+175)/S**6*729/(8**4*iv.mpf(11*512+77*64+217*8+175))
        cost = iv.mpf(lo)**(iv.mpf(3)/2)*((1-R1)**(-iv.mpf(3)/2)+G*(1-Q*R1)**(-iv.mpf(3)/2))
        fea = (psi-load(lo)*(3-S)).a >= 0 and (2-cost).a >= 0 and mpf(s)**2 >= 2 and mpf(q) >= 1 and (1-Q*R1).a > 0
        up = upper(ivf(iv.mpf(hi)), ivf(load(hi)), 3.0, au)
        ok &= fea and up; out.append('c=%s:[%s,%s]' % (c, lo, hi))
    neg = upper(1.30, ivf(2*(3*k0*iv.mpf('1.30'))**(iv.mpf(1)/4)*iv.mpf(10)**(-iv.mpf(1)/6)), 3.0, au)
    return ok and not neg, 'Phi/K in '+' '.join(out)+', control 1.30 at c=10 rejected: %s' % (not neg)

def claim6():
    """a finite pair of nonnegative unit-yield fits, checked exactly from the defining spectra"""
    d = json.load(open(os.path.join(HERE, 'pair.json'))); q = 1 << d['bits']
    def test(scale_a=0):
        at = [(Fr(int(x), q), Fr(int(a), q*q), Fr(int(b), q*q)) for x, a, b in d['atoms']]
        if scale_a: i = len(at)//2; at[i] = (at[i][0], at[i][1]*(1+Fr(1, scale_a)), at[i][2])
        dA = lambda z: z**3*(z*z+5*z+10)/30
        dB = lambda z: ev(Dpoly, z)-z*(z+2)*dA(z)
        good = all(1 <= x <= 12 for x, _, _ in at) and all(at[i][0] < at[i+1][0] for i in range(len(at)-1))
        # split by sign. The missing yield is supplied by allowed atoms at 12 in both fits
        y1 = sum(max(a, 0)*dA(x)+max(b, 0)*dB(x) for x, a, b in at); y2 = sum(max(-a, 0)*dA(x)+max(-b, 0)*dB(x) for x, a, b in at)
        t1, t2 = (1-y1)/dA(Fr(12)), (1-y2)/dA(Fr(12)); good &= t1 > 0 and t2 > 0
        n1 = sum(a > 0 or b > 0 for _, a, b in at)+1; n2 = sum(a < 0 or b < 0 for _, a, b in at)+1
        at = at+[(Fr(12), t1-t2, Fr(0))]; good &= max(n1, n2) <= d['N']
        # E-E~ on each gap as a polynomial, enclosed by Bernstein coefficients
        eps = Fr(d['eps_num'], 10**30); body = [Fr(0)]*5; hi = Fr(0)
        xs = [Fr(0)]+[x for x, _, _ in at]
        for i in range(len(at), 0, -1):
            z, a, b = at[i-1]; sq = [z*z, -2*z, Fr(1)]
            ker = add(scl(a, sq), scl(b, mul(sq, [z*z, 2-2*z, Fr(2)])))      # (z-x)^2 (a+b(P(x)+(z-x)^2))
            body = add(body, ker); l, r = xs[i-1], xs[i]
            if r > l:
                p = mul(Wp, body); k = 1 if r-l < Fr(1, 10**2) else 16
                cs = compose(p, [l, r-l]); cs = [Fr(int(v*2**200), 2**200) for v in cs]   # coefficient error below 7*2^-200
                for j in range(k):
                    hi = max(hi, max(abs(v) for v in bern(cs, Fr(j, k), Fr(j+1, k))))
                    if hi > eps: return False, 0, n1, n2
        hi += Fr(7, 2**200); good &= hi <= eps
        dY = Fr(0)
        for z, a, b in at:
            if z > 8:
                w = power([1+z, Fr(-1)], 2); pz = mul([z, Fr(-1)], [z+2, Fr(-1)])
                f = integ(mul(mul(F(0, 0, 1), w), add([a], scl(b, add(pz, F(0, 0, 1))))))
                dY += ev(f, min(z, Fr(9)))-ev(f, Fr(8))
        return good, abs(dY), n1, n2
    good, dY, n1, n2 = test(); need = Fr(d['dY_num'], 10**30); good &= dY >= need
    neg = test(50)[0]
    eps = d['eps_num']/1e30; r = float(dY)/(eps**(1/3)*d['N'])
    return bool(good) and not neg, 'N=%d lists %d,%d eps<=%.6e |Y-Y~|>=%.6e ratio/K=%.4f at c=%.3f, control with one weight changed by 2 percent rejected: %s' % (
        d['N'], n1, n2, eps, float(need), r/.0401402544, eps*d['N']**4.5, not neg)

def selftest():
    """interval helpers against 50-digit values"""
    rnd = random.Random(5); ok = True
    with mp.workdps(50):
        for _ in range(3000):
            x = rnd.choice([rnd.uniform(1e-12, 1e-6), rnd.uniform(.001, 40)]); y = rnd.uniform(-5, 5); e = rnd.choice([.6, .4, 2.5, 1.5, -1.5, .25, -.25])
            for J, t in ((I(x).pw(e), mpf(x)**mpf(repr(e))), (I(y)*I(x)-I(y), mpf(y)*mpf(x)-mpf(y)), (I(y)/I(x), mpf(y)/mpf(x))):
                ok &= mpf(float(J.lo)) <= t <= mpf(float(J.hi))
            s = rnd.uniform(1.4143, 3.1622); X = mpf(s)**2-1; J = Gfl(I(s))
            t = X**4*(11*X**3+77*X**2+217*X+175)/mpf(s)**6*729/(8**4*mpf(12479)); t = t*12479/(11*512+77*64+217*8+175)
            ok &= mpf(float(J.lo)) <= t <= mpf(float(J.hi))
    return ok

if __name__ == '__main__':
    which = [int(v) for v in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]
    good = selftest(); print('interval self-test:', 'ok' if good else 'FAILED')
    for i in which:
        t0 = time.time()
        try: r, msg = globals()['claim%d' % i]()
        except Exception as ex: r, msg = False, 'error %r' % ex
        good &= bool(r)
        print('CLAIM %d: %s  %s  (%.0f s)' % (i, 'PASS' if r else 'FAIL', msg, time.time()-t0), flush=True)
    sys.exit(0 if good else 1)
E
cd out; for i in 1 2 3 4; do timeout 170 python3 -I verify.py $i > ../runs/v$i.log 2>&1 & done; wait; tail -n 3 ../runs/v?.log; tail -n1 ../runs/consb_40000.log

description:
Write the verifier and run claims 1 to 4 in parallel

timeout:
200000
````

### TOOL RESULT  2026-12-27T12:33:03

````
[1]   Done                    timeout 170 python3 -I verify.py $i > ../runs/v$i.log 2>&1
[2]   Done                    timeout 170 python3 -I verify.py $i > ../runs/v$i.log 2>&1
[3]-  Exit 1                  timeout 170 python3 -I verify.py $i > ../runs/v$i.log 2>&1
[4]+  Done                    timeout 170 python3 -I verify.py $i > ../runs/v$i.log 2>&1
==> ../runs/v1.log <==
interval self-test: ok
CLAIM 1: PASS  spectral identities exact, control with altered D rejected: True  (0 s)

==> ../runs/v2.log <==
interval self-test: ok
CLAIM 2: PASS  a(0)=1.414213562 a(1)=2.506433086 a(2)=3.460182305 a(3)=4.333299732 a(4)=5.151293417 a(5)=5.92807775, increments decrease up to m=110, control a(1)=2.51 rejected: True  (25 s)

==> ../runs/v3.log <==
interval self-test: ok
CLAIM 3: FAIL  error AssertionError()  (0 s)

==> ../runs/v4.log <==
interval self-test: ok
CLAIM 4: PASS  c* in [0.00573307,0.00573308], Phi=K up to c*, limit ratio 1.58649552, control with 0.8 load rejected: True  (23 s)
N 40000 lists 39894 39376 cells 4670 sup/eps 1.072749 at 7.999983 yield 0.9797143 xt 2.700958 amp*W/eps 0.05651132 ceff 10.60015 ratio/K 1.156093
````

### TOOL CALL Bash  2026-12-27T12:33:26

````
command:
cd /WORK/PC-9010222/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("""        assert np.all(s.lo >= 0)
        with np""","""        assert np.all(s.lo > -1e-290)            # an exact zero widened by the absolute term
        s = I(np.maximum(s.lo, 0), s.hi)
        with np""")
a=s.index("            rhs = s*s*z*(z+2)-6*ev(integ(mul(power(F(0, 1), 2), F(x+z+1")
b=s.index("            ok &= s*s*(x*(x+2)+s*s) == rhs")
s=s[:a]+"            rhs = s*s*z*(z+2)-6*ev(integ(mul(power(F(0, 1), 2), F(1-3*z+4*x, 4))), s)   # t-x is the variable\n"+s[b:]
s=s.replace("            ext = [-1]+[1]*0\n","")
a=s.index("TABLE = ["); b=s.index("def claim5"); s=s[:a]+s[b:]
open('verify.py','w').write(s)
E
cat > src/gen_table.py <<'E'
"""Finds the feasible points and the bounds stored in table.json (search, not part of the proof)."""
import sys, os, json, math, importlib.util
import numpy as np
from scipy.optimize import minimize
here = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('construct', os.path.join(here, 'construct.py')); con = importlib.util.module_from_spec(sp); sp.loader.exec_module(con)
con.mp.dps = 30
a = np.array([float(v) for v in con.Half(60).a]); N = len(a)
D = lambda x: x**4*(11*x**3+77*x*x+217*x+175)/210
G = lambda s: D(s*s-1)/s**6*729/D(8.)
C = (6*3**.5)**(1/3); K = 1024*C/(9*(2*D(8.))**(2/3)); k0 = 729*K/1024
def rho(c, s, q):
    """largest rho for given s,q by bisection"""
    lo, hi = .5, 1.5874
    for _ in range(60):
        m = (lo+hi)/2; r1 = 2*(3*k0*m)**.25*c**(-1/6)*(3-s)/(2**.5+np.interp(q-1, np.arange(N), a))
        if r1 < 1 and q*r1 < 1 and m**1.5*((1-r1)**-1.5+G(s)*(1-q*r1)**-1.5) <= 2: lo = m
        else: hi = m
    return lo, r1
out = []
for c in sys.argv[1:]:
    best = max((rho(float(c), s, q)[0], s, q) for s in np.linspace(2**.5+1e-9, 3, 60) for q in np.linspace(1, 45, 89))
    f = lambda v: -rho(float(c), min(max(v[0], 2**.5+1e-9), 3), min(max(v[1], 1), 49))[0]
    r = minimize(f, best[1:], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-12))
    s, q = min(max(r.x[0], 2**.5+1e-9), 3), min(max(r.x[1], 1), 49); s = round(s, 7)+(1e-7 if s < 1.4142137 else 0); q = round(q, 6)
    v, r1 = rho(float(c), s, q)
    lo = math.floor(v*1e4-.01)/1e4; r1 = rho(float(c), s, q)[1]
    # r1 slightly above the load needed at the rounded-down value
    r1 = 2*(3*k0*lo)**.25*float(c)**(-1/6)*(3-s)/(2**.5+np.interp(q-1, np.arange(N), a))*(1+1e-9)
    out.append([c, '%.4f' % lo, '%.4f' % (lo+.0003), '%.8f' % s, '%.12f' % r1, '%.6f' % q])
    print(out[-1], 'x1', s*s-1, 'rho', v)
json.dump(out, open(os.path.join(here, '..', 'table.json'), 'w'), indent=0)
E
cat > src/gen_pair.py <<'E'
"""Writes pair.json: an explicit finite pair as exact dyadic rationals. Usage: gen_pair.py N c x1 n1 n2 mu y8"""
import sys, os, json, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('construct', os.path.join(here, 'construct.py')); con = importlib.util.module_from_spec(sp); sp.loader.exec_module(con)
mpf = con.mpf
N = int(sys.argv[1]); c, x1, n1, n2, mu, y8 = [mpf(v) for v in sys.argv[2:8]]
at, info = con.build(N, c, x1, n1, n2, mu, y8=y8)
sg, amp, y1, k1, k2 = con.finish(at); sup, where, Y = con.measure(sg, 20)
bits = 100; q = 1 << bits; nint = lambda v: int(con.mp.nint(v))
atoms = [[str(nint(x*q)), str(nint(a*q*q)), str(nint(b*q*q))] for x, a, b in sg]
json.dump(dict(N=max(k1, k2), bits=bits, eps_num=int(sup*mpf(10)**30*mpf('1.0005'))+1, dY_num=int(abs(Y)*mpf(10)**30*mpf('0.99999')), atoms=atoms),
          open(os.path.join(here, '..', 'pair.json'), 'w'))
print('N', max(k1, k2), 'yield', con.mp.nstr(y1, 6), 'sup', con.mp.nstr(sup, 8), 'dY', con.mp.nstr(Y, 8), 'cells', info['cells'])
E
timeout 100 python3 -I src/gen_table.py 0.01 0.1 1 10 100 > runs/table.log 2>&1 & timeout 100 python3 -I src/gen_pair.py 1000 10 2.7 0.8805 0.32 4.69 0.42 > runs/pair.log 2>&1 & timeout 100 python3 -I verify.py 3 > ../runs/v3.log 2>&1 & wait; cat runs/table.log runs/pair.log; tail -n 1 ../runs/v3.log; ls -la

description:
Fix the helper, generate table and finite pair, rerun claim 3
````

### TOOL RESULT  2026-12-27T12:33:58

````
[1]   Done                    timeout 100 python3 -I src/gen_table.py 0.01 0.1 1 10 100 > runs/table.log 2>&1
[2]-  Done                    timeout 100 python3 -I src/gen_pair.py 1000 10 2.7 0.8805 0.32 4.69 0.42 > runs/pair.log 2>&1
[3]+  Done                    timeout 100 python3 -I verify.py 3 > ../runs/v3.log 2>&1
['0.01', '1.0019', '1.0022', '2.95123520', '0.040217318851', '1.000000'] x1 7.709789205719041 rho 1.0019658773797289
['0.1', '1.0488', '1.0491', '2.67692920', '0.132462233453', '2.000000'] x1 6.16594994181264 rho 1.0488472527758637
['1', '1.1602', '1.1605', '2.32172030', '0.155310149772', '3.035251'] x1 4.39038515143209 rho 1.1602907383397618
['10', '1.3075', '1.3078', '1.92284290', '0.119551401958', '5.692758'] x1 2.69732481808041 rho 1.3075498968394623
['100', '1.4435', '1.4438', '1.55380350', '0.070970114032', '11.600382'] x1 1.4143053166122495 rho 1.4435151885892417
N 985 yield 0.905415 sup 3.3997097e-13 dY -0.001715786 cells 101
CLAIM 3: PASS  g convex and increasing, cases B and C dominated, control with cheap site 9 rejected: True  (0 s)
total 244
drwxrwxr-x 4 user user   4096 Dec 27 12:33 .
drwxrwxr-x 7 user user   4096 Dec 27 12:25 ..
-rw-rw-r-- 1 user user    852 Dec 27 12:15 log.md
-rw-rw-r-- 1 user user 195001 Dec 27 12:33 pair.json
drwxrwxr-x 2 user user   4096 Dec 27 12:33 runs
-rw-rw-r-- 1 user user   1299 Dec 27 12:15 sources.md
drwxrwxr-x 3 user user   4096 Dec 27 12:33 src
-rw-rw-r-- 1 user user    376 Dec 27 12:33 table.json
-rw-rw-r-- 1 user user  21618 Dec 27 12:33 verify.py
````

### TOOL CALL Bash  2026-12-27T12:34:02

````
command:
cd /WORK/PC-9010222/out; timeout 115 python3 -I verify.py 5 > ../runs/v5.log 2>&1 & 
cd /WORK/PC-9010222/out; timeout 115 python3 -I verify.py 6 > ../runs/v6.log 2>&1 & wait; tail -n 2 ../runs/v5.log ../runs/v6.log; date -u

description:
Run claims 5 and 6 in parallel
````

### TOOL RESULT  2026-12-27T12:34:27

````
[1]-  Done                    timeout 115 python3 -I verify.py 5 > ../runs/v5.log 2>&1
[2]+  Exit 1                  timeout 115 python3 -I verify.py 6 > ../runs/v6.log 2>&1
==> ../runs/v5.log <==
interval self-test: ok
CLAIM 5: PASS  Phi/K in c=0.01:[1.0019,1.0022] c=0.1:[1.0488,1.0491] c=1:[1.1602,1.1605] c=10:[1.3075,1.3078] c=100:[1.4435,1.4438], control 1.30 at c=10 rejected: True  (24 s)

==> ../runs/v6.log <==
interval self-test: ok
CLAIM 6: FAIL  N=985 lists 985,898 eps<=3.401410e-13 |Y-Y~|>=1.715769e-03 ratio/K=0.0000 at c=10.049, control with one weight changed by 2 percent rejected: True  (0 s)
Sun Dec 27 12:34:27 UTC 2026
````

## ASSISTANT  2026-12-27T12:34:30

The table claim passes. Claim 6 rejects the certificate on the exact sup bound, so I need to find which gap exceeds it. It could be loose Bernstein boxes or a genuinely undersampled maximum.

### TOOL CALL Bash  2026-12-27T12:34:35

````
command:
cd /WORK/PC-9010222/out; cat > ../work/dbg.py <<'E'
import json,sys,importlib.util
sp=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
Fr=v.Fr;d=json.load(open(sys.argv[2]));q=1<<d['bits']
at=[(Fr(int(x),q),Fr(int(a),q*q),Fr(int(b),q*q)) for x,a,b in d['atoms']]
eps=Fr(d['eps_num'],10**30);body=[Fr(0)]*5;xs=[Fr(0)]+[x for x,_,_ in at];res=[]
for i in range(len(at),0,-1):
    z,a,b=at[i-1];sq=[z*z,-2*z,Fr(1)]
    body=v.add(body,v.add(v.scl(a,sq),v.scl(b,v.mul(sq,[z*z,2-2*z,Fr(2)]))))
    l,r=xs[i-1],xs[i];cs=v.compose(v.mul(v.Wp,body),[l,r-l]);cs=[Fr(int(c*2**200),2**200) for c in cs]
    k=1 if r-l<Fr(1,100) else 16
    B=max(abs(c) for j in range(k) for c in v.bern(cs,Fr(j,k),Fr(j+1,k)))
    pt=max(abs(v.ev(cs,Fr(j,40))) for j in range(41))
    res.append((float(B/eps),float(pt/eps),float(l),float(r)))
print(len(res),'B>1:',sum(r[0]>1 for r in res),'pt>1:',sum(r[1]>1 for r in res))
for r in sorted(res,reverse=True)[:5]: print(r)
for r in sorted(res,key=lambda r:-r[1])[:3]: print(r)
E
timeout 60 python3 -I ../work/dbg.py verify.py pair.json

description:
Locate which gaps exceed the stated electron error bound
````

### TOOL RESULT  2026-12-27T12:34:38

````
1877 B>1: 1122 pt>1: 0
(1.5559708514296082, 0.9094477936060293, 7.753172539142511, 7.760931832846113)
(1.5558750218754265, 0.9093800741229969, 7.940759907186406, 7.948600317907897)
(1.5557517767611941, 0.9093316388527395, 7.5675484519432805, 7.57522622484996)
(1.5555278708964455, 0.9092129250882814, 7.383888069849132, 7.391484310650298)
(1.5552989712842786, 0.9090915664391367, 7.202191668426776, 7.209706365563745)
(1.0242194247957008, 0.9997841492065652, 7.999111233484527, 7.9995556167422635)
(1.3969470528921708, 0.9490703521307261, 9.068463872244616, 9.06969044080419)
(1.395941259663389, 0.9483919484565226, 9.067237303685042, 9.068463872244616)
````

### TOOL CALL Bash  2026-12-27T12:34:44

````
command:
cd /WORK/PC-9010222/out; python3 -I - <<'E'
s=open('verify.py').read()
a=s.index("                p = mul(Wp, body); k = 1 if"); b=s.index("        hi += Fr(7, 2**200)")
s=s[:a]+"""                cs = compose(mul(Wp, body), [l, r-l]); cs = [Fr(int(v*2**200), 2**200) for v in cs]   # total coefficient error below 7*2^-200
                stack = [(Fr(0), Fr(1), 0)]
                while stack:                          # bisect until the Bernstein bound is below eps
                    u, w, dep = stack.pop(); m = max(abs(v) for v in bern(cs, u, w))
                    if m <= eps-Fr(7, 2**200): continue
                    if dep > 9 or abs(ev(cs, (u+w)/2)) > eps: return False, 0, n1, n2
                    stack += [(u, (u+w)/2, dep+1), ((u+w)/2, w, dep+1)]
"""+s[s.index("        dY = Fr(0)\n"):]
s=s.replace("body = [Fr(0)]*5; hi = Fr(0)","body = [Fr(0)]*5")
open('verify.py','w').write(s)
E
grep -n "good &= hi" verify.py
(timeout 100 python3 -I src/gen_pair.py 1000 10 2.7 0.8805 0.32 4.69 0.48 > runs/pair.log 2>&1; cat runs/pair.log; timeout 110 python3 -I verify.py 6)

description:
Add adaptive subdivision, regenerate the pair, rerun claim 6
````

### TOOL RESULT  2026-12-27T12:34:54

````
Exit code 1
N 987 yield 1.01046 sup 3.3997227e-13 dY -0.0019970922 cells 103
interval self-test: ok
CLAIM 6: FAIL  N=987 lists 987,910 eps<=3.401423e-13 |Y-Y~|>=1.997072e-03 ratio/K=0.7221 at c=10.141, control with one weight changed by 2 percent rejected: True  (3 s)
````

### TOOL CALL Bash  2026-12-27T12:34:59

````
command:
cd /WORK/PC-9010222/out; timeout 100 python3 -I src/gen_pair.py 1000 10 2.7 0.8805 0.32 4.69 0.472 > runs/pair.log 2>&1; cat runs/pair.log; timeout 60 python3 -I verify.py 6; cp ../runs/consb_3000.log runs/pair_N3000.log; cp ../runs/consb_10000.log runs/pair_N10000.log; cp ../runs/consb_40000.log runs/pair_N40000.log; cat >> ../notes.md <<'E'
# 12:40 UTC verify.py all 6 claims pass separately (table.json, pair.json made by src/gen_*.py). N=40000 c=10.6 yield .98 ratio/K 1.156 (runs/). NEXT: proof.md, README, summary.json, prior-work recheck.
E
sed -n 1,20p sources.md

description:
Regenerate the finite pair, check it, store run logs
````

### TOOL RESULT  2026-12-27T12:35:09

````
N 987 yield 0.996016 sup 3.3997211e-13 dY -0.0019593999 cells 103
interval self-test: ok
CLAIM 6: PASS  N=987 lists 987,910 eps<=3.401421e-13 |Y-Y~|>=1.959380e-03 ratio/K=0.7085 at c=10.141, control with one weight changed by 2 percent rejected: True  (3 s)
# Sources opened
- Proposer's note and README, https://github.com/DelicateNorman/beta-bin-resolution/tree/a1614778fec3ae8f20ea945d047fac1ecb468703 . Took the identities, the coefficient K, the plateau bound and the statement that the critical function is unknown.
- P. Vogel, https://arxiv.org/abs/0708.0556 . Read the opening of section II. Took the single-branch reflection and threshold behavior.
- P. Huber, https://arxiv.org/abs/1106.0687 . Read the opening of section III. Took the context of virtual-branch inversion.
- Li and Zhang, https://arxiv.org/abs/1904.07791 . Read the abstract and the lines on shape factors and Table 1.
- Xu et al., https://arxiv.org/abs/2603.22699 . Read the abstract only.
- P. Vogel, https://arxiv.org/abs/0708.0556 , also the conversion test in the text around Figs. 4 and 5. Took that a finite number of branches leaves steps in the antineutrino spectrum which binning damps. No bound in N and epsilon in that part.
- P. Huber, https://arxiv.org/abs/1106.0687 , also the description of the slice procedure and Fig. 2. Took the remark that the inversion is ill-posed and that averaging over wider bins reduces the oscillations.
- L. Perisse et al., https://arxiv.org/abs/2304.14992 . Keyword lines on virtual branches only. Background on the summation method.
````

## ASSISTANT  2026-12-27T12:36:37

All six claims now pass individually. Next is the full proof.

### TOOL CALL Bash  2026-12-27T12:39:35

````
command:
cd /WORK/PC-9010222/out; cat > proof.md <<'E'
# The critical limit of the finite-branch conversion problem

## 0. Result

Notation of the problem: $P(x)=x(x+2)$, $W(x)=(1+x)^2$, $\epsilon=cN^{-9/2}$ with $c>0$ fixed, $\delta=\epsilon^{1/3}$, $L=N\delta=c^{1/3}N^{-1/2}$. Put
$$D(x)=\frac{x^4(11x^3+77x^2+217x+175)}{210},\quad C=(6\sqrt3)^{1/3},\quad K=\frac{2\cdot 8^3C}{9(2D(8))^{2/3}},\quad k_0=\frac{729}{1024}K .$$
$K=0.0401402544\ldots$ is the coefficient found by the proposers for $N^{9/2}\epsilon\to0$.

**Half-cell numbers.** Section 2 defines an increasing sequence $a(0)=\sqrt2<a(1)<a(2)<\dots$ by an explicit recursion. The first values are 1.414213562, 2.506433086, 3.460182305, 4.333299732, 5.151293417, 5.928077750. Let $\hat a$ be the least concave majorant of $m\mapsto a(m)$ on $[0,\infty)$ and
$$\psi(r_1,r_2)=\min(r_1,r_2)\Big[\sqrt2+\hat a\Big(\frac{\max(r_1,r_2)}{\min(r_1,r_2)}-1\Big)\Big],\qquad \psi=0\text{ if }\min(r_1,r_2)=0 .$$

For $s\in[\sqrt2,3]$ put $x=s^2-1\in[1,8]$ and $G(s)=\dfrac{D(x)/(1+x)^3}{D(8)/729}$, so $G(3)=1$.

**Theorem 1.** For every $c>0$ the limit $\Phi(c)$ exists and $\Phi(c)=\rho(c)K$, where $\rho(c)$ is the largest $\rho$ for which there are $s\in[\sqrt2,3]$ and $n_1,n_2\in(0,1]$ with
$$\rho^{3/2}\big(n_1^{-3/2}+G(s)\,n_2^{-3/2}\big)\le 2,\qquad 2\,(3k_0\rho)^{1/4}c^{-1/6}(3-s)\le\psi(1-n_1,1-n_2). \tag{1}$$

**Theorem 2.** Let $c_*=(3k_0)^{3/2}\big(\tfrac{\sqrt2}{3}G'(3)\big)^{-6}$. Then $0.00573307<c_*<0.00573308$, $\Phi(c)=K$ for $0<c\le c_*$ and $\Phi(c)>K$ for $c>c_*$. The function $\Phi$ is nondecreasing and
$$\lim_{c\to\infty}\Phi(c)=\Big(\frac{2}{1+G(\sqrt2)}\Big)^{2/3}K,\qquad 1.586495<\Big(\frac{2}{1+G(\sqrt2)}\Big)^{2/3}<1.586496 .$$

**Values.** $\Phi(c)/K$ lies in $[1.0019,1.0022]$, $[1.0488,1.0491]$, $[1.1602,1.1605]$, $[1.3075,1.3078]$, $[1.4435,1.4438]$ for $c=0.01,\,0.1,\,1,\,10,\,100$.

Meaning of the variables: $n_1$ is the fraction of the first list spent on a narrow plateau just above 8, $n_2$ is the fraction of the second list spent on a narrow plateau at $x$, and the rest of both lists carries the compensation from 8 down to $x$. The function $\psi$ is the exact price of that transport.

Known before (proposers' note, commit a161477 of github.com/DelicateNorman/beta-bin-resolution): the identities of Section 1, the plateau estimate of Section 4, the value $K$ when $N^{9/2}\epsilon\to0$, $\liminf\ge K$ for fixed $c$ and $\liminf\ge1.3K$ for large $c$. They are proved again here where they are used. New: the transport cost, the matching upper bound, existence and value of $\Phi$, the threshold and the limit at infinity.

$C_1,C_2,\dots$ and $O(\cdot)$ denote bounds that depend only on $c$ unless other parameters are named.

## 1. Signed variables and identities

For two fits $(A_0,B_0)$ (list 1) and $(\tilde A_0,\tilde B_0)$ (list 2) put $A=A_0-\tilde A_0$, $B=B_0-\tilde B_0$, $H=A+PB$, $F=(E-\tilde E)/W$, and
$$S(x)=B((x,12]),\quad J(x)=\int_x^{12}S,\quad T=(1+x)S-3J .$$
A positive atom of $H$ is an endpoint of list 1, a negative one is an endpoint of list 2. An endpoint that belongs only to list 1 has $A,B\ge0$ there, hence $H\ge PB\ge3B\ge0$, because $P\ge3$ on $[1,12]$.

**Lemma 1.** (a) $F(x)=\int_{z>x}(z-x)^2\,dR(z)$ with $R=H-6T\,dx$. So $F\in C^1$, off the endpoints $F'''=12T$ and $F''''=48S$, and $F''$ jumps by $-2H(\{x\})$ at $x$. (b) $((1+x)^3J)'=-(1+x)^2T$. (c) $Y-\tilde Y=2[9^3J(9)-8^3J(8)]+\int Q\,dR$ with $Q$ Lipschitz, $Q(0)=0$ and $|\int Q\,dR|\le\frac12\|Q'\|_\infty\int_0^{12}|F''|$. (d) With $d_A(z)=\int_0^zW(x)(z-x)^2dx$ and $d_B(z)=\int_0^zW(x)(z-x)^2[P(x)+(z-x)^2]dx$ one has $d_B+Pd_A=D$ and $\int d_A\,d|A|+\int d_B\,d|B|\le2$.

*Proof.* (a) For a unit $B$ atom at $z$ and $x<z$ the claim is the polynomial identity $(z-x)^2[P(x)+(z-x)^2]=(z-x)^2P(z)-6\int_x^z(t-x)^2[z+1-4(z-t)]dt$, and $T(t)=\int_{z>t}[z+1-4(z-t)]dB(z)$. For $A$ atoms it is the definition. Differentiation gives the rest, with $T'=4S$ off the endpoints. (b) is a direct computation from $J'=-S$. (c) Write $A=R+6T\,dx-PB$ in $V-\tilde V$. A unit $B$ atom at $z=y+t$ contributes $y^2W(t)[P(t)+y^2-P(y+t)]+6y^2\int_0^t(1+\tau)^2[y+t+1-4(t-\tau)]d\tau=-2y^3+6y^2t$ to the density at $y$, which is the contribution of the atom to $-2y^3S(y)+6y^2J(y)=(2y^3J)'$. Integrate over $[8,9]$. The part of $R$ is $\int Q\,dR$ with $Q(z)=\int_8^9 1_{y\le z}\,y^2W(z-y)\,dy$, and $2R((x,12])=F''(x)$ a.e. Integrate by parts. (d) is a polynomial identity, and the bound holds because both yields are 1. $\square$

The polynomial identities are checked exactly by claim 1 of the program.

By (d) and positivity of $d_A,d_B$ on $[1,12]$ the variations of $A$, $B$, $H$ are bounded by a constant, so $S,J,T,F''$ are bounded.

**Lemma 2.** If $\|E-\tilde E\|_\infty\le\epsilon$ then $\int_0^{12}|F''|\le C_1N\sqrt\epsilon=o(L)$, $\int|T|^{1/3}\le C_1L$, $\int|T|\le C_1L$, $\|J\|_\infty+\int|S|\le C_1L$, and $|J|+|S|+|T|\le C_1\epsilon$ on $[0,1)$.

*Proof.* The endpoints cut $[0,12]$ into at most $2N+1$ intervals. On one of length $h$ the function $F$ is a polynomial of degree at most 4 with $|F|\le\epsilon$, so $|F^{(j)}|\le C\epsilon h^{-j}$ there. Hence $\int|F''|\le\sum C\min(h,\epsilon/h)\le CN\sqrt\epsilon$ and $\int|T|^{1/3}\le CN\epsilon^{1/3}$. As $T$ is bounded, $\int|T|\le CL$. Lemma 1(b), integrated from 12, gives $\|J\|_\infty\le CL$, and $S=(T+3J)/(1+x)$ gives the rest. The interval $[0,1)$ is free of endpoints and has length 1, so $S,T=O(\epsilon)$ and then $J=O(\epsilon)$. Finally $N\sqrt\epsilon=c^{1/2}N^{-5/4}$. $\square$

Put $k=(1+x)^3J/L$. By Lemma 1(c) and Lemma 2, with $\alpha_8=(8/9)^3$ and $\alpha_9=(9/10)^3$,
$$\frac{Y-\tilde Y}{L}=2[\alpha_9k(9)-\alpha_8k(8)]+o(1). \tag{2}$$

## 2. Half-cells and the longest cell

A **cell function** of type $(m_1,m_2)$ on an interval is a $C^1$ function $f$ with $|f|\le1$, $f''''=48$ off finitely many knots, $f'''$ continuous, and $f''$ jumping down at no more than $m_1$ knots and up at no more than $m_2$ knots.

**Construction.** Let $f_\infty$ on $[0,\infty)$ satisfy $f'''=48u$ off its knots. It starts as $2u^4-4u^2+1$, with maximum $1$ at $w_0=0$ and minimum $-1$ at $v_0=1$, where $f''=\kappa_0=16$. Suppose a minimum $f(v)=-1$, $f'(v)=0$, $f''(v)=\kappa\ge0$ with $v\ge1$ is reached. Let $q$ be the quartic with these data and $q'''=48u$. It is increasing and convex for $u>v$. Let $a>v$ be the point with $q(a)=1$. For $w>v$ let $d(w)>0$ solve
$$4wd^3+2d^4=2,\qquad \gamma(w)=24wd+8d^2, \tag{3}$$
and let $r_w(w+y)=1-\frac{\gamma}2y^2+8wy^3+2y^4$. Then $r_w'''=48u$, $r_w(w)=1$, $r_w'(w)=0$, and $r_w$ decreases on $[w,w+d]$ to $-1$ with $r_w'(w+d)=0$.

**Lemma 3.** There are $w>a$ and $t\in(v,w)$ such that $r_w-q$ has a double zero at $t$. The function equal to $q$ on $[v,t]$ and to $r_w$ on $[t,w+d]$ is $C^1$, increases on $[v,w]$ from $-1$ to $1$, decreases on $[w,w+d]$ to $-1$, has $f'''=48u$ off $t$, and $f''$ jumps down at $t$.

*Proof.* $r_w''(x)=-\gamma-24(w^2-x^2)<0$ for $0\le x<w$, so $r_w$ is concave and increasing on $[0,w]$. Let $\Delta(w)=\max_{[v,w]}(r_w-q)$, continuous in $w$. For $w=a$ we have $r_a(a)=1=q(a)$ and $r_a'(a)=0<q'(a)$, so $\Delta(a)>0$. For large $w$ and $x\in(a,w]$ we have $q(x)>1\ge r_w(x)$. For $x\in[v,a]$, with $y=w-a$, $r_w(x)\le r_w(a)\le1-8wy^3+2y^4\le1-6wy^3<-1\le q(x)$. So $\Delta(w)<0$ for large $w$. Take $w>a$ with $\Delta(w)=0$, attained at $t$. Since $r_w(w)=1<q(w)$, $t\ne w$. If $t=v$ then $r_w'(v)>0=q'(v)$ would give $\Delta(w)>0$. So $t$ is interior and $r_w'(t)=q'(t)$. The jump of $f''$ at $t$ is $r_w''(t)-q''(t)<0$. $\square$

The next minimum is $v'=w+d$ with $\kappa'=r_w''(v')=24wd+16d^2>0$. Repeating gives knots $t_1<t_2<\dots$, maxima $w_i$ and minima $v_i$. Let $f_m$ be the function with the knots $t_1,\dots,t_m$ only, continued after $v_m$ by its quartic. Let $a(m)>v_m$ be the first point where $f_m=1$. So $f_m$ on $[0,a(m)]$ has $|f_m|\le1$ and takes the values $1,-1,1,\dots,-1,1$ at the $2m+3$ points $w_0,v_0,w_1,\dots,v_m,a(m)$. In particular $a(0)=\sqrt2$.

For $m_1,m_2\ge0$ let $f^*$ on $[-a(m_2),a(m_1)]$ be $f_{m_1}(u)$ for $u\ge0$ and $f_{m_2}(-u)$ for $u\le0$. Then $f^{*\prime\prime\prime}=48u$ off the knots on both sides, and reflection turns down-jumps into up-jumps. So $f^*$ is a cell function of type $(m_1,m_2)$. It alternates between $+1$ and $-1$ at $5+2(m_1+m_2)$ points, starting and ending with $+1$ at the ends.

**Lemma 4.** A cell function of type $(m_1,m_2)$ lives on an interval of length at most $h(m_1,m_2):=a(m_1)+a(m_2)$, and $f^*$ attains this.

*Proof.* Put $m=m_1+m_2$, $h=h(m_1,m_2)$. Let $g$ be a cell function of this type on an interval of length $\ell>h$. After a translation, $\bar g(u)=(h/\ell)^4g(\ell u/h)$ is defined on the interval of $f^*$, has fourth derivative 48, the same signs of jumps, and $|\bar g|\le(h/\ell)^4<1$. So $\Gamma=f^*-\bar g$ has strictly alternating signs at $5+2m$ points, that is at least $4+2m$ sign changes. By Rolle's argument $\Gamma'$ has at least $3+2m$ and $\Gamma''$ at least $2+2m$ sign changes. Now $\Gamma'''$ is a constant $c_0$ off the knots. Suppose $c_0\ge0$. Then $\Gamma''$ is nondecreasing between knots and can change from positive to negative only at a down-jump. Down-jumps of $\Gamma''$ are down-jumps of $f^{*\prime\prime}$ (at most $m_1$) or up-jumps of $\bar g''$ (at most $m_2$), at most $m$ together. So $\Gamma''$ has at most $m$ changes from positive to negative, hence at most $2m+1$ sign changes. This is a contradiction. If $c_0\le0$, use changes from negative to positive and up-jumps, again at most $m_2+m_1=m$. $\square$

In particular $a(m)$ does not depend on choices in Lemma 3.

**Lemma 5.** (a) A quartic with $f'''=48u$ and $|f|\le1$ on an interval of length $d$ with midpoint $z>0$ satisfies $zd^3\le4$. (b) $a(m)<(m+1)\sqrt2$ for $m\ge1$. (c) $a(m)\to\infty$ and $a(m)/m\to0$. (d) For $m>M$, $a(m)\le a(M)+(m-M)(4/v_M)^{1/3}$.

*Proof.* (a) Around the midpoint $f=2y^4+8zy^3+$ quadratic. The functional $\Lambda$ with total weight 1 that alternates on the four extremal nodes $\pm d/2,\pm d/4$ of the Chebyshev polynomial $T_3$ kills quadratics. It is odd, so it kills $y^4$. Its value on $y^3$ is $d^3/32$. Hence $8zd^3/32\le1$. (b) Every knot is $>v_0=1$, and $t_1<a(0)=\sqrt2$ because $q(t_1)=r_w(t_1)<1$. The pieces after $t_1$ start beyond 1, so $z>1+d/2$ and $(1+d/2)d^3<4$, which forces $d<\sqrt2$. Add $t_1$ and the $m$ later pieces. (c) If $a(m)$ were bounded by $a_\infty$, (3) would give a positive lower bound for all drops $d(w_i)$ with $w_i\le a_\infty$, a contradiction. So $a(m)\to\infty$, the knots tend to infinity since the last piece has length at most $4^{1/3}$, and the piece lengths tend to 0 by (a). (d) $t_{M+1}<a(M)$ and the $m-M$ pieces after $t_{M+1}>v_M$ have length at most $(4/v_M)^{1/3}$. $\square$

**Lemma 6.** $\psi$ is finite, continuous, nondecreasing in each variable, symmetric, homogeneous of degree 1 and concave on $[0,\infty)^2$. Hence $\psi(r+r')\ge\psi(r)+\psi(r')$. Moreover $\psi(1+m_1,1+m_2)\ge a(m_1)+a(m_2)$.

*Proof.* $\hat a$ is finite by (d). For $r_1,r_2>0$ let $\Psi=\sup_{0<q\le\min(r_1,r_2)}q[\hat a(r_1/q-1)+\hat a(r_2/q-1)]$. The function $q\hat a(r/q-1)$ is the perspective of a concave function and jointly concave in $(r,q)$, so $\Psi$ is concave, and it is homogeneous and nondecreasing. The derivative of $q\hat a(r/q-1)$ in $q$ is $\hat a(\mu)-(1+\mu)\hat a'(\mu)$ with $\mu=r/q-1$. This is nondecreasing in $\mu$ by concavity, and at $\mu=0$ it is at least $\sqrt2-\sup_{m\ge1}(a(m)-\sqrt2)/m$. The supremum is attained or is approached as $m\to\infty$, where the quotient tends to 0, so by (b) it is below $\sqrt2$. So the bracket increases in $q$, the supremum is at $q=\min(r_1,r_2)$, and $\Psi=\psi$. The choice $q=1$ at $r_i=1+m_i$ gives the last claim. Continuity at the boundary follows from $\hat a(\mu)/\mu\to0$. A concave function that is homogeneous of degree 1 is superadditive. $\square$

**Lemma 7.** The mean of $f^*$ over each of its monotone pieces lies in $[-0.6,1/15]$.

*Proof.* *Falls.* On $[w,w+d]$ the function has values $1,-1$ and zero slopes at the ends and fourth derivative 48, so it is the cubic with these data plus $2(x-w)^2(w+d-x)^2$. Its mean is $d^4/15$, and $d\le1$ by (3). *Last rise.* From $v_m$ to $a(m)$, with length $d$, put $X=\kappa d^2$, $Y=8vd^3$, $Z=2d^4$. Then $X/2+Y+Z=2$ and the mean is $-1+X/6+Y/4+Z/5\in[-0.6,-1/3]$. *Rises with a knot.* Let $d=w-v$, $t=v+\theta d$, $J_t$ the size of the jump. From $f'(w)=0$ and $f''(w)=-\gamma$,
$$J_t(1-\theta)=\kappa+24vd+8d^2,\qquad J_t=\kappa+48vd+24d^2+\gamma . \tag{4}$$
With $X,Y,Z$ as before, $f(w)=1$ and the integral of $f$ give
$$\tfrac\theta2X+\tfrac{3\theta-1}2Y+(2\theta-1)Z=2,\qquad \text{mean}=-1+\tfrac X6+\tfrac Y4+\tfrac Z5-\tfrac{(1-\theta)^2}6(X+3Y+4Z).$$
We claim $\gamma\ge\kappa$. Let $d_0$ and $w_0$ belong to the preceding fall, so $v=w_0+d_0$, and let $d'=d(w)$. By (3), $w=\phi(d')$ with $\phi(d)=(1-d^4)/(2d^3)$ decreasing, $\kappa=24w_0d_0+16d_0^2=12/d_0^2+4d_0^2$ and $\gamma=12/d'^2-4d'^2$. Put $\eta=d_0^4\le1$ and $d_1=d_0(1+2\eta/3)^{-1/2}$. Then
$$2d_0^3\phi(d_1)=(1+\tfrac{2\eta}3)^{3/2}-\eta(1+\tfrac{2\eta}3)^{-1/2}\le1+\eta+\tfrac{\eta^2}6-\eta+\tfrac{\eta^2}3\le1+\eta=2d_0^3(\phi(d_0)+d_0).$$
So $\phi(d_1)\le w_0+d_0=v<w=\phi(d')$, that is $d'\le d_1$ and $1/d'^2\ge1/d_0^2+2d_0^2/3$. Hence $\gamma-\kappa\ge8d_0^2-4d_0^2-4d'^2\ge0$.
By (4), $1-\theta\le(\kappa+24vd+8d^2)/(2\kappa+48vd+24d^2)\le1/2$. So $\theta\ge1/2$ and the three coefficients in the constraint are nonnegative. With $\varphi=1-\theta\le1/2$ the coefficient of $X,Y,Z$ in (mean $+1$) minus $\frac15$ of that in the constraint is $\theta(\frac{2-\theta}6-\frac1{10})$, $-0.15+0.7\theta-0.5\theta^2$, $\varphi(0.4-\frac23\varphi)$, all nonnegative. So the mean is at least $-1+\frac25$. The coefficient in (mean $+1$) minus $\frac12$ of that in the constraint is $\frac\theta{12}(1-2\theta)\le0$, $-\frac12(\frac12-\varphi)(1-\varphi)\le0$, and $-0.3+\varphi-\frac23\varphi^2\le\frac1{30}$. So the mean is at most $Z/30$. The constraint gives $Y\le8$, that is $vd^3\le1$, so $d\le1$ and $Z\le2$. $\square$

## 3. Limit objects for the upper bound

Take a sequence $N\to\infty$ and admissible pairs with $\|E-\tilde E\|_\infty\le\epsilon$. Define on $[1,12]$ the measures

* $\mu_N^\pm$: $1/N$ times the counting measure of the endpoints of list 1 ($+$) and of list 2 ($-$),
* $\lambda_N=\frac12(d_A|A|+d_B|B|)$, of mass at most 1,
* $\mathcal P_N=(1+x)^2T^+L^{-1}dx$ and $\mathcal Q_N=(1+x)^2T^-L^{-1}dx$, of bounded mass by Lemma 2.

By Lemma 1(b), $k(x)-k(y)=\mathcal P_N((x,y))-\mathcal Q_N((x,y))$ for $x<y$, and $k(12)=0$, $k(1)=O(\epsilon/L)$. Pass to a subsequence along which all measures converge weakly-* to $\mu^\pm$ (mass at most 1), $\lambda$ (mass at most 1), $\mathcal P,\mathcal Q$, the functions $k$ converge almost everywhere to a function $\bar k$ of bounded variation, and $k(8),k(9)$ and the four masses $\mathcal P_N,\mathcal Q_N$ of $(8,12),(1,8),(9,12),(1,9)$ converge.

**Lemma 8.** For every $x\in[1,12]$ there are $s^\pm\ge0$ with
$$D(x)(s^++s^-)\le\lambda(\{x\}),\quad \mathcal P(\{x\})\le C(1+x)^2\mu^+(\{x\})(s^+)^{2/3},\quad \mathcal Q(\{x\})\le C(1+x)^2\mu^-(\{x\})(s^-)^{2/3},$$
and $\mathcal P,\mathcal Q$ are carried by the countable set of atoms of $\lambda$.

*Proof.* Let $U$ be an open interval of length at most $\rho$ (relative to $[0,13]$) containing $x$. Call a point good if it is not an endpoint and $|F''|\le\epsilon^{1/12}$. By Lemma 2 the other points have measure $O(N\epsilon^{5/12})=o(L)$ and, $T$ being bounded, they contribute $o(1)$ to $\mathcal P_N$. Let $s_U^\pm$ be the suprema of $S^\pm$ over good points of $U$.

*Yield.* By Lemma 2 there are good points near both ends of $U$ (or beyond 12, or below 1) where $S=o(1)$. At a good point $A((y,12])=-P(y)S(y)+o(1)$, because the tail of $H$ is $\frac12F''(y)+6\int_y^{12}T=o(1)$ and the tail of $PB$ is $P(y)S(y)+\int_y^{12}P'S=P(y)S(y)+o(1)$. The tail $S$ starts and ends at $o(1)$ and comes arbitrarily close to $s_U^+$ and $-s_U^-$. So $B$ has variation at least $2(s_U^++s_U^-)-o(1)$ on $U$, and $A$ at least $2P(x)(s_U^++s_U^-)-O(\rho)-o(1)$. With Lemma 1(d), $\lambda_N(U)\ge(D(x)-O(\rho))(s_U^++s_U^-)-O(\rho)(s_U^++s_U^-)-o(1)$.

*Cubic bound.* Suppose $T\ge m_0>0$ on an open block of length $h$ containing $n$ positive atoms of $H$, and $|F|\le e$. Then $h\le C(n+2)(e/m_0)^{1/3}$. Indeed, let $a=(1-1/\sqrt3)/2$ and $\mathcal D g=g(a)-g(1-a)+(g(1)-g(0))/\sqrt3$. This functional kills quadratics, is a positive multiple of the third divided difference on $0,a,1-a,1$, and equals $1/(6\sqrt3)$ on $x^3$. Cut the block at the positive atoms. On a part of length $l$ rescaled to $[0,1]$, $F-2m_0l^3x^3$ has nonnegative third derivative as a measure, since the remaining jumps of $F''$ are nonnegative. So $\mathcal DF\ge m_0l^3/(3\sqrt3)$. Sum over the $n+1$ parts. The end terms telescope, and $\sum l^3\ge h^3/(n+1)^2$. This gives $m_0h^3/(3\sqrt3(n+1)^2)\le2e(n+1+1/\sqrt3)$.

*Blocks.* Fix $\eta\in(0,1/4)$. As $B$ has bounded variation, $U$ splits into $O(\eta^{-2})$ open blocks on which $S$ oscillates by at most $\eta^2$. Keep the blocks in which $|S|>\eta$ at some good point. On the good points of the others $|T|\le C\eta+CL$, and there $\int|T|\le C(\eta+L)^{2/3}\int|T|^{1/3}\le C(\eta+L)^{2/3}L$. In a kept block let $s_b>\eta$ be the supremum of $|S|$ over its good points. $S$ has one sign there. If it is positive, then
$$(1+x)(s_b-\eta^2)(1-O(\rho))-O(L)\le T\le(1+x)(s_b+\eta^2)(1+O(\rho))+O(L)$$
on the block, and $e\le\epsilon(1+x)^{-2}(1+O(\rho))$. The cubic bound gives, with $n_b$ positive atoms of $H$ in the block,
$$\frac{(1+x)^2}L\int_bT\le C(1+x)^2\,\frac{n_b+2}N\,s_b^{2/3}\,(1+O(\rho+\eta)+o_\eta(1)).$$
Blocks with negative $S$ contribute nothing to $\mathcal P_N$, and are treated in the same way for $\mathcal Q_N$ with the negative atoms of $H$. Positive atoms of $H$ are endpoints of list 1, and the number of blocks is bounded for fixed $\eta$. Summing,
$$\mathcal P_N(U)\le C(1+x)^2\mu_N^+(U)(s_U^+)^{2/3}(1+O(\rho+\eta)+o_\eta(1))+O(\eta^{2/3})+o_\eta(1). \tag{5}$$
Let $N\to\infty$, then $\eta\to0$, then $U\downarrow\{x\}$, along a subsequence with $s_U^\pm\to s^\pm$. This gives the three inequalities. (5) and the yield bound also give, for every closed interval $O$ and open interval $U\supset O$,
$$\limsup_N\mathcal P_N(O)\le C_2\,\mu^+(\bar U)\lambda(\bar U)^{2/3},\quad\text{and the same for }\mathcal Q_N,\mu^-. \tag{6}$$
(For long $U$ apply (5) to short parts.) Let $\delta_0>0$ and let $Z$ be the finite set of atoms of $\lambda$ of mass at least $\delta_0$. A compact set disjoint from $Z$ is covered by finitely many closed intervals, no point lying in more than two of the slightly larger open ones, with $\lambda(\bar U)\le2\delta_0$. So $\mathcal P$ has mass at most $C\delta_0^{2/3}$ off $Z$. Let $\delta_0\to0$. $\square$

**Lemma 9.** Let $n_1$ and $n_2$ be the masses that $\mu^+$ and $\mu^-$ give to the set of atoms of $\lambda$. Then
$$\psi(1-n_1,1-n_2)\ \ge\ \Theta(\bar k):=(3c^{-2/3})^{1/4}\int_1^{12}|\bar k|^{1/4}(1+x)^{-1/2}dx .$$

*Proof.* Fix $\delta_0>0$, $Z$ as above, and a small neighbourhood $Z'$ of $Z$. Cover $[1,12]\setminus Z'$ up to a set of small length by disjoint closed intervals $O_j$, disjoint from $Z$, of small length and with $\lambda\le2\delta_0$ on a neighbourhood. By (6), $k$ oscillates on $O_j$ by at most $\omega+o(1)$, $\omega=C\delta_0^{2/3}$. Let $k_j=\inf_{O_j}|\bar k|-2\omega$. Consider only $j$ with $k_j>0$, and suppose $\bar k>0$ on $O_j$. (For $\bar k<0$ exchange the lists. $\psi$ is symmetric.) Then $k\ge k_j$ on $O_j$ for large $N$. Let $\sigma_j=3k_jc^{-2/3}\min_{O_j}(1+x)^{-2}$.

*Claim.* Fix $R>0$ and $\theta_0>0$. For large $N$ every half-open interval $\mathcal I\subset O_j$ of length $2R/N$ satisfies $\psi(n_1(\mathcal I)+1,n_2(\mathcal I)+1)\ge2R\sigma_j^{1/4}-\theta_0$, where $n_i(\mathcal I)$ is the number of endpoints of list $i$ in $\mathcal I$.

Suppose the claim fails along a subsequence, with centres $x_N\to x_0$. By Lemma 5(c) $\psi(1+n_1,1+n_2)\to\infty$ as $n_1+n_2\to\infty$, so the numbers $n_i(\mathcal I)$ stay bounded. Pass to a subsequence on which they are constant and the scaled positions $u=N(x-x_N)$ converge. Let $f_N(u)=F(x_N+u/N)W(x_N)/\epsilon$, so $|f_N|\le1+O(R/N)$. On a gap between neighbouring limit positions $f_N$ is a quartic, bounded on an interval of fixed length. So its derivatives are bounded, and after another subsequence it converges with all derivatives. In original variables, on a compact part of a gap,
$$F''=O(\epsilon N^2)=O(N^{-5/2}),\qquad T=O(\epsilon N^3)=O(N^{-3/2}),\qquad S=\frac{3J+T}{1+x}=\frac{3kL}{(1+x)^4}+O(N^{-3/2}).$$
Since $L/(\epsilon N^4)=c^{-2/3}$, $f_N''''=48SW(x_N)/(\epsilon N^4)$ has a limit $48\sigma$ with $\sigma\ge\sigma_j$ on each gap.

Consider a limit position $p$ approached only by endpoints of list 1. Then $B\ge0$ and $H\ge3B\ge0$ at them. Across this cluster, whose width is $o(1/N)$, $S$ is monotone between two values $O(L)$, so $J$ changes by $o(L/N)=o(N^{-3/2})$ and $S-3J/(1+x)$, being monotone up to $o(N^{-3/2})$ and $O(N^{-3/2})$ on both sides, is $O(N^{-3/2})$ inside. So $T=O(N^{-3/2})$ inside and $\int T=o(N^{-5/2})$ over the cluster. As $F''$ is $O(N^{-5/2})$ on both sides, the total $H$ mass is $O(N^{-5/2})$, and so is the total $B$ mass. Therefore $S$ changes by $O(N^{-5/2})$ and $T$ by $O(N^{-5/2})+\int4|S|=o(N^{-3/2})$. In the limit $\sigma$ and $f'''$ are the same on both sides. $F''$ is $O(N^{-5/2})$ inside, so $f$ and $f'$ are continuous at $p$. The jump of $f''$ is nonpositive. In the same way positions approached only by list 2 give a nonnegative jump of $f''$ and nothing else.

Let $\varsigma$ be the number of limit positions approached by both lists. They cut $[-R,R]$ into at most $\varsigma+1$ parts. On the $i$-th part the limit $f$ has constant $f''''=48\sigma^{(i)}$, $\sigma^{(i)}\ge\sigma_j$, $|f|\le1$, and jumps of $f''$ only, $m_{1,i}$ down and $m_{2,i}$ up. After scaling it is a cell function, and Lemma 4 bounds the length of the part by $\sigma_j^{-1/4}h(m_{1,i},m_{2,i})$. No matching between parts is used. A position approached by both lists uses at least one endpoint of each, so $n_1(\mathcal I)+1\ge\sum_i(1+m_{1,i})$ and $n_2(\mathcal I)+1\ge\sum_i(1+m_{2,i})$. (If there are fewer than $\varsigma+1$ parts, this only helps.) By Lemma 6
$$\psi(n_1(\mathcal I)+1,n_2(\mathcal I)+1)\ge\sum_i h(m_{1,i},m_{2,i})\ge2R\sigma_j^{1/4},$$
a contradiction. The claim holds.

Tile $O_j$ by $\lfloor N|O_j|/2R\rfloor$ disjoint intervals $\mathcal I$, add with superadditivity and divide by $N$. With $N\to\infty$ and then $R\to\infty$ this gives $\psi(\mu^+(O_j),\mu^-(O_j))\ge|O_j|\sigma_j^{1/4}$. Add over $j$, using superadditivity and $\sum_j\mu^\pm(O_j)\le\mu^\pm([1,12]\setminus Z)\le1-\mu^\pm(Z)$. Since $|\bar k|$ oscillates by at most $\omega$ on $O_j$, the right side tends to $\Theta(\bar k)$ as the lengths, $Z'$ and $\delta_0$ tend to 0, and $\mu^\pm(Z)$ tends to $n_1,n_2$. $\square$

## 4. The limit problem and its reduction to two sites

Let $w(x)=(1+x)^2D(x)^{-2/3}$. It is decreasing (claim 3 checks that $G$, a multiple of $w^{-3/2}$, is increasing). Let $x_i$ be the atoms of $\lambda$, $p_i,q_i$ the masses of $\mathcal P,\mathcal Q$ there, $\nu_i^\pm=\mu^\pm(\{x_i\})$, $y_i^\pm=D(x_i)s_i^\pm$. Lemma 8 says $p_i\le Cw(x_i)\nu_i^+(y_i^+)^{2/3}$, and Hölder's inequality with exponents $5/3$ and $5/2$ gives
$$\sum_i\Big(\frac{p_i}{Cw(x_i)}\Big)^{3/5}\le n_1^{3/5}\Big(\sum_iy_i^+\Big)^{2/5},\qquad \sum_i\Big(\frac{q_i}{Cw(x_i)}\Big)^{3/5}\le n_2^{3/5}\Big(\sum_iy_i^-\Big)^{2/5}. \tag{7}$$
Since $\sum(y_i^++y_i^-)\le1$,
$$n_1^{-3/2}\Big(\sum_i\big(\tfrac{p_i}{Cw(x_i)}\big)^{3/5}\Big)^{5/2}+n_2^{-3/2}\Big(\sum_i\big(\tfrac{q_i}{Cw(x_i)}\big)^{3/5}\Big)^{5/2}\le1,\qquad \psi(1-n_1,1-n_2)\ge\Theta(\bar k). \tag{8}$$
(If $n_1=0$ then all $p_i=0$ and the term is read as 0.) Here $\bar k$ vanishes outside $[1,12]$, and moving left it rises by the atoms $p_i$ and falls by the atoms $q_i$. Let $k_8,k_9$ be the limits of $k(8),k(9)$. The rises and falls of $\bar k$ on the two sides of 8, or of 9, are sums of atoms, where the atom at 8, or 9, is divided between the sides.

Put $g=G^{2/5}$, so that $w(8)/w(x)=g(s)^{5/3}$ and $(w(8)/w(x))^{3/5}=g(s)$, $s=\sqrt{1+x}$. These are used for $s\in[\sqrt2,\sqrt{10}]$.

**Lemma 10.** $g$ is convex and increasing on $[\sqrt2,\sqrt{10}]$.

This is the positivity on $X=s^2\in[2,10]$ of two explicit polynomials with rational coefficients. Claim 3 of the program proves it with exact Bernstein coefficients.

**Lemma 11.** Suppose $\bar k$, moving left, goes from the value $V>0$ at $x_0\in\{8,9\}$ to $0$ at 1. Put $s_0=\sqrt{1+x_0}$. There is $\bar s\in[\sqrt2,s_0]$ with
$$\sum_{x_i\le x_0}\Big(\frac{q_i w(8)}{w(x_i)}\Big)^{3/5}\ge V^{3/5}g(\bar s),\qquad \int_1^{x_0}|\bar k|^{1/4}(1+x)^{-1/2}dx\ge2V^{1/4}(s_0-\bar s).$$

*Proof.* Let $m(x)=\min(V,\inf_{[x,x_0)}\bar k)^+$. It falls from $V$ to 0 moving left, only by atoms $V\beta_i\le q_i$ at sites $x_i$, $\sum\beta_i=1$, and $m\le|\bar k|$. With $s_i=\sqrt{1+x_i}$ and $\bar s=\sum\beta_is_i$, convexity gives $\sum\beta_i^{3/5}g(s_i)\ge\sum\beta_ig(s_i)\ge g(\bar s)$. As $ds=\frac12(1+x)^{-1/2}dx$ and $(m/V)^{1/4}\ge m/V$, the integral is at least $2V^{1/4}\int(m/V)ds=2V^{1/4}\sum\beta_i(s_0-s_i)$. $\square$

For $P,Q\ge0$ and $\tau\ge0$ let $\mathcal M(P,Q,\tau)=\min\{Pn_1^{-3/2}+Qn_2^{-3/2}:\ n_i\in(0,1],\ \psi(1-n_1,1-n_2)\ge\tau\}$, and $+\infty$ if no such $n$ exist. It is symmetric in $P,Q$ and nondecreasing in all variables.

**Lemma 12.** At a minimiser with $P,Q>0$, $n_1/n_2\le\max(1,P/Q)^{2/5}$.

*Proof.* Let $n_1>n_2$, that is $1-n_1<1-n_2$. As $\psi$ is symmetric and concave it does not decrease when $(1-n_1,1-n_2)$ moves towards the diagonal along $(1,-1)$. So $(n_1-t,n_2+t)$ is admissible for small $t>0$, and minimality gives $Pn_1^{-5/2}\ge Qn_2^{-5/2}$. $\square$

Since $(Cw(8))^{3/2}=2k_0^{3/2}$, (1) says that $V=\rho k_0$ is **feasible**: for some $s\in[\sqrt2,3]$
$$V^{3/2}\mathcal M\big(1,G(s),2\kappa_cV^{1/4}(3-s)\big)\le(Cw(8))^{3/2},\qquad\kappa_c=(3c^{-2/3})^{1/4}. \tag{9}$$
If $V$ is feasible so is every smaller positive value, and the largest feasible $V=:V_{\max}$ exists by compactness.

**Proposition 13.** $|\alpha_9k_9-\alpha_8k_8|\le\alpha_8V_{\max}$.

*Proof.* Replacing $\bar k$ by $-\bar k$ exchanges the lists and preserves (8). Let $\varepsilon=\alpha_9/\alpha_8-1=0.03797\ldots$, $G_9=G(\sqrt{10})=1.534\ldots$, $g_9=G_9^{2/5}$.

*Case A: the value is at most $\alpha_8|k_8|$.* This covers $k_8,k_9$ of equal sign when $\alpha_8|k_8|\ge\alpha_9|k_9|$. Let $V=k_8>0$. The rises on $[8,12]$ add up to at least $V$ and $w\le w(8)$ there, so $\sum(p_iw(8)/w(x_i))^{3/5}\ge V^{3/5}$. Lemma 11 with $x_0=8$ handles the falls. (8) becomes (9) with $s=\bar s$.

*Case C: equal signs and $\alpha_9|k_9|\ge\alpha_8|k_8|$.* Let $V=k_9>0$. The rises are on $[9,12]$ and Lemma 11 applies with $x_0=9$. So $V^{3/2}\mathcal M(G_9,G(\bar s),2\kappa_cV^{1/4}(\sqrt{10}-\bar s))\le(Cw(8))^{3/2}$. We show that $V'=(1+\varepsilon)V$ is feasible.
If $\bar s\ge3$, take $s=3$. Then $\mathcal M(1,1,0)=2$, and $2(1+\varepsilon)^{3/2}<G_9+1\le G_9+G(\bar s)$.
If $\bar s<3$, let $s'=\max(\sqrt2,\,3-(1+\varepsilon)^{-1/4}(\sqrt{10}-\bar s))$. The transport load of $(V',s')$ is not larger, so the minimiser $n$ of the given problem is admissible. It is enough that $(1+\varepsilon)^{3/2}[n_1^{-3/2}+G(s')n_2^{-3/2}]\le G_9n_1^{-3/2}+G(\bar s)n_2^{-3/2}$. For $\bar s\ge1.5625$ claim 3 checks $(1+\varepsilon)^{3/5}g(s')<g(\bar s)$, and $(1+\varepsilon)^{3/2}<G_9$. For $\bar s<1.5625$ we have $s'<1.4155$ and $(1+\varepsilon)^{3/2}G(s')<0.00093$. By Lemma 12 $(n_1/n_2)^{3/2}\le(G_9/G(\sqrt2))^{3/5}$, and claim 3 checks $0.00093\,(G_9/G(\sqrt2))^{3/5}<G_9-(1+\varepsilon)^{3/2}$.

*Case B: opposite signs.* Let $k_9=b>0$, $k_8=-a<0$, $V=a+b$, $t=b/V\in(0,1)$. (The other sign is symmetric, and $b=0$ or $a=0$ is in A or C.) Moving left, $\bar k$ rises by at least $b$ on $[9,12]$, falls by at least $V$ on $[8,9]$, where $w\le w(8)$, and rises from $-a$ to 0 on $[1,8]$. Lemma 11 for $-\bar k$ gives $\bar s\in[\sqrt2,3]$, and with $g_1=g(\bar s)$, $\mathsf P=(t^{3/5}g_9+(1-t)^{3/5}g_1)^{5/2}$,
$$V^{3/2}\mathcal M\big(\mathsf P,1,2\kappa_c((1-t)V)^{1/4}(3-\bar s)\big)\le(Cw(8))^{3/2}.$$
The value is $\alpha_9b+\alpha_8a=\alpha_8V'$ with $V'=(1+\varepsilon t)V$. We show that $V'$ is feasible. Let $\lambda=((1-t)/(1+\varepsilon t))^{1/4}$ and $s'=3-\lambda(3-\bar s)\in[\bar s,3]$. The load is the same. By convexity $g(s')\le g':=\lambda g_1+1-\lambda$. By Lemma 12 $(n_1/n_2)^{3/2}\le\max(1,\mathsf P)^{3/5}$ at the minimiser. So it is enough that
$$\mathsf P-(1+\varepsilon t)^{3/2}g'^{5/2}\ \ge\ \big((1+\varepsilon t)^{3/2}-1\big)\max(1,\mathsf P)^{3/5}\qquad(0<t\le1,\ g(\sqrt2)\le g_1\le1). \tag{10}$$
(By the symmetry of $\mathcal M$ this gives feasibility with the roles of $n_1,n_2$ exchanged.) For $t\ge0.01$ claim 3 checks (10) with interval boxes. For $t\le0.01$: $(1-t)^{3/5}\ge1-t$ gives $\mathsf P^{2/5}\ge g_1+t^{3/5}(g_9-t^{2/5})$. From $\lambda\ge\lambda^4\ge1-(1+\varepsilon)t$ we get $g'\le g_1+1.04t$. So $\mathsf P^{2/5}-g'\ge t^{3/5}(1.18-2.04\cdot0.1585)\ge0.85t^{3/5}$, and by convexity of $z^{5/2}$, with $g'\ge g_1\ge0.0592$, $\mathsf P-g'^{5/2}\ge\frac52g'^{3/2}\cdot0.85t^{3/5}\ge2.125\cdot0.0592^{3/2}t^{3/5}$. On the other side $(1+\varepsilon t)^{3/2}-1\le0.058t$, $\mathsf P\le(1+1.187\cdot0.01^{3/5})^{5/2}\le1.2$ and $g'^{5/2}\le\mathsf P$, so $((1+\varepsilon t)^{3/2}-1)(g'^{5/2}+\max(1,\mathsf P)^{3/5})\le0.135t$. Since $2.125\cdot0.0592^{3/2}\cdot0.01^{-2/5}>0.135$, (10) follows. $\square$

**Upper bound.** Choose the pairs so that $|Y-\tilde Y|/L$ approaches $\limsup M_N(\epsilon)/L$. By (2) and Proposition 13 the limit is at most $2\alpha_8V_{\max}=\frac{1024}{729}k_0\rho(c)=\rho(c)K$.

## 5. Matching sequences of fits

It is enough to treat strictly feasible data. If $\rho$ satisfies (1) with $s<3$, then every smaller $\rho$ satisfies both inequalities strictly, and after a small change $s>\sqrt2$ and $n_i<1$. If the maximum is $\rho=1$ at $s=3$, then every $\rho<1$ is strictly feasible with $s<3$ close to 3 and $n_1=n_2<1$ close to 1. So fix $\rho$, $s\in(\sqrt2,3)$, $n_i\in(0,1)$ with strict inequalities, and put $x_1=s^2-1\in(1,8)$, $V=\rho k_0$, $r_i=1-n_i$. We build fits with $\liminf|Y-\tilde Y|/L\ge(1-\kappa)^{1/3}\rho K$ for every small $\kappa>0$.

We prescribe a step function $S$ with $J(1)=0$ supported in $[1,12]$ and a compactly supported $C^1$ function $F$ with $F'''=12T$ off finitely many knots. Then $B=-dS$, $H(\{x\})=-\frac12[F'']_x$, $A=H-PB$ define signed atoms, and by Lemma 1(a) $F$ is their $(E-\tilde E)/W$, because both sides have the same third derivative and vanish near 13. Positive parts go to list 1, negative parts to list 2.

**Plateau.** On an interval where $S$ is constant and $T$ has constant sign take $M$ consecutive steps of length $h$. With $z\in[0,1]$ the local coordinate, $B_3=z^3-\frac32z^2+\frac12z$ and $B_4=z^2(1-z)^2$ (so $B_4'=4B_3$), put
$$F=2h^3T\,B_3(z)-\tfrac32h^4T'\,B_4(z).$$
Then $F'=2h^2TB_3'-4h^3T'B_3$, $F''=2hTB_3''-2h^2T'B_3'$, $F'''=12T$. At the nodes $F=0$, $F'=h^2T$, and $F''$ jumps by $-12hT$. So for $T>0$ all interior atoms are allowed atoms of list 1, and for $T<0$ of list 2. Moreover $|F|\le h^3(\max|T|/(6\sqrt3)+O(h|T'|))$. At both ends add a cap of length $\nu h$ that brings $F,F'$ to 0.

**Caps.** On an interval of length $l$ with given affine $T$ and given values and slopes at both ends, there is one solution of the form $F_0+F_0't+6\int_0^t(t-\tau)^2T(\tau)d\tau+c_0t^2+c_1(t-l/2)_+^2$, because the matrix of the end conditions for $l^2(c_0,c_1)$ is $\begin{pmatrix}1&1/4\\2&1\end{pmatrix}$ with determinant $\frac12$. It uses three locations. For plateau caps $|F|\le C\nu h^3\max|T|$, which is below the plateau bound for small fixed $\nu$.

**Step 1. Plateau at 8.** Let $y_8=\frac12\rho^{3/2}n_1^{-3/2}$ and $S=s_8=y_8/D(8)$ on $[8,8+l_8)$, $l_8=(M_1+2\nu)h$, $M_1=\lfloor n_1N\rfloor$, with $h$ chosen so that $|F|\le(1-\kappa)\epsilon/W$ is sharp to leading order. Here $T=(1+x)s_8-3J>0$. Since $h=(1+o(1))(1-\kappa)^{1/3}C\delta s_8^{-1/3}/9$,
$$k(8)=\frac{729\,s_8l_8}L\to(1-\kappa)^{1/3}C\cdot81\,n_1s_8^{2/3}=(1-\kappa)^{1/3}Cw(8)n_1y_8^{2/3}=(1-\kappa)^{1/3}V=:V_\kappa .$$

**Step 2. Transport from 8 to near $x_1$.** Suppose $r_1\le r_2$, and let $\mu=r_2/r_1-1$. (If $r_1>r_2$ use cells of type $(m,0)$ in the same way.) By the definition of $\hat a$ there are integers $m\le m'$ and $\beta\in[0,1]$ with $(1-\beta)m+\beta m'\le\mu$ and $(1-\beta)a(m)+\beta a(m')$ as close to $\hat a(\mu)$ as we like. We use cells of types $(0,m)$ and $(0,m')$, evenly mixed in proportions $1-\beta,\beta$. We go from right to left. Let $e(p)=(1-\kappa)\epsilon/W(p)$.

*One cell.* Let $p$ be its right end, and let $J(p)\asymp L$ be known. Let $f=f^*$ be its cell function on $[-a(m_2),a(m_1)]$, continued by its end quartics, and let $u_R$ near $a(m_1)$ be a given number. Choose $l$ as the solution of
$$J(p)=e(p)\,l^{-4}\Big[\frac{1+p}3-\frac43\,l\,u_R\Big].$$
The right side decreases from $\infty$ to 0 on $0<l<(1+p)/(4u_R)$, so $l$ is unique, and $l\asymp N^{-1}$. Put $z=p-lu_R$ and $S=e(p)l^{-4}$ on the cell. The equation says $(1+z)S=3J(z)$, that is $T(z)=0$, so $T=4S(x-z)$ exactly on the cell. Then
$$F(x)=e(p)\,f\big((x-z)/l\big)\quad\text{satisfies}\quad F'''=48S(x-z)=12T,\qquad |F|\le e(p)\le(1-\kappa)\epsilon/W(x).$$
The interior knots carry $B=0$ and $H=O(\epsilon N^2)$. Down-jumps of $F''$ belong to list 1, up-jumps to list 2.

*Joining two cells.* Let the right cell have data $z_r,l_r,S_r,e_r$ and function $F_r$, with nominal left end $x_r=z_r-l_ra(m_2)$. Put $p=x_r-N^{-9/4}$, and let $p$ be the right end of the next cell, with $u_R<a(m_1)$ the number near $a(m_1)$ for which $f(u_R)=e_r/e(p)$. This ratio is $1-O(1/N)$ because $W$ is increasing. The slope of $f$ at its ends is not 0, so $u_R=a(m_1)-O(1/N)$. Extend $S=S_r$ and the end quartic of $F_r$ to $[p,x_r]$. The next cell gives $F_l$ on the left of $p$ with $F_l(p)=e_r$ and slope $g_l=F_l'(p)\asymp\epsilon N$. Since $F_r(x_r)=e_r$ and $F_r'(x_r)\asymp-\epsilon N$, we have $\Delta:=F_r(p)-e_r\asymp\epsilon N\cdot N^{-9/4}>0$. Put
$$\tau=\frac{2\Delta}{g_l-F_r'(p)}\asymp N^{-9/4},\quad q=p+\tau,\quad A_0=-\Delta/\tau^2\asymp-N^{-5/4},\quad F=F_r+A_0(x-q)^2\ \text{on }[p,q].$$
Then $F(p)=e_r=F_l(p)$ and $F'(p)=F_r'(p)-2A_0\tau=g_l$, so $F\in C^1$, and $F'''=12T$ on $[p,q]$. On $[p,q]$ $|F|\le e_r(1+O(N^{-5/4}))$. The atoms are:

* at $q$: $B=0$ and $H=-\frac12(-2A_0)=A_0<0$, an allowed atom of list 2,
* at $p$: $B=S_l-S_r=:\beta_p$ and $H=\frac12(F_l''-F_r'')(p)-A_0\ge c_1N^{-5/4}$ for large $N$.

Here $S_l=3J(z_l)/(1+z_l)>3J(z_r)/(1+z_r)=S_r$, because $S>0$ makes $J$ decreasing. So $\beta_p>0$, and $\beta_p=O(L/N)=O(N^{-3/2})$. Hence $A(\{p\})=H-P(p)\beta_p>0$ for large $N$, and $p$ is an endpoint of list 1 only. A junction therefore costs one endpoint in each list.

*Ends.* At the right end of the first cell and the left end of the last cell put caps of length $\varpi l$ with a small constant $\varpi$, leading from $F=e$ and the slope of the cell to $F=F'=0$. In the first cell $S$ is constant on the cell and its cap, and in the equation for $l$ the number $u_R$ is replaced by $a(m_1)+\varpi$. In a cap the slope and the $T$ term change $F$ by $O(\varpi e)$, and the rest is the monotone quadratic step from $e$ to 0. So $|F|\le(1+O(\varpi))e\le(1-\kappa/2)\epsilon/W$. At the points where two capped pieces meet, $F=F'=0$ on both sides and the atoms add. This costs $O(1)$ endpoints.

*Size of $k$ and count.* On the transport interval $T=O(L/N)$, so by Lemma 1(b) $k$ changes by $O(1/N)$ and equals $V_\kappa+o(1)$. Hence $S=3V_\kappa L(1+x)^{-4}(1+o(1))$ and $l=N^{-1}(1-\kappa)^{1/4}\sigma(x)^{-1/4}(1+o(1))$ with $\sigma=3V_\kappa c^{-2/3}(1+x)^{-2}$. A cell of type $(0,m)$ has length $l(\sqrt2+a(m))(1+o(1))$. So the number of cells is
$$N\,\frac{(1-\kappa)^{-1/4}\int_{x_1}^8\sigma^{1/4}dx+o(1)}{\sqrt2+(1-\beta)a(m)+\beta a(m')},\qquad\int_{x_1}^8\sigma^{1/4}dx=2(3c^{-2/3}V_\kappa)^{1/4}(3-s)\le2(3k_0\rho)^{1/4}c^{-1/6}(3-s)<\psi(r_1,r_2)=r_1[\sqrt2+\hat a(\mu)].$$
For small $\kappa$ and a good approximation of $\hat a(\mu)$ it is at most $(1-c_2)r_1N$ with $c_2>0$. List 1 uses one endpoint per cell and list 2 uses $1+m$ or $1+m'$, on average at most $1+\mu$. So the transport uses at most $(1-c_2)r_1N+O(1)$ and $(1-c_2)r_2N+O(1)$ endpoints.

**Step 3. Plateau at $x_1$.** Stop the transport at a cap end $x_e\to x_1$, $x_e>x_1$. On $[x_e-l_1,x_e)$ put $S=-s_1$ with $s_1l_1=J(x_e)$, so $J=0$ on the left of it, exactly. Use $M_2=\lfloor n_2N\rfloor$ steps, $l_1=(M_2+2\nu)h_1$, and choose $h_1$ so that $|F|\le(1-\kappa)\epsilon/W$ is sharp to leading order. The conditions are $s_1l_1=J(x_e)$ and $(1+x_1)^3s_1h_1^3=6\sqrt3(1-\kappa)\epsilon(1+o(1))$. They give $V_\kappa=(1-\kappa)^{1/3}C(1+x_1)^2n_2s_1^{2/3}(1+o(1))$, hence $s_1D(x_1)\to(V/(Cw(x_1)))^{3/2}n_2^{-3/2}=\frac12\rho^{3/2}G(s)n_2^{-3/2}=:y_1$. As $l_1=O(L)$ and $x_1>1$, the plateau lies in $[1,12]$. $T<0$ on it, so its interior atoms belong to list 2.

**Step 4. Equal yields.** $\int_0^{12}(E-\tilde E)dx=\int WF$ must be 0. The plateaus, caps and junctions contribute $o(\epsilon)$ to $\int WF$. On the cells $WF=(1-\kappa)\epsilon(1+o(1))f$, so by Lemma 7 the transport contributes at most $(0.6+o(1))(1-\kappa)\epsilon\cdot(8-x_1)\le(4.2+o(1))(1-\kappa)\epsilon$ in absolute value. Now fix a small $\varrho>0$ and add allowed atoms ($B=0$, $T$ unchanged) that produce $\zeta F_0$, $|\zeta|\le1$, where $F_0=\epsilon(1-\kappa)(1-x)^2$ on $[0,1]$ (one atom at 1), $F_0=0$ on $[1,8+\varrho]$, and on $[8+\varrho,12-\varrho]$ $F_0$ is a compactly supported $C^1$ piecewise quadratic with $0\le WF_0\le(1-\kappa)\epsilon$ and $\int WF_0\ge(4-5\varrho)(1-\kappa)\epsilon$. This needs a number of atoms that depends on $\varrho$ only. As $(1+x)^2(1-x)^2=(1-x^2)^2\le1$ with integral $8/15$ over $[0,1]$, $\int WF_0\ge(4.53-5\varrho)(1-\kappa)\epsilon$. This exceeds $(4.2+o(1))(1-\kappa)\epsilon$, so some $\zeta$ makes $\int WF$ exactly 0. The supports of $F_0$ and of the earlier $F$ meet in no interval, so $\|E-\tilde E\|_\infty\le(1-\kappa/2)\epsilon$ still holds.

**Step 5. Yield and positivity.** Both signed parts have the same yield, which is half of $\int d_Ad|A|+\int d_Bd|B|$. A plateau of height $s_i$ near $x$ has $B$ atoms $\pm s_i$ at its ends and compensating $A$ atoms $\mp Ps_i$, so by $d_B+Pd_A=D$ it costs $s_iD(x)+o(1)$ in each list. The other atoms of the plateaus have total mass $O(l_8+l_1)=o(1)$, those inside cells and caps $O(N\cdot\epsilon N^2)$, the junctions $O(N\cdot N^{-5/4})$, the $B$ atoms in the transport $O(L)$, and those of $F_0$ $O(\epsilon)$. All tend to 0. So both yields tend to at most $y_8+y_1=\frac12\rho^{3/2}(n_1^{-3/2}+G(s)n_2^{-3/2})<1$. Add the same allowed atom at 12 to both systems so that both yields are exactly 1. This does not change $E-\tilde E$ or $V-\tilde V$. Both fits are nonnegative by construction.

**Step 6. Count and value.** List 1 has at most $n_1N+(1-c_2)r_1N+O(1)\le N$ endpoints, and list 2 at most $n_2N+(1-c_2)r_2N+O(1)\le N$, for large $N$. (On the plateau at 8 the interior atoms are in list 1, on that at $x_1$ in list 2.) So the pair is admissible for $M_N(\epsilon)$. $J(9)=0$ for large $N$, and by (2) $|Y-\tilde Y|/L\to2\alpha_8V_\kappa=(1-\kappa)^{1/3}\rho K$. Let $\kappa\to0$, then let $\rho$ increase to $\rho(c)$. With Section 4 this proves Theorem 1. $\square$

## 6. Proof of Theorem 2 and the table

The load in (1) decreases in $c$ and increases in $\rho$. So $\rho(c)$ is nondecreasing, and $\rho(c)\ge1$ from $s=3$, $n_1=n_2=1$. As $G\le1$ on $[\sqrt2,3]$, exchanging $n_1,n_2$ shows that we may take $r_1\le r_2$.

**Facts about $\hat a$ (claim 2).** The increments $a(m+1)-a(m)$ decrease for $m<110$, and by Lemma 5(d) all later values lie below the line of slope $(4/v_{110})^{1/3}<a(51)-a(50)$ through $(110,a(110))$. So $\hat a$ is the piecewise linear interpolation of $a$ on $[0,50]$, and $\hat a'(0+)=B_0:=a(1)-\sqrt2$. Put $A_0^*=2\sqrt2-B_0$. The supergradients of $\psi$ on the diagonal are the convex combinations of $(A_0^*,B_0)$ and $(B_0,A_0^*)$.

**$\Phi=K$ for $c\le c_*$.** Let $\kappa_*=\frac{\sqrt2}3G'(3)$. For $c\le c_*$ and $\rho\ge1$ the load is at least $2\kappa_*(3-s)$, because $(3k_0)^{1/4}c_*^{-1/6}=\kappa_*$. We show that for $s<3$ and $\psi(r_1,r_2)\ge2\kappa_*(3-s)$ the cost $(1-r_1)^{-3/2}+G(1-r_2)^{-3/2}$ is at least 2. For $\rho>1$ (1) then fails, also at $s=3$.

*$s\ge2.84$.* There $G(s)\ge B_0/A_0^*$ (claim 4), so $\frac{2\sqrt2}{1+G}(1,G)$ is a supergradient of $\psi$ on the diagonal, and by homogeneity $\psi(r_1,r_2)\le\frac{2\sqrt2}{1+G}(r_1+Gr_2)$. With $\xi=G'(3)(3-s)$ we get $r_1+Gr_2\ge(1+G)\xi/3$, and by Cauchy-Schwarz $r_1^2+Gr_2^2\ge(1+G)\xi^2/9$. Since $(1-r)^{-3/2}\ge1+\frac32r+\frac{15}8r^2$,
$$\text{cost}-2\ \ge\ -(1-G)+(1+G)\Big(\frac\xi2+\frac{5\xi^2}{24}\Big).$$
$s^6$ times the right side is a polynomial with rational coefficients. It is $(3-s)^2$ times a polynomial that is positive on $[2.84,3]$ (claim 4, exact Bernstein coefficients).

*$\sqrt2\le s\le2.84$.* Put $q=r_2/r_1\ge1$. Then $r_1\ge2\kappa_*(3-s)/(\sqrt2+\hat a(q-1))$ and $r_2\ge qr_1$. The cost is increasing in $r_1,r_2$ and in $G$. Claim 4 verifies cost $>2$ on boxes in $(s,q)$, $q\le50$, with outward rounding. For $q\ge50$ it uses that $q/(\sqrt2+\hat a(q-1))$ is nondecreasing, because $\psi(1/q,1)$ is nonincreasing in $q$, so $r_2$ is at least its bound at $q=50$, and $r_1\ge0$.

**$\Phi>K$ for $c>c_*$.** Now $(3k_0)^{1/4}c^{-1/6}=\kappa<\kappa_*$. Take $\rho=1$ and $r_1=r_2=r=\kappa(3-s)/\sqrt2$, so that $\psi=2\sqrt2r$ is exactly the load. As $s\to3$ the cost is $(1+G)(1-r)^{-3/2}=2+(3-s)\big[-G'(3)+\tfrac{3\kappa}{\sqrt2}\big]+O((3-s)^2)$, and the bracket is negative because $\kappa<\frac{\sqrt2}3G'(3)$. So the cost is below 2 for some $s<3$. For $r_1=r_2=r(1+\theta')$ with small $\theta'>0$ both inequalities are strict, and they persist for some $\rho>1$.

**$c\to\infty$.** Since $\psi\ge0$ and $n_i\le1$, (1) gives $\rho^{3/2}(1+G(\sqrt2))\le2$. Conversely for $s=\sqrt2$ the load tends to 0, so $n_1=n_2\to1$ is admissible and $\rho(c)\to(2/(1+G(\sqrt2)))^{2/3}$. Here $G(\sqrt2)=\frac{729}8D(1)/D(8)$ with $D(1)=16/7$, $D(8)=8513536/35$. This proves Theorem 2. $\square$

**Table (claim 5).** The lower values are proved by a stored point $(s,r_1,q)$ for which both inequalities of (1) hold in interval arithmetic. For the upper values the box argument above shows cost$\cdot\rho^{3/2}>2$ for all $s\in[\sqrt2,3]$ and all $q\ge1$ at the stated $\rho$.

## 7. A finite example

`pair.json` holds an explicit pair built by the recipe of Section 5 with $N=987$, as dyadic rationals. Claim 6 checks in exact arithmetic, from the defining spectra, that both fits are nonnegative with yield exactly 1, that $\|E-\tilde E\|_\infty\le3.401421\cdot10^{-13}$ on $[0,12]$ and that $|Y-\tilde Y|\ge1.959380\cdot10^{-3}$. The ratio is $0.708K$ at $c\approx10.14$. Corrections of relative size $N^{-1/2}$ are still large at this $N$. For the same recipe in 60-digit arithmetic (not a proof) the ratio is $0.914K$, $1.061K$, $1.156K$ at $N=3000,10000,40000$ with $c$ between 10.3 and 10.6 and yields below 1. The limit there is about $1.31K$. These runs only illustrate the theorem.
E
grep -n ';' proof.md | head; date -u

description:
Write the full proof document
````

### TOOL RESULT  2026-12-27T12:39:35

````
Sun Dec 27 12:39:35 UTC 2026
````

### TOOL CALL Bash  2026-12-27T12:40:24

````
command:
cd /WORK/PC-9010222/out; cat > src/attack.py <<'E'
"""Random attack on the two-site reduction: maximise 2|a9 k(9)-a8 k(8)| over 7-site step functions k under the limit constraints."""
import sys, json, numpy as np
from scipy.optimize import minimize
c = float(sys.argv[1]); seed = int(sys.argv[2]); rng = np.random.default_rng(seed)
a = [1.4142135624, 2.5064330865, 3.4601823055, 4.3332997320, 5.1512934166, 5.9280777501, 6.6723031164, 7.3898192091, 8.0848205711, 8.7604477651, 9.4191316302, 10.0628038867]
D = lambda x: x**4*(11*x**3+77*x*x+217*x+175)/210
C = (6*3**.5)**(1/3); K = 1024*C/(9*(2*D(8.))**(2/3)); w = lambda x: (1+x)**2/D(x)**(2/3)
def value(v, n=7):
    """sites x_i (two pinned at 8 and 9), jumps, n1,n2. k(8),k(9) may take any value on the path at the site. Scale k until the constraints are tight"""
    x = 1+11/(1+np.exp(-v[:n])); x[0] = 8; x[1] = 9; n1, n2 = 1/(1+np.exp(-v[n:n+2])); J = v[n+2:2*n+2].copy(); up8, up9 = v[2*n+2], v[2*n+3]
    J -= J.mean()                                    # total rise equals total fall
    o = np.argsort(-x); x, J = x[o], J[o]; k = np.cumsum(J)
    # extra spikes at 8 and 9: rise and fall by |up| at the same site
    U = np.maximum(J, 0); V = np.maximum(-J, 0); i8, i9 = np.where(x == 8)[0][0], np.where(x == 9)[0][0]
    def edge(i, up):
        b = k[i-1] if i else 0.
        lo, hi = min(b, k[i]), max(b, k[i])
        U[i] += abs(up); V[i] += abs(up)
        return hi+up if up > 0 else lo+up
    k8, k9 = edge(i8, up8), edge(i9, up9)
    obj = 2*abs(.729*k9-(8/9)**3*k8)
    th = (3*c**(-2/3))**.25*np.sum(np.abs(k[:-1])**.25*2*(np.sqrt(1+x[:-1])-np.sqrt(1+x[1:])))
    y = np.sum((U/(C*w(x)))**.6)**2.5*n1**-1.5+np.sum((V/(C*w(x)))**.6)**2.5*n2**-1.5
    r1, r2 = 1-n1, 1-n2; m = min(r1, r2); psi = m*(a[0]+np.interp(max(r1, r2)/m-1, range(12), a))
    s = min(y**(-2/3), (psi/th)**4 if th > 0 else 9e9)
    return obj*s/K
best = 0
for _ in range(int(sys.argv[3])):
    v = np.concatenate([rng.normal(size=7)*3, rng.normal(size=2)*2, rng.normal(size=7)*rng.choice([.03, 1], size=7), rng.normal(size=2)*rng.choice([0, 1], size=2)])
    for _ in range(3):
        r = minimize(lambda z: -value(z), v, method='Nelder-Mead', options=dict(maxiter=5000, maxfev=5000, adaptive=True)); v = r.x
    best = max(best, -r.fun)
print('c', c, 'seed', seed, 'best found', best)
E
for c in 0.004 1 10; do for s in 1 2 3 4; do OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1 & done; done
(time timeout 170 python3 -I verify.py > check_output.txt 2>&1; echo exit $? >> ../runs/vexit) 2> ../runs/vtime.log &
wait; cat runs/attack_*.log; cat check_output.txt; grep real ../runs/vtime.log; tail -n1 ../runs/vexit
python3 -I /TOOLS/list_issues.py PC-91150 | head; python3 -I /TOOLS/list_issues.py PC-9010222 | head -5

description:
Attack the reduction from random starts, run the full verifier, recheck issues

timeout:
240000
````

### TOOL CALL Bash  2026-12-27T12:40:27

````
command:
cd /WORK/PC-9010222; T=/TOOLS; (timeout 90 python3 -I $T/list_issues.py PC-91150 --comments 10222 2>&1 | tail -n 25 | cut -c1-600 > runs/com.log) & (timeout 90 python3 -I $T/list_citing.py 1106.0687 --grep conversion,endpoint,inversion,branch 2>&1 | tail -n 15 | cut -c1-220 > runs/cit1.log) & (timeout 90 python3 -I $T/list_citing.py 1904.07791 --grep conversion,endpoint,inversion,branch 2>&1 | tail -n 8 | cut -c1-220 > runs/cit2.log) & (timeout 60 curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.github.com/repos/DelicateNorman/beta-bin-resolution/commits | grep -E '"(sha|date)"' | head -8 > runs/repo.log) & wait; for f in com cit1 cit2 repo; do echo "== $f"; cat runs/$f.log; done

description:
Recheck proposal thread, citing papers and the proposers' repository
````

### TOOL CALL WebSearch  2026-12-27T12:40:28

````
query:
beta spectrum conversion virtual branches error bound number of endpoints N sup-norm electron spectrum antineutrino bin sharp constant critical scaling N^{-9/2}

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T12:40:29

````
query:
monospline least uniform norm jumps only in second derivative quartic sign restricted knots longest interval equioscillation Birkhoff monosplines

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T12:40:30

````
query:
doctoral thesis OR github.io OR Zenodo reactor antineutrino conversion method ill-posed inversion finite virtual branches rigorous bound uniqueness modulus of continuity

mode:
standard
````

### TOOL RESULT  2026-12-27T12:40:58

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[5]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[6]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[7]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[8]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[9]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[10]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[11]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[12]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[4]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I src/attack.py $c $s 25 > runs/attack_${c}_$s.log 2>&1
[13]+  Done                    ( time timeout 170 python3 -I verify.py > check_output.txt 2>&1; echo exit $? >> ../runs/vexit ) 2> ../runs/vtime.log
c 0.004 seed 1 best found 0.9841514762053425
/WORK/PC-9010222/out/src/attack.py:10: RuntimeWarning: overflow encountered in exp
  x = 1+11/(1+np.exp(-v[:n])); x[0] = 8; x[1] = 9; n1, n2 = 1/(1+np.exp(-v[n:n+2])); J = v[n+2:2*n+2].copy(); up8, up9 = v[2*n+2], v[2*n+3]
c 0.004 seed 2 best found 0.9863960980463479
c 0.004 seed 3 best found 0.9836960746981221
/WORK/PC-9010222/out/src/attack.py:10: RuntimeWarning: overflow encountered in exp
  x = 1+11/(1+np.exp(-v[:n])); x[0] = 8; x[1] = 9; n1, n2 = 1/(1+np.exp(-v[n:n+2])); J = v[n+2:2*n+2].copy(); up8, up9 = v[2*n+2], v[2*n+3]
c 0.004 seed 4 best found 0.9928328434926706
c 10.0 seed 1 best found 1.1956138164761096
/WORK/PC-9010222/out/src/attack.py:10: RuntimeWarning: overflow encountered in exp
  x = 1+11/(1+np.exp(-v[:n])); x[0] = 8; x[1] = 9; n1, n2 = 1/(1+np.exp(-v[n:n+2])); J = v[n+2:2*n+2].copy(); up8, up9 = v[2*n+2], v[2*n+3]
c 10.0 seed 2 best found 1.2368248708958307
/WORK/PC-9010222/out/src/attack.py:10: RuntimeWarning: overflow encountered in exp
  x = 1+11/(1+np.exp(-v[:n])); x[0] = 8; x[1] = 9; n1, n2 = 1/(1+np.exp(-v[n:n+2])); J = v[n+2:2*n+2].copy(); up8, up9 = v[2*n+2], v[2*n+3]
c 10.0 seed 3 best found 1.2226447089632206
/WORK/PC-9010222/out/src/attack.py:10: RuntimeWarning: overflow encountered in exp
  x = 1+11/(1+np.exp(-v[:n])); x[0] = 8; x[1] = 9; n1, n2 = 1/(1+np.exp(-v[n:n+2])); J = v[n+2:2*n+2].copy(); up8, up9 = v[2*n+2], v[2*n+3]
c 10.0 seed 4 best found 1.1599430314451287
c 1.0 seed 1 best found 1.1009419825575908
c 1.0 seed 2 best found 0.9907858486950347
/WORK/PC-9010222/out/src/attack.py:10: RuntimeWarning: overflow encountered in exp
  x = 1+11/(1+np.exp(-v[:n])); x[0] = 8; x[1] = 9; n1, n2 = 1/(1+np.exp(-v[n:n+2])); J = v[n+2:2*n+2].copy(); up8, up9 = v[2*n+2], v[2*n+3]
c 1.0 seed 3 best found 0.9972944686038602
/WORK/PC-9010222/out/src/attack.py:10: RuntimeWarning: overflow encountered in exp
  x = 1+11/(1+np.exp(-v[:n])); x[0] = 8; x[1] = 9; n1, n2 = 1/(1+np.exp(-v[n:n+2])); J = v[n+2:2*n+2].copy(); up8, up9 = v[2*n+2], v[2*n+3]
c 1.0 seed 4 best found 1.005418410566095
interval self-test: ok
CLAIM 1: PASS  spectral identities exact, control with altered D rejected: True  (0 s)
CLAIM 2: PASS  a(0)=1.414213562 a(1)=2.506433086 a(2)=3.460182305 a(3)=4.
[... 968 more characters cut ...]
````

### TOOL RESULT  2026-12-27T12:41:47

````
[1]   Done                    ( timeout 90 python3 -I $T/list_issues.py PC-91150 --comments 10222 2>&1 | tail -n 25 | cut -c1-600 > runs/com.log )
[4]+  Done                    ( timeout 60 curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.github.com/repos/DelicateNorman/beta-bin-resolution/commits | grep -E '"(sha|date)"' | head -8 > runs/repo.log )
[2]-  Done                    ( timeout 90 python3 -I $T/list_citing.py 1106.0687 --grep conversion,endpoint,inversion,branch 2>&1 | tail -n 15 | cut -c1-220 > runs/cit1.log )
[3]+  Done                    ( timeout 90 python3 -I $T/list_citing.py 1904.07791 --grep conversion,endpoint,inversion,branch 2>&1 | tail -n 8 | cut -c1-220 > runs/cit2.log )
== com
0 issue(s) name PC-91150
== cit1
== public issues that name 1106.0687: 0
== papers that cite 1106.0687 (INSPIRE only, the list can be incomplete, so add a web search for the title): 250, 2 with conversion/endpoint/inversion/branch
  2026-01-07  Estimating JUNO’s Sensitivity to Solar Neutrino-to-antineutrino Conversion and Neutrino Magnetic Moments  2601.03502
  2023-03-27  Model for the Conversion of Beta Spectra from Fission Products of Uranium and Plutonium Isotopes into Antineutrino Spectra  
== cit2
== public issues that name 1904.07791: 0
== papers that cite 1904.07791 (INSPIRE only, the list can be incomplete, so add a web search for the title): 18, 0 with conversion/endpoint/inversion/branch
== repo
[{"sha":"a1614778fec3ae8f20ea945d047fac1ecb468703","node_id":"C_kwDOWjPYbNoAKGExNjE0Nzc4ZmVjM2FlOGYyMGVhOTQ1ZDA0N2ZhYzFlY2I0Njg3MDM","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-27T04:55:28Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-27T04:55:28Z"},"message":"Bound the error of beta-spectrum conversion with a finite endpoint budget","tree":{"sha":"fdab785edd6cda77727acc4dda68d2c486c63fb5","url":"https://api.github.com/repos/DelicateNorman/beta-bin-resolution/git/trees/fdab785edd6cda77727acc4dda68d2c486c63fb5"},"url":"https://api.github.com/repos/DelicateNorman/beta-bin-resolution/git/commits/a1614778fec3ae8f20ea945d047fac1ecb468703","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/beta-bin-resolution/commits/a1614778fec3ae8f20ea945d047fac1ecb468703","html_url":"https://github.com/DelicateNorman/beta-bin-resolution/commit/a1614778fec3ae8f20ea945d047fac1ecb468703","comments_url":"https://api.github.com/repos/DelicateNorman/beta-bin-resolution/commits/a1614778fec3ae8f20ea945d047fac1ecb468703/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/follower
[... 694 more characters cut ...]
````

### TOOL RESULT  2026-12-27T12:41:53

````
Web search results for query: "beta spectrum conversion virtual branches error bound number of endpoints N sup-norm electron spectrum antineutrino bin sharp constant critical scaling N^{-9/2}"

Links: [{"title":"Light Sterile Neutrinos: A White Paper","url":"https://arxiv.org/pdf/1204.5379"},{"title":"Conversion of electron spectrum associated with fission into the antineutrino spectrum","url":"https://arxiv.org/pdf/0708.0556"},{"title":"High Energy Physics - Phenomenology","url":"https://web3.arxiv.org/abs/1904.07791"},{"title":"conflux.readthedocs.io","url":"https://conflux.readthedocs.io/en/latest/_sources/autoapi/conflux/ConversionEngine/index.rst.txt"},{"title":"conflux.readthedocs.io","url":"https://conflux.readthedocs.io/en/stable/autoapi/conflux/ConversionEngine/index.html"},{"title":"Measurement of the 171Tm beta spectrum","url":"https://arxiv.org/pdf/2307.09870"},{"title":"Radiative Correction to the anti-nu_e (nu_e) Spectrum in beta-Decay","url":"https://arxiv.org/pdf/1105.2842"},{"title":"Virtual bound levels in a gap of the essential spectrum of the Schroedinger operator with a weakly perturbed periodic potential","url":"https://arxiv.org/pdf/1505.07381"},{"title":"New Realization of the Conversion Calculation for Reactor Antineutrino Fluxes","url":"https://arxiv.org/pdf/1904.07791"},{"title":"Boundary R\\'enyi oscillations in the open XX chain","url":"https://arxiv.org/pdf/2604.05356"}]

The single search did not turn up the specific result you're after: no sharp constant, no sup-norm error bound in terms of the number of endpoints N, and no N^{-9/2} scaling. The results cover the general conversion method, though.

- **Virtual branches:** The Huber-Schreckenbach-style procedure fits a set of "virtual" beta branches to the electron spectrum, then converts each one to an antineutrino branch by substituting E_e with E_0 − E_ν. One white paper cites 30 virtual branches, with an estimated conversion error of 3–4% (90% CL) ([arxiv.org/pdf/1204.5379](https://arxiv.org/pdf/1204.5379)).
- **Error bound:** A separate study concludes the conversion can reach an error of about 1% under certain conditions ([arxiv.org/pdf/1105.2842](https://arxiv.org/pdf/1105.2842)). That paper does not give a formula in N, so it doesn't settle the scaling question.
- **Number of branches:** A 2007 paper treats the number of assumed branches n as a free parameter, optimized so the fitted electron spectrum matches the data ([arxiv.org/pdf/0708.0556](https://arxiv.org/pdf/0708.0556)). It works in terms of allowed-shape decays and doesn't derive an error bound.
- **Forbidden transitions:** A 2019 paper proposes a conversion with both allowed and forbidden virtual branches, arguing that ignoring shape differences biases the results ([arxiv.org/pdf/1904.07791](https://arxiv.org/pdf/1904.07791)).

For the N^{-9/2} sup-norm result, I'd try searching for the mathematical framing directly, such as the approximation theory or regularity of the conversion integral, or the author names of the conversion error analysis. Those results aren't in this batch.


````

### TOOL RESULT  2026-12-27T12:41:53

````
Web search results for query: "doctoral thesis OR github.io OR Zenodo reactor antineutrino conversion method ill-posed inversion finite virtual branches rigorous bound uniqueness modulus of continuity"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-ph/0403207"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1106.0687"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/0708.0556"},{"title":"High Energy Physics - Phenomenology","url":"https://web3.arxiv.org/abs/1904.07791"},{"title":"link.aps.org","url":"https://link.aps.org/doi/10.1103/PhysRevLett.119.112501"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1904.07791v1"},{"title":"aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevLett.119.112501"},{"title":"s3.cern.ch","url":"https://s3.cern.ch/inspire-prod-files-1/1746a7471ef6ccbb33c9b80cd0548774"},{"title":"Conversion of electron spectrum associated with fission into the antineutrino spectrum","url":"https://www.osti.gov/biblio/21062006"},{"title":"Improved Measurement of the Reactor Antineutrino Flux and Spectrum at Daya Bay","url":"https://arxiv.org/pdf/1607.05378"}]

I ran one search. It found no doctoral thesis, github.io page, or Zenodo record that proves a rigorous bound or uniqueness result with a modulus of continuity for this inversion. The results are mostly physics papers on the conversion method, which is the standard approach for turning measured electron spectra into reactor antineutrino spectra.

- **Ill-posedness is recognized in the literature.** A Ukrainian study of reactor-core neutrino diagnostics says the linear systems are ill-conditioned, so solutions can be unstable, and it uses Tikhonov regularization to handle this. It describes the system as ill-conditioned, with solutions that may be unstable to small input changes, and puts the problem in the ill-posed class, where Tikhonov regularization was used.
- **Regularization is the usual fix.** A Daya Bay analysis notes that simple inversion yields unstable results and uses singular value decomposition regularization instead.
- **Virtual branches.** Li and Zhang (arXiv:1904.07791, published in Phys. Rev. D) propose a conversion method that uses both allowed and forbidden virtual branches, and they report that the new realization can largely reduce the rate and spectral bias. Their approach is empirical and does not give a rigorous bound.
- **Fit-based approaches.** A 2011 paper on inverting the ILL beta spectra says a fit using only virtual beta branches with a judicious choice of the effective nuclear charge provides results with a minimal bias. The same paper quantifies bias and statistical errors with Monte Carlo simulations, not with analytic bounds.
- **Systematic uncertainty.** Vogel's 2007 study concludes that the conversion procedure can result in a small ~1% error provided several conditions are met. The conditions are the key part, so the error estimate is conditional.

For the specific mathematical claims (rigorous bound, uniqueness, modulus of continuity), the search turned up nothing. A more targeted search on the inverse-problem literature, such as stability estimates for Laplace-type or Fredholm-type inversions, would be the next step.


````

### TOOL RESULT  2026-12-27T12:41:53

````
Web search results for query: "monospline least uniform norm jumps only in second derivative quartic sign restricted knots longest interval equioscillation Birkhoff monosplines"

Links: [{"title":"S0002 9947 1960 0122938 4","url":"https://www.ams.org/tran/1960-096-03/S0002-9947-1960-0122938-4/S0002-9947-1960-0122938-4.pdf"},{"title":"On monosplines of least deviation","url":"https://www.ams.org/tran/1960-096-03/S0002-9947-1960-0122938-4/"},{"title":"Equioscillation theorem","url":"https://en.wikipedia.org/wiki/Equioscillation_theorem"},{"title":"Periodic monosplines and perfect splines of least norm (Q1100367)","url":"https://portal.mardi4nfdi.de/wiki/Item:Q1100367"},{"title":"doi.org","url":"https://doi.org/10.1007/BF02790167"},{"title":"Equioscillation theorem","url":"https://Www.wikipedia.org/wiki/Equioscillation_theorem"},{"title":"Kolmogorov's problem for completely and multiply monotone functions and the Markov moment problem","url":"https://arxiv.org/pdf/1509.05073"},{"title":"On monosplines with odd multiplicity of least norm","url":"https://portal.mardi4nfdi.de/wiki/Publication:1257169"},{"title":"link.springer.com","url":"https://link.springer.com/chapter/10.1007/978-3-0348-6288-2_4"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2310.01851v6"}]

The search didn't turn up anything on your specific case: sign-restricted knots, jumps only in the second derivative, or the longest-interval question. It did surface the classical background.

- **Johnson (1960)** is the foundational paper on monosplines of least deviation. It treats monosplines of a given class with prescribed knots, and establishes that for each class there is a unique monospline that deviates least from zero on the interval. For the larger cases, the extremal function attains its maximum absolute deviation with alternating signs at a specific number of points, which is the equioscillation pattern.
- **Barrar and Loeb (1978)**, "On monosplines with odd multiplicity of least norm," is a follow-up on the least-norm case, though the snippet gives no detail beyond its title and citation.
- **Free-knot results:** A 1976 Barrar–Loeb paper and a 1979 Bojanov chapter, both listed in the search results, address least $L_p$ deviation with free knots. The snippets give only abstracts or references, not the specific statements you need.
- **Periodic analogues:** A 1987 paper on periodic monosplines and perfect splines proves that an optimal spline of this type exists, is unique up to sign and translation, and is characterized by an equioscillation property.

Since the snippets don't cover sign restrictions on the knots or the longest-interval question, a more targeted search (for example, on "monosplines with sign-restricted knots" or "perfect splines second derivative jumps") would be needed, or the Barrar–Loeb and Bojanov papers themselves should be checked.


````

### TOOL CALL Bash  2026-12-27T12:42:08

````
command:
cd /WORK/PC-9010222; grep -n "comments\|api.github" /TOOLS/list_issues.py | head -12; timeout 60 python3 -I /TOOLS/list_issues.py PC-91150 --comments 10222 2>&1 | cut -c1-500 | head -20
python3 -I - <<'E'
p='out/src/attack.py'; s=open(p).read()
i=s.index("best = 0\n")
s=s[:i]+'''# starts: the two-site optimum with random extra sites and jumps switched on (argv 4..7 = x1 n1 n2), and fully random starts
x1, m1, m2 = [float(z) for z in sys.argv[4:7]]; lg = lambda p: np.log(p/(1-p)); base = lambda x: lg(np.clip((x-1)/11, 1e-9, 1-1e-9))
best = 0; start = None
for it in range(int(sys.argv[3])):
    v = np.zeros(18); v[:7] = base(rng.uniform(1, 12, 7)); v[2] = base(x1); v[7:9] = lg(m1), lg(m2)
    v[9], v[11] = 1, -1
    if start is None: start = value(v)
    amp = rng.choice([1e-3, 1e-2, .1, .5]); v[9:16] += amp*rng.normal(size=7); v[16:] = amp*rng.normal(size=2)*rng.choice([0, 1], size=2)
    v[7:9] += amp*rng.normal(size=2)
    for _ in range(4):
        r = minimize(lambda z: -value(z), v, method=['Nelder-Mead', 'Powell'][_ % 2], options=dict(maxiter=4000, maxfev=4000)); v = r.x
    best = max(best, -r.fun)
print('c', c, 'seed', seed, 'two-site value', round(start, 6), 'best found from perturbed starts', round(best, 6))
'''
s=s.replace("x = 1+11/(1+np.exp(-v[:n]))","v = np.clip(v, -40, 40); x = 1+11/(1+np.exp(-v[:n]))")
open(p,'w').write(s)
E
rm -f out/runs/attack_*.log; cd out
go(){ for s in 1 2 3 4; do OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1 & done; }
go 0.004 7.99 0.999 0.999; go 1 4.3904 0.84469 0.52860; go 10 2.6973 0.88045 0.31943; go 0.1 6.16595 0.867538 0.735075; wait; cat runs/attack_*.log | grep -v Warn | head -20

description:
Recheck the thread and run a stronger attack from perturbed optima
````

### TOOL RESULT  2026-12-27T12:42:27

````
4:       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
14:def comments(n):
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
29:    if a[0] == "--comments":
30:        return comments(int(a[1].lstrip("#")))
35:                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
0 issue(s) name PC-91150
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[4]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[5]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[6]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[7]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[8]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[9]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[10]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[11]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[12]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[13]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[14]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[15]-  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[16]+  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1
c 0.004 seed 1 two-site value 0.0 best found from perturbed starts 0.975088
c 0.004 seed 2 two-site value 0.0 best found from perturbed starts 0.963876
c 0.004 seed 3 two-site value 0.0 best found from perturbed starts 0.959584
c 0.004 seed 4 two-site value 0.0 best found from perturbed starts 0.924687
c 0.1 seed 1 two-site value 0.0 best found from perturbed starts 1.015764
c 0.1 seed 2 two-site value 0.0 best found from perturbed starts 1.037964
c 0.1 seed 3 two-site value 0.0 best found from perturbed starts 0.997475
c 0.1 seed 4 two-site value 0.0 best found from perturbed starts 0.9823
c 10.0 seed 1 two-site value 0.0 best found from perturbed starts 1.281676
c 10.0 seed 2 two-site value 0.0 best found from perturbed starts 1.289739
c 10.0 seed 3 two-site value 0.0 best found from perturbed starts 1.291197
c 10.0 seed 4 two-site value 0.0 best found from perturbed starts 1.292916
c 1.0 seed 1 two-site value 0.0 best found from perturbed starts 1.149971
c 1.0 seed 2 two-site value 0.0 best found from perturbed starts 1.150438
c 1.0 seed 3 two-site value 0.0 best found from perturbed starts 1.136743
c 1.0 seed 4 two-site value 0.0 best found from perturbed starts 1.157812
````

### TOOL CALL Bash  2026-12-27T12:42:35

````
command:
cd /WORK/PC-9010222/out; python3 -I - <<'E'
p='src/attack.py'; s=open(p).read()
s=s.replace("        return hi+up if up > 0 else lo+up\n","        return hi+abs(up), lo-abs(up)\n")
s=s.replace("    obj = 2*abs(.729*k9-(8/9)**3*k8)\n","    obj = 2*max(abs(.729*b-(8/9)**3*a_) for a_ in k8 for b in k9)\n")
open(p,'w').write(s)
E
rm -f runs/attack_*.log
go(){ for s in 1 2 3 4; do OMP_NUM_THREADS=1 timeout 100 python3 -I src/attack.py $1 $s 25 $2 $3 $4 > runs/attack_c$1_$s.log 2>&1 & done; }
(go 0.004 7.99 0.999 0.999; go 1 4.3904 0.84469 0.52860; go 10 2.6973 0.88045 0.31943; go 0.1 6.16595 0.867538 0.735075; wait) >/dev/null 2>&1; cat runs/attack_*.log | grep -v Warn
timeout 60 python3 -I /TOOLS/list_issues.py --comments 10222 2>&1 | cut -c1-700 | head -30; date -u

description:
Fix the attack script, rerun it, and read the proposal thread
````

### TOOL RESULT  2026-12-27T12:42:53

````
c 0.004 seed 1 two-site value 0.152204 best found from perturbed starts 0.936214
c 0.004 seed 2 two-site value 0.152204 best found from perturbed starts 0.980849
c 0.004 seed 3 two-site value 0.152204 best found from perturbed starts 0.91318
c 0.004 seed 4 two-site value 0.152204 best found from perturbed starts 0.97703
c 0.1 seed 1 two-site value 1.0488 best found from perturbed starts 0.97816
c 0.1 seed 2 two-site value 1.0488 best found from perturbed starts 1.026767
c 0.1 seed 3 two-site value 1.0488 best found from perturbed starts 1.006768
c 0.1 seed 4 two-site value 1.0488 best found from perturbed starts 1.027107
c 10.0 seed 1 two-site value 1.307411 best found from perturbed starts 1.300564
c 10.0 seed 2 two-site value 1.307411 best found from perturbed starts 1.305183
c 10.0 seed 3 two-site value 1.307411 best found from perturbed starts 1.301897
c 10.0 seed 4 two-site value 1.307411 best found from perturbed starts 1.293073
c 1.0 seed 1 two-site value 1.160192 best found from perturbed starts 1.153238
c 1.0 seed 2 two-site value 1.160192 best found from perturbed starts 1.15162
c 1.0 seed 3 two-site value 1.160192 best found from perturbed starts 1.13812
c 1.0 seed 4 two-site value 1.160192 best found from perturbed starts 1.122679
Schuture, 2026-12-27T05:03:05Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. <sub>Automatic message from the Physics Commons intake. 

Schuture, 2026-12-27T11:04:05Z
  Thank you for proposing this problem. It has been accepted as PC-91150 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #10222
Sun Dec 27 12:42:53 UTC 2026
````

### TOOL CALL Bash  2026-12-27T12:43:29

````
command:
cd /WORK/PC-9010222/out; rm -rf src/__pycache__; grep -n "unknown to us" ../dl/note/README.md; grep -n "open problem" ../dl/note/proof.md; python3 -I -c "
import sys,numpy,scipy,mpmath;print(sys.version.split()[0],numpy.__version__,scipy.__version__,mpmath.__version__)" | tee /tmp/ver_pc9010222
cat > README.md <<'E'
# The critical limit of the finite-branch beta-spectrum conversion problem

**Result.** For $\epsilon=cN^{-9/2}$ the limit $\Phi(c)$ exists for every $c>0$ and $\Phi(c)=\rho(c)K$ with $K=0.0401402544\ldots$. Here $\rho(c)$ is the largest $\rho$ for which there are $s\in[\sqrt2,3]$ and $n_1,n_2\in(0,1]$ with

$$\rho^{3/2}\big(n_1^{-3/2}+G(s)n_2^{-3/2}\big)\le2,\qquad 2\,(3k_0\rho)^{1/4}c^{-1/6}(3-s)\le\psi(1-n_1,1-n_2).$$

$k_0=729K/1024$, $x=s^2-1$, $G(s)=\frac{D(x)/(1+x)^3}{D(8)/729}$, $D(x)=x^4(11x^3+77x^2+217x+175)/210$. The function $\psi(r_1,r_2)=r_{\min}[\sqrt2+\hat a(r_{\max}/r_{\min}-1)]$ is the exact price of transport. $\hat a$ is the least concave majorant of an explicit recursive sequence $a(0)=\sqrt2$, $a(1)=2.506433\ldots$, $a(2)=3.460182\ldots$ (`proof.md`, Section 2). The problem has three free variables and does not depend on $N$.

| $c$ | $\le c_*$ | 0.01 | 0.1 | 1 | 10 | 100 | $\to\infty$ |
|---|---|---|---|---|---|---|---|
| $\Phi(c)/K$ | 1 | 1.0019 to 1.0022 | 1.0488 to 1.0491 | 1.1602 to 1.1605 | 1.3075 to 1.3078 | 1.4435 to 1.4438 | 1.586495 to 1.586496 |

The threshold is $c_*=0.00573307\ldots$. The coefficient equals $K$ up to $c_*$ and is larger beyond it.

## Claims

1. The spectral identities behind the proof hold: $F'''=12T$, the bin formula $Y-\tilde Y=2[9^3J(9)-8^3J(8)]+o(L)$ and $d_B+Pd_A=D$. The four-point functional has the stated constant.
2. The longest interval on which a piecewise quartic with $f''''=48$, $m_1$ downward and $m_2$ upward jumps of $f''$ stays in $[-1,1]$ has length exactly $a(m_1)+a(m_2)$. The program encloses $a(m)$ and checks that its increments decrease up to $m=110$.
3. Every configuration of the limit problem is dominated by one with two sites, one at 8 and one at $x\le8$. With the proof in Sections 3 to 5 this gives the formula for $\Phi(c)$.
4. $\Phi(c)=K$ exactly for $c\le c_*$, $\Phi(c)>K$ for $c>c_*$, $0.00573307<c_*<0.00573308$, and the limit of $\Phi/K$ at infinity is $(2/(1+G(\sqrt2)))^{2/3}$.
5. The enclosures in the table.
6. An explicit pair of fits with $N=987$ made by the recipe of the proof is nonnegative, has yield exactly 1, electron discrepancy at most $3.401421\cdot10^{-13}$ and bin difference at least $1.959380\cdot10^{-3}$. This is an illustration and not part of the proof.

The proof itself (existence of the limit, upper bound for arbitrary pairs, matching nonnegative unit-yield sequences) is in `proof.md`. The program checks the finite inequalities that the proof uses, not the limit argument.

## Reproduce

`python3 -I verify.py` (about 35 seconds, one core, needs numpy and mpmath). `python3 -I verify.py 2 5` runs selected claims. Every claim except the first line of self-tests has a negative control inside. `check_output.txt` is the saved output.

- `table.json`, `pair.json`: certificates read by the program.
- `src/construct.py`, `src/gen_pair.py`, `src/gen_table.py`: how the certificates were found.
- `src/attack.py`: an independent random search with seven sites. It reproduces the two-site values and found nothing larger. Search output is in `runs/`.
- `runs/pair_N*.log`: larger pairs in 60-digit arithmetic. At $c$ between 10.3 and 10.6 the ratio to $K$ is 0.914, 1.061 and 1.156 for $N=3000$, 10000 and 40000. Convergence is slow, with corrections of relative size $N^{-1/2}$.

## Earlier work and what is new

The closest earlier result is the proposers' note (github.com/DelicateNorman/beta-bin-resolution, commit a161477). It has the identities, the plateau estimate, the value $K$ when $N^{9/2}\epsilon\to0$, a lower limit of at least $K$ for each fixed $c$ and at least $1.3K$ for large $c$. It says "The critical function is unknown to us." New here are the exact transport cost, the matching upper bound at fixed $c$, existence and value of $\Phi(c)$, the threshold $c_*$ and the limit at infinity.

Least-deviation problems for monosplines are classical (Johnson 1960, Barrar and Loeb 1978). Those papers could not be opened and are known to us only from titles and search summaries. Lemma 4 is proved from scratch, and no novelty is claimed for the general idea of equioscillation.

## What stays open

Nothing in the question as stated. The result is for the model of the problem: the two given shapes, the surrogate weight, the bin $[8,9]$ and endpoints in $[1,12]$. The rate of convergence is not determined.
E
sed -i 's/Every claim except the first line of self-tests has a negative control inside\./Every claim contains a negative control./' README.md
cat >> sources.md <<'E'
- Proposal thread, issue 10222 of the Physics Commons repository. Two comments, read 2026-12-27 12:42 UTC. The problem was accepted as PC-91150. The target was not changed.
- Not opened, known only from titles and search summaries: Johnson, On monosplines of least deviation, Trans. AMS 96 (1960). Barrar and Loeb, On monosplines with odd multiplicity of least norm (1978). Nothing was taken from them.
E
n=$(date -u); cat >> log.md <<E
- $n Entries below summarise work done between 12:16 and 12:43 UTC.
- $n Found that a longest cell splits into two independent half-cells. Proved it by counting sign changes. This gives the transport cost exactly.
- $n Proved the upper bound with weak limits and scaled windows, and reduced the limit problem to two sites.
- $n Found that equal yields force the integral of the electron difference to vanish. Added a compensation step and bounded the mean of the cell functions.
- $n Built explicit pairs. Ratio to K 0.914, 1.061, 1.156 at N = 3000, 10000, 40000 with c near 10.5 and yield below 1.
- $n First check of the finite pair failed because the Bernstein boxes were too wide, not because the bound was exceeded. Added bisection.
- $n First two versions of the random attack were not informative (weak starts, then a wrong choice of path value). The corrected version reproduces the two-site values and found nothing larger.
- $n All six claims pass. Repeated the search of public issues, the proposal thread, the proposers' repository, citing papers and the web. No other answer found.
E
python3 -I - <<'E'
import json
v=open('/tmp/ver_pc9010222').read().split()
r=dict([setup field],claim="full solution",
title="Critical limit exists for every c: explicit 3-variable maximum, equal to K exactly up to c*=0.005733",
open_part="The whole question: existence and value of the critical limit Phi(c) for every fixed c>0, with an upper estimate for arbitrary pairs of fits and matching nonnegative unit-yield sequences.",
builds_on="None",
result="For every fixed $c>0$ the limit $\\Phi(c)$ exists and equals $\\rho(c)K$ with $K=0.0401402544...$, where $\\rho(c)$ is an explicit maximum over three variables that does not depend on $N$. The variables are the shares $n_1,n_2$ of the two endpoint lists spent on narrow plateaus at 8 and at one lower energy $x$, and $x$ itself. The remaining endpoints pay for carrying the compensation from 8 down to $x$, and the exact price is given by a recursively defined sequence $a(0)=1.41421...$, $a(1)=2.50643...$, $a(2)=3.46018...$ (longest quartic pieces that stay between -1 and 1). $\\Phi(c)=K$ holds exactly for $c\\le c_*$ and $\\Phi(c)>K$ for $c>c_*$, with $0.00573307<c_*<0.00573308$. $\\Phi(c)/K$ lies in [1.0019,1.0022], [1.0488,1.0491], [1.1602,1.1605], [1.3075,1.3078] and [1.4435,1.4438] for $c=0.01, 0.1, 1, 10, 100$. As $c\\to\\infty$ it increases to a limit between 1.586495 and 1.586496. The upper bound holds for arbitrary pairs without a spacing condition, and the matching fits are nonnegative with yield exactly 1.",
checker_note="The limit argument is a written proof. One program checks every finite inequality it uses with exact rationals and outward-rounded intervals, encloses the table values, and verifies an explicit pair with N=987 exactly from the defining spectra, with a negative control in each claim.",
sources=["Proposers' note and README, https://github.com/DelicateNorman/beta-bin-resolution/tree/a1614778fec3ae8f20ea945d047fac1ecb468703, identities, plateau estimate, value K, statement that the critical function is unknown",
"P. Vogel, arXiv:0708.0556, https://arxiv.org/abs/0708.0556, section II, single-branch reflection and context",
"P. Huber, arXiv:1106.0687, https://arxiv.org/abs/1106.0687, section III, inversion with virtual branches, context",
"Li and Zhang, arXiv:1904.07791, https://arxiv.org/abs/1904.07791, abstract and Table 1 lines, shape factors, context"],
software="Python %s, numpy %s, scipy %s, mpmath %s"%tuple(v[:4]),
notes=["Method: weak limits of endpoint counts and yields, scaled windows of length 1/N, a sign-change count for the longest cell, convexity to reduce to two sites, explicit cell-by-cell construction for the lower bound",
"Hypotheses: exactly the model of the problem (two shapes, surrogate weight, bin [8,9], endpoints in [1,12])",
"Closest earlier result: the proposers' note, with K for N^(9/2) eps to 0, liminf at least K for fixed c and at least 1.3K for large c",
"New beyond it: exact transport cost, matching upper bound at fixed c, existence and value of the limit, threshold c*, limit at infinity",
"The N=987 pair has ratio 0.708 K because corrections of relative size N^(-1/2) are still large. Uncertified 60-digit runs give 0.914, 1.061, 1.156 K at N=3000, 10000, 40000 near c=10.5",
"Classical papers on monosplines of least deviation could not be opened. The extremal lemma is proved from scratch",
"Open: rate of convergence, other weights, shapes and bins"],
[setup field])
assert len(r['title'])<=110
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
grep -n ';' README.md proof.md sources.md log.md summary.json | head; grep -rniE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|[setup file]' . | head -3; du -sh runs .; ls runs src

description:
Write README, result, sources and log, then run style checks
````

### TOOL RESULT  2026-12-27T12:43:29

````
9:**For review.** The worst error is comparable to min(1, N ε^(1/3)). Relative to N ε^(1/3) the sharp coefficient tends to 0.0401402544… if N^(9/2) ε tends to zero as N increases. A different construction gives a lower limit more than 30% larger at sufficiently large fixed c. The critical function is unknown to us.
486:This proves the remaining assertion of Section 3. In particular an argument treating all near-optimal fits as clusters just at the bin edges would give the wrong answer for some fixed $c$. Determining the cost of transporting $J$ through a broad region with the available signed knots is part of the open problem.
3.12.9 2.3.4 1.16.3 1.4.1
88K	runs
384K	.
runs:
attack_c0.004_1.log
attack_c0.004_2.log
attack_c0.004_3.log
attack_c0.004_4.log
attack_c0.1_1.log
attack_c0.1_2.log
attack_c0.1_3.log
attack_c0.1_4.log
attack_c10_1.log
attack_c10_2.log
attack_c10_3.log
attack_c10_4.log
attack_c1_1.log
attack_c1_2.log
attack_c1_3.log
attack_c1_4.log
pair.log
pair_N10000.log
pair_N3000.log
pair_N40000.log
table.log

src:
attack.py
construct.py
gen_pair.py
gen_table.py
````

### TOOL CALL Bash  2026-12-27T12:43:43

````
command:
cd /WORK/PC-9010222/out; python3 -I - <<'E'
s=open('verify.py').read()
a="positive(lhs, Fr(2), Fr(10)) and positive(GX, Fr(2), Fr(10))"; assert a in s
s=s.replace(a,"positive(lhs, Fr(2), Fr(10)) and positive(GX, Fr(2), Fr(13))   # G increasing on 1<=x<=12")
b="ok &= (h[0][0]-iv.sqrt(2)).a > -1e-140 and"; assert b in s
s=s.replace(b,"ok &= abs(mpf((h[0][0]-iv.sqrt(2)).mid)) < 1e-140 and 0 in h[0][0]-iv.sqrt(2) and")
open('verify.py','w').write(s)
p=open('proof.md').read()
a="It is decreasing (claim 3 checks that $G$, a multiple of $w^{-3/2}$, is increasing)."; assert a in p
p=p.replace(a,"It is decreasing on $[1,12]$, because $D(x)/(1+x)^3=w(x)^{-3/2}$ is increasing there (claim 3, exact Bernstein coefficients on $s^2\\in[2,13]$).")
open('proof.md','w').write(p)
E
python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-120 check_output.txt; rm -rf src/__pycache__ __pycache__
echo "- $(date -u) Extended the monotonicity check of the plateau weight to all of [1,12], reran the program, all claims pass." >> log.md
grep -c ';' proof.md README.md log.md sources.md; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']))"
python3 -I /TOOLS/list_issues.py PC-91150 | head -5; echo "# 12:50 deliverables final, [setup value]" >> ../notes.md

description:
Close the monotonicity gap, rerun the verifier, final issue check
````

### TOOL RESULT  2026-12-27T12:44:17

````
exit 0
interval self-test: ok
CLAIM 1: PASS  spectral identities exact, control with altered D rejected: True  (0 s)
CLAIM 2: PASS  a(0)=1.414213562 a(1)=2.506433086 a(2)=3.460182305 a(3)=4.333299732 a(4)=5.151293417 a(5)=5.92807775, inc
CLAIM 3: PASS  g convex and increasing, cases B and C dominated, control with cheap site 9 rejected: True  (0 s)
CLAIM 4: PASS  c* in [0.00573307,0.00573308], Phi=K up to c*, limit ratio 1.58649552, control with 0.8 load rejected: Tr
CLAIM 5: PASS  Phi/K in c=0.01:[1.0019,1.0022] c=0.1:[1.0488,1.0491] c=1:[1.1602,1.1605] c=10:[1.3075,1.3078] c=100:[1.4
CLAIM 6: PASS  N=987 lists 987,910 eps<=3.401421e-13 |Y-Y~|>=1.959380e-03 ratio/K=0.7085 at c=10.141, control with one w
proof.md:0
README.md:0
log.md:0
sources.md:0
[setup value] full solution 100
0 issue(s) name PC-91150
````

### TOOL CALL Bash  2026-12-27T12:44:24

````
command:
rm -f /tmp/ver_pc9010222; ls /WORK/PC-9010222/out

description:
Remove my temporary file and list deliverables
````

### TOOL RESULT  2026-12-27T12:44:24

````
README.md
check_output.txt
log.md
pair.json
proof.md
summary.json
runs
sources.md
src
table.json
verify.py
````

## ASSISTANT  2026-12-27T12:44:25

Done.

## USER  2026-12-27T13:02:44

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T13:02:46

````
command:
cd /WORK/PC-9010222; date -u; ls -la . | grep -v "^d" | tail -20; wc notes_review.md; head -c 16000 notes_review.md

description:
Read the reviewer's list of problems
````

### TOOL RESULT  2026-12-27T13:02:46

````
Sun Dec 27 13:02:46 UTC 2026
total 152
-rw-rw-r--   1 user user  5134 Dec 27 12:06 notes_statement.md
-rw-rw-r--   1 user user  6346 Dec 27 12:10 code_search.md
-rw-rw-r--   1 user user  2762 Dec 27 12:44 notes.md
-rw-rw-r--   1 user user  5178 Dec 27 08:13 notes_plan.md
-rw-rw-r--   1 user user  5430 Dec 27 12:15 notes_literature.md
-rw-rw-r--   1 user user 12402 Dec 27 13:02 notes_review.md
   77  2014 12402 notes_review.md
[setup line removed]
Closest earlier result: Proposers' note, github.com/DelicateNorman/beta-bin-resolution commit a161477 (proof.md sections 3, 12, 16 to 20): M_N ~ min(1,L), limit K when N^{9/2} eps -> 0, liminf >= K for fixed c, >= 1.3K for large fixed c. It has no sharp upper bound at fixed c and calls the transport cost "part of the open problem".
[setup line removed]

Review session 2026-12-27, 12:44 to 13:02 UTC. My code is in `ref/`, logs in `runs/`.

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| Model: shapes 1 and P(x)+y^2, weight W=(1+x)^2, nonnegative atomic A,B on [1,12], at most N distinct endpoints per fit, yield exactly 1, bin [8,9], sup norm on [0,12], two independent lists, no spacing condition | not narrowed | proof.md sections 1, 3, 5 use exactly this model. The upper bound is for arbitrary pairs. The matching fits are nonnegative with yield exactly 1 (section 5, steps 4 and 5). |
| "For each fixed c>0, determine Phi(c) = lim M_N(cN^{-9/2})/(c^{1/3}N^{-1/2})" | settled | Theorem 1: the limit exists for every c>0 and equals rho(c)K, rho(c) the maximum of a problem in (s,n1,n2) that does not depend on N. |
| "Prove existence" | settled | Upper bound (sections 3 and 4) and lower bound (section 5) coincide for every c>0. No "large c" or "small c" restriction. |
| "give the value (an explicit limiting variational problem independent of N is acceptable)" | settled | Formula (1) with psi built from the recursive numbers a(m). Theorem 2 adds Phi=K for c<=c*, Phi>K beyond, c* in (0.00573307, 0.00573308), and the limit 1.586495..K at infinity. Enclosures at five values of c. |
| "or exhibit a fixed c where the limit fails" | not needed | The limit exists. |

No word of the question was narrowed. The claim type "full solution" is right, on the condition that the written proof holds. I found no error in it (details below).

## What I checked and how

### 1. Statement
Same model, same quantity, same conventions. K=0.0401402544379 from the problem's formula, D(8)=8513536/35, D(1)=16/7 (my code, `ref/phi.py`). d_B+P d_A=D confirmed by quadrature at z=1, 3.7, 8.

### 2. Proof, read line by line
- Lemma 1. I rederived by hand the identity for a B atom in (a), and the density -2y^3+6y^2 t in (c). Both correct. Lemma 2 (Markov on at most 2N+1 pieces) is correct, including J=O(eps) on [0,1), which forces k to return to 0 at x=1.
- Lemma 3 to 5 (half-cells). My own 40-digit recursion (`ref/cell.py`, `ref/cell_a.py`) gives a(0..8)=1.4142135624, 2.5064330865, 3.4601823055, 4.3332997320, 5.1512934166, 5.9280777501, 6.6723031164, 7.3898192091, 8.0848205711. The first six agree with the submission to all printed digits. Increments decrease up to m=60 in my run. a(m)<(m+1)sqrt2 holds for m<=12.
- Lemma 4 (longest cell has length a(m1)+a(m2)). The s
[... 9439 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:03:48

````
command:
cd /WORK/PC-9010222; ls -l --time-style=+%H:%M:%S runs/*.log runs/v* work/half.py work/red.py work/ivtest.py work/dbg.py out/* out/runs/pair.log out/runs/table.log out/runs/attack_c1_1.log out/src/* 2>/dev/null | awk '{print $6,$7}' | sort | uniq | awk '$1>"12:1"' | head -60
cp out/src/construct.py work/construct_big.py
for a in "160000 0.835" "400000 0.86"; do set -- $a; (OMP_NUM_THREADS=1 setsid nohup timeout 5400 python3 -I work/construct_big.py $1 10 2.7 0.8805 0.32 4.69 $2 > runs/consb_$1.log 2>&1 &); done
python3 -I /TOOLS/list_issues.py PC-91150 | head -5; python3 -I /TOOLS/list_issues.py --comments 10222 | tail -3 | cut -c1-300
grep -n "N^{-1/2}\|N\^(-1/2)" out/README.md out/proof.md out/summary.json | cut -c1-200

description:
Collect file times, start larger examples in background, recheck issues
````

### TOOL CALL WebSearch  2026-12-27T13:03:49

````
query:
Barrar Loeb 1980 "fundamental theorem of algebra for monosplines" SIAM; Zhensykbaev "Monosplines of minimal norm and the best quadrature formulae" 1981; "On monosplines with nonnegative coefficients" 1988

mode:
standard
````

### TOOL RESULT  2026-12-27T13:03:50

````
12:25:14 work/half.py
12:25:41 work/red.py
12:27:54 runs/cons_300.log
12:27:56 runs/cons_1000.log
12:28:00 runs/cons_3000.log
12:28:14 runs/cons_10000.log
12:30:02 construct.py
12:30:02 out/src/construct.py
12:30:11 runs/consb_3000.log
12:30:11 work/ivtest.py
12:30:27 runs/consb_10000.log
12:31:27 runs/consb_40000.log
12:32:37 runs/v1.log
12:33:01 runs/v4.log
12:33:03 runs/v2.log
12:33:26 gen_pair.py
12:33:26 gen_table.py
12:33:26 out/src/gen_pair.py
12:33:26 out/src/gen_table.py
12:33:27 runs/v3.log
12:33:58 out/runs/table.log
12:33:58 out/table.json
12:33:58 table.log
12:34:03 runs/v6.log
12:34:27 runs/v5.log
12:34:35 work/dbg.py
12:35:05 out/pair.json
12:35:05 out/runs/pair.log
12:35:05 pair.log
12:35:09 pair_N10000.log
12:35:09 pair_N3000.log
12:35:09 pair_N40000.log
12:40:57 runs/vexit
12:40:57 runs/vtime.log
12:40:59 runs/com.log
12:40:59 runs/repo.log
12:41:42 runs/cit2.log
12:41:47 runs/cit1.log
12:42:35 attack.py
12:42:35 out/src/attack.py
12:42:47 attack_c10_2.log
12:42:47 attack_c10_4.log
12:42:48 attack_c10_1.log
12:42:48 attack_c10_3.log
12:42:48 attack_c1_3.log
12:42:48 attack_c1_4.log
12:42:49 attack_c0.1_1.log
12:42:49 attack_c0.1_3.log
12:42:49 attack_c0.1_4.log
12:42:49 attack_c1_1.log
12:42:49 attack_c1_2.log
12:42:49 out/runs/attack_c1_1.log
12:42:50 attack_c0.1_2.log
12:42:51 attack_c0.004_1.log
12:42:51 attack_c0.004_3.log
12:42:52 attack_c0.004_2.log
12:42:52 attack_c0.004_4.log
12:43:29 out/README.md
12:43:29 out/summary.json
12:43:29 out/sources.md
0 issue(s) name PC-91150
  Thank you for proposing this problem. It has been accepted as PC-91150 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #10222
out/README.md:33:- `runs/pair_N*.log`: larger pairs in 60-digit arithmetic. At $c$ between 10.3 and 10.6 the ratio to $K$ is 0.914, 1.061 and 1.156 for $N=3000$, 10000 and 40000. Convergence is slow, 
out/proof.md:5:Notation of the problem: $P(x)=x(x+2)$, $W(x)=(1+x)^2$, $\epsilon=cN^{-9/2}$ with $c>0$ fixed, $\delta=\epsilon^{1/3}$, $L=N\delta=c^{1/3}N^{-1/2}$. Put
out/proof.md:254:`pair.json` holds an explicit pair built by the recipe of Section 5 with $N=987$, as dyadic rationals. Claim 6 checks in exact arithmetic, from the defining spectra, that both fits ar
out/summary.json:21:  "The N=987 pair has ratio 0.708 K because corrections of relative size N^(-1/2) are still large. Uncertified 60-digit runs give 0.914, 1.061, 1.156 K at N=3000, 10000, 40000 near
````

### TOOL RESULT  2026-12-27T13:03:56

````
Web search results for query: "Barrar Loeb 1980 "fundamental theorem of algebra for monosplines" SIAM; Zhensykbaev "Monosplines of minimal norm and the best quadrature formulae" 1981; "On monosplines with nonnegative coefficients" 1988"

Links: [{"title":"portal.mardi4nfdi.de","url":"https://portal.mardi4nfdi.de/wiki/Publication:1107759"},{"title":"S0002 9904 1958 10227 X","url":"https://www.ams.org/bull/1958-64-06/S0002-9904-1958-10227-X/S0002-9904-1958-10227-X.pdf"},{"title":"rd.springer.com","url":"https://rd.springer.com/chapter/10.1007/978-3-0348-7283-6_36"},{"title":"technion.ac.il","url":"https://pinkus.net.technion.ac.il/files/2021/02/moment.pdf"},{"title":"The fundamental theorem of algebra for monosplines satisfying boundary conditions (Q1212615)","url":"https://portal.mardi4nfdi.de/wiki/Item:Q1212615"},{"title":"The fundamental theorem of algebra for monosplines satisfying boundary conditions","url":"https://scilit.com/publications/e88a91acca6df1386878c69accf38ccf"},{"title":"The fundamental theorem of algebra for monosplines with multiple nodes (Q1121468)","url":"https://portal.mardi4nfdi.de/wiki/Item:Q1121468"},{"title":"Fundamental Theorem of Algebra for Monosplines and Related Results","url":"https://epubs.siam.org/doi/10.1137/0717072"},{"title":"Fundamental Theorem of Algebra for Monosplines and Related Results","url":"https://epubs.siam.org/doi/abs/10.1137/0717072"},{"title":"doi.org","url":"https://doi.org/10.1007/BF02790167"}]

Links: [{"title":"Russian Mathematical Surveys","url":"https://mathnet.ru/eng/rm2999"},{"title":"Monosplines of minimal norm and the best quadrature formulae","url":"https://geodesic.mathdoc.fr/item/RM_1981_36_4_a2"},{"title":"geodesic.mathdoc.fr","url":"https://geodesic.mathdoc.fr/export_citation/RM_1981_36_4_a2/bib"},{"title":"geodesic.mathdoc.fr","url":"https://geodesic.mathdoc.fr/export_citation/RM_1981_36_4_a2/enw"},{"title":"m.math-net.ru","url":"https://m.math-net.ru/eng/rm2999"},{"title":"geodesic.mathdoc.fr","url":"https://geodesic.mathdoc.fr/export_citation/RM_1981_36_4_a2/ris"},{"title":"Matematicheskie Zametki","url":"https://www.mathnet.ru/eng/mzm6154"},{"title":"m.mathnet.ru","url":"https://m.mathnet.ru/eng/mzm6154"},{"title":"Literature cited","url":"https://link.springer.com/article/10.1007/BF01158137"},{"title":"Matematicheskie Zametki","url":"https://mathnet.ru/eng/mzm5758"}]

Links: [{"title":"pages.cs.wisc.edu","url":"https://pages.cs.wisc.edu/~deboor/toast/pages05.pdf"},{"title":"Splines with nonnegative $B$-spline coefficients","url":"https://www.ams.org/mcom/1974-28-126/S0025-5718-1974-0378357-2/"},{"title":"M-spline","url":"https://en.wikipedia.org/wiki/M-spline"},{"title":"pages.cs.wisc.edu","url":"https://pages.cs.wisc.edu/~deboor/toast/pages05.html"},{"title":"encyclopediaofmath.org","url":"https://encyclopediaofmath.org/wiki/Monospline"},{"title":"I-spline","url":"https://en.wikipedia.org/wiki/I-spline"},{"title":"M spline","url":"https://en.wikipedia.com/wiki/M-spline"},{"title":"informahealthcare.com","url":"https://informahealthcare.com/doi/ref/10.1080/00036818408839502"},{"title":"S0002 9947 1960 0122938 4","url":"https://www.ams.org/tran/1960-096-03/S0002-9947-1960-0122938-4/S0002-9947-1960-0122938-4.pdf"},{"title":"technion.ac.il","url":"https://pinkus.net.technion.ac.il/files/2021/02/moment.pdf"}]

I ran one batch of searches. Two of the three references are confirmed, and the Barrar–Loeb SIAM paper did not turn up.

- **Barrar–Loeb 1980 (SIAM):** Not found. The closest hit is a SIAM record, "Fundamental Theorem of Algebra for Monosplines and Related Results" (doi 10.1137/0717072). The results don't show its authors or year, so I can't confirm it is the Barrar–Loeb paper. The results also include a different Barrar–Loeb paper, "On monosplines with odd multiplicity of least norm," J. Anal. Math. 33, 12–38 (1978).
- **Zhensykbaev 1981:** Confirmed. "Monosplines of minimal norm and the best quadrature formulae," by A. A. Zhensykbaev, Russian Mathematica
[... 983 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:04:12

````
command:
cd /WORK/PC-9010222/out; curl -s -m 20 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.crossref.org/works/10.1137/0717072 | python3 -I -c "
import sys,json;m=json.load(sys.stdin)['message'];print(m['title'],[a.get('family') for a in m.get('author',[])],m['container-title'],m.get('volume'),m.get('issue'),m.get('page'),m['issued'])"
python3 -I - <<'E'
s=open('verify.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# 1: keep every box that meets [1.5625,3]
rep("""    ok &= bool(np.all((I(1+e).pw(.6)*Gfl(sp).pw(.4)).hi[s[:-1] >= 1.5625] < Gfl(sb).pw(.4).lo[s[:-1] >= 1.5625]))
""","""    use = s[1:] > 1.5625                     # every box that meets [1.5625,3], the one containing 1.5625 included
    ok &= bool(s[:-1][use][0] <= 1.5625) and bool(np.all((I(1+e).pw(.6)*Gfl(sp).pw(.4)).hi[use] < Gfl(sb).pw(.4).lo[use]))
""")
# 2: box cover must reach the rational 71/25
rep("""    far = upper(1.0, ivf(2*kap), float(sa), a_upper(h)); ok &= far
""","""    smax = float(np.nextafter(float(sa), 4)); ok &= Fr(smax) >= sa      # the boxes overlap the exact test at 71/25
    far = upper(1.0, ivf(2*kap), smax, a_upper(h)); ok &= far
""")
# 3: guard against underflow and overflow
rep("""        assert np.all(s.lo > -1e-290)            # an exact zero widened by the absolute term
        s = I(np.maximum(s.lo, 0), s.hi)
        with np.errstate(divide='ignore'):
            a, b = s.lo**e, s.hi**e
""","""        assert np.all(s.lo > -1e-290) and np.all(s.hi < 1e100) and abs(e) <= 2.5
        # outward: ends below 1e-150 become 0 (lower) or 1e-150 (upper), so no power can underflow or overflow
        s = I(np.where(s.lo < 1e-150, 0., s.lo), np.maximum(s.hi, 1e-150))
        assert e > 0 or np.all(s.lo > 0)          # negative powers need an argument of at least 1e-150
        a, b = s.lo**e, s.hi**e
""")
rep("""            s = rnd.uniform(1.4143, 3.1622); X""","""            for z in (0., 1e-300, 1e-200, 1e-150, 1e-149, 1e99):       # extremes of the power function
                for f in (.6, .4, 1.5, 2.5, .25, -1.5, -.25):
                    if f < 0 and z < 1e-150:
                        try: I(z).pw(f); ok = False                # must be refused
                        except AssertionError: pass
                        continue
                    J = I(z).pw(f); t = mpf(z)**mpf(repr(f)); ok &= mpf(float(J.lo)) <= t <= mpf(float(J.hi)) and np.isfinite(J.hi)
            s = rnd.uniform(1.4143, 3.1622); X""")
rep("        for _ in range(3000):\n            x = rnd.choice","        for _ in range(1500):\n            x = rnd.choice")
open('verify.py','w').write(s)
E
for i in 1 2 3 4 5 6; do (timeout 110 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log) & done >/dev/null 2>&1; wait; for i in 1 2 3 4 5 6; do cut -c1-150 ../runs/r$i.log; done; tail -n 4 log.md; tail -n1 ../runs/consb_160000.log

description:
Apply the three checker fixes and run all claims in parallel
````

### TOOL RESULT  2026-12-27T13:04:40

````
['Fundamental Theorem of Algebra for Monosplines and Related Results'] ['Barrar', 'Loeb'] ['SIAM Journal on Numerical Analysis'] 17 6 874-882 {'date-parts': [[1980, 12]]}
[1]   Done                    ( timeout 110 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log )
[2]   Done                    ( timeout 110 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log )
[3]   Done                    ( timeout 110 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log )
[4]   Done                    ( timeout 110 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log )
[5]-  Done                    ( timeout 110 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log )
[6]+  Done                    ( timeout 110 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log )
interval self-test: FAILED
CLAIM 1: PASS  spectral identities exact, control with altered D rejected: True  (0 s)
exit 1
interval self-test: FAILED
CLAIM 2: PASS  a(0)=1.414213562 a(1)=2.506433086 a(2)=3.460182305 a(3)=4.333299732 a(4)=5.151293417 a(5)=5.92807775, increments decrease up to m=110, 
exit 1
interval self-test: FAILED
CLAIM 3: PASS  g convex and increasing, cases B and C dominated, control with cheap site 9 rejected: True  (0 s)
exit 1
interval self-test: FAILED
CLAIM 4: PASS  c* in [0.00573307,0.00573308], Phi=K up to c*, limit ratio 1.58649552, control with 0.8 load rejected: True  (23 s)
exit 1
interval self-test: FAILED
CLAIM 5: PASS  Phi/K in c=0.01:[1.0019,1.0022] c=0.1:[1.0488,1.0491] c=1:[1.1602,1.1605] c=10:[1.3075,1.3078] c=100:[1.4435,1.4438], control 1.30 at c
exit 1
interval self-test: FAILED
CLAIM 6: PASS  N=987 lists 987,910 eps<=3.401421e-13 |Y-Y~|>=1.959380e-03 ratio/K=0.7085 at c=10.141, control with one weight changed by 2 percent rej
exit 1
- Sun Dec 27 12:43:29 UTC 2026 First check of the finite pair failed because the Bernstein boxes were too wide, not because the bound was exceeded. Added bisection.
- Sun Dec 27 12:43:29 UTC 2026 First two versions of the random attack were not informative (weak starts, then a wrong choice of path value). The corrected version reproduces the two-site values and found nothing larger.
- Sun Dec 27 12:43:29 UTC 2026 All six claims pass. Repeated the search of public issues, the proposal thread, the proposers' repository, citing papers and the web. No other answer found.
- Sun Dec 27 12:44:16 UTC 2026 Extended the monotonicity check of the plateau weight to all of [1,12], reran the program, all claims pass.
````

### TOOL CALL Bash  2026-12-27T13:04:51

````
command:
cd /WORK/PC-9010222/out; sed -i 's/1e-150 become 0 (lower) or 1e-150 (upper), so no power/1e-120 become 0 (lower) or 1e-120 (upper), so no power/; s/np.where(s.lo < 1e-150, 0., s.lo), np.maximum(s.hi, 1e-150)/np.where(s.lo < 1e-120, 0., s.lo), np.maximum(s.hi, 1e-120)/; s/argument of at least 1e-150$/argument of at least 1e-120/; s/for z in (0., 1e-300, 1e-200, 1e-150, 1e-149, 1e99)/for z in (0., 1e-300, 1e-150, 1e-121, 1e-120, 1e-119, 1e99)/; s/if f < 0 and z < 1e-150:/if f < 0 and z < 1e-120:/' verify.py
grep -n "1e-1[125]" verify.py; for i in 1 3 6; do (timeout 100 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log) & done >/dev/null 2>&1; wait; cut -c1-110 ../runs/r[136].log; grep -n "Then let\|^(For long\|Let \$N\\\\to\\\\infty\$, then" proof.md; grep -n "^\*Proof.\* Fix\|^\*\*Plateau\|^\*\*Caps\|^\*Ends\|^\*\*Step 1\|^\*\*Step 3\|^Tile" proof.md

description:
Correct the guard threshold, rerun fast claims, locate proof passages
````

### TOOL RESULT  2026-12-27T13:04:56

````
77:        # outward: ends below 1e-120 become 0 (lower) or 1e-120 (upper), so no power can underflow or overflow
78:        s = I(np.where(s.lo < 1e-120, 0., s.lo), np.maximum(s.hi, 1e-120))
79:        assert e > 0 or np.all(s.lo > 0)          # negative powers need an argument of at least 1e-120
165:    ok &= all(abs(mpf(val(n).mid)) < 1e-150 and 0 in val(n) for n in (0, 1, 2))
166:    ok &= abs(mpf((val(3)-1/(6*r3)).mid)) < 1e-150
229:        t = np.linspace(.01, 1, nt+1); g = np.linspace(float(gmin.lo)*(1-1e-12), 1, ng+1)
230:        T = I(t[:-1, None]*(1-1e-15), np.minimum(t[1:, None]*(1+1e-15), 1.0)); g1 = I(g[None, :-1], g[None, 1:])
272:        n1 = I(np.where(bad, .5, 1-r1.lo)*(1+1e-15)); n2 = I(np.where(bad, .5, 1-r2.lo)*(1+1e-15))
381:            x = rnd.choice([rnd.uniform(1e-12, 1e-6), rnd.uniform(.001, 40)]); y = rnd.uniform(-5, 5); e = rnd.choice([.6, .4, 2.5, 1.5, -1.5, .25, -.25])
384:            for z in (0., 1e-300, 1e-150, 1e-121, 1e-120, 1e-119, 1e99):       # extremes of the power function
386:                    if f < 0 and z < 1e-120:
[1]   Done                    ( timeout 100 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log )
[2]-  Done                    ( timeout 100 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log )
[3]+  Done                    ( timeout 100 python3 -I verify.py $i > ../runs/r$i.log 2>&1; echo "exit $?" >> ../runs/r$i.log )
interval self-test: ok
CLAIM 1: PASS  spectral identities exact, control with altered D rejected: True  (0 s)
exit 0
interval self-test: ok
CLAIM 3: PASS  g convex and increasing, cases B and C dominated, control with cheap site 9 rejected: True  (0 
exit 0
interval self-test: ok
CLAIM 6: PASS  N=987 lists 987,910 eps<=3.401421e-13 |Y-Y~|>=1.959380e-03 ratio/K=0.7085 at c=10.141, control 
exit 0
116:Let $N\to\infty$, then $\eta\to0$, then $U\downarrow\{x\}$, along a subsequence with $s_U^\pm\to s^\pm$. This gives the three inequalities. (5) and the yield bound also give, for every closed interval $O$ and open interval $U\supset O$,
118:(For long $U$ apply (5) to short parts.) Let $\delta_0>0$ and let $Z$ be the finite set of atoms of $\lambda$ of mass at least $\delta_0$. A compact set disjoint from $Z$ is covered by finitely many closed intervals, no point lying in more than two of the slightly larger open ones, with $\lambda(\bar U)\le2\delta_0$. So $\mathcal P$ has mass at most $C\delta_0^{2/3}$ off $Z$. Let $\delta_0\to0$. $\square$
123:*Proof.* Fix $\delta_0>0$, $Z$ as above, and a small neighbourhood $Z'$ of $Z$. Cover $[1,12]\setminus Z'$ up to a set of small length by disjoint closed intervals $O_j$, disjoint from $Z$, of small length and with $\lambda\le2\delta_0$ on a neighbourhood. By (6), $k$ oscillates on $O_j$ by at most $\omega+o(1)$, $\omega=C\delta_0^{2/3}$. Let $k_j=\inf_{O_j}|\bar k|-2\omega$. Consider only $j$ with $k_j>0$, and suppose $\bar k>0$ on $O_j$. (For $\bar k<0$ exchange the lists. $\psi$ is symmetric.) Then $k\ge k_j$ on $O_j$ for large $N$. Let $\sigma_j=3k_jc^{-2/3}\min_{O_j}(1+x)^{-2}$.
137:Tile $O_j$ by $\lfloor N|O_j|/2R\rfloor$ disjoint intervals $\mathcal I$, add with superadditivity and divide by $N$. With $N\to\infty$ and then $R\to\infty$ this gives $\psi(\mu^+(O_j),\mu^-(O_j))\ge|O_j|\sigma_j^{1/4}$. Add over $j$, using superadditivity and $\sum_j\mu^\pm(O_j)\le\mu^\pm([1,12]\setminus Z)\le1-\mu^\pm(Z)$. Since $|\bar k|$ oscillates by at most $\omega$ on $O_j$, the right side tends to $\Theta(\bar k)$ as the lengths, $Z'$ and $\delta_0$ tend to 0, and $\mu^\pm(Z)$ tends to $n_1,n_2$. $\square$
192:**Plateau.** On an interval where $S$ is constant and $T$ has constant sign take $M$ consecutive steps of length $h$. With $z\in[0,1]$ the local coordinate, $B_3=z^3-\frac32z^2+\frac12z$ and $B_4=z^2(1-z)^2$ (so $B_4'=4B_3$), put
196:**Caps.** On an interval of length $l$ with given affine $T$ and given values and slopes at both ends, there is one solution of t
[... 1951 more characters cut ...]
````

## ASSISTANT  2026-12-27T13:05:02

All three code fixes hold. Next I'll expand the three compressed proof passages (item 5), rederiving each estimate as I write.

### TOOL CALL Bash  2026-12-27T13:05:57

````
command:
cd /WORK/PC-9010222/out; cat > ../work/edit_proof.py <<'E'
p='proof.md'; L=open(p).read().split('\n')
def idx(start):
    k=[i for i,l in enumerate(L) if l.startswith(start)]; assert len(k)==1,(start,k); return k[0]
# ---- Lemma 8, end
i=idx(r"Let $N\to\infty$, then $\eta\to0$, then $U"); j=idx("(For long $U$ apply (5)")
L[i:j+1]=r'''Here $o_\eta(1)\to0$ as $N\to\infty$ for fixed $\eta$ and $\rho$, and the other constants do not depend on $\eta,\rho,N$.

*Passage to the limit at one point.* Let $U_\rho$ be the open interval of length $\rho$ centred at $x$, for values of $\rho$ (all but countably many) for which its ends carry no mass of $\mu^\pm,\lambda,\mathcal P,\mathcal Q$. Then the masses of $U_\rho$ under the measures with index $N$ converge to those of the limits. (The part of $U_\rho$ below 1 contributes $O(\epsilon/L)$ to $\mathcal P_N$ by Lemma 2.) The numbers $s^\pm_{U_\rho}$ are bounded, so along a further subsequence, which may depend on $\rho$, they converge to numbers $s^\pm_\rho$. Let $N\to\infty$ in (5) and in the yield bound:
$$\mathcal P(U_\rho)\le C(1+x)^2\mu^+(U_\rho)(s_\rho^+)^{2/3}(1+O(\rho+\eta))+O(\eta^{2/3}),\qquad(D(x)-O(\rho))(s_\rho^++s_\rho^-)\le\lambda(U_\rho).$$
Neither $\mathcal P(U_\rho)$ nor $s_\rho^\pm$ depends on $\eta$, so let $\eta\to0$ and drop the $\eta$ terms. Now let $\rho\to0$ along a sequence for which $s_\rho^\pm\to s^\pm$. The masses of $U_\rho$ decrease to those of $\{x\}$. This gives the three inequalities, for $\mathcal Q$ in the same way.

*The bound on intervals.* For every closed interval $O$ and open interval $U\supset O$,
$$\limsup_N\mathcal P_N(O)\le C_2\,\mu^+(\bar U)\lambda(\bar U)^{2/3},\quad\text{and the same for }\mathcal Q_N,\mu^-. \tag{6}$$
To see this fix an absolute length $\rho_0$ so small that for intervals of length at most $\rho_0$ the factor $1+O(\rho)$ in (5) is at most 2 and $D(x)-O(\rho)\ge\frac12D(1)>1$ in the yield bound. Cover $O$ by finitely many open intervals $U_1,\dots,U_r\subset U$ of length at most $\rho_0$, no point lying in more than two of the closures $\bar U_i$. The yield bound gives $s^+_{U_i}\le\lambda_N(U_i)+o(1)$. Insert this in (5), let $N\to\infty$ and then $\eta\to0$. As $\limsup_N\mu_N^+(U_i)\le\mu^+(\bar U_i)$ and $\limsup_N\lambda_N(U_i)\le\lambda(\bar U)$, we get
$$\limsup_N\mathcal P_N(O)\le\sum_i2C\cdot13^2\,\mu^+(\bar U_i)\,\lambda(\bar U)^{2/3}\le4C\cdot13^2\,\mu^+(\bar U)\lambda(\bar U)^{2/3}.$$

*No mass off the atoms of $\lambda$.* Let $\delta_0>0$ and let $Z=Z(\delta_0)$ be the set of atoms of $\lambda$ of mass at least $\delta_0$. It has at most $1/\delta_0$ points. Let $A_0\subset[1,12]$ be compact and disjoint from $Z$.

(i) There is $r_0=r_0(A_0,\delta_0)>0$ such that every interval $I$ of length at most $3r_0$ that meets $A_0$ has $\lambda(\bar I)\le2\delta_0$. Otherwise there are intervals $I_n$ with lengths tending to 0, meeting $A_0$, with $\lambda(\bar I_n)>2\delta_0$. A subsequence converges to a point $y\in A_0$, every neighbourhood of $y$ has $\lambda$ mass above $2\delta_0$, and so $\lambda(\{y\})\ge2\delta_0$, against $y\notin Z$.

(ii) Divide the line into closed cells of length $r_0$ and keep the cells $O_i$ that meet $A_0$. Let $O_i\subset V_i\subset\bar V_i\subset U_i$, where $V_i,U_i$ are the open intervals obtained by adding $r_0/8$ and $r_0/4$ at both ends. Each $U_i$ meets $A_0$ and has length $\frac32r_0$, so $\lambda(\bar U_i)\le2\delta_0$, and no point lies in more than two of the $\bar U_i$. Weak-* convergence on the open set $V_i$ and (6) give
$$\mathcal P(A_0)\le\sum_i\mathcal P(V_i)\le\sum_i\limsup_N\mathcal P_N(\bar V_i)\le C_2(2\delta_0)^{2/3}\sum_i\mu^+(\bar U_i)\le2C_2(2\delta_0)^{2/3}.$$

By inner regularity $\mathcal P([1,12]\setminus Z(\delta_0))\le2C_2(2\delta_0)^{2/3}$. The complement of the set of all atoms of $\lambda$ is contained in $[1,12]\setminus Z(\delta_0)$ for every $\delta_0$. Let $\delta_0\to0$. The same holds for $\mathcal Q$. $\square$'''.split('\n')
# ---- Lemma 9, covering
i=idx("*Proof.* Fix $\\delta_0>0$, $Z$ as above")
L[i:i+1]=r'''*Proof.* *Covering.* Fix $\delta_0>0$ and $\zeta>0$. Let $Z=Z(\delta_0)$ be as in the proof of Lemma 8, $Z'$ its open $\zeta$-neighbourhood and $A_0=[1,12]\setminus Z'$. Let $r_0=r_0(A_0,\delta_0)$ be the length from (i) there, and let $0<r'<\min(r_0,\zeta,1)/2$. Divide $[1,12]$ into cells of length at most $r'$, at most $11/r'+1$ of them. Keep those that meet $A_0$, and shorten each by $r'^2/4$ at both ends. The resulting closed intervals $O_1,\dots,O_n$ are pairwise disjoint and disjoint from $Z$, because their points have distance at least $\zeta-r'>0$ from $Z$. They cover $A_0$ up to a set of length at most $(11/r'+1)r'^2/2\le6r'$. Each has a neighbourhood $U_j$ with $\lambda(\bar U_j)\le2\delta_0$, by (i).

*Oscillation.* By (6) $\limsup_N(\mathcal P_N+\mathcal Q_N)(O_j)\le\omega:=2C_2(2\delta_0)^{2/3}$ for each $j$. By Lemma 1(b) $|k(x)-k(y)|\le\omega+o(1)$ for $x,y\in O_j$, with $o(1)$ uniform in $j$ because there are finitely many $j$. Since $k\to\bar k$ almost everywhere, $|\bar k(x)-\bar k(y)|\le\omega$ for almost all $x,y\in O_j$, and $|k-\bar k(y)|\le\omega+o(1)$ on $O_j$ for almost every $y\in O_j$. Let $k_j=\operatorname{ess\,inf}_{O_j}|\bar k|-2\omega$. Consider only $j$ with $k_j>0$. Then $|\bar k|>2\omega$ almost everywhere on $O_j$ and $\bar k$ oscillates by at most $\omega$, so $\bar k$ has one sign there. Suppose it is positive. (For $\bar k<0$ exchange the lists. $\psi$ is symmetric.) Then $k\ge k_j$ on all of $O_j$ for large $N$ (if $\omega=0$ then $\mu^\pm$ or $\lambda$ play no role and one replaces $\omega$ by any positive number). Let $\sigma_j=3k_jc^{-2/3}\min_{O_j}(1+x)^{-2}$.'''.split('\n')
i=idx("Tile $O_j$ by")
L[i:i+1]=r'''*Tiling.* Let $M_N=\lfloor N|O_j|/2R\rfloor$ and take $M_N$ disjoint half-open intervals $\mathcal I$ of length $2R/N$ in $O_j$. Add the inequalities of the claim. By superadditivity and monotonicity of $\psi$ the sum of the left sides is at most $\psi(N\mu_N^+(O_j)+M_N,N\mu_N^-(O_j)+M_N)$. Divide by $N$, use homogeneity, and let $N\to\infty$. As $\limsup_N\mu_N^\pm(O_j)\le\mu^\pm(O_j)$, $M_N/N\to|O_j|/2R$ and $\psi$ is continuous,
$$\psi\Big(\mu^+(O_j)+\frac{|O_j|}{2R},\ \mu^-(O_j)+\frac{|O_j|}{2R}\Big)\ \ge\ |O_j|\sigma_j^{1/4}-\frac{\theta_0|O_j|}{2R}.$$
Let $R\to\infty$. So $\psi(\mu^+(O_j),\mu^-(O_j))\ge|O_j|\sigma_j^{1/4}$.

*Summation.* The $O_j$ are disjoint and disjoint from $Z$, so $\sum_j\mu^\pm(O_j)\le1-\mu^\pm(Z)$. Superadditivity gives
$$\psi(1-\mu^+(Z),1-\mu^-(Z))\ge\sum_{j:\,k_j>0}|O_j|\sigma_j^{1/4}.$$
For almost every $x\in O_j$ we have $k_j\ge|\bar k(x)|-3\omega$, and $(1+x)^{-1/2}$ varies on $O_j$ by a factor $1+O(r')$. If $k_j\le0$ then $|\bar k(x)|\le3\omega$. So with $(u-v)_+^{1/4}\ge u^{1/4}-v^{1/4}$ for $u,v\ge0$,
$$\sum_{j:\,k_j>0}|O_j|\sigma_j^{1/4}\ge(1-O(r'))(3c^{-2/3})^{1/4}\int_{\bigcup O_j}(|\bar k|-3\omega)_+^{1/4}(1+x)^{-1/2}dx\ge\Theta(\bar k)-C_3\big(r'+\omega^{1/4}+|Z'|\big),$$
because $\bar k$ is bounded and the omitted set has length at most $6r'+|Z'|$. Here $|Z'|\le2\zeta/\delta_0$. Let first $r'\to0$, then $\zeta\to0$, then $\delta_0\to0$. Then $\omega\to0$, $Z(\delta_0)$ increases to the set of all atoms of $\lambda$, and $\mu^+(Z)\to n_1$, $\mu^-(Z)\to n_2$. Continuity of $\psi$ gives the lemma. $\square$'''.split('\n')
# ---- Section 5: plateau, caps
i=idx("**Caps.** On an interval of length $l$")
L[i:i+1]=r'''**Caps.** On an interval of length $l$ let $T$ be a given affine function, and let values and slopes $F_0,F_0'$ at the left end and $F_1,F_1'$ at the right end be given. Look for
$$F(t)=F_0+F_0't+6\int_0^t(t-\tau)^2T(\tau)d\tau+c_0t^2+c_1(t-l/2)_+^2,\qquad0\le t\le l .$$
Then $F'''=12T$ off $l/2$. With $\hat c_i=l^2c_i$, $I_0=6\int_0^l(l-\tau)^2T$ and $I_1=12\,l\int_0^l(l-\tau)T$ the end conditions are
$$\hat c_0+\tfrac14\hat c_1=\varrho_0:=F_1-F_0-F_0'l-I_0,\qquad2\hat c_0+\hat c_1=\varrho_1:=(F_1'-F_0')l-I_1 .$$
The determinant is $\frac12$ and the solution is $\hat c_0=2\varrho_0-\frac12\varrho_1$, $\hat c_1=2\varrho_1-4\varrho_0$. Also $|I_0|\le2l^3\max|T|$ and $|I_1|\le6l^3\max|T|$. The atoms sit at the two ends and at the middle. On the open pieces $|F''|\le2(|\hat c_0|+|\hat c_1|)l^{-2}+12l\max|T|$.

*Plateau caps.* Here $l=\nu h$. One end has zero data. The other has value 0 and slope $h^2T$, so slope times $l$ is at most $\nu h^3\max|T|$. Hence $|\varrho_0|,|\varrho_1|\le C\nu h^3\max|T|$, and with an absolute constant $C_4$
$$|F|\le C_4\nu h^3\max|T|,\qquad|F''|\le C_4\nu^{-1}h\max|T| .$$
Fix $\nu$ with $C_4\nu\le1/(12\sqrt3)$. Then the caps stay below half of the bound $h^3\max|T|/(6\sqrt3)$ of the plateau. $\nu$ does not depend on $N$ or $\kappa$.

*Transport caps.* Here $l=\varpi l_c$, where $l_c$ is the length parameter of the adjacent cell, $S=el_c^{-4}$ and $T=4S(x-z)$, so $|T|\le C_5el_c^{-3}$ on cell and cap. One end has value $e$ and slope of size at most $C_5e/l_c$, the other has zero data. $C_5$ depends only on the cell types used. Let the cap start at the cell (reflect it if it lies on the left of the cell). Then $\varrho_0=-e+O(\varpi e)$, $\varrho_1=O(\varpi e)$, because the slope term is at most $C_5\varpi e$ and $|I_0|+|I_1|\le8C_5\varpi^3e$. So $\hat c_0=-2e+O(\varpi e)$, $\hat c_1=4e+O(\varpi e)$, and with $\vartheta=t/l$
$$F=e\big[1-2\vartheta^2+4(\vartheta-\tfrac12)_+^2\big]+O(\varpi e),\qquad|F''|=O(e\varpi^{-2}l_c^{-2}).$$
The bracket decreases from 1 to 0 on $[0,1]$. So $|F|\le(1+C_6\varpi)e$. Fix $\varpi$ with $C_6\varpi\le\kappa/4$. The atoms are allowed atoms of size $O_\varpi(\epsilon N^2)$.'''.split('\n')
# ---- step sizes
i=idx("**Step 1. Plateau at 8.**")
L[i:i+1]=r'''**Step 1. Plateau at 8.** Let $y_8=\frac12\rho^{3/2}n_1^{-3/2}$ and $S=s_8=y_8/D(8)$ on $[8,8+l_8)$, $l_8=(M_1+2\nu)h$, $M_1=\lfloor n_1N\rfloor$. Here $T=(1+x)s_8-3J$ with $0\le J\le s_8l_8$, so $0<T\le(9+l_8)s_8$ for large $N$. Let $h$ be the solution of
$$h^3(9+l_8)^3s_8=6\sqrt3\,(1-\kappa)\epsilon .$$
The left side increases in $h$, so $h$ is unique. It is $O(\delta)$ and $l_8=O(L)$. By the plateau bound and $W\le(9+l_8)^2$, $W|F|\le(1-\kappa)\epsilon(1+O(h))$, since $h|T'|/\max|T|=O(h)$. Since $h=(1+o(1))(1-\kappa)^{1/3}C\delta s_8^{-1/3}/9$,'''.split('\n')
i=idx("*Ends.* At the right end of the first cell")
L[i:i+1]=r'''*Ends.* At the right end of the first cell and at the left end of the last cell put transport caps, leading from the value and slope of the cell to $F=F'=0$. The first cap occupies $[8-\varpi l,8]$. There $S$ is constant on the cell and its cap, $e=e(8)$, and in the equation for $l$ (now with $p=8$) the number $u_R$ is replaced by $a(m_1)+\varpi$, since $8-z=l(a(m_1)+\varpi)$. The last cap continues $S$ and $T$ of the last cell to the left. In both cases $e\le(1-\kappa)\epsilon/W$ on the cap, because $W$ is increasing and $e=e(p)$ with $p$ the right end of the piece. So $W|F|\le(1+\kappa/4)(1-\kappa)\epsilon\le(1-\kappa/2)\epsilon$. At the points where two capped pieces meet, $F=F'=0$ on both sides and the atoms add. This costs $O(1)$ endpoints.'''.split('\n')
i=idx("**Step 3. Plateau at $x_1$.**")
L[i:i+1]=r'''**Step 3. Plateau at $x_1$.** Cells have length $O(1/N)$. Stop the transport so that its last cap ends at a point $x_e$ with $x_1<x_e\le x_1+O(1/N)$. On $[x_e-l_1,x_e)$ put $S=-s_1$ with $s_1=J(x_e)/l_1$, so $J=0$ on the left of it, exactly. Use $M_2=\lfloor n_2N\rfloor$ steps, $l_1=(M_2+2\nu)h_1$. On the plateau $|T|=(1+x)s_1+3J\le(1+x_e)s_1+3J(x_e)$. Let $h_1$ be the solution of
$$h_1^3(1+x_e)^2\Big[(1+x_e)\frac{J(x_e)}{(M_2+2\nu)h_1}+3J(x_e)\Big]=6\sqrt3\,(1-\kappa)\epsilon .$$
The left side increases in $h_1$, so $h_1$ is unique. Since $J(x_e)\asymp L$, we get $h_1^2\asymp\epsilon N/L\asymp N^{-3}$, $l_1\asymp L$ and $s_1\asymp1$, and $3J(x_e)$ is smaller than the first term by a factor $O(L)$. As in Step 1, $W|F|\le(1-\kappa)\epsilon(1+O(h_1))$. To leading order $h_1=(1-\kappa)^{1/3}C\delta s_1^{-1/3}/(1+x_1)$ and $V_\kappa=(1+x_1)^3s_1l_1/L+o(1)=(1-\kappa)^{1/3}C(1+x_1)^2n_2s_1^{2/3}+o(1)$. Hence $s_1D(x_1)\to(V/(Cw(x_1)))^{3/2}n_2^{-3/2}=\frac12\rho^{3/2}G(s)n_2^{-3/2}=:y_1$. As $l_1=O(L)$ and $x_1>1$, the plateau lies in $[1,12]$. $T<0$ on it, so its interior atoms belong to list 2.

*Electron error so far.* The pieces are separate intervals, so the bounds do not add. For large $N$:

| piece | bound for $W\lvert F\rvert/\epsilon$ | total length |
|---|---|---|
| plateaus | $(1-\kappa)(1+O(h+h_1))$ | $O(L)$ |
| plateau caps | half of the line above | $O(\delta)$ |
| cells | $1-\kappa$ | at most 7 |
| junctions $[p,q]$ | $(1-\kappa)(1+O(N^{-5/4}))$ | $O(N\cdot N^{-9/4})$ |
| transport caps | $(1-\kappa)(1+\kappa/4)$ | $O(1/N)$ |

For the junctions, $F'$ runs monotonically from $g_l$ to $F_r'(q)$ on $[p,q]$, up to $O(N^{-3/2}\tau^2)$, so $|F'|=O(\epsilon N)$ and $|F-e_r|=O(\epsilon N\tau)=O(\epsilon N^{-5/4})$. Moreover $e_r\le(1-\kappa)\epsilon/W$ on $[p,q]$, because $q$ lies left of the right end of the right cell. So $W|F|\le(1-\kappa/2)\epsilon$ everywhere.'''.split('\n')
s='\n'.join(L)
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep(r" Moreover $|F|\le h^3(\max|T|/(6\sqrt3)+O(h|T'|))$. At both ends add a cap of length $\nu h$ that brings $F,F'$ to 0.", r" The extrema of $B_3$ on $[0,1]$ are $\pm1/(12\sqrt3)$ and $0\le B_4\le1/16$, so $|F|\le h^3(\max|T|/(6\sqrt3)+\frac3{32}h|T'|)$. At both ends add a cap of length $\nu h$ that brings $F,F'$ to 0.")
rep(r"The plateaus, caps and junctions contribute $o(\epsilon)$ to $\int WF$.", r"By the last column of the table the plateaus, caps and junctions contribute $o(\epsilon)$ to $\int WF$.")
open(p,'w').write(s)
E
cp proof.md ../work/proof_before_review.md; python3 -I ../work/edit_proof.py && grep -c ';' proof.md; grep -n "if \$\\\\omega=0\$" proof.md | cut -c1-40; tail -n 1 ../runs/consb_160000.log

description:
Expand the three compressed proof passages
````

### TOOL RESULT  2026-12-27T13:05:57

````
File "/WORK/PC-9010222/out/../work/edit_proof.py", line 44
    Then $F'''=12T$ off $l/2$. With $\hat c_i=l^2c_i$, $I_0=6\int_0^l(l-\tau)^2T$ and $I_1=12\,l\int_0^l(l-\tau)T$ the end conditions are
                ^
SyntaxError: invalid decimal literal
````

### TOOL CALL Bash  2026-12-27T13:06:16

````
command:
cd /WORK/PC-9010222/out; python3 -I - <<'E'
import re
p='../work/edit_proof.py'; s=open(p).read()
s=s.replace("=r'''",'=r"""').replace("'''.split(",'""".split(')
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep(r" (if $\omega=0$ then $\mu^\pm$ or $\lambda$ play no role and one replaces $\omega$ by any positive number)","")
rep(r"Divide $[1,12]$ into cells of length at most $r'$, at most $11/r'+1$ of them.",r"Divide $[1,12]$ into $\lceil11/r'\rceil$ closed cells of equal length, which is at most $r'$ and at least $r'/2$.")
rep(r"$F'$ runs monotonically from $g_l$ to $F_r'(q)$ on $[p,q]$, up to $O(N^{-3/2}\tau^2)$, so",r"$F''=F_r''+2A_0$ is negative on $[p,q]$ for large $N$, because $F_r''=O(N^{-5/2})$. So $F'$ decreases from $g_l$ to $F_r'(q)$,")
rep(r", so $|F'|=O(\epsilon N)$"if False else r" $|F'|=O(\epsilon N)$ and",r" $|F'|=O(\epsilon N)$ and")
open(p,'w').write(s)
E
cp ../work/proof_before_review.md proof.md; python3 -I ../work/edit_proof.py; echo "edit exit $?"; grep -c ';' proof.md; wc -w ../work/proof_before_review.md proof.md; grep -n "^\*\*Upper bound\|^\*Claim\|^Suppose the claim\|^\*Tiling\|^\*Summation\|^\*Electron\|^\*Transport caps\|^\*No mass" proof.md | cut -c1-70; tail -qn 1 ../runs/consb_160000.log ../runs/consb_400000.log

description:
Fix the edit script and apply the proof expansion
````

### TOOL RESULT  2026-12-27T13:06:16

````
edit exit 0
0
 5542 ../work/proof_before_review.md
 6581 proof.md
12123 total
127:*No mass off the atoms of $\lambda$.* Let $\delta_0>0$ and let $Z=
143:*Claim.* Fix $R>0$ and $\theta_0>0$. For large $N$ every half-open
145:Suppose the claim fails along a subsequence, with centres $x_N\to 
155:*Tiling.* Let $M_N=\lfloor N|O_j|/2R\rfloor$ and take $M_N$ disjoi
159:*Summation.* The $O_j$ are disjoint and disjoint from $Z$, so $\su
210:**Upper bound.** Choose the pairs so that $|Y-\tilde Y|/L$ approac
232:*Transport caps.* Here $l=\varpi l_c$, where $l_c$ is the length p
268:*Electron error so far.* The pieces are separate intervals, so the
````

### TOOL CALL Bash  2026-12-27T13:06:23

````
command:
cd /WORK/PC-9010222; cat > work/capcheck.py <<'E'
# independent numeric check of the expanded cap and step-size estimates (exact rationals / floats)
from fractions import Fraction as Fr
import random, math
random.seed(4)
def cap(l,T0,T1,F0,G0,F1,G1):
    # T(t)=T0+T1 t ; I0=6 int (l-t)^2 T, I1=12 l int (l-t)T
    I0=6*(T0*l**3/3+T1*l**4/12); I1=12*l*(T0*l**2/2+T1*l**3/6)
    r0=F1-F0-G0*l-I0; r1=(G1-G0)*l-I1
    return (2*r0-r1/2)/l**2,(2*r1-4*r0)/l**2
def F(t,l,T0,T1,F0,G0,c0,c1):
    p=max(t-l/2,0*t); return F0+G0*t+6*(T0*t**3/3+T1*t**4/12)+c0*t*t+c1*p*p
def dF(t,l,T0,T1,F0,G0,c0,c1):
    p=max(t-l/2,0*t); return G0+12*(T0*t**2/2+T1*t**3/6)+2*c0*t+2*c1*p
R=lambda:Fr(random.randint(-50,50),random.randint(1,20)); ok=True
for _ in range(300):
    l=Fr(random.randint(1,40),20);a=[R() for _ in range(6)];c=cap(l,*a)
    ok&=F(l,l,a[0],a[1],a[2],a[3],*c)==a[4] and dF(l,l,a[0],a[1],a[2],a[3],*c)==a[5]
print('cap end conditions exact:',ok)
# transport cap: sup/e -1 over varpi, cell (0,0) right end: f=2u^4-4u^2+1 at sqrt2, l_c=1,e=1, T=4u
for w in (.1,.03,.01,.003):
    u=2**.5; g=8*u**3-8*u; c=cap(w,4*u,4.,1.,g,0.,0.); m=max(abs(F(w*i/4000,w,4*u,4.,1.,g,*c)) for i in range(4001)); print('varpi',w,'(sup-1)/varpi',round((m-1)/w,3))
for nu in (.2,.1,.05): # plateau cap with T=1,h=1 : bound relative to 1/(6 sqrt3)
    c=cap(nu,1.,0.,0.,0.,0.,1.); m=max(abs(F(nu*i/4000,nu,1.,0.,0.,0.,*c)) for i in range(4001)); print('nu',nu,'cap/plateau',round(m*6*3**.5,3))
E
python3 -I work/capcheck.py

description:
Check the expanded cap estimates numerically
````

### TOOL RESULT  2026-12-27T13:06:23

````
cap end conditions exact: True
varpi 0.1 (sup-1)/varpi 0.865
varpi 0.03 (sup-1)/varpi 0.383
varpi 0.01 (sup-1)/varpi 0.147
varpi 0.003 (sup-1)/varpi 0.047
nu 0.2 cap/plateau 0.343
nu 0.1 cap/plateau 0.173
nu 0.05 cap/plateau 0.087
````

### TOOL CALL Bash  2026-12-27T13:06:38

````
command:
cd /WORK/PC-9010222; date -u; ps -eo pid,etimes,args | grep construct_big | grep -v grep | cut -c1-90; cat runs/consb_160000.log runs/consb_400000.log
python3 -I - <<'E'
p='out/log.md'; L=open(p).read().rstrip('\n').split('\n')
keep=[l for l in L if '12:43:29' not in l]
tail=[l for l in keep if '12:44:16' in l]; head=[l for l in keep if l not in tail]
new='''- Note on times. The next entries were first written in one block at 12:43:29 UTC. They are dated here by the modification times of the files each step produced, so each time is when the step ended.
- Sun Dec 27 12:25:14 UTC 2026 Half-cell recursion programmed. A longest cell splits into two independent half-cells, which gives the transport cost. Proof by counting sign changes.
- Sun Dec 27 12:25:41 UTC 2026 Reduced two-site problem programmed. Threshold near 0.005733 and limit ratio near 1.5865.
- Sun Dec 27 12:28:14 UTC 2026 First explicit pairs up to N = 10000. The ratio to K grows with N, but the yield was still above 1, so these pairs were not admissible.
- Sun Dec 27 12:31:27 UTC 2026 Pairs with smaller plateau height and yield below 1. Ratio to K 0.914, 1.061, 1.156 at N = 3000, 10000, 40000 with c near 10.5.
- Sun Dec 27 12:33:27 UTC 2026 Checker claims 1 to 4 pass, after a correction of the interval power at an exact zero.
- Sun Dec 27 12:34:27 UTC 2026 Table claim passes. The first check of the finite pair failed because the Bernstein boxes were too wide, not because the bound was exceeded. Added bisection.
- Sun Dec 27 12:35:05 UTC 2026 Final finite pair written, yield 0.996 before the top-up.
- Sun Dec 27 12:39:35 UTC 2026 Proof written. Upper bound by weak limits and scaled windows, reduction to two sites, compensation step for equal yields, explicit matching fits.
- Sun Dec 27 12:40:57 UTC 2026 First full run of the checker, all six claims pass.
- Sun Dec 27 12:41:47 UTC 2026 Repeated the search of public issues, the proposers' repository, citing papers and the web. No other answer found.
- Sun Dec 27 12:42:52 UTC 2026 Random attack on the two-site reduction. The first two versions were not informative (weak starts, then a wrong choice of path value). The corrected version reproduces the two-site values and found nothing larger. The proposal thread was read right after it.'''.split('\n')
open(p,'w').write('\n'.join(head+new+tail)+'\n')
p='out/sources.md'; s=open(p).read()
i=s.index('- Not opened, known only from titles')
s=s[:i]+'''- Crossref record of doi 10.1137/0717072, https://api.crossref.org/works/10.1137/0717072 . Bibliographic data only (Barrar and Loeb 1980, below).

# Not opened
Known only from titles, bibliographic records and search summaries. Nothing was taken from them.
- R. S. Johnson, On monosplines of least deviation, Trans. AMS 96 (1960).
- Barrar and Loeb, On monosplines with odd multiplicity of least norm, J. Anal. Math. 33 (1978) 12-38.
- Barrar and Loeb, Fundamental theorem of algebra for monosplines and related results, SIAM J. Numer. Anal. 17 (1980) 874-882.
- A. A. Zhensykbaev, Monosplines of minimal norm and the best quadrature formulae, Russian Math. Surveys 36:4 (1981) 121-180.
- A. A. Zhensykbaev, On monosplines with nonnegative coefficients, J. Approx. Theory 55 (1988) 172-182.
'''
s=s.replace("R. S. Johnson","Johnson")
open(p,'w').write(s)
E
cat out/log.md | cut -c1-110; tail -14 out/sources.md | cut -c1-140; grep -n "PC-" out/*.md out/summary.json | cut -c1-120

description:
Check background runs, rebuild log entries and sources
````

### TOOL RESULT  2026-12-27T13:06:38

````
Sun Dec 27 13:06:38 UTC 2026
 516948     170 timeout 5400 python3 -I work/construct_big.py 160000 10 2.7 0.8805 0.32 4.
 516950     170 timeout 5400 python3 -I work/construct_big.py 400000 10 2.7 0.8805 0.32 4.
 516953     170 python3 -I work/construct_big.py 160000 10 2.7 0.8805 0.32 4.69 0.835
 516954     170 python3 -I work/construct_big.py 400000 10 2.7 0.8805 0.32 4.69 0.86
- Sun Dec 27 08:04:17 UTC 2026 read entry, fetched proposer's note
- Sun Dec 27 08:13:16 UTC 2026 Derived a candidate limit problem. The endpoint budget splits into plateau cost
- Sun Dec 27 08:13:16 UTC 2026 Dead end: a staircase of endpoint pairs built without feedback gave electron er
- Sun Dec 27 08:13:16 UTC 2026 With feedback the error over prediction was 1.168 at n=20 and 1.053 at n=60.
- Sun Dec 27 08:13:16 UTC 2026 Candidate limit equals K up to c near 0.005733 and grows after that. The upper 
- Sun Dec 27 12:15:35 UTC 2026 Prior-work search finished. No public source gives the critical limit. The clos
- Note on times. The next entries were first written in one block at 12:43:29 UTC. They are dated here by the 
- Sun Dec 27 12:25:14 UTC 2026 Half-cell recursion programmed. A longest cell splits into two independent half
- Sun Dec 27 12:25:41 UTC 2026 Reduced two-site problem programmed. Threshold near 0.005733 and limit ratio ne
- Sun Dec 27 12:28:14 UTC 2026 First explicit pairs up to N = 10000. The ratio to K grows with N, but the yiel
- Sun Dec 27 12:31:27 UTC 2026 Pairs with smaller plateau height and yield below 1. Ratio to K 0.914, 1.061, 1
- Sun Dec 27 12:33:27 UTC 2026 Checker claims 1 to 4 pass, after a correction of the interval power at an exac
- Sun Dec 27 12:34:27 UTC 2026 Table claim passes. The first check of the finite pair failed because the Berns
- Sun Dec 27 12:35:05 UTC 2026 Final finite pair written, yield 0.996 before the top-up.
- Sun Dec 27 12:39:35 UTC 2026 Proof written. Upper bound by weak limits and scaled windows, reduction to two 
- Sun Dec 27 12:40:57 UTC 2026 First full run of the checker, all six claims pass.
- Sun Dec 27 12:41:47 UTC 2026 Repeated the search of public issues, the proposers' repository, citing papers 
- Sun Dec 27 12:42:52 UTC 2026 Random attack on the two-site reduction. The first two versions were not inform
- Sun Dec 27 12:44:16 UTC 2026 Extended the monotonicity check of the plateau weight to all of [1,12], reran t
- Xu et al., https://arxiv.org/abs/2603.22699 . Read the abstract only.
- P. Vogel, https://arxiv.org/abs/0708.0556 , also the conversion test in the text around Figs. 4 and 5. Took that a finite number of branch
- P. Huber, https://arxiv.org/abs/1106.0687 , also the description of the slice procedure and Fig. 2. Took the remark that the inversion is 
- L. Perisse et al., https://arxiv.org/abs/2304.14992 . Keyword lines on virtual branches only. Background on the summation method.
- Proposal thread, issue 10222 of the Physics Commons repository. Two comments, read 2026-12-27 12:42 UTC. The problem was accepted as PC-91
- Crossref record of doi 10.1137/0717072, https://api.crossref.org/works/10.1137/0717072 . Bibliographic data only (Barrar and Loeb 1980, be

# Not opened
Known only from titles, bibliographic records and search summaries. Nothing was taken from them.
- Johnson, On monosplines of least deviation, Trans. AMS 96 (1960).
- Barrar and Loeb, On monosplines with odd multiplicity of least norm, J. Anal. Math. 33 (1978) 12-38.
- Barrar and Loeb, Fundamental theorem of algebra for monosplines and related results, SIAM J. Numer. Anal. 17 (1980) 874-882.
- A. A. Zhensykbaev, Monosplines of minimal norm and the best quadrature formulae, Russian Math. Surveys 36:4 (1981) 121-180.
- A. A. Zhensykbaev, On monosplines with nonnegative coefficients, J. Approx. Theory 55 (1988) 172-182.
out/sources.md:10:- Proposal thread, issue 10222 of the Physics Commons repository. Two comments, read 2026-12-27 12:42
````

### TOOL CALL Bash  2026-12-27T13:07:23

````
command:
cd /WORK/PC-9010222/out; (cd . && OMP_NUM_THREADS=1 timeout 600 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/verify_exit.txt) & 
cd /WORK/PC-9010222/out; cat README.md | cut -c1-900; echo ======; grep -n '^## ' proof.md; sed -n '/^## 7/,/^## 8/p' proof.md | cut -c1-1500; wait; tail -12 check_output.txt | cut -c1-200; cat ../runs/verify_exit.txt

description:
Run the full checker and show the README and proof Section 7

timeout:
600000
````

### TOOL CALL Bash  2026-12-27T13:07:24

````
command:
cd /WORK/PC-9010222/out; python3 -I -c "
import json
d=json.load(open('summary.json'))
for k,v in d.items(): print('##',k,':',v if not isinstance(v,list) else ''); [print('  -',x[:420]) for x in (v if isinstance(v,list) else [])]"; ls . runs src; tail -3 runs/pair_N*.log | cut -c1-250

description:
Show the current summary.json and finite-pair logs
````

### TOOL RESULT  2026-12-27T13:07:57

````
# The critical limit of the finite-branch beta-spectrum conversion problem

**Result.** For $\epsilon=cN^{-9/2}$ the limit $\Phi(c)$ exists for every $c>0$ and $\Phi(c)=\rho(c)K$ with $K=0.0401402544\ldots$. Here $\rho(c)$ is the largest $\rho$ for which there are $s\in[\sqrt2,3]$ and $n_1,n_2\in(0,1]$ with

$$\rho^{3/2}\big(n_1^{-3/2}+G(s)n_2^{-3/2}\big)\le2,\qquad 2\,(3k_0\rho)^{1/4}c^{-1/6}(3-s)\le\psi(1-n_1,1-n_2).$$

$k_0=729K/1024$, $x=s^2-1$, $G(s)=\frac{D(x)/(1+x)^3}{D(8)/729}$, $D(x)=x^4(11x^3+77x^2+217x+175)/210$. The function $\psi(r_1,r_2)=r_{\min}[\sqrt2+\hat a(r_{\max}/r_{\min}-1)]$ is the exact price of transport. $\hat a$ is the least concave majorant of an explicit recursive sequence $a(0)=\sqrt2$, $a(1)=2.506433\ldots$, $a(2)=3.460182\ldots$ (`proof.md`, Section 2). The problem has three free variables and does not depend on $N$.

| $c$ | $\le c_*$ | 0.01 | 0.1 | 1 | 10 | 100 | $\to\infty$ |
|---|---|---|---|---|---|---|---|
| $\Phi(c)/K$ | 1 | 1.0019 to 1.0022 | 1.0488 to 1.0491 | 1.1602 to 1.1605 | 1.3075 to 1.3078 | 1.4435 to 1.4438 | 1.586495 to 1.586496 |

The threshold is $c_*=0.00573307\ldots$. The coefficient equals $K$ up to $c_*$ and is larger beyond it.

## Claims

1. The spectral identities behind the proof hold: $F'''=12T$, the bin formula $Y-\tilde Y=2[9^3J(9)-8^3J(8)]+o(L)$ and $d_B+Pd_A=D$. The four-point functional has the stated constant.
2. The longest interval on which a piecewise quartic with $f''''=48$, $m_1$ downward and $m_2$ upward jumps of $f''$ stays in $[-1,1]$ has length exactly $a(m_1)+a(m_2)$. The program encloses $a(m)$ and checks that its increments decrease up to $m=110$.
3. Every configuration of the limit problem is dominated by one with two sites, one at 8 and one at $x\le8$. With the proof in Sections 3 to 5 this gives the formula for $\Phi(c)$.
4. $\Phi(c)=K$ exactly for $c\le c_*$, $\Phi(c)>K$ for $c>c_*$, $0.00573307<c_*<0.00573308$, and the limit of $\Phi/K$ at infinity is $(2/(1+G(\sqrt2)))^{2/3}$.
5. The enclosures in the table.
6. An explicit pair of fits with $N=987$ made by the recipe of the proof is nonnegative, has yield exactly 1, electron discrepancy at most $3.401421\cdot10^{-13}$ and bin difference at least $1.959380\cdot10^{-3}$. This is an illustration and not part of the proof.

The proof itself (existence of the limit, upper bound for arbitrary pairs, matching nonnegative unit-yield sequences) is in `proof.md`. The program checks the finite inequalities that the proof uses, not the limit argument.

## Reproduce

`python3 -I verify.py` (about 35 seconds, one core, needs numpy and mpmath). `python3 -I verify.py 2 5` runs selected claims. Every claim contains a negative control. `check_output.txt` is the saved output.

- `table.json`, `pair.json`: certificates read by the program.
- `src/construct.py`, `src/gen_pair.py`, `src/gen_table.py`: how the certificates were found.
- `src/attack.py`: an independent random search with seven sites. It reproduces the two-site values and found nothing larger. Search output is in `runs/`.
- `runs/pair_N*.log`: larger pairs in 60-digit arithmetic. At $c$ between 10.3 and 10.6 the ratio to $K$ is 0.914, 1.061 and 1.156 for $N=3000$, 10000 and 40000. Convergence is slow, with corrections of relative size $N^{-1/2}$.

## Earlier work and what is new

The closest earlier result is the proposers' note (github.com/DelicateNorman/beta-bin-resolution, commit a161477). It has the identities, the plateau estimate, the value $K$ when $N^{9/2}\epsilon\to0$, a lower limit of at least $K$ for each fixed $c$ and at least $1.3K$ for large $c$. It says "The critical function is unknown to us." New here are the exact transport cost, the matching upper bound at fixed $c$, existence and value of $\Phi(c)$, the threshold $c_*$ and the limit at infinity.

Least-deviation problems for monosplines are classical (Johnson 1960, Barrar and Loeb 1978). Those papers could not be opened and are known to us only from titles and search summaries. Lemma
[... 2406 more characters cut ...]
````

### TOOL RESULT  2026-12-27T13:07:57

````
## [setup field] : [setup value]
## claim : full solution
## title : Critical limit exists for every c: explicit 3-variable maximum, equal to K exactly up to c*=0.005733
## open_part : The whole question: existence and value of the critical limit Phi(c) for every fixed c>0, with an upper estimate for arbitrary pairs of fits and matching nonnegative unit-yield sequences.
## builds_on : None
## result : For every fixed $c>0$ the limit $\Phi(c)$ exists and equals $\rho(c)K$ with $K=0.0401402544...$, where $\rho(c)$ is an explicit maximum over three variables that does not depend on $N$. The variables are the shares $n_1,n_2$ of the two endpoint lists spent on narrow plateaus at 8 and at one lower energy $x$, and $x$ itself. The remaining endpoints pay for carrying the compensation from 8 down to $x$, and the exact price is given by a recursively defined sequence $a(0)=1.41421...$, $a(1)=2.50643...$, $a(2)=3.46018...$ (longest quartic pieces that stay between -1 and 1). $\Phi(c)=K$ holds exactly for $c\le c_*$ and $\Phi(c)>K$ for $c>c_*$, with $0.00573307<c_*<0.00573308$. $\Phi(c)/K$ lies in [1.0019,1.0022], [1.0488,1.0491], [1.1602,1.1605], [1.3075,1.3078] and [1.4435,1.4438] for $c=0.01, 0.1, 1, 10, 100$. As $c\to\infty$ it increases to a limit between 1.586495 and 1.586496. The upper bound holds for arbitrary pairs without a spacing condition, and the matching fits are nonnegative with yield exactly 1.
## checker_note : The limit argument is a written proof. One program checks every finite inequality it uses with exact rationals and outward-rounded intervals, encloses the table values, and verifies an explicit pair with N=987 exactly from the defining spectra, with a negative control in each claim.
## sources : 
  - Proposers' note and README, https://github.com/DelicateNorman/beta-bin-resolution/tree/a1614778fec3ae8f20ea945d047fac1ecb468703, identities, plateau estimate, value K, statement that the critical function is unknown
  - P. Vogel, arXiv:0708.0556, https://arxiv.org/abs/0708.0556, section II, single-branch reflection and context
  - P. Huber, arXiv:1106.0687, https://arxiv.org/abs/1106.0687, section III, inversion with virtual branches, context
  - Li and Zhang, arXiv:1904.07791, https://arxiv.org/abs/1904.07791, abstract and Table 1 lines, shape factors, context
## software : Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1
## notes : 
  - Method: weak limits of endpoint counts and yields, scaled windows of length 1/N, a sign-change count for the longest cell, convexity to reduce to two sites, explicit cell-by-cell construction for the lower bound
  - Hypotheses: exactly the model of the problem (two shapes, surrogate weight, bin [8,9], endpoints in [1,12])
  - Closest earlier result: the proposers' note, with K for N^(9/2) eps to 0, liminf at least K for fixed c and at least 1.3K for large c
  - New beyond it: exact transport cost, matching upper bound at fixed c, existence and value of the limit, threshold c*, limit at infinity
  - The N=987 pair has ratio 0.708 K because corrections of relative size N^(-1/2) are still large. Uncertified 60-digit runs give 0.914, 1.061, 1.156 K at N=3000, 10000, 40000 near c=10.5
  - Classical papers on monosplines of least deviation could not be opened. The extremal lemma is proved from scratch
  - Open: rate of convergence, other weights, shapes and bins
## [setup field] : 
.:
README.md
check_output.txt
log.md
pair.json
proof.md
summary.json
runs
sources.md
src
table.json
verify.py

runs:
attack_c0.004_1.log
attack_c0.004_2.log
attack_c0.004_3.log
attack_c0.004_4.log
attack_c0.1_1.log
attack_c0.1_2.log
attack_c0.1_3.log
attack_c0.1_4.log
attack_c10_1.log
attack_c10_2.log
attack_c10_3.log
attack_c10_4.log
attack_c1_1.log
attack_c1_2.log
attack_c1_3.log
attack_c1_4.log
pair.log
pair_N10000.log
pair_N3000.log
pair_N40000.log
table.log

src:
attack.py
construct.py
gen_pair.py
gen_table.py
tail: option used in invalid context -- 3
````

### TOOL CALL Bash  2026-12-27T13:08:02

````
command:
cd /WORK/PC-9010222; for f in out/runs/pair_N*.log; do echo "== $f"; tail -n 3 $f | cut -c1-300; done; grep -n "sup\|eps" notes_review.md | cut -c1-500; grep -n "print" out/src/construct.py | tail -n 5 | cut -c1-250; wc -c runs/consb_*.log; tail -n 8 out/log.md | cut -c1-300; date -u; ls -la --time-style=full-iso work notes_review.md out/verify.py out/proof.md | awk '{print $7,$9}'

description:
Inspect finite-pair logs, reviewer wording and file times
````

### TOOL RESULT  2026-12-27T13:08:02

````
== out/runs/pair_N10000.log
N 10000 lists 9950 9696 cells 1141 sup/eps 1.072736 at 7.99993 yield 0.97737 xt 2.704145 amp*W/eps 0.05644805 ceff 10.4881 ratio/K 1.061313
== out/runs/pair_N3000.log
N 3000 lists 2974 2836 cells 329 sup/eps 1.072695 at 7.999759 yield 0.9662412 xt 2.707039 amp*W/eps 0.05632379 ceff 10.3149 ratio/K 0.9145104
== out/runs/pair_N40000.log
N 40000 lists 39894 39376 cells 4670 sup/eps 1.072749 at 7.999983 yield 0.9797143 xt 2.700958 amp*W/eps 0.05651132 ceff 10.60015 ratio/K 1.156093
3:CLOSEST_PRIOR: Proposers' note, github.com/DelicateNorman/beta-bin-resolution commit a161477 (proof.md sections 3, 12, 16 to 20): M_N ~ min(1,L), limit K when N^{9/2} eps -> 0, liminf >= K for fixed c, >= 1.3K for large fixed c. It has no sharp upper bound at fixed c and calls the transport cost "part of the open problem".
13:| Model: shapes 1 and P(x)+y^2, weight W=(1+x)^2, nonnegative atomic A,B on [1,12], at most N distinct endpoints per fit, yield exactly 1, bin [8,9], sup norm on [0,12], two independent lists, no spacing condition | not narrowed | proof.md sections 1, 3, 5 use exactly this model. The upper bound is for arbitrary pairs. The matching fits are nonnegative with yield exactly 1 (section 5, steps 4 and 5). |
27:- Lemma 1. I rederived by hand the identity for a B atom in (a), and the density -2y^3+6y^2 t in (c). Both correct. Lemma 2 (Markov on at most 2N+1 pieces) is correct, including J=O(eps) on [0,1), which forces k to return to 0 at x=1.
29:- Lemma 4 (longest cell has length a(m1)+a(m2)). The sign-change proof is correct as written (Gamma''' constant off knots, at most m1+m2 down-jumps, Rolle needs 2m+2 changes). Independent test by linear programming over cubic part and sign-restricted jumps, knots by Nelder-Mead, then the true sup norm on a 400001-point grid (`ref/cell2.py`). Best lengths found: (1,0) 3.920641 against 3.920647. (2,0) 4.874392 against 4.874396. (1,1) 5.012862 against 5.012866. (2,1) 5.940817 against 5.966615 (l
34:- Section 4. Hoelder step (7), Lemma 11 (Jensen with convex g) and the three cases are correct as far as I can see. Sampling check (`ref/red.py`): g=G^{2/5} increasing and convex on [sqrt2, sqrt10] (smallest second difference quotient 0.34), w decreasing on [1,12], inequality (10) holds on 3 million random points with margin/t^{0.6} >= 0.043, case C margin >= 0.0355 on [1.5625,3], and 2(1+eps)^{3/2}=2.115 < G9+1=2.534.
43:  - Pair N=987 (`ref/pair.py`, exact rationals, 15 samples per gap): lists 987 and 910, yields before top-up 0.996015769888 both (difference 2.3e-32), sampled sup|E-E~| = 3.399615e-13 at x=7.99925 (stated bound 3.401421e-13), |Y-Y~| = 1.959399860e-03 (stated bound 1.959380e-03), ratio 0.7085 K at c=10.141.
51:4. README line 33, proof.md line 254, summary.json line 21: "corrections of relative size N^{-1/2}" is stated as fact. It is not proved, and the four reported ratios (0.7085, 0.914, 1.061, 1.156 against a limit near 1.31) fit an exponent near 0.37. The larger runs also have sup/eps = 1.0727 and yield 0.966 to 0.980 (`runs/pair_N*.log`), so they are evaluated at an effective c. Reword to "observed, slow" and say that no finite example exceeds 1.156K. The finite examples illustrate the recipe. T
52:5. The proof is compressed. I found no error, but several steps are stated without detail: the passage to the limit at the end of Lemma 8 and bound (6), the covering in Lemma 9, the caps and the error accounting in section 5. I read these as routine and did not rederive every estimate. A short expansion of these three places would lower the risk of a return.
69:- Vogel, arXiv:0708.0556 (local cache, lines 116 to 144): test conversion with 40 branches, fitted endpoints and intensities. No bound in N and eps. Matches what the submission says.
217:    print('N', N, 'lists', k1, k2, 'cells', info['cells'], 'sup/eps', f(sup/info['eps']), 'at', f(where), 'yield', f(y1),
140 runs/consb_10000.log
  0 runs/consb_160000.log
142 runs/consb_3000.log
146 runs/consb_40000.log

[... 1991 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:08:20

````
command:
cd /WORK/PC-9010222; cat > work/edit_rest.py <<'E'
import json
def rep(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:50],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
rep('out/proof.md',[(r"Corrections of relative size $N^{-1/2}$ are still large at this $N$. For the same recipe in 60-digit arithmetic (not a proof) the ratio is $0.914K$, $1.061K$, $1.156K$ at $N=3000,10000,40000$ with $c$ between 10.3 and 10.6 and yields below 1. The limit there is about $1.31K$. These runs only illustrate the theorem.",
r"""This is far below the limit value, which is about $1.31K$ at this $c$.

The same recipe was run in 60-digit arithmetic for larger $N$. This is not a proof. The ratio is $0.914K$, $1.061K$, $1.156K$ at $N=3000,10000,40000$. In these runs the electron discrepancy exceeds the target $\epsilon$ by a factor of about 1.073, so the ratio is evaluated at the effective $c=N^{9/2}\sup|E-\tilde E|$, which lies between 10.3 and 10.6. The yields are 0.966 to 0.980, and the top-up to yield 1 was not carried out.

The observed convergence is slow. The gap to the limit in these four examples shrinks roughly like a power of $N$ with exponent near 0.37. This is a fit to four numbers, and no rate is proved. No finite example computed here exceeds $1.156K$. The examples illustrate the recipe and do not confirm the limit value numerically. The lower bound in Theorem 2 rests on the written proof in Section 5.""")])
rep('out/README.md',[
("At $c$ between 10.3 and 10.6 the ratio to $K$ is 0.914, 1.061 and 1.156 for $N=3000$, 10000 and 40000. Convergence is slow, with corrections of relative size $N^{-1/2}$.",
"The ratio to $K$ is 0.914, 1.061 and 1.156 for $N=3000$, 10000 and 40000. It is evaluated at the effective $c$ (between 10.3 and 10.6), because the discrepancy exceeds its target by a factor of about 1.073. The yields are 0.966 to 0.980, without a top-up to 1.\n\nThe observed convergence is slow, and no rate is proved. The limit at $c=10$ is about $1.31K$, and no finite example computed here exceeds $1.156K$. The finite examples illustrate the recipe. They do not confirm the limit value numerically. The lower bound rests on the written proof (`proof.md`, Section 5)."),
("# The critical limit of the finite-branch beta-spectrum conversion problem\n","# The critical limit of the finite-branch beta-spectrum conversion problem\n\nProblem PC-91150 (proposal issue 10222).\n"),
("(Johnson 1960, Barrar and Loeb 1978). Those papers could not be opened and are known to us only from titles and search summaries.",
"(Johnson 1960, Barrar and Loeb 1978 and 1980, Zhensykbaev 1981 and 1988). Those papers were not opened and are known to us only from titles, bibliographic records and search summaries. `sources.md` lists them."),
("The rate of convergence is not determined.","The rate of convergence in $N$ is not determined.")])
d=json.load(open('out/summary.json')); n=d['notes']
i=[k for k,x in enumerate(n) if x.startswith('The N=987 pair')][0]
n[i]="Finite examples illustrate the recipe and do not confirm the limit numerically. The checked N=987 pair has ratio 0.708 K. Uncertified 60-digit runs, with yields 0.966 to 0.980 and evaluated at an effective c between 10.3 and 10.6, give 0.914, 1.061, 1.156 K at N=3000, 10000, 40000, against a limit near 1.31 K. Observed convergence is slow and no rate is proved. The lower bound rests on the written proof"
i=[k for k,x in enumerate(n) if x.startswith('Classical papers')][0]
n[i]="Classical papers on monosplines of least deviation (Johnson 1960, Barrar and Loeb 1978 and 1980, Zhensykbaev 1981 and 1988) were not opened. The extremal lemma is proved from scratch"
n.insert(0,"Problem number: PC-91150 (proposal issue 10222)")
d['checker_note']="The limit argument, including the lower bound, is a written proof. One program checks the finite inequalities it uses with exact rationals and outward-rounded intervals, encloses the table values, and verifies an explicit pair with N=987 exactly from the defining spectra as an illustration, with a negative control in each claim."
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
cp out/README.md work/README_before_review.md; cp out/summary.json work/result_before_review.json
python3 -I work/edit_rest.py && echo edited
python3 -I /TOOLS/list_issues.py PC-91150 | tail -n 4 | cut -c1-300
sed -n 1,9p out/sources.md | cut -c1-160; grep -n "N^{-1/2}\|corrections" out/*.md out/summary.json | cut -c1-160; sed -n '54,75p' notes_review.md | cut -c1-500; date -u; wc -c runs/consb_*0000.log

description:
Apply the wording fixes and repeat the public issue search
````

### TOOL RESULT  2026-12-27T13:08:21

````
edited
0 issue(s) name PC-91150
# Sources opened
- Proposer's note and README, https://github.com/DelicateNorman/beta-bin-resolution/tree/a1614778fec3ae8f20ea945d047fac1ecb468703 . Took the identities, the coe
- P. Vogel, https://arxiv.org/abs/0708.0556 . Read the opening of section II. Took the single-branch reflection and threshold behavior.
- P. Huber, https://arxiv.org/abs/1106.0687 . Read the opening of section III. Took the context of virtual-branch inversion.
- Li and Zhang, https://arxiv.org/abs/1904.07791 . Read the abstract and the lines on shape factors and Table 1.
- Xu et al., https://arxiv.org/abs/2603.22699 . Read the abstract only.
- P. Vogel, https://arxiv.org/abs/0708.0556 , also the conversion test in the text around Figs. 4 and 5. Took that a finite number of branches leaves steps in t
- P. Huber, https://arxiv.org/abs/1106.0687 , also the description of the slice procedure and Fig. 2. Took the remark that the inversion is ill-posed and that a
- L. Perisse et al., https://arxiv.org/abs/2304.14992 . Keyword lines on virtual branches only. Background on the summation method.
out/proof.md:5:Notation of the problem: $P(x)=x(x+2)$, $W(x)=(1+x)^2$, $\epsilon=cN^{-9/2}$ with $c>0$ fixed, $\delta=\epsilon^{1/3}$, $L=N\delta=c^{1/3}N^{-1/2
7. `log.md` puts the work of 12:16 to 12:43 under one timestamp. The rule asks for one dated entry per step.
8. The problem number: `sources.md` says the proposal was accepted as PC-91150, the input still carries the placeholder 9010222. The release stage should use the right number.

FIXABLE is yes in the sense that items 1 to 4 and 6 take a few minutes. None of them blocks release.

## Novelty
- Proposers' repository (commit list fetched 13:00 UTC): one commit, a161477. No later answer.
- Proposers' README (raw file opened): "The critical function is unknown to us." Confirmed verbatim. Proposers' proof.md (raw file opened): section 3 has the four statements quoted in CLOSEST_PRIOR, section 20 says "is part of the open problem", section 1 says "The sharp tradeoff at the transition is open to us." No fixed-c upper bound with a sharp constant.
- `input/related_issues.json` and `input/accepted_results.json` are empty. `input/proposal_comments.md` holds one automatic message, no mathematics.
- Five web searches (of eight allowed): conversion error bounds in the number of virtual branches, the repository name with Zenodo and GitHub, least-norm monosplines with sign-restricted coefficients, Zhensykbaev monosplines with nonnegative coefficients, and the abstract statement (two N-atom mixing measures, truncated power kernels, sharp constant). No hit gives Phi(c), the transport cost, or the two-budget cell problem. The physics hits (Li and Zhang 1904.07791, CONFLUX 2503.18966) treat the 
- The result is strictly stronger than the note: sharp upper bound at fixed c, existence, value, threshold c*, limit at infinity. It is not a narrow special case, it is the question as posed.

## Sources I opened
- Proposers' README and proof.md at commit a161477 (raw.githubusercontent.com). Quotes above.
- Proposers' commit list, github.com/DelicateNorman/beta-bin-resolution/commits/main. One commit.
- Vogel, arXiv:0708.0556 (local cache, lines 116 to 144): test conversion with 40 branches, fitted endpoints and intensities. No bound in N and eps. Matches what the submission says.
- Huber, arXiv:1106.0687 (local cache, lines 741 to 829): virtual branches, "ill-posed in the mathematical sense". Matches what the submission says.
- Not opened (search summaries only): Johnson 1960, Barrar and Loeb 1978 and 1980, Zhensykbaev 1981, 1982, 1983.

## Text
Enclosures are rounded outward. Hypotheses are stated ("exactly the model of the problem"). The pair is labelled an illustration. The only overclaim is item 4.

Sun Dec 27 13:08:20 UTC 2026
140 runs/consb_10000.log
  0 runs/consb_160000.log
146 runs/consb_40000.log
  0 runs/consb_400000.log
286 total
````

### TOOL CALL Bash  2026-12-27T13:08:27

````
command:
cd /WORK/PC-9010222; sed -n 53p notes_review.md; for i in $(seq 1 11); do [ -s runs/consb_160000.log ] && break; sleep 10; done; date -u; cat runs/consb_*0000.log | cut -c1-220; ps -o pid,etimes,time,args -p 516953,516954 | cut -c1-100

description:
Read review item 6 and wait briefly for the N=160000 run

timeout:
130000
````

### TOOL CALL WebSearch  2026-12-27T13:08:28

````
query:
Zhensykbaev monosplines 1982 1983 extremality of monosplines of minimal deficiency least norm

mode:
standard
````

### TOOL RESULT  2026-12-27T13:09:27

````
6. Classical monospline literature (Johnson 1960, Barrar and Loeb 1978 and 1980, Zhensykbaev 1981 to 1988) was not opened by the authors and I could not open it either. Lemma 4 for one-sign cells may be classical. The README already claims no novelty for it and proves it from scratch, which is the right wording. Add Barrar and Loeb 1980 (SIAM, "Fundamental theorem of algebra for monosplines") and Zhensykbaev to the "not opened" list.
Sun Dec 27 13:09:27 UTC 2026
N 10000 lists 9950 9696 cells 1141 sup/eps 1.072736 at 7.99993 yield 0.97737 xt 2.704145 amp*W/eps 0.05644805 ceff 10.4881 ratio/K 1.061313
N 160000 lists 159742 158506 cells 18858 sup/eps 1.072752 at 7.999996 yield 0.9715385 xt 2.700277 amp*W/eps 0.05652579 ceff 10.64989 ratio/K 1.198511
N 40000 lists 39894 39376 cells 4670 sup/eps 1.072749 at 7.999983 yield 0.9797143 xt 2.700958 amp*W/eps 0.05651132 ceff 10.60015 ratio/K 1.156093
    PID ELAPSED     TIME COMMAND
 516954     339 00:05:38 python3 -I work/construct_big.py 400000 10 2.7 0.8805 0.32 4.69 0.86
````

### TOOL RESULT  2026-12-27T13:09:34

````
Web search results for query: "Zhensykbaev monosplines 1982 1983 extremality of monosplines of minimal deficiency least norm"

Links: [{"title":"mathnet.ru","url":"https://mathnet.ru/eng/im1702"},{"title":"m.mathnet.ru","url":"https://m.mathnet.ru/eng/im1702"},{"title":"Extremality of monosplines of minimal deficiency","url":"https://geodesic.mathdoc.fr/item/IM2_1983_21_3_a3"},{"title":"geodesic.mathdoc.fr","url":"https://geodesic.mathdoc.fr/export_citation/IM2_1983_21_3_a3/bib"},{"title":"Matematicheskie Zametki","url":"https://mathnet.ru/eng/mzm5758"},{"title":"geodesic.mathdoc.fr","url":"https://geodesic.mathdoc.fr/export_citation/IM2_1983_21_3_a3/enw"},{"title":"geodesic.mathdoc.fr","url":"https://geodesic.mathdoc.fr/export_citation/IM2_1983_21_3_a3/ris"},{"title":"Matematicheskie Zametki","url":"https://www.mathnet.ru/eng/mzm6154"},{"title":"Russian Mathematical Surveys","url":"https://mathnet.ru/eng/rm2999"},{"title":"m.mathnet.ru","url":"https://m.mathnet.ru/eng/mzm6154"}]

The search turned up the paper and its publication details, but not its full text.

- **The paper:** Zhensykbaev's "Extremality of monosplines of minimal deficiency" appeared in Russian as Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya, 1982, vol. 46, no. 6, pp. 1175–1198 (Mi im1702). The English translation is in Mathematics of the USSR-Izvestiya, 1983, vol. 21, no. 3, pp. 461–482 (Izvestiya. Mathematics, Tome 21 (1983) no. 3, pp. 461-482). The paper was received on 21.09.1981.
- **Main result:** The abstract defines classes of monosplines with boundary conditions at 0 and 1 and a bound on the total number of spline knots. It states that the monosplines with the smallest L_p-norms in these classes, and in their periodic analogues, belong to the subclasses where each knot carries only one term (the "minimal deficiency" case). The abstract also mentions theorems on snakes for monosplines (the monosplines that have the smallest L_p-norms ... belong to the subclasses).
- **Related work:** Zhensykbaev's "Extremal properties of monosplines and best quadrature formulas" appeared in Matematicheskie Zametki in 1982 (vol. 31, no. 2, pp. 281–298) (Zhensykbaev, "Extremal properties of monosplines and best quadrature formulas", Mat. Zametki, 31:2 (1982), 281–298). A separate paper, "Monosplines of minimal L1-norm," appeared in 1983 (Mat. Zametki, 33:6 (1983), 863–879). A 1981 survey, "Monosplines of minimal norm and the best quadrature formulae," appeared in Uspekhi Mat. Nauk (Uspekhi Mat. Nauk, 36:4(220) (1981), 107–159).

The 1982 date in your query matches the Russian original, and the 1983 date matches the English translation. Only abstracts and bibliographic records came back, so I could not verify the proofs or the exact theorem statements.


````

### TOOL CALL Bash  2026-12-27T13:09:51

````
command:
cd /WORK/PC-9010222; cp runs/consb_160000.log out/runs/pair_N160000.log
diff -q work/construct_big.py out/src/construct.py
cat > work/edit_160.py <<'E'
import json
def rep(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:60],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
rep('out/proof.md',[
("The ratio is $0.914K$, $1.061K$, $1.156K$ at $N=3000,10000,40000$.","The ratio is $0.914K$, $1.061K$, $1.156K$, $1.198K$ at $N=3000,10000,40000,160000$."),
("lies between 10.3 and 10.6.","lies between 10.3 and 10.7."),
("The gap to the limit in these four examples shrinks roughly like a power of $N$ with exponent near 0.37. This is a fit to four numbers, and no rate is proved. No finite example computed here exceeds $1.156K$.",
"Between successive examples the relative gap to the limit shrinks like a power of $N$ with exponent between about 0.22 and 0.39. The height of the plateau at 8 was chosen by hand for each $N$, so these exponents carry little meaning, and no rate is proved. No finite example computed here exceeds $1.199K$.")])
rep('out/README.md',[
("The ratio to $K$ is 0.914, 1.061 and 1.156 for $N=3000$, 10000 and 40000.","The ratio to $K$ is 0.914, 1.061, 1.156 and 1.198 for $N=3000$, 10000, 40000 and 160000."),
("(between 10.3 and 10.6)","(between 10.3 and 10.7)"),
("exceeds $1.156K$","exceeds $1.199K$")])
d=json.load(open('out/summary.json')); n=d['notes']
i=[k for k,x in enumerate(n) if x.startswith('Finite examples')][0]
n[i]=n[i].replace("between 10.3 and 10.6","between 10.3 and 10.7").replace("0.914, 1.061, 1.156 K at N=3000, 10000, 40000","0.914, 1.061, 1.156, 1.198 K at N=3000, 10000, 40000, 160000")
assert '160000' in n[i]
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
s=open('out/sources.md').read()
s=s.rstrip('\n')+'''
- A. A. Zhensykbaev, Extremality of monosplines of minimal deficiency, Math. USSR Izvestiya 21 (1983) 461-482 (Russian original 1982).
- A. A. Zhensykbaev, Extremal properties of monosplines and best quadrature formulas, Mat. Zametki 31:2 (1982) 281-298.
- A. A. Zhensykbaev, Monosplines of minimal L1-norm, Mat. Zametki 33:6 (1983) 863-879.
'''
open('out/sources.md','w').write(s)
for p in('out/README.md','out/summary.json'):
    s=open(p).read(); assert s.count('Zhensykbaev 1981 and 1988')==1
    open(p,'w').write(s.replace('Zhensykbaev 1981 and 1988','Zhensykbaev 1981 to 1988'))
E
python3 -I work/edit_160.py && echo ok
grep -n "y8\|argv" out/src/construct.py | head -n 8 | cut -c1-160
ls -la --time-style=full-iso runs/consb_160000.log runs/verify_exit.txt | awk '{print $7,$9}'

description:
Add the N=160000 run to the deliverables and extend the unopened-sources list
````

### TOOL RESULT  2026-12-27T13:09:51

````
ok
44:def build(N, c, x1, n1, n2, mu, kap=mpf(1)/100, y8=None, H=None):
80:    M1 = int(n1*N)-8; s8 = y8/D(mpf(8)); L1 = mpf(0)
211:    N, c, x1, n1, n2, mu, y8 = int(sys.argv[1]), *[mpf(v) for v in sys.argv[2:8]]
212:    at, info = build(N, c, x1, n1, n2, mu, y8=y8)
13:09:19.135158958 runs/consb_160000.log
13:07:57.514043770 runs/verify_exit.txt
````

### TOOL CALL Bash  2026-12-27T13:09:53

````
command:
cd /WORK/PC-9010222; for i in $(seq 1 11); do [ -s runs/consb_400000.log ] && break; sleep 10; done; date -u; cat runs/consb_400000.log | cut -c1-220

description:
Wait briefly for the N=400000 run

timeout:
130000
````

### TOOL RESULT  2026-12-27T13:11:43

````
Sun Dec 27 13:11:43 UTC 2026
````

### TOOL CALL Bash  2026-12-27T13:11:54

````
command:
cd /WORK/PC-9010222; cat >> out/log.md <<'E'
- Sun Dec 27 13:02:46 UTC 2026 Revision after an internal report. It found no error in the result and listed eight points (three in the checker, one overclaim on convergence, compressed proof steps, missing literature, log dates, problem number).
- Sun Dec 27 13:04:51 UTC 2026 Checker corrected. Case C of claim 3 now includes the box that contains 1.5625. Claim 4 rounds the end point 71/25 upward. The interval power function has range guards. A first cut-off at 1e-150 made the interval self-test fail, because the power 2.5 underflows there. The cut-off is now 1e-120 and the self-test passes. No claimed number changed.
- Sun Dec 27 13:06:16 UTC 2026 Proof expanded at the end of Lemma 8 with bound (6), in the covering of Lemma 9, and in the caps and error accounting of Section 5. The cap formulas were tested on 300 random rational cases and the sizes of the caps agree with the stated orders.
- Sun Dec 27 13:07:57 UTC 2026 Full run of the corrected checker, all six claims pass, exit code 0. Output saved.
- Sun Dec 27 13:08:20 UTC 2026 Removed the unproved statement on the size of the corrections in N. Observed convergence is called slow and no rate is claimed. Problem number PC-91150 added. Public issue search repeated, no issue on this problem.
- Sun Dec 27 13:09:19 UTC 2026 Larger finite pair with N = 160000 finished. Ratio to K 1.198 at effective c near 10.65, yield 0.972. The local exponents of the gap vary between about 0.22 and 0.39, so no exponent is quoted as a rate.
- Sun Dec 27 13:09:27 UTC 2026 Bibliographic search for the classical monospline papers. Barrar and Loeb 1980 and five papers of Zhensykbaev added to the list of sources not opened.
E
for i in $(seq 1 5); do [ -s runs/consb_400000.log ] && break; sleep 10; done
cat runs/consb_400000.log | cut -c1-220; date -u
python3 -I - <<'E'
import json,re,glob
d=json.load(open('out/summary.json'))
print(len(d['title']),d['setup field'],d['claim'],[k for k in d])
for v in d['result'],: print(len(re.findall(r'[.](?: |$)',v)),'\\,' in v,'\\\\' in v)
for p in glob.glob('out/*.md')+['out/summary.json']+glob.glob('out/src/*')+glob.glob('out/runs/*')+['out/verify.py']:
    s=open(p).read()
    if p.endswith(('.md','summary.json')): 
        if ';' in s: print('semicolon',p,s.count(';'))
    for w in ('notes_plan.md','notes_statement.md','notes_literature.md','notes_review.md','list_issues.py','[setup file]','notes.md','user','9010222'):
        if w in s: print(w,p)
E
grep -c '^- ' out/sources.md; ls -a out | tr '\n' ' '; du -sh out

description:
Append revision log entries and run the final consistency checks
````

### TOOL RESULT  2026-12-27T13:12:44

````
Sun Dec 27 13:12:44 UTC 2026
100 [setup value] full solution ['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes']
7 False False
18
. .. README.md check_output.txt log.md pair.json proof.md summary.json runs sources.md src table.json verify.py 424K	out
````

## ASSISTANT  2026-12-27T13:12:49

The deliverables are consistent now. While the N=400000 run finishes, I'm rereading the expanded proof passages, since no one has reviewed that text yet.

### TOOL CALL Bash  2026-12-27T13:12:50

````
command:
cd /WORK/PC-9010222; sed -n '90,164p' out/proof.md

description:
Reread Section 3 of the proof
````

### TOOL CALL Bash  2026-12-27T13:12:50

````
command:
cd /WORK/PC-9010222; sed -n '212,290p' out/proof.md

description:
Reread Section 5 of the proof
````

### TOOL RESULT  2026-12-27T13:12:51

````
## 3. Limit objects for the upper bound

Take a sequence $N\to\infty$ and admissible pairs with $\|E-\tilde E\|_\infty\le\epsilon$. Define on $[1,12]$ the measures

* $\mu_N^\pm$: $1/N$ times the counting measure of the endpoints of list 1 ($+$) and of list 2 ($-$),
* $\lambda_N=\frac12(d_A|A|+d_B|B|)$, of mass at most 1,
* $\mathcal P_N=(1+x)^2T^+L^{-1}dx$ and $\mathcal Q_N=(1+x)^2T^-L^{-1}dx$, of bounded mass by Lemma 2.

By Lemma 1(b), $k(x)-k(y)=\mathcal P_N((x,y))-\mathcal Q_N((x,y))$ for $x<y$, and $k(12)=0$, $k(1)=O(\epsilon/L)$. Pass to a subsequence along which all measures converge weakly-* to $\mu^\pm$ (mass at most 1), $\lambda$ (mass at most 1), $\mathcal P,\mathcal Q$, the functions $k$ converge almost everywhere to a function $\bar k$ of bounded variation, and $k(8),k(9)$ and the four masses $\mathcal P_N,\mathcal Q_N$ of $(8,12),(1,8),(9,12),(1,9)$ converge.

**Lemma 8.** For every $x\in[1,12]$ there are $s^\pm\ge0$ with
$$D(x)(s^++s^-)\le\lambda(\{x\}),\quad \mathcal P(\{x\})\le C(1+x)^2\mu^+(\{x\})(s^+)^{2/3},\quad \mathcal Q(\{x\})\le C(1+x)^2\mu^-(\{x\})(s^-)^{2/3},$$
and $\mathcal P,\mathcal Q$ are carried by the countable set of atoms of $\lambda$.

*Proof.* Let $U$ be an open interval of length at most $\rho$ (relative to $[0,13]$) containing $x$. Call a point good if it is not an endpoint and $|F''|\le\epsilon^{1/12}$. By Lemma 2 the other points have measure $O(N\epsilon^{5/12})=o(L)$ and, $T$ being bounded, they contribute $o(1)$ to $\mathcal P_N$. Let $s_U^\pm$ be the suprema of $S^\pm$ over good points of $U$.

*Yield.* By Lemma 2 there are good points near both ends of $U$ (or beyond 12, or below 1) where $S=o(1)$. At a good point $A((y,12])=-P(y)S(y)+o(1)$, because the tail of $H$ is $\frac12F''(y)+6\int_y^{12}T=o(1)$ and the tail of $PB$ is $P(y)S(y)+\int_y^{12}P'S=P(y)S(y)+o(1)$. The tail $S$ starts and ends at $o(1)$ and comes arbitrarily close to $s_U^+$ and $-s_U^-$. So $B$ has variation at least $2(s_U^++s_U^-)-o(1)$ on $U$, and $A$ at least $2P(x)(s_U^++s_U^-)-O(\rho)-o(1)$. With Lemma 1(d), $\lambda_N(U)\ge(D(x)-O(\rho))(s_U^++s_U^-)-O(\rho)(s_U^++s_U^-)-o(1)$.

*Cubic bound.* Suppose $T\ge m_0>0$ on an open block of length $h$ containing $n$ positive atoms of $H$, and $|F|\le e$. Then $h\le C(n+2)(e/m_0)^{1/3}$. Indeed, let $a=(1-1/\sqrt3)/2$ and $\mathcal D g=g(a)-g(1-a)+(g(1)-g(0))/\sqrt3$. This functional kills quadratics, is a positive multiple of the third divided difference on $0,a,1-a,1$, and equals $1/(6\sqrt3)$ on $x^3$. Cut the block at the positive atoms. On a part of length $l$ rescaled to $[0,1]$, $F-2m_0l^3x^3$ has nonnegative third derivative as a measure, since the remaining jumps of $F''$ are nonnegative. So $\mathcal DF\ge m_0l^3/(3\sqrt3)$. Sum over the $n+1$ parts. The end terms telescope, and $\sum l^3\ge h^3/(n+1)^2$. This gives $m_0h^3/(3\sqrt3(n+1)^2)\le2e(n+1+1/\sqrt3)$.

*Blocks.* Fix $\eta\in(0,1/4)$. As $B$ has bounded variation, $U$ splits into $O(\eta^{-2})$ open blocks on which $S$ oscillates by at most $\eta^2$. Keep the blocks in which $|S|>\eta$ at some good point. On the good points of the others $|T|\le C\eta+CL$, and there $\int|T|\le C(\eta+L)^{2/3}\int|T|^{1/3}\le C(\eta+L)^{2/3}L$. In a kept block let $s_b>\eta$ be the supremum of $|S|$ over its good points. $S$ has one sign there. If it is positive, then
$$(1+x)(s_b-\eta^2)(1-O(\rho))-O(L)\le T\le(1+x)(s_b+\eta^2)(1+O(\rho))+O(L)$$
on the block, and $e\le\epsilon(1+x)^{-2}(1+O(\rho))$. The cubic bound gives, with $n_b$ positive atoms of $H$ in the block,
$$\frac{(1+x)^2}L\int_bT\le C(1+x)^2\,\frac{n_b+2}N\,s_b^{2/3}\,(1+O(\rho+\eta)+o_\eta(1)).$$
Blocks with negative $S$ contribute nothing to $\mathcal P_N$, and are treated in the same way for $\mathcal Q_N$ with the negative atoms of $H$. Positive atoms of $H$ are endpoints of list 1, and the number of blocks is bounded for fixed $\eta$. Summing,
$$\mathcal P_N(U)\le C(1+x)^2\mu_N^+(U)(s_U^+)^{2/3}(1+O(\rho+\eta)+o_\eta(1))+O(\eta^{2/3})+o_\eta(1)
[... 9830 more characters cut ...]
````

### TOOL RESULT  2026-12-27T13:12:51

````
## 5. Matching sequences of fits

It is enough to treat strictly feasible data. If $\rho$ satisfies (1) with $s<3$, then every smaller $\rho$ satisfies both inequalities strictly, and after a small change $s>\sqrt2$ and $n_i<1$. If the maximum is $\rho=1$ at $s=3$, then every $\rho<1$ is strictly feasible with $s<3$ close to 3 and $n_1=n_2<1$ close to 1. So fix $\rho$, $s\in(\sqrt2,3)$, $n_i\in(0,1)$ with strict inequalities, and put $x_1=s^2-1\in(1,8)$, $V=\rho k_0$, $r_i=1-n_i$. We build fits with $\liminf|Y-\tilde Y|/L\ge(1-\kappa)^{1/3}\rho K$ for every small $\kappa>0$.

We prescribe a step function $S$ with $J(1)=0$ supported in $[1,12]$ and a compactly supported $C^1$ function $F$ with $F'''=12T$ off finitely many knots. Then $B=-dS$, $H(\{x\})=-\frac12[F'']_x$, $A=H-PB$ define signed atoms, and by Lemma 1(a) $F$ is their $(E-\tilde E)/W$, because both sides have the same third derivative and vanish near 13. Positive parts go to list 1, negative parts to list 2.

**Plateau.** On an interval where $S$ is constant and $T$ has constant sign take $M$ consecutive steps of length $h$. With $z\in[0,1]$ the local coordinate, $B_3=z^3-\frac32z^2+\frac12z$ and $B_4=z^2(1-z)^2$ (so $B_4'=4B_3$), put
$$F=2h^3T\,B_3(z)-\tfrac32h^4T'\,B_4(z).$$
Then $F'=2h^2TB_3'-4h^3T'B_3$, $F''=2hTB_3''-2h^2T'B_3'$, $F'''=12T$. At the nodes $F=0$, $F'=h^2T$, and $F''$ jumps by $-12hT$. So for $T>0$ all interior atoms are allowed atoms of list 1, and for $T<0$ of list 2. The extrema of $B_3$ on $[0,1]$ are $\pm1/(12\sqrt3)$ and $0\le B_4\le1/16$, so $|F|\le h^3(\max|T|/(6\sqrt3)+\frac3{32}h|T'|)$. At both ends add a cap of length $\nu h$ that brings $F,F'$ to 0.

**Caps.** On an interval of length $l$ let $T$ be a given affine function, and let values and slopes $F_0,F_0'$ at the left end and $F_1,F_1'$ at the right end be given. Look for
$$F(t)=F_0+F_0't+6\int_0^t(t-\tau)^2T(\tau)d\tau+c_0t^2+c_1(t-l/2)_+^2,\qquad0\le t\le l .$$
Then $F'''=12T$ off $l/2$. With $\hat c_i=l^2c_i$, $I_0=6\int_0^l(l-\tau)^2T$ and $I_1=12\,l\int_0^l(l-\tau)T$ the end conditions are
$$\hat c_0+\tfrac14\hat c_1=\varrho_0:=F_1-F_0-F_0'l-I_0,\qquad2\hat c_0+\hat c_1=\varrho_1:=(F_1'-F_0')l-I_1 .$$
The determinant is $\frac12$ and the solution is $\hat c_0=2\varrho_0-\frac12\varrho_1$, $\hat c_1=2\varrho_1-4\varrho_0$. Also $|I_0|\le2l^3\max|T|$ and $|I_1|\le6l^3\max|T|$. The atoms sit at the two ends and at the middle. On the open pieces $|F''|\le2(|\hat c_0|+|\hat c_1|)l^{-2}+12l\max|T|$.

*Plateau caps.* Here $l=\nu h$. One end has zero data. The other has value 0 and slope $h^2T$, so slope times $l$ is at most $\nu h^3\max|T|$. Hence $|\varrho_0|,|\varrho_1|\le C\nu h^3\max|T|$, and with an absolute constant $C_4$
$$|F|\le C_4\nu h^3\max|T|,\qquad|F''|\le C_4\nu^{-1}h\max|T| .$$
Fix $\nu$ with $C_4\nu\le1/(12\sqrt3)$. Then the caps stay below half of the bound $h^3\max|T|/(6\sqrt3)$ of the plateau. $\nu$ does not depend on $N$ or $\kappa$.

*Transport caps.* Here $l=\varpi l_c$, where $l_c$ is the length parameter of the adjacent cell, $S=el_c^{-4}$ and $T=4S(x-z)$, so $|T|\le C_5el_c^{-3}$ on cell and cap. One end has value $e$ and slope of size at most $C_5e/l_c$, the other has zero data. $C_5$ depends only on the cell types used. Let the cap start at the cell (reflect it if it lies on the left of the cell). Then $\varrho_0=-e+O(\varpi e)$, $\varrho_1=O(\varpi e)$, because the slope term is at most $C_5\varpi e$ and $|I_0|+|I_1|\le8C_5\varpi^3e$. So $\hat c_0=-2e+O(\varpi e)$, $\hat c_1=4e+O(\varpi e)$, and with $\vartheta=t/l$
$$F=e\big[1-2\vartheta^2+4(\vartheta-\tfrac12)_+^2\big]+O(\varpi e),\qquad|F''|=O(e\varpi^{-2}l_c^{-2}).$$
The bracket decreases from 1 to 0 on $[0,1]$. So $|F|\le(1+C_6\varpi)e$. Fix $\varpi$ with $C_6\varpi\le\kappa/4$. The atoms are allowed atoms of size $O_\varpi(\epsilon N^2)$.

**Step 1. Plateau at 8.** Let $y_8=\frac12\rho^{3/2}n_1^{-3/2}$ and $S=s_8=y_8/D(8)$ on $[8,8+l_8)$, $l_8=(M_1+2\nu)h$, $M_1=\lfloor n_1N\rfloor$. Here $T=(1+x)s_8-
[... 9910 more characters cut ...]
````

## ASSISTANT  2026-12-27T13:12:57

The expanded passages in Sections 3 and 5 hold up on rereading: I spot-checked the constants, the order of limits and the endpoint counts. The only thing left is the last finite run.

### TOOL CALL Bash  2026-12-27T13:12:58

````
command:
cd /WORK/PC-9010222; date -u; for i in $(seq 1 11); do [ -s runs/consb_400000.log ] && break; sleep 10; done; cut -c1-220 runs/consb_400000.log; ps -o pid,etimes,args -p 516950,516954 | cut -c1-90; date -u

description:
Check on the N=400000 run

timeout:
130000
````

### TOOL RESULT  2026-12-27T13:14:48

````
Sun Dec 27 13:12:58 UTC 2026
    PID ELAPSED COMMAND
 516950     660 timeout 5400 python3 -I work/construct_big.py 400000 10 2.7 0.8805 0.32 4.
 516954     660 python3 -I work/construct_big.py 400000 10 2.7 0.8805 0.32 4.69 0.86
Sun Dec 27 13:14:48 UTC 2026
````

## ASSISTANT  2026-12-27T13:14:51

The N=400000 run is only an extra illustration and no claim depends on it. I'm stopping it, which is safe because I started it, and logging that. Then I'll do the last checks.

### TOOL CALL Bash  2026-12-27T13:14:56

````
command:
cd /WORK/PC-9010222; kill 516954 516950 2>/dev/null; cat runs/consb_400000.log | cut -c1-200
T=$(date -u)
echo "- $T Reread the expanded proof sections. A further illustration run at N = 400000 was stopped after 11 minutes without output. No claim uses it. Deliverables final." >> out/log.md
python3 -I /TOOLS/list_issues.py PC-91150 | tail -n 2 | cut -c1-200
cat >> notes.md <<'E'

## Revision (2026-12-27, 13:02 to 13:15 UTC)
All eight review points handled. verify.py: case C mask, outward 71/25, pw guards (cut-off 1e-120, 1e-150 underflows). proof.md: Lemma 8, Lemma 9, Section 5 expanded, Section 7 reworded. N=160000 pair: 1.1985 K, yield 0.9715. N=400000 run stopped, unused. Verifier exit 0.
E
python3 -I -c "
import json,glob
json.load(open('out/summary.json'))
print([p for p in glob.glob('out/*.md')+['out/summary.json'] if ';' in open(p).read()])"
[ out/check_output.txt -nt out/verify.py ] && [ out/check_output.txt -nt out/table.json ] && [ out/check_output.txt -nt out/pair.json ] && echo output-current; grep -c PASS out/check_output.txt; tail -n 1 out/log.md; ps -p 516954,516950 | wc -l; ls out/__pycache__ 2>&1 | head -n 1

description:
Stop my optional run, log it, and do the last checks
````

### TOOL RESULT  2026-12-27T13:14:57

````
0 issue(s) name PC-91150
[]
output-current
6
- Sun Dec 27 13:14:56 UTC 2026 Reread the expanded proof sections. A further illustration run at N = 400000 was stopped after 11 minutes without output. No claim uses it. Deliverables final.
1
ls: cannot access 'out/__pycache__': No such file or directory
````

## ASSISTANT  2026-12-27T13:14:58

Done.
