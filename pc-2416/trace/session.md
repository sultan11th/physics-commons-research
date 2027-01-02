# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-2416. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-02T09:52:44 to 2027-01-02T10:38:07.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-02T09:52:44

[Instruction text removed. It starts the work on PC-2416 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-02T09:52:47

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-2416 | head -40; cat notes_plan.md | head -150

description:
List folder, public issues, and read the plan
````

### TOOL RESULT  2027-01-02T09:52:47

````
Sat Jan  2 09:52:47 UTC 2027
.:
total 152
drwxrwxr-x    7 user user  4096 Jan  2 09:52 .
drwxrwxr-x 2250 user user 77824 Jan  2 09:52 ..
-rw-rw-r--    1 user user  5908 Jan  2 09:25 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  2 09:17 dl
drwxrwxr-x    2 user user  4096 Jan  2 09:17 input
drwxrwxr-x    2 user user  4096 Jan  2 09:25 out
-rw-rw-r--    1 user user  5300 Jan  2 09:25 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  2 09:52 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  2 09:23 runs
drwxrwxr-x    2 user user  4096 Jan  2 09:23 scripts
-rw-rw-r--    1 user user     0 Jan  2 09:52 setup_record.json.lock

input:
total 24
drwxrwxr-x 2 user user 4096 Jan  2 09:17 .
drwxrwxr-x 7 user user 4096 Jan  2 09:52 ..
-rw-rw-r-- 1 user user    2 Jan  2 09:17 accepted_results.json
-rw-rw-r-- 1 user user 2656 Jan  2 09:17 problem.json
-rw-rw-r-- 1 user user  101 Jan  2 09:17 related_index.md
-rw-rw-r-- 1 user user    2 Jan  2 09:17 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  2 09:25 .
drwxrwxr-x 7 user user 4096 Jan  2 09:52 ..
-rw-rw-r-- 1 user user  638 Jan  2 09:25 log.md
-rw-rw-r-- 1 user user  956 Jan  2 09:25 sources.md
   63   916  5300 notes_plan.md
   66  1052  5908 notes_statement.md
    5   105   547 notes_literature.md
  134  2073 11755 total
0 issue(s) name PC-2416
[setup line removed]

## Main target
Theorem (answer YES). Take M = T^2 and P = S^1 (d = 1). There is a nonempty C^2-open (hence C^infinity-open) set U of smooth families
f = (f_p) of self-maps of M and a number s > 1/2 such that dim_H Q(f) >= s for every f in U. The attractors are sinks.
The construction should give every s < 2/3. Extension: P of any dimension d, with dim_H Q(f) >= d - 1 + s, by slicing.

## What counts as settled
A full proof for EVERY family in an explicit open set. Not a dense or residual subset, not one family, no numerical step.

## Routes
Route 1 (best): "contract, then expand" centre direction gives the fold an exponentially large parameter speed.
Coordinates: x strongly expanding (rate D, N full branches), y a centre coordinate. Three regions in x:
fold C, region A (y contracted by kappa, y-fixed point moves with p), region B (y expanded by lambda < D, all of the y-circle).
Sink itinerary: C, then A m times, then B m' times, back to C. Put n = 1+m+m'.
1. Uniform hyperbolic estimates for the strings A^m B^m' under C^2-small perturbation (cones, lambda < D gives domination). Routine.
2. Use the end point (x_n,y_n) to parametrize p: p = alpha_w(y_1,x_n,y_n), d alpha/d y_n ~ lambda^-m'. Implicit function theorem. Routine, needs care.
3. Close the orbit at the fold. Periodic points form a curve t -> p(t) with a nondegenerate extremum (saddle-node) and
   p'' ~ lambda^-m'. Sinks exist for t in an interval of length ~ D^-n, so the window has length ~ D^-2n lambda^-m'. Needs proof, main technical step.
4. Sectional dissipation kappa^m lambda^m' D^n << 1 makes det small. Routine (choose kappa tiny, so m/m' is small).
5. Inside any parameter interval W, for all large m', there are ~ |W| (N lambda)^m' disjoint windows. Reason: the y-point after A^m
   moves with speed of order 1 in p, and B expands W over the whole y-circle. Routine given 2 and 3.
6. Nested windows and a Frostman measure: dim >= (log N + log lambda)/(2 log D + log lambda + 2 r log D), r = m/m'. Routine.
   D=2^10, N=lambda=2^9, r=0.25 gives 18/34 > 1/2. D, lambda large with lambda near D in log scale and r -> 0 gives 2/3.
