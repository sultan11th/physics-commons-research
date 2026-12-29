# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91297. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T23:17:35 to 2026-12-28T23:54:20.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T23:17:35

[Instruction text removed. It starts the work on PC-91297 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T23:17:38

````
command:
cd /WORK/PC-9011725; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md input/*; ls [agent-state path redacted]

description:
List the working folder and file sizes
````

### TOOL RESULT  2026-12-28T23:17:38

````
Mon Dec 28 23:17:38 UTC 2026
.:
total 180
drwxrwxr-x    7 user user  4096 Dec 28 23:17 .
drwxrwxr-x 1204 user user 49152 Dec 28 23:17 ..
drwxrwxr-x    2 user user  4096 Dec 28 11:36 __pycache__
-rw-rw-r--    1 user user  6382 Dec 28 11:39 notes_statement.md
-rw-rw-r--    1 user user  1749 Dec 28 11:34 check.py
-rw-rw-r--    1 user user  2310 Dec 28 11:33 cls.py
-rw-rw-r--    1 user user  9800 Dec 28 23:13 code_search.md
-rw-rw-r--    1 user user  1680 Dec 28 11:36 cover.py
drwxrwxr-x    9 user user  4096 Dec 28 23:14 dl
-rw-rw-r--    1 user user   488 Dec 28 11:37 ineq.py
drwxrwxr-x    2 user user  4096 Dec 28 11:26 input
-rw-rw-r--    1 user user  2345 Dec 28 11:31 opt.py
drwxrwxr-x    2 user user  4096 Dec 28 11:39 out
-rw-rw-r--    1 user user  5314 Dec 28 11:39 notes_plan.md
-rw-rw-r--    1 user user  6085 Dec 28 23:17 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 28 23:14 runs
-rw-rw-r--    1 user user  2584 Dec 28 11:30 shape.py

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 28 11:26 .
drwxrwxr-x 7 user user 4096 Dec 28 23:17 ..
-rw-rw-r-- 1 user user    2 Dec 28 11:26 accepted_results.json
-rw-rw-r-- 1 user user 6493 Dec 28 11:26 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 11:26 proposal_comments.md
-rw-rw-r-- 1 user user 7578 Dec 28 11:26 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 11:26 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 11:26 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 11:39 .
drwxrwxr-x 7 user user 4096 Dec 28 23:17 ..
-rw-rw-r-- 1 user user 1157 Dec 28 23:17 log.md
-rw-rw-r-- 1 user user 1693 Dec 28 23:17 sources.md
   72   923  5314 notes_plan.md
   77  1029  6382 notes_statement.md
   43   957  6085 notes_literature.md
    0     1     2 input/accepted_results.json
    8   678  6493 input/problem.json
   14   140   856 input/proposal_comments.md
   82   863  7578 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  297  4604 32782 total
````

### TOOL CALL Bash  2026-12-28T23:17:39

````
command:
cd /WORK/PC-9011725; python3 -I /TOOLS/list_issues.py PC-9011725 | head -60; head -c 9000 notes_plan.md

description:
List public issues and read the plan
````

### TOOL RESULT  2026-12-28T23:17:39

````
0 issue(s) name PC-9011725
[setup line removed]

# Main target
Theorem to prove (answer YES): for every 0<l<u<infinity there is eta(l,u)>0 with Delta <= 1/2 - eta for all finite N, all k>0
and all real B_j with l <= h <= u. The numerics point to YES. No sign of a counterexample.

# What counts as settled
A proof uniform in N, k, n and B_j on the band. eta may come from compactness, but an explicit eta is better.
Not enough: more values of N, or extra hypotheses on B_j. A counterexample would be one certified instance with Delta >= 1/2 or a
sequence on a fixed band with limit >= 1/2.

# Routes
## Route 1 (best): show the loss at the maximum exceeds h/(4(1+h))
1. Phi(n) >= 1/4 + 1/(4(1+h)) + z/(2(z+h)), z=k^2. Known (proposer's note, eq. 3. I followed the argument, recheck it).
2. So it suffices that 1-Phi(n) >= h/(4(1+h)) + eta at z=0, plus control of the z terms. Routine for the moment, sign and
   polar tests (note section 6). Not checked for the optimised F of step 3b.
3. Loss tests from 1-Phi >= |<Y,LP>|^2/(z|Y|^2+|LY|^2):
   a. moment test, settles rho <= 1. Known (note eq. 6).
   b. sign-type test with F(X), X=e.b. Loss >= (1/2)E[X^2/(X^2+q/2+1+z)]. Found in the probe, short derivation, routine.
   c. polar test, U = polar part of the column b. Loss >= R h/(2(z+1+h(1+c/4))). Found in the probe, short derivation, routine.
4. Cover: every shape satisfies rho <= 1, or the sign test wins, or R >= 1/2 + c/8. OPEN, the one real step. No violation found numerically.
   - 4a. R >= 1/2 for the noncommuting b. Nearly done: m^2 + tr M0^2 + q1/2 >= h has a proof sketch, and q1 <= C(m^2-tr M0^2)
     with C<2 finishes it. C=1 seen numerically. OPEN but small.
   - 4b. Near two equal collinear nuclei: Szarek stability gives a gain linear in the distance, the costs look quadratic
     when rho>1. Plausible, not written.
   - 4c. Away from that point: R >= 1/2 + c/8 with a quantitative gain. OPEN. Observed slack about 0.1 in the loss at the shape where
     moment and sign fail.
5. Uniform eta. Either explicit from 4, or by compactness (loss is a supremum of continuous functionals, so it is lower
   semicontinuous, and limits are at most countably many nuclei plus a Gaussian field). Expected routine, needs care.

## Route 2: classical criterion only
Skip the polar test. Show max(moment test, optimised F(X) test) > h/(4(1+h)). This is an inequality on random sign sums, no operators.
No violation found for N between 3 and 11. OPEN: one analytic inequality with the correlated term q(eps), plus the z bookkeeping.

## Route 3: compactness first
Pass to limit models, then prove only the strict inequality model by model. Removes constants, still needs step 4 in strict form.

# Probe
Scripts are here, logs in runs/. Searches are local descents from random starts, so they are evidence, not proof.
- shape.py: R >= 1/2 held in all searches N=1..5. The polar test alone FAILS near two equal collinear nuclei with small transverse
  parts (c jumps to 1 there, deficit 0.125 in R-1/2-c/8). Adding the moment test still left deficits up to 6.7e-3.
- opt.py: with optimised g(|b|) the loss bound divided by h/(4(1+h)) had minimum 1.00907 for N=2..5, h in [0.05,54.6]. That is the
  value 1+1/(1+2h) of two equal rank-one nuclei at the largest h allowed. Exact zero-rate loss ratio stayed above 1.68 (N<=3).
- cls.py: larger of moment and optimised sign-type test, ratio >= 1.00907 for N=3,4,5,6,8. At h=1e6 it stayed above 1.
- check.py: both bounds lie below the exact loss on 37489 random cases with N<=4 (smallest difference 0.14 in the ratio). With rho>1 and h=1e4
  the sign-type ratio alone stayed >= 1.11 for N=4,6,9,11.
- cover.py: moment, plain sign and polar tests together cover all shapes searched, N=3..6 (only 3 descents at N=6). Moment and plain sign
  alone do not (deficit 1.7e-3 at N=5, g=0.79, where polar has slack 0.11).
- ineq.py: both inequalities of step 4a held on 51510 random cases, N<=5.

# The bar
- P
[... 1340 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T23:17:42

````
command:
cd /WORK/PC-9011725; cat notes_statement.md; echo ======; cat notes_literature.md

description:
Read brief and prior-work notes
````

### TOOL RESULT  2026-12-28T23:17:42

````
# Brief: uniform gap below 1/2 for the radical-pair contrast

## Exact statement (input/problem.json, field `statement`)
Two electron spin halves (Pauli sigma, sigma'), N>=1 nuclear spin halves (Pauli tau_j), arbitrary real 3x3 B_j, unit n:
  H_n = (1/2)[ sigma.(n + sum_j B_j tau_j) + sigma'.n ],  h = sum_j tr(B_j B_j^T),  M = 2^N,  P=(I-sigma.sigma')/4 (nuclear identity included).
  Phi(n) = (k/M) int_0^inf e^{-kt} Tr(P e^{-itH_n} P e^{itH_n}) dt,  Delta = max_n Phi - min_n Phi, common rate k>0.
Prove or disprove: for every 0<l<u<inf there is eta(l,u)>0 with Delta <= 1/2-eta for all finite N, all k>0, all B_j with l<=h<=u.
Even approach to 1/2 from below on one fixed band disproves it. Success = a complete proof (or such a counterexample).

## The bar
- Proposer's note: dl/note2/proof.md (452 lines, unreviewed). Delta<0.53249 for all N (sec. 7). Gap for N<=3 (sec. 8), rank <= 1 tensors
  (sec. 9), u<1 (sec. 6), max_j h_j -> 0 (sec. 10). For z=k^2 >= h/2 the gap is already uniform (end of sec. 6).
- Name this note as the closest earlier result.

## Notation
b_a = sum_j (B_j tau_j)_a (a=1,2,3). T = normalised nuclear trace. |b| = (sum_a b_a^2)^{1/2}. L X=[H_n,X]. z=k^2.
G_j=B_jB_j^T, G=sum G_j, h_j=tr G_j, g=lambda_max(G)/h, e = top eigenvector.
rho = (4 sum_{i<j} tr(G_iG_j) + sum_j e_2(G_j))/h^2,  e_2(G)=((tr G)^2-tr G^2)/2.
Threshold: THR(h) = h/(4(1+h)).

## Known ingredients (note, recheck before use)
(3)  Phi(n) >= 1/4 + 1/(4(1+h)) + z/(2(z+h)).
(4)  1-Phi(n) >= |<Y,LP>|^2/(z|Y|^2+|LY|^2) for any Y, inner product Tr/M.
Block form (singlet, three triplets): H=[[0,V^+],[V,T0]], V=b/2, T0=i(n+b/2)x. Triplet blocks sum the three diagonal traces.
(6)  Y=LP: 1-Phi >= h/(2(z+1+(1+rho)h)). Beats THR at z=0 when rho < 1+1/h.
So Delta<=1/2-eta follows from loss(z=0 form) >= THR+eta, provided the loss lost to z is paid by z/(2(z+h)).
  For a loss R h/(2(z+1+ah)) with R<=1, a>=1 this holds, since h(z+h) <= (1+ah)(z+1+ah). For the sign test (a=(1+g)/2) see note sec. 6.

## Tests found in the probe
Use Y=[[0,-U^+],[U,0]] with U a column operator. |Y|^2=2T(U^+U), <Y,LP>=2T(V^+U) when that is real,
|LY|^2 = |V^+U+U^+V|^2 + |VU^+ + UV^+|^2 + 2|T0 U|^2.
A. Polar test. U=b|b|^{-1} (zero on the kernel). Then |T0 U|^2 = |n x U|^2 + |b x U|^2/4. The cross term has zero real part: under time
   reversal U is odd and b x U is even, so <n x U, b x U> is imaginary. Result
     1-Phi >= R h/(2(z+1+h(1+c/4))),  R=(T|b|)^2/h,  c=|b x U|^2/h = |(b x b)|b|^{-1}|^2/h.
   (b x b) contains only single-nucleus commutators. Enough for THR: R >= 1/2 + c/8 (strict when R>1/2).
B. Optimised polar. U=b|b|^{-1}g(|b|). Optimising g gives at z=0
     loss >= (1/2) mean_k s_k^4/(s_k^4+kappa_k/4+s_k^2), s_k singular values of b, kappa_k=|(b x b)v_k|^2, v_k right singular vectors.
C. Sign-type test. U=(F(X),0,0), X=e.b, w_j parallel to B_j^T e, eps_j = eigenvalue of w_j.tau_j. X is diagonal in eps, and
     loss >= (1/2) E_eps[ X^2/(X^2+q/2+1+z) ],  q(eps)=<eps|b_perp^2|eps> = |beta(eps)|^2+tau,
   beta(eps)=sum_j eps_j (B_perp,j w_j), tau = |B_perp|^2 - sum_j|B_perp,j w_j|^2. F=sgn(X) gives back note eq. (7).
   The z bookkeeping is NOT checked for optimised F or g (tests B and C). Check it, or use F=sgn, or a truncated sign.

## Lemma 4a (R >= 1/2 for noncommuting b), proof sketch
S=[[0,b^+],[b,0]], |S|=diag(|b|,|b^+|). E_j = trace out nucleus j. Number operator Num=sum_j(1-E_j). E_j is positive and symmetric, so
<|S|,E_j|S|> >= <S,E_j S>, hence <|S|,Num|S|> <= <S,Num S> = <S,S> = 2h.
|b| has only even Pauli degree. |b^+| (3x3 matrix with nuclear entries) has even degrees with real symmetric coefficients and odd degrees
with imaginary antisymmetric ones. With M0=T(|b^+|) (3x3, trace = T|b| = m) and q1=|degree-1 part of |b^+||^2:
  2(h-m^2) + 2(h-tr M0^2) - q1 <= 2h, so m^2 + tr M0^2 + q1/2 >= h.
Missing: q1 <= C(m^2 - tr M0^2) with C<2. Then R >= 1/2 + (1/2-C/4)(m^2-tr M0^2)/h. C=1 is seen numerically, with equality for N=1.
Hint: positivity of A=|b^+| gives |T(A_ac
[... 8473 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T23:17:43

````
command:
cd /WORK/PC-9011725; cat input/proposal_issue.md; cat input/proposal_comments.md; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:3000])"; cat out/log.md out/sources.md; ls runs dl

description:
Read the problem statement and proposal
````

### TOOL RESULT  2026-12-28T23:17:43

````
# [Newly posed problem] Can a radical pair approach half contrast at bounded nonvanishing hyperfine strength?

### Origin

Newly posed from my own research

### Field

Spin chemistry — directional sensitivity of a static radical pair.

### Statement

A weak hyperfine coupling together with slow recombination can give half a unit of directional contrast in the limit. Does keeping the total hyperfine scale away from both zero and infinity force a uniform gap?

Take two spin-half electrons and $N\ge1$ spin-half nuclei with Pauli vectors $\sigma,\sigma'$ and $\tau_j$ respectively. Set the common electron Larmor frequency and $\hbar$ to one. With arbitrary real $3\times3$ matrices $B_j$ and a unit field direction $n$, use exactly

$$
 H_n=\tfrac12\left[\sigma\cdot(n+\sum_{j=1}^N B_j\tau_j)+\sigma'\cdot n\right],
 \qquad h=\sum_j\operatorname{tr}(B_j B_j^\top).
$$

Here $B_j$ is half the usual hyperfine tensor in spin-operator notation; $h$ is the mean-square nuclear field in external-field units. The second electron couples only to the external field. No other Hamiltonian terms, control or relaxation. Set $M=2^N$. The singlet projector $P=(I-\sigma\cdot\sigma')/4$ includes the nuclear identity. Start in $P/M$, with a common positive decay rate $k$ for singlet and triplet. Define

$$
 \Phi(n)=\frac{k}{M}\int_0^\infty e^{-kt}
 \operatorname{Tr}(P e^{-itH_n}P e^{itH_n})\,dt,\qquad
 \Delta=\max_{|n|=1}\Phi(n)-\min_{|n|=1}\Phi(n).
$$

Only the direction changes between the two yields. **Prove or disprove:** for every $0<l<u<\infty$ there exists $\eta(l,u)>0$ such that $\Delta\le1/2-\eta(l,u)$ for all finite $N$, all $k>0$ and all such tensors with $l\le h\le u$. Even approach from below on one fixed band suffices to disprove this.

### Best known result

Cai, Caruso and Plenio [1] discuss a sensitivity limit of 0.5 and numerical evidence favouring one nucleus. For $N=1$, $B_1=\operatorname{diag}(0,0,t)$ and $t^2\ll k\ll t\to0$, the yields parallel and perpendicular to the axis tend to $1/2$ and one. The strong-coupling plateau $1/4$ in [2] concerns a different regime.

In the attached note, for review, we obtain $\Delta<0.53249$ for all bath sizes. We prove the proposed uniform separation for $N\le3$, for arbitrary numbers of tensors each of rank at most one, and for $u<1$. We also exclude any violating sequence with $\max_j\operatorname{tr}(B_jB_j^\top)\to0$.

### What has been tried

A fourth spectral moment controls yield loss and a second test uses the matrix sign of one component of the nuclear field. For three nuclei an argument using the area of a triangle for the absolute moment of a sign sum closes the remaining range. Gaussian replacement controls diffuse baths at positive rates; monotonicity of each yield separately handles vanishing rates there. These estimates leave strongly directional baths with at least four nuclei, noncommuting components and at least one appreciable coupling.

### Why it matters

The question arose from trying to understand whether near-half response in the reference-probe model [1,3] requires an extreme coupling scale. A positive answer would rule out compensation by increasing the number of nuclei or the lifetime at bounded nonvanishing scale. The observable is a range of complete yields, distinct from the parameter-estimation bound in [PC-90916](https://github.com/OpenRSI-Foundation/physics-commons/issues/7906).

### How an answer can be checked

Submit a proof uniform over the band, a single certified instance reaching or exceeding half, or a rigorous sequence on a fixed band with limiting contrast at least half. The supplied finite checker uses integer residuals for the damped commutator equation to prove strict lower bounds from two chosen directions. A strict violation needs only those directions; equality or a limiting argument may require analytic certificates. Expert or formal review is needed for the unrestricted quantifiers.

### Sources

1. J. Cai, F. Caruso and M. B. Plenio, [Quantum limi
[... 10975 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T23:17:45

````
command:
cd /WORK/PC-9011725; sed -n 1,250p dl/note2/proof.md

description:
Read first half of the proposer's note
````

### TOOL RESULT  2026-12-28T23:17:45

````
# Can a spin compass approach half contrast without losing its hyperfine scale?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

Equal contributions. Research note for review, 28 December 2026.

## Abstract

In a static radical pair, one electron sees only the external field. The other couples to any finite number of initially unpolarized spin halves. The electrons start in the singlet and the two product channels have equal rates. The observable is the difference in complete singlet yield upon reorienting a field of fixed magnitude.

One weak axial coupling can give contrast arbitrarily close to $1/2$ as the rate also goes to zero [1]. We ask if there is a **uniform gap** below $1/2$ whenever the total mean-square hyperfine field stays in a fixed compact subinterval of $(0,\infty)$. Neither the number of nuclear spins nor the lifetime is bounded.

We obtain a universal upper bound of $0.53249$ and prove the proposed gap for up to three nuclei, for arbitrarily many rank-one tensors, for sufficiently weak total coupling on a fixed band, and in the limit of many individually negligible couplings. Key ingredients are a fourth-moment formula, a test operator made from the sign of a nuclear field, and a Gaussian replacement estimate. The results are for independent review.

## Guide

Sections 1–3 give the model, the near-half example and general yield bounds. Sections 4–7 prove the moment and sign estimates and combine them. Sections 8–10 address small baths, rank-one couplings and diffuse baths. Sections 11–12 cover verification and related work.

\newpage

# 1. The uniform question

Take two electron spin halves with Pauli vectors $\sigma,\sigma'$ and $N\ge1$ nuclear spin halves with Pauli vectors $\tau_j$. Work in units of the positive electron Larmor frequency. For real $3$ by $3$ matrices $B_j$ define
$$
 b=\sum_{j=1}^N B_j\tau_j,\qquad
 H_n=\tfrac12\left[\sigma\cdot(n+b)+\sigma'\cdot n\right],
 \qquad |n|=1 .
$$
Each $B_j$ is **half** the usual dimensionless hyperfine tensor in spin-operator notation. We allow all real matrices. With no nuclear Zeeman term or internuclear interactions, right rotations can be absorbed by independent nuclear basis changes. Even a real matrix of negative determinant can be made symmetric by a proper right rotation, using a signed singular value decomposition.

There is no electron exchange or dipolar term, time-dependent control, or relaxation. Put $M=2^N$, $P=(I-\sigma\cdot\sigma')/4$ including nuclear identity. The initial density is $P/M$. With common rate $k>0$ define
$$
 \Phi(n)=\frac{k}{M}\int_0^\infty e^{-kt}
 \operatorname{Tr}(P e^{-itH_n}P e^{itH_n})\,dt,\quad
 \Delta=\max_{|n|=1}\Phi(n)-\min_{|n|=1}\Phi(n).
$$
These extrema exist by continuity. All parameters except direction are held fixed when taking the difference. Let
$$
 G_j=B_jB_j^\mathsf T,\quad G=\sum G_j,\quad
 h_j=\operatorname{tr}G_j,\qquad h=\sum h_j.
$$
Thus $h$ is the total mean-square hyperfine field relative to the squared external field, using the normalized nuclear trace.

**Question.** For every $0<l<u<\infty$, is there $\eta(l,u)>0$ such that $\Delta\le1/2-\eta(l,u)$ for every $N,k,\{B_j\}$ with $l\le h\le u$?

\newpage

# 2. Why the scale matters

For the same coupling axis the angular contrast can be completely different in the strong and weak coupling regimes. Here is the weak regime explicitly, using the static-field reduction of [1, equation (2)]. Take one $B=\operatorname{diag}(0,0,t)$, $t>0$. The active electron sees $n\pm t e_z$ with equal probabilities. With $g(x)=k^2/(k^2+x^2)$,
$$
 \Phi(e_z)=\tfrac12(1+g(t)).
$$
For $n=e_x$, put $w=\sqrt{1+t^2}$, $c=1/w$. The singlet return amplitude at time $s$ in either sector is
$$
 \cos(ws/2)\cos(s/2)+c\sin(ws/2)\sin(s/2)
 =\tfrac{1+c}{2}\cos((w-1)s/2)+\tfrac{1-c}{2}\cos((w+1)s/2).
$$
Indeed it is half the trace of the relative spin rotation. Square and integrate against the exponential density. If $t^2\ll k\ll t$ as $t\downarrow0$, the first 
[... 10382 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T23:17:46

````
command:
cd /WORK/PC-9011725; sed -n 250,452p dl/note2/proof.md

description:
Read second half of the note
````

### TOOL RESULT  2026-12-28T23:17:46

````
$$
 \frac{l(1-u)}{4(1+u)(1+3u)}
$$
for $h\ge l>0$. More generally, a family with contrast approaching or exceeding $1/2$ on a band must pass arbitrarily close to or into $\rho\ge1+1/h$. It has to be sufficiently concentrated in direction as well as sufficiently strong.

There is also no high-rate escape. Convexity applied to (1) and $m_2=h/2$ gives $\Phi(n)\ge z/(z+h/2)$. Combined with (6), for $z\ge h/2$ and $h$ in a fixed band this leaves a uniform gap: for $z\ge h$ the first estimate alone gives $\Delta\le1/3$, and over $h/2\le z\le h$ the positive loss in (6) is uniformly bounded away from zero.

\newpage

# 7. A bound for arbitrary bath size

**Theorem.** Under the hypotheses in Section 1, $\Delta<0.53249$.

If $g_*\le77/100$, then $p\le(77/100)^2+(23/100)^2$. For $g_*\le1/2$ simply use $p\le g_*$, and above $1/2$ use $p\le g_*^2+(1-g_*)^2$. Thus $1+\rho\le v=2.2916$. For this $v\ge2$,
$$
 \frac1{4(1+h)}+\frac{h}{2(1+vh)}
      \ge \frac1{2v},
$$
as $v(1+vh)\ge2(1+h)$. Formula (8) gives $\Delta\le3/4-1/(2v)<0.532$.

For $g_*\ge77/100$, use $R\ge1/2$ in the other bound and
$$
 \frac1{4(1+h)}+\frac{g_* h}{2(2+(1+g_*)h)}
                 \ge\frac{g_*}{2(1+g_*)}.
$$
Indeed the numerator after clearing positive denominators is proportional to $2(1-g_*)+(1-g_*)^2 h$. Hence $\Delta\le3/4-77/354<0.53249$.

## Why the estimates stop short

The two extremizing directions need not align with the axes picked by the estimates. The loss test (6) discards $n^\mathsf T G n$, while (7) allows $n$ perpendicular to $e$ and keeps only a single component of the nuclear field. Both are relaxations. For example many equal, collinear, rank-one fields with large total variance can make the fourth-moment estimate poor. Section 9 gives the gap for those models by different means. The bound above is not claimed sharp.

\newpage

# 8. One, two and three nuclei

For $N=1$, (10) gives $\rho\le(1-p)/2\le1/3$. For $N=2$ it gives $\rho\le 3p/4+1/4\le1$. Thus (9) suffices. With Section 2 this also proves that the unrestricted supremum for one or two nuclei is $1/2$, approached as the scale goes to zero.

For $N=3$ it remains to treat $\rho>1$. Then (10) gives $p>5/7$, hence $g_*>3/4$ (otherwise $p\le5/8$). Abbreviate $g=g_*$, $e'=1-g$ and $r=\sum a_j^4$ using the three normalized weights from Section 5.

In the decomposition along the top axis and its orthogonal complement, the first diagonal entry of $G_j/h$ is $t_j=g a_j^2$, and the remaining two diagonal entries sum to $b_j\ge0$. Since $\sum b_j=e'$,
$$
 Q(G_j/h)\ge 2t_j^2-t_j b_j .
$$
Indeed the lower block contributes at least $b_j^2/2$ to the trace of the square, and the off-block terms contribute nonnegatively. Using $p\le g^2+(e')^2$, we get
$$
 1<\rho\le 2g^2(1-r)+2(e')^2+g e',
 \qquad 1-2r>\frac{e'(g-e')}{g^2}.                          \tag{11}
$$
The latter follows by subtracting $(g+e')^2$. In particular $r<1/2$.

\newpage

## An absolute moment from a triangle

Put $p_0=a_1+a_2+a_3$, $x_i=p_0-2a_i$. By expansion,
$$
 p_0 x_1 x_2 x_3=1-2r>0 .
$$
As at most one $x_i$ can be negative, all three must be positive. The weights form a nondegenerate triangle. Averaging the eight sign sums in absolute value now gives $R=p_0^2/4$, since $x_1+x_2+x_3=p_0$. Also $\sum_{i<j}x_i x_j=p_0^2-2$, using $\sum a_i^2=1$.

By $\sum_i1/x_i\ge9/p_0$ and $p_0^2\le3$,
$$
 R-\tfrac12
   =\tfrac14 x_1 x_2 x_3\sum_i1/x_i
   \ge \tfrac34(1-2r).
$$
Combine with (11) and $g>3/4$: $3(g-e')\ge2g$, so $R-1/2>e'/(2g)$. Thus $gR>1/2$, as required in (8).

## Uniformity, including eigenvalue ties

For three nuclei use (9) on the closed part $\rho\le1+1/(2u)$, so the numerator's bracket is at least $1/2$. On the other closed part $\rho\ge1+1/(2u)$ the top eigenvalue is simple. In particular $a_j^2$ is continuous in the data, independently of the choice of sign for the eigenvector. The sign-average expression for $R$ is continuous even when some sums vanish. The matrices on a fixed band form a compact set, so (8) and $gR>1/2$ give a
[... 11681 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T23:19:53

````
command:
cd /WORK/PC-9011725; mkdir -p work; cat > work/t1.py <<'E'
import numpy as np, sys
from numpy.linalg import eigh
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def paulis(N):
    out=[]
    for j in range(N):
        out.append([np.kron(np.kron(np.eye(2**j),p),np.eye(2**(N-1-j))) for p in s])
    return out
def bop(Bs,ta):
    return [sum(B[a,c]*ta[j][c] for j,B in enumerate(Bs) for c in range(3)) for a in range(3)]
def stats(Bs,ta):
    N=len(Bs);M=2**N
    b=bop(Bs,ta); S=sum(np.kron(s[a],b[a]) for a in range(3))
    w,v=eigh(S); f=lambda g:(v*g(w))@v.conj().T
    def E(X): X=X.reshape(2,M,2,M); return (X[0,:,0]+X[1,:,1])/2
    T=lambda X: np.trace(X).real/M
    h=sum((B**2).sum() for B in Bs)
    A=f(np.abs);J=f(np.sign);S2=f(lambda x:x*abs(x))
    A0,J0,S20=E(A),E(J),E(S2)
    m=T(A0)
    return m*m/h,(T(A0@A0)-T(J0@S20))/h,T(J0@J0),T(J0@S20)/h
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]))
    for N in (1,2,3,4,5):
        ta=paulis(N);best=[9,-9,-9,9]
        for t in range({1:3000,2:3000,3:2000,4:600,5:150}[N]):
            Bs=rng.normal(size=(N,3,3))*np.exp(rng.normal(size=(N,1,1)))*np.exp(rng.normal(size=(N,3,1))*rng.choice([0,1,2]))
            if t%3==1:
                Bs=np.array([np.eye(3)*rng.normal()+.2*rng.integers(0,2)*rng.normal(size=(3,3)) for _ in range(N)])
            if t%3==2:
                Bs=rng.integers(-1,2,size=(N,3,3))*1.0
                if (Bs==0).all(): continue
            r=stats(Bs,ta)
            best=[min(best[0],r[0]),max(best[1],r[1]),max(best[2],r[2]),min(best[3],r[3])]
        print(N,best,flush=True)
E
PY=$(python3 -c "import numpy" 2>/dev/null && echo python3 || echo /TOOLS/python3); echo $PY; OMP_NUM_THREADS=1 $PY -I work/t1.py 1

description:
Test the new sign-of-S operator bounds numerically
````

### TOOL RESULT  2026-12-28T23:19:55

````
python3
1 [np.float64(0.4999999999999992), np.float64(1.0000000000000007), np.float64(0.2500000000000007), np.float64(-0.2500000000000002)]
2 [np.float64(0.5000000000000001), np.float64(1.0000000000000009), np.float64(0.36107451552672415), np.float64(-0.24999536557081198)]
3 [np.float64(0.5268460963914819), np.float64(0.9999995430072303), np.float64(0.32453611794157894), np.float64(-0.24812407068893194)]
4 [np.float64(0.5942201637640774), np.float64(0.9999797136873199), np.float64(0.29631268877285366), np.float64(-0.232716112233781)]
5 [np.float64(0.6172154537925769), np.float64(0.9999722086947578), np.float64(0.269985320071112), np.float64(-0.20090079373142977)]
````

### TOOL CALL Bash  2026-12-28T23:27:17

````
command:
cd /WORK/PC-9011725; cat > notes.md <<'E'
# notes (session 1, start 23:17 UTC 28 Dec)
KEY NEW LEMMA (found 23:3x): S = sigma.b on active electron+nuclei, J = sgn(S) (J^2=1,[J,S]=0), Y=[J,P].
 LY = [ [sigma.n/2,J],P ] + (1/2)[J,[S,P]].  |1/2[J,[S,P]]|<=|[S,P]| => cost <= 2h. <Y,LP>=tau|S| (since PSP=0). cross terms vanish by time reversal.
 => loss 1-Phi >= m^2/(2(z+1+h)), m = tau|S| (normalised trace norm). No c/4 term! Enough: m^2 > h/2 (beats THR=h/(4(1+h))).
 NUMERICS: m^2>=h/2 in all random tests N<=5.
 Rank<=2 tensors: PROOF: generator with weights (1,1,2) on (tau1,tau2,tau3), parity Z=prod tau_j3 => |S| has weights>=2 => m^2>=h/2.
 Full rank: only m^2 >= (h-h3-q')/2, q'<=h3 (h3=sum of smallest squared singular values). OPEN: rank 3 at >=2 sites.
Test C (plan) alone is FALSE as a cover for N->inf (2D nearly isotropic gaussian from noncommuting sites, g=.55).
E
cat > work/t2.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
sys.path.insert(0,'work')
from t1 import *
def mfun(Bs,ta):
    b=bop(Bs,ta); S=sum(np.kron(s[a],b[a]) for a in range(3))
    return np.abs(np.linalg.eigvalsh(S)).mean()
def rho(Bs,co=1):
    G=np.array([B@B.T for B in Bs]);h=np.trace(G.sum(0))
    e2=sum((np.trace(g)**2-np.trace(g@g))/2 for g in G)
    c=(np.trace(G.sum(0)@G.sum(0))-sum(np.trace(g@g) for g in G))/2
    return (4*c+co*e2)/h**2
rng=np.random.default_rng(int(sys.argv[2]));N=int(sys.argv[1]);ta=paulis(N)
mode=sys.argv[3]; rs=[]
for t in range(int(sys.argv[4])):
    x0=rng.normal(size=9*N)*np.repeat([1,.6,.6]*N,3)
    def f(x):
        Bs=x.reshape(N,3,3);h=(x**2).sum();R=mfun(Bs,ta)**2/h
        if mode=="rho": R+=20*max(0,1.0-rho(Bs))**1
        if mode=="iso":
            pen=0
            for B in Bs:
                sv=np.linalg.svd(B,compute_uv=False); pen+=max(0,float(sys.argv[5])*sv[0]-sv[2])/sv[0]
            R+=5*pen
        return R
    r=minimize(f,x0,method='Powell' if N<3 else 'L-BFGS-B',options=dict(maxiter=300))
    r=minimize(f,r.x,method='Nelder-Mead',options=dict(maxiter=3000,adaptive=True))
    rs.append((r.fun,r.x))
rs.sort(key=lambda t:t[0])
print(N,mode,[round(r[0],5) for r in rs[:6]])
Bs=rs[0][1].reshape(N,3,3);h=(rs[0][1]**2).sum()
print(' rho',rho(Bs),'rho4',rho(Bs,4),'sv',[np.round(np.linalg.svd(B,compute_uv=False)/h**.5,3).tolist() for B in Bs],'G',np.linalg.eigvalsh(sum(B@B.T for B in Bs)/h).round(3))
E
export OMP_NUM_THREADS=1
for N in 2 3 4; do for m in "free" "rho" "iso 12 .5" ; do set -- $m; n=$([ $N = 4 ] && echo 6 || echo 16); timeout 900 python3 -I -c "import sys;sys.path.insert(0,'work');sys.argv=['x','$N','1','$1','$n','.5'];exec(open('work/t2.py').read())" > work/t2_${N}_$1.log 2>&1 & done; done; wait; cat work/t2_*.log

description:
Save notes and search for minima of the trace-norm ratio

timeout:
600000
````

### TOOL RESULT  2026-12-28T23:27:38

````
[1]   Done                    timeout 900 python3 -I -c "import sys;sys.path.insert(0,'work');sys.argv=['x','$N','1','$1','$n','.5'];exec(open('work/t2.py').read())" > work/t2_${N}_$1.log 2>&1
[2]   Done                    timeout 900 python3 -I -c "import sys;sys.path.insert(0,'work');sys.argv=['x','$N','1','$1','$n','.5'];exec(open('work/t2.py').read())" > work/t2_${N}_$1.log 2>&1
[3]   Done                    timeout 900 python3 -I -c "import sys;sys.path.insert(0,'work');sys.argv=['x','$N','1','$1','$n','.5'];exec(open('work/t2.py').read())" > work/t2_${N}_$1.log 2>&1
[4]   Done                    timeout 900 python3 -I -c "import sys;sys.path.insert(0,'work');sys.argv=['x','$N','1','$1','$n','.5'];exec(open('work/t2.py').read())" > work/t2_${N}_$1.log 2>&1
[5]   Done                    timeout 900 python3 -I -c "import sys;sys.path.insert(0,'work');sys.argv=['x','$N','1','$1','$n','.5'];exec(open('work/t2.py').read())" > work/t2_${N}_$1.log 2>&1
[7]   Done                    timeout 900 python3 -I -c "import sys;sys.path.insert(0,'work');sys.argv=['x','$N','1','$1','$n','.5'];exec(open('work/t2.py').read())" > work/t2_${N}_$1.log 2>&1
[8]-  Done                    timeout 900 python3 -I -c "import sys;sys.path.insert(0,'work');sys.argv=['x','$N','1','$1','$n','.5'];exec(open('work/t2.py').read())" > work/t2_${N}_$1.log 2>&1
[9]+  Done                    timeout 900 python3 -I -c "import sys;sys.path.insert(0,'work');sys.argv=['x','$N','1','$1','$n','.5'];exec(open('work/t2.py').read())" > work/t2_${N}_$1.log 2>&1
[6]+  Done                    timeout 900 python3 -I -c "import sys;sys.path.insert(0,'work');sys.argv=['x','$N','1','$1','$n','.5'];exec(open('work/t2.py').read())" > work/t2_${N}_$1.log 2>&1
2 free [np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5)]
 rho 0.6916891982579418 rho4 0.9999999999994998 sv [[0.607, 0.322, 0.167], [0.607, 0.322, 0.167]] G [0.056 0.208 0.737]
2 iso [np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5)]
 rho 0.5357073436995281 rho4 0.9999999999998772 sv [[0.492, 0.413, 0.296], [0.492, 0.413, 0.296]] G [0.175 0.341 0.484]
2 rho [np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.50001), np.float64(0.50001), np.float64(0.50001)]
 rho 0.9999999646861142 rho4 0.9999999999950184 sv [[0.707, 0.0, 0.0], [0.707, 0.0, 0.0]] G [0. 0. 1.]
3 free [np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5)]
 rho 0.6253293088318248 rho4 1.0 sv [[0.52, 0.477, 0.041], [0.0, 0.0, 0.0], [0.52, 0.477, 0.041]] G [0.003 0.455 0.542]
3 iso [np.float64(0.50119), np.float64(0.50169), np.float64(0.5021), np.float64(0.50242), np.float64(0.50392), np.float64(0.50596)]
 rho 0.5153989707929246 rho4 0.9999956014069681 sv [[0.46, 0.42, 0.334], [0.002, 0.001, 0.001], [0.461, 0.42, 0.334]] G [0.224 0.353 0.423]
3 rho [np.float64(0.50491), np.float64(0.50554), np.float64(0.50566), np.float64(0.50828), np.float64(0.51271), np.float64(0.51347)]
 rho 0.9999883308511248 rho4 1.000052622518783 sv [[0.707, 0.003, 0.001], [0.007, 0.004, 0.001], [0.707, 0.005, 0.001]] G [0. 0. 1.]
4 free [np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.56251), np.float64(0.57147), np.float64(0.57724)]
 rho 0.5744489176775663 rho4 0.9999999999999999 sv [[0.0, 0.0, 0.0], [0.592, 0.578, 0.0], [0.408, 0.386, 0.0], [0.0, 0.0, 0.0]] G [0.    0.483 0.517]
4 iso [np.float64(0.52057), np.float64(0.56525), np.float64(0.5707), np.float64(0.61556), np.float64(0.64437), np.float64(0.65353)]
 rho 0.5530105768248672 rho4 0.9988056074796334 sv [[0.03, 0.02, 0.016], [0.498, 0.427, 0.256], [0.021, 0.013, 0.013], [0.5, 0.431, 0.256]] G [0.132 0.369 0.499]
4 rho [np.float64(0.56252), np.float64(0.56254), np.float64(0.56255), np.float64(0.5666), np.float64(0.56902), np.float64(0.57194)]
 rho 1.4996138333543374 rho4 1.4997191525301206 sv [[0.5, 0.006, 0.0], [0.5, 0.004, 0.0], [0.5, 0.007, 0.0], [0.5,
[... 26 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T23:28:04

````
command:
cd /WORK/PC-9011725; cat > work/lp.py <<'E'
import numpy as np, itertools, sys
from scipy.optimize import linprog
# all B_j diagonal (signs allowed). words: (e, w1..wN) with even total number of nonidentity letters (time reversal)
def com(a,b): return 1 if (a==0 or b==0 or a==b) else -1
def chi(g,w):
    r=1
    for a,b in zip(g,w): r*=com(a,b)
    return r
def lp(beta,verbose=False):
    N=len(beta);beta=np.array(beta,float);beta/=np.sqrt((beta**2).sum())
    words=[w for w in itertools.product(range(4),repeat=N+1) if sum(x>0 for x in w)%2==0]
    gs=list(itertools.product(range(4),repeat=N+1))
    X=np.array([[chi(g,w) for w in words] for g in gs])
    sv=np.zeros(len(gs))
    for i,g in enumerate(gs):
        for j in range(N):
            for c in range(3):
                w=[0]*(N+1);w[0]=c+1;w[j+1]=c+1
                sv[i]+=beta[j,c]**2*chi(g,w)
    c=np.array([1.0 if not any(w) else 0 for w in words])
    r=linprog(c,A_ub=-X,b_ub=-np.abs(sv),A_eq=np.ones((1,len(words))),b_eq=[1],method='highs')
    if verbose:
        print('min m2',r.fun)
        for i,g in enumerate(gs):
            if r.ineqlin.marginals[i]<-1e-7: print(' g',g,'lam',round(-r.ineqlin.marginals[i],4),'S',round(sv[i],3))
        for w,x in zip(words,r.x):
            if x>1e-7: print('   word',w,round(x,4))
    return r.fun
if __name__=="__main__":
    lp([[1,1,1]],1)
    lp([[1,1,1],[1,1,1]],1)
    lp([[3,2,1],[3,2,1]],1)
    print(lp([[3,2,1],[2,1,3]]),lp([[3,2,1],[3,2,0]]),lp([[3,2,1]]*3),lp([[3,1,1],[3,1,1],[1,1,1]]))
E
python3 -I work/lp.py | head -70
cat > work/eq.py <<'E'
import sys;sys.path.insert(0,'work')
from t1 import *
ta=paulis(2)
for sg in (1,-1):
  for be in ([3,2,1],[1,1,1],[3,1,1]):
    Bs=[np.diag(be).astype(float),np.diag([be[0],be[1],sg*be[2]]).astype(float)]
    b=bop(Bs,ta);S=sum(np.kron(s[a],b[a]) for a in range(3));w=np.linalg.eigvalsh(S);h=2*sum(x*x for x in be)
    print(sg,be,np.round(w,3),'R',np.abs(w).mean()**2/h)
E
python3 -I work/eq.py

description:
Solve the Pauli-channel linear program and inspect equality cases
````

### TOOL RESULT  2026-12-28T23:28:04

````
min m2 0.5000000000000001
 g (0, 2) lam 0.25 S -0.333
 g (0, 3) lam 0.25 S -0.333
 g (3, 2) lam 0.25 S -0.333
 g (3, 3) lam 0.25 S 1.0
   word (0, 0) 0.5
   word (1, 1) 0.1667
   word (2, 2) 0.1667
   word (3, 3) 0.1667
min m2 0.5000000000000001
 g (0, 1, 2) lam 0.125 S -0.333
 g (0, 3, 1) lam 0.125 S -0.333
 g (1, 0, 3) lam 0.125 S -0.333
 g (1, 2, 0) lam 0.125 S -0.333
 g (2, 0, 1) lam 0.125 S -0.333
 g (2, 2, 2) lam 0.125 S 1.0
 g (3, 1, 0) lam 0.125 S -0.333
 g (3, 3, 3) lam 0.125 S 1.0
   word (0, 0, 0) 0.5
   word (0, 1, 1) 0.1667
   word (0, 2, 2) 0.1667
   word (0, 3, 3) 0.1667
min m2 0.5
 g (0, 1, 3) lam 0.125 S -0.286
 g (0, 3, 2) lam 0.125 S -0.643
 g (2, 0, 3) lam 0.125 S -0.071
 g (2, 3, 0) lam 0.125 S -0.071
 g (3, 0, 2) lam 0.125 S -0.286
 g (3, 1, 0) lam 0.125 S -0.643
 g (3, 3, 3) lam 0.25 S 1.0
   word (0, 0, 0) 0.5
   word (0, 1, 1) 0.1429
   word (2, 0, 2) 0.0357
   word (2, 2, 0) 0.0357
   word (3, 0, 3) 0.1429
   word (3, 3, 0) 0.1429
0.642857142857143 0.5 0.4642857142857142 0.4699999999999999
1 [3, 2, 1] [-8.226 -8.226 -0.     0.     1.822  1.822  6.404  6.404] R 0.6041969341022345
1 [1, 1, 1] [-4. -4.  0.  0.  2.  2.  2.  2.] R 0.6666666666666666
1 [3, 1, 1] [-7.123 -7.123 -0.     0.     1.123  1.123  6.     6.   ] R 0.5765753835648403
-1 [3, 2, 1] [-7.483 -7.483 -0.    -0.     0.     0.     7.483  7.483] R 0.4999999999999999
-1 [1, 1, 1] [-3.464 -3.464 -0.    -0.     0.     0.     3.464  3.464] R 0.5000000000000001
-1 [3, 1, 1] [-6.633 -6.633 -0.    -0.     0.     0.     6.633  6.633] R 0.5
````

### TOOL CALL Bash  2026-12-28T23:28:19

````
command:
cd /WORK/PC-9011725; cat > work/lp2.py <<'E'
import sys;sys.path.insert(0,'work')
import numpy as np, itertools
from scipy.optimize import linprog, minimize
from lp import chi
class LP:
    def __init__(s,N):
        s.N=N
        s.words=[w for w in itertools.product(range(4),repeat=N+1) if sum(x>0 for x in w)%2==0]
        s.gs=list(itertools.product(range(4),repeat=N+1))
        s.X=np.array([[chi(g,w) for w in s.words] for g in s.gs])
        s.K=np.zeros((len(s.gs),N,3))
        for i,g in enumerate(s.gs):
            for j in range(N):
                for c in range(3):
                    w=[0]*(N+1);w[0]=c+1;w[j+1]=c+1;s.K[i,j,c]=chi(g,w)
        s.c=np.array([1.0 if not any(w) else 0 for w in s.words])
    def val(s,b):
        b=np.asarray(b,float);b=b/np.sqrt((b**2).sum())
        sv=(s.K*b**2).sum((1,2))
        r=linprog(s.c,A_ub=-s.X,b_ub=-np.abs(sv),A_eq=np.ones((1,len(s.words))),b_eq=[1],method='highs')
        return r.fun,r,sv
def rho(b,co=1):
    G=b**2/(b**2).sum()
    c=sum((G[i]*G[j]).sum() for i in range(len(b)) for j in range(i))
    e=sum(g[0]*g[1]+g[0]*g[2]+g[1]*g[2] for g in G)
    return 4*c+co*e
if __name__=="__main__":
    N=int(sys.argv[1]);L=LP(N);rng=np.random.default_rng(int(sys.argv[2]))
    import time;t0=time.time();out=[]
    while time.time()-t0<50:
        b=np.abs(rng.normal(size=(N,3)))*[1,.5,.5]*np.exp(.5*rng.normal(size=(N,1)))
        r=rho(b)
        if r<1: continue
        out.append((L.val(b)[0],r,np.round(b/np.sqrt((b**2).sum()),3).tolist()))
    out.sort(key=lambda t:t[0]);print(N,len(out));
    for o in out[:4]: print(o)
E
for a in "3 1" "3 2" "4 1" "4 2"; do python3 -I work/lp2.py $a & done; wait

description:
Evaluate the linear program inside the region where the moment test fails
````

### TOOL RESULT  2026-12-28T23:29:11

````
3 1783
(0.48431919415348945, np.float64(1.0058248328124801), [[0.551, 0.197, 0.161], [0.566, 0.213, 0.112], [0.472, 0.114, 0.136]])
(0.4861764999991271, np.float64(1.0629019809383633), [[0.658, 0.127, 0.13], [0.501, 0.151, 0.13], [0.465, 0.133, 0.1]])
(0.48686206159950884, np.float64(1.000445185010563), [[0.564, 0.081, 0.143], [0.485, 0.133, 0.238], [0.537, 0.148, 0.186]])
(0.48769725176694095, np.float64(1.0090040491621723), [[0.567, 0.225, 0.095], [0.522, 0.115, 0.192], [0.502, 0.187, 0.096]])
3 1785
(0.48435294649979144, np.float64(1.037685228539362), [[0.574, 0.202, 0.171], [0.533, 0.121, 0.129], [0.498, 0.136, 0.137]])
(0.4852241061159134, np.float64(1.051070671270174), [[0.592, 0.107, 0.194], [0.489, 0.147, 0.167], [0.531, 0.096, 0.142]])
(0.48754234833277466, np.float64(1.0370320226789378), [[0.53, 0.203, 0.084], [0.456, 0.185, 0.122], [0.622, 0.128, 0.103]])
(0.48764416416149914, np.float64(1.0510793088611752), [[0.495, 0.164, 0.103], [0.527, 0.166, 0.121], [0.591, 0.103, 0.194]])
[1]   Done                    python3 -I work/lp2.py $a
[2]   Done                    python3 -I work/lp2.py $a
4 49
(0.491369103085797, np.float64(1.0544394533519736), [[0.464, 0.096, 0.087], [0.325, 0.201, 0.088], [0.419, 0.061, 0.18], [0.588, 0.052, 0.232]])
(0.49243037530261813, np.float64(1.2653319537283951), [[0.365, 0.074, 0.127], [0.463, 0.091, 0.083], [0.533, 0.085, 0.045], [0.539, 0.169, 0.059]])
(0.4932943699516343, np.float64(1.0317316365420057), [[0.608, 0.091, 0.228], [0.339, 0.103, 0.058], [0.443, 0.165, 0.244], [0.393, 0.056, 0.021]])
(0.4933038706979187, np.float64(1.1565119274983684), [[0.425, 0.095, 0.083], [0.52, 0.147, 0.035], [0.251, 0.059, 0.15], [0.633, 0.125, 0.073]])
[3]-  Done                    python3 -I work/lp2.py $a
4 47
(0.4879156374846514, np.float64(1.1177721059774621), [[0.499, 0.117, 0.098], [0.452, 0.162, 0.079], [0.369, 0.266, 0.093], [0.515, 0.051, 0.088]])
(0.4908199615275527, np.float64(1.128228339892726), [[0.569, 0.1, 0.13], [0.274, 0.083, 0.033], [0.659, 0.102, 0.07], [0.309, 0.119, 0.089]])
(0.49103478339359635, np.float64(1.1667153185399308), [[0.56, 0.055, 0.066], [0.578, 0.079, 0.213], [0.289, 0.12, 0.081], [0.414, 0.106, 0.08]])
(0.4910603958012507, np.float64(1.030192959297903), [[0.522, 0.238, 0.074], [0.269, 0.122, 0.109], [0.577, 0.071, 0.204], [0.401, 0.154, 0.042]])
[4]+  Done                    python3 -I work/lp2.py $a
````

### TOOL CALL Bash  2026-12-28T23:29:29

````
command:
cd /WORK/PC-9011725; cat > work/i2.py <<'E'
import numpy as np, sys
from scipy.optimize import brentq
def signs(N):
    k=np.arange(2**(N-1));return np.array([np.ones(2**(N-1))]+[1-2.*((k>>i)&1) for i in range(N-1)])
SG={N:signs(N) for N in range(2,13)}
def yfail(a):
    z2=(a@SG[len(a)])**2
    f=lambda y: (z2/(z2+y/2)).mean()-.5
    if f(1e-9)<=1e-12: return 0
    if f(3)>0: return 3
    return brentq(f,1e-9,3)
def rhomax(a,y):
    g=1/(1+y);e=y/(1+y);r=(a**4).sum()
    # maximise over beta>=0,sum=1 on N sites plus infinitely many free sites: -2e^2 sum b^2 + g e sum a^2 b
    b=g*a**2/(4*e); 
    if b.sum()>1:
        s=np.sort(b)[::-1];c=np.cumsum(s);k=np.max(np.where(s-(c-1)/np.arange(1,len(s)+1)>0)[0]);b=np.maximum(b-(c[k]-1)/(k+1),0)
    return 2*g*g*(1-r)+2*e*e*(1-(b**2).sum())+g*e*(a**2*b).sum()
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]));res=[]
    for t in range(20000):
        N=rng.integers(3,12);a=np.abs(rng.normal(size=N))**rng.choice([.01,.3,1,2]);a/=np.linalg.norm(a)
        yf=yfail(a)
        if yf>=1: continue
        ys=np.linspace(max(yf,1e-6),1,60);rh=np.array([rhomax(a,y) for y in ys]);ok=ys[rh>1.0]
        if len(ok): res.append((yf,ok.min(),ok.max(),N,(a**4).sum(),np.sort(a)[::-1].round(3)[:6]))
    res.sort(key=lambda t:t[0]);print(len(res))
    for r in res[:8]: print(r)
    print('big gap');res.sort(key=lambda t:-(t[2]-t[0]))
    for r in res[:5]: print(r)
E
python3 -I work/i2.py 1

description:
Map where the optimised scalar sign test fails while the moment test also fails
````

### TOOL RESULT  2026-12-28T23:29:39

````
0
big gap
````

### TOOL CALL Bash  2026-12-28T23:34:12

````
command:
cd /WORK/PC-9011725; cat >> notes.md <<'E'
## FULL SOLUTION ROUTE (YES). claim: 1/2-Delta >= h/(400(1+h)^2) for all N,k,B.
Units h=1 after scaling, s=1/h, g=lambda_max(G)/h, e'=1-g, X=e.b (diag in eps basis, weights sqrt(g)a_j), F=sgn X (F(0)=0), a=E|X|/sqrt h=sqrt(gR), r=sum a_j^4.
TEST U=(F, mu b2, mu b3), Y=[[0,-U+],[U,0]]. num = E|X|+mu e'h.
cost = 2T X^2F^2 + T F^2 bp^2 + mu(2T(XF bp^2)+delta) + mu^2(2T bp^4+T X^2bp^2+|[b2,b3]|^2/2) + 2|n x U|^2 + 2z|U|^2
 delta=sum_c T(F[X,b_c]b_c)=sum_j 2 t_j x_j E[eps_j F]; bounds: 2T(..)+delta <= kap a e', kap=max(2+2theta,2sqrt2)<=4, theta<=sqrt2 max a_j; mu^2 coeff <= 6e'^2+ge'.
c0=1+g+kap a e' mu+mu^2 e'(1+5e'), w=1+mu^2e', n=a+mu e'. T=4(1+s)n^2-c0-2sw >0 <=> beats THR. z bookkeeping: 2n^2<=c0, 2n sqrt w<=n^2+w<=c0.
Cases: A rho<=1+s/2 moment. B g<=3/4, rho>1+s/2: r<0.6((2g-1)/g)^2, lam=8-kap, mu=lam a/(2(1+e')). C g>=3/4: mu=2a/(1+e'), T>= e'/5+4g(R-1/2), 1-2r>=s/2-1.25e', R>=1/2+(1-2r)/36 (Haagerup function lemma).
E
cat > work/chk.py <<'E'
import sys;sys.path.insert(0,'work')
from t1 import *
import itertools
rng=np.random.default_rng(int(sys.argv[1]))
def comm(A,B): return A@B-B@A
sig=[np.kron(p,np.eye(2)) for p in s];sigp=[np.kron(np.eye(2),p) for p in s]
P4=(np.eye(4)-sum(sig[i]@sigp[i] for i in range(3)))/4
TA={N:paulis(N) for N in range(1,5)}
def phi(Bs,n,k,b):
    M=2**len(Bs);H=.5*sum(np.kron(sig[a],n[a]*np.eye(M)+b[a])+np.kron(sigp[a],n[a]*np.eye(M)) for a in range(3))
    w,v=np.linalg.eigh(H);P=np.kron(P4,np.eye(M));Pt=v.conj().T@P@v
    d=w[:,None]-w[None,:];return ((np.abs(Pt)**2)*(k*k/(k*k+d*d))).sum()/M,H,P
mn=[9]*6;t0=__import__('time').time();cnt=0
while __import__('time').time()-t0<45:
    N=int(rng.integers(1,5));ta=TA[N];M=2**N
    Bs=rng.normal(size=(N,3,3))*rng.choice([.03,.3,1],size=(1,3,1),p=[.3,.3,.4])*np.exp(.5*rng.normal(size=(N,1,1)))
    if rng.random()<.3: Bs=np.einsum('ij,njk->nik',np.diag([1,rng.random()*.5,rng.random()*.5]),np.array([np.eye(3)]*N))*rng.choice([-1,1],size=(N,1,3))
    h=np.exp(rng.uniform(-2,6));Bs*=np.sqrt(h/(Bs**2).sum());k=np.exp(rng.uniform(-6,2));z=k*k
    G=sum(B@B.T for B in Bs);ev,O=np.linalg.eigh(G);O=O[:,::-1];O[:,2]*=np.linalg.det(O)
    Bs=np.array([O.T@B for B in Bs]);b=bop(Bs,ta);n=rng.normal(size=3);n/=np.linalg.norm(n)
    if rng.random()<.3:n=np.eye(3)[rng.integers(3)]
    ph,H,P=phi(Bs,n,k,b);g=ev[2]/h;e=1-g
    wx,vx=np.linalg.eigh(b[0]);F=vx*np.where(abs(wx)>1e-9*np.sqrt(h),np.sign(wx),0)@vx.conj().T
    a=np.abs(wx).mean()/np.sqrt(h);mu=2*a/(1+e)*rng.choice([1,.5,1.4])
    U=[F,mu/np.sqrt(h)*b[1],mu/np.sqrt(h)*b[2]]
    J=sum(np.kron(sig[i],U[i]) for i in range(3));Y=comm(J,P)
    LP=comm(H,P);LY=comm(H,Y);ip=lambda A,B:np.vdot(A,B)/M
    num=ip(Y,LP);cost=z*ip(Y,Y).real+ip(LY,LY).real
    xs=np.linalg.norm(Bs[:,0,:],axis=1);th=1
    n1=a+mu*e;c0=1+g+4*a*e*mu+mu*mu*e*(1+5*e);w=1+mu*mu*e
    cb=h*c0+2*(1+z)*w
    mn[0]=min(mn[0],-abs(num-np.sqrt(h)*n1)/np.sqrt(h));mn[1]=min(mn[1],(cb-cost)/cb)
    mn[2]=min(mn[2],(1-ph)-abs(num)**2/cost)
    mn[3]=min(mn[3],ph-(.25+.25/(1+h)+z/2/(z+h)))
    n2=rng.normal(size=3);n2/=np.linalg.norm(n2);D=max(abs(phi(Bs,n2,k,b)[0]-ph),0);mn[4]=min(mn[4],.5-D-h/400/(1+h)**2);cnt+=1
print(cnt,[float(x) for x in mn[:5]])
E
for i in 1 2 3 4; do python3 -I work/chk.py $i & done; wait
cat > work/cov.py <<'E'
# scalar cover test: T>0 with worst R=1/2 / actual R
import numpy as np,sys
sys.path.insert(0,'work');from i2 import SG
rng=np.random.default_rng(1);mB=mC=ml=9
for t in range(60000):
    N=rng.integers(1,12);a=np.abs(rng.normal(size=N))**rng.choice([.01,.3,1,3]);
    if rng.random()<.3 and N>2: a[2:]*=.05*rng.random()
    if N==1: R=1;a=np.ones(1)
    else:
        a/=np.linalg.norm(a);R=np.abs(a@SG[N]).mean()**2
    r=(a**4).sum();ml=min(ml,(R-.5-(1-2*r)/36))
    g=rng.uniform(.5,1);e=1-g;s=rng.uniform(0,2)
    if g<=.75:
        if r>.6*((2*g-1)/g)**2: continue
        kap=max(2+2*np.sqrt(2)*a.max(),2*2**.5)
    else: kap=4
    A=np.sqrt(g*R);lam=8-kap;mu=lam*A/2/(1+e);n=A+mu*e;c0=1+g+kap*A*e*mu+mu*mu*e*(1+5*e);w=1+mu*mu*e
    T=4*(1+s)*n*n-c0-2*s*w
    if g<=.75: mB=min(mB,T)
    else: mC=min(mC,T-e/5-4*g*(R-.5))
print(mB,mC,ml)
E
python3 -I work/cov.py

description:
Save the proof route and test every inequality numerically
````

### TOOL RESULT  2026-12-28T23:34:58

````
40552 [-3.919503161785665e-15, 1.5110114707025384e-07, 2.2487975205945365e-09, 3.3372858770919223e-06, 0.2327853059263258]
40741 [-4.2353247073360115e-15, 3.9736213420196745e-07, 8.799112432081313e-08, 1.4306774949179868e-06, 0.23143023347784766]
40562 [-4.061223267083515e-15, 1.2190592595619194e-07, 2.432232009141628e-07, 8.820624372019026e-07, 0.23587499102382248]
40601 [-4.129709995922185e-15, 2.0490838278802642e-07, 1.9709985340848543e-07, 4.894018928502941e-06, 0.24267577660029813]
[1]   Done                    python3 -I work/chk.py $i
[2]   Done                    python3 -I work/chk.py $i
[3]-  Done                    python3 -I work/chk.py $i
[4]+  Done                    python3 -I work/chk.py $i
0.5294742970451367 0.002513974159004312 1.373842153159129e-05
````

### TOOL CALL Bash  2026-12-28T23:35:56

````
command:
cd /WORK/PC-9011725; date -u; T=/TOOLS; python3 -I $T/list_issues.py PC-9011725 | tail -5; timeout 60 python3 -I $T/list_issues.py PC-9011725 --comments 11725 | tail -12; (timeout 80 python3 -I $T/list_citing.py 1108.4304 --grep bound,limit,contrast,anisotropy | tail -12)& (timeout 80 python3 -I $T/list_citing.py 2610.07526 | tail -6)& wait; curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.github.com/repos/DelicateNorman/radical-pair-ceiling/commits | grep -E '"(date|message)"' | head -6; timeout 60 python3 -I $T/read_paper.py math/0611160 | head -4; timeout 60 python3 -I $T/read_paper.py 1108.4304 --grep "0.5" | head -8

description:
Recheck public issues, citing papers and the proposer's repository
````

### TOOL CALL WebSearch  2026-12-28T23:35:57

````
query:
upper bound directional contrast singlet yield radical pair reference-probe model any number of nuclear spins proof 1/2 limit

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T23:35:58

````
query:
Haagerup best constants Khintchine inequality E|sum a_j eps_j| >= sum a_j^2 F(1/a_j^2) stability Szarek inequality Nazarov Podkorytov

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T23:35:59

````
query:
thesis OR zenodo OR github.io radical pair compass "reference-probe" uniform bound yield anisotropy one half all hyperfine tensors theorem

mode:
standard
````

### TOOL RESULT  2026-12-28T23:36:13

````
Mon Dec 28 23:35:56 UTC 2026
0 issue(s) name PC-9011725
0 issue(s) name PC-9011725
== public issues that name 1108.4304: 0
== papers that cite 1108.4304: 5, 0 with bound/limit/contrast/anisotropy
[1]-  Done                    ( timeout 80 python3 -I $T/list_citing.py 1108.4304 --grep bound,limit,contrast,anisotropy | tail -12 )
== public issues that name 2610.07526: 0
== papers that cite 2610.07526: 1
  2026  Sharp (1 + sqrt(2))/2 Three-Vector Finite-Class Rademacher Complexity Bound  10.5281/zenodo.25155317
[2]+  Done                    ( timeout 80 python3 -I $T/list_citing.py 2610.07526 | tail -6 )
[{"sha":"f97129279220a3c17a833a2bc41b7539b2939944","node_id":"C_kwDOWktr9NoAKGY5NzEyOTI3OTIyMGEzYzE3YTgzM2EyYmM0MWI3NTM5YjI5Mzk5NDQ","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-28T09:19:45Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-28T09:19:45Z"},"message":"Bound radical-pair contrast and ask for uniform separation on fixed hyperfine bands","tree":{"sha":"71a77a33e96c22307dd676e190a364ff5addd344","url":"https://api.github.com/repos/DelicateNorman/radical-pair-ceiling/git/trees/71a77a33e96c22307dd676e190a364ff5addd344"},"url":"https://api.github.com/repos/DelicateNorman/radical-pair-ceiling/git/commits/f97129279220a3c17a833a2bc41b7539b2939944","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/radical-pair-ceiling/commits/f97129279220a3c17a833a2bc41b7539b2939944","html_url":"https://github.com/DelicateNorman/radical-pair-ceiling/commit/f97129279220a3c17a833a2bc41b7539b2939944","comments_url":"https://api.github.com/repos/DelicateNorman/radical-pair-ceiling/commits/f97129279220a3c17a833a2bc41b7539b2939944/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"parents":[]}]
cache file: /PAPERS/math_0611160.txt (2365 lines)
# On the best constants in noncommutative Khintchine-type ineq
[... 1281 more characters cut ...]
````

### TOOL RESULT  2026-12-28T23:36:19

````
Web search results for query: "thesis OR zenodo OR github.io radical pair compass "reference-probe" uniform bound yield anisotropy one half all hyperfine tensors theorem"

Links: [{"title":"On the optimality of the radical-pair quantum compass","url":"https://arxiv.org/pdf/2401.02923"},{"title":"Atkins%20et%20al%20 %20manuscript","url":"https://ore.exeter.ac.uk/repository/bitstream/10871/38501/1/Atkins%20et%20al%20-%20manuscript.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2602.18480"},{"title":"pmc.ncbi.nlm.nih.gov","url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC4006233"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2401.02923v1"},{"title":"On the optimality of the radical-pair quantum compass","url":"https://ar5iv.labs.arxiv.org/html/2401.02923"},{"title":"arxiv.org","url":"https://arxiv.org/html/2602.18480v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2506.21389"},{"title":"Entanglement and Sources of Magnetic Anisotropy in Radical Pair-Based Avian Magnetoreceptors","url":"https://arxiv.org/pdf/1206.5946"},{"title":"Robust signals from a quantum-based magnetic compass sensor","url":"https://arxiv.org/pdf/1309.6372"}]

I ran one search. None of the results states a uniform bound on singlet-yield anisotropy of one half across all hyperfine tensors, so I could not confirm that theorem. The results do cover the reference-probe setup and related anisotropy findings:

- **Reference-probe model:** One radical carries large anisotropic hyperfine couplings and sets the yield anisotropy, while the other has none and couples the pair to the field. This is described in a 'reference-probe' model in which one radical (the reference) has large anisotropic hyperfine interactions and determines the anisotropy of the reaction yields (PMC4006233).
- **Optimality paper (arXiv 2401.02923):** This paper examines the quantum Fisher information and Cramér–Rao bound for radical-pair compasses. It reports that for reference-probe pairs, a small gain in the anisotropy as the number of hyperfine interactions is increased to 2-3 nuclei before it approximately plateaus.
- **Multi-nucleus scrambling:** An earlier study (arXiv 1206.5946) reports that the directional information potentially available from individual HF tensors tends to be scrambled in a multinuclear radical pair, resulting in a greatly reduced yield anisotropy.
- **Symmetric case:** The same study notes that when all tensors are identical, the reaction yield anisotropy for the singlet initial state vanishes, by symmetry.

I did not find a zenodo, thesis, or github.io source for the specific theorem. Searching for the exact title or author of a thesis or repository, or for "one-half bound" with "singlet yield anisotropy," might find it.


````

### TOOL RESULT  2026-12-28T23:36:19

````
Web search results for query: "upper bound directional contrast singlet yield radical pair reference-probe model any number of nuclear spins proof 1/2 limit"

Links: [{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2401.02923v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2506.21389"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2506.21389"},{"title":"On the optimality of the radical-pair quantum compass","url":"https://arxiv.org/pdf/2401.02923"},{"title":"On the optimality of the radical-pair quantum compass","url":"https://ar5iv.labs.arxiv.org/html/2401.02923"},{"title":"Interradical motion can push magnetosensing precision towards quantum limits","url":"https://arxiv.org/html/2506.21389v2"},{"title":"Identifying possible mechanism for quantum needle in chemical magnetoreception","url":"https://arxiv.org/pdf/2401.17323"},{"title":"Quantum sensing and control of spin state dynamics in the radical pair mechanism","url":"https://arxiv.org/pdf/2001.01517"},{"title":"arxiv.org","url":"https://arxiv.org/html/2401.17323v1"},{"title":"A Single-Molecule Bound on Cryptochrome Radical Pair Compass Sensitivity and Its Implications for Avian Magnetoreception","url":"https://anjiexu-pku.github.io/research/physics/cry4a-radical-pair-compass/"}]

I ran one search and did not find a proof of a 1/2 upper bound on directional contrast for any number of nuclear spins. The results point to related work, and the closest hits are these:

- **Reference-probe model with more nuclei:** A 2024 arXiv paper on the radical-pair quantum compass compares contrast in singlet yields across radical-pair models. For the reference-probe pair, where only the FAD radical is hyperfine-coupled, the paper reports only a small gain in anisotropy as the nuclei increase to about two or three, after which it roughly levels off. For reference-probe type systems we see a small gain in the anisotropy as the number of hyperfine interactions is increased to 2-3 nuclei before it approximately plateaus. That is a numerical plateau, not an analytic bound.
- **Single-molecule bound:** A separate write-up on cryptochrome Cry4a reports a directional signal of about 1.86 × 10⁻³ for one nuclear configuration, which it calls an upper bound for wild-type Cry4a. It also finds that adding nuclear spins generally dilutes the signal. This is a bound for one specific protein, not a general theorem. (Finding |ΔΦ| = 1.86 × 10⁻³ for the N5+N1 nuclear configuration (an upper bound for wild-type Cry4a).)
- **Quantum Fisher information context:** The same 2024 compass paper frames precision against the quantum Cramér–Rao bound, but the snippets I saw do not give a contrast bound of 1/2.

Caveat: these snippets are partial. The 1/2 figure you have in mind may come from a source that didn't surface here, so checking the full text of the 2024 compass paper (arXiv 2401.02923) or the 2025 metrology paper (arXiv 2506.21389) is the next step.


````

### TOOL RESULT  2026-12-28T23:36:19

````
Web search results for query: "Haagerup best constants Khintchine inequality E|sum a_j eps_j| >= sum a_j^2 F(1/a_j^2) stability Szarek inequality Nazarov Podkorytov"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1601.07850"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10318543"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10414687"},{"title":"S11856 013 0006 Y","url":"https://www.doi.org/10.1007/S11856-013-0006-Y"},{"title":"khinchin polydisc","url":"https://www.math.cmu.edu/users/ttkocz/mypapers/mathematics/khinchin-polydisc.pdf"},{"title":"www.impan.pl","url":"https://www.impan.pl/shop/en/publication/transaction/download/product/91999"},{"title":"Khintchine inequality","url":"https://en.wikipedia.org/wiki/Khintchine_inequality"},{"title":"apde v17 n7 p07 p","url":"https://msp.org/apde/2024/17-7/apde-v17-n7-p07-p.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/html/2503.07001v2"},{"title":"khinchin disc unif","url":"https://www.math.cmu.edu/users/ttkocz/mypapers/mathematics/khinchin-disc-unif.pdf"}]

The search turned up the main literature on this topic, though not the specific formula with F(1/a_j²) that you wrote.

- **Haagerup's original work:** Haagerup's 1981 paper in Studia Mathematica computed the optimal constants across the range of moments. Haagerup found the optimal constants C_{p,2} for all p>2 and C_{2,p} for all 0<p<2. A paper by Chasapis, Singh and Tkocz says his pivotal work addressed the entire range 0 < q < 2.
- **Szarek's result:** Littlewood conjectured that c1(1) = c1,2(1) = 1/√2, which was confirmed by Szarek. Another source notes that Szarek originally found the optimal C_{2,1}, and the proof was simplified in several later works.
- **Nazarov–Podkorytov:** Their 2000 paper "Ball, Haagerup, and distribution functions" made Haagerup's proof much clearer for the case 0 < p < 2 by using a lemma on distribution functions. Their method was later applied to Steinhaus variables by König.
- **Extensions:** Mordhorst extended the Nazarov–Podkorytov technique to the case 2 < p < 3. Havrilla and Tkocz treat a stability-type result, with the best constants for p ≥ 3 and a Schur-concavity statement for the normalized moments.
- **Stability:** Jakimiuk's 2025 preprint studies a strengthening of the classical Khintchine inequality for p≥3 with optimal constant, adding a deficit depending on the coefficient vector.

The results did not confirm the exact inequality E|Σ a_j ε_j| ≥ Σ a_j² F(1/a_j²) as you stated it, so I can't verify that form from these sources. Haagerup's paper and the Nazarov–Podkorytov chapter are the places to check the precise statement and the definition of F.


````

### TOOL CALL Bash  2026-12-28T23:37:55

````
command:
cd /WORK/PC-9011725; echo "Prior-work recheck 23:36 UTC: clear. Writing out/. " >> notes.md
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the uniform gap 1/2 - Delta >= h/(400(1+h)^2) of the radical-pair contrast.

Exact parts use Python integers and fractions (or int64 with an overflow guard).
Floating point parts are tests of statements whose proof is in proof.md, and are labelled so.
Run: python3 -I verify.py
"""
import itertools, math, sys, time
from fractions import Fraction as Fr
import numpy as np

T0 = time.time()
RES = {}
def report(n, ok, text):
    RES[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

SR = [np.array([[0, 1], [1, 0]]), np.array([[0, 0], [0, 0]]), np.array([[1, 0], [0, -1]])]
SI = [np.zeros((2, 2), int), np.array([[0, -1], [1, 0]]), np.zeros((2, 2), int)]

# ---------- exact Gaussian-integer matrices (re, im) in int64 with an overflow guard
class Z:
    def __init__(s, r, i): s.r = np.asarray(r, np.int64); s.i = np.asarray(i, np.int64)
    def __add__(s, o): return Z(s.r + o.r, s.i + o.i)
    def __sub__(s, o): return Z(s.r - o.r, s.i - o.i)
    def __rmul__(s, c): return Z(c * s.r, c * s.i)
    def mx(s): return max(int(np.abs(s.r).max()), int(np.abs(s.i).max()))
    def __matmul__(s, o):
        assert 2 * s.mx() * o.mx() * s.r.shape[0] < 2 ** 62
        return Z(s.r @ o.r - s.i @ o.i, s.r @ o.i + s.i @ o.r)
def zkron(a, b): return Z(np.kron(a.r, b.r) - np.kron(a.i, b.i), np.kron(a.r, b.i) + np.kron(a.i, b.r))
def zeye(n): return Z(np.eye(n, dtype=int), np.zeros((n, n), int))
def com(a, b): return a @ b - b @ a
def nsq(a): return sum(int(x) ** 2 for x in a.r.ravel() if x) + sum(int(x) ** 2 for x in a.i.ravel() if x)
def ip(a, b):  # Tr a^dagger b
    re = sum(int(x) * int(y) for x, y in zip(a.r.ravel(), b.r.ravel())) + sum(int(x) * int(y) for x, y in zip(a.i.ravel(), b.i.ravel()))
    im = sum(int(x) * int(y) for x, y in zip(a.r.ravel(), b.i.ravel())) - sum(int(x) * int(y) for x, y in zip(a.i.ravel(), b.r.ravel()))
    return re, im
PA = [Z(SR[c], SI[c]) for c in range(3)]
def tau(N): return [[zkron(zkron(zeye(2 ** j), PA[c]), zeye(2 ** (N - 1 - j))) for c in range(3)] for j in range(N)]
TAU = {N: tau(N) for N in range(1, 5)}
SA = [zkron(PA[c], zeye(2)) for c in range(3)]
SB = [zkron(zeye(2), PA[c]) for c in range(3)]
P4 = zeye(4) - (SA[0] @ SB[0]) - (SA[1] @ SB[1]) - (SA[2] @ SB[2])        # equals 4P
UNIT = [((1, 0, 0), 1), ((0, 0, 1), 1), ((3, 4, 0), 5), ((1, 2, 2), 3), ((-2, 3, 6), 7), ((2, -1, 2), 3)]

def exact_instance(rng, N):
    """Exact check of |LP|^2, of the moment test, of the ladder norm and of the cost of the hybrid test."""
    B = rng.integers(-2, 3, size=(N, 3, 3)); B[:, 0, :2] = 0                 # first row of B_j is (0,0,x_j)
    if not B[:, 0, 2].any(): B[0, 0, 2] = 1
    B = [[[int(v) for v in row] for row in b] for b in B]
    p, q = UNIT[rng.integers(len(UNIT))]; mu = int(rng.integers(-2, 4)); M = 2 ** N
    t = TAU[N]; IM = zeye(M)
    b = []
    for a in range(3):
        s = 0 * IM
        for j in range(N):
            for c in range(3): s = s + B[j][a][c] * t[j][c]
        b.append(s)
    P = zkron(P4, IM)                                                        # 4P
    H = 0 * zeye(4 * M)                                                      # 2qH
    for a in range(3):
        H = H + zkron(SA[a], p[a] * IM + q * b[a]) + p[a] * zkron(SB[a], IM)
    G = [[[sum(B[j][a][c] * B[j][d][c] for c in range(3)) for d in range(3)] for a in range(3)] for j in range(N)]
    trGG = lambda i, j, lo=0: sum(G[i][a][d] * G[j][d][a] for a in range(lo, 3) for d in range(lo, 3))
    h = sum(G[j][a][a] for j in range(N) for a in range(3))
    e2 = sum(G[j][a][a] * G[j][d][d] - G[j][a][d] ** 2 for j in range(N) for a in range(3) for d in range(a))
    pairs = sum(trGG(i, j) for i in range(N) for j in range(i))
    nGn = Fr(sum(p[a] * p[d] * G[j][a][d] for j in range(N) for a in range(3) for d in range(3)), q * q)
    LP = com(H, P)                                                           # 8q LP
    ok = Fr(nsq(LP), 64 * q * q * M) == Fr(h, 2)
    # moment test, U=b, Y=[sigma.b,P]
    J = zkron(SA[0], b[0]) + zkron(SA[1], b[1]) + zkron(SA[2], b[2])
    Y = com(J, P)                                                            # 4Y
    LY = com(H, Y)                                                           # 8q LY
    rhoh2 = 4 * pairs + e2
    ok &= Fr(nsq(LY), 64 * q * q * M) == 2 * h * h + 2 * rhoh2 + 2 * (h - nGn)
    # ladder norm: one frame with n=(0,0,1) is enough by rotation, U = sx + i sy
    S = zkron(PA[0], b[0]) + zkron(PA[1], b[1]) + zkron(PA[2], b[2])
    isy = Z(-PA[1].i, PA[1].r); up = zkron(PA[0] + isy, IM)
    G33 = sum(G[j][2][2] for j in range(N))
    ok &= Fr(nsq(com(S, up)), 4 * 2 * 2 * M) == Fr(h + G33, 2)
    # hybrid test U=(F, mu b2, mu b3)
    eps = [[1 - 2 * ((k >> (N - 1 - j)) & 1) for j in range(N)] for k in range(M)]
    x = [B[j][0][2] for j in range(N)]
    X = [sum(xj * ej for xj, ej in zip(x, e)) for e in eps]
    F = [(v > 0) - (v < 0) for v in X]
    Fm = Z(np.diag(F), np.zeros((M, M), int))
    J = zkron(SA[0], Fm) + mu * zkron(SA[1], b[1]) + mu * zkron(SA[2], b[2])
    Y = com(J, P); LY = com(H, Y)
    y = [[B[j][a][2] for a in (1, 2)] for j in range(N)]
    tj = [sum(B[j][a][c] ** 2 for a in (1, 2) for c in (0, 1)) for j in range(N)]
    beta = [[sum(e[j] * y[j][a] for j in range(N)) for a in (0, 1)] for e in eps]
    Q = [be[0] ** 2 + be[1] ** 2 + sum(tj) for be in beta]
    E = lambda f: Fr(sum(f), M)
    hp = sum(G[j][1][1] + G[j][2][2] for j in range(N))
    b4 = hp * hp + 4 * sum(trGG(i, j, 1) for i in range(N) for j in range(i))
    det = sum(G[j][1][1] * G[j][2][2] - G[j][1][2] ** 2 for j in range(N))
    delta = sum(2 * tj[j] * x[j] * E(F[k] * eps[k][j] for k in range(M)) for j in range(N))
    n = [Fr(v, q) for v in p]
    U2 = E(f * f for f in F) + mu * mu * hp
    nU = n[0] ** 2 * E(f * f for f in F) + 2 * mu * n[0] * E(F[k] * (n[1] * beta[k][0] + n[2] * beta[k][1]) for k in range(M)) \
        + mu * mu * sum(n[a] * n[d] * G[j][a][d] for j in range(N) for a in (1, 2) for d in (1, 2))
    base = 2 * E(X[k] ** 2 * F[k] ** 2 for k in range(M)) + E(F[k] ** 2 * Q[k] for k in range(M)) \
        + 2 * mu * E(abs(X[k]) * Q[k] for k in range(M)) + mu * mu * (2 * b4 + E(X[k] ** 2 * Q[k] for k in range(M)) + 2 * det) + 2 * (U2 - nU)
    cost = Fr(nsq(LY), 64 * q * q * M)
    re, im = ip(Y, LP)
    ok &= im == 0 and Fr(re, 32 * q * M) == E(abs(v) for v in X) + mu * hp and Fr(nsq(Y), 16 * M) == 2 * U2
    ok &= cost == base + mu * delta
    return ok, cost != base

rng = np.random.default_rng(20261228)
t = time.time(); good = True; nd = 0; cnt = 0
for N, reps in ((1, 60), (2, 60), (3, 40), (4, 12)):
    for _ in range(reps):
        a, d = exact_instance(rng, N); good &= a; nd += d; cnt += 1
exact_ops = good
print("  exact operator identities on %d integer models: %s" % (cnt, good))
print("  negative control 1 (formula without the commutator term delta) rejected on %d models: %s" % (nd, nd > 0))
NC1 = nd > 0

# ---------- independent float evaluation of the yield
def yld(B, n, k):
    N = len(B); M = 2 ** N; pf = [SR[c] + 1j * SI[c] for c in range(3)]
    b = [np.zeros((M, M), complex) for _ in range(3)]
    for j in range(N):
        for c in range(3):
            m = np.kron(np.kron(np.eye(2 ** j), pf[c]), np.eye(2 ** (N - 1 - j)))
            for a in range(3): b[a] = b[a] + B[j][a, c] * m
    H = sum(np.kron(np.kron(pf[a], np.eye(2)), b[a] + n[a] * np.eye(M)) + n[a] * np.kron(np.kron(np.eye(2), pf[a]), np.eye(M)) for a in range(3)) / 2
    P = np.kron(np.eye(4) - sum(np.kron(q, q) for q in pf), np.eye(M)) / 4
    w, v = np.linalg.eigh(H); A = np.abs(v.conj().T @ P @ v) ** 2; D = w[:, None] - w[None, :]
    return float((A * k * k / (k * k + D * D)).sum() / M)
def rmodel(rng):
    N = int(rng.integers(1, 5)); B = rng.normal(size=(N, 3, 3)) * np.exp(.5 * rng.normal(size=(N, 1, 1)))
    if rng.random() < .7: B *= rng.choice([.02, .2, 1]) ** np.array([0, 1, 1])[None, :, None]
    h = math.exp(rng.uniform(-3, 6)); B *= math.sqrt(h / (B ** 2).sum()); return B, h, math.exp(rng.uniform(-7, 2))
def runit(rng):
    if rng.random() < .4: return np.eye(3)[rng.integers(3)]
    v = rng.normal(size=3); return v / np.linalg.norm(v)
lo = 9; gap = 9; mxD = 0; cnt = 0; t = time.time()
while cnt < 6000 and time.time() - t < 60:
    B, h, k = rmodel(rng); z = k * k; f = [yld(B, runit(rng), k) for _ in range(3)]
    lo = min(lo, min(f) - (.25 + .25 / (1 + h) + z / 2 / (z + h))); D = max(f) - min(f); mxD = max(mxD, D)
    gap = min(gap, .5 - D - h / 400 / (1 + h) ** 2); cnt += 1
print("  float test on %d random models with 3 directions: min(Phi - lower bound) = %.2e, largest contrast seen %.4f" % (cnt, lo, mxD))
report(1, exact_ops and lo > -1e-10, "norm identities behind the yield lower bound hold exactly, the bound (3) holds in the float test (proof: section 2)")

# ---------- claim 2: bounds on the cost of the hybrid test, float test of the final loss bound
def test_bound(rng):
    N = int(rng.integers(1, 9)); B = rng.normal(size=(N, 3, 3)) * np.exp(.6 * rng.normal(size=(N, 1, 1)))
    B *= np.array([1, rng.random(), rng.random()])[None, :, None]; B /= math.sqrt((B ** 2).sum())
    G = np.einsum('jac,jdc->jad', B, B); ev, O = np.linalg.eigh(G.sum(0)); O = O[:, ::-1]; B = np.einsum('ba,jbc->jac', O, B)
    G = np.einsum('jac,jdc->jad', B, B); g = ev[2]; e = 1 - g
    x = np.linalg.norm(B[:, 0, :], axis=1); w = B[:, 0, :] / x[:, None]; y = np.einsum('jac,jc->ja', B[:, 1:, :], w)
    tj = (B[:, 1:, :] ** 2).sum((1, 2)) - (y ** 2).sum(1)
    ep = np.array(list(itertools.product((1, -1), repeat=N))); X = ep @ x; F = np.sign(X) * (abs(X) > 1e-12); be = ep @ y; Q = (be ** 2).sum(1) + tj.sum()
    A = abs(X).mean(); th = max(x * (ep * F[:, None]).mean(0)) / A
    cross = 2 * (abs(X) * Q).mean() + 2 * (tj * x * (ep * F[:, None]).mean(0)).sum()
    Gp = G[:, 1:, 1:]; S = Gp.sum(0); b4 = e * e + 2 * (np.trace(S @ S) - np.einsum('jab,jba->', Gp, Gp)); det = np.linalg.det(Gp).sum()
    quad = 2 * b4 + (X ** 2 * Q).mean() + 2 * det
    r = ((x * x / g) ** 2).sum(); tG = G.sum(0); e2 = sum((np.trace(q) ** 2 - np.trace(q @ q)) / 2 for q in G)
    rho = 2 * (np.trace(tG @ tG) - np.einsum('jab,jba->', G, G)) + e2
    return (max(2 + 2 * th, 2 * math.sqrt(2)) * A * e - cross, 6 * e * e + g * e - quad, math.sqrt(2) * r ** .25 - th,
            2 * g * g + 2 * e * e - 5 / 3 * g * g * r - rho, 2 * g * g * (1 - r) + 2 * e * e + g * e - rho, 1.0 * A * e - cross)
mb = np.min([test_bound(rng) for _ in range(6000)], axis=0)
print("  float test of the five structural bounds, smallest slacks:", " ".join("%.1e" % v for v in mb[:5]))
print("  negative control 2 (cross coefficient lowered to 1) rejected:", mb[5] < -1e-3)
report(2, exact_ops and NC1 and mb[:5].min() > -1e-10 and mb[5] < -1e-3, "exact cost formula of the hybrid test holds on integer models, its bounds hold in the float test (proof: sections 3 and 4)")

# ---------- claim 3: stability of the first absolute moment of sign sums, exact on integer weights
def RS(k):
    n = len(k); s = sum(abs(sum(a * b for a, b in zip(k, e))) for e in itertools.product((1, -1), repeat=n))
    v = sum(a * a for a in k); return Fr(s, 2 ** n) ** 2 / v, Fr(sum(a ** 4 for a in k), v * v)
def stab(c):
    m = 9
    for N, top in ((1, 1), (2, 12), (3, 12), (4, 9), (5, 6), (6, 4), (7, 3), (8, 2)):
        for k in itertools.combinations_with_replacement(range(1, top + 1), N):
            R, r = RS(k); m = min(m, R - Fr(1, 2) - c * max(0, 1 - 2 * r))
    return m
s36 = stab(Fr(1, 36)); s7 = stab(Fr(1, 7))
# constants of the proof, exact: d=3/4-1/sqrt2 gives sqrt2*d = 3 sqrt2/4 - 1 >= 6/100, and 6/100 - 2/36 - 2*(6/100)/36 >= 0
k1 = Fr(3, 4) ** 2 * 2 >= Fr(106, 100) ** 2
k2 = Fr(6, 100) - Fr(2, 36) - Fr(12, 100) / 36 >= 0
# G(p)^2 bound: (9/16)(1+2p)/(1+p)^2 - 1/2 = (1-2p)(1+4p)/(16(1+p)^2), polynomial identity at 4 points (degree 2)
k3 = all(9 * (1 + 2 * p) - 8 * (1 + p) ** 2 == (1 - 2 * p) * (1 + 4 * p) for p in map(Fr, (0, 1, 2, 3)))
print("  integer weight vectors: min of R-1/2-(1-2r)_+/36 = %s, constants %s %s %s" % (s36, k1, k2, k3))
print("  negative control 3 (constant 1/7 in place of 1/36) rejected:", s7 < 0)
report(3, s36 >= 0 and k1 and k2 and k3 and s7 < 0, "R >= 1/2 + (1-2r)_+/36 holds exactly on all integer weights tried, constants of the proof exact (proof: section 5)")

# ---------- claim 4: the polynomial inequalities of the cover, exact by Bernstein coefficients with subdivision
def pmul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def padd(*ps):
    r = [Fr(0)] * max(map(len, ps))
    for p in ps:
        for i, x in enumerate(p): r[i] += x
    return r
def P_(*c): return [Fr(x) for x in c]
def nonneg(p, lo, hi, depth=0):
    n = len(p) - 1; lo, hi = Fr(lo), Fr(hi)
    q = [Fr(0)]
    for c in reversed(p): q = padd(pmul(q, [lo, hi - lo]), [c])
    q = (q + [Fr(0)] * (n + 1))[:n + 1]
    bern = [sum(Fr(math.comb(i, k), math.comb(n, k)) * q[k] for k in range(i + 1)) for i in range(n + 1)]
    if min(bern) >= 0: return True
    if bern[0] < 0 or bern[-1] < 0 or depth > 40: return False
    mid = (lo + hi) / 2; return nonneg(p, lo, mid, depth + 1) and nonneg(p, mid, hi, depth + 1)
neg = lambda p: [-x for x in p]
e_, g_, u_ = P_(0, 1), P_(1, -1), P_(1, 1); u2 = pmul(u_, u_); ge = pmul(g_, e_)
q14, q12 = Fr(1, 4), Fr(1, 2); L = Fr(396, 100); mm = Fr(26, 10) ** 2          # (lambda/2)^2 <= 2.6^2
checks = {
 "C1 T at s=0, R=1/2 is at least e/5": nonneg(padd(pmul(e_, P_(5, -15)), neg(pmul(e_, u_))), 0, q14),
 "C2 s coefficient in case C": nonneg(padd(pmul(P_(2), pmul(g_, pmul(P_(1, 3), P_(1, 3)))), neg(pmul(P_(2), u2)), pmul(P_(-4), ge)), 0, q14),
 "C3 c0 <= 4.1 in case C": nonneg(padd(pmul(P_(Fr(21, 10), 1), u2), neg(pmul(P_(8), pmul(ge, u_))), neg(pmul(P_(4), pmul(ge, P_(1, 5))))), 0, q14),
 "BC w: 8 g e <= (1+e)^2": nonneg(padd(u2, pmul(P_(-8), ge)), 0, q12),
 "B1 (6-2.49v)^2-(24-16v^2)-1.9 >= 0": nonneg(P_(Fr(101, 10), -12 * Fr(249, 100), Fr(249, 100) ** 2 + 16), 0, 1),
 "B2 2.49^4 >= 64*0.6, (8-2sqrt2)^2 >= 25.9": Fr(249, 100) ** 4 >= 64 * Fr(6, 10) and (Fr(461, 10) / 32) ** 2 >= 2,
 "B3 lambda >= 3.96": (Fr(204, 249)) ** 2 >= Fr(2, 3) and (2 * Fr(202, 100)) ** 2 >= 8,
 "B4 g e/(1+e) >= 0.15": nonneg(padd(ge, pmul(P_(-Fr(15, 100)), u_)), q14, q12),
 "B5 monotone in p: 3(1-2e) <= 2(1+e)": nonneg(P_(-1, 8), q14, q12),
 "B6 s coefficient in case B": nonneg(padd(pmul(g_, padd(pmul(P_(2), pmul(P_(1, 1 + L / 2), P_(1, 1 + L / 2))), P_(0, -(L / 2) ** 2))), neg(pmul(P_(2), u2))), q14, q12),
 "B7 c0 <= 6 in case B": nonneg(padd(pmul(P_(4, 1), u2), neg(pmul(P_(8), pmul(ge, u_))), neg(pmul(P_(mm), pmul(ge, P_(1, 5))))), q14, q12),
 "B8 (8-2sqrt2)/2 <= 2.6, w <= 1.85": Fr(14, 10) ** 2 <= 2 and 1 + mm / 8 <= Fr(185, 100),
 "F1 case A constant": 400 >= 16,
 "F2 case C constant: 96(4.1h+3) <= 400(1+h)": 96 * Fr(41, 10) <= 400 and 96 * 3 <= 400,
 "F3 case B constant, h>2": 400 * 3 * Fr(2375, 10000) * Fr(15, 100) >= 4 * (6 + Fr(185, 100)),
}
for k_, v in checks.items(): print("   %-48s %s" % (k_, v))
bad = nonneg(padd(pmul(e_, P_(5, -15)), neg(pmul(e_, u_))), 0, Fr(1, 3))
print("  negative control 4 (case C stretched to e <= 1/3) rejected:", not bad)
# float test of the assembled scalar cover with the true R, r of random weights
def cover(rng, mu0=None):
    N = int(rng.integers(1, 11)); a = np.abs(rng.normal(size=N)) ** rng.choice([.01, .3, 1, 3])
    if N > 2 and rng.random() < .3: a[2:] *= .05 * rng.random()
    a /= np.linalg.norm(a); R = np.abs(np.array(list(itertools.product((1, -1), repeat=N))) @ a).mean() ** 2; r = (a ** 4).sum()
    g = rng.uniform(.5, 1); e = 1 - g; s = rng.uniform(0, .5 if g <= .75 else 2)
    if g <= .75:
        if r > .6 * ((2 * g - 1) / g) ** 2: return None
        kap = max(2 + 2 * min(1, math.sqrt(2) * a.max()), 2 * math.sqrt(2))
    else:
        if s / 2 - 1.25 * e > 1 - 2 * r: return None
        kap = 4
    A = math.sqrt(g * R); mu = (8 - kap) * A / 2 / (1 + e) if mu0 is None else mu0
    c0 = 1 + g + kap * A * e * mu + mu * mu * e * (1 + 5 * e); w = 1 + mu * mu * e
    T = 4 * (1 + s) * (A + mu * e) ** 2 - c0 - 2 * s * w
    return T - (.0356 if g <= .75 else s / 24)
v1 = [v for v in (cover(rng) for _ in range(6000)) if v is not None]; v0 = [v for v in (cover(rng, 0.) for _ in range(6000)) if v is not None]
print("  float test of the assembled margin on %d weight vectors: smallest slack %.2e" % (len(v1), min(v1)))
print("  negative control 5 (mu=0, plain sign test) rejected:", min(v0) < -1e-3)
report(4, all(checks.values()) and not bad and min(v1) > -1e-12 and min(v0) < -1e-3, "every polynomial inequality of the cover is proved exactly, the assembled margin passes a float test (proof: section 6)")

# ---------- claim 5
def loss_float(rng):
    """Largest contrast over many directions for random models near the hardest shapes."""
    B, h, k = rmodel(rng)
    if len(B) > 3: B = B[:3]; h = float((B ** 2).sum())
    ds = [np.eye(3)[i] for i in range(3)] + [runit(rng) for _ in range(9)]
    f = [yld(B, n, k) for n in ds]; return .5 - (max(f) - min(f)) - h / 400 / (1 + h) ** 2
g2 = min(loss_float(rng) for _ in range(1500))
t_ = 1e-4; kk = 1e-6; Bz = [np.diag([0, 0, t_])]; D1 = yld(Bz, np.array([1., 0, 0]), kk) - yld(Bz, np.array([0, 0, 1.]), kk); h1 = t_ ** 2
print("  float test: smallest (1/2 - contrast - bound) = %.4f and %.4f" % (gap, g2))
print("  known weak-coupling example h=1e-8: contrast %.5f, bound respected: %s" % (D1, .5 - D1 >= h1 / 400 / (1 + h1) ** 2))
print("  negative control 6 (a gap of 1/100 independent of h) rejected by this example:", .5 - D1 < .01)
report(5, all(RES.values()) and gap > 0 and g2 > 0 and .5 - D1 >= h1 / 400 / (1 + h1) ** 2 and .5 - D1 < .01,
       "1/2 - Delta >= h/(400(1+h)^2) passes all float tests, for all N, k, B_j it rests on the written proof (section 7)")
print("time %.0f s" % (time.time() - T0))
sys.exit(0 if all(RES.values()) else 1)
E
cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt

description:
Write the self-contained checker and run it

timeout:
400000
````

### TOOL CALL Bash  2026-12-28T23:37:58

````
command:
cd /WORK/PC-9011725; T=/TOOLS; python3 -I $T/read_paper.py 2610.07526 --grep Haagerup | cut -c1-600 | head -8; curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://anjiexu-pku.github.io/research/physics/cry4a-radical-pair-compass/ | python3 -I -c "
import sys,re;t=re.sub('<[^>]+>',' ',sys.stdin.read());t=re.sub(r'\s+',' ',t)
for m in list(re.finditer('bound',t))[:6]: print('-',t[max(0,m.start()-120):m.start()+160])"

description:
Read the Haagerup passage and check one web page for a competing bound
````

### TOOL RESULT  2026-12-28T23:38:20

````
exit 1
  exact operator identities on 172 integer models: True
  negative control 1 (formula without the commutator term delta) rejected on 139 models: True
  float test on 6000 random models with 3 directions: min(Phi - lower bound) = 6.47e-07, largest contrast seen 0.3004
CLAIM 1: PASS  norm identities behind the yield lower bound hold exactly, the bound (3) holds in the float test (proof: section 2)
  float test of the five structural bounds, smallest slacks: -4.1e-15 4.3e-07 1.9e-01 4.3e-02 2.9e-06
  negative control 2 (cross coefficient lowered to 1) rejected: True
CLAIM 2: PASS  exact cost formula of the hybrid test holds on integer models, its bounds hold in the float test (proof: sections 3 and 4)
  integer weight vectors: min of R-1/2-(1-2r)_+/36 = 0, constants True True True
  negative control 3 (constant 1/7 in place of 1/36) rejected: True
CLAIM 3: PASS  R >= 1/2 + (1-2r)_+/36 holds exactly on all integer weights tried, constants of the proof exact (proof: section 5)
   C1 T at s=0, R=1/2 is at least e/5               True
   C2 s coefficient in case C                       True
   C3 c0 <= 4.1 in case C                           True
   BC w: 8 g e <= (1+e)^2                           False
   B1 (6-2.49v)^2-(24-16v^2)-1.9 >= 0               True
   B2 2.49^4 >= 64*0.6, (8-2sqrt2)^2 >= 25.9        True
   B3 lambda >= 3.96                                True
   B4 g e/(1+e) >= 0.15                             True
   B5 monotone in p: 3(1-2e) <= 2(1+e)              True
   B6 s coefficient in case B                       True
   B7 c0 <= 6 in case B                             True
   B8 (8-2sqrt2)/2 <= 2.6, w <= 1.85                True
   F1 case A constant                               True
   F2 case C constant: 96(4.1h+3) <= 400(1+h)       True
   F3 case B constant, h>2                          True
  negative control 4 (case C stretched to e <= 1/3) rejected: True
  float test of the assembled margin on 1166 weight vectors: smallest slack 7.88e-02
  negative control 5 (mu=0, plain sign test) rejected: True
CLAIM 4: FAIL  every polynomial inequality of the cover is proved exactly, the assembled margin passes a float test (proof: section 6)
  float test: smallest (1/2 - contrast - bound) = 0.1995 and 0.2064
  known weak-coupling example h=1e-8: contrast 0.49994, bound respected: True
  negative control 6 (a gap of 1/100 independent of h) rejected by this example: True
CLAIM 5: FAIL  1/2 - Delta >= h/(400(1+h)^2) passes all float tests, for all N, k, B_j it rests on the written proof (section 7)
time 25 s
````

### TOOL RESULT  2026-12-28T23:38:21

````
41: Szarek [ Sza76 ] proved this inequality in 1976, with equality attained when two coefficients have absolute value $1/\sqrt{2}$ and all the others vanish. Szarek’s inequality is the sharp $L_{1}$ case of the $L_{p}$ Khinchin inequalities, whose study goes back to Khinchin’s work on the law of the ite
   67: When $a_{1}+a_{2}\geq 1$, Theorem 1 follows from Fang and Wang’s estimate [ FW26 , Theorem 1] , whose proof is similar in spirit to the self-improvement argument in [ ENT24b , Section 5.1, Lemma 21] . The difficulty lies in the range $a_{1}+a_{2}\leq 1$, where Fang and Wang obtained $c=1/36$ by comb
   83: The first inequality is attained when $2m$ nonzero coefficients are equal to $1/\sqrt{2m}$, for every integer $m\geq 2$. The proof proceeds as follows: applying the convexity of $s\mapsto F(1/s)$ to Haagerup’s bound gives an estimate in terms of $\sumop\displaylimits_{j}a_{j}^{4}$. If this estimate 
  208: To check sharpness of the first inequality, take $2m$ coefficients equal to $1/\sqrt{2m}$, $m\geq 2$. In Haagerup’s Fourier argument, all terms in the arithmetic–geometric mean inequality then coincide and the product of the cosines is nonnegative, so the expectation equals $F(2m)=F(4/(a_{1}+a_{2})^
  240: ### 2.1. Haagerup’s bound and the special function
  242: We now prove Lemma 1 . Haagerup’s argument [ Haa81 ] , recalled in [ NT23 , Section 4.2, proof of Theorem 32] , begins with the Fourier-integral identity
  481: Uffe Haagerup,
- T-derived hyperfine tensors, finding $|\Delta\Phi| = 1.86 \times 10^{-3}$ for the N5+N1 nuclear configuration (an upper bound for wild-type Cry4a). Our $B_{1/2}=3.16$ mT is consistent with experiment ($3.55\pm 0.16$ mT, Golesworthy et al., 2023) and the W369F mutant enhancement (
- gical Implications: The Feasibility Corridor Given the single-molecule $|\Delta\Phi| = 1.86\times 10^{-3}$ (N5+N1 upper bound), what biological parameters are required for the compass to function? We treat the downstream biology as a parameterized amplification chain: Stage Mecha
-  Nuclear Ensemble The above uses $|\Delta\Phi| = 1.86\times 10^{-3}$ from N5+N1 as a conservative single-molecule upper bound. In realistic multi-nuclear Cry4a (N ≈ 10–15), $|\Delta\Phi|$ is further diluted by approximately 10–30×. This raises the worst-case required α to the $4.
- plification; but we cannot predict α, which must be measured via GTP-γ-S binding assay. Until then, our single-molecule bound provides the most rigorous constraint available on the physical plausibility of RPM. 8. Code and Computation All computations used Python 3.10 + QuTiP 5.2
````

### TOOL CALL Bash  2026-12-28T23:40:13

````
command:
cd /WORK/PC-9011725; python3 -I - <<'E'
p='out/verify.py';s=open(p).read()
s=s.replace('''"BC w: 8 g e <= (1+e)^2": nonneg(padd(u2, pmul(P_(-8), ge)), 0, q12),''','''"BC (1+e)^2 - 8 g e = (1-3e)^2 as polynomials": padd(u2, pmul(P_(-8), ge)) == pmul(P_(1, -3), P_(1, -3)),''')
s=s.replace("(cover(rng) for _ in range(6000))","(cover(rng) for _ in range(30000))")
open(p,'w').write(s)
E
cat > out/proof.md <<'E'
# A uniform gap below 1/2 for the contrast of a radical pair with one free electron

## 1. Statement

Setting. Two electron spins with Pauli vectors $\sigma,\sigma'$, and $N\ge1$ nuclear spins one half with Pauli vectors $\tau_j$. For real $3\times3$ matrices $B_j$ and a unit vector $n$ put $b=\sum_jB_j\tau_j$ (three operators $b_1,b_2,b_3$ on the nuclei),
$$H_n=\tfrac12[\sigma\cdot(n+b)+\sigma'\cdot n],\qquad h=\sum_j\mathrm{tr}(B_jB_j^T),\qquad M=2^N,\qquad P=(I-\sigma\cdot\sigma')/4 .$$
For $k>0$,
$$\Phi(n)=\frac kM\int_0^\infty e^{-kt}\,\mathrm{Tr}(Pe^{-itH_n}Pe^{itH_n})\,dt,\qquad \Delta=\max_n\Phi(n)-\min_n\Phi(n).$$

**Theorem.** For all $N\ge1$, all $k>0$ and all real $B_j$ with $h>0$,
$$\frac12-\Delta\ \ge\ \frac{h}{400(1+h)^2}.$$

**Corollary (answer to the question: yes).** Let $0<l<u<\infty$. The function $h\mapsto h/(1+h)^2$ increases on $(0,1]$ and decreases on $[1,\infty)$, so its minimum on $[l,u]$ is at an endpoint. Hence $\Delta\le1/2-\eta(l,u)$ with
$$\eta(l,u)=\frac1{400}\min\Big\{\frac{l}{(1+l)^2},\frac{u}{(1+u)^2}\Big\}>0$$
for all finite $N$, all $k>0$ and all $B_j$ with $l\le h\le u$.

**Notation.** $z=k^2$, $s=1/h$. $T$ is the normalised trace on the nuclei ($T(1)=1$). $G_j=B_jB_j^T$, $G=\sum_jG_j$, $h_j=\mathrm{tr}\,G_j$. $g=\lambda_{\max}(G)/h\in[1/3,1]$, $e=1-g$. The letter $e$ is always this number. For a symmetric $3\times3$ matrix $D$, $e_2(D)=\frac12((\mathrm{tr}D)^2-\mathrm{tr}D^2)$. Put
$$\rho=\frac1{h^2}\Big(4\sum_{i<j}\mathrm{tr}(G_iG_j)+\sum_je_2(G_j)\Big)\ge0 .$$
On operators of the full space use $\langle A,B\rangle=M^{-1}\mathrm{Tr}A^\dagger B$ and $|A|^2=\langle A,A\rangle$. On nuclear operators $|A|^2=T(A^\dagger A)$. Then $|P|=1$. For nuclear operators and distinct sites, products of Pauli matrices are orthonormal for $T$.

**What was known.** The note of Zhang and Cui (the proposers of the question) contains the lower bound (3), the variational bound (4), the moment test (Lemma 2) and a plain sign test. It proves $\Delta<0.53249$ for all $N$, and the uniform gap for $N\le3$, for tensors of rank at most one, for $u<1$ and for $\max_jh_j\to0$. Those ingredients are proved again below so that the text is complete. New are the hybrid test of Section 3, its cost bounds in Section 4, the use of stability in Section 5 for this purpose, the cover in Section 6, and the theorem.

## 2. Lower bound for the yield, and the variational bound for the loss

Let $\mathcal L X=[H_n,X]$. It is self-adjoint for $\langle\cdot,\cdot\rangle$. Put $f(x)=z/(z+x^2)$. The spectral weights of $P$ under $\mathcal L$ are symmetric under $x\to-x$ because $P$ is Hermitian, so integration of the exponential gives $\Phi(n)=\langle P,f(\mathcal L)P\rangle$ and
$$1-\Phi(n)=\langle\mathcal LP,(z+\mathcal L^2)^{-1}\mathcal LP\rangle. \tag{1}$$

**Lemma 1.**
$$\Phi(n)\ge\frac14+\frac1{4(1+h)}+\frac z{2(z+h)}. \tag{3}$$

*Proof.* Take a right-handed frame with third axis $n$. Put $U_+=(\sigma_1+i\sigma_2)/\sqrt2$, $U'_+=(\sigma'_1+i\sigma'_2)/\sqrt2$. Then $\sigma\cdot\sigma'=\sigma_3\sigma'_3+U_+U_+'^\dagger+U_+^\dagger U_+'$. Let $H_A=\frac12\sigma\cdot(n+b)$, $L=[H_A,\cdot]$, and let $(\cdot,\cdot)$ be the normalised trace inner product on the active electron and the nuclei. On the free electron $\frac12[\sigma_3',U'_+]=U'_+$, $\frac12[\sigma_3',U_+'^\dagger]=-U_+'^\dagger$, and $I,\sigma'_3,U_+',U_+'^\dagger$ are orthonormal for the normalised trace. Therefore
$$4\Phi(n)=1+(\sigma_3,f(L)\sigma_3)+(U_+,f(L-1)U_+)+(U_+^\dagger,f(L+1)U_+^\dagger).$$
Since $L(X^\dagger)=-(LX)^\dagger$ and $f$ is even and real, the last term equals the third one.

Second term. $f\ge0$ and $f(0)=1$, so $f(L)$ is at least the projection onto $\ker L$. The operator $C=2H_A=\sigma\cdot(n+b)$ is in $\ker L$, $(C,\sigma_3)=1$, and $(C,C)=T(\sum_a(n_a+b_a)^2)=1+h$ (the part $i\sigma\cdot(b\times b)$ of $C^2$ has trace zero over the electron). So the second term is at least $1/(1+h)$.

Third term. $(L-1)U_+=\frac12[\sigma\cdot b,U_+]$. For a unit vector $v$, $\frac12[\sigma\cdot b,\sigma\cdot v]=i\sigma\cdot(b\times v)$, with squared norm $h-v^TGv$. Both commutators for $v$ along axes 1 and 2 are anti-Hermitian, so their inner product is real, and the cross term with the factor $i$ has real part zero. Hence $|(L-1)U_+|^2=\frac12(2h-G_{11}-G_{22})=\frac12(h+n^TGn)\le h$. As $(U_+,U_+)=1$ and $y\mapsto z/(z+y)$ is convex and decreasing on $y\ge0$, Jensen gives $(U_+,f(L-1)U_+)\ge z/(z+h)$. $\square$

**Variational bound.** By (1) and Cauchy–Schwarz, for every $Y$ with nonzero denominator,
$$1-\Phi(n)\ge\frac{|\langle Y,\mathcal LP\rangle|^2}{z|Y|^2+|\mathcal LY|^2}. \tag{4}$$

**Block form.** Use the singlet $|S\rangle$ and the three triplets $\sigma_a|S\rangle$. From $\sigma_a\sigma_c=\delta_{ac}+i\sum_d\epsilon_{acd}\sigma_d$ and $\sigma'_a|S\rangle=-\sigma_a|S\rangle$,
$$H_n=\begin{pmatrix}0&V^\dagger\\V&T_0\end{pmatrix},\qquad V=b/2,\qquad T_0=i(n+b/2)\times .$$
For three nuclear operators $U=(U_1,U_2,U_3)^T$ with $U_a=U_a^\dagger$ let
$$Y_U=[\sigma\cdot U,P]=\begin{pmatrix}0&-U^\dagger\\U&0\end{pmatrix}.$$
Then $\mathcal LP=Y_{b/2}$, $|Y_U|^2=2|U|^2$ with $|U|^2=\sum_aT(U_a^2)$, $\langle Y_U,\mathcal LP\rangle=\sum_aT(U_ab_a)$, and
$$|\mathcal LY_U|^2=|V^\dagger U+U^\dagger V|^2+\sum_{a,c}|V_aU_c+U_aV_c|^2+2|T_0U|^2. \tag{5}$$

**Time reversal.** Let $\Theta$ be the antiunitary on the nuclei with $\Theta\tau_j\Theta^{-1}=-\tau_j$. For every nuclear operator $A$, $T(\Theta A\Theta^{-1})=\overline{T(A)}$. If all $U_a$ are odd under $\Theta$ then
$$|T_0U|^2=|n\times U|^2+\tfrac14|b\times U|^2, \tag{6}$$
because the cross term is $\mathrm{Re}\,T((n\times U)^\dagger\cdot(b\times U))$, a sum of traces of products of three odd operators. Such a trace equals minus its complex conjugate, so its real part is zero.

**Lemma 2 (moment test).**
$$1-\Phi(n)\ge\frac h{2(z+1+(1+\rho)h)} .$$

*Proof.* Take $U=b$. The numerator is $h^2$. Let $q=\sum_ab_a^2=h+2\sum_{i<j}(B_i\tau_i)\cdot(B_j\tau_j)$. Then $T(q^2)=h^2+4\sum_{i<j}\mathrm{tr}(G_iG_j)$. In (5) the first term is $T(q^2)$, and the second is $\sum_{a,c}T(b_cb_a^2b_c)=T(q^2)$. By (6) the third is $2|n\times b|^2+\frac12|b\times b|^2\le2h+\frac12|b\times b|^2$. A component of $b\times b$ is a commutator, different sites commute, and for rows $v,w$ of $B_j$ one has $[v\cdot\tau_j,w\cdot\tau_j]=2i(v\times w)\cdot\tau_j$. So $|b\times b|^2=4\sum_je_2(G_j)$. The sum is at most $2h^2(1+\rho)+2h$, and $z|Y|^2=2zh$. $\square$

## 3. The hybrid test

Rotate the space axes (this changes $B_j$, $n$ by a common rotation and nothing else) so that $e_1$ is a unit top eigenvector of $G$. Put $X=b_1$ and $x_j=|B_j^Te_1|\ge0$. Choose unit vectors $w_j$ with $B_j^Te_1=x_jw_j$. The commuting operators $w_j\cdot\tau_j$ have joint eigenvalues $\varepsilon\in\{\pm1\}^N$, each with weight $2^{-N}$. In this basis $X$ is diagonal, $X(\varepsilon)=\sum_jx_j\varepsilon_j$, with $\mathbb EX^2=gh>0$. Let
$$F=\mathrm{sgn}(X),\quad \mathrm{sgn}(0)=0,\qquad U=(F,\ mb_2,\ mb_3),\qquad m\ge0 .$$
$F$ is an odd function of $X$, so $U$ is odd under $\Theta$. For $c\in\{2,3\}$ let $y_{jc}=(B_jw_j)_c$ and let $t_j=\sum_{c=2,3}(|B_j^Te_c|^2-y_{jc}^2)\ge0$. So $b_c$ is the sum of its diagonal part $\beta_c(\varepsilon)=\sum_jy_{jc}\varepsilon_j$ and of terms that flip exactly one sign $\varepsilon_j$. Write $b_\perp^2=b_2^2+b_3^2$ and
$$Q(\varepsilon)=\langle\varepsilon|b_\perp^2|\varepsilon\rangle=\beta_2^2+\beta_3^2+\sum_jt_j,\qquad\mathbb EQ=eh .$$

**Lemma 3 (exact cost).** The numerator of (4) is $(\mathbb E|X|+meh)^2$, $|U|^2=\mathbb EF^2+m^2eh$, and
$$|\mathcal LY_U|^2=2\mathbb EX^2F^2+\mathbb EF^2Q+m\big(2\,\mathbb E|X|Q+\delta\big)+m^2\big(2T(b_\perp^4)+\mathbb EX^2Q+\tfrac12|[b_2,b_3]|^2\big)+2|n\times U|^2,$$
$$\delta=2\sum_jt_jx_j\,\mathbb E[\varepsilon_jF].$$

*Proof.* The first two statements are direct. For (5):

First term. $V^\dagger U+U^\dagger V=XF+mb_\perp^2$, with squared norm $\mathbb EX^2F^2+2m\,\mathbb E|X|Q+m^2T(b_\perp^4)$.

Second term. The entry $(1,1)$ is $XF$. For $c=2,3$ the entries $(1,c)$ and $(c,1)$ are $\frac12(F+mX)b_c$ and $\frac12b_c(F+mX)$, each with squared norm $\frac14T((F+mX)^2b_c^2)$. The entries with $a,c\in\{2,3\}$ are $mb_ab_c$, with total $m^2T(b_\perp^4)$. The total is $\mathbb EX^2F^2+\frac12\mathbb E(F+mX)^2Q+m^2T(b_\perp^4)$.

Third term. By (6) it is $2|n\times U|^2+\frac12|b\times U|^2$. The components of $b\times U$ are $m[b_2,b_3]$, $b_3F-mXb_3$, $mXb_2-b_2F$. Further
$$|b_cF-mXb_c|^2=T(F^2b_c^2)+m^2T(X^2b_c^2)-2m\,\mathrm{Re}\,T(Fb_cXb_c).$$

Adding, the terms without $m$ are $2\mathbb EX^2F^2+\mathbb EF^2Q$, and the $m^2$ terms are as stated. The terms linear in $m$ are $2\mathbb E|X|Q+\mathbb E|X|Q-\sum_c\mathrm{Re}\,T(Fb_cXb_c)$. Let $p_c(\varepsilon,\varepsilon')=2^{-N}|\langle\varepsilon|b_c|\varepsilon'\rangle|^2$, a symmetric kernel. Then
$$\mathbb E|X|Q-\sum_cT(Fb_cXb_c)=\sum_c\sum_{\varepsilon,\varepsilon'}F(\varepsilon)(X(\varepsilon)-X(\varepsilon'))p_c=\tfrac12\sum_c\sum_{\varepsilon,\varepsilon'}(F(\varepsilon)-F(\varepsilon'))(X(\varepsilon)-X(\varepsilon'))p_c .$$
Only flips of one sign contribute, and $\sum_c|\langle\varepsilon|b_c|\varepsilon^{(j)}\rangle|^2=t_j$ where $\varepsilon^{(j)}$ has the $j$-th sign reversed. (The part of $b_c$ on site $j$ orthogonal to $w_j$ is $r\cdot\tau_j$ with $r\perp w_j$, and its off-diagonal element has modulus $|r|$.) With $X(\varepsilon)-X(\varepsilon^{(j)})=2x_j\varepsilon_j$ this is $\sum_jt_jx_j\mathbb E[(F(\varepsilon)-F(\varepsilon^{(j)}))\varepsilon_j]=2\sum_jt_jx_j\mathbb E[\varepsilon_jF]=\delta$. $\square$

## 4. Bounds for the cost in terms of few numbers

Put $a_j=x_j/\sqrt{gh}$, so $\sum a_j^2=1$, and
$$Z=\sum_ja_j\varepsilon_j,\quad R=(\mathbb E|Z|)^2\le1,\quad r=\sum_ja_j^4,\quad A=\sqrt{gR}=\mathbb E|X|/\sqrt h,\quad \theta=\max_j\frac{a_j\mathbb E[\varepsilon_jF]}{\mathbb E|Z|},\quad m=\mu/\sqrt h .$$

By Section 5, $R\ge1/2$. Each $a_j\mathbb E[\varepsilon_jF]$ is nonnegative ($F$ is nondecreasing in $\varepsilon_j$), and their sum is $\mathbb E|Z|$. So $0\le\theta\le1$. Also $\mathbb E[\varepsilon_jF]\le1$, so $\theta\le\sqrt2\max_ja_j\le\sqrt2\,r^{1/4}$.

**Lemma 4.** Let $\kappa$ be any number with $\max(2+2\theta,2\sqrt2)\le\kappa\le4$. Then
$$z|Y_U|^2+|\mathcal LY_U|^2\le h\,c_0+2(1+z)w,\qquad c_0=1+g+\kappa Ae\mu+\mu^2e(1+5e),\quad w=1+\mu^2e .$$

*Proof.* Constant terms: $F^2\le1$ gives $2\mathbb EX^2F^2+\mathbb EF^2Q\le2gh+eh=(1+g)h$.

Linear terms. Let $\bar t=\sum t_j$ and $\bar y=\mathbb E(\beta_2^2+\beta_3^2)$, so $\bar t+\bar y=eh$. Since $e_1$ is an eigenvector of $G$, $\sum_jx_jy_{jc}=\sum_je_c^TB_jB_j^Te_1=e_c^TGe_1=0$. Hence
$$\mathbb EX^2\beta_c^2=\sum_jx_j^2\sum_jy_{jc}^2+2\Big(\sum_jx_jy_{jc}\Big)^2-2\sum_jx_j^2y_{jc}^2\le gh\sum_jy_{jc}^2. \tag{7}$$
By Cauchy–Schwarz $\mathbb E|X|(\beta_2^2+\beta_3^2)\le(\mathbb EX^2(\beta_2^2+\beta_3^2))^{1/2}\bar y^{1/2}\le\sqrt{gh}\,\bar y\le\sqrt2A\sqrt h\,\bar y$, because $A\ge\sqrt{g/2}$. And $\delta\le2\theta A\sqrt h\,\bar t$. So $2\mathbb E|X|Q+\delta\le A\sqrt h\,[(2+2\theta)\bar t+2\sqrt2\,\bar y]\le\kappa Aeh^{3/2}$.

Quadratic terms. Let $G^\perp_j$ be the lower right $2\times2$ block of $G_j$ and $G^\perp=\sum_jG_j^\perp$, of trace $eh$. As in Lemma 2, $T(b_\perp^4)=e^2h^2+4\sum_{i<j}\mathrm{tr}(G_i^\perp G_j^\perp)=e^2h^2+2\mathrm{tr}(G^\perp)^2-2\sum_j\mathrm{tr}(G_j^\perp)^2$ and $\frac12|[b_2,b_3]|^2=2\sum_j\det G_j^\perp\le\sum_j\mathrm{tr}(G_j^\perp)^2$. So $2T(b_\perp^4)+\frac12|[b_2,b_3]|^2\le2e^2h^2+4\mathrm{tr}(G^\perp)^2\le6e^2h^2$. By (7), $\mathbb EX^2Q\le geh^2$. Together at most $(6e^2+ge)h^2=e(1+5e)h^2$.

Finally $2|n\times U|^2+2z|U|^2\le2(1+z)|U|^2\le2(1+z)(1+\mu^2e)$. $\square$

With $\nu=A+\mu e$ the numerator of (4) is $h\nu^2$. So, for every $\mu\ge0$,
$$1-\Phi(n)\ge\frac{h\nu^2}{hc_0+2(1+z)w}. \tag{8}$$

**Lemma 5 (removal of $z$).** For every $\mu\ge0$,
$$\frac{h\nu^2}{hc_0+2(1+z)w}+\frac z{2(z+h)}\ge\frac{h\nu^2}{hc_0+2w}=\frac{\nu^2}{c_0+2sw}.$$
*Proof.* Put $D=hc_0+2w$. The claim is $4h\nu^2w(z+h)\le D(D+2wz)$. It follows from $2h\nu^2\le D$ and $4h^2\nu^2w\le D^2$, thus from $2\nu^2\le c_0$ and $2\nu\sqrt w\le c_0$.

First, $\nu^2+w=A^2+1+2Ae\mu+\mu^2(e^2+e)\le c_0$, since $A^2\le g$, $\kappa\ge2$ and $e^2+e\le e+5e^2$. So $2\nu\sqrt w\le\nu^2+w\le c_0$. Next, $c_0-2\nu^2\ge1+g-2A^2-(4-\kappa)Ae\mu+\mu^2e(1+3e)\ge e-2Ae\mu+\mu^2e(1+3e)$, using $A^2\le g$ and $\kappa\ge2$. The discriminant of this quadratic in $\mu$ is $4A^2e^2-4e^2(1+3e)\le0$ because $A\le1$. So $2\nu^2\le c_0$. $\square$

**Lemma 6 (what remains to be shown).** For every $\mu\ge0$ put $\mathcal T=4(1+s)\nu^2-c_0-2sw$. Then
$$\frac12-\Delta\ge\frac{\mathcal T}{4(1+s)(c_0+2sw)} .$$
*Proof.* Let $n$ maximise and $n'$ minimise $\Phi$. By (3) at $n'$, (8) at $n$ and Lemma 5, $\Delta\le1-\frac{\nu^2}{c_0+2sw}-\frac14-\frac1{4(1+h)}$. As $\frac14-\frac1{4(1+h)}=\frac h{4(1+h)}=\frac1{4(1+s)}$, $\frac12-\Delta\ge\frac{\nu^2}{c_0+2sw}-\frac1{4(1+s)}$, which is the claim. The parameters $\mu$, $\kappa$ depend on the couplings only and not on $n$. $\square$

## 5. The first absolute moment of a sign sum

**Lemma 7.** Let $\sum_ja_j^2=1$, $R=(\mathbb E|\sum a_j\varepsilon_j|)^2$, $r=\sum a_j^4$. Then $R\ge\frac12$, and if $1-2r\ge0$ then $R\ge\frac12+\frac1{36}(1-2r)$.

The first inequality is due to Szarek. The method for the second is Haagerup's integral formula. A bound of this type through $\sum a_j^4$, for the range where that formula applies, appears in arXiv:2610.07526. The proof here is self-contained.

*Proof.* We may assume $a_1\ge a_2\ge\dots\ge a_n>0$. Put $S=1-2r$.

*Case 1, $a_1^2\le1/2$.* From $|x|=\frac2\pi\int_0^\infty(1-\cos xt)t^{-2}dt$ and independence, $\mathbb E|Z|=\frac2\pi\int_0^\infty(1-\prod_j\cos a_jt)t^{-2}dt$. With $p_j=a_j^2$, the weighted inequality of arithmetic and geometric means gives $\prod_j|\cos a_jt|\le\sum_jp_j|\cos a_jt|^{1/p_j}$. Hence $\mathbb E|Z|\ge\sum_jp_jK(1/p_j)$ with, after $v=a_jt$,
$$K(q)=\frac2{\pi\sqrt q}\int_0^\infty\frac{1-|\cos v|^q}{v^2}dv .$$
Since $\sum_{l\in\mathbb Z}(v+l\pi)^{-2}=\sin^{-2}v$, the integral is $\int_0^{\pi/2}(1-\cos^qv)\sin^{-2}v\,dv$. Integration by parts with $-\cot v$ gives $q\int_0^{\pi/2}\cos^qv\,dv$ for $q\geq2$ (the boundary terms vanish). So
$$K(q)=\frac2{\sqrt{\pi q}}\frac{\Gamma((q+1)/2)}{\Gamma(q/2)} .$$
Then $K(2)=1/\sqrt2$, $K(q+2)^2/K(q)^2=(q+1)^2/(q(q+2))=(1-(q+1)^{-2})^{-1}$ and $K(q)\to\sqrt{2/\pi}$. Iteration gives $K(q)^2=\frac2\pi\prod_{l\ge0}(1-(q+2l+1)^{-2})$. Every factor increases with $q$. Keeping the change of the factor $l=0$ only, for $q=1/p\ge2$,
$$K(1/p)^2\ge\frac12\cdot\frac{1-p^2/(1+p)^2}{1-1/9}=\frac9{16}\,\frac{1+2p}{(1+p)^2}=\frac12+\frac{(1-2p)(1+4p)}{16(1+p)^2}\ge\frac12+\frac{1-2p}{16},$$
since $(1+p)^2\le1+4p$ for $0\le p\le2$. The function $\sqrt{1/2+u/16}$ is concave on $[0,1]$, so it is at least its chord $\frac1{\sqrt2}+(\frac34-\frac1{\sqrt2})u$. Summing with weights $p_j$, and $\sum p_j(1-2p_j)=S$,
$$\mathbb E|Z|\ge\tfrac1{\sqrt2}+(\tfrac34-\tfrac1{\sqrt2})S,\qquad R\ge\tfrac12+(\tfrac{3\sqrt2}4-1)S\ge\tfrac12+\tfrac6{100}S . \tag{9}$$
Here $S\ge0$ automatically, since all $p_j\le1/2$.

*Case 2, $a_1^2=\frac12+x$ with $0<x\le\frac12$.* For real $c$ and a symmetric variable $W$ independent of $\varepsilon_1$, $\mathbb E|c\varepsilon_1+W|=\mathbb E\max(|c|,|W|)$. So $\mathbb E|Z|\ge a_1$ and $R\ge\frac12+x\ge\frac12$. Let $S\ge0$. Then $x<\frac12$ (for $x=\frac12$, $r=1$). Put $v=\frac12-x=\sum_{j\ge2}a_j^2$. As $\mathbb E\max(|c|,|W|)$ is nondecreasing in $|c|$, $\mathbb E|Z|\ge\mathbb E|\sqrt v\,\varepsilon_1+\sum_{j\ge2}a_j\varepsilon_j|$. The last sum has variance $2v$, and its normalised squared weights are $\frac12$ and $a_j^2/(2v)\le\frac12$. With $r'=\sum_{j\ge2}a_j^4$, (9) gives
$$R\ge2v\Big(\frac12+\frac6{100}S'\Big),\qquad S'=1-2\Big(\frac14+\frac{r'}{4v^2}\Big)=\frac{v^2-r'}{2v^2} .$$
Now $\frac S2=\frac12-(\frac12+x)^2-r'=\frac14-x-x^2-r'\le\frac14-x+x^2-r'=v^2-r'$, so $S'\ge S/(4v^2)\ge S$. If $x\ge S/36$ then $R\ge\frac12+\frac S{36}$. If $x<S/36$ then, with $0\le S\le1$,
$$R\ge\Big(1-\frac{2S}{36}\Big)\Big(\frac12+\frac{6S}{100}\Big)\ge\frac12+S\Big(\frac6{100}-\frac1{36}-\frac{12}{3600}\Big)\ge\frac12+\frac S{36}. \qquad\square$$

## 6. The cover

**Lemma 8.** (i) $\rho\le2\,\mathrm{tr}G^2/h^2\le2(g^2+e^2)$ and $\rho\le2g$. (ii) $\rho\le2g^2+2e^2-\frac53g^2r$. (iii) $\rho\le2g^2(1-r)+2e^2+ge$.

*Proof.* Scale to $h=1$. Expanding, $\rho=2\mathrm{tr}G^2-\sum_jq_j$ with $q_j=\frac12(5\mathrm{tr}G_j^2-h_j^2)\ge0$, because $h_j^2\le3\mathrm{tr}G_j^2$. The other two eigenvalues of $G$ have sum $e$, so $\mathrm{tr}G^2\le g^2+e^2$. Also $\mathrm{tr}G^2\le g$. This is (i). The entry $(1,1)$ of $G_j$ is $x_j^2=ga_j^2=:d_j$. The trace of its lower block is $l_j\ge0$, with $\sum l_j=e$. So $\mathrm{tr}G_j^2\ge d_j^2+l_j^2/2$ and $q_j\ge2d_j^2-d_jl_j+\frac34l_j^2$. Minimising over $l_j$ gives $q_j\ge\frac53d_j^2$, and $\sum d_j^2=g^2r$, which is (ii). Also $q_j\ge2d_j^2-d_jl_j$ and $\sum d_jl_j\le ge$ (each $d_j\le g$), which is (iii). $\square$

**The function $\mathcal T$.** For a factor $\lambda=8-\kappa$ choose
$$\mu=\frac{\lambda A}{2(1+e)},\qquad\text{and put } \pi_0=\frac{\lambda e}{2(1+e)} ,$$
so that $\mu e=\pi_0A$. Substitution gives
$$\mathcal T=A^2\Big[4+\frac{\lambda^2e}{4(1+e)}\Big]-1-g+s\Big\{A^2\Big[4(1+\pi_0)^2-\frac{2\pi_0^2}e\Big]-2\Big\}. \tag{10}$$
(For the $s$-free part, $4\nu^2-c_0=4A^2-1-g+\lambda Ae\mu-\mu^2e(1+e)$. For the part with $s$, use $\mu^2e=\pi_0^2A^2/e$. At $e=0$ read $\pi_0^2/e$ as $0$.)

**Case A, $\rho\le1+\frac s2$.** By Lemmas 1 and 2, and with $v=1+\rho\ge1$,
$$\frac h{2(1+vh)}-\frac h{2(z+1+vh)}=\frac{hz}{2(1+vh)(z+1+vh)}\le\frac z{2(z+h)},$$
because $h(z+h)\le(1+vh)(z+1+vh)$. So
$$\frac12-\Delta\ge\frac h{2(1+vh)}-\frac h{4(1+h)}=\frac{h[1+(1-\rho)h]}{4(1+h)(1+vh)}\ge\frac h{8(1+h)(\frac32+2h)}=\frac h{4(1+h)(3+4h)}\ge\frac h{16(1+h)^2} .$$

From now on $\rho>1+\frac s2$. By Lemma 8 (i), $g>\frac12$, so $e<\frac12$, and $s<2$.

**Case B, $\frac12<g\le\frac34$.** By Lemma 8 (i), $\rho\le2(g^2+e^2)\le\frac54$ (convexity in $g$, endpoints $\frac12$ and $\frac34$). So $s<\frac12$, that is $h>2$. By Lemma 8 (ii) and $\rho>1$, with $2g^2+2(1-g)^2-1=(2g-1)^2$,
$$r<\frac35\Big(\frac{2g-1}g\Big)^2=\frac35y^4,\qquad y:=\Big(\frac{2g-1}g\Big)^{1/2}\in(0,\sqrt{2/3}] .$$
So $\theta\le\sqrt2(3/5)^{1/4}y$ and $2\theta\le2.49\,y$, because $64\cdot\frac35\le2.49^4$. Let $\kappa=\max(2+2\theta,2\sqrt2)\leq 4$ and $\lambda=8-\kappa$. Then $\lambda\ge\min(6-2.49y,\ 8-2\sqrt2)$ and $\lambda\le8-2\sqrt2<5.2$.

*Size of $\lambda$.* $\lambda\ge3.96$, since $2.49\sqrt{2/3}\le2.04$ and $2\sqrt2\leq 4.04$. Moreover $\lambda^2\ge24-16y^2+1.9$. For the first alternative this is $12-1.9-29.88y+(2.49^2+16)y^2\ge0$, a quadratic with negative discriminant. For the second, $(8-2\sqrt2)^2=72-32\sqrt2\geq25.9$. Note $24-16y^2=8(2-g)/g=8(1+e)/g$.

*The part without $s$.* The bracket in (10) is positive and $A^2=gR\ge g/2$, so this part is at least
$$2g+\frac{g\lambda^2e}{8(1+e)}-1-g\ \ge\ -e+\frac e{1+e}\Big(1+e+\frac{1.9g}8\Big)=\frac{0.2375\,ge}{1+e}\ge0.2375\cdot0.15=0.035625,$$
where $ge/(1+e)\ge0.15$ on $e\in[\frac14,\frac12]$.

*The part with $s$.* The bracket $4(1+\pi_0)^2-2\pi_0^2/e$ is positive on the range below, since by the following computation $\frac g2$ times it is at least $2$. So it is enough to take $A^2=g/2$, that is, to show $\varphi(\pi_0)=2g(1+\pi_0)^2-g\pi_0^2/e-2\ge0$. By $3.96\le\lambda\le6$, $\pi_0\in[1.98\frac e{1+e},3\frac e{1+e}]$. On this range $\varphi'(\pi_0)=2g[2(1+\pi_0)-\pi_0/e]\ge0$, because $\pi_0(1-2e)\le3e\frac{1-2e}{1+e}\le2e$ for $e\ge\frac18$. So $\varphi(\pi_0)\ge\varphi(1.98\frac e{1+e})$, and this is nonnegative on $[\frac14,\frac12]$ by the polynomial inequality B6 below.

So $\mathcal T\ge0.035625$. Upper bounds: $A^2\le g$, $\kappa\lambda\le16$, $\lambda/2\le2.6$, so
$$c_0\le2-e+\frac{8ge}{1+e}+\frac{2.6^2ge(1+5e)}{(1+e)^2}\le6,\qquad w\le1+\frac{2.6^2ge}{(1+e)^2}\le1+\frac{2.6^2}8\le1.85 .$$
(Here $(1+e)^2-8ge=(1-3e)^2\ge0$.) With $s<\frac12$, $c_0+2sw\le7.85$. By Lemma 6 and $1+h\ge3$,
$$\frac12-\Delta\ge\frac{0.035625}{4\cdot7.85}\cdot\frac h{1+h}\ge\frac h{400(1+h)^2},\quad\text{as }400\cdot3\cdot0.035625=42.75\ge31.4 .$$

**Case C, $g\ge\frac34$.** Now $e\le\frac14$. Take $\kappa=4$, $\lambda=4$, $\mu=2A/(1+e)$, $\pi_0=2e/(1+e)$. In (10) the bracket without $s$ is $4+\frac{4e}{1+e}\ge4$. The $s$-coefficient at $A^2=g/2$, times $(1+e)^2$, is $2g(1+3e)^2-2(1+e)^2-4ge=2e(1+4e-9e^2)\ge0$, so the bracket with $s$ is positive and the $s$-part is nonnegative for all $A^2\ge g/2$. Therefore
$$\mathcal T\ge2g+\frac{2ge}{1+e}-1-g+4g\Big(R-\frac12\Big)=\frac{e(1-3e)}{1+e}+4g\Big(R-\frac12\Big)\ge\frac e5+3\Big(R-\frac12\Big).$$
By Lemma 8 (iii), $1+\frac s2<\rho\le2(1-r)+2e^2+e(1-e)\le2-2r+\frac54e$, so $1-2r>\frac s2-\frac54e$. If $\frac s2-\frac54e\ge0$, Lemma 7 gives
$$\mathcal T\ge\frac e5+\frac3{36}\Big(\frac s2-\frac54e\Big)\ge\frac s{24},$$
as $\frac15\ge\frac5{48}$. If $\frac s2-\frac54e<0$ then $e>\frac25s$ and $\mathcal T\ge\frac e5\ge\frac{2s}{25}\ge\frac s{24}$.

Upper bounds: with $A^2\le g$,
$$c_0\le2-e+\frac{8ge}{1+e}+\frac{4ge(1+5e)}{(1+e)^2}\le4.1,\qquad w\le1+\frac{4ge}{(1+e)^2}\le\frac32 .$$
By Lemma 6, with $s=1/h$,
$$\frac12-\Delta\ge\frac{s/24}{4(1+s)(4.1+3s)}=\frac h{96(1+h)(4.1h+3)}\ge\frac h{400(1+h)^2}.$$

**Polynomial inequalities used.** They are checked in exact rational arithmetic by `verify.py`, by nonnegative Bernstein coefficients after subdivision (labels as printed there).

- C1: $5(1-3e)\ge1+e$ on $[0,\frac14]$, times $e$.
- C2: $2g(1+3e)^2-2(1+e)^2-4ge\ge0$ on $[0,\frac14]$.
- C3: the bound $c_0\le4.1$ on $[0,\frac14]$.
- BC: $(1+e)^2-8(1-e)e=(1-3e)^2$.
- B1: $10.1-29.88y+(2.49^2+16)y^2\ge0$ on $[0,1]$.
- B2, B3, B8: the numerical constants of Case B.
- B4: $e(1-e)\ge0.15(1+e)$ on $[\frac14,\frac12]$.
- B5: $8e-1\ge0$ on $[\frac14,\frac12]$.
- B6: $(1-e)[2(1+2.98e)^2-1.98^2e]-2(1+e)^2\ge0$ on $[\frac14,\frac12]$.
- B7: the bound $c_0\le6$ on $[\frac14,\frac12]$.

## 7. End of the proof

Cases A, B and C cover all couplings with $h>0$: either $\rho\le1+\frac s2$, or $g>\frac12$ and then $g\le\frac34$ or $g\ge\frac34$. In each case $\frac12-\Delta\ge\frac h{400(1+h)^2}$. This is the Theorem, and the Corollary follows. $\blacksquare$

## 8. Remarks

1. *Why the plain sign test was not enough.* For $\mu=0$ the condition $\mathcal T>0$ reads $4(1+s)gR>1+g+2s$. For large $h$ this needs $R>\frac12+\frac{1-g}{4g}$, and Szarek's bound $R\ge\frac12$ does not give it. The term $\mu(b_2,b_3)$ earns a gain linear in $e$. This gain beats the loss for $g>\frac23$ with $R\ge\frac12$ alone, and for smaller $g$ once $\rho>1$ limits $\max_ja_j$.
2. *The gap must vanish as $h\to0$.* The one-nucleus example $B_1=\mathrm{diag}(0,0,t)$ with $t^2\ll k\ll t\to0$ has contrast tending to $\frac12$. So no positive constant independent of $h$ is possible.
3. *What stays open.* The constant $400$ and the order $h/(1+h)^2$ are not claimed to be best. In particular it is not decided here if the gap stays positive as $h\to\infty$. Models with a second coupled electron, exchange or dipolar terms, unequal rates or relaxation are not covered.
E
cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -E "CLAIM|control|BC|slack|time|small" check_output.txt | cut -c1-150; grep -n ';' proof.md | head

description:
Fix the check, write the proof and rerun the checker

timeout:
300000
````

### TOOL RESULT  2026-12-28T23:40:41

````
exit 0
  negative control 1 (formula without the commutator term delta) rejected on 139 models: True
CLAIM 1: PASS  norm identities behind the yield lower bound hold exactly, the bound (3) holds in the float test (proof: section 2)
  float test of the five structural bounds, smallest slacks: -4.1e-15 4.3e-07 1.9e-01 4.3e-02 2.9e-06
  negative control 2 (cross coefficient lowered to 1) rejected: True
CLAIM 2: PASS  exact cost formula of the hybrid test holds on integer models, its bounds hold in the float test (proof: sections 3 and 4)
  negative control 3 (constant 1/7 in place of 1/36) rejected: True
CLAIM 3: PASS  R >= 1/2 + (1-2r)_+/36 holds exactly on all integer weights tried, constants of the proof exact (proof: section 5)
   BC (1+e)^2 - 8 g e = (1-3e)^2 as polynomials     True
  negative control 4 (case C stretched to e <= 1/3) rejected: True
  float test of the assembled margin on 5661 weight vectors: smallest slack 4.67e-02
  negative control 5 (mu=0, plain sign test) rejected: True
CLAIM 4: PASS  every polynomial inequality of the cover is proved exactly, the assembled margin passes a float test (proof: section 6)
  float test: smallest (1/2 - contrast - bound) = 0.1995 and 0.1628
  negative control 6 (a gap of 1/100 independent of h) rejected by this example: True
CLAIM 5: PASS  1/2 - Delta >= h/(400(1+h)^2) passes all float tests, for all N, k, B_j it rests on the written proof (section 7)
time 28 s
````

### TOOL CALL Bash  2026-12-28T23:41:17

````
command:
cd /WORK/PC-9011725; mkdir -p out/src out/runs
python3 -I - <<'E'
a=open('work/t1.py').read().split('def stats')[0].replace('import numpy as np, sys','import numpy as np, sys, time')
b=open('work/chk.py').read().split('from t1 import *')[1].replace("__import__('time').time()","time.time()").replace('import itertools\n','')
open('out/src/operator_test.py','w').write('"""Random float test with full matrices: exact loss, cost of the hybrid test, its bound, yield bound, final gap.\nPrints the smallest slack of: numerator formula, cost bound, loss bound (4), yield bound (3), final gap.\nRun: python3 -I operator_test.py SEED (about 45 s)."""\n'+a+b)
E
cd out; for i in 11 12 13; do OMP_NUM_THREADS=1 python3 -I src/operator_test.py $i > runs/operator_test_$i.log 2>&1 & done; wait; cat runs/*.log
cat > README.md <<'E'
# Uniform gap below 1/2 for the radical-pair contrast: yes, with an explicit bound

**Answer.** Yes. For every number N of nuclear spins, every rate k > 0 and all real 3x3 matrices B_j with h = sum_j tr(B_j B_j^T) > 0,

    1/2 - Delta >= h / (400 (1+h)^2).

So on every band 0 < l <= h <= u one may take eta(l,u) = min( l/(1+l)^2, u/(1+u)^2 ) / 400.

## Claims

1. Lower bound for each yield: Phi(n) >= 1/4 + 1/(4(1+h)) + k^2/(2(k^2+h)). (Known from the proposers' note, proved again.)
2. A hybrid test operator bounds the loss 1 - Phi(n) from below. It joins the sign of the dominant nuclear field component to a multiple of the transverse field. Its cost has an exact formula and simple bounds that do not depend on N.
3. For a normalised sign sum with weights a_j, R = (E|sum a_j eps_j|)^2 >= 1/2 + (1-2r)/36 when r = sum a_j^4 <= 1/2.
4. The moment test and the hybrid test together cover all couplings, with a margin that depends on h only.
5. The theorem above, for all N, k and B_j.

All five are proved in `proof.md`. `verify.py` checks the operator identities exactly on integer models, proves the polynomial inequalities of the cover in rational arithmetic, tests the remaining bounds in floating point, and runs six negative controls. For all N the result rests on the written proof.

## Reproduce

    python3 -I verify.py

It needs numpy, takes about half a minute, and exits 0 only if every claim passes. The output is in `check_output.txt`. A separate random test with full matrices is `src/operator_test.py`, with logs in `runs/`.

## Closest earlier result and what is new

The closest earlier result is the unreviewed note of X. Zhang and Z. Cui (the proposers), https://github.com/DelicateNorman/radical-pair-ceiling. It proves Delta < 0.53249 for all N. It proves the uniform gap only for N <= 3, for tensors of rank at most one, for u < 1, and when all single couplings tend to zero. The lower bound of claim 1, the variational bound, the moment test and the plain sign test are from that note.

New here: the hybrid test and its cost bounds, the cover of all remaining couplings (any N, any rank, any size of single couplings), and the explicit gap. Stability of Szarek's inequality is known (arXiv:2610.07526 has a sharp form). Claim 3 is a weaker form with a short complete proof.

## What stays open

The constant 400 and the order h/(1+h)^2 are not claimed to be best. It is not decided if the gap stays positive as h tends to infinity. As h tends to 0 the gap must vanish (known one-nucleus example). A second coupled electron, exchange or dipolar terms, unequal rates and relaxation are outside the model.
E
cat >> sources.md <<'E'

## Used in the final proof

- X. Zhang and Z. Cui, note in https://github.com/DelicateNorman/radical-pair-ceiling , file proof.md. Sections 3 to 6 and 8: lower yield bound, variational loss bound, moment test, plain sign test, bound on the moment ratio. All proved again in our text. Sections 7 to 10: the partial results that ours extends.
- arXiv:2610.07526, https://arxiv.org/abs/2610.07526 . Introduction and section 2.1, opened again for the attribution of the integral formula to Haagerup and for the known estimate through the sum of fourth powers. No statement of it is used as an input.
- Web page on a bound for one protein, https://anjiexu-pku.github.io/research/physics/cry4a-radical-pair-compass/ . Matching lines only. It treats fixed tensors numerically and does not bear on the question.
E
cat >> log.md <<'E'
- 2026-12-28 23:17 to 23:25 UTC. Tried the matrix sign of the full operator sigma.b as a test. It reduces the question to a trace-norm inequality with constant 1/2, sharp also for two full-rank tensors. A linear program over Pauli channels proves it for N <= 2 but gives only 0.46 to 0.48 for some N = 3 shapes. Left aside.
- 2026-12-28, before 23:33 UTC. The sign test on one axis alone cannot cover many weak noncommuting nuclei with a nearly planar field. Adding a multiple of the transverse field to the test repairs this.
- 2026-12-28, before 23:35 UTC. The hybrid test covers every coupling left open by the moment test. All inequalities held on about 160000 random operator models and 60000 random scalar cases.
- 2026-12-28 23:36 UTC. Repeated the public issue search, the citation lists and three web searches. No earlier answer.
E
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Wrote the proof and the checker. One polynomial check with a double root first failed because bisection does not end there. It is now checked as an exact square. All five claims pass, all six negative controls are rejected." >> log.md
python3 -c "import sys,numpy;print(sys.version.split()[0],numpy.__version__)"; grep -n ';' README.md log.md sources.md proof.md | head; grep -nE 'notes_plan\.md|brief|notes_literature\.md|list_issues\.py' -r . | head
python3 -I /TOOLS/list_issues.py PC-9011725 | tail -3; python3 -I /TOOLS/list_issues.py PC-9011725 --comments 11725 | cut -c1-200 | tail -4

description:
Bundle the operator test, write README, sources and log, recheck issues

timeout:
200000
````

### TOOL RESULT  2026-12-28T23:42:03

````
[1]   Done                    OMP_NUM_THREADS=1 python3 -I src/operator_test.py $i > runs/operator_test_$i.log 2>&1
[3]+  Done                    OMP_NUM_THREADS=1 python3 -I src/operator_test.py $i > runs/operator_test_$i.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=1 python3 -I src/operator_test.py $i > runs/operator_test_$i.log 2>&1
40566 [-4.754888712145345e-15, 8.752530710090129e-08, 8.216560067920986e-08, 3.921275173845995e-06, 0.2328015434678555]
41140 [-5.1016227400116804e-15, 2.5533964616440626e-08, 1.5256980584292534e-08, 5.474371315150606e-06, 0.24193852707627772]
41083 [-4.941165867736293e-15, 1.1121548404142844e-07, 8.979048247981236e-09, 1.4285876430708555e-06, 0.2306090636231299]
3.12.9 2.3.4
0 issue(s) name PC-9011725
0 issue(s) name PC-9011725
````

### TOOL CALL Bash  2026-12-28T23:42:22

````
command:
cd /WORK/PC-9011725; python3 -I /TOOLS/list_issues.py --comments 11725 2>&1 | cut -c1-300 | tail -8
python3 -I - <<'E'
import json
r={
[setup field],"claim":"full solution",
"title":"Yes: 1/2 - contrast >= h/(400(1+h)^2) for all nuclear baths and rates, a uniform gap on every band",
"open_part":"The whole question: whether the contrast stays uniformly below 1/2 when the total hyperfine scale h lies in a fixed band, for all N, all k and all tensors. It is answered yes, with an explicit gap.",
"builds_on":"None",
"result":"The answer is yes. For every number $N$ of nuclear spins, every rate $k>0$ and all real tensors $B_j$ with $h>0$, the contrast satisfies $1/2-\\Delta \\ge h/(400(1+h)^2)$. Hence on a band $0<l\\le h\\le u$ one may take $\\eta(l,u)=\\min(l/(1+l)^2, u/(1+u)^2)/400$. The proof bounds the loss $1-\\Phi(n)$ from below with a new test operator that joins the matrix sign of the dominant nuclear field component to a multiple of the transverse field. Its cost depends on the bath only through a few numbers and not on $N$. Together with the known moment test it covers all couplings, including the open case of at least four nuclei with noncommuting components and an appreciable coupling. Near collinear fields the proof uses a stability form of Szarek's inequality, $(E|\\sum a_j\\epsilon_j|)^2 \\ge 1/2+(1-2\\sum a_j^4)/36$ when $\\sum a_j^2=1$ and $\\sum a_j^4\\le 1/2$, which is proved in full.",
"checker_note":"verify.py checks the operator identities exactly on 172 integer models, proves the polynomial inequalities of the cover in rational arithmetic, tests the other bounds and the final gap in floating point, and rejects six wrong variants. The statement for all N, k and B_j rests on the written proof.",
"sources":[
"X. Zhang and Z. Cui, research note (proof.md), https://github.com/DelicateNorman/radical-pair-ceiling , lower yield bound, variational bound, moment test, plain sign test and the earlier partial results",
"J. Cai, F. Caruso, M. B. Plenio, arXiv:1108.4304, https://arxiv.org/abs/1108.4304 , one-nucleus yield, the sensitivity limit 0.5 and the numerical remark on more nuclei",
"arXiv:2610.07526, https://arxiv.org/abs/2610.07526 , Theorem 1, introduction and section 2.1, known stability of Szarek's inequality and attribution of the integral formula to Haagerup",
"arXiv:2401.02923, https://arxiv.org/abs/2401.02923 , numerical anisotropy against the number of nuclei (abstract and matching passage)",
"arXiv:2503.03187, https://arxiv.org/abs/2503.03187 , operator Khintchine constants for one-site Pauli matrices, context only"],
"software":"Python 3.12.9, numpy 2.3.4",
"notes":[
"Method: variational lower bound for the loss with a hybrid sign and linear test operator, plus the moment test and a stability form of Szarek's inequality.",
"Hypotheses: exactly the model of the question (one electron free of hyperfine coupling, equal rates, unpolarised spin-half nuclei, no other terms), h > 0.",
"Closest earlier result: the unreviewed note of Zhang and Cui, contrast < 0.53249 for all N, and the uniform gap only for N <= 3, tensors of rank at most one, u < 1, or all single couplings tending to zero.",
"New beyond it: the hybrid test and its bounds, the gap for every N, rank and coupling size, and an explicit gap.",
"Open: the best constant and order in h, and whether the gap stays positive as h tends to infinity."],
[setup field]}
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
print(len(r["title"]), ';' in json.dumps(r))
E
cat >> notes.md <<'E'
## Review checklist (done 28 Dec)
- Direction of bounds: 2.49 upper for 2sqrt2(3/5)^(1/4)=2.4894, 2.6 upper for (8-2sqrt2)/2=2.5858, 3.96 lower for lambda, 1.9/25.9 lower, 0.15/0.035625 lower, 4.1/6/1.5/1.85/7.85 upper, 6/100 lower for 3sqrt2/4-1=.06066. All exact checks in verify.py.
- Printed numbers: only h/(400(1+h)^2) and 0.53249 (quoted). - PASS texts name float tests and proof separately.
- Edge cases: e=0 (collinear), N=1 (R=1,r=1), X=0 states (F(0)=0), x_j=0, a1^2=1/2, g=3/4, h->0, h->inf, z->0,inf ok. - Model: same P, trace, k, both directions at same k.
- Claim type full. Closest earlier: Zhang-Cui note.
E
python3 -c "
import mpmath as m;m.mp.dps=50
print(m.nstr(2*m.sqrt(2)*m.mpf(3)/5*0+2*m.sqrt(2)*(m.mpf(3)/5)**.25,12),m.nstr((8-2*m.sqrt(2))/2,12),m.nstr(3*m.sqrt(2)/4-1,12),m.nstr(6-m.mpf('2.49')*m.sqrt(m.mpf(2)/3),12),m.nstr(72-32*m.sqrt(2),12))"
ls -R out | head -30; grep -c PASS out/check_output.txt

description:
Write summary.json, the review checklist and recheck constants
````

### TOOL RESULT  2026-12-28T23:42:22

````
Schuture, 2026-12-28T09:31:06Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on

1 comment(s) on #11725
98 False
2.48933190915 2.58578643763 0.0606601717798 3.96692351349 26.7451660041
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
operator_test_11.log
operator_test_12.log
operator_test_13.log

out/src:
operator_test.py
5
````

## ASSISTANT  2026-12-28T23:42:25

Done.

## USER  2026-12-28T23:51:42

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T23:51:45

````
command:
cd /WORK/PC-9011725; date -u; ls -la . out | head -60; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the reviewer's report
````

### TOOL RESULT  2026-12-28T23:51:45

````
Mon Dec 28 23:51:45 UTC 2026
.:
total 204
drwxrwxr-x    8 user user  4096 Dec 28 23:51 .
drwxrwxr-x 1236 user user 49152 Dec 28 23:51 ..
drwxrwxr-x    2 user user  4096 Dec 28 11:36 __pycache__
-rw-rw-r--    1 user user  6382 Dec 28 11:39 notes_statement.md
-rw-rw-r--    1 user user  1749 Dec 28 11:34 check.py
-rw-rw-r--    1 user user  2310 Dec 28 11:33 cls.py
-rw-rw-r--    1 user user  9800 Dec 28 23:13 code_search.md
-rw-rw-r--    1 user user  1680 Dec 28 11:36 cover.py
drwxrwxr-x    9 user user  4096 Dec 28 23:14 dl
-rw-rw-r--    1 user user   488 Dec 28 11:37 ineq.py
drwxrwxr-x    2 user user  4096 Dec 28 11:26 input
-rw-rw-r--    1 user user  2444 Dec 28 23:42 notes.md
-rw-rw-r--    1 user user  2345 Dec 28 11:31 opt.py
drwxrwxr-x    4 user user  4096 Dec 28 23:42 out
-rw-rw-r--    1 user user  5314 Dec 28 11:39 notes_plan.md
-rw-rw-r--    1 user user  6085 Dec 28 23:17 notes_literature.md
-rw-rw-r--    1 user user  9408 Dec 28 23:51 notes_review.md
drwxrwxr-x    3 user user  4096 Dec 28 23:14 runs
-rw-rw-r--    1 user user  2584 Dec 28 11:30 shape.py
drwxrwxr-x    3 user user  4096 Dec 28 23:34 work

out:
total 80
drwxrwxr-x 4 user user  4096 Dec 28 23:42 .
drwxrwxr-x 8 user user  4096 Dec 28 23:51 ..
-rw-rw-r-- 1 user user  2635 Dec 28 23:42 README.md
-rw-rw-r-- 1 user user  2560 Dec 28 23:40 check_output.txt
-rw-rw-r-- 1 user user  2244 Dec 28 23:42 log.md
-rw-rw-r-- 1 user user 23224 Dec 28 23:40 proof.md
-rw-rw-r-- 1 user user  3329 Dec 28 23:42 summary.json
drwxrwxr-x 2 user user  4096 Dec 28 23:41 runs
-rw-rw-r-- 1 user user  2498 Dec 28 23:42 sources.md
drwxrwxr-x 2 user user  4096 Dec 28 23:41 src
-rw-rw-r-- 1 user user 17996 Dec 28 23:40 verify.py
  94 1629 9408 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, unreviewed note of 28 Dec 2026 (github.com/DelicateNorman/radical-pair-ceiling, proof.md at commit f971292): Delta < 0.53249 for all N, uniform gap only for N <= 3, rank <= 1 tensors, u < 1, or max_j h_j -> 0. Its "Remaining range" section leaves N >= 4 with a tensor of rank >= 2 open.
[setup line removed]

# Does it settle the whole question?

Question (input/problem.json, field `statement`), part by part.

1. Model: H_n = (1/2)[sigma.(n + sum_j B_j tau_j) + sigma'.n], arbitrary real 3x3 B_j, N >= 1 spin-half nuclei, P = (I - sigma.sigma')/4,
   start in P/M, common rate k > 0, Phi(n) = (k/M) int e^{-kt} Tr(P e^{-itH} P e^{itH}) dt, Delta = max - min over unit n.
   Settled on the same model. proof.md section 1 copies it without change. My own code builds H and P from the problem text and agrees.
2. "for every 0 < l < u < infinity there exists eta(l,u) > 0 with Delta <= 1/2 - eta": settled. Theorem: 1/2 - Delta >= h/(400(1+h)^2) for every h > 0,
   so eta(l,u) = min(l/(1+l)^2, u/(1+u)^2)/400. The function h/(1+h)^2 has one maximum at h = 1, so the minimum on [l,u] is at an endpoint.
3. "for all finite N": settled. No step depends on N.
4. "all k > 0": settled. Lemma 5 removes z = k^2 for every z >= 0.
5. "all such tensors with l <= h <= u": settled. No rank, symmetry or size condition on B_j. Ties of the top eigenvalue of G are harmless (any top eigenvector works).

No word was narrowed. The
[... 7847 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T23:51:57

````
command:
cd /WORK/PC-9011725; T=/TOOLS
(python3 -I $T/read_paper.py 2610.07526 --lines 57-100 | cut -c1-1300) & wait; echo =====; python3 -I $T/read_paper.py 2610.07526 --lines 240-275 | cut -c1-500; echo ===== FW; python3 -I $T/read_paper.py 2608.27908 | cut -c1-900 | head -40

description:
Read the stability lemma and open the Fang and Wang paper
````

### TOOL RESULT  2026-12-28T23:51:59

````
57: ###### Theorem 1 .
   58: 
   59: For every $n\geq 2$ and every unit vector $a$ in $\mathbb{R}^{n}$ with $a_{1}\geq\cdots\geq a_{n}\geq 0$, we have
   60: 
   61: $\E\left|\sumop\displaylimits_{j=1}^{n}a_{j}\varepsilon_{j}\right|\geq\frac{1}{\sqrt{2}}+c\left|a-\frac{e_{1}+e_{2}}{\sqrt{2}}\right|,$
   62: 
   63: (3)
   64: 
   65: where $c=(2-\sqrt{2})^{3/2}/8$ is optimal. Equality is attained by $a=\frac{1}{2}(1,1,1,1,0,\ldots,0)$ for $n\geq 4$.
   66: 
   67: When $a_{1}+a_{2}\geq 1$, Theorem 1 follows from Fang and Wang’s estimate [ FW26 , Theorem 1] , whose proof is similar in spirit to the self-improvement argument in [ ENT24b , Section 5.1, Lemma 21] . The difficulty lies in the range $a_{1}+a_{2}\leq 1$, where Fang and Wang obtained $c=1/36$ by combining Haagerup’s bound with the elementary estimate $\E|\sumop\displaylimits_{j}a_{j}\varepsilon_{j}|\geq a_{1}$. We resolve this difficulty by proving a stronger lower bound in terms of Haagerup’s function
   68: 
   69: $F(s)=\frac{2}{\sqrt{\pi s}}\,\frac{\Gamma((s+1)/2)}{\Gamma(s/2)},\qquad s>0,$
   70: 
   71: (4)
   72: 
   73: a bound which is tight for infinitely many values of $a_{1}+a_{2}$ tending to zero, see the next theorem.
   74: 
   75: ###### Theorem 2 .
   76: 
   77: For every $n\geq 2$ and every unit vector $a$ in $\mathbb{R}^{n}$ with $a_{1}\geq\cdots\geq a_{n}\geq 0$ and $a_{1}+a_{2}\leq 1$, we have
   78: 
   79: $\E\left|\sumop\displaylimits_{j=1}^{n}a_{j}\varepsilon_{j}\right|\geq F\!\left(\frac{4}{(a_{1}+a_{2})^{2}}\right)\geq\frac{3}{4}+\frac{1-(a_{1}+a_{2})^{2}}{24}.$
   80: 
   81: (5)
   82: 
   83: The first inequality is attained when $2m$ nonzero coefficients are equal to $1/\sqrt{2m}$, for every integer $m\geq 2$. The proof proceeds as follows: applying the convexity of $s\mapsto F(1/s)$ to Haagerup’s bound gives an estimate in terms of $\sumop\displaylimits_{j}a_{j}^{4}$. If this estimate does not yield the first inequality in ( 5 ), then $a_{2}$ must be small relative to $a_{1}$. We then keep $\cos(a_{1}t)$ separate in the Fourier integral and compare the remaining factors with a Gaussian factor. The difficulty is to control the oscillatory tail beyond the interval on which these factors are nonnegative. Periodicity and symmetry reduce the cosine tail integrals to $[0,\pi/2]$, where a bound for the resulting kernel gives an error at most a constant times $a_{2}^{2}/\sqrt{1-a_{1}^{2}}$. The separation between $a_{1}$ and $a_{2}$ then makes this error small enough to prove ( 5 ).
   84: 
   85: ### 1.3. Organization of Proofs
   86: 
   87: In Section 2 , we first state Lemmas 1 and 2 without proof and use them to prove Theorem 2 and Theorem 1 . We then prove the lemmas in Sections 2.1 and 2.2 , respectively.
   88: 
   89: ### 1.4. Evaluation of LLM evolution
   90: 
   91: Frontier reasoning LLMs are now able to solve difficult open problems in mathematics with human assistance. We feel that in addition to the mathematical results they produce, the reasons why they discover these results so effectively are also of interest. Studying the evolution of the models and their reasoning trajectories may help us better understand the principles underlying their effectiveness. To address this question, we release two such instances documenting the evolution of three different versions of GPT Pro from January to May 2026, from being able to make small improvements to the constant to eventually being capable of determining its optimal value.
   92: 
   93: https://chatgpt.com/share/[id]
   94: 
   95: https://chatgpt.com/share/[id]
   96: 
   97: Link
   98: Turns
   99: Model
  100: Dates (2026, Pacific Time)
[1]+  Done                    ( python3 -I $T/read_paper.py 2610.07526 --lines 57-100 | cut -c1-1300 )
=====
  240: ### 2.1. Haagerup’s bound and the special function
  241: 
  242: We now prove Lemma 1 . Haagerup’s argument [ Haa81 ] , recalled in [ NT23 , Section 4.2, proof of Theorem 32] , begins with the Fourier-integral identity
  243: 
  244
[... 4429 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T23:52:00

````
command:
cd /WORK/PC-9011725; export TZ=UTC; ls -l --time-style='+%Y-%m-%d %H:%M:%S' work out/runs runs/shape_*.log runs/opt_*.log runs/cls_3.log | awk '{print $6,$7,$8}'; cat -n out/log.md | cut -c1-140; date -u; T=/TOOLS; python3 -I $T/list_issues.py PC-9011725 | tail -2; python3 -I $T/list_issues.py --comments 11725 | tail -1; curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.github.com/repos/DelicateNorman/radical-pair-ceiling/commits | python3 -I -c "import json,sys;[print(c['sha'][:10],c['commit']['author']['date']) for c in json.load(sys.stdin)]"

description:
Get file times for the log and recheck the public thread and repository
````

### TOOL RESULT  2026-12-28T23:52:02

````
2026-12-28 11:34:14 runs/cls_3.log
2026-12-28 11:32:47 runs/opt_1.log
2026-12-28 11:32:47 runs/opt_2.log
2026-12-28 11:32:47 runs/opt_3.log
2026-12-28 11:32:47 runs/opt_4.log
2026-12-28 11:32:48 runs/opt_5.log
2026-12-28 11:31:14 runs/shape_1.log
2026-12-28 11:31:14 runs/shape_2.log
2026-12-28 11:31:14 runs/shape_3.log
2026-12-28 11:31:14 runs/shape_4.log
2026-12-28 11:31:16 runs/shape_5.log
  
  
  
2026-12-28 23:42:02 operator_test_11.log
2026-12-28 23:42:02 operator_test_12.log
2026-12-28 23:42:02 operator_test_13.log
  
  
  
2026-12-28 23:34:57 __pycache__
2026-12-28 23:34:12 chk.py
2026-12-28 23:34:57 cov.py
2026-12-28 23:28:04 eq.py
2026-12-28 23:29:30 i2.py
2026-12-28 23:28:04 lp.py
2026-12-28 23:28:19 lp2.py
2026-12-28 23:19:53 t1.py
2026-12-28 23:27:17 t2.py
2026-12-28 23:27:22 t2_2_free.log
2026-12-28 23:27:26 t2_2_iso.log
2026-12-28 23:27:22 t2_2_rho.log
2026-12-28 23:27:25 t2_3_free.log
2026-12-28 23:27:38 t2_3_iso.log
2026-12-28 23:27:36 t2_3_rho.log
2026-12-28 23:27:26 t2_4_free.log
2026-12-28 23:27:29 t2_4_iso.log
2026-12-28 23:27:30 t2_4_rho.log
     1	# Log
     2	
     3	- 2026-12-28 11:26 UTC. Read the problem entry, the comments and the index of related issues. No earlier answer.
     4	- 2026-12-28 11:28 UTC. Fetched and read the proposer's note and the source that names the limit 0.5.
     5	- 2026-12-28, before 11:32 UTC. Tested a polar-part commutator test for N up to 5. It fails alone near two equal collinear nuclei.
     6	- 2026-12-28 11:32 UTC. The optimised version stayed above the needed threshold in every search for N up to 5.
     7	- 2026-12-28 11:34 UTC. A one-axis version with classical random signs also stayed above it for N = 3, 4, 5, 6, 8.
     8	- 2026-12-28 11:35 UTC. Both bounds lie below the exact loss on 37489 random cases. The literature check found no proof of the gap.
     9	- 2026-12-28 11:37 UTC. Three explicit tests together cover all shapes searched for N = 3 to 6. Two supporting inequalities held on 5
    10	- 2026-12-28 23:17 UTC. Prior-work search finished. No proof of the uniform gap found in papers, theses, public issues, repositories 
    11	- 2026-12-28 23:17 to 23:25 UTC. Tried the matrix sign of the full operator sigma.b as a test. It reduces the question to a trace-nor
    12	- 2026-12-28, before 23:33 UTC. The sign test on one axis alone cannot cover many weak noncommuting nuclei with a nearly planar field
    13	- 2026-12-28, before 23:35 UTC. The hybrid test covers every coupling left open by the moment test. All inequalities held on about 16
    14	- 2026-12-28 23:36 UTC. Repeated the public issue search, the citation lists and three web searches. No earlier answer.
    15	- 2026-12-28 23:42 UTC. Wrote the proof and the checker. One polynomial check with a double root first failed because bisection does 
Mon Dec 28 23:52:00 UTC 2026
0 issue(s) name PC-9011725
1 comment(s) on #11725
f971292792 2026-12-28T09:19:45Z
````

### TOOL CALL Bash  2026-12-28T23:52:09

````
command:
cd /WORK/PC-9011725; T=/TOOLS; python3 -I $T/read_paper.py 2610.07526 --lines 118-160 | cut -c1-600; echo; echo "==== FW"; python3 -I $T/read_paper.py 2608.27908 --lines 1-6 | cut -c1-300;  python3 -I $T/read_paper.py 2608.27908 --lines 74-132 | cut -c1-700; echo ...; python3 -I $T/read_paper.py 2608.27908 --grep "/36" | cut -c1-500 | head -12; python3 -I $T/read_paper.py 2608.27908 --grep Haagerup | cut -c1-400 | head -8; python3 -I $T/read_paper.py 2608.27908 --grep "Fang" | cut -c1-200 | head -4; python3 -I $T/read_paper.py 2610.07526 --grep "FW26" | cut -c1-300 | head; sed -n 30,60p work/t1.py | head -5

description:
Verify the cited lemma and the Fang and Wang statements at the source
````

### TOOL RESULT  2026-12-28T23:52:10

````
118: March 17
  119: 
  120: 3–11
  121: GPT-5.5 Pro
  122: April 27–29
  123: 
  124: 12
  125: GPT-5.4 Thinking
  126: April 29
  127: 
  128: 13–19
  129: GPT-5.5 Pro
  130: April 29–May 1
  131: 
  132: The detailed reasoning summaries and additional execution details are accessible through the source code of the web page using Chrome Developer Tools or similar tools.
  133: 
  134: ## Acknowledgements
  135: 
  136: The author is very grateful to Paata Ivanisvili for helpful discussions.
  137: 
  138: ## 2. Proofs
  139: 
  140: Throughout this section, $a$ is a unit vector with $a_{1}\geq\cdots\geq a_{n}\geq 0$. Zero coefficients are omitted whenever reciprocal powers occur.
  141: 
  142: ###### Lemma 1 .
  143: 
  144: The function $F$ is increasing, while $s\mapsto F(1/s)$ is decreasing and convex on $(0,\infty)$ and extends continuously to zero with value $\sqrt{2/\pi}$. For every unit vector $a$ in $\mathbb{R}^{n}$,
  145: 
  146: $\E\left|\sumop\displaylimits_{j=1}^{n}a_{j}\varepsilon_{j}\right|\geq\sumop\displaylimits_{j=1}^{n}a_{j}^{2}F(a_{j}^{-2})\geq F\!\left(\frac{1}{\sumop\displaylimits_{j=1}^{n}a_{j}^{4}}\right).$
  147: 
  148: (6)
  149: 
  150: Moreover,
  151: 
  152: $F(s)\geq\frac{19}{24}-\frac{1}{6s},\qquad s\geq 4.$
  153: 
  154: (7)
  155: 
  156: ###### Lemma 2 .
  157: 
  158: For every unit vector $a$ in $\mathbb{R}^{n}$ with $a_{1}\geq\cdots\geq a_{n}\geq 0$, $a_{2}>0$ and $a_{1}^{2}+3a_{2}^{2}\leq 1$, we have
  159: 
  160: $\E\left|\sumop\displaylimits_{j=1}^{n}a_{j}\varepsilon_{j}\right|\geq\sqrt{\frac{2}{\pi}}\left(1-\frac{7}{20}\frac{a_{2}^{2}}{\sqrt{1-a_{1}^{2}}}\right).$

==== FW
    1: # A Two-regime Khintchine Inequality and an Improved Bound on the Degree-1 Fourier Weight for Linear Threshold Functions
    2: 
    3: arXiv:2608.27908 (fetched 2026-12-28)
    4: 
    5: ## Abstract
    6: 
   74: ### 1.1 Our results
   75: 
   76: As a standard convention, we work in the proper chamber
   77: 
   78: $\mathfrak{C}=\{\omega:\|\omega\|_{2}=1,\ \omega_{1}\geq\cdots\geq\omega_{n}\geq 0\},\qquad\omega^{*}=(1/\sqrt{2},1/\sqrt{2},0,\ldots,0),$
   79: 
   80: and put $\mathcal{C}_{n}(\tau)=\{\omega\in\mathfrak{C}:\|\omega-\omega^{*}\|_{2}=\tau\}$ and
   81: $M_{n}(\tau)=\min_{\omega\in\mathcal{C}_{n}(\tau)}K_{n}(\omega)$.
   82: Signs and permutations reduce the general case to this chamber.
   83: 
   84: A two-regime Khintchine inequality and sharp profiles. Our main result is a two-regime Khintchine inequality.
   85: We show that for $n\geq 6$, the quantity $K_{n}(\omega)$ undergoes an abrupt phase transition at
   86: 
   87: $\displaystyle\tau=\|\omega-\omega^{*}\|_{2}=d_{\max}(4):=\sqrt{2-\sqrt{2}},$
   88: 
   89: where $\omega^{*}=\left(\frac{1}{\sqrt{2}},\frac{1}{\sqrt{2}},0,\cdots,0\right)$ is the unique minimizer in $\mathfrak{C}$. Concretely, we establish the following inequality
   90: 
   91: $\omega\in\mathfrak{C}$ $\omega\in\mathfrak{C}$ $\tau\in\left[\sqrt{2-\sqrt{2}},\sqrt{2-\frac{\sqrt{966}}{22}}\right]$ $\displaystyle K_{n}(\omega)\geq\begin{cases}\frac{1}{\sqrt{2}}+\left(\sqrt{1-\frac{\tau^{2}}{4}}-\tau\right)\frac{\tau}{2\sqrt{2}},&\quad\text{for $ $ },\\
   92: \frac{3(2-\tau^{2})}{4\sqrt{2}}+\frac{3}{8\sqrt{2}}\sqrt{1-\frac{(2-\tau^{2})^{2}}{2}},&\quad\text{for $ $ and $ $}\end{cases},$
   93: 
   94: (3)
   95: 
   96: and identify the sharp profiles at which the strict equality is obtained. Equality in the first inequality of ( 3 ) is attained by a profile with four nonzero coordinates, which we call the four-coordinate profile.
   97: Likewise, the profile at which the second inequality takes strict equality in ( 3 ) is referred to as the six-coordinate profile.
   98: 
   99: The inequality ( 3 ) and the sharp profiles show an phase transition at $\tau=\sqrt{2-\sqrt{2}}$. This phase transition phenomenon is illustrated in Figure 1 .
  100: 
  101: Figure 1: Illustrations of the two-regime Khintchine inequality in dimension six.
  102: The blue dots are $100{,}000$
[... 3433 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T23:52:36

````
command:
cd /WORK/PC-9011725; T=/TOOLS; python3 -I $T/read_paper.py 2610.07526 --lines 217-224 | cut -c1-400; python3 -I $T/read_paper.py 2610.07526 --lines 470-482 | cut -c1-300; python3 -I $T/read_paper.py 2608.27908 --lines 261-280 | cut -c1-400
python3 -I - <<'E'
p='out/verify.py';s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep('s36 = stab(Fr(1, 36)); s7 = stab(Fr(1, 7))','s36 = stab(Fr(1, 36)); s16 = stab(Fr(1, 16)); s7 = stab(Fr(1, 7))')
rep('''print("  negative control 3 (constant''','''print("  same weights, constant 1/16 that follows from the published Lemma 1, eq. (6) of arXiv:2610.07526: min %s" % s16)
print("  negative control 3 (constant''')
rep('s36 >= 0 and k1','s36 >= 0 and s16 >= 0 and k1')
rep(''' "F1 case A constant": 400 >= 16,''',''' "R1 remark 1: s part at R=1/2 is >= 0 up to e=1/3": nonneg(P_(1, 4, -9), 0, Fr(1, 3)),
 "R2 remark 1: s-free part (1+e)(-e)+2ge = e(1-3e)": padd(neg(pmul(e_, u_)), pmul(P_(2), ge)) == P_(0, 1, -3),
 "F1 case A constant": 400 >= 16,''')
rep('''# ---------- claim 5
''','''# ---------- claim 5
def chain(rng, kind):
    """Gap certified by the proof (case A formula or Lemma 6) for one real tensor set, divided by h/(1+h)^2."""
    if kind == 0:                                                            # generic
        N = int(rng.integers(1, 8)); B = rng.normal(size=(N, 3, 3)) * np.array([1, rng.random(), rng.random()])[None, :, None]
    elif kind == 1:                                                          # nearly collinear, few large sites
        N = int(rng.integers(3, 8)); B = rng.normal(size=(N, 3, 3)) * 10. ** rng.uniform(-4, -.3)
        c = np.ones(N); c[2:] = rng.choice([1, 10. ** rng.uniform(-2, 0)]); B[:, 0, :] = 0; B[:, 0, 2] = c
    else:                                                                    # many weak sites, nearly planar field
        N = int(rng.integers(6, 10)); B = np.zeros((N, 3, 3)); B[:, 0, 2] = 1 + .1 * rng.normal(size=N)
        B[:, 1, 0] = rng.uniform(.55, 1) * (1 + .1 * rng.normal(size=N)); B[:, 2, 1] = .05 * rng.random()
    h = math.exp(rng.uniform(-3, 12)); s = 1 / h; B = B / math.sqrt((B ** 2).sum())     # scale h=1 for g, rho, R, r
    G = np.einsum('jac,jdc->jad', B, B); tG = G.sum(0); ev, O = np.linalg.eigh(tG); g = ev[2]; e = max(0., 1 - g)
    rho = 2 * (np.trace(tG @ tG) - np.einsum('jab,jba->', G, G)) + sum((np.trace(q) ** 2 - np.trace(q @ q)) / 2 for q in G)
    if rho <= 1 + s / 2:
        return 'A', h * (1 + (1 - rho) * h) / (4 * (1 + h) * (1 + (1 + rho) * h)) * (1 + h) ** 2 / h
    a = np.linalg.norm(O[:, 2] @ B, axis=1); a = a / np.linalg.norm(a)
    E = np.array(list(itertools.product((1, -1), repeat=N))); Zs = E @ a; F = np.sign(Zs) * (abs(Zs) > 1e-12); m1 = abs(Zs).mean()
    th = max(a * (E * F[:, None]).mean(0)) / m1; kap = max(2 + 2 * th, 2 * math.sqrt(2)) if g <= .75 else 4.
    A = math.sqrt(g) * m1; mu = (8 - kap) * A / 2 / (1 + e); c0 = 1 + g + kap * A * e * mu + mu * mu * e * (1 + 5 * e); w = 1 + mu * mu * e
    TT = 4 * (1 + s) * (A + mu * e) ** 2 - c0 - 2 * s * w
    return ('B' if g <= .75 else 'C'), TT / (4 * (1 + s) * (c0 + 2 * s * w)) * (1 + h) ** 2 / h
low = {}; num = {}
for i in range(15000):
    c_, v = chain(rng, i % 3); low[c_] = min(low.get(c_, 9e9), v); num[c_] = num.get(c_, 0) + 1
chain_ok = set(low) == {'A', 'B', 'C'} and min(low.values()) >= 1 / 400
print("  float test of the constant along the proof, smallest certified gap over h/(1+h)^2 (needs 1/400 = 0.0025):",
      ", ".join("case %s %.4f on %d tensor sets" % (c_, low[c_], num[c_]) for c_ in sorted(low)))
print("  negative control 7 (constant 1/2 in place of 1/400) rejected by the same test:", min(low.values()) < .5)
''')
rep('report(5, all(RES.values()) and gap > 0','report(5, all(RES.values()) and chain_ok and min(low.values()) < .5 and gap > 0')
rep('print("  float test: smallest (1/2 - contrast - bound) =','print("  float test of the true contrast (it stays far from the bound and does not test the constant): smallest (1/2 - contrast - bound) =')
open(p,'w').write(s)
E
cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; sed -n '/CLAIM 2/,$p' check_output.txt | cut -c1-330

description:
Extend the checker for the review points and rerun it

timeout:
300000
````

### TOOL RESULT  2026-12-28T23:53:05

````
217: (10)
  218: 
  219: For $a_{1}+a_{2}\geq 1$, Fang and Wang [ FW26 , Theorem 1] proved
  220: 
  221: $\E\left|\sumop\displaylimits_{j=1}^{n}a_{j}\varepsilon_{j}\right|\geq\frac{1}{\sqrt{2}}+\frac{\sqrt{1-\delta(a)/4}-\sqrt{\delta(a)}}{2\sqrt{2}}\sqrt{\delta(a)}.$
  222: 
  223: The coefficient of $\sqrt{\delta(a)}$ decreases on $0\leq\delta(a)\leq 2-\sqrt{2}$ and equals $c$ at the right endpoint. Hence ( 3 ) holds in this range.
  224: 
  470: arXiv:2211.01986v2 .
  471: 
  472: [FW26]
  473: 
  474: Xuan Fang and Tianyu Wang,
  475: A two-regime Khintchine inequality and an improved bound on the degree-1 Fourier weight for linear threshold functions ,
  476: preprint (2026).
  477: arXiv:2608.27908v1 .
  478: 
  479: [Haa81]
  480: 
  481: Uffe Haagerup,
  482: The best constants in the Khintchine inequality ,
  261: ### 2.2 Common coefficient estimates
  262: 
  263: We use Haagerup’s function
  264: 
  265: $F(s)=\frac{2}{\sqrt{\pi s}}\frac{\Gamma((s+1)/2)}{\Gamma(s/2)},\qquad s>0.$
  266: 
  267: (8)
  268: 
  269: It is increasing, satisfies $F(4)=3/4$, and Haagerup’s refined $L_{1}$-Khintchine estimate states that
  270: 
  271: $K_{n}(\omega)\geq\sum_{i=1}^{n}\omega_{i}^{2}F(\omega_{i}^{-2})$
  272: 
  273: (9)
  274: 
  275: for every unit vector $\omega$ [ 11 ] . A summand corresponding to $\omega_{i}=0$ is interpreted by continuity.
  276: 
  277: For the shared estimates used below, put
  278: 
  279: $C=\sqrt{\frac{2}{\pi}},\qquad r(u)=\sqrt{\frac{8+4u^{2}}{8+8u^{2}+3u^{4}}}\quad(u\geq 0).$
  280: 
exit 0
CLAIM 2: PASS  exact cost formula of the hybrid test holds on integer models, its bounds hold in the float test (proof: sections 3 and 4)
  integer weight vectors: min of R-1/2-(1-2r)_+/36 = 0, constants True True True
  same weights, constant 1/16 that follows from the published Lemma 1, eq. (6) of arXiv:2610.07526: min 0
  negative control 3 (constant 1/7 in place of 1/36) rejected: True
CLAIM 3: PASS  R >= 1/2 + (1-2r)_+/36 holds exactly on all integer weights tried, constants of the proof exact (proof: section 5)
   C1 T at s=0, R=1/2 is at least e/5               True
   C2 s coefficient in case C                       True
   C3 c0 <= 4.1 in case C                           True
   BC (1+e)^2 - 8 g e = (1-3e)^2 as polynomials     True
   B1 (6-2.49v)^2-(24-16v^2)-1.9 >= 0               True
   B2 2.49^4 >= 64*0.6, (8-2sqrt2)^2 >= 25.9        True
   B3 lambda >= 3.96                                True
   B4 g e/(1+e) >= 0.15                             True
   B5 monotone in p: 3(1-2e) <= 2(1+e)              True
   B6 s coefficient in case B                       True
   B7 c0 <= 6 in case B                             True
   B8 (8-2sqrt2)/2 <= 2.6, w <= 1.85                True
   R1 remark 1: s part at R=1/2 is >= 0 up to e=1/3 True
   R2 remark 1: s-free part (1+e)(-e)+2ge = e(1-3e) True
   F1 case A constant                               True
   F2 case C constant: 96(4.1h+3) <= 400(1+h)       True
   F3 case B constant, h>2                          True
  negative control 4 (case C stretched to e <= 1/3) rejected: True
  float test of the assembled margin on 5661 weight vectors: smallest slack 4.67e-02
  negative control 5 (mu=0, plain sign test) rejected: True
CLAIM 4: PASS  every polynomial inequality of the cover is proved exactly, the assembled margin passes a float test (proof: section 6)
  float test of the constant along the proof, smallest certified gap over h/(1+h)^2 (needs 1/400 = 0.0025): case A 0.0634 on 10726 tensor sets, case B 0.3970 on 681 tensor sets, case C 0.0634 on 3593 tensor sets
  negative control 7 (constant 1/2 in place of 1/400) rejected by the same test: True
  float test of the true contrast (it stays far from the bound and does not test the constant): smallest (1/2 - contrast - bound) = 0.1995 and 0.1297
  known weak-coupling example h=1e-8: contrast 0.49994, bound respected: True
  negative control 6 (a gap of 1/100 independent of h) rejected by this example: True
C
[... 137 more characters cut ...]
````

## ASSISTANT  2026-12-28T23:53:09

All checks pass, and the constant is now tested along the proof: the smallest certified ratio is 0.0634 against the needed 0.0025. Now the text fixes across the deliverables.

### TOOL CALL Bash  2026-12-28T23:53:33

````
command:
cd /WORK/PC-9011725; python3 -I - <<'E'
import json
def edit(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
edit('out/proof.md',[
("New are the hybrid test of Section 3, its cost bounds in Section 4, the use of stability in Section 5 for this purpose, the cover in Section 6, and the theorem.",
 "The inequality for sign sums in Section 5 is also known in a stronger form (see there). New are the hybrid test of Section 3, its cost bounds in Section 4, the cover in Section 6, and the theorem."),
("The first inequality is due to Szarek. The method for the second is Haagerup's integral formula. A bound of this type through $\\sum a_j^4$, for the range where that formula applies, appears in arXiv:2610.07526. The proof here is self-contained.",
 """This lemma is not new. The first inequality is due to Szarek. For the second, Lemma 1, eq. (6) of arXiv:2610.07526 states, from Haagerup's bound and convexity, that $\\mathbb E|\\sum a_j\\varepsilon_j|\\ge K(1/r)$ for every unit vector, with the function $K$ below. Together with the estimate $K(1/p)^2\\ge\\frac12+\\frac{1-2p}{16}$ for $0<p\\le\\frac12$, proved below, this gives the lemma at once, with $\\frac1{16}$ in place of $\\frac1{36}$. Linear stability in the distance from $(e_1+e_2)/\\sqrt2$ is due to X. Fang and T. Wang, arXiv:2608.27908 (slope $\\frac1{20}$ in the version we opened, while arXiv:2610.07526 reports $\\frac1{36}$ from their version 1 for the range $a_1+a_2\\le1$). The best slope is Theorem 1 of arXiv:2610.07526. Combining Haagerup's bound with $\\mathbb E|Z|\\ge a_1$, as we do in Case 2, is also reported there as the method of Fang and Wang. We give a direct proof of the weaker constant, which is enough here, so that the text does not depend on recent preprints."""),
("The term $\\mu(b_2,b_3)$ earns a gain linear in $e$. This gain beats the loss for $g>\\frac23$ with $R\\ge\\frac12$ alone, and for smaller $g$ once $\\rho>1$ limits $\\max_ja_j$.",
 "The term $\\mu(b_2,b_3)$ earns a gain linear in $e$. Take $\\kappa=\\lambda=4$ and only $R\\ge\\frac12$. Then the part of (10) without $s$ is at least $-e+\\frac{2ge}{1+e}=\\frac{e(1-3e)}{1+e}$, which is positive for $0<e<\\frac13$, that is for $\\frac23<g<1$. The part with $s$ is at least $\\frac{2se(1+4e-9e^2)}{(1+e)^2}\\ge0$ there. So for $\\frac23<g<1$ the hybrid test needs neither stability nor a condition on $\\rho$ to give a strict inequality (the margin is not uniform as $e\\to0$). For $g\\le\\frac23$ the proof uses that $\\rho>1$ limits $\\max_ja_j$, as in Case B. This remark is not used in the proof."),
])
edit('out/README.md',[
("3. For a normalised sign sum with weights a_j, R = (E|sum a_j eps_j|)^2 >= 1/2 + (1-2r)/36 when r = sum a_j^4 <= 1/2.",
 "3. For a normalised sign sum with weights a_j, R = (E|sum a_j eps_j|)^2 >= 1/2 + (1-2r)/36 when r = sum a_j^4 <= 1/2. (Known ingredient, not a contribution. It follows with 1/16 from Lemma 1, eq. (6) of arXiv:2610.07526. A direct proof is included.)"),
("tests the remaining bounds in floating point, and runs six negative controls. For all N the result rests on the written proof.",
 "tests the remaining bounds in floating point, and runs seven negative controls. The true contrast in random models stays far below the bound's edge, so it does not test the constant 400. A separate test evaluates the gap that the proof certifies on 15000 tensor sets. It is at least 0.06 h/(1+h)^2 there, against the claimed 0.0025 h/(1+h)^2. For all N the result and its constant rest on the written proof."),
("New here: the hybrid test and its cost bounds, the cover of all remaining couplings (any N, any rank, any size of single couplings), and the explicit gap. Stability of Szarek's inequality is known (arXiv:2610.07526 has a sharp form). Claim 3 is a weaker form with a short complete proof.",
 "New here: the hybrid test and its cost bounds, the cover of all remaining couplings (any N, any rank, any size of single couplings), and the explicit gap.\n\nStability of Szarek's inequality is not new. See X. Fang and T. Wang, arXiv:2608.27908, and arXiv:2610.07526, whose Theorem 1 has the best slope and whose Lemma 1, eq. (6) implies claim 3."),
])
edit('out/sources.md',[
("- arXiv:2610.07526, https://arxiv.org/abs/2610.07526 . Introduction and section 2.1, opened again for the attribution of the integral formula to Haagerup and for the known estimate through the sum of fourth powers. No statement of it is used as an input.",
 "- arXiv:2610.07526, https://arxiv.org/abs/2610.07526 . Theorem 1, Lemma 1 with eq. (6), section 2.1. Attribution of the integral formula to Haagerup. Eq. (6) implies our Lemma 7 with the better constant 1/16. It is cited, not used as an input. The paper also reports the constant 1/36 of Fang and Wang (version 1) and their method.\n- X. Fang and T. Wang, arXiv:2608.27908, https://arxiv.org/abs/2608.27908 . Abstract, section 1.1 and section 2.2. Linear stability of Szarek's inequality. The version opened states slope 1/20."),
])
s=open('out/log.md').read().split('\n'); out=[]
for l in s:
    if 'before 11:32 UTC' in l: l=l.replace('2026-12-28, before 11:32 UTC.','2026-12-28 11:31 UTC (time of the result files).')
    if '23:17 to 23:25 UTC' in l:
        l="- 2026-12-28 23:28 UTC (time of the result files). Tried the matrix sign of the full operator sigma.b as a test. It reduces the question to a trace-norm inequality. In the searches its constant 1/2 held and was attained also by two full-rank tensors. A linear program over Pauli channels returned 1/2 on the shapes tried with N = 1 and on two of three shapes tried with N = 2 (0.64 on the third), but only 0.46 to 0.49 on some shapes with N = 3. No proof came out of it. Left aside."
    if 'before 23:33 UTC' in l: l=l.replace('2026-12-28, before 23:33 UTC.','2026-12-28 23:29 UTC (time of the test program).')
    if 'before 23:35 UTC' in l: l=l.replace('2026-12-28, before 23:35 UTC.','2026-12-28 23:34 UTC (time of the test program).')
    out.append(l)
open('out/log.md','w').write('\n'.join(out))
r=json.load(open('out/summary.json'))
r['builds_on']="No earlier accepted submission. It builds on the proposers' own note linked in proposal issue #11725 (Zhang and Cui, https://github.com/DelicateNorman/radical-pair-ceiling): lower yield bound, variational bound, moment test and plain sign test, all proved again."
a="which is proved in full."; assert a in r['result']
r['result']=r['result'].replace(a,"which is known in a stronger form (arXiv:2610.07526) and is proved directly for completeness.")
r['checker_note']="verify.py checks the operator identities exactly on 172 integer models, proves the polynomial inequalities of the cover in rational arithmetic, tests the other bounds and the constant along the proof in floating point, and rejects seven wrong variants. The statement for all N, k and B_j, with its constant, rests on the written proof."
r['sources']=[x for x in r['sources'] if not x.startswith('arXiv:2610.07526')]
r['sources'][2:2]=["arXiv:2610.07526, https://arxiv.org/abs/2610.07526 , Theorem 1, Lemma 1 with eq. (6) and section 2.1, known stability of Szarek's inequality, which implies the sign-sum lemma",
"X. Fang and T. Wang, arXiv:2608.27908, https://arxiv.org/abs/2608.27908 , abstract and sections 1.1 and 2.2, linear stability of Szarek's inequality"]
r['notes'].insert(4,"Not claimed as new: the inequality for sign sums. It follows from Lemma 1, eq. (6) of arXiv:2610.07526, and linear stability is due to Fang and Wang, arXiv:2608.27908.")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I work/lp.py | grep -E "min m2|^[0-9]" ; sed -n 1,12p src/operator_test.py 2>/dev/null; head -60 work/lp2.py | tail -1; tail -9 out/log.md | cut -c1-170

description:
Apply the review fixes to every deliverable and recheck the linear-program figures
````

### TOOL RESULT  2026-12-28T23:53:33

````
min m2 0.5000000000000001
min m2 0.5000000000000001
min m2 0.5
0.642857142857143 0.5 0.4642857142857142 0.4699999999999999
    for o in out[:4]: print(o)
- 2026-12-28 11:34 UTC. A one-axis version with classical random signs also stayed above it for N = 3, 4, 5, 6, 8.
- 2026-12-28 11:35 UTC. Both bounds lie below the exact loss on 37489 random cases. The literature check found no proof of the gap.
- 2026-12-28 11:37 UTC. Three explicit tests together cover all shapes searched for N = 3 to 6. Two supporting inequalities held on 51510 random cases. Decision to attemp
- 2026-12-28 23:17 UTC. Prior-work search finished. No proof of the uniform gap found in papers, theses, public issues, repositories or Zenodo. Part of a supporting inequ
- 2026-12-28 23:28 UTC (time of the result files). Tried the matrix sign of the full operator sigma.b as a test. It reduces the question to a trace-norm inequality. In th
- 2026-12-28 23:29 UTC (time of the test program). The sign test on one axis alone cannot cover many weak noncommuting nuclei with a nearly planar field. Adding a multipl
- 2026-12-28 23:34 UTC (time of the test program). The hybrid test covers every coupling left open by the moment test. All inequalities held on about 160000 random operat
- 2026-12-28 23:36 UTC. Repeated the public issue search, the citation lists and three web searches. No earlier answer.
- 2026-12-28 23:42 UTC. Wrote the proof and the checker. One polynomial check with a double root first failed because bisection does not end there. It is now checked as a
````

### TOOL CALL Bash  2026-12-28T23:53:46

````
command:
cd /WORK/PC-9011725; T=/TOOLS
python3 -I - <<'E'
for p,a,b in [('out/log.md','returned 1/2 on the shapes tried with N = 1 and on two of three shapes tried with N = 2 (0.64 on the third)','returned 1/2 on the one shape tried with N = 1 and on three of the four shapes tried with N = 2 (0.64 on the fourth)'),
 ('out/README.md',"The true contrast in random models stays far below the bound's edge, so it does not test the constant 400.","The true contrast in random models stays far below 1/2, so it does not test the constant 400.")]:
    s=open(p).read(); assert s.count(a)==1; open(p,'w').write(s.replace(a,b))
E
python3 -I $T/list_issues.py PC-9011725 | tail -1; python3 -I $T/list_issues.py --comments 11725 | tail -1
(cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?)
[ -n "$(tail -c1 out/log.md)" ] && echo >> out/log.md
cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Revision after an independent review, which found no fatal problem. Corrected the attribution of the sign-sum lemma (Lemma 1, eq. (6) of arXiv:2610.07526, and Fang and Wang, arXiv:2608.27908) and no longer list it as a contribution. Named the proposers' note under the works built on. Replaced vague times in this log by file times. Corrected an earlier entry that said a linear program proves the case of two nuclei. It was only run on a few shapes. Added a test of the constant along the proof with a negative control, and a proof of the statement in remark 1. The theorem and its constant are unchanged. Public thread and proposers' repository rechecked at 23:52 UTC, no change. The checker passes all five claims.
E
grep -E "^CLAIM|control|time" out/check_output.txt | cut -c1-120; grep -n ';' out/*.md out/summary.json | head; grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|before 23|before 11' out | head; python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']),len(r['sources']),r['result'].count('. ')+1)"
cat >> notes.md <<'E'
## Revision (notes_review.md, 6 minor points) done: attribution claim 3, builds_on, log times, chain test of constant, remark 1 proved, repo/thread rechecked.
E

description:
Final corrections, rerun of the checker, and consistency checks

timeout:
200000
````

### TOOL RESULT  2026-12-28T23:54:17

````
0 issue(s) name PC-9011725
1 comment(s) on #11725
exit 0
  negative control 1 (formula without the commutator term delta) rejected on 139 models: True
CLAIM 1: PASS  norm identities behind the yield lower bound hold exactly, the bound (3) holds in the float test (proof: 
  negative control 2 (cross coefficient lowered to 1) rejected: True
CLAIM 2: PASS  exact cost formula of the hybrid test holds on integer models, its bounds hold in the float test (proof: 
  negative control 3 (constant 1/7 in place of 1/36) rejected: True
CLAIM 3: PASS  R >= 1/2 + (1-2r)_+/36 holds exactly on all integer weights tried, constants of the proof exact (proof: s
  negative control 4 (case C stretched to e <= 1/3) rejected: True
  negative control 5 (mu=0, plain sign test) rejected: True
CLAIM 4: PASS  every polynomial inequality of the cover is proved exactly, the assembled margin passes a float test (pro
  negative control 7 (constant 1/2 in place of 1/400) rejected by the same test: True
  negative control 6 (a gap of 1/100 independent of h) rejected by this example: True
CLAIM 5: PASS  1/2 - Delta >= h/(400(1+h)^2) passes all float tests, for all N, k, B_j it rests on the written proof (se
time 29 s
[setup value] full solution 98 6 7
````

## ASSISTANT  2026-12-28T23:54:18

Done.
