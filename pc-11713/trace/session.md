# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-11713. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T08:00:38 to 2026-12-25T08:26:06.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T08:00:38

[Instruction text removed. It starts the work on PC-11713 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T08:00:41

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-11713 | head -40

description:
List folder and check public issues
````

### TOOL CALL Bash  2026-12-25T08:00:42

````
command:
cd /WORK; cat notes_plan.md | head -c 14000

description:
Read the plan
````

### TOOL RESULT  2026-12-25T08:00:42

````
Fri Dec 25 08:00:41 UTC 2026
.:
total 120
drwxrwxr-x   7 user user  4096 Dec 25 08:00 .
drwxrwxr-x 530 user user 20480 Dec 25 08:00 ..
drwxrwxr-x   2 user user  4096 Dec 25 07:26 __pycache__
-rw-rw-r--   1 user user  6885 Dec 25 07:28 notes_statement.md
drwxrwxr-x   7 user user  4096 Dec 25 07:59 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
drwxrwxr-x   2 user user  4096 Dec 25 07:28 out
-rw-rw-r--   1 user user   588 Dec 25 07:25 pix.py
-rw-rw-r--   1 user user  6710 Dec 25 07:28 notes_plan.md
-rw-rw-r--   1 user user  4882 Dec 25 08:00 notes_literature.md
-rw-rw-r--   1 user user  4136 Dec 25 07:26 probe.py
drwxrwxr-x   2 user user  4096 Dec 25 07:27 runs
-rw-rw-r--   1 user user  1073 Dec 25 07:26 steps.py
-rw-rw-r--   1 user user  3108 Dec 25 07:27 structure.py

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 7 user user 4096 Dec 25 08:00 ..
-rw-rw-r-- 1 user user    2 Dec 25 02:57 accepted_results.json
-rw-rw-r-- 1 user user 2590 Dec 25 02:57 problem.json
-rw-rw-r-- 1 user user  102 Dec 25 02:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 02:57 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 07:28 .
drwxrwxr-x 7 user user 4096 Dec 25 08:00 ..
-rw-rw-r-- 1 user user 1231 Dec 25 08:00 log.md
-rw-rw-r-- 1 user user 1999 Dec 25 08:00 sources.md
   90  1313  6885 notes_statement.md
   95  1217  6710 notes_plan.md
   73   823  4882 notes_literature.md
    0     1     2 input/accepted_results.json
   58   346  2590 input/problem.json
    3    16   102 input/related_index.md
    0     1     2 input/related_issues.json
  459  5733 33402 total
0 issue(s) name PC-11713
````

### TOOL RESULT  2026-12-25T08:00:42

````
[setup line removed]

## Main target

Theorem to prove. Let m > n >= 1, gcd(m,n) = 1, m+n odd. Let I(m,n) be the number of simple closed components of the zero set of
sin(mx)sin(ny) - sin(nx)sin(my) lying in the interior of the triangle 0 <= y <= x <= pi. Then I(m,n) = F(n,(m-n-1)/2,0) with F the
recursion in the problem entry. This is the "prove" side of "prove or disprove", for every allowed pair.

## What counts as settled

A complete written proof for all allowed (m,n), with every lemma stated and proved, plus a short program that checks each claim.
Small fixed n (the suggested entry point) is not enough.

## Routes

### Route A (best): zigzag map, cancellation of laps, Euclid step. No open step found.

Write f(x) = sin(mx)/sin(nx), as a map from [0,pi] to the circle R u {infinity}. The zero set off the diagonal and the boundary is {f(x) = f(y)}.

1. f is piecewise monotone. Its lift u is a zigzag with r = m-n = 2k+1 laps, 2k interior turning points and n-1 poles. Routine. (The function
   W = m cos(mx) sin(nx) - n sin(mx) cos(nx) has W' = -(m^2-n^2) sin(mx) sin(nx).)
2. At a turning point f^2 = (m^2/n^2)(1+n^2 t^2)/(1+m^2 t^2) with t = tan(nx)/n. So |f| lies in (1, m/n) and is ordered by the distance
   from x to the nearest pole. That order equals the order of d_i = |n(2i+1) mod 2m| (symmetric residue). Routine, by a one-line
   monotonicity argument. Also f(pi-x) = -f(x), so each height occurs once as a maximum and once as a minimum.
3. No crossings of the zero set. Known (Lemma 1 of arXiv:1110.1521). It also follows from step 2.
4. Loops are the closed components of the integer level sets of U = u(x)-u(y) on x > y. At a pair (max,min) of turning points U has an
   extremum. At (max,max) or (min,min) it has a saddle. Routine.
5. Shortening lemma. If every lap is longer than 1, shortening every lap by 1 removes exactly k^2 loops, one for each interior
   (max,min) pair. Derived by hand in the probe, to be written out.
6. Cancellation lemma. Removing a shortest lap (two adjacent turning points) destroys one loop for each other interior turning value
   (each integer translate) inside the lap, plus floor(length) loops for the pair itself. Contracting a shortest end lap does the same, but
   only for turning points of the type opposite to the turning point removed. Derived by hand, to be written out. Hardest step.
7. The three cases.
   - r < n: all laps are longer than 1. Step 5 gives I(m,n) = I(m-r,n-r) + k^2.
   - r > 2n: the 2n lowest turning points form n laps of equal length. Any two overlap in exactly one end value, so n(n-1)/2 loops
     vanish and I(m,n) = I(m-2n,n) + n(n-1)/2.
   - n < r < 2n: put n' = r-n, k' = n-k-1, a = n'-1, b = 2k'+2. Cancel a equal laps (a(a-1)/2 + ab loops), contract both end
     laps (b-1 loops), then use step 5 (k'^2 loops). What is left is the pair (n, m-2n).
   - n = 1 or k = 0: no loops.
8. The parameter l. F(n,k,l) = F(n,k,0) + l(n-1)k. Routine induction, algebra already checked with sympy. It turns the recursion into the
   three identities of step 7.

### Route B: the nodal graph of arXiv:1110.1521 and induction on graphs

Vertices are pairs of zeros and pairs of poles. Case r < n is routine. The other two cases need a graph contraction that I have not worked
out (one open step). It is the same proof in worse coordinates.

### Route C: a direct Morse or Euler characteristic count

Sum the Euler characteristic of the superlevel sets of U over integer levels. Separating outer from inner boundaries is open. Not needed.

## Probe

- `probe.py 75` (log `runs/probe75.log`): 1153 allowed pairs with m <= 75. Direct loop count on the fibre product graph equals F in all
  cases. The cancellation count (step 6) equals F in all cases. The formula of step 8 holds for l = 1, 2, 5.
- `pix.py` (log `runs/pix.log`): independent pixel count of nodal domains on a 6000 grid for all 47 allowed pairs with m <= 15. No difference.
- `steps.py 75` (log `runs/ste
[... 2709 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:00:42

````
command:
cd /WORK; head -c 14000 notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-25T08:00:42

````
# Brief for the attempt

## Exact statement

Triangle 0 <= y <= x <= pi. Mode phi = sin(mx)sin(ny) - sin(nx)sin(my), m > n >= 1, gcd(m,n) = 1, m+n odd. I(m,n) counts simple closed
components of the zero set lying entirely in the interior. Prove or disprove I(m,n) = F(n,(m-n-1)/2,0). With r = 2k+1, base case first:

- n = 1 or k = 0: F = 0.
- r < n: F = floor(n/r) [l k + (2l+1) k^2] + F(n mod r, k, l).
- r > 2n: F = floor(k/n) (2l+1)(n^2-n)/2 + F(n, k mod n, l).
- n < r < 2n: F = (l+1/2)(2k^2+n^2-n-2nk+k) + k/2 + F(r-n, n-k-1, l+1).

Success is a complete proof for all allowed pairs. Exact integers, no tolerance.

## Bar

- arXiv:1110.1521 Sec. 2.5 Eq. (2.3): proposal, checked on 100,000 modes. Sec. 4: "An obvious challenge is to prove this formula."
- arXiv:1404.5269 Eq. (4.2): the r > 2n step as an observed relation, with a heuristic in Appendix A.
- No proof found in the literature. No earlier issue on this problem.

## Reduction of the claim

F(n,k,l) = F(n,k,0) + l(n-1)k (induction, checked). So the theorem is equivalent to these identities, with r = m-n = 2k+1:

- (S1) r < n: I(m,n) = I(m-r,n-r) + k^2.
- (S2) r > 2n: I(m,n) = I(m-2n,n) + n(n-1)/2.
- (S3) n < r < 2n: I(m,n) = I(n,m-2n) + (2k^2+n^2-n-2nk+2k)/2 + (n'-1)k', where n' = r-n and k' = n-k-1.
- (S0) n = 1 or k = 0: I = 0.

Check: (9,4) has k = 2, n' = 1, k' = 1, and I = 4.

## Proof plan with the details already worked out

1. f(x) = sin(mx)/sin(nx) maps [0,pi] to the circle R u {infinity}. Off the boundary, phi = 0 iff f(x) = f(y). Common zeros of
   sin(mx) and sin(nx) are only 0 and pi, where f = m/n and -m/n.
2. Cut [0,pi] at i pi/m. W = m cos(mx) sin(nx) - n sin(mx) cos(nx) has W' = -(m^2-n^2) sin(mx) sin(nx). An interval containing a pole
   j pi/n has no critical point, and f runs once round the circle. Every other inner interval has one critical point (a hump). The two end
   intervals are half humps with top value of size m/n. There are n-1 poles and 2k humps. Humps flip the direction and poles keep it.
3. At a critical point f^2 = (m^2/n^2)(1+n^2t^2)/(1+m^2t^2), t = tan(nx)/n. So 1 < |f| < m/n and |f| falls as the distance to the
   nearest pole grows. For the order in i: if s is the signed offset from the nearest pole and alpha the phase of mx there, then
   alpha(s) = arctan((m/n) tan(ns)) - ms (right branch) is strictly decreasing, because (1+T)/(1+(m/n)^2 T) < 1 for T > 0. So the order of |f|
   is the reverse order of d_i = |n(2i+1) mod 2m| (symmetric residue). Poles sit in the intervals with d_i < n. Humps have n < d_i < m. The
   ends have d = n.
4. f(pi-x) = -f(x). Each d occurs twice, once as a maximum and once as a minimum. So no two critical points share a value, and the zero
   set has no crossing (this reproves Lemma 1 of arXiv:1110.1521).
5. Model. Only the order of the values matters, up to an odd homeomorphism of the circle. Use R/Z with 0 for f = 0 and 1/2 for f = infinity,
   and height h(d) = 1/2 - d/(8m). The lift u is a zigzag with r laps. A lap with p poles has length p + h + h'.
6. Loops are the closed components of {U in Z}, U = u(x)-u(y), x > y. On lap_i x lap_j the level lines are straight of slope +1 or -1. Vertices
   (max,min) are extrema, with diamonds around them. Vertices (max,max) and (min,min) are saddles.
7. Shortening lemma (all laps > 1): lower all maxima by 1/2 and raise all minima by 1/2, end values included. In every rectangle this cuts off
   the two extremal corners (triangles of leg 1) and keeps all other level arcs with the same end points in the same order. Each interior
   (max,min) vertex loses exactly one diamond. There are k*k of them. Diagonal boxes: U = 0 only on the diagonal, and the corner is the
   vertex (t_{i+1}, t_i).
8. Cancellation lemma: take a lap [t_j,t_{j+1}] of length D, no longer than its neighbours or any other lap. For every other interior turning
   point s, one of (t_j,s) and (t_{j+1},s) is an extremum and the other a saddle, and their U values differ by D. Each integer strictly between
[... 2884 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:00:43

````
command:
cd /WORK; head -c 12000 notes_literature.md

description:
Read the prior-work search
````

### TOOL RESULT  2026-12-25T08:00:43

````
[setup line removed]
Closest earlier result: arXiv:1110.1521, Sec. 2.5, Eq. (2.3), states the recursion as an empirical formula checked on the first 100,000 non-tiling modes. Sec. 4 calls its proof "an obvious challenge". No proof found.

# Main target

**Abstract statement.** Let f be the circle-valued map sin(mx)/sin(nx) on an interval, with m > n >= 1 coprime and m+n odd. The number of closed
components of {(x,y) : x > y, f(x) = f(y)} inside the open triangle equals an explicit Euclid-type recursion in (n, (m-n-1)/2, 0).

The plan names no separate fallback target. Its natural partial results are treated below as F1 to F4.

## Physics literature

- arXiv:1110.1521 (cache lines 492-541 and 786-817 read). The authors "infer a recursive formula" from tables. Their graph algorithm is proved.
  The recursion is not.
- arXiv:1404.5269 (lines 194-282 and 494-583 read). Eq. (4.2) gives I(m+2n,n) - I(m,n) = (n^2-n)/2 as an observation. Appendix A gives a
  heuristic and a scaling argument, not a proof. Eqs. (4.3) and (4.4) are fitted to data from the recursion, and gamma in (4.4) "remains undefined".
- arXiv:1709.03650 (keyword hits only, line 2322). The review repeats the recursion and the 100,000 mode check.
- Theor. Math. Phys. 207 (2021) 483 (full text read, Russian version, 5 pages). This closes a risk named in the plan. It takes the domain
  number formula from arXiv:1404.5269, with gamma, and derives a limit distribution by smoothing. It has no proof of the recursion.
- arXiv:1401.5911 (keyword hits). Equilateral triangle. Recurrence relations read off from data. A different domain.
- arXiv:1703.07587 (keyword hits). Operators between modes m and m+2n. It cites the difference equation and I saw no proof of it.
- arXiv:1507.03410 (keyword hits). Neumann modes on the same triangle, Courant-sharp eigenvalues. I saw no loop count.
- OpenAlex lists 16 works that cite arXiv:1110.1521. I read all 16 titles. None announces a proof. I did not open every paper.

## Mathematics literature

- Queries: components of the level set sin(mx)/sin(nx) = sin(my)/sin(ny), fibre product of circle maps, real ovals of
  U_m(x)U_n(y) - U_n(x)U_m(y) = 0, closed components of {f(x) = f(y)} for piecewise monotone maps with cancellation of critical
  points, Lissajous or Chebyshev curves with a Euclidean algorithm.
- Nearest hit: arXiv:1001.5192 (keyword hits, lines 198, 490, 510). It counts irreducible components of T_b(x) = T_a(y) and of
  (T_n(t)-T_n(s))/(t-s) = 0. That is one Chebyshev polynomial on each side, not a ratio, and it does not count ovals.
- No general theorem was found that gives the target as a corollary.

## Recent unpublished work

- Searches with "github.io", "Zenodo", "preprint", "2026" and "December 2026", direct queries to the Zenodo API, and one GitHub
  repository search. No hit on this recursion.
- Closest recent item: D. Duncan, "Courant-sharp eigenvalues on reflection triangles", Zenodo 10.5281/zenodo.25402775, 2026-12-19, also on
  GitHub and danielduncanresearch.com. I searched the LaTeX source for "loop", "recursi", "nodal count" and the names of the authors of
  arXiv:1110.1521, and read the passages around the hits. It cites that paper only for a change of coordinates (its Sec. 2.1). Its
  recursions concern other quantities. The author's repository list (25 entries) and home page show nothing on nodal loops.
  This author works on nearby questions and posts often, so look again just before release.

## Public issues

- The issue search returned 0 issues that name PC-11713. The problem entry names no proposal, so there is no review thread to read.

## What would be new

A proof for all allowed pairs. All of it is new as far as I can find.

# Partial results

| Target | Abstract statement | Status |
|---|---|---|
| F1 | Case r > 2n: I(m,n) = I(m-2n,n) + n(n-1)/2 | Formula public as an observation (arXiv:1404.5269, Eq. (4.2)). A proof would be new. |
| F2 | Case r < n: I(m,n) = I(m-r,n-r) + k^2 | Contained in the unproved Eq. (2.3). A proof woul
[... 881 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:00:46

````
command:
cd /WORK; cat input/problem.json out/log.md out/sources.md; cat probe.py structure.py steps.py pix.py; which python3; python3 -V; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,sympy.__version__,mpmath.__version__)"

description:
Read the problem, logs and probe scripts
````

### TOOL RESULT  2026-12-25T08:00:46

````
{
 "id": "PC-011713",
 "no": 11713,
 "title": "Nodal-loop recurrence for the right-isosceles Dirichlet triangle",
 "summary": "Does a proposed integer recursion correctly count the closed zero lines inside a right isosceles triangle for every allowed vibration mode?",
 "statement": "On the triangle 0 ≤ y ≤ x ≤ π, use the Dirichlet eigenmode sin(mx)sin(ny) − sin(nx)sin(my), with integers m > n ≥ 1, gcd(m,n) = 1 and m+n odd. Let I(m,n) count simple closed components of its zero set lying entirely in the triangle’s interior. Prove or disprove I(m,n) = F(n,(m−n−1)/2,0), where F(n,k,l) is the following integer recursion. Set r = 2k+1 and apply the base case first.\n• If n = 1 or k = 0, F = 0.\n• If r < n, F = ⌊n/r⌋[lk + (2l+1)k²] + F(n mod r,k,l).\n• If r > 2n, F = ⌊k/n⌋(2l+1)(n²−n)/2 + F(n,k mod n,l).\n• If n < r < 2n, F = (l+1/2)(2k²+n²−n−2nk+k) + k/2 + F(r−n,n−k−1,l+1).",
 "field": "mathematical_physics",
 "sub": "spectral-theory-and-quantum-chaos",
 "also": [
  "quantum_physics",
  "nonlinear_dynamics"
 ],
 "tags": [
  "quantum billiards",
  "nodal sets",
  "Dirichlet Laplacian",
  "integer recursion",
  "spectral geometry"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2011,
 "evidence": "E2",
 "tier": "open_problem",
 "checked": "2026-12-05",
 "sources": [
  {
   "venue": "J. Phys. A 45, 085209 (2012)",
   "year": 2011,
   "url": "https://arxiv.org/abs/1110.1521",
   "role": "posed"
  },
  {
   "title": "A nodal domain theorem for integrable billiards in two dimensions",
   "venue": "Annals of Physics 351 (2014), pp. 1-12",
   "year": 2014,
   "url": "https://arxiv.org/abs/1404.5269",
   "role": "progress"
  }
 ],
 "verification": "expert",
 "settled": [
  {
   "text": "Sec. 4.1 gives differences at m shifted by 2n. Appendix A’s explanation uses a heuristic nodal deformation argument.",
   "url": "https://arxiv.org/abs/1404.5269",
   "locator": "Sec. 4.1, Eq. (4.2) and Appendix A"
  },
  {
   "text": "Secs. VI.3–VI.4 present the original empirical formula and later difference relations, including analytically undetermined parameters in Eq. (239).",
   "url": "https://arxiv.org/abs/1709.03650",
   "locator": ""
  }
 ],
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Prove the recursion for small fixed n, such as n equal to 2 or 3, where the zero-set graph can be analysed directly.",
 "importance_why": "Would give a closed combinatorial formula for interior nodal loops of a non-separable billiard mode, confirming numerical evidence from 100,000 modes."
}# Log

- 2026-12-25 07:23 UTC. Read the problem entry. No proposal thread, no earlier issue, no accepted result.
- 2026-12-25 07:24 UTC. Read the source papers. The recursion is an empirical proposal, and its proof is named as a challenge.
- 2026-12-25 07:26 UTC. Direct loop count equals the recursion for 737 pairs (m <= 60). Pixel count agrees for 47 pairs (m <= 15).
  Dead end: the first cancellation rule overcounted at the end laps (301 of 737 pairs wrong).
- 2026-12-25 07:27 UTC. Corrected end rule. Agreement for 1153 pairs (m <= 75). Each recursion step holds separately. The structure of the
  three steps holds in all 899 pairs tested (m <= 70). Case 3 algebra checked symbolically.
- 2026-12-25 07:28 UTC. Wrote the plan: attempt a full proof by lap cancellation. Two lemmas and the order-type match still need full proofs.
- 2026-12-25 08:00 UTC. Prior-work search. Searched physics and mathematics literature, citing works, Zenodo, GitHub and personal pages. No public
  proof of the recursion found. Public issue search: 0 issues. Read the full 2021 Theor. Math. Phys. paper: it uses the fitted formula and
  proves no recursion. Dead end: the Springer link gave a web page, so the text was taken from mathnet.ru.
# Sources opened (2026-12-25)

- https://arxiv.org/abs/1110.1521 Aronovitch, Band, Fajman, Gnutzmann. Secs. 1.1, 2, 4 and the start of Appendix A. Took the mode, the graph
  algorithm, Eqs. (2.1) to (2.3), Lemma 1, and the sentence 
[... 10738 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:06:57

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes (session 2026-12-25)
Key simplification: r=m-n odd. Turning point s (0<=s<=r, ends included) has code tau_s = residue of -r+2ns mod 2r in (-r,r) (tau_0=-r, tau_r=r).
Value = (-1)^s * eta(|tau_s|), eta increasing. Lap s has p_s=(2n+tau_s-tau_{s+1})/2r poles, length p_s+eta+eta'. Only (r,n) matters.
S1: n->n-r keeps tau, p-1. S2: cut band |tau|<2n (two steps per crossing). S3: c=2n-r, g=r-n, cut |tau|>=c, reflect, get (c,g).
Cancellation needed only for laps of length D<1 (lemma simpler). Proof complete on paper, to be written in out/proof.md, checks in out/verify.py.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the nodal-loop recursion of the right isosceles triangle.
Run: python3 -I verify.py   (needs numpy and scipy, one core, a few minutes)
Exact integer arithmetic everywhere except in the two places that look at the trigonometric functions themselves
(check of the turning data in claim 1, contour tracing in claim 5). Those two are floating point tests, not proofs."""
import sys, random, time
from fractions import Fraction as Q
from math import gcd
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

T0 = time.time()
ok_all = True
def report(c, ok, text):
    global ok_all
    ok_all &= bool(ok)
    print(f"CLAIM {c}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
def info(t): print("   " + t, flush=True)

# ---------- the recursion of the problem, literally ----------
def F(n, k, l, bump=1):
    """bump=1 is the stated recursion. bump=0 is a wrong recursion used as a negative control."""
    if n == 1 or k == 0: return Q(0)
    r = 2*k+1
    if r < n: return (n//r)*(l*k+(2*l+1)*k*k) + F(n % r, k, l, bump)
    if r > 2*n: return Q((k//n)*(2*l+1)*(n*n-n), 2) + F(n, k % n, l, bump)
    return (l+Q(1, 2))*(2*k*k+n*n-n-2*n*k+k) + Q(k, 2) + F(r-n, n-k-1, l+bump, bump)

# ---------- exact loop count of a zigzag from the definition ----------
def loops(T, unit):
    """T = lifted values at the ends and turning points (integers), one turn = unit.
    Counts circle components of {x>y, u(x)-u(y) in unit*Z} by cutting along the laps into straight segments."""
    N = len(T)-1
    ends = {}; segs = []
    for i in range(N):
        a0, a1 = min(T[i], T[i+1]), max(T[i], T[i+1])
        ta0, ta1 = (i, i+1) if T[i] < T[i+1] else (i+1, i)          # index of the low and of the high end
        for j in range(i+1):
            b0, b1 = min(T[j], T[j+1]), max(T[j], T[j+1])
            tb0, tb1 = (j, j+1) if T[j] < T[j+1] else (j+1, j)
            lo = -((b1-a0)//unit); hi = (a1-b0)//unit
            for n in range(lo, hi+1):
                if i == j and (n == 0 or (n > 0) != (T[i+1] > T[i])): continue   # diagonal cell: keep x>y only
                A, B = max(a0, b0+n*unit), min(a1, b1+n*unit)
                if A >= B: continue
                e = []
                for a, xs, ys in ((A, ta0, tb0), (B, ta1, tb1)):
                    onx = a == T[xs]; ony = a-n*unit == T[ys]
                    if onx and ony:
                        assert xs == ys                             # only a diagonal corner may lie on the set
                        e.append(None)
                    elif onx: e.append(('x', xs, j, n))
                    else: e.append(('y', i, ys, n))
                s = len(segs); segs.append(e)
                for z in e:
                    if z is not None: ends.setdefault(z, []).append(s)
    par = list(range(len(segs)))
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    openc = set()
    for z, l in ends.items():
        assert len(l) <= 2
        if len(l) == 2: par[find(l[0])] = find(l[1])
    for s, e in enumerate(segs):
        if any(z is None or len(ends[z]) == 1 for z in e): openc.add(find(s))
    return len({find(s) for s in range(len(segs))} - openc)

# ---------- the model zigzag (r,n) of the proof ----------
def taus(r, n):
    t = [(-r+2*n*s+r) % (2*r)-r for s in range(r+1)]; t[0] = -r; t[r] = r
    return t
def model(r, n):
    """unit 8r, eta(t)=1/4+t/(8r). Returns lifted values and codes."""
    t = taus(r, n); eta = lambda a: 2*r+a
    u = [eta(r)]
    for s in range(r):
        w = 2*n+t[s]-t[s+1]; assert w % (2*r) == 0 and w >= 0
        L = 8*r*(w//(2*r))+eta(abs(t[s]))+eta(abs(t[s+1]))
        u.append(u[-1]-L if s % 2 == 0 else u[-1]+L)
    return u, t
def L(r, n): return loops(model(r, n)[0], 8*r)

# ---------- claim 1: turning data of sin(mx)/sin(nx) ----------
def claim1(M):
    pairs = 0; gap = 1.0; bad = 0
    for m in range(2, M+1):
        for n in range(1, m):
            if gcd(m, n) > 1 or (m+n) % 2 == 0: continue
            pairs += 1; r = m-n; t = taus(r, n)
            W = lambda x: m*np.cos(m*x)*np.sin(n*x)-n*np.sin(m*x)*np.cos(n*x)
            g = np.linspace(0, np.pi, 400*m+1)[1:-1]; w = W(g)      # sign changes of W on a grid, nothing from the proof
            c = np.nonzero(w[:-1]*w[1:] < 0)[0]
            if len(c) != r-1: bad += 1; continue
            lo, hi = g[c].copy(), g[c+1].copy()
            for _ in range(60):
                mid = (lo+hi)/2; s = W(lo)*W(mid) > 0
                lo = np.where(s, mid, lo); hi = np.where(s, hi, mid)
            x = (lo+hi)/2; f = np.sin(m*x)/np.sin(n*x)
            sg = [(-1)**s for s in range(1, r)]
            if any(f[i]*sg[i] <= 0 for i in range(r-1)): bad += 1; continue
            # order of |f| equals order of |tau|, all sizes between 1 and m/n
            H = {}
            for i in range(r-1): H.setdefault(abs(t[i+1]), []).append(abs(f[i]))
            v = [1.0]+[H[a] for a in sorted(H)]+[m/n]
            if any(len(a) != 2 or abs(a[0]-a[1]) > 1e-9 for a in v[1:-1]): bad += 1; continue
            q = [1.0]+[a[0] for a in v[1:-1]]+[m/n]
            d = min(q[i+1]-q[i] for i in range(len(q)-1)); gap = min(gap, d)
            if d < 1e-8: bad += 1; continue
            # poles in each lap
            xs = [0]+list(x)+[np.pi]; pol = np.arange(1, n)*np.pi/n
            p = [int(((pol > xs[s]) & (pol < xs[s+1])).sum()) for s in range(r)]
            if p != [(2*n+t[s]-t[s+1])//(2*r) for s in range(r)]: bad += 1
    return pairs, bad, gap

# ---------- claim 2: the three lemmas on random zigzags ----------
def rand_zigzag(rng, N, unit, longlaps):
    """random lifted values, all distinct mod unit, laps longer than one turn if longlaps"""
    while True:
        T = [rng.randrange(unit)]; s = rng.choice((1, -1))
        for i in range(N):
            T.append(T[-1]+s*(rng.randrange(1, 3*unit)+(unit if longlaps else 0))); s = -s
        if len({t % unit for t in T}) == N+1: return T
def in_arc(v, a, b, unit):          # v in the open arc run through from min(a,b) up to max(a,b), length below one turn
    a, b = min(a, b), max(a, b)
    return 0 < (v-a) % unit < b-a
def cancel_inner(T, j, unit):       # remove turning points j, j+1. returns new list and predicted loss
    loss = sum(in_arc(T[s], T[j], T[j+1], unit) for s in range(1, len(T)-1) if s not in (j, j+1))
    return T[:j]+T[j+2:], loss
def cancel_first(T, unit, wrong=False):
    rg = range(2, len(T)-1) if wrong else range(2, len(T)-1, 2)
    return T[1:], sum(in_arc(T[s], T[0], T[1], unit) for s in rg)
def cancel_last(T, unit):
    S, l = cancel_first(T[::-1], unit); return S[::-1], l
def shorten(T, unit):               # unit even
    h = unit//2
    return [t-h if (T[s+1] < t if s+1 < len(T) else T[s-1] < t) else t+h for s, t in enumerate(T)]
def claim2(trials):
    rng = random.Random(11713); c = [0, 0, 0]; bad = [0, 0, 0]; wrong = 0
    while min(c) < trials:
        unit = 2*rng.randrange(20, 60); N = rng.randrange(2, 9)
        if c[2] < trials:
            T = rand_zigzag(rng, N, unit, True); S = shorten(T, unit)
            pred = (N//2)*((N-1)//2)                       # pairs of inner turning points of opposite type
            c[2] += 1; bad[2] += loops(T, unit) != loops(S, unit)+pred
        T = rand_zigzag(rng, N, unit, False)
        Ls = [abs(T[i+1]-T[i]) for i in range(N)]; D = min(Ls)
        if D >= unit: continue
        for j in range(N):
            if Ls[j] != D: continue
            if 1 <= j <= N-2:
                S, l = cancel_inner(T, j, unit); c[0] += 1; bad[0] += loops(T, unit) != loops(S, unit)+l
            else:
                S, l = (cancel_first if j == 0 else cancel_last)(T, unit)
                c[1] += 1; bad[1] += loops(T, unit) != loops(S, unit)+l
                if j == 0: wrong += loops(T, unit) != loops(S, unit)+cancel_first(T, unit, True)[1]
    return c, bad, wrong

# ---------- claims 3 and 4: reduction steps ----------
def same_type(T, ut, S, us):
    """same zigzag up to a homeomorphism of the circle: circular order of all values (up to reflection), directions, floors"""
    if len(T) != len(S): return False
    if (T[1] > T[0]) != (S[1] > S[0]): S = [-x for x in S]
    if [abs(T[i+1]-T[i])//ut for i in range(len(T)-1)] != [abs(S[i+1]-S[i])//us for i in range(len(S)-1)]: return False
    def order(V, u):
        o = sorted(range(len(V)), key=lambda i: (V[i]-V[0]) % u); return o
    return order(T, ut) == order(S, us)
def reduce_step(r, n):
    """performs the step of the proof on the model. returns (kind, loss, new zigzag, target pair)"""
    T, t = model(r, n); unit = 8*r; k = (r-1)//2
    if n > r:
        assert min(abs(T[i+1]-T[i]) for i in range(r)) > unit
        return 1, k*k, shorten(T, unit), unit, (r, n-r)
    tot = 0; idx = list(range(r+1))
    if r > 2*n: low = [s for s in range(r) if -2*n < t[s] < 0]
    else: low = [s for s in range(1, r-1) if t[s] < r-2*n]
    D = 4*r+2*n
    for s in low:
        assert all(abs(T[i+1]-T[i]) >= D for i in range(len(T)-1))
        j = idx.index(s); assert idx[j+1] == s+1 and abs(T[j+1]-T[j]) == D
        T, l = cancel_inner(T, j, unit); tot += l; idx = idx[:j]+idx[j+2:]
    if r > 2*n:
        assert len(low) == n and tot == n*(n-1)//2
        return 2, tot, T, unit, (r-2*n, n)
    g, c = r-n, 2*n-r; k2 = (c-1)//2
    assert len(low) == g-1 and tot == (g-1)*(g-2)//2+(g-1)*(c+1)
    T, l1 = cancel_first(T, unit); T, l2 = cancel_last(T, unit); assert (l1, l2) == (k2+1, k2)
    assert min(abs(T[i+1]-T[i]) for i in range(len(T)-1)) > unit
    return 3, tot+l1+l2+k2*k2, shorten(T, unit), unit, (c, g)

# ---------- claim 5: contour tracing on phi itself ----------
def contour_loops(m, n, N):
    """marching squares on phi at midpoints of an N grid inside the triangle. counts closed contours. no proof input"""
    t = (np.arange(N)+.5)*np.pi/N; a, b = np.sin(m*t), np.sin(n*t)
    P = np.outer(a, b)-np.outer(b, a) > 0                    # P[i,j]: x=t_i, y=t_j
    i, j = np.nonzero(np.tril(np.ones((N-1, N-1), bool), -2))   # cells with all corners in x>y
    s00, s10, s01, s11 = P[i, j], P[i+1, j], P[i, j+1], P[i+1, j+1]
    c = (s00 != s10).astype(int)+(s01 != s11)+(s00 != s01)+(s10 != s11)
    k = c > 0; i, j, s00, s10, s01, s11, c = (z[k] for z in (i, j, s00, s10, s01, s11, c))
    bot, top, lef, rig = i*N+j, i*N+j+1, N*N+i*N+j, N*N+(i+1)*N+j   # edge names
    two = c == 2; E = np.stack([bot, top, lef, rig]); on = np.stack([s00 != s10, s01 != s11, s00 != s01, s10 != s11])
    o2 = on[:, two]; e2 = E[:, two]; first = o2.argmax(0); last = 3-o2[::-1].argmax(0); z = np.arange(two.sum())
    A = [e2[first, z]]; B = [e2[last, z]]
    f = c == 4
    if f.any():
        xc, yc = (i[f]+1)*np.pi/N, (j[f]+1)*np.pi/N
        mid = np.sin(m*xc)*np.sin(n*yc)-np.sin(n*xc)*np.sin(m*yc) > 0
        join = mid == s00[f]                                   # centre joined to corner 00: contours cut off 10 and 01
        bo, to, le, ri = (q[f] for q in (bot, top, lef, rig))
        A += [bo, to]; B += [np.where(join, ri, le), np.where(join, le, ri)]
    A, B = np.concatenate(A), np.concatenate(B)
    if len(A) == 0: return 0
    u, inv = np.unique(np.concatenate([A, B]), return_inverse=True); q = len(A)
    nc, lab = connected_components(coo_matrix((np.ones(q), (inv[:q], inv[q:])), shape=(len(u), len(u))), directed=False)
    deg = np.bincount(inv, minlength=len(u)); op = np.zeros(nc, bool); op[lab[deg == 1]] = True
    return int((~op).sum())

if __name__ == '__main__':
    p, b, g = claim1(40)
    report(1, b == 0, f"turning data (signs, order of heights, poles per lap) of sin(mx)/sin(nx) for all {p} pairs m<=40, smallest gap {g:.1e}")

    c, b, w = claim2(3000)
    report(2, b == [0, 0, 0] and w > 0, f"cancellation, end-lap and shortening lemmas on {c} random zigzags, failures {b}")
    info(f"negative control: end-lap rule that counts all turning points fails {w} times (must be > 0)")

    cnt = [0]*4; bad = 0
    for r in range(1, 46, 2):
        for n in range(1, 46):
            if gcd(r, n) > 1: continue
            if r == 1 or n == 1:
                cnt[0] += 1; bad += L(r, n) != 0
                if r == 1: continue
            kind, loss, T, unit, (r2, n2) = reduce_step(r, n); cnt[kind] += 1
            S, _ = model(r2, n2)
            bad += not same_type(T, unit, S, 8*r2)
            bad += L(r, n) != L(r2, n2)+loss
    report(3, bad == 0, f"steps S1, S2, S3 on the model: losses, order types and direct counts, cases {cnt[1:]}, base cases {cnt[0]}, failures {bad}")

    bad = 0; cc = 0
    for k in range(0, 60):
        for n in range(1, 90):
            if gcd(n, 2*k+1) > 1: continue
            f0 = F(n, k, 0); cc += 1; bad += f0.denominator != 1 or f0 < 0
            bad += any(F(n, k, l) != f0+l*(n-1)*k for l in (1, 2, 3, 7))
            if n < 2*k+1 < 2*n:
                g, c = 2*k+1-n, 2*n-2*k-1; k2 = n-k-1; a = g-1; b_ = c+1
                bad += Q(a*(a-1), 2)+a*b_+(b_-1)+k2*k2 != Q(2*k*k+n*n-n-2*n*k+2*k, 2)+a*k2
    report(4, bad == 0, f"F(n,k,l) = F(n,k,0) + l(n-1)k and the case 3 algebra on {cc} pairs (n,k), failures {bad}")

    bad = 0; pc = 0; ctrl = 0
    for m in range(2, 71):
        for n in range(1, m):
            if gcd(m, n) > 1 or (m+n) % 2 == 0: continue
            k = (m-n-1)//2; v = L(m-n, n); pc += 1; bad += v != F(n, k, 0); ctrl += v != F(n, k, 0, 0)
    bad2 = 0; p2 = 0; big = 0
    for m in range(2, 17):
        for n in range(1, m):
            if gcd(m, n) > 1 or (m+n) % 2 == 0: continue
            v = contour_loops(m, n, 3000); p2 += 1; f = F(n, (m-n-1)//2, 0); big = max(big, f)
            if v != f: bad2 += 1; info(f"contour count differs at {(m, n)}: {v} against {f}")
    report(5, bad == 0 and bad2 == 0 and ctrl > 0, f"I(m,n) = F(n,(m-n-1)/2,0): exact zigzag count for {pc} pairs m<=70, contour tracing of phi for {p2} pairs m<=16 (up to {big} loops)")
    info(f"negative control: recursion with l in place of l+1 in the last case is wrong for {ctrl} pairs (must be > 0)")
    print(f"time {time.time()-T0:.0f} s", flush=True)
    print("ALL PASS" if ok_all else "SOME CLAIM FAILED")
    sys.exit(0 if ok_all else 1)
E
cd out && time OMP_NUM_THREADS=1 python3 -I verify.py 2>&1 | tail -30

description:
Write notes and the checker, then run it

timeout:
600000
````

### TOOL RESULT  2026-12-25T08:07:16

````
CLAIM 1: PASS  turning data (signs, order of heights, poles per lap) of sin(mx)/sin(nx) for all 331 pairs m<=40, smallest gap 7.7e-04
CLAIM 2: PASS  cancellation, end-lap and shortening lemmas on [3674, 3000, 3000] random zigzags, failures [0, 0, 0]
   negative control: end-lap rule that counts all turning points fails 391 times (must be > 0)
CLAIM 3: PASS  steps S1, S2, S3 on the model: losses, order types and direct counts, cases [372, 211, 211], base cases 67, failures 0
CLAIM 4: PASS  F(n,k,l) = F(n,k,0) + l(n-1)k and the case 3 algebra on 4361 pairs (n,k), failures 0
CLAIM 5: PASS  I(m,n) = F(n,(m-n-1)/2,0): exact zigzag count for 1002 pairs m<=70, contour tracing of phi for 55 pairs m<=16 (up to 16 loops)
   negative control: recursion with l in place of l+1 in the last case is wrong for 273 pairs (must be > 0)
time 20 s
ALL PASS

real	0m19.801s
user	0m13.741s
sys	0m5.914s
````

### TOOL CALL Bash  2026-12-25T08:07:56

````
command:
cd /WORK/out; cat > /tmp/ed_pc11713.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep('''Run: python3 -I verify.py   (needs numpy and scipy, one core, a few minutes)
''','''Run: python3 -I verify.py   (needs numpy and scipy, one core, under a minute)
     python3 -I verify.py 2 5   runs only the claims named (for example to run them side by side)
''')
i=s.index("if __name__ == '__main__':"); head,main=s[:i],s[i:]
main=main.replace("if __name__ == '__main__':\n","if __name__ == '__main__':\n    SEL = {int(a) for a in sys.argv[1:]} or {1, 2, 3, 4, 5}\n",1)
lines=main.split('\n'); out=lines[:2]; blk=[]; blocks=[]
tail_at=next(k for k,l in enumerate(lines) if l.startswith('    print(f"time'))
for l in lines[2:tail_at]:
    if l=='' : blocks.append(blk); blk=[]
    else: blk.append(l)
blocks.append(blk); blocks=[b for b in blocks if b]; assert len(blocks)==5
for n,b in enumerate(blocks,1):
    out.append(f'    if {n} in SEL:'); out+=['    '+l for l in b]+['']
main='\n'.join(out+lines[tail_at:])
main=main.replace('''for {p2} pairs m<=16 (up to {big} loops)")''','''for {p2} pairs m<=33 (up to {big} loops)")''')
a='''        for m in range(2, 17):
            for n in range(1, m):
                if gcd(m, n) > 1 or (m+n) % 2 == 0: continue
                v = contour_loops(m, n, 3000); p2 += 1'''
assert main.count(a)==1
main=main.replace(a,'''        small = [(m, n) for m in range(2, 17) for n in range(1, m) if gcd(m, n) == 1 and (m+n) % 2]
        for (m, n) in small+[(19, 12), (21, 8), (23, 10), (24, 7), (25, 16), (26, 11), (28, 17), (33, 14)]:
                v = contour_loops(m, n, 3000); p2 += 1''')
open(p,'w').write(head+main)
E
python3 -I /tmp/ed_pc11713.py verify.py && mkdir -p ../runs && for c in 1 2 3 4 5; do (OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/v$c.log 2>&1; echo "exit $?" >> ../runs/v$c.log) & done; wait; tail -n 5 ../runs/v?.log; tail -45 verify.py

description:
Add claim selection and larger contour tests, run claims side by side

timeout:
300000
````

### TOOL CALL WebSearch  2026-12-25T08:07:56

````
query:
proof recursive formula number of nodal loops right-angled isosceles triangle Dirichlet eigenfunctions sin(mx)sin(ny)-sin(nx)sin(my) nodal domains

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T08:07:57

````
query:
github.io OR Zenodo 2026 preprint nodal loops isosceles triangle billiard recursion proof Aronovitch Band Fajman Gnutzmann conjecture

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T08:07:58

````
query:
number of closed components of level set f(x)=f(y) piecewise monotone circle map fiber product ovals count cancellation of critical points Euclidean algorithm

mode:
standard
````

### TOOL RESULT  2026-12-25T08:08:08

````
[1]   Done                    ( OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/v$c.log 2>&1; echo "exit $?" >> ../runs/v$c.log )
[4]-  Done                    ( OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/v$c.log 2>&1; echo "exit $?" >> ../runs/v$c.log )
[2]   Done                    ( OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/v$c.log 2>&1; echo "exit $?" >> ../runs/v$c.log )
[3]-  Done                    ( OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/v$c.log 2>&1; echo "exit $?" >> ../runs/v$c.log )
[5]+  Done                    ( OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/v$c.log 2>&1; echo "exit $?" >> ../runs/v$c.log )
==> ../runs/v1.log <==
CLAIM 1: PASS  turning data (signs, order of heights, poles per lap) of sin(mx)/sin(nx) for all 331 pairs m<=40, smallest gap 7.7e-04
time 1 s
ALL PASS
exit 0

==> ../runs/v2.log <==
CLAIM 2: PASS  cancellation, end-lap and shortening lemmas on [3674, 3000, 3000] random zigzags, failures [0, 0, 0]
   negative control: end-lap rule that counts all turning points fails 391 times (must be > 0)
time 2 s
ALL PASS
exit 0

==> ../runs/v3.log <==
CLAIM 3: PASS  steps S1, S2, S3 on the model: losses, order types and direct counts, cases [372, 211, 211], base cases 67, failures 0
time 2 s
ALL PASS
exit 0

==> ../runs/v4.log <==
CLAIM 4: PASS  F(n,k,l) = F(n,k,0) + l(n-1)k and the case 3 algebra on 4361 pairs (n,k), failures 0
time 0 s
ALL PASS
exit 0

==> ../runs/v5.log <==
CLAIM 5: PASS  I(m,n) = F(n,(m-n-1)/2,0): exact zigzag count for 1002 pairs m<=70, contour tracing of phi for 63 pairs m<=33 (up to 81 loops)
   negative control: recursion with l in place of l+1 in the last case is wrong for 273 pairs (must be > 0)
time 12 s
ALL PASS
exit 0
        info(f"negative control: end-lap rule that counts all turning points fails {w} times (must be > 0)")

    if 3 in SEL:
        cnt = [0]*4; bad = 0
        for r in range(1, 46, 2):
            for n in range(1, 46):
                if gcd(r, n) > 1: continue
                if r == 1 or n == 1:
                    cnt[0] += 1; bad += L(r, n) != 0
                    if r == 1: continue
                kind, loss, T, unit, (r2, n2) = reduce_step(r, n); cnt[kind] += 1
                S, _ = model(r2, n2)
                bad += not same_type(T, unit, S, 8*r2)
                bad += L(r, n) != L(r2, n2)+loss
        report(3, bad == 0, f"steps S1, S2, S3 on the model: losses, order types and direct counts, cases {cnt[1:]}, base cases {cnt[0]}, failures {bad}")

    if 4 in SEL:
        bad = 0; cc = 0
        for k in range(0, 60):
            for n in range(1, 90):
                if gcd(n, 2*k+1) > 1: continue
                f0 = F(n, k, 0); cc += 1; bad += f0.denominator != 1 or f0 < 0
                bad += any(F(n, k, l) != f0+l*(n-1)*k for l in (1, 2, 3, 7))
                if n < 2*k+1 < 2*n:
                    g, c = 2*k+1-n, 2*n-2*k-1; k2 = n-k-1; a = g-1; b_ = c+1
                    bad += Q(a*(a-1), 2)+a*b_+(b_-1)+k2*k2 != Q(2*k*k+n*n-n-2*n*k+2*k, 2)+a*k2
        report(4, bad == 0, f"F(n,k,l) = F(n,k,0) + l(n-1)k and the case 3 algebra on {cc} pairs (n,k), failures {bad}")

    if 5 in SEL:
        bad = 0; pc = 0; ctrl = 0
        for m in range(2, 71):
            for n in range(1, m):
                if gcd(m, n) > 1 or (m+n) % 2 == 0: continue
                k = (m-n-1)//2; v = L(m-n, n); pc += 1; bad += v != F(n, k, 0); ctrl += v != F(n, k, 0, 0)
        bad2 = 0; p2 = 0; big = 0
        small = [(m, n) for m in range(2, 17) for n in range(1, m) if gcd(m, n) == 1 and (m+n) % 2]
        for (m, n) in small+[(19, 12), (21, 8), (23, 10), (24, 7), (25, 16), (26, 11), (28, 17), (33, 14)]:
                v = contour_loops(m, n, 3000); p2 += 1; f = F(n, (m-n-1)//2, 0); big = max(big, f)
                if v != f: bad2 += 1; info(f"contour count differs at {(m, n)}: {v} against {f}")
        report(5, bad == 0 and bad2 == 0 and ctrl > 0, f"I(m,n) = F(n,(m-n-1)/2,0): exact zigzag count for {pc} pair
[... 344 more characters cut ...]
````

### TOOL RESULT  2026-12-25T08:08:12

````
Web search results for query: "github.io OR Zenodo 2026 preprint nodal loops isosceles triangle billiard recursion proof Aronovitch Band Fajman Gnutzmann conjecture"

Links: [{"title":"link.springer.com","url":"https://link.springer.com/content/pdf/10.1134/S0040577921040061.pdf"},{"title":"Nodal domains of a non-separable problem - the right angled isosceles triangle","url":"https://ar5iv.arxiv.org/html/1110.1521"},{"title":"Nodal domains of the equilateral triangle billiard","url":"https://ar5iv.arxiv.org/html/1401.5911"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1401.5911"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1110.1521"},{"title":"A nodal domain theorem for integrable billiards in two dimensions","url":"https://arxiv.org/pdf/1404.5269"},{"title":"A nodal domain theorem for integrable billiards in two dimensions","url":"https://ar5iv.labs.arxiv.org/html/1404.5269"},{"title":"Nodal portraits of quantum billiards: Domains, lines, and statistics","url":"https://arxiv.org/pdf/1709.03650"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1404.5269v2"},{"title":"Billiards in Nearly Isosceles Triangles","url":"https://arxiv.org/pdf/0807.3498"}]

I found no 2026 preprint matching the description (a proof of the nodal-loop conjecture for the isosceles triangle billiard, on GitHub.io or Zenodo). The search returned only older work, so the 2026 item may not be indexed or may not exist under these terms.

The closest match is the 2011 arXiv paper by Aronovitch, Band, Fajman and Gnutzmann on the right-angled isosceles triangle. It provides an algorithm for computing the number of nodal domains for any eigenfunction, and an exact recursive formula for the number of nodal domains is found to reproduce all existing data. The paper also conjectures a recursion formula that allows very efficient evaluation of nodal counts for high eigenvalues. This is probably the conjecture you mean. I did not find a published proof of it in these results.

Related work in the results:
- A 2021 *Theoretical and Mathematical Physics* article gives the probability distribution function of the nodal domain number for the right-isosceles triangle billiard.
- A 2014 paper by Samajdar and Jain on the equilateral triangle billiard is also relevant background.

To find the 2026 preprint, try searching for the author names with "arXiv" or "Zenodo" in a more specific query, or check the authors' pages directly.


````

### TOOL RESULT  2026-12-25T08:08:14

````
Web search results for query: "proof recursive formula number of nodal loops right-angled isosceles triangle Dirichlet eigenfunctions sin(mx)sin(ny)-sin(nx)sin(my) nodal domains"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1110.1521"},{"title":"Nodal domains of a non-separable problem - the right angled isosceles triangle","url":"https://ar5iv.arxiv.org/html/1110.1521"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1507.03410v1"},{"title":"Nodal domains of a non-separable problem - the right angled isosceles triangle","url":"https://www.arxiv-vanity.com/papers/1110.1521/"},{"title":"A nodal domain theorem for integrable billiards in two dimensions","url":"https://arxiv.org/pdf/1404.5269"},{"title":"Courant-sharp eigenvalues for the equilateral torus, and for the equilateral triangle","url":"https://arxiv.org/pdf/1503.00117"},{"title":"Courant-sharp eigenvalues for the equilateral torus, and for the equilateral triangle","url":"https://ar5iv.labs.arxiv.org/html/1503.00117"},{"title":"Nodal portraits of quantum billiards: Domains, lines, and statistics","url":"https://arxiv.org/pdf/1709.03650"},{"title":"A nodal domain theorem for integrable billiards in two dimensions","url":"https://ar5iv.labs.arxiv.org/html/1404.5269"},{"title":"On Courant's nodal domain property for linear combinations of eigenfunctions, Part I","url":"https://arxiv.org/pdf/1705.03731"}]

The search turned up the source paper for this problem, but not a proof of the recursive formula itself.

- **The original paper conjectures the recursion.** Aronovitch, Band, Fajman and Gnutzmann (arXiv:1110.1521) study the eigenfunctions φ<sub>m,n</sub>(x,y) = sin(mx)sin(ny) − sin(nx)sin(my) on the right-angled isosceles triangle. They give an algorithm that counts nodal domains locally, and they conjecture a recursion formula that allows very efficient evaluation of nodal counts for high eigenvalues. The abstract describes it as an exact recursive formula for the number of nodal domains that reproduces all existing data. Their search for a proof is not in the results.
- **A later paper gives a simpler empirical relation.** Work on integrable billiards (arXiv:1404.5269) reports that observations of evaluated counts of nodal domains indicate the existence of the simpler recurrence relations of the form ν<sub>m+2n,n</sub> − ν<sub>m,n</sub> = (n² + n)/2. It says this is consistent with the earlier recursion and yields an exact expression for the count when the class index is even. This is presented as an observation from data, not a proof.
- **Related context.** A separate note (arXiv:1709.03650) cites the same eigenfunction form and notes that when gcd(m,n) = d > 1, the nodal set splits into d² identical nodal patterns, each within a subtriangle. This could help with a proof strategy but is not a proof.

To pursue a proof, I'd start with the full text of arXiv:1110.1521 for the conjectured recursion and then check whether the 1404.5269 relation follows from it. I didn't find a published proof in these results, so I can't confirm whether either recursion has been proven.


````

### TOOL RESULT  2026-12-25T08:08:15

````
Web search results for query: "number of closed components of level set f(x)=f(y) piecewise monotone circle map fiber product ovals count cancellation of critical points Euclidean algorithm"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0301367"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2206.10494"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/math/0301367"},{"title":"ddd.uab.cat","url":"https://ddd.uab.cat/pub/pubmat/02141493v45n2/02141493v45n2p477.pdf"},{"title":"Level set","url":"https://en.Wikipedia.com/wiki/Level_set"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0301367"},{"title":"journals.sns.it","url":"https://journals.sns.it/index.php/annaliscienze/article/download/311/304/530"},{"title":"No Semiconjugacy to a Map of Constant Slope","url":"https://arxiv.org/pdf/1403.2701"},{"title":"On backward attractors of interval maps","url":"https://arxiv.org/pdf/2007.10883"},{"title":"On the structure of isentropes of real polynomials","url":"https://arxiv.org/pdf/1901.06906"}]

The search didn't turn up a source that answers your specific question. I found nothing on counting closed components of the fiber product set {f(x)=f(y)} for piecewise monotone circle maps, nor on any link to cancellation of critical points or the Euclidean algorithm.

The closest hit concerns a related setup. A study of continuous functions on a closed interval with f(a)=f(b) examines the distances |x−y| between points where f(x)=f(y) Given a continuous function $f:[a,b]\to\mathbb{R}$ such that $f(a)=f(b)$, we investigate the set of distances $|x-y|$ where $f(x)=f(y)$. This is about the interval case, not the circle, and it doesn't address component counts.

Two other results are background only. One gives the standard definition of a piecewise monotone interval map, an interval map $f:[0,1]\to[0,1]$ is called *piecewise monotone* if there are finitely many points where the map is monotone between them. The other is a level-set result for uniform quotient maps on the plane, which doesn't apply to your setting.

Suggested next searches: "fiber product piecewise monotone circle map," "ovals of f(x)=f(y)," or "Markov interval maps kneading theory fiber product." The relevant literature is more likely to appear in dynamics or real algebraic geometry papers than in general web results.


````

## ASSISTANT  2026-12-25T08:08:17

The contour count of φ itself now matches up to 81 loops. I'll check the source passages I plan to quote, then write the full proof.

### TOOL CALL Bash  2026-12-25T08:08:19

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 1110.1521 --lines 492-545 | cut -c1-400; echo =====; python3 -I $P 1110.1521 --grep "obvious challenge" | head -8; echo ====; python3 -I $P 1404.5269 --grep "4.2" | head -12; cd /WORK; python3 -I /TOOLS/list_issues.py PC-11713 | head; date -u

description:
Check quoted source passages and public issues
````

### TOOL CALL Bash  2026-12-25T08:08:20

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 1404.5269 --lines 196-240 | cut -c1-300

description:
Read the observed difference relation in the second source
````

### TOOL RESULT  2026-12-25T08:08:20

````
492: ### 2.5. A recursive formula for the nodal loop count
  493: 
  494: In subsection 2.3 , we have described an exact
  495: algorithm that allowed us to compute the nodal loops count. By direct
  496: inspection of tables of evaluated loop counts we have noticed strong
  497: correlations between the counts of different eigenfunctions. An extensive
  498: analysis of such tables allowed us to infer a recursive formula that
  499: we will now describe. Apart from regenerating all data that we looked
  500: at explicitly, we have checked that the empirical formula correctly
  501: predicts all loop counts for the first 100,000 non-tiling eigenfunctions
  502: (this assures agreement of the nodal counts at least up to $N=246062$,
  503: i.e. for all $\varphi_{m,n}$ with $m^{2}+n^{2}\leq 628325$).
  504: We propose that the loop count $I_{m,n}$ is given by
  505: 
  506: $I_{m,n}=\tilde{I}\left(n,\,\frac{1}{2}\left(m-n-1\right),\,0\right),$
  507: 
  508: where the 3 parameter function $\tilde{I}(n,k,l)$ is defined by the
  509: following recursive formula
  510: 
  511: (2.3)
  512: 
  513: $\tilde{I}(n,k,l):=\begin{cases}0&n=1\,\text{or}\,k=0\\
  514: \left\lfloor\frac{n}{2k+1}\right\rfloor\left(lk+\left(2l+1\right)k^{2}\right)+\tilde{I}\left(n\,\textrm{mod}\,\left(2k+1\right),\,k,\,l\right)&2k+1<n\\
  515: \frac{1}{2}\left\lfloor\frac{k}{n}\right\rfloor\left(2l+1\right)\left(n^{2}-n\right)+\tilde{I}\left(n,\,k\,\textrm{mod}\,n,\,l\right)&2k+1>2n\\
  516: \left(l+\frac{1}{2}\right)\left(2k^{2}+n^{2}-n-2nk+k\right)+\frac{1}{2}k+\tilde{I}\left(2k-n+1,\,n-k-1,\,l+1\right)&n<2k+1<2n.\end{cases}$
  517: 
  518: As usual we have assumed that $m,n$ correspond to a non-tiling case
  519: (otherwise, the reduction described above should be made).
  520: 
  521: #### Remarks
  522: 
  523: (1)
  524: 
  525: Note that the description of ( 2.3 ) in terms
  526: of the parameters $\left(n,k\right)=\left(n,\frac{1}{2}\left(m-n-1\right)\right)$
  527: is more compact than a description in terms of the original parameters
  528: $m,n$.
  529: 
  530: (2)
  531: 
  532: If the initial values of parameters, $n,k$ correspond to a non-tiling
  533: case, i.e. $\gcd\left(n+2k+1,n\right)=1$ , then this condition
  534: will hold for all recursive applications of the formula.
  535: 
  536: (3)
  537: 
  538: One can verify that recursive applications of the formula terminate
  539: at some stage. Namely, that during the recursive applications we arrive
  540: at either $n=1$ or $k=0$.
  541: 
  542: ## 3. Applications to the nodal counting sequence
  543: 
  544: ### 3.1. The nodal count distribution
  545: 
=====
  795: An obvious challenge is to prove this formula. In particular, the
====
  217: (4.2)
  219: Let $\zeta_{1}=n\mod{\cal C}$ 2n and $\zeta_{2}=n\mod 2{\cal C}_{2n}$. The functional solutions to Eq. ( 4.2 ) are given by $\nu_{m,n}=\frac{1}{4}m(n+1)+\alpha$, where $\alpha$ is a parameter that depends on ${\cal C}_{2n}$ and $n$. Comparison of this solution with the data predicted by the recursiv
  233: Table 2: An illustration of the constancy of the first difference of $\nu_{m,n}$ for the wavefunctions of the right-angled isosceles triangle belonging to the same class, defined by $m\mod 2n$, as predicted by Eq. ( 4.2 ). The exact agreement of $\nu_{m,n}$ with the theoretical estimate of Eq. ( 4.3
  283: ### 4.2 The equilateral triangle
  311: Figure 4.2: The evolution of the pattern of nodal domains of the equilateral triangle from (a) $\psi_{\,16,5}$ to (b) $\psi_{\,31,5}$ and finally to (c) $\psi_{\,46,5}$. The geometrical similarity in the symmetry of the nodal patterns for the eigenfunctions belonging to the same equivalence class is
  400: #### 4.2.1 The $30^{\circ}-60^{\circ}-90^{\circ}$ hemiequilateral triangle
  576: $\displaystyle\frac{\pi(m^{2}+n^{2})}{2C_{1}^{2}}\leq\nu_{m,n}\leq\frac{\pi(m^{2}+n^{2})}{2C_{2}^{2}}\hskip 14.22636pt\mbox{and}\hskip 14.22636pt\frac{\pi(m^{2}+5n^{2}+4mn)}{2C_{1}^{2}}\leq\nu_{m+2n,n}\leq\frac{\p
[... 396 more characters cut ...]
````

### TOOL RESULT  2026-12-25T08:08:20

````
196: 
  197: ### 4.1 The right-angled isosceles triangle
  198: 
  199: (a)
  200: 
  201: (b)
  202: 
  203: (c)
  204: 
  205: Figure 4.1: The pattern of nodal domains of the right-angled isosceles triangle for (a) $\psi_{\,7,4}$, (b) $\psi_{\,15,4}$ and (c) $\psi_{\,23,4}$. All three eigenfunctions belong to the same equivalence class $\big[{\cal C}_{2n}\big]$ and the similarity of the nodal pattern is evident as th
  206: 
  207: The right-angled isosceles triangle having the length of each equal sides as $\pi$ may be chosen as ${\cal D}=\big\{(x,y)\in[0,\pi]^{2}:y\leq x\big\}$. The corresponding eigenfunctions are
  208: 
  209: $\psi_{m,n}(x,y)=\sin(mx)\,\sin(ny)-\sin(nx)\,\sin(my)$
  210: 
  211: (4.1)
  212: 
  213: with the spectrum being determined by $E=m^{2}+n^{2}$. Since the wavefunction is a sum of two terms, the corresponding equivalence classes are defined by $[{\cal C}_{2n}]$, where ${\cal C}_{2n}=m\mod 2n$. The total number of nodal domains $\nu_{m,n}$ can be expressed in terms of the number of
  214: 
  215: $\nu_{m+2n,n}-\nu_{m,n}=\frac{n^{2}+n}{2}\hskip 28.45274pt\mbox{ and }\hskip 28.45274ptI_{m+2n,n}-I_{m,n}=\frac{n^{2}-n}{2}.$
  216: 
  217: (4.2)
  218: 
  219: Let $\zeta_{1}=n\mod{\cal C}$ 2n and $\zeta_{2}=n\mod 2{\cal C}_{2n}$. The functional solutions to Eq. ( 4.2 ) are given by $\nu_{m,n}=\frac{1}{4}m(n+1)+\alpha$, where $\alpha$ is a parameter that depends on ${\cal C}_{2n}$ and $n$. Comparison of this solution with the data predicted by the r
  220: 
  221: $\nu_{m,n}=\frac{m(n+1)+n-2}{4}+\bigg[-\frac{n^{2}}{4}+\bigg(\frac{{\cal C}_{2n}}{2}\bigg)n-\bigg\{\frac{{\cal C}_{2n}^{2}-{\cal C}_{2n}-1}{2}\pm\frac{1}{4}(\zeta_{2}-1)\bigg\}\bigg],$
  222: 
  223: (4.3)
  224: 
  225: with the $+$ sign being applicable when ${\cal C}_{2n}<\zeta_{2}$ and the $-$ sign otherwise. When ${\cal C}_{2n}$ is odd, this equation is to be modified to
  226: 
  227: $\nu_{m,n}=\frac{m(n+1)+n-2}{4}+\bigg[-\frac{n^{2}}{4}+\bigg(\frac{{\cal C}_{2n}}{2}\bigg)n-\bigg\{\frac{2{\cal C}_{2n}^{2}-{\cal C}_{2n}-2}{4}+\gamma\bigg\}\bigg],$
  228: 
  229: (4.4)
  230: 
  231: where $\gamma$ is a term responsible for small fluctuations. When $\zeta_{1}=1,\>\gamma=0$ and for $\zeta_{1}={\cal C}_{2n}-1,\>\,\gamma$ exactly reduces to $\frac{1}{2}({\cal C}_{2n}-1)$. Although $\gamma$ increases with $n$, it remains constant within $[{\cal C}_{2n}]$ for a particular valu
  232: 
  233: Table 2: An illustration of the constancy of the first difference of $\nu_{m,n}$ for the wavefunctions of the right-angled isosceles triangle belonging to the same class, defined by $m\mod 2n$, as predicted by Eq. ( 4.2 ). The exact agreement of $\nu_{m,n}$ with the theoretical estimate of Eq
  234: 
  235: $m$
  236: $n$
  237: ${\cal C}_{2n}=m\mod 2n$
  238: $\nu_{m,n}$
  239: $\Delta_{2n}\>\nu\,(m,n)$
  240: $I_{m,n}$
````

### TOOL CALL Bash  2026-12-25T08:10:51

````
command:
cat > /WORK/out/proof.md <<'E'
# Proof of the nodal-loop recursion for the right isosceles triangle

## 0. Statement

Let T be the open triangle 0 < y < x < π. Let m > n ≥ 1 be integers with gcd(m,n) = 1 and m+n odd, and let
φ(x,y) = sin(mx)sin(ny) − sin(nx)sin(my). I(m,n) is the number of components of the zero set of φ on the closed triangle that lie in T.
F(n,k,l) is the recursion of the problem (Eq. (2.3) of arXiv:1110.1521).

**Main Theorem.** Every such component is a simple closed curve, and I(m,n) = F(n,(m−n−1)/2,0) for all allowed (m,n).

**Theorem A (reduction).** I(m,n) depends only on r = m−n and n. Write I(m,n) = Λ(r,n) and r = 2k+1. Then

- (S0) Λ(1,n) = 0 and Λ(r,1) = 0.
- (S1) If 3 ≤ r < n, then Λ(r,n) = Λ(r,n−r) + k².
- (S2) If r > 2n, then Λ(r,n) = Λ(r−2n,n) + n(n−1)/2.
- (S3) If n < r < 2n, put g = r−n, c = 2n−r, k' = (c−1)/2 = n−k−1. Then
  Λ(r,n) = Λ(c,g) + (g−1)(g−2)/2 + (g−1)(c+1) + c + k'².

In terms of (m,n) the three right sides use the pairs (n, 2n−m), (m−2n, n) and (n, m−2n). (S2) is the relation
I(m+2n,n) − I(m,n) = (n²−n)/2, which arXiv:1404.5269, Eq. (4.2), reports as an observation.

Plan. The zero set is {f(x) = f(y)} for the circle valued map f = sin(mx)/sin(nx). Section 1 defines the loop number of such a map.
Section 2 proves three surgery lemmas. Section 3 finds the turning points of f and codes them by a rotation. Section 4 proves Theorem A.
Section 5 derives the recursion.

Conventions. S = R/Z is the circle. "Mod 1" is left out when it is clear. An arc is a set homeomorphic to an interval.

## 1. Zigzags and their loop number

**Definition.** A *zigzag* with N ≥ 1 laps is a continuous map f: [a,b] → S with a lift u: [a,b] → R and points a = t_0 < t_1 < … < t_N = b such
that u is strictly monotone on each *lap* [t_s,t_{s+1}], the direction alternates from lap to lap, and the N+1 values f(t_0),…,f(t_N) in S are
pairwise distinct. The points t_1,…,t_{N−1} are the (inner) *turning points*, each of type max or min (for u). t_0 and t_N are the *ends*.
The *length* of a lap is |u(t_{s+1}) − u(t_s)|. It is never an integer, because the two values are distinct in S.

Put X(f) = {(x,y): a ≤ y < x ≤ b, f(x) = f(y)}. A point (x,y) with y < x is in X(f) exactly when u(x) − u(y) is an integer.

**Lemma 1.** X(f) is a 1-manifold with boundary, and its boundary points are exactly its points with y = a or x = b.

*Proof.* Let (x,y) ∈ X(f). At most one of x, y is in {t_0,…,t_N}, because these points have distinct values and x ≠ y. If neither is, then u is a
local homeomorphism at both, and near (x,y) the set is the graph of a homeomorphism between intervals. If x is a turning point, then y is
not in {t_s}, u is a local homeomorphism at y, and near (x,y) the set is a graph of y as a continuous function of x, x in an open interval. The
same holds with x and y exchanged. If y = a, then x is not in {t_s} and near (x,a) the set is a graph of x as a function of y ∈ [a,a+ε). So
(x,a) is a boundary point. The case x = b is the same. ∎

**Definition.** The *loop number* c(f) is the number of components of X(f) that are homeomorphic to a circle. By Lemma 1 such a component has no
point with y = a or x = b. A circle contained in X(f) and without boundary points is open in X(f) (invariance of domain in dimension 1) and
compact, so it is a component.

**Lemma 2.** Let f and f* be zigzags with N laps, with points t_s and t*_s. Suppose h: S → S is a homeomorphism with h(f(t_s)) = f*(t*_s) for all
s, and for every s the laps number s of h∘f and of f* have the same direction and the same integer part of the length. Then c(f) = c(f*).
The integer part of the length of a lap is the same for f and for h∘f.

*Proof.* h has a lift H with H(z+1) = H(z) ± 1, strictly monotone. If a lap of f has length between the integers q and q+1, then so has its image
under H. This is the last statement. Let v be the lift of h∘f and u* a lift of f*. On lap s both v and u* are monotone, in the same
direction, with the same start and the same end mod 1, and with the same integer part of the length. So the lengths are equal and, after adding an
integer to u*, both map their laps homeomorphically onto the same interval. This gives an increasing homeomorphism g_s of the laps
with f*∘g_s = h∘f. The g_s fit together to an increasing homeomorphism g with f*∘g = h∘f. Then (x,y) → (g(x),g(y)) maps X(h∘f) = X(f)
homeomorphically onto X(f*). ∎

In particular c(−f) = c(f), so in proofs we may exchange max and min. The map (x,y) → (−y,−x) gives c(f∘ρ) = c(f) for the reversal ρ of the
interval.

## 2. Three surgery lemmas

For a lap of length D < 1 let A ⊂ S be the *open* arc that f runs through in the interior of this lap, and Ā its closure.

**Lemma 3 (cancellation of an inner lap).** Let f have N ≥ 3 laps and let [t_j,t_{j+1}], 1 ≤ j ≤ N−2, be a lap of length D < 1. Suppose every lap of
f has length at least D. Then there is a zigzag f' with N−2 laps, with the ends and turning points of f other than t_j, t_{j+1} and the same
values there. The laps j−1, j, j+1, of lengths L, D, L', are replaced by one lap of length L+L'−D, and all other laps are
unchanged. All laps of f' have length at least D. Moreover

c(f) = c(f') + #{ s : 1 ≤ s ≤ N−1, s ≠ j, j+1, f(t_s) ∈ A }.

*Proof.* Let t_j be a max (otherwise use −f). Put M = u(t_j) and μ = u(t_{j+1}) = M − D. Lap j−1 rises to M and has length ≥ D. Its start value is not
μ, since the values are distinct mod 1. So there is p ∈ (t_{j−1},t_j) with u(p) = μ. In the same way there is q ∈ (t_{j+1},t_{j+2}) with
u(q) = M. Let P = [p,q]. On P the lift u goes up from μ to M, down to μ, and up to M. Let u' = u outside P and let u' increase
homeomorphically from μ to M on P. This is the lift of f', and the statements on laps are clear (L+L'−D ≥ D).

*The set E.* Let J = [a,b] \ (p,q) and E = {z ∈ J : f(z) ∈ Ā}. This set is the same for f and f'. For z < p near p we have u(z) slightly
below μ, and since D < 1, f(z) ∉ Ā. So {p} is a component of E, and so is {q}. Let I be any other component of E. Then p,q ∉ I, and
u(I) ⊂ [μ,M]+ν for one integer ν. A point z of I which is not in {t_s} and has u(z) ∈ {μ,M}+ν is not isolated in E, so I is an interval
[α,β] with α < β. The values of f at t_s, s ≠ j,j+1, are not the end values of A. If I contains such a point t_s, then u(t_s) lies in the open interval
(μ,M)+ν. Each lap at t_s has length ≥ D, so u leaves [μ,M]+ν before the lap ends, or I has ended before that because J ends
at p or q. The second is impossible, as then p or q would be in I. So I contains at most one of the points t_s, and an end point of I that is not a or b
has u-value μ+ν or M+ν. This leaves three cases.

 (a) I contains no t_s. Then u maps I homeomorphically onto [μ,M]+ν.
 (b) I contains exactly one turning point t_s, inside. Then f(t_s) ∈ A and u(α) = u(β), equal to μ+ν (t_s is a max) or to M+ν (t_s is a min).
 (c) I contains the end a or b of the interval. Then its f-value is in A, u is monotone on I, and the other end point of I has u-value μ+ν or M+ν.

Conversely each t_s with s ≠ j,j+1 and f(t_s) ∈ A lies in exactly one such I.

*Splitting X(f).* Let Q = X(f) ∩ (P×P). For a component I ≠ {p},{q} of E let X_I be the set of points of X(f) with one coordinate in P and the other in I
(if I is left of p the coordinate in P is x, if I is right of q it is y). Let R be the set of points of X(f) with no coordinate in P. A
point of X(f) with exactly one coordinate in P has its other coordinate in E \ {p,q}. So X(f) is the disjoint union of Q, R and the
finitely many compact sets X_I. The same holds for f' with Q', X'_I and the same R.

*Q is one component of X(f) and is not a circle.* On P the lift u takes values in an interval of length D < 1, so Q = {(x,y) ∈ P² : x > y, u(x) = u(y)}. For
z ∈ [μ,M] let x_1(z) ≤ x_2(z) ≤ x_3(z) be the preimages in [p,t_j], [t_j,t_{j+1}], [t_{j+1},q]. They depend continuously on z. Q is the
union of {(x_2,x_1)(z) : z < M}, {(x_3,x_1)(z) : μ ≤ z ≤ M} and {(x_3,x_2)(z) : z > μ}. The first two meet only at z = μ, in the point (t_{j+1},p). The
last two meet only at z = M, in the point (q,t_j). So Q is an arc without its end points. Q is closed in X(f). It is also open: a
point of Q with a coordinate p or q is (t_{j+1},p) or (q,t_j), and since p and q are isolated in E no point of X(f) near it has a coordinate
outside P. So Q is a component of X(f). For f' we have Q' = ∅, because u' is injective on P with range of length < 1.

*The pieces X_I.* Write z for the coordinate in I and w for the coordinate in P. The points of X_I are the solutions of u(w) = u(z) − ν. Call a point
with w ∈ {p,q} a *port*. In the three cases:

 (a) z is a continuous function of w ∈ P. X_I is an arc from the port with w = p to the port with w = q. X'_I is an arc with the same two ports.
 (b) Let e = u(t_s) − ν ∈ (μ,M) and let t_s be a max. Then w runs over {w ∈ P : u(w) ≤ e} = [p,a_1] ∪ [b_1,b_2] with a_1 < t_j < b_1 < t_{j+1} < b_2,
 and z is one of two continuous functions of w (the two branches of u on I), which agree exactly when u(w) = e. Over [p,a_1] they agree only at a_1. This
 part is an arc between the two ports (p,α), (p,β) (coordinates in the order w,z). Over [b_1,b_2] they agree exactly at both ends. This part is a circle
 without ports. For f' the set {u' ≤ e} is one interval [p,a'], and X'_I is an arc between the same two ports. If t_s is a min, then
 {u ≥ e} = [a_1,a_2] ∪ [b_1,q] with t_j ∈ (a_1,a_2). The first part gives a circle and the second an arc between the ports (q,α), (q,β). X'_I is an
 arc between the same two ports.
 (c) Let e be the u-value at the end a or b, minus ν, and let the other end point of I have value μ+ν. Then z is one continuous function of
 w ∈ {u ≤ e} = [p,a_1] ∪ [b_1,b_2]. Over [p,a_1] we get an arc from the port with w = p to a boundary point of X(f). Over [b_1,b_2] we get an arc with both ends
 boundary points of X(f). X'_I is an arc from the same port to a boundary point. The case M+ν is the same with q in place of p.

*Comparison.* Remove from X(f) the component Q, the circle in every X_I of type (b), and the second arc in every X_I of type (c). All these are
unions of components (circles and arcs without ports, compact and at positive distance from R and from the rest of their X_I). What remains is R together with one
arc in every X_I. X(f') is R together with one arc X'_I for each I, with the same ports and with boundary points in the same places. The ports are
the only points of these arcs in the closure of R. So the identity on R extends to a homeomorphism from what remains of X(f) onto X(f'). The removed
circles are in bijection with the t_s, 1 ≤ s ≤ N−1, s ≠ j,j+1, with f(t_s) ∈ A. The other removed components are not circles. ∎

**Lemma 4 (contraction of an end lap).** Let f have N ≥ 2 laps, let the first lap [t_0,t_1] have length D < 1, and suppose every lap has length
at least D. Let f' be the restriction of f to [t_1,t_N]. It is a zigzag with N−1 laps, and

c(f) = c(f') + #{ s : 2 ≤ s ≤ N−1, t_s of the type opposite to t_1, f(t_s) ∈ A }.

The same holds for the last lap, with t_1 replaced by t_{N−1}, 1 ≤ s ≤ N−2, and f' the restriction to [t_0,t_{N−1}].

*Proof.* By reversal it is enough to treat the first lap. Let t_1 be a min (otherwise use −f). Put M = u(t_0), μ = u(t_1) = M−D. As before there is
q ∈ (t_1,t_2) with u(q) = M. Clearly X(f') = X(f) ∩ {y ≥ t_1}. A circle component of X(f') has no point with y = t_1. It is a circle in X(f)
without boundary points of X(f), so it is a component of X(f). Hence c(f) − c(f') is the number of circle components of X(f) that contain a point with
y ≤ t_1. (A circle component of X(f) inside {y > t_1} is one of X(f').)

Let (x,y) be a point of X(f) with y ≤ t_1. Put P = [t_0,q]. Then f(x) = f(y) ∈ Ā.
If x ∈ P, the point is in Q = X(f) ∩ P². On P the lift goes down from M to μ and up to M. So Q consists of the points (x_2(z),x_1(z)), μ < z ≤ M, with
x_1 ∈ [t_0,t_1), x_2 ∈ (t_1,q]. This is a half open arc that starts at the boundary point (q,t_0). So its component is not a circle.
If x > q, let E = {x ∈ [q,t_N] : f(x) ∈ Ā}. As in Lemma 3, {q} is a component of E, and the component I = [α,β] of E with x ∈ I is of
type (a), (b) or (c) (now only the end t_N can occur in (c)). Let X_I be the set of points of X(f) with first coordinate in I and y ∈ P.

 (a) X_I is an arc, a graph over y ∈ P. It contains a boundary point with y = t_0. So its component is not a circle.
 (b) with t_s a max, e = u(t_s) − ν: here {y ∈ P : u(y) ≤ e} is an interval [b_1,b_2] with b_1 < t_1 < b_2, and X_I is a circle, as in Lemma 3. It contains
 points with y = t_1.
 (b) with t_s a min: {y ∈ P : u(y) ≥ e} = [t_0,a_1] ∪ [b_1,q] with a_1 < t_1 < b_1. Our point is over [t_0,a_1]. This part of X_I is an arc and contains
 boundary points with y = t_0. So its component is not a circle.
 (c) x is a continuous function of y on {u ≤ e} = [b_1,b_2] or on {u ≥ e} = [t_0,a_1] ∪ [b_1,q]. The part that contains our point is an arc with a
 boundary point x = t_N. So its component is not a circle.

So the circles to count are in bijection with the turning points t_s, s ≥ 2, that are maxima with f(t_s) ∈ A. ∎

**Lemma 5 (shortening).** Let f have N laps, all of length greater than 1. Let f° be a zigzag with lift u° and the same N, such that
u°(t_s) = u(t_s) − 1/2 if t_s is the upper end of its laps, and u°(t_s) = u(t_s) + 1/2 if it is the lower end (this includes s = 0 and s = N). So each lap gets
shorter by 1. Then c(f) = c(f°) + (number of pairs of inner turning points of opposite type). If N = 2k+1 this number is k².

*Proof.* f° is a zigzag, since its values at the t_s are f(t_s) + 1/2. We cut X(f) along the lines x = t_s and y = t_s. For j ≤ i let C_{ij} be the set of
(x,y), y < x, x in lap i, y in lap j (lap i is [t_i,t_{i+1}]). Use the coordinates α = u(x) ∈ [μ_i,M_i] and β = u(y) ∈ [μ_j,M_j]. Then X(f) ∩ C_{ij} is the union of
the segments α − β = ν, ν an integer, with α from max(μ_i, μ_j+ν) to min(M_i, M_j+ν).

*Corners.* A corner of the rectangle is a point (t_s,t_{s'}). If s ≠ s' it is not on an integer level. If s = s' it is on level 0 and is
not in X(f), since x > y there. This happens only for the corner (t_i,t_i) of C_{i,i−1}, where α and β are both maximal or both minimal, and for two corners of the diagonal cells.
In particular the levels M_i − μ_j and μ_i − M_j of the two *extreme corners* are not integers if i ≠ j.

*Segments for i ≠ j.* A segment of level ν has α-length
min(M_i−μ_i, M_j−μ_j, M_i−μ_j−ν, M_j−μ_i+ν). (1)
It is present (nondegenerate) if and only if this is positive. For f° the numbers μ go up by 1/2 and the numbers M go down by 1/2. So every number in (1) goes down by 1.
The segment of level ν is present for f° if and only if (1) is greater than 1. The first two numbers are greater than 1. The last two are not integers. So the
segments present for f and not for f° are exactly the one with the greatest level below M_i−μ_j (*top* segment) and the one with the smallest
level above μ_i−M_j (*bottom* segment). They are different, because the interval (μ_i−M_j, M_i−μ_j) has length greater than 2 and so contains at least two integers.
The lower end of a segment is on the side α = μ_i or on the side β = μ_j, according to which of μ_i, μ_j+ν is greater. The upper end is on α = M_i or
β = M_j, according to which of M_i, M_j+ν is smaller. The same comparisons hold for f°. So a segment present for both has its ends on the same sides. (Equality means that the
end is the corner (t_i,t_i), for both maps.)

*Segments in a diagonal cell.* Let i = j and let lap i be increasing with length ℓ > 1. C_ii is α > β, and the levels are ν = 1,2,…,⌊ℓ⌋. The segment has
α from μ_i+ν to M_i, β from μ_i to M_i−ν, and length ℓ−ν. For f° the levels are 1,…,⌊ℓ⌋−1. So exactly the segment ν = ⌊ℓ⌋ is lost. It cuts off the corner
(t_{i+1},t_i), and it joins the sides α = M_i and β = μ_i. If lap i is decreasing the same holds with levels −1,…,−⌊ℓ⌋, the corner (t_{i+1},t_i), and
the sides α = μ_i, β = M_i. All other segments keep the sides of their ends.

*Gluing.* On a side {x = t_s, y ∈ lap j} the level ν has at most one point, β = u(t_s) − ν. So the end of a segment is determined by its side and its
level. Two segments of neighbouring cells share an end if and only if they have the same level and end on the common side. An end which is on a side with x = t_s,
0 < s < N, is shared by the segments of the two cells at this side, because this point of X(f) is not a corner and lies in both closed cells. The same is true for
y = t_s. The same rules hold for f°. So X(f°) is obtained from X(f) by deleting segments and keeping the gluing of the others. (The shared ends of the others
are shared for both maps.)

*The deleted segments form full components.* A deleted segment belongs to exactly one extreme corner (t_s,t_{s'}), s > s'. The points t_s and t_{s'} are of opposite
kind (upper and lower end of their laps). For a top segment in C_{ij} the third number in (1) is less than 1 and is the smallest, so its ends are on α = M_i and on
β = μ_j, that is on x = t_s and on y = t_{s'}. For a bottom segment the ends are on α = μ_i and β = M_j, again x = t_s and y = t_{s'}. The cells around
the corner (t_s,t_{s'}) in y < x are C_{ij} with i ∈ {s−1,s}, j ∈ {s'−1,s'}, as far as these laps exist. They all satisfy j ≤ i, since s' ≤ s−1. For all of them
the deleted segment at this corner has the same level (the integer next to u(t_s) − u(t_{s'}) on the side of 0 for a diagonal cell, below it for a top
segment, above it for a bottom segment, which is the same integer). If t_s and t_{s'} are both inner turning points, the four segments are glued in a cycle, and
they form a circle. If t_s = t_N or t_{s'} = t_0, at most two cells exist and the segments form an arc with ends on x = t_N or y = t_0. In both cases the
deleted segments at the corner form one full component of X(f), and different corners give different components. So
c(f) − c(f°) is the number of pairs s > s' of inner turning points of opposite type. For N = 2k+1 there are 2k inner turning points, k of each type,
so the number is k². ∎

## 3. The map sin(mx)/sin(nx)

Let v(x) = sin(mx)/sin(nx) on [0,π], with values in R ∪ {∞}, v(0) = m/n and v(π) = −m/n (the limits, since (−1)^{m+n} = −1). Identify R ∪ {∞} with S by the increasing
odd homeomorphism θ(v) = arctan(v)/π mod 1, θ(0) = 0, θ(∞) = 1/2. Put f = θ∘v. Since (−1)^{m+n} = −1,
v(π−x) = −v(x). (2)

**Lemma 6.** If f is a zigzag, then every component of the zero set of φ that lies in T is a simple closed curve, and I(m,n) = c(f).

*Proof.* sin(mx) and sin(nx) have no common zero in (0,π), because gcd(m,n) = 1. For (x,y) ∈ T the equation φ = 0 says that the nonzero vectors
(sin mx, sin nx) and (sin my, sin ny) are parallel, that is f(x) = f(y). So the zero set in T is X(f) without its boundary points. φ is zero on
the boundary ∂T of the triangle. By the cell description in the proof of Lemma 5 (which for this purpose needs no condition on the length of laps) X(f) is a finite union of
segments, so it has finitely many components. By Lemma 1 a component of X(f) is a circle, or it is an arc. An arc component either contains a boundary point (y = 0 or x = π) or has an
end that converges to a point (t_s,t_s) of the diagonal. In both cases its closure meets ∂T, so in the closed triangle it is connected to ∂T. A circle
component has no point on ∂T. It is compact and open in X(f), so it is a component of the full zero set. So the components in T are exactly the circle components of X(f). ∎

Let W(x) = m cos(mx) sin(nx) − n sin(mx) cos(nx). Then v' = W/sin²(nx), W' = −(m²−n²) sin(mx) sin(nx), and the angle of the vector (sin nx, sin mx) has derivative
W/(sin²mx + sin²nx) in (0,π). So f moves up (in the direction of increasing v) where W > 0 and down where W < 0, also at the poles of v.
Let I_i = [iπ/m,(i+1)π/m], 0 ≤ i ≤ m−1. The poles of v are jπ/n, 1 ≤ j ≤ n−1. None is an end point of an I_i, and each I_i contains at most one, since 1/m < 1/n.

**Lemma 7.** (i) W < 0 on (0,π/m] and on [π−π/m,π). I_0 and I_{m−1} contain no pole. (ii) If I_i, 1 ≤ i ≤ m−2, contains a pole, W has no zero in I_i. (iii) If I_i, 1 ≤ i ≤ m−2,
contains no pole, then W has exactly one zero in I_i. It is in the interior, and W changes sign there. v is zero at both ends of I_i. The zero of W is a local max of v if v > 0 inside I_i
and a local min if v < 0 inside I_i.

*Proof.* (i) No pole is in I_0 as π/n > π/m. W(0) = 0 and W' < 0 on (0,π/m). By (2) v'(π−x) = v'(x), so W(π−x) = W(x), which gives the other interval.
At x = iπ/m, 1 ≤ i ≤ m−1, W = m(−1)^i sin(nx). Inside I_i the sign of sin(mx) is (−1)^i.
(iii) sin(nx) has one sign ε on I_i. W has the signs (−1)^i ε and (−1)^{i+1} ε at the two ends, and W' has constant sign inside. So W is strictly monotone with exactly one zero. The
rest is clear.
(ii) Let the pole be x_0, and let ε be the sign of sin(nx) left of x_0 in I_i. At the left end W has the sign η = (−1)^i ε. At the right end it has the sign (−1)^{i+1}(−ε) = η. At x_0,
W = −n sin(mx_0) cos(nx_0) has the sign −(−1)^i(−ε) = η, because sin(nx) goes from sign ε to −ε at x_0, so cos(nx_0) has sign −ε. W' has constant sign on each side of x_0. So W is monotone
between two values of sign η on each side, and it has no zero. ∎

**Lemma 8 (heights).** For each i let ρ_i be the residue of n(2i+1) mod 2m in (−m,m]. Then ρ_i ≠ m, and ρ_0 = n, ρ_{m−1} = −n. Interval I_i contains a pole if and only if |ρ_i| < n. For
1 ≤ i ≤ m−2 without a pole, n < |ρ_i| < m. Let x_i be the zero of W in I_i. Then 1 < |v(x_i)| < m/n, and |v(x_i)| = H(|ρ_i|) for a strictly decreasing function H on the integers d ≡ n (mod 2) with
n < d < m. Set H(n) = m/n. Then H is still strictly decreasing.

*Proof.* n(2i+1) ≡ n (mod 2) and 2m is even, so ρ_i ≡ n, and ρ_i ≠ m since m+n is odd. The centre of I_i is c_i = (2i+1)π/(2m), and n c_i/π = j + ρ_i/(2m) for an integer j. As |ρ_i|/(2m) < 1/2, the nearest point
of Zπ/n to c_i is jπ/n, at distance (π/n)|ρ_i|/(2m). This is less than half of the length of I_i if and only if |ρ_i| < n. It is equal to it if and only if an end point of I_i is in Zπ/n, which happens only
for i = 0 and i = m−1. Points 0 and π are not in I_i for 1 ≤ i ≤ m−2. This gives the statements on poles.

At x_i neither cosine is zero. If cos(nx_i) = 0, then W = 0 gives cos(mx_i) sin(nx_i) = 0, so cos(mx_i) = 0. Then x_i = (2a+1)π/(2n) = (2b+1)π/(2m), so m(2a+1) = n(2b+1). By coprimality m divides 2b+1
and n divides 2a+1, so m and n are both odd, a contradiction. If cos(mx_i) = 0, then sin(mx_i) cos(nx_i) = 0, so cos(nx_i) = 0 and we are in the first case. So W = 0 means
tan(mx_i)/m = tan(nx_i)/n. Call this number t. It is not 0, since sin(nx_i) ≠ 0. From sin² = tan²/(1+tan²),

v(x_i)² = (m²/n²)(1+n²t²)/(1+m²t²). (3)

This is strictly decreasing in |t|, with limits m²/n² at 0 and 1 at ∞. So 1 < |v(x_i)| < m/n, and |v(x_i)| is a strictly decreasing function of |tan(nx_i)|.

By (2) and ρ_{m−1−i} ≡ −ρ_i we may take ρ = ρ_i > 0. (The reflection keeps |v(x_i)| and |tan(nx_i)|.) So n < ρ < m. Write x = jπ/n + s. The left end of I_i is s = s_0 = π(ρ−n)/(2mn) > 0. For s ∈ (0,π/(2n)) let
A(s) = ms − arctan((m/n) tan(ns)). With τ = tan²(ns) we get A'(s) = m − m(1+τ)/(1+(m/n)²τ) > 0. So A increases strictly, from the limit 0 at s = 0 to the limit
mπ/(2n) − π/2 = π(m−n)/(2n) at s = π/(2n). Since 0 < m s_0 = π(ρ−n)/(2n) < π(m−n)/(2n), there is exactly one s = s(ρ) ∈ (0,π/(2n)) with A(s) = m s_0, and s(ρ) is strictly increasing in ρ. For this s we have
m(s−s_0) = arctan((m/n)tan(ns)) ∈ (0,π/2). So the point x = jπ/n + s is in I_i. At the left end of I_i mx is a multiple of π, so tan(mx) = tan(m(s−s_0)) = (m/n) tan(ns) = (m/n) tan(nx), that is W(x) = 0. By
Lemma 7 this x is x_i. So |tan(nx_i)| = tan(n s(ρ)) is strictly increasing in ρ, and |v(x_i)| is strictly decreasing in ρ. ∎

**Lemma 9 (rotation code).** Let r = m−n. The points t_0 = 0, t_r = π and the zeros t_1 < … < t_{r−1} of W make f a zigzag with r laps. For 0 < s < r let τ_s be the residue of −r+2ns mod 2r in (−r,r),
and let τ_0 = −r, τ_r = r. Then for 0 ≤ s ≤ r

- θ(v(t_s)) = (−1)^s η(|τ_s|) mod 1, for a strictly increasing function η from the odd integers in [1,r] to (1/4,1/2),
- the lap [t_s,t_{s+1}] goes down if s is even and up if s is odd, and it contains p_s = (2n+τ_s−τ_{s+1})/(2r) poles,
- its length is p_s + η(|τ_s|) + η(|τ_{s+1}|).

The numbers τ_1,…,τ_{r−1} are the r−1 odd integers in (−r,r), each once. Also τ_{r−s} = −τ_s. So each of the 2(r+1)/2 = r+1 pairs (sign, odd integer in [1,r]) occurs exactly once as ((−1)^s, |τ_s|), 0 ≤ s ≤ r.

*Proof.* First the numbers. r is odd and gcd(n,r) = 1. So −r+2ns is odd, and for 0 ≤ s < r these numbers are distinct mod 2r. They are the r odd classes mod 2r, and s = 0 gives the class of r. So for 0 < s < r the
τ_s run once through the odd integers in (−r,r). −r+2n(r−s) ≡ −(−r+2ns) mod 2r gives τ_{r−s} = −τ_s. As r is odd, s and r−s have different parity. So for each odd a in [1,r] the value |τ_s| = a occurs once with an even s and once with an odd s
(for a = r these are s = 0 and s = r).

Now the turning points. Put σ_i = ρ_i − m if ρ_i > 0 and σ_i = ρ_i + m if ρ_i ≤ 0. So σ_i ≡ n(2i+1) − m ≡ −r − 2ri (mod 2m), since 2n ≡ −2r. We have |σ_i| = m − |ρ_i|, so |ρ_i| ≥ n if and only if |σ_i| ≤ r. By Lemma 8, I_i is one of I_0,
I_{m−1} or contains a zero of W exactly when Y_i = −r−2ri has a residue mod 2m in [−r,r], and that residue is σ_i. Here Y_0 = −r, and for i ≥ 1 the residue −r does not occur, since ρ_i = n only for i = 0 (the ρ_i are distinct,
because m | n(i−i') forces i = i'). The Y_i go down in steps of 2r, which is the length of the half open window (−r,r]. So for each s ≥ 1 there is exactly one i = i_s > 0 with
Y_i ∈ (−r−2ms, r−2ms]. Since Y_{m−1} = r−2mr, the indices i ≤ m−1 correspond to s = 1,…,r, with i_r = m−1. Put i_0 = 0. For s ≥ 1 the residue is Y_{i_s} + 2ms ≡ −r+2ms ≡ −r+2ns (mod 2r), it is in (−r,r], and it is r for s = r. For
0 < s < r it is not r, because −r+2ns is not ≡ r. So the residue is τ_s. This also holds for s = 0. Hence there are r−1 zeros of W, t_s is in I_{i_s}, and from Y_{i_s} = τ_s − 2ms we get
i_{s+1} − i_s = (2m + τ_s − τ_{s+1})/(2r). Each of the i_{s+1}−i_s−1 intervals between contains exactly one pole, and I_{i_s}, I_{i_{s+1}} contain none. So p_s = (2m+τ_s−τ_{s+1})/(2r) − 1, which is the stated number.

By Lemma 7 W changes sign exactly at t_1,…,t_{r−1} and W < 0 near 0. So f goes down on lap 0, and the direction alternates. t_s is a min for odd s and a max for even s, 0 < s < r. By Lemma 7 (iii) v(t_s) has the sign (−1)^s. This is
also true for s = 0 and s = r, as v(0) = m/n, v(π) = −m/n. By Lemma 8 |v(t_s)| = H(|ρ_{i_s}|) = H(m−|τ_s|), and this is strictly increasing in |τ_s|, with values in (1,m/n]. Put η(a) = θ(H(m−a)) ∈ (1/4,1/2). By the first part the r+1 values at the t_s are
distinct. So f is a zigzag.
Lap s goes monotonically from (−1)^s η(|τ_s|) to −(−1)^s η(|τ_{s+1}|) and passes 1/2 (a pole of v) p_s times. Say s is even, so it goes down from η(|τ_s|) ∈ (0,1/2) and ends at a lift of −η(|τ_{s+1}|) ∈ (−1/2,0). A path that goes down from η(|τ_s|) to −η(|τ_{s+1}|) − q, q ≥ 0
an integer, passes the points −1/2, −3/2, …, exactly q of them. So q = p_s, and the length is as stated. The case of odd s is the same. ∎

## 4. Proof of Theorem A

**The model Z(r,n).** Let r ≥ 1 be odd, n ≥ 1, gcd(r,n) = 1. Define τ_s and p_s by the formulas of Lemma 9. The p_s are integers, since τ_{s+1} ≡ τ_s+2n (mod 2r), and p_s > −1, since τ_s − τ_{s+1} ≥ −2r. So p_s ≥ 0.
Let Z(r,n) be a zigzag with r laps, first lap down, values (−1)^s η(|τ_s|) and lap lengths p_s + η(|τ_s|) + η(|τ_{s+1}|), where η is any strictly increasing function from the odd integers in [1,r] to (0,1/2). The values are distinct, by the first part
of the proof of Lemma 9, which uses only r odd and gcd(n,r) = 1. For any two choices of η there is an increasing odd homeomorphism of S that fixes 0 and 1/2 and carries one set of values to the other. Lap s passes 1/2 exactly p_s times and passes 0 exactly p_s+1 times
for both choices. This homeomorphism therefore carries laps to laps of the same direction and length, and Lemma 2 shows that Λ(r,n) := c(Z(r,n)) does not depend on η. By Lemmas 6 and 9, I(m,n) = Λ(m−n,n).

From now on take η(a) = 1/4 + a/(8r). So η + η' ∈ (1/2,3/4], and a lap with p_s = 0 has length less than 1. A lap with p_s ≥ 1 has length greater than 1.

We also use the *wrap number*: define integers e_s by −r+2ns = τ_s + 2r e_s. Then e_0 = 0 and
p_s = e_{s+1} − e_s. (4)

**(S0).** If r = 1 there is one lap and u is strictly monotone. Each component of X(f) is a graph x = u^{−1}(u(y)+ν) over an interval of values y. So there is no circle and Λ(1,n) = 0. For n = 1 and r ≥ 3, (S2) below gives Λ(r,1) = Λ(r−2,1). So
Λ(r,1) = Λ(1,1) = 0.

**(S1).** Let 3 ≤ r < n. Then 2n + τ_s − τ_{s+1} ≥ 2n − 2r > 0, so all p_s ≥ 1, and all laps are longer than 1. For n−r in place of n the residues τ_s are the same and all p_s are smaller by 1. Shorten all laps by 1 (Lemma 5). The values become f(t_s) + 1/2, the directions are the
same, and the lap lengths are p_s − 1 + η + η'. Rotating S by 1/2 gives exactly the data of Z(r,n−r). By Lemma 2, Λ(r,n) = Λ(r,n−r) + k², k = (r−1)/2.

**(S2).** Let r > 2n. Since τ_s + 2n < 3r, p_s is 0 or 1, and p_s = 0 if and only if τ_{s+1} = τ_s + 2n.

*Shortest laps.* Call lap s *low* if −2n < τ_s < 0. The τ_s run through the odd numbers, so there are n low laps. s = 0 is not low, as τ_0 = −r < −2n. For a low lap 0 < τ_s+2n < 2n < r, so τ_{s+1} = τ_s+2n and s+1 < r. The low laps are inner laps, and they are pairwise disjoint as
τ_{s+1} > 0. Each has length D = 1/2 + (|τ_s|+|τ_{s+1}|)/(8r) = 1/2 + 2n/(8r) < 1. Every other lap has length at least D: if p_s = 1 it is longer than 1. If p_s = 0 and lap s is not low, then τ_s ≥ 0 or τ_s ≤ −2n, so τ_s and τ_{s+1} = τ_s+2n are both ≥ 0 or both ≤ 0, and the greater of
|τ_s|, |τ_{s+1}| is at least 2n.

*Arcs.* A low lap has one end with positive value η(a) and one with negative value −η(2n−a), a odd, 0 < a < 2n. Its open arc is (−η(2n−a),η(a)), because p_s = 0. Different low laps have different a, by Lemma 9. If a < a' belong to two low laps, then η(a') is not in the arc of a, while −η(2n−a') is, since 2n−a' < 2n−a. In
the same way −η(2n−a) is not in the arc of a', while η(a) is. So exactly one of the two turning points of either lap has its value in the arc of the other. All other inner turning points have |τ| > 2n, so their values are not in any of these arcs.

*Cancellation.* Cancel the n low laps one after the other with Lemma 3. The hypotheses hold at each stage, since all laps keep length at least D and the other low laps stay laps. When a low lap is cancelled, each low lap still present contributes exactly 1, and nothing else contributes. The total loss is
(n−1)+(n−2)+…+0 = n(n−1)/2. Let f_1 be the zigzag that is left. It has r' = r−2n laps, and its ends and turning points are the t_s with |τ_s| > 2n.

*Identification of f_1 with Z(r',n).* Consider the sequence V_s = −r+2ns on the real line and the *bands* (−2n,2n)+2rZ, of length 4n. V_s is odd, so it is never an end point or the centre of a band. As the step is 2n, the sequence visits each half (length 2n) of each band that it crosses exactly once.
It starts at V_0 = −r and ends at V_r = r+2r(n−1), outside the bands. So each band crossed takes exactly two consecutive members of the sequence, and these are the two ends of a low lap. Contract each band to a point: for V outside the bands, V = τ+2re with |τ| ≤ r and |τ| > 2n, put V' = τ'+2r'e with
τ' = τ − 2n if τ > 0 and τ' = τ + 2n if τ < 0. (For |τ| = r the two ways to write V give the same V'.) Then V' is V minus 4n times the number of bands between the start and V, up to a constant. If between two consecutive remaining members of the sequence j bands are crossed, V grows by 2n(1+2j), so V' grows by
2n(1+2j) − 4nj = 2n. The first value is V'_0 = −r+2n = −r'. So the remaining members, numbered s' = 0,…,r', have V'_{s'} = −r'+2ns'. Hence their numbers τ' are the τ-numbers of Z(r',n), and their wrap numbers are the old wrap numbers e.

Turning points were removed in neighbouring pairs, so the parity of the index, and with it the sign of the value and the direction of the laps, is the one of Z(r',n). The value at s' is (−1)^{s'} η(|τ'|+2n), and a → η(a+2n) is strictly increasing on the odd integers in [1,r']. By Lemma 3 the length
of a new lap that replaces laps s,…,s+2j is the alternating sum of the old lengths. The low laps in it have p = 0 and enter with the sign minus. The inner values η cancel in pairs. So the length is η(|τ_s|) + η(|τ_{s+2j+1}|) + Σ p, the sum over all laps s,…,s+2j. By (4) Σ p is the difference of the
wrap numbers e, so it is the number p' of Z(r',n). So f_1 has the data of Z(r',n), and Λ(r,n) = Λ(r−2n,n) + n(n−1)/2.

**(S3).** Let n < r < 2n, g = r−n, c = 2n−r. Then g ≥ 1, c ≥ 1 is odd, r = c+2g, and gcd(c,g) = gcd(n,r−n) = 1. Again p_s ∈ {0,1}. p_s = 0 means τ_{s+1} = τ_s+2n, which is the case if and only if τ_s+2n ≤ r, that is −r ≤ τ_s ≤ −c. (If τ_s = −c then τ_s+2n = r. This is s = r−1, since then −r+2n(s+1) ≡ r.) Then
c ≤ τ_{s+1} ≤ r, and |τ_s| + |τ_{s+1}| = 2n. So all laps with p_s = 0 have the same length D = 1/2 + 2n/(8r) < 1, and all others are longer than 1. As τ_1 = −r+2n = c and τ_{r−1} = −c, the first and the last lap are among them. They are different laps, and t_1, t_{r−1} are inner turning points, since r ≥ 3.

*Inner laps with p_s = 0.* These are the g−1 laps with −r < τ_s < −c, τ_s odd. Then c < τ_{s+1} < r, so they are pairwise disjoint and do not contain t_0, t_1, t_{r−1}, t_r. Their arcs are (−η(2n−a),η(a)), a odd in (c,r), with different a. As in (S2), exactly one turning point of each has its value in the arc of any other. The other inner turning
points have |τ| ≤ c. There are c+1 of them, one of each sign for every odd integer in [1,c]. Since η(|τ|) ≤ η(c) < η(a) and < η(2n−a), their values are in all these arcs. Cancel the g−1 laps one after the other with Lemma 3. The total loss is (g−1)(g−2)/2 + (g−1)(c+1).
What is left is a zigzag with c+2 laps, all of length at least D. Its first lap [t_0,t_1] and its last lap [t_{r−1},t_r] are unchanged.

*First and last lap.* t_1 is a min with value −η(c), and the arc of the first lap is (−η(c),η(r)). By Lemma 4 contracting it loses one loop for each maximum among the c+1 inner turning points with value in this arc. All (c+1)/2 = k'+1 maxima have values η(|τ|) ≤ η(c) < η(r). So the loss is k'+1. Now t_1 is an end.
There are c+1 ≥ 2 laps left, and the last one still has length D. t_{r−1} is a max with value η(c), and the arc of the last lap is (−η(r),η(c)). By Lemma 4 the loss is the number of minima among the inner turning points with values in this arc. The inner minima are now those with |τ| < c, since the one with |τ| = c is t_1. There are k' of
them, and all are in the arc. The loss is k'. Together the two contractions lose 2k'+1 = c loops. Let f_2 be the zigzag that is left. It has c laps, the ends t_1, t_{r−1}, and the turning points with |τ| < c.

*Identification.* Put ω_s = −τ_s, 1 ≤ s ≤ r−1. Then ω_1 = −c, ω_{r−1} = c and ω_{s+1} ≡ ω_s − 2n ≡ ω_s + 2g (mod 2r). Consider the real sequence U_s = −c+2g(s−1) ≡ ω_s (mod 2r), 1 ≤ s ≤ r−1. Its *bands* are (c,2r−c)+2rZ, of length 2r−2c = 4g and with centres r+2rZ. U_s is odd. For 1 ≤ s ≤ r−1, U_s is not ≡ r, since |τ_s| < r. The first half
of the first band is (c,c+2g), and c, c+2g = r and 2r−c are odd. So here we argue as follows. For 1 ≤ s < r−1 we have ω_s ≠ c, since τ_s = −c only for s = r−1. In the same way ω_s = −c only for s = 1. Let U_s ≤ c < U_{s+1} up to a multiple of 2r. By the last remarks U_s < c, so U_{s+1} is in the open first half of the band, U_{s+2} is
in the open second half (r, 2r−c), and U_{s+3} ∈ (2r−c, 2r−c+2g) is outside this band. (It may be in the next one if c < g. Then it is in its first half, because U_{s+2} is below that band. If it is not, it is in the interval of length 2c between the bands.) So each band crossed takes exactly two consecutive members U_{s+1}, U_{s+2}. The start −c and
the final value ≡ c are outside the open bands. The step from the first to the second half passes ≡ r, that is, τ goes from (−r,−c) to (c,r). So it is one of the g−1 cancelled laps, with p = 0. All other laps from t_1 to t_{r−1} have p = 1.

Contract each band to a point. For U = ω+2re outside the bands, |ω| ≤ c, put U' = ω+2ce. If j bands are crossed between two consecutive remaining members, U grows by 2g(1+2j) and U' grows by 2g(1+2j) − 4gj = 2g. So the remaining members, numbered s' = 0,…,c, have U'_{s'} = −c+2gs'. Hence their ω are the τ-numbers of Z(c,g), and by
(4), applied to Z(c,g), j is the number p'_{s'} of Z(c,g), because e grows by j. The lap of f_2 from s' to s'+1 replaces 1+2j laps, of which j were cancelled (p = 0) and 1+j were kept (p = 1). As in (S2) its length is 1 + j + η(|ω|) + η(|ω'|), where ω, ω' belong to its two ends. So all laps of f_2 are longer than 1. The
turning point t_1 is a min, so the signs of f_2 are −(−1)^{s'}, and the first lap goes up.
By Lemma 5 we may shorten all laps of f_2 by 1, with the loss k'², as c = 2k'+1. The new values are the old ones plus 1/2, and the new lengths are j + η(|ω|) + η(|ω'|). Rotate S by 1/2 and then apply the reflection z → −z. This gives a zigzag with values (−1)^{s'} η(|ω_{s'}|), first lap down, and lap lengths p'_{s'} + η + η'. These are the data of Z(c,g). By
Lemma 2 its loop number is Λ(c,g). Adding the losses gives (S3). ∎ (Theorem A)

In the text of (S3) the statement "U_{s+3} may be in the next band" needs that a step cannot jump over the first half of a band. This is so because the first half (c,r) has length 2g, equal to the step, and U_s ≢ c except at the end.

## 5. From Theorem A to the recursion

**Proposition.** For all n ≥ 1, k ≥ 0, l ≥ 0 with gcd(n,2k+1) = 1, F(n,k,l) = Λ(2k+1,n) + l(n−1)k.

*Proof.* Put r = 2k+1. Induction on n+k. If n = 1 or k = 0 both sides are 0, by (S0). Let n ≥ 2 and k ≥ 1. Then r ≥ 3, r ≠ n by coprimality, and r ≠ 2n as r is odd.

*r < n.* Let q = ⌊n/r⌋ and n' = n mod r. n' ≥ 1 by coprimality. Applying (S1) q times gives Λ(r,n) = Λ(r,n') + qk² (each time the second argument is still greater than r). By induction
F(n,k,l) = q(lk+(2l+1)k²) + Λ(r,n') + l(n'−1)k = Λ(r,n) + l[qk + 2qk² + (n'−1)k] = Λ(r,n) + l[qr + n'−1]k = Λ(r,n) + l(n−1)k.

*r > 2n.* This means k ≥ n. Let q = ⌊k/n⌋ and k_1 = k mod n. r−2nj = 2(k−nj)+1 is greater than 2n if and only if k−nj ≥ n. So (S2) can be applied exactly q times, and Λ(r,n) = Λ(2k_1+1,n) + qn(n−1)/2. By induction
F(n,k,l) = q(2l+1)n(n−1)/2 + Λ(2k_1+1,n) + l(n−1)k_1 = Λ(r,n) + l(n−1)(qn+k_1) = Λ(r,n) + l(n−1)k.

*n < r < 2n.* Let g = r−n = 2k+1−n and k' = n−k−1. So c = 2n−r = 2k'+1 and g−1 = 2k−n. By induction (g+k' = k < n+k) F(g,k',l+1) = Λ(c,g) + (l+1)(g−1)k'. So
F(n,k,l) = l[2k²+n²−n−2nk+k + (g−1)k'] + (2k²+n²−n−2nk+2k)/2 + (g−1)k' + Λ(c,g).
Here (g−1)k' = (2k−n)(n−k−1) = 3nk − 2k² − 2k − n² + n. So the bracket is nk − k = (n−1)k. The part without l is
(2k²+n²−n−2nk+2k)/2 + 3nk−2k²−2k−n²+n = −k² + 2nk − n²/2 − k + n/2. (5)
The loss in (S3) is, with c+1 = 2(n−k) and c = 2n−2k−1,
(2k−n)(2k−n−1)/2 + 2(2k−n)(n−k) + (2n−2k−1) + (n−k−1)².
The four terms are 2k²−2nk+n²/2−k+n/2, then 6nk−4k²−2n², then 2n−2k−1, then n²+k²−2nk−2n+2k+1. Their sum is −k² + 2nk − n²/2 − k + n/2, which is (5). So F(n,k,l) = Λ(r,n) + l(n−1)k. ∎

**Proof of the Main Theorem.** For allowed (m,n) put r = m−n, which is odd, and k = (r−1)/2. gcd(n,r) = gcd(n,m) = 1. By Lemmas 6 and 9, all components of the zero set in T are simple closed curves and I(m,n) = Λ(r,n). By the Proposition with l = 0 this is F(n,k,0). ∎

## 6. Remarks

1. The parameter l only records the linear term l(n−1)k. So the recursion is the Euclid type algorithm (S1), (S2), (S3) for the pair (m−n,n).
2. Example. (m,n) = (9,4): r = 5, k = 2, g = 1, c = 3, k' = 1. (S3) gives Λ(5,4) = Λ(3,1) + 0 + 0 + 3 + 1 = 4.
3. Lemmas 3, 4 and 5 hold for all zigzags, not only for sin(mx)/sin(nx).
4. The number ν of nodal domains is not treated here. arXiv:1110.1521 relates it to I(m,n) in its Eqs. (2.1) and (2.2).
5. That the zero set has no crossing in T is Lemma 1 of arXiv:1110.1521. It is proved again here (Lemmas 1 and 9).
E
cd /WORK; grep -n ';' out/proof.md | head; wc out/proof.md

description:
Write the full proof
````

### TOOL RESULT  2026-12-25T08:10:51

````
367  8678 42062 out/proof.md
````

### TOOL CALL Bash  2026-12-25T08:12:41

````
command:
cd /WORK; cat > /tmp/ed2_pc11713.py <<'E'
import sys,re
p=sys.argv[1]; s=open(p).read()
def cut(a,b,new):
    global s
    assert s.count(a)==1,a; i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
cut("For all of them\nthe deleted segment at this corner","If t_s and t_{s'} are both inner","""For all of them
the deleted segment at this corner has the same level. If t_s is an upper end, it is the greatest integer below u(t_s) − u(t_{s'}). If t_s is a lower end, it is the smallest
integer above u(t_s) − u(t_{s'}). """)
cut("Its *bands* are (c,2r−c)+2rZ","Contract each band to a point. For U =","""Its *bands* are
(c,2r−c)+2rZ, of length 2r−2c = 4g. The centre of the band (c,2r−c) is r, and r = c+2g. So each half of a band has length 2g, equal to the step. For 1 ≤ s ≤ r−1 the number U_s is not ≡ r, since |τ_s| < r. It is ≡ c only for s = r−1, and ≡ −c only for s = 1, since
the τ_s are distinct. So a member of the sequence is never a centre of a band, and it is an end point of a band only at the start (upper end, ≡ −c) and at the end (lower end, ≡ c). Suppose a member is below a band and the next one is not. Then the next one is in the open first half of this band, or it
is the last member and equal to the lower end of the band. In the first case the member after it is in the open second half, and the one after that is above the band (possibly in the first half of the next band). So each band crossed takes exactly two consecutive members. For the first of them τ is
in (−r,−c), and for the second τ is in (c,r). So they are the ends of one of the g−1 cancelled laps, with p = 0. The sequence does not end between them, since U_{r−1} ≡ c. All other laps from t_1 to t_{r−1} have p = 1.

""")
cut('In the text of (S3) the statement','## 5. From Theorem A','')
a="""with the same ports and with boundary points in the same places. The ports are"""
assert s.count(a)==1
s=s.replace(a,"""with the same ports, and with one boundary point exactly when the arc in X_I has one. The ports are""")
open(p,'w').write(s)
E
python3 -I /tmp/ed2_pc11713.py out/proof.md; grep -n "same level. If t_s\|centre of the band\|exactly when the arc" out/proof.md | cut -c1-120
(cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt)
cat > out/README.md <<'E'
# The nodal-loop recursion for the right isosceles triangle holds

**Result.** Let m > n ≥ 1, gcd(m,n) = 1, m+n odd. The number I(m,n) of closed nodal loops of sin(mx)sin(ny) − sin(nx)sin(my) inside the triangle
0 ≤ y ≤ x ≤ π equals F(n,(m−n−1)/2,0), where F is the integer recursion proposed in arXiv:1110.1521, Eq. (2.3). The answer to the question is
"proved", for every allowed pair. The proof is in `proof.md`.

**Idea.** The zero set is {f(x) = f(y)} for f = sin(mx)/sin(nx), a zigzag map to the circle with r = m−n laps. The turning points of f are coded by the
rotation s → −r+2ns mod 2r. Its Euclid algorithm removes laps of f, and three surgery lemmas say how many loops each removal costs.

## Claims

1. Turning data (Lemmas 7 to 9). f has r−1 turning points. The sign, the order of the sizes |f| and the number of poles in each lap are given by the
   residues of −r+2ns mod 2r.
2. Surgery lemmas for all circle valued zigzags (Lemmas 3 to 5): cancellation of a shortest inner lap, contraction of a shortest end lap, and
   shortening of all laps by one turn, each with the exact change of the loop number.
3. Theorem A. I(m,n) = Λ(m−n,n) depends on r = 2k+1 and n only, Λ(1,n) = Λ(r,1) = 0, and
   (S1) Λ(r,n) = Λ(r,n−r) + k² for 3 ≤ r < n,
   (S2) Λ(r,n) = Λ(r−2n,n) + n(n−1)/2 for r > 2n,
   (S3) Λ(r,n) = Λ(c,g) + (g−1)(g−2)/2 + (g−1)(c+1) + c + ((c−1)/2)² for n < r < 2n, with g = r−n, c = 2n−r.
4. F(n,k,l) = Λ(2k+1,n) + l(n−1)k for all n ≥ 1, k ≥ 0, l ≥ 0 with gcd(n,2k+1) = 1.
5. Main Theorem. I(m,n) = F(n,(m−n−1)/2,0) for all allowed (m,n).

All five are proved in `proof.md` for all parameters. `verify.py` tests each of them on finite ranges.

## How to reproduce

`python3 -I verify.py` (Python 3 with numpy and scipy, one core, about 20 seconds). It prints one line for each claim. The saved output is `check_output.txt`.
Claim 5 is tested in two ways that do not use the proof's lemmas on loops: an exact count on the zigzag from the definition (1002 pairs, m ≤ 70), and contour
tracing of the mode itself on a grid (63 pairs, m ≤ 33, up to 81 loops). Two negative controls must fail and do: a wrong end-lap rule, and the
recursion with l in place of l+1 in its last case.

## What was known, what is new

- arXiv:1110.1521 (Aronovitch, Band, Fajman, Gnutzmann) proposed the recursion from tables, checked it for 100,000 modes, and wrote "An obvious
  challenge is to prove this formula." This is the closest earlier result.
- arXiv:1404.5269 (Samajdar, Jain), Eq. (4.2), reports I(m+2n,n) − I(m,n) = (n²−n)/2 from data, with a heuristic argument. It is (S2) here.
- New: the proof for all allowed pairs, the surgery lemmas, the rotation code, and the meaning of the parameter l (claim 4).
- Not new: the absence of crossings in the zero set (Lemma 1 of arXiv:1110.1521), and the numerical confirmation of the recursion.

## What stays open

Nothing in the question as stated. Not treated: statistics of the loop number, other triangles, and an explicit formula without recursion.
E
cat >> out/sources.md <<'E'

## Opened again in the proof session (2026-12-25)

- https://arxiv.org/abs/1110.1521 Sec. 2.5 with Eq. (2.3), and Sec. 4. Compared the recursion with the problem text (they agree, 2k−n+1 = r−n) and checked the quoted sentence.
- https://arxiv.org/abs/1404.5269 Sec. 4.1, Eqs. (4.1) to (4.4). Checked Eq. (4.2) and that it is reported from evaluated counts.
- Three fresh web searches (proof of the recursion, personal pages and Zenodo, the general counting question for {f(x) = f(y)}). They gave no proof.
E
cat > /tmp/t.py <<'E'
import datetime,sys
E
cat >> out/log.md <<E
- 2026-12-25 08:00 UTC. Proof session started. Public issue search: 0 issues.
- 2026-12-25 08:08 UTC. Found the rotation code for the turning points (residues of -r+2ns mod 2r). It makes the comparison with the smaller pair automatic
  in all three cases, and only laps shorter than one turn have to be cancelled. Wrote the checker. All claims passed at the first full run. Public issue search: 0 issues.
  Three web searches: no public proof.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Wrote the full proof, read it again line by line, and rewrote two unclear passages (level of the deleted segments, band crossings in S3).
  No mathematical error found. Full checker run saved.
E
date -u

description:
Tidy the proof, run the full checker, write README, sources and log

timeout:
300000
````

### TOOL CALL WebSearch  2026-12-25T08:12:41

````
query:
Duncan 2026 nodal loops right isosceles triangle Dirichlet recursion proof Zenodo "right isosceles" nodal count

mode:
standard
````

### TOOL CALL Bash  2026-12-25T08:12:41

````
command:
cd /WORK; U="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/final; for q in 'nodal+loops+isosceles+triangle' 'nodal+domains+triangle+recursion' 'isosceles+billiard+nodal'; do curl -s -m 40 -A "$U" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o dl/final/z.json; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1])); print('==',d['hits']['total'])
for h in d['hits']['hits']: print(h['metadata'].get('publication_date'),h['metadata']['title'][:110],h['id'])" dl/final/z.json; done; python3 -I /TOOLS/list_issues.py PC-11713 | head -5

description:
Search Zenodo and public issues again
````

### TOOL RESULT  2026-12-25T08:12:57

````
121:arc in every X_I. X(f') is R together with one arc X'_I for each I, with the same ports, and with one boundary point
190:the deleted segment at this corner has the same level. If t_s is an upper end, it is the greatest integer below u(t_
327:(c,2r−c)+2rZ, of length 2r−2c = 4g. The centre of the band (c,2r−c) is r, and r = c+2g. So each half of a band
exit 0
CLAIM 1: PASS  turning data (signs, order of heights, poles per lap) of sin(mx)/sin(nx) for all 331 pairs m<=40, smallest gap 7.7e-04
CLAIM 2: PASS  cancellation, end-lap and shortening lemmas on [3674, 3000, 3000] random zigzags, failures [0, 0, 0]
   negative control: end-lap rule that counts all turning points fails 391 times (must be > 0)
CLAIM 3: PASS  steps S1, S2, S3 on the model: losses, order types and direct counts, cases [372, 211, 211], base cases 67, failures 0
CLAIM 4: PASS  F(n,k,l) = F(n,k,0) + l(n-1)k and the case 3 algebra on 4361 pairs (n,k), failures 0
CLAIM 5: PASS  I(m,n) = F(n,(m-n-1)/2,0): exact zigzag count for 1002 pairs m<=70, contour tracing of phi for 63 pairs m<=33 (up to 81 loops)
   negative control: recursion with l in place of l+1 in the last case is wrong for 273 pairs (must be > 0)
time 16 s
ALL PASS
Fri Dec 25 08:12:57 UTC 2026
````

### TOOL RESULT  2026-12-25T08:13:02

````
Web search results for query: "Duncan 2026 nodal loops right isosceles triangle Dirichlet recursion proof Zenodo "right isosceles" nodal count"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1507.03410v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1110.1521"},{"title":"Nodal domains of a non-separable problem - the right angled isosceles triangle","url":"https://ar5iv.arxiv.org/html/1110.1521"},{"title":"Courant-sharp eigenvalues for the equilateral torus, and for the equilateral triangle","url":"https://arxiv.org/pdf/1503.00117"},{"title":"Nodal portraits of quantum billiards: Domains, lines, and statistics","url":"https://arxiv.org/pdf/1709.03650"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2301.03555v1"},{"title":"Courant-sharp eigenvalues of Neumann 2-rep-tiles","url":"https://arxiv.org/pdf/1507.03410"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1507.03410"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1401.5911"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1501.07618"}]

The search did not turn up a 2026 Duncan paper or any Zenodo record, so I can't confirm that source exists. It did return related literature on nodal counts for the right isosceles triangle.

- **Arońovitch, Band, Fajman and Gnutzmann (arXiv:1110.1521)** is the closest match to your query. The paper gives a local-analysis algorithm for the nodal count and a recursion formula for it. It also notes that Sturm's oscillation theorem gives the count directly in both variables.
- **Band, Bersudsky and Fajman (arXiv:1507.03410)** treats the Neumann version of the triangle. It proves that only eigenvalues numbered 1, 2, 3, 4 and 6 are Courant sharp, using nodal-domain bounds derived from subdomain eigenvalue problems.
- **Dirichlet eigenfunctions (arXiv:1503.00117, Section 10.1)** are given as sine products with eigenvalues m² + n². The same source states the Dirichlet Courant-sharp result: only λ₁ and λ₂ qualify.
- **Brack and Bhaduri data (arXiv:1709.03650)** is cited for the Dirichlet eigenfunction form, which is a difference of sine products, and for numerical nodal-count distributions.

The sources differ on boundary conditions (Neumann in some, Dirichlet in others), so check which one a Dirichlet recursion proof would need. None of the results contained the proof itself.


````

### TOOL RESULT  2026-12-25T08:13:06

````
== 46490
2026-12-24 Reciprocity Antiprimes and Where to Find Them 25621878
2026-12-24 Triangular-Only <111> V-Pair Bonding Across All 14 Bravais Lattices on 26k² Relaxed Spheres: Exact Mesh-Vertex 25621938
2026-12-25 ejeschke/ginga: Ginga v7.9.0 25621842
2026-12-25 PyAutoLabs/PyAutoCTI: v2026.12.25.1 25619988
2026-12-25 PyAutoLabs/PyAutoLens: v2026.12.25.1 25619981
2026-12-25 PyAutoLabs/PyAutoGalaxy: v2026.12.25.1 25619982
2026-12-25 Global Urban Design and Shared Civic Space: Volumetric Street Form, Adaptive Windows, and Relational Governanc 25619033
2026-12-25 Finite-support reductions for a triangle gap problem: certificates and numerical checks 25618747
== 84539
2026-12-25 Same Security Recommendation, Different Responses: Security Actions Vary with Developer Experience 25623917
2026-12-25 The Law of Lithospheric Displacement and Atmospheric Instability and The Law of Interconnection Between Tecton 25623981
2026-12-25 Spectral Geometry and Arithmetic Tensor Fields as a Universal Common Language for Structural Generation and Mu 25623811
2026-12-30 Video-Level Deepfake Detection Using Discriminatively Weighted Spatial Attention and Temporal Soft-Focus Pooli 25622729
2026-12-24 Triangular-Only <111> V-Pair Bonding Across All 14 Bravais Lattices on 26k² Relaxed Spheres: Exact Mesh-Vertex 25621938
2026-12-25 ejeschke/ginga: Ginga v7.9.0 25621842
2026-12-25 Complete Formal Proof Chain for TTACA (Companion Archive for VZSS-TTACA) 25621182
2026-12-30 Wearable Sensors, Remote Patient Monitoring and Artificial Intelligence: Transforming Continuous Health Data i 25621056
== 6093
2026-12-24 Sobre Sistemas Estáticos de Síntesis Química a Ultra-Alta Presión: Arquitectura, Compresión por Colisión de So 25604830
2026-12-24 TulipaEnergyModel.jl: A Modelling Framework Breaking the Tradeoff Between Fidelity and Computational Load 25599712
2026-12-24 Astrometric-Spectroscopic Audits of Gaia DR4 Black Hole Candidates and TESS Eclipsing Binaries 25596820
2026-12-22 Figure 2 from: Latifi Z, Mirshamsi O, Aliabadian M, Seropian A, Zarikian N, Novák J (2026) Towards solving the 25594864
2026-12-24 Yau's Nodal Conjecture Holds on Smooth Surfaces with Boundary 25578934
2026-12-24 Quantum Dynamics With Local Diabatic Representation Using Distributed Gaussian Bases: data and scripts 25586549
2026-11-30 ADCIRC storm-surge hindcasts of 35 U.S. tropical cyclones (2010–2020) with five parametric wind forcings: data 24670188
2026-12-23 Data and code for "Nodal lines and Euler class in the circular shift response" 25563936
0 issue(s) name PC-11713
````

## ASSISTANT  2026-12-25T08:13:09

The Zenodo queries matched any word, so those results are mostly noise. I'll rerun them as exact phrases in parallel, look at the nearby author's repository list, and re-read the edited passages.

### TOOL CALL Bash  2026-12-25T08:13:14

````
command:
cd /WORK; U="Mozilla/5.0 (compatible; generic-research-client)"; i=0
for q in '%22nodal+domains%22+AND+triangle' '%22nodal+loops%22' '%22isosceles+triangle%22+AND+nodal' '%22nodal+count%22+AND+triangle'; do i=$((i+1)); curl -s -m 30 -A "$U" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o dl/final/p$i.json & done
curl -s -m 30 -A "$U" "https://api.github.com/users/Vexpatrix/repos?sort=updated&per_page=40" -o dl/final/gh.json &
curl -s -m 30 -A "$U" "https://api.github.com/search/repositories?q=nodal+isosceles+triangle" -o dl/final/gs.json &
wait
python3 -I - dl/final <<'E'
import json,sys
for i in range(1,5):
    try:
        d=json.load(open(f'{sys.argv[1]}/p{i}.json')); print('== zenodo',i,d['hits']['total'])
        for h in d['hits']['hits']: print('  ',h['metadata'].get('publication_date'),h['metadata']['title'][:100])
    except Exception as e: print(i,'error',e)
for f in ('gh','gs'):
    d=json.load(open(f'{sys.argv[1]}/{f}.json')); l=d if isinstance(d,list) else d.get('items',[]); print('==',f,len(l))
    for r in l[:30]: print('  ',r['updated_at'][:10],r['name'],'|',(r['description'] or '')[:80])
E
sed -n '180,196p;322,340p' out/proof.md

description:
Run exact-phrase searches in parallel and view edited passages

timeout:
60000
````

### TOOL RESULT  2026-12-25T08:13:16

````
[1]   Done                    curl -s -m 30 -A "$U" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o dl/final/p$i.json
[3]   Done                    curl -s -m 30 -A "$U" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o dl/final/p$i.json
[4]   Done                    curl -s -m 30 -A "$U" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o dl/final/p$i.json
[5]-  Done                    curl -s -m 30 -A "$U" "https://api.github.com/users/Vexpatrix/repos?sort=updated&per_page=40" -o dl/final/gh.json
[6]+  Done                    curl -s -m 30 -A "$U" "https://api.github.com/search/repositories?q=nodal+isosceles+triangle" -o dl/final/gs.json
[2]+  Done                    curl -s -m 30 -A "$U" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o dl/final/p$i.json
== zenodo 1 2
   2026-12-13 The Hot Spots Conjecture and Spectral Optimization on Planar Domains
   2026-12-19 Courant-sharp eigenvalues on reflection triangles
== zenodo 2 3
   2026-08-18 Developmental Harmonic-Topological Entrainment in Growing Neural Tissue
   2026-08-16 Thurmondian Physics: A Theory on the Unified Geometric Substrate of Reality
   2026-06-04 Defect-Bound Modes of the Naive Dirac Operator on the FCC Lattice: Spectral Multiplet Structure at T
== zenodo 3 3
   2022-08-31 Laberiini Stroiński & Bourgoin & Szwedo 2022, trib. nov.
   2010-12-31 Prolivatis Emeljanov
   2010-12-31 Paralivatiella Qin & Zhang, 2010, gen. nov.
== zenodo 4 0
== gh 25
   2026-12-19 courant-reflection-triangles | Only two of the twelve compatible reflection problems on triangles have 6 among 
   2026-12-19 courant-flat-tori | In every dimension d ≥ 2 the flat torus with all periods 2π has just two Courant
   2026-12-19 courant-dirichlet-alcoves | On each of the eight irreducible crystallographic alcoves in dimensions three an
   2026-12-19 courant-neumann-faces | On the ordered cube in three dimensions with Neumann order faces and Dirichlet e
   2026-12-19 courant-dirichlet-cubes | On the Dirichlet cube of side π the only Courant-sharp eigenvalues are d and d +
   2026-12-18 jsr-short-products | Of the 104 primitive spectral classes through length nine for real 2×2 matrices,
   2026-12-18 jsr-forbidden-factors | Two blocks of twelve letters suffice to rule out all but an exponentially small 
   2026-12-18 outer-sawtooth-disks | Periodic disks cover at least π/4 of the torus for every elliptic parameter of t
   2026-12-18 outer-escape-threshold | The escaping set for a rectangle has area zero below a critical side ratio and i
   2026-12-18 outer-polygonal-escape | The outer length billiard has an open ball of escaping orbits for a square, eigh
   2026-12-17 clamped-plate-parity | Five certified reflection-parity crossings of first buckling and vibration modes
   2026-12-08 geodesic-energies | Sharp geodesic Riesz thresholds for compact projective spaces, flat tori and the
   2026-12-08 projective-angle-powers | Uniform orthonormal frames uniquely maximize the expected projective angle power
   2026-12-07 reciprocal-polynomial-weights | One Schur step lowers the degree of a nonconstant reciprocal polynomial denomina
   2026-12-07 majorant-markov-threshold | The degree-n snake maximizes the kth derivative norm for every positive continuo
   2026-12-07 ball-collisions | Sharp pinned collision bounds for four balls and certified collision lower bound
   2026-12-04 ultra-obtuse-billiards | Certified lower density bounds for stable periodic billiard orbits near the flat
   2026-12-04 barrier-112-5-billiards | A proof of stable periodic billiard orbits on the 112.5° line, with certified ex
   2026-12-04 magnetic-reverse-fk | Shape variation of the magnetic Neumann disk and strict maximality among equal-a
   2026-12-04 isospectral-torsion | Connected isospectral polygons with different torsional rigidity, verified by ex
   2026-12-04 point-mass-gomboc | Integer-coordinate constructions and exact equilibrium certificates for a fourte
   20
[... 6026 more characters cut ...]
````

## ASSISTANT  2026-12-25T08:13:21

The prior-work search is still clear, and the edited passages read correctly. I'll write `summary.json` and run the consistency checks.

### TOOL CALL Bash  2026-12-25T08:13:36

````
command:
cd /WORK; rm -f /tmp/ed_pc11713.py /tmp/ed2_pc11713.py /tmp/t.py
cat > /tmp/mk_pc11713.py <<'E'
import json,sys
d={
[setup field],
"claim":"full solution",
"title":"Proof that the loop recursion I(m,n) = F(n,(m-n-1)/2,0) holds for every allowed mode",
"open_part":"The whole question: prove or disprove I(m,n) = F(n,(m-n-1)/2,0) for all m > n >= 1 with gcd(m,n) = 1 and m+n odd. It is proved. arXiv:1110.1521, Sec. 4, states this as open: \"An obvious challenge is to prove this formula.\"",
"builds_on":"None",
"result":"The recursion is correct for every allowed pair (m,n), and a complete proof is given. The zero set is the set of pairs with f(x) = f(y) for the circle valued zigzag f = sin(mx)/sin(nx), which has r = m-n monotone laps. Its turning points are coded by the residues of -r+2ns mod 2r, so the loop number depends only on r = 2k+1 and n, and we write I(m,n) = L(r,n). Three surgery lemmas for general zigzags (cancel a shortest inner lap, contract a shortest end lap, shorten all laps by one turn) give the exact number of loops lost. They yield L(1,n) = L(r,1) = 0, L(r,n) = L(r,n-r) + k^2 for 3 <= r < n, and L(r,n) = L(r-2n,n) + n(n-1)/2 for r > 2n. For n < r < 2n, with g = r-n and c = 2n-r, they yield L(r,n) = L(c,g) + (g-1)(g-2)/2 + (g-1)(c+1) + c + ((c-1)/2)^2. Induction then gives F(n,k,l) = L(2k+1,n) + l(n-1)k for all l >= 0, and l = 0 is the claim. The step for r > 2n also proves the relation I(m+2n,n) - I(m,n) = (n^2-n)/2 that arXiv:1404.5269 reported from data.",
"checker_note":"verify.py tests the turning data, the three lemmas on over 9,000 random zigzags, each reduction step, and the final formula by an exact loop count (1002 pairs, m <= 70) and by contour tracing of the mode itself (63 pairs, m <= 33, up to 81 loops). Two negative controls fail as they must. The general statement rests on the written proof, not on these finite tests.",
"sources":[
"Aronovitch, Band, Fajman, Gnutzmann, Nodal domains of a non-separable problem - the right angled isosceles triangle, arXiv:1110.1521, https://arxiv.org/abs/1110.1521, Eq. (2.3), Lemma 1, Sec. 4 (the recursion, its status, the statement that a proof is open)",
"Samajdar, Jain, A nodal domain theorem for integrable billiards in two dimensions, arXiv:1404.5269, https://arxiv.org/abs/1404.5269, Sec. 4.1, Eq. (4.2), Appendix A (difference relation reported from data, heuristic argument)",
"Nodal portraits of quantum billiards: Domains, lines, and statistics, arXiv:1709.03650, https://arxiv.org/abs/1709.03650, part of Sec. VI.3 (review, recursion restated without proof)",
"M. Jain, Bamal, S. R. Jain, Theor. Math. Phys. 207 (2021) 483, https://www.mathnet.ru/eng/tmf10008 (uses the fitted domain number formula, no proof of the recursion)"],
"software":"Python 3.12.9, numpy 2.3.4, scipy "+sys.argv[2],
"notes":[
"Method: cancellation of laps of a circle valued zigzag map, organised by the Euclid algorithm of a rotation.",
"Hypotheses: m > n >= 1, gcd(m,n) = 1, m+n odd, exactly as in the question. No further assumption.",
"Nothing in the stated question stays open. Not treated: a formula without recursion, loop statistics, other triangles.",
"Closest earlier result: arXiv:1110.1521, Eq. (2.3), an empirical proposal checked there on the first 100,000 modes.",
"New beyond it: the proof for all pairs, the surgery lemmas, the rotation code, and the meaning of l as the linear term l(n-1)k.",
"Not new: the zero set has no crossings (Lemma 1 of arXiv:1110.1521), and numerical confirmation of the recursion."],
[setup field]}
assert len(d["title"])<=110
json.dump(d,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
E
python3 -I /tmp/mk_pc11713.py out/summary.json "$(python3 -c 'import scipy;print(scipy.__version__)')"; rm /tmp/mk_pc11713.py
cat >> out/sources.md <<'E'
- Zenodo record search (four exact phrase queries) and the public repository list of https://github.com/Vexpatrix. No record or repository on nodal loop counts or this recursion.
E
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Final prior-work search (web, Zenodo phrases, GitHub) and public issue search: no public proof, 0 issues. Wrote the result file. Verdict: candidate, full solution." >> out/log.md
echo "Status: proof written and self-checked, verify.py passes, deliverables done." >> notes.md
grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|user" out/* ; grep -n ";" out/*.md out/summary.json | head; python3 -c "import json;print(json.load(open('out/summary.json'))['software'])"; rm -rf out/__pycache__; ls out; tail -6 out/log.md | cut -c1-160; python3 -I /TOOLS/list_issues.py PC-11713 | head -3

description:
Write summary.json and check deliverables for consistency
````

### TOOL RESULT  2026-12-25T08:13:37

````
Python 3.12.9, numpy 2.3.4, scipy 1.16.3
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
- 2026-12-25 08:08 UTC. Found the rotation code for the turning points (residues of -r+2ns mod 2r). It makes the comparison with the smaller pair automatic
  in all three cases, and only laps shorter than one turn have to be cancelled. Wrote the checker. All claims passed at the first full run. Public issue search:
  Three web searches: no public proof.
- 2026-12-25 08:12 UTC. Wrote the full proof, read it again line by line, and rewrote two unclear passages (level of the deleted segments, band crossings in S3)
  No mathematical error found. Full checker run saved.
- 2026-12-25 08:13 UTC. Final prior-work search (web, Zenodo phrases, GitHub) and public issue search: no public proof, 0 issues. Wrote the result file. Verdict
0 issue(s) name PC-11713
````

## ASSISTANT  2026-12-25T08:13:40

Last check: I took the author names for arXiv:1404.5269 from memory, so I'll confirm them.

### TOOL CALL Bash  2026-12-25T08:13:42

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 1404.5269 | head -8 | cut -c1-300; python3 -I $P 1404.5269 --lines 1-14 | cut -c1-200; python3 -I $P 1404.5269 --grep Samajdar | head -4 | cut -c1-200; python3 -I $P 1110.1521 --lines 1-10 | cut -c1-200; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.crossref.org/works?query.bibliographic=A+nodal+domain+theorem+for+integrable+billiards+in+two+dimensions&rows=2&select=title,author,DOI" | head -c 900

description:
Confirm the authors of the cited papers
````

### TOOL RESULT  2026-12-25T08:13:53

````
cache file: /PAPERS/1404.5269.txt (694 lines)
# A nodal domain theorem for integrable billiards in two dimensions

arXiv:1404.5269 (fetched 2026-12-25)

## Abstract

Eigenfunctions of integrable planar billiards are studied - in particular, the number of nodal domains, $\nu$, of the eigenfunctions are considered. The billiards for which the time-independent Schrödinger equation (Helmholtz equation) is separable admit trivial expressions for the number of domain
    1: # A nodal domain theorem for integrable billiards in two dimensions
    2: 
    3: arXiv:1404.5269 (fetched 2026-12-25)
    4: 
    5: ## Abstract
    6: 
    7: Eigenfunctions of integrable planar billiards are studied - in particular, the number of nodal domains, $\nu$, of the eigenfunctions are considered. The billiards for which the time-independent
    8: 
    9: Full text source: arxiv html
   10: 
   11: # A nodal domain theorem for integrable billiards in two dimensions
   12: 
   13: Rhine Samajdar
   14: 
   13: Rhine Samajdar
  599: R. Samajdar and S. R. Jain, Nodal domains of the equilateral triangle billiard, J. Phys. A: Math. Theor. 47 , 195101 (2014).
    1: # Nodal domains of a non-separable problem - the right angled isosceles triangle
    2: 
    3: arXiv:1110.1521 (fetched 2026-12-25)
    4: 
    5: ## Abstract
    6: 
    7: We study the nodal set of eigenfunctions of the Laplace operator on the right angled isosceles triangle. A local analysis of the nodal pattern provides an algorithm for computing the number of 
    8: 
    9: Full text source: arxiv html
   10: 
{"status":"ok","message-type":"work-list","message-version":"1.0.0","message":{"facets":{},"total-results":2407767,"items":[{"title":["A nodal domain theorem for integrable billiards in two dimensions"],"author":[{"given":"Rhine","family":"Samajdar","sequence":"first","affiliation":[],"role":[{"role":"author","vocabulary":"crossref"}]},{"given":"Sudhir R.","family":"Jain","sequence":"additional","affiliation":[],"role":[{"role":"author","vocabulary":"crossref"}]}],"DOI":"10.1016\/j.aop.2014.08.010"},{"title":["On Courant's nodal domain theorem"],"author":[{"given":"Giovanni","family":"Alessandrini","sequence":"first","affiliation":[],"role":[{"vocabulary":"crossref","role":"author"}]}],"DOI":"10.1515\/form.10.5.521"}],"items-per-page":2,"query":{"start-index":0,"search-terms":null}}}
````

## ASSISTANT  2026-12-25T08:13:55

Done.

## USER  2026-12-25T08:25:11

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T08:25:14

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; head -c 16000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-11713 | head -5

description:
Read the review and check public issues
````

### TOOL RESULT  2026-12-25T08:25:15

````
Fri Dec 25 08:25:14 UTC 2026
.:
total 140
drwxrwxr-x   7 user user  4096 Dec 25 08:25 .
drwxrwxr-x 535 user user 20480 Dec 25 08:24 ..
drwxrwxr-x   2 user user  4096 Dec 25 07:26 __pycache__
-rw-rw-r--   1 user user  6885 Dec 25 07:28 notes_statement.md
drwxrwxr-x   8 user user  4096 Dec 25 08:13 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
-rw-rw-r--   1 user user   658 Dec 25 08:13 notes.md
drwxrwxr-x   2 user user  4096 Dec 25 08:13 out
-rw-rw-r--   1 user user   588 Dec 25 07:25 pix.py
-rw-rw-r--   1 user user  6710 Dec 25 07:28 notes_plan.md
-rw-rw-r--   1 user user  4882 Dec 25 08:00 notes_literature.md
-rw-rw-r--   1 user user  4136 Dec 25 07:26 probe.py
-rw-rw-r--   1 user user  8815 Dec 25 08:25 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 25 08:07 runs
-rw-rw-r--   1 user user  1073 Dec 25 07:26 steps.py
-rw-rw-r--   1 user user  3108 Dec 25 07:27 structure.py

out:
total 88
drwxrwxr-x 2 user user  4096 Dec 25 08:13 .
drwxrwxr-x 7 user user  4096 Dec 25 08:25 ..
-rw-rw-r-- 1 user user  3089 Dec 25 08:12 README.md
-rw-rw-r-- 1 user user   848 Dec 25 08:12 check_output.txt
-rw-rw-r-- 1 user user  2080 Dec 25 08:13 log.md
-rw-rw-r-- 1 user user 41845 Dec 25 08:12 proof.md
-rw-rw-r-- 1 user user  3473 Dec 25 08:13 summary.json
-rw-rw-r-- 1 user user  2689 Dec 25 08:13 sources.md
-rw-rw-r-- 1 user user 14674 Dec 25 08:07 verify.py
  65 1555 8815 notes_review.md
[setup line removed]
Closest earlier result: arXiv:1110.1521, Sec. 2.5, Eq. (2.3): the recursion as an empirical formula, checked by its authors on the first 100,000 non-tiling modes, with "An obvious challenge is to prove this formula" in Sec. 4. No proof is public.
[setup line removed]

# Review report on PC-11713: the nodal-loop recursion for the right isosceles triangle

## Does it settle the whole question?

The question, part by part.

1. "On the triangle 0 ≤ y ≤ x ≤ π, the Dirichlet eigenmode sin(mx)sin(ny) − sin(nx)sin(my), with integers m > n ≥ 1, gcd(m,n) = 1 and m+n odd."
   Settled. The proof uses exactly this mode and exactly these hypotheses (Section 0 of the proof). No range was narrowed. There is no "for large m", and no added hypothesis.
2. "I(m,n) counts simple closed components of its zero set lying entirely in the triangle's interior."
   Settled. Lemma 6 shows that every component of the zero set inside the open triangle is a simple closed curve and that I(m,n) is the loop number c(f) of f = sin(mx)/sin(nx). This is the same quantity as in arXiv:1110.1521, Sec. 2.4.
3. "Prove or disprove I(m,n) = F(n,(m−n−1)/2,0)" with the four-case recursion, base case first.
   Settled, as "proved", by the Main Theorem (Theorem A plus the Proposition of Section 5). I compared the recursion of the problem with Eq. (2.3) of arXiv:1110.1521 line by line. They agree (2k−n+1 = r−n).

No part is missing or narrowed. "Full solution" is the right claim type.

## What I checked and how

All code is my own, written from the stated formulas (folder `ref/`). It shares nothing with the submission's checker.

**Statement.** Same triangle, same mode, same count, same recursion as the problem and as the source paper. The paper's example I(9,4) = 4 is reproduced by my recursion, by my loop counter
[... 6863 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:25:40

````
command:
cd /WORK; cat > /tmp/fix_pc11713.py <<'E'
import json
def sub(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a); s=s.replace(a,b)
    open(p,'w').write(s)
sub('out/proof.md',[("""An arc component either contains a boundary point (y = 0 or x = π) or has an
end that converges to a point (t_s,t_s) of the diagonal. In both cases""","""An arc component is a finite chain of
segments. Each of its two ends is an end of a segment that is not shared with another segment. By the gluing rules in that proof there are only two possibilities. The end is on x = π or y = 0, and then it is a boundary point of X(f). Or it is a corner on
an integer level, and then it is a point (t_s,t_s) of the diagonal with 0 < s < r. This happens only for the level 0 segment in the cell C_{s,s−1} of two neighbouring laps, which runs into the corner (t_s,t_s), because the segments in a diagonal cell have levels ν ≠ 0 and do
not meet the diagonal. The point (t_s,t_s) is not in X(f), but it is the limit of the component at this end. In both cases""")])
sub('out/verify.py',[("exact zigzag count for {pc} pairs m<=70","exact count on the model zigzag Z(m-n,n) for {pc} pairs m<=70")])
sub('out/README.md',[("""Claim 5 is tested in two ways that do not use the proof's lemmas on loops: an exact count on the zigzag from the definition (1002 pairs, m ≤ 70), and contour
tracing of the mode itself on a grid (63 pairs, m ≤ 33, up to 81 loops).""","""Claim 5 is tested in two ways. The first is an exact count on the model zigzag Z(m−n,n), from the definition of the loop number (1002 pairs, m ≤ 70). It does not
use the surgery lemmas, but it uses the rotation code of Lemma 9, which claim 1 tests numerically against sin(mx)/sin(nx) for m ≤ 40. The second is contour tracing of
the mode itself on a grid (63 pairs, m ≤ 33, up to 81 loops). It uses nothing from the proof."""),
("`verify.py` tests each of them on finite ranges.","""`verify.py` tests each of them on finite ranges. The general statement
rests on the written proof, not on these finite tests. The proof has not yet been read by an outside expert.""")])
d=json.load(open('out/summary.json')); a="the final formula by an exact loop count (1002 pairs, m <= 70)"
assert a in d['checker_note']
d['checker_note']=d['checker_note'].replace(a,"the final formula by an exact loop count on the model zigzag Z(m-n,n) (1002 pairs, m <= 70)")
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
open('out/sources.md','w').write('''# Sources opened (2026-12-25)

One entry for each source.

- https://arxiv.org/abs/1110.1521 Aronovitch, Band, Fajman, Gnutzmann, Nodal domains of a non-separable problem - the right angled isosceles triangle.
  Read: Secs. 1.1, 2, 4 and the start of Appendix A. Took the mode, the graph algorithm, Eqs. (2.1) to (2.3), Lemma 1, and the sentence "An obvious
  challenge is to prove this formula." Compared Eq. (2.3) with the problem text (they agree, 2k−n+1 = r−n).
- https://arxiv.org/abs/1404.5269 Samajdar, Jain, A nodal domain theorem for integrable billiards in two dimensions. Read: Sec. 4.1 with Eqs. (4.1) to (4.4),
  and Appendix A. Took Eq. (4.2), which is reported from evaluated counts, and the fact that Appendix A is a heuristic and scaling argument.
- https://arxiv.org/abs/1709.03650 Nodal portraits of quantum billiards: Domains, lines, and statistics. Read: part of Sec. VI.3. Took the restated
  recursion and its status (no proof).
- https://www.mathnet.ru/eng/tmf10008 M. Jain, Bamal, S. R. Jain, Theor. Math. Phys. 207 (2021) 483. Read in full (Russian text). It uses the domain
  number formula of arXiv:1404.5269 with the undetermined term gamma. No proof of the recursion.
- https://doi.org/10.5281/zenodo.25402775 D. Duncan, Courant-sharp eigenvalues on reflection triangles (2026-12-19). LaTeX source from
  https://github.com/Vexpatrix/courant-reflection-triangles searched by keyword. Different question, no loop count.
- https://arxiv.org/abs/1001.5192 Computing Chebyshev knot diagrams. Keyword search. Counts irreducible components of T_b(x) = T_a(y).
- https://arxiv.org/abs/1401.5911 Nodal domains of the equilateral triangle billiard. Keyword search. Recurrences read off from data.
- https://arxiv.org/abs/1703.07587 Raising and lowering operators for quantum billiards. Keyword search. Cites the difference equation.
- https://arxiv.org/abs/1507.03410 Courant-sharp eigenvalues of Neumann 2-rep-tiles. Keyword search. No loop count seen.

# Searches without a hit

- Web searches for a proof of the recursion, for personal pages and Zenodo records, and for the general counting question for {f(x) = f(y)}.
- Zenodo record search (four exact phrase queries) and the public repository list of https://github.com/Vexpatrix. No record or repository on nodal
  loop counts or this recursion.
''')
E
python3 -I /tmp/fix_pc11713.py && rm /tmp/fix_pc11713.py
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; cat check_output.txt; cd ..
cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Revision after an independent report, which found no error in the proof and listed four minor points. All four are done.
  (1) README, result file and checker output now say that the exact count for m <= 70 is on the model zigzag Z(m-n,n) and uses the rotation code.
  (2) Lemma 6 now gives the reason why an open end of an arc component converges to a corner (t_s,t_s).
  (3) The source list has one entry for each source. (4) README says that the general statement rests on the written proof.
  Full checker run repeated, all claims pass, output saved. Public issue search: 0 issues. Verdict unchanged: candidate, full solution.
E
echo "Revision done: four minor points of the report fixed, checker rerun." >> notes.md
rm -rf out/__pycache__; python3 -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],'|',d['claim'],'|',d['checker_note'])"
grep -n ";" out/*.md out/summary.json | head; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md" out/*; grep -c tmf10008 out/sources.md; grep -n -A6 "An arc component is" out/proof.md; tail -7 out/log.md

description:
Fix all listed points, rerun the checker and update deliverables

timeout:
180000
````

### TOOL RESULT  2026-12-25T08:25:57

````
exit 0
CLAIM 1: PASS  turning data (signs, order of heights, poles per lap) of sin(mx)/sin(nx) for all 331 pairs m<=40, smallest gap 7.7e-04
CLAIM 2: PASS  cancellation, end-lap and shortening lemmas on [3674, 3000, 3000] random zigzags, failures [0, 0, 0]
   negative control: end-lap rule that counts all turning points fails 391 times (must be > 0)
CLAIM 3: PASS  steps S1, S2, S3 on the model: losses, order types and direct counts, cases [372, 211, 211], base cases 67, failures 0
CLAIM 4: PASS  F(n,k,l) = F(n,k,0) + l(n-1)k and the case 3 algebra on 4361 pairs (n,k), failures 0
CLAIM 5: PASS  I(m,n) = F(n,(m-n-1)/2,0): exact count on the model zigzag Z(m-n,n) for 1002 pairs m<=70, contour tracing of phi for 63 pairs m<=33 (up to 81 loops)
   negative control: recursion with l in place of l+1 in the last case is wrong for 273 pairs (must be > 0)
time 16 s
ALL PASS
[setup value] | full solution | verify.py tests the turning data, the three lemmas on over 9,000 random zigzags, each reduction step, and the final formula by an exact loop count on the model zigzag Z(m-n,n) (1002 pairs, m <= 70) and by contour tracing of the mode itself (63 pairs, m <= 33, up to 81 loops). Two negative controls fail as they must. The general statement rests on the written proof, not on these finite tests.
1
208:segments, so it has finitely many components. By Lemma 1 a component of X(f) is a circle, or it is an arc. An arc component is a finite chain of
209-segments. Each of its two ends is an end of a segment that is not shared with another segment. By the gluing rules in that proof there are only two possibilities. The end is on x = π or y = 0, and then it is a boundary point of X(f). Or it is a corner on
210-an integer level, and then it is a point (t_s,t_s) of the diagonal with 0 < s < r. This happens only for the level 0 segment in the cell C_{s,s−1} of two neighbouring laps, which runs into the corner (t_s,t_s), because the segments in a diagonal cell have levels ν ≠ 0 and do
211-not meet the diagonal. The point (t_s,t_s) is not in X(f), but it is the limit of the component at this end. In both cases its closure meets ∂T, so in the closed triangle it is connected to ∂T. A circle
212-component has no point on ∂T. It is compact and open in X(f), so it is a component of the full zero set. So the components in T are exactly the circle components of X(f). ∎
213-
214-Let W(x) = m cos(mx) sin(nx) − n sin(mx) cos(nx). Then v' = W/sin²(nx), W' = −(m²−n²) sin(mx) sin(nx), and the angle of the vector (sin nx, sin mx) has derivative
  No mathematical error found. Full checker run saved.
- 2026-12-25 08:13 UTC. Final prior-work search (web, Zenodo phrases, GitHub) and public issue search: no public proof, 0 issues. Wrote the result file. Verdict: candidate, full solution.
- 2026-12-25 08:25 UTC. Revision after an independent report, which found no error in the proof and listed four minor points. All four are done.
  (1) README, result file and checker output now say that the exact count for m <= 70 is on the model zigzag Z(m-n,n) and uses the rotation code.
  (2) Lemma 6 now gives the reason why an open end of an arc component converges to a corner (t_s,t_s).
  (3) The source list has one entry for each source. (4) README says that the general statement rests on the written proof.
  Full checker run repeated, all claims pass, output saved. Public issue search: 0 issues. Verdict unchanged: candidate, full solution.
````

### TOOL CALL Bash  2026-12-25T08:26:02

````
command:
cd /WORK/out; python3 -I - log.md <<'E'
import sys
p=sys.argv[1]; s=open(p).read(); a="is on the model zigzag Z(m-n,n) and uses the rotation code."
assert s.count(a)==1
open(p,'w').write(s.replace(a,"is on the model zigzag Z(m-n,n). README adds that this uses the rotation code."))
E
tail -5 log.md | head -2; python3 -c "import json;json.load(open('summary.json'));print('json ok')"

description:
Make one log line precise and validate the result file
````

### TOOL RESULT  2026-12-25T08:26:02

````
- 2026-12-25 08:25 UTC. Revision after an independent report, which found no error in the proof and listed four minor points. All four are done.
  (1) README, result file and checker output now say that the exact count for m <= 70 is on the model zigzag Z(m-n,n). README adds that this uses the rotation code.
json ok
````

## ASSISTANT  2026-12-25T08:26:03

Done.