Why it beats 1/2: for fixed p the expected density of period-n sinks is s
[... 3040 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T09:52:48

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md

description:
Read the brief and the prior-work notes
````

### TOOL RESULT  2027-01-02T09:52:48

````
# Brief for PC-2416

## Exact statement
M, P compact smooth manifolds, d = dim P. Jointly smooth families (p,x) -> f_p(x) of self-maps of M, C^infinity topology.
Q(f) = set of p at which f_p has infinitely many distinct coexisting attractors, each attracting a positive-volume basin.
Question: can M and P be chosen so that some nonempty open set of families has dim_H Q(f) > d - 1/2 for EVERY family in it?
Success = a complete proof for every family in an open set (or a proof that it is impossible). Self-maps may be non-invertible.
Source: Berger arXiv 2510.12929, Problem 1.11 (cache /PAPERS/2510.12929.txt, lines 158-166). Q is defined in Problem 1.10 (line 155).
It is introduced by "The following proposes to improve this bound by enlarging the dimension of the spaces."

## Bar
- 1404.2308 Main Theorem (cache line 187): dim >= 1/2 near a dissipative homoclinic unfolding. Corollary 2.6 (line 350): simple sinks give <= 1/2.
  Section 3 (line 626) says the authors expect the full set "could indeed be larger than 1/2".
- 2611.29561 Theorem 10 (line 280): dense set of families, ball of parameters. Not open.
- 2510.12929 Theorem 1.7 (line 98 on): generic family in an open set, all parameters, r finite. Not every family.
- 1811.00617 Conjecture 1.3 (line 199 on): laminations of Hausdorff dimension d expected. It also uses "large parameter speed". Cite it as the nearest idea.

## Construction (answer YES)
M = T^2 with (x,y), P = circle, good parameter interval P0 = [0.3,0.7]. Constants D > lambda >> 1, N close to D (N = D/2), kappa tiny.
- B (x in [0,1/2]): (x,y) -> (D x mod 1, lambda y mod 1). N full x-branches, whole y-circle.
- A (x near xA = 0.6): x -> xA + D(x-xA), y -> p + kappa(y-p) for y in a long arc around P0.
- C (x near c = 0.8): x -> xA + b(y-1/2) + (x-c)^2, y -> p + kappa(y-1/2), b = 0.2.
- Elsewhere any smooth extension. The y-degree is lambda for all x (A and C contract only an arc of the circle).
U = small C^2 neighbourhood of this family. Perturbation size small relative to kappa.
Itinerary C A^m B^m', B-word w (N^m' choices) and y-itinerary (lambda^m' choices). n = 1+m+m'. r = m/m'.

Mechanism: y after A^m equals about p. B^m' expands it, so y_0 = y_n moves with speed lambda^m' in p. The critical value xA + b(y_0-1/2) then moves
with speed b lambda^m'. A sink needs the critical value within D^-2n of the preimage point psi_A^m psi_w(c). So
window ~ D^-2n lambda^-m', and the number of windows in an interval W is ~ |W| (N lambda)^m'.
Sinks need kappa^m lambda^m' D^n << 1.

## Proof plan
1. Cones. lambda < D gives a dominated splitting for A, B strings. Inverse branches contract. The unstable x-cone is forward invariant, the vertical cone is
   backward invariant.
2. Cross form. Let J be the junction between A^m and B^m'. Forward: y_J = Y_A(y_1,x_J,p), contracting in y_1, dY_A/dp near 1. Backward:
   (x_J,y_J) = B^{-w}(x_n,y_n,p), contracting, p-derivative small (B depends weakly on p in U). Matching y_J gives p = alpha_w(y_1,x_n,y_n) with
   |d alpha/d y_n| ~ |D(B^w)|^-1 in y ~ lambda^-m'. Likewise x_1 = X_w(y_1,x_n,y_n) with x_n-derivative ~ D^-n.
3. Close up: x_n = x_0 = c+t, y_n = y_0. The equation fold_x(x_0,y_0,p) = X_w gives y_0 = Y(t) (because b != 0). Then p(t) = alpha_w(...,Y(t)).
   Show p'(t*) = 0 at one t* near 0 and p'' ~ lambda^-m' (from the quadratic fold). At t* one multiplier is 1. For t - t* of order D^-n on one side the
   trace lies in (-1,1) up to det, so the orbit is a sink. Window length >= c D_+^-2n lambda_+^-m' with D_+ = D e^eps, lambda_+ = lambda e^eps.
4. Distinctness. Different words give disjoint parameter intervals. For a fixed y-itinerary the windows of different w are separated by at least
   lambda_+^-m' D_+^-n up to a constant, which is much larger than the window.
5. Induction. Given a closed window W (sinks of earlier periods persist on it), take m' so large that lambda^m' |W| >> 1. The y-itineraries realised over W
   fill it at spacing ~ lambda^-m'. So W contains a new fa
[... 2436 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T10:08:18

````
command:
cd /WORK; cat > notes.md <<'E'
# notes (2027-01-02)
Obstacle with plan (d=1): windows of different x-words w can coincide in p for resonant perturbations. Plan's claim of separation (step 4) is wrong
for perturbed maps: y_n depends on w with size eps*lambda^m'. Pair counting in 1 parameter = lattice points near a curve, stops exactly at dim 1/2.
FIX: take d>=2. Second parameter q, model B_i: y -> lambda y + i q. Then the curves p=P_{w,k}(q) for different w are transversal, slope
difference ~ lambda^-i (i first differing digit). Second moment gives |E cap B| >= c|B|, so limsup of enlarged windows has full measure,
then Fubini + mass transference (Beresnevich-Velani) in p for a.e. q + slicing => dim >= d-1+s, every s<2/3. M any surface, d>=2.
Model: N, lambda=4N, D=8N. A=(2x,p), B_i=(0.5+D(x-xi_i), lam y+iq), C=(y-1/2+(x-3/2)^2,p). Itinerary C A^m B_w, n=1+m+m', m~r m'.
Proof steps: BVP contraction 4/5 (weights), cocycle eta_j=( -sigma_j,1): eta_{j+1}DF_j=theta_j eta_j, T=a h+R, window by Cramer and Lambda^2,
P_w(k,q)=max_t p (Danskin), rho=(N lam_-)^-m', windows length l=1/(64*9^m (D+2e)^2m' (lam+e)^m').
E
head -c 9000 notes_literature.md; python3 -I /TOOLS/read_paper.py math/0412141 2>&1 | head -40; cat out/sources.md out/log.md; python3 -I -c "import numpy,scipy,mpmath,sys;print(sys.version,numpy.__version__,mpmath.__version__)"

description:
Save notes, reread prior-work file, open the mass transference paper
````

### TOOL RESULT  2027-01-02T10:08:20

````
[setup line removed]
Closest earlier result: Berger and Biebler, arXiv 2612.43810 (27 Dec 2026), Theorem A: infinitely many sinks at almost every parameter, but only for a C^r-GENERIC family (2 <= r <= infinity), not for every family in an open set. Its Section 1 says the every-family version (Problems 1.10-1.11) is still open.

## By source type
- Papers: eight web searches, cache reads of 1404.2308, 2510.12929, 2612.43810, 2612.22216, 1811.00617 (parts), abstracts or greps of 2611.29561, 2511.12926, 2612.26711, 2610.25750, 2103.16697. No dimension bound above d - 1/2 for every family.
- Citing papers: list_citing.py on 1404.2308 (8), 2510.12929 (4), 2611.29561 (1), 1811.00617 (3), 2612.22216 (1), 2612.43810 (0), 2103.16697 (6), 1609.08803 (37), 1411.6441 (FAILED once, then 50 on retry). Filtered by title words for the long lists. Two OpenAlex listings of 2026 works were also scanned by title. Nothing on the target.
- Public issues: none names PC-2416, PC-2414, PC-2415 or PC-2417. #13278 (PC-1588) names 1404.2308, and its manuscript treats the three-body problem and a single tangency cascade. #8744 and #8745 name 2611.29561, on periodic spots and universal maps (titles, and a grep of the manuscript). Not the target.
- Theses: list_citing.py --thesis with four wordings, two web searches. Biebler 2018 (abstract only): complex Gap Lemma and open sets of polynomial automorphisms with dense infinitely-many-sinks maps, no parameter dimension in the abstract. Yamaguchi 2014 (Hokkaido, numerical Newhouse sinks of Henon): title only, chapters not opened.
- GitHub: both relevant hits of code_search.md opened (the generic "codimension Hausdorff" hits were judged by title and not opened). Repository searches "newhouse sinks", "infinitely many sinks", "newhouse hausdorff", "PC-2416": only a Lean proof of Newhouse's 1974 theorem. GitHub code search was not available to me without login.
- Zenodo and personal pages: three Zenodo searches. Two records of 30 Dec 2026 (classical Henon and Rossler parameters lie in a Newhouse interval) give residual sets only. The word search without quotes returned noise. Berger's publication page: nothing on this. Biebler's guessed github.io address does not exist.
- Hexagon (hexagonmath.org, a preprint server that arXiv searches do not show): ten keyword searches plus the newest 200 of 897 math.DS works. Closest is 2612.09446 (Berger, 27 Dec 2026), the same generic-family theorem for diffeomorphisms in dimension >= 3. Abstract read, not the PDF.

## Main target
Statement: there are compact M, P with dim P = 1, a nonempty C^2-open set U of smooth families and s > 1/2 such that for EVERY family in U the
parameters with infinitely many sinks have Hausdorff dimension >= s. (The plan hopes for every s < 2/3.)

Searched: the statement in several wordings (with github.io, Zenodo, preprint, thesis), the method ("shrinking targets", "fast moving target",
"large parameter speed"), blender and heterodimensional-cycle papers. Line ranges in the paper cache:
- 2510.12929 lines 95-172. Problem 1.10 (positive measure) and 1.11 (our target) posed as open.
- 2612.43810 lines 24-112, 831-912, 1073-1112. Theorem A is for generic families. The generic set is an intersection of open dense sets O_n
  (at least n sinks on relative measure > 1 - 1/n), so nothing follows for every family in an open set.
  Line 70: it "remains open" whether the phenomenon is typical in other senses, "For instance if it is abondant (occurs at a parameter set of
  positive measure among every family in an open set of families)", with a pointer to Problems 1.10-1.11.
- 2612.22216 (Li and Turaev, 14 Dec 2026) lines 86-90, 110-153. Theorem A: open set of families, generic family, every parameter, r finite.
- 1404.2308 lines 187, 350, 622-640. Dimension >= 1/2 for a generic one-parameter unfolding, <= 1/2 for simple sinks of a horseshoe. Section 3
  expects "larger than 1/2". No proof of more.
- 1811.00617 lines 157, 201-203, 1883-1920. Conjecture of Hausdorff dimension d for laminations 
[... 5107 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T10:08:27

````
command:
cd /WORK/; cat PC-2416/input/problem.json | head -c 2700; echo; P=/PAPERS; sed -n 380,425p $P/math_0412141.txt | cut -c1-700; echo ----; sed -n 150,172p $P/2510.12929.txt | cut -c1-900; echo; ls $P | grep -E "2612|2611.29561"; sed -n '24,40p;64,74p' $P/2612.43810.txt | cut -c1-900; python3 -I /TOOLS/read_paper.py 2612.22216 | head -12 | cut -c1-900; sed -n 346,356p $P/1404.2308.txt | cut -c1-600; sed -n 185,190p $P/1404.2308.txt | cut -c1-700

description:
Read the exact question and the closest statements
````

### TOOL RESULT  2027-01-02T10:08:27

````
{
 "id": "PC-002416",
 "no": 2416,
 "title": "Hausdorff codimension below one half for robust infinite-attractor families",
 "summary": "Can systems with infinitely many coexisting long-term behaviors robustly fill a larger fractal set of parameter values than existing bounds guarantee?",
 "statement": "Let M and P be compact smooth manifolds, representing phase space and a parameter space of dimension d. Give jointly smooth families (p,x) ↦ fₚ(x) of self-maps of M the C∞ topology. For a family f let Q(f) be the set of p at which fₚ has infinitely many distinct coexisting attractors, each attracting a positive-volume basin. Can M and P be chosen so that some nonempty open set of families has dim_H Q(f) > d − 1/2 for every family in it? Here dim_H is Hausdorff dimension, so the bound asks for codimension strictly smaller than one half even if Q(f) has zero parameter volume.",
 "field": "nonlinear_dynamics",
 "sub": "hyperbolic-and-chaotic-dynamics",
 "also": [
  "mathematical_physics",
  "statistical"
 ],
 "tags": [
  "Newhouse phenomenon",
  "Hausdorff dimension",
  "homoclinic tangencies",
  "smooth families",
  "sinks"
 ],
 "type": "conjecture",
 "status": "partially_resolved",
 "recently_solved": false,
 "year": 2025,
 "evidence": "E2",
 "tier": "open_problem",
 "checked": "2026-12-05",
 "sources": [
  {
   "title": "Wild Dynamics on Manifolds",
   "venue": "Proceedings of the International Congress of Mathematicians",
   "year": 2026,
   "url": "https://doi.org/10.1137/25m1810787",
   "role": "posed"
  },
  {
   "title": "On the Hausdorff dimension of Newhouse phenomena",
   "venue": "Annales Henri Poincaré",
   "year": 2016,
   "url": "https://arxiv.org/abs/1404.2308",
   "role": "progress"
  },
  {
   "venue": "arXiv preprint",
   "year": 2026,
   "url": "https://arxiv.org/abs/2611.29561",
   "role": "progress"
  }
 ],
 "verification": "expert",
 "still_open": "Can M and P be chosen so that some nonempty open set of families has dim_H Q(f) > d − 1/2 for every family in it?",
 "settled": [
  {
   "text": "Its good parameter set contains a ball and hence has full Hausdorff dimension for each family in the constructed dense set.",
   "url": "https://arxiv.org/abs/2611.29561",
   "locator": "Secs. 1.2 and 1.4, Theorem 10"
  }
 ],
 "difficulty": 3,
 "importance": 1,
 "entry_point": "Examine whether the known one-half dimension construction can be improved for a single one-parameter unfolding and kept under small perturbations.",
 "importance_why": "It would show that systems with infinitely many attractors can occupy a larger set of parameters, robustly, than current uniform bounds guarantee."
}
Recall that ${\cal H}^{k}$ is comparable to the $k$-dimensional Lebesgue
measure $m$. Trivially, for any ball $B$ we have that $V^{k}(B)$ is
comparable to $m(B)$. Thus there are constants
$0<c_{1}<1<c_{2}<\infty$ such that for any ball $B$

(8)

$c_{1}\ V^{k}(B)\leqslant{\cal H}^{k}(B)\leqslant c_{2}\ V^{k}(B).$

In fact, we have the stronger statement that ${\cal H}^{k}(B)$ is a constant multiple of $V^{k}(B)$. However, the analogue of
this stronger statement is not necessarily true in the general
framework considered in Section 6 whereas ( 8 ) is.
Therefore, we have opted to work with ( 8 ) even in our
current setup. Given a sequence of balls $B_{i}$, $i=1,2,3,\ldots$,
as usual its limsup set is

$\limsup_{i\to\infty}B_{i}:=\bigcap_{j=1}^{\infty}\ \bigcup_{i\geqslant j}B_{i}\ .$

The following theorem is without doubt the main result
of this paper. It is the key to establishing the
Duffin-Schaeffer conjecture for Hausdorff measures.

###### Theorem 2 (Mass Transference Principle)

Let $\{B_{i}\}_{i\in{\mathbb{N}}}$ be a sequence of balls in ${\mathbb{R}}^{k}$ with
$r(B_{i})\to 0$ as $i\to\infty$. Let $f$ be a dimension function
such that $x^{-k}f(x)$ is monotonic and suppose that for any ball
$B$ in ${\mathbb{R}}^{k}$

(9)

${\cal H}^{k}\big(\/B\cap\limsup_{i\to\infty}B^{f}_{i}{}\,\big)={\cal H}^{k}(B)\ .$

Then , for any ball $B$ i
[... 16503 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T10:11:38

````
command:
cd /WORK; cat > out/verify.py <<'E'
"""Checks for the theorem in proof.md. Run: python3 -I verify.py   (numpy and mpmath needed)

What PASS means:
 CLAIM 1, 5: exact rational arithmetic on the explicit inequalities used in the proof. The theorem itself rests on proof.md.
 CLAIM 2, 3: high precision tests of the window lemma and of the transversality lemma on random perturbed families.
 CLAIM 4:    double precision test of the covering lemma on small cases.
Claims 2, 3 and 4 are proved in proof.md. The tests here are independent evidence, not proofs.
"""
import sys, random
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
mp.mp.dps = 60
OK = {}

def report(n, ok, text):
    OK[n] = ok
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

# ---------------------------------------------------------------- exact constants (claims 1 and 5)
def constants_ok(N, lam, D, e):
    """All explicit one-step inequalities of sections 2 to 6, for given N, lambda, D, epsilon."""
    b = Fr(101, 100)                                   # upper bound for |(1,sigma)| when |sigma|<=e
    c = [1 + e*e <= b*b, lam >= 20, D == 2*lam]
    c += [Fr(1)+4+Fr(16, 9) <= 9]                      # |(x,y,p)| <= 3 on the unit ball of the weighted norm
    f = Fr(4, 5)
    c += [Fr(3, 4)*(1+3*e) <= f, Fr(1, 2)*(Fr(4, 3)+3*e) <= f, (1+3*e)/2 <= f, (1+3*e)/D <= f, (Fr(4, 3)+3*e)/lam <= f]
    c += [Fr(3, 4)*(Fr(1, 10)+e) <= Fr(1, 10), e/2 <= Fr(1, 10), (1+e)/D <= Fr(1, 10)]      # d/dt of the system
    c += [Fr(1, lam) <= Fr(1, 20), (N-1+e)/lam <= Fr(26, 100), e <= Fr(26, 100)]            # d/dk and d/dq
    # boxes: strips inside (0.6,0.9), disjoint, images cover what is needed
    c += [Fr(16, 10)/D < Fr(3, 10)/N, Fr(6, 10)-e > Fr(1, 2), Fr(155, 100)+e < Fr(21, 10)]
    c += [(Fr(9, 10)+e)/2 < Fr(46, 100), (Fr(46, 100)+e)/2 < Fr(24, 100), (Fr(24, 100)+e)/2 < Fr(24, 100)]
    c += [Fr(24, 100)+Fr(1, 400)+e < Fr(1, 4)]
    # cones
    c += [b*e/(2-b*e) <= e, (lam*e+b*e)/(D-b*e) <= e, b*e <= 2*e, e+e*e <= 2*e]
    c += [(3*e)/(2-b*e)**2 <= Fr(53, 100), ((D+e)*(lam+e)+e*e)/(D-2*e)**2 <= Fr(53, 100), b*2*e*(1+e)/(2-b*e) <= 2*e]
    c += [Fr(53, 100)*5*e+2*e <= 5*e, 8*e <= Fr(1, 10), Fr(1, 10)-3*e >= Fr(9, 100)]
    # derivative bounds and the digit gap
    c += [Fr(2, 3)/(1+7*e) > Fr(1, 2), Fr(4, 3)/(1-7*e) < Fr(3, 2), Fr(1, 10)-Fr(1, 100)-5*e > 0]
    c += [Fr(N-1, lam-1) < Fr(1, 4), lam+2*e < D-2*e, D-2*e > N]
    # extended 3x3 matrices: sqrt(2) < 1.4143, singular values of the model C are at most 1.01 and sqrt(2)
    r2 = Fr(14143, 10000)
    c += [r2*r2 > 2, (2+e)*(r2+e) <= 3, (r2+e)*(Fr(101, 100)+e) <= 2, 1+4*Fr(1, 400) <= Fr(101, 100)**2]
    return all(c)

def exponent_above(j, r, e_exp, s):
    """N=2^j, lambda=2^(j+2), D=2^(j+3), eps=2^-e_exp. Checks s_* > s by rational bounds on base 2 logs.
    Uses log2(9) < 3.17 (since 9^100 < 2^317) and log2(1+-u) within 2u of 0 for 0<=u<=1/2."""
    assert 9**100 < 2**317
    u = Fr(1, 2**(e_exp-1))                            # 2 eps, so |log2(lambda_pm/lambda)| <= 2u and same for D
    num = j+(j+2)-2*u
    den = 2*(j+3+2*u)+(j+2+2*u)+r*Fr(317, 100)
    return num > s*den

good = all(constants_ok(N, 4*N, 8*N, Fr(1, 1000)) for N in list(range(5, 200))+[2**k for k in range(8, 40)])
bad1 = constants_ok(100, 100, 200, Fr(1, 1000))        # control: lambda = N, digits no longer separated
bad2 = constants_ok(10, 40, 80, Fr(1, 10))             # control: perturbation too large
report(1, good and not bad1 and not bad2,
       "explicit one-step inequalities of the proof hold for eps=1/1000, N=5..199 and N=2^8..2^39. Controls fail as they must")

# ---------------------------------------------------------------- perturbed families
class Family:
    """Model plus phi. phi has all derivatives up to order 2 bounded by eps (crude normalisation)."""
    def __init__(self, N, eps, seed, lib, tilt=1):
        self.N, self.lam, self.D, self.eps, self.L, self.tilt = N, 4*N, 8*N, eps, lib, tilt
        rng = random.Random(seed)
        self.terms = {}
        for piece in ["A", "C"]+list(range(N)):
            for comp in (0, 1):
                T = []
                for _ in range(3):
                    a, b = rng.randint(-2, 2), rng.randint(-2, 2)
                    e, g, h = rng.uniform(-3, 3), rng.uniform(-3, 3), rng.uniform(0, 6.28)
                    fr = (2*np.pi*abs(a)+2*np.pi*abs(b)+abs(e)+abs(g)+1)
                    T.append((rng.choice([-1, 1])*eps/(3*1.5*fr*fr), a, b, e, g, h))
                self.terms[(piece, comp)] = T
    def phi(self, piece, comp, x, y, p, q):
        tp = 2*self.L.pi; s = 0
        for c, a, b, e, g, h in self.terms[(piece, comp)]:
            s = s+c*self.L.cos(tp*(a*y+b*p)+e*x+g*q+h)
        return s
    def dphi(self, piece, comp, x, y, p, q):
        tp = 2*self.L.pi; sx = sy = 0
        for c, a, b, e, g, h in self.terms[(piece, comp)]:
            v = -c*self.L.sin(tp*(a*y+b*p)+e*x+g*q+h)
            sx = sx+v*e; sy = sy+v*tp*a
        return sx, sy
    def xi(self, i):
        return (self.L.mpf(6)/10+self.L.mpf(3)*i/(10*self.N)) if self.L is mp else 0.6+0.3*i/self.N

    def solve(self, w, k, t, q, m, sweeps=400, tol=None):
        """Solve the closed orbit system by sweeps. Returns lists x,y and p."""
        L = self.L; mm = len(w); n = 1+m+mm
        x = [0*t for _ in range(n+1)]; y = [0*t+0.5 for _ in range(n+1)]
        for l in range(mm): x[m+1+l] = self.xi(w[l])+0*t
        p = 0*t+0*k+0.5; c0 = 1.5
        for it in range(sweeps):
            old = p
            x[0] = c0+t; y[0] = 0.5+x[1]-t*t-self.phi("C", 0, x[0], y[0], p, q)
            x[n] = x[0]; y[n] = y[0]+k
            for l in range(mm-1, -1, -1):
                j = m+1+l
                fx = self.phi(w[l], 0, x[j], y[j], p, q); fy = self.phi(w[l], 1, x[j], y[j], p, q)
                x[j] = self.xi(w[l])+(x[j+1]-fx-0.5)/self.D
                y[j] = (y[j+1]-self.tilt*w[l]*q-fy)/self.lam
            p = y[m+1]-self.phi("A", 1, x[m], y[m], p, q)
            for j in range(m, 0, -1):
                x[j] = (x[j+1]-self.phi("A", 0, x[j], y[j], p, q))/2
            y[1] = p+self.phi("C", 1, x[0], y[0], p, q)
            for j in range(1, m): y[j+1] = p+self.phi("A", 1, x[j], y[j], p, q)
            if tol is not None and abs(p-old) < tol and it > 12: break
        return x, y, p
    def maps(self, w, m): return ["C"]+["A"]*m+list(w)
    def step(self, piece, x, y, p, q):
        if piece == "C": a, b = y-0.5+(x-1.5)**2, p
        elif piece == "A": a, b = 2*x, p
        else: a, b = 0.5+self.D*(x-self.xi(piece)), self.lam*y+self.tilt*piece*q
        return a+self.phi(piece, 0, x, y, p, q), b+self.phi(piece, 1, x, y, p, q)
    def jac(self, piece, x, y, p, q):
        a = self.dphi(piece, 0, x, y, p, q); b = self.dphi(piece, 1, x, y, p, q)
        if piece == "C": M = (2*(x-1.5), 1, 0, 0)
        elif piece == "A": M = (2, 0, 0, 0)
        else: M = (self.D, 0, 0, self.lam)
        return (M[0]+a[0], M[1]+a[1], M[2]+b[0], M[3]+b[1])

def trace_det(F, w, m, x, y, p, q):
    P = (mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1)); det = mp.mpf(1)
    for j, pc in enumerate(F.maps(w, m)):
        J = F.jac(pc, x[j], y[j], p, q); det *= J[0]*J[3]-J[1]*J[2]
        P = (J[0]*P[0]+J[1]*P[2], J[0]*P[1]+J[1]*P[3], J[2]*P[0]+J[3]*P[2], J[2]*P[1]+J[3]*P[3])
    return P[0]+P[3], det

TOL = mp.mpf(10)**-52
def sol(F, w, k, t, q, m): return F.solve(w, k, mp.mpf(t), mp.mpf(q), m, tol=TOL)
def root_T(F, w, k, q, m, level):
    """Bisection for T(t)=level on [-1/20,1/20]."""
    lo, hi = mp.mpf(-1)/20, mp.mpf(1)/20
    for _ in range(75):
        mid = (lo+hi)/2; x, y, p = sol(F, w, k, mid, q, m)
        if trace_det(F, w, m, x, y, p, q)[0] < level: lo = mid
        else: hi = mid
    return (lo+hi)/2

def window_test(seed, mm, m, eps=1e-3, N=5):
    F = Family(N, eps, seed, mp); rng = random.Random(1000+seed)
    w = [rng.randrange(N) for _ in range(mm)]; k = rng.randrange(F.lam**mm); q = mp.mpf(rng.random())
    n = 1+m+mm; lamm, lamp = F.lam-2*eps, F.lam+2*eps; Dm, Dp = F.D-2*eps, F.D+2*eps
    ok = True
    # the solution is a true periodic orbit of the perturbed map, seen by forward iteration one step at a time
    x, y, p = sol(F, w, k, 0.01, q, m)
    err = max(max(abs(u-v) for u, v in zip(F.step(pc, x[j], y[j], p, q), (x[j+1], y[j+1]))) for j, pc in enumerate(F.maps(w, m)))
    ok &= err < mp.mpf(10)**-45
    h = mp.mpf(10)**-18
    dpt = lambda t: (sol(F, w, k, t+h, q, m)[2]-sol(F, w, k, t-h, q, m)[2])/(2*h)
    d20 = mp.mpf(1)/20
    ok &= dpt(-d20) > 0 and dpt(d20) < 0
    dk = sol(F, w, k+h, 0.01, q, m)[2]-sol(F, w, k-h, 0.01, q, m)[2]; dk /= 2*h
    ok &= 0.5*lamp**-mm <= dk <= 1.5*lamm**-mm
    ta, tb, tc = (root_T(F, w, k, q, m, L) for L in (mp.mpf(-1)/2, mp.mpf(1)/2, mp.mpf(1)))
    pa, pb, pc = (sol(F, w, k, t, q, m)[2] for t in (ta, tb, tc))
    length = pb-pa; ell = 1/(48*mp.mpf(9)**m*mp.mpf(Dp)**(2*mm)*mp.mpf(lamp)**mm); rho = mp.mpf(N*lamm)**-mm
    ok &= ta < tb < tc and length >= ell and pc-pa <= rho and pc >= pb
    # sinks: both eigenvalues inside the unit disc at 5 points of the window
    for s in range(5):
        t = ta+(tb-ta)*s/4; x, y, p = sol(F, w, k, t, q, m); T, dt = trace_det(F, w, m, x, y, p, q)
        r = mp.sqrt(mp.mpc(T*T/4-dt)); ok &= max(abs(T/2+r), abs(T/2-r)) < 1
    return bool(ok), float(mp.log10(length/ell))

res = [window_test(s, mm, m) for s, mm, m in [(1, 1, 3), (2, 1, 3), (3, 2, 3), (4, 2, 4), (5, 2, 4), (6, 3, 4)]]
report(2, all(r[0] for r in res), "window lemma on %d random perturbed families, log10(length/lower bound) from %.1f to %.1f"
       % (len(res), min(r[1] for r in res), max(r[1] for r in res)))

# ---------------------------------------------------------------- transversality
def slope_test(seed, mm, m, i, tilt, eps, N=5):
    """Two words that first differ at digit i, second k chosen so that the two parameters nearly agree."""
    F = Family(N, eps, seed, mp, tilt); rng = random.Random(77+seed)
    w = [rng.randrange(N) for _ in range(mm)]; v = w[:i-1]+[(w[i-1]+rng.randrange(1, N)) % N]+[rng.randrange(N) for _ in range(mm-i)]
    q = mp.mpf(rng.random()); k = mp.mpf(rng.randrange(F.lam**mm)); k2 = k; h = mp.mpf(10)**-18
    t1, t2 = mp.mpf(rng.uniform(-.04, .04)), mp.mpf(rng.uniform(-.04, .04))
    p1 = sol(F, w, k, t1, q, m)[2]
    for _ in range(12): k2 += (p1-sol(F, v, k2, t2, q, m)[2])*mp.mpf(F.lam)**mm     # real k2 with the same p
    d = lambda u, kk, t: (sol(F, u, kk, t, q+h, m)[2]-sol(F, u, kk, t, q-h, m)[2])/(2*h)
    val = -(d(w, k, t1)-d(v, k2, t2))*(1 if w[i-1] > v[i-1] else -1)*mp.mpf(F.lam)**i
    return float(val)

cases = [(s, 3, 4, i) for s in range(4) for i in (1, 2, 3)]
vals = [slope_test(s, a, b, i, 1, 1e-3) for s, a, b, i in cases]
ctrl = [slope_test(s, a, b, i, 0, 1e-3) for s, a, b, i in cases[:6]]
report(3, all(0.5 <= v <= 10 for v in vals) and not all(0.5 <= v <= 10 for v in ctrl),
       "normalised slope differences in [%.2f, %.2f], inside [1/2, 2N] with N=5. Control without the term i*q: max %.1e"
       % (min(vals), max(vals), max(abs(v) for v in ctrl)))

# ---------------------------------------------------------------- covering lemma
def words(N, mm):
    g = np.indices((N,)*mm).reshape(mm, -1)
    return [g[l] for l in range(mm)]

def coverage(N, mm, m, tilt, eps, seed, nq=6, box=(0.31, 0.36)):
    """Mean over sampled q of |E cap I|/|I| with I=box, E = union of [P-rho,P+rho], P = max over t of p."""
    F = Family(N, eps, seed, np, tilt); lam = F.lam; W = words(N, mm); rho = (N*(lam-2*eps))**(-float(mm))
    rng = np.random.default_rng(seed); out = []
    for q in rng.random(nq):
        lo, hi = box; cs = []
        for idx in range(len(W[0])):
            w = [int(u[idx]) for u in W]
            base = sum(tilt*w[h]*q*lam**(mm-1-h) for h in range(mm))
            k = np.arange(np.floor(lo*lam**mm+base)-2-2*eps*lam**mm, np.ceil(hi*lam**mm+base)+3+2*eps*lam**mm)
            P = [F.solve(w, k, t, q, m, sweeps=14)[2] for t in (-0.02, 0.0, 0.02)]
            A = (P[0]+P[2]-2*P[1])/2; B = (P[2]-P[0])/2
            cs.append(P[1]-B*B/(4*A))                  # vertex of the parabola through three values of t
        c = np.sort(np.concatenate(cs)); a, b = np.clip(c-rho, lo, hi), np.clip(c+rho, lo, hi)
        prev = np.concatenate([[lo], np.maximum.accumulate(b)[:-1]])
        out.append(np.sum(np.clip(b-np.maximum(a, prev), 0, None))/(hi-lo))
    return float(np.mean(out))

cov = [coverage(5, 2, 3, 1, 0.0, 1), coverage(5, 2, 3, 1, 1e-3, 2), coverage(8, 2, 3, 1, 1e-3, 3), coverage(5, 3, 4, 1, 1e-3, 4, nq=2, box=(0.31, 0.32))]
cc = [coverage(5, 2, 9, 0, 0.0, 1), coverage(5, 3, 9, 0, 0.0, 1, nq=2, box=(0.31, 0.32))]
report(4, min(cov) > 0.4 and max(cc) < 0.1, "covered share of a test interval: %s. Control without the term i*q: %s"
       % (", ".join("%.2f" % c for c in cov), ", ".join("%.3f" % c for c in cc)))

# ---------------------------------------------------------------- exponent
e5 = exponent_above(10, Fr(1, 100), 7000, Fr(57, 100)) and constants_ok(2**10, 2**12, 2**13, Fr(1, 2**7000))
e5 &= 5*Fr(1, 2**7000) <= Fr(1, 2**6000)                # gives (5 eps)^(1/100) <= 2^-60 = (4D)^-4
e5 &= all((Fr(2*j+2, 3*j+8) > Fr(1, 2)) == (j >= 5) and Fr(2*j+2, 3*j+8) < Fr(2, 3) for j in range(3, 2000))
e5 &= Fr(2, 3)-Fr(2*1999+2, 3*1999+8) < Fr(1, 1000)
e5 &= not exponent_above(4, Fr(1, 100), 7000, Fr(1, 2))  # control: N=16 is too small
report(5, e5, "N=2^10, r=1/100, eps=2^-7000 meets the explicit conditions and gives s_*>0.57. Limit value of s_* for N=2^j is (2j+2)/(3j+8) -> 2/3")

sys.exit(0 if all(OK.get(i) for i in range(1, 6)) else 1)
E
cd out; time python3 -I verify.py 2>&1 | tail -20

description:
Write the checker and run it

timeout:
900000
````

### TOOL RESULT  2027-01-02T10:12:19

````
CLAIM 1: PASS  explicit one-step inequalities of the proof hold for eps=1/1000, N=5..199 and N=2^8..2^39. Controls fail as they must
CLAIM 2: PASS  window lemma on 6 random perturbed families, log10(length/lower bound) from 2.4 to 2.8
CLAIM 3: PASS  normalised slope differences in [1.00, 3.14], inside [1/2, 2N] with N=5. Control without the term i*q: max 3.8e-06
CLAIM 4: PASS  covered share of a test interval: 0.73, 0.85, 0.80, 0.92. Control without the term i*q: 0.080, 0.016
CLAIM 5: PASS  N=2^10, r=1/100, eps=2^-7000 meets the explicit conditions and gives s_*>0.57. Limit value of s_* for N=2^j is (2j+2)/(3j+8) -> 2/3

real	0m40.991s
user	0m40.931s
sys	0m0.032s
````

### TOOL CALL Bash  2027-01-02T10:15:01

````
command:
cd /WORK/out; cat > proof.md <<'E'
# Every family in an open set has infinitely many sinks on a parameter set of codimension below 1/2

## 0. Statement

For a smooth family $f=(f_\pi)_{\pi\in P}$ of self-maps of $M$ let $Q(f)$ be the set of parameters at which $f_\pi$ has infinitely many distinct attractors, each with a basin of positive volume.

**Theorem.** Let $M$ be a compact smooth surface, let $P$ be a compact smooth manifold of dimension $d\ge 2$, and let $s<2/3$. There is a nonempty set $U$ of smooth families $P\times M\to M$, open in the $C^2$ topology (hence in the $C^\infty$ topology), such that **every** $f\in U$ satisfies
$$\dim_H Q(f)\ \ge\ d-1+s .$$
The attractors are attracting periodic orbits.

With $1/2<s<2/3$ this gives $\dim_H Q(f)>d-1/2$ for every $f\in U$, which is the property asked for. The codimension can be made smaller than $1/3+\eta$ for every $\eta>0$.

**Idea.** A period-$n$ sink occupies a parameter window of length about $D^{-2n}$ divided by the speed at which the fold value moves with the parameter. An orbit that is first contracted to a point depending on the parameter and then expanded in a second direction has an exponentially large speed. For a fixed parameter the density of sinks does not change, but the windows are much shorter and much more numerous, which raises the dimension. The difficulty is that windows of different itineraries could coincide for a badly chosen perturbation. A second parameter $q$ makes the window curves of different itineraries cross transversally, for every perturbation. This is why $d\ge2$ is used.

**Conventions.** $N\ge 5$ is an integer, $\lambda=4N$, $D=8N$. So $\lambda\ge20$ and $D=2\lambda$. $r\in(0,1)$ and $\varepsilon\in(0,1/1000]$ are fixed later in the order $N$, $r$, $\varepsilon$. Put $\lambda_\pm=\lambda\pm2\varepsilon$ and $D_\pm=D\pm2\varepsilon$. $C$ is a constant that depends only on $N$, and $C_a$ is an absolute constant. Both may change from line to line. They never depend on $\varepsilon$, on the length of the orbit, on the itinerary, on the parameters, or on the family. $O(x)$ means a quantity of absolute value at most $C_a x$. $\mathbb T=\mathbb R/\mathbb Z$.

## 1. The model and the open set

Coordinates are $(x,y)\in(-2,3)\times\mathbb T$ for phase space and $(p,q,\hat q)\in\mathbb T\times[0,1]\times[0,1]^{d-2}$ for parameters. Let $\xi_i=0.6+0.3\,i/N$ and $I_i=[\xi_i,\xi_i+0.2/N]$ for $i=0,\dots,N-1$. The model maps are

* $A(x,y)=(2x,\ p)$ on $K_A=[-\frac12,\frac12]\times\mathbb T$,
* $B_i(x,y)=(\frac12+D(x-\xi_i),\ \lambda y+i\,q)$ on $K_i=I_i\times\mathbb T$,
* $C(x,y)=(y-\frac12+(x-\frac32)^2,\ p)$ on $K_C=[\frac32-\frac1{20},\frac32+\frac1{20}]\times[\frac14,\frac34]$.

The sets $K_A,K_0,\dots,K_{N-1},K_C$ are compact and pairwise disjoint, since $I_i\subset[0.6,0.9]$ and the gaps between the $I_i$ have length $0.1/N$. Let $K$ be their union. $B_i$ maps $I_i$ onto $[0.5,2.1]$ in the $x$ coordinate. All images lie in $[-1,2.1]\times\mathbb T$.

*Transfer to $M$ and $P$.* Let $\iota(x,y)=\frac{x+3}{6}(\cos2\pi y,\sin2\pi y)$. It embeds $(-2,3)\times\mathbb T$ into the open unit disc $\mathbb B\subset\mathbb R^2$. Identify $\mathbb B$ with a disc in a chart of $M$. Since $d\ge2$, the manifold $\mathbb T\times[0,1]^{d-1}$ embeds into a ball of $\mathbb R^d$, so we may identify it with a compact subset $V$ of a chart of $P$. The model is given by smooth formulas on a neighbourhood of $K\times V$, with values in $\mathbb B$. Multiply it, as an $\mathbb R^2$-valued map, by a smooth cutoff function with values in $[0,1]$ that equals 1 near $K\times V$. The product has values in $\mathbb B$ because $\mathbb B$ is star-shaped about 0. Extended by 0 it is a smooth family $f^\circ:P\times M\to M$ that coincides with the model near $K\times V$.

*The open set.* $U=U_\varepsilon$ is the set of smooth families $f$ such that for parameters in $V$ the set $K$ is mapped into the annulus $(-2,3)\times\mathbb T$, and there $f=f^\circ+\varphi$ in the coordinates above, where
$$|\varphi|<\varepsilon,\quad \|D\varphi\|<\varepsilon,\quad\|D^2\varphi\|<\varepsilon\quad\text{on }K\times V .$$
Derivatives are taken in all variables $(x,y,p,q,\hat q)$, and $\varphi$ is $\mathbb R^2$-valued. $U$ contains $f^\circ$ and is open in the $C^2$ topology, because $K\times V$ is compact. Write $\varphi=(\varphi^x,\varphi^y)$. We fix $f\in U$ and also fix $\hat q$, and do not write $\hat q$ any more. All estimates are uniform in $\hat q$.

We use lifts $y\in\mathbb R$, $p\in\mathbb R$. Then $\varphi$ is 1-periodic in $p$, and 1-periodic in $y$ on $K_A$ and $K_i$. On $K_C$ we take $y\in[\frac14,\frac34]$.

## 2. Closed orbits with a given itinerary

For $m'\ge1$ let $m=\lceil r m'\rceil+2$ and $n=1+m+m'$. A word is $w=(i_1,\dots,i_{m'})\in\{0,\dots,N-1\}^{m'}$. Let $F_0=C+\varphi$, $F_j=A+\varphi$ for $1\le j\le m$, and $F_{m+l}=B_{i_l}+\varphi$ for $1\le l\le m'$. Write $X_j=(x_j,y_j)$.

**Lemma 1.** For every $w$, $k\in\mathbb R$, $q\in[0,1]$ and $t\in[-\frac1{20},\frac1{20}]$ there is exactly one solution $(X_0,\dots,X_{n-1},p)$, $p\in\mathbb R$, of
$$X_{j+1}=F_j(X_j)\ (0\le j\le n-1),\qquad X_n:=X_0+(0,k),\qquad x_0=\tfrac32+t,$$
with $|x_j|\le0.24$ for $1\le j<m$, $0.25\le x_m\le0.46$, $x_{m+l}\in I_{i_l}$ for $1\le l\le m'$, and $y_0\in[\frac14,\frac34]$. It depends smoothly on $(t,k,q,\hat q)$. Its derivatives satisfy

| direction | $\lvert\dot x_j\rvert$, $1\le j<n$ | $\lvert\dot y_j\rvert$ | $\lvert\dot p\rvert$ |
|---|---|---|---|
| $\partial_t$ | $\le\frac12$ | $\le1$ | $\le\frac23$ |
| $\partial_k$ | $\le\frac14$ | $\le\frac12$, and $\lvert\dot y_0\rvert\le\frac13$ | $\le\frac13$ |
| $\partial_q$ | $\le1.3$ | $\le2.6$ | $\le1.8$ |

*Proof.* Write the system as a fixed point equation $u=\Phi(u)$ for $u=(x_1,\dots,x_{n-1},y_0,\dots,y_{n-1},p)$, where $\varphi$ is always evaluated at the point that is mapped:

1. $y_0=\frac12+x_1-t^2-\varphi^x(X_0)$,
2. $y_1=p+\varphi^y(X_0)$ and $y_{j+1}=p+\varphi^y(X_j)$ for $1\le j<m$,
3. $p=y_{m+1}-\varphi^y(X_m)$,
4. $x_j=\frac12(x_{j+1}-\varphi^x(X_j))$ for $1\le j\le m$,
5. $x_{m+l}=\xi_{i_l}+\frac1D(x_{m+l+1}-\varphi^x(X_{m+l})-\frac12)$ for $1\le l\le m'$, with $x_n=\frac32+t$,
6. $y_{m+l}=\frac1\lambda(y_{m+l+1}-i_lq-\varphi^y(X_{m+l}))$ for $1\le l\le m'$, with $y_n=y_0+k$.

*The box is mapped strictly into itself.* In (5) the value $x_{m+l+1}$ lies in $[0.6,0.9]\cup[1.45,1.55]$, so $x_{m+l+1}-\varphi^x\in(0.5,2.1)$ and $x_{m+l}$ is in the interior of $I_{i_l}$. In (4) $x_{m+1}\in[0.6,0.9]$ gives $x_m\in(0.25,0.46)$, then $|x_{m-1}|\le\frac12(0.46+\varepsilon)<0.24$, and $|x_j|\le\frac12(0.24+\varepsilon)<0.24$ for smaller $j$. In (1) $|y_0-\frac12|\le0.24+\frac1{400}+\varepsilon<\frac14$. The variables $y_1,\dots,y_{n-1},p$ range over $\mathbb R$.

*Contraction.* Use the norm
$$\|u\|=\max\{|x_j|,\ \tfrac34|y_0|,\ \tfrac12|y_j|\,(1\le j\le m),\ |y_j|\,(m<j<n),\ \tfrac34|p|\}.$$
If $\|\dot u\|\le1$, then $|(\dot x_j,\dot y_j,\dot p)|\le(1+4+\frac{16}9)^{1/2}\le3$, so each $\varphi$ term changes by at most $3\varepsilon$. The six groups of equations give, in the weighted norm, at most
$$\tfrac34(1+3\varepsilon),\quad\tfrac12(\tfrac43+3\varepsilon),\quad\tfrac34(1+3\varepsilon),\quad\tfrac12(1+3\varepsilon),\quad\tfrac1D(1+3\varepsilon),\quad\tfrac1\lambda(\tfrac43+3\varepsilon).$$
All are at most $\frac45$. The box is convex, so $\Phi$ is a contraction with constant $\frac45$. This gives existence and uniqueness. The fixed point is interior and $I-D\Phi$ is invertible, so the implicit function theorem gives smoothness.

*Derivatives.* $\|\dot u\|\le5\|\dot\Phi\|$, where $\dot\Phi$ is the explicit derivative in the chosen direction. For $\partial_t$ it is at most $\max\{\frac34(\frac1{10}+\varepsilon),\frac12\varepsilon,\frac1D\}\le\frac1{10}$. For $\partial_k$ it is at most $\frac1\lambda\le\frac1{20}$. For $\partial_q$ it is at most $\max\{\frac1\lambda(N-1+\varepsilon),\varepsilon\}\le0.26$. The table follows from the weights. $\square$

For integer $k$ the solution is a periodic orbit of $f_{p,q}$ on $(-2,3)\times\mathbb T$. Its minimal period is $n$, because $X_0$ is the only one of $X_0,\dots,X_{n-1}$ in $K_C$. Denote the last component by $p_w(t,k,q)$. Real values of $k$ are only used as a tool. By periodicity of $\varphi$ in $p$ and uniqueness,
$$p_w(t,k+\lambda^{m'},q)=p_w(t,k,q)+1 . \tag{2.1}$$
Indeed, adding 1 to $p$ and to $y_1,\dots,y_{m+1}$, and $\lambda^{l-1}$ to $y_{m+l}$, gives the solution for $k+\lambda^{m'}$.

## 3. Cocycles along an orbit

Fix a solution from Lemma 1. $DF_j$ means the derivative in $(x,y)$ at $X_j$. Each entry of $DF_j$ differs from the entry of the model by at most $\varepsilon$, and so does each row and column in norm. Let $e_x,e_y$ be the unit vectors.

**Lemma 2.** Put $\sigma_1=0$ and let $\sigma_{j+1}$ be the slope of $DF_j(1,\sigma_j)^T$ for $1\le j<n$. Put $\tau_n=0$ and let $(1,\tau_{j+1})DF_j$ be proportional to $(1,\tau_j)$ for $1\le j<n$. Then $|\sigma_j|\le\varepsilon$ and $|\tau_j|\le\varepsilon$. With $\eta_j=(-\sigma_j,1)$ we have
$$\eta_{j+1}DF_j=\theta_j\eta_j,\qquad(1,\tau_{j+1})DF_j=\alpha_j(1,\tau_j),$$
where $|\theta_j|\le2\varepsilon$, $|\alpha_j-2|\le2\varepsilon$ for $j\le m$, and $|\theta_j-\lambda|\le2\varepsilon$, $|\alpha_j-D|\le2\varepsilon$ for $j>m$.

*Proof.* Let $|\sigma|\le\varepsilon$. Then $|(1,\sigma)|\le1.01$. For $j\le m$ the new slope is at most $1.01\varepsilon/(2-1.01\varepsilon)\le\varepsilon$. For $j>m$ it is at most $(\lambda\varepsilon+1.01\varepsilon)/(D-1.01\varepsilon)\le\varepsilon$ because $D=2\lambda\ge40$. The same estimates hold for rows, so they bound $\tau_j$. The row $\eta_{j+1}DF_j$ annihilates $(1,\sigma_j)^T$, so it is a multiple of $\eta_j$, and the factor is $\theta_j=\eta_{j+1}DF_je_y$. The factor $\alpha_j$ is $(1,\tau_{j+1})DF_je_x$. The bounds follow from $|\sigma_{j+1}|,|\tau_{j+1}|\le\varepsilon$. $\square$

Let $G=DF_{n-1}\cdots DF_1$, $a=\prod_{j=1}^{n-1}\alpha_j$, $\Theta=\prod_{j=1}^{n-1}\theta_j$ and $\mathcal M=Df^n(X_0)=G\,DF_0$. Then
$$a\ge D_-^{m'},\qquad a\le3^mD_+^{m'},\qquad|\Theta|\le(2\varepsilon)^m\lambda_+^{m'} .\tag{3.1}$$

**Lemma 3.** $T:=\operatorname{Tr}\mathcal M=a\,h+R$ with $h=(1,\tau_1)DF_0(1,\sigma_n)^T$ and $R=\Theta\,e_y^TDF_0e_y$. Also $\det G=a\Theta$. As functions of $t$,
$$|h-2t|\le3\varepsilon,\quad|h'-2|\le\tfrac1{10},\quad|a'/a|\le2\varepsilon n,\quad|R|\le\varepsilon|\Theta|,\quad|R'|\le C_a\,n\,(2\varepsilon)^m\lambda_+^{m'} .$$

*Proof.* Every vector $v$ equals $(1,\sigma_n)^T(e_x^Tv)+e_y(\eta_nv)$. Apply this to the columns of $G$ and use $e_x^TG=(1,\tau_n)G=a(1,\tau_1)$ and $\eta_nG=\Theta\eta_1=\Theta e_y^T$. This gives $G=(1,\sigma_n)^Ta(1,\tau_1)+e_y\Theta e_y^T$, hence the formulas for $\operatorname{Tr}(DF_0G)=T$ and $\det G$. For the model $DF_0$ has rows $(2t,1)$ and $(0,0)$, so $h=2t+\sigma_n+(1,\tau_1)D\varphi(1,\sigma_n)^T$ and $|h-2t|\le\varepsilon+1.01^2\varepsilon\le3\varepsilon$.

Derivatives in $t$. By Lemma 1 $|(\dot X_j,\dot p)|\le2$, so for $j\ge1$ the entries of $DF_j$ have derivatives at most $2\varepsilon$, since the model parts are constant. The slope map $g(\sigma)=(c+b'\sigma)/(a'+b\sigma)$ of a matrix with rows $(a',b)$ and $(c,b')$ has $|\partial_\sigma g|=|\det|/(a'+b\sigma)^2$. This is at most $3\varepsilon/(2-1.01\varepsilon)^2$ for $j\le m$ and at most $((D+\varepsilon)(\lambda+\varepsilon)+\varepsilon^2)/D_-^2\le0.53$ for $j>m$. The explicit dependence on the matrix contributes at most $2\varepsilon$. So $|\sigma_{j+1}'|\le0.53|\sigma_j'|+2\varepsilon$ and $|\sigma_j'|\le5\varepsilon$. In the same way $|\tau_j'|\le5\varepsilon$. Then $|\alpha_j'|\le3\varepsilon$ and $\alpha_j\ge1.99$, which gives $|a'/a|\le2\varepsilon n$. Also $|\theta_j'|\le3\varepsilon$. So $|\Theta'|\le n\cdot3\varepsilon\cdot(2\varepsilon)^{m-1}\lambda_+^{m'}$, where we used that removing one factor $\theta_j$ leaves at least $m-1$ factors of size at most $2\varepsilon$. Finally $h'=2+\sigma_n'+\frac d{dt}[(1,\tau_1)D\varphi(1,\sigma_n)^T]$ differs from 2 by at most $5\varepsilon+2.1\varepsilon+\varepsilon\le\frac1{10}$, and $|R'|\le\varepsilon|\Theta'|+2\varepsilon|\Theta|$. $\square$

**First conditions on $\varepsilon$.** We require
$$(5\varepsilon)^r\le(4D)^{-4}. \tag{3.2}$$
Put $\nu=(5\varepsilon)^{m-1}$. Since $m-1\ge rm'$, (3.2) gives $\nu\le(4D)^{-4m'}$. As $\lambda_+,D_+\le 4D/3$ and $3^m\le27\cdot3^{m'}$, all of the quantities $a|\Theta|$, $|R|$, $|R'|$, $n\lambda_+^{m'}\nu$ and $3^mD_+^{2m'}\nu$ tend to 0 as $m'\to\infty$, uniformly in everything else. "For large $m'$" below means for $m'\ge m'_0$ with $m_0'$ depending only on $N,r,\varepsilon$, unless another dependence is stated.

**Lemma 4 (dependence of $p$ on $k$ and $t$).** Let $\Pi=\prod_{j=m+1}^{n-1}\theta_j\in[\lambda_-^{m'},\lambda_+^{m'}]$. For large $m'$:
$$\tfrac12\Pi^{-1}\le\partial_kp_w\le\tfrac32\Pi^{-1},\qquad|\partial_tp_w|\le\Pi^{-1},\qquad\partial_tp_w>0\text{ at }t=-\tfrac1{20},\quad\partial_tp_w<0\text{ at }t=\tfrac1{20}.$$

*Proof.* Let a dot be the derivative in a direction with $\dot q=0$. Then $\dot X_{j+1}=DF_j\dot X_j+\partial_pF_j\,\dot p$. Put $d_j=\eta_j\dot X_j$. By Lemma 2, $d_{j+1}=\theta_jd_j+\eta_{j+1}\partial_pF_j\,\dot p$. For $1\le j\le m$ the vector $\partial_pF_j$ differs from $e_y$ by at most $\varepsilon$, so $d_{j+1}=\theta_jd_j+(1+O(\varepsilon))\dot p$. Also $d_1=\dot y_1$ and $|\dot y_1|\le1$. Hence $d_{m+1}=(1+O(\varepsilon))\dot p+O((2\varepsilon)^m)$. For $j>m$ the model does not depend on $p$, so $d_{j+1}=\theta_jd_j+O(\varepsilon)\dot p$. Dividing by the products of the $\theta_j\ge\lambda_-$ and summing a geometric series gives
$$d_n=\Pi\,[(1+\kappa)\dot p+\kappa'],\qquad|\kappa|\le7\varepsilon,\quad|\kappa'|\le(2\varepsilon)^m .$$
For $\kappa$ one counts $6\varepsilon$ from the first part and $2\varepsilon/(\lambda_--1)$ from the second. Since $d_n=\dot y_0+\dot k-\sigma_n\dot t$,
$$(1+\kappa)\dot p=\Pi^{-1}(\dot y_0+\dot k-\sigma_n\dot t)-\kappa' . \tag{3.3}$$
By (3.2) $|\kappa'|\,\Pi\to0$. For $\dot k=1$, $\dot t=0$ we have $|\dot y_0|\le\frac13$, and $\frac23/(1+7\varepsilon)>\frac12$, $\frac43/(1-7\varepsilon)<\frac32$. For $\dot t=1$, $\dot k=0$, equation (1) of Lemma 1 gives $\dot y_0=\dot x_1-2t+O(\varepsilon)$ with error at most $2\varepsilon$, and equation (4) gives $|\dot x_j|\le\frac12(|\dot x_{j+1}|+2\varepsilon)$, so $|\dot x_1|\le2^{-m}+2\varepsilon$. Hence $|\dot y_0-\sigma_n+2t|\le2^{-m}+5\varepsilon\le0.02$ for large $m'$. This gives the sign at $t=\pm\frac1{20}$ and the bound $|\partial_tp_w|\le\Pi^{-1}$. $\square$

## 4. Windows of sinks

Define
$$P_w(k,q)=\max_{|t|\le1/20}p_w(t,k,q),\qquad\rho=\rho_{m'}=(N\lambda_-)^{-m'},\qquad\ell=\ell_{m'}=\frac{1}{48\cdot9^{m}\,D_+^{2m'}\lambda_+^{m'}} .$$

**Lemma 5 (window lemma).** For large $m'$, for all $w$, $k\in\mathbb Z$, $q\in[0,1]$, the interval $[P_w(k,q)-\rho,P_w(k,q)]$ contains a closed interval $W_{w,k}(q)$ of length at least $\ell$ such that for every $p\in W_{w,k}(q)$ the map $f_{p,q}$ has an attracting periodic orbit of minimal period $n=1+m+m'$.

*Proof.* *Step 1, $T$ is monotone where it is small.* If $|T|\le2$ then $|ah|\le2+|R|$, and by Lemma 3
$$T'=ah'+\frac{a'}a\,ah+R'\in[1.9a-3\cdot2\varepsilon n-|R'|,\ 2.1a+3\cdot2\varepsilon n+|R'|]\subset[a,3a]$$
for large $m'$, since $a\ge D_-^{m'}$. At $t=\pm\frac1{20}$ we have $\pm h\ge\frac1{10}-3\varepsilon\ge0.09$, so $T(-\frac1{20})<-2$ and $T(\frac1{20})>2$. Hence $T$ takes each value $c\in[-2,2]$ exactly once, and $\{|T|\le2\}$ is an interval on which $T'\ge a$.

*Step 2, the maximum.* By Lemma 4 the maximum of $p=p_w(\cdot,k,q)$ is attained at an interior point $t_*$ with $p'(t_*)=0$. Differentiating $f^n_{p(t)}(X_0(t))=X_0(t)+(0,k)$ gives
$$(I-\mathcal M)\dot X_0=H\,\dot p,\qquad H=\partial_p(f_p^n)(X_0),\quad\dot X_0=(1,\dot y_0)^T .$$
Take the determinant of the matrix with this vector as first column and $(I-\mathcal M)e_y$ as second column. Since $\det[\dot X_0,e_y]=1$,
$$\det(I-\mathcal M)=\dot p\,E,\qquad E=\det[H,\ e_y-\mathcal Me_y] . \tag{4.1}$$
So $\det(I-\mathcal M)=0$ at $t_*$, that is $T(t_*)=1+\det\mathcal M$. Here $|\det\mathcal M|=|a\Theta\det DF_0|\le a|\Theta|\to0$.

*Step 3, the window.* Let $[t_-,t_+]=\{-\frac12\le T\le\frac12\}$. By Step 1 $t_+<t_*$ and $t_*-t_-\le2/a$. By Lemma 4, for $t\in[t_-,t_*]$,
$$0\le P_w(k,q)-p(t)\le\frac2a\,\Pi^{-1}\le2(D_-\lambda_-)^{-m'}\le\rho$$
for large $m'$, because $D_->N$. On $[t_-,t_+]$ we have $\det(I-\mathcal M)=1-T+\det\mathcal M\ge\frac14$. By (4.1) $\dot p$ has no zero there, $p$ is strictly monotone, and $W_{w,k}(q):=p([t_-,t_+])$ is a closed interval. Its length is at least $(t_+-t_-)\cdot\frac1{4\max|E|}\ge\frac1{3\max a}\cdot\frac1{4\max|E|}$.

*Step 4, bound for $E$.* Let $\hat F_j(X,p)=(F_j(X,p),p)$ and $\hat{\mathcal M}=D(\hat F_{n-1}\circ\cdots\circ\hat F_0)$, a product of $3\times3$ matrices. Then $\hat{\mathcal M}e_p=(H,1)$ and $\hat{\mathcal M}e_y=(\mathcal Me_y,0)$. So $|H|\le\|\hat{\mathcal M}\|$, and $|\det[H,\mathcal Me_y]|\le\|\Lambda^2\hat{\mathcal M}\|$, because $\det[H,\mathcal Me_y]$ is a coordinate of $\Lambda^2\hat{\mathcal M}(e_p\wedge e_y)$. The norm of $\Lambda^2$ of a matrix is the product of its two largest singular values. A perturbation of norm at most $\varepsilon$ moves singular values by at most $\varepsilon$. The model matrices have singular values $D,\lambda,1$ for $B_i$, and $2,\sqrt2,0$ for $A$. For $C$ the matrix has rows $(2t,1,0)$, $(0,0,1)$, $(0,0,1)$ and singular values $\sqrt2,\sqrt{1+4t^2}\le1.01$ and 0. So both $\|D\hat F_j\|$ and $\|\Lambda^2D\hat F_j\|$ are at most $(D+\varepsilon)(\lambda+\varepsilon)$ for $B$, at most $(2+\varepsilon)(\sqrt2+\varepsilon)\le3$ for $A$, and at most $2$ for $C$. Hence $|E|\le4\cdot3^m(D_+\lambda_+)^{m'}$. With $a\le3^mD_+^{m'}$ the length of $W_{w,k}(q)$ is at least $\ell$.

*Step 5, sinks.* For $p\in W_{w,k}(q)$ the periodic point $X_0$ has $|T|\le\frac12$ and $|\det\mathcal M|\le\frac14$ for large $m'$. If an eigenvalue had modulus at least 1, the other one would have modulus at most $\frac14$ and $|T|\ge\frac34$, a contradiction. So the orbit is attracting. Its minimal period is $n$ by the remark after Lemma 1. $\square$

An attracting periodic orbit has an open basin. Since $n$ is strictly increasing in $m'$, orbits found for different $m'$ are different attractors. Therefore:

> (4.2) If for given $q$ the number $p$ lies in $\bigcup_{w,k}W_{w,k}(q)$ for infinitely many $m'$, then $(p\bmod1,q)\in Q(f)$.

## 5. Two orbits

Let $S$ and $S'$ be two solutions from Lemma 1 with the same $m'$, with data $(w,t,k,q)$ and $(w',t',k',q')$, such that $w$ and $w'$ have the same first $i-1$ digits, $1\le i\le m'+1$. For $i=m'+1$ this means $w=w'$. Let $\delta$ denote differences, $\delta X_j=X_j-X_j'$ and so on, and put $\vartheta=|\delta p|+|\delta q|$.

**Lemma 6.** For $1\le l\le i$: $|\delta X_{m+l}|\le2D_-^{-(i-l)}+4\lambda_+^{l-1}(\vartheta+\nu)$ when $\varepsilon\le1/(100N)$. Here the factor 4 is replaced by $C$ in general. Moreover $\sum_{j=1}^m(2\varepsilon)^{m-j}|\delta X_j|\le C_a(D_-^{-(i-1)}+\vartheta+m\nu)$.

*Proof.* For $1\le j<m+i$ both orbits use the same map $F_j$. By the mean value theorem on the convex domain of the lift, $\delta X_{j+1}=\bar M_j\delta X_j+v_j\delta p+v_j'\delta q$, where $\bar M_j$ is an average of matrices $DF_j$. So $\bar M_j$ satisfies the same entry bounds, and Lemma 2 applies to the sequence $\bar M_j$ with $\bar\sigma_j,\bar\eta_j,\bar\theta_j$. Put $e_j=\bar\eta_j\delta X_j$. Then $e_1=\delta y_1$, and $|\delta y_1|\le\vartheta(1+\varepsilon)+\varepsilon$ since $|\delta X_0|\le1$. For $j\le m$, $|e_{j+1}|\le2\varepsilon|e_j|+(1+2\varepsilon)\vartheta$, hence $|e_j|\le2\vartheta+(2\varepsilon)^{j-1}$ for $j\le m+1$. For $j=m+l$, $l<i$, we have $|e_{j+1}|\le\lambda_+|e_j|+N\vartheta$, hence
$$|e_{m+l}|\le\lambda_+^{l-1}\Big(2\vartheta+(2\varepsilon)^m+\frac{N\vartheta}{\lambda_+-1}\Big)\le\lambda_+^{l-1}(3\vartheta+\nu).$$
Since $\delta y_j=\bar\sigma_j\delta x_j+e_j$, the first row gives for $j=m+l$, $l<i$, that $|\delta x_j|\le D_-^{-1}(|\delta x_{j+1}|+\varepsilon|e_j|+(N\varepsilon+\varepsilon)\vartheta)$. At $l=i$ we have $|\delta x_{m+i}|\le1$, both for $i\le m'$ and for $i=m'+1$. Iterating backward and using $\lambda_+/D_-\le0.51$,
$$|\delta x_{m+l}|\le D_-^{-(i-l)}+\lambda_+^{l-1}(\vartheta+\nu)\,C_a(N+1)\varepsilon .$$
Together with $|\delta X_j|\le(1+\varepsilon)|\delta x_j|+|e_j|$ this is the first claim. For $j\le m$ the first row has expansion at least $2-2\varepsilon$, so $|\delta x_j|\le1.9^{-(m+1-j)}|\delta x_{m+1}|+4\vartheta+2\varepsilon(2\varepsilon)^{j-1}$. With the bound for $e_j$ we get $|\delta X_j|\le2|\delta x_{m+1}|+7\vartheta+2(2\varepsilon)^{j-1}$. Multiply by $(2\varepsilon)^{m-j}$ and sum. The last term gives $2m(2\varepsilon)^{m-1}\le2m\nu$. $\square$

Now let a dot be $\partial_q$ at fixed $(t,k)$, for each of the two solutions. Let $\Pi_i=\prod_{l=1}^{i-1}\theta_{m+l}$, computed along $S$. So $\Pi_1=1$, $\Pi_{m'+1}=\Pi$ and $\lambda_-^{i-1}\le\Pi_i\le\lambda_+^{i-1}$.

**Lemma 7 (transversality).** There is $\varepsilon_0(N)>0$ such that for $\varepsilon\le\varepsilon_0(N)$ and large $m'$ the following holds.

(a) For $1\le i\le m'+1$: $\ \lambda\Pi_i|\delta\dot p|\le2N+C\,n\lambda_+^i(\vartheta+\nu)$.

(b) Suppose $i\le m'$ and the $i$-th digits differ. Let $g=\pm1$ be the sign of $i_i-i_i'$, the difference of the $i$-th digits of $w$ and $w'$. If $C\,n\lambda_+^i(\vartheta+\nu)\le\frac18$, then $\frac12\le-g\,\lambda\Pi_i\,\delta\dot p\le2N+1$.

(c) If $n\lambda_+^i(\vartheta+\nu)\le1$, then $\Pi_i(S)/\Pi_i(S')\in[e^{-1},e]$.

*Proof.* *The linear recursion.* For $1\le j<m+i$, $\dot X_{j+1}=DF_j\dot X_j+\partial_pF_j\dot p+\partial_qF_j$ on both orbits. Subtract:
$$\delta\dot X_{j+1}=DF_j(S)\,\delta\dot X_j+\partial_pF_j(S)\,\delta\dot p+s_j .$$
Here $s_j$ collects the differences of $DF_j$, $\partial_pF_j$ and $\partial_qF_j$ between $S$ and $S'$, applied to $(\dot X_j',\dot p',1)$. For the model maps these derivatives do not depend on the point, and the digit is the same on both orbits. So only $\varphi$ contributes, and $|s_j|\le C_a\varepsilon(|\delta X_j|+\vartheta)$ by the table in Lemma 1. Let $d_j=\eta_j\delta\dot X_j$ with $\eta_j$ from $S$. Then $d_{j+1}=\theta_jd_j+\eta_{j+1}(\partial_pF_j\delta\dot p+s_j)$ and $|d_1|=|\delta\dot y_1|\le6$. As in Lemma 4, and with Lemma 6,
$$d_{m+1}=(1+O(\varepsilon))\delta\dot p+O(\varepsilon)\big(D_-^{-(i-1)}+\vartheta\big)+O(m\nu)+O(\varepsilon\,C\nu) .$$
For the steps $j=m+l$, $1\le l<i$, divide by $\Pi_{l+1}$ and sum:
$$d_{m+i}=\Pi_id_{m+1}+\sum_{l=1}^{i-1}\frac{\Pi_i}{\Pi_{l+1}}\Big[O(\varepsilon)\delta\dot p+O(\varepsilon)(|\delta X_{m+l}|+\vartheta)\Big].$$
The $\delta\dot p$ terms add up to $O(\varepsilon)\Pi_i\delta\dot p$, because $\Pi_{l+1}\ge\lambda_-^l$. For the others use $\Pi_i/\Pi_{l+1}\le\lambda_+^{i-1-l}$ and Lemma 6. First $\sum_l\lambda_+^{i-1-l}D_-^{-(i-l)}\le\sum_l(\lambda_+/D_-)^{i-l}\le2$. This is the place where $\lambda<D$ is used. Second $\sum_l\lambda_+^{i-1-l}\lambda_+^{l-1}(\vartheta+\nu)\le n\lambda_+^{i-1}(\vartheta+\nu)$. The first term $\Pi_id_{m+1}$ contains $\Pi_iD_-^{-(i-1)}\le1$. Altogether
$$|\Pi_i\delta\dot p-d_{m+i}|\le C_a\varepsilon(1+\Pi_i|\delta\dot p|)+C\,n\lambda_+^{i-1}(\vartheta+\nu) . \tag{5.1}$$

*The size of $d_{m+i}$.* We have $d_{m+i}=\delta\dot y_{m+i}-\sigma_{m+i}\delta\dot x_{m+i}=\delta\dot y_{m+i}+O(\varepsilon)$. Differentiating equation (6) of Lemma 1, $\dot y_{m+l}=\lambda^{-1}(\dot y_{m+l+1}-i_l+O(\varepsilon))$ with $\dot y_n=\dot y_0$. From equations (1) and (4), $|\dot y_0|\le|\dot x_1|+O(\varepsilon)\le2^{1-m}+O(\varepsilon)$. Hence for $i\le m'$
$$-\lambda\,\delta\dot y_{m+i}=(i_i-i_i')+\sum_{h=i+1}^{m'}\lambda^{-(h-i)}(i_h-i_h')+O(\varepsilon)+O(2^{-m}) .$$
The sum has absolute value at most $(N-1)/(\lambda-1)=(N-1)/(4N-1)<\frac14$, and $1\le|i_i-i_i'|\le N-1$ when these digits differ. So $-g\lambda d_{m+i}$ lies in $[\frac34-C\varepsilon-C_a2^{-m},\ N+C\varepsilon+C_a2^{-m}]$. For $i=m'+1$ we have $d_n=\delta\dot y_0$ and $\lambda|d_n|\le C(\varepsilon+2^{-m})$.

*Conclusion.* Multiply (5.1) by $\lambda$. If $\varepsilon\le\varepsilon_0(N)$ and $m'$ is large, all terms with $\varepsilon$ and $2^{-m}$ together change the bounds by at most $\frac18$ plus a relative error of at most $\frac1{100}$. This gives (a) and (b). In (a) the case of equal $i$-th digits is included, since then $\lambda|\delta\dot y_{m+i}|\le\frac14+C\varepsilon+C_a2^{-m}$.

*Part (c).* $\theta_j$ is a smooth function of the entries of $DF_j$ and of $\sigma_{j+1}$, so $|\delta\theta_j|\le C_a\varepsilon(|\delta X_j|+\vartheta+|\delta\sigma_{j+1}|)$ for $j>m$. As in Lemma 3, $|\delta\sigma_{j+1}|\le0.53|\delta\sigma_j|+C_a\varepsilon(|\delta X_j|+\vartheta)$, and $|\delta\sigma_{m+1}|\le2\varepsilon$. Summing over $j=m+l$, $l<i$, and using Lemma 6, $|\log\Pi_i(S)-\log\Pi_i(S')|\le C\varepsilon(1+n\lambda_+^{i}(\vartheta+\nu))\le1$ for $\varepsilon\le\varepsilon_0(N)$. $\square$

**Derivatives of $P_w$.** For fixed $k$ the function $q\mapsto P_w(k,q)$ is a maximum of smooth functions with derivatives at most 2 in absolute value. So it is Lipschitz with constant 2. Where it is differentiable, its derivative equals $\partial_qp_w(t_*,k,q)$ for each maximizer $t_*$, because $P_w(k,\cdot)-p_w(t_*,k,\cdot)\ge0$ vanishes at the given $q$. We always use the solution $S_{w,k}(q)$ with data $(w,t_*,k,q)$. Its parameter is $p=P_w(k,q)$. So Lemma 7 gives bounds for the derivatives of differences $P_w(k,q)-P_{w'}(k',q)$ at almost every $q$, with $\vartheta=|P_w(k,q)-P_{w'}(k',q)|$.

## 6. The enlarged windows fill a fixed share of every square

Put $\omega=\log(\lambda_+/\lambda_-)$. The last conditions on $\varepsilon$ are $\varepsilon\le\min(\varepsilon_0(N),\frac1{100N})$ and $\omega\le\frac1{100}\log N$. Let $E_{m'}\subset\mathbb R\times[0,1]$ be the set of $(p,q)$ with $|p-P_w(k,q)|\le\rho_{m'}$ for some word $w$ of length $m'$ and some $k\in\mathbb Z$. It is closed, and by (2.1) it is 1-periodic in $p$.

**Proposition 8.** There is $c=c(N)>0$ such that for every square $B=I\times I'\subset\mathbb R\times[0,1]$ with side at most 1 there is $m_0'(B)$ with $|E_{m'}\cap B|\ge c|B|$ for all $m'\ge m'_0(B)$.

*Proof.* Let $g_{w,k}(q)=P_w(k+1,q)-P_w(k,q)$. By Lemma 4
$$g_-\le g_{w,k}(q)\le g_+,\qquad g_-=\tfrac12\lambda_+^{-m'},\quad g_+=\tfrac32\lambda_-^{-m'},\qquad g_+/g_-=3e^{\omega m'} .$$
Note $\rho/g_-\to0$ exponentially, because $\omega<\log N$. In particular $2\rho<g_-/8$ for large $m'$. Also $n\lambda_+^{m'}(\rho+\nu)\to0$. In this proof "large $m'$" may depend on $B$. The constant $C$ does not. Define
$$\Psi(p,q)=\sum_w\sum_{k\in\mathbb Z}g_{w,k}(q)\,\mathbf 1\{|p-P_w(k,q)|\le\rho\}.$$
$\Psi$ vanishes outside $E_{m'}$, so the Cauchy-Schwarz inequality gives $|E_{m'}\cap B|\ge(\int_B\Psi)^2/\int_B\Psi^2$.

*First moment.* For fixed $q$ and $w$ the spacings $g_{w,k}(q)$ with $[P_w(k,q)-\rho,P_w(k,q)+\rho]\subset I$ add up to at least $|I|-2\rho-2g_+\ge\frac12|I|$. So $\int_B\Psi\ge N^{m'}\cdot2\rho\cdot\frac12|B|=\rho N^{m'}|B|$.

*Second moment, diagonal part $w=w'$.* Terms with $k\ne k'$ vanish because $2\rho<g_-$. The terms $k=k'$ give at most $\sum_w2\rho\,g_+\int_{I'}\sum_kg_{w,k}\,dq\le2\rho N^{m'}g_+\cdot2|B|$, where the sum is over $k$ with $P_w(k,q)$ within $\rho$ of $I$. Since $\lambda_-^{-m'}=\rho N^{m'}$, this is at most $6\rho^2N^{2m'}|B|$.

*Second moment, $w\ne w'$.* Let $i\le m'$ be the first digit at which they differ. There are at most $N^{2m'-i+1}$ ordered pairs with a given $i$. Fix such a pair, and $k,k'\in\mathbb Z$. Put $\Delta(q)=P_w(k,q)-P_{w'}(k',q)$ and $J=J_{k,k'}=\{q\in I':|\Delta(q)|\le2\rho,\ \operatorname{dist}(P_w(k,q),I)\le\rho\}$. The contribution of $(k,k')$ to $\int_B\Psi^2$ is at most $2\rho\int_Jg_{w,k}g_{w',k'}dq$. We bound
$$\Sigma_{w,w'}=\sum_{k,k'}\int_{J_{k,k'}}g_{w,k}(q)\,g_{w',k'}(q)\,dq .$$
After exchanging the direction of the $q$-axis if necessary we may assume $g=-1$ in Lemma 7(b), so that $\Delta'>0$ there. By Lemma 7(b) with $\vartheta=|\Delta|<3\rho$, $\Delta'\ge1/(2\lambda\Pi_i)>0$ almost everywhere on the open set $\{|\Delta|<3\rho\}$. A component of this set is therefore crossed from $-3\rho$ to $3\rho$, and after leaving it at the right end $\Delta$ cannot return to values below $3\rho$, because a return would enter a component at its left end with the value $3\rho$. So $\{q\in I':|\Delta|\le2\rho\}$ is an interval. We call this fact (i). For a given $(w,k)$ at most $C/g_-$ values of $k$ have a curve $P_w(k,\cdot)$ that comes within $1$ of $I$ over $I'$, since these curves vary by at most 2. We call this fact (ii).

*Case 1, $i\le m'/4$.* Let $q_0\in J$, let $\Lambda=\Pi_i(S_{w,k}(q_0))\le\lambda_+^{m'/4}$, $g_0=g_{w,k}(q_0)$, $g_0'=g_{w',k'}(q_0)$ and $L=\lambda\Lambda g_0'/(8e(2N+1))$. For $|q-q_0|\le L$ the solutions $S_{w,k}(q)$ and $S_{w,k}(q_0)$ have $\vartheta\le3L$, and $n\lambda_+^{i}L\le C n\lambda_+^{m'/2}g_+\to0$. So Lemma 7(c) gives $\Pi_i(S_{w,k}(q))\in[e^{-1}\Lambda,e\Lambda]$. As long as $|\Delta|\le g_+$, Lemma 7(b) applies, since $n\lambda_+^{m'/4}(g_++\nu)\to0$, and gives
$$\frac1{2e\lambda\Lambda}\le\Delta'(q)\le\frac{e(2N+1)}{\lambda\Lambda} . \tag{6.1}$$
On $[q_0,q_0+L]$ this implies $-2\rho+\frac{q-q_0}{2e\lambda\Lambda}\le\Delta(q)\le2\rho+\frac18g_0'<\frac12g_0'$, and in particular the assumption $|\Delta|\le g_+$ persists. The spacings are almost constant on this scale: by Lemma 7(a) with $w=w'$, $i=m'+1$ and $\vartheta\le g_+$, for almost every $q$
$$|g_{w,k}'(q)|\le C\,\frac{1+n\lambda_+^{m'+1}(g_++\nu)}{\lambda_-^{m'}}\le C\,n\,e^{2\omega m'}g_-,$$
and the same for $w'$. Since $L\le C\lambda_+^{m'/4}g_+$, both spacings change by a factor in $[\frac12,2]$ at most when $|q-q_0|\le L$. Also $|J|\le4\rho\cdot2e\lambda\Lambda\le L$ for large $m'$, by fact (i) and (6.1). So
$$\int_Jg_{w,k}g_{w',k'}dq\le|J|\,2g_0\,2g_0'\le32e\,\lambda\Lambda\rho\,g_0g_0'\le C\rho\,L\,g_0 . \tag{6.2}$$

*Regular $k'$.* Suppose $[q_0,q_0+L]\subset I'$ for some $q_0\in J$. Let
$$Z_{k'}=\{q\in I':P_{w'}(k',q)\le P_w(k,q)<P_{w'}(k'+1,q)\}.$$
For fixed $k$ these sets are disjoint for different $k'$. By the two-sided bound for $\Delta$ and $g_{w',k'}(q)\ge\frac12g_0'$, the set $Z_{k'}$ contains $[q_0+4e\lambda\Lambda\rho,q_0+L]$, which has length at least $L/2$. So the right side of (6.2) is at most $C\rho\int_{Z_{k'}\cap[q_0,q_0+L]}g_{w,k}(q)dq$. On this set $P_w(k,q)$ stays within $\rho+2L$ of $I$. Sum over $k'$ and then over $k$:
$$\sum_{\text{regular}}\int_J\cdots\le C\rho\int_{I'}\sum_{k:\,\operatorname{dist}(P_w(k,q),I)\le\rho+2L_{\max}}g_{w,k}(q)\,dq\le C\rho\cdot2|I||I'| ,$$
since $L_{\max}=C\lambda_+^{m'/4}g_+\to0$.

*Exceptional $k'$.* Otherwise the right end point $q_e$ of $I'$ lies in $[q_0,q_0+L]$, so $\Delta(q_e)\in[-2\rho,\frac12g_+]$. For given $k$ this holds for at most $g_+/g_-+2\le Ce^{\omega m'}$ values of $k'$. Each contributes at most $|J|g_+^2\le C\lambda_+^{m'/4}\rho g_+^2$. By fact (ii) the total is at most $C e^{\omega m'}\lambda_+^{m'/4}\rho\,g_+^2/g_-\le C\rho\,e^{3\omega m'}\lambda_+^{m'/4}\lambda_-^{-m'}$, which is at most $\rho|B|$ for large $m'$. So $\Sigma_{w,w'}\le C\rho|B|$ in Case 1.

*Case 2, $m'/4<i\le m'$.* By fact (i) and Lemma 7(b), $|J|\le4\rho\cdot2\lambda\lambda_+^{i-1}$. Let $u=\frac12g_-$. Fix $k$ and let $J_{k,k'}\neq\emptyset$, $q_0\in J_{k,k'}$. Move to the right from $q_0$. $\Delta$ cannot fall below $-2\rho$, because $\Delta'>0$ when $|\Delta|<3\rho$. Either $\Delta$ reaches $u$ inside $I'$, or $\Delta(q_e)\in[-2\rho,u)$ at the right end point. The second alternative holds for at most 2 values of $k'$. In the first alternative the set $\{q\in I':0\le\Delta(q)<u\}$ has measure at least $(u-2\rho)/\max|\Delta'|$, where by Lemma 7(a) with $\vartheta\le u$
$$|\Delta'|\le\frac{2N+Cn\lambda_+^i(u+\nu)}{\lambda\lambda_-^{i-1}}\le C\,n\,\lambda_-^{-(i-1)} .$$
These sets are disjoint for different $k'$, because $u<g_-$. So the number of $k'$ with $J_{k,k'}\ne\emptyset$ is at most $C\,n\,\lambda_-^{-(i-1)}/g_-+2$. With fact (ii),
$$\Sigma_{w,w'}\le\frac C{g_-}\cdot\Big(\frac{C\,n}{\lambda_-^{i-1}g_-}+2\Big)\cdot C\rho\lambda_+^{i-1}g_+^2\le C\,n\,\rho\,e^{4\omega m'} .$$
Here we used $g_+^2/g_-^2=9e^{2\omega m'}$, $\lambda_+^{i-1}/\lambda_-^{i-1}\le e^{\omega m'}$ and $\lambda_+^{i-1}g_+^2/g_-\le Ce^{2\omega m'}$.

*Summation.* Case 1 pairs contribute at most $N^{2m'}\cdot2\rho\cdot C\rho|B|$. Case 2 pairs contribute at most
$$\sum_{i>m'/4}N^{2m'-i+1}\cdot2\rho\cdot Cn\rho e^{4\omega m'}\le C\rho^2N^{2m'}\,n\,e^{4\omega m'}N^{-m'/4}\le\rho^2N^{2m'}|B|$$
for large $m'$, since $4\omega<\frac14\log N$. With the diagonal part, $\int_B\Psi^2\le C\rho^2N^{2m'}|B|$. So $|E_{m'}\cap B|\ge(\rho N^{m'}|B|)^2/(C\rho^2N^{2m'}|B|)=|B|/C$. $\square$

**Corollary 9.** For almost every $q\in[0,1]$, almost every $p\in\mathbb R$ satisfies $(p,q)\in E_{m'}$ for infinitely many $m'$.

*Proof.* Let $A_j$ be the complement of $\bigcup_{m'\ge j}E_{m'}$ in $\mathbb R\times[0,1]$. By Proposition 8 $|A_j\cap B|\le(1-c)|B|$ for every small square $B$. By the Lebesgue density theorem $|A_j|=0$. So $\limsup E_{m'}$ has full measure, and Fubini's theorem gives the claim. $\square$

## 7. Hausdorff dimension

Let
$$s_*=s_*(N,r,\varepsilon)=\frac{\log N+\log\lambda_-}{2\log D_++\log\lambda_++r\log9} .$$
For $\varepsilon\to0$ and $r\to0$ it tends to $\frac{\log N+\log4N}{2\log8N+\log4N}$, and this tends to $\frac23$ as $N\to\infty$. For $N=2^j$ the value is $\frac{2j+2}{3j+8}$. Given $s<\frac23$ with $s>0$ choose $N$, then $r$, then $\varepsilon$ (subject to the conditions above) such that $s_*>s$.

**Mass transference principle** (Beresnevich and Velani, arXiv math/0412141, Theorem 2, for dimension one and the function $x^s$). *Let $B_i=B(c_i,r_i)$ be balls in $\mathbb R$ with $r_i\to0$, $0<s<1$. If $\limsup B(c_i,r_i^s)$ has full Lebesgue measure in every ball, then $\mathcal H^s(B\cap\limsup B_i)=\mathcal H^s(B)=\infty$ for every ball $B$.*

**Proposition 10.** For almost every $q\in[0,1]$, the set $Q_q=\{p\in\mathbb T:(p,q)\in Q(f)\}$ satisfies $\mathcal H^s(Q_q)=\infty$.

*Proof.* Take $q$ as in Corollary 9. For each large $m'$, each $w$, and each $k\in\mathbb Z$ with $|P_w(k,q)|\le m'$ let $B_{w,k}\subset W_{w,k}(q)$ be a closed interval of length exactly $\ell_{m'}$, and let $c_{w,k}$ be its centre. There are finitely many of them for each $m'$, so they form a sequence with radii tending to 0. Since $m\le rm'+3$ and $s<s_*$,
$$\frac{(\ell_{m'}/2)^s}{\rho_{m'}}\ \ge\ c\,\Big(\frac{N\lambda_-}{(9^rD_+^2\lambda_+)^{s}}\Big)^{m'}\to\infty,\qquad c=(96\cdot9^3)^{-s} .$$
So for large $m'$ the ball $B(c_{w,k},(\ell_{m'}/2)^s)$ contains $[P_w(k,q)-\rho,P_w(k,q)+\rho]$, because $c_{w,k}$ is within $\rho$ of $P_w(k,q)$ by Lemma 5. By the choice of $q$ the limsup of the enlarged balls has full measure in $\mathbb R$. The mass transference principle gives $\mathcal H^s([0,1]\cap\limsup B_{w,k})=\infty$. By (4.2) every point of this limsup set projects into $Q_q$, and the projection $[0,1)\to\mathbb T$ is a local isometry. $\square$

**Lemma 11 (slices).** Let $F\subset\mathbb T\times[0,1]^{d-1}$ and suppose $\mathcal H^s(F_v)>0$ for all $v$ in a set of positive measure in $[0,1]^{d-1}$, where $F_v=\{p:(p,v)\in F\}$. Then $\dim_HF\ge d-1+s$.

*Proof.* Suppose $\mathcal H^{d-1+s}(F)=0$. Given $\delta,\kappa>0$ cover $F$ by closed sets $U_i$ of diameter $r_i\le\delta$ with $\sum r_i^{d-1+s}<\kappa$. For each $v$, $\mathcal H^s_\delta(F_v)\le\sum_ir_i^s\mathbf 1\{v\in\operatorname{pr}U_i\}$, and $\operatorname{pr}U_i$ has measure at most $c_dr_i^{d-1}$. So the upper integral of $\mathcal H^s_\delta(F_v)$ over $v$ is at most $c_d\kappa$. As $\kappa$ is arbitrary, $\mathcal H^s_\delta(F_v)=0$ for almost every $v$. Take $\delta=1/j$, $j\to\infty$. Then $\mathcal H^s(F_v)=0$ for almost every $v$, a contradiction. So $\mathcal H^{d-1+s}(F)>0$. $\square$

**End of the proof of the Theorem.** Let $f\in U$. The estimates hold for every fixed $\hat q\in[0,1]^{d-2}$ with the same constants. So for every $\hat q$ and almost every $q$ we have $\mathcal H^s(Q_{(q,\hat q)})=\infty$. The functions $P_w$ are continuous in $(k,q,\hat q)$, so the limsup of the sets $E_{m'}$ in $\mathbb R\times[0,1]^{d-1}$ is a Borel set. The set of $(q,\hat q)$ whose slice of it has full measure is measurable, and by Fubini's theorem it has full measure in $[0,1]^{d-1}$. Lemma 11 gives $\dim_H(Q(f)\cap V)\ge d-1+s$, since the identification of $\mathbb T\times[0,1]^{d-1}$ with $V$ is bi-Lipschitz. $\blacksquare$

## 8. Remarks on scope

1. *What is used.* Only the $C^2$ size of $\varphi$ on $K\times V$ enters. No genericity, no density and no numerical step is used. The smallness of $\varepsilon$ depends on $N$ and $r$ through (3.2), $\varepsilon_0(N)$, and the condition on $\omega$.
2. *Role of the second parameter.* Without the term $iq$ the curves of two different words can stay together for special perturbations. Then the count of distinct windows is not controlled by this method. The case $d=1$ is not treated here. The question asks for the existence of some $M$ and $P$, so it is answered by any $d\ge2$.
3. *The maps are not invertible.* The question is about self-maps, so this is allowed. Diffeomorphisms are not treated.
4. *Limit of the method.* The construction gives codimension larger than $1/3$ only, and no upper bound for $\dim_HQ(f)$ is claimed.
E
grep -n ";" proof.md | head; sed -i 's/The codimension can be made smaller than \$1\/3+\\eta\$ for every \$\\eta>0\$\./The codimension is at most $1-s$, which can be taken as close to $1\/3$ as wished./' proof.md; sed -i 's/The construction gives codimension larger than \$1\/3\$ only, and no upper bound/The bound proved for the codimension is $1-s>1\/3$. No upper bound/' proof.md; grep -n "1-s" proof.md | cut -c1-200

description:
Write the full proof
````

### TOOL RESULT  2027-01-02T10:15:01

````
11:With $1/2<s<2/3$ this gives $\dim_H Q(f)>d-1/2$ for every $f\in U$, which is the property asked for. The codimension is at most $1-s$, which can be taken as close to $1/3$ as wished.
249:4. *Limit of the method.* The bound proved for the codimension is $1-s>1/3$. No upper bound for $\dim_HQ(f)$ is claimed.
````

### TOOL CALL Bash  2027-01-02T10:15:04

````
command:
cd /WORK; T=/TOOLS; (python3 -I $T/list_issues.py PC-2416 | head -5) & (timeout 100 python3 -I $T/list_citing.py 2510.12929 --grep dimension,sinks,attractors,Newhouse 2>&1 | head -25 | cut -c1-220 > /tmp/c1_2416) & (timeout 100 python3 -I $T/list_citing.py 1404.2308 --grep dimension,sinks,attractors,Newhouse 2>&1 | head -25 | cut -c1-220 > /tmp/c2_2416) & wait; cat /tmp/c1_2416; echo ---; cat /tmp/c2_2416; sed -n 622,640p /PAPERS/1404.2308.txt | cut -c1-900

description:
Repeat the public issue and citation searches
````

### TOOL CALL WebSearch  2027-01-02T10:15:04

````
query:
Hausdorff dimension of parameters with infinitely many sinks every family in an open set codimension less than 1/2 Newhouse phenomenon Berger problem

mode:
standard
````

### TOOL CALL WebSearch  2027-01-02T10:15:05

````
query:
thesis OR Zenodo OR github.io "infinitely many sinks" parameter set Hausdorff dimension lower bound multi-parameter families endomorphisms robust 2026

mode:
standard
````

### TOOL RESULT  2027-01-02T10:15:31

````
0 issue(s) name PC-2416
[1]   Done                    ( python3 -I $T/list_issues.py PC-2416 | head -5 )
[2]-  Done                    ( timeout 100 python3 -I $T/list_citing.py 2510.12929 --grep dimension,sinks,attractors,Newhouse 2>&1 | head -25 | cut -c1-220 > /tmp/c1_2416 )
[3]+  Done                    ( timeout 100 python3 -I $T/list_citing.py 1404.2308 --grep dimension,sinks,attractors,Newhouse 2>&1 | head -25 | cut -c1-220 > /tmp/c2_2416 )
== public issues that name 2510.12929: 5
  #20314 2027-01-02  [Solution review] #16263 — PC-2423: Confirmed correct (partial result: generic and almost-every-parameter exclusion of Berger-Bieb  type:solution-review
  #17807 2027-01-01  [PC-2421] Solution: Yes: every integrable surface metric is a C^infinity limit of metrics with positive Liouville entropy  type:solution,no-checker,accepted
  #13278 2026-12-29  [PC-1588] Partial result: McGehee/Shilnikov asymptotics, single-tangency measure bounds, exact Hénon Birkhoff twist, Gorodetski th  type:solution,no-checker,accepted
  #8676 2026-12-26  [PC-8378] Solution: Robust disk model and open density of positive area entropy in the elliptic class of symplectic surface maps  type:solution,no-checker,accepted
  #2751 2026-12-18  [Solution] PC-690: Positive Kolmogorov–Sinai metric entropy for C∞ strictly convex planar billiards arbitrarily close to any nonci  type:solution,checker-failed,accepted
== papers that cite 2510.12929: 4, 0 with dimension/sinks/attractors/newhouse
---
== public issues that name 1404.2308: 1
  #13278 2026-12-29  [PC-1588] Partial result: McGehee/Shilnikov asymptotics, single-tangency measure bounds, exact Hénon Birkhoff twist, Gorodetski th  type:solution,no-checker,accepted
== papers that cite 1404.2308: 8, 4 with dimension/sinks/attractors/newhouse
  2021-09-16  Non-hyperbolicity at large scales of a high-dimensional chaotic system  2109.08080
  2018-11-01  Newhouse Laminations.  1811.00617
  2015-11-23  Generic family with robustly infinitely many sinks  10.1007/s00222-015-0632-6
  2014-11-24  Generic family with robustly infinitely many sinks  1411.6441
$\textup{dim}_{\textup{H}}\,\mathcal{N}\geq\textup{dim}_{\textup{H}}\,\mathcal{I}\geq\frac{1}{2}-C/\log b,$

and, since $b$ can be chosen to be arbitrarily small, Proposition 1.4 (and thus the Main Theorem) is proved.∎

## 3. Conclusions

In this paper we obtained a lower bound on the Hausdorff dimension of the Newhouse parameter set for a family of smooth
dissipative surface diffeomorphisms which nondegenerately unfolds a homoclinic tangency. In order to obtain our lower
bound we take into account a specially designed class of non-simple sinks. It is natural to wonder about the optimal of
our result: since we obtain this bound considering only a very special class of non-simple sinks, one would expect that
the Hausdorff dimension of the Newhouse parameter set could indeed be larger than $1/2$.

In the same spirit, we should mention two works the Hausdorff dimension of related pathological phenomena: [ Lyu98 ]
and [ AM02 ] . The first shows that the Hausdorff dimension of infinitely renormalizable parameters is at least $1/2$
(by focusing only on Misiurewicz renormalization), the second shows that this set has Hausdorff dimension less than $1$.
The latter shows also that the Hausdorff dimension of various other pathological phenomena (inexistence of physical
measures, physical measures supported on expanding Cantor sets, non-ergodic physical measures) is positive.

Our understanding of the topological properties of the Newhouse set are still quite elusive and a more complete
Shell cwd was reset to /WORK
````

### TOOL RESULT  2027-01-02T10:15:35

````
Web search results for query: "thesis OR Zenodo OR github.io "infinitely many sinks" parameter set Hausdorff dimension lower bound multi-parameter families endomorphisms robust 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1404.2308"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2511.12926v3"},{"title":"On the Hausdorff dimension of Newhouse phenomena","url":"https://arxiv.org/pdf/1404.2308"},{"title":"Normal forms and Misiurewicz renormalization for dissipative surface diffeomorphisms","url":"https://arxiv.org/pdf/1404.2235"},{"title":"On the Hausdorff dimension of Newhouse phenomena","url":"https://ar5iv.arxiv.org/html/1404.2308"},{"title":"License: CC Zero","url":"https://arxiv.org/html/2511.12926v3"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2511.12926v3"},{"title":"Generic family with robustly infinitely many sinks","url":"https://arxiv.org/pdf/1411.6441"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1134/S0081543817040010"},{"title":"Non-Hyperbolic Chaotic Dynamics: Renormalization and More","url":"https://arxiv.org/pdf/2511.12926"}]

I ran one search and did not find a thesis, Zenodo record, or github.io page matching a multi-parameter endomorphism lower bound for 2026. The results I found cover related work:

- **Berger and de Simoi (2014):** For a generic one-parameter family unfolding a homoclinic tangency, the Newhouse parameter set has Hausdorff dimension at least 1/2. The Hausdorff dimension of the set of parameters for which the diffeomorphism admits infinitely many periodic sinks is at least 1/2. This is a one-parameter, diffeomorphism result, not a multi-parameter endomorphism one.
- **Earlier bounds:** Wang proved that the Hausdorff dimension of the parameter set of diffeomorphisms admitting an infinite number of periodic simple sinks was bounded below in an earlier result. The same source cites a bound of about 1/4 for the Standard Family.
- **Martens and Palmisano (revised March 2026):** This paper studies wild sets and infinitely many sinks in two-dimensional unfoldings of homoclinic tangencies. Every open neighborhood of f ∈ L contains maps with infinitely many sinks. It is about codimension-1 laminations and does not give a Hausdorff dimension lower bound as far as the excerpts show.

For a thesis or multi-parameter endomorphism result specifically, a search on the author or institution, or on arXiv's math.DS listing, would be the next step.


````

### TOOL RESULT  2027-01-02T10:15:37

````
Web search results for query: "Hausdorff dimension of parameters with infinitely many sinks every family in an open set codimension less than 1/2 Newhouse phenomenon Berger problem"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1404.2308"},{"title":"On the Hausdorff dimension of Newhouse phenomena","url":"https://ar5iv.arxiv.org/html/1404.2308"},{"title":"nyu.edu","url":"https://www.cns.nyu.edu/wanglab/publications/pdf/wang.cmp1990.pdf"},{"title":"On the Hausdorff dimension of Newhouse phenomena","url":"https://arxiv.org/pdf/1404.2308"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1411.6441"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2102.07962"},{"title":"Normal forms and Misiurewicz renormalization for dissipative surface diffeomorphisms","url":"https://arxiv.org/pdf/1404.2235"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2102.08316"},{"title":"Typical coexistence of infinitely many strange attractors","url":"https://arxiv.org/pdf/2102.08316"},{"title":"Berger domains and Kolmogorov typicality of infinitely many invariant circles","url":"https://arxiv.org/pdf/2102.07962"}]

The search turned up the core results on this topic, though none addresses a "codimension less than 1/2" threshold directly.

- **Wang (1990):** Wang showed the simple Newhouse parameter set has strictly positive Hausdorff dimension, in the one-parameter unfolding of a homoclinic tangency with a linear horseshoe. Wang proved that the Hausdorff dimension of the parameter set of diffeomorphisms admitting an infinite number of periodic simple sinks is strictly positive and smaller than 1/2.
- **Berger and De Simoi (2014):** They gave a lower bound for dissipative surface diffeomorphisms. The Newhouse parameter set for a generic family of sufficiently smooth diffeomorphisms (nondegenerately) unfolding a homoclinic tangency has Hausdorff dimension not smaller than 1/2. For strongly dissipative Hénon-like families, the dimension of the simple Newhouse parameter set is close to 1/2 but not greater than 1/2.
- **Berger's generic families (arXiv 1411.6441):** Berger shows that for certain families, a Baire generic set of families has infinitely many sinks for every small parameter. This is stronger than the Lebesgue-almost-every question, which the paper raises as open in general. From Newhouse's works, the answer is positive for k = 0 or d = 0.
- **Berger domains:** Later work extends this to "Berger domains" for parametric families. It is unknown if Berger domains exist for families of diffeomorphisms in dimension m = 2.

The search did not turn up a result tying the 1/2 bound to codimension. The 1/2 figures above come from the one-parameter setting, where the Newhouse set is a subset of a one-dimensional parameter line. If you need the codimension-less-than-1/2 statement specifically, a follow-up search on the Berger–De Simoi paper's body or on "Berger phenomenon codimension Hausdorff" would be the next step.


````

### TOOL CALL Bash  2027-01-02T10:16:32

````
command:
cd /WORK/out; cat > /tmp/fix2416.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
R=[
(r"""$|\delta X_{m+l}|\le2D_-^{-(i-l)}+4\lambda_+^{l-1}(\vartheta+\nu)$ when $\varepsilon\le1/(100N)$. Here the factor 4 is replaced by $C$ in general. Moreover $\sum_{j=1}^m(2\varepsilon)^{m-j}|\delta X_j|\le C_a(D_-^{-(i-1)}+\vartheta+m\nu)$.""",
 r"""$|\delta X_{m+l}|\le2D_-^{-(i-l)}+C\lambda_+^{l-1}(\vartheta+\nu)$. Moreover $\sum_{j=1}^m(2\varepsilon)^{m-j}|\delta X_j|\le C(D_-^{-(i-1)}+\vartheta+m\nu)$."""),
(r"""+\lambda_+^{l-1}(\vartheta+\nu)\,C_a(N+1)\varepsilon .$$""", r"""+C\varepsilon\,\lambda_+^{l-1}(\vartheta+\nu) .$$"""),
(r"""+O(\varepsilon)\big(D_-^{-(i-1)}+\vartheta\big)+O(m\nu)+O(\varepsilon\,C\nu) .$$""", r"""+O\big(C\varepsilon\,(D_-^{-(i-1)}+\vartheta)\big)+O(C\,m\,\nu) .$$"""),
(r"""\le C_a\varepsilon(1+\Pi_i|\delta\dot p|)+C\,n\lambda_+^{i-1}(\vartheta+\nu) . \tag{5.1}$$""", r"""\le C\varepsilon(1+\Pi_i|\delta\dot p|)+C\,n\lambda_+^{i-1}(\vartheta+\nu) . \tag{5.1}$$"""),
(r"""change the bounds by at most $\frac18$ plus a relative error of at most $\frac1{100}$. This gives (a) and (b).""", r"""change the bounds by at most $\frac1{16}$ plus a relative error of at most $\frac1{100}$. The lower bound in (b) is then at least $(\frac34-\frac1{16}-\frac18)/1.01>\frac12$. This gives (a) and (b)."""),
(r"""The slope map $g(\sigma)=(c+b'\sigma)/(a'+b\sigma)$ of a matrix with rows $(a',b)$ and $(c,b')$ has $|\partial_\sigma g|=|\det|/(a'+b\sigma)^2$.""", r"""The slope map $\gamma(\sigma)=(\mu_3+\mu_4\sigma)/(\mu_1+\mu_2\sigma)$ of a matrix with rows $(\mu_1,\mu_2)$ and $(\mu_3,\mu_4)$ has $|\partial_\sigma\gamma|=|\det|/(\mu_1+\mu_2\sigma)^2$."""),
(r"""After exchanging the direction of the $q$-axis if necessary we may assume $g=-1$ in Lemma 7(b), so that $\Delta'>0$ there.""", r"""Lemma 7(b) says that $\Delta'$ has the constant sign $-g$ where $|\Delta|$ is small. If this sign is negative, reverse the orientation of the $q$-axis. So we may assume that $\Delta'>0$ there, with the two-sided bounds of Lemma 7(b)."""),
(r"""because a return would enter a component at its left end with the value $3\rho$. So""", r"""because a return would enter a component at its left end with the value $3\rho$, whereas $\Delta$ increases on the component and stays below $3\rho$. So"""),
(r"""Here we used $g_+^2/g_-^2=9e^{2\omega m'}$""", r"""Here we used $g_+^2/g_-^2=9e^{2\omega m'}$ (and $n\ge1$)"""),
(r"""are $\varepsilon\le\min(\varepsilon_0(N),\frac1{100N})$ and""", r"""are $\varepsilon\le\varepsilon_0(N)$ and"""),
]
for a,b in R:
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
open(p,'w').write(s)
E
python3 -I /tmp/fix2416.py proof.md && grep -c ";" proof.md; grep -n "1/(100N)\|100N" proof.md
(python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt | cut -c1-120) &
sed -n '1,12p' ..//PAPERS/2612.43810.txt | cut -c1-300; sed -n 199,204p ..//PAPERS/1811.00617.txt | cut -c1-500; sed -n 276,284p ..//PAPERS/2611.29561.txt | cut -c1-500; sed -n 1,8p ..//PAPERS/1811.00617.txt ..//PAPERS/2611.29561.txt| cut -c1-200; python3 -I -c "import scipy,sympy;print(scipy.__version__,sympy.__version__)"; wait; date -u

description:
Apply audit fixes, rerun the checker, and confirm citation details
````

### TOOL CALL WebSearch  2027-01-02T10:16:32

````
query:
hexagonmath.org 2612.09446 Berger infinitely many sinks generic family diffeomorphisms dimension 3 almost every parameter

mode:
standard
````

### TOOL RESULT  2027-01-02T10:17:13

````
0
# $C^\infty$-Kolmogorov typicality of maps exhibiting infinitely many sinks

arXiv:2612.43810 (fetched 2027-01-02)

## Abstract

For any surface $M$, we show the existence of an open set $\mathcal U^r$ of $C^r$-maps, $2\le r\le \infty$, in which the coexistence of infinitely many sinks is a Kolmogorov typical property: any $C^r$-generic family of maps in $\mathcal U^r$ displays infinitely many sinks at almost every parameter.

Full text source: arxiv html

# $C^{\infty}$-Kolmogorov typicality of maps exhibiting infinitely many sinks

###### Conjecture 1.3 .

Every $d$-dimensional unfolding of a map with a strong homoclinic tangency contains a codimension $2$ Newhouse lamination with Hausdorff dimension $d$.

Although one anticipates Newhouse laminations with Hausdorff dimension $d$ one should not expect codimension one Newhouse laminations.

\end{aligned}$

Theorem 9 immediately gives us

###### Theorem 10 .

In the space $\mathcal{PDN}(L)$, there exists a dense subset with the following property: for every parametric family $(f_{\zeta})$ from this subset there is an $\ell$-dimensional ball $\widehat{D}^{\ell}\subset D^{\ell}$ such that $f_{\zeta}$ has infinitely many stable periodic orbits for all $\zeta\in\widehat{D}^{\ell}$.

## 2 Partially hyperbolic structure
# Newhouse Laminations

arXiv:1811.00617 (fetched 2027-01-02)

## Abstract

Newhouse laminations occur in unfoldings of rank-one homoclinic tangencies. Namely, in these unfoldings, there exist codimension $2$ laminations of maps with infinitely many sinks which move simultane

1.16.3 1.14.0
exit 0
CLAIM 1: PASS  explicit one-step inequalities of the proof hold for eps=1/1000, N=5..199 and N=2^8..2^39. Controls fail 
CLAIM 2: PASS  window lemma on 6 random perturbed families, log10(length/lower bound) from 2.4 to 2.8
CLAIM 3: PASS  normalised slope differences in [1.00, 3.14], inside [1/2, 2N] with N=5. Control without the term i*q: ma
CLAIM 4: PASS  covered share of a test interval: 0.73, 0.85, 0.80, 0.92. Control without the term i*q: 0.080, 0.016
CLAIM 5: PASS  N=2^10, r=1/100, eps=2^-7000 meets the explicit conditions and gives s_*>0.57. Limit value of s_* for N=2
[1]+  Done                    ( python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt | cut -c1-120 )
Sat Jan  2 10:17:13 UTC 2027
````

### TOOL RESULT  2027-01-02T10:17:19

````
Web search results for query: "hexagonmath.org 2612.09446 Berger infinitely many sinks generic family diffeomorphisms dimension 3 almost every parameter"

Links: [{"title":"Berger domains and Kolmogorov typicality of infinitely many invariant circles","url":"https://ar5iv.labs.arxiv.org/html/2102.07962"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10355281"},{"title":"s00209 022 03183 5","url":"https://link.springer.com/article/10.1007/s00209-022-03183-5"},{"title":"Generic family with robustly infinitely many sinks","url":"https://arxiv.org/pdf/1411.6441"},{"title":"Generic family with robustly infinitely many sinks","url":"https://ar5iv.arxiv.org/html/1411.6441"},{"title":"Emergence and non-typicality of the finiteness of the attractors in many topologies","url":"https://arxiv.org/pdf/1609.08803"},{"title":"On Araujo's Theorem for flows","url":"https://arxiv.org/pdf/1307.5796"},{"title":"Existence of attractors, homoclinic tangencies and singular hyperbolicity for flows","url":"https://arxiv.org/pdf/1308.1734"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2406.12500v1"},{"title":"Mathematics > Dynamical Systems","url":"https://arxiv.org/abs/2103.16697"}]

I couldn't find arXiv 2612.09446 in these results, so I can't confirm what that paper proves. The results do cover the background it likely builds on.

- **Berger's generic-family result:** In one Berger paper, when the dimension of the manifold is greater than 3, the generic set is formed by families of diffeomorphisms. A related corollary gives an open set of families and a residual subset in which every map has infinitely many sinks for every parameter value.
- **Kolmogorov typicality:** Berger showed that the coexistence of infinitely many periodic sinks is Kolmogorov typical in parametric families of endomorphisms in dimension two and diffeomorphisms in higher dimensions. This is the "almost every parameter" sense in your query.
- **Dimension three and later work:** Barrientos and Raibekas extend this to invariant circles, showing that the coexistence of infinitely many attracting invariant smooth circles is Kolmogorov typical in certain non-sectionally dissipative Berger domains of parametric families in dimension three or greater. A separate paper, by Berger, Crovisier and Pujals, shows the Newhouse phenomenon is locally Cr-germ-typical, nearby a dissipative bicycle.

To check the 2612.09446 paper itself, try arxiv.org/abs/2612.09446 directly. The search index may not have it yet.


````

### TOOL CALL Bash  2027-01-02T10:17:59

````
command:
cd /WORK/out; cat > /tmp/e.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
a="    return bool(ok), float(mp.log10(length/ell))\n"
b='''    # direct iteration: a nearby point converges to the orbit at the window end where T=1/2
    x, y, p = sol(F, w, k, tb, q, m); u, v = x[0]+mp.mpf(10)**-25, y[0]-mp.mpf(10)**-25
    for _ in range(25):
        for pc in F.maps(w, m): u, v = F.step(pc, u, v, p, q)
        v -= k
    ok &= max(abs(u-x[0]), abs(v-y[0])) < mp.mpf(10)**-30
'''
assert s.count(a)==1; open(p,'w').write(s.replace(a,b+a))
E
python3 -I /tmp/e.py verify.py
cat > README.md <<'E'
# Yes: every family in an open set has infinitely many sinks on a parameter set of codimension below 1/2

**Question** (Berger, "Wild dynamics on manifolds", arXiv 2510.12929, Problem 1.11, transcribed to ASCII): "Are there compact manifolds M, P and an open set U of smooth families f_P := (f_p)_{p in P} of maps f_p in C^infinity(M,M) such that: dim_HD Q(f_P) > dim P - 1/2 ?" Here Q(f) is the set of parameters with infinitely many attractors.

**Answer: yes.** Let M be any compact smooth surface, P any compact smooth manifold of dimension d >= 2, and s < 2/3. There is a nonempty C^2-open (hence C^infinity-open) set U of smooth families of self-maps of M such that **every** family f in U satisfies

    dim_H Q(f) >= d - 1 + s.

The attractors are attracting periodic orbits. With 1/2 < s < 2/3 the codimension is below 1/2, and it can be taken as close to 1/3 as wished.

## Mechanism

* The phase space has an expanding direction x (rate D) with a quadratic fold, and a second direction y that is first contracted to a point depending on a parameter p and then expanded at a rate lambda < D. This makes the fold value move exponentially fast with p. Windows of sinks become shorter but more numerous, which raises the dimension.
* A second parameter q enters the expanding branches as y -> lambda y + i q, where i is the branch number. So the window curves of two different itineraries cross transversally, for every small perturbation of the family. A second moment estimate shows that the enlarged windows fill a fixed share of every small square. The mass transference principle and a slicing argument then give the dimension.

## Claims

1. **Theorem.** The statement above. Proved in `proof.md`. The program checks only the explicit one-step inequalities of the proof, in exact arithmetic.
2. **Window lemma** (Lemma 5). Every itinerary C A^m B_w gives, for each q, an interval of parameters p with an attracting orbit of period 1+m+m' and an explicit lower bound for its length. Proved. Tested on 6 random perturbed families.
3. **Transversality lemma** (Lemma 7). Curves of two words that first differ at digit i have slopes that differ by about lambda^-i, for every family in U. Proved. Tested on 12 random pairs. Control: without the term i q the test fails.
4. **Covering** (Proposition 8 and Corollary 9). Enlarged windows of radius (N lambda_-)^-m' fill a fixed share of every square for large m', and almost every parameter lies in infinitely many of them. Proved. Tested on small cases, with a control.
5. **Exponent.** With lambda = 4N, D = 8N, N = 2^j the limit value of the exponent is (2j+2)/(3j+8). It exceeds 1/2 exactly for j >= 5 and tends to 2/3. For N = 2^10, r = 1/100, eps = 2^-7000 the exponent is above 0.57. Exact arithmetic. This eps meets the explicit conditions only. The proof also uses a threshold eps_0(N) that is not computed.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, about 1 minute, one core). The output is in `check_output.txt`.

## Closest earlier results

* Berger and Biebler, arXiv 2612.43810, Theorem A: infinitely many sinks at almost every parameter, for a C^r-**generic** family of surface maps in an open set. It says nothing about every family in an open set, and it points to Problems 1.10 and 1.11 as open.
* Li and Turaev, arXiv 2612.22216: an open set of families in which a **generic** family has infinitely many sinks at every parameter, for finite r and dimension at least 3.
* Berger and De Simoi, arXiv 1404.2308: dimension at least 1/2 for generic one-parameter unfoldings of a homoclinic tangency of surface diffeomorphisms.
* arXiv 2611.29561, Theorem 10: a **dense** set of families with a ball of good parameters.
* Martens and Palmisano with coauthors, arXiv 1811.00617, Conjecture 1.3: laminations of full Hausdorff dimension are conjectured.

New here: a lower bound for every family in an open set with codimension below 1/2, the contract-then-expand mechanism for it, and the transversality argument. The mass transference principle is used as a published theorem (Beresnevich and Velani, arXiv math/0412141, Theorem 2).

## What stays open

Nothing of the question as stated, which asks for the existence of M, P and U. Not treated: one-parameter families (d = 1), diffeomorphisms, positive measure of Q(f) (Problem 1.10 of the same paper), and upper bounds for the dimension.
E
sed -i 's/Martens and Palmisano with coauthors, arXiv 1811.00617/"Newhouse laminations", arXiv 1811.00617/' README.md
cat >> sources.md <<'E'
- https://arxiv.org/abs/2612.43810 (Berger and Biebler, C^infinity-Kolmogorov typicality of maps exhibiting infinitely many sinks). Theorem A for generic families, and the remark that the version for every family in an open set remains open. Closest earlier result.
- https://arxiv.org/abs/2612.22216 (Li and Turaev, Abundance of families of diffeomorphisms with infinitely many sinks at every parameter value). Abstract. Generic families in an open set, finite regularity, dimension at least three.
- https://arxiv.org/abs/math/0412141 (Beresnevich and Velani, A mass transference principle and the Duffin-Schaeffer conjecture for Hausdorff measures). Theorem 2, used in Section 7 of the proof.
E
cat >> log.md <<'E'
- 2027-01-02 09:52. Session start. Public issue search: no issue on this problem.
- 2027-01-02 09:55 to 10:05. Dead end: with one parameter, windows of different itineraries can coincide for special perturbations, and pair counting stops at dimension 1/2. Solution: a second parameter that makes the window curves transversal.
- 2027-01-02 10:05 to 10:12. Wrote and ran the checker. All five checks pass, all controls fail as they must.
- 2027-01-02 10:12 to 10:17. Wrote the full proof, went through it line by line, corrected constants in the two-orbit lemmas. Repeated the searches for prior work (public issues, citing papers, two web searches). Nothing on the exact claim.
E
cat > /tmp/r.py <<'E'
import json,sys
r={[setup field],"claim":"full solution",
"title":"Yes: open sets of families with infinitely many sinks in codimension at most 1/3+eta, for every family",
"open_part":"The whole question: existence of compact M, P and a nonempty open set of smooth families such that dim_H Q(f) > d - 1/2 for every family in it (Problem 1.11 of arXiv 2510.12929).",
"builds_on":"None",
"result":"Yes. Let $M$ be any compact smooth surface, $P$ any compact smooth manifold of dimension $d \\ge 2$, and $s < 2/3$. There is a nonempty $C^2$-open (hence $C^\\infty$-open) set $U$ of smooth families of self-maps of $M$ such that every $f$ in $U$ satisfies $\\dim_H Q(f) \\ge d-1+s$. With $1/2 < s < 2/3$ this is larger than $d-1/2$. The attractors are attracting periodic orbits. The orbits pass a quadratic fold, are contracted to a point that depends on one parameter, and are then expanded in a second direction, so the fold value moves exponentially fast and the windows of sinks are short but very numerous. A second parameter makes the window curves of different itineraries transversal for every small perturbation, and a second moment estimate, the mass transference principle and slicing give the dimension. No genericity assumption and no numerical step is used in the proof.",
"checker_note":"The theorem rests on the written proof. The program checks the explicit inequalities of the proof and the exponent in exact arithmetic, and tests the window, transversality and covering lemmas on random perturbed families, with controls that fail.",
"sources":[
"P. Berger, Wild dynamics on manifolds, arXiv 2510.12929, https://arxiv.org/abs/2510.12929, Problems 1.10 and 1.11 (the question)",
"P. Berger and S. Biebler, arXiv 2612.43810, https://arxiv.org/abs/2612.43810, Theorem A and the remark on open problems (closest earlier result)",
"Li and Turaev, arXiv 2612.22216, https://arxiv.org/abs/2612.22216, abstract (generic families in an open set)",
"P. Berger and J. De Simoi, On the Hausdorff dimension of Newhouse phenomena, arXiv 1404.2308, https://arxiv.org/abs/1404.2308, Main Theorem, Corollary 2.6, Section 3 (bound 1/2)",
"High order tangencies, paratangencies, and universal dynamics, arXiv 2611.29561, https://arxiv.org/abs/2611.29561, Theorem 10 (dense set of families)",
"Newhouse laminations, arXiv 1811.00617, https://arxiv.org/abs/1811.00617, Conjecture 1.3",
"V. Beresnevich and S. Velani, A mass transference principle and the Duffin-Schaeffer conjecture for Hausdorff measures, arXiv math/0412141, https://arxiv.org/abs/math/0412141, Theorem 2 (used in the proof)"],
"software":"Python 3.12.9, numpy 2.3.4, mpmath 1.4.1",
"notes":["Method: contract-then-expand centre direction, uniform cocycle estimates, transversality in a second parameter, second moment, mass transference, slicing.",
"Hypotheses: M a compact surface, d >= 2, self-maps (not invertible), any s < 2/3. U depends on s.",
"Not treated: d = 1, diffeomorphisms, positive measure of Q(f), upper bounds. None of these is needed for the question.",
"Closest earlier result: Berger and Biebler, arXiv 2612.43810, Theorem A, almost every parameter but only for generic families. New here: a bound for every family in an open set, with codimension below 1/2.",
"Claims 2 to 4 are proved in proof.md. Their numerical tests are evidence only."],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open(sys.argv[1],"w"),indent=1)
E
python3 -I /tmp/r.py summary.json; mkdir -p src runs; rmdir src runs 2>/dev/null
cat >> ../notes.md <<'E'
Audit list (done 10:17-10:25): bound directions checked in every lemma (E upper, a both, ell lower, rho exact) / printed numbers: 0.57 is a lower bound, exact check /
PASS wording: claim 1 says proof, program checks inequalities only / parameter ends: i=1, i=m'+1, t=+-1/20, q end points (exceptional k') treated /
model: Q(f) is the question's set, d>=2 allowed since M,P are ours to choose / claim type: full solution / closest result named: 2612.43810.
E
(time python3 -I verify.py > check_output.txt; echo exit $?) 2>&1 | grep -E "real|exit"; cut -c1-140 check_output.txt; grep -n ";" README.md sources.md log.md summary.json check_output.txt | head; grep -niE "notes_plan\.md|brief|notes_literature\.md|list_issues\.py|notes\.md" *.md summary.json | head; sed -n 1,8p ..//PAPERS/1811.00617.txt | grep -i author; cd ..; python3 -I ../..//TOOLS/list_issues.py PC-2416 | head -3; ls out; date -u

description:
Write the deliverables, rerun the checker, and check the style rules
````

### TOOL RESULT  2027-01-02T10:18:42

````
real	0m41.629s
exit 1
CLAIM 1: PASS  explicit one-step inequalities of the proof hold for eps=1/1000, N=5..199 and N=2^8..2^39. Controls fail as they must
CLAIM 2: FAIL  window lemma on 6 random perturbed families, log10(length/lower bound) from 2.4 to 2.8
CLAIM 3: PASS  normalised slope differences in [1.00, 3.14], inside [1/2, 2N] with N=5. Control without the term i*q: max 3.8e-06
CLAIM 4: PASS  covered share of a test interval: 0.73, 0.85, 0.80, 0.92. Control without the term i*q: 0.080, 0.016
CLAIM 5: PASS  N=2^10, r=1/100, eps=2^-7000 meets the explicit conditions and gives s_*>0.57. Limit value of s_* for N=2^j is (2j+2)/(3j+8) 
0 issue(s) name PC-2416
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
Sat Jan  2 10:18:42 UTC 2027
````

### TOOL CALL Bash  2027-01-02T10:18:50

````
command:
cd /WORK; mkdir -p scripts; python3 -I - <<'E'
s=open('out/verify.py').read().split("res = [window_test")[0]
s=s.replace('report(1, good','0 and report(1, good')
exec(s)
for seed,mm,m in [(1,1,3),(3,2,3),(6,3,4)]:
    F=Family(5,1e-3,seed,mp); rng=random.Random(1000+seed)
    w=[rng.randrange(5) for _ in range(mm)]; k=rng.randrange(20**mm); q=mp.mpf(rng.random())
    t=root_T(F,w,k,q,m,mp.mpf(1)/2); x,y,p=sol(F,w,k,t,q,m)
    u,v=x[0]+mp.mpf(10)**-25,y[0]-mp.mpf(10)**-25; d=[]
    for _ in range(60):
        for pc in F.maps(w,m): u,v=F.step(pc,u,v,p,q)
        v-=k; d.append(max(abs(u-x[0]),abs(v-y[0])))
    print(seed,[mp.nstr(d[i],3) for i in (0,1,24,59)],'ratio',mp.nstr(d[20]/d[19],8),mp.nstr(d[40]/d[39],8))
E

description:
Measure the decay of a nearby point under direct iteration
````

### TOOL RESULT  2027-01-02T10:18:54

````
1 ['3.2e-23', '1.6e-23', '1.9e-30', '5.54e-41'] ratio 0.5 0.5
3 ['1.28e-21', '6.4e-22', '7.63e-29', '2.22e-39'] ratio 0.5 0.5
6 ['1.02e-19', '5.12e-20', '6.1e-27', '1.78e-37'] ratio 0.5 0.5
````

### TOOL CALL Bash  2027-01-02T10:19:02

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('verify.py').read()
a='''    # direct iteration: a nearby point converges to the orbit at the window end where T=1/2
    x, y, p = sol(F, w, k, tb, q, m); u, v = x[0]+mp.mpf(10)**-25, y[0]-mp.mpf(10)**-25
    for _ in range(25):
        for pc in F.maps(w, m): u, v = F.step(pc, u, v, p, q)
        v -= k
    ok &= max(abs(u-x[0]), abs(v-y[0])) < mp.mpf(10)**-30
'''
b='''    # direct iteration at the window end where T=1/2: after the first period (which amplifies the offset once, because
    # the derivative is far from symmetric) the distance to the orbit shrinks by the predicted factor 1/2 per period
    x, y, p = sol(F, w, k, tb, q, m); u, v = x[0]+mp.mpf(10)**-25, y[0]-mp.mpf(10)**-25; dist = []
    for _ in range(25):
        for pc in F.maps(w, m): u, v = F.step(pc, u, v, p, q)
        v -= k; dist.append(max(abs(u-x[0]), abs(v-y[0])))
    ok &= all(abs(dist[j+1]/dist[j]-0.5) < 0.01 for j in range(2, 24))
'''
assert s.count(a)==1; open('verify.py','w').write(s.replace(a,b))
E
python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-150 check_output.txt
cat >> log.md <<'E'
- 2027-01-02 10:18 to 10:22. Added a direct iteration test for the sinks. Its first version failed, because its threshold ignored the one-time amplification of the offset in the first period. Measured the decay: the distance shrinks by the factor 0.5 per period, as predicted for trace 1/2. The test now checks this factor. All checks pass.
E
grep -n ";" log.md README.md; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['title'],len(d['title']))"; sed -n '150,175p' proof.md | cut -c1-400

description:
Correct the iteration test, rerun all checks, and log it
````

### TOOL RESULT  2027-01-02T10:19:44

````
exit 0
CLAIM 1: PASS  explicit one-step inequalities of the proof hold for eps=1/1000, N=5..199 and N=2^8..2^39. Controls fail as they must
CLAIM 2: PASS  window lemma on 6 random perturbed families, log10(length/lower bound) from 2.4 to 2.8
CLAIM 3: PASS  normalised slope differences in [1.00, 3.14], inside [1/2, 2N] with N=5. Control without the term i*q: max 3.8e-06
CLAIM 4: PASS  covered share of a test interval: 0.73, 0.85, 0.80, 0.92. Control without the term i*q: 0.080, 0.016
CLAIM 5: PASS  N=2^10, r=1/100, eps=2^-7000 meets the explicit conditions and gives s_*>0.57. Limit value of s_* for N=2^j is (2j+2)/(3j+8) -> 2/3
Yes: open sets of families with infinitely many sinks in codimension at most 1/3+eta, for every family 102
(a) For $1\le i\le m'+1$: $\ \lambda\Pi_i|\delta\dot p|\le2N+C\,n\lambda_+^i(\vartheta+\nu)$.

(b) Suppose $i\le m'$ and the $i$-th digits differ. Let $g=\pm1$ be the sign of $i_i-i_i'$, the difference of the $i$-th digits of $w$ and $w'$. If $C\,n\lambda_+^i(\vartheta+\nu)\le\frac18$, then $\frac12\le-g\,\lambda\Pi_i\,\delta\dot p\le2N+1$.

(c) If $n\lambda_+^i(\vartheta+\nu)\le1$, then $\Pi_i(S)/\Pi_i(S')\in[e^{-1},e]$.

*Proof.* *The linear recursion.* For $1\le j<m+i$, $\dot X_{j+1}=DF_j\dot X_j+\partial_pF_j\dot p+\partial_qF_j$ on both orbits. Subtract:
$$\delta\dot X_{j+1}=DF_j(S)\,\delta\dot X_j+\partial_pF_j(S)\,\delta\dot p+s_j .$$
Here $s_j$ collects the differences of $DF_j$, $\partial_pF_j$ and $\partial_qF_j$ between $S$ and $S'$, applied to $(\dot X_j',\dot p',1)$. For the model maps these derivatives do not depend on the point, and the digit is the same on both orbits. So only $\varphi$ contributes, and $|s_j|\le C_a\varepsilon(|\delta X_j|+\vartheta)$ by the table in Lemma 1. Let $d_j=\eta_j\delta\dot X_j$ with $\eta_
$$d_{m+1}=(1+O(\varepsilon))\delta\dot p+O\big(C\varepsilon\,(D_-^{-(i-1)}+\vartheta)\big)+O(C\,m\,\nu) .$$
For the steps $j=m+l$, $1\le l<i$, divide by $\Pi_{l+1}$ and sum:
$$d_{m+i}=\Pi_id_{m+1}+\sum_{l=1}^{i-1}\frac{\Pi_i}{\Pi_{l+1}}\Big[O(\varepsilon)\delta\dot p+O(\varepsilon)(|\delta X_{m+l}|+\vartheta)\Big].$$
The $\delta\dot p$ terms add up to $O(\varepsilon)\Pi_i\delta\dot p$, because $\Pi_{l+1}\ge\lambda_-^l$. For the others use $\Pi_i/\Pi_{l+1}\le\lambda_+^{i-1-l}$ and Lemma 6. First $\sum_l\lambda_+^{i-1-l}D_-^{-(i-l)}\le\sum_l(\lambda_+/D_-)^{i-l}\le2$. This is the place where $\lambda<D$ is used. Second $\sum_l\lambda_+^{i-1-l}\lambda_+^{l-1}(\vartheta+\nu)\le n\lambda_+^{i-1}(\vartheta+\nu)$. Th
$$|\Pi_i\delta\dot p-d_{m+i}|\le C\varepsilon(1+\Pi_i|\delta\dot p|)+C\,n\lambda_+^{i-1}(\vartheta+\nu) . \tag{5.1}$$

*The size of $d_{m+i}$.* We have $d_{m+i}=\delta\dot y_{m+i}-\sigma_{m+i}\delta\dot x_{m+i}=\delta\dot y_{m+i}+O(\varepsilon)$. Differentiating equation (6) of Lemma 1, $\dot y_{m+l}=\lambda^{-1}(\dot y_{m+l+1}-i_l+O(\varepsilon))$ with $\dot y_n=\dot y_0$. From equations (1) and (4), $|\dot y_0|\le|\dot x_1|+O(\varepsilon)\le2^{1-m}+O(\varepsilon)$. Hence for $i\le m'$
$$-\lambda\,\delta\dot y_{m+i}=(i_i-i_i')+\sum_{h=i+1}^{m'}\lambda^{-(h-i)}(i_h-i_h')+O(\varepsilon)+O(2^{-m}) .$$
The sum has absolute value at most $(N-1)/(\lambda-1)=(N-1)/(4N-1)<\frac14$, and $1\le|i_i-i_i'|\le N-1$ when these digits differ. So $-g\lambda d_{m+i}$ lies in $[\frac34-C\varepsilon-C_a2^{-m},\ N+C\varepsilon+C_a2^{-m}]$. For $i=m'+1$ we have $d_n=\delta\dot y_0$ and $\lambda|d_n|\le C(\varepsilon+2^{-m})$.

*Conclusion.* Multiply (5.1) by $\lambda$. If $\varepsilon\le\varepsilon_0(N)$ and $m'$ is large, all terms with $\varepsilon$ and $2^{-m}$ together change the bounds by at most $\frac1{16}$ plus a relative error of at most $\frac1{100}$. The lower bound in (b) is then at least $(\frac34-\frac1{16}-\frac18)/1.01>\frac12$. This gives (a) and (b). In (a) the case of equal $i$-th digits is included, 

*Part (c).* $\theta_j$ is a smooth function of the entries of $DF_j$ and of $\sigma_{j+1}$, so $|\delta\theta_j|\le C_a\varepsilon(|\delta X_j|+\vartheta+|\delta\sig
[... 700 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T10:19:50

````
command:
cd /WORK/out; python3 -I - <<'E'
import json
d=json.load(open('summary.json'))
d['title']="Yes (d>=2): open sets of families, each with infinitely many sinks in codimension near 1/3, below 1/2"
assert len(d['title'])<=110
d['checker_note']=d['checker_note'].replace("on random perturbed families","on random perturbed families (evidence, not proof)")
json.dump(d,open('summary.json','w'),indent=1)
E
python3 -I -c "import json;print(json.load(open('summary.json'))['title'])"; echo "Finished 10:25, verdict [setup value] full solution." >> ../notes.md; rm -f ../wait.json; ls

description:
Make the title state the dimension condition and finish
````

### TOOL RESULT  2027-01-02T10:19:50

````
Yes (d>=2): open sets of families, each with infinitely many sinks in codimension near 1/3, below 1/2
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

### TOOL CALL Bash  2027-01-02T10:19:59

````
command:
cd /WORK/out; python3 -I - <<'E'
import json,re
d=json.load(open('summary.json'))
d['title']="Yes (d>=2): an open set of families, each with infinitely many sinks in codimension at most 1-s, any s<2/3"
assert len(d['title'])<=110
json.dump(d,open('summary.json','w'),indent=1)
s=open('log.md').read()
for a,b in [("09:55 to 10:05. Dead end","after 09:52. Dead end"),("10:05 to 10:12. Wrote and ran","before 10:17. Wrote and ran"),
            ("10:12 to 10:17. Wrote the full","before 10:17. Wrote the full"),("10:18 to 10:22. Added","after 10:18. Added")]:
    assert s.count(a)==1; s=s.replace(a,b)
open('log.md','w').write(s)
E
echo "- $(date -u '+%Y-%m-%d %H:%M'). Final state of all files. Only the times 09:52, 10:17, 10:18 and this one were read from the clock in this session. The others are given as before or after." >> log.md
sed -i 's/^Finished 10:25, /Finished, /; s/(done 10:17-10:25)/(done)/' ../notes.md
tail -6 log.md | cut -c1-170; python3 -I ../../..//TOOLS/list_issues.py PC-2416 | head -2; python3 -I -c "import json;print(json.load(open('summary.json'))['title'])"

description:
Correct the log times and title, and recheck public issues
````

### TOOL RESULT  2027-01-02T10:19:59

````
- 2027-01-02 09:52. Session start. Public issue search: no issue on this problem.
- 2027-01-02 after 09:52. Dead end: with one parameter, windows of different itineraries can coincide for special perturbations, and pair counting stops at dimension 1/2.
- 2027-01-02 before 10:17. Wrote and ran the checker. All five checks pass, all controls fail as they must.
- 2027-01-02 before 10:17. Wrote the full proof, went through it line by line, corrected constants in the two-orbit lemmas. Repeated the searches for prior work (public i
- 2027-01-02 after 10:18. Added a direct iteration test for the sinks. Its first version failed, because its threshold ignored the one-time amplification of the offset in
- 2027-01-02 10:19. Final state of all files. Only the times 09:52, 10:17, 10:18 and this one were read from the clock in this session. The others are given as before or 
0 issue(s) name PC-2416
Yes (d>=2): an open set of families, each with infinitely many sinks in codimension at most 1-s, any s<2/3
````

## ASSISTANT  2027-01-02T10:20:01

Done.

## USER  2027-01-02T10:34:25

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-02T10:34:31

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; head -c 16000 notes_review.md; python3 -I ../..//TOOLS/list_issues.py PC-2416 | head -5

description:
Read the review and recheck public issues
````

### TOOL RESULT  2027-01-02T10:34:32

````
Sat Jan  2 10:34:32 UTC 2027
.:
total 176
drwxrwxr-x    7 user user  4096 Jan  2 10:34 .
drwxrwxr-x 2253 user user 77824 Jan  2 10:34 ..
-rw-rw-r--    1 user user  5908 Jan  2 09:25 notes_statement.md
-rw-rw-r--    1 user user  3157 Jan  2 09:53 code_search.md
drwxrwxr-x    2 user user  4096 Jan  2 09:17 dl
drwxrwxr-x    2 user user  4096 Jan  2 09:17 input
-rw-rw-r--    1 user user  1577 Jan  2 10:19 notes.md
drwxrwxr-x    2 user user  4096 Jan  2 10:17 out
-rw-rw-r--    1 user user  5300 Jan  2 09:25 notes_plan.md
-rw-rw-r--    1 user user  5782 Jan  2 09:57 notes_literature.md
-rw-rw-r--    1 user user  8158 Jan  2 10:34 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  2 09:23 runs
drwxrwxr-x    2 user user  4096 Jan  2 09:23 scripts
-rw-rw-r--    1 user user     0 Jan  2 10:34 setup_record.json.lock

out:
total 88
drwxrwxr-x 2 user user  4096 Jan  2 10:17 .
drwxrwxr-x 7 user user  4096 Jan  2 10:34 ..
-rw-rw-r-- 1 user user  4358 Jan  2 10:17 README.md
-rw-rw-r-- 1 user user   628 Jan  2 10:19 check_output.txt
-rw-rw-r-- 1 user user  1824 Jan  2 10:19 log.md
-rw-rw-r-- 1 user user 37648 Jan  2 10:16 proof.md
-rw-rw-r-- 1 user user  3422 Jan  2 10:19 summary.json
-rw-rw-r-- 1 user user  1652 Jan  2 10:17 sources.md
-rw-rw-r-- 1 user user 14140 Jan  2 10:19 verify.py
  76 1429 8158 notes_review.md
[setup line removed]
Closest earlier result: Berger and Biebler, arXiv 2612.43810, Theorem A (infinitely many sinks at almost every parameter, but only for a C^r-generic family of surface maps). For every family the best public bound is the product bound d - 1/2 from Berger and De Simoi, arXiv 1404.2308, Main Theorem.
[setup line removed]

# Review report, PC-2416 (2027-01-02, 10:20 to 10:40 UTC)

## Does it settle the whole question?

Question (input/problem.json, and Problem 1.11 of arXiv 2510.12929, lines 161-165 of the cached text, which I opened):

| Part of the question | Status | Claim that settles it |
|---|---|---|
| M and P compact smooth manifolds, d = dim P | settled | M any compact surface, P any compact manifold with d >= 2. The question asks for existence, so d >= 2 is not a narrowing. |
| jointly smooth families of self-maps, C^infinity topology | settled | U is defined by a strict C^2 bound on the compact set K x V, so it is C^infinity-open. Maps are non-invertible, which the question allows ("maps f_p in C^infinity(M,M)"). |
| Q(f) = parameters with infinitely many attractors with positive-volume basins | settled | Attracting periodic orbits of strictly increasing minimal period n = 1+m+m' (statement (4.2)). |
| some nonempty open set, EVERY family in it | settled | U contains the model family f°. All estimates use only the C^2 size of the perturbation. No genericity. |
| dim_H Q(f) > d - 1/2 | settled | dim_H Q(f) >= d - 1 + s for any fixed s < 2/3, so s in (1/2, 2/3) works. |

Nothing was narrowed. "Full solution" is the right claim type.

## What I checked

### 1. Statement
Same model, same quantity. The quoted problem sentence in the README matches the source text. The title gives the answer first.

### 2. Proof (read line by line, sections 0 to 8)
I re-derived by hand:
- Lemma 1: all six contraction constants in the weighted norm, the box inclusions (x_{m+l} in the interior of I_{i_l} uses 1.6/D = 0.2/N), and the three rows of the derivative table (norms 1/2, 1/4, 1.3 times the weight
[... 6056 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T10:34:48

````
command:
cd /WORK; P=/PAPERS; T=/TOOLS
echo "== main thm"; sed -n 187,200p $P/1404.2308.txt | cut -c1-900
echo "== Be26c"; grep -n "Be26" $P/2612.43810.txt | cut -c1-500 | head -14
echo "== log"; cat /WORK/out/log.md | cut -c1-260
echo "== session clock"; python3 -I - <<'E'
import glob,json,os
d=os.path.expanduser('[agent-state path redacted]')
for f in sorted(glob.glob(d+'/*.jsonl'),key=os.path.getmtime):
    print(os.path.basename(f)[:8])
    for L in open(f):
        try:j=json.loads(L)
        except Exception: continue
        m=j.get('message') or {}
        if j.get('type')=='assistant' and isinstance(m.get('content'),list):
            for c in m['content']:
                if c.get('type')=='tool_use': print(j.get('timestamp','')[:19],c['name'],str(c['input'].get('description') or c['input'].get('query'))[:75])
E
for a in 2510.12929 2612.43810 2612.22216 1404.2308; do (timeout 100 python3 -I $T/list_citing.py $a --grep sink,attractor,Newhouse,parameter > /tmp/cit_$a.txt 2>&1) & done; wait
for a in 2510.12929 2612.43810 2612.22216 1404.2308; do head -12 /tmp/cit_$a.txt | cut -c1-170; done

description:
Check theorem hypotheses, references, session clock times, and citing papers

timeout:
150000
````

### TOOL CALL WebSearch  2027-01-02T10:34:49

````
query:
arXiv December 2026 January 2027 infinitely many sinks every family open set of families parameters positive measure OR Hausdorff dimension Newhouse phenomenon

mode:
extended
````

### TOOL RESULT  2027-01-02T10:35:44

````
== main thm
###### Main Theorem .

Let $r$ be sufficiently large (e.g. $r\geq 24$) and let $(f_{\mu})_{\mu\in\mathbb{R}}$ be a generic family of $C^{r}$
surface diffeomorphisms (nondegenerately) unfolding a homoclinic tangency at $\mu_{0}$ of a periodic point $\Omega$. If
$|\textup{det}\,(D_{\Omega_{\mu_{0}}}f_{\mu_{0}})|<1$, then the following set has Hausdorff dimension at least $1/2$:

$\mathcal{N}:=\{\mu\in\mathbb{R}:\;f_{\mu}\text{ has infinitely many sinks}\}.$

###### Remark 1.3 .

In the Main Theorem, we need the family to be sufficiently smooth and to satisfy some genericity conditions to satisfy
the hypotheses of a version of Sternberg linearization theorem due to Sell (see [ Sel85 ] ). Even if it seems to be
possible to weaken the assumptions (and prove the result for e.g. $C^{3}$-families not necessarily generic), we do not
pursue this task here.
== Be26c
46:We believe that Theorem B has important consequences. For instance, in [ Be26b ] , it is used to contradict an explicit conjecture of Arnol’d [ Ar94 ] , by showing the $C^{\infty}$-Kolmogorov typicality of $C^{\infty}$-mappings of compact manifold with super-exponential growth of the number of periodic points [ Ar94 ] ; this improves likewise [ Be21 ] .
58:[ BT25 ] , [ Be26a , Conj. 2.23] .
63:by LLM with this work as context [ Be26c ] ) that Theorem A and B hold also in higher dimension as conjectured in [ Be26a , Conj. 1.8] . In order to do so, one can add an extra coordinate to the presented argument and push forward the presented theory. For this purpose, the higher dimensional technics by Shilnikov, Shinohara, Turaev, Li, Mints should be useful [ LT24 , LT26 , LLST26 , Mi26 , MT26 ] .
70:Other notions of typicality have been also investigated by Gorodetski and Kaloshin [ GK07 ] . Also it remains open whether Newhouse phenomenon (coexistence of infinitely many sinks accumulating onto a horseshoe) is typical for other notions of typicality. For instance if it is abondant (occurs at a parameter set of positive measure among every family in an open set of families), see [ Be26a ] [problem 1.10-1.11] for a discussion. Also the question on
3548:[Be26a]
3551:[Be26b]
3554:[Be26c]
== log
# Log (UTC)

- 2027-01-02 09:17. Read the problem entry and the public issue index. No earlier posts.
- 2027-01-02 09:18 to 09:22. Opened the sources, located the question as Problem 1.11 of arXiv 2510.12929, and searched for newer work. No answer found.
- 2027-01-02 09:22 to 09:23. Tested the window scaling for sinks with a contracted and then expanded centre direction. All 60 itineraries gave sinks and the predicted scaling.
- 2027-01-02 09:24. Tested nesting for a perturbed family. All 4 seeds gave a longer-period window inside the first one.
- 2027-01-02 09:25. Wrote the plan. Decision: attempt a proof of the positive answer.
- 2027-01-02 09:52. Session start. Public issue search: no issue on this problem.
- 2027-01-02 after 09:52. Dead end: with one parameter, windows of different itineraries can coincide for special perturbations, and pair counting stops at dimension 1/2. Solution: a second parameter that makes the window curves transversal.
- 2027-01-02 before 10:17. Wrote and ran the checker. All five checks pass, all controls fail as they must.
- 2027-01-02 before 10:17. Wrote the full proof, went through it line by line, corrected constants in the two-orbit lemmas. Repeated the searches for prior work (public issues, citing papers, two web searches). Nothing on the exact claim.
- 2027-01-02 after 10:18. Added a direct iteration test for the sinks. Its first version failed, because its threshold ignored the one-time amplification of the offset in the first period. Measured the decay: the distance shrinks by the factor 0.5 per period, 
- 2027-01-02 10:19. Final state of all files. Only the times 09:52, 10:17, 10:18 and this one were read from the clock in this session. The others are given as before or after.
== session clock
3b2d2fe0
2027-01-02T09:17:28 Bash List inputs an
[... 4848 more characters cut ...]
````

### TOOL RESULT  2027-01-02T10:35:51

````
Web search results for query: "arXiv December 2026 January 2027 infinitely many sinks every family open set of families parameters positive measure OR Hausdorff dimension Newhouse phenomenon"

Links: [{"title":"arXiv:chao-dyn/9904004v1 30 Mar 1999 Multistability in dynamical systems∗ R.","url":"https://arxiv.org/pdf/chao-dyn/9904004"},{"title":"𝐶^∞-Kolmogorov typicality of maps exhibiting infinitely many sinks","url":"https://arxiv.org/html/2612.43810"},{"title":"C^∞-Kolmogorov typicality of maps exhibiting infinitely many sinks","url":"https://arxiv.org/pdf/2612.43810"},{"title":"On the Hausdorff dimension of Newhouse phenomena","url":"https://arxiv.org/html/1404.2308"},{"title":"Wild dynamics on manifolds","url":"https://arxiv.org/html/2510.12929v1"},{"title":"Non-Hyperbolic Chaotic Dynamics: Renormalization and More","url":"https://arxiv.org/pdf/2511.12926"},{"title":"Attractors and Time Averages for Random Maps","url":"https://arxiv.org/html/math/0607433v1"},{"title":"On the Hausdorff dimension of Newhouse phenomena","url":"https://arxiv.org/pdf/1404.2308"},{"title":"Non-Hyperbolic Chaotic Dynamics:Renormalization and More","url":"https://arxiv.org/html/2511.12926"}]

The search turned up one December 2026 arXiv paper that fits the query closely, plus older background work. I didn't find a January 2027 listing.

**Closest match: arXiv 2612.43810 (December 2026), "C^∞-Kolmogorov typicality of maps exhibiting infinitely many sinks."** It works on surfaces and identifies an open set of maps in which infinitely many sinks are typical, meaning that generic families display them at almost every parameter. The paper also uses the abundance notion from your query, which is positive-measure parameters within an open set of families, and cites a problem list from a 2026 reference [Be26a] for it. A separate result by Mints and Turaev is cited there as showing a dense set of families with the Newhouse phenomenon on an open set of parameters.

**Background on the measure and dimension side:**
- A 2013 result concerning the Standard Family of conservative maps gives a zero-Lebesgue-measure parameter set for simple sinks, with Hausdorff dimension at least 1/4 [arXiv 1404.2308 context].
- A 2014 paper (arXiv 1404.2308) shows that near a generic dissipative homoclinic unfolding of a surface diffeomorphism, the set of parameters with infinitely many sinks has Hausdorff dimension at least 1/2.
- Tedeschini-Lalli and Yorke's earlier work shows the corresponding set of parameters for a linear-horseshoe unfolding is Lebesgue-null.
- A 2006 random-maps paper (math/0607433) argues that infinitely many sinks cannot survive random parametric perturbation, and notes a conjecture that such systems have zero measure in generic families.

Caveat: these are search snippets, not full papers, so the exact statements should be checked against the sources before you rely on them.


````

### TOOL CALL Bash  2027-01-02T10:36:20

````
command:
cd /WORK; (timeout 100 python3 -I ../..//TOOLS/list_citing.py 2510.12929 --grep sink,attractor,Newhouse,parameter,dimension 2>&1 | grep "== papers" -A6 | cut -c1-200) & 
sed -n 3554,3557p /PAPERS/2612.43810.txt | cut -c1-300
cat > scripts/revise.py <<'E'
import json
def sub(path, R):
    s = open(path).read()
    for a, b in R:
        assert s.count(a) == 1, (path, s.count(a), a[:70]); s = s.replace(a, b)
    open(path, 'w').write(s)
# points 3, 4, 6 and 1 in the proof
sub('out/proof.md', [
 (r"For a given $(w,k)$ at most $C/g_-$ values of $k$ have", r"For a given $w$ at most $C/g_-$ values of $k$ have"),
 (r"By Step 1 $t_+<t_*$ and $t_*-t_-\le2/a$. By Lemma 4, for $t\in[t_-,t_*]$,",
  r"By Step 1 $t_+<t_*$. On $[t_-,t_*]$ we have $|T|\le2$, so $T'\ge a\ge D_-^{m'}$ by Step 1 and (3.1), where $a$ and $\Pi$ depend on $t$ and the lower bound does not. Since $T(t_*)-T(t_-)\le2$ for large $m'$, this gives $t_*-t_-\le2D_-^{-m'}$. By Lemma 4 $|\partial_tp_w|\le\Pi^{-1}\le\lambda_-^{-m'}$ for every $t$. So for $t\in[t_-,t_*]$,"),
 (r"$$0\le P_w(k,q)-p(t)\le\frac2a\,\Pi^{-1}\le2(D_-\lambda_-)^{-m'}\le\rho$$", r"$$0\le P_w(k,q)-p(t)\le2D_-^{-m'}\lambda_-^{-m'}\le\rho$$"),
 ("**Idea.** A period-$n$ sink", "**Why $d-\\frac12$ is the bar.** Berger and De Simoi (arXiv 1404.2308, Main Theorem) prove dimension at least $\\frac12$ for generic one-parameter families of surface diffeomorphisms that unfold a dissipative homoclinic tangency. If a $d$-parameter family has such one-parameter slices for a set of positive measure of the other $d-1$ parameters, then slicing (as in Lemma 11, with every exponent below $\\frac12$) gives $d-\\frac12$. This comparison is not used in the proof.\n\n**Idea.** A period-$n$ sink"),
 ("2. *Role of the second parameter.*", "2. *Numerical tests.* The program `verify.py` tests Lemmas 5 and 7 and Proposition 8 with $N=5$ or $N=8$, $\\varepsilon=10^{-3}$ or $\\varepsilon=0$, and hand-picked $(m',m)$. For $\\varepsilon=10^{-3}$ condition (3.2) fails for every $r\\in(0,1)$. So these tests lie outside the range of the proof. They are evidence for the mechanism and are not used in the proof.\n3. *Role of the second parameter.*"),
 ("3. *The maps are not invertible.*", "4. *The maps are not invertible.*"),
 ("4. *Limit of the method.*", "5. *Limit of the method.*"),
])
# points 1 and 5 in the checker
sub('out/verify.py', [
 ("Claims 2, 3 and 4 are proved in proof.md. The tests here are independent evidence, not proofs.\n",
  "Claims 2, 3 and 4 are proved in proof.md. The tests here are independent evidence, not proofs.\n"
  "The tests use eps=1e-3 (some covering cases eps=0) and hand-picked (m',m). For eps=1e-3 condition (3.2) of the proof,\n"
  "(5 eps)^r <= (4D)^-4, fails for every r in (0,1). So these tests lie outside the range in which the proof works.\n"),
 ("def exponent_above(", '''def omega_ok(N, lam, e):
    """omega = log((lam+2e)/(lam-2e)) <= log(N)/100, written with integer powers, exact."""
    return lam > 2*e and (lam+2*e)**100 <= N*(lam-2*e)**100

def cond_32_possible(D, e):
    """Is (5e)^r <= (4D)^-4 for some r in (0,1)? The left side decreases in r, so this means 5e < (4D)^-4."""
    return 5*e < Fr(1, (4*D)**4)

def exponent_above('''),
 ("e5 &= all((Fr(2*j+2", "e5 &= omega_ok(2**10, 2**12, Fr(1, 2**7000)) and not omega_ok(5, 20, Fr(1, 10))   # second one is a control\n"
  "e5 &= cond_32_possible(2**13, Fr(1, 2**7000)) and not cond_32_possible(40, Fr(1, 1000)) and not cond_32_possible(64, Fr(1, 1000))\n"
  "e5 &= all((Fr(2*j+2"),
 ('"window lemma on %d random perturbed families, log10(length/lower bound) from %.1f to %.1f"', '"window lemma on %d random perturbed families (test, eps=1e-3, outside condition (3.2)), log10(length/lower bound) from %.1f to %.1f"'),
 ('"normalised slope differences in [%.2f, %.2f], inside [1/2, 2N] with N=5.', '"(test, eps=1e-3, outside condition (3.2)) normalised slope differences in [%.2f, %.2f], inside [1/2, 2N] with N=5.'),
 ('"covered share of a test interval: %s.', '"(test, eps=0 and 1e-3, outside condition (3.2) for eps=1e-3) covered share of a test interval: %s.'),
 ("eps=2^-7000 meets the explicit conditions and", "eps=2^-7000 meets the explicit conditions, including (3.2) and the one on omega, and"),
])
sub('out/README.md', [
 ("## Mechanism\n", "**Why d - 1/2 is the bar.** Berger and De Simoi (arXiv 1404.2308) prove dimension at least 1/2 for generic one-parameter unfoldings. For d-parameter families with such one-parameter slices, slicing gives d - 1/2.\n\n## Mechanism\n"),
 ("## Reproduce\n", "**Range of the numerical tests.** The tests for claims 2, 3 and 4 use N = 5 or 8, eps = 1e-3 (some covering cases eps = 0) and hand-picked (m', m). For eps = 1e-3 condition (3.2) of the proof fails for every r in (0,1), so these tests lie outside the range in which the proof works. They are evidence only. The claims rest on the proof.\n\n## Reproduce\n"),
 ("This eps meets the explicit conditions only.", "This eps meets the explicit conditions, which are (3.2) and omega <= (log N)/100, and both are checked."),
])
d = json.load(open('out/summary.json'))
i = next(i for i, n in enumerate(d['notes']) if n.startswith('Claims 2 to 4'))
d['notes'][i] = "Claims 2 to 4 are proved in proof.md. Their numerical tests use eps = 1e-3 or 0 and hand-picked orbit lengths. For eps = 1e-3 they lie outside condition (3.2) of the proof, so they are evidence only."
d['notes'].append("Why d - 1/2 is the bar: arXiv 1404.2308 gives dimension at least 1/2 for generic one-parameter unfoldings, and slicing turns this into d - 1/2 for d-parameter families with such slices.")
d['checker_note'] = ("The theorem rests on the written proof. The program checks the explicit inequalities of the proof and the exponent in exact arithmetic. It also tests the window, transversality and covering lemmas on random perturbed families, with controls that fail (evidence only, with eps = 1e-3 outside condition (3.2)).")
json.dump(d, open('out/summary.json', 'w'), indent=1)
E
python3 -I scripts/revise.py && cd out && date -u && python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt | cut -c1-230; date -u; wait; grep -n "^[0-9]\. \*" proof.md | cut -c1-60

description:
Apply the seven fixes and rerun the checker

timeout:
150000
````

### TOOL RESULT  2027-01-02T10:37:02

````
[Be26c]
Berger P. (text generated by), $C^{\infty}$ -Kolmogorov typicality of diffeomorphisms exhibiting infinitely many sinks , hexagon:2612.09446, 2026.

[BGH24]
Sat Jan  2 10:36:20 UTC 2027
== papers that cite 2510.12929: 4, 0 with sink/attractor/newhouse/parameter/dimension
[1]+  Done                    ( timeout 100 python3 -I ../..//TOOLS/list_citing.py 2510.12929 --grep sink,attractor,Newhouse,parameter,dimension 2>&1 | grep "== papers" -A6 | cut -c1-200 )  (wd: /WORK)
(wd now: /WORK/out)
exit 0
CLAIM 1: PASS  explicit one-step inequalities of the proof hold for eps=1/1000, N=5..199 and N=2^8..2^39. Controls fail as they must
CLAIM 2: PASS  window lemma on 6 random perturbed families (test, eps=1e-3, outside condition (3.2)), log10(length/lower bound) from 2.4 to 2.8
CLAIM 3: PASS  (test, eps=1e-3, outside condition (3.2)) normalised slope differences in [1.00, 3.14], inside [1/2, 2N] with N=5. Control without the term i*q: max 3.8e-06
CLAIM 4: PASS  (test, eps=0 and 1e-3, outside condition (3.2) for eps=1e-3) covered share of a test interval: 0.73, 0.85, 0.80, 0.92. Control without the term i*q: 0.080, 0.016
CLAIM 5: PASS  N=2^10, r=1/100, eps=2^-7000 meets the explicit conditions, including (3.2) and the one on omega, and gives s_*>0.57. Limit value of s_* for N=2^j is (2j+2)/(3j+8) -> 2/3
Sat Jan  2 10:37:02 UTC 2027
248:1. *What is used.* Only the $C^2$ size of $\varphi$ on $
249:2. *Numerical tests.* The program `verify.py` tests Lemm
250:3. *Role of the second parameter.* Without the term $iq$
251:4. *The maps are not invertible.* The question is about 
252:5. *Limit of the method.* The bound proved for the codim
````

## ASSISTANT  2027-01-02T10:37:07

The checker passes with the new exact tests for `omega` and (3.2). Last step: put real clock times in the log, record today's repeated search, and do a consistency check.

### TOOL CALL Bash  2027-01-02T10:37:17

````
command:
cd /WORK/out; python3 -I - <<'E'
import re
s=open('log.md').read().split('\n'); out=[]
for L in s:
    if 'Final state of all files' in L: continue
    L=L.replace("2027-01-02 after 09:52. Dead end","2027-01-02 09:52 to 10:08. Dead end")
    L=L.replace("2027-01-02 before 10:17. Wrote and ran the checker.","2027-01-02 10:11. Wrote and ran the checker.")
    L=L.replace("2027-01-02 before 10:17. Wrote the full proof, went","2027-01-02 10:15 to 10:17. Wrote the full proof, went")
    L=L.replace("2027-01-02 after 10:18. Added","2027-01-02 10:17 to 10:19. Added")
    out.append(L)
s='\n'.join(out).rstrip()+'''
- 2027-01-02 10:19. First version of all files finished. The times from 09:52 on were first logged as "before" or "after". They now give the start times in the session record.
- 2027-01-02 10:34 to 10:36. Revision after the report. Proof: corrected the quantifier in fact (ii) of Proposition 8, named the uniform lower bound for a in Lemma 5 step 3, explained why d - 1/2 is the bar, and stated that the numerical tests lie outside condition (3.2). No statement changed.
- 2027-01-02 10:34 to 10:36. Repeated the search for prior work: public issues, papers that cite arXiv 2510.12929, 2612.43810, 2612.22216 and 1404.2308, and one extended web search. Nothing on a bound for every family in an open set. This area moves fast, so the search should be repeated on the day of release.
- 2027-01-02 10:36. Checker extended by exact tests of the condition on omega and of condition (3.2), with controls. All five checks pass.
'''
assert 'before 10' not in s and 'after 10' not in s and 'after 09' not in s
open('log.md','w').write(s)
r=open('README.md').read()
a="* Berger and De Simoi, arXiv 1404.2308: dimension"
assert r.count(a)==1
r=r.replace(a,"* Hexagon 2612.09446, the version for diffeomorphisms with infinitely many sinks. It is named in the reference list of arXiv 2612.43810 and was not opened here.\n"+a)
r=r.rstrip()+"\n\nThe search for prior work was last repeated on 2027-01-02 (UTC). Several related papers appeared in December 2026, so it should be repeated on the day of release.\n"
open('README.md','w').write(r)
E
cat >> ../notes.md <<'E'
Revision 10:34-10:40: all 7 points of the review fixed. Point 6 worded with the genericity hypothesis of 1404.2308. Point 7 repeated today, must be repeated at release.
E
grep -n ";" README.md log.md proof.md sources.md summary.json check_output.txt | head; grep -niE "notes_plan\.md|brief|notes_literature\.md|review|list_issues\.py|notes\.md|grade" *.md summary.json verify.py | head
tail -9 log.md | cut -c1-110; sed -n '/Step 3, the window/,/Step 4/p' proof.md | cut -c1-500
python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']),len(d['notes']))"
mkdir -p /tmp/v2416 && cp verify.py /tmp/v2416/ && (cd /tmp/v2416 && python3 -I verify.py | cmp - /WORK/out/check_output.txt && echo same output)
python3 -I ../../..//TOOLS/list_issues.py PC-2416 | head -2; ls; date -u

description:
Finish the log and README, then verify consistency and rerun the checker

timeout:
150000
````

### TOOL RESULT  2027-01-02T10:37:59

````
- 2027-01-02 09:52. Session start. Public issue search: no issue on this problem.
- 2027-01-02 09:52 to 10:08. Dead end: with one parameter, windows of different itineraries can coincide for s
- 2027-01-02 10:11. Wrote and ran the checker. All five checks pass, all controls fail as they must.
- 2027-01-02 10:15 to 10:17. Wrote the full proof, went through it line by line, corrected constants in the tw
- 2027-01-02 10:17 to 10:19. Added a direct iteration test for the sinks. Its first version failed, because it
- 2027-01-02 10:19. First version of all files finished. The times from 09:52 on were first logged as "before"
- 2027-01-02 10:34 to 10:36. Revision after the report. Proof: corrected the quantifier in fact (ii) of Propos
- 2027-01-02 10:34 to 10:36. Repeated the search for prior work: public issues, papers that cite arXiv 2510.12
- 2027-01-02 10:36. Checker extended by exact tests of the condition on omega and of condition (3.2), with con
*Step 3, the window.* Let $[t_-,t_+]=\{-\frac12\le T\le\frac12\}$. By Step 1 $t_+<t_*$. On $[t_-,t_*]$ we have $|T|\le2$, so $T'\ge a\ge D_-^{m'}$ by Step 1 and (3.1), where $a$ and $\Pi$ depend on $t$ and the lower bound does not. Since $T(t_*)-T(t_-)\le2$ for large $m'$, this gives $t_*-t_-\le2D_-^{-m'}$. By Lemma 4 $|\partial_tp_w|\le\Pi^{-1}\le\lambda_-^{-m'}$ for every $t$. So for $t\in[t_-,t_*]$,
$$0\le P_w(k,q)-p(t)\le2D_-^{-m'}\lambda_-^{-m'}\le\rho$$
for large $m'$, because $D_->N$. On $[t_-,t_+]$ we have $\det(I-\mathcal M)=1-T+\det\mathcal M\ge\frac14$. By (4.1) $\dot p$ has no zero there, $p$ is strictly monotone, and $W_{w,k}(q):=p([t_-,t_+])$ is a closed interval. Its length is at least $(t_+-t_-)\cdot\frac1{4\max|E|}\ge\frac1{3\max a}\cdot\frac1{4\max|E|}$.

*Step 4, bound for $E$.* Let $\hat F_j(X,p)=(F_j(X,p),p)$ and $\hat{\mathcal M}=D(\hat F_{n-1}\circ\cdots\circ\hat F_0)$, a product of $3\times3$ matrices. Then $\hat{\mathcal M}e_p=(H,1)$ and $\hat{\mathcal M}e_y=(\mathcal Me_y,0)$. So $|H|\le\|\hat{\mathcal M}\|$, and $|\det[H,\mathcal Me_y]|\le\|\Lambda^2\hat{\mathcal M}\|$, because $\det[H,\mathcal Me_y]$ is a coordinate of $\Lambda^2\hat{\mathcal M}(e_p\wedge e_y)$. The norm of $\Lambda^2$ of a matrix is the product of its two largest singu
[setup value] full solution 106 6
same output
0 issue(s) name PC-2416
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
Sat Jan  2 10:37:59 UTC 2027
````

## ASSISTANT  2027-01-02T10:38:05

All seven points in `notes_review.md` are fixed. The theorem and its claims are unchanged, and the checker passes all five claims (exit 0, same output when run from a separate folder).

1. **Range of the tests:** the checker, its output, `README.md`, `proof.md` and `summary.json` now say that the `eps = 1e-3` tests for claims 2 to 4 lie outside condition (3.2). They are evidence only, and the claims rest on the proof.
2. **Log times:** the "before" and "after" entries now carry start times from the session record.
3. **Proposition 8, fact (ii):** it now reads "for a given `w`".
4. **Lemma 5, step 3:** it now uses the uniform lower bound `D_-^m'` for `a`.
5. **Condition on `omega`:** claim 5 now tests it exactly, and I added an exact test of (3.2). Both have controls that fail as they should.
6. **Why `d - 1/2` is the bar:** I added the explanation, but not exactly as the reviewer put it. The 1/2 bound in arXiv 1404.2308 holds for generic one-parameter unfoldings, so the text states that hypothesis.
7. **Prior work:** I repeated the search today and found nothing on a bound for every family in an open set. It still has to be repeated on the day of release, and `README.md` and `log.md` say so.

`README.md` now also lists Hexagon 2612.09446 as a related text that I did not open.

Done.
