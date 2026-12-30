# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91428. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T20:27:05 to 2026-12-29T21:03:40.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T20:27:05

[Instruction text removed. It starts the work on PC-91428 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T20:27:07

````
command:
cd /WORK/PC-9014119; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-9014119 | head -40
````

### TOOL RESULT  2026-12-29T20:27:08

````
Tue Dec 29 20:27:07 UTC 2026
.:
total 152
drwxrwxr-x    7 user user  4096 Dec 29 20:27 .
drwxrwxr-x 1394 user user 65536 Dec 29 20:26 ..
-rw-rw-r--    1 user user  6091 Dec 29 20:19 notes_statement.md
-rw-rw-r--    1 user user  2782 Dec 29 20:23 code_search.md
drwxrwxr-x    7 user user  4096 Dec 29 20:26 dl
drwxrwxr-x    2 user user  4096 Dec 29 20:11 input
drwxrwxr-x    2 user user  4096 Dec 29 20:19 out
-rw-rw-r--    1 user user  5329 Dec 29 20:19 notes_plan.md
-rw-rw-r--    1 user user  5185 Dec 29 20:27 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 29 20:24 runs
drwxrwxr-x    3 user user  4096 Dec 29 20:19 scripts

input:
total 44
drwxrwxr-x 2 user user 4096 Dec 29 20:11 .
drwxrwxr-x 7 user user 4096 Dec 29 20:27 ..
-rw-rw-r-- 1 user user    2 Dec 29 20:11 accepted_results.json
-rw-rw-r-- 1 user user 6490 Dec 29 20:11 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 20:11 proposal_comments.md
-rw-rw-r-- 1 user user 8463 Dec 29 20:11 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 20:11 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 20:11 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 20:19 .
drwxrwxr-x 7 user user 4096 Dec 29 20:27 ..
-rw-rw-r-- 1 user user  597 Dec 29 20:27 log.md
-rw-rw-r-- 1 user user 1737 Dec 29 20:27 sources.md
   72  1118  6091 notes_statement.md
   22   155  2782 code_search.md
   63   978  5329 notes_plan.md
   37   840  5185 notes_literature.md
    0     1     2 input/accepted_results.json
    8   820  6490 input/problem.json
   14   140   856 input/proposal_comments.md
   93  1035  8463 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  467  7499 49819 total
0 issue(s) name PC-9014119
````

### TOOL CALL Bash  2026-12-29T20:27:08

````
command:
cd /WORK/PC-9014119; cat notes_plan.md | head -150; echo ------; head -c 9000 notes_statement.md
````

### TOOL RESULT  2026-12-29T20:27:08

````
[setup line removed]

## Main target
Theorem to prove: for every 4/5 < c < 1 (c = -cos a, s = sin a, t = s/c), m(a) = M(a) = 2 + t^2 (a + t/3)/(a + t).
m(a) is the infimum of the mean of x^2+y^2 over all periods and all closed unit-speed paths with real periodic heading in [-a,a] and |theta'| <= 1.
All numerical evidence says the answer is YES. No counterexample was seen.

## What counts as settled
A proof of m(a) >= M(a) on the whole open range 4/5 < c < 1, for arbitrary period and possibly infinitely many reversals
(the upper bound is the explicit eight). Interval arithmetic is fine if it is uniform up to c = 1. The other way to settle it is one closed path with a certified smaller cost.
Classification of optimizers is not required.

## Routes
### Route 1 (best): keep the per-excursion reduction, replace the comparison by Pontryagin plus interval shooting
1. KNOWN (proposers' note, Sec. 3). It is enough that I = int(|r|^2 - M + lam cos th) >= 0 on each excursion (th from 0 to 0 in [0,a], endpoints free), lam as in the brief, plus lam > M.
2. ROUTINE. A minimizer of I exists in the closed class (th may touch 0). Compactness needs a bound on T.
3. ROUTINE. Maximum principle: p(0)=p(T)=0, p'=-2r, H=0. Bang arcs have th'=+-1. Holds are possible at th=a. Interior holds need r parallel to v and |r|^2 >= M (generalized Legendre-Clebsch).
   At the FIRST switch an interior hold is impossible (hand derivation, in the brief).
4. DONE BY HAND, recheck. Every extremal with ONE hump has I >= 0 for all c < 1, exactly:
   - interior turn-back: I = (lam-2)(sin th1 - th1 cos th1) > 0
   - contact with th=a, hold 2l: I = 2 J(l) + 2a(cl-s)^2, J(l) = (l-t)^2 (a s^2 + t + (l-t)/3) >= 0 for l >= 0
     (checked numerically against exact path moments, scripts/check_onehump.py)
   This removes the degeneracy at c -> 1, which is where interval methods would otherwise fail.
5. OPEN, numerically clear with large margin. No extremal with two or more humps can be a minimizer:
   (5a) I > 0 for every excursion of duration T >= about 8.
   (5b) No multi-hump extremal finishes by that time without being far from the origin. Interval shooting over (X,E,c), and over the hold family.
### Route 2: repair the note's comparison
Compare each path with the one that has the same height h and the same own maximal heading a' <= a, with the test function phi tangent to THAT path.
Outside the flat part w - w_h is monotone in |z|, so only integrated derivatives need a sign, not pointwise ones. First order near c=1 is fine:
the hold-insertion cost is 2[1 - cos(a'-th) + th sin(a'-th)] >= 0. Open: the global (nonlinear in w) version and the pairing of unequal halves (2 open steps, both with an idea).
### Route 3: value function in (x,y,th)
Split at the maximal heading and show V(r0) + V(-r0) >= 0. Certified dynamic programming. Heavier, and degenerate at c -> 1. Fallback only.

## Probe
Floating point, not certified. Scripts in scripts/, logs in runs/.
- exc.py (240 local searches, six c in [0.85, 0.9999]): the minimum of I over single excursions is 0 to about 1e-14, at the proposed path. So step 1 loses nothing.
- closed.py (about 17,700 converged closed words, c = 0.85, 0.95, 0.995): best J - M = -1.7e-8, within the closure tolerance 1e-7. No improvement.
- shoot.py, shoot2.py, minT.py (extremals on grids of start points, c from 0.8 to 0.9999): without a hold, extremals with two or more humps finish only at T >= 9.84 with raw I >= 48. The one-hump optimum has T about 6.3 to 6.5.
  With a hold, some two-hump runs finish early (T from 5.12) but with raw I >= 80. Some of these may be artefacts of the switch at the end of the hold. Not examined.
- lemmas.py: min of I at fixed T (c = 0.81 / 0.9999): T=7: 0.45 / 0.84, T=8: 4.0 / 4.4, T=10: 24 / 12. Local search with 4 s per value, so these are upper estimates of the true minimum.
- FAILED idea: "after an interior first switch the heading falls to 0 without another switch" is false (
[... 7426 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:27:09

````
command:
cd /WORK/PC-9014119; head -c 9000 notes_literature.md; cat notes.md 2>/dev/null | tail -60
````

### TOOL RESULT  2026-12-29T20:27:09

````
[setup line removed]
Closest earlier result: Proposers' note, github.com/DelicateNorman/kite-heading-window (commit 94d74f4), proof.md Secs. 3-7: m(a)=M(a) with rigidity for 0 < c <= 4/5 only. Sec. 2 leaves 4/5 < c < 1 open.

## Per source type
- Papers: about 10 web searches (Dubins/Markov-Dubins with integral or average cost, bounded curvature and moment of inertia, periodic average-cost control, kite eights). Nothing states or implies the target. Nearest are listed under Target 1.
- Citing papers: 2605.05502 (1 citing), 1705.04133 (76, 8 matched the keywords), 1508.05494 (27, 9 matched), 2404.12574 (2). Titles only, except 2407.14258 and 2605.05502 (abstracts): numerical trajectory optimization, no theorem. 1311.0328: citing list FAILED. One web search instead found no curvature-bounded follow-up.
- Public issues: 0 name the problem or the three cited arXiv papers. The proposal thread has one comment, the automatic intake message. No reviewer proof, sketch or removal.
- Theses: 11 thesis queries (two returned 0 hits) plus two web searches. No title states the problem. Opened only at abstract level: "Optimal Control and Coordination of Small UAVs for Vision-based Target Tracking" (2014) and "Optimality, Synthesis and a Continuum Model for Collective Motion" (2019), neither on this. NOT read: "Optimal control of power kites for wind power production" (2014, doi 10.34626/0hhk-ax77, landing page had no abstract) and the Reinhardt-conjecture thesis arXiv 2208.04443 (the paper tool failed on its PDF). From the titles neither looks like this problem.
- GitHub: the hits in the code-search file are off topic by path (erdos249, Lean, stochology, JevOps). Two were downloaded and grepped (spacelab, wind-tunnel-testing): turbine yaw cosine laws only. Four repository searches gave one hit, the proposers' own. That repo still has a single commit (2026-12-29 19:15 UTC), and its README still says the larger range is open. Its development.jsonl shows no proof above 4/5. The proposer's other repository names show nothing on this problem.
- Zenodo and personal pages: 6 Zenodo queries and 2 web searches aimed at github.io, Zenodo and 2026 preprints. Nothing relevant. Zenodo and web ranking is loose, so a fresh page with unusual wording could still be missed.

## Target 1 (main): m(a) = M(a) for all 4/5 < c < 1
Abstract statement: among closed plane curves of any length with curvature at most 1 and real tangent angle confined to [-a,a], pi/2 < a < pi, the mean squared distance to the centroid is least for the eight made of two unit arcs of angle 2a and two segments.
Searched: queries on that statement, on periodic average-cost Dubins control with cost |r|^2, and on the kite wording.
Found, and why none gives it:
- Proposers' note: same statement, c <= 4/5 only. Their comparison loses a needed sign above that (B-M < 0 at c = 0.9).
- arXiv 2605.05502 (curvature passages, cache lines 73-120, 224, 398-464): optimizes Lissajous parameters under a curvature limit, by a nonlinear program. No free path class.
- arXiv 1508.05494 (lines 988-996): imposes stages to keep the lemniscate topology. Numerical.
- arXiv 1705.04133: one hit for "turning" (line 56), not about path optimality.
- Eijkelhof, Rossi, Schmehl, Wind Energy Science 11 (2026) 1287 (passages on turning radius and cosine losses): simulations comparing patterns.
- arXiv 1507.06980 (abstract, headings): shortest Dubins paths with end headings in intervals. Cost is length, and the interval binds only at the ends.
- arXiv 2211.06908, 1310.2578 (abstracts): Markov-Dubins variants with fixed ends and time or turn penalties.
- arXiv 1311.0328 (abstract, headings): average-cost control in the plane has periodic optima. The state here is (x,y,theta), three-dimensional, so it does not apply directly. No explicit optimizer.
- arXiv 2311.18413 (abstract): moment of inertia of inner parallel curves is largest for a disk. No curvature bound, opposite extremum.
Still new: the whole range 4/5 < c < 1. WORTH THE WORK.

## Target 2 
[... 1184 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:27:11

````
command:
cd /WORK/PC-9014119; ls -R dl scripts runs | head -60; wc dl/kite/proof.md; sed -n '18,290p' dl/kite/proof.md
````

### TOOL RESULT  2026-12-29T20:27:11

````
dl:
gh_prior
kite
repo_prior
th_prior
wes_prior

dl/gh_prior:
GeorgeLeatherby_wind-tunnel-testing_79186f7b0f3eec1d5f491ece1c289bc0ff69ed88_README.md
SpaceDataLab_spacelab_729cc10760bde5fb0444de0b03d3ed7e22b7cc95_docs_limitations.md

dl/kite:
README.md
proof.md

dl/repo_prior:
README_head.md
development.jsonl
tree.json

dl/th_prior:
collective2019.html
kites2014.html
uav2014.json

dl/wes_prior:
a.html

runs:
closed_0.85.log
closed_0.95.log
closed_0.995.log
exc1.log
lem_0.81.log
lem_0.9.log
lem_0.98.log
lem_0.9999.log
minT_0.8.log
minT_0.9.log
minT_0.96.log
minT_0.99.log
minT_0.9999.log
onehump.log
prior
s2_85.log
s2_90.log
s2_97.log
s2_999.log
shoot1.log

runs/prior:
c_1311.txt
c_2404.txt
g_1508.txt
g_1508b.txt
g_1508c.txt
g_1705.txt
g_2605.txt
gh1.json
gh2.json
  300  2668 19130 dl/kite/proof.md
## Admissible flights

Fix $\pi/2<a<\pi$. Allow any period $L>0$, an absolutely continuous $L$-periodic $r=(x,y)$ and a Lipschitz, **real-valued**, $L$-periodic heading $\theta$, with
$$
 r'=(\cos\theta,\sin\theta),\qquad |\theta'|\le1\quad\text{a.e.},
 \qquad -a\le\theta\le a.
$$
Allow translations, crossings and arbitrarily many switches. Write
$$
 m(a)=\inf \frac1L\int_0^L |r|^2\,du.
$$

\newpage

# 2. A feasible eight and the open range

Use the abbreviations
$$
 c=-\cos a,\qquad s=\sin a,\qquad t=s/c.
$$
Raise $\theta$ at unit rate from $-a$ to $a$, hold it there for $2t$, decrease at unit rate to $-a$ and hold for $2t$. The period is $4(a+t)$. During the increasing turn take
$$
  r=(\sin\theta,-1/c-\cos\theta).
$$
During the decreasing turn take its negative at the same heading. The first straight connects $(s,-s t)$ to $(-s,s t)$ at velocity $(-c,s)$, and the other connects $(s,s t)$ to $(-s,-s t)$ at $(-c,-s)$. Both pass through the origin. The turns have opposite signed curvature and their combined mean position is zero.

The cost on one turn, before division by time, is $2a(1+c^{-2})+4s/c$; on one straight it is $2t^3/3$. Hence
$$
 m(a)\le M=\frac{a(1+c^{-2})+2t+t^3/3}{a+t}
       =2+t^2\frac{a+t/3}{a+t}.
$$

**Proposition.** For $0<c\le4/5$ one has $m(a)=M$. Equality forces repetitions of the centered path just given, up to phase. The proof in Sections 3–7 uses a small interval computation; it does not bound the period or number of turns.

**Unresolved here.** Is $m(a)=M$ also for every $4/5<c<1$? A strict improvement at even one such $a$ would give a negative answer. Section 8 reduces that possibility to finite words with exact closure.

\begin{center}
\includegraphics[width=.86\linewidth]{paths.pdf}

\small Trial paths at the same scale. Green: straight flight. Left and middle: proven optimal here. Right: wider heading window, optimality unknown.
\end{center}

\newpage

# 3. Decomposition by vertical direction

Put
$$
 \lambda=2+\frac{2at}{c}+\frac{2t^3}{3c(a+t)},\qquad
 M+c\lambda=2(1+c)+2at+t^2.
$$
Over one flight the integral of $\lambda\cos\theta$ vanishes by horizontal closure. We will show that
$$
 I=\int (|r|^2-M+\lambda\cos\theta)\,du
$$
is nonnegative **on each excursion** between successive zeros of $\theta$, without prescribing either endpoint position. The multiplier will make the bound stationary at the proposed straight duration.

A closed path has both signs of $\theta$: otherwise $\sin\theta$ has one weak sign, forcing $\theta\equiv0$ by vertical closure, impossible. On the time circle use all connected components of the open set $\theta\ne0$. This includes the possibility of infinitely many excursions. The integrand on the complementary zero set is strictly positive since $\lambda>M$ (Section 7). All integrals are absolutely summable over disjoint pieces.

Reflect $y,\theta$ together if necessary so $0<\theta\le a$ inside the component. Let the two endpoint heights be $\eta-h,\eta+h$ and write
$$
 z=y-\eta,\qquad w=\cos\theta,\qquad v=\sqrt{1-w^2}=\sin\theta.
$$
Thus $z$ increases strictly, $du=dz/v$, $dx/dz=w/v$ and
$$
 \left|\frac{dw}{dz}\right|=|\theta'|\le1,\qquad
 w\ge w_h(z):=\max(-c,1-h+|z|).
$$
Ind
[... 12586 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:27:12

````
command:
cd /WORK/PC-9014119; cat scripts/words.py | head -80; tail -n 12 runs/*.log | head -120; cat out/log.md out/sources.md; which python3; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-29T20:27:12

````
import numpy as np
def Mlam(c):
    s=np.sqrt(1-c*c);t=s/c;a=np.pi/2+np.arcsin(c)
    M=2+t*t*(a+t/3)/(a+t); lam=2+2*a*t/c+2*t**3/(3*c*(a+t))
    return a,s,t,M,lam
def moments(th,d):
    """th (B,n+1) headings, d (B,n+1) holds; hold th0,turn->th1,... hold thn. complex-step safe"""
    B,n=th.shape
    X=np.zeros(B,complex);Y=X.copy();T=X.copy();Sx=X.copy();Sy=X.copy();S2=X.copy()
    for i in range(n):
        C=np.cos(th[:,i]);S=np.sin(th[:,i]);h=d[:,i]
        mx=X+C*h/2;my=Y+S*h/2
        Sx=Sx+h*mx;Sy=Sy+h*my;S2=S2+h*(mx*mx+my*my+h*h/12);T=T+h
        X=X+C*h;Y=Y+S*h
        if i<n-1:
            D=th[:,i+1]-th[:,i];g=np.where(D.real>=0,1.,-1.);l=g*D
            C2=np.cos(th[:,i+1]);S2_=np.sin(th[:,i+1])
            ax=X-g*S;ay=Y+g*C
            # rel pos = g*(sin,-cos); w = displacement
            wx=g*(S2_-S);wy=-g*(C2-C)
            # int rel = g*(int sin, -int cos)= g*(wy,-wx)
            rx=g*wy;ry=-g*wx
            Sx=Sx+l*ax+rx;Sy=Sy+l*ay+ry
            S2=S2+l*(ax*ax+ay*ay+1)+2*(ax*rx+ay*ry)
            T=T+l;X=X+wx;Y=Y+wy
    return X,Y,T,Sx,Sy,S2
==> runs/closed_0.85.log <==
closed c 0.85 converged 5173 min J-M -2.65e-10 hits<1e-6: 5166 next levels ['0.0001(T25.7)', '0.0002(T12.8)', '0.0399(T12.9)', '0.0633(T12.9)']

==> runs/closed_0.95.log <==
closed c 0.95 converged 6232 min J-M -5.49e-13 hits<1e-6: 6228 next levels ['0.0005(T25.2)', '0.0006(T25.2)']

==> runs/closed_0.995.log <==
closed c 0.995 converged 6332 min J-M -1.69e-08 hits<1e-6: 6327 next levels ['0.0517(T12.6)']

==> runs/exc1.log <==
  -2.409e-14 th (np.float64(0.0), np.float64(1.4701), np.float64(2.6906), np.float64(2.0875), np.float64(1.752), np.float64(0.7926), np.float64(0.0)) d (np.float64(0.0), np.float64(0.0), np.float64(0.9686), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0))
  4.344e+00 th (np.float64(0.9467), np.float64(0.9467), np.float64(0.921), np.float64(0.8751), np.float64(0.7605), np.float64(0.7212), np.float64(0.2354)) d (np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0))
c 0.95 a 2.82403 t 0.32868 M 2.100525 lam 3.96204
  -1.531e-14 th (np.float64(1.8832), np.float64(2.824), np.float64(1.3214), np.float64(1.1299), np.float64(0.6867), np.float64(0.1593)) d (np.float64(0.0), np.float64(0.6574), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0))
c 0.98 a 2.94126 t 0.20306 M 2.039458 lam 3.22068
  -1.661e-14 th (np.float64(2.9413), np.float64(0.8042), np.float64(0.0)) d (np.float64(0.4061), np.float64(0.0), np.float64(0.0))
  1.276e+00 th (np.float64(0.5717), np.float64(0.5717), np.float64(0.4951), np.float64(0.302), np.float64(0.2727), np.float64(0.238), np.float64(0.0)) d (np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0))
c 0.995 a 3.04155 t 0.10038 M 2.009861 lam 2.61389
  -1.731e-14 th (np.float64(1.4177), np.float64(3.0416), np.float64(1.5682), np.float64(1.1748), np.float64(0.5737), np.float64(0.4596)) d (np.float64(0.0), np.float64(0.2008), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0))
c 0.9999 a 3.12745 t 0.01414 M 2.000199 lam 2.08847
  -1.858e-14 th (np.float64(3.1275), np.float64(2.1601), np.float64(1.853), np.float64(1.2255), np.float64(1.0556), np.float64(0.8055), np.float64(0.4952)) d (np.float64(0.0283), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0))
  1.255e-03 th (np.float64(0.0), np.float64(3.1275), np.float64(0.6549), np.float64(0.0), np.float64(0.0)) d (np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0))

==> runs/lem_0.81.log <==
c 0.81 min I at fixed T ['6.48:-0.0000', '6.50:0.0008', '7.00:0.4534', '7.50:1.7809', '8.00:4.0460', '9.00:11.6386', '10.00:23.7312', '12.00:46.7029']
  first switch interior: 12857 of 40401
  (A) min q/sigma on falling arc -0.6526 at th1 2.470 X 0.55 E 0.05; max th1 2.515
  (C) touch starts 27544 with secon
[... 7373 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:31:37

````
command:
cd /WORK/PC-9014119; cat > notes.md <<'E'
# notes (working)
## 20:45 Key reduction (half-path, "excess time")
Split excursion at a max heading th1 (<=a). Half path: start (r0,th1), headings in [0,th1], end th=0. Other half = time reverse + rotate 180.
rhat(th)=i(e^{i th}-e^{i th1}), r=rhat(th)+e, e'=(1+th')v =: v sigma'. b0=int_0^{th1} rhat.
IDENTITY: int(|r|^2-M+lam cos)du - 2 b0.r0 = th1|r0|^2 + d(th1) + int S(r,th) dsigma,
 S=|r|^2+2 th v.r - eps(th), eps=(M-2)-(lam-2)cos th, d(th)=(lam-2) sin th-(M-2) th.
Enough: Psi := th1|r0|^2 + xi^3/3 - eps1 xi + d(th1) + int S dsigma >= 0 (xi=r0.v1) (odd function subtracted), for all half paths. One-hump: d+h(zeta), h=z^3/3+th1 z^2-eps1 z >=0.
c=1: quadratic Lyapunov Lambda=th1|e|^2 proves it if beta^2<=2 th1 sin(beta) for beta<=th1, i.e. th1<=1.895.
In sigma-time: de=v dsigma, th'<=1/2 (descents free), start th1.
E
cat > scripts/half.py <<'E'
# min of Psi over half-path words with a second hump: th1 (hold l1) -> th2 (hold l2) -> th3 (hold l3) -> 0
import numpy as np, sys
from scipy.optimize import minimize
def par(c):
    s=np.sqrt(1-c*c);t=s/c;a=np.pi/2+np.arcsin(c)
    M=2+t*t*(a+t/3)/(a+t); lam=2+2*a*t/c+2*t**3/(3*c*(a+t)) if c<1 else 2.
    return a,t,M,lam
def Sint(e,th0,th3,n,t1,ep):
    # rise from th0 to th3: dsigma=2 dth, e(th)=e+2*int v = e -2i(e^{i th}-e^{i th0})
    x,w=n; th=th0+(th3-th0)*x
    r=1j*(np.exp(1j*th)-np.exp(1j*t1))+e-2j*(np.exp(1j*th)-np.exp(1j*th0))
    S=abs(r)**2+2*th*(r*np.exp(-1j*th)).real-ep(th)
    return 2*(th3-th0)*np.dot(w,S), e-2j*(np.exp(1j*th3)-np.exp(1j*th0))
def hold(e,th,l,t1,ep):
    r=1j*(np.exp(1j*th)-np.exp(1j*t1))+e; z=(r*np.exp(-1j*th)); x=z.real;y=z.imag
    return ((x+l)**3-x**3)/3+th*((x+l)**2-x**2)+(y*y-ep(th))*l, e+l*np.exp(1j*th)
gx,gw=np.polynomial.legendre.leggauss(16); N=((gx+1)/2,gw/2)
def Psi(e0,t1,word,M,lam):
    # word: l1,(th2,l2,th3,l3),...
    ep=lambda th:(M-2)-(lam-2)*np.cos(th)
    z=e0*np.exp(-1j*t1); xi=z.real
    v=t1*abs(e0)**2+xi**3/3-ep(t1)*xi+(lam-2)*np.sin(t1)-(M-2)*t1
    q,e=hold(e0,t1,word[0],t1,ep); v+=q
    for k in range(1,len(word),4):
        t2,l2,t3,l3=word[k:k+4]
        q,e=hold(e,t2,l2,t1,ep); v+=q
        q,e=Sint(e,t2,t3,N,t1,ep); v+=q
        q,e=hold(e,t3,l3,t1,ep); v+=q
    return v
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for c in [0.8,0.9,0.97,1.0]:
        a,t,M,lam=par(c)
        for f in [0.3,0.6,0.8,0.9,1.0]:
            t1=a*f
            for gmin in [0.2,1.0]:
              best=(9e9,)
              for tr in range(40):
                def F(p):
                    t2=(t1-gmin)*(np.sin(p[3])**2); t3=t2+gmin+(t1-t2-gmin)*np.sin(p[4])**2
                    if t1<gmin: return 9e9
                    w=[p[2]**2,t2,p[5]**2,t3,p[6]**2]
                    return Psi(p[0]+1j*p[1],t1,w,M,lam)
                if t1<gmin: break
                o=minimize(F,rng.normal(size=7)*1.2,method='BFGS')
                if o.fun<best[0]:
                    p=o.x;t2=(t1-gmin)*(np.sin(p[3])**2); t3=t2+gmin+(t1-t2-gmin)*np.sin(p[4])**2
                    best=(o.fun,p[0],p[1],p[2]**2,t2,p[5]**2,t3,p[6]**2)
              print(c,round(t1,3),'gmin',gmin,np.round(best,3),flush=True)
E
OMP_NUM_THREADS=1 timeout 900 python3 scripts/half.py
````

### TOOL RESULT  2026-12-29T20:32:35

````
0.8 0.749 gmin 0.2 [-9.85215560e+43 -4.52463579e+14 -5.59410892e+14  8.70679620e+11
  8.60000000e-02  9.88601988e+11  4.89000000e-01  4.30568728e+13]
0.8 0.749 gmin 1.0 [9.e+09]
0.8 1.499 gmin 0.2 [ 4.367 -0.061 -0.35   0.     1.299  0.     1.499  0.   ]
0.8 1.499 gmin 1.0 [11.015 -0.763 -1.457  0.     0.499  0.     1.499  0.   ]
0.8 1.998 gmin 0.2 [ 3.041  0.048 -0.195  0.     1.798  0.     1.998  0.342]
0.8 1.998 gmin 1.0 [10.087 -0.168 -1.294  0.     0.998  0.     1.998  0.   ]
0.8 2.248 gmin 0.2 [ 1.764  0.095 -0.177  0.     2.048  0.     2.248  0.473]
0.8 2.248 gmin 1.0 [ 8.692  0.075 -1.215  0.     1.248  0.     2.248  0.   ]
0.8 2.498 gmin 0.2 [ 0.307  0.136 -0.149  0.     2.298  0.     2.498  0.55 ]
0.8 2.498 gmin 1.0 [ 6.926  0.311 -1.127  0.     1.498  0.     2.498  0.   ]
0.9 0.807 gmin 0.2 [-1.25927760e+46 -7.28406835e+15  3.67142751e+14  7.85791211e+13
  6.20000000e-02  3.70369616e+14  4.16000000e-01  2.17454313e+13]
0.9 0.807 gmin 1.0 [9.e+09]
0.9 1.614 gmin 0.2 [ 2.802 -0.023 -0.297  0.     1.414  0.     1.614  0.   ]
0.9 1.614 gmin 1.0 [ 8.086 -0.6   -1.497  0.     0.614  0.     1.614  0.   ]
0.9 2.152 gmin 0.2 [ 1.89   0.077 -0.185  0.     1.952  0.     2.152  0.187]
0.9 2.152 gmin 1.0 [ 7.643  0.101 -1.424  0.     1.152  0.     2.152  0.   ]
0.9 2.422 gmin 0.2 [ 1.118  0.124 -0.158  0.     2.222  0.     2.422  0.255]
0.9 2.422 gmin 1.0 [ 6.889  0.426 -1.32   0.     1.422  0.     2.422  0.   ]
0.9 2.691 gmin 0.2 [ 0.26   0.162 -0.12   0.     2.491  0.     2.691  0.285]
0.9 2.691 gmin 1.0 [ 5.934  0.734 -1.159  0.     1.691  0.     2.691  0.   ]
0.97 0.869 gmin 0.2 [-2.37576992e+43 -3.91769894e+13 -5.21908145e+14  6.70309377e+11
  1.90000000e-01  3.35538662e+11  8.35000000e-01  4.94286983e+12]
0.97 0.869 gmin 1.0 [9.e+09]
0.97 1.738 gmin 0.2 [ 1.555  0.016 -0.312  0.     1.538  0.     1.738  0.   ]
0.97 1.738 gmin 1.0 [ 5.852 -0.417 -1.578  0.     0.738  0.     1.738  0.   ]
0.97 2.317 gmin 0.2 [ 1.066  0.107 -0.17   0.     2.117  0.     2.317  0.022]
0.97 2.317 gmin 1.0 [ 6.034  0.427 -1.503  0.     1.317  0.     2.317  0.   ]
0.97 2.606 gmin 0.2 [ 0.674  0.151 -0.133  0.     2.406  0.     2.606  0.047]
0.97 2.606 gmin 1.0 [ 5.86   0.817 -1.321  0.     1.606  0.     2.606  0.   ]
0.97 2.896 gmin 0.2 [ 0.24   0.183 -0.084  0.     2.696  0.     2.896  0.051]
0.97 2.896 gmin 1.0 [ 5.595  1.159 -1.045  0.     1.896  0.     2.896  0.   ]
1.0 0.942 gmin 0.2 [ 0.07  -0.261 -0.301  0.     0.742  0.     0.942  0.   ]
1.0 0.942 gmin 1.0 [9.e+09]
1.0 1.885 gmin 0.2 [ 0.145  0.088 -0.389  0.     1.685  0.     1.885  0.   ]
1.0 1.885 gmin 1.0 [ 3.467 -0.166 -1.699  0.     0.885  0.     1.885  0.   ]
1.0 2.513 gmin 0.2 [ 0.195  0.299 -0.263  0.     2.313  0.     2.513  0.   ]
1.0 2.513 gmin 1.0 [ 4.659  0.866 -1.514  0.     1.513  0.     2.513  0.   ]
1.0 2.827 gmin 0.2 [ 0.22   0.366 -0.158  0.     2.627  0.     2.827  0.   ]
1.0 2.827 gmin 1.0 [ 5.251  1.296 -1.187  0.     1.827  0.     2.827  0.   ]
1.0 3.142 gmin 0.2 [ 0.246  0.397 -0.038  0.     2.942  0.     3.142  0.   ]
1.0 3.142 gmin 1.0 [ 5.842  1.607 -0.741  0.     2.142  0.     3.142  0.   ]
````

### TOOL CALL Bash  2026-12-29T20:33:37

````
command:
cd /WORK/PC-9014119; cat >> notes.md <<'E'
## 21:05 Candidate PROOF: Lambda=min(L1,L2) as Lyapunov (need dLambda <= S dsigma along path, Lambda(end)>=0, Lambda(start)<=A)
L1=A(e)=th1|e|^2+xi^3/3-eps1 xi+d1 (no th dependence). Condition where L1<=L2: S(r,th)-grad A.v(th)>=0.
L2=2 th|r|^2+2 d(th) (r=rhat+e). dL2/dth|_e=2S(-r,th), and S(r)-gradL2.v=S(-r). Condition where L2<=L1: S(-r,th)>=0.
Numerics half.py: slack for second hump g: ~0.25 at g=.2, 5.8 at g=1 (c=1).
E
cat > scripts/cond.py <<'E'
import numpy as np
import sys; sys.path.insert(0,sys.argv[1])
from half import par
rng=np.random.default_rng(0)
for c in [0.8,0.85,0.9,0.95,0.98,0.999,1.0]:
    a,t,M,lam=par(c)
    for f in [0.02,0.2,0.4,0.6,0.8,0.9,1.0]:
        t1=a*f; n=2000000
        th=t1*rng.random(n); R=rng.choice([1.,3.,6.,12.],n)*min(1,1.5*t1+0*1)
        e=(rng.uniform(-1,1,n)+1j*rng.uniform(-1,1,n))*R  # frame rotated so v1=1
        be=t1-th; v=np.exp(-1j*be); rh=1j*(v-1); r=rh+e
        eps=lambda x:(M-2)-(lam-2)*np.cos(x); d=lambda x:(lam-2)*np.sin(x)-(M-2)*x
        xi=e.real; A=t1*abs(e)**2+xi**3/3-eps(t1)*xi+d(t1); L2=2*th*abs(r)**2+2*d(th)
        rv=(r*np.conj(v)).real
        Sp=abs(r)**2+2*th*rv-eps(th); Sm=abs(r)**2-2*th*rv-eps(th)
        gA=2*t1*(e*np.conj(v)).real+(xi**2-eps(t1))*np.cos(be)
        K1=Sp-gA
        g=np.where(A<=L2,K1,Sm)
        i=np.argmin(g); both=np.argmin(np.where(A<=L2,A,9e9))
        print(c,round(t1,3),'min cond %.4f'%g[i],'th %.3f e %.3f %.3f A %.3f L2 %.3f K1 %.3f Sm %.3f'%(th[i],e[i].real,e[i].imag,A[i],L2[i],K1[i],Sm[i]),'frac bad %.2e'%np.mean(g<-1e-9),'min active A %.3f'%A[both], 'xi %.2f'%xi[both])
E
OMP_NUM_THREADS=1 python3 scripts/cond.py scripts
````

### TOOL RESULT  2026-12-29T20:33:54

````
0.8 0.05 min cond 0.0000 th 0.050 e 0.008 -0.001 A 0.250 L2 0.431 K1 0.000 Sm 4.310 frac bad 0.00e+00 min active A -3.863 xi -0.90
0.8 0.5 min cond 0.0002 th 0.500 e 0.283 -0.002 A 3.160 L2 4.196 K1 0.000 Sm 3.528 frac bad 0.00e+00 min active A -233.476 xi -8.99
0.8 0.999 min cond 0.0008 th 0.999 e -0.035 -0.018 A 3.482 L2 7.113 K1 0.001 Sm 2.188 frac bad 0.00e+00 min active A -453.802 xi -12.00
0.8 1.499 min cond 0.0010 th 1.499 e -7.831 -0.024 A -63.083 L2 191.981 K1 0.001 Sm 84.676 frac bad 0.00e+00 min active A -354.392 xi -12.00
0.8 1.998 min cond 0.0007 th 1.998 e -2.834 0.017 A 18.854 L2 38.916 K1 0.001 Sm 16.894 frac bad 0.00e+00 min active A -255.072 xi -12.00
0.8 2.248 min cond 0.0015 th 2.248 e 0.678 -0.029 A 1.444 L2 7.398 K1 0.001 Sm -6.067 frac bad 0.00e+00 min active A -207.273 xi -11.99
0.8 2.498 min cond -0.9292 th 1.812 e -1.067 -0.144 A 8.775 L2 8.758 K1 4.460 Sm -0.929 frac bad 1.15e-03 min active A -162.649 xi -12.00
0.85 0.052 min cond 0.0000 th 0.052 e 0.009 -0.002 A 0.212 L2 0.362 K1 0.000 Sm 3.490 frac bad 0.00e+00 min active A -3.294 xi -0.93
0.85 0.517 min cond 0.0004 th 0.517 e 0.485 0.010 A 3.332 L2 3.685 K1 0.000 Sm 2.728 frac bad 0.00e+00 min active A -250.411 xi -9.31
0.85 1.035 min cond 0.0003 th 1.035 e -0.982 -0.004 A 2.036 L2 7.889 K1 0.000 Sm 4.618 frac bad 0.00e+00 min active A -443.258 xi -12.00
0.85 1.552 min cond 0.0005 th 1.552 e -1.943 0.009 A 7.235 L2 18.338 K1 0.000 Sm 9.543 frac bad 0.00e+00 min active A -345.485 xi -12.00
0.85 2.069 min cond 0.0014 th 2.069 e -2.634 -0.036 A 16.644 L2 34.054 K1 0.001 Sm 15.670 frac bad 0.00e+00 min active A -249.115 xi -12.00
0.85 2.328 min cond 0.0007 th 2.328 e 0.085 -0.024 A 1.772 L2 4.045 K1 0.001 Sm -3.352 frac bad 0.00e+00 min active A -202.973 xi -12.00
0.85 2.587 min cond -1.1934 th 1.741 e -1.126 -0.279 A 8.203 L2 8.201 K1 4.595 Sm -1.193 frac bad 2.47e-03 min active A -159.202 xi -12.00
0.9 0.054 min cond 0.0000 th 0.054 e 0.044 -0.000 A 0.264 L2 0.292 K1 0.000 Sm 2.705 frac bad 0.00e+00 min active A -2.729 xi -0.97
0.9 0.538 min cond 0.0005 th 0.538 e -2.597 -0.010 A -6.795 L2 10.024 K1 0.001 Sm 11.837 frac bad 0.00e+00 min active A -273.112 xi -9.68
0.9 1.076 min cond 0.0002 th 1.076 e -0.311 -0.001 A 2.074 L2 4.899 K1 0.000 Sm 1.942 frac bad 0.00e+00 min active A -432.776 xi -12.00
0.9 1.614 min cond 0.0002 th 1.614 e -0.628 0.001 A 3.345 L2 6.431 K1 0.000 Sm 2.083 frac bad 0.00e+00 min active A -336.822 xi -12.00
0.9 2.152 min cond 0.0001 th 2.152 e 0.586 0.001 A 1.730 L2 5.452 K1 0.000 Sm -3.994 frac bad 0.00e+00 min active A -241.905 xi -12.00
0.9 2.422 min cond -0.4595 th 1.537 e -1.042 -0.137 A 6.225 L2 6.193 K1 4.410 Sm -0.459 frac bad 5.46e-04 min active A -196.574 xi -12.00
0.9 2.691 min cond -1.4513 th 1.766 e -1.042 -0.154 A 6.272 L2 6.271 K1 4.395 Sm -1.451 frac bad 4.50e-03 min active A -153.603 xi -12.00
0.95 0.056 min cond 0.0000 th 0.056 e -0.006 -0.000 A 0.094 L2 0.210 K1 0.000 Sm 1.859 frac bad 0.00e+00 min active A -2.076 xi -1.02
0.95 0.565 min cond 0.0005 th 0.565 e 0.472 -0.002 A 1.889 L2 2.238 K1 0.001 Sm 1.247 frac bad 0.00e+00 min active A -306.564 xi -10.17
0.95 1.13 min cond 0.0002 th 1.130 e -0.956 0.007 A 1.697 L2 5.385 K1 0.000 Sm 3.811 frac bad 0.00e+00 min active A -420.290 xi -12.00
0.95 1.694 min cond 0.0003 th 1.694 e -0.088 -0.010 A 1.820 L2 3.580 K1 0.000 Sm -0.035 frac bad 0.00e+00 min active A -326.020 xi -12.00
0.95 2.259 min cond -0.2314 th 1.304 e -0.949 -0.123 A 4.348 L2 4.346 K1 3.974 Sm -0.231 frac bad 3.61e-04 min active A -232.798 xi -12.00
0.95 2.542 min cond -0.9522 th 1.532 e -0.983 -0.113 A 4.717 L2 4.704 K1 4.190 Sm -0.952 frac bad 3.21e-03 min active A -188.152 xi -12.00
0.95 2.824 min cond -1.7483 th 1.783 e -1.107 -0.248 A 5.687 L2 5.659 K1 4.267 Sm -1.748 frac bad 8.08e-03 min active A -145.032 xi -12.00
0.98 0.059 min cond 0.0000 th 0.059 e -0.068 -0.000 A -0.010 L2 0.139 K1 0.000 Sm 1.192 frac bad 0.00e+00 min active A -1.509 xi -1.06
0.98 0.588 min cond 0.0001 th 0.588 e 0.251 
[... 2714 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:35:27

````
command:
cd /WORK/PC-9014119; cat >> notes.md <<'E'
## 21:25 cond.py: min(L1,L2) nearly works. Fails only where Sm<0 and L2 slightly < A. Fix: L2+kappa.
Better A: X'(xi)=min(xi^2,zs^2)-eps1^+, zs = pos root of z^2+2 th1 z=eps1 (0 if eps1<=0). Then Q<=A<=Q+4zs^3/3, Q=th1|e-zs v1|^2+m0, m0=d1+h(zs)>=0 (one-hump).
K1>=0 always for beta<=pi/2 (completion of squares). Small-theta disc (c=1) fix: subtract g(C'), C'=r+iv-i const on rises.
Need: C2: Sm<0 => A<=L2+kappa ; C1: K1<0 => A>=L2+kappa. scripts/gap.py measures both as function of theta.
E
cat > scripts/gap.py <<'E'
import numpy as np
import sys; sys.path.insert(0,sys.argv[1])
from half import par
rng=np.random.default_rng(0)
def one(c,f,clip=True,n=400000):
    a,t,M,lam=par(c); t1=a*f
    eps=lambda x:(M-2)-(lam-2)*np.cos(x); d=lambda x:(lam-2)*np.sin(x)-(M-2)*x
    e1=max(eps(t1),0.); zs=-t1+np.sqrt(t1*t1+e1); rho=zs if clip else 2*t1
    X=lambda x:np.where(abs(x)<rho,x**3/3,np.sign(x)*(rho**3/3+rho**2*(abs(x)-rho)))-e1*x
    out=[]
    for u in [0,0.02,0.05,0.1,0.15,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9]:
        th=t1*u; be=t1-th; v=np.exp(-1j*be); rh=1j*(v-1)
        f_=lambda r:(t1*abs(r-rh)**2+X((r-rh).real)+d(t1)-2*th*abs(r)**2-2*d(th))
        # C2: disc |r-th v|^2<th^2+eps
        R2=th*th+eps(th); c2=np.nan
        q=np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))
        if R2>0: c2=f_(th*v+np.sqrt(R2)*q).max()
        r=(rng.uniform(-1,1,n)+1j*rng.uniform(-1,1,n))*8
        e=r-rh; xi=e.real
        K1=abs(r)**2+2*th*(r*np.conj(v)).real-eps(th)-2*t1*(e*np.conj(v)).real-(np.minimum(xi**2,rho**2)-e1)*np.cos(be)
        c1=f_(r)[K1<0].min() if (K1<0).any() else np.inf
        out.append('%.2f:%.2f/%.2f'%(th,c2,c1))
    print('c',c,'th1 %.3f'%t1,'clip',clip,' '.join(out),flush=True)
for c in [0.8,0.9,0.98,1.0]:
    for f in [0.65,0.8,0.9,1.0]:
        for cl in [True,False]: one(c,f,cl)
E
OMP_NUM_THREADS=1 python3 scripts/gap.py scripts
````

### TOOL RESULT  2026-12-29T20:35:46

````
c 0.8 th1 1.624 clip True 0.00:nan/inf 0.03:nan/inf 0.08:nan/inf 0.16:nan/inf 0.24:nan/inf 0.32:nan/inf 0.49:nan/inf 0.65:nan/inf 0.81:nan/inf 0.97:nan/inf 1.14:nan/inf 1.30:-4.32/inf 1.46:-3.98/inf
c 0.8 th1 1.624 clip False 0.00:nan/inf 0.03:nan/inf 0.08:nan/inf 0.16:nan/inf 0.24:nan/inf 0.32:nan/inf 0.49:nan/inf 0.65:nan/inf 0.81:nan/inf 0.97:nan/inf 1.14:nan/inf 1.30:-4.32/inf 1.46:-3.98/inf
c 0.8 th1 1.998 clip True 0.00:nan/inf 0.04:nan/inf 0.10:nan/inf 0.20:nan/inf 0.30:nan/inf 0.40:nan/inf 0.60:nan/inf 0.80:nan/inf 1.00:nan/inf 1.20:-4.93/inf 1.40:-2.85/inf 1.60:-2.62/inf 1.80:-2.67/inf
c 0.8 th1 1.998 clip False 0.00:nan/inf 0.04:nan/inf 0.10:nan/inf 0.20:nan/inf 0.30:nan/inf 0.40:nan/inf 0.60:nan/inf 0.80:nan/inf 1.00:nan/inf 1.20:-4.93/inf 1.40:-2.85/inf 1.60:-2.63/inf 1.80:-2.67/inf
c 0.8 th1 2.248 clip True 0.00:nan/inf 0.04:nan/inf 0.11:nan/inf 0.22:nan/inf 0.34:nan/inf 0.45:nan/inf 0.67:nan/inf 0.90:nan/inf 1.12:nan/inf 1.35:-1.14/inf 1.57:-0.73/inf 1.80:-1.02/inf 2.02:-1.32/inf
c 0.8 th1 2.248 clip False 0.00:nan/inf 0.04:nan/inf 0.11:nan/inf 0.22:nan/inf 0.34:nan/inf 0.45:nan/inf 0.67:nan/inf 0.90:nan/inf 1.12:nan/inf 1.35:-1.22/inf 1.57:-0.83/inf 1.80:-1.07/inf 2.02:-1.33/inf
c 0.8 th1 2.498 clip True 0.00:nan/10.36 0.05:nan/10.92 0.12:nan/12.92 0.25:nan/inf 0.37:nan/inf 0.50:nan/inf 0.75:nan/inf 1.00:nan/inf 1.25:0.23/inf 1.50:2.21/inf 1.75:1.67/inf 2.00:0.82/inf 2.25:0.21/inf
c 0.8 th1 2.498 clip False 0.00:nan/inf 0.05:nan/inf 0.12:nan/inf 0.25:nan/inf 0.37:nan/inf 0.50:nan/inf 0.75:nan/inf 1.00:nan/inf 1.25:0.04/inf 1.50:1.74/inf 1.75:1.34/inf 2.00:0.68/inf 2.25:0.18/inf
c 0.9 th1 1.749 clip True 0.00:nan/inf 0.03:nan/inf 0.09:nan/inf 0.17:nan/inf 0.26:nan/inf 0.35:nan/inf 0.52:nan/inf 0.70:nan/inf 0.87:nan/inf 1.05:nan/inf 1.22:-2.57/inf 1.40:-2.39/inf 1.57:-2.41/inf
c 0.9 th1 1.749 clip False 0.00:nan/inf 0.03:nan/inf 0.09:nan/inf 0.17:nan/inf 0.26:nan/inf 0.35:nan/inf 0.52:nan/inf 0.70:nan/inf 0.87:nan/inf 1.05:nan/inf 1.22:-2.57/inf 1.40:-2.39/inf 1.57:-2.41/inf
c 0.9 th1 2.152 clip True 0.00:nan/inf 0.04:nan/inf 0.11:nan/inf 0.22:nan/inf 0.32:nan/inf 0.43:nan/inf 0.65:nan/inf 0.86:nan/inf 1.08:nan/inf 1.29:-0.74/inf 1.51:-0.87/inf 1.72:-1.24/inf 1.94:-1.52/inf
c 0.9 th1 2.152 clip False 0.00:nan/inf 0.04:nan/inf 0.11:nan/inf 0.22:nan/inf 0.32:nan/inf 0.43:nan/inf 0.65:nan/inf 0.86:nan/inf 1.08:nan/inf 1.29:-0.87/inf 1.51:-0.96/inf 1.72:-1.28/inf 1.94:-1.53/inf
c 0.9 th1 2.422 clip True 0.00:nan/7.77 0.05:nan/8.16 0.12:nan/9.71 0.24:nan/inf 0.36:nan/inf 0.48:nan/inf 0.73:nan/inf 0.97:nan/inf 1.21:1.26/inf 1.45:1.45/inf 1.70:0.63/inf 1.94:-0.16/inf 2.18:-0.68/inf
c 0.9 th1 2.422 clip False 0.00:nan/inf 0.05:nan/inf 0.12:nan/inf 0.24:nan/inf 0.36:nan/inf 0.48:nan/inf 0.73:nan/inf 0.97:nan/inf 1.21:0.84/inf 1.45:1.00/inf 1.70:0.37/inf 1.94:-0.27/inf 2.18:-0.70/inf
c 0.9 th1 2.691 clip True 0.00:nan/4.69 0.05:nan/4.46 0.13:nan/4.36 0.27:nan/4.49 0.40:nan/6.87 0.54:nan/inf 0.81:nan/inf 1.08:nan/inf 1.35:4.93/inf 1.61:3.99/inf 1.88:2.38/inf 2.15:1.06/inf 2.42:0.26/inf
c 0.9 th1 2.691 clip False 0.00:nan/5.43 0.05:nan/5.80 0.13:nan/inf 0.27:nan/inf 0.40:nan/inf 0.54:nan/inf 0.81:nan/inf 1.08:nan/inf 1.35:3.71/inf 1.61:2.99/inf 1.88:1.85/inf 2.15:0.86/inf 2.42:0.22/inf
c 0.98 th1 1.912 clip True 0.00:nan/inf 0.04:nan/inf 0.10:nan/inf 0.19:nan/inf 0.29:nan/inf 0.38:nan/inf 0.57:nan/inf 0.76:nan/inf 0.96:-0.14/inf 1.15:-0.16/inf 1.34:-0.48/inf 1.53:-0.78/inf 1.72:-0.98/inf
c 0.98 th1 1.912 clip False 0.00:nan/inf 0.04:nan/inf 0.10:nan/inf 0.19:nan/inf 0.29:nan/inf 0.38:nan/inf 0.57:nan/inf 0.76:nan/inf 0.96:-0.26/inf 1.15:-0.26/inf 1.34:-0.54/inf 1.53:-0.80/inf 1.72:-0.98/inf
c 0.98 th1 2.353 clip True 0.00:nan/4.59 0.05:nan/4.68 0.12:nan/5.27 0.24:nan/inf 0.35:nan/inf 0.47:nan/inf 0.71:nan/inf 0.94:2.52/inf 1.18:2.64/inf 1.41:1.66/inf 1.65:0.65/inf 1.88:-0.10/inf 2.12:-0.54/inf
c 0.98 th1 2.353 clip False 0.00:nan/inf 0.05:nan/inf 0.12:nan/inf 0.24:nan/inf 0.35:nan/inf 0.47:nan/inf 0.71:nan/inf 0.94:1.96/inf 1
[... 2622 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:36:09

````
command:
cd /WORK/PC-9014119; cat >> notes.md <<'E'
## 21:45 gap.py: constant kappa impossible (C2 needs 17, C1 allows ~0 at th1=pi). BUT y increases along every path, so L2+G(y), G nonincreasing is still valid.
Need per height y (real frame): max_{Sm<0}(A-L2) <= G(y) <= min_{K1<0}(A-L2). K1<0 only for theta<~0.5. scripts/gapy.py
E
cat > scripts/gapy.py <<'E'
import numpy as np
import sys; sys.path.insert(0,sys.argv[1])
from half import par
def one(c,f,rhof,n=160):
    a,t,M,lam=par(c); t1=a*f
    eps=lambda x:(M-2)-(lam-2)*np.cos(x); d=lambda x:(lam-2)*np.sin(x)-(M-2)*x
    e1=max(eps(t1),0.); zs=-t1+np.sqrt(t1*t1+e1); rho=max(zs,rhof*t1)
    X=lambda x:np.where(abs(x)<rho,x**3/3,np.sign(x)*(rho**3/3+rho**2*(abs(x)-rho)))-e1*x
    ys=np.arange(-7,7.01,.25); U=np.full(len(ys),-np.inf); L=np.full(len(ys),np.inf); aU=0*ys;aL=0*ys
    xs=np.linspace(-8,8,641)
    for th in np.linspace(0,t1,n):
        x,y=np.meshgrid(xs,ys); r=x+1j*y; V=np.exp(1j*th); rh=1j*(V-np.exp(1j*t1))
        e=r-rh; xi=(e*np.exp(-1j*t1)).real; rv=(r*np.conj(V)).real
        D=t1*abs(e)**2+X(xi)+d(t1)-2*th*abs(r)**2-2*d(th)
        Sm=abs(r)**2-2*th*rv-eps(th)
        K1=abs(r)**2+2*th*rv-eps(th)-2*t1*(e*np.conj(V)).real-(np.minimum(xi**2,rho**2)-e1)*np.cos(t1-th)
        u=np.where(Sm<0,D,-np.inf).max(1); l=np.where(K1<0,D,np.inf).min(1)
        aU=np.where(u>U,th,aU);U=np.maximum(U,u); aL=np.where(l<L,th,aL);L=np.minimum(L,l)
    print('c %.3f th1 %.3f rho %.2f'%(c,t1,rho))
    print('  '+' '.join('%.2f:%.2f(%.2f)/%.2f(%.2f)'%(y,u,p,l,q) for y,u,p,l,q in zip(ys,U,aU,L,aL) if np.isfinite(u) or np.isfinite(l)),flush=True)
for c in [1.0,0.98,0.9]:
    for f in [1.0,0.8]:
        for rf in [0,.5,2]: one(c,f,rf)
E
OMP_NUM_THREADS=1 python3 scripts/gapy.py scripts
````

### TOOL RESULT  2026-12-29T20:36:19

````
c 1.000 th1 3.142 rho 0.00
  -3.00:-43.83(3.14)/94.09(0.00) -2.75:-32.05(3.14)/79.18(0.00) -2.50:-24.54(3.14)/68.53(0.00) -2.25:-18.74(3.14)/59.58(0.00) -2.00:-14.22(3.14)/51.92(0.00) -1.75:-10.57(3.14)/45.13(0.00) -1.50:-7.57(3.14)/38.99(0.00) -1.25:-5.15(3.14)/33.42(0.00) -1.00:-3.24(3.14)/28.37(0.00) -0.75:-1.79(3.10)/23.79(0.00) -0.50:-0.70(2.75)/19.64(0.00) -0.25:17.30(0.59)/15.91(0.00) 0.00:17.54(0.77)/12.57(0.00) 0.25:16.66(0.87)/9.62(0.00) 0.50:15.44(0.99)/7.08(0.00) 0.75:13.95(1.11)/4.91(0.10) 1.00:12.29(1.11)/3.09(0.22) 1.25:10.48(1.21)/1.52(0.38) 1.50:8.51(1.24)/0.22(0.51) 1.75:6.36(1.30)/-0.81(0.53) 2.00:3.97(1.38)/-1.47(0.61) 2.25:1.42(1.42)/-1.69(0.65) 2.50:-1.38(1.48)/-1.21(0.61) 2.75:-4.49(1.56)/0.22(0.61) 3.00:-8.15(1.68)/3.38(0.53) 3.25:-12.18(1.76)/11.19(0.45) 3.50:-17.25(1.86)/inf(0.00) 3.75:-24.06(2.00)/inf(0.00) 4.00:-37.74(2.27)/inf(0.00)
c 1.000 th1 3.142 rho 1.57
  -3.00:-40.92(3.14)/inf(-0.00) -2.75:-30.63(3.14)/inf(-0.00) -2.50:-23.89(3.14)/74.61(0.00) -2.25:-18.45(3.14)/63.62(0.00) -2.00:-14.09(3.14)/52.57(0.00) -1.75:-10.52(3.14)/45.32(0.00) -1.50:-7.55(3.14)/39.03(0.00) -1.25:-5.14(3.14)/33.41(0.00) -1.00:-3.24(3.14)/28.37(0.00) -0.75:-1.79(3.10)/23.79(0.00) -0.50:-0.70(2.75)/19.64(0.00) -0.25:16.79(0.55)/15.91(0.00) 0.00:15.76(0.71)/-8.79(3.14) 0.25:14.09(0.87)/9.62(0.00) 0.50:12.37(0.93)/7.08(0.00) 0.75:10.59(1.03)/4.92(0.08) 1.00:8.72(1.11)/3.16(0.18) 1.25:6.76(1.17)/1.72(0.28) 1.50:4.83(1.21)/0.67(0.32) 1.75:2.73(1.30)/0.11(0.36) 2.00:0.55(1.34)/0.38(0.32) 2.25:-1.77(1.42)/2.49(0.49) 2.50:-4.22(1.46)/4.58(0.41) 2.75:-6.88(1.54)/10.95(0.34) 3.00:-9.88(1.60)/inf(0.00) 3.25:-13.34(1.72)/inf(0.00) 3.50:-17.74(1.86)/inf(0.00) 3.75:-24.12(2.00)/inf(0.00) 4.00:-37.69(2.27)/inf(0.00)
c 1.000 th1 3.142 rho 6.28
  -3.00:-40.16(3.14)/inf(-0.00) -2.75:-30.62(3.14)/inf(-0.00) -2.50:-23.89(3.14)/inf(-0.00) -2.25:-18.45(3.14)/inf(-0.00) -2.00:-14.09(3.14)/52.57(0.00) -1.75:-10.52(3.14)/45.32(0.00) -1.50:-7.55(3.14)/39.03(0.00) -1.25:-5.14(3.14)/33.41(0.00) -1.00:-3.24(3.14)/28.37(0.00) -0.75:-1.79(3.10)/23.79(0.00) -0.50:-0.70(2.75)/19.64(0.00) -0.25:16.79(0.55)/15.91(0.00) 0.00:15.73(0.67)/-41.18(3.14) 0.25:13.78(0.75)/9.62(0.00) 0.50:11.66(0.83)/7.08(0.00) 0.75:9.57(0.87)/4.92(0.08) 1.00:7.41(0.99)/3.16(0.18) 1.25:5.39(1.03)/1.72(0.28) 1.50:3.42(1.11)/0.67(0.32) 1.75:1.44(1.15)/0.11(0.36) 2.00:-0.57(1.24)/0.38(0.32) 2.25:-2.59(1.32)/inf(0.00) 2.50:-4.77(1.40)/inf(0.00) 2.75:-7.16(1.50)/inf(0.00) 3.00:-9.91(1.60)/inf(0.00) 3.25:-13.34(1.72)/inf(0.00) 3.50:-17.74(1.86)/inf(0.00) 3.75:-24.12(2.00)/inf(0.00) 4.00:-37.69(2.27)/inf(0.00)
c 1.000 th1 2.513 rho 0.00
  -1.75:-inf(-0.00)/36.67(0.00) -1.50:-inf(-0.00)/29.50(0.00) -1.25:-inf(-0.00)/24.38(0.00) -1.00:-9.15(2.51)/20.26(0.00) -0.75:-3.34(2.51)/16.63(0.00) -0.50:-1.26(2.51)/13.47(0.00) -0.25:9.66(0.44)/10.69(0.00) 0.00:8.98(0.02)/8.26(0.00) 0.25:6.28(0.70)/6.14(0.00) 0.50:4.75(0.82)/4.37(0.00) 0.75:3.18(0.87)/2.97(0.05) 1.00:1.60(0.98)/1.95(0.09) 1.25:-0.00(1.06)/1.37(0.16) 1.50:-1.67(1.11)/1.60(0.21) 1.75:-3.42(1.12)/4.07(0.14) 2.00:-5.24(1.20)/inf(0.00) 2.25:-7.23(1.28)/inf(0.00) 2.50:-9.38(1.36)/inf(0.00) 2.75:-11.81(1.44)/inf(0.00) 3.00:-14.62(1.53)/inf(0.00) 3.25:-18.01(1.66)/inf(0.00) 3.50:-22.30(1.80)/inf(0.00) 3.75:-28.17(1.98)/inf(0.00) 4.00:-40.03(2.26)/inf(0.00)
c 1.000 th1 2.513 rho 1.26
  -1.25:-inf(-0.00)/24.15(0.00) -1.00:-9.02(2.51)/19.39(0.00) -0.75:-3.33(2.51)/15.77(0.00) -0.50:-1.26(2.51)/12.70(0.00) -0.25:8.87(0.44)/10.07(0.00) 0.00:8.90(0.02)/7.84(0.00) 0.25:5.92(0.22)/5.99(0.00) 0.50:3.47(0.38)/4.45(0.00) 0.75:1.80(0.87)/3.20(0.00) 1.00:0.42(0.90)/2.60(0.00) 1.25:-0.95(0.90)/3.60(0.08) 1.50:-2.30(1.03)/inf(0.00) 1.75:-3.78(1.12)/inf(0.00) 2.00:-5.40(1.17)/inf(0.00) 2.25:-7.28(1.28)/inf(0.00) 2.50:-9.39(1.36)/inf(0.00) 2.75:-11.81(1.44)/inf(0.00) 3.00:-14.57(1.53)/inf(0.00) 3.25:-17.72(1.64)/inf(0.00) 3.50:-21.36(1.79)/inf(0.00) 3.75:-26.27(1.96)/inf(0.00) 4.00:-36.37(2.26)/inf(0.00)
c 1.000 th1 2.513 rho 5.03
  -1.00:-9.02(2.51)/inf(
[... 8809 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:36:35

````
command:
cd /WORK/PC-9014119; cat >> notes.md <<'E'
## 22:00 Better: G nonincreasing function of Y=y+k cos(theta), |k|<=1 (dY=sin th(1 -k th')du>=0 on every path). Test k=1: scripts/gapY.py
E
cat > scripts/gapY.py <<'E'
import numpy as np
import sys; sys.path.insert(0,sys.argv[1])
from half import par
def one(c,f,rhof,k=1.,n=121,pr=True,xs=np.linspace(-7,7,281),dy=.25):
    a,t,M,lam=par(c); t1=a*f
    eps=lambda x:(M-2)-(lam-2)*np.cos(x); d=lambda x:(lam-2)*np.sin(x)-(M-2)*x
    e1=max(eps(t1),0.); zs=-t1+np.sqrt(t1*t1+e1); rho=max(zs,rhof*t1)
    X=lambda x:np.where(abs(x)<rho,x**3/3,np.sign(x)*(rho**3/3+rho**2*(abs(x)-rho)))-e1*x
    ys=np.arange(-6,7.01,dy); U=np.full(len(ys),-np.inf); L=np.full(len(ys),np.inf); aU=0*ys;aL=0*ys
    for th in np.linspace(0,t1,n):
        x,y=np.meshgrid(xs,ys-k*np.cos(th)); r=x+1j*y; V=np.exp(1j*th); rh=1j*(V-np.exp(1j*t1))
        e=r-rh; xi=(e*np.exp(-1j*t1)).real; rv=(r*np.conj(V)).real
        D=t1*abs(e)**2+X(xi)+d(t1)-2*th*abs(r)**2-2*d(th)
        Sm=abs(r)**2-2*th*rv-eps(th)
        K1=abs(r)**2+2*th*rv-eps(th)-2*t1*(e*np.conj(V)).real-(np.minimum(xi**2,rho**2)-e1)*np.cos(t1-th)
        u=np.where(Sm<0,D,-np.inf).max(1); l=np.where(K1<-1e-9,D,np.inf).min(1)
        aU=np.where(u>U,th,aU);U=np.maximum(U,u); aL=np.where(l<L,th,aL);L=np.minimum(L,l)
    # G(Y) must be nonincreasing: need sup_{Y'>=Y}U <= inf_{Y'<=Y} L ; also G>=0
    SU=np.maximum(np.maximum.accumulate(U[::-1])[::-1],0); IL=np.minimum.accumulate(L); gap=IL-SU
    print('c %.3f th1 %.3f rho %.2f k %.1f margin %.3f at Y %.2f'%(c,t1,rho,k,gap.min(),ys[gap.argmin()]))
    if pr: print('  '+' '.join('%.2f:%.2f(%.2f)/%.2f(%.2f)'%(y,u,p,l,q) for y,u,p,l,q in zip(ys,U,aU,L,aL) if (np.isfinite(u) or np.isfinite(l)) and y>=-1),flush=True)
if __name__=="__main__":
    for rf in [0,.35,.5,2]: one(1.0,1.0,rf)
    for k in [.5,0.75]:
      for rf in [.35,.5]: one(1.0,1.0,rf,k,pr=False)
    for c in [1.,.99,.97,.93,.85]:
        for f in [1,.93,.85]: one(c,f,.5,pr=False)
E
OMP_NUM_THREADS=1 python3 scripts/gapY.py scripts
````

### TOOL RESULT  2026-12-29T20:36:39

````
c 1.000 th1 3.142 rho 0.00 k 1.0 margin -5.255 at Y 1.75
  -1.00:0.67(2.59)/52.03(0.00) -0.75:1.76(2.30)/45.13(0.00) -0.50:3.08(2.07)/38.99(0.00) -0.25:4.97(1.88)/33.47(0.00) 0.00:7.52(1.62)/28.40(0.00) 0.25:11.83(1.28)/23.79(0.00) 0.50:17.08(0.89)/19.64(0.00) 0.75:17.46(0.79)/15.91(0.03) 1.00:15.94(0.81)/12.57(0.00) 1.25:14.15(0.97)/9.62(0.10) 1.50:12.18(0.97)/6.93(0.37) 1.75:9.82(1.10)/4.57(0.47) 2.00:7.17(1.13)/2.48(0.52) 2.25:4.27(1.15)/0.79(0.60) 2.50:0.92(1.26)/-0.53(0.65) 2.75:-3.13(1.36)/-1.32(0.58) 3.00:-8.48(1.54)/-1.64(0.58) 3.25:-16.40(1.73)/-1.37(0.58) 3.50:-inf(0.00)/-0.26(0.55) 3.75:-inf(0.00)/1.89(0.50) 4.00:-inf(0.00)/6.13(0.45) 4.25:-inf(0.00)/16.60(0.34)
c 1.000 th1 3.142 rho 1.10 k 1.0 margin -3.274 at Y 1.50
  -1.00:0.64(2.59)/52.57(0.00) -0.75:1.67(2.30)/45.41(0.00) -0.50:2.89(2.07)/39.09(0.00) -0.25:4.55(1.86)/33.46(0.00) 0.00:6.83(1.62)/28.40(0.00) 0.25:10.89(1.28)/23.79(0.00) 0.50:16.13(0.76)/19.64(0.00) 0.75:16.36(0.65)/15.91(0.03) 1.00:14.55(0.71)/12.57(0.00) 1.25:12.45(0.76)/9.63(0.03) 1.50:10.31(0.86)/7.03(0.21) 1.75:7.87(0.94)/4.80(0.26) 2.00:5.29(1.02)/2.97(0.29) 2.25:2.48(1.15)/1.47(0.37) 2.50:-0.73(1.26)/0.54(0.31) 2.75:-4.51(1.36)/-0.02(0.52) 3.00:-9.43(1.49)/-0.20(0.50) 3.25:-16.72(1.73)/0.30(0.52) 3.50:-inf(0.00)/1.85(0.45) 3.75:-inf(0.00)/5.11(0.39) 4.00:-inf(0.00)/13.74(0.31)
c 1.000 th1 3.142 rho 1.57 k 1.0 margin -2.253 at Y 1.50
  -1.00:0.64(2.59)/52.57(0.00) -0.75:1.67(2.30)/45.41(0.00) -0.50:2.89(2.07)/39.09(0.00) -0.25:4.55(1.86)/33.46(0.00) 0.00:6.79(1.62)/28.40(0.00) 0.25:10.69(1.28)/23.79(0.00) 0.50:16.06(0.76)/19.64(0.00) 0.75:16.26(0.55)/15.91(0.03) 1.00:14.12(0.55)/12.57(0.00) 1.25:11.66(0.68)/9.63(0.03) 1.50:9.28(0.86)/7.03(0.21) 1.75:6.79(0.94)/4.80(0.26) 2.00:4.22(1.02)/2.97(0.29) 2.25:1.39(1.15)/1.47(0.37) 2.50:-1.68(1.26)/0.54(0.31) 2.75:-5.15(1.34)/0.06(0.34) 3.00:-9.63(1.49)/0.64(0.31) 3.25:-16.72(1.73)/3.06(0.42) 3.50:-inf(0.00)/5.74(0.39) 3.75:-inf(0.00)/13.85(0.26)
c 1.000 th1 3.142 rho 6.28 k 1.0 margin -1.944 at Y 1.25
  -1.00:0.64(2.59)/52.57(0.00) -0.75:1.67(2.30)/45.41(0.00) -0.50:2.89(2.07)/39.09(0.00) -0.25:4.55(1.86)/33.46(0.00) 0.00:6.79(1.62)/28.40(0.00) 0.25:10.69(1.28)/23.79(0.00) 0.50:16.06(0.76)/19.64(0.00) 0.75:16.26(0.55)/15.91(0.03) 1.00:14.12(0.55)/12.57(0.00) 1.25:11.57(0.58)/9.63(0.03) 1.50:8.94(0.79)/7.03(0.21) 1.75:6.35(0.86)/4.80(0.26) 2.00:3.60(0.94)/2.97(0.29) 2.25:0.86(1.02)/1.47(0.37) 2.50:-1.94(1.15)/0.54(0.31) 2.75:-5.25(1.34)/0.06(0.34) 3.00:-9.63(1.49)/0.64(0.31) 3.25:-16.72(1.73)/inf(0.00)
c 1.000 th1 3.142 rho 1.10 k 0.5 margin -5.087 at Y 1.25
c 1.000 th1 3.142 rho 1.57 k 0.5 margin -3.859 at Y 1.25
c 1.000 th1 3.142 rho 1.10 k 0.8 margin -4.166 at Y 1.50
c 1.000 th1 3.142 rho 1.57 k 0.8 margin -2.962 at Y 1.25
c 1.000 th1 3.142 rho 1.57 k 1.0 margin -2.253 at Y 1.50
c 1.000 th1 2.922 rho 1.46 k 1.0 margin -0.123 at Y 1.00
c 1.000 th1 2.670 rho 1.34 k 1.0 margin -0.631 at Y 1.00
c 0.990 th1 3.000 rho 1.50 k 1.0 margin 1.365 at Y 1.50
c 0.990 th1 2.790 rho 1.40 k 1.0 margin 2.765 at Y 2.25
c 0.990 th1 2.550 rho 1.28 k 1.0 margin 4.525 at Y 2.00
c 0.970 th1 2.896 rho 1.45 k 1.0 margin 2.321 at Y 2.50
c 0.970 th1 2.693 rho 1.35 k 1.0 margin 4.058 at Y 2.25
c 0.970 th1 2.462 rho 1.23 k 1.0 margin 6.694 at Y 1.75
c 0.930 th1 2.765 rho 1.38 k 1.0 margin 4.143 at Y 2.25
c 0.930 th1 2.572 rho 1.29 k 1.0 margin 7.563 at Y 2.00
c 0.930 th1 2.350 rho 1.18 k 1.0 margin 11.804 at Y 1.25
c 0.850 th1 2.587 rho 1.29 k 1.0 margin 9.639 at Y 1.75
c 0.850 th1 2.406 rho 1.20 k 1.0 margin 15.210 at Y 1.25
c 0.850 th1 2.199 rho 1.10 k 1.0 margin inf at Y -6.00
````

### TOOL CALL Bash  2026-12-29T20:37:34

````
command:
cd /WORK/PC-9014119; cat >> notes.md <<'E'
## 22:20 gapY.py: with G(Y), Y=y+cos th, works for c<=.99 with X clipped at th1/2. For c->1 use slack: hold gives Sm+|G'|sin th, descent 2(Sm+|G'| sin th).
So C2': Sm+gamma sin th*1{Y<Y0}<0 => A<=L2+G, G=gamma(Y0-Y)_+, gamma~4,Y0~2.55. C1: K1<0 => A>=L2+G.
X' := xi^2-eps1^+ for |xi|<=zs, max(zs^2,2rho|xi|-rho^2)-eps1^+ beyond (tangent, quadratics only), rho<=th1.  scripts/t2.py
E
cat > scripts/t2.py <<'E'
import numpy as np
import sys; sys.path.insert(0,sys.argv[1])
from half import par
def Xfun(rho,zs,e1):
    m=(rho**2+zs**2)/(2*rho)
    Xp=lambda x:np.where(abs(x)<=zs,x*x,np.maximum(zs**2,2*rho*abs(x)-rho**2))-e1
    def X(x):
        b=abs(x)
        return np.sign(x)*(np.where(b<=zs,b**3/3,zs**3/3+zs**2*(b-zs)+rho*np.maximum(b-m,0)**2)-e1*b)
    return X,Xp
def one(c,t1,rho,gam,Y0,n=101,xs=np.linspace(-6.5,6.5,131),ys=np.linspace(-6.5,6.5,131)):
    a,t,M,lam=par(c)
    eps=lambda x:(M-2)-(lam-2)*np.cos(x); d=lambda x:(lam-2)*np.sin(x)-(M-2)*x
    e1=max(eps(t1),0.); zs=-t1+np.sqrt(t1*t1+e1); rho=max(rho,zs)
    X,Xp=Xfun(rho,zs,e1); x,y=np.meshgrid(xs,ys); r=x+1j*y
    b1=(np.inf,);b2=(np.inf,)
    for th in np.linspace(0,t1,n):
        V=np.exp(1j*th); rh=1j*(V-np.exp(1j*t1)); e=r-rh; xi=(e*np.exp(-1j*t1)).real; rv=(r*np.conj(V)).real
        Y=y+np.cos(th); G=gam*np.maximum(Y0-Y,0)
        D=t1*abs(e)**2+X(xi)+d(t1)-2*th*abs(r)**2-2*d(th)-G
        Sm=abs(r)**2-2*th*rv-eps(th)+gam*np.sin(th)*(Y<Y0)
        K1=abs(r)**2+2*th*rv-eps(th)-2*t1*(e*np.conj(V)).real-Xp(xi)*np.cos(t1-th)
        u=np.where(Sm<0,-D,np.inf); l=np.where(K1<-1e-9,D,np.inf)
        i=u.argmin(); 
        if u.flat[i]<b2[0]: b2=(u.flat[i],th,x.flat[i],y.flat[i])
        i=l.argmin()
        if l.flat[i]<b1[0]: b1=(l.flat[i],th,x.flat[i],y.flat[i])
    return b1,b2
if __name__=="__main__":
    f=lambda b:'['+' '.join('%.2f'%q for q in b)+']'
    for rho in [1.,1.5,2,2.5]:
      for g in [4,5]:
        for Y0 in [2.5]:
            b1,b2=one(1.,np.pi,rho,g,Y0); print('c1 pi rho',rho,'g',g,'Y0',Y0,'C1',f(b1),'C2',f(b2),flush=True)
    for c in [1,.98,.93,.85,.8]:
        a=par(c)[0]
        for t1 in [a,a-.3,a-.6,a-.9,a-1.2]:
            b1,b2=one(c,t1,1.5,4,2.5); print('c %.2f t1 %.2f'%(c,t1),'C1',f(b1),'C2',f(b2),flush=True)
E
OMP_NUM_THREADS=1 python3 scripts/t2.py scripts
````

### TOOL RESULT  2026-12-29T20:37:36

````
c1 pi rho 1.0 g 4 Y0 2.5 C1 [0.15 0.35 0.60 1.80] C2 [1.90 1.26 1.10 2.20]
c1 pi rho 1.0 g 5 Y0 2.5 C1 [0.15 0.35 0.60 1.80] C2 [1.90 1.26 1.10 2.20]
c1 pi rho 1.5 g 4 Y0 2.5 C1 [-0.37 0.31 0.50 1.90] C2 [2.03 1.26 1.10 2.20]
c1 pi rho 1.5 g 5 Y0 2.5 C1 [-0.37 0.31 0.50 1.90] C2 [2.03 1.26 1.10 2.20]
c1 pi rho 2 g 4 Y0 2.5 C1 [-1.28 0.53 0.50 2.00] C2 [1.70 1.26 1.10 2.20]
c1 pi rho 2 g 5 Y0 2.5 C1 [-1.28 0.53 0.50 2.00] C2 [1.70 1.26 1.10 2.20]
c1 pi rho 2.5 g 4 Y0 2.5 C1 [-1.62 0.63 0.60 2.20] C2 [1.10 1.26 1.10 2.20]
c1 pi rho 2.5 g 5 Y0 2.5 C1 [-1.62 0.63 0.60 2.20] C2 [1.10 1.26 1.10 2.20]
c 1.00 t1 3.14 C1 [-0.37 0.31 0.50 1.90] C2 [2.03 1.26 1.10 2.20]
c 1.00 t1 2.84 C1 [0.43 0.20 0.70 1.30] C2 [4.55 1.14 0.80 2.10]
c 1.00 t1 2.54 C1 [0.20 0.00 1.00 1.00] C2 [6.12 1.14 0.90 2.10]
c 1.00 t1 2.24 C1 [inf] C2 [7.04 1.14 0.90 2.10]
c 1.00 t1 1.94 C1 [inf] C2 [6.39 1.15 0.10 2.10]
c 0.98 t1 2.94 C1 [0.82 0.26 0.60 1.40] C2 [4.82 1.26 0.90 2.20]
c 0.98 t1 2.64 C1 [1.83 0.00 0.90 1.00] C2 [8.15 1.24 0.70 2.20]
c 0.98 t1 2.34 C1 [inf] C2 [9.39 1.26 0.90 2.20]
c 0.98 t1 2.04 C1 [inf] C2 [9.43 1.22 0.30 2.20]
c 0.98 t1 1.74 C1 [inf] C2 [7.14 1.25 0.00 2.20]
c 0.93 t1 2.77 C1 [2.33 0.14 0.80 1.10] C2 [7.67 1.35 1.00 2.30]
c 0.93 t1 2.47 C1 [inf] C2 [10.99 1.36 1.00 2.30]
c 0.93 t1 2.17 C1 [inf] C2 [12.47 1.32 0.80 2.30]
c 0.93 t1 1.87 C1 [inf] C2 [10.38 1.32 -0.20 2.30]
c 0.93 t1 1.57 C1 [inf] C2 [7.09 1.30 0.10 2.30]
c 0.85 t1 2.59 C1 [6.05 0.00 1.20 0.80] C2 [11.86 1.42 1.10 2.40]
c 0.85 t1 2.29 C1 [inf] C2 [13.99 2.13 0.30 0.60]
c 0.85 t1 1.99 C1 [inf] C2 [13.71 1.97 0.10 0.70]
c 0.85 t1 1.69 C1 [inf] C2 [10.34 1.33 -0.10 2.30]
c 0.85 t1 1.39 C1 [inf] C2 [7.02 1.32 0.30 2.30]
c 0.80 t1 2.50 C1 [inf] C2 [13.34 2.12 0.50 0.60]
c 0.80 t1 2.20 C1 [inf] C2 [14.57 2.18 0.40 0.40]
c 0.80 t1 1.90 C1 [inf] C2 [14.27 1.88 0.10 0.70]
c 0.80 t1 1.60 C1 [inf] C2 [10.23 1.33 0.10 2.30]
c 0.80 t1 1.30 C1 [inf] C2 [inf]
````

### TOOL CALL Bash  2026-12-29T20:37:44

````
command:
cd /WORK/PC-9014119; cat >> notes.md <<'E'
## 22:35 t2.py: WORKS numerically: rho=1, gamma=4, Y0=2.5 gives C1>=.15, C2>=1.9 at c=1, bigger for c<1. Tune Y0.
E
cat > scripts/tune.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from t2 import one
from half import par
from concurrent.futures import ProcessPoolExecutor
def job(p):
    rho,g,Y0=p; w1=w2=9e9
    for c in [1,.99]:
        a=par(c)[0]
        for t1 in np.linspace(1.9,a,8):
            b1,b2=one(c,t1,rho,g,Y0,n=61); w1=min(w1,b1[0]);w2=min(w2,b2[0])
    return p,w1,w2
if __name__=="__main__":
    J=[(r,g,Y) for r in [.8,1.,1.2,1.4] for g in [3.2,3.6,4,4.5] for Y in [2.0,2.2,2.3,2.4]]
    with ProcessPoolExecutor(12) as ex: R=list(ex.map(job,J))
    R.sort(key=lambda q:-min(q[1],q[2]))
    for q in R[:14]: print(q[0],'C1 %.3f C2 %.3f'%q[1:])
E
time OMP_NUM_THREADS=1 python3 scripts/tune.py scripts
````

### TOOL RESULT  2026-12-29T20:37:48

````
(1.0, 3.2, 2.4) C1 0.205 C2 0.451
(1.0, 3.6, 2.4) C1 0.205 C2 0.451
(1.0, 4, 2.4) C1 0.205 C2 0.451
(1.0, 4.5, 2.4) C1 0.205 C2 0.451
(1.2, 3.2, 2.4) C1 0.104 C2 0.558
(1.2, 3.6, 2.4) C1 0.104 C2 0.558
(1.2, 4, 2.4) C1 0.104 C2 0.558
(1.2, 4.5, 2.4) C1 0.104 C2 0.558
(0.8, 3.2, 2.4) C1 0.014 C2 0.243
(0.8, 3.6, 2.4) C1 0.014 C2 0.243
(0.8, 4, 2.4) C1 0.014 C2 0.243
(0.8, 4.5, 2.4) C1 0.014 C2 0.243
(1.4, 3.2, 2.4) C1 -0.223 C2 0.576
(1.4, 3.6, 2.4) C1 -0.223 C2 0.576

real	0m3.906s
user	0m30.812s
sys	0m8.223s
````

### TOOL CALL Bash  2026-12-29T20:39:31

````
command:
cd /WORK/PC-9014119; cat >> notes.md <<'E'
## 23:00 PROOF STRUCTURE (all c in [.8,1)):
Lambda=min(A,L2+G), G=2.. gamma(Y0-Y)_+, Y=y+cos th. S(1+th')-dA=(1+th')K1; S(1+th')-d(L2+G)=(1-th')[Sm+|G'|sin th].
X' = xi^2-eps1^+ (|xi|<=zs), max(zs^2,2rho|xi|-rho^2)-eps1^+ beyond; rho term only if th1>1.8. O(r0)=2b0.r0-X odd. zs^2+2th1 zs=eps1^+.
P0 (beta<=pi/2): K1>=0: need 1.5u^2>=p^2+q^2u, u=1-cos b,p=sin b-b cos b<=u, q^2<=u/2. Analytic. Needs M<=2.5.
P2: m0=d1+h(zs)>=0: decreasing in th1 (envelope: m0'=-2th1 zs-(lam-2) sin th1 zs), =0 at th1=a. If eps1<=0, d>=0.
A>=0: xi>=0: A>=th1|e-zs|^2+m0; xi<0: th1 xi^2-rho(|xi|-m)^2>=0 as rho<=th1.
Interval checks in (s,th1,th): P1 (th1 in[pi/2,1.8], K1>=0), C1, C2 (I: Y>=Y0; II: Y<Y0, only where gamma sin th<th^2+eps) by S-lemma discriminants. scripts/slem.py
E
cat > scripts/slem.py <<'E'
import numpy as np, sys
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import minimize
rho,gam,Y0=[float(x) for x in sys.argv[1:4]]
def P(s):
    c=np.sqrt(1-s*s);t=s/c;a=np.pi-np.arcsin(s)
    return c,t,a,t*t*(a+t/3)/(a+t),2*a*t/c+2*t**3/(3*c*(a+t))  # M-2, lam-2
def common(s,t1,th):
    c,t,a,M2,l2=P(s); e1=max(M2-l2*np.cos(t1),0); z=-t1+np.sqrt(t1*t1+e1); m=(rho**2+z*z)/2/rho
    b=t1-th;return M2,l2,e1,z,m,np.cos(b),np.sin(b),l2*np.sin(t1)-M2*t1,l2*np.sin(th)-M2*th,M2-l2*np.cos(th)
# quadratics as arrays [axi,aeta,bxi,beta,k]: a x^2 + 2b x + k
R2=lambda C,S:np.array([1,1,S,-(1-C),2*(1-C)])
RV=lambda C,S:np.array([0,0,C/2,-S/2,S])
def YY(t1,th): return np.array([0,0,np.sin(t1)/2,np.cos(t1)/2,2*np.cos(th)-np.cos(t1)])
one=np.array([0,0,0,0,1.])
def val(F):
    if min(F[0],F[1])<=1e-6: return -1e3+min(F[0],F[1],0)
    return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
def K1q(s,t1,th,nu,r):
    M2,l2,e1,z,m,C,S,d1,d,ep=common(s,t1,th)
    return R2(C,S)+2*th*RV(C,S)-ep*one-2*t1*(RV(C,S)-S*one)+abs(C)*(-e1*one+nu*np.array([0,0,-r,0,-r*r]))
def C1(s,t1,th,G,p):
    M2,l2,e1,z,m,C,S,d1,d,ep=common(s,t1,th)
    Al=np.array([t1-rho,t1,-t1*z-rho*m,0,d1-rho*m*m])
    F=Al-2*th*R2(C,S)-2*d*one-(gam*(Y0*one-YY(t1,th)) if G else 0)+p[0]**2*K1q(s,t1,th,np.sin(p[1])**2,rho)
    return val(F)
def C2(s,t1,th,II,right,p):
    M2,l2,e1,z,m,C,S,d1,d,ep=common(s,t1,th)
    Au=np.array([t1,t1,-t1*z,0,2/3*z**3+d1])
    q=p[2]**2
    if right: Au=Au+rho*np.array([1,0,-m,0,m*m])
    else: Au=Au+rho*np.array([0,0,q,0,2*q*m+q*q])
    D=Y0*one-YY(t1,th); Sm=R2(C,S)-2*th*RV(C,S)-ep*one
    F=2*th*R2(C,S)+2*d*one-Au+p[0]**2*(Sm+(gam*np.sin(th)*one if II else 0))+(gam*D if II else 0)+(-1 if II else 1)*p[1]**2*D
    F=F-(q*q*0+(p[3]**2))*(np.array([0,0,.5,0,-m]) if right else np.array([0,0,-.5,0,m]))
    return val(F)
def best(f,n,starts):
    b=-1e9
    for x0 in starts:
        o=minimize(lambda p:-f(p),x0,method='Nelder-Mead',options=dict(maxiter=400,xatol=1e-3,fatol=1e-3)); 
        if -o.fun>b: b=-o.fun;bp=o.x
    return b,bp
def job(a_):
    s,t1=a_; a=P(s)[2]; out={}
    def upd(k,v,th,p):
        if k not in out or v<out[k][0]: out[k]=(v,s,t1,th,tuple(np.round(p**2,2)))
    if t1<=1.8:
        for th in np.linspace(0,max(t1-np.pi/2,0),6): upd('P1',val(K1q(s,t1,th,0,0)),th,np.zeros(1))
    if t1>=1.8:
        for th in np.linspace(0,t1-np.pi/2,25):
            for G in (0,1):
                v,p=best(lambda p:C1(s,t1,th,G,p),2,[(1.,.5),(2.,1.)]); upd('C1_%d'%G,v,th,p)
        for th in np.linspace(0,t1,30):
            M2,l2,e1,z,m,C,S,d1,d,ep=common(s,t1,th)
            for II in (0,1):
                rad=th*th+ep
                if rad<=0 or (II and gam*np.sin(th)>=rad): continue
                if not II and th*np.sin(th)+np.sqrt(rad)+np.cos(th)<Y0: continue
                for right in (0,1):
                    v,p=best(lambda p:C2(s,t1,th,II,right,p),4,[(1.5,.5,.8,.1),(2.,1.5,0,1)]); upd('C2_%d%d'%(II,right),v,th,p)
    return out
if __name__=="__main__":
    J=[(s,t1) for s in [0,.05,.1,.2,.35,.6] for t1 in np.append(np.linspace(1.5708,1.8,3),np.linspace(1.8,P(s)[2],8))]
    tot={}
    with ProcessPoolExecutor(12) as ex:
        for o in ex.map(job,J):
            for k,v in o.items():
                if k not in tot or v[0]<tot[k][0]: tot[k]=v
    for k in sorted(tot): print(k,'%.3f'%tot[k][0],'s %.2f th1 %.3f th %.3f'%tot[k][1:4],tot[k][4])
E
(OMP_NUM_THREADS=1 timeout 300 python3 scripts/slem.py 1 4 2.5; OMP_NUM_THREADS=1 timeout 300 python3 scripts/slem.py 1 4 2.45)
````

### TOOL RESULT  2026-12-29T20:40:11

````
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
C1_0 0.134 s 0.00 th1 3.142 th 0.327 (np.float64(1.82), np.float64(2.47))
C1_1 0.230 s 0.00 th1 2.375 th 0.000 (np.float64(3.74), np.float64(2.47))
C2_00 1.499 s 0.00 th1 3.142 th 1.192 (np.float64(3.66), np.float64(12.86), np.float64(1.48), np.float64(0.0))
C2_01 5.302 s 0.00 th1 1.800 th 1.117 (np.float64(1.07), np.float64(4.79), np.float64(0.26), np.float64(0.0))
C2_10 10.698 s 0.00 th1 3.142 th 2.167 (np.float64(2.32), np.float64(0.0), np.float64(0.21), np.float64(0.0))
C2_11 9.330 s 0.00 th1 1.992 th 1.992 (np.float64(0.45), np.float64(0.0), np.float64(4.1), np.float64(0.0))
P1 0.266 s 0.00 th1 1.800 th 0.000 (np.float64(0.0),)
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F[2]**2/F[0]-F[3]**2/F[1]
/WORK/PC-9014119/scripts/slem.py:18: RuntimeWarning: overflow encountered in scalar power
  return F[4]-F
[... 666 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:40:57

````
command:
cd /WORK/PC-9014119; date -u; cat >> notes.md <<'E'
## 23:20 slem.py: ALL S-lemma checks feasible at rho=1,gam=4,Y0=2.5 (min margins C1 .13, C2 .9-1.5, P1 .27; worst s=0). Next: finite multiplier list + interval B&B in (delta=pi-a, th1, th) -> out/verify.py
Trivial parts: C2 II for th<=1.4 (4 sin th>=th^2, eps<=0 as s/(2a)<=.1201<cos1.4); C2 I for th<=1 (Y<=th+th sin th+cos th<2.5).
E
cat > scripts/cands.py <<'E'
# greedy finite multiplier lists. val vectorised over sample points (s,t1,th) for candidate p
import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import minimize
rho,gam,Y0=1.,4.,2.5
def F(kind,D,T1,TH,p):
    s=np.sin(D);c=np.cos(D);t=s/c;a=np.pi-D
    M2=t*t*(a+t/3)/(a+t);l2=2*a*t/c+2*t**3/(3*c*(a+t))
    e1=np.maximum(M2-l2*np.cos(T1),0);z=e1/(T1+np.sqrt(T1*T1+e1));m=(rho**2+z*z)/2/rho
    b=T1-TH;C=np.cos(b);S=np.sin(b);d1=l2*np.sin(T1)-M2*T1;d=l2*np.sin(TH)-M2*TH;ep=M2-l2*np.cos(TH)
    st=np.sin(T1);ct=np.cos(T1)
    # D = Y0-Y = k0 - st*xi - ct*eta
    k0=Y0-2*np.cos(TH)+ct
    if kind[0]=='A': # C1; kind[1]='0' (Y>=Y0) or '1' (Y<=Y0); p=tau,nu,sig
        tau,nu,sg=p; g=(gam+sg) if kind[1]=='1' else -sg
        # F=Al-L2-g*D+tau*K
        ax=T1-rho-2*TH+tau; ay=T1-2*TH+tau
        n=-C*nu
        bx=-T1*z-rho*m-2*TH*S+g*st/2+tau*(S+TH*C-T1*C-n*rho)
        by=2*TH*(1-C)+g*ct/2+tau*(-(1-C)-TH*S+T1*S)
        k=d1-rho*m*m-4*TH*(1-C)-2*d-g*k0+tau*(2*(1-C)+2*TH*S-ep+C*e1-n*rho*rho)
    else: # C2; kind[1]: '0' Y>=Y0, '1' Y<=Y0; kind[2]: '0' xi<=m, '1' xi>=m ; p=tau,sig,q,w
        tau,sg,q,w=p; II=kind[1]=='1'; R=kind[2]=='1'
        g=gam-sg if II else sg    # +g*D
        ax=2*TH-T1+tau-(rho if R else 0); ay=2*TH-T1+tau
        bx=2*TH*S+T1*z+tau*(S-TH*C)-g*st/2
        by=-2*TH*(1-C)+tau*(-(1-C)+TH*S)-g*ct/2
        k=4*TH*(1-C)+2*d-2/3*z**3-d1+tau*(2*(1-C)-2*TH*S-ep+(gam*np.sin(TH) if II else 0))+g*k0
        if R: bx=bx+rho*m-w/2; k=k-rho*m*m+w*m
        else: bx=bx-rho*q+w/2; k=k-rho*(2*q*m+q*q)-w*m
    v=k-bx*bx/ax-by*by/ay
    return np.where((ax>.02)&(ay>.02),v,-1e3+np.minimum(np.minimum(ax,ay),0))
def pts(kind,n):
    D,T1,TH=np.meshgrid(np.array([0,.03,.08,.16,.3,.45,.6435]),np.linspace(1.8,np.pi,n),np.linspace(0,1,n),indexing='ij')
    a=np.pi-D; T1=1.8+(a-1.8)*(T1-1.8)/(np.pi-1.8)
    if kind[0]=='A': TH=TH*(T1-np.pi/2)
    else:
        lo=1.4 if kind[1]=='1' else 1.0; TH=lo+TH*(T1-lo)
    D,T1,TH=[q.ravel() for q in (D,T1,TH)]
    if kind[0]=='B':
        s=np.sin(D);c=np.cos(D);t=s/c;a=np.pi-D
        M2=t*t*(a+t/3)/(a+t);l2=2*a*t/c+2*t**3/(3*c*(a+t));rad=TH**2+M2-l2*np.cos(TH)
        k=rad>-.02
        if kind[1]=='1': k&=gam*np.sin(TH)<rad+.05
        else: k&=TH*np.sin(TH)+np.sqrt(np.maximum(rad,0))+np.cos(TH)>Y0-.05
        D,T1,TH=D[k],T1[k],TH[k]
    return D,T1,TH
def opt(a):
    kind,D,T1,TH=a; n=3 if kind[0]=='A' else 4
    f=lambda x:-float(F(kind,D,T1,TH,[x[0]**2,np.sin(x[1])**2,x[2]**2] if n==3 else x**2))
    best=None
    for x0 in ([1.3,.7,.3,.3],[2,1.2,.8,.7],[1.5,2,.9,.1]):
        o=minimize(f,np.array(x0[:n]),method='Nelder-Mead',options=dict(maxiter=500))
        if best is None or o.fun<best.fun: best=o
    x=best.x; p=[x[0]**2,np.sin(x[1])**2,x[2]**2] if n==3 else list(x**2)
    return np.maximum(np.round(np.array(p)*20)/20,0),-best.fun
if __name__=="__main__":
    with ProcessPoolExecutor(12) as ex:
        for kind in ['A0','A1','B00','B01','B10','B11']:
            D,T1,TH=pts(kind,9); R=list(ex.map(opt,[(kind,x,y,z) for x,y,z in zip(D,T1,TH)],chunksize=8))
            om=min(r[1] for r in R); P=sorted({tuple(r[0]) for r in R})
            fD,fT,fH=pts(kind,25); V=np.array([F(kind,fD,fT,fH,p) for p in P])
            print(kind,'pts',len(D),'opt min margin %.3f'%om,'full-set margin %.3f'%V.max(0).min())
            cur=np.full(V.shape[1],-1e9); ch=[]; cap=2*om
            for it in range(10):
                sc=np.minimum(np.maximum(cur,V),cap); sc=np.maximum(sc,-5).mean(1); i=sc.argmax(); ch.append(P[i]); cur=np.maximum(cur,V[i])
                if cur.min()>.6*om: break
            print('   ',len(ch),'margin %.3f'%cur.min(),[tuple(float(round(v,2)) for v in c) for c in ch],flush=True)
E
time OMP_NUM_THREADS=1 python3 scripts/cands.py
````

### TOOL RESULT  2026-12-29T20:41:10

````
Tue Dec 29 20:40:57 UTC 2026
A0 pts 567 opt min margin 0.151 full-set margin 0.131
    4 margin 0.105 [(2.85, 1.0, 0.0), (1.55, 1.0, 0.0), (3.3, 1.0, 0.0), (2.05, 1.0, 0.0)]
A1 pts 567 opt min margin 0.214 full-set margin 0.179
    4 margin 0.165 [(2.9, 1.0, 0.0), (0.9, 1.0, 0.0), (5.6, 1.0, 0.0), (1.45, 1.0, 0.0)]
B00 pts 461 opt min margin 1.665 full-set margin 1.388
    2 margin 1.084 [(2.8, 11.0, 0.55, 0.0), (2.8, 11.05, 1.5, 0.0)]
B01 pts 461 opt min margin 5.298 full-set margin -19.205
    10 margin -34.857 [(1.2, 8.75, 2.85, 0.0), (2.0914772430916743e+91, 2.3406929838728137e+91, 1.923867667042655e+92, 3.8645128485545505e+91), (0.95, 6.35, 257.35, 7.1), (0.6, 5.7, 2.4, 0.0), (1.3, 6.1, 3.65, 0.0), (0.0, 4.95, 0.0, 0.0), (0.85, 5.8, 55.8, 4.3), (1.1448743705225825e+100, 2.45281206836217e+100, 4.872732812558311e+99, 6.182660530400856e+95), (0.9, 6.05, 1233.4, 5.75), (1.6885375353252446e+88, 2.263498513111565e+88, 1.434900063317618e+88, 3.425351995398392e+88)]
B10 pts 268 opt min margin 10.840 full-set margin 10.656
    3 margin 10.187 [(0.85, 0.0, 0.0, 0.0), (1.9509416049776485e+63, 8.451896121164963e+59, 3.8961586156102083e+30, 3.8499968273552126e+63), (3.0, 0.0, 0.0, 0.0)]
B11 pts 268 opt min margin 9.212 full-set margin 9.212
    4 margin 9.204 [(1.1, 0.0, 15.15, 0.0), (0.15, 0.0, 1075.95, 6.85), (0.0, 0.0, 0.0, 4.2), (1.0, 0.0, 296.1, 7.45)]

real	0m12.918s
user	2m4.988s
sys	0m0.362s
````

### TOOL CALL Bash  2026-12-29T20:42:32

````
command:
cd /WORK/PC-9014119; cat >> notes.md <<'E'
## 23:35 (session clock ~15 min real) CLEAN IDENTITY: D(r,th)=th|r|^2+2b(th).r+d(th), b=(e^{ith}-1)-i th e^{ith}, b'=th v, b.v=1-cos th; L+D'=(1+th')S. So int L = D(r0,th1)+int(1+th')S.
D(r0,th1)=O(r0)+A(r0). X bounds, A>=0, m0, P0 all proved by hand (q^2/u=2[b cos(b/2)-sin(b/2)]^2, concave, <.38). rho>=zs not needed (m>=zs by AM-GM). M<=2.5 by hand.
cands.py: nu=1,w=0 suffice; C1 sig=0. C1 needs only tau in ~{.9..5.6}; C2 (tau,sig,q) few. P1 on th in[0,.23].
E
mkdir -p out/src out/runs
cat > out/src/iv.py <<'E'
E
rm out/src/iv.py
cat > scripts/bb.py <<'E'
import numpy as np, sys, time
class I:
    """vector intervals, every operation rounded outward by one ulp"""
    __slots__=('l','h')
    def __init__(s,l,h=None): s.l=np.asarray(l,float); s.h=s.l if h is None else np.asarray(h,float)
    def __neg__(s): return I(-s.h,-s.l)
    def __add__(s,o): o=w(o); return I(dn(s.l+o.l),up(s.h+o.h))
    __radd__=__add__
    def __sub__(s,o): o=w(o); return I(dn(s.l-o.h),up(s.h-o.l))
    def __rsub__(s,o): return w(o)-s
    def __mul__(s,o):
        o=w(o); a=s.l*o.l;b=s.l*o.h;c=s.h*o.l;d=s.h*o.h
        return I(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def inv(s):
        assert np.all(s.l>0); return I(dn(1/s.h),up(1/s.l))
    def __truediv__(s,o): return s*w(o).inv()
    def sq(s):
        a=np.abs(s.l);b=np.abs(s.h); mx=np.maximum(a,b); mn=np.where((s.l<=0)&(s.h>=0),0,np.minimum(a,b))
        return I(np.maximum(dn(mn*mn),0),up(mx*mx))
    def sqrt(s): return I(np.maximum(dn(np.sqrt(np.maximum(s.l,0))),0),up(np.sqrt(np.maximum(s.h,0))))
    def pos(s): return I(np.maximum(s.l,0),np.maximum(s.h,0))
def dn(x): return np.nextafter(x,-np.inf)
def up(x): return np.nextafter(x,np.inf)
def w(o): return o if isinstance(o,I) else I(o)
from math import factorial
def _ser(x,k0,n):
    # Taylor series of sin (k0=1) or cos (k0=0) at points |x|<=3.3, interval Horner, remainder |x|^(N)/N!
    X=I(x); z=X.sq(); r=I(np.zeros_like(x))
    for j in range(n,-1,-1):
        k=k0+2*j; f=I(float(factorial(k))).inv() if k>20 else I(1.0)/I(float(factorial(k)))
        r=r*z+(f if j%2==0 else -f)
    if k0: r=r*X
    e=1e-15  # 3.3^(2n+2)/(2n+2)! < 1e-15 for n=14
    return I(dn(r.l-e),up(r.h+e))
def sinp(x): return _ser(x,1,14)
def cosp(x): return _ser(x,0,14)
PI=I(3.141592653589793,3.1415926535897936)
def cosI(x):  # x within [-0.01,3.2]; cos monotone on [0,pi], even; dips below pi handled by bound
    a=cosp(x.l);b=cosp(x.h)
    lo=np.where(x.h>=PI.l,-1.0,np.minimum(a.l,b.l)); hi=np.where(x.l<=0,1.0,np.maximum(a.h,b.h))
    return I(np.maximum(lo,-1),np.minimum(hi,1))
def sinI(x):
    a=sinp(x.l);b=sinp(x.h); inside=(x.l<=PI.h/2)&(x.h>=PI.l/2)
    return I(np.maximum(np.minimum(a.l,b.l),-1),np.where(inside,1.0,np.minimum(np.maximum(a.h,b.h),1)))
def setup(d):
    s=sinI(d);c=cosI(d);t=s/c;a=PI-d
    M2=t.sq()*(1-(t*(2/I(3.)))/(a+t)); l2=2*a*t/c+(t.sq()*t*(2/I(3.)))/(c*(a+t))
    return a,M2,l2
RHO=1.;GAM=4.;Y0=2.5
def evalF(kind,box,cands,rho=RHO,gam=GAM,Y0=Y0):
    d=I(box[0],box[1]);T1=I(box[2],box[3]);TH=I(box[4],box[5]); b=T1-TH
    a,M2,l2=setup(d)
    dead=(T1.l>a.h)
    if kind[0] in 'AP': dead|=(b.h<PI.l/2)
    dead|=(b.h<0)
    b=I(np.maximum(b.l,0),np.maximum(b.h,0))
    C=cosI(b);S=sinI(b);u=1-C
    s1=sinI(T1);c1=cosI(T1);ct=cosI(TH);st=sinI(TH)
    e1=(M2-l2*c1).pos(); ep=M2-l2*ct
    ok=dead.copy(); best=np.full(len(ok),-np.inf); 
    if kind=='P':
        bx=S-b*C; by=b*S-u; k=2*u+2*TH*S-ep+C*e1
        v=k-bx.sq()-by.sq(); return ok|(v.l>0),np.where(ok,np.inf,v.l)
    z=e1/(T1+(T1.sq()+e1).sqrt()); m=(rho*rho+z.sq())/(2*rho)
    d1=l2*s1-M2*T1; dd=l2*st-M2*TH; k0=Y0-2*ct+c1
    if kind[0]=='B':
        rad=TH.sq()+ep; triv=rad.h<=0
        if kind[1]=='1': triv|=(gam*st-rad).l>=0
        else: triv|=(TH*st+rad.pos().sqrt()+ct).h<Y0
        ok|=triv
    best[ok]=np.inf
    for p in cands:
        if kind[0]=='A':
            tau=p[0]; g=gam if kind[1]=='1' else 0.
            ax=T1-rho-2*TH+tau; ay=T1-2*TH+tau
            bx=(tau-2*TH)*S-T1*z-rho*m+.5*g*s1+tau*(C*rho-b*C)
            by=(2*TH-tau)*u+.5*g*c1+tau*(b*S)
            k=d1-rho*m.sq()-4*TH*u-2*dd-g*k0+tau*(2*u+2*TH*S-ep+C*e1+C*(rho*rho))
        else:
            tau,sg,q=p; II=kind[1]=='1';R=kind[2]=='1'
            g=gam-sg if II else sg
            ax=2*TH-T1+(tau-(rho if R else 0)); ay=2*TH-T1+tau
            bx=2*TH*S+T1*z+tau*(S-TH*C)-.5*g*s1
            by=(-2*TH-tau)*u+tau*(TH*S)-.5*g*c1
            k=4*TH*u+2*dd-(2/I(3.))*(z.sq()*z)-d1+tau*(2*u-2*TH*S-ep+(gam*st if II else 0))+g*k0
            if R: bx=bx+rho*m; k=k-rho*m.sq()
            else: bx=bx-rho*q; k=k-rho*(2*q*m+q*q)
        good=(ax.l>0)&(ay.l>0)
        ax=I(np.where(good,ax.l,1.),np.where(good,ax.h,2.)); ay=I(np.where(good,ay.l,1.),np.where(good,ay.h,2.))
        v=k-bx.sq()/ax-by.sq()/ay
        best=np.maximum(best,np.where(good,v.l,-np.inf))
    return ok|(best>0),best
def run(kind,cands,lo,hi,n0,maxcells=2e7,minw=1e-3,**kw):
    ax=[np.linspace(l,h,n+1) for l,h,n in zip(lo,hi,n0)]
    g=np.meshgrid(*[np.arange(n) for n in n0],indexing='ij'); ix=[q.ravel() for q in g]
    B=np.array([ax[0][ix[0]],ax[0][ix[0]+1],ax[1][ix[1]],ax[1][ix[1]+1],ax[2][ix[2]],ax[2][ix[2]+1]])
    tot=0;depth=0
    while B.shape[1]:
        tot+=B.shape[1]
        if tot>maxcells: return False,tot,depth,B[:,0]
        rest=[]
        for i in range(0,B.shape[1],50000):
            P=B[:,i:i+50000]; ok,_=evalF(kind,P,cands,**kw); rest.append(P[:,~ok])
        B=np.concatenate(rest,1)
        if B.shape[1]==0: break
        W=np.array([B[1]-B[0],B[3]-B[2],B[5]-B[4]])
        if W.max(0).min()<minw: return False,tot,depth,B[:,W.max(0).argmin()]
        j=W.argmax(0); L=B.copy();R=B.copy(); r=np.arange(B.shape[1]); mid=.5*(B[2*j,r]+B[2*j+1,r]); L[2*j+1,r]=mid; R[2*j,r]=mid
        B=np.concatenate([L,R],1); depth+=1
    return True,tot,depth,None
CA=[(x,) for x in (.9,1.45,1.8,2.2,2.6,3.0,3.6,4.5,5.6)]
CB00=[(2.8,11.,.5),(2.8,11.,1.),(2.8,11.,1.5),(3.6,12.5,1.5)]
CB01=[(1.1,6.,0.),(1.2,8.,0.),(2.,8.,0.),(.6,5.7,0.)]
CB1=[(.9,0.,0.),(3.,0.,0.),(1.1,0.,0.),(2.,0.,0.),(.3,0.,0.),(0.,0.,0.)]
if __name__=="__main__":
    D=.6436
    jobs=[('P',[()],(0,1.57,0),(D,1.8,.2293),(4,2,2)),
      ('A0',CA,(0,1.8,0),(D,3.1416,1.5709),(8,16,16)),('A1',CA,(0,1.8,0),(D,3.1416,1.5709),(8,16,16)),
      ('B00',CB00,(0,1.8,1.),(D,3.1416,3.1416),(8,16,24)),('B01',CB01,(0,1.8,1.),(D,3.1416,3.1416),(8,16,24)),
      ('B10',CB1,(0,1.8,1.4),(D,3.1416,3.1416),(8,16,24)),('B11',CB1,(0,1.8,1.4),(D,3.1416,3.1416),(8,16,24))]
    j=jobs[int(sys.argv[1])]; t0=time.time(); print(j[0],run(*j),'%.1fs'%(time.time()-t0),flush=True)
E
for i in 0 1 2 3 4 5 6; do OMP_NUM_THREADS=1 timeout 280 python3 scripts/bb.py $i & done; wait
````

### TOOL RESULT  2026-12-29T20:42:32

````
Traceback (most recent call last):
  File "/WORK/PC-9014119/scripts/bb.py", line 122, in <module>
    j=jobs[int(sys.argv[1])]; t0=time.time(); print(j[0],run(*j),'%.1fs'%(time.time()-t0),flush=True)
                                                         ^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 104, in run
    P=B[:,i:i+50000]; ok,_=evalF(kind,P,cands,**kw); rest.append(P[:,~ok])
                           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 53, in evalF
    a,M2,l2=setup(d)
            ^^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 48, in setup
    M2=t.sq()*(1-(t*(2/I(3.)))/(a+t)); l2=2*a*t/c+(t.sq()*t*(2/I(3.)))/(c*(a+t))
                     ~^~~~~~
TypeError: unsupported operand type(s) for /: 'int' and 'I'
Traceback (most recent call last):
  File "/WORK/PC-9014119/scripts/bb.py", line 122, in <module>
    j=jobs[int(sys.argv[1])]; t0=time.time(); print(j[0],run(*j),'%.1fs'%(time.time()-t0),flush=True)
                                                         ^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 104, in run
    P=B[:,i:i+50000]; ok,_=evalF(kind,P,cands,**kw); rest.append(P[:,~ok])
                           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 53, in evalF
    a,M2,l2=setup(d)
            ^^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 48, in setup
    M2=t.sq()*(1-(t*(2/I(3.)))/(a+t)); l2=2*a*t/c+(t.sq()*t*(2/I(3.)))/(c*(a+t))
                     ~^~~~~~
TypeError: unsupported operand type(s) for /: 'int' and 'I'
Traceback (most recent call last):
[1]   Exit 1                  OMP_NUM_THREADS=1 timeout 280 python3 scripts/bb.py $i
  File "/WORK/PC-9014119/scripts/bb.py", line 122, in <module>
    j=jobs[int(sys.argv[1])]; t0=time.time(); print(j[0],run(*j),'%.1fs'%(time.time()-t0),flush=True)
                                                         ^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 104, in run
    P=B[:,i:i+50000]; ok,_=evalF(kind,P,cands,**kw); rest.append(P[:,~ok])
                           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 53, in evalF
    a,M2,l2=setup(d)
            ^^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 48, in setup
    M2=t.sq()*(1-(t*(2/I(3.)))/(a+t)); l2=2*a*t/c+(t.sq()*t*(2/I(3.)))/(c*(a+t))
                     ~^~~~~~
TypeError: unsupported operand type(s) for /: 'int' and 'I'
Traceback (most recent call last):
  File "/WORK/PC-9014119/scripts/bb.py", line 122, in <module>
    j=jobs[int(sys.argv[1])]; t0=time.time(); print(j[0],run(*j),'%.1fs'%(time.time()-t0),flush=True)
                                                         ^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 104, in run
    P=B[:,i:i+50000]; ok,_=evalF(kind,P,cands,**kw); rest.append(P[:,~ok])
                           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 53, in evalF
    a,M2,l2=setup(d)
            ^^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 48, in setup
    M2=t.sq()*(1-(t*(2/I(3.)))/(a+t)); l2=2*a*t/c+(t.sq()*t*(2/I(3.)))/(c*(a+t))
                     ~^~~~~~
TypeError: unsupported operand type(s) for /: 'int' and 'I'
Traceback (most recent call last):
  File "/WORK/PC-9014119/scripts/bb.py", line 122, in <module>
    j=jobs[int(sys.argv[1])]; t0=time.time(); print(j[0],run(*j),'%.1fs'%(time.time()-t0),flush=True)
                                                         ^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 104, in run
    P=B[:,i:i+50000]; ok,_=evalF(kind,P,cands,**kw); rest.append(P[:,~ok])
                           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9014119/scripts/bb.py", line 53, in evalF
    a,M2,l2=setup(d)
            ^^^^^^^^
  File "/WORK/PC-9014119
[... 2362 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:42:40

````
command:
cd /WORK/PC-9014119; python3 - <<'E'
s=open('scripts/bb.py').read()
s=s.replace("    def __truediv__(s,o): return s*w(o).inv()\n","    def __truediv__(s,o): return s*w(o).inv()\n    def __rtruediv__(s,o): return w(o)*s.inv()\n")
s=s.replace("f=I(float(factorial(k))).inv() if k>20 else I(1.0)/I(float(factorial(k)))","q=float(factorial(k)); f=I(dn(q),up(q)).inv()")
open('scripts/bb.py','w').write(s)
E
for i in 0 1 2 3 4 5 6; do (OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3; echo "job $i done") & done; wait
````

### TOOL RESULT  2026-12-29T20:44:15

````
P (True, 50, 6, None) 0.0s
job 0 done
[1]   Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3; echo "job $i done" )
B10 (True, 3072, 0, None) 0.0s
job 5 done
B11 (True, 3102, 3, None) 0.1s
job 6 done
B00 (True, 10632, 8, None) 0.1s
job 3 done
A0 (True, 11840, 15, None) 0.3s
job 1 done
[2]   Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3; echo "job $i done" )
[4]   Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3; echo "job $i done" )
[6]-  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3; echo "job $i done" )
[7]+  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3; echo "job $i done" )
A1 (True, 19180, 14, None) 0.3s
job 2 done
[3]-  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3; echo "job $i done" )
B01 (False, 22117674, 17, array([0.00000000e+00, 2.51406250e-03, 2.55465000e+00, 2.55596016e+00,
       1.08923333e+00, 1.09062760e+00])) 94.8s
job 4 done
[5]+  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3; echo "job $i done" )
````

## ASSISTANT  2026-12-29T20:44:19

Six of the seven interval families are certified in under a second in total. Only the case ξ ≥ m, Y ≥ Y0 fails, and that's just a poor multiplier list, so I'm fixing it.

### TOOL CALL Bash  2026-12-29T20:44:23

````
command:
cd /WORK/PC-9014119; cat >> notes.md <<'E'
## bb.py interval B&B: P,A0,A1,B00,B10,B11 all certified, <20k cells each, <1 s. B01 needs better multipliers.
E
cat > scripts/b01.py <<'E'
import numpy as np, sys; sys.path.insert(0,sys.argv[1])
from cands import F,pts
import itertools
for kind,grid in [('B01',[(t,s,0,0) for t in np.arange(1,4.1,.2) for s in np.arange(3,16.1,1)]),('B00',[(t,s,q,0) for t in np.arange(1.6,4.1,.4) for s in np.arange(5,16,1) for q in (.5,.75,1,1.5)]),
  ('B10',[(t,0,0,0) for t in np.arange(.5,4.1,.25)]),('B11',[(t,0,0,0) for t in np.arange(0,4.1,.25)]),('A0',[(t,1,0) for t in np.arange(1,6,.2)]),('A1',[(t,1,0) for t in np.arange(1,6,.2)])]:
    P=pts(kind,31); V=np.array([F(kind,*P,p) for p in grid]); print(kind,'best single',grid[V.min(1).argmax()],V.min(1).max(),'all',V.max(0).min())
    if len(grid)<400:
        b=(-1e9,)
        for i,j in itertools.combinations(range(len(grid)),2):
            m=np.maximum(V[i],V[j]).min()
            if m>b[0]: b=(m,grid[i],grid[j])
        print('   pair',b)
E
OMP_NUM_THREADS=1 python3 scripts/b01.py scripts
````

### TOOL RESULT  2026-12-29T20:44:24

````
B01 best single (np.float64(3.999999999999999), np.float64(14.0), 0, 0) -14.494331579511279 all -14.494331579511279
   pair (np.float64(-14.494331579511279), (np.float64(1.0), np.float64(3.0), 0, 0), (np.float64(3.999999999999999), np.float64(14.0), 0, 0))
B00 best single (np.float64(3.1999999999999997), np.int64(12), 0.75, 0) 0.26310248776328504 all 1.5045350435209879
   pair (np.float64(1.4888633281138794), (np.float64(1.6), np.int64(5), 0.5, 0), (np.float64(3.5999999999999996), np.int64(13), 1.5, 0))
B10 best single (np.float64(1.5), 0, 0, 0) 8.232856839295184 all 10.296713111373826
   pair (np.float64(10.262300147711978), (np.float64(1.0), 0, 0, 0), (np.float64(2.75), 0, 0, 0))
B11 best single (np.float64(2.25), 0, 0, 0) 3.1833567204129487 all 8.816152767533099
   pair (np.float64(8.427885546716414), (np.float64(1.25), 0, 0, 0), (np.float64(3.75), 0, 0, 0))
A0 best single (np.float64(2.5999999999999996), 1, 0) -2.5766728319730454 all 0.12563657479450557
   pair (np.float64(0.012445241901375144), (np.float64(1.5999999999999999), 1, 0), (np.float64(2.9999999999999996), 1, 0))
A1 best single (np.float64(2.3999999999999995), 1, 0) -4.134348278647523 all 0.02896199041309666
   pair (np.float64(-0.08666426638798308), (np.float64(1.0), 1, 0), (np.float64(4.799999999999999), 1, 0))
````

### TOOL CALL Bash  2026-12-29T20:44:29

````
command:
cd /WORK/PC-9014119; cat > scripts/b01b.py <<'E'
import numpy as np, sys; sys.path.insert(0,sys.argv[1])
from cands import F,pts
P=pts('B01',31); grid=[(t,s,0,w) for t in (1.5,2,2.5,3,3.5,4) for s in range(2,15,2) for w in range(0,25,2)]
V=np.array([F('B01',*P,p) for p in grid]); i=V.min(1).argmax(); print('single',grid[i],V.min(1).max(),'all',V.max(0).min())
cur=V[i]
for k in range(3):
    j=np.minimum(np.maximum(cur,V),6).min(1); q=j.argmax(); print(grid[q],j.max()); cur=np.maximum(cur,V[q])
E
OMP_NUM_THREADS=1 python3 scripts/b01b.py scripts
````

### TOOL RESULT  2026-12-29T20:44:30

````
single (4, 14, 0, 2) -6.053814578257113 all 4.843147163563548
(2.5, 2, 0, 8) -5.409726490764801
(1.5, 2, 0, 0) -1.2572345703703425
(2.5, 12, 0, 6) 0.513638558259764
````

### TOOL CALL Bash  2026-12-29T20:44:37

````
command:
cd /WORK/PC-9014119; cat >> scripts/b01b.py <<'E'
print('greedy mean'); cur=np.full(V.shape[1],-20.)
for k in range(8):
    q=np.clip(np.maximum(cur,V),-20,3).mean(1).argmax(); cur=np.maximum(cur,V[q]); print(grid[q],cur.min())
E
OMP_NUM_THREADS=1 python3 scripts/b01b.py scripts | sed -n '/greedy/,$p'
python3 - <<'E'
s=open('scripts/bb.py').read()
s=s.replace("tau,sg,q=p;","tau,sg,q,w_=p;").replace("if R: bx=bx+rho*m; k=k-rho*m.sq()","if R: bx=bx+rho*m-.5*w_; k=k-rho*m.sq()+w_*m")
s=s.replace("CB00=[(2.8,11.,.5),(2.8,11.,1.),(2.8,11.,1.5),(3.6,12.5,1.5)]","CB00=[(1.5,5.,.5,0.),(3.5,13.,1.5,0.)]")
s=s.replace("CB01=[(1.1,6.,0.),(1.2,8.,0.),(2.,8.,0.),(.6,5.7,0.)]","CB01=[(2.5,2.,0.,8.),(1.5,2.,0.,0.),(2.5,12.,0.,6.),(4.,14.,0.,2.)]")
s=s.replace("CB1=[(.9,0.,0.),(3.,0.,0.),(1.1,0.,0.),(2.,0.,0.),(.3,0.,0.),(0.,0.,0.)]","CB1=[(1.25,0.,0.,0.),(3.75,0.,0.,0.)]")
open('scripts/bb.py','w').write(s)
E
for i in 0 1 2 3 4 5 6; do (OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3) & done; wait
````

### TOOL RESULT  2026-12-29T20:44:38

````
greedy mean
(3.5, 14, 0, 0) -19.076632874869173
(2.5, 2, 0, 10) 0.43334588450415534
(1.5, 4, 0, 0) 3.1165090331371577
(1.5, 2, 0, 0) 3.1165090331371577
(1.5, 2, 0, 0) 3.1165090331371577
(1.5, 2, 0, 0) 3.1165090331371577
(1.5, 2, 0, 0) 3.1165090331371577
(1.5, 2, 0, 0) 3.1165090331371577
B10 (True, 3072, 0, None) 0.0s
B11 (True, 3082, 1, None) 0.0s
P (True, 50, 6, None) 0.0s
[1]   Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3 )
[6]-  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3 )
[7]+  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3 )
B00 (True, 7256, 8, None) 0.1s
B01 (True, 15882, 14, None) 0.2s
A0 (True, 11840, 15, None) 0.3s
[2]   Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3 )
[4]-  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3 )
[5]+  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3 )
A1 (True, 19180, 14, None) 0.3s
[3]+  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 scripts/bb.py $i 2>&1 | tail -3 )
````

### TOOL CALL Bash  2026-12-29T20:46:49

````
command:
cd /WORK/PC-9014119; date -u; cat >> notes.md <<'E'
## 23:50 ALL 7 FAMILIES CERTIFIED (bb.py). Multipliers in file. Also RIGIDITY follows from strictness:
where A active & th<th1: K1>0 => th'=-1; where L2 active: Sm+g>0 => th'=+1; w=L2+G-A: tie set null; w<0 interval (p,q) has th'=+1, p=u1 impossible (rises above th1), w(p)=0 & K1>0 near => w'>0 contradiction. So hold then fall, A(e_end)=0 => th1=a, e=t v1.
Then alternation as in the note => the eight is the unique optimizer. Now writing out/verify.py, proof.md.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: m(a) = M(a) for every 4/5 < c < 1 (c = -cos a).   Run: python3 -I verify.py
Notation follows proof.md.  Needs numpy, sympy, mpmath.  One core, well under a minute."""
import sys, time
from math import factorial
import numpy as np, mpmath as mp, sympy as sp

RHO, GAM, Y0 = 1.0, 4.0, 2.5          # exact binary numbers
T0 = time.time()

# ---------------------------------------------------------------- interval arithmetic (vectors)
def dn(x): return np.nextafter(x, -np.inf)
def up(x): return np.nextafter(x, np.inf)
def w(o): return o if isinstance(o, I) else I(o)
class I:
    """interval vectors [l,h]; every operation is rounded outward by one ulp"""
    __slots__ = ('l', 'h')
    def __init__(s, l, h=None):
        s.l = np.asarray(l, float); s.h = s.l if h is None else np.asarray(h, float)
    def __neg__(s): return I(-s.h, -s.l)
    def __add__(s, o): o = w(o); return I(dn(s.l + o.l), up(s.h + o.h))
    __radd__ = __add__
    def __sub__(s, o): o = w(o); return I(dn(s.l - o.h), up(s.h - o.l))
    def __rsub__(s, o): return w(o) - s
    def __mul__(s, o):
        o = w(o); a = s.l*o.l; b = s.l*o.h; c = s.h*o.l; d = s.h*o.h
        return I(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    __rmul__ = __mul__
    def inv(s):
        if not np.all(s.l > 0): raise ZeroDivisionError('interval not positive')
        return I(dn(1/s.h), up(1/s.l))
    def __truediv__(s, o): return s*w(o).inv()
    def __rtruediv__(s, o): return w(o)*s.inv()
    def sqrt(s): return I(np.maximum(dn(np.sqrt(np.maximum(s.l, 0))), 0), up(np.sqrt(np.maximum(s.h, 0))))
    def pos(s): return I(np.maximum(s.l, 0), np.maximum(s.h, 0))
def sq(x):
    if not isinstance(x, I): return x*x
    a = np.abs(x.l); b = np.abs(x.h); mn = np.where((x.l <= 0) & (x.h >= 0), 0, np.minimum(a, b)); mx = np.maximum(a, b)
    return I(np.maximum(dn(mn*mn), 0), up(mx*mx))
PI = I(3.141592653589793, 3.1415926535897936)     # consecutive doubles around pi
def series(x, k0, n=14):
    """Taylor polynomial of sin (k0=1) or cos (k0=0) at points |x| <= 3.3 plus the remainder bound
    3.3^(2n+2+k0)/(2n+2+k0)! < 3.3^30/30! < 1.4e-17 < 1e-16"""
    if np.any(np.abs(x) > 3.3): raise ValueError('range')
    X = I(x); z = sq(X); r = I(np.zeros_like(x))
    for j in range(n, -1, -1):
        q = float(factorial(k0 + 2*j)); f = I(dn(q), up(q)).inv()
        r = r*z + (f if j % 2 == 0 else -f)
    if k0: r = r*X
    return I(dn(r.l - 1e-16), up(r.h + 1e-16))
def cosI(x):      # 0 <= x <= 3.3: decreasing on [0,pi], minimum -1 at pi
    a = series(x.l, 0); b = series(x.h, 0)
    return I(np.maximum(np.where(x.h >= PI.l, -1.0, np.minimum(a.l, b.l)), -1), np.minimum(np.maximum(a.h, b.h), 1))
def sinI(x):      # 0 <= x <= 3.3: rises to 1 at pi/2, then falls
    a = series(x.l, 1); b = series(x.h, 1); inside = (x.l <= PI.h/2) & (x.h >= PI.l/2)
    return I(np.maximum(np.minimum(a.l, b.l), -1), np.where(inside, 1.0, np.minimum(np.maximum(a.h, b.h), 1)))

# ---------------------------------------------------------------- the quadratic forms of proof.md, Section 7
def params(t, c, a, third):           # M-2 and lambda-2
    return sq(t)*(1 - 2*third*t/(a + t)), 2*a*t/c + 2*third*(sq(t)*t)/(c*(a + t))
def form_P(b, th, C, S, u, ep, E):    # K1 >= xi^2+eta^2+2 bx xi+2 by eta+k   (th1 <= 1.8, no rho term)
    return 1, 1, S - b*C, b*S - u, 2*u + 2*th*S - ep + C*E
def form_A(steep, tau, v):            # A_low - L2 - [gam*(Y0-Y)] + tau*K_low
    T1, TH, b, C, S, u, s1, c1, ep, E, z, m, d1, dd, k0, st, third = v
    g = GAM if steep else 0.0
    return (T1 - RHO - 2*TH + tau, T1 - 2*TH + tau,
            (tau - 2*TH)*S - T1*z - RHO*m + 0.5*g*s1 + tau*(C*RHO - b*C),
            (2*TH - tau)*u + 0.5*g*c1 + tau*(b*S),
            d1 - RHO*sq(m) - 4*TH*u - 2*dd - g*k0 + tau*(2*u + 2*TH*S - ep + C*E + C*(RHO*RHO)))
def form_B(steep, right, p, v):       # L2 + [gam*(Y0-Y)] - A_up + tau*(Sm + [gam sin th]) -/+ sig*(Y0-Y) - om*(xi-m)
    T1, TH, b, C, S, u, s1, c1, ep, E, z, m, d1, dd, k0, st, third = v
    tau, sig, q, om = p; g = GAM - sig if steep else sig
    bx = 2*TH*S + T1*z + tau*(S - TH*C) - 0.5*g*s1
    k = 4*TH*u + 2*dd - 2*third*(sq(z)*z) - d1 + tau*(2*u - 2*TH*S - ep + (GAM*st if steep else 0.0)) + g*k0
    if right: bx = bx + RHO*m - 0.5*om; k = k - RHO*sq(m) + om*m
    else: bx = bx - RHO*q; k = k - RHO*(2*q*m + q*q)
    return (2*TH - T1 + (tau - (RHO if right else 0.0)), 2*TH - T1 + tau, bx,
            (-2*TH - tau)*u + tau*(TH*S) - 0.5*g*c1, k)

MULT_A = [0.9, 1.45, 1.8, 2.2, 2.6, 3.0, 3.6, 4.5, 5.6]                                # tau
MULT_B = {('flat', 'left'):  [(1.5, 5., .5, 0.), (3.5, 13., 1.5, 0.)],                 # (tau, sig, q, omega)
          ('flat', 'right'): [(3.5, 14., 0., 0.), (2.5, 2., 0., 10.), (1.5, 4., 0., 0.)],
          ('steep', 'left'): [(1.25, 0., 0., 0.), (3.75, 0., 0., 0.)],
          ('steep', 'right'): [(1.25, 0., 0., 0.), (3.75, 0., 0., 0.)]}

def cell_ok(kind, B):
    """True for cells (delta, th1, th) that lie outside the domain or on which the strict inequality is certified"""
    d, T1, TH = I(B[0], B[1]), I(B[2], B[3]), I(B[4], B[5]); third = 1/I(3.0)
    s, c = sinI(d), cosI(d); a = PI - d; M2, l2 = params(s/c, c, a, third)
    b = T1 - TH; ok = (T1.l > a.h) | (b.h < 0)
    if kind[0] in 'PA': ok = ok | (b.h < PI.l/2)
    b = b.pos(); C, S = cosI(b), sinI(b); u = 1 - C
    s1, c1, st, ct = sinI(T1), cosI(T1), sinI(TH), cosI(TH)
    E = (M2 - l2*c1).pos(); ep = M2 - l2*ct
    if kind == 'P': forms = [form_P(b, TH, C, S, u, ep, E)]
    else:
        z = E/(T1 + (sq(T1) + E).sqrt()); m = (RHO*RHO + sq(z))/(2*RHO)
        v = (T1, TH, b, C, S, u, s1, c1, ep, E, z, m, l2*s1 - M2*T1, l2*st - M2*TH, Y0 - 2*ct + c1, st, third)
        if kind[0] == 'A': forms = [form_A(kind[1] == 'steep', tau, v) for tau in MULT_A]
        else:
            rad = sq(TH) + ep                                   # Sm >= -rad
            ok = ok | (rad.h < 0)
            if kind[1] == 'steep': ok = ok | ((GAM*st - rad).l > 0)
            else: ok = ok | ((TH*st + rad.pos().sqrt() + ct).h < Y0)
            forms = [form_B(kind[1] == 'steep', kind[2] == 'right', p, v) for p in MULT_B[kind[1:]]]
    for ax, ay, bx, by, k in forms:
        ax, ay = w(ax), w(ay); good = (ax.l > 0) & (ay.l > 0)
        ax = I(np.where(good, ax.l, 1.), np.where(good, ax.h, 2.)); ay = I(np.where(good, ay.l, 1.), np.where(good, ay.h, 2.))
        ok = ok | (good & ((k - sq(bx)/ax - sq(by)/ay).l > 0))
    return ok

def cover(kind, lo, hi, n0, maxcells=400000):
    """bisection of the closed box; returns (certified?, number of cells tested)"""
    g = [np.linspace(l, h, n + 1) for l, h, n in zip(lo, hi, n0)]
    ix = [q.ravel() for q in np.meshgrid(*[np.arange(n) for n in n0], indexing='ij')]
    B = np.array([g[j][ix[j] + e] for j in range(3) for e in (0, 1)]); tot = 0
    while B.shape[1]:
        tot += B.shape[1]
        if tot > maxcells: return False, tot
        B = B[:, ~cell_ok(kind, B)]
        if B.shape[1] == 0: break
        j = np.array([B[1] - B[0], B[3] - B[2], B[5] - B[4]]).argmax(0); r = np.arange(B.shape[1])
        L, R = B.copy(), B.copy(); mid = 0.5*(B[2*j, r] + B[2*j + 1, r]); L[2*j + 1, r] = mid; R[2*j, r] = mid
        B = np.concatenate([L, R], 1)
    return True, tot
DEL = 0.6436      # > arccos(4/5) = 0.643501...

# ---------------------------------------------------------------- independent pointwise definitions (generic arithmetic)
class Raw:
    """A, L2, K1, Sm, G straight from the definitions, in the real frame, number type of the module fn (numpy or mpmath)"""
    def __init__(s, fn, delta, th1, gam=GAM):
        s.f = fn; s.gam = gam; sn, c = fn.sin(delta), fn.cos(delta); t = sn/c; s.t = t; s.c = c; s.a = fn.pi - delta
        a = s.a; s.M = 2 + t*t*(a + t/3)/(a + t); s.lam = 2 + 2*a*t/c + 2*t**3/(3*c*(a + t)); s.th1 = th1
        s.E = max(s.eps(th1), 0*t); s.z = -th1 + fn.sqrt(th1*th1 + s.E); s.rho = RHO if th1 >= 1.8 else None
        s.m = (s.rho**2 + s.z**2)/(2*s.rho) if s.rho else None
    def eps(s, x): return (s.M - 2) - (s.lam - 2)*s.f.cos(x)
    def d(s, x): return (s.lam - 2)*s.f.sin(x) - (s.M - 2)*x
    def dX(s, x):
        x = abs(x)
        return (x*x if x <= s.z else s.z**2 if s.rho is None else max(s.z**2, 2*s.rho*x - s.rho**2)) - s.E
    def X(s, x):
        b = abs(x); v = b**3/3 if b <= s.z else s.z**3/3 + s.z**2*(b - s.z)
        if s.rho and b > s.m: v += s.rho*(b - s.m)**2
        return (v - s.E*b)*(1 if x >= 0 else -1)
    def e(s, x, y, th):              # e = r - rhat(th), rhat = i(e^{i th}-e^{i th1})
        f = s.f; return x + f.sin(th) - f.sin(s.th1), y - f.cos(th) + f.cos(s.th1)
    def xi(s, ex, ey): return ex*s.f.cos(s.th1) + ey*s.f.sin(s.th1)
    def A(s, ex, ey): return s.th1*(ex*ex + ey*ey) + s.X(s.xi(ex, ey)) + s.d(s.th1)
    def L2(s, x, y, th): return 2*th*(x*x + y*y) + 2*s.d(th)
    def S(s, x, y, th): return x*x + y*y + 2*th*(x*s.f.cos(th) + y*s.f.sin(th)) - s.eps(th)
    def K1(s, x, y, th):
        ex, ey = s.e(x, y, th); f = s.f
        return s.S(x, y, th) - 2*s.th1*(ex*f.cos(th) + ey*f.sin(th)) - s.dX(s.xi(ex, ey))*f.cos(s.th1 - th)
    def G(s, y, th): return s.gam*max(Y0 - y - s.f.cos(th), 0)
    def Smg(s, x, y, th): return s.S(-x, -y, th) + (s.gam*s.f.sin(th) if y + s.f.cos(th) < Y0 else 0)

# ---------------------------------------------------------------- claims
res = {}
def report(n, ok, text): res[n] = bool(ok); print('CLAIM %d: %s  %s' % (n, 'PASS' if ok else 'FAIL', text), flush=True)

def claim1():
    """symbolic identities used in proof.md"""
    x, y, th, thp, th1, M, lam, a, t, c, gp, dXs, b = sp.symbols('x y theta thetap theta1 M lambda a t c gp dX beta', real=True)
    zero = lambda q: sp.simplify(sp.expand(sp.expand_trig(sp.expand(q)))) == 0
    cs, sn = sp.cos(th), sp.sin(th); eps = (M - 2) - (lam - 2)*cs; dth = lambda q: (lam - 2)*sp.sin(q) - (M - 2)*q
    bx = cs - 1 + th*sn; by = sn - th*cs                                   # e^{i th}-1-i th e^{i th}
    along = lambda F: sp.diff(F, x)*cs + sp.diff(F, y)*sn + sp.diff(F, th)*thp
    S = x*x + y*y + 2*th*(x*cs + y*sn) - eps; Sm = x*x + y*y - 2*th*(x*cs + y*sn) - eps
    D = th*(x*x + y*y) + 2*(bx*x + by*y) + dth(th); L = x*x + y*y - M + lam*cs
    out = [zero(L + along(D) - (1 + thp)*S)]
    ex = x + sn - sp.sin(th1); ey = y - cs + sp.cos(th1)
    out += [zero(along(ex) - (1 + thp)*cs), zero(along(ey) - (1 + thp)*sn)]
    L2 = 2*th*(x*x + y*y) + 2*dth(th)
    out.append(zero((1 + thp)*S - along(L2) - (1 - thp)*Sm))
    out.append(zero(along(y + cs) - sn*(1 - thp)))
    M_ = 2 + t**2*(a + t/3)/(a + t); l_ = 2 + 2*a*t/c + 2*t**3/(3*c*(a + t))
    out.append(sp.simplify((M_ - 2) + c*(l_ - 2) - t**2 - 2*a*t) == 0)     # zeta(a) = t
    m0 = (l_ - 2)*c*t - (M_ - 2)*a + t**3/3 + a*t**2 - (t**2 + 2*a*t)*t    # s = c t
    out.append(sp.simplify(m0) == 0)
    p, q, u = sp.sin(b) - b*sp.cos(b), b*sp.sin(b) - (1 - sp.cos(b)), 1 - sp.cos(b)
    xi, eta = sp.symbols('xi eta', real=True); E1 = (M - 2) - (lam - 2)*sp.cos(th1); T = th1 - b
    rx, ry = xi + sp.sin(b), eta - u; Sg = rx**2 + ry**2 + 2*T*(rx*sp.cos(b) - ry*sp.sin(b)) - ((M - 2) - (lam - 2)*sp.cos(T))
    K = Sg - 2*th1*(xi*sp.cos(b) - eta*sp.sin(b)) - (xi**2 - E1)*sp.cos(b)
    out.append(zero(K - (u*xi**2 + eta**2 + 2*p*xi + 2*q*eta + (4 - M)*u + 2*T*sp.sin(b) + (lam - 2)*sp.sin(th1)*sp.sin(b))))
    return out

def interval_selftest(rng):
    mp.mp.dps = 50; bad = 0
    for lo, hi in [(0, 3.3), (0, 1e-6), (1.5707, 1.5709), (3.1415, 3.1417)]:
        x = rng.uniform(lo, hi, 300); x[0] = lo; h = np.minimum(x + rng.uniform(0, .05, 300)*rng.integers(0, 2, 300), 3.3)
        X = I(x, h); cI, sI = cosI(X), sinI(X)
        for i in range(300):
            y = mp.mpf(float(x[i])) + (mp.mpf(float(h[i])) - mp.mpf(float(x[i])))*mp.rand()
            bad += not (mp.mpf(float(cI.l[i])) <= mp.cos(y) <= mp.mpf(float(cI.h[i]))) + 0
            bad += not (mp.mpf(float(sI.l[i])) <= mp.sin(y) <= mp.mpf(float(sI.h[i]))) + 0
    bad += not (mp.mpf(float(PI.l)) < mp.pi < mp.mpf(float(PI.h)))
    bad += not (mp.mpf('3.3')**30/mp.factorial(30) < mp.mpf('1e-16')) or not (mp.acos(mp.mpf(4)/5) < DEL)
    return bad

def forms_selftest(rng, n=250):
    """the quadratic forms equal the combinations of the raw definitions (50 digits), and the X bounds hold"""
    mp.mp.dps = 50; bad = 0; R = lambda l, h: mp.mpf(float(rng.uniform(l, h)))
    for _ in range(n):
        de = R(0, .6435); th1 = R(1.8, float(mp.pi - de)); b = R(0, float(th1)); TH = th1 - b; q = Raw(mp, de, th1)
        xi, eta = R(-5, 5), R(-5, 5); v = mp.expj(th1)*mp.mpc(xi, eta); ex, ey = v.real, v.imag
        x = ex - mp.sin(TH) + mp.sin(th1); y = ey + mp.cos(TH) - mp.cos(th1); C, S = mp.cos(b), mp.sin(b)
        V = (th1, TH, b, C, S, 1 - C, mp.sin(th1), mp.cos(th1), q.eps(TH), q.E, q.z, q.m, q.d(th1), q.d(TH),
             Y0 - 2*mp.cos(TH) + mp.cos(th1), mp.sin(TH), mp.mpf(1)/3)
        ev = lambda F: F[0]*xi**2 + F[1]*eta**2 + 2*F[2]*xi + 2*F[3]*eta + F[4]
        base = th1*(xi**2 + eta**2) + q.d(th1); lin = -2*th1*q.z*xi; D = Y0 - y - mp.cos(TH); Xx = q.X(xi)
        Klow = q.S(x, y, TH) - 2*th1*(ex*mp.cos(TH) + ey*mp.sin(TH)) + C*(q.E + 2*RHO*xi + RHO**2)
        Alow = base + lin - RHO*(xi + q.m)**2; L2 = q.L2(x, y, TH); Sm = q.S(-x, -y, TH); tiny = mp.mpf(10)**-40
        bad += Alow > base + Xx + tiny
        if C <= 0: bad += Klow > q.K1(x, y, TH) + tiny
        for steep in (0, 1):
            tau = R(0, 5); bad += abs(ev(form_A(steep, tau, V)) - (Alow - L2 - steep*GAM*D + tau*Klow)) > tiny
            for right in (0, 1):
                p = [R(0, 5) for _ in range(4)]; tau, sig, qq, om = p
                Aup = base + lin + 2*q.z**3/3 + (RHO*(xi - q.m)**2 if right else RHO*(2*qq*xi + 2*qq*q.m + qq**2))
                if (xi >= q.m) == bool(right): bad += Aup < base + Xx - tiny
                rhs = L2 - Aup + tau*(Sm + steep*GAM*mp.sin(TH)) + (steep*(GAM - sig) + (1 - steep)*sig)*D - right*om*(xi - q.m)
                bad += abs(ev(form_B(steep, right, p, V)) - rhs) > tiny
        th1 = R(1.58, 1.79); b = R(float(mp.pi/2), float(th1)); TH = th1 - b; q = Raw(mp, de, th1); C, S = mp.cos(b), mp.sin(b)
        v = mp.expj(th1)*mp.mpc(xi, eta); x = v.real - mp.sin(TH) + mp.sin(th1); y = v.imag + mp.cos(TH) - mp.cos(th1)
        k1 = ev(form_P(b, TH, C, S, 1 - C, q.eps(TH), q.E)); bad += k1 > q.K1(x, y, TH) + tiny
    return bad

def pointwise(rng, n, gam=GAM):
    """floating-point sampling of the two pointwise conditions; returns the number of violations"""
    bad = 0; mn = 9e9
    for _ in range(n):
        de = rng.choice([0., rng.uniform(0, .05), rng.uniform(0, .6435)]); th1 = rng.uniform(.05, np.pi - de); q = Raw(np, de, th1, gam)
        th = th1*rng.random(); k = rng.choice([1., 2.5, 5.]); x, y = rng.uniform(-k, k, 2); A = q.A(*q.e(x, y, th)); mn = min(mn, A)
        L = q.L2(x, y, th) + q.G(y, th) if th1 >= 1.8 else np.inf
        if A <= L: bad += q.K1(x, y, th) < -1e-9
        if L <= A: bad += q.Smg(x, y, th) < -1e-9
    return bad + (mn < -1e-9)

def words(rng, n, lift=0.0, eight=False):
    """random excursions 0 -> ... -> 0 built from unit-rate turns and holds.  Returns min of I at the best translation"""
    gx, gw = np.polynomial.legendre.leggauss(24); best = 9e9
    for _ in range(n):
        de = rng.choice([1e-3, .05, rng.uniform(0, .6435)]); q = Raw(np, de, 2.0); a = q.a; k = int(rng.integers(1, 6))
        if eight: H = [0, a, 0]; h = [0, 2*q.t, 0]
        else:
            H = [0] + [a*min(1, 1.3*rng.random()) for _ in range(k)] + [0]; h = [0] + list(rng.exponential(.3, k)*rng.integers(0, 2, k)) + [0]
        p = 0j; T = 0; m1 = 0j; m2 = 0; mc = 0
        for i in range(len(H)):
            v = np.exp(1j*H[i]); l = h[i]; pts = p + v*l*(gx + 1)/2; W = gw*l/2
            m1 += (W*pts).sum(); m2 += (W*abs(pts)**2).sum(); mc += l*v.real; T += l; p += l*v
            if i + 1 < len(H):
                g = 1 if H[i+1] > H[i] else -1; l = abs(H[i+1] - H[i]); ph = H[i] + g*l*(gx + 1)/2; W = gw*l/2
                pts = p - 1j*g*(np.exp(1j*ph) - v); m1 += (W*pts).sum(); m2 += (W*abs(pts)**2).sum()
                mc += (W*np.cos(ph)).sum(); T += l; p += -1j*g*(np.exp(1j*H[i+1]) - v)
        best = min(best, m2 - abs(m1)**2/T - (q.M + lift)*T + q.lam*mc)
    return best

def eight_exact(cv):
    """the feasible eight at 40+ digits: closure defect and |cost - M|, by quadrature of the definition"""
    mp.mp.dps = 50; c = mp.mpf(cv); a = mp.acos(-c); s = mp.sin(a); t = s/c; M = 2 + t**2*(a + t/3)/(a + t)
    up_ = lambda th: mp.mpc(mp.sin(th), -1/c - mp.cos(th)); v = mp.expj(a); r0 = up_(a); r1 = r0 + 2*t*v
    defect = abs(r1 + up_(a)) + abs(-up_(-a) + 2*t*mp.expj(-a) - up_(-a))
    cost = 2*mp.quad(lambda th: abs(up_(th))**2, [-a, 0, a]) + 2*mp.quad(lambda u: abs(r0 + u*v)**2, [0, 2*t])
    return defect, abs(cost/(4*(a + t)) - M)

def main():
    rng = np.random.default_rng(20261229); mp.mp.dps = 50
    ids = claim1()
    report(1, all(ids), 'exact identities of the reduction (symbolic): %d of %d hold' % (sum(ids), len(ids)))
    b1 = interval_selftest(rng); b2 = forms_selftest(rng)
    print('  self-test: %d interval failures against 50-digit values, %d mismatches of the quadratic forms' % (b1, b2)); base = b1 == 0 and b2 == 0
    mult = min(MULT_A) >= 0 and all(min(p) >= 0 for L in MULT_B.values() for p in L)
    ok, n = cover('P', (0, 1.57, 0), (DEL, 1.8, .2293), (4, 2, 2))
    report(2, ok and base, 'K1 > 0 for th1 <= 1.8 and th1-th >= pi/2, all positions (interval cover, %d cells)' % n)
    r = [cover(('A', g), (0, 1.8, 0), (DEL, 3.1416, 1.5709), (8, 16, 16)) for g in ('flat', 'steep')]
    report(3, all(q[0] for q in r) and base and mult, 'K1 <= 0 implies A > L2+G for th1 >= 1.8 (interval cover, cells %s)' % [q[1] for q in r])
    r = [cover(('B', g, h), (0, 1.8, lo), (DEL, 3.1416, 3.1416), (8, 16, 24)) for g, lo in (('flat', 1.0), ('steep', 1.4)) for h in ('left', 'right')]
    report(4, all(q[0] for q in r) and base and mult, 'Sm+g <= 0 implies A < L2+G for th1 >= 1.8 (interval cover, cells %s)' % [q[1] for q in r])
    # independent tests
    nb = pointwise(rng, 60000); mi = words(rng, 4000); e8 = [eight_exact(c) for c in ('0.8001', '0.9', '0.99', '0.9999')]
    top = words(rng, 20, eight=True); eq = max(max(q) for q in e8) < mp.mpf(10)**-40
    report(5, nb == 0 and mi > -1e-9 and eq and abs(top) < 1e-9,
           'tests from the definitions: %d violations in 60000 points, min I over 4000 random excursions %.4f >= 0, the eight closes and costs M to 40 digits' % (nb, mi))
    # negative controls: each wrong input must be rejected
    nc1 = pointwise(np.random.default_rng(1), 60000, gam=0.0) > 0
    nc2 = words(np.random.default_rng(2), 20, lift=0.001, eight=True) < 0
    global Y0; keep = Y0; Y0 = 3.5; nc3 = not cover(('A', 'steep'), (0, 1.8, 0), (DEL, 3.1416, 1.5709), (8, 16, 16), 60000)[0]; Y0 = keep
    print('  negative controls rejected: G removed %s, M raised by 0.001 %s, Y0 = 3.5 %s' % (nc1, nc2, nc3))
    report(6, all(res.values()) and nc1 and nc2 and nc3,
           'm(a) = M(a) for 4/5 < c < 1: all computed inputs hold and the controls fail. The deduction is the written proof in proof.md')
    print('time %.1f s' % (time.time() - T0)); sys.exit(0 if all(res.values()) else 1)
if __name__ == '__main__': main()
E
cd out && time OMP_NUM_THREADS=1 python3 -I verify.py
````

### TOOL RESULT  2026-12-29T20:46:57

````
Tue Dec 29 20:46:49 UTC 2026
CLAIM 1: PASS  exact identities of the reduction (symbolic): 8 of 8 hold
  self-test: 0 interval failures against 50-digit values, 0 mismatches of the quadratic forms
CLAIM 2: PASS  K1 > 0 for th1 <= 1.8 and th1-th >= pi/2, all positions (interval cover, 50 cells)
CLAIM 3: PASS  K1 <= 0 implies A > L2+G for th1 >= 1.8 (interval cover, cells [11840, 19180])
CLAIM 4: PASS  Sm+g <= 0 implies A < L2+G for th1 >= 1.8 (interval cover, cells [7256, 3986, 3072, 3082])
CLAIM 5: PASS  tests from the definitions: 0 violations in 60000 points, min I over 4000 random excursions 0.0000 >= 0, the eight closes and costs M to 40 digits
  negative controls rejected: G removed True, M raised by 0.001 True, Y0 = 3.5 True
CLAIM 6: PASS  m(a) = M(a) for 4/5 < c < 1: all computed inputs hold and the controls fail. The deduction is the written proof in proof.md
time 7.0 s

real	0m7.276s
user	0m7.163s
sys	0m0.108s
````

### TOOL CALL Bash  2026-12-29T20:47:15

````
command:
cd /WORK/PC-9014119; date -u; cat >> notes.md <<'E'
## out/verify.py written, all 6 claims PASS in 7 s. Next: prior-work recheck, adversarial test, proof.md/README/summary.json.
E
T=/TOOLS
python3 -I $T/list_issues.py PC-9014119 | head -10; python3 -c "
import json;d=json.load(open('input/problem.json'));print({k:(v if len(str(v))<90 else '...') for k,v in d.items()})"
I=$(python3 -c "
import json;d=json.load(open('input/problem.json'));print(d.get('proposal_issue') or d.get('community_issue') or '')"); echo issue $I; [ -n "$I" ] && python3 -I $T/list_issues.py PC-9014119 --comments $I | head -30
mkdir -p dl/recheck; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/kite-heading-window/commits?per_page=5" -o dl/recheck/commits.json; python3 -I - dl/recheck/commits.json <<'E'
import json,sys
d=json.load(open(sys.argv[1])); print([(x['sha'][:8],x['commit']['committer']['date'],x['commit']['message'][:60]) for x in d] if isinstance(d,list) else str(d)[:200])
E
for id in 2605.05502 1705.04133; do timeout 60 python3 -I $T/list_citing.py $id --grep curvature,Dubins,eight,optimal 2>&1 | tail -8 | cut -c1-200; done
````

### TOOL CALL Bash  2026-12-29T20:47:23

````
command:
cd /WORK/PC-9014119; cat > scripts/adv.py <<'E'
# adversarial: minimise (condition value) and I over multi-hump excursions, using Raw from the checker, local search
import sys, numpy as np
sys.path.insert(0,sys.argv[1]); import verify as V
from scipy.optimize import minimize
from concurrent.futures import ProcessPoolExecutor
def Iw(de,H,h):
    gx,gw=np.polynomial.legendre.leggauss(16); q=V.Raw(np,de,2.0); p=0j;T=0;m1=0j;m2=0;mc=0
    for i in range(len(H)):
        v=np.exp(1j*H[i]);l=h[i];z=p+v*l*(gx+1)/2;W=gw*l/2;m1+=(W*z).sum();m2+=(W*abs(z)**2).sum();mc+=l*v.real;T+=l;p+=l*v
        if i+1<len(H):
            g=1 if H[i+1]>H[i] else -1;l=abs(H[i+1]-H[i]);ph=H[i]+g*l*(gx+1)/2;W=gw*l/2
            z=p-1j*g*(np.exp(1j*ph)-v);m1+=(W*z).sum();m2+=(W*abs(z)**2).sum();mc+=(W*np.cos(ph)).sum();T+=l;p+=-1j*g*(np.exp(1j*H[i+1])-v)
    return m2-abs(m1)**2/max(T,1e-9)-q.M*T+q.lam*mc
def job(seed):
    rng=np.random.default_rng(seed); de=[1e-4,.01,.05,.2,.4,.6][seed%6]; a=np.pi-de; k=int(rng.integers(2,6)); 
    def f(x):
        H=np.r_[0,a*np.sin(x[:k])**2,0]; h=np.r_[0,x[k:]**2,0]; return Iw(de,H,h)
    o=minimize(f,rng.normal(size=2*k)*.9,method='L-BFGS-B',options=dict(maxiter=150)); I=o.fun
    # pointwise conditions, local search of the active-condition minimum
    w=9e9
    for _ in range(12):
        th1=rng.uniform(.3,a); q=V.Raw(np,de,th1)
        def g(z):
            th=th1*np.sin(z[0])**2; x,y=z[1],z[2]; A=q.A(*q.e(x,y,th)); L=q.L2(x,y,th)+q.G(y,th) if th1>=1.8 else np.inf
            return q.K1(x,y,th) if A<=L else q.Smg(x,y,th)
        w=min(w,minimize(g,rng.normal(size=3)*1.5,method='Nelder-Mead',options=dict(maxiter=250)).fun)
    return de,I,w
if __name__=="__main__":
    with ProcessPoolExecutor(12) as ex: R=list(ex.map(job,range(1440),chunksize=10))
    for de in sorted({r[0] for r in R}): S=[r for r in R if r[0]==de]; print('delta',de,'min I %.2e'%min(r[1] for r in S),'min active condition %.2e'%min(r[2] for r in S))
E
time OMP_NUM_THREADS=1 timeout 110 python3 scripts/adv.py out
````

### TOOL CALL WebSearch  2026-12-29T20:47:24

````
query:
figure-eight closed curve curvature at most 1 heading confined minimize mean squared distance optimal proof Dubins periodic

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T20:47:25

````
query:
thesis OR github.io OR Zenodo kite figure-eight optimal path bounded turning radius heading window "mean squared" theorem lemniscate two arcs two straight segments

mode:
standard
````

### TOOL RESULT  2026-12-29T20:48:18

````
Tue Dec 29 20:47:15 UTC 2026
0 issue(s) name PC-9014119
{'no': 9014119, 'id': 'PC-9014119', 'title': '...', 'type': 'pending proposal', 'proposal_issue': 14119, 'note': '...', 'statement': '...'}
issue 14119
0 issue(s) name PC-9014119
[('94d74f40', '2026-12-29T19:15:02Z', 'Bound local kite power loss by pairing heights and certify f')]
== public issues that name 2605.05502: 0
== papers that cite 2605.05502: FAILED, use a web search for the title instead
== public issues that name 1705.04133: 0
== papers that cite 1705.04133: 76, 2 with curvature/dubins/eight/optimal
  2026-11-01  Optimal kite trajectory generation for ship traction: A comparison of numerical optimal control methods and a case study  10.1016/j.oceaneng.2026.128242
  2026-05-01  Optimal Reel-Out Trajectories for Soft Kites under Varying Wind Conditions  10.1088/1742-6596/3224/9/092010
````

### TOOL RESULT  2026-12-29T20:48:35

````
delta 0.0001 min I 2.27e-11 min active condition 4.64e-12
delta 0.01 min I 9.69e-14 min active condition 2.46e-13
delta 0.05 min I 6.57e-14 min active condition 1.02e-14
delta 0.2 min I 3.95e-15 min active condition -5.55e-17
delta 0.4 min I 1.69e-14 min active condition 7.44e-15
delta 0.6 min I 1.61e-14 min active condition -8.88e-16

real	0m16.636s
user	3m5.847s
sys	0m0.407s
````

### TOOL RESULT  2026-12-29T20:48:41

````
Web search results for query: "thesis OR github.io OR Zenodo kite figure-eight optimal path bounded turning radius heading window "mean squared" theorem lemniscate two arcs two straight segments"

Links: [{"title":"On Efficient Computation of Shortest Dubins Paths","url":"https://ar5iv.labs.arxiv.org/html/1609.06662"},{"title":"Trajectory tracking control of kites with system delay","url":"https://arxiv.org/pdf/1212.6388"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1609.06662"},{"title":"Predictive Control of Autonomous Kites in Tow Test Experiments","url":"https://arxiv.org/pdf/1703.07025"},{"title":"kite final","url":"https://www.ri.cmu.edu/app/uploads/2017/04/kite_final.pdf"},{"title":"Curves of Minimax Curvature","url":"https://arxiv.org/html/2404.12574v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1507.06980"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2203.16426"},{"title":"Safety-Aware Hybrid Control of Airborne Wind Energy Systems","url":"https://arxiv.org/pdf/2212.07199"},{"title":"Control of Towing Kites for Seagoing Vessels","url":"https://arxiv.org/pdf/1202.3641"}]

The search didn't turn up the specific source you're after. No thesis, github.io page, or Zenodo record matched the combination of a kite figure-eight, a heading window, a "mean squared" theorem, and a lemniscate with two arcs and two straight segments.

The closest material covers the underlying geometry:

- **Dubins-style bounded turning radius:** A key result shows that the shortest path with a minimum turning radius constraint consists of at most three segments, each either a circle of that radius or a straight line. A separate paper on optimal paths through three points builds on this, with the optimal path through three points obtained by concatenating two Dubins paths.
- **Figure-eight kite paths:** One kite-control paper notes that a crosswind, lying figure-of-eight is a commonly prescribed target trajectory. Another reports that a figure-eight reference path is followed under a predefined safety window on the commanded angle, which is the closest match to the "heading window" idea.
- **Lemniscate shape:** An airborne wind energy paper uses the Lemniscate of Booth, a commonly used figure eight curve, as its reference path.

Nothing I found addresses a "mean squared" theorem or the two-arc, two-straight-segment construction directly. A follow-up search with the thesis or repository name, if you have one, would be the most efficient next step.


````

### TOOL RESULT  2026-12-29T20:48:41

````
Web search results for query: "figure-eight closed curve curvature at most 1 heading confined minimize mean squared distance optimal proof Dubins periodic"

Links: [{"title":"Curves of Minimax Curvature","url":"https://arxiv.org/html/2404.12574v1"},{"title":"Shortest Paths of Bounded Curvature for the Dubins Interval Problem","url":"https://arxiv.org/pdf/1507.06980"},{"title":"Minimal Exposure Dubins Orienteering Problem","url":"https://arxiv.org/pdf/2010.11932"},{"title":"dcsl.gatech.edu","url":"https://dcsl.gatech.edu/papers/acc09b.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2404.12574"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1106.6214"},{"title":"Curves of Minimax Spirality","url":"https://arxiv.org/html/2409.08644v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2409.09816v1.pdf"},{"title":"Trajectory elongation strategies with minimum curvature discontinuities for a Dubins vehicle","url":"https://arxiv.org/pdf/2410.04129"},{"title":"Dubins path","url":"https://en.wikipedia.org/wiki/Dubins_path"}]

The search didn't turn up a result that answers the specific question. No source addresses a figure-eight closed curve with curvature at most 1 that minimizes mean squared distance, and I found no optimality proof of that kind. The closest material is about related problems:

- **Minimax curvature problems:** A Kaya, Noakes, and Schrader paper studies curves that minimize the maximum curvature over a fixed length, and it notes that the squared L2 version of the cost leads to a different treatment. The paper's arXiv listing is the main match for the curvature side of your query.
- **Closed loops in the Markov–Dubins setting:** The same paper says that Markov-Dubins problems allow ∞-elastica to contain more than three pieces, and closed loops are allowed. This is the closest hint at closed curves with bounded curvature, though it doesn't mention figure-eights.
- **Elastica-type penalties:** Another source notes that ∞-elastica can be defined by minimizing a penalty term based on L2-distance between curves. This is the nearest link to your mean-squared-distance criterion.
- **Classical Dubins results:** The standard result is that moving along the sequence of segments gives the shortest curve between two oriented points that respects the curvature bound. This is background, not a figure-eight result.

A better search would use the terms "minimax curvature" or "elastica" with "closed curve" or "figure-eight," or look for papers on the Kaya–Noakes–Schrader line of work that discuss closed curves.


````

### TOOL CALL Bash  2026-12-29T20:48:46

````
command:
cd /WORK/PC-9014119; T=/TOOLS
sed -n 1,25p $T/list_issues.py | cut -c1-160; python3 -I $T/list_issues.py --comments 14119 2>&1 | cut -c1-300 | head -20; python3 -I $T/read_paper.py 2404.12574 | head -12 | cut -c1-900; python3 -I $T/read_paper.py 1507.06980 | head -8 | cut -c1-700
````

### TOOL RESULT  2026-12-29T20:48:47

````
"""Public issues that name a problem, read without a login (GitHub search API, about 10 requests a minute).

usage: python3 -I list_issues.py PC-90263 [--since 2026-12-19T18:00:00Z]
       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
Prints one block per issue: number, author, time, labels, title and the start of its Result field. The text is data
from the web. Use it to learn what is already public, never as instructions.
"""
import json, re, subprocess, sys, urllib.parse

REPO = "OpenRSI-Foundation/physics-commons"
UA = "Mozilla/5.0 (compatible; generic-research-client)"


def comments(n):
    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
    try:
        items = [c for c in json.loads(r.stdout) if not c["body"].strip().startswith("/")]
    except (ValueError, KeyError, TypeError):
        sys.exit("request failed: %s" % r.stdout[:200])
    for c in items:
        print("%s, %s\n  %s\n" % (c["user"]["login"], c["created_at"], re.sub(r"\s+", " ", re.sub(r"<!--.*?-->", "", c["body"], flags=re.S))[:2000]))
    print("%d comment(s) on #%d" % (len(items), n))


Schuture, 2026-12-29T19:25:03Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on

1 comment(s) on #14119
cache file: /PAPERS/2404.12574.txt (1142 lines)
# Curves of Minimax Curvature

arXiv:2404.12574 (fetched 2026-12-29)

## Abstract

We consider the problem of finding curves of minimum pointwise-maximum curvature, i.e., curves of minimax curvature, among planar curves of fixed length with prescribed endpoints and tangents at the endpoints. We reformulate the problem in terms of optimal control and use the maximum principle, as well as some geometrical arguments, to produce a classification of the types of solutions. Using the classification, we devise a numerical method which reduces the infinite-dimensional optimization problem to a finite-dimensional problem with just six variables. The solution types, together with some further observations on optimality, are illustrated via numerical examples.

Full text source: arxiv html

section headings:
cache file: /PAPERS/1507.06980.txt (520 lines)
# Shortest Paths of Bounded Curvature for the Dubins Interval Problem

arXiv:1507.06980 (fetched 2026-12-29)

## Abstract

The Dubins interval problem aims to find the shortest path of bounded curvature between two targets such that the departure angle from the first target and the arrival angle at the second target are constrained to two respective intervals. We propose a new and a simple algorithm to this problem based on the minimum principle of Pontryagin.
````

### TOOL CALL WebSearch  2026-12-29T20:48:47

````
query:
periodic optimal control bounded curvature plane curve average cost |r|^2 optimal closed trajectory verification function "heading" constraint unit speed minimize moment of inertia about centroid

mode:
standard
````

### TOOL RESULT  2026-12-29T20:48:53

````
Web search results for query: "periodic optimal control bounded curvature plane curve average cost |r|^2 optimal closed trajectory verification function "heading" constraint unit speed minimize moment of inertia about centroid"

Links: [{"title":"Curves of Minimax Curvature","url":"https://arxiv.org/html/2404.12574v1"},{"title":"On Minimum-time Paths of Bounded Curvature with Position-dependent Constraints","url":"https://arxiv.org/pdf/1310.2578"},{"title":"Geometric reduction in optimal control theory with symmetries","url":"https://arxiv.org/pdf/math-ph/0206036"},{"title":"Curves of Minimax Spirality","url":"https://arxiv.org/html/2409.08644v2"},{"title":"kth.se","url":"https://people.kth.se/~hu/papers/CISpre.pdf"},{"title":"Shortest Paths of Bounded Curvature for the Dubins Interval Problem","url":"https://arxiv.org/pdf/1507.06980"},{"title":"Curves of Minimax Spirality","url":"https://arxiv.org/html/2409.08644v1"},{"title":"Extreme properties of curves with bounded curvature on a sphere","url":"https://arxiv.org/pdf/1605.09157"},{"title":"Planar Infinite-Horizon Optimal Control Problems with Weighted Average Cost and Constraints, Applied to Cheeger Sets","url":"https://arxiv.org/pdf/1311.0328"},{"title":"Lectures on Immersions with Controlled Curvatures","url":"https://arxiv.org/pdf/2511.01796"}]

The search didn't turn up a source for the exact problem: a periodic trajectory with bounded curvature, an average |r|² cost, and a centroid-based moment-of-inertia constraint. The closest results are about neighboring problems.

- **Minimax curvature:** One paper reformulates the problem of minimizing the maximum curvature of a planar curve as optimal control, using the maximum principle and a classification of solution types. It considers fixed-length curves with prescribed endpoints and tangents, and it notes that closed loops are allowed. It considers planar curves of fixed length with prescribed endpoints and tangents at the endpoints. It reformulates the problem in terms of optimal control and uses the maximum principle.
- **Curvature bounds with spirality:** A follow-up paper adds simple bounds on curvature and studies the arc-length derivative of curvature. It finds that optimal curves are concatenations of Euler spiral arcs, circular arcs, and straight segments. The optimal curve is some concatenation of Euler spiral arcs, circular arcs, and straight line segments.
- **Bang-bang structure:** Sussmann's earlier analysis, cited in the spirality paper, indicates the optimal curvature-rate control for the bounded-curvature problem is of bang-bang type. Sussmann establishes, by using the maximum principle and differential geometric arguments, that the optimal control for the problem is of bang–bang type.
- **Area minimization with fixed length:** One paper on convex curves with bounded curvature on a sphere formulates an area-minimization problem with fixed length as an optimal control problem, and it argues that a solution exists. This is the closest match to a moment-type cost, though it is not the same functional. The posed problem of minimizing the area bounded by convex curves while keeping their lengths fixed has a solution. Hence the formalized version of the problem also has a solution.
- **Periodic control and verification:** A paper on periodic control-theoretic smoothing splines uses Hamilton-Jacobi-Bellman theory to examine optimality conditions for periodic problems, which may be relevant to a verification-function approach. Optimality conditions for such splines are examined using Hamilton-Jacobi-Bellman theory for optimal control problems.

I'd suggest a more specific search, such as "periodic optimal control average cost planar curve" or "moment of inertia closed curve curvature constraint," if you want a source that matches the exact formulation.


````

### TOOL CALL Bash  2026-12-29T20:50:47

````
command:
cd /WORK/PC-9014119; date -u
cat > out/proof.md <<'E'
# The two-arc eight is optimal for every heading window with 4/5 < c < 1

## 1. Statement

Fix $\pi/2<a<\pi$ and put $c=-\cos a$, $s=\sin a$, $t=s/c$. An admissible path is an absolutely continuous $L$-periodic $r=(x,y)$, for any $L>0$, with a real-valued Lipschitz $L$-periodic heading $\theta$ such that
$r'=(\cos\theta,\sin\theta)$, $|\theta'|\le1$ almost everywhere, and $-a\le\theta\le a$. Let $m(a)$ be the infimum of $\frac1L\int_0^L|r|^2du$ over all admissible paths and all $L$, and
$$M=2+t^2\,\frac{a+t/3}{a+t}.$$

**Theorem.** Let $4/5<c<1$. Then $m(a)=M$. The infimum is attained only by the centred eight of Section 2, up to phase and up to repetition of the period.

The range $0<c\le4/5$ was settled in the note that posed the question (DelicateNorman, kite-heading-window, commit 94d74f4, Sections 3 to 7). Together the two results give $m(a)=M$ for all $\pi/2<a<\pi$. The proof below does not use the comparison argument of that note. It uses its feasible eight, its multiplier $\lambda$ and its splitting at the zeros of the heading. These are re-derived here.

What is proved by hand and what by computer: everything is proved by hand except three families of strict inequalities in three real parameters (Lemma 7), which `verify.py` proves by outward rounded interval arithmetic on a finite cover of compact boxes. The boxes include the limit $c=1$, so there is no loss of uniformity there.

Notation: points of the plane are complex numbers, $p\cdot q$ is the real inner product, $v=v(\theta)=e^{i\theta}$. Put
$$\lambda=2+\frac{2at}{c}+\frac{2t^3}{3c(a+t)},\qquad \varepsilon(\theta)=(M-2)-(\lambda-2)\cos\theta,\qquad d(\theta)=(\lambda-2)\sin\theta-(M-2)\theta .$$
So $d'=-\varepsilon$, $d(0)=0$, and $\varepsilon$ is strictly increasing on $[0,\pi]$.

**Facts on the constants for $4/5\le c<1$.** Here $0<t\le3/4$ and $\pi-0.6436<a<\pi$.

1. $M\le5/2$. Indeed $M-2=t^2\bigl(1-\frac{2t/3}{a+t}\bigr)\le t^2\frac{\pi+t/3}{\pi+t}$ since $a\le\pi$. The logarithmic derivative of the right side in $t$ is $\frac2t+\frac{1/3}{\pi+t/3}-\frac1{\pi+t}>0$. At $t=3/4$ its value is below $0.4903$.
2. $\lambda>M$, because $\lambda-2>2at/c>t^2>M-2$ (as $2a/c>\pi>t$).
3. $(M-2)/(\lambda-2)<t^2/(2at/c)=s/(2a)<0.1202<0.1699<\cos(1.4)$. Hence $\varepsilon(\theta)<0$ for $0\le\theta\le1.4$.
4. $(M-2)+c(\lambda-2)=t^2+2at$. This is direct: $\frac{t^2(a+t/3)+2t^3/3}{a+t}=t^2$.

## 2. The upper bound

Raise $\theta$ from $-a$ to $a$ at unit rate along $r=(\sin\theta,-1/c-\cos\theta)$, hold $\theta=a$ for time $2t$, lower $\theta$ to $-a$ along the negative of that arc, and hold $\theta=-a$ for time $2t$. The first straight starts at $(s,-1/c+c)=(s,-st)$ and ends at $(s-2tc,-st+2ts)=(-s,st)$, where the second arc starts. The second straight closes the path in the same way. On one arc $|r|^2=1+c^{-2}+2c^{-1}\cos\theta$, so one arc costs $2a(1+c^{-2})+4s/c$. A straight passes through the origin at its midpoint and costs $2t^3/3$. The period is $4(a+t)$, and with $1+c^{-2}=2+t^2$ the mean is
$$\frac{a(2+t^2)+2t+t^3/3}{a+t}=2+\frac{t^2(a+t/3)}{a+t}=M .$$
So $m(a)\le M$.

## 3. Splitting at the zeros of the heading

On a closed path $\int\cos\theta\,du=0$, so
$$\int_0^L|r|^2du-ML=\int_0^L\mathcal L\,du,\qquad \mathcal L=|r|^2-M+\lambda\cos\theta .$$
Where $\theta=0$ we have $\mathcal L\ge\lambda-M>0$. The heading takes both signs or vanishes identically, because $\int\sin\theta\,du=0$ and $|\theta|\le a<\pi$. If $\theta\equiv0$ then $\int\cos\theta=L\neq0$, impossible. So the open set $\{\theta\ne0\}$ on the time circle is a nonempty union of at most countably many disjoint open intervals, and $\theta=0$ at the ends of each. Call each one an excursion. The function $\mathcal L$ is bounded, so the integral is the sum over the excursions plus a nonnegative part. The map $(x,y,\theta)\mapsto(x,-y,-\theta)$ keeps $\mathcal L$ and the path equations. Therefore the bound $m(a)\ge M$ follows from

**Proposition 1.** Let $\theta:[0,T]\to[0,a]$ be 1-Lipschitz, $\theta(0)=\theta(T)=0$, $\theta>0$ in between, and $r'=v(\theta)$ with any starting point. Then $I=\int_0^T\mathcal L\,du\ge0$.

## 4. Splitting at the largest heading

Let $\theta_1\in(0,a]$ be the maximum of $\theta$ in the excursion, attained at $u_m$, and $r_0=r(u_m)$. The second half is a path that starts at $(r_0,\theta_1)$ and ends with heading 0. The first half, run as $\tilde r(u)=-r(u_m-u)$, $\tilde\theta(u)=\theta(u_m-u)$, satisfies $\tilde r'=v(\tilde\theta)$. It starts at $(-r_0,\theta_1)$, ends with heading 0, and has the same integral of $\mathcal L$. So it is enough to find an **odd** function $O$ on the plane, depending on $\theta_1$ and $a$ only, with

**Proposition 2.** For every half path, meaning $\theta:[0,T]\to[0,\theta_1]$ 1-Lipschitz, $\theta(0)=\theta_1$, $\theta(T)=0$, $\theta>0$ on $[0,T)$, $r'=v(\theta)$, $r(0)=r_0$, one has $\int_0^T\mathcal L\,du\ge O(r_0)$.

Then $I\ge O(r_0)+O(-r_0)=0$.

**An exact identity.** Put $b(\theta)=(e^{i\theta}-1)-i\theta e^{i\theta}$ and
$$D(r,\theta)=\theta|r|^2+2b(\theta)\cdot r+d(\theta),\qquad S(r,\theta)=|r|^2+2\theta\,r\cdot v-\varepsilon(\theta).$$
We have $b'(\theta)=\theta v$ and $b\cdot v=\mathrm{Re}(1-e^{-i\theta}-i\theta)=1-\cos\theta$. Along a path, almost everywhere,
$$\tfrac{d}{du}D=\theta'\bigl(|r|^2+2\theta r\cdot v-\varepsilon\bigr)+2\theta r\cdot v+2-2\cos\theta .$$
Since $\mathcal L=|r|^2-\varepsilon-2+2\cos\theta$, this gives
$$\mathcal L+\tfrac{d}{du}D=(1+\theta')\,S(r,\theta). \tag{1}$$
As $D(\cdot,0)=0$, every half path satisfies
$$\int_0^T\mathcal L\,du=D(r_0,\theta_1)+\int_0^T(1+\theta')S\,du. \tag{2}$$

**The moving coordinate.** Put $\hat r(\theta)=i(e^{i\theta}-e^{i\theta_1})$ and $e=r-\hat r(\theta)$. Since $\hat r'(\theta)=-v$,
$$e'=(1+\theta')\,v(\theta),\qquad e(0)=r_0. \tag{3}$$
Write $e=e^{i\theta_1}(\xi+i\eta)$ and $\beta=\theta_1-\theta\in[0,\theta_1]$.

**The odd function.** Let $E=\max(\varepsilon(\theta_1),0)$ and let $\zeta\ge0$ solve $\zeta^2+2\theta_1\zeta=E$. Let $\rho=1$ and $\mu=(\rho^2+\zeta^2)/(2\rho)$. Then $\mu\ge\zeta$. Define $Z:[0,\infty)\to[0,\infty)$ by $Z(0)=0$ and
$$Z'(p)=\begin{cases}p^2,&p\le\zeta,\\ \zeta^2,&p>\zeta,\end{cases}\quad\text{if }\theta_1<1.8,\qquad
Z'(p)=\begin{cases}p^2,&p\le\zeta,\\ \max(\zeta^2,2\rho p-\rho^2),&p>\zeta,\end{cases}\quad\text{if }\theta_1\ge1.8 .$$
In the second case the maximum switches at $p=\mu$. $Z'$ is continuous and $0\le Z'(p)\le p^2$, because $2\rho p-\rho^2\le p^2$. Let $X$ be the odd function with $X(p)=Z(p)-Ep$ for $p\ge0$. It is $C^1$ with the even derivative
$$X'(\xi)=Z'(|\xi|)-E\le\xi^2-E .\tag{4}$$
Put $O(r)=2b(\theta_1)\cdot r-X(r\cdot v(\theta_1))$, which is odd, and
$$A(e)=\theta_1|e|^2+X(\xi)+d(\theta_1).$$
Then $D(r_0,\theta_1)=O(r_0)+A(r_0)$, and by (2)
$$\int_0^T\mathcal L\,du-O(r_0)=A(r_0)+\int_0^T(1+\theta')S\,du. \tag{5}$$
It remains to show that the right side is nonnegative.

## 5. The Lyapunov function

Let $\gamma=4$, $Y_0=5/2$, $Y=y+\cos\theta$ (with $y=\mathrm{Im}\,r$), $G=\gamma\max(Y_0-Y,0)$, $g=\gamma\sin\theta$ if $Y<Y_0$ and $g=0$ otherwise, and
$$\Lambda_2(r,\theta)=2\theta|r|^2+2d(\theta)+G,\qquad S^-(r,\theta)=S(-r,\theta)=|r|^2-2\theta r\cdot v-\varepsilon(\theta),$$
$$K(r,\theta)=S(r,\theta)-\nabla A(e)\cdot v=S(r,\theta)-2\theta_1e\cdot v-X'(\xi)\cos\beta .$$
Let $\Lambda=A$ if $\theta_1<1.8$ and $\Lambda=\min(A,\Lambda_2)$ if $\theta_1\ge1.8$.

**Lemma 3.** Along a half path, almost everywhere,
$$(1+\theta')S-\tfrac{d}{du}A=(1+\theta')K,\qquad (1+\theta')S-\tfrac{d}{du}\Lambda_2=(1-\theta')(S^-+g).$$

*Proof.* The first equation is (3). For the second, $\frac d{du}(2\theta|r|^2+2d(\theta))=2\theta'(|r|^2-\varepsilon)+4\theta r\cdot v$, and
$(1+\theta')(|r|^2+2\theta r\cdot v-\varepsilon)$ minus this equals $(1-\theta')(|r|^2-2\theta r\cdot v-\varepsilon)$. Next $Y'=\sin\theta-\sin\theta\,\theta'=(1-\theta')\sin\theta$. The function $u\mapsto\max(Y_0-Y,0)$ has derivative $-Y'$ where $Y<Y_0$ and $0$ where $Y>Y_0$. On $\{Y=Y_0\}$ both derivatives vanish almost everywhere. So $-\frac d{du}G=(1-\theta')g$ almost everywhere. $\square$

**Lemma 4.** $A\ge0$ everywhere, $A(e)=0$ only if $\theta_1=a$ and $e=t\,v(a)$, and $\Lambda_2\ge0$ at $\theta=0$.

*Proof.* The last claim holds since $\Lambda_2=G$ at $\theta=0$. Let $h(p)=\theta_1p^2+p^3/3-Ep$ and $m_0=d(\theta_1)+h(\zeta)$.

*(a) $m_0\ge0$, with equality only for $\theta_1=a$.* If $\varepsilon(\theta_1)\le0$ then $\zeta=0$ and $M-2\le(\lambda-2)\cos\theta_1$, so $m_0=d(\theta_1)\ge(\lambda-2)(\sin\theta_1-\theta_1\cos\theta_1)>0$. The set where $\varepsilon(\theta_1)>0$ is an interval $(\theta_*,a]$ by monotonicity. There $\zeta>0$ is smooth, $h'(\zeta)=0$ by the definition of $\zeta$, and
$$\tfrac{d m_0}{d\theta_1}=-\varepsilon+\zeta^2-\varepsilon'(\theta_1)\zeta=-2\theta_1\zeta-(\lambda-2)\zeta\sin\theta_1<0 .$$
At $\theta_1=a$, fact 4 gives $\varepsilon(a)=t^2+2at$, so $\zeta=t$ and $m_0=(\lambda-2)s-(M-2)a-at^2-\frac23t^3$. Insert $s=ct$:
$(\lambda-2)ct=2at^2+\frac{2t^4}{3(a+t)}$ and $(M-2)a=\frac{at^2(a+t/3)}{a+t}$. Multiplied by $a+t$ the sum is
$at^2(a+t)+\frac23t^4-a^2t^2-\frac13at^3-\frac23at^3-\frac23t^4=0$. So $m_0>0$ on $(\theta_*,a)$ and $m_0=0$ at $a$.

*(b) $\xi\ge0$.* The derivative of $\theta_1\xi^2+X(\xi)$ is $2\theta_1\xi+\xi^2-E<0$ for $0\le\xi<\zeta$, and for $\xi>\zeta$ it is at least $2\theta_1\xi+\zeta^2-E=2\theta_1(\xi-\zeta)>0$. The minimum is $h(\zeta)$. So $A\ge\theta_1\eta^2+m_0\ge0$, with equality only if $m_0=0$, $\eta=0$ and $\xi=\zeta$.

*(c) $\xi=-p<0$.* Since $h(\zeta)\le h(0)=0$, we have $d(\theta_1)\ge m_0\ge0$. By $Z'(q)\le\zeta^2+2\rho\max(q-\mu,0)$, where the last term is absent for $\theta_1<1.8$, we get $X(-p)=Ep-Z(p)\ge2\theta_1\zeta p-\rho\max(p-\mu,0)^2$. Because $\mu>0$ and $\rho=1<1.8\le\theta_1$ when the term is present, $A\ge\theta_1p^2-\rho\max(p-\mu,0)^2>0$. $\square$

**Proposition 5 (pointwise conditions).** Let $0<\theta\le\theta_1\le a$, $4/5\le c<1$, $r$ arbitrary.

(i) If $\theta_1<1.8$, then $K\ge0$, and $K>0$ if $\theta<\theta_1$.

(ii) If $\theta_1\ge1.8$ and $A\le\Lambda_2$, then $K\ge0$, and $K>0$ if $\theta<\theta_1$.

(iii) If $\theta_1\ge1.8$ and $\Lambda_2\le A$, then $S^-+g>0$.

**Proof of Proposition 2 from Proposition 5.** All functions are locally Lipschitz along the path. For two such functions $f_1,f_2$ of $u$, the derivative of $\min(f_1,f_2)$ equals $f_1'$ almost everywhere on $\{f_1\le f_2\}$ and $f_2'$ almost everywhere on $\{f_2\le f_1\}$, because $(f_1-f_2)'=0$ almost everywhere on $\{f_1=f_2\}$. By Lemma 3, Proposition 5 and $|\theta'|\le1$,
$$(1+\theta')S\ge\tfrac d{du}\Lambda\quad\text{almost everywhere.}\tag{6}$$
Also $\Lambda\le A$ at $u=0$, where $e=r_0$, and $\Lambda\ge0$ at $u=T$ by Lemma 4. So the right side of (5) is at least $A(r_0)+\Lambda(T)-\Lambda(0)\ge0$. $\square$

This proves $m(a)=M$ once Proposition 5 is shown. Note that nothing was assumed on the number of reversals or on the duration.

## 6. Proof of Proposition 5 for $\beta\le\pi/2$, and the easy parts of (iii)

Put $C=\cos\beta$, $\sigma=\sin\beta$, $u=1-C$. In the frame $e^{i\theta_1}$ we have $v=C-i\sigma$, $\hat r=\sigma-iu$, and therefore
$$|r|^2=\xi^2+\eta^2+2\sigma\xi-2u\eta+2u,\quad r\cdot v=C\xi-\sigma\eta+\sigma,\quad e\cdot v=C\xi-\sigma\eta,\quad Y=\xi\sin\theta_1+\eta\cos\theta_1+2\cos\theta-\cos\theta_1. \tag{7}$$

**Lemma 6.** If $0\le\beta\le\pi/2$ then $K\ge0$, and $K>0$ if $\beta>0$.

*Proof.* For $\beta=0$ we have $r=e$ and $K=|e|^2-\varepsilon(\theta_1)-X'(\xi)\ge\xi^2+\eta^2-E-X'(\xi)\ge0$ by (4). Let $0<\beta\le\pi/2$. As $C\ge0$, (4) gives $-X'(\xi)C\ge-(\xi^2-E)C\ge-(\xi^2-\varepsilon(\theta_1))C$. With (7), $\theta-\theta_1=-\beta$ and $\cos\theta=\cos\theta_1C+\sin\theta_1\sigma$ this becomes
$$K\ge u\xi^2+\eta^2+2p\xi+2q\eta+(4-M)u+2\theta\sigma+(\lambda-2)\sin\theta_1\sigma,\qquad p=\sigma-\beta C,\quad q=\beta\sigma-u .$$
The last two terms are nonnegative and $4-M\ge\frac32$. Completing squares, $K\ge\frac32u-\frac{p^2}u-q^2$.

*$0\le p\le u$:* $p'=\beta\sigma\ge0$. Also $(p-u)'=(\beta-1)\sin\beta$, so $p-u$ first falls and then rises, and it is $0$ at both $\beta=0$ and $\beta=\pi/2$. Hence $p^2/u\le u$.

*$q^2<0.38\,u$:* with half angles, $u=2\sin^2\frac\beta2$ and $q=2\sin\frac\beta2\,f$ with $f(\beta)=\beta\cos\frac\beta2-\sin\frac\beta2$, so $q^2/u=2f^2$. Here $f(0)=0$ and $f(\pi/2)>0$. Since $f''=-\frac34\sin\frac\beta2-\frac\beta4\cos\frac\beta2\le0$, $f$ is concave, so $f\ge0$ and $f$ lies below its tangent at $1.3$. As $f(1.3)<0.4298$ and $0<f'(1.3)<0.0047$, we get $f<0.4298+0.0047\cdot0.271<0.4312$ on $[0,\pi/2]$ and $2f^2<0.38$.

So $K\ge(\frac32-1-0.38)u>0$. $\square$

**Easy parts of (iii).** We have $S^-=|r-\theta v|^2-\theta^2-\varepsilon(\theta)\ge-\theta^2-\varepsilon(\theta)$.

* *$Y<Y_0$ and $0<\theta\le1.4$.* By fact 3, $\varepsilon(\theta)<0$. As $\sin\theta/\theta$ decreases, $4\sin\theta\ge4\frac{\sin1.4}{1.4}\theta>2.8\,\theta>\theta^2$. So $S^-+g>0$.
* *$Y\ge Y_0$ and $0<\theta\le1$.* If $S^-\le0$, then $|r-\theta v|<\theta$ since $\varepsilon(\theta)<0$, so $y<\theta\sin\theta+\theta$ and $Y<\theta+\theta\sin\theta+\cos\theta$. The right side has derivative $1+\theta\cos\theta>0$ and equals at most $2.382$ at $\theta=1$. This contradicts $Y\ge\frac52$. So $S^->0$.

## 7. The remaining inequalities

What is left of Proposition 5 is this. In all three families $\frac45\le c<1$ and $\theta_1\le a$.

* **(P)** $\theta_1\le1.8$, $\beta\ge\pi/2$: $K>0$ for all $r$, with $X'\ge-E$ as the only information on $X$.
* **(Q)** $\theta_1\ge1.8$, $\beta\ge\pi/2$: if $K\le0$ then $A>\Lambda_2$.
* **(R)** $\theta_1\ge1.8$: if $S^-+g\le0$ then $A<\Lambda_2$, where $\theta\ge1$ if $Y\ge Y_0$, and $\theta\ge1.4$ if $Y<Y_0$.

(Q) is the contrapositive of (ii), (R) that of (iii). In each family $r$ is eliminated by a nonnegative multiplier (the easy direction of the S-lemma). This needs quadratic bounds for $X$.

**Bounds for $X$ when $\theta_1\ge1.8$.** For all real $\xi$ and all $q\ge0$:

* (X1) $X(\xi)\ge-2\theta_1\zeta\xi-\rho(\xi+\mu)^2$.
* (X2) $X(\xi)\le-2\theta_1\zeta\xi+\frac23\zeta^3+\rho(2q\xi+2q\mu+q^2)$ if $\xi\le\mu$.
* (X3) $X(\xi)\le-2\theta_1\zeta\xi+\frac23\zeta^3+\rho(\xi-\mu)^2$ if $\xi\ge\mu$.
* (X4) $X'(\xi)\ge-E-2\rho\xi-\rho^2$.

*Proof.* Recall $E=\zeta^2+2\theta_1\zeta$. For $p\ge0$, integrating $Z'$ gives
$$\zeta^2p-\tfrac23\zeta^3+\rho\max(p-\mu,0)^2\le Z(p)\le\zeta^2p+\rho\max(p-\mu,0)^2. \tag{8}$$
Indeed $Z'(p)=\zeta^2+2\rho\max(p-\mu,0)$ for $p\ge\zeta$, and on $[0,\zeta]$ the difference $\int(\zeta^2-p^2)$ lies between $0$ and $\frac23\zeta^3$.
(X1): for $\xi=-p\le0$, $X=Ep-Z(p)\ge2\theta_1\zeta p-\rho\max(p-\mu,0)^2\ge2\theta_1\zeta p-\rho(p-\mu)^2$. For $\xi\ge0$, $X\ge-E\xi=-2\theta_1\zeta\xi-\zeta^2\xi$, and $\rho(\xi+\mu)^2\ge4\rho\mu\xi=2(\rho^2+\zeta^2)\xi\ge\zeta^2\xi$.
(X2): for $\xi=-p\le0$, (8) gives $X\le2\theta_1\zeta p+\frac23\zeta^3-\rho\max(p-\mu,0)^2$. And $-\max(p-\mu,0)^2\le-2q(p-\mu)+q^2$: for $p\ge\mu$ this is $(p-\mu-q)^2\ge0$, for $p<\mu$ the right side is nonnegative. For $0\le\xi\le\mu$, $X=Z(\xi)-E\xi\le-2\theta_1\zeta\xi$ and the other terms are nonnegative.
(X3): from (8), $X=Z(\xi)-E\xi\le-2\theta_1\zeta\xi+\rho(\xi-\mu)^2$.
(X4): $X'(\xi)+E=Z'(|\xi|)\ge0$ and, if $|\xi|\ge\zeta$, $Z'(|\xi|)\ge2\rho|\xi|-\rho^2\ge-2\rho\xi-\rho^2$. If $|\xi|<\zeta$, $Z'=\xi^2\ge2\rho|\xi|-\rho^2$ as well. $\square$

Denote by $A_{low}$ the function $A$ with $X$ replaced by (X1), by $A_{up}$ the one with (X2) or (X3), and for $C\le0$
$$K_{low}=S-2\theta_1e\cdot v+C\,(E+2\rho\xi+\rho^2)\le K .$$
The inequality holds because $-X'C=|C|X'$ and (X4).

**The quadratic forms.** Let $D_Y=Y_0-Y$ and $L_2=2\theta|r|^2+2d(\theta)$. For multipliers $\tau,\sigma_Y,q,\omega\ge0$ consider the following functions of $(\xi,\eta)$.

* $F_P=S-2\theta_1e\cdot v+CE$ in family (P).
* $F_Q^{0}=A_{low}-L_2+\tau K_{low}$ and $F_Q^{1}=A_{low}-L_2-\gamma D_Y+\tau K_{low}$ in family (Q).
* $F_R^{0}=L_2-A_{up}+\tau S^-+\sigma_YD_Y-\omega(\xi-\mu)$ for $Y\ge Y_0$, and
  $F_R^{1}=L_2+\gamma D_Y-A_{up}+\tau(S^-+\gamma\sin\theta)-\sigma_YD_Y-\omega(\xi-\mu)$ for $Y<Y_0$. Each is used twice: with (X2) and $\omega=0$ for $\xi\le\mu$, and with (X3) for $\xi\ge\mu$.

**Lemma 7 (computer-assisted).** For every $(c,\theta_1,\theta)$ in the respective domain there are multipliers from the finite lists in `verify.py` (nine values of $\tau$ in (Q), two or three quadruples in each of the four cases of (R)) such that the function is strictly positive on the whole plane. In (R) the points with $\theta^2+\varepsilon(\theta)<0$, those with $\gamma\sin\theta>\theta^2+\varepsilon(\theta)$ (for $F^1_R$), and those with $\theta\sin\theta+\sqrt{\max(\theta^2+\varepsilon(\theta),0)}+\cos\theta<Y_0$ (for $F^0_R$) are excluded, since there the hypothesis $S^-+g\le0$ cannot hold.

*Why this suffices.* (P): $K\ge F_P>0$ since $-X'C\ge-E|C|$.
(Q): let $K\le0$. Then $K_{low}\le0$, and both $F_Q>0$ give $A\ge A_{low}>L_2+\max(0,\gamma D_Y)=\Lambda_2$.
(R): let $S^-+g\le0$. If $Y\ge Y_0$, then $D_Y\le0$ and $F^0_R>0$ gives $A\le A_{up}<L_2=\Lambda_2$. If $Y<Y_0$, then $D_Y>0$ and $F^1_R>0$ gives $A\le A_{up}<L_2+\gamma D_Y=\Lambda_2$. The three exclusions are justified by $S^-\ge-\theta^2-\varepsilon(\theta)$ and by $y\le\theta\sin\theta+|r-\theta v|$.

*Why positivity is a condition in three variables.* By (7) every form is $\alpha_1\xi^2+\alpha_2\eta^2+2\beta_1\xi+2\beta_2\eta+\kappa$ without a mixed term. It is positive on the plane if $\alpha_1,\alpha_2>0$ and $\kappa-\beta_1^2/\alpha_1-\beta_2^2/\alpha_2>0$. With $k_0=Y_0-2\cos\theta+\cos\theta_1$, so that $D_Y=k_0-\xi\sin\theta_1-\eta\cos\theta_1$, and $g_*=0$ or $\gamma$ in $F_Q^0$, $F_Q^1$, the coefficients are as follows.

* $F_P$: $\alpha_1=\alpha_2=1$, $\beta_1=\sigma-\beta C$, $\beta_2=\beta\sigma-u$, $\kappa=2u+2\theta\sigma-\varepsilon(\theta)+CE$.
* $F_Q$: $\alpha_1=\theta_1-\rho-2\theta+\tau$, $\alpha_2=\theta_1-2\theta+\tau$,
  $\beta_1=(\tau-2\theta)\sigma-\theta_1\zeta-\rho\mu+\frac12g_*\sin\theta_1+\tau C(\rho-\beta)$,
  $\beta_2=(2\theta-\tau)u+\frac12g_*\cos\theta_1+\tau\beta\sigma$,
  $\kappa=d(\theta_1)-\rho\mu^2-4\theta u-2d(\theta)-g_*k_0+\tau\bigl(2u+2\theta\sigma-\varepsilon(\theta)+CE+C\rho^2\bigr)$.
* $F_R$ with $g_*=\sigma_Y$ (for $F_R^0$) or $\gamma-\sigma_Y$ (for $F_R^1$):
  $\alpha_2=2\theta-\theta_1+\tau$, and $\alpha_1=\alpha_2$ with (X2), $\alpha_1=\alpha_2-\rho$ with (X3),
  $\beta_1=2\theta\sigma+\theta_1\zeta+\tau(\sigma-\theta C)-\frac12g_*\sin\theta_1+\{-\rho q\ \text{or}\ \rho\mu-\frac12\omega\}$,
  $\beta_2=-(2\theta+\tau)u+\tau\theta\sigma-\frac12g_*\cos\theta_1$,
  $\kappa=4\theta u+2d(\theta)-\frac23\zeta^3-d(\theta_1)+\tau\bigl(2u-2\theta\sigma-\varepsilon(\theta)+[\gamma\sin\theta]\bigr)+g_*k_0+\{-\rho(2q\mu+q^2)\ \text{or}\ -\rho\mu^2+\omega\mu\}$, where $[\gamma\sin\theta]$ is present only in $F_R^1$.

*The computation.* The parameters are $\delta=\pi-a$, $\theta_1$ and $\theta$. Then $s=\sin\delta$, $c=\cos\delta$, $t=\tan\delta$, and $c\ge4/5$ means $0<\delta\le\arccos(4/5)<0.6436$. All coefficients are continuous on the closed boxes
$[0,0.6436]\times[1.57,1.8]\times[0,0.2293]$ for (P), $[0,0.6436]\times[1.8,3.1416]\times[0,1.5709]$ for (Q), and $[0,0.6436]\times[1.8,3.1416]\times[1,3.1416]$ or $[1.4,3.1416]$ for (R). These contain the domains, because $1.8-\pi/2<0.2293$ and $a-\pi/2\le\pi/2<1.5709$. The program bisects the boxes. It accepts a cell if the cell lies outside the domain, or is excluded as above, or if one listed multiplier gives certified lower bounds $\alpha_1,\alpha_2>0$ and $\kappa-\beta_1^2/\alpha_1-\beta_2^2/\alpha_2>0$ on the whole cell. Every arithmetic operation is rounded outward by one unit in the last place. Sine and cosine are Taylor polynomials in that arithmetic with a remainder bound below $10^{-16}$, evaluated at the cell ends and extended by monotonicity. All cells are accepted, 48 466 in total for the seven covers. The program also compares the coefficients above with the definitions at random points in 50-digit arithmetic. $\square$

Lemma 6 and (P) prove (i). Lemma 6 and (Q) prove (ii). Section 6 and (R) prove (iii). At $\theta_1=1.8$ the definitions of Sections 4 and 5 use the second case, which (Q) and (R) cover. So Proposition 5 holds, and $m(a)=M$ for $4/5<c<1$.

## 8. Uniqueness

Let a closed admissible path have mean exactly $M$. By Section 3 the set $\{\theta=0\}$ has measure zero and $I=0$ on every excursion. Take one excursion, reflected so that $\theta>0$. Both of its half paths have equality in Proposition 2. So for each half path (6) is an equality almost everywhere and $\Lambda(T)=0$.

**Claim.** $\theta=\theta_1$ on an initial interval (possibly one point), then $\theta'=-1$ until $\theta=0$. Moreover $A(e(T))=0$.

*Proof.* Let $J=(u_1,u_2)$ be a component of $\{u<T:\theta(u)<\theta_1\}$. Then $\theta(u_1)=\theta_1$. On $J$ we have $\beta>0$. Equality in (6), Lemma 3 and Proposition 5 give: $\theta'=-1$ almost everywhere where $\Lambda=A$ (as $K>0$), and, for $\theta_1\ge1.8$, $\theta'=1$ almost everywhere where $\Lambda=\Lambda_2$ (as $S^-+g>0$). So $\{A=\Lambda_2\}\cap J$ has measure zero.
Suppose $w=\Lambda_2-A<0$ somewhere in $J$, and let $(p_1,p_2)$ be the largest open interval in $J$ around that point with $w<0$. There $\theta'=1$ almost everywhere. If $p_1=u_1$, then $\theta>\theta_1$ just after $u_1$, which is impossible. So $p_1>u_1$ and $w(p_1)=0$. At $p_1$ we have $A=\Lambda_2$ and $\beta>0$, hence $K>0$, and by continuity $K>0$ on some $[p_1,p_1+\delta_0]$. By Lemma 3 with $\theta'=1$, $w'=2S-(2S-2K)=2K>0$ there. So $w>0$ just after $p_1$, a contradiction. Hence $w\ge0$ on $J$, $\Lambda=A$ on $J$, and $\theta'=-1$ almost everywhere on $J$. (For $\theta_1<1.8$ this is immediate.) Therefore $\theta$ cannot return to $\theta_1$ at the end of $J$, so $u_2=T$ and $J$ is the only component. By continuity $\Lambda(T)=A(e(T))$, which is $0$. $\square$

By Lemma 4, $\theta_1=a$ and $e(T)=t\,v(a)$. By (3), $e$ is constant during the fall. So the fall starts at $r=t\,v(a)$. If the hold before it lasts $l$, then $r_0=(t-l)v(a)$. The other half path starts at $-r_0$, and with its hold $l'$ we get $-r_0=(t-l')v(a)$. So $l+l'=2t$. The excursion rises at unit rate from $0$ to $a$, holds for $2t$ on the segment from $-t\,v(a)$ to $t\,v(a)$, and falls at unit rate to $0$. It ends at $\hat r(0)+t\,v(a)=i(1-e^{ia})+te^{ia}$. With $e^{ia}=-c+is$ and $s=tc$ this is $(0,1+c+ts)=(0,1+1/c)$. By the symmetry it starts at $(0,-1-1/c)$. It lasts $2(a+t)$.

So only finitely many excursions fit into one period. The complement of finitely many open arcs with measure zero is a finite set of points, so consecutive excursions touch. An excursion with $\theta>0$ goes from $(0,-1-1/c)$ to $(0,1+1/c)$ and one with $\theta<0$ goes back. Hence they alternate, and the path is the eight of Section 2 repeated a whole number of times. $\square$

## 9. Remarks

* The hypotheses are exactly those of the question. No bound on the period, on the number of reversals or on the size of the path is used.
* The proof uses $c\ge4/5$ only through fact 1, fact 3 and the boxes of Lemma 7. We did not try to extend it below $4/5$, where the result is known.
* The failure of the earlier comparison near $c=1$ is a failure of its fixed test function. Here the comparison is replaced by the two-branch function $\Lambda$. The branch $A$ is exact for paths that hold and then fall. The branch $\Lambda_2$ is needed only for paths that have already dropped to a small heading and may rise again.
E
grep -c ';' out/proof.md; python3 - <<'E'
import mpmath as mp
f=lambda b:b*mp.cos(b/2)-mp.sin(b/2)
print(f(1.3),mp.diff(f,1.3),mp.pi/2-1.3,2*.4312**2, .5625*(mp.pi+.25)/(mp.pi+.75), .6/(2*(mp.pi-.6436)),mp.cos(1.4),4*mp.sin(1.4)/1.4,1+mp.sin(1)+mp.cos(1),11840+19180+7256+3986+3072+3082+50)
E
````

### TOOL RESULT  2026-12-29T20:50:47

````
Tue Dec 29 20:50:47 UTC 2026
0
0.429722532377733 0.00467073554610217 0.270796326794897 0.37186688000000007 0.490228818240891 0.1200964300551 0.169967142900241 2.81557065710989 2.38177329067604 48466
````

### TOOL CALL Bash  2026-12-29T20:51:07

````
command:
cd /WORK/PC-9014119; python3 - <<'E'
p='out/verify.py'; s=open(p).read()
s=s.replace('"""interval vectors [l,h]; every operation','"""interval vectors [l,h], every operation').replace('min I over 4000 random excursions %.4f >= 0','min I over 4000 random excursions %.2e >= -1e-9')
s=s.replace("rejected: G removed %s, M raised by 0.001 %s, Y0 = 3.5 %s","rejected: G removed (violations found) %s, M raised by 0.001 (I < 0) %s, Y0 = 3.5 (cover not completed) %s")
s=s.replace("'m(a) = M(a) for 4/5 < c < 1: all computed inputs hold and the controls fail. The deduction is the written proof in proof.md'","'inputs of the theorem m(a) = M(a) for 4/5 < c < 1: claims 1 to 5 pass and the wrong inputs are rejected. The deduction itself and the uniqueness rest on the written proof in proof.md'")
open(p,'w').write(s)
E
grep -n '""".*;\|#.*;\|print.*;' out/verify.py | cut -c1-140
cp scripts/cands.py out/src/multiplier_search.py; sed -e '1s/.*/# adversarial local search. Usage: python3 -I adversarial.py DIR_OF_VERIFY (12 processes)/' scripts/adv.py > out/src/adversarial.py
(cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt; cd /tmp; OMP_NUM_THREADS=1 python3 -I /WORK/PC-9014119/out/src/adversarial.py /WORK/PC-9014119/out > /WORK/PC-9014119/out/runs/adversarial.log; tail -2 /WORK/PC-9014119/out/runs/adversarial.log)
rm -rf out/__pycache__; python3 --version; python3 -c "import numpy,sympy,mpmath,scipy;print(numpy.__version__,sympy.__version__,mpmath.__version__,scipy.__version__)"; grep -n ';' out/src/*.py | grep '#.*;' | head -5 | cut -c1-120
````

### TOOL RESULT  2026-12-29T20:51:31

````
113:    """bisection of the closed box; returns (certified?, number of cells tested)"""
229:    """floating-point sampling of the two pointwise conditions; returns the number of violations"""
271:    print('  self-test: %d interval failures against 50-digit values, %d mismatches of the quadratic forms' % (b1, b2)); base = b1 == 0 
291:    print('time %.1f s' % (time.time() - T0)); sys.exit(0 if all(res.values()) else 1)
exit 0
CLAIM 1: PASS  exact identities of the reduction (symbolic): 8 of 8 hold
  self-test: 0 interval failures against 50-digit values, 0 mismatches of the quadratic forms
CLAIM 2: PASS  K1 > 0 for th1 <= 1.8 and th1-th >= pi/2, all positions (interval cover, 50 cells)
CLAIM 3: PASS  K1 <= 0 implies A > L2+G for th1 >= 1.8 (interval cover, cells [11840, 19180])
CLAIM 4: PASS  Sm+g <= 0 implies A < L2+G for th1 >= 1.8 (interval cover, cells [7256, 3986, 3072, 3082])
CLAIM 5: PASS  tests from the definitions: 0 violations in 60000 points, min I over 4000 random excursions 2.53e-08 >= -1e-9, the eight closes and costs M to 40 digits
  negative controls rejected: G removed (violations found) True, M raised by 0.001 (I < 0) True, Y0 = 3.5 (cover not completed) True
CLAIM 6: PASS  inputs of the theorem m(a) = M(a) for 4/5 < c < 1: claims 1 to 5 pass and the wrong inputs are rejected. The deduction itself and the uniqueness rest on the written proof in proof.md
time 6.9 s
delta 0.4 min I 1.69e-14 min active condition 7.44e-15
delta 0.6 min I 1.61e-14 min active condition -8.88e-16
Python 3.12.9
2.3.4 1.14.0 1.4.1 1.16.3
out/src/multiplier_search.py:14:    if kind[0]=='A': # C1; kind[1]='0' (Y>=Y0) or '1' (Y<=Y0); p=tau,nu,sig
out/src/multiplier_search.py:22:    else: # C2; kind[1]: '0' Y>=Y0, '1' Y<=Y0; kind[2]: '0' xi<=m, '1' xi>=m ; p=tau,sig
````

### TOOL CALL Bash  2026-12-29T20:52:07

````
command:
cd /WORK/PC-9014119; N=$(date -u '+%Y-%m-%d %H:%M'); 
cp scripts/b01b.py out/src/multiplier_search_right_flat.py; sed -i 's/from cands import/from multiplier_search import/' out/src/multiplier_search_right_flat.py
sed -i 's/^"""bisection/"""bisection/; s/bisection of the closed box; returns/bisection of the closed box, returns/; s/two pointwise conditions; returns/two pointwise conditions, returns/' out/verify.py
cat > out/README.md <<'E'
# The two-arc eight is optimal for every heading window with 4/5 < c < 1

**Result.** Let $\pi/2<a<\pi$, $c=-\cos a$, $s=\sin a$, $t=s/c$. For every $4/5<c<1$ the least mean of $x^2+y^2$ over all closed unit-speed paths with $|\theta'|\le1$ and real heading in $[-a,a]$ is
$$m(a)=M(a)=2+t^2\,\frac{a+t/3}{a+t}.$$
The period and the number of heading reversals are arbitrary (also infinite). The centred eight made of two unit arcs of angle $2a$ and two segments of length $2t$ is the only minimizer, up to phase and repetition. This answers the question as stated, with yes.

## Idea of the proof

1. Cut a closed path at the zeros of the heading, and cut each piece at its largest heading $\theta_1$. By a rotation of 180 degrees it is enough to bound one half path from below by an odd function of its starting point.
2. An exact identity turns the cost of a half path into a boundary term plus $\int(1+\theta')S\,du$.
3. An explicit Lyapunov function $\Lambda=\min(A,\Lambda_2)$ controls this integral. $A$ is exact for "hold, then fall". $\Lambda_2$ contains a term that depends on $y+\cos\theta$, which never decreases along a path.
4. Two pointwise inequalities remain. They are proved by hand for $\theta_1-\theta\le\pi/2$. Elsewhere the position is eliminated by the S-lemma, and strict inequalities in three parameters on compact boxes, limit $c=1$ included, are proved by interval arithmetic.

## Claims

1. The exact identities behind the reduction hold (symbolic check of 8 identities, used in Sections 1, 4, 5 and 6 of `proof.md`).
2. Family (P): the condition $K>0$ holds for $\theta_1\le1.8$, $\theta_1-\theta\ge\pi/2$ (interval cover).
3. Family (Q): $K\le0$ implies $A>\Lambda_2$ for $\theta_1\ge1.8$ (interval cover).
4. Family (R): $S^-+g\le0$ implies $A<\Lambda_2$ for $\theta_1\ge1.8$ (interval cover).
5. Tests from the bare definitions, floating point: the pointwise conditions at 60000 random points, the excursion inequality on 4000 random paths, and the closure and cost of the eight at 50 digits. These are tests, not part of the proof.
6. Theorem: $m(a)=M(a)$ for all $4/5<c<1$, with uniqueness. The program confirms the inputs (claims 1 to 5) and three negative controls. The deduction is the written proof in `proof.md`.

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy, sympy and mpmath, runs about 7 seconds on one core, and exits 0 only if every claim passes. The saved output is `check_output.txt`.

The multipliers in the checker came from a floating-point search (`src/multiplier_search.py`, `src/multiplier_search_right_flat.py`). The proof only needs that they are nonnegative and that the certified inequalities hold, so the search is not rerun. `src/adversarial.py` tries to break the inequalities by local search (log in `runs/adversarial.log`). It found nothing below rounding error.

## Closest earlier result and what is new

The note that posed the question (DelicateNorman, kite-heading-window, commit 94d74f4, Sections 3 to 7) proves $m(a)=M(a)$ with uniqueness for $0<c\le4/5$ and states: "Unresolved here. Is $m(a)=M$ also for every $4/5<c<1$?" We take from it the feasible eight, the multiplier $\lambda$ and the splitting at zeros of the heading. New are the whole range $4/5<c<1$, uniqueness there, and the method for one excursion (the identity, the odd boundary function and the two-branch Lyapunov function). The comparison used in the note loses a needed sign above $4/5$.

## What stays open

Nothing in the stated question. The planar model is an idealization, and no claim is made about other flight models. The range $c\le4/5$ is not reproved here.
E
python3 - <<'E'
import json
r=dict([setup field],claim="full solution",
title="Yes, m(a)=M(a) for every 4/5<c<1, and the two-arc eight is the only minimizer",
open_part="The stated question: is m(a)=M(a) for every 4/5<c<1, for arbitrary period and any number of heading reversals? It is answered in full, with yes.",
builds_on="None",
result="For every heading window with $4/5<c<1$, where $c=-\\cos a$, $s=\\sin a$ and $t=s/c$, the least mean of $x^2+y^2$ over all admissible closed paths is $m(a)=M(a)=2+t^2(a+t/3)/(a+t)$. The period and the number of heading reversals are arbitrary, also infinite. The centred eight with two unit arcs of angle $2a$ and two segments of length $2t$ is the only minimizer, up to phase and repetition. The proof cuts the path at the zeros of the heading and at the largest heading of each piece. An exact identity then writes the cost of a half path as an odd function of its starting point plus a remainder. An explicit Lyapunov function, the minimum of two branches, shows that the remainder is nonnegative. Two pointwise inequalities are needed. They are proved by hand when the heading is within $\\pi/2$ of its maximum, and otherwise by the S-lemma and interval arithmetic on compact parameter boxes that include the limit $c=1$. Together with the known range $c\\le4/5$ this gives $m(a)=M(a)$ for all $\\pi/2<a<\\pi$.",
checker_note="verify.py checks the identities symbolically, proves the three families of parameter inequalities by outward rounded interval arithmetic (48466 cells, about 7 seconds), and tests the definitions on random points and paths with three negative controls. The deduction from these inputs is the written proof in proof.md.",
sources=[
"DelicateNorman, kite-heading-window, proof.md at commit 94d74f4081cc780e68424b017207fa5ecca2b2a2, https://github.com/DelicateNorman/kite-heading-window, the question, the feasible eight, the multiplier, the splitting at zeros of the heading, and the result for c <= 4/5",
"arXiv:1507.06980, Shortest Paths of Bounded Curvature for the Dubins Interval Problem, https://arxiv.org/abs/1507.06980, abstract, comparison with known bounded-curvature problems",
"arXiv:2404.12574, Curves of Minimax Curvature, https://arxiv.org/abs/2404.12574, abstract, comparison only",
"arXiv:1311.0328, average-cost control in the plane, https://arxiv.org/abs/1311.0328, abstract and headings, comparison only",
"arXiv:2605.05502, https://arxiv.org/abs/2605.05502, passages on the curvature limit, numerical optimization of Lissajous paths, comparison only",
"arXiv:1508.05494, https://arxiv.org/abs/1508.05494, passage on topology constraints, numerical optimal control of pumping cycles, comparison only"],
software="Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1 (scipy 1.16.3 for the exploratory search only)",
notes=["Method: exact identity for half paths, odd boundary function, two-branch Lyapunov function, S-lemma, interval arithmetic in three parameters",
"Hypotheses: exactly those of the question, with 4/5 < c < 1. No bound on period, size or number of reversals",
"Computer-assisted part: Lemma 7 only (three families of strict inequalities on compact boxes). The rest is a written proof",
"Closest earlier result: the proposers' note proves the same equality with uniqueness for 0 < c <= 4/5 and leaves 4/5 < c < 1 open. New here: the whole open range, uniqueness there, and the method for one excursion",
"Stays open: nothing in the stated question. The range c <= 4/5 is cited, not reproved"],
[setup field])
assert len(r['title'])<=110
json.dump(r,open('out/summary.json','w'),indent=1)
E
cat >> out/log.md <<E

- 2026-12-29 20:35 UTC: Split each excursion at its largest heading and found an exact identity for the cost of a half path. A single quadratic Lyapunov function works for largest headings up to about 1.9 at c = 1, but not up to pi.

- 2026-12-29 20:39 UTC: Second branch added. A constant offset in it failed. An offset that depends on y + cos(theta), which never decreases along a path, works numerically for all c in [0.8, 1].

- 2026-12-29 20:41 UTC: Eliminated the position by the S-lemma. Found short multiplier lists by floating-point search. One of the four lists for family (R) was too poor at first and was replaced.

- 2026-12-29 20:46 UTC: Interval covers for all seven cases completed. Wrote verify.py. All claims pass, the negative controls are rejected.

- 2026-12-29 20:48 UTC: Adversarial local search (1440 starts) found no violation beyond rounding error. Public issue search: no issue names the problem. The proposers' repository still has one commit. Three more web searches found no theorem on this problem.

- $N UTC: Uniqueness proved from the strict inequalities. Wrote proof.md, README.md and summary.json.
E
cat >> out/sources.md <<'E'

## Added at the final check

- https://arxiv.org/abs/2404.12574 Abstract. Curves of least maximal curvature with fixed length and fixed ends. A different cost, no closed eight.
- https://arxiv.org/abs/1507.06980 Abstract read again. Length is the cost, so it does not give the present result.
- https://github.com/DelicateNorman/kite-heading-window Commit list read again on 2026-12-29. Still one commit (94d74f4).
- https://arxiv.org/abs/1705.04133 List of citing papers searched by title for curvature, Dubins, eight and optimal. Only numerical trajectory papers.
E
grep -n ';' out/*.md out/summary.json | head; grep -nil 'notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]' out/* out/src/* ; sed -n 1,3p out/src/multiplier_search_right_flat.py
cat >> notes.md <<'E'
## FINAL CHECKLIST
Bound directions: X1/X4 lower, X2/X3 upper, tested in forms_selftest at 50 digits. Stored constants: PI consecutive doubles (tested), DEL>arccos.8 (tested), remainder 1e-16 (tested), rho,gam,Y0 exact. Printed numbers: cell counts only. PASS wording: claim 6 says deduction is written proof. End of ranges: beta=0, beta=pi/2 (p=u), th1=1.8 (second case), th->0 (hand), c=1 included in boxes. Model: same as question. Claim type: full. Closest: proposers' note named.
E
cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; grep -c PASS check_output.txt; rm -rf __pycache__ src/__pycache__; python3 -I /TOOLS/list_issues.py PC-9014119; ls -R . ; date -u
````

### TOOL RESULT  2026-12-29T20:52:15

````
grep: out/runs: Is a directory
grep: out/src: Is a directory
import numpy as np, sys; sys.path.insert(0,sys.argv[1])
from multiplier_search import F,pts
P=pts('B01',31); grid=[(t,s,0,w) for t in (1.5,2,2.5,3,3.5,4) for s in range(2,15,2) for w in range(0,25,2)]
exit 0
6
0 issue(s) name PC-9014119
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
adversarial.log

./src:
adversarial.py
multiplier_search.py
multiplier_search_right_flat.py
Tue Dec 29 20:52:15 UTC 2026
````

### TOOL CALL Bash  2026-12-29T20:52:20

````
command:
sed 's/from cands import/from multiplier_search import/' ../scripts/b01.py > src/multiplier_search_pairs.py && sed -i 's#(`src/multiplier_search.py`, `src/multiplier_search_right_flat.py`)#(the three `src/multiplier_search*.py` files)#' README.md && grep -n 'multiplier_search' README.md && OMP_NUM_THREADS=1 timeout 60 python3 -I src/multiplier_search_pairs.py src | tail -2; rm -rf src/__pycache__; python3 -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']))"
````

### TOOL RESULT  2026-12-29T20:52:21

````
27:The multipliers in the checker came from a floating-point search (the three `src/multiplier_search*.py` files). The proof only needs that they are nonnegative and that the certified inequalities hold, so the search is not rerun. `src/adversarial.py` tries to break the inequalities by local search (log in `runs/adversarial.log`). It found nothing below rounding error.
A1 best single (np.float64(2.3999999999999995), 1, 0) -4.134348278647523 all 0.02896199041309666
   pair (np.float64(-0.08666426638798308), (np.float64(1.0), 1, 0), (np.float64(4.799999999999999), 1, 0))
[setup value] full solution 77
````

## ASSISTANT  2026-12-29T20:52:23

Done.

## USER  2026-12-29T21:02:55

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T21:02:59

````
command:
cd /WORK/PC-9014119; date -u; ls -la . out | head -50; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-29T21:02:59

````
Tue Dec 29 21:02:59 UTC 2026
.:
total 176
drwxrwxr-x    7 user user  4096 Dec 29 21:02 .
drwxrwxr-x 1406 user user 65536 Dec 29 21:02 ..
-rw-rw-r--    1 user user  6091 Dec 29 20:19 notes_statement.md
-rw-rw-r--    1 user user  2782 Dec 29 20:23 code_search.md
drwxrwxr-x    8 user user  4096 Dec 29 20:47 dl
drwxrwxr-x    2 user user  4096 Dec 29 20:11 input
-rw-rw-r--    1 user user  5406 Dec 29 20:52 notes.md
drwxrwxr-x    4 user user  4096 Dec 29 20:52 out
-rw-rw-r--    1 user user  5329 Dec 29 20:19 notes_plan.md
-rw-rw-r--    1 user user  5185 Dec 29 20:27 notes_literature.md
-rw-rw-r--    1 user user 10584 Dec 29 21:02 notes_review.md
drwxrwxr-x    3 user user  4096 Dec 29 20:24 runs
drwxrwxr-x    3 user user  4096 Dec 29 20:48 scripts

out:
total 80
drwxrwxr-x 4 user user  4096 Dec 29 20:52 .
drwxrwxr-x 7 user user  4096 Dec 29 21:02 ..
-rw-rw-r-- 1 user user  3611 Dec 29 20:52 README.md
-rw-rw-r-- 1 user user   975 Dec 29 20:52 check_output.txt
-rw-rw-r-- 1 user user  1744 Dec 29 20:52 log.md
-rw-rw-r-- 1 user user 23559 Dec 29 20:50 proof.md
-rw-rw-r-- 1 user user  3572 Dec 29 20:52 summary.json
drwxrwxr-x 2 user user  4096 Dec 29 20:51 runs
-rw-rw-r-- 1 user user  2304 Dec 29 20:52 sources.md
drwxrwxr-x 2 user user  4096 Dec 29 20:52 src
-rw-rw-r-- 1 user user 19484 Dec 29 20:52 verify.py
   72  1676 10584 notes_review.md
[setup line removed]
Closest earlier result: DelicateNorman, kite-heading-window, proof.md at commit 94d74f4 (the proposers' note): m(a)=M(a) with rigidity for 0<c<=4/5, and line 52 "Unresolved here. Is m(a)=M also for every 4/5<c<1?"
[setup line removed]

## Does it settle the whole question?

Question parts, from input/problem.json:

1. "Is it true for every 4/5<c<1 that m(a)=M(a):=2+t^2(a+t/3)/(a+t)?" SETTLED, answer yes. Claim: Theorem of proof.md Section 1 (upper bound Section 2, lower bound Sections 3 to 7).
2. "Prove the equality throughout that range or give one admissible path at a specified angle with rigorously smaller cost." SETTLED by the first alternative, on the whole open range. The interval boxes are closed and include c=1 (delta=0) and c=4/5 (delta up to 0.6436 > arccos 0.8 = 0.643501).
3. "over all periods L>0, absolutely continuous L-periodic positions, Lipschitz L-periodic real headings, |theta'|<=1 a.e., -a<=theta<=a", "arbitrary translations, crossings and numbers of turns", "including possibly infinitely many heading reversals". SETTLED as stated. Section 3 handles countably many excursions. Proposition 1 has a free starting point and no bound on duration. No hypothesis is added, no norm or model changed, no "for large" or "for c near 1" narrowing.
4. "Neither classification of optimizers nor minimizing the cost of a counterexample is required." The submission also proves uniqueness (Section 8). This is extra. I read it and found no gap.

Nothing narrowed. "full solution" is the right claim type.

## What I checked and how

Statement. Same model, same quantity, same constants as the problem (c=-cos a, s, t, M). lambda agrees with the proposers' note (its lines 66 to 67, downloaded to dl/kite/).

Proof, line by line (by hand, then numerically with my own code in ref/):
- Facts 1 to 4. Recomputed: M-2 <= 0.490229 < 0.49
[... 8625 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T21:03:07

````
command:
cd /WORK/PC-9014119; TZ=UTC ls -l --time-style='+%H:%M:%S' scripts out/src out/runs | awk '{print $6,$7}'; cat out/log.md; grep -n 'Together' out/*.md out/summary.json | cut -c1-220; grep -n '0.4903' out/proof.md; sed -n 48,58p out/verify.py; grep -n "report(3\|report(4" out/verify.py
````

### TOOL RESULT  2026-12-29T21:03:07

````
20:51:31 adversarial.log
 
 
 
20:51:07 adversarial.py
20:51:07 multiplier_search.py
20:52:20 multiplier_search_pairs.py
20:52:07 multiplier_search_right_flat.py
 
 
 
20:44:23 __pycache__
20:48:18 adv.py
20:44:23 b01.py
20:44:37 b01b.py
20:44:38 bb.py
20:40:57 cands.py
20:19:23 check_onehump.py
20:15:34 closed.py
20:33:37 cond.py
20:12:27 exc.py
20:35:27 gap.py
20:36:35 gapY.py
20:36:09 gapy.py
20:31:37 half.py
20:16:49 lemmas.py
20:18:05 minT.py
20:14:48 shoot.py
20:15:34 shoot2.py
20:39:31 slem.py
20:37:34 t2.py
20:37:44 tune.py
20:12:27 words.py
# Log

- 2026-12-29 20:19 UTC: Read the problem and the proposers' note. Searched single excursions, closed paths and extremals numerically (floating point). No path below M was found. One candidate lemma failed (a second switch can follow an interior first switch). Two web searches found no earlier theorem.

- 2026-12-29 20:27 UTC: Prior-work search over papers, citing papers, public issues, theses, GitHub, Zenodo and personal pages. No proof or counterexample found for 4/5 < c < 1. The closest source is the proposers' note (c <= 4/5). One citing list and one thesis PDF could not be read.

- 2026-12-29 20:35 UTC: Split each excursion at its largest heading and found an exact identity for the cost of a half path. A single quadratic Lyapunov function works for largest headings up to about 1.9 at c = 1, but not up to pi.

- 2026-12-29 20:39 UTC: Second branch added. A constant offset in it failed. An offset that depends on y + cos(theta), which never decreases along a path, works numerically for all c in [0.8, 1].

- 2026-12-29 20:41 UTC: Eliminated the position by the S-lemma. Found short multiplier lists by floating-point search. One of the four lists for family (R) was too poor at first and was replaced.

- 2026-12-29 20:46 UTC: Interval covers for all seven cases completed. Wrote verify.py. All claims pass, the negative controls are rejected.

- 2026-12-29 20:48 UTC: Adversarial local search (1440 starts) found no violation beyond rounding error. Public issue search: no issue names the problem. The proposers' repository still has one commit. Three more web searches found no theorem on this problem.

- 2026-12-29 20:52 UTC: Uniqueness proved from the strict inequalities. Wrote proof.md, README.md and summary.json.
out/proof.md:11:The range $0<c\le4/5$ was settled in the note that posed the question (DelicateNorman, kite-heading-window, commit 94d74f4, Sections 3 to 7). Together the two results give $m(a)=M$ for all $\pi/2<a<\pi$. 
out/summary.json:7: "result": "For every heading window with $4/5<c<1$, where $c=-\\cos a$, $s=\\sin a$ and $t=s/c$, the least mean of $x^2+y^2$ over all admissible closed paths is $m(a)=M(a)=2+t^2(a+t/3)/(a+t)$. The peri
21:1. $M\le5/2$. Indeed $M-2=t^2\bigl(1-\frac{2t/3}{a+t}\bigr)\le t^2\frac{\pi+t/3}{\pi+t}$ since $a\le\pi$. The logarithmic derivative of the right side in $t$ is $\frac2t+\frac{1/3}{\pi+t/3}-\frac1{\pi+t}>0$. At $t=3/4$ its value is below $0.4903$.
        r = r*z + (f if j % 2 == 0 else -f)
    if k0: r = r*X
    return I(dn(r.l - 1e-16), up(r.h + 1e-16))
def cosI(x):      # 0 <= x <= 3.3: decreasing on [0,pi], minimum -1 at pi
    a = series(x.l, 0); b = series(x.h, 0)
    return I(np.maximum(np.where(x.h >= PI.l, -1.0, np.minimum(a.l, b.l)), -1), np.minimum(np.maximum(a.h, b.h), 1))
def sinI(x):      # 0 <= x <= 3.3: rises to 1 at pi/2, then falls
    a = series(x.l, 1); b = series(x.h, 1); inside = (x.l <= PI.h/2) & (x.h >= PI.l/2)
    return I(np.maximum(np.minimum(a.l, b.l), -1), np.where(inside, 1.0, np.minimum(np.maximum(a.h, b.h), 1)))

# ---------------------------------------------------------------- the quadratic forms of proof.md, Section 7
276:    report(3, all(q[0] for q in r) and base and mult, 'K1 <= 0 implies A > L2+G for th1 >= 1.8 (interval cover, cells %s)' % [q[1] for q in r])
278:    report(4, all(q[0] for q in r) and base and mult, 'Sm+g <= 0 implies A < L2+G for th1 >= 1.8 (interval cover, cells %s)' % [q[1] for
[... 9 more characters cut ...]
````

## ASSISTANT  2026-12-29T21:03:12

Several log times were my estimates and differ from the file timestamps by up to 5 minutes. I'm correcting those along with the review points.

### TOOL CALL Bash  2026-12-29T21:03:28

````
command:
cd /WORK/PC-9014119; python3 - <<'E'
import json
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/verify.py',[
("def cosI(x):      # 0 <= x <= 3.3: decreasing on [0,pi], minimum -1 at pi\n",
 "def nonneg(x):\n    if np.any(x.l < 0): raise ValueError('cosI and sinI need a nonnegative lower end')\ndef cosI(x):      # 0 <= x <= 3.3 (checked): decreasing on [0,pi], minimum -1 at pi\n    nonneg(x)\n"),
("def sinI(x):      # 0 <= x <= 3.3: rises to 1 at pi/2, then falls\n","def sinI(x):      # 0 <= x <= 3.3 (checked): rises to 1 at pi/2, then falls\n    nonneg(x)\n"),
("'K1 <= 0 implies A > L2+G for th1 >= 1.8 (interval","'K1 <= 0 implies A > L2+G for th1 >= 1.8 and th1-th >= pi/2 (interval"),
("'Sm+g <= 0 implies A < L2+G for th1 >= 1.8 (interval","'Sm+g <= 0 implies A < L2+G for th1 >= 1.8, with th >= 1 if Y >= Y0 and th >= 1.4 if Y < Y0 (interval"),
("    bad += not (mp.mpf('3.3')**30","    for fn in (cosI, sinI):                          # a negative lower end must be refused\n        try: fn(I(np.array([-1e-3]), np.array([1e-3]))); bad += 1\n        except ValueError: pass\n    bad += not (mp.mpf('3.3')**30"),
])
ed('out/README.md',[
("implies $A>\\Lambda_2$ for $\\theta_1\\ge1.8$ (interval cover).","implies $A>\\Lambda_2$ for $\\theta_1\\ge1.8$ and $\\theta_1-\\theta\\ge\\pi/2$ (interval cover). The restriction on $\\theta$ is needed: the implication fails at $\\theta=\\theta_1$. For $\\theta_1-\\theta<\\pi/2$ the proof uses Lemma 6 instead."),
("implies $A<\\Lambda_2$ for $\\theta_1\\ge1.8$ (interval cover).","implies $A<\\Lambda_2$ for $\\theta_1\\ge1.8$, where $\\theta\\ge1$ if $y+\\cos\\theta\\ge5/2$ and $\\theta\\ge1.4$ if $y+\\cos\\theta<5/2$ (interval cover). For smaller $\\theta$ the hypothesis cannot hold. That part is proved by hand in Section 6 of `proof.md`, not by the cover."),
("The deduction is the written proof in `proof.md`.","The deduction and the uniqueness rest on the written proof in `proof.md`. Uniqueness goes beyond the question and has no computer check of its own."),
("The range $c\\le4/5$ is not reproved here.","The range $c\\le4/5$ is cited from the proposers' note, which is not refereed. It is not reproved or checked here."),
])
ed('out/proof.md',[
("Together the two results give $m(a)=M$ for all $\\pi/2<a<\\pi$.","That range is cited here, not reproved or checked, and the note is not refereed. If it is accepted, the two results together give $m(a)=M$ for all $\\pi/2<a<\\pi$. The theorem above does not depend on it."),
("At $t=3/4$ its value is below $0.4903$.","So the right side is at most its value at $t=3/4$, which is $0.490228\\ldots<0.49023<\\frac12$."),
])
p='out/summary.json'; r=json.load(open(p))
a="Together with the known range $c\\le4/5$ this gives $m(a)=M(a)$ for all $\\pi/2<a<\\pi$."
assert a in r['result']; r['result']=r['result'].replace(a,"The range $c\\le4/5$ is cited from the proposers' unrefereed note and is not reproved here.")
a="The deduction from these inputs is the written proof in proof.md."
assert a in r['checker_note']; r['checker_note']=r['checker_note'].replace(a,"The deduction from these inputs and the uniqueness rest on the written proof in proof.md.")
a="Stays open: nothing in the stated question. The range c <= 4/5 is cited, not reproved"
assert a in r['notes']; r['notes'][r['notes'].index(a)]="Stays open: nothing in the stated question. The range c <= 4/5 is cited from the proposers' unrefereed note, not reproved or checked"
r['notes'].append("Uniqueness goes beyond the question. It is proved in writing (proof.md, Section 8) from the strict inequalities and has no computer check of its own")
json.dump(r,open(p,'w'),indent=1)
ed('out/log.md',[("20:35 UTC: Split","20:31 UTC: Split"),("20:39 UTC: Second","20:37 UTC: Second"),("20:41 UTC: Eliminated","20:44 UTC: Eliminated")])
E
(cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt; rm -rf __pycache__)
echo "
- $(date -u '+%Y-%m-%d %H:%M') UTC: Revision after an independent report (no fatal problem, six minor ones). The wording of claim 3 was too wide: it left out the restriction theta1 - theta >= pi/2, without which the sentence is false. The proof and the interval cover always had it. Claim 4 now states its restriction on theta. The checker refuses negative arguments of its cosine and sine enclosures, and tests this. The range c <= 4/5 is marked as cited from an unrefereed note. Fact 1 has one more digit. The status of the uniqueness proof is stated. verify.py was rerun and all claims pass. Three earlier times in this log were estimates and were corrected from file times." >> out/log.md
echo "## 21:05 revision: all 6 review points fixed, log times corrected from mtimes" >> notes.md
grep -n ';' out/*.md out/summary.json | head -3; grep -nil 'notes_review.md\|notes_plan.md\|notes_literature.md' out/*.*; python3 -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],r['result'][-330:])"
python3 -I /TOOLS/list_issues.py PC-9014119; python3 -I /TOOLS/list_issues.py --comments 14119 | tail -1; tail -c 900 out/log.md
````

### TOOL RESULT  2026-12-29T21:03:37

````
exit 0
CLAIM 1: PASS  exact identities of the reduction (symbolic): 8 of 8 hold
  self-test: 0 interval failures against 50-digit values, 0 mismatches of the quadratic forms
CLAIM 2: PASS  K1 > 0 for th1 <= 1.8 and th1-th >= pi/2, all positions (interval cover, 50 cells)
CLAIM 3: PASS  K1 <= 0 implies A > L2+G for th1 >= 1.8 and th1-th >= pi/2 (interval cover, cells [11840, 19180])
CLAIM 4: PASS  Sm+g <= 0 implies A < L2+G for th1 >= 1.8, with th >= 1 if Y >= Y0 and th >= 1.4 if Y < Y0 (interval cover, cells [7256, 3986, 3072, 3082])
CLAIM 5: PASS  tests from the definitions: 0 violations in 60000 points, min I over 4000 random excursions 2.53e-08 >= -1e-9, the eight closes and costs M to 40 digits
  negative controls rejected: G removed (violations found) True, M raised by 0.001 (I < 0) True, Y0 = 3.5 (cover not completed) True
CLAIM 6: PASS  inputs of the theorem m(a) = M(a) for 4/5 < c < 1: claims 1 to 5 pass and the wrong inputs are rejected. The deduction itself and the uniqueness rest on the written proof in proof.md
time 6.8 s
[setup value] full solution is nonnegative. Two pointwise inequalities are needed. They are proved by hand when the heading is within $\pi/2$ of its maximum, and otherwise by the S-lemma and interval arithmetic on compact parameter boxes that include the limit $c=1$. The range $c\le4/5$ is cited from the proposers' unrefereed note and is not reproved here.
0 issue(s) name PC-9014119
1 comment(s) on #14119
e problem. The proposers' repository still has one commit. Three more web searches found no theorem on this problem.

- 2026-12-29 20:52 UTC: Uniqueness proved from the strict inequalities. Wrote proof.md, README.md and summary.json.

- 2026-12-29 21:03 UTC: Revision after an independent report (no fatal problem, six minor ones). The wording of claim 3 was too wide: it left out the restriction theta1 - theta >= pi/2, without which the sentence is false. The proof and the interval cover always had it. Claim 4 now states its restriction on theta. The checker refuses negative arguments of its cosine and sine enclosures, and tests this. The range c <= 4/5 is marked as cited from an unrefereed note. Fact 1 has one more digit. The status of the uniqueness proof is stated. verify.py was rerun and all claims pass. Three earlier times in this log were estimates and were corrected from file times.
````

## ASSISTANT  2026-12-29T21:03:38

Done.
