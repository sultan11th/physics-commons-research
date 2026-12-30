# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91401. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T17:53:27 to 2026-12-29T18:25:37.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T17:53:27

[Instruction text removed. It starts the work on PC-91401 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T17:53:29

````
command:
cd /WORK/PC-9013958; date -u; ls -la . input out 2>/dev/null | head -50; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-9013958 | head -40
````

### TOOL CALL Bash  2026-12-29T17:53:30

````
command:
cd /WORK/PC-9013958; head -c 14000 notes_plan.md
````

### TOOL RESULT  2026-12-29T17:53:30

````
Tue Dec 29 17:53:29 UTC 2026
.:
total 152
drwxrwxr-x    7 user user  4096 Dec 29 17:53 .
drwxrwxr-x 1355 user user 61440 Dec 29 17:52 ..
-rw-rw-r--    1 user user  6136 Dec 29 17:44 notes_statement.md
-rw-rw-r--    1 user user  9626 Dec 29 17:49 code_search.md
drwxrwxr-x    6 user user  4096 Dec 29 17:49 dl
drwxrwxr-x    2 user user  4096 Dec 29 17:32 input
drwxrwxr-x    2 user user  4096 Dec 29 17:44 out
-rw-rw-r--    1 user user  4072 Dec 29 17:44 notes_plan.md
-rw-rw-r--    1 user user  5119 Dec 29 17:53 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 17:51 runs
drwxrwxr-x    2 user user  4096 Dec 29 17:44 scripts

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 29 17:32 .
drwxrwxr-x 7 user user 4096 Dec 29 17:53 ..
-rw-rw-r-- 1 user user    2 Dec 29 17:32 accepted_results.json
-rw-rw-r-- 1 user user 6498 Dec 29 17:32 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 17:32 proposal_comments.md
-rw-rw-r-- 1 user user 6597 Dec 29 17:32 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 17:32 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 17:32 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 17:44 .
drwxrwxr-x 7 user user 4096 Dec 29 17:53 ..
-rw-rw-r-- 1 user user 1124 Dec 29 17:53 log.md
-rw-rw-r-- 1 user user 1791 Dec 29 17:53 sources.md
   71  1007  6136 notes_statement.md
   67   248  9626 code_search.md
   55   700  4072 notes_plan.md
   34   813  5119 notes_literature.md
    0     1     2 input/accepted_results.json
    8   610  6498 input/problem.json
   14   140   856 input/proposal_comments.md
   81   698  6597 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  488  6629 53527 total
0 issue(s) name PC-9013958
````

### TOOL RESULT  2026-12-29T17:53:30

````
[setup line removed]

## Main target
Theorem (answer YES). Let b* = sqrt((sqrt(17)-1)/4) and A_lin(b) = pi sqrt((1+b^2)/(2b^2-1)). For every b >= b* and every admissible q,
G_{A_lin(b)}[q] <= 1/sqrt(1+b^2), with equality only for the helix.
It follows from a stronger two-parameter statement (S): on 0<t<1, (1+t)/(3-t)<p<1, if B(p,t) >= b* then
Phi := Z^2 (2B^2-1)/(1+B^2) > 1. The payoff L is not needed at all.

## What counts as settled
A complete proof covering all b >= b* (including b = b* and b -> infinity) and all amplitudes. The computer part must be rigorous (outward
rounding, enclosed quadrature, no sampled values) and must have an independent second check. The issue itself says that sampled transit
times do not settle it and that ruling out all triples in (8) of the note does.

## Routes
Route 1 (best, prototype already closes everything).
1. Reduction to (p,t). Existence, Hamiltonian system, single monotone arc, endpoint coordinates. Known (proposers' note, pages 1, 3, 6, 7).
   Must be rewritten and re-proved in our text. Routine.
2. Jensen: Z^2 >= 1/(3p-1-3t^2/2). With Phi <= 1 and B >= b* this forces p >= p* + t^2/2, p* = (5-sqrt 17)/2. Routine.
3. 0 < t <= 0.05: G = F1 - kappa(p) t^2 F2 has zero t^2 coefficient identically, and G/t^4 > 0 by an interval Taylor bound. Prototype done.
4. 0.05 <= t <= 1: adaptive interval boxes in (p,t). Prototype done, no unresolved box.
Route 2 (by hand). Third-order Taylor lower bounds of V^(-1/2) give polynomial lower bounds for Z and N. Tested pointwise in floating point: it works
for t > 0.41 on the sampled grid but fails for smaller t and p up to about 0.76, where an upper bound for Z is needed as well. Open but only a nicer proof.
Route 3. Monotonicity of the period function in t at fixed b (Chicone type criterion). Open, not needed.

## Probe
- Region scan (scripts/scan.py): no point with B >= b* and Phi <= 1. Min of (Phi-1)/t^4 about 0.77. No counterexample.
- Direct maximisation of G_A at A_lin with 14 cosine modes, without the reduction (scripts/direct.py): gain at b = 0.85 and 0.87, none (1e-15) for
  the 10 tested b from 0.8837 to 5.
- Reduction checked by integrating the Hamiltonian system at 4 parameter pairs (scripts/reduc.py): mean, G and endpoint agree to 2e-11 or better.
- Endpoint identity and small-t series verified symbolically (scripts/series.py).
- Interval prototype: t in [0.05,1] in about 28 s, 0 unresolved boxes (scripts/box2.cpp). t in (0,0.05] in 0.1 s, 252 boxes, 0 unresolved
  (scripts/small3.cpp). Negative control with the cutoff lowered to b = 0.85 leaves 9882 unresolved boxes, as it should.
  The first version of that control passed wrongly because an edge constant was hard-coded. That is fixed.
This code has NOT been audited line by line and has no independent second implementation yet.

## The bar
Proposers' note (fixed commit 1424e70c): optimality for all b>0 at A <= pi/sqrt 2, optimality up to A_lin for all sufficiently large b (no explicit
constant), failure strictly before A_lin for every b < b*. Nothing public found for b* <= b < large. Two searches gave no newer work.

## Open statement
"Is the helix globally optimal all the way to its linear threshold for every b >= b*? Equivalently, prove or disprove ..." (proof.tex, first page,
"Open problem"). Also "The remaining global inequality is unresolved." (log.md of the same repository).

## Risks
- Low: a bug in the interval code. Remedy: audit plus a second implementation with another quadrature or another language.
- Low: a gap in the reduction. Remedy: write every step in full, do not just cite the note.
- The proposers or others may settle it first. The proposal is dated 2026-12-29.
- The problem is a pending proposal without a permanent number.

## Problem faults
None found in the mathematics. Sources [1,2] could not be read (publisher page of [2] gives 403, the open PDF could be downloaded but there is no PDF text
tool here), so the note's remark 
[... 71 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T17:53:30

````
command:
cd /WORK/PC-9013958; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-29T17:53:30

````
# Brief for PC-9013958 (helical wrap, static tension ratio)

## Exact statement
Admit every real Lipschitz q on [0,1] with |q'| <= A a.e. and int_0^1 sinh q dx = b.
G_A[q] = int_0^1 sech(q) sqrt(1 - q'^2/A^2) dx. The helix q = arsinh b gives 1/sqrt(1+b^2).
b* = sqrt((sqrt17-1)/4) = 0.88361553..., A_lin(b) = pi sqrt((1+b^2)/(2b^2-1)) for b > 1/sqrt2.
"Prove or disprove that for every b >= b* the helix z=b remains globally optimal up to its linear stability threshold. Equivalently, at A=A_lin(b) is
G_A[q] <= 1/sqrt(1+b^2) for every admissible q?"
Success for a proof: rule out all triples (8) below. "Sampled transit times alone cannot settle the conjecture."
Expected answer: YES, with the helix the only maximiser.

## Bar (dl/note_b/proof.tex, commit 1424e70c)
A <= pi/sqrt2 for all b (page 2). Up to A_lin for all sufficiently large b, not explicit (pages 4-5). Fails before A_lin for all b < b* (page 3).

## Reduction (note pages 1, 3, 6-8, to be re-proved in our text)
1. A maximiser exists (equicontinuity, concavity of sqrt(1-u^2), weak limits).
2. First variation in u = q'/A with q(0) adjusted to keep the mean: u = AP/sqrt(F^2+A^2P^2), F = sech q, P(0)=P(1)=0. So there is no saturation, and
   H = sqrt(F^2+A^2P^2) - lambda sinh q is conserved.
3. Several arcs between zeros of P are reflections of each other. Stretching one arc over [0,1] keeps the mean and strictly raises G. So the optimiser is monotone.
4. End slopes a<d. The chord m(z)=H+lambda z joins g(a), g(d), g=1/sqrt(1+z^2), and m>g between them. As g(0)=1 is the maximum of g, 0<a<d follows.
5. m = delta(h-z), k=(a+d)/2, T=h-k, p=k/T, t=(d-a)/(2T), z=T(p+s), s=t cos y. Then T^-2=(1-p)(p-t^2) and
   (1-s)^2 (T^-2+(p+s)^2) - p(1-t^2)^2 = (t^2-s^2) V(s), V = 3p-1-pt^2+2(1-p)s-s^2 (identity checked symbolically).
   Valid orbits are exactly 0<t<1, (1+t)/(3-t)<p<1 (7).
6. <.> is the uniform mean over y in [0,pi]. W=(1-s)/sqrt V, Z=<W>, N=<(p+s)W>. A=pi Z, b=B=T N/Z.
   L=(1-t^2)sqrt p <1/((T^-2+(p+s)^2) sqrt V)>/(TZ).
7. Failure iff some (p,t) has B>=b*, Z^2(2B^2-1)/(1+B^2)<=1, L>g(B) (8). We show that the first two are already incompatible.

## Proof of (S), the prototype
Put tau=t^2, Ti=(1-p)(p-tau), X=Z^2, n=N^2, c2=B^2/(1+B^2)=n/(n+Ti X), p*=(5-sqrt17)/2=0.438447. B>=b* iff c2>=p*. Phi=X(3c2-1).
F1 = X(2n-Ti X)-(n+Ti X) = (n+Ti X)(Phi-1).    F2 = n(1-p*)-p* Ti X = (n+Ti X)(c2-p*).
Failure means F1<=0 and F2>=0.
- Jensen with weight 1-s: Z^2 >= 1/(3p-1-3tau/2). So failure needs p >= p*+tau/2. Failure also needs Z <= 1/sqrt(3p*-1) = 1.78079.
- Box code, t in [0.05,1], p in [p*,1]: each box is closed by Jensen, by being outside (7), by F1>0, by F2<0, or by Z>1.0003/sqrt(3p*-1).
  F1, F2 use the mean value form with p and t derivatives. Averages: on each y cell the derivative terms use the full range of cos y. The centre
  value uses the midpoint plus (h^2/24)W''. The Z test uses lower cell bounds only, so it also works where V vanishes inside the box.
- Small t: Phi = 1 + tau phi1(p) + tau^2 phi2(p)+..., phi1 = -3(p^2-5p+2)/(2(3p-1)^2) = kappa(p)(p-p*),
  kappa = 3(p^+-p)/(2(3p-1)^2) > 0, p^+=(5+sqrt17)/2. c2 = p - tau(1-p)^2/(3p-1)+...
  G = F1 - kappa tau F2 has zero coefficients at t^0 and t^2 identically, and odd orders vanish by symmetry. Failure needs G<=0.
  The code shows G/t^4 >= g4+t^2 g6+t^4 g8+t^6 g10([0,t1]) > 0. Orders up to 9 are exact averages (12 midpoint nodes, trigonometric degree <= 9). Order 10 is a
  Taylor remainder with t over [0,t1] and cells in y.
  At p=p* the leading term of Phi-1 along B=b* is 16.477 t^4.

## Runs (all logs in runs/)
| file | setting | result |
|---|---|---|
| scripts/box2.cpp, runs/t4.log | box2 0.05 0.12 1200 | 17376 boxes, 0 unresolved, about 24 s |
| scripts/box2.cpp, runs/t5.log | 0.12 0.3 800, then 0.3 0.7 600, then 0.7 1.0 800 | 2788, 984, 552 boxes, 0 unresolved, about 4 s together |
| scripts/small3.cpp, runs/u2.log | small3 0.05 12 32 | 252 boxes, 0 unresolved, lower bound 0.035 |
| scripts/box2_neg.cpp, runs/t3.log | c
[... 7263 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T17:53:33

````
command:
cd /WORK/PC-9013958; cat input/proposal_issue.md | cut -c1-1800; cat input/proposal_comments.md; cat out/log.md out/sources.md; ls -la dl dl/* scripts runs | head -80; wc -l scripts/* dl/note_b/*
````

### TOOL RESULT  2026-12-29T17:53:33

````
# [Newly posed problem] When does a helical wrap stop maximizing the static tension ratio on a cylinder?

### Origin

Newly posed from my own research

### Field

Contact mechanics — capstan friction and path optimization

### Statement

A flexible weightless string lies in static contact with the outside of a rigid circular cylinder of radius $R$. Fix an azimuthal wrap $0<\Theta<2\pi$, axial rise $bR\Theta$ and isotropic Coulomb coefficient $\mu>0$. The path is a graph over increasing azimuth. The end tangents and the length of string in contact are free.

Let $x$ be the fraction of wrap, $z(x)$ the axial slope on the unrolled cylinder, $q=\operatorname{arsinh}z$ and $A=\mu\Theta$. Admit every real Lipschitz $q$ on $[0,1]$ with

$$
|q'|\le A\quad\text{almost everywhere},\qquad \int_0^1\sinh q\,dx=b.
$$

The maximum static tension ratio for this path is $\exp(A G_A[q])$, where

$$
G_A[q]=\int_0^1\frac{1}{\cosh q}\sqrt{1-\frac{q'^2}{A^2}}\,dx.
$$

Put

$$
b_*=\sqrt{\frac{\sqrt{17}-1}{4}},\qquad
A_{\rm lin}(b)=\pi\sqrt{\frac{1+b^2}{2b^2-1}}\quad(b>1/\sqrt2).
$$

**Prove or disprove that for every $b\ge b_*$ the helix $z=b$ remains globally optimal up to its linear stability threshold.** Equivalently, at $A=A_{\rm lin}(b)$ is $G_A[q]\le1/\sqrt{1+b^2}$ for every admissible $q$?

### Best known result

References [1,2] give the force balance for a prescribed path. The geodesic claim in [1, Sec. 7.1.1, Thm. 7.3] uses an angle comparison in (98)–(100) at fixed curvature and line element. Here varying the slope changes both, with $k_n\,ds=\Theta\,dx/\sqrt{1+z^2}$, and every nonconstant slope uses more length. We found no resolution of this free-length problem. Our [ten-page note](https://github.com/DelicateNorman/helical-capstan-threshold/blob/1424e70cde306760a4914bcffb563d5ba9812d46/proof.pdf) proves optimality for all $b>0$ at $A\le\pi/\sqrt2$ and up to the linear threshold for all sufficiently large $b$. For every $0<b<b_*$ a nonhelical path wins strictly before that threshold, taken as infinite for $b\le1/\sqrt2$.

### What has been tried

The second harmonic in a perturbation of the slope changes the sign of the best fourth-order term at $b_*\simeq0.883616$. At $b=0.85$ and $A=6.17$ a [four-mode path](https://github.com/DelicateNorman/helical-capstan-threshold/blob/1424e70cde306760a4914bcffb563d5ba9812d46/winding.png) beats the locally optimal helix. We also show that every nonconstant optimizer has monotone slope and reduce failure of the proposed inequality to three tests on [two endpoint parameters](https://github.com/DelicateNorman/helical-capstan-threshold/blob/1424e70cde306760a4914bcffb563d5ba9812d46/period.py).

### Why it matters

A nonhelical path can improve the normal loading while spending some of the friction budget to prevent lateral slip. The question asks when the best static tension ratio can be predicted by linearizing around the helix.

### How an answer can be checked

A proof can rule out all triples of inequalities in (8) of the note. A counterexample can instead use any admissible slope with a certified strict gain at a mean above or equal to the proposed cutoff. The [ball checker](https://github.com/DelicateNorman/helical-capstan-threshold/blob/1424e70cde306760a4914bcffb563d5ba9812d46/verify.py) verifies the [below-cutoff example](https://github.com/DelicateNorman/helical-capstan-threshold/blob/1424e70cde306760a4914bcffb563d5ba9812d46/witness.json) and supports other rational cosine series in the linearly stable regime. [Independent checks](https://github.com/DelicateNorman/helical-capstan-threshold/blob/1424e70cde306760a4914bcffb563d5ba9812d46/independent.py) use three-dimensional curvature, Hamiltonian integration and exact polynomial expansion. Sampled transit times alone cannot settle the conjecture.

### Sources

1. A. Konyukhov, [Contact of ropes and orthotropic rough surfaces](https://doi.org/10.1002/zamm.201300129).
2. A. Konyukhov and S. Shala, [New benchmark problems for verification of the curve
[... 10470 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T17:53:33

````
command:
cd /WORK/PC-9013958; cat dl/note_b/proof.tex | head -c 32000
````

### TOOL RESULT  2026-12-29T17:53:33

````
\documentclass[11pt]{article}
\usepackage{graphicx}
\usepackage[T1]{fontenc}
\usepackage[margin=1in,headheight=16pt]{geometry}
\usepackage{amsmath,amsthm,newtxtext,newtxmath}
\usepackage[scaled=.93]{helvet}
\usepackage{xcolor,fancyhdr,microtype,booktabs}
\definecolor{ink}{HTML}{16304A}\definecolor{green}{HTML}{00685E}
\usepackage[colorlinks,urlcolor=green,linkcolor=green,citecolor=green,
pdftitle={When can a rope outperform a helix?},pdfauthor={Xinglang Zhang and Zhiqing Cui}]{hyperref}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\small\color{green}CONTACT MECHANICS \quad / \quad STATIC FRICTION}
\fancyhead[R]{\sffamily\small\color{ink}Zhang and Cui \quad / \quad 29 December 2026}
\fancyfoot[R]{\sffamily\color{green}\thepage}
\setlength{\parindent}{0pt}\setlength{\parskip}{.52em}\raggedbottom
\newcommand{\page}[1]{\clearpage{\LARGE\bfseries\color{ink}#1\par}\medskip}
\newcommand{\subt}[1]{\par\medskip{\large\bfseries\color{green}#1\par}}
\newcommand{\R}{\mathbb R}\newcommand{\E}{\mathbb E}
\newcommand{\dd}{\,\mathrm d}
\newcommand{\ee}{\mathrm e}
\DeclareMathOperator{\erf}{erf}\DeclareMathOperator{\erfc}{erfc}
\renewcommand{\labelitemi}{\(\bullet\)}
\begin{document}
\newcommand{\av}[1]{\langle #1\rangle}
\newcommand{\lin}{A_{\rm lin}}
\newcommand{\crit}{b_*}
\newcommand{\sech}{\operatorname{sech}}
\newcommand{\arsinh}{\operatorname{arsinh}}
{\huge\bfseries\color{ink}When can a rope outperform a helix?\par}
\medskip
Xinglang Zhang \quad Independent Researcher\hfill Zhiqing Cui \quad HKUST

\subt{Choosing the path on a rough cylinder}
Consider a flexible weightless string under tension in static contact with the outside of a rigid circular cylinder of radius $R$. Prescribe a positive wrap angle $\Theta<2\pi$, axial rise $bR\Theta$ with $b>0$, and isotropic Coulomb coefficient $\mu>0$. The contact path is a graph over increasing azimuth. The end tangents and the length of string allotted to the contact region can be chosen freely. The end tensions act along the tangents.

Use $x\in[0,1]$ for the fraction of the wrap and $z(x)$ for the slope on the unrolled cylinder. Thus the axial height is $R\Theta\int_0^x z(s)\dd s$. Put
\[
 A=\mu\Theta,\qquad q=\arsinh z,\qquad
 G_A[q]=\int_0^1\sech q\sqrt{1-q'^2/A^2}\dd x .
\]
Admit every real Lipschitz $q$ with $|q'|\le A$ almost everywhere and $\int_0^1\sinh q\dd x=b$. The largest supportable end tension ratio on that path is $\exp(A G_A[q])$. A helix has constant $z=b$ and gives $G_A=(1+b^2)^{-1/2}$.

\subt{Open problem}
Set
\[
 \crit=\sqrt{\frac{\sqrt{17}-1}4}=0.88361553\ldots,\qquad
 \lin(b)=\pi\sqrt{\frac{1+b^2}{2b^2-1}}\quad (b>1/\sqrt 2).
\]
Is the helix globally optimal all the way to its linear threshold for every $b\ge\crit$? Equivalently, prove or disprove
\[
 \boxed{\quad G_{\lin(b)}[q]\le(1+b^2)^{-1/2}
       \quad\text{for every } b\ge\crit\ \text{and every admissible }q.\quad}
\]

\subt{Partial results for review}
We prove that global optimality ends strictly before the linear threshold for every $0<b<\crit$, with the linear threshold taken as infinite for $b\le1/\sqrt2$. For all sufficiently large $b$ the two thresholds coincide. We also give a two-parameter test for the remaining question.

\page{1 \quad Static balance and existence}
Write $\theta=\Theta x$ and $\beta=\arctan z$. The length element is $\dd s=R\sec\beta\,\dd\theta$. In the Darboux frame of tangent, surface normal and lateral direction in the surface, the magnitudes of the normal and geodesic curvatures are
\[
 k_n=\cos^2\beta/R,\qquad |k_g|=|\dd\beta/\dd s|.
\]
The first identity follows by differentiating the azimuthal unit vector. The second follows by unrolling the cylinder. With tension $T>0$, the normal reaction per unit length has magnitude $T k_n$. The required friction components have magnitudes $|\dd T/\dd s|$ and $T|k_g|$, hence the static condition
\[
 (\dd\log T/\dd s)^2+k_g^2\le\mu^2 k_n^2.
\]
Since $\cos\beta=\sech q$ and $\dd\beta/\dd q=\sech q$, the condition in $x$ becomes
\[
 |q'|\le 
[... 15227 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T17:53:34

````
command:
cd /WORK/PC-9013958; cat scripts/box2.cpp; echo ======; cat scripts/small3.cpp
````

### TOOL RESULT  2026-12-29T17:53:34

````
// (edge test: failure needs Z<=1/sqrt(3p*-1)) Prototype adaptive box proof: interval arithmetic (outward by nextafter) of Phi>1 or c2<p* on boxes, t>=t0.
// Enclosures of the averages use midpoint quadrature on interval p,t with cell enclosures: midpoint value + (h^2/24)*W'' on each cell, derivatives by cell ranges.
// Mean-value form in p,t via forward AD.
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std;
struct I{double a,b;};
static double dn(double x){return nextafter(x,-INFINITY);} static double up(double x){return nextafter(x,INFINITY);}
I op(double x){return{x,x};}
I operator+(I x,I y){return{dn(x.a+y.a),up(x.b+y.b)};} I operator-(I x,I y){return{dn(x.a-y.b),up(x.b-y.a)};}
I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return{dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s)))};}
I inv(I x){ if(x.a<=0) return {-INFINITY,INFINITY}; return{dn(1/x.b),up(1/x.a)};}
I sq(I x){double l=(x.a>0)?x.a:(x.b<0?-x.b:0),h=max(fabs(x.a),fabs(x.b));return{l>0?dn(l*l):0,up(h*h)};}
I rt(I x){return{x.a>0?dn(sqrt(x.a)):0,up(sqrt(x.b))};}
struct D{I v,p,t;};
D c(I x){return{x,op(0),op(0)};}
D operator+(D x,D y){return{x.v+y.v,x.p+y.p,x.t+y.t};} D operator-(D x,D y){return{x.v-y.v,x.p-y.p,x.t-y.t};}
D operator*(D x,D y){return{x.v*y.v,x.p*y.v+x.v*y.p,x.t*y.v+x.v*y.t};}
D inv(D x){I i=inv(x.v),m=op(0)-sq(i);return{i,m*x.p,m*x.t};}
D rsq(D x){I i=inv(rt(x.v)),m=op(-.5)*(i*inv(x.v));return{i,m*x.p,m*x.t};}
int n; vector<double> cs; vector<I> cc,c2s;
// box: c ranges over the whole cell, so the average is enclosed with no quadrature error
void ev(I p,I t,D&Z,D&N,D&Ti){D P{p,op(1),op(0)},T{t,op(0),op(1)},o=c(op(1));Z=c(op(0));N=Z;D T2=T*T;
 D V0=c(op(3))*P-o-P*T2;D k=c(op(2))*(o-P);
 for(int i=0;i<n;i++){D s=T*c(cc[i]);D V=V0+s*(k-s);D W=(o-s)*rsq(V);Z=Z+W;N=N+(P+s)*W;}
 D h=c(I{dn(1.0/n),up(1.0/n)});Z=Z*h;N=N*h;Ti=(o-P)*(P-T2);}
void evc(I p,I t,D&Z,D&N,D&Ti){I o=op(1),z=op(0),nn=op(0),ez=op(0),en=op(0),t2=sq(t),V0=op(3)*p-o-p*t2,k=op(2)*(o-p);
 for(int i=0;i<n;i++){I s=t*I{cs[i]-1e-15,cs[i]+1e-15};I W=(o-s)*inv(rt(V0+s*(k-s)));z=z+W;nn=nn+(p+s)*W;
  s=t*cc[i];I V=V0+s*(k-s),V1=k-op(2)*s,R=inv(rt(V)),iV=inv(V),R3=R*iV,R1=op(-.5)*(V1*R3),R2=op(.75)*(sq(V1)*(R3*iV))+R3;
  I g=(o-s)*R,g1=(o-s)*R1-R,g2=(o-s)*R2-op(2)*R1,h1=g+(p+s)*g1,h2=op(2)*g1+(p+s)*g2,s1=t2*c2s[i];
  ez=ez+(g2*s1-g1*s);en=en+(h2*s1-h1*s);}
 I h={dn(1.0/n),up(1.0/n)},e=(sq(I{3.1415926535897,3.1415926535899}*h))*inv(op(24));
 Z=c((z+ez*e)*h);N=c((nn+en*e)*h);Ti=c((o-p)*(p-t2));}
I mv(D box,D mid,I dp,I dt){I m=mid.v+box.p*dp+box.t*dt;return{max(m.a,box.v.a),min(m.b,box.v.b)};}
int main(int ac,char**av){double t0=atof(av[1]),t1=atof(av[2]);n=atoi(av[3]);for(int i=0;i<n;i++){cs.push_back(cos(M_PI*(i+.5)/n));double A=cos(M_PI*(i+1)/n)-1e-14,B=cos(M_PI*i/n)+1e-14;cc.push_back({A,B});I q=sq(cc.back());c2s.push_back({max(0.0,dn(1-q.b)),up(1-q.a)});}
 double PS=(5-sqrt(17.))/2;struct B{double a,b,c,d;};vector<B> st;int M=16;
 for(int i=0;i<M;i++)for(int j=0;j<M;j++)st.push_back({PS+(1-PS)*i/M-1e-15,PS+(1-PS)*(i+1)/M+1e-15,t0+(t1-t0)*j/M,t0+(t1-t0)*(j+1)/M});
 long done=0,un=0,cnt=0;double mw=1;
 while(!st.empty()){B x=st.back();st.pop_back();cnt++;if(cnt>400000){un+=st.size()+1;break;}
  if(x.b<PS+x.c*x.c/2-1e-12){done++;continue;}            // Jensen exclusion
  if(x.b*(3-x.c)<(1+x.c)*(1-1e-14)){done++;continue;}     // outside (7)
  bool ok=false;I p{x.a,min(1.0,up(x.b))},t{x.c,x.d};D Z,N,Ti;ev(p,t,Z,N,Ti);
  if(isfinite(Z.v.b)&&isfinite(Z.p.a)&&isfinite(Z.p.b)&&isfinite(N.p.b)&&isfinite(N.t.a)){
   double pm=(p.a+p.b)/2,tm=(t.a+t.b)/2;D z,nn,ti;evc(op(pm),op(tm),z,nn,ti);I dp=p-op(pm),dt=t-op(tm);
   // F1=(3c2-1)Z^2-1 >0 cleared: X(2n2-Ti X)-(n2+Ti X); F2=c2-p*: n2(1-p*)-p* Ti X
   auto F1=[&](D Z,D N,D T){D X=Z*Z,q=N*N;return X*(c(op(2))*q-T*X)-(q+T*X);};
   auto F2=[&](D Z,D N,D T){D X=Z*Z,q=N*N;return q*c(I{1-PS-1e-15,1-PS+1e-15})-c(I{PS-1e-15,PS+1e-15})*(T*X);};
   I f1=mv(F1(Z,N,Ti),F1(z,nn,t
[... 3501 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T17:54:52

````
command:
cd /WORK/PC-9013958; python3 -c "
import sys,numpy,scipy,sympy,mpmath;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)
try:
 import flint;print('flint')
except Exception as e:print(e)"; gcc --version|head -1; nproc; uptime
mkdir -p out/src out/runs
cat > scripts/scan2.py <<'E'
import numpy as np
ps=(5-17**.5)/2;pp=(5+17**.5)/2
def ZN(p,t,n=4000):
    y=(np.arange(n)+.5)*np.pi/n;s=t*np.cos(y);V=3*p-1-p*t*t+2*(1-p)*s-s*s
    W=(1-s)/np.sqrt(V);return W.mean(),((p+s)*W).mean()
rows=[]
for t in np.r_[np.linspace(.03,.99,97),.995,.999]:
    lo=max(ps+t*t/2,(1+t)/(3-t));
    for u in np.r_[1e-6,1e-5,1e-4,1e-3,3e-3,.01,np.linspace(.02,.9999,60)]:
        p=lo+(1-lo)*u;Z,N=ZN(p,t);X=Z*Z;n=N*N;Ti=(1-p)*(p-t*t)
        F1=X*(2*n-Ti*X)-(n+Ti*X);F2=n*(1-ps)-ps*Ti*X;k=1.5*(pp-p)/(3*p-1)**2
        g=(F1-k*t*t*F2)/t**4;V=(1+t)*(p*(3-t)-1-t)
        rows.append((t,p,Z,F1,F2,g,V,n/(n+Ti*X)))
r=np.array(rows)
def show(m,k,name,c=6):
    q=r[m];q=q[np.argsort(q[:,k])][:c];print(name);print(np.array2string(q,precision=5,suppress_small=True))
Zm=1/np.sqrt(3*ps-1)
show(r[:,0]>0,5,'min g all')
show(r[:,2]<=Zm,5,'min g Z<=Zm')
show((r[:,2]<=Zm),6,'min V, Z<=Zm')
show((r[:,2]<=Zm)&(r[:,4]>=0),6,'min V, Z<=Zm,F2>=0')
show((r[:,2]<=Zm)&(r[:,4]>=0),3,'min F1, Z<=Zm,F2>=0')
E
python3 -I scripts/scan2.py
````

### TOOL RESULT  2026-12-29T17:54:53

````
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.14.0 1.4.1
No module named 'flint'
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
1
 17:54:52 up 28 days, 19:05,  4 users,  load average: 17.47, 17.29, 12.27
min g all
[[     0.31         0.48699      6.35104   -148.77433     -2.23842
  -15439.50784      0.           0.22358]
 [     0.32         0.49254      6.29309   -143.94466     -2.18537
  -13156.6112       0.           0.22144]
 [     0.33         0.49813      6.23834   -139.28907     -2.13331
  -11256.70401      0.           0.21939]
 [     0.34         0.50376      6.18658   -134.79296     -2.08213
   -9667.37027      0.           0.21743]
 [     0.35         0.50943      6.13759   -130.44334     -2.03174
   -8331.40854      0.           0.21555]
 [     0.36         0.51515      6.0912    -126.22859     -1.98205
   -7203.32716      0.           0.21376]]
min g Z<=Zm
[[0.03    0.99994 0.70738 0.00034 0.28069 0.29318 1.99803 0.99994]
 [0.04    0.99994 0.70756 0.0006  0.28064 0.2933  1.99663 0.99994]
 [0.05    0.99994 0.7078  0.00094 0.28058 0.29345 1.99483 0.99994]
 [0.06    0.99994 0.70809 0.00135 0.2805  0.29363 1.99263 0.99994]
 [0.07    0.99994 0.70844 0.00184 0.28041 0.29384 1.99002 0.99994]
 [0.08    0.99994 0.70884 0.00241 0.28031 0.29409 1.98702 0.99994]]
min V, Z<=Zm
[[0.94    0.95646 1.7804  2.05571 0.21619 2.25438 0.05879 0.97504]
 [0.95    0.96597 1.78021 2.08117 0.21893 2.19191 0.05896 0.98297]
 [0.93    0.9472  1.77729 2.02094 0.21343 2.30713 0.05926 0.96607]
 [0.97    0.98527 1.78026 2.13074 0.22412 2.07276 0.05929 0.99486]
 [0.81    0.84148 1.77873 1.64764 0.1737  3.19186 0.05945 0.80422]
 [0.98    0.99506 1.78052 2.15495 0.22659 2.01605 0.05946 0.99866]]
min V, Z<=Zm,F2>=0
[[0.94    0.95646 1.7804  2.05571 0.21619 2.25438 0.05879 0.97504]
 [0.95    0.96597 1.78021 2.08117 0.21893 2.19191 0.05896 0.98297]
 [0.93    0.9472  1.77729 2.02094 0.21343 2.30713 0.05926 0.96607]
 [0.97    0.98527 1.78026 2.13074 0.22412 2.07276 0.05929 0.99486]
 [0.81    0.84148 1.77873 1.64764 0.1737  3.19186 0.05945 0.80422]
 [0.98    0.99506 1.78052 2.15495 0.22659 2.01605 0.05946 0.99866]]
min F1, Z<=Zm,F2>=0
[[ 0.03     0.43946  1.77981  0.00003  0.00016 22.6703   0.28345  0.43856]
 [ 0.03     0.44058  1.77034  0.00011  0.00172 22.86541  0.28688  0.4397 ]
 [ 0.04     0.44093  1.77322  0.00018  0.00126 22.61146  0.27576  0.43936]
 [ 0.05     0.44138  1.77695  0.00023  0.00065 22.28482  0.26467  0.43892]
 [ 0.03     0.99994  0.70738  0.00034  0.28069  0.29318  1.99803  0.99994]
 [ 0.03     0.99062  0.71238  0.00034  0.27734  0.30479  1.96952  0.99062]]
````

### TOOL CALL Bash  2026-12-29T17:57:12

````
command:
cd /WORK/PC-9013958; cat > notes.md <<'E'
# notes (17:55 UTC start)
- Single certificate: G=F1-kappa t^2 F2 satisfies G>=0.29 t^4 on all p>=p*+t^2/2 with Z<=1.781 (scan2.py). Target: G>=0.2 t^4 on p>=p*+0.49t^2, X<=1.05/(3p*-1).
- Then Phi>=1+t^4/20 whenever B>=b* (n+Ti X<=X p since <sW><=0). Corollary: A^2>=(1+t^4/20)A_lin^2 for every nonconstant extremal.
- verify.py: midpoint rule with strip aliasing bound (new quadrature), small t by Taylor+Cauchy. Second check: C++ cells (src/).
- With m arcs: A/m=pi Z so also excluded => helix is the ONLY extremal for A<=A_lin, b>=b*.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: the helix is the unique maximiser up to the linear threshold for every b >= b*.
Run: python3 -I verify.py      (numpy, sympy, mpmath, one core)
Every float operation that enters a proof step is an interval operation rounded outward by nextafter.
Notation of proof.md: tau=t^2, s=t*cos y, V=3p-1-p*tau+2(1-p)s-s^2, W=(1-s)/sqrt V, Z=<W>, N=<(p+s)W>,
E=(1-p)(p-tau), X=Z^2, n=N^2, F1=X(2n-E X)-(n+E X), F2=(1-p*)n-p* E X, kappa=3(p+ - p)/(2(3p-1)^2), G=F1-kappa*tau*F2."""
import sys, time
import numpy as np, sympy as sp, mpmath as mp
mp.mp.dps = 50
np.seterr(all='ignore')
INF = np.inf
def dn(x): return np.nextafter(x, -INF)
def up(x): return np.nextafter(x, INF)

class I:
    """Interval [a,b], arrays or floats."""
    __slots__ = ('a', 'b')
    __array_priority__ = 1000
    def __init__(s, a, b=None):
        s.a = np.asarray(a, float); s.b = s.a if b is None else np.asarray(b, float)
    def __add__(x, y): y = iv(y); return I(dn(x.a+y.a), up(x.b+y.b))
    __radd__ = __add__
    def __neg__(x): return I(-x.b, -x.a)
    def __sub__(x, y): y = iv(y); return I(dn(x.a-y.b), up(x.b-y.a))
    def __rsub__(x, y): return iv(y)-x
    def __mul__(x, y):
        y = iv(y); c = (x.a*y.a, x.a*y.b, x.b*y.a, x.b*y.b)
        return I(dn(np.minimum(np.minimum(c[0], c[1]), np.minimum(c[2], c[3]))),
                 up(np.maximum(np.maximum(c[0], c[1]), np.maximum(c[2], c[3]))))
    __rmul__ = __mul__
    def sq(x):
        lo = np.where(x.a > 0, x.a, np.where(x.b < 0, -x.b, 0.0)); hi = np.maximum(abs(x.a), abs(x.b))
        return I(np.maximum(0.0, dn(lo*lo)), up(hi*hi))
    def inv(x):                      # caller guarantees x.a > 0
        return I(dn(1.0/x.b), up(1.0/x.a))
    def sqrt(x):                     # caller guarantees x.a >= 0
        return I(np.maximum(0.0, dn(np.sqrt(x.a))), up(np.sqrt(x.b)))
    def at(x, m): return I(np.broadcast_to(x.a, m.shape)[m], np.broadcast_to(x.b, m.shape)[m])
def iv(y): return y if isinstance(y, I) else I(float(y) if np.isscalar(y) else y)   # floats and arrays are taken as exact doubles
def enc(x):
    """Double interval that contains the 50-digit mpmath number x."""
    f = float(x); return I(np.nextafter(f, -INF), np.nextafter(f, INF))
def rat(a, b): return I(float(a))*I(float(b)).inv()       # a/b for exactly representable integers

SQ17 = enc(mp.sqrt(17))
PSTAR = enc((5-mp.sqrt(17))/2); PPLUS = enc((5+mp.sqrt(17))/2)

# ---------------------------------------------------------------- nodes and cells
def nodes(n): return [enc(mp.cos(mp.pi*(2*i+1)/(2*n))) for i in range(n)]
def cellmax(n): return [min(1.0, float(enc(mp.cos(mp.pi*i/n)).b)) for i in range(n)]     # upper bound of cos on cell i
NN = 64; NODES = nodes(NN); NC = 256; CMAX = cellmax(NC)

def alias(p, t):
    """Complex strip |Im y| <= eta, x=e^eta. Returns ok, |cos y|<=g, |s|<=rho, |V|>=vm, factor 2/(x^(2n)-1). p, t intervals."""
    pl, th = p.a, t.b
    R = 3*pl-1-pl*th*th; q = 1-pl
    rmax = -q+np.sqrt(np.maximum(q*q+R, 0))
    ga = np.where(rmax > th, 1+0.6*(rmax/np.maximum(th, 1e-3)-1), 1.0)      # any choice of x>1 is legitimate
    x = np.clip(ga+np.sqrt(np.maximum(ga*ga-1, 0)), 1.0+1e-9, 50.0)
    X = I(x); g = ((X+X.inv())*0.5).b; rho = up(th*g)
    P = I(pl); r = I(rho)
    vm = (3.0*P-1.0-P*I(th).sq()-2.0*(1.0-P)*r-r.sq()).a
    y = X
    for _ in range(int(np.log2(2*NN))): y = I(np.minimum(y.a*1.0, 1e100), np.maximum(y.b, 1.0)); y = I(np.maximum(1.0, dn(y.a*y.a)), up(y.b*y.b))
    fac = up(2.0/dn(y.a-1.0))
    ok = (vm > 1e-6) & (y.a > 1e3)
    return ok, g, rho, vm, fac

def averages(p, t, grad):
    """Enclosures of Z, N (and p-, t-derivatives) for all (p,t) in the box. ok=False where V may vanish."""
    ok, g, rho, vm, fac = alias(p, t)
    tau = t.sq(); one = 1.0
    k = 2.0*(one-p); V0 = 3.0*p-one-p*tau
    acc = [I(np.zeros_like(p.a)) for _ in range(6 if grad else 2)]
    good = ok.copy()
    for c in NODES:
        s = t*c; V = V0+s*(k-s); good &= V.a > 0
        V = I(np.where(V.a > 0, V.a, 1.0), np.where(V.a > 0, V.b, 1.0))
        iV = V.inv(); r = iV.sqrt(); m = one-s; ps = p+s
        W = m*r; terms = [W, ps*W]
        if grad:
            h = (m*(r*iV))*(-0.5)
            Wp = h*(3.0-tau-2.0*s); Vt = 2.0*(c*(one-p-s)-p*t); Wt = h*Vt-c*r
            terms += [Wp, W+ps*Wp, Wt, c*W+ps*Wt]
        for i, q in enumerate(terms): acc[i] = acc[i]+q
    h = rat(1, NN)
    # sup norms on the strip, all rounded up
    vm = np.where(vm > 1e-6, vm, 1.0); r = I(vm).inv().sqrt().b; R = I(rho); G_ = I(g); r_ = I(r); P = I(p.b); Tm = I(t.b)
    w = (1.0+R)*r_; q = P+R; b = [w, q*w]
    if grad:
        h3 = (1.0+R)*r_*I(vm).inv()*0.5; wp = h3*(3.0+Tm.sq()+2.0*R)
        vt = 2.0*(G_*(1.0-I(p.a)+R)+P*Tm); wt = h3*vt+G_*r_
        b += [wp, w+q*wp, wt, G_*w+q*wt]
    out = []
    for a, e in zip(acc, b):
        e = up(fac*e.b); a = a*h; out.append(I(dn(a.a-e), up(a.b+e)))
    return good, out

class D:
    """value with p- and t-derivative"""
    def __init__(s, v, p, t): s.v, s.p, s.t = v, p, t
    def __add__(x, y): return D(x.v+y.v, x.p+y.p, x.t+y.t)
    def __sub__(x, y): return D(x.v-y.v, x.p-y.p, x.t-y.t)
    def __mul__(x, y): return D(x.v*y.v, x.p*y.v+x.v*y.p, x.t*y.v+x.v*y.t)
def con(c): return D(iv(c), I(0.0), I(0.0))

def forms(Z, N, p, t, ps):
    """F1, F2, G as elements of any ring with + - * (D or I)."""
    w = (lambda c: con(c)) if isinstance(p, D) else iv
    tau = t*t; E = (w(1.0)-p)*(p-tau); X = Z*Z; n = N*N; EX = E*X
    F1 = X*(w(2.0)*n-EX)-(n+EX); F2 = (w(1.0)-w(ps))*n-w(ps)*EX
    if isinstance(p, D):
        i = (3.0*p.v-1.0).inv(); kap = D((PPLUS-p.v)*i.sq()*1.5, (i.sq()*(-1.5))-(PPLUS-p.v)*i.sq()*i*9.0, I(0.0))
    else: kap = (PPLUS-p)*(3.0*p-1.0).inv().sq()*1.5
    return F1, F2, F1-kap*tau*F2, X

G0 = 0.2                               # certified: G >= G0 t^4   (0.2 as the double, proof uses only G >= 0.1999 t^4)
XFAC = 1.05
def zlow(p, t):
    """Lower bound of Z on the box, monotonicity argument of Lemma 6 (no quadrature error, V may vanish)."""
    ph, tl = I(p.b), I(t.a); acc = I(np.zeros_like(p.a))
    for c in CMAX:
        s = I((I(t.b) if c > 0 else tl)*I(c)).a if False else ((I(t.b) if c > 0 else tl)*I(c)).b
        S = I(s); V = 3.0*ph-1.0-ph*tl.sq()+S*(2.0*(1.0-ph)-S)
        q = (1.0-S)*I(np.where(V.b > 0, V.b, 1.0)).inv().sqrt()
        acc = acc+I(np.where((V.b > 0) & (s < 1), np.maximum(q.a, 0), 0.0))
    return (acc*rat(1, NC)).a

def boxes(t0, ps, maxgen=16, cap=400000, verbose=False):
    """Cover p in [ps,1], t in [t0,1]. Each box is closed by: outside the domain, G-G0 t^4>0, or X>XFAC/(3ps-1)."""
    M = 64; pe = np.linspace(ps.a, 1.0, M+1); te = np.linspace(t0, 1.0, M+1)
    pe[0] = ps.a; pe[-1] = 1.0; te[0] = t0; te[-1] = 1.0
    B = np.array([(pe[i], pe[i+1], te[j], te[j+1]) for i in range(M) for j in range(M)])
    xlim = (I(XFAC)*(3.0*ps-1.0).inv()).b
    tot = 0; stat = dict(domain=0, G=0, Z=0)
    for gen in range(maxgen):
        tot += len(B)
        if tot > cap: break
        p = I(B[:, 0], B[:, 1]); t = I(B[:, 2], B[:, 3]); tl = I(t.a)
        out = (p.b < (ps+rat(49, 100)*tl.sq()).a) | ((I(p.b)*(3.0-tl)).b < (1.0+tl).a)
        stat['domain'] += int(out.sum()); B = B[~out]
        if not len(B): break
        p = I(B[:, 0], B[:, 1]); t = I(B[:, 2], B[:, 3])
        done = np.zeros(len(B), bool)
        pm = I(np.clip((p.a+p.b)/2, p.a, p.b)); tm = I(np.clip((t.a+t.b)/2, t.a, t.b))
        g1, a = averages(p, t, True); g2, c = averages(pm, tm, False)
        P = D(p, I(1.0), I(0.0)); T = D(t, I(0.0), I(1.0))
        G = forms(D(a[0], a[2], a[4]), D(a[1], a[3], a[5]), P, T, ps)[2]
        g = forms(c[0], c[1], pm, tm, ps)[2]
        low = (g-G0*tm.sq().sq()+G.p*(p-pm)+(G.t-4.0*G0*t*t.sq())*(t-tm)).a
        done = g1 & g2 & (low > 0); stat['G'] += int(done.sum())
        B = B[~done]
        if not len(B): break
        z = zlow(I(B[:, 0], B[:, 1]), I(B[:, 2], B[:, 3])); d = (z > 0) & (dn(z*z) > xlim); stat['Z'] += int(d.sum())
        B = B[~d]
        if verbose: print('  gen', gen, 'open', len(B), stat)
        if not len(B): break
        u = (B[:, 0]+B[:, 1])/2; v = (B[:, 2]+B[:, 3])/2
        B = np.concatenate([np.c_[B[:, 0], u, B[:, 2], v], np.c_[u, B[:, 1], B[:, 2], v],
                            np.c_[B[:, 0], u, v, B[:, 3]], np.c_[u, B[:, 1], v, B[:, 3]]])
    return len(B), tot, stat
if __name__ == '__main__' and len(sys.argv) > 1:
    T0 = time.time(); print(boxes(float(sys.argv[1]), PSTAR, verbose=True), time.time()-T0)
E
timeout 600 python3 -I out/verify.py 0.1
````

### TOOL RESULT  2026-12-29T17:57:13

````
gen 0 open 1051 {'domain': 1538, 'G': 1397, 'Z': 110}
  gen 1 open 1888 {'domain': 1542, 'G': 3577, 'Z': 242}
  gen 2 open 2494 {'domain': 1545, 'G': 8606, 'Z': 268}
  gen 3 open 532 {'domain': 1547, 'G': 18043, 'Z': 273}
(0, 27956, {'domain': 1552, 'G': 20166, 'Z': 273}) 1.3722484111785889
````

### TOOL CALL Bash  2026-12-29T17:57:17

````
command:
cd /WORK/PC-9013958; for t in 0.08 0.06 0.05; do timeout 600 python3 -I out/verify.py $t | tail -1; done
````

### TOOL RESULT  2026-12-29T17:57:33

````
(0, 47136, {'domain': 1554, 'G': 34549, 'Z': 273}) 2.3319270610809326
(0, 97724, {'domain': 1552, 'G': 72498, 'Z': 267}) 4.728118658065796
(0, 164564, {'domain': 1559, 'G': 122625, 'Z': 263}) 8.024476289749146
````

### TOOL CALL Bash  2026-12-29T17:57:53

````
command:
cd /WORK/PC-9013958; python3 - <<'E'
s=open('out/verify.py').read()
s=s[:s.index("if __name__ == '__main__'")]
# tidy one awkward line
s=s.replace("""        s = I((I(t.b) if c > 0 else tl)*I(c)).a if False else ((I(t.b) if c > 0 else tl)*I(c)).b
""","""        s = ((I(t.b) if c > 0 else tl)*I(c)).b          # upper bound of t*cos y on the cell
""")
s+='''
# ---------------------------------------------------------------- small amplitudes
def series(p, K, ring):
    """Taylor coefficients in tau, orders 0..K, of Zt=sqrt(R) Z and Nt=sqrt(R) N, R=3p-1. ring(a,b) gives the constant a/b."""
    one = ring(1, 1); zero = ring(0, 1); iR = (ring(3, 1)*p-one).inv() if ring is rat else 1/(3*p-1)
    M = 2*K; q = ring(2, 1)*(one-p)
    # r_m(c), a polynomial in c=cos y: m R r_m = sum_j -(m-j/2) V_j r_{m-j}, V_1 = q c, V_2 = -(p+c^2)
    r = [[one]]
    def shift(P, d): return [zero]*d+P
    def add(A, B):
        L = max(len(A), len(B)); A = A+[zero]*(L-len(A)); B = B+[zero]*(L-len(B)); return [x+y for x, y in zip(A, B)]
    def scal(c, A): return [c*x for x in A]
    for m in range(1, M+1):
        T = scal(ring(1-2*m, 2)*q, shift(r[m-1], 1))
        if m >= 2: T = add(T, scal(ring(2*m-2, 2), add(scal(p, r[m-2]), shift(r[m-2], 2))))
        r.append(scal(iR*ring(1, m), T))
    def mean(P):
        out = zero
        for k in range(0, len(P), 2): out = out+ring(int(sp.binomial(k, k//2)), 2**k)*P[k]
        return out
    W = [r[0]]+[add(r[m], scal(ring(-1, 1), shift(r[m-1], 1))) for m in range(1, M+1)]
    Z = [mean(W[2*k]) for k in range(K+1)]
    N = [p*Z[k]+(mean(shift(W[2*k-1], 1)) if k else zero) for k in range(K+1)]
    return Z, N, iR, one, zero

def gseries(p, K, ring, ps, pp):
    """Coefficients of G in tau, orders 0..K."""
    Z, N, iR, one, zero = series(p, K, ring)
    def mul(A, B):
        out = [zero]*(K+1)
        for i, a in enumerate(A):
            for j, b in enumerate(B):
                if i+j <= K: out[i+j] = out[i+j]+a*b
        return out
    X = [iR*x for x in mul(Z, Z)]; n = [iR*x for x in mul(N, N)]
    E = [p*(one-p), ring(-1, 1)*(one-p)]; EX = mul(E, X); two = ring(2, 1); m1 = ring(-1, 1)
    F1 = [a+m1*b+m1*c for a, b, c in zip(mul(X, [two*a+m1*b for a, b in zip(n, EX)]), n, EX)]
    F2 = [(one+m1*ps)*a+m1*ps*b for a, b in zip(n, EX)]
    kap = ring(3, 2)*(pp+m1*p)*iR*iR
    return [F1[k]+(m1*kap*F2[k-1] if k else zero) for k in range(K+1)], F1, F2

def small(t1, ps, K=12, M=4000):
    """Lower bound of G/t^4 on 0<t<=t1, ps<=p<=1. Orders 2..K are interval Taylor coefficients, the tail is a Cauchy estimate."""
    e = ps.a+(1-ps.a)*(np.arange(M+1)/M)**1.5; e[0] = ps.a; e[-1] = 1.0
    p = I(e[:-1], e[1:]); g = gseries(p, K, rat, ps, PPLUS)[0]
    pl = I(p.a); R = 3.0*pl-1.0; q = 1.0-pl
    rmax = ((-q.a+np.sqrt(q.a**2+(1+pl.a)*R.a))/(1+pl.a)); rho = 0.8*rmax; r = I(rho)      # any rho with vm>0 is legitimate
    vm = R-pl*r.sq()-2.0*q*r-r.sq(); assert (vm.a > 0).all() and (rho > t1).all()
    w = (1.0+r)*I(vm.a).inv().sqrt(); P = I(p.b); X = w.sq(); n = (P+r).sq()*X; E = (1.0-pl)*(P+r.sq()); EX = E*X
    kap = (PPLUS-pl)*R.inv().sq()*1.5; pu = I(ps.b)
    S = X*(2.0*n+EX)+n+EX+kap*r.sq()*((1.0-I(ps.a))*n+pu*EX)          # |G| <= S on |t|=rho, use upper end
    th = I(t1).sq(); ratio = th*r.sq().inv(); tail = I(S.b)*r.sq().sq().inv()*(1.0-ratio).inv()
    for _ in range(K-1): tail = tail*ratio
    acc = I(0.0*rho)
    for k in range(K, 2, -1): acc = (acc+g[k])*I(np.zeros_like(rho), np.broadcast_to(th.b, rho.shape))
    return float((g[2]+acc-I(tail.b)).a.min()), float(tail.b.max()), g
if __name__ == '__main__' and len(sys.argv) > 1:
    for M in (1000,4000):
      for K in (8,10,12):
        T0 = time.time(); a = small(0.0625, PSTAR, K, M); print(M, K, a[:2], [(float(x.a.min()), float(x.b.max())) for x in a[2][:4]], time.time()-T0)
    T0 = time.time(); print(boxes(0.0625, PSTAR), time.time()-T0)
'''
open('out/verify.py','w').write(s)
E
timeout 600 python3 -I out/verify.py 1
````

### TOOL RESULT  2026-12-29T17:57:58

````
1000 8 (0.28762199532504745, 0.24316046473933214) [(-0.011446807258122863, 0.011467863655249991), (-0.3104878833240673, 0.31048897115575996), (0.28762199532516797, 30.307779794136618), (-577.9029666226087, 75.95962399913235)] 0.03817892074584961
1000 10 (0.28762199532516786, 0.003921966825463984) [(-0.011446807258122863, 0.011467863655249991), (-0.3104878833240673, 0.31048897115575996), (0.28762199532516797, 30.307779794136618), (-577.9029666226087, 75.95962399913235)] 0.05187559127807617
1000 12 (0.28762199532516786, 6.325791405494041e-05) [(-0.011446807258122863, 0.011467863655249991), (-0.3104878833240673, 0.31048897115575996), (0.28762199532516797, 30.307779794136618), (-577.9029666226087, 75.95962399913235)] 0.07184743881225586
4000 8 (0.2916336213135237, 0.24314929073593594) [(-0.0028636910416642855, 0.002865008100202183), (-0.0776224139282178, 0.07762248115429284), (0.29163362131364273, 25.112818422769354), (-516.0303544698126, 45.515238249365986)] 0.10536313056945801
4000 10 (0.2916336213136426, 0.003921786598506964) [(-0.0028636910416642855, 0.002865008100202183), (-0.0776224139282178, 0.07762248115429284), (0.29163362131364273, 25.112818422769354), (-516.0303544698126, 45.515238249365986)] 0.15381884574890137
4000 12 (0.2916336213136426, 6.32550071508627e-05) [(-0.0028636910416642855, 0.002865008100202183), (-0.0776224139282178, 0.07762248115429284), (0.29163362131364273, 25.112818422769354), (-516.0303544698126, 45.515238249365986)] 0.20991206169128418
(0, 88368, {'domain': 1554, 'G': 65464, 'Z': 282}) 4.2603373527526855
````

### TOOL CALL Bash  2026-12-29T17:58:13

````
command:
cd /WORK/PC-9013958; cat > scripts/scan4.py <<'E'
import numpy as np
exec(open('scripts/scan2.py').read().split('rows=[]')[0])
R=[]
for t in np.r_[np.linspace(.03,.99,120),.995,.999]:
    lo=max(ps+.44*t*t,(1+t)/(3-t))
    for u in np.r_[1e-6,1e-4,1e-3,3e-3,.01,np.linspace(.02,1,80)]:
        p=min(lo+(1-lo)*u,1-1e-12);Z,N=ZN(p,t,2000);X=Z*Z;n=N*N;E=(1-p)*(p-t*t);D=n+E*X;c2=n/D;Phi=X*(3*c2-1);k=1.5*(pp-p)/(3*p-1)**2
        R.append((t,p,X*(3*ps-1),(Phi-1-k*t*t*(c2-ps))/t**4,(Phi-1)/t**4,c2,(1+t)*(p*(3-t)-1-t)))
R=np.array(R);np.set_printoptions(precision=5,suppress=True)
for xf in(1.05,1.2,1.5,1.7):
    q=R[R[:,2]<=xf];print(xf,q[np.argmin(q[:,3])],'minV',q[:,6].min())
q=R[R[:,5]>=ps];print(q[np.argmin(q[:,4])])
E
python3 -I scripts/scan4.py
````

### TOOL RESULT  2026-12-29T17:58:14

````
1.05 [  0.03      1.        0.15778   0.58636 833.9197    1.        1.9982 ] minV 0.051402005315007465
1.2 [  0.03      1.        0.15778   0.58636 833.9197    1.        1.9982 ] minV 0.035191587074144735
1.5 [  0.23168   0.4626    1.49662 -11.70675 -45.24584   0.39441   0.06029] minV 0.01677345892936502
1.7 [  0.24782   0.46547   1.69126 -25.05241 -61.59881   0.38105   0.04148] minV 0.010905387755102221
[0.78025 1.      0.29914 1.189   2.42095 1.      0.78241]
````

### TOOL CALL Bash  2026-12-29T17:58:48

````
command:
cd /WORK/PC-9013958; cat >> notes.md <<'E'
- 18:1x UTC. Better target: H=G-(1/2)t^4(n+E X)>0 on D: p>=p*+t^2/2-0.053t^4, (7), X(3p*-1)<=1+t^4/2. Gives Phi>1+t^4/2 when B>=b*. t0=1/16 splits Taylor/boxes. verify.py boxes close in ~5 s, Taylor+Cauchy K=12 in 0.2 s.
E
python3 - <<'E'
s=open('out/verify.py').read()
s=s[:s.index("if __name__ == '__main__'")]
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a,s.count(a)); s=s.replace(a,b)
rep('G=F1-kappa*tau*F2."""','G=F1-kappa*tau*F2,\nH=G-(1/2)*tau^2*(n+E X). Phi=A^2/A_lin(B)^2 satisfies F1=(n+E X)(Phi-1)."""')
rep('''    """F1, F2, G as elements of any ring with + - * (D or I)."""''','''    """F1, F2, H as elements of a ring with + - * (D or I)."""''')
rep("    return F1, F2, F1-kap*tau*F2, X\n","    return F1, F2, F1-kap*tau*F2-w(0.5)*tau*tau*(n+EX)\n")
i=s.index("G0 = 0.2"); j=s.index("def zlow"); s=s[:i]+s[j:]
rep('"""Lower bound of Z on the box, monotonicity argument of Lemma 6 (no quadrature error, V may vanish)."""','"""Lower bound of Z on the box by monotonicity (Lemma 7 of proof.md). No quadrature error, V may vanish in the box."""')
rep('''Each box is closed by: outside the domain, G-G0 t^4>0, or X>XFAC/(3ps-1)."""''','''A box is closed when it lies outside the domain of
    Lemma 6, or H>0 on it, or (3ps-1)X > 1+t^4/2 on it. Returns the number of open boxes, the number visited and statistics."""''')
rep('''    xlim = (I(XFAC)*(3.0*ps-1.0).inv()).b
    tot = 0; stat = dict(domain=0, G=0, Z=0)
''','''    tot = 0; stat = dict(outside=0, H=0, X=0)
''')
rep('''        out = (p.b < (ps+rat(49, 100)*tl.sq()).a) |''','''        t2 = tl.sq(); out = (p.b < (ps+0.5*t2-rat(53, 1000)*t2.sq()).a) |''')
rep("stat['domain']","stat['outside']");rep("stat['G']","stat['H']");rep("stat['Z']","stat['X']")
rep('''        G = forms(D(a[0], a[2], a[4]), D(a[1], a[3], a[5]), P, T, ps)[2]
        g = forms(c[0], c[1], pm, tm, ps)[2]
        low = (g-G0*tm.sq().sq()+G.p*(p-pm)+(G.t-4.0*G0*t*t.sq())*(t-tm)).a
''','''        H = forms(D(a[0], a[2], a[4]), D(a[1], a[3], a[5]), P, T, ps)[2]
        low = (forms(c[0], c[1], pm, tm, ps)[2]+H.p*(p-pm)+H.t*(t-tm)).a          # mean value form
''')
rep("d = (z > 0) & (dn(z*z) > xlim);","d = (z > 0) & ((I(z).sq()*(3.0*ps-1.0)).a > (1.0+0.5*I(B[:, 3]).sq().sq()).b);")
# series: H
rep('def gseries','def hseries');rep('"""Coefficients of G in tau, orders 0..K."""','"""Coefficients of H in tau, orders 0..K. Also those of F1 and F2."""')
rep("    return [F1[k]+(m1*kap*F2[k-1] if k else zero) for k in range(K+1)], F1, F2",
"""    H = [F1[k]+(m1*kap*F2[k-1] if k else zero)+(ring(-1, 2)*(n[k-2]+EX[k-2]) if k >= 2 else zero) for k in range(K+1)]
    return H, F1, F2""")
rep('"""Lower bound of G/t^4','"""Lower bound of H/t^4')
rep("g = gseries(p, K, rat, ps, PPLUS)[0]","g = hseries(p, K, rat, ps, PPLUS)[0]")
rep("+pu*EX)          # |G| <= S on |t|=rho, use upper end","+pu*EX)+0.5*r.sq().sq()*(n+EX)      # |H| <= S.b on |t|=rho")
s+='''
if __name__ == '__main__' and len(sys.argv) > 1:
    for K in (10,12):
        T0 = time.time(); a = small(0.0625, PSTAR, K); print(K, a[:2], [(float(x.a.min()), float(x.b.max())) for x in a[2][:3]], time.time()-T0)
    T0 = time.time(); print(boxes(0.0625, PSTAR,verbose=True), time.time()-T0)
'''
open('out/verify.py','w').write(s)
E
timeout 600 python3 -I out/verify.py 1
````

### TOOL RESULT  2026-12-29T17:58:54

````
10 (0.041501974018065685, 0.003921845338644108) [(-0.002863691041664286, 0.0028650081002021834), (-0.07762241392821781, 0.07762248115429285), (0.041501974018065706, 24.444035958450783)] 0.16100668907165527
12 (0.04150197401806569, 6.325595457818996e-05) [(-0.002863691041664286, 0.0028650081002021834), (-0.07762241392821781, 0.07762248115429285), (0.041501974018065706, 24.444035958450783)] 0.2132875919342041
  gen 0 open 1258 {'outside': 1477, 'H': 1263, 'X': 98}
  gen 1 open 2691 {'outside': 1488, 'H': 3459, 'X': 232}
  gen 2 open 5522 {'outside': 1493, 'H': 8592, 'X': 336}
  gen 3 open 9487 {'outside': 1493, 'H': 21117, 'X': 412}
  gen 4 open 6754 {'outside': 1493, 'H': 52302, 'X': 421}
  gen 5 open 1069 {'outside': 1493, 'H': 78249, 'X': 421}
(0, 111220, {'outside': 1493, 'H': 82525, 'X': 421}) 5.405765533447266
````

### TOOL CALL Bash  2026-12-29T18:00:06

````
command:
cd /WORK/PC-9013958; python3 - <<'E'
s=open('out/verify.py').read()
s=s[:s.index("if __name__ == '__main__'")]
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a,s.count(a)); s=s.replace(a,b)
rep('''        q = (1.0-S)*I(np.where(V.b > 0, V.b, 1.0)).inv().sqrt()
        acc = acc+I(np.where((V.b > 0) & (s < 1), np.maximum(q.a, 0), 0.0))''','''        pos = (V.a > 0) & (s < 1); q = (1.0-S)*I(np.where(pos, V.b, 1.0)).inv().sqrt()
        acc = acc+I(np.where(pos, np.maximum(q.a, 0), 0.0))       # a cell where V>0 is not certain contributes 0''')
rep("    th = I(t1).sq(); ratio = th*r.sq().inv(); tail","    th = I(t1).sq(); ratio = th*r.sq().inv(); assert (ratio.b < 1).all(); tail")
s+=r'''
# ---------------------------------------------------------------- the claims
T1 = 0.0625
def identities():
    p, t, s, y, e = sp.symbols('p t s y e', positive=True); r17 = sp.sqrt(17); ps = (5-r17)/2; pp = (5+r17)/2
    V = 3*p-1-p*t**2+2*(1-p)*s-s**2; T2 = (1-p)*(p-t**2); zero = lambda x: sp.simplify(sp.expand(x)) == 0
    res = {}
    h = (1-s)**2*(e+(p+s)**2)
    res['endpoint values equal iff e=(1-p)(p-t^2)'] = zero(h.subs(s, t)-h.subs(s, -t)-4*t*((1-p)*(p-t**2)-e))
    res['orbit factorisation'] = zero(h.subs(e, T2)-p*(1-t**2)**2-(t**2-s**2)*V)
    res['V at the lower end'] = zero(V.subs(s, -t)-(1+t)*(p*(3-t)-1-t)) and zero(V.subs(s, t)-V.subs(s, -t)-4*(1-p)*t)
    res['weighted mean of V'] = zero(sp.integrate(sp.expand(((1-s)*V).subs(s, t*sp.cos(y))), (y, 0, sp.pi))/sp.pi-(3*p-1-sp.Rational(3, 2)*t**2))
    X, n, E, k = sp.symbols('X n E k', positive=True); c2 = n/(n+E*X)
    res['F1=(n+EX)(Phi-1), F2=(n+EX)(c2-p*)'] = zero(sp.simplify(X*(2*n-E*X)-(n+E*X)-(n+E*X)*(X*(3*c2-1)-1))) and zero(sp.simplify((1-ps)*n-ps*E*X-(n+E*X)*(c2-ps)))
    b2 = (r17-1)/4; res['b*^2/(1+b*^2)=p*'] = sp.simplify(b2/(1+b2)-ps) == 0
    b = sp.symbols('b', positive=True); res['(2b^2-1)/(1+b^2)=3c^2-1'] = sp.simplify((2*b**2-1)/(1+b**2)-3*b**2/(1+b**2)+1) == 0
    r = 1-s; res['W_s=-(p(1-t^2)+p(1-s))/V^(3/2)'] = zero(-V-(1-s)*sp.diff(V, s)/2+p*(1-t**2)+p*r)
    H, F1, F2 = hseries(p, 2, lambda a, b_: sp.Rational(a, b_), ps, pp)
    res['orders 0 and 1 of H vanish identically'] = all(sp.simplify(sp.together(sp.expand(sp.together(x)))) == 0 for x in H[:2])
    # control: with a cutoff p0 = 21/50 instead of p* the order 1 coefficient must not vanish
    H0 = hseries(p, 1, lambda a, b_: sp.Rational(a, b_), sp.Rational(21, 50), pp)[0]
    res['control: wrong cutoff breaks the cancellation'] = sp.simplify(H0[1]) != 0
    return res

def orbit(p, t):
    """Independent check of the reduction: integrate the Hamiltonian system in q, P (floating point)."""
    from scipy.integrate import solve_ivp
    y = (np.arange(400)+.5)*np.pi/400; s = t*np.cos(y); W = (1-s)/np.sqrt(3*p-1-p*t*t+2*(1-p)*s-s*s)
    T = 1/np.sqrt((1-p)*(p-t*t)); Z = W.mean(); A = np.pi*Z; B = T*((p+s)*W).mean()/Z; lam = -1/(T*T*(1-t*t)*np.sqrt(p))
    def f(x, u):
        F = 1/np.cosh(u[0]); m = np.sqrt(F*F+A*A*u[1]**2)
        return [A*A*u[1]/m, F*F*np.tanh(u[0])/m+lam*np.cosh(u[0]), np.sinh(u[0])]
    u = solve_ivp(f, (0, 1), [np.arcsinh(T*(p-t)), 0, 0], method='DOP853', rtol=1e-12, atol=1e-13).y[:, -1]
    return max(abs(u[0]-np.arcsinh(T*(p+t))), abs(u[1]), abs(u[2]-B)/B)

def interval_tests(rng):
    """Enclosures against exact fractions and 50-digit mpmath values. A test of the code, not a proof step."""
    from fractions import Fraction as Fr
    ok = True
    a = rng.normal(size=300)*10.0**rng.integers(-9, 9, 300); b = rng.normal(size=300)*10.0**rng.integers(-9, 9, 300)
    for op in ('+', '-', '*', 'inv', 'sqrt', 'sq'):
        x, y = I(a), I(b)
        r = {'+': lambda: x+y, '-': lambda: x-y, '*': lambda: x*y, 'inv': lambda: I(abs(a)).inv(), 'sqrt': lambda: I(abs(a)).sqrt(), 'sq': lambda: x.sq()}[op]()
        for i in range(300):
            u, v = Fr(a[i]), Fr(b[i]); lo, hi = Fr(float(r.a[i])), Fr(float(r.b[i]))
            if op == 'sqrt': ok &= lo*lo <= abs(u) <= hi*hi
            else: ok &= lo <= {'+': u+v, '-': u-v, '*': u*v, 'inv': 1/abs(u), 'sq': u*u}[op] <= hi
    for c, m in zip(NODES, range(NN)): ok &= mp.mpf(float(c.a)) < mp.cos(mp.pi*(2*m+1)/(2*NN)) < mp.mpf(float(c.b))
    worst = 0.0; cnt = 0
    def ZN(p, t, n=1500):
        z = w = mp.mpf(0)
        for i in range(n):
            s = t*mp.cos(mp.pi*(2*i+1)/(2*n)); W = (1-s)/mp.sqrt(3*p-1-p*t*t+2*(1-p)*s-s*s); z += W; w += (p+s)*W
        return z/n, w/n
    pts = []
    while len(pts) < 24:
        t = rng.choice([rng.uniform(.001, .1), rng.uniform(.1, .98)]); lo = max(PSTAR.a+t*t/2-.05*t**4, (1+t)/(3-t)); p = lo+(1-lo)*rng.uniform(.03, 1)
        pts.append((p, t))
    pts += [(1.0, 0.5), (1.0, 0.97), (float(PSTAR.b), 1e-6), (float(PSTAR.b), 0.0625)]
    for p, t in pts:
        g, r = averages(I([p]), I([t]), True)
        if not g[0]: continue
        cnt += 1; P, T = mp.mpf(float(p)), mp.mpf(float(t)); h = mp.mpf(10)**-12
        z0 = ZN(P, T); zp = [ZN(P+k*h, T) for k in (-1, 1)]; zt = [ZN(P, T+k*h) for k in (-1, 1)]
        ref = [z0[0], z0[1], (zp[1][0]-zp[0][0])/(2*h), (zp[1][1]-zp[0][1])/(2*h), (zt[1][0]-zt[0][0])/(2*h), (zt[1][1]-zt[0][1])/(2*h)]
        for q, e in zip(r, ref):
            ok &= mp.mpf(float(q.a[0])) <= e <= mp.mpf(float(q.b[0])); worst = max(worst, float(q.b[0]-q.a[0]))
        ok &= bool(zlow(I([p]), I([t]))[0] <= z0[0])
    # Taylor route against direct evaluation of H at a few points
    for p in (0.44, 0.6, 0.99):
        ser = hseries(I([p]), 12, rat, PSTAR, PPLUS)[0]; t = 0.05; v = I([0.0])
        for c in reversed(ser): v = v*I(t).sq()+c
        g, c = averages(I([p]), I([t]), False); H = forms(c[0], c[1], I([p]), I([t]), PSTAR)[2]
        ok &= bool(abs(v.a[0]-H.a[0]) < 1e-11)
    return bool(ok), cnt, worst

def direct(rng):
    """Floating-point search over slopes z = b + sum c_k cos(k pi x) at A = A_lin(b), no use of the reduction. Largest gain found."""
    from scipy.optimize import minimize
    x = (np.arange(400)+.5)/400; K = np.arange(1, 9); C = np.cos(np.pi*np.outer(K, x)); Sn = -np.pi*K[:, None]*np.sin(np.pi*np.outer(K, x)); best = -1.0
    def run(b, c0):
        A = np.pi*np.sqrt((1+b*b)/(2*b*b-1))
        def f(c):
            z = b+c@C; u = (c@Sn)/A; w = 1+z*z; r = w-u*u; R = np.sqrt(np.maximum(r, 1e-12)); pen = np.maximum(1e-12-r, 0)
            dz = z/(w*R)-2*z*R/w**2; du = -u/(w*R)
            return -(R/w).mean()+1e3*(pen**2).mean(), -(C@dz+Sn@du/A)/400
        o = minimize(f, c0, jac=True, method='L-BFGS-B'); z = b+o.x@C; u = (o.x@Sn)/A; r = 1+z*z-u*u
        return (np.sqrt(r)/(1+z*z)).mean()-1/np.sqrt(1+b*b) if (r > 0).all() else -1.0
    bs = float(mp.sqrt((mp.sqrt(17)-1)/4))
    for b in (bs, .9, 1.0, 1.3, 2.0, 5.0, 40.0):
        for _ in range(4): best = max(best, run(b, rng.normal(size=8)*rng.uniform(.1, .9)*b/K**2))
    ctrl = max(run(.85, rng.normal(size=8)*.5/K**2) for _ in range(6))
    return best, ctrl

def main():
    T0 = time.time(); rng = np.random.default_rng(20261229); res = {}
    def say(*a): print(*a, flush=True)
    ids = identities()
    for k, v in ids.items(): say('  identity %-55s %s' % (k, v))
    orb = max(orbit(p, t) for p, t in ((.5, .1), (.7, .5), (.95, .8), (.62, .45), (.99, .3)))
    say('  five orbits integrated in floating point, largest mismatch %.1e' % orb)
    res[1] = all(ids.values()) and orb < 1e-8
    say('CLAIM 1: %s  exact identities of the reduction to (p,t) hold (the reduction itself is proved in proof.md)' % ('PASS' if res[1] else 'FAIL'))
    low, tail, _ = small(T1, PSTAR)
    res[2] = low >= 0.0414
    say('  small amplitudes: lower bound of H/t^4 is %.6f (rounded value), Cauchy tail at most %.2e' % (low, tail))
    say('CLAIM 2: %s  H >= 0.0414 t^4 for 0 < t <= 1/16 and p* <= p <= 1' % ('PASS' if res[2] else 'FAIL'))
    left, tot, st = boxes(T1, PSTAR)
    res[3] = left == 0
    say('  boxes visited %d, open %d, closed as %s' % (tot, left, st))
    say('CLAIM 3: %s  for 1/16 <= t <= 1 every box of the domain has H > 0 or (3p*-1)Z^2 > 1+t^4/2' % ('PASS' if res[3] else 'FAIL'))
    it, cnt, wid = interval_tests(rng)
    say('  enclosure tests: %s, %d parameter pairs at 50 digits, widest enclosure %.1e' % (it, cnt, wid))
    res[4] = it and cnt >= 20 and all(res[k] for k in (1, 2, 3))
    say('CLAIM 4: %s  claims 1 to 3 and the enclosure tests hold, which with Lemma 6 gives A^2/A_lin(B)^2 > 1+t^4/2 when B >= b*' % ('PASS' if res[4] else 'FAIL'))
    gain, ctrl = direct(rng)
    say('  direct search at A_lin(b), 7 values b >= b*: largest gain over the helix %.1e. Control b=0.85: gain %.2e' % (gain, ctrl))
    res[5] = res[4] and gain < 1e-10 and ctrl > 1e-6
    say('CLAIM 5: %s  claim 4 holds and a floating-point search finds no better path (optimality for all b >= b* is Theorem 1 of proof.md)' % ('PASS' if res[5] else 'FAIL'))
    # negative control: cutoff b = 0.85
    p0 = rat(7225, 17225); best = None
    tt = np.repeat(np.linspace(.05, .4, 71), 200); pp = np.tile(np.linspace(.41, .55, 200), 71)
    g, c = averages(I(pp), I(tt), False); F1, F2, _ = forms(c[0], c[1], I(pp), I(tt), p0)
    hit = g & (F1.b < 0) & (F2.a > 0); i = int(np.argmin(np.where(hit, F1.b, 1))); n = int(hit.sum())
    left85 = boxes(T1, p0, maxgen=6)[0]
    if n: say('  cutoff 0.85: %d grid orbits certified with B > 0.85 and A < A_lin(B), for example p=%.6f t=%.3f' % (n, pp[i], tt[i]))
    say('  cutoff 0.85: box cover leaves %d boxes open after 6 rounds' % left85)
    res[6] = n > 0 and left85 > 0
    say('CLAIM 6: %s  negative control: with the cutoff 0.85 in place of b* the inequality of claim 4 is false and the cover fails' % ('PASS' if res[6] else 'FAIL'))
    say('ALL CLAIMS PASS' if all(res.values()) else 'SOME CLAIM FAILS'); say('time %.0f s' % (time.time()-T0))
    return 0 if all(res.values()) else 1
if __name__ == '__main__': sys.exit(main())
'''
open('out/verify.py','w').write(s)
E
cd out; timeout 600 python3 -I verify.py; echo rc $?
````

### TOOL RESULT  2026-12-29T18:00:42

````
identity endpoint values equal iff e=(1-p)(p-t^2)                True
  identity orbit factorisation                                     True
  identity V at the lower end                                      True
  identity weighted mean of V                                      True
  identity F1=(n+EX)(Phi-1), F2=(n+EX)(c2-p*)                      True
  identity b*^2/(1+b*^2)=p*                                        True
  identity (2b^2-1)/(1+b^2)=3c^2-1                                 True
  identity W_s=-(p(1-t^2)+p(1-s))/V^(3/2)                          True
  identity orders 0 and 1 of H vanish identically                  True
  identity control: wrong cutoff breaks the cancellation           True
  five orbits integrated in floating point, largest mismatch 2.5e-12
CLAIM 1: PASS  exact identities of the reduction to (p,t) hold (the reduction itself is proved in proof.md)
  small amplitudes: lower bound of H/t^4 is 0.041502 (rounded value), Cauchy tail at most 6.33e-05
CLAIM 2: PASS  H >= 0.0414 t^4 for 0 < t <= 1/16 and p* <= p <= 1
  boxes visited 111220, open 0, closed as {'outside': 1493, 'H': 82525, 'X': 421}
CLAIM 3: PASS  for 1/16 <= t <= 1 every box of the domain has H > 0 or (3p*-1)Z^2 > 1+t^4/2
  enclosure tests: True, 28 parameter pairs at 50 digits, widest enclosure 4.6e-08
CLAIM 4: PASS  claims 1 to 3 and the enclosure tests hold, which with Lemma 6 gives A^2/A_lin(B)^2 > 1+t^4/2 when B >= b*
  direct search at A_lin(b), 7 values b >= b*: largest gain over the helix -1.4e-10. Control b=0.85: gain 1.51e-04
CLAIM 5: PASS  claim 4 holds and a floating-point search finds no better path (optimality for all b >= b* is Theorem 1 of proof.md)
  cutoff 0.85: 575 grid orbits certified with B > 0.85 and A < A_lin(B), for example p=0.451508 t=0.170
  cutoff 0.85: box cover leaves 775660 boxes open after 6 rounds
CLAIM 6: PASS  negative control: with the cutoff 0.85 in place of b* the inequality of claim 4 is false and the cover fails
ALL CLAIMS PASS
time 36 s
rc 0
````

### TOOL CALL Bash  2026-12-29T18:01:27

````
command:
cd /WORK/PC-9013958/out; cat > src/second.cpp <<'E'
// Second, independent proof program for H>0 (same statement as claims 2 and 3 of verify.py, other language, other quadrature).
//   second box T0 T1 NCELLS   : boxes in (p,t), averages enclosed cell by cell (midpoint value + (h^2/24) W''), mean value form
//   second small T1 NCELLS    : 0<t<=T1, orders 0..9 in t exact by 12 midpoint nodes, order 10 as a Lagrange remainder over [0,T1]
// Build: g++ -O2 -ffp-contract=off -o second second.cpp      (never with -ffast-math)
// Every operation is rounded outward with nextafter around round to nearest. Exit code 0 only if every box is closed.
#include <cstdio>
#include <cmath>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdlib>
#include <cstring>
using namespace std;
struct I{double a,b;};
static inline double dn(double x){return nextafter(x,-INFINITY);} static inline double up(double x){return nextafter(x,INFINITY);}
static inline I pt(double x){return{x,x};}
I operator+(I x,I y){return{dn(x.a+y.a),up(x.b+y.b)};} I operator-(I x,I y){return{dn(x.a-y.b),up(x.b-y.a)};}
I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return{dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s)))};}
static bool bad=false;                       // set when a quantity that must be positive may vanish
I inv(I x){if(!(x.a>0)){bad=true;return{0,1};}return{dn(1/x.b),up(1/x.a)};}
I sq(I x){double l=x.a>0?x.a:(x.b<0?-x.b:0),h=max(fabs(x.a),fabs(x.b));return{max(0.0,dn(l*l)),up(h*h)};}
I rt(I x){return{x.a>0?dn(sqrt(x.a)):0,up(sqrt(x.b))};}
const double r17=sqrt(17.0);
const I R17{dn(r17),up(r17)}, PS=(pt(5)-R17)*pt(.5), PP=(pt(5)+R17)*pt(.5);
const double pi_=3.14159265358979312;        // pi lies in (pi_, pi_+4.5e-16)
struct D{I v,p,t;};
D con(I x){return{x,pt(0),pt(0)};}
D operator+(D x,D y){return{x.v+y.v,x.p+y.p,x.t+y.t};} D operator-(D x,D y){return{x.v-y.v,x.p-y.p,x.t-y.t};}
D operator*(D x,D y){return{x.v*y.v,x.p*y.v+x.v*y.p,x.t*y.v+x.v*y.t};}
D inv(D x){I i=inv(x.v),m=pt(-1)*sq(i);return{i,m*x.p,m*x.t};}
D rsq(D x){I j=inv(x.v),i=rt(j),m=pt(-.5)*(i*j);return{i,m*x.p,m*x.t};}
vector<I> mid,cell,sin2;                     // cos at the midpoints, cos ranges and sin^2 ranges on the cells
void setup(int n){mid.clear();cell.clear();sin2.clear();
 for(int i=0;i<n;i++){double c=cos(pi_*(i+.5)/n);mid.push_back({c-4e-15,c+4e-15});     // argument error <2e-15, cos error <1e-15
  I r{max(-1.0,cos(pi_*(i+1)/n)-4e-15),min(1.0,cos(pi_*i/n)+4e-15)};cell.push_back(r);I q=sq(r);sin2.push_back({max(0.0,dn(1-q.b)),up(1-q.a)});}}
I one(int n){return inv(pt(n));}
template<class T,class K> T Hform(T Z,T N,T p,T t,T kap,K k){       // k: constant maker
 T E=(k(pt(1))-p)*(p-t*t),X=Z*Z,n=N*N,EX=E*X,S=n+EX,tau=t*t;
 T F1=X*(k(pt(2))*n-EX)-S,F2=k(pt(1)-PS)*n-k(PS)*EX;return F1-kap*tau*F2-k(pt(.5))*tau*tau*S;}
D HD(D Z,D N,I p,I t){D P{p,pt(1),pt(0)},T{t,pt(0),pt(1)};D i=inv(con(pt(3))*P-con(pt(1)));D kap=con(pt(1.5))*(con(PP)-P)*i*i;return Hform(Z,N,P,T,kap,con);}
D Hbox(I p,I t){D P{p,pt(1),pt(0)},T{t,pt(0),pt(1)},o=con(pt(1)),Z=con(pt(0)),N=Z;int n=cell.size();
 D V0=con(pt(3))*P-o-P*(T*T),k=con(pt(2))*(o-P);
 for(int i=0;i<n&&!bad;i++){D s=T*con(cell[i]),W=(o-s)*rsq(V0+s*(k-s));Z=Z+W;N=N+(P+s)*W;}
 D h=con(one(n));return HD(Z*h,N*h,p,t);}
I Hmid(I p,I t){I o=pt(1),z=pt(0),w=z,ez=z,ew=z,V0=pt(3)*p-o-p*sq(t),k=pt(2)*(o-p);int n=cell.size();
 for(int i=0;i<n&&!bad;i++){I s=t*mid[i],W=(o-s)*rt(inv(V0+s*(k-s)));z=z+W;w=w+(p+s)*W;
  s=t*cell[i];I iV=inv(V0+s*(k-s)),R=rt(iV),R3=R*iV,V1=k-pt(2)*s,R1=pt(-.5)*(V1*R3),R2=pt(.75)*(sq(V1)*(R3*iV))+R3;
  I g=(o-s)*R,g1=(o-s)*R1-R,g2=(o-s)*R2-pt(2)*R1,h1=g+(p+s)*g1,h2=pt(2)*g1+(p+s)*g2,ss=sq(t)*sin2[i];
  ez=ez+(g2*ss-g1*s);ew=ew+(h2*ss-h1*s);}
 I h=one(n),e=sq(I{pi_,up(pi_)}*h)*inv(pt(24));
 return HD(con((z+ez*e)*h),con((w+ew*e)*h),p,t).v;}
double Zlow(I p,I t){I a=pt(0),P=pt(p.b),tl=pt(t.a);int n=cell.size();      // Lemma 7
 for(int i=0;i<n;i++){double c=cell[i].b;I s=pt(((c>0?pt(t.b):tl)*pt(c)).b),V=pt(3)*P-pt(1)-P*sq(tl)+s*(pt(2)*(pt(1)-P)-s);
  if(V.a>0&&s.b<1){I q=(pt(1)-s)*rt(inv(pt(V.b)));a=a+pt(max(0.0,q.a));}}
 return (a*one(n)).a;}
int runbox(double t0,double t1,int n){setup(n);struct B{double a,b,c,d;};vector<B> st;const int M=32;
 auto gp=[&](int i){return i==0?PS.a:i==M?1.0:PS.a+(1-PS.a)*i/M;};auto gt=[&](int j){return j==0?t0:j==M?t1:t0+(t1-t0)*j/M;};
 for(int i=0;i<M;i++)for(int j=0;j<M;j++)st.push_back({gp(i),gp(i+1),gt(j),gt(j+1)});
 long cnt=0,c0=0,c1=0,c2=0,open=0;double w=1;
 while(!st.empty()){B x=st.back();st.pop_back();if(++cnt>2000000){open+=st.size()+1;break;}
  I p{x.a,x.b},t{x.c,x.d},tl=pt(x.c),t2=sq(tl);
  if(x.b<(PS+pt(.5)*t2-pt(53)*inv(pt(1000))*sq(t2)).a||(pt(x.b)*(pt(3)-tl)).b<(pt(1)+tl).a){c0++;continue;}
  double pm=(x.a+x.b)/2,tm=(x.c+x.d)/2;bad=false;
  D H=Hbox(p,t);
  if(!bad){I h=Hmid(pt(pm),pt(tm))+H.p*(p-pt(pm))+H.t*(t-pt(tm));if(!bad&&h.a>0){c1++;w=min(w,x.b-x.a);continue;}}
  bad=false;double z=Zlow(p,t);I lim=pt(1)+pt(.5)*sq(sq(pt(x.d)));
  if(z>0&&(sq(pt(z))*(pt(3)*PS-pt(1))).a>lim.b){c2++;continue;}
  if(x.b-x.a<1e-7){open++;continue;}
  st.push_back({x.a,pm,x.c,tm});st.push_back({pm,x.b,x.c,tm});st.push_back({x.a,pm,tm,x.d});st.push_back({pm,x.b,tm,x.d});}
 printf("box t in [%g,%g] cells %d visited %ld outside %ld H>0 %ld X large %ld open %ld smallest p width %.2g\n",t0,t1,n,cnt,c0,c1,c2,open,w);return open?1:0;}
// ---- truncated Taylor series in t
const int K=10;struct S{array<I,K+1> a;};
S sc(I v){S r;r.a.fill(pt(0));r.a[0]=v;return r;}
S operator+(S x,S y){for(int i=0;i<=K;i++)x.a[i]=x.a[i]+y.a[i];return x;}S operator-(S x,S y){for(int i=0;i<=K;i++)x.a[i]=x.a[i]-y.a[i];return x;}
S operator*(S x,S y){S r;for(int i=0;i<=K;i++){r.a[i]=pt(0);for(int j=0;j<=i;j++)r.a[i]=r.a[i]+x.a[j]*y.a[i-j];}return r;}
S rsq(S V){S r;I j=inv(V.a[0]);r.a[0]=rt(j);for(int m=1;m<=K;m++){I q=pt(0);for(int i=1;i<=m;i++)q=q+pt(-.5*i-(m-i))*(V.a[i]*r.a[m-i]);r.a[m]=q*j*inv(pt(m));}return r;}
S Hser(I p,I T,const vector<I>&c){int n=c.size();S P=sc(p),o=sc(pt(1)),t=sc(T),Z=sc(pt(0)),N=Z;t.a[1]=pt(1);
 S V0=sc(pt(3)*p-pt(1))-P*(t*t),k=sc(pt(2)*(pt(1)-p));
 for(I ci:c){S s=t*sc(ci),W=(o-s)*rsq(V0+s*(k-s));Z=Z+W;N=N+(P+s)*W;}
 S h=sc(one(n));return Hform(Z*h,N*h,P,t,sc(pt(1.5)*(PP-p)*sq(inv(pt(3)*p-pt(1)))),sc);}
int runsmall(double t1,int nc){setup(12);vector<I> nd=mid;setup(nc);vector<I> ce=cell;
 vector<pair<double,double>> st;for(int j=0;j<64;j++)st.push_back({j?PS.a+(1-PS.a)*j/64:PS.a,j<63?PS.a+(1-PS.a)*(j+1)/64:1.0});
 long cnt=0,open=0;double mn=1e9,w=1;
 while(!st.empty()){auto x=st.back();st.pop_back();if(++cnt>200000){open+=st.size()+1;break;}I p{x.first,x.second};bad=false;
  S a=Hser(p,pt(0),nd);double lo=-1;
  if(!bad&&a.a[4].a>0){S b=Hser(p,{0,t1},ce);I q{0,up(t1*t1)};if(!bad)lo=(a.a[4]+q*(a.a[6]+q*(a.a[8]+q*b.a[10]))).a;}
  if(lo>0){mn=min(mn,lo);w=min(w,x.second-x.first);continue;}
  if(x.second-x.first<1e-9){open++;continue;}
  double u=(x.first+x.second)/2;st.push_back({x.first,u});st.push_back({u,x.second});}
 printf("small 0<t<=%g cells %d visited %ld open %ld lower bound of H/t^4 %.4g smallest p width %.2g\n",t1,nc,cnt,open,mn,w);return open?1:0;}
int main(int c,char**v){
 if(c==5&&!strcmp(v[1],"box"))return runbox(atof(v[2]),atof(v[3]),atoi(v[4]));
 if(c==4&&!strcmp(v[1],"small"))return runsmall(atof(v[2]),atoi(v[3]));
 puts("usage: second box T0 T1 NCELLS | second small T1 NCELLS");return 2;}
E
mkdir -p ../bin; g++ -O2 -Wall -ffp-contract=off -o ../bin/second src/second.cpp 2>&1 | head
S=../bin/second
(time timeout 100 $S small 0.0625 64) > /tmp/pc_s1 2>&1 & (time timeout 100 $S small 0.05 32) > /tmp/pc_s2 2>&1 &
i=0; for a in "0.0625 0.08 1200" "0.08 0.12 1200" "0.12 0.3 800" "0.3 0.7 600" "0.7 1.0 800"; do i=$((i+1)); (time timeout 110 $S box $a) > /tmp/pc_b$i 2>&1 & done; wait; cat /tmp/pc_s? /tmp/pc_b? | grep -v -e user -e sys -e '^$'
````

### TOOL CALL Bash  2026-12-29T18:01:28

````
command:
cat /WORK/PC-9013958/scripts/series.py | head -40; python3 -I /TOOLS/list_issues.py PC-9013958 | head -5; python3 -I /TOOLS/list_issues.py --help | head; python3 -I /TOOLS/list_issues.py PC-9013958 --comments 13958 | tail -5 | cut -c1-400
````

### TOOL RESULT  2026-12-29T18:03:17

````
[1]   Done                    ( time timeout 100 $S small 0.0625 64 ) > /tmp/pc_s1 2>&1
[2]   Done                    ( time timeout 100 $S small 0.05 32 ) > /tmp/pc_s2 2>&1
[3]   Exit 124                ( time timeout 110 $S box $a ) > /tmp/pc_b$i 2>&1
[5]   Done                    ( time timeout 110 $S box $a ) > /tmp/pc_b$i 2>&1
[6]-  Done                    ( time timeout 110 $S box $a ) > /tmp/pc_b$i 2>&1
[7]+  Done                    ( time timeout 110 $S box $a ) > /tmp/pc_b$i 2>&1
[4]+  Exit 124                ( time timeout 110 $S box $a ) > /tmp/pc_b$i 2>&1
small 0<t<=0.0625 cells 64 visited 318 open 0 lower bound of H/t^4 4.555e-05 smallest p width 6.9e-05
real	0m0.216s
small 0<t<=0.05 cells 32 visited 272 open 0 lower bound of H/t^4 4.555e-05 smallest p width 0.00027
real	0m0.120s
real	1m50.003s
real	1m50.004s
box t in [0.12,0.3] cells 800 visited 37504 outside 28 H>0 28211 X large 145 open 0 smallest p width 0.00055
real	0m36.507s
box t in [0.3,0.7] cells 600 visited 2952 outside 280 H>0 2084 X large 106 open 0 smallest p width 0.0044
real	0m1.962s
box t in [0.7,1] cells 800 visited 1960 outside 775 H>0 757 X large 194 open 0 smallest p width 0.0011
real	0m1.048s
````

### TOOL RESULT  2026-12-29T18:03:18

````
import sympy as S
p,t,x,s=S.symbols('p tau x s',positive=True)
# s^2k averages: tau^k*C(2k,k)/4^k
def av(e,N=8):
    e=S.series(e,x,0,N).removeO(); P=S.Poly(S.expand(e),x); r=0
    for (k,),c in P.terms():
        if k%2==0: r+=c*S.binomial(k,k//2)/4**(k//2)*x**k   # x=t bookkeeping
    return r
# s = x*sigma with sigma=cos y ; set sigma power via x power needs tau separately -> tau=x^2 marker y
u,z=S.symbols('u z')
def avg(expr,N=6):
    # expr in s=x*u, tau=x^2
    e=S.series(expr,x,0,N+1).removeO(); P=S.Poly(S.expand(e),x,u); r=0
    for (a,b),c in P.terms():
        if b%2==0: r+=c*S.binomial(b,b//2)/S.Integer(4)**(b//2)*x**a
    return S.expand(r)
ss=x*u; V=3*p-1-p*x**2+2*(1-p)*ss-ss**2
W=(1-ss)/S.sqrt(V)
Z=avg(W,4); N=avg((p+ss)*W,4); Ti=(1-p)*(p-x**2)
c2=S.series(N**2/(N**2+Ti*Z**2),x,0,5).removeO()
Ph=S.series(Z**2*(3*c2-1),x,0,5).removeO()
C=[S.factor(S.simplify(c2.coeff(x,k))) for k in (0,2,4)]
F=[S.factor(S.simplify(Ph.coeff(x,k))) for k in (0,2,4)]
print('c2',C);print('Phi',F)
ps=(5-S.sqrt(17))/2
kap=S.cancel(F[1]/(p**2-5*p+2))
print('kappa',kap,' at t->0, b=b*: Phi-1 ~ t^4 *',S.N((F[2]-S.diff(F[1],p)*C[1]).subs(p,ps)))
a,k,q=S.symbols('a k q')
print('identity',S.expand((1-s)**2*((1-p)*(p-t)+(p+s)**2)-p*(1-t)**2-(t-s**2)*(3*p-1-p*t+2*(1-p)*s-s**2)))
0 issue(s) name PC-9013958
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
0 issue(s) name PC-9013958
````

### TOOL CALL Bash  2026-12-29T18:03:26

````
command:
cd /WORK/PC-9013958/out; S=../bin/second; rm -f runs/second_*.log
cat > src/run_second.sh <<'E'
#!/bin/sh
# Usage: sh run_second.sh BINARY OUTDIR   (12 processes, about one minute). The slices overlap at their end points and cover 0<t<=1.
S=$1; O=$2
$S small 0.0625 64 > $O/second_00.log; echo "exit $?" >> $O/second_00.log
i=0
for a in "0.0625 0.066 400" "0.066 0.07 400" "0.07 0.075 400" "0.075 0.08 400" "0.08 0.087 400" "0.087 0.095 400" "0.095 0.105 400" "0.105 0.12 400" "0.12 0.15 400" "0.15 0.2 400" "0.2 0.3 600" "0.3 1.0 800"; do
 i=$((i+1)); f=$O/second_$(printf %02d $i).log
 ( $S box $a > $f; echo "exit $?" >> $f ) &
done
wait
E
time timeout 115 sh src/run_second.sh $S runs; cat runs/second_*.log
````

### TOOL CALL Bash  2026-12-29T18:03:31

````
command:
cd /WORK/PC-9013958; cat > scripts/g2.py <<'E'
import sys; sys.argv=['x']
import importlib.util
sp_=importlib.util.spec_from_file_location('v','out/verify.py');v=importlib.util.module_from_spec(sp_);sp_.loader.exec_module(v)
import sympy as sp
p=sp.symbols('p');r=sp.sqrt(17);ps=(5-r)/2;pp=(5+r)/2
Z,N,iR,o,z=v.series(p,2,lambda a,b:sp.Rational(a,b))
print('Zt',[sp.factor(x) for x in Z]);print('Nt',[sp.factor(x) for x in N])
H,F1,F2=v.hseries(p,2,lambda a,b:sp.Rational(a,b),ps,pp)
h=sp.factor(sp.together(sp.radsimp(sp.together(sp.expand(sp.together(H[2]))))),extension=r)
print('F1_1',sp.factor(sp.together(F1[1])));print('H2',h);print([sp.N(H[2].subs(p,x),20) for x in(ps,1)],sp.nsimplify(sp.simplify(H[2].subs(p,1))))
# order 4 of Phi-1 along B=b*
D0=p*p/(3*p-1)+p*(1-p)/(3*p-1); print('Phi-1 lead at p*',sp.N((H[2]/D0+sp.Rational(1,2)).subs(p,ps),12), 'p=1', sp.simplify((H[2]/D0+sp.Rational(1,2)).subs(p,1)))
E
python3 -I scripts/g2.py
````

### TOOL RESULT  2026-12-29T18:05:21

````
real	1m55.003s
user	2m39.424s
sys	0m0.026s
small 0<t<=0.0625 cells 64 visited 318 open 0 lower bound of H/t^4 4.555e-05 smallest p width 6.9e-05
exit 0
box t in [0.105,0.12] cells 400 visited 172892 outside 0 H>0 129661 X large 264 open 0 smallest p width 0.00055
exit 0
box t in [0.12,0.15] cells 400 visited 97996 outside 9 H>0 73553 X large 191 open 0 smallest p width 0.0011
exit 0
box t in [0.15,0.2] cells 400 visited 35288 outside 7 H>0 26574 X large 141 open 0 smallest p width 0.0011
exit 0
box t in [0.2,0.3] cells 600 visited 10624 outside 42 H>0 8079 X large 103 open 0 smallest p width 0.0022
exit 0
box t in [0.3,1] cells 800 visited 3744 outside 490 H>0 2313 X large 261 open 0 smallest p width 0.0011
exit 0
````

### TOOL RESULT  2026-12-29T18:05:23

````
Zt [1, 3*p*(p + 1)/(4*(3*p - 1)**2), 3*p*(p + 1)*(23*p**2 + 3*p + 12)/(64*(3*p - 1)**4)]
Nt [p, p*(3*p**2 - 9*p + 4)/(4*(3*p - 1)**2), p*(69*p**4 - 66*p**3 + 21*p**2 - 60*p + 40)/(64*(3*p - 1)**4)]
F1_1 -3*p*(p**2 - 5*p + 2)/(2*(3*p - 1)**3)
H2 -403*(p**5 + p**4*(-166/403 - 24*sqrt(17)/403) + p**3*(-765/403 + 56*sqrt(17)/403) + p**2*(724/403 - 40*sqrt(17)/403) + p*(-56/93 + 8*sqrt(17)/403) + 32/403)/(2592*(p - 1/3)**5)
[22.214456011810497373, 0.042968750000000000000] 11/256
Phi-1 lead at p* 16.4771608826 p=1 75/128
````

### TOOL CALL Bash  2026-12-29T18:05:38

````
command:
cd /WORK/PC-9013958/out; python3 - <<'E'
f='src/second.cpp';s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("static inline double dn(double x){return nextafter(x,-INFINITY);} static inline double up(double x){return nextafter(x,INFINITY);}",
"""// 2.3e-16*|x| exceeds one unit in the last place of x (at most 2^-52*|x|), so x-+that, rounded to nearest, is at or beyond the neighbour of x.
// The term 1e-300 covers x=0 and the subnormal range. All arguments are finite because inv() refuses intervals that touch 0.
static inline double dn(double x){return x-(fabs(x)*2.3e-16+1e-300);} static inline double up(double x){return x+(fabs(x)*2.3e-16+1e-300);}""")
rep("Every operation is rounded outward with nextafter around round to nearest.","Every operation is rounded to nearest and then moved outward by at least one unit in the last place.")
rep("vector<B> st;const int M=32;","vector<B> st;const int M=32,MT=max(1,(int)ceil((t1-t0)*32));")
rep("j==M?t1:t0+(t1-t0)*j/M;};","j==MT?t1:t0+(t1-t0)*j/MT;};")
rep("for(int j=0;j<M;j++)st.push_back({gp(i)","for(int j=0;j<MT;j++)st.push_back({gp(i)")
rep("bad=false;\n  D H=Hbox(p,t);","bad=false;int dir=0;          // dir 1: split p, 2: split t, 0: both\n  D H=Hbox(p,t);")
rep("if(!bad&&h.a>0){c1++;w=min(w,x.b-x.a);continue;}}","if(!bad&&h.a>0){c1++;w=min(w,x.b-x.a);continue;}\n   double wp=max(fabs(H.p.a),fabs(H.p.b))*(x.b-x.a),wt=max(fabs(H.t.a),fabs(H.t.b))*(x.d-x.c);dir=wp>2*wt?1:wt>2*wp?2:0;}")
rep("  st.push_back({x.a,pm,x.c,tm});","  if(dir==1){st.push_back({x.a,pm,x.c,x.d});st.push_back({pm,x.b,x.c,x.d});continue;}\n  if(dir==2){st.push_back({x.a,x.b,x.c,tm});st.push_back({x.a,x.b,tm,x.d});continue;}\n  st.push_back({x.a,pm,x.c,tm});")
open(f,'w').write(s)
E
g++ -O3 -Wall -ffp-contract=off -o ../bin/second src/second.cpp; S=../bin/second
for a in "0.0625 0.066 400" "0.0625 0.066 200" "0.105 0.12 400" "0.105 0.12 200" "0.3 1.0 800" "0.3 1.0 300"; do ( /usr/bin/time -f %Us timeout 100 $S box $a 2>&1 ) & done; wait; uptime; nproc --all; OMP_NUM_THREADS= nproc
````

### TOOL RESULT  2026-12-29T18:05:53

````
box t in [0.3,1] cells 300 visited 4020 outside 365 H>0 2557 X large 277 open 0 smallest p width 0.0011
0.52s
box t in [0.3,1] cells 800 visited 3776 outside 363 H>0 2394 X large 259 open 0 smallest p width 0.0011
1.26s
box t in [0.105,0.12] cells 200 visited 23628 outside 0 H>0 17327 X large 12 open 0 smallest p width 0.00027
2.33s
box t in [0.105,0.12] cells 400 visited 13382 outside 0 H>0 9502 X large 12 open 0 smallest p width 0.00027
2.62s
box t in [0.0625,0.066] cells 400 visited 56932 outside 0 H>0 39526 X large 5 open 0 smallest p width 0.00014
11.15s
[1]   Done                    ( /usr/bin/time -f %Us timeout 100 $S box $a 2>&1 )
[3]   Done                    ( /usr/bin/time -f %Us timeout 100 $S box $a 2>&1 )
[4]   Done                    ( /usr/bin/time -f %Us timeout 100 $S box $a 2>&1 )
[5]-  Done                    ( /usr/bin/time -f %Us timeout 100 $S box $a 2>&1 )
[6]+  Done                    ( /usr/bin/time -f %Us timeout 100 $S box $a 2>&1 )
box t in [0.0625,0.066] cells 200 visited 144206 outside 0 H>0 102879 X large 4 open 0 smallest p width 6.9e-05
14.25s
[2]+  Done                    ( /usr/bin/time -f %Us timeout 100 $S box $a 2>&1 )
 18:05:53 up 28 days, 19:16,  4 users,  load average: 28.98, 25.47, 18.61
192
192
````

### TOOL CALL Bash  2026-12-29T18:06:04

````
command:
cd /WORK/PC-9013958/out; python3 - <<'E'
f='src/second.cpp';s=open(f).read()
a="const I R17{dn(r17),up(r17)}, PS=(pt(5)-R17)*pt(.5), PP=(pt(5)+R17)*pt(.5);"
assert a in s
s=s.replace(a,"""const I R17{dn(r17),up(r17)}, PP=(pt(5)+R17)*pt(.5);
#ifdef CUT85                                 // negative control: cutoff b=0.85, p*=0.7225/1.7225
const I PS{dn(7225.0/17225.0),up(7225.0/17225.0)};
#else
const I PS=(pt(5)-R17)*pt(.5);
#endif""")
s=s.replace("if(++cnt>2000000)","if(++cnt>200000)")
open(f,'w').write(s)
E
cat > src/run_second.sh <<'E'
#!/bin/sh
# Usage: sh run_second.sh BINARY LOGFILE   (9 processes, about 40 s of processor time). The slices share end points and cover 0<t<=1.
S=$1; O=$2; T=$(mktemp -d)
i=0
for a in "small 0.0625 64" "box 0.0625 0.066 400" "box 0.066 0.07 400" "box 0.07 0.075 400" "box 0.075 0.085 400" "box 0.085 0.1 400" "box 0.1 0.15 400" "box 0.15 0.3 400" "box 0.3 1.0 400"; do
 i=$((i+1)); ( $S $a > $T/$i; echo "  exit code $? of: second $a" >> $T/$i ) &
done
wait; cat $T/* > $O; rm -r $T
n=$(grep -c "exit code 0" $O); if [ "$n" = "$i" ]; then echo "SECOND PROGRAM: PASS ($n of $i slices closed)" >> $O; else echo "SECOND PROGRAM: FAIL" >> $O; exit 1; fi
E
g++ -O3 -Wall -ffp-contract=off -o ../bin/second src/second.cpp; g++ -O3 -DCUT85 -ffp-contract=off -o ../bin/second85 src/second.cpp; rm -f runs/second_*.log
(cd src; time timeout 115 sh run_second.sh ../../bin/second ../runs/second.log); cat runs/second.log
(timeout 60 ../bin/second85 box 0.15 0.3 200; echo "exit $?") | tee runs/second_control85.log
````

### TOOL RESULT  2026-12-29T18:06:38

````
real	0m11.187s
user	0m56.513s
sys	0m0.040s
small 0<t<=0.0625 cells 64 visited 318 open 0 lower bound of H/t^4 4.555e-05 smallest p width 6.9e-05
  exit code 0 of: second small 0.0625 64
box t in [0.0625,0.066] cells 400 visited 56932 outside 0 H>0 39526 X large 5 open 0 smallest p width 0.00014
  exit code 0 of: second box 0.0625 0.066 400
box t in [0.066,0.07] cells 400 visited 52228 outside 0 H>0 36983 X large 8 open 0 smallest p width 0.00014
  exit code 0 of: second box 0.066 0.07 400
box t in [0.07,0.075] cells 400 visited 43522 outside 1 H>0 30545 X large 5 open 0 smallest p width 0.00014
  exit code 0 of: second box 0.07 0.075 400
box t in [0.075,0.085] cells 400 visited 48396 outside 2 H>0 34031 X large 11 open 0 smallest p width 0.00014
  exit code 0 of: second box 0.075 0.085 400
box t in [0.085,0.1] cells 400 visited 37626 outside 0 H>0 26545 X large 15 open 0 smallest p width 0.00014
  exit code 0 of: second box 0.085 0.1 400
box t in [0.1,0.15] cells 400 visited 34528 outside 3 H>0 25881 X large 28 open 0 smallest p width 0.00027
  exit code 0 of: second box 0.1 0.15 400
box t in [0.15,0.3] cells 400 visited 11460 outside 4 H>0 8589 X large 42 open 0 smallest p width 0.00055
  exit code 0 of: second box 0.15 0.3 400
box t in [0.3,1] cells 400 visited 3900 outside 364 H>0 2478 X large 267 open 0 smallest p width 0.0011
  exit code 0 of: second box 0.3 1.0 400
SECOND PROGRAM: PASS (9 of 9 slices closed)
box t in [0.15,0.3] cells 200 visited 200001 outside 0 H>0 0 X large 0 open 150191 smallest p width 1
exit 1
````

### TOOL CALL Bash  2026-12-29T18:07:01

````
command:
cd /WORK/PC-9013958; sed -i 's/left85 = boxes(T1, p0, maxgen=6)\[0\]/left85 = boxes(T1, p0, maxgen=4)[0]/; s/open after 6 rounds/open after 4 rounds/' out/verify.py; (cd out; time timeout 300 python3 -I verify.py > check_output.txt; echo rc $?; tail -7 check_output.txt) &
UA="Mozilla/5.0 (compatible; generic-research-client)"
for u in "repos/DelicateNorman/helical-capstan-threshold/commits?per_page=3" "repos/DelicateNorman/helical-capstan-threshold/forks" ; do curl -s -m 20 -A "$UA" "https://api.github.com/$u" | grep -E '"(date|message|full_name)"' | head -8; done
curl -s -m 20 -A "$UA" "https://api.github.com/search/repositories?q=capstan+helix" | grep -E '"(full_name|total_count)"' | head
T=/TOOLS; sed -n 25,52p $T/list_issues.py; timeout 60 python3 -I $T/list_citing.py 1705.00427 --grep symmetry,Wirtinger,capstan 2>&1 | head -20
wait
````

### TOOL CALL WebSearch  2026-12-29T18:07:02

````
query:
optimal path rope on rough cylinder maximum tension ratio helix not optimal capstan free length geodesic threshold friction wrap angle

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:07:03

````
query:
helical capstan threshold helix globally optimal static tension ratio cylinder proof "capstan" variational "constant maximiser" github.io OR zenodo OR thesis 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:07:03

````
query:
Neumann problem period function monotone constant solution unique global minimizer mean constraint up to linear instability threshold subcritical supercritical bifurcation interval arithmetic proof doctoral thesis

mode:
standard
````

### TOOL RESULT  2026-12-29T18:07:30

````
[{"sha":"1424e70cde306760a4914bcffb563d5ba9812d46","node_id":"C_kwDOWmqQ7doAKDE0MjRlNzBjZGUzMDY3NjBhNDkxNGJjZmZiNTYzZDViYTk4MTJkNDY","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-29T17:00:00Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-29T17:00:00Z"},"message":"Clarify the geodesic comparison at fixed wrap and rise","tree":{"sha":"791b8f109769e8141e963c64567881dfe87df13b","url":"https://api.github.com/repos/DelicateNorman/helical-capstan-threshold/git/trees/791b8f109769e8141e963c64567881dfe87df13b"},"url":"https://api.github.com/repos/DelicateNorman/helical-capstan-threshold/git/commits/1424e70cde306760a4914bcffb563d5ba9812d46","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/helical-capstan-threshold/commits/1424e70cde306760a4914bcffb563d5ba9812d46","html_url":"https://github.com/DelicateNorman/helical-capstan-threshold/commit/1424e70cde306760a4914bcffb563d5ba9812d46","comments_url":"https://api.github.com/repos/DelicateNorman/helical-capstan-threshold/commits/1424e70cde306760a4914bcffb563d5ba9812d46/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"parents":[{"sha":"d8b5ac2c7bae8d46b5333f196fd97698cafb5a88","url":"https://api.github.com/repos/DelicateNorman/helical-capstan-threshold/commits/d8b5ac2c7bae8d46b5333f196fd97698cafb5a88","html_url":"https://github.com/DelicateNorman/helical-capstan-threshold/commit/d8b5ac2c7bae8d46b5333f196fd97698cafb5a88"}]},{"sha":"d8b5ac2c7bae8d46b5333f196fd97698cafb5a88","node_id":"C_kwDOWmqQ7doAKGQ4YjVhYzJjN2JhZThkNDZiNTMzM2YxOTZmZDk3Njk4Y2FmYjVhODg","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-26T20:56:57Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-26T20:56:57Z"},"message":"Research note, verifiable bounds and reproducibility checks","tree":{"sha":"8c1fc51084a8804d8d3
[... 5450 more characters cut ...]
````

### TOOL RESULT  2026-12-29T18:07:35

````
Web search results for query: "helical capstan threshold helix globally optimal static tension ratio cylinder proof "capstan" variational "constant maximiser" github.io OR zenodo OR thesis 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2012.13353"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/2012.13353"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2012.13353"},{"title":"What Is a Capstan? Definition, How It Works and Capstan Equation Calculator","url":"https://www.firgelliauto.com/blogs/mechanisms/capstan-form"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2012.13353v2"},{"title":"Lean4Physics: Comprehensive Reasoning Framework for College-level Physics in Lean4","url":"https://arxiv.org/pdf/2510.26094"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2012.13353"},{"title":"Capstan (gear) Mechanism: How It Works, Eytelwein's Formula, Diagram, Parts and Uses","url":"https://www.firgelliauto.com/en-de/blogs/mechanisms/capstan-gear"},{"title":"Load handling device and method for using the same","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10087055"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2012.13353v4"}]

I found no source that matches the specific claim: a proof of a globally optimal static tension ratio for a helical capstan, with a threshold helix and a "constant maximiser." None of the results were a 2026 thesis, Zenodo record, or github.io page on that topic.

The closest results are general capstan-equation papers:

- **Jayawardana's generalisation (arXiv 2012.13353):** This extends the capstan equation to non-circular geometries. It is based on a 2016 UCL PhD thesis, and it covers limiting-equilibrium friction for elastic bodies over non-circular obstacles. It does not address helices. Authors: Kavinda Jayawardana, Nick Ovenden is the later version of the same work.
- **Standard capstan relation:** Sources describe the basic limiting ratio as an exponential in friction and wrap angle. One calculator page gives it as T_high / T_tail = exp(mu theta), and it notes that the equality is a limiting case, not a rule that every wrapped rope develops the displayed high-side tension. That is the single-wrap, constant-friction setting, not the helical case you asked about.

To find the helical result, try searching for "helical wrap friction variational," "belt friction helix," or "capstan helix optimal" on arXiv or Google Scholar. You could also try the exact terms on Zenodo or in university repositories.


````

### TOOL RESULT  2026-12-29T18:07:35

````
Web search results for query: "optimal path rope on rough cylinder maximum tension ratio helix not optimal capstan free length geodesic threshold friction wrap angle"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2012.13353"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2012.13353v4"},{"title":"A Critical Study of Cottenden et al.'s An Analytical Model of the Motion of a Conformable Sheet Over a General Convex Surface in the Presence of Frictional Coupling","url":"https://arxiv.org/pdf/2101.07210"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2012.13353"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2012.13353v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2012.13353v3"},{"title":"Capstan equation","url":"https://en.wikipedia.com/wiki/Capstan_equation"},{"title":"Helical close packings of ideal ropes","url":"https://arxiv.org/pdf/physics/0101080"},{"title":"Capstan equation","url":"https://en.wikipedia.org/wiki/Capstan_equation"},{"title":"What Is a Capstan? Definition, How It Works and Capstan Equation Calculator","url":"https://www.firgelliauto.com/blogs/mechanisms/capstan-form"}]

The search returned background on the capstan equation but nothing on the optimal-path question itself: the geodesic or helix threshold, or whether a helix is optimal for maximum tension ratio. I'd run a narrower query on those terms if you need that.

- **Capstan equation basics:** The standard relation is Tmax = T0·exp(μθ), where μ is the friction coefficient and θ is the contact angle in radians. The force gain grows exponentially with the friction coefficient, the number of turns, and the contact angle. The cylinder's radius has no influence on the force gain.
- **Wrap geometry:** The equation applies to multiple windings around a cylinder and to fractions of a revolution.
- **Non-circular and angled wraps:** Extensions to non-circular surfaces exist. One cited study deals specifically with a rope wound around a cylinder at an angle. That is the closest hit to your helix question, but the snippet gives no optimality result.
- **Tension and curvature:** A 2020 arXiv paper on a rope over a rigid prism reports that increasing the curvature, the Poisson's ratio, or decreasing the thickness of the elastic body increases the frictional force.
- **Closely packed helices:** A separate physics paper on ideal ropes concerns packing geometry, not tension. It notes that the local curvature of the helix cannot be larger than 2/D under certain squeezing conditions. It is not about tension ratios.

Nothing retrieved establishes an optimal path, a geodesic threshold, or a helix-specific maximum tension ratio.


````

### TOOL RESULT  2026-12-29T18:07:38

````
Web search results for query: "Neumann problem period function monotone constant solution unique global minimizer mean constraint up to linear instability threshold subcritical supercritical bifurcation interval arithmetic proof doctoral thesis"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2005.02755v4"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2005.02755v3"},{"title":"Non-Archimedean Neumann problem: weak and strong solutions","url":"https://arxiv.org/pdf/2508.20548"},{"title":"Concentration breaking on two optimization problems","url":"https://arxiv.org/pdf/2303.07565"},{"title":"A general framework for nonlocal Neumann problems","url":"https://arxiv.org/pdf/2204.06793"},{"title":"Homogenization for nonlocal problems with smooth kernels","url":"https://arxiv.org/pdf/2005.12397"},{"title":"Neumann%E2%80%93Poincar%C3%A9 operator","url":"https://en.wikipedia.org/wiki/Neumann%E2%80%93Poincar%C3%A9_operator"},{"title":"Notes on unique continuation properties for Partial Differential Equations -- Introduction to the stability estimates for inverse problems","url":"https://arxiv.org/pdf/2305.04765"},{"title":"Robin and Neumann problems for the graph scalar curvature equation","url":"https://arxiv.org/pdf/2608.21085"},{"title":"A double-phase Neumann problem with $p=1$","url":"https://arxiv.org/pdf/2508.13772"}]

The search didn't turn up a doctoral thesis or paper that combines all of these elements (periodic Neumann problem, monotone constant solution, global minimizer under a mean constraint, linear instability threshold, sub/supercritical bifurcation, and interval-arithmetic proof). The results cover pieces of that topic:

- **Rigorous enclosure for Neumann BVPs:** Ramos, Nolasco and Gameiro give a method based on the Newton–Kantorovich theorem to rigorously enclose isolated zeros of two-point boundary value problems with Neumann conditions. It validates a previously computed numerical solution rather than computing the approximate solution itself. This is the closest match to the interval-arithmetic part of your query. (arxiv.org/abs/2005.02755)
- **Mean constraint and solvability:** For the Neumann problem, a necessary condition for a solution to exist comes from integrating the equation, and the classical treatment is in Wikipedia's Neumann–Poincaré entry. In the general theory, the Neumann problem admits a unique (up to constants) solution when the compatibility condition on the integrals of the data holds. This is relevant to the mean constraint in your query.
- **Uniqueness up to constants:** If u0 is a solution, then all solutions are given by u0 plus any constant, so a minimizer under a mean constraint is unique once the constant is fixed. (arxiv.org/pdf/2305.04765)
- **Minimizers under a mean constraint:** One paper shows that up to a constant factor, the minimizer is unique for a constrained problem on a connected Lipschitz domain, with the normalization the integral of the minimizer equal to 1. (arxiv.org/pdf/2303.07565)
- **Monotone or constant solutions with uniqueness:** A recent paper on Neumann problems for the graph scalar curvature equation uses a comparison and Hopf-lemma argument to show uniqueness modulo constants. (arxiv.org/pdf/2608.21085) I did not find anything there on periodic domains, bifurcation, or interval arithmetic.

Next steps: search for the thesis directly using specific terms such as "validated numerics bifurcation periodic Neumann" or "computer-assisted proof Neumann periodic bifurcation thesis". Also check the Ramos–Nolasco–Gameiro bibliography for related validated-numerics work.


````

### TOOL CALL Bash  2026-12-29T18:07:54

````
command:
cd /WORK/PC-9013958; cat > out/src/random_check.py <<'E'
"""Floating-point check of the final statement on random parameters. Shares no code with verify.py (adaptive scipy quadrature).
Run: python3 -I random_check.py     A test, not part of the proof."""
import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(7); PS = (5-17**.5)/2; worst = 9e9; n = 0; near = 9e9
def avg(f): return quad(f, 0, np.pi, epsabs=1e-13, epsrel=1e-13, limit=400)[0]/np.pi
for i in range(6000):
    t = [rng.uniform(.05, 1), rng.uniform(.9, .99999), 10**rng.uniform(-1.3, -.7)][i % 3]
    lo = max((1+t)/(3-t), PS-.02); p = lo+(1-lo)*rng.uniform(1e-6, 1)**[1, 3, 2][i % 3 if i % 2 else 0]
    V = lambda s: 3*p-1-p*t*t+2*(1-p)*s-s*s
    Z = avg(lambda y: (1-t*np.cos(y))/np.sqrt(V(t*np.cos(y)))); M = avg(lambda y: (p+t*np.cos(y))*(1-t*np.cos(y))/np.sqrt(V(t*np.cos(y))))/Z
    B2 = M*M/((1-p)*(p-t*t)); Phi = Z*Z*(2*B2-1)/(1+B2)
    if B2 >= (17**.5-1)/4:
        n += 1; q = (Phi-1)/t**4
        if q < worst: worst = q; arg = (p, t, B2**.5)
print('pairs with B >= b*: %d, smallest (A^2/A_lin^2-1)/t^4 = %.4f at p=%.5f t=%.5f b=%.4f (theorem: above 0.5)' % ((n, worst)+arg))
E
OMP_NUM_THREADS=1 timeout 110 python3 -I -W ignore out/src/random_check.py | tee out/runs/random_check.log; grep -n "Lemma\|Theorem" out/verify.py out/src/second.cpp | cut -c1-140
````

### TOOL RESULT  2026-12-29T18:07:59

````
pairs with B >= b*: 5650, smallest (A^2/A_lin^2-1)/t^4 = 2.4260 at p=0.99961 t=0.78622 b=54.9951 (theorem: above 0.5)
out/verify.py:119:    """Lower bound of Z on the box by monotonicity (Lemma 7 of proof.md). No quadrature error, V may vanish in the box."""
out/verify.py:130:    Lemma 6, or H>0 on it, or (3ps-1)X > 1+t^4/2 on it. Returns the number of open boxes, the number visited and statistic
out/verify.py:332:    say('CLAIM 4: %s  claims 1 to 3 and the enclosure tests hold, which with Lemma 6 gives A^2/A_lin(B)^2 > 1+t^4/2 when B
out/verify.py:336:    say('CLAIM 5: %s  claim 4 holds and a floating-point search finds no better path (optimality for all b >= b* is Theore
out/src/second.cpp:59:double Zlow(I p,I t){I a=pt(0),P=pt(p.b),tl=pt(t.a);int n=cell.size();      // Lemma 7
````

### TOOL CALL Bash  2026-12-29T18:09:29

````
command:
cd /WORK/PC-9013958/out; cat > proof.md <<'E'
# The helix is the unique best path up to its linear threshold for every b >= b*

## 0. Statement

For $A>0$ and $b>0$ let $\mathcal Q(A,b)$ be the set of real Lipschitz $q$ on $[0,1]$ with $|q'|\le A$ almost everywhere and $\int_0^1\sinh q\,dx=b$. Put

$$G_A[q]=\int_0^1\operatorname{sech}q\,\sqrt{1-q'^2/A^2}\,dx,\qquad g(z)=\frac1{\sqrt{1+z^2}},\qquad F(q)=\operatorname{sech}q=g(\sinh q),$$

$$b_*=\sqrt{\frac{\sqrt{17}-1}4},\qquad A_{\rm lin}(b)=\pi\sqrt{\frac{1+b^2}{2b^2-1}}\quad(b>1/\sqrt2).$$

The helix is the constant $q=\operatorname{arsinh}b$. It has $G_A=g(b)$.

**Theorem 1.** Let $b\ge b_*$ and $0<A\le A_{\rm lin}(b)$. Then $G_A[q]\le g(b)$ for every $q\in\mathcal Q(A,b)$, with equality only for the helix.

The case $A=A_{\rm lin}(b)$ is the question asked. The answer is yes, with $b=b_*$ included.

A *stationary path* is a $q\in\mathcal Q(A,b)$ for which a real $\lambda$ and a Lipschitz $P$ exist such that $(q,P)$ solves system (3) below with $P(0)=P(1)=0$. Lemma 2 shows that every maximiser is stationary.

**Theorem 2.** Let $b\ge b_*$ and let $q\in\mathcal Q(A,b)$ be a nonconstant stationary path. Let $m\ge1$ be its number of monotone arcs. Let $t\in(0,1)$ be the amplitude of an arc, defined in Lemma 5. Then
$$A^2>m^2\Big(1+\frac{t^4}2\Big)A_{\rm lin}(b)^2 .$$
So for $A\le A_{\rm lin}(b)$ the helix is the only stationary path. For $A>A_{\rm lin}(b)$ every nonconstant stationary path has $t^4<2(A^2/A_{\rm lin}(b)^2-1)$.

**Corollary 3.** For $b\ge b_*$ the global threshold $A_c(b)=\inf\{A:\max G_A>g(b)\}$ equals $A_{\rm lin}(b)$.

Zhang and Cui (the note cited in `sources.md`) proved $A_c(b)<A_{\rm lin}(b)$ for $0<b<b_*$, with $A_{\rm lin}=\infty$ for $b\le1/\sqrt2$. Together with that result, $A_c(b)=A_{\rm lin}(b)$ holds if and only if $b\ge b_*$.

**What is by hand and what is by computer.** Lemmas 1 to 8 are proved by hand. Lemmas 9 and 10 state one inequality in two real variables on an explicit region. They are proved by the interval program `verify.py` (claims 2 and 3), whose method is proved correct here. A second program, `src/second.cpp`, proves the same inequality with another quadrature.

**Credit.** The reduction in Lemmas 1 to 5, the Jensen step in Lemma 6 and the question whether the two-parameter inequality holds come from the note of Zhang and Cui. The proofs are written out here in full. New are the inequality of Proposition 6 with its $t^4$ margin, its proof, and so Theorems 1 and 2.

## 1. Reduction to two parameters

Let $J(u)=\sqrt{1-u^2}$ on $[-1,1]$. It is continuous and strictly concave.

**Lemma 1 (a maximiser exists).** For all $A,b>0$ the functional $G_A$ attains its maximum on $\mathcal Q(A,b)$.

*Proof.* Let $q_j$ be a maximising sequence and $u_j=q_j'/A$. The mean of $\sinh q_j$ is $b$, so $q_j$ takes the value $\operatorname{arsinh}b$ somewhere, and $|q_j-\operatorname{arsinh}b|\le A$. The $q_j$ are equicontinuous. Along a subsequence $q_j\to q$ uniformly and $u_j\to u$ weakly in $L^2$. From $q_j(x)-q_j(0)=A\int_0^xu_j$ we get $q'=Au$. The set $\{|u|\le1\}$ is convex and closed in $L^2$, hence weakly closed, so $|u|\le1$. Uniform convergence preserves the mean, so $q\in\mathcal Q(A,b)$. The map $v\mapsto\int F(q)J(v)$ is concave on $\{|v|\le1\}$ and continuous in $L^2$ (pass to almost everywhere convergent subsequences and use dominated convergence). So its superlevel sets are convex and closed, hence weakly closed, and the map is weakly upper semicontinuous. Since $0\le J\le1$ and $F(q_j)\to F(q)$ uniformly, $\limsup G_A[q_j]\le G_A[q]$. $\square$

**Lemma 2 (first order conditions).** Let $q$ be a maximiser and $u=q'/A$. Then there are $\lambda\in\mathbb R$ and a Lipschitz $P$ with $P(0)=P(1)=0$ such that, after a change of $u$ on a null set,
$$u=\frac{AP}{\sqrt{F(q)^2+A^2P^2}},\qquad q'=\mathcal H_P,\quad P'=-\mathcal H_q,\qquad \mathcal H(q,P)=\sqrt{F(q)^2+A^2P^2}-\lambda\sinh q. \tag{3}$$
In particular $|u|<1$, and $\mathcal H$ is constant along the path.

*Proof.* Let $v$ be measurable with $|v|\le1$, and put $u_\tau=(1-\tau)u+\tau v$ for $0\le\tau\le1$. Let $q_\tau(x)=c_\tau+A\int_0^xu_\tau$ with $c_\tau$ fixed by $\int\sinh q_\tau=b$. The left side is smooth in $(c,\tau)$ with $c$-derivative $\int\cosh q_\tau>0$, and it runs from $-\infty$ to $\infty$ in $c$. So $c_\tau$ exists, is unique and is continuously differentiable. The derivative $\dot q=\partial_\tau q_\tau|_{\tau=0}$ satisfies
$$\dot q(x)=\dot c+A\int_0^x(v-u),\qquad\int_0^1\cosh q\,\dot q\,dx=0. \tag{4}$$
Concavity gives $J(u_\tau)-J(u)\ge\tau(J(v)-J(u))$. Since $q$ is a maximiser and $q_\tau\in\mathcal Q(A,b)$,
$$0\ge\int(F(q_\tau)-F(q))J(u_\tau)+\tau\int F(q)(J(v)-J(u)).$$
Divide by $\tau$ and let $\tau\to0$. Here $J(u_\tau)\to J(u)$ pointwise with $0\le J\le1$, and $(F(q_\tau)-F(q))/\tau\to F'(q)\dot q$ uniformly. So
$$0\ge\int F'(q)J(u)\,\dot q+\int F(q)(J(v)-J(u)). \tag{5}$$
Put $\lambda=\int F'(q)J(u)\big/\int\cosh q$ and $P(x)=\int_x^1\big(F'(q)J(u)-\lambda\cosh q\big)$. Then $P$ is Lipschitz and $P(1)=P(0)=0$. By (4) we may subtract $\lambda\int\cosh q\,\dot q=0$ in (5). The first integral becomes $\int(-P')\dot q=\int P\,\dot q'=A\int P(v-u)$, because $P$ vanishes at both ends. So for every admissible $v$
$$\int_0^1\big[F(q)J(v)+APv-F(q)J(u)-APu\big]dx\le0. \tag{6}$$
For fixed $x$ the function $w\mapsto F(q)J(w)+APw$ is strictly concave on $[-1,1]$. Its unique maximiser is $w=AP/\sqrt{F(q)^2+A^2P^2}$. This is a continuous function of $x$, so it is admissible as $v$ in (6). The integrand in (6) is then nonnegative with integral at most zero, so it vanishes almost everywhere, and $u$ equals this $w$ almost everywhere. Now $q'=Au=A^2P/\sqrt{F^2+A^2P^2}=\mathcal H_P$. Since $J(u)=F/\sqrt{F^2+A^2P^2}$, also $P'=-F'J(u)+\lambda\cosh q=-\mathcal H_q$. The right sides are continuous, so $q$ and $P$ are $C^1$, and $\mathcal H$ is conserved. $\square$

**Lemma 3 (arcs).** Let $(q,P)$ be a nonconstant solution of (3) with $P(0)=P(1)=0$. Then the zeros of $P$ are $0,\frac1m,\dots,1$ for some $m\ge1$. On each arc between consecutive zeros $q$ is strictly monotone. Consecutive arcs are mirror images of each other. If $q$ is a maximiser, then $m=1$.

*Proof.* The vector field in (3) is smooth because $F>0$. If $P(x_0)=0$ and $P'(x_0)=0$, then $(q(x_0),0)$ is an equilibrium and the solution is constant by uniqueness. So for a nonconstant solution the zeros of $P$ are simple, and there are finitely many. The sign of $q'$ is the sign of $P$. The Hamiltonian is even in $P$. So $(q(2x_i-x),-P(2x_i-x))$ is again a solution, and at a zero $x_i$ of $P$ it has the same data as $(q,P)$. Hence $q(2x_i-x)=q(x)$ and $P(2x_i-x)=-P(x)$ whenever both points lie in $[0,1]$. For an interior zero $x_i$, reflect the shorter neighbouring arc in $x_i$. Its image lies inside the longer one, and its far end is a zero of $P$. The longer arc has no interior zero, so both arcs have equal length. All arcs therefore have length $1/m$.

Let $m\ge2$ and $Q(x)=q(x/m)$. All arcs carry the same distribution of $(q,|q'|)$, so $\int_0^1\sinh Q=\int_0^1\sinh q=b$. Moreover $|Q'|=|q'(x/m)|/m\le A$ and
$$G_A[Q]=\int_0^1F(q(\tfrac xm))\sqrt{1-\frac{q'(x/m)^2}{m^2A^2}}\,dx>\int_0^1F(q(\tfrac xm))\sqrt{1-\frac{q'(x/m)^2}{A^2}}\,dx=G_A[q].$$
The inequality is strict because $q'\ne0$ inside the arc. So $q$ is not a maximiser. $\square$

Consider one arc of a nonconstant stationary path, stretched to $[0,1]$. It solves (3) with $A$ replaced by $A_1=A/m$ in the following sense. If $\xi=mx$, then $dq/d\xi=q'/m$, and (7) below holds with $A/m$. After a reflection $x\mapsto1-x$ the arc is increasing. Let $a<d$ be its end values of $z=\sinh q$.

**Lemma 4 (order of the end slopes).** Let $b>0$. Then $0<a<d$. There are $\delta>0$ and $h>d$ such that $\mu(z):=\mathcal H+\lambda z=\delta(h-z)$ satisfies $\mu(a)=g(a)$, $\mu(d)=g(d)$ and $\mu>g$ on $(a,d)$.

*Proof.* By (3), $\mu(z)=\sqrt{F(q)^2+A^2P^2}$ on the path. This equals $g(z)$ at the ends, where $P=0$, and exceeds $g(z)$ inside. Each arc has mean slope $b$ by Lemma 3, so $d>0$. If $a<0$, then $0\in(a,d)$, and the affine $\mu$ satisfies $\mu(0)\le\max(g(a),g(d))<1=g(0)$, against $\mu>g$. If $a=0$, then $\mu(0)=1$ and $\mu(d)=g(d)<1$, so $\mu$ has slope $\lambda<0$. But $g(z)\ge1-z^2/2>1+\lambda z=\mu(z)$ for small $z>0$, a contradiction. So $a>0$. As $g$ is strictly decreasing on $(0,\infty)$, $\lambda=(g(d)-g(a))/(d-a)<0$. Put $\delta=-\lambda$. From $\mu(d)=g(d)>0$ we get $h>d$. $\square$

**Lemma 5 (two parameters).** Put $k=\frac{a+d}2$, $T=h-k$, $p=k/T$, $t=\frac{d-a}{2T}$. Then
$$0<t<1,\qquad\frac{1+t}{3-t}<p<1,\qquad T^{-2}=(1-p)(p-t^2). \tag{D0}$$
With $s=t\cos y$, $\langle\cdot\rangle$ the average over $y\in[0,\pi]$, and
$$V=3p-1-pt^2+2(1-p)s-s^2,\quad W=\frac{1-s}{\sqrt V},\quad Z=\langle W\rangle,\quad N=\langle(p+s)W\rangle,$$
one has $V>0$ on $[-t,t]$ and
$$\frac Am=\pi Z,\qquad b=T\,\frac NZ .$$

*Proof.* We have $T>d-k=(d-a)/2>0$, so $0<t<1$, and $k>0$ gives $p>0$. Points of the arc are $z=T(p+s)$ with $s\in[-t,t]$, and $\mu=\delta T(1-s)$. From $a>0$ we get $p>t>t^2$. Put $\varepsilon=T^{-2}$ and $C(s)=\varepsilon+(p+s)^2$. Then $(1+z^2)\mu^2=\delta^2T^4(1-s)^2C(s)$, and this equals $1$ at $s=\pm t$. Direct expansion gives
$$(1-t)^2C(t)-(1+t)^2C(-t)=4t\big[(1-p)(p-t^2)-\varepsilon\big],$$
so $\varepsilon=(1-p)(p-t^2)$. As $\varepsilon>0$ and $p>t^2$, we get $p<1$. With this $\varepsilon$, direct expansion gives
$$(1-s)^2C(s)-p(1-t^2)^2=(t^2-s^2)V(s).$$
At $s=t$ this shows $\delta^2T^4p(1-t^2)^2=1$. Hence $(1+z^2)\mu^2-1=\delta^2T^4(t^2-s^2)V(s)$. By Lemma 4 the left side is positive for $|s|<t$, so $V>0$ there. (`verify.py`, claim 1, checks these identities symbolically.)

On the increasing arc $AP=\sqrt{\mu^2-g^2}$. With $\xi=mx$,
$$\frac Am\,\frac{d\xi}{dz}=\frac{\mu g}{\sqrt{\mu^2-g^2}}=\frac\mu{\sqrt{(1+z^2)\mu^2-1}}, \tag{7}$$
because $dz/dx=\cosh q\;q'=g^{-1}A^2P/\mu$. Insert $dz=T\,ds$ to get
$$\frac Am\,d\xi=\frac{(1-s)\,ds}{\sqrt{(t^2-s^2)V(s)}}. \tag{8}$$
By continuity $V(\pm t)\ge0$. Direct expansion gives
$$V(t)-V(-t)=4(1-p)t>0,\qquad V(-t)=(1+t)\big(p(3-t)-(1+t)\big).$$
If $V(-t)=0$, then the right side of (8) is at least a positive constant times $ds/(s+t)$ near $s=-t$, and its integral diverges. That contradicts $\int d\xi=1$. So $V(-t)>0$, which is $p>\frac{1+t}{3-t}$. The concave function $V$ is positive at both ends, so $V>0$ on $[-t,t]$. The substitution $s=t\cos y$ in (8) gives $A/m=\int_0^\pi W\,dy=\pi Z$. In the same way $b=\int_0^1z\,d\xi=\langle T(p+s)W\rangle/Z=TN/Z$. $\square$

## 2. The two-parameter inequality

Write $\tau=t^2$, $E=(1-p)(p-\tau)$, $X=Z^2$, $n=N^2$, $p_*=\frac{5-\sqrt{17}}2$, $p_+=\frac{5+\sqrt{17}}2$. For $(p,t)$ in (D0) let $B=N/(Z\sqrt E)$ and
$$\Phi=Z^2\,\frac{2B^2-1}{1+B^2},\qquad c_2=\frac{B^2}{1+B^2}=\frac n{n+EX}.$$
Then $\Phi=X(3c_2-1)$. Since $b_*^2/(1+b_*^2)=p_*$, the condition $B\ge b_*$ is the same as $c_2\ge p_*$. In Lemma 5, $B=b$ and $\Phi=\dfrac{A^2}{m^2A_{\rm lin}(b)^2}$ when $b>1/\sqrt2$. Define
$$F_1=X(2n-EX)-(n+EX)=(n+EX)(\Phi-1),\qquad F_2=(1-p_*)n-p_*EX=(n+EX)(c_2-p_*),$$
$$\kappa(p)=\frac{3(p_+-p)}{2(3p-1)^2},\qquad H=F_1-\kappa\,\tau F_2-\tfrac12\tau^2(n+EX).$$
For $p\le1$ we have $\kappa(p)>0$. The function $\kappa$ is chosen so that the coefficients of $\tau^0$ and $\tau^1$ in the expansion of $H$ at $\tau=0$ vanish identically in $p$.

**Proposition 6.** If $(p,t)$ satisfies (D0) and $B\ge b_*$, then $\Phi>1+\dfrac{t^4}2$.

*Proof from Lemmas 9 and 10.* Let $\mathcal D$ be the set of $(p,t)$ that satisfy (D0) and
$$p\ge p_*+\tfrac12\tau-0.053\,\tau^2,\qquad(3p_*-1)X\le1+\tfrac12\tau^2. \tag{D1}$$
Lemmas 9 and 10 say that $H>0$ on $\mathcal D$. Suppose that $B\ge b_*$ and $\Phi\le1+\tau^2/2$. We show $(p,t)\in\mathcal D$.

First, $3c_2-1\ge3p_*-1>0$, so $(3p_*-1)X\le\Phi\le1+\tau^2/2$. Second, $1-s>0$ and $\langle1-s\rangle=1$. Jensen's inequality for the convex function $v^{-1/2}$ with the weight $1-s$ gives
$$Z\ge\langle(1-s)V\rangle^{-1/2}=\big(3p-1-\tfrac32\tau\big)^{-1/2}.$$
The value of the average follows from $\langle s\rangle=\langle s^3\rangle=0$ and $\langle s^2\rangle=\tau/2$. Hence
$$3p-1-\tfrac32\tau\ge\frac1X\ge\frac{3p_*-1}{1+\tau^2/2}\ge(3p_*-1)\big(1-\tfrac12\tau^2\big),$$
that is $p\ge p_*+\frac12\tau-\frac{3p_*-1}6\tau^2$. Here $3p_*-1=\frac{13-3\sqrt{17}}2<0.31535$, and $0.31535/6<0.0526<0.053$. So (D1) holds and $(p,t)\in\mathcal D$.

Therefore $H>0$. Since $F_2\ge0$ and $\kappa>0$,
$$(n+EX)(\Phi-1)=F_1=H+\kappa\tau F_2+\tfrac12\tau^2(n+EX)>\tfrac12\tau^2(n+EX).$$
As $n+EX>0$, this gives $\Phi>1+\tau^2/2$, a contradiction. $\square$

**Proof of Theorem 2.** By Lemma 5 one arc gives $(p,t)$ in (D0) with $B=b\ge b_*$ and $\Phi=A^2/(m^2A_{\rm lin}(b)^2)$. Apply Proposition 6. $\square$

**Proof of Theorem 1.** Let $q$ be a maximiser (Lemma 1). It is stationary (Lemma 2). If it were nonconstant, Theorem 2 would give $A>A_{\rm lin}(b)$. So every maximiser is constant, and the only constant in $\mathcal Q(A,b)$ is the helix. $\square$

**Proof of Corollary 3.** Theorem 1 gives $A_c\ge A_{\rm lin}$. Let $A>A_{\rm lin}(b)$ and take the slope $z=b+\epsilon\cos\pi x$, which is admissible for small $\epsilon$. In terms of $z$ the integrand is $(1+z^2)^{-1/2}\sqrt{1-z'^2/(A^2(1+z^2))}$. With $g''(b)=(2b^2-1)(1+b^2)^{-5/2}$, expansion to second order gives
$$G_A-g(b)=\frac{\epsilon^2}4(1+b^2)^{-3/2}\Big(\frac{2b^2-1}{1+b^2}-\frac{\pi^2}{A^2}\Big)+O(\epsilon^3),$$
which is positive for small $\epsilon\neq0$. So $A_c\le A_{\rm lin}$. $\square$

## 3. Tools for the computer part

**Lemma 7 (lower bound of $Z$ without quadrature error).** Let $[p_1,p_2]\times[t_1,t_2]\subset(0,1]\times(0,1]$, and let $(p,t)$ be a point of it that satisfies (D0). Divide $[0,\pi]$ into equal cells $Y_1,\dots,Y_M$, and let $\gamma_i$ be an upper bound of $\cos$ on $Y_i$. Let $s_i\ge\max(t_1\gamma_i,t_2\gamma_i)$. Put $V_i=3p_2-1-p_2t_1^2+2(1-p_2)s_i-s_i^2$. Then $Z(p,t)\ge\frac1M\sum_i\omega_i$, where $\omega_i=(1-s_i)V_i^{-1/2}$ if $V_i>0$ and $s_i<1$, and $\omega_i=0$ otherwise.

*Proof.* $W>0$, so $\omega_i=0$ is always allowed. Let $V_i>0$ and $s_i<1$, let $y\in Y_i$ and $s=t\cos y\le s_i$. Write $V(s,p,\tau)$ for the polynomial $V$. We have $\partial_pV=3-\tau-2s>0$ for $s<1$, $\tau\le1$, and $\partial_\tau V=-p<0$. So $V(s,p_2,t_1^2)\ge V(s,p,\tau)>0$, and hence $W(s,p,\tau)\ge W(s,p_2,t_1^2)$. The function $s'\mapsto V(s',p_2,t_1^2)$ is concave and positive at $s$ and at $s_i$, so it is positive between them. There
$$\partial_{s'}\frac{1-s'}{\sqrt V}=-\frac{p_2(1-t_1^2)+p_2(1-s')}{V^{3/2}}\le0 .$$
So $W(s,p_2,t_1^2)\ge(1-s_i)V_i^{-1/2}$. Average over the cells. $\square$

**Lemma 8 (midpoint rule).** Let $f$ be a $2\pi$-periodic even function that is analytic and bounded by $M_f$ on a strip $|\operatorname{Im}y|\le\eta$ (continuous up to its boundary, analytic inside). Let $y_j=(j+\frac12)\pi/n$ for $0\le j<n$. Then
$$\Big|\frac1\pi\int_0^\pi f\,dy-\frac1n\sum_{j=0}^{n-1}f(y_j)\Big|\le\frac{2M_f}{e^{2n\eta}-1}.$$

*Proof.* Let $f=\sum_ka_ke^{iky}$. Shifting the contour gives $|a_k|\le M_fe^{-|k|\eta}$. As $f$ is even, the sum over the $n$ nodes is the mean over the $2n$ equally spaced points $(j+\frac12)\pi/n$, $0\le j<2n$. That mean equals $\sum_l(-1)^la_{2nl}$, and $a_0$ is the integral. The error is at most $2\sum_{l\ge1}M_fe^{-2nl\eta}$. $\square$

*Use for a box.* Let $p\in[p_1,p_2]$ and $t\in[t_1,t_2]$, let $x=e^\eta>1$, $\gamma=(x+1/x)/2$ and $\rho=t_2\gamma$. On the strip $|\cos y|\le\cosh\eta=\gamma$ and $|s|\le\rho$. Put
$$v=3p_1-1-p_1t_2^2-2(1-p_1)\rho-\rho^2 .$$
The expression $3p-1-p\tau-2(1-p)\rho-\rho^2$ increases in $p$ and decreases in $\tau$, so $|V|\ge v$ on the strip for every $(p,t)$ of the box. When $v>0$, the branch of $V^{-1/2}$ that is positive for real $y$ is analytic on the strip. Differentiation under the average is allowed. With $r=v^{-1/2}$ the following bounds hold on the strip:

- $|W|\le(1+\rho)r$ and $|(p+s)W|\le(p_2+\rho)(1+\rho)r$.
- $|\partial_pW|=\frac12|1-s||V|^{-3/2}|3-\tau-2s|\le\frac12(1+\rho)r^3(3+t_2^2+2\rho)=:w_p$.
- $|\partial_tW|\le\frac12(1+\rho)r^3\cdot2\big(\gamma(1-p_1+\rho)+p_2t_2\big)+\gamma r=:w_t$, because $\partial_tV=2(\cos y\,(1-p-s)-pt)$.
- $|\partial_p((p+s)W)|\le(1+\rho)r+(p_2+\rho)w_p$ and $|\partial_t((p+s)W)|\le\gamma(1+\rho)r+(p_2+\rho)w_t$.

The program uses $n=64$. The choice of $x$ is heuristic, and every $x>1$ with $v>0$ gives a valid bound. The bound $v$ and the factor $2/(x^{128}-1)$ are computed with outward rounding. If $v$ is not certified positive (the program asks for $v>10^{-6}$ and $x^{128}>10^3$), the box is not closed by this route.

**Arithmetic.** An interval has double end points. Each sum, difference, product, reciprocal and square root is computed in IEEE 754 double precision, rounded to nearest, and then moved outward to the next double. So it contains the exact result. The numbers $\sqrt{17}$, $p_*$, $p_+$ and the cosines at the nodes are enclosed from 50-digit values.

## 4. The inequality H > 0

**Lemma 9 (small amplitudes).** For $0<t\le\frac1{16}$ and $p_*\le p\le1$ one has $H\ge0.0414\,t^4$.

*Proof.* Fix $p$ and set $R=3p-1\ge3p_*-1>0$. For complex $t$ with $|t|\le\rho$ and real $y$ we have $|V|\ge v=R-p\rho^2-2(1-p)\rho-\rho^2$. If $v>0$, then $Z$, $N$ and $H$ are analytic in $t$ on a neighbourhood of $|t|\le\rho$. They are even in $t$, because $t\mapsto-t$ corresponds to $y\mapsto\pi-y$. So $H=\sum_kh_k(p)\tau^k$ for $|\tau|\le\rho^2$.

*Coefficients.* Write $\sqrt R\,V^{-1/2}=\sum_mr_m(c)t^m$ with $c=\cos y$. Since $V=R+2(1-p)c\,t-(p+c^2)t^2$, the identity $V\,\partial_tV^{-1/2}=-\frac12(\partial_tV)V^{-1/2}$ gives $r_0=1$ and
$$mR\,r_m=-(2m-1)(1-p)\,c\,r_{m-1}+(m-1)(p+c^2)\,r_{m-2}.$$
The average of $c^{2j}$ is $\binom{2j}j4^{-j}$, and odd powers average to zero. This gives the coefficients of $\sqrt RZ$ and $\sqrt RN$, and those of $X$, $n$, $H$ by multiplication of series. All are polynomials in $p$ and $1/R$. The first ones are
$$\sqrt RZ=1+\frac{3p(p+1)}{4R^2}\tau+\dots,\qquad\sqrt RN=p+\frac{p(3p^2-9p+4)}{4R^2}\tau+\dots$$
At $\tau=0$ we have $X=1/R$, $n=p^2/R$ and $EX=p(1-p)/R$. So $n+EX=p/R$, $\Phi=1$ and $h_0=0$. The $\tau$-coefficient of $F_1$ is $-\dfrac{3p(p^2-5p+2)}{2R^3}$. The value of $F_2$ at $\tau=0$ is $p(p-p_*)/R$. As $p^2-5p+2=(p-p_*)(p-p_+)$, the choice of $\kappa$ gives $h_1=0$. The program verifies $h_0=h_1=0$ symbolically (claim 1).

*Tail.* On $|t|=\rho$ put $\bar X=(1+\rho)^2/v$, $\bar n=(p+\rho)^2\bar X$ and $\bar E=(1-p)(p+\rho^2)$. Then $|X|\le\bar X$, $|n|\le\bar n$, $|E|\le\bar E$, and
$$|H|\le S:=\bar X(2\bar n+\bar E\bar X)+\bar n+\bar E\bar X+\kappa\rho^2\big((1-p_*)\bar n+p_*\bar E\bar X\big)+\tfrac12\rho^4(\bar n+\bar E\bar X).$$
Cauchy's estimate gives $|h_k|\le S\rho^{-2k}$. With $\theta=\tau/\rho^2<1$,
$$\Big|\sum_{k>12}h_k\tau^{k-2}\Big|\le S\rho^{-4}\,\frac{\theta^{11}}{1-\theta}.$$
On a $p$-interval the program takes the end point that makes each factor largest (lower end for $v$, $1-p$ and $\kappa$, upper end for $p+\rho$ and $p+\rho^2$). It covers $[p_*,1]$ by 4000 intervals. On each it bounds $h_2+\sum_{k=3}^{12}h_k\tau^{k-2}$ from below for $\tau\in[0,\frac1{256}]$ and subtracts the tail bound. The smallest result exceeds $0.0414$ (claim 2). For comparison, $h_2(1)=11/256=0.04296875$. $\square$

**Lemma 10 (all other amplitudes).** $H>0$ at every point of $\mathcal D$ with $\frac1{16}\le t<1$.

*Proof.* Since $\frac12\tau-0.053\tau^2\ge0$ for $\tau\le1$, these points lie in $[p_*,1]\times[\frac1{16},1]$. The program covers this rectangle by closed boxes $[p_1,p_2]\times[t_1,t_2]$. Each box is closed for one of three reasons.

1. *Outside.* $p_2<p_*+\frac12t_1^2-0.053\,t_1^4$ or $p_2(3-t_1)<1+t_1$. The function $\frac12\tau-0.053\tau^2$ increases on $[0,1]$, and $(1+t)/(3-t)$ increases in $t$. So no point of the box is in $\mathcal D$.
2. *$H>0$.* On the box $v>0$, so $H$ is continuously differentiable there. With $(p_0,t_0)$ a point of the box, the mean value theorem gives
$$H(p,t)\in H(p_0,t_0)+\partial_pH(\text{box})\,(p-p_0)+\partial_tH(\text{box})\,(t-t_0).$$
The three enclosures come from Lemma 8, with the derivatives of $H$ obtained by the product and quotient rules. The lower end is positive.
3. *$X$ large.* The bound $\zeta$ of Lemma 7 with 256 cells satisfies $(3p_*-1)\zeta^2>1+\frac12t_2^4$. Then every point of the box that satisfies (D0) violates the second condition in (D1).

A box that is not closed is cut into four. The program ends with no open box after visiting 111220 boxes (claim 3). $\square$

**Second proof of Lemmas 9 and 10.** The program `src/second.cpp` shares no code with `verify.py`. It encloses each average cell by cell. On a cell of length $\ell$ with midpoint $y_i$ it uses $\frac1\ell\int f=f(y_i)+\frac{\ell^2}{24}f''(\xi)$, with $f''$ enclosed over the whole cell. The derivatives in $p$ and $t$ are enclosed by their ranges over the cells. For $0<t\le\frac1{16}$ it uses Taylor's formula in $t$ with the coefficients up to order 9 at $t=0$ (exact with 12 midpoint nodes, because the order $m$ term is a trigonometric polynomial of degree at most $m$) and the order 10 coefficient enclosed over $t\in[0,\frac1{16}]$. It closes every box (`runs/second.log`). It uses the same functions $H$, the same region $\mathcal D$ and Lemma 7, so it is a check of the computation and not of Lemmas 1 to 6.

## 5. Remarks

- *Where the cutoff enters.* $H$ is built from $p_*$, and $h_1=0$ holds only for this value. With the cutoff $b=0.85$ instead of $b_*$ the statement of Proposition 6 is false. Claim 6 certifies grid points with $B>0.85$ and $\Phi<1$. This agrees with the example at $b=0.85$ in the note of Zhang and Cui.
- *The constant.* The constant $\frac12$ in Proposition 6 is not optimal. It is limited by the choice of $H$. In a floating-point sample of 5650 pairs with $B\ge b_*$ (`src/random_check.py`) the smallest value of $(\Phi-1)/t^4$ was about $2.43$.
- *What is not covered.* The theorem concerns the functional and the class $\mathcal Q(A,b)$ of the question. Nothing is claimed about the exact value of $A_c(b)$ for $b<b_*$.
E
grep -n ';' proof.md | head; python3 - <<'E'
from mpmath import *
print((13-3*sqrt(17))/2,(13-3*sqrt(17))/12)
E
````

### TOOL RESULT  2026-12-29T18:09:29

````
82:because $dz/dx=\cosh q\;q'=g^{-1}A^2P/\mu$. Insert $dz=T\,ds$ to get
0.31534156157351 0.0525569269289183
````

### TOOL CALL Bash  2026-12-29T18:10:17

````
command:
cd /WORK/PC-9013958/out; python3 - <<'E'
s=open('proof.md').read()
s=s.replace(r"$dz/dx=\cosh q\;q'=g^{-1}A^2P/\mu$",r"$dz/dx=q'\cosh q=g^{-1}A^2P/\mu$")
a="It solves (3) with $A$ replaced by $A_1=A/m$ in the following sense. If $\\xi=mx$, then $dq/d\\xi=q'/m$, and (7) below holds with $A/m$. After"
assert a in s
s=s.replace(a,"Its variable is $\\xi=mx$ (up to a shift), so $d\\xi=m\\,dx$. After")
s=s.replace("With $\\xi=mx$,\n$$\\frac Am","With $d\\xi=m\\,dx$,\n$$\\frac Am")
open('proof.md','w').write(s)
import json
E
cat > README.md <<'E'
# The helix stays the best static path up to its linear threshold for every b >= b*

**Result.** Yes. For every $b\ge b_*=\sqrt{(\sqrt{17}-1)/4}$ and every $A\le A_{\rm lin}(b)=\pi\sqrt{(1+b^2)/(2b^2-1)}$, every admissible path satisfies $G_A[q]\le1/\sqrt{1+b^2}$, with equality only for the helix. This includes $b=b_*$, $A=A_{\rm lin}(b)$ and paths of any amplitude.

A stronger statement is proved. For $b\ge b_*$ a nonconstant stationary path of amplitude parameter $t\in(0,1)$ can exist only when $A^2>(1+t^4/2)\,A_{\rm lin}(b)^2$. So up to the threshold the helix is even the only stationary path.

**Method.** Every nonconstant stationary path is described by two numbers $(p,t)$. The question becomes one inequality in these two variables. A combination $H$ of the threshold condition and the cutoff condition has no terms of order $t^0$ and $t^2$. Interval arithmetic with proved error bounds shows $H>0$ on the whole region: a Taylor expansion with a Cauchy tail for $t\le1/16$ and 111220 boxes for $1/16\le t<1$. The proof is computer-assisted.

## Claims

1. The exact identities behind the reduction to $(p,t)$ hold. (The reduction itself is Lemmas 1 to 5 of `proof.md`.)
2. $H\ge0.0414\,t^4$ for $0<t\le1/16$ and $p_*\le p\le1$, where $p_*=(5-\sqrt{17})/2$.
3. $H>0$ on the rest of the region, $1/16\le t<1$.
4. If a nonconstant orbit has mean slope $B\ge b_*$, then its $A$ satisfies $A^2/A_{\rm lin}(B)^2>1+t^4/2$.
5. Theorem 1: the helix is the unique maximiser for all $b\ge b_*$ and $A\le A_{\rm lin}(b)$.
6. Negative control: with the cutoff $0.85$ in place of $b_*$ the inequality of claim 4 is false (certified orbits) and the cover fails.

Claims 2, 3 and 6 are proved by the program. Claim 1 is a symbolic check. Claims 4 and 5 rest on the written proof together with claims 1 to 3. For claim 5 the program adds only a floating-point search for a better path, which finds none.

## Reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, about 20 to 40 seconds on one core). The expected output is `check_output.txt`.

Second proof of claims 2 and 3, in C++ with a different quadrature (about one minute of processor time):

    g++ -O3 -ffp-contract=off -o second src/second.cpp
    sh src/run_second.sh ./second second.log

The recorded log is `runs/second.log`. `runs/second_control85.log` is the same program built with `-DCUT85` (wrong cutoff), which leaves boxes open as it should. `src/random_check.py` tests the final inequality in floating point on random parameters.

## Closest earlier result

X. Zhang and Z. Cui, "When can a rope outperform a helix?" (commit 1424e70c of github.com/DelicateNorman/helical-capstan-threshold), the note that poses the question. It proves optimality for all $b$ at $A\le\pi/\sqrt2$, optimality up to $A_{\rm lin}$ for all sufficiently large $b$ without an explicit bound, and failure before $A_{\rm lin}$ for every $b<b_*$. It also gives the reduction to $(p,t)$ and names the two-parameter inequality as a possible stronger conjecture. New here is the proof of that inequality, with a margin, and so the whole range $b\ge b_*$. With their result for $b<b_*$, the two thresholds coincide exactly for $b\ge b_*$.

A. Konyukhov (doi 10.1002/zamm.201300129) states that the curve of maximum tension on a rough orthotropic surface is a geodesic. Only the abstract was read here. According to the note above, that argument compares angles at fixed curvature and line element, which is a different comparison. The note's paths that beat the helix for $b<b_*$ show that it cannot settle the question here.

## What stays open

Nothing of the stated question. Not treated: the exact global threshold for $b<b_*$, and a proof of the two-parameter inequality without a computer.
E
python3 - <<'E'
s=open('sources.md').read()
s=s.replace("""Not read: Konyukhov, doi:10.1002/zamm.201300129, and Konyukhov and Shala, doi:10.1002/nme.6861 (publisher access refused).
""","""Full text not read: Konyukhov, doi:10.1002/zamm.201300129 (publisher access refused, abstract only, see below).
""").replace(' This replaces the "not read" entry above for this paper.','')
s+="""
Final search (2026-12-29, about 18:10 UTC):

- Repository of Zhang and Cui, https://github.com/DelicateNorman/helical-capstan-threshold. Its newest commit is still 1424e70c, and it has no forks.
- Public issue search for this problem: no other submission.
- Papers citing arXiv:1705.00427 (titles only, 9 papers), and three web searches (optimal rope path on a cylinder, helix threshold with personal pages, Zenodo and theses, general theorem on constant maximisers up to the linear threshold). Nothing on this question was found.
"""
open('sources.md','w').write(s)
l=open('log.md').read()
import subprocess
now=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip()
l+="""- 2026-12-29 17:55. Scan of a combined function (threshold condition minus a multiple of the cutoff condition). It is positive on the whole region, so one inequality is enough.
- 2026-12-29 18:00. New checker with a midpoint rule and a proved strip error bound. All boxes close in seconds. The margin was raised to t^4/2.
- 2026-12-29 18:00. Audit: the lower bound of Z used cells where V>0 was not certain. Such cells now contribute zero. All boxes still close.
- 2026-12-29 18:05. Second program in C++ with cell-by-cell quadrature. A first run with splitting in both directions was too slow for small amplitudes. Splitting along the dominant direction closes everything in about one minute of processor time.
- 2026-12-29 18:07. Control with the cutoff 0.85: both programs leave boxes open, and orbits that violate the inequality are certified.
- 2026-12-29 18:10. Random floating-point test of the final inequality with other code: 5650 pairs, no violation.
- 2026-12-29 18:10. Search for newer work repeated. Nothing found.
- %s. Proof written in full, deliverables finished.
"""%now
open('log.md','w').write(l)
import json
r=dict([setup field],claim="full solution",
title="Yes: for every b >= b* the helix is the unique best path up to and including A_lin(b)",
open_part="The whole question: whether the helix is globally optimal up to its linear stability threshold for every b >= b*. The posing note proves this only for all sufficiently large b, without an explicit bound.",
builds_on="None",
result=r"The answer is yes. For every $b\ge b_*=\sqrt{(\sqrt{17}-1)/4}$ and every $A\le A_{lin}(b)=\pi\sqrt{(1+b^2)/(2b^2-1)}$, every admissible $q$ satisfies $G_A[q]\le 1/\sqrt{1+b^2}$, with equality only for the helix. The case $A=A_{lin}(b)$ is the stated question, and $b=b_*$ is included. A stronger statement is proved: for $b\ge b_*$ a nonconstant stationary path with amplitude parameter $t\in(0,1)$ exists only if $A^2>(1+t^4/2)A_{lin}(b)^2$, so up to the threshold the helix is the only stationary path. The proof reduces stationary paths to two parameters $(p,t)$, as in the posing note, and then proves one explicit inequality $H>0$ in these two variables. For $t\le 1/16$ this uses a Taylor expansion with a Cauchy tail bound and gives $H\ge 0.0414t^4$. For $1/16\le t<1$ it uses a cover by 111220 boxes in outward rounded interval arithmetic with a proved quadrature error bound. Together with the posing note's result for $b<b_*$, the global and the linear threshold coincide exactly when $b\ge b_*$.",
checker_note="verify.py proves the two-variable inequality in outward rounded interval arithmetic, checks the identities of the reduction symbolically, and runs a negative control at cutoff 0.85 that fails as it must. A second program in C++ with a different quadrature closes the same region.",
sources=["X. Zhang and Z. Cui, When can a rope outperform a helix?, https://github.com/DelicateNorman/helical-capstan-threshold (commit 1424e70c), the question, the reduction to two parameters, the Jensen step and the partial results",
"A. Konyukhov and S. Shala, doi:10.1002/nme.6861, open copy https://publikationen.bibliothek.kit.edu/1000140704/135308034, force ratio for a prescribed path (Theorem 1, Eqs. (7)-(11), Remarks 1-4)",
"A. Konyukhov, doi:10.1002/zamm.201300129, abstract only, the claim that the curve of maximum tension is geodesic",
"arXiv:2012.13353, https://arxiv.org/abs/2012.13353, word searches, no path optimisation found",
"arXiv:2205.04348, https://arxiv.org/abs/2205.04348, word search only, credit to Maddocks and Keller for arbitrary surfaces",
"arXiv:2604.06962, https://arxiv.org/abs/2604.06962, word search only, no optimal path found",
"M. Ghisi, M. Gobbino and G. Rovellini, arXiv:1705.00427, https://arxiv.org/abs/1705.00427, abstract and headings only, a related symmetry question for a different functional"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1, gcc 11.4.0",
notes=["Method: reduction of stationary paths to two endpoint parameters, then a computer-assisted proof of one inequality in two variables",
"Hypotheses: exactly those of the question (real Lipschitz q, |q'| <= A almost everywhere, mean of sinh q equal to b), for all b >= b* and all A <= A_lin(b)",
"The proof is computer-assisted. Lemmas 1 to 8 are by hand, Lemmas 9 and 10 use interval arithmetic in IEEE double precision",
"Closest earlier result: the posing note of Zhang and Cui, which has optimality for all sufficiently large b (not explicit), failure for b < b*, the reduction, and the two-parameter inequality as a possible stronger conjecture",
"New: the proof of that inequality with the margin t^4/2, so the whole range b >= b* and uniqueness among stationary paths",
"Konyukhov's published geodesic claim concerns a different comparison according to the posing note. His full text was not read here",
"Not treated: the exact global threshold for b < b*. The constant 1/2 in the margin is not optimal"],
[setup field])
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
print(len(r['title']))
E
grep -n "5650\|random" runs/random_check.log; diff <(cd /tmp && grep -c . /dev/null) /dev/null >/dev/null; (timeout 200 python3 -I verify.py > check_output.txt; echo rc $?); grep -n "boxes visited\|CLAIM\|ALL" check_output.txt | cut -c1-120
grep -n ';' README.md proof.md log.md sources.md summary.json | head; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|user" -r . | head; rm -rf __pycache__; ls -R . ; du -sh .
````

### TOOL RESULT  2026-12-29T18:10:37

````
85
1:pairs with B >= b*: 5650, smallest (A^2/A_lin^2-1)/t^4 = 2.4260 at p=0.99961 t=0.78622 b=54.9951 (theorem: above 0.5)
rc 0
12:CLAIM 1: PASS  exact identities of the reduction to (p,t) hold (the reduction itself is proved in proof.md)
14:CLAIM 2: PASS  H >= 0.0414 t^4 for 0 < t <= 1/16 and p* <= p <= 1
15:  boxes visited 111220, open 0, closed as {'outside': 1493, 'H': 82525, 'X': 421}
16:CLAIM 3: PASS  for 1/16 <= t <= 1 every box of the domain has H > 0 or (3p*-1)Z^2 > 1+t^4/2
18:CLAIM 4: PASS  claims 1 to 3 and the enclosure tests hold, which with Lemma 6 gives A^2/A_lin(B)^2 > 1+t^4/2 when B >
20:CLAIM 5: PASS  claim 4 holds and a floating-point search finds no better path (optimality for all b >= b* is Theorem 
23:CLAIM 6: PASS  negative control: with the cutoff 0.85 in place of b* the inequality of claim 4 is false and the cover
24:ALL CLAIMS PASS
grep: ./__pycache__/verify.cpython-312.pyc: binary file matches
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
random_check.log
second.log
second_control85.log

./src:
random_check.py
run_second.sh
second.cpp
112K	.
````

### TOOL CALL Bash  2026-12-29T18:10:45

````
command:
cd /WORK/PC-9013958; sed -i 's/which with Lemma 6 gives/which with Proposition 6 gives/; s/    Lemma 6, or H>0 on it/    Proposition 6, or H>0 on it/' out/verify.py
sed -i 's/(titles only, 9 papers)/(9 papers, filtered by the words symmetry, Wirtinger and capstan, 3 titles read)/' out/sources.md
ls -l --time-sort=yes -t --time-style=+%H:%M:%S scripts/scan2.py scripts/scan4.py scripts/g2.py notes.md out/runs/* out/src/* out/proof.md out/summary.json bin/* 2>/dev/null || stat -c '%y %n' scripts/scan2.py scripts/scan4.py scripts/g2.py notes.md out/runs/* out/src/* out/proof.md out/summary.json bin/* | cut -c12-19,36- | sort
T=/TOOLS; python3 -I $T/list_issues.py PC-9013958 | tail -3; python3 -I $T/list_issues.py --comments 13958 | cut -c1-300 | tail -8; date -u
````

### TOOL CALL Bash  2026-12-29T18:10:47

````
command:
cd /WORK/PC-9013958/out; (time timeout 200 python3 -I verify.py > check_output.txt; echo rc $?) 2>&1 | grep -E "rc|real"; grep -c PASS check_output.txt; grep -n "0\.6\*\|np.clip\|1e-6\|1e3\|1e100\|0\.8\*rmax\|0\.0414\|rat(53" verify.py | cut -c1-150
````

### TOOL RESULT  2026-12-29T18:10:47

````
17:54:52 scripts/scan2.py
17:58:13 scripts/scan4.py
17:58:48 notes.md
18:05:21 scripts/g2.py
18:06:04 out/src/run_second.sh
18:06:04 out/src/second.cpp
18:06:05 bin/second
18:06:06 bin/second85
18:06:17 out/runs/second.log
18:06:38 out/runs/second_control85.log
18:07:54 out/src/random_check.py
18:07:59 out/runs/random_check.log
18:10:17 out/proof.md
18:10:17 out/summary.json
0 issue(s) name PC-9013958
Schuture, 2026-12-29T17:04:33Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on

1 comment(s) on #13958
Tue Dec 29 18:10:47 UTC 2026
````

### TOOL RESULT  2026-12-29T18:11:07

````
real	0m19.869s
rc 0
7
59:    ga = np.where(rmax > th, 1+0.6*(rmax/np.maximum(th, 1e-3)-1), 1.0)      # any choice of x>1 is legitimate
60:    x = np.clip(ga+np.sqrt(np.maximum(ga*ga-1, 0)), 1.0+1e-9, 50.0)
65:    for _ in range(int(np.log2(2*NN))): y = I(np.minimum(y.a*1.0, 1e100), np.maximum(y.b, 1.0)); y = I(np.maximum(1.0, dn(y.a*y.a)), up(y.b*y.b))
67:    ok = (vm > 1e-6) & (y.a > 1e3)
89:    vm = np.where(vm > 1e-6, vm, 1.0); r = I(vm).inv().sqrt().b; R = I(rho); G_ = I(g); r_ = I(r); P = I(p.b); Tm = I(t.b)
139:        t2 = tl.sq(); out = (p.b < (ps+0.5*t2-rat(53, 1000)*t2.sq()).a) | ((I(p.b)*(3.0-tl)).b < (1.0+tl).a)
144:        pm = I(np.clip((p.a+p.b)/2, p.a, p.b)); tm = I(np.clip((t.a+t.b)/2, t.a, t.b))
207:    rmax = ((-q.a+np.sqrt(q.a**2+(1+pl.a)*R.a))/(1+pl.a)); rho = 0.8*rmax; r = I(rho)      # any rho with vm>0 is legitimate
276:    pts += [(1.0, 0.5), (1.0, 0.97), (float(PSTAR.b), 1e-6), (float(PSTAR.b), 0.0625)]
303:            return -(R/w).mean()+1e3*(pen**2).mean(), -(C@dz+Sn@du/A)/400
322:    res[2] = low >= 0.0414
324:    say('CLAIM 2: %s  H >= 0.0414 t^4 for 0 < t <= 1/16 and p* <= p <= 1' % ('PASS' if res[2] else 'FAIL'))
335:    res[5] = res[4] and gain < 1e-10 and ctrl > 1e-6
````

### TOOL CALL Bash  2026-12-29T18:11:20

````
command:
cd /WORK/PC-9013958; python3 - <<'E'
s=open('out/log.md').read()
i=s.index("- 2026-12-29 17:55."); 
s=s[:i]+"""- 2026-12-29 17:54. Scan of a combined function (threshold condition minus a multiple of the cutoff condition). It is positive on the whole region, so one inequality is enough.
- 2026-12-29 17:58 (times from here to the next dated entry are bounded by file times). New checker with a midpoint rule and a proved strip error bound. All boxes close in seconds. The margin was raised to t^4/2.
- 2026-12-29, between 17:58 and 18:05. Audit: the lower bound of Z used cells where V>0 was not certain. Such cells now contribute zero. All boxes still close.
- 2026-12-29, between 17:58 and 18:05. Second program in C++ with cell-by-cell quadrature. The first runs, which split every box in both directions, timed out for small amplitudes. Splitting along the dominant direction fixed this.
- 2026-12-29 18:06. The second program closes all 9 slices in about one minute of processor time. Its control with the cutoff 0.85 leaves boxes open, as it should.
- 2026-12-29, between 18:06 and 18:07. Search for newer work repeated. Nothing found.
- 2026-12-29 18:07. Random floating-point test of the final inequality with other code: 5650 pairs, no violation.
- 2026-12-29 18:10. Proof written in full. Public issue search repeated: no other submission. Final run of the checker: all claims pass.
"""
open('out/log.md','w').write(s)
s=open('out/sources.md').read().replace("Final search (2026-12-29, about 18:10 UTC)","Final search (2026-12-29, shortly after 18:06 UTC, public issues again at 18:10)")
open('out/sources.md','w').write(s)
import json;json.load(open('out/summary.json'))
E
cat >> notes.md <<'E'
## Checklist (18:12)
- Direction of bounds: only stored decimals are 0.053 (need upper bound of (3p*-1)/6=0.052557, ok), 0.0414 (<0.041502), 1e-6/1e3 thresholds (safety only), C++ 2.3e-16 (>2^-52) and cos pads 4e-15. S, vm, alias use .b/.a as required, w from vm.a.
- Printed: H>=0.0414 tested exactly. 111220 boxes. 2.43 labelled as floating sample.
- PASS wording: claims 4,5 name the written proof.
- Ends: t->0 (h2(1)=11/256>0), p=1, t=1 corner by X test, b=b* included, b->inf is p->1.
- Model: G_A, class Q(A,b) same as question. Multi-arc covered (Lemma 3). a<=0 excluded by b>0 (Lemma 4).
- Claim type: full solution. Closest earlier named (Zhang-Cui note, Konyukhov).
E
grep -n ';' out/*.md out/summary.json | head -3; ls out
````

### TOOL RESULT  2026-12-29T18:11:20

````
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

## ASSISTANT  2026-12-29T18:11:21

Done.

## USER  2026-12-29T18:23:41

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T18:23:43

````
command:
cd /WORK/PC-9013958; date -u; wc notes_review.md; cat notes_review.md; ls -lt . out | head -30
````

### TOOL RESULT  2026-12-29T18:23:43

````
Tue Dec 29 18:23:43 UTC 2026
   89  1738 10088 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, "When can a rope outperform a helix?" (github.com/DelicateNorman/helical-capstan-threshold, commit 1424e70c): optimality up to A_lin only for all sufficiently large b (no explicit bound), failure for b < b*, and the two-parameter inequality stated as a "stronger conjecture"
[setup line removed]

Review session 2026-12-29, 18:11 to about 18:24 UTC.

## Does it settle the whole question?

Question (input/problem.json), part by part.

1. "Admit every real Lipschitz q on [0,1] with |q'| <= A a.e. and int sinh q = b", functional G_A[q] = int sech(q) sqrt(1 - q'^2/A^2).
   Same class Q(A,b) and same functional in proof.md section 0. No added hypothesis. Settled.
2. "for every b >= b*". Theorem 1 covers every b >= b*, with b = b* included and no upper limit. Not narrowed. Settled.
3. "the helix remains globally optimal up to its linear stability threshold". Theorem 1 covers every 0 < A <= A_lin(b), with uniqueness. Settled.
4. "Equivalently, at A = A_lin(b) is G_A[q] <= 1/sqrt(1+b^2) for every admissible q?" This is the case A = A_lin(b) of Theorem 1. Settled, answer yes.

No part is missing or narrowed. "Full solution" is the right claim type. The proof is computer-assisted and the text says so.

## What I checked and how

### Statement
Same model, same quantity, same conventions as the proposal. b* = 0.88361553, p* = 0.43844719, b*^2/(1+b*^2) = p* (my code, difference 0).

### Proof, line by line (proof.md)
- Lemma 1 (existence): weak compactness and concavity argument is complete.
- Lemma 2 (first-order conditions): I redid the computation. P(0) = 0 follows from the choice of lambda. The pointwise maximiser w = AP/sqrt(F^2+A^2P^2) and both Hamilton equations are right. The variational inequality handles |u| = 1, so no saturation case is lost.
- Lemma 3 (arcs, m = 1 for a maximiser): reflection argument and the stretching inequality are right. Mean is preserved.
- Lemma 4 (0 < a < d): right, including the case a = 0.
- Lemma 5: I expanded all identities with my own sympy code (ref/own.py): endpoint identity, orbit factorisation, V(-t), and the derivative of W in s. All zero. I rederived (7), (8), A/m = pi Z and b = TN/Z by hand.
- Proposition 6: the algebra (Phi = X(3c2-1), F1, F2, Jensen with weight 1-s, the bound p >= p* + tau/2 - 0.053 tau^2) is right. (3p*-1)/6 = 0.05256 < 0.053.
- Lemma 7, Lemma 8 and the strip bounds: rederived, right. The derivative bounds for W match the code.
- Lemma 9 (Cauchy tail) and Lemma 10 (box cover): the method is right. The recurrence for the Taylor coefficients is right.
- Corollary 3: second-order expansion rechecked by hand.

### Independent numbers (my code, ref/own.py, ref/direct.py, logs in runs/)
- Reduction, with the second-order Euler-Lagrange equation derived by sympy from the Lagrangian (not the Hamiltonian form used in verify.py): 5 orbits (p,t). q'(1) = 0, q(1) = arsinh d, mean of sinh q equals TN/Z, all to 1e-10 or better.
- Direct maximisation of G_A with 12 cosine modes, no reduction. At A = A_lin(b), b = b*, 0.9, 1.2, 3: best gain -1.9e-15 to -5.1e-13 (none). Control b = 0.85, A = 6.17: gain 1.17e-4. Above the threshold (b = 1 at 1.05 A_lin, b = b* at 1.03 A_lin, b = 2 at 1.10 A_lin) the maximiser found is monotone, and its end slopes give (p,t) with pi Z/A = 1.00000, B/b = 1.00000 and Phi = A^2/A_lin^2 to 5 digits. Its (Phi-1)/t^4 is 27.4, 9.65, 7.92, above 0.5 as Theorem 2 says.
- Grid scan of (D0), 240400 points, 231797 with B >= b*: smallest (Phi-1)/t^4 = 2.4237 at p = 0.99967, t = 0.7775. The theorem needs more than 0.5. The submission's sample value is 2.4260.
- Smallest H/t^4 on D in my scan: 0.04425 (grid starts at t = 0.02). With mpmath at p = 1, t = 1e-3: 0.042969 = 11/256 as stated. Claimed bound 0.0414 is below this. Consistent.
- Jensen ratio Z
[... 7590 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:24:08

````
command:
cd /WORK/PC-9013958; python3 - <<'E'
def edit(f,reps):
    s=open(f).read()
    for a,b in reps:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,b)
    open(f,'w').write(s)
edit('out/verify.py',[
("def direct(rng):",'''def grid_check():
    """Proposition 6 tested directly at grid points, without H: interval enclosures of F1-(1/2)t^4(n+E X)=(n+E X)(Phi-1-t^4/2) and of F2.
    Returns points certified to satisfy the inequality, points certified to have B < b*, points left undecided, points not evaluated."""
    t = np.repeat(np.linspace(.02, .99, 98), 150); u = np.tile((np.arange(150)+.5)/150, 98); lo = (1+t)/(3-t); p = lo+(1-lo)*u
    ok, c = averages(I(p), I(t), False); P, T = I(p), I(t); F1, F2, _ = forms(c[0], c[1], P, T, PSTAR)
    X = c[0]*c[0]; D_ = c[1]*c[1]+(1.0-P)*(P-T*T)*X; good = ok & ((F1-0.5*(T*T)*(T*T)*D_).a > 0); below = ok & ~good & (F2.b < 0)
    return int(good.sum()), int(below.sum()), int((ok & ~good & ~below).sum()), int((~ok).sum())

def direct(rng):'''),
("    res[4] = it and cnt >= 20 and all(res[k] for k in (1, 2, 3))\n",
"""    gc = grid_check()
    say('  direct interval test of claim 4 without H at 14700 grid points: inequality certified at %d, B < b* certified at %d, undecided %d, not evaluated (V too close to 0) %d' % gc)
    res[4] = it and cnt >= 20 and all(res[k] for k in (1, 2, 3)) and gc[2] == 0 and gc[0] >= 10000
"""),
("claims 1 to 3 and the enclosure tests hold, which with","claims 1 to 3, the enclosure tests and the direct grid test hold. Claims 1 to 3 with"),
("Proposition 6 gives A^2","Proposition 6 give A^2"),
])
edit('out/src/second.cpp',[("// Second, independent proof program for H>0 (same statement as claims 2 and 3 of verify.py, other language, other quadrature).",
"// Second, independent proof program for H>0 on the set D of proof.md (other language, other quadrature than verify.py).\n// It proves positivity only. For small t its constant is far below the 0.0414 of claim 2.")])
edit('out/proof.md',[
("A second program, `src/second.cpp`, proves the same inequality with another quadrature.","A second program, `src/second.cpp`, proves $H>0$ on the same region with another quadrature. It does not reproduce the constant $0.0414$ of Lemma 9, which the theorems do not need."),
("**Second proof of Lemmas 9 and 10.**","**Second proof that $H>0$ on $\\mathcal D$.**"),
("It closes every box (`runs/second.log`).","It closes every box (`runs/second.log`). For $0<t\\le\\frac1{16}$ its lower bound of $H/t^4$ is only about $4.5\\cdot10^{-5}$, so it confirms the positivity in Lemma 9 and not the constant $0.0414$. Proposition 6 uses only the positivity."),
("the smallest value of $(\\Phi-1)/t^4$ was about $2.43$.","the smallest value of $(\\Phi-1)/t^4$ was above $2.42$. This is a sample and not a proved bound."),
])
edit('out/README.md',[
("Interval arithmetic with proved error bounds shows $H>0$ on the whole region: a Taylor expansion with a Cauchy tail for $t\\le1/16$ and 111220 boxes for $1/16\\le t<1$.",
"Let $\\mathcal D$ be the set of $(p,t)$ defined by (D0) and (D1) in `proof.md`. Outside $\\mathcal D$ the inequality follows by hand (Proposition 6). On $\\mathcal D$ interval arithmetic with proved error bounds shows $H>0$. It uses a Taylor expansion with a Cauchy tail for $t\\le1/16$ and a cover by boxes for $1/16\\le t<1$ (111220 boxes visited). A box is closed when $H>0$ on it or when it is shown to contain no point of $\\mathcal D$."),
("3. $H>0$ on the rest of the region, $1/16\\le t<1$.","3. $H>0$ at every point of $\\mathcal D$ with $1/16\\le t<1$. In the cover, each box lies outside $\\mathcal D$ by its position, or has $H>0$, or has $(3p_*-1)Z^2>1+t^4/2$, which also excludes $\\mathcal D$ (421 boxes)."),
("Claims 4 and 5 rest on the written proof together with claims 1 to 3. For claim 5 the program adds only a floating-point search for a better path, which finds none.",
"Claims 4 and 5 rest on the written proof together with claims 1 to 3. The program adds one separate test for each. For claim 4 it tests the inequality directly, without $H$, by interval enclosures at 14700 grid points. For claim 5 it runs a floating-point search for a better path, which finds none. These two tests are not part of the proof."),
("Second proof of claims 2 and 3, in C++ with a different quadrature (about one minute of processor time):","Second proof that $H>0$ on $\\mathcal D$, in C++ with a different quadrature (about one minute of processor time). For small $t$ it gives positivity only, not the constant $0.0414$ of claim 2:"),
])
E
cd out; g++ -O3 -Wall -ffp-contract=off -o ../bin/second src/second.cpp; cp runs/second.log /tmp/pc_old.log
(timeout 200 python3 -I verify.py > check_output.txt; echo rc $?) & (cd src; timeout 115 sh run_second.sh ../../bin/second ../runs/second.log; echo second $?) & wait
cmp runs/second.log /tmp/pc_old.log && echo samelog; sed -n '12,30p' check_output.txt
UA="Mozilla/5.0 (compatible; generic-research-client)"; for u in "commits?per_page=1" forks "issues?state=all" branches; do curl -s -m 20 -A "$UA" "https://api.github.com/repos/DelicateNorman/helical-capstan-threshold/$u" | grep -oE '"(sha|date|full_name|title)": ?"[^"]*"' | head -3; echo "-- $u"; done
T=/TOOLS; python3 -I $T/list_issues.py PC-9013958 | tail -2; python3 -I $T/list_issues.py --comments 13958 | tail -1; date -u
````

### TOOL RESULT  2026-12-29T18:24:33

````
second 0
rc 1
[1]-  Done                    ( timeout 200 python3 -I verify.py > check_output.txt; echo rc $? )
[2]+  Done                    ( cd src; timeout 115 sh run_second.sh ../../bin/second ../runs/second.log; echo second $? )
samelog
CLAIM 1: PASS  exact identities of the reduction to (p,t) hold (the reduction itself is proved in proof.md)
  small amplitudes: lower bound of H/t^4 is 0.041502 (rounded value), Cauchy tail at most 6.33e-05
CLAIM 2: PASS  H >= 0.0414 t^4 for 0 < t <= 1/16 and p* <= p <= 1
  boxes visited 111220, open 0, closed as {'outside': 1493, 'H': 82525, 'X': 421}
CLAIM 3: PASS  for 1/16 <= t <= 1 every box of the domain has H > 0 or (3p*-1)Z^2 > 1+t^4/2
  enclosure tests: True, 28 parameter pairs at 50 digits, widest enclosure 4.6e-08
  direct interval test of claim 4 without H at 14700 grid points: inequality certified at 14177, B < b* certified at 445, undecided 5, not evaluated (V too close to 0) 73
CLAIM 4: FAIL  claims 1 to 3, the enclosure tests and the direct grid test hold. Claims 1 to 3 with Proposition 6 give A^2/A_lin(B)^2 > 1+t^4/2 when B >= b*
  direct search at A_lin(b), 7 values b >= b*: largest gain over the helix -1.4e-10. Control b=0.85: gain 1.51e-04
CLAIM 5: FAIL  claim 4 holds and a floating-point search finds no better path (optimality for all b >= b* is Theorem 1 of proof.md)
  cutoff 0.85: 575 grid orbits certified with B > 0.85 and A < A_lin(B), for example p=0.451508 t=0.170
  cutoff 0.85: box cover leaves 198612 boxes open after 4 rounds
CLAIM 6: PASS  negative control: with the cutoff 0.85 in place of b* the inequality of claim 4 is false and the cover fails
SOME CLAIM FAILS
time 20 s
"sha":"1424e70cde306760a4914bcffb563d5ba9812d46"
"date":"2026-12-29T17:00:00Z"
"date":"2026-12-29T17:00:00Z"
-- commits?per_page=1
-- forks
-- issues?state=all
"sha":"1424e70cde306760a4914bcffb563d5ba9812d46"
-- branches
0 issue(s) name PC-9013958
1 comment(s) on #13958
Tue Dec 29 18:24:33 UTC 2026
````

## ASSISTANT  2026-12-29T18:24:36

The new direct test leaves 5 of 14,700 grid points undecided, so claim 4 currently fails. I'm checking what those points are before changing the test.

### TOOL CALL Bash  2026-12-29T18:24:42

````
command:
cd /WORK/PC-9013958; cat > scripts/undec.py <<'E'
import sys, numpy as np, importlib.util
sp_=importlib.util.spec_from_file_location('v','out/verify.py');v=importlib.util.module_from_spec(sp_);sys.modules['v']=v;sp_.loader.exec_module(v)
I=v.I;mp=v.mp
t=np.repeat(np.linspace(.02,.99,98),150);u=np.tile((np.arange(150)+.5)/150,98);lo=(1+t)/(3-t);p=lo+(1-lo)*u
ok,c=v.averages(I(p),I(t),False);P,T=I(p),I(t);F1,F2,_=v.forms(c[0],c[1],P,T,v.PSTAR);X=c[0]*c[0];D=c[1]*c[1]+(1.0-P)*(P-T*T)*X
L=F1-0.5*(T*T)*(T*T)*D;good=ok&(L.a>0);und=ok&~good&~(F2.b<0)
for i in np.where(und)[0]:
    pp,tt=mp.mpf(float(p[i])),mp.mpf(float(t[i]));n=6000
    f=lambda y:(1-tt*mp.cos(y))/mp.sqrt(3*pp-1-pp*tt**2+2*(1-pp)*tt*mp.cos(y)-(tt*mp.cos(y))**2)
    ys=[mp.pi*(2*j+1)/(2*n) for j in range(n)];w=[f(y) for y in ys];Z=sum(w)/n;N=sum((pp+tt*mp.cos(y))*q for y,q in zip(ys,w))/n
    E=(1-pp)*(pp-tt**2);c2=N**2/(N**2+E*Z**2);Phi=Z**2*(3*c2-1)
    print('p %.5f t %.3f V(-t) %.2e L [%.3g,%.3g] F2 [%.3g,%.3g] Zwidth %.1e true c2-p* %.4f Phi-1-t^4/2 %.4f'%(p[i],t[i],(1+t[i])*(p[i]*(3-t[i])-1-t[i]),L.a[i],L.b[i],F2.a[i],F2.b[i],c[0].b[i]-c[0].a[i],c2-(5-mp.sqrt(17))/2,Phi-1-tt**4/2))
E
python3 -I scripts/undec.py
````

### TOOL RESULT  2026-12-29T18:24:44

````
p 0.71037 t 0.660 V(-t) 3.76e-03 L [-0.0529,2.74] F2 [-0.0493,0.0485] Zwidth 7.9e-02 true c2-p* -0.0019 Phi-1-t^4/2 1.2059
p 0.71768 t 0.670 V(-t) 3.67e-03 L [-0.15,3.19] F2 [-0.0494,0.0671] Zwidth 9.5e-02 true c2-p* 0.0064 Phi-1-t^4/2 1.3886
p 0.72506 t 0.680 V(-t) 3.58e-03 L [-0.286,3.73] F2 [-0.051,0.0877] Zwidth 1.1e-01 true c2-p* 0.0151 Phi-1-t^4/2 1.5839
p 0.73250 t 0.690 V(-t) 3.49e-03 L [-0.467,4.35] F2 [-0.0542,0.111] Zwidth 1.3e-01 true c2-p* 0.0244 Phi-1-t^4/2 1.7928
p 0.74000 t 0.700 V(-t) 3.40e-03 L [-0.698,5.09] F2 [-0.0593,0.137] Zwidth 1.6e-01 true c2-p* 0.0343 Phi-1-t^4/2 2.0165
````

### TOOL CALL Bash  2026-12-29T18:24:55

````
command:
cd /WORK/PC-9013958; python3 - <<'E'
f='out/verify.py';s=open(f).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(a,s.count(a)); s=s.replace(a,b)
rep("def alias(p, t):","def alias(p, t, nn=NN):")
rep("range(int(np.log2(2*NN)))","range(int(np.log2(2*nn)))")
rep("def averages(p, t, grad):","def averages(p, t, grad, nds=NODES):")
rep("ok, g, rho, vm, fac = alias(p, t)\n","ok, g, rho, vm, fac = alias(p, t, len(nds))          # the number of nodes is a power of 2\n")
rep("    for c in NODES:\n        s = t*c;","    for c in nds:\n        s = t*c;")
rep("h = rat(1, NN)","h = rat(1, len(nds))")
i=s.index("def grid_check"); j=s.index("def direct(rng)")
s=s[:i]+'''def grid_check():
    """Proposition 6 tested directly at grid points, without H: interval enclosures of F1-(1/2)t^4(n+E X)=(n+E X)(Phi-1-t^4/2) and of F2.
    Points that 64 nodes do not decide (V close to 0) are repeated with 1024 nodes.
    Returns points certified to satisfy the inequality, points certified to have B < b*, points repeated, points left undecided."""
    t = np.repeat(np.linspace(.02, .99, 98), 150); u = np.tile((np.arange(150)+.5)/150, 98); lo = (1+t)/(3-t); p = lo+(1-lo)*u
    def test(p, t, nds):
        ok, c = averages(I(p), I(t), False, nds); P, T = I(p), I(t); F1, F2, _ = forms(c[0], c[1], P, T, PSTAR)
        X = c[0]*c[0]; S = c[1]*c[1]+(1.0-P)*(P-T*T)*X; good = ok & ((F1-0.5*(T*T)*(T*T)*S).a > 0)
        return good, ok & ~good & (F2.b < 0)
    good, below = test(p, t, NODES); rest = ~good & ~below; g2, b2 = test(p[rest], t[rest], nodes(1024))
    return int(good.sum()+g2.sum()), int(below.sum()+b2.sum()), int(rest.sum()), int((~g2 & ~b2).sum())

'''+s[j:]
rep("inequality certified at %d, B < b* certified at %d, undecided %d, not evaluated (V too close to 0) %d'","inequality certified at %d, B < b* certified at %d (%d points needed 1024 nodes), undecided %d'")
rep("gc[2] == 0","gc[3] == 0")
open(f,'w').write(s)
E
cd out; timeout 200 python3 -I verify.py > check_output.txt; echo rc $?; sed -n '14,30p' check_output.txt
````

### TOOL RESULT  2026-12-29T18:25:15

````
rc 0
CLAIM 2: PASS  H >= 0.0414 t^4 for 0 < t <= 1/16 and p* <= p <= 1
  boxes visited 111220, open 0, closed as {'outside': 1493, 'H': 82525, 'X': 421}
CLAIM 3: PASS  for 1/16 <= t <= 1 every box of the domain has H > 0 or (3p*-1)Z^2 > 1+t^4/2
  enclosure tests: True, 28 parameter pairs at 50 digits, widest enclosure 4.6e-08
  direct interval test of claim 4 without H at 14700 grid points: inequality certified at 14255, B < b* certified at 445 (78 points needed 1024 nodes), undecided 0
CLAIM 4: PASS  claims 1 to 3, the enclosure tests and the direct grid test hold. Claims 1 to 3 with Proposition 6 give A^2/A_lin(B)^2 > 1+t^4/2 when B >= b*
  direct search at A_lin(b), 7 values b >= b*: largest gain over the helix -1.4e-10. Control b=0.85: gain 1.51e-04
CLAIM 5: PASS  claim 4 holds and a floating-point search finds no better path (optimality for all b >= b* is Theorem 1 of proof.md)
  cutoff 0.85: 575 grid orbits certified with B > 0.85 and A < A_lin(B), for example p=0.451508 t=0.170
  cutoff 0.85: box cover leaves 198612 boxes open after 4 rounds
CLAIM 6: PASS  negative control: with the cutoff 0.85 in place of b* the inequality of claim 4 is false and the cover fails
ALL CLAIMS PASS
time 19 s
````

### TOOL CALL Bash  2026-12-29T18:25:28

````
command:
cd /WORK/PC-9013958; python3 - <<'E'
import json,subprocess
f='out/summary.json';r=json.load(open(f))
def rep(k,a,b):
    assert r[k].count(a)==1,a; r[k]=r[k].replace(a,b)
rep('result',"and then proves one explicit inequality $H>0$ in these two variables. For","and then proves one explicit inequality $H>0$ on a region D of these two variables. Outside D the claim follows by hand from Jensen's inequality and the size of the threshold ratio. For")
rep('result',"it uses a cover by 111220 boxes in outward rounded interval arithmetic with a proved quadrature error bound.","it uses a cover by boxes in outward rounded interval arithmetic with a proved quadrature error bound (111220 boxes visited, each one left has $H>0$ or contains no point of D).")
rep('result',"each one left has $H>0$ or contains no point of D","every final box has $H>0$ or contains no point of D")
r['checker_note']="verify.py proves H > 0 on the region D in outward rounded interval arithmetic, tests the final inequality directly at 14700 grid points, checks the identities of the reduction symbolically, and runs a negative control at cutoff 0.85 that fails as it must. A second program in C++ with a different quadrature also proves H > 0 on D (positivity only, not the constant 0.0414)."
json.dump(r,open(f,'w'),indent=1,ensure_ascii=False)
s=open('out/README.md').read()
a="by interval enclosures at 14700 grid points."; assert a in s
s=s.replace(a,"by interval enclosures at 14700 grid points (78 of them needed 1024 instead of 64 quadrature nodes).");open('out/README.md','w').write(s)
s=open('out/sources.md').read().rstrip()+"\n- Checked again on 2026-12-29 at 18:24 UTC: the repository of Zhang and Cui has the same newest commit 1424e70c, one branch, no forks and no issues. No submission on this problem in the public issues.\n"
open('out/sources.md','w').write(s)
now=subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()
s=open('out/log.md').read().rstrip()+f"""
- 2026-12-29 18:24. Revision after the report. The mathematics is unchanged. The texts now say that H>0 is proved on the region D of proof.md, that some boxes are closed because they contain no point of D, and that the second program proves positivity only and not the constant 0.0414. The sampled minimum is now given as above 2.42.
- 2026-12-29 18:24. A direct interval test of the final inequality on a grid was added to claim 4. In its first run 5 of 14700 points were undecided and 73 were not evaluated, and claim 4 failed. A 50-digit evaluation of the 5 points shows that the inequality holds there with room. The enclosures with 64 nodes were too wide near the lower edge of the region. These 78 points are now repeated with 1024 nodes, and all are decided.
- 2026-12-29 18:24. Second program rebuilt and rerun: 9 of 9 slices closed, same log. Search for newer work repeated: nothing new.
- 2026-12-29 {now}. Checker rerun: all claims pass. All deliverables updated.
"""
open('out/log.md','w').write(s)
E
cat >> notes.md <<'E'
- Revision: review points 1-3 fixed in the texts, 4 by a direct grid test (1024 nodes near the edge), 5 checked at 18:24, 6 attribution kept.
E
grep -n ';' out/*.md out/summary.json; grep -nE "review|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|user|whole region|2\.43" -r out | cut -c1-160; ls out; python3 -c "import json;print(json.load(open('out/summary.json'))['result'])"; tail -3 out/check_output.txt; rm -rf out/__pycache__
````

### TOOL RESULT  2026-12-29T18:25:28

````
grep: out/__pycache__/verify.cpython-312.pyc: binary file matches
out/log.md:13:- 2026-12-29 17:54. Scan of a combined function (threshold condition minus a multiple of the cutoff condition). It is positive on the whole region
README.md
__pycache__
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
The answer is yes. For every $b\ge b_*=\sqrt{(\sqrt{17}-1)/4}$ and every $A\le A_{lin}(b)=\pi\sqrt{(1+b^2)/(2b^2-1)}$, every admissible $q$ satisfies $G_A[q]\le 1/\sqrt{1+b^2}$, with equality only for the helix. The case $A=A_{lin}(b)$ is the stated question, and $b=b_*$ is included. A stronger statement is proved: for $b\ge b_*$ a nonconstant stationary path with amplitude parameter $t\in(0,1)$ exists only if $A^2>(1+t^4/2)A_{lin}(b)^2$, so up to the threshold the helix is the only stationary path. The proof reduces stationary paths to two parameters $(p,t)$, as in the posing note, and then proves one explicit inequality $H>0$ on a region D of these two variables. Outside D the claim follows by hand from Jensen's inequality and the size of the threshold ratio. For $t\le 1/16$ this uses a Taylor expansion with a Cauchy tail bound and gives $H\ge 0.0414t^4$. For $1/16\le t<1$ it uses a cover by boxes in outward rounded interval arithmetic with a proved quadrature error bound (111220 boxes visited, every final box has $H>0$ or contains no point of D). Together with the posing note's result for $b<b_*$, the global and the linear threshold coincide exactly when $b\ge b_*$.
CLAIM 6: PASS  negative control: with the cutoff 0.85 in place of b* the inequality of claim 4 is false and the cover fails
ALL CLAIMS PASS
time 19 s
````

### TOOL CALL Bash  2026-12-29T18:25:32

````
command:
cd /WORK/PC-9013958; python3 - <<'E'
import json
f='out/summary.json';r=json.load(open(f))
a="The answer is yes. For every";assert a in r['result']
r['result']=r['result'].replace(a,"The answer is yes: for every").replace("For $t\\le 1/16$ this uses","On D, for $t\\le 1/16$, the proof uses")
json.dump(r,open(f,'w'),indent=1,ensure_ascii=False)
f='out/log.md';s=open(f).read().replace("It is positive on the whole region, so","It is positive at every scanned point with Z<=1.781, so");open(f,'w').write(s)
E
python3 -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],r['result'][:60])"; grep -c "scanned point" out/log.md; ls out
````

### TOOL RESULT  2026-12-29T18:25:33

````
[setup value] full solution The answer is yes: for every $b\ge b_*=\sqrt{(\sqrt{17}-1)/4
1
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

## ASSISTANT  2026-12-29T18:25:35

Done.
