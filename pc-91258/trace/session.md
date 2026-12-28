# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91258. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T06:59:01 to 2026-12-28T08:44:32.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T06:59:01

[Instruction text removed. It starts the work on PC-91258 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T06:59:04

````
command:
cd /WORK/PC-9011259; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-9011259 | head -40

description:
List the folder and public issues
````

### TOOL RESULT  2026-12-28T06:59:04

````
Mon Dec 28 06:59:04 UTC 2026
.:
total 124
drwxrwxr-x   7 user user  4096 Dec 28 06:59 .
drwxrwxr-x 997 user user 36864 Dec 28 06:58 ..
-rw-rw-r--   1 user user  6440 Dec 28 06:54 notes_statement.md
-rw-rw-r--   1 user user  2990 Dec 28 06:56 code_search.md
drwxrwxr-x   4 user user  4096 Dec 28 06:56 dl
drwxrwxr-x   2 user user  4096 Dec 28 06:45 input
drwxrwxr-x   2 user user  4096 Dec 28 06:58 out
-rw-rw-r--   1 user user  5021 Dec 28 06:54 notes_plan.md
-rw-rw-r--   1 user user  4720 Dec 28 06:58 notes_literature.md
drwxrwxr-x   3 user user  4096 Dec 28 06:58 probe
drwxrwxr-x   2 user user  4096 Dec 28 06:52 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 28 06:45 .
drwxrwxr-x 7 user user 4096 Dec 28 06:59 ..
-rw-rw-r-- 1 user user    2 Dec 28 06:45 accepted_results.json
-rw-rw-r-- 1 user user 6442 Dec 28 06:45 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 06:45 proposal_comments.md
-rw-rw-r-- 1 user user 6774 Dec 28 06:45 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 06:45 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 06:45 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 06:58 .
drwxrwxr-x 7 user user 4096 Dec 28 06:59 ..
-rw-rw-r-- 1 user user 1237 Dec 28 06:58 log.md
-rw-rw-r-- 1 user user 2364 Dec 28 06:58 sources.md
   59   889  5021 notes_plan.md
   70  1124  6440 notes_statement.md
   39   771  4720 notes_literature.md
  168  2784 16181 total
0 issue(s) name PC-9011259
````

### TOOL CALL Bash  2026-12-28T06:59:05

````
command:
cd /WORK/PC-9011259; cat notes_plan.md notes_statement.md | cut -c1-3000 | head -250

description:
Read the plan and brief
````

### TOOL RESULT  2026-12-28T06:59:05

````
[setup line removed]

## Main target
Theorem (negative answer). Let the wall be C-infinity, strictly convex, positively curved, centrally symmetric, with R > max rho. If the magnetic
billiard map has two essential invariant circles made of four-periodic states with rotation numbers 1/4 and 3/4 at the same R, the wall is a circle.

## What counts as settled
A proof covering every pair of extreme radii (a,b), 0 < b < a < 1 with a^2+(1-b)^2 < 1 (units R = 1). It may be computer assisted, with rigorous
interval arithmetic and written analysis at the non-compact ends. Excluding boxes of (a,b) is only partial (the proposers did that already).

## Routes
Route A (best). Show that the polar angle from minimum radius b to the next maximum a exceeds pi/2. It must equal pi/2, so no noncircle exists.
1. Orbits are parallelograms, action maximality, F_+ <= C_+ and F_- <= C_-, critical radii only {a,b}, perpendicular. KNOWN from the proposal's
   analysis (proof.md pages 4 to 12). I rechecked the algebra of the later steps, not every line of the twist-map part. Must be reproved in our text.
2. Weak field a <= about 0.25: use only the slope bound at plus contacts, |r'| <= v(r), T >= int_b^a dr/v. In the limit a -> 0 it is exact:
   T/(pi/2) = average of sqrt(1+k/S) > 1, k = 2ab/(a^2+b^2). ROUTINE in the limit. Uniform version at finite a: one OPEN step, with a clear
   idea (same substitution, correction O(a^2) against a gain of order k log(1/k), where k >= about a).
3. Compact middle: a in [0.25, a1], a/b >= 1+eta. Finite-step cost with contact on the plus branch and test on the minus branch, sum > pi/2.
   ROUTINE but laborious (interval covering, 8 to 24 radius steps are enough away from the disk).
4. Near disk (a/b -> 1) uniformly, including a -> 1. The limit bound is T = sqrt2 * pi/2 for every tau. The proposers have a non-effective
   proof for a <= a0. Needed: an effective version, or compactness in rescaled variables. a -> 1 forces b -> 1, with
   delta/(1-tau) <= about 1/2, so the rescaled box is compact. One OPEN step, regular perturbation, margin about 30 percent.
Route B. One analytic inequality for all (a,b): a substitution making the integrand of the angle visibly > 1, as in the weak-field limit.
   One open step, elegant, no clear formula yet for finite field.
Route C. Construction of an example. The probe says it is impossible. Do not try.

## Probe
- Lower bound for the transition angle T in units of pi/2 (need > 1), double precision, NOT rigorous.
- probe/dp.py (finite steps, best partition by dynamic programming): all 63 pairs in runs/dp3.log are above 1. a from 0.03 to 0.999, b from
  almost the geometric limit to near a. Smallest value 1.0475 at a = 0.03. For a >= 0.3 the smallest is 1.1875. Largest about 1.40.
- Values that looked below 1 near the disk (a = 0.3, b = 0.99a) were resolution: 0.81, 1.00, 1.19, 1.28 for n = 80, 160, 320, 480 steps.
- probe/ode.py (slope bound only): above 1 for all tested b when a <= 0.3 (minimum 1.0047 at a = 0.003). Fails at a = 0.45 and 0.6 (0.98, 0.91).
- probe/corner.py: weak-field limit T(k) from 1.00004 (k = 1e-5) to 1.41404 (k = 0.999), always > 1.
- The margin goes to 0 only as a -> 0 and b/a -> 0 together. No sign of a counterexample.
- An early version had a bug (F_- is not monotone in the angle). Fixed. Do not trust runs/dp1.log and dp2.log. T.py is also superseded.

## The bar
- Bialy arXiv:2610.33782 Theorem 1.1: noncircular examples near circles for 1/4 and 3/4 separately. Section 7: disks have both.
- Bialy Theorem 1.2: circle if the wall has k-fold symmetry (k = 4: quarter turn) with extra conditions.
- Proposal analysis (repo DelicateNorman/opposite-magnetic-fours): disk if a <= a0 < 1 and a/b close to 1 (not effective), and exclusion
  of 0.58 <= a <= 0.62, 0.38 <= b <= 0.42. This is the closest earlier result.
- Two web searches and the records of two Zenodo preprints (25302665, 25625401) showed no resolution. Full Zenodo text
[... 7433 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:59:05

````
command:
cd /WORK/PC-9011259; cut -c1-2500 notes_literature.md | head -150

description:
Read the prior-work notes
````

### TOOL RESULT  2026-12-28T06:59:05

````
[setup line removed]
Closest earlier result: Zhang and Cui, repo DelicateNorman/opposite-magnetic-fours (commit 62808fe, 2026-12-28), proof.md "Relative roundness" to "The angular contradiction" and "The finite exclusion": circle if a <= a0 < 1 and a/b close to 1 (not effective), plus one excluded box. No global theorem.

## By source type (searched 2026-12-28)
- Papers: Bialy arXiv:2610.33782 (Theorems 1.1, 1.2, Sections 6, 7, 14) states the question as open. Related papers (2209.12743, 2106.06956, 2402.19154, 1711.10541, 2609.18937, 2602.12896, 2510.03790, 2508.08990, 2612.22621, 2610.24848) do not answer it. Most were checked by abstract and word search only.
- Citing papers: one listed, Peng and Wu (Zenodo). It mentions Theorem 1.1 only as context. OpenAlex since June 2026 and Crossref since September 2026 show no other candidate by title.
- Public issues: only the proposal #11259 (one automatic comment). No issue names 2610.33782. #1719 (PC-1596, strong field, needs a foliation) is a different regime. #8856, #8857, #8858 and #9485 are about non-magnetic billiards, see Warning.
- Theses: two catalogue searches (50 and 25 hits, first 25 of each seen), a third with no hit, one web search. Nothing on the question by title. Li, ISTA 2026: record page only, abstract is about spectral rigidity. No thesis chapter was opened.
- GitHub: code_search.md has one real match, the proposers' repo. It has one commit. Its owner has no other repo on this among the 30 most recent. Repository search for "magnetic billiard" (8 hits) shows no other candidate by name. The other code_search.md hits were not opened (unrelated by name).
- Zenodo: 5 records for "magnetic billiards". Full sources of 25302665 and 25625401 searched by keyword: both only cite Bialy's separate families. 24852274 is about polynomial integrals (its abstract read on aiXiv).
- Personal pages: Bialy's TAU page (no preprint list beyond arXiv links), aiXiv search page, five web searches aimed at github.io, Zenodo or preprints. Nothing.
- Failed: preprints.org 202512.2440 (blocked). ICM survey DOI 10.1137/25M1804078 gave 403, but the arXiv version 2510.03790 was used.

## Main target: impossibility for all (a,b)
Abstract statement: let K be a centrally symmetric convex curve inside its tangent R-disks. If for each boundary point A both max over B of
[S(A,B) + D(A,B)] and max over B of [S(A,B) - D(A,B)] are independent of A (S = arc length plus segment area terms of the parallelogram A,B,-A,-B, D = its
half-area type determinant), then K is a circle.
- Queries: both rotation numbers with magnetic billiard, "magnetic Radon" with both branches, coexistence with noncircular, parallelograms with perimeter plus
  and minus area constant, two rational caustics and rigidity, the same with github, github.io, Zenodo, preprint, aixiv.
- Read: 2610.33782 cache lines 60 to 150, 640 to 790, 1180 to 1212. Repo proof.md lines 202 to 228, 351 to 372, 511 to 528.
- Found: no theorem giving it as a corollary. Theorem 1.2 needs a quarter-turn symmetry and one curve. 2209.12743 bounds locally maximising orbits
  between the 1/4 and 3/4 curves, but those are one family reversed (no field), so noncircles exist there.
- PUBLIC already: the reduction (facts 1 to 6 of the brief), the two-action comparison, the keep-the-partner-fixed step, the near-disk case for a <= a0.
- NEW: exclusion for all (a,b), the end a -> 1, the weak-field end with b/a not near 1, any effective near-disk constant.

## Fallbacks (the plan names none, these are its natural partial results)
- Weak field only (a <= about 0.25, all b): abstract statement is the same with small a. Not found anywhere. New but partial. The part near a/b = 1 is public.
- Near disk only: abstract statement is the same with a/b near 1. PARTLY KNOWN (repo). Only effectivity and uniformity as a -> 1 would be new. Weak.
- More boxes of (a,b): PARTLY KNOWN (repo method and box a in [.58,.62], b in [.38,.42]). Not worth it.

## Warning for the next stage
- Bialy's item 1 does not req
[... 719 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:59:09

````
command:
cd /WORK/PC-9011259; cat input/proposal_comments.md input/related_index.md out/log.md out/sources.md; ls -R dl probe runs | head -60; cut -c1-1500 input/proposal_issue.md | head -80

description:
Read proposal, log and folder contents
````

### TOOL RESULT  2026-12-28T06:59:09

````
# Comments on proposal #11259 (1)

## Schuture, 2026-12-28T03:03:28Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>
Pending proposal #11259, no problem number yet, so no issue names it.
# Log

- 2026-12-28 06:45 UTC. Read the problem statement and the sources. No earlier full answer found.
- 2026-12-28 06:49 UTC. A slope bound that takes the larger slope over each family separately was tried first. It gave no usable result.
- 2026-12-28 06:50 UTC. Finite-step angle bound computed numerically. A root-finding error (the minus action is not monotone in the angle) was found and fixed, and the runs were repeated. All 63 tested pairs of radii then gave more than a quarter turn. Not rigorous.
- 2026-12-28 06:52 UTC. The slope bound for plus contacts alone exceeds a quarter turn in all tests with a at most 0.3. It fails at a = 0.45 for some b, and at a = 0.6. The weak-field limit has a closed integral above a quarter turn.
- 2026-12-28 06:53 UTC. Low values close to the disk were traced to coarse partitions. They rise with refinement.
- 2026-12-28 06:54 UTC. Preparation finished. Next step is a proof of the negative answer.
- 2026-12-28 06:58 UTC. Prior-work search finished. No public answer found. The closest source is the analysis attached to the proposal (near-disk case and one box of radii). Existing constructions with two rational invariant circles concern walls without central symmetry and without a field.
# Sources opened

- M. Bialy, Magnetic billiards: duality and magnetic Radon property, https://arxiv.org/abs/2610.33782 . Sections 1, 6 to 14. Taken: assumption R > max rho, Theorems 1.1 and 1.2, the disk example with both families, open question 1 in Section 14.
- X. Zhang and Z. Cui, analysis attached to the problem proposal, https://github.com/DelicateNorman/opposite-magnetic-fours (commit 62808fe93499d533763b2603ecbd2ea0f34c9a86), files proof.md and log.md. Taken: the action functions, the two inequalities, the perpendicular critical pairs, the near-disk result, one excluded box of radii.
- Q. Peng and P. Wu, https://doi.org/10.5281/zenodo.25625401 . Record page only. No statement on coexistence seen there.
- P. Wu and Q. Peng, https://doi.org/10.5281/zenodo.25302665 . Record page only. No statement on coexistence seen there.

Added by the prior-work search (2026-12-28):

- Q. Peng and P. Wu, https://doi.org/10.5281/zenodo.25625401 . Full TeX source searched by keyword, introduction around Theorem A read. It cites Bialy's Theorem 1.1 as context. No coexistence statement found.
- P. Wu and Q. Peng, https://doi.org/10.5281/zenodo.25302665 . Full TeX source searched by keyword. It mentions curves of rotation number 1/4 or 3/4. No coexistence statement found.
- https://arxiv.org/abs/2209.12743 . Abstract and statements on circles. Ordinary billiards, region between the 1/4 and 3/4 curves.
- https://arxiv.org/abs/2106.06956 . Abstract. k-fold symmetric tables with a curve of k-periodic orbits, no magnetic field.
- https://arxiv.org/abs/1711.10541 . Abstract. Rigidity for coexisting caustics of periods 2 and 3 near the circle.
- https://arxiv.org/abs/2402.19154 . Abstract. Four-periodic curves in centrally symmetric symplectic billiards.
- https://arxiv.org/abs/2609.18937 . Abstract. Polynomial integrals in 
[... 8094 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:59:09

````
command:
cd /WORK/PC-9011259; wc dl/repo/proof.md; sed -n 1,235p dl/repo/proof.md

description:
Read the proposers' reduction
````

### TOOL RESULT  2026-12-28T06:59:09

````
536  4613 31813 dl/repo/proof.md
# Can both magnetic fours coexist?

## One table, one field, two senses of circulation

Question due to Michael (Misha) Bialy, Section 14, question 1 of [Magnetic billiards: duality and magnetic Radon property](https://arxiv.org/abs/2610.33782v2).

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Problem presentation and supporting results for review.

Consider a charged particle in a planar convex cavity. It moves in circular arcs in a constant perpendicular magnetic field and reflects specularly. Can a noncircular, centrally symmetric cavity support two continuous families of closed four-impact trajectories, one going around in each sense?

**Here we rule out coexistence near every allowed disk.** Closeness is measured by the ratio of largest to smallest central radius. No derivative closeness or smooth one-parameter deformation is required. The exclusion is uniform down to arbitrarily small positive fields provided the outer radius in Larmor units stays bounded away from one.

We also give a separate, finite-amplitude exclusion with an interval certificate. The outer and inner radii in this test can vary independently in $[0.58,0.62]$ and $[0.38,0.42]$, respectively.

The general question remains beyond these arguments. Reverse traversal of an orbit is not a second solution at the same field.

\newpage

# The literature question

Use a smooth strictly convex closed planar boundary with positive curvature, centrally symmetric about the origin. A unit-speed particle follows counterclockwise arcs of fixed radius $R$ between boundary hits, with mirror reflection at each hit. Require Bialy's weak-field assumption (1):
$$
                       R>\max_{\partial\Omega}\rho ,
$$
where $\rho$ is the radius of curvature. The phase cylinder consists of boundary position and strictly inward outgoing direction; its map $T$ sends a state to the next reflected state.

**Can a noncircular such table at one value of $R$ have two essential invariant circles of four-periodic states, of rotation numbers $1/4$ and $3/4$?** Essential means winding once around the phase cylinder. In the positive boundary lift each step advances strictly between zero and one perimeter. Four steps advance one perimeter on the first circle and three on the second.

These are the two branches of the centrally symmetric magnetic Radon construction in the source. We make explicit the noncircular requirement implicit in seeking coexistence beyond the disk example. The original question asks for a construction. An impossibility theorem would also answer it. Neither isolated periodic orbits nor examples at different fields would suffice.

We use $R=1$ below by scaling lengths. Write $r(\theta)$ for the polar radius, $b=\min r$ and $a=\max r$. Polar angles in radians can replace arclength in measuring turns.

\newpage

# Which hypotheses matter?

Bialy constructs noncircular examples near disks for the branches separately (Theorem 1.1 and Sections 7–13). One cannot simply combine the two constructions: they recover a boundary as output. His Theorem 1.2 concerns an additional matching rotational symmetry of the table, here a quarter turn, with further conditions. A half turn alone does not supply that symmetry.

An entire invariant curve at a rational rotation is a strong requirement. Every initial impact point must belong to the family. The reflection angle may depend on position. We do not assume the two families have the same underlying polygons or the same impact partners.

**Results proved below, for review.** Suppose there is coexistence.

1. Every critical radius has a perpendicular critical partner. On a noncircle the pair must have radii $a,b$ in some order. All boundary pairs satisfy two explicit action bounds, and either bound is attained with a suitable partner at any given point.
2. For every fixed $0<a_0<1$ there is $\eta>0$ such that $a\le a_0$ and $a/b<1+\eta$ imply a disk. This remains uniform as $a$ tends t
[... 11567 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:02:20

````
command:
cd /WORK/PC-9011259; mkdir -p work; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; python3 --version
cat > notes.md <<'E'
# Notes PC-9011259 (started 2026-12-28 06:59 UTC)
KEY IDEA (07:1x): compare the wall with the ELLIPSE of semi-axes a,b (its min-to-max angle is exactly pi/2). Weak-field limit: at every plus
contact slope <= ellipse slope at same radius (exact 3-line proof: (s0-x^2)(s0-y^2)=D^2>=a^2b^2). Finite field: theta_c-theta_E has interior
extremum x*; there slopes agree and the curve lies on one side of the rotated ellipse; test the OTHER action inequality on the ellipse.
Coordinates: m=mu1+mu2, n=mu1-mu2 (half arcs), g=cos n: S=m+g sin m, D=G cos e, G=g-cos m, x^2=1-g cos m+G sin e, y^2 = same with minus.
a^2,b^2=(1-cos m0)(1 +- sin e0), admissible iff sin e0<cos m0. tau=tan(m0/2).
E
cat > work/t1.py <<'E'
import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(1)
H=lambda q: np.arcsin(np.sqrt(q)/2)+np.sqrt(q*(4-q))/4
Hp=lambda q: .25*np.sqrt((4-q)/q)
def F(sg,x,y,u):
    s=x*x+y*y;w=2*x*y*np.sin(u);return H(s+w)+H(np.maximum(s-w,0))+sg*x*y*np.cos(u)
def slope(sg,x,y,u):
    s=x*x+y*y;w=2*x*y*np.sin(u);h1=Hp(s+w);h2=Hp(s-w)
    Fu=(h1-h2)*2*x*y*np.cos(u)-sg*x*y*np.sin(u)
    Fx=2*x*(h1+h2)+2*y*np.sin(u)*(h1-h2)+sg*y*np.cos(u)
    return -Fu,Fx
# ellipse: 1/r^2 = cos^2 t/b^2+ sin^2 t/a^2
def ell_t(a,b,x): return np.arcsin(np.sqrt(np.clip((1/b**2-1/x**2)/(1/b**2-1/a**2),0,1)))
def ell_r(a,b,t): return 1/np.sqrt(np.cos(t)**2/b**2+np.sin(t)**2/a**2)
def ell_s(a,b,t):
    r=ell_r(a,b,t);return r**3*(1/b**2-1/a**2)*np.sin(t)*np.cos(t)
def run(a,b,x,N=600):
    C={+1:2*H(a*a+b*b)+a*b,-1:2*H(a*a+b*b)-a*b}; t=ell_t(a,b,x);sl=ell_s(a,b,t);out={}
    ys=np.linspace(b,a,N)
    for sg in(1,-1):
        # contacts (y,u) with F=C, D>=ab (sg=1) or <=ab: u grid
        us=np.linspace(0,np.pi/2,1500,endpoint=False)
        Y,U=np.meshgrid(ys,us,indexing='ij');f=F(sg,x,Y,U)-C[sg]
        best=[]
        sols=[]
        I,J=np.nonzero(f[:,:-1]*f[:,1:]<0)
        pts={}
        for i,j in zip(I,J):
            uu=us[j]-f[i,j]*(us[j+1]-us[j])/(f[i,j+1]-f[i,j]);sols.append((i,ys[i],uu))
        # follow slope match sign changes between consecutive y, for matching branches (nearest u)
        sols=[(i,y,u,(lambda p:p[0]-sl*p[1])(slope(sg,x,y,u)),x*y*np.cos(u)-a*b) for i,y,u in sols]
        byi={}
        for s in sols: byi.setdefault(s[0],[]).append(s)
        for i in byi:
            for s in byi[i]:
                for s2 in byi.get(i+1,[]):
                    if abs(s[2]-s2[2])<.1 and s[3]*s2[3]<=0:
                        l=s[3]/(s[3]-s2[3]+1e-300);y=s[1]+l*(s2[1]-s[1]);u=s[2]+l*(s2[2]-s[2]);D=s[4]+l*(s2[4]-s[4])
                        if sg*D>=-1e-9: best.append((y,u,D))
        res=[]
        for y,u,D in best:
            if sg==1: dt=np.linspace(0,min(np.pi/2-t,np.pi/2-u),2000)[1:-1]; r=ell_r(a,b,t+dt); v=F(-1,r,y,u+dt)-C[-1]
            else: dt=np.linspace(0,min(t,u),2000)[1:]; r=ell_r(a,b,t-dt); v=F(1,r,y,u-dt)-C[1]
            k=np.argmax(v);res.append((y,u,D,v[k]/((a-b)**2*(x-b)*(a-x)/(a-b)**2),dt[k],r[k]))
        out[sg]=res
    return out
if __name__=="__main__":
    for a in(.1,.3,.5,.7,.9,.97):
        lo=1-np.sqrt(1-a*a)
        for fb in(.02,.3,.7,.95):
            b=lo+(a-lo)*fb
            for fx in(.05,.3,.6,.95):
                x=b+(a-b)*fx;o=run(a,b,x)
                print(a,round(b,4),fx,*[(s,[tuple(np.round(r,4)) for r in o[s]]) for s in o])
E
python3 work/t1.py > work/t1.log 2>&1; head -100 work/t1.log | cut -c1-260

description:
Test the ellipse comparison idea numerically
````

### TOOL RESULT  2026-12-28T07:02:28

````
2.3.4 1.16.3 1.4.1 1.14.0
Python 3.12.9
0.1 0.0069 0.05 (1, []) (-1, [])
0.1 0.0069 0.3 (1, [(np.float64(0.1), np.float64(1.3685), np.float64(0.0), np.float64(0.8008), np.float64(0.1827), np.float64(0.0998))]) (-1, [])
0.1 0.0069 0.6 (1, []) (-1, [])
0.1 0.0069 0.95 (1, []) (-1, [(np.float64(0.1), np.float64(1.5563), np.float64(-0.0006), np.float64(-0.2101), np.float64(1.5489), np.float64(0.0069))])
0.1 0.0335 0.05 (1, []) (-1, [])
0.1 0.0335 0.3 (1, []) (-1, [(np.float64(0.1), np.float64(0.9753), np.float64(-0.0004), np.float64(-0.013), np.float64(0.9737), np.float64(0.0335))])
0.1 0.0335 0.6 (1, []) (-1, [(np.float64(0.0997), np.float64(1.2242), np.float64(-0.0009), np.float64(-0.4095), np.float64(0.8647), np.float64(0.0357))])
0.1 0.0335 0.95 (1, []) (-1, [(np.float64(0.0952), np.float64(1.3772), np.float64(-0.0016), np.float64(-13.6809), np.float64(0.0413), np.float64(0.0935))])
0.1 0.0715 0.05 (1, []) (-1, [(np.float64(0.0998), np.float64(0.2184), np.float64(-0.0), np.float64(-1.5254), np.float64(0.06), np.float64(0.0724))])
0.1 0.0715 0.3 (1, []) (-1, [(np.float64(0.0982), np.float64(0.5061), np.float64(-0.0003), np.float64(-2.2297), np.float64(0.1043), np.float64(0.0777))])
0.1 0.0715 0.6 (1, []) (-1, [(np.float64(0.0943), np.float64(0.648), np.float64(-0.0005), np.float64(-3.8481), np.float64(0.0833), np.float64(0.0861))])
0.1 0.0715 0.95 (1, []) (-1, [(np.float64(0.0783), np.float64(0.4542), np.float64(-0.0002), np.float64(-9.647), np.float64(0.0243), np.float64(0.0982))])
0.1 0.0953 0.05 (1, []) (-1, [(np.float64(0.0998), np.float64(0.043), np.float64(-0.0), np.float64(-3.6374), np.float64(0.0063), np.float64(0.0955))])
0.1 0.0953 0.3 (1, []) (-1, [(np.float64(0.0988), np.float64(0.0931), np.float64(-0.0), np.float64(-4.0143), np.float64(0.0128), np.float64(0.0966))])
0.1 0.0953 0.6 (1, []) (-1, [(np.float64(0.0975), np.float64(0.1034), np.float64(-0.0), np.float64(-4.3952), np.float64(0.0131), np.float64(0.098))])
0.1 0.0953 0.95 (1, []) (-1, [(np.float64(0.0956), np.float64(0.0483), np.float64(-0.0), np.float64(-4.8163), np.float64(0.0055), np.float64(0.0998))])
0.3 0.0511 0.05 (1, [(np.float64(0.2999), np.float64(0.6279), np.float64(0.0001), np.float64(2.1709), np.float64(0.8953), np.float64(0.2961))]) (-1, [])
0.3 0.0511 0.3 (1, [(np.float64(0.2991), np.float64(1.1343), np.float64(0.0006), np.float64(0.9244), np.float64(0.3614), np.float64(0.2975))]) (-1, [])
0.3 0.0511 0.6 (1, [(np.float64(0.2984), np.float64(1.3108), np.float64(0.0), np.float64(0.9403), np.float64(0.1727), np.float64(0.2978))]) (-1, [])
0.3 0.0511 0.95 (1, []) (-1, [(np.float64(0.299), np.float64(1.5307), np.float64(-0.0119), np.float64(-0.6571), np.float64(1.5193), np.float64(0.0511)), (np.float64(0.2998), np.float64(1.5495), np.float64(-0.0135), np.float64(-0.1662), np.float64(1.5193), np.f
0.3 0.1222 0.05 (1, []) (-1, [])
0.3 0.1222 0.3 (1, []) (-1, [])
0.3 0.1222 0.6 (1, []) (-1, [(np.float64(0.2996), np.float64(1.201), np.float64(-0.0119), np.float64(-0.0999), np.float64(1.1831), np.float64(0.1222))])
0.3 0.1222 0.95 (1, []) (-1, [(np.float64(0.2827), np.float64(1.3491), np.float64(-0.0186), np.float64(-15.6317), np.float64(0.3381), np.float64(0.2149))])
0.3 0.2238 0.05 (1, []) (-1, [(np.float64(0.2995), np.float64(0.2208), np.float64(-0.0006), np.float64(-1.2268), np.float64(0.1354), np.float64(0.2248))])
0.3 0.2238 0.3 (1, []) (-1, [(np.float64(0.2957), np.float64(0.5128), np.float64(-0.0036), np.float64(-2.0078), np.float64(0.2678), np.float64(0.2324))])
0.3 0.2238 0.6 (1, []) (-1, [(np.float64(0.2858), np.float64(0.6567), np.float64(-0.0061), np.float64(-4.0489), np.float64(0.2503), np.float64(0.2506))])
0.3 0.2238 0.95 (1, []) (-1, [(np.float64(0.2425), np.float64(0.4567), np.float64(-0.0027), np.float64(-12.8809), np.float64(0.0809), np.float64(0.2923))])
0.3 0.2873 0.05 (1, []) (-1, [(np.float64(0.2995), np.float64(0.0451), np.float64(-0.0), np.float64(-4.1912), np.float64(0.0174), np.float64(0.2878))])
0.3 0.2873 0.3 (1, []) (-1, [
[... 14429 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:03:41

````
command:
cd /WORK/PC-9011259; cat >> notes.md <<'E'
(07:3x) Numerics work/t1.py: at slope-matched PLUS contact the ellipse beyond x* always violates F_-<=C_- (all tests). Only the MAX of
phi=theta_c-theta_E is excluded this way; min type is not. Fix: phi(b)=phi(a)=0 and phi>0 near b (r'' at min determined exactly by degenerate
quadratic forms for both signs) => interior max exists => contradiction. Try also: no slope condition (all plus contacts with D>=D0).
Parameters: m0 in (0,pi/2), d=sin e0=kappa cos m0, x^2=K0(1+dX), K0=1-cos m0, q=1-X^2. Normaliser of violation: K0 d^2 q.
E
cat > work/t2.py <<'E'
import numpy as np, sys
sys.path.insert(0,'work')
from t1 import H,F,ell_t,ell_r,slope,ell_s
# for params (m0,kappa,X): all plus contacts (y grid), D>=D0; max over step; report min over contacts normalised, and slope-matched one
def go(m0,ka,X,ny=300):
    K0=1-np.cos(m0);d=ka*np.cos(m0);a=np.sqrt(K0*(1+d));b=np.sqrt(K0*(1-d));x=np.sqrt(K0*(1+d*X));q=1-X*X
    S0=2*H(2*K0);D0=a*b;t=ell_t(a,b,x)
    # contacts: param u; solve y from F_+ = C_+ (F_+ increasing in y)
    us=np.linspace(0,np.pi/2,ny,endpoint=False)
    # first find umax : D>=D0
    def ysol(u):
        lo=np.full_like(u,b);hi=np.full_like(u,a)
        for _ in range(60):
            mi=(lo+hi)/2;f=F(1,x,mi,u)-S0-D0;lo=np.where(f<0,mi,lo);hi=np.where(f<0,hi,mi)
        return lo
    lo,hi=0.,np.pi/2
    f0=lambda u:(lambda y:(x*y*np.cos(u)-D0))(ysol(np.array([u]))[0])
    g=np.array([1]);y=ysol(us);ok=(x*y*np.cos(us)>=D0)&(y<a*(1-1e-13))
    if not ok.any(): um=us[1]
    else: um=us[np.nonzero(ok)[0].max()+1] if np.nonzero(ok)[0].max()+1<ny else np.pi/2
    um=min(um,np.pi/2-1e-9)
    us=np.linspace(0,um,ny);y=ysol(us);ok=(x*y*np.cos(us)>=D0*(1-1e-12))&(np.abs(F(1,x,y,us)-S0-D0)<1e-9*S0*d*d)
    us=us[ok];y=y[ok]
    if len(us)==0:return None
    dt=np.linspace(0,1,1500)[1:]
    DT=dt[None,:]*np.minimum(np.pi/2-t,np.pi/2-us)[:,None]
    V=F(-1,ell_r(a,b,t+DT),y[:,None],us[:,None]+DT)-S0+D0
    V/=K0*d*d*q
    k=V.argmax(1);v=V.max(1);i=v.argmin()
    nu,de=slope(1,x,y,us);r=nu/de/ell_s(a,b,t)
    return v[i],us[i],us[-1],DT[i,k[i]],r[i],r.max()
if __name__=="__main__":
    for m0 in(.02,.1,.4,.8,1.2,1.5,1.55):
        for ka in(.02,.3,.7,.95,.995):
            o=[]
            for X in(-.99,-.6,0,.6,.99):
                r=go(m0,ka,X);o.append(r)
            print(m0,ka,' | '.join('None' if r is None else '%.3f D%.2f r%.2f/%.2f'%(r[0],r[3],r[4],r[5]) for r in o))
E
python3 work/t2.py

description:
Test violation for all plus contacts without the slope condition
````

### TOOL RESULT  2026-12-28T07:03:47

````
0.02 0.02 8.918 D0.00 r0.72/0.72 | 9.086 D0.01 r0.72/0.72 | 9.012 D0.01 r0.71/0.71 | 9.178 D0.01 r0.71/0.71 | 9.085 D0.00 r0.71/0.71
0.02 0.3 8.381 D0.05 r0.81/0.81 | 8.417 D0.19 r0.77/0.77 | 8.915 D0.17 r0.71/0.71 | 9.653 D0.10 r0.65/0.65 | 10.233 D0.02 r0.60/0.60
0.02 0.7 8.677 D0.42 r0.92/0.92 | 7.118 D0.44 r0.85/0.85 | 7.802 D0.24 r0.71/0.71 | 10.125 D0.12 r0.54/0.54 | 13.268 D0.02 r0.40/0.40
0.02 0.95 15.429 D1.08 r0.98/0.98 | 4.853 D0.28 r0.88/0.88 | 4.788 D0.14 r0.72/0.72 | 8.584 D0.06 r0.46/0.46 | 18.468 D0.01 r0.18/0.18
0.02 0.995 9.911 D0.62 r1.00/1.00 | 1.894 D0.10 r0.91/0.91 | 1.988 D0.05 r0.74/0.74 | 4.032 D0.02 r0.46/0.46 | 18.457 D0.00 r0.01/0.09
0.1 0.02 2.162 D0.00 r0.75/0.75 | 2.163 D0.01 r0.74/0.74 | 2.146 D0.01 r0.74/0.74 | 2.147 D0.01 r0.74/0.74 | 2.159 D0.00 r0.74/0.74
0.1 0.3 2.179 D0.06 r0.83/0.83 | 2.077 D0.22 r0.80/0.80 | 2.098 D0.18 r0.74/0.74 | 2.211 D0.11 r0.68/0.68 | 2.323 D0.02 r0.63/0.63
0.1 0.7 4.127 D0.70 r0.94/0.94 | 1.850 D0.47 r0.87/0.87 | 1.796 D0.26 r0.74/0.74 | 2.226 D0.13 r0.58/0.58 | 2.895 D0.02 r0.44/0.44
0.1 0.95 9.671 D1.12 r0.99/0.99 | 1.092 D0.29 r0.93/0.93 | 1.072 D0.14 r0.77/0.77 | 1.765 D0.07 r0.51/0.51 | 2.766 D0.01 r0.06/0.23
0.1 0.995 5.217 D0.78 r1.00/1.00 | 0.633 D0.14 r0.98/0.98 | 0.594 D0.07 r0.82/0.82 | 1.106 D0.03 r0.49/0.49 | 1.172 D0.01 r0.01/0.15
0.4 0.02 0.898 D0.00 r0.87/0.87 | 0.896 D0.02 r0.87/0.87 | 0.888 D0.02 r0.87/0.87 | 0.884 D0.02 r0.86/0.86 | 0.881 D0.00 r0.86/0.86
0.4 0.3 1.287 D0.11 r0.93/0.93 | 0.954 D0.32 r0.91/0.91 | 0.828 D0.24 r0.87/0.87 | 0.809 D0.14 r0.83/0.83 | 0.819 D0.02 r0.73/0.79
0.4 0.7 7.987 D1.08 r0.99/0.99 | 0.791 D0.56 r0.97/0.97 | 0.615 D0.31 r0.88/0.88 | 0.654 D0.18 r0.55/0.76 | 0.585 D0.03 r0.30/0.67
0.4 0.95 6.564 D1.23 r1.02/1.02 | 0.459 D0.43 r1.04/1.04 | 0.381 D0.21 r0.95/0.95 | 0.403 D0.12 r0.17/0.72 | 0.173 D0.02 r0.07/0.66
0.4 0.995 4.724 D1.20 r1.02/1.02 | 0.358 D0.36 r1.07/1.07 | 0.309 D0.18 r1.00/1.00 | 0.311 D0.10 r0.10/0.72 | 0.029 D0.01 r0.04/0.75
0.8 0.02 0.723 D0.00 r0.97/1.11 | 0.717 D0.02 r1.02/1.11 | 0.702 D0.03 r1.00/1.11 | 0.688 D0.02 r0.98/1.11 | 0.680 D0.00 r0.97/1.10
0.8 0.3 1.717 D0.23 r1.11/1.11 | 0.812 D0.42 r1.11/1.11 | 0.591 D0.34 r0.92/1.11 | 0.477 D0.22 r0.74/1.12 | 0.424 D0.03 r0.65/1.12
0.8 0.7 8.576 D1.14 r1.11/1.11 | 0.564 D0.66 r1.13/1.13 | 0.330 D0.44 r0.72/1.15 | 0.218 D0.25 r0.43/1.16 | 0.168 D0.04 r0.32/1.25
0.8 0.95 5.450 D1.28 r1.11/1.11 | 0.329 D0.64 r1.15/1.17 | 0.171 D0.39 r0.53/1.21 | 0.074 D0.22 r0.25/1.23 | 0.029 D0.03 r0.18/1.88
0.8 0.995 4.487 D1.29 r1.10/1.10 | 0.284 D0.62 r1.15/1.18 | 0.141 D0.38 r0.49/1.23 | 0.047 D0.21 r0.22/1.25 | 0.004 D0.03 r0.15/2.25
1.2 0.02 0.625 D0.01 r1.09/1.62 | 0.616 D0.03 r1.03/1.62 | 0.593 D0.04 r0.99/1.63 | 0.571 D0.03 r0.98/1.64 | 0.558 D0.00 r0.96/1.64
1.2 0.3 2.508 D0.33 r1.52/1.52 | 0.747 D0.52 r1.12/1.56 | 0.431 D0.42 r0.84/1.64 | 0.307 D0.26 r0.71/1.73 | 0.259 D0.04 r0.65/1.81
1.2 0.7 8.213 D1.12 r1.42/1.42 | 0.405 D0.83 r0.89/1.51 | 0.170 D0.58 r0.61/1.68 | 0.100 D0.33 r0.48/1.97 | 0.077 D0.05 r0.43/2.46
1.2 0.95 4.538 D1.27 r1.38/1.38 | 0.175 D0.88 r0.75/1.50 | 0.055 D0.58 r0.50/1.74 | 0.022 D0.33 r0.39/2.22 | 0.011 D0.05 r0.34/4.48
1.2 0.995 3.673 D1.29 r1.37/1.37 | 0.137 D0.88 r0.73/1.49 | 0.038 D0.58 r0.49/1.75 | 0.011 D0.33 r0.37/2.27 | 0.001 D0.05 r0.32/5.55
1.5 0.02 0.560 D0.01 r1.02/3.65 | 0.542 D0.03 r1.03/3.72 | 0.517 D0.04 r1.00/3.75 | 0.494 D0.03 r0.99/3.76 | 0.480 D0.01 r0.93/3.73
1.5 0.3 3.170 D0.36 r3.12/3.33 | 0.672 D0.55 r1.07/3.47 | 0.351 D0.45 r0.82/3.75 | 0.238 D0.28 r0.72/4.12 | 0.196 D0.04 r0.67/4.42
1.5 0.7 8.256 D1.09 r2.96/2.96 | 0.302 D0.92 r0.74/3.21 | 0.115 D0.67 r0.59/3.79 | 0.067 D0.40 r0.54/4.87 | 0.052 D0.06 r0.52/6.58
1.5 0.95 3.002 D1.33 r1.77/2.78 | 0.069 D1.04 r0.57/3.08 | 0.021 D0.73 r0.52/3.82 | 0.010 D0.43 r0.48/5.63 | 0.007 D0.07 r0.46/14.03
1.5 0.995 1.647 D1.38 r1.44/2.76 | 0.031 D1.05 r0.55/3.06 | 0.007 D0.74 r0.50/3.82 | 0.002 D0.43 r0.47/5.81 | 0.001 D0.07 r0.47/20.28
1.55 0.02 0.548 D0.01 r0.89/6.80 
[... 635 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:07:32

````
command:
cd /WORK/PC-9011259; cat >> notes.md <<'E'
(08:0x) work/t2.py: NO slope condition needed: for ALL plus contacts with D>=D0 some later ellipse point violates F_-<=C_-. (numerics, all m0,kappa,X)
Exact algebra found:
 tan(beta_+)=sin n (cos e+sin m)/(g(sin m+cos e)-cos(m+e)) slope at plus contact; ellipse slope tan(beta_E)=d sqrt(q)/k.
 dS=(dG+cos m dsigma)/sin m, sigma=c-g cos m, G=g-cos m=sqrt((K0+sigma)^2-p^2), p=A.B=-sin m sin n
 EXACT: S'-S0=(DG+c sigma)/sn-(1-cos mu)(g+c)/sn+(mu-sin mu), mu=m-m0, c=cos m0, sn=sin m0
 ellipse point A'=A cos t+C sin t: X'=sin(v+2t), X=sin v; A.C=K0 d sqrt q, AxC=D0.
 limit m0->pi/2 (d=kappa c): F_-<=C_- <=> (1-kX')(1+kX)>=(1-k^2)cos(Delta) (k=kappa).
 test at A'=max: V=gain-loss both proportional to E=K0c(1-kappa)+2c sigma-sigma^2 (handles kappa->1 degeneracy).
 cutoffs: scaled nu=K0 kappa d q N, mu=K0 kappa d q M, t=kappa sqrt(q) h.
E
cat > work/t3.py <<'E'
import numpy as np
# exact-form evaluation, double. contacts param N; solve M by bisection
def base(m0,ka,v):
    c=np.cos(m0);sn=np.sin(m0);K=1-c;d=ka*c;k=np.sqrt(1-d*d);return c,sn,K,d,k
def contact(m0,ka,v,n):
    # given n (array), solve m: S+D=C_+, with x fixed. returns m,g,eps, D/D0
    c,sn,K,d,k=base(m0,ka,v);X=np.sin(v);g=np.cos(n);C=m0+sn+K*k
    def f(m):
        G=g-np.cos(m);e=K*d*X+g*np.cos(m)-c;D2=G*G-e*e
        return m+g*np.sin(m)+np.sqrt(np.maximum(D2,0))-C
    lo=np.maximum(m0*0.0+n,0);hi=np.full_like(n,min(m0+1.0,np.pi/2+.5))
    for _ in range(70):
        mi=(lo+hi)/2;s=f(mi)<0;lo=np.where(s,mi,lo);hi=np.where(s,hi,mi)
    m=lo;G=g-np.cos(m);e=K*d*X+g*np.cos(m)-c;D=np.sqrt(np.maximum(G*G-e*e,0));return m,g,e,G,D
def contacts(m0,ka,v,nn=120):
    c,sn,K,d,k=base(m0,ka,v);q=np.cos(v)**2
    nmax=np.sqrt(2*K*ka*d*q)*1.6
    n=np.linspace(0,min(nmax,1.5),nn)
    m,g,e,G,D=contact(m0,ka,v,n);ok=D>=K*k*(1-1e-13)
    return [z[ok] for z in(n,m,g,e,G,D)]
def V(m0,ka,v,con,t):
    c,sn,K,d,k=base(m0,ka,v);n,m,g,e,G,D=con;q=np.cos(v)**2;X=np.sin(v)
    x2=K*(1+d*X);y2=1-g*np.cos(m)-e;p=-np.sin(m)*np.sin(n);r=K*d*np.sqrt(q);D0=K*k
    CxB=(r*D-D0*p)/x2;CB=(r*p+D0*D)/x2
    t=np.asarray(t)
    p1=np.cos(t)*p-np.sin(t)*CB;   # A' ahead: angle to B shrinks -> see sign below
    p1=np.cos(t)*p+np.sin(t)*CB;D1=np.cos(t)*D+np.sin(t)*CxB
    X1=np.sin(v+2*t);s2=(K*(1+d*X1)+y2)/2
    G1=np.sqrt(np.maximum(s2**2-p1**2,0));kk=1-s2;j=np.sqrt(G1**2+4*kk);g1=(G1+j)/2;m1=np.arccos((j-G1)/2)
    return m1+g1*np.sin(m1)-D1-(m0+sn-K*k),p1,D1
def slopes(m0,ka,v,con):
    c,sn,K,d,k=base(m0,ka,v);n,m,g,e,G,D=con;ce=D/G;se=e/G;q=np.cos(v)**2
    return np.sin(n)*(ce+np.sin(m))/(np.sin(m)*(g+se)+G*ce)/(d*np.sqrt(q)/k)
if __name__=="__main__":
    print("rows m0; cols kappa: max slope ratio / min V_max normalised K0 c^2 kap^2 q / min V_best")
    kas=(.05,.2,.4,.6,.8,.9,.97,.999)
    print(kas)
    for m0 in(.01,.05,.1,.2,.3,.4,.6,.9,1.2,1.4,1.55,1.57):
        o=[]
        for ka in kas:
            a=[];b=[];cc=[]
            for v in np.linspace(-np.pi/2,np.pi/2,42)[1:-1]:
                con=contacts(m0,ka,v)
                nrm=(1-np.cos(m0))*np.cos(m0)**2*ka**2*np.cos(v)**2
                a.append(slopes(m0,ka,v,con).max())
                tm=(np.pi/2-v)/2
                # orientation: A ahead increases |p|: p negative -> use con with sign
                b.append(min(V(m0,ka,v,con,tm)[0])/nrm)
                ts=np.linspace(0,1,200)[1:]*tm
                vv=np.array([V(m0,ka,v,con,t)[0] for t in ts]).max(0);cc.append(vv.min()/nrm)
            o.append('%.2f/%.2g/%.2g'%(max(a),min(b),min(cc)))
        print(m0,' '.join(o))
E
python3 work/t3.py

description:
Map where slope test and one-step test work
````

### TOOL RESULT  2026-12-28T07:08:01

````
rows m0; cols kappa: max slope ratio / min V_max normalised K0 c^2 kap^2 q / min V_best
(0.05, 0.2, 0.4, 0.6, 0.8, 0.9, 0.97, 0.999)
0.01 0.72/-7.1e+06/1.8e+02 0.78/-3.5e+05/1.4e+02 0.83/-5.9e+04/1e+02 0.88/-1.3e+04/77 0.94/60/60 0.97/53/53 0.98/46/46 0.98/17/17
0.05 0.74/-1.4e+06/35 0.79/-6.7e+04/27 0.84/-1.1e+04/19 0.89/-2.4e+03/14 0.95/11/11 0.97/9/9 0.98/7/7 0.99/2.2/2.2
0.1 0.75/-6.6e+05/17 0.81/-3.2e+04/13 0.85/-5.2e+03/9 0.90/-1.1e+03/6.6 0.96/4.7/4.7 0.98/3.7/3.7 0.98/2.4/2.4 1.02/0.38/0.38
0.2 0.79/-3.1e+05/8.1 0.84/-1.5e+04/5.9 0.88/-2.3e+03/4 0.93/-4.4e+02/2.8 0.97/1.8/1.8 0.99/1.2/1.2 1.00/0.61/0.61 1.04/0.053/0.053
0.3 0.83/-1.9e+05/5.1 0.87/-9e+03/3.6 0.91/-1.4e+03/2.4 0.95/-2.5e+02/1.6 0.99/0.93/0.93 1.00/0.58/0.58 1.01/0.24/0.24 1.05/0.016/0.016
0.4 0.87/-1.4e+05/3.6 0.91/-6.4e+03/2.5 0.94/-9.3e+02/1.6 0.97/-1.6e+02/1 1.00/0.55/0.55 1.02/0.32/0.32 1.03/0.12/0.12 1.08/0.0071/0.0071
0.6 0.98/-8.8e+04/2.1 1.00/-4e+03/1.4 1.01/-5.5e+02/0.87 1.03/-86/0.51 1.05/0.25/0.25 1.08/0.13/0.13 1.11/0.041/0.041 1.13/0.0023/0.0023
0.9 1.20/-6.2e+04/1.2 1.22/-2.7e+03/0.76 1.26/-3.6e+02/0.44 1.36/-55/0.24 1.65/0.11/0.11 1.70/0.05/0.05 1.72/0.015/0.015 1.75/0.00074/0.00074
1.2 1.64/-6.1e+04/0.72 1.73/-2.6e+03/0.45 1.90/-3.5e+02/0.25 2.20/-57/0.14 2.93/0.056/0.057 3.07/0.026/0.026 3.14/0.0076/0.0076 3.21/0.00032/0.00032
1.4 2.43/-8e+04/0.53 2.62/-3.5e+03/0.33 2.97/-4.8e+02/0.18 3.56/-87/0.096 4.92/-5.6/0.04 5.15/0.018/0.018 5.28/0.0053/0.0053 5.29/0.0002/0.0002
1.55 6.99/-2.1e+05/0.43 7.63/-9.7e+03/0.26 8.80/-1.4e+03/0.14 10.75/-2.9e+02/0.074 15.17/-34/0.031 15.61/-1.5/0.014 15.69/0.004/0.004 15.74/0.00013/0.00013
1.57 37.06/-6e+05/0.41 39.08/-2.7e+04/0.25 45.14/-3.8e+03/0.14 55.24/-7.3e+02/0.072 78.14/-85/0.03 80.18/-7.5/0.014 80.18/0.0038/0.0038 80.19/0.00013/0.00013
````

### TOOL CALL Bash  2026-12-28T07:08:25

````
command:
cd /WORK/PC-9011259; sed -i 's/p=-np.sin(m)\*np.sin(n)/p=np.sin(m)*np.sin(n)/; /see sign below/d' work/t3.py
cat > work/t4.py <<'E'
import sys;sys.path.insert(0,'work')
from t3 import *
kas=(.05,.2,.4,.6,.7,.8,.85,.9,.97,.999,1.)
def row(m0):
    o=[]
    for ka in kas:
        a=[];b=[];cc=[];E=[]
        for v in np.linspace(-np.pi/2,np.pi/2,42)[1:-1]:
            con=contacts(m0,ka,v,60);c,sn,K,d,k=base(m0,ka,v)
            nrm=K*c**2*ka**2*np.cos(v)**2/min(1,m0)
            a.append(slopes(m0,ka,v,con).max());tm=(np.pi/2-v)/2
            vm=V(m0,ka,v,con,tm)[0];n,m,g,e,G,D=con
            b.append(min(vm)/nrm)
            sig=(K*(1+d)+1-g*np.cos(m)-e)/2-K
            E.append(min(vm/(K*c*(1-ka)+c*sig)/(ka*np.cos(v)**2*c)*min(1,m0)))
            ts=np.linspace(0,1,120)[1:]*tm
            cc.append(np.array([V(m0,ka,v,con,t)[0] for t in ts]).max(0).min()/nrm)
        o.append('%.2f/%.2g/%.2g/%.2g'%(max(a),min(b),min(E),min(cc)))
    return '%g '%m0+' '.join(o)
from multiprocessing import Pool
if __name__=="__main__":
    print(kas)
    with Pool(12) as p:
        for r in p.imap(row,(.001,.01,.1,.2,.3,.4,.6,.9,1.2,1.4,1.55,1.57)): print(r)
E
time OMP_NUM_THREADS=1 python3 work/t4.py

description:
Rerun the map with the corrected sign, in parallel
````

### TOOL RESULT  2026-12-28T07:08:27

````
(0.05, 0.2, 0.4, 0.6, 0.7, 0.8, 0.85, 0.9, 0.97, 0.999, 1.0)
0.001 0.71/-7.2e+04/-3.6e+03/-3.2 0.77/-3.7e+03/-7.3e+02/0.16 0.83/-6.6e+02/-2.7e+02/0.15 0.88/-1.9e+02/-1.1e+02/0.14 0.92/-1e+02/-72/0.13 0.93/-50/-40/0.13 0.95/-33/-28/0.12 0.97/-16/-15/0.11 0.96/-1.1/-1/0.073 0.91/0.049/0.049/0.05 0.06/0.067/0.067/0.067
0.01 0.72/-7.1e+04/-3.6e+03/-3.1 0.77/-3.6e+03/-7.3e+02/0.16 0.84/-6.5e+02/-2.6e+02/0.16 0.88/-1.8e+02/-1.1e+02/0.15 0.92/-1e+02/-70/0.14 0.93/-48/-39/0.13 0.95/-32/-27/0.13 0.97/-15/-14/0.12 0.96/-0.74/-0.72/0.076 0.91/0.049/0.049/0.049 0.50/0.06/0.06/0.06
0.1 0.75/-6.6e+04/-3.3e+03/-2.6 0.80/-3.3e+03/-6.6e+02/0.21 0.86/-5.8e+02/-2.3e+02/0.21 0.90/-1.6e+02/-94/0.19 0.94/-81/-57/0.18 0.94/-37/-30/0.16 0.96/-23/-20/0.16 0.98/-9.4/-8.5/0.13 0.98/0.069/0.068/0.097 0.97/0.038/0.11/0.038 0.96/0.017/0.11/0.017
0.2 0.78/-6.2e+04/-3.1e+03/-2 0.83/-3e+03/-6.1e+02/0.26 0.89/-5.1e+02/-2.1e+02/0.24 0.92/-1.3e+02/-80/0.22 0.96/-66/-47/0.2 0.96/-28/-22/0.19 0.98/-16/-14/0.17 0.99/-5.4/-4.9/0.15 1.00/0.088/0.087/0.11 0.99/0.01/0.091/0.01 0.99/0.0045/0.09/0.0045
0.3 0.82/-5.8e+04/-2.9e+03/-1.6 0.87/-2.8e+03/-5.7e+02/0.3 0.92/-4.6e+02/-1.9e+02/0.28 0.95/-1.1e+02/-69/0.25 0.98/-54/-39/0.23 0.98/-21/-17/0.21 0.99/-12/-10/0.19 1.00/-3/-2.8/0.16 1.01/0.068/0.11/0.068 1.02/0.0048/0.094/0.0048 1.02/0.002/0.093/0.002
0.4 0.87/-5.6e+04/-2.8e+03/-1.3 0.91/-2.7e+03/-5.4e+02/0.33 0.95/-4.2e+02/-1.8e+02/0.31 0.98/-98/-62/0.27 1.00/-46/-34/0.23 1.00/-17/-14/0.18 1.01/-8.5/-7.8/0.15 1.02/-1.6/-1.5/0.11 1.05/0.044/0.12/0.044 1.08/0.0027/0.11/0.0027 1.08/0.0011/0.11/0.0011
0.6 0.97/-5.3e+04/-2.7e+03/-0.72 1.00/-2.5e+03/-5.1e+02/0.38 1.02/-3.7e+02/-1.6e+02/0.31 1.04/-80/-53/0.22 1.04/-34/-27/0.17 1.06/-11/-10/0.12 1.06/-5/-5/0.097 1.07/-0.099/-0.11/0.068 1.09/0.022/0.17/0.022 1.10/0.0012/0.16/0.0012 1.10/0.00046/0.16/0.00046
0.9 1.20/-5.6e+04/-2.9e+03/-0.13 1.22/-2.5e+03/-5.5e+02/0.41 1.26/-3.6e+02/-1.7e+02/0.27 1.37/-70/-55/0.16 1.46/-28/-27/0.12 1.64/-7.7/-8.9/0.078 1.70/-2.8/-3.5/0.058 1.70/0.038/0.25/0.038 1.72/0.012/0.22/0.012 1.75/0.00055/0.19/0.00055 1.75/0.00017/0.18/0.00017
1.2 1.63/-6.1e+04/-3.2e+03/0.26 1.74/-2.7e+03/-6.2e+02/0.34 1.89/-3.8e+02/-2e+02/0.2 2.21/-71/-69/0.11 2.46/-27/-35/0.076 2.90/-7.1/-12/0.047 3.03/-2.2/-4.1/0.034 3.07/0.022/0.19/0.022 3.14/0.0065/0.16/0.0065 3.21/0.00027/0.12/0.00027 3.21/5.6e-05/0.11/5.6e-05
1.4 2.41/-8e+04/-4.2e+03/0.39 2.64/-3.6e+03/-8.6e+02/0.28 2.95/-5.1e+02/-3e+02/0.16 3.58/-98/-1.2e+02/0.085 4.06/-38/-64/0.058 4.88/-11/-25/0.036 5.08/-3.7/-11/0.026 5.12/0.016/0.15/0.016 5.28/0.0047/0.14/0.0047 5.29/0.00017/0.092/0.00017 5.29/1.9e-05/0.08/1.9e-05
1.55 6.91/-2.1e+05/-1.1e+04/0.41 7.70/-9.8e+03/-2.4e+03/0.25 8.74/-1.5e+03/-9.6e+02/0.14 10.83/-3e+02/-4.4e+02/0.073 12.41/-1.2e+02/-2.8e+02/0.049 15.03/-39/-1.4e+02/0.03 15.59/-16/-84/0.022 15.61/-3.2/-25/0.014 15.69/0.0039/0.13/0.0039 15.74/0.00013/0.097/0.00013 15.74/2e-06/0.065/2e-06
1.57 36.69/-6.1e+05/-3.2e+04/0.41 39.41/-2.7e+04/-6.8e+03/0.25 44.84/-3.9e+03/-2.6e+03/0.14 55.71/-7.5e+02/-1.1e+03/0.072 63.86/-3e+02/-6.9e+02/0.049 77.44/-87/-3.5e+02/0.03 80.17/-36/-2e+02/0.021 80.18/-7.9/-70/0.014 80.18/0.0038/0.12/0.0038 80.19/0.00013/0.13/0.00013 80.19/0/0/0

real	0m2.113s
user	0m23.738s
sys	0m0.117s
````

### TOOL CALL Bash  2026-12-28T07:11:31

````
command:
cd /WORK/PC-9011259; date -u; cat >> notes.md <<'E'
(~08:3x) FINAL FORMULA PLAN. params: s=sn (or C=sqrt c), kappa in[0,1], X (via w), N=nu/(K0 kappa d q)>=0; Mt: mu=tau kappa d q Mt.
 test point tan t = kappa sqrt(q) h, admissible iff kappa h (1+X)<=1; take h=1/(kappa(1+X)+om), om>=0 const per box (om=0: A'=max).
 h1=h(1-X kappa h)/(1+kappa^2 q h^2), X'=X+2 kappa q h1, Y=-X+2 kappa q Sig, sh=h1+Sig, r=h1-Sig
 F1=V' sn/(K0 c^2 kappa^2 q)= gam/(1+sn)+sn R+sh-Quad+Cub  (see work/f1.py). 
 Zones: Z1 = F1>0 direct for kappa<=~.97; Z2 (kappa->1): A'=max, V=gain-loss both ~E (E-structured formula).
E
cat > work/f1.py <<'E'
import sys;sys.path.insert(0,'work')
import numpy as np
from t3 import V,base,contacts
def params(c,sn,ka,X):
    K=1-c;d=ka*c;k=np.sqrt(1-d*d);return K,d,k
def solveM(c,sn,ka,X,N):
    K,d,k=params(c,sn,ka,X);q=1-X*X;tau=sn/(1+c);M=N*sn*sn/(1+c)
    for _ in range(80):
        mu=tau*ka*d*q*M;sm=sn*np.cos(mu)+c*np.sin(mu);sc=np.sinc(mu/2/np.pi);sh=sn*np.cos(mu/2)+c*np.sin(mu/2);ch=c*np.cos(mu/2)-sn*np.sin(mu/2)
        DD=sh/sn*sc;DS=ch*sc;g=1-K*ka*d*q*N;Sig=c*N+g*M*DD;Q=N-M*DD
        T=c-2*Q+2*d*X*Sig-d*ka*q*Sig**2+ka*d*q*Q**2
        D=np.sqrt(np.maximum(k*k+ka*d*q*T,0))
        Mn=(N*sn*sm-T*sn/(D+k))/(1+DS);M=.5*M+.5*Mn
    return M,mu,g,Sig,Q,T,D,sm
def F1(c,sn,ka,X,N,om,full=False):
    K,d,k=params(c,sn,ka,X);q=1-X*X;M,mu,g,Sig,Q,T,D,sm=solveM(c,sn,ka,X,N)
    h=1/(ka*(1+X)+om);ct2=1/(1+ka*ka*q*h*h);ct=np.sqrt(ct2);h1=h*(1-X*ka*h)*ct2
    sh=h1+Sig;r=h1-Sig;nu=1-g
    pi=(sm/sn)*np.sqrt((1+c)*N*c*(2-nu))
    Ph=ct*(pi+h*(ka*d*q*pi+k*D)/(1+d*X));P=Ph**2
    s2=1+d*ka*q*sh;G=np.sqrt(s2**2-ka*ka*q*P)
    gam=(2*c*sh+ka*ka*c*c*q*sh**2-P)/(G+1)
    e1=-1+2*X*ka*r+ka*ka*q*r*r
    D1=np.sqrt(G*G-d*d*(1+q*e1))
    R=(e1*(1+k)-ka*ka*gam-ka*ka*(gam*(G+1)-c*c*e1)/(D1+k))/((G+D1)*(1+k))
    sg=K*c*ka*ka*q*sh;j=np.sqrt(K*K*G*G+4*(c-sg))
    nt=-(gam+(K*gam*(G+1)-4*c*sh)/(j+1+c))/2;g1=1-K*ka*ka*q*nt;L=(sh-nt)/g1
    cm=c-c*K*ka*ka*q*L;smr=np.sqrt(1+c*ka*ka*q*L*(c+cm)/(1+c))
    Quad=(g1+c)*ka*ka*q*L*L/(2*(1+c))*(2/(1+smr))**2
    val=gam/(1+sn)+sn*R+sh-Quad
    if full: return val,T,L,(M,mu,g,Sig,D,sm,P,G,D1)
    return val,T,L
if __name__=="__main__":
    rng=np.random.default_rng(0)
    for i in range(8):
        m0=rng.uniform(.05,1.5);ka=rng.uniform(.05,.99);v=rng.uniform(-1.4,1.4)
        con=contacts(m0,ka,v,6);c,sn,K,d,k=base(m0,ka,v);X=np.sin(v);q=1-X*X
        n,m,g,e,G,D=[z[-1:] for z in con];N=(1-g)/(K*ka*d*q)
        om=rng.uniform(0,2);h=1/(ka*(1+X)+om);t=np.arctan(ka*np.sqrt(q)*h)
        ref=V(m0,ka,v,(n,m,g,e,G,D),t)[0]*sn/(K*c*c*ka*ka*q)
        a=F1(c,sn,ka,X,N,om);print(m0,ka,X,N,ref,a[0],a[1],a[2])
E
python3 work/f1.py

description:
Verify the cancellation-free formula against direct evaluation
````

### TOOL RESULT  2026-12-28T07:11:31

````
Mon Dec 28 07:11:31 UTC 2026
0.9735944466161087 0.30359951093803805 -0.959514703138288 [0.10239685] [-10.83253451] [-10.80811167] [0.28549271] [-26.03309514]
1.229241846840395 0.9079902426410584 0.2941634958906942 [0.4049305] [0.03237349] [0.03120108] [0.06964218] [0.41633299]
0.8382562376248632 0.9289680783605021 0.7735285058593541 [0.91078189] [0.13334191] [0.13326053] [0.14526796] [0.31212454]
1.2932362010519756 0.08157044078713649 0.5996272478746051 [0.4095763] [0.45599614] [0.45599616] [0.03426428] [-0.35737769]
1.3016094374073355 0.5589735470341463 -0.5318695112065628 [0.10232358] [0.14493329] [0.14472249] [0.11450174] [0.54441012]
0.09106352316092131 0.1668262799095901 0.4597808144127947 [0.40959747] [0.29670805] [0.29670805] [0.23130226] [0.14011638]
0.9423084116478181 0.4106569010061704 0.9840918586947704 [0.40956394] [0.10531059] [0.10531058] [0.18239462] [0.25376811]
1.0440358774970073 0.6614317196917473 0.5035050811429317 [0.40732219] [0.16838938] [0.16830446] [0.13060956] [0.30519865]
````

### TOOL CALL Bash  2026-12-28T07:11:41

````
command:
cd /WORK/PC-9011259; cat > work/map1.py <<'E'
import sys;sys.path.insert(0,'work')
import numpy as np
from f1 import F1
from multiprocessing import Pool
oms=np.array([0,.02,.05,.1,.2,.3,.5,.7,1,1.4,2,3])
def row(a):
    ka,kind=a;out=[]
    for sn in (.003,.03,.1,.3,.5,.7,.85,.95,.99,.9999):
        c=np.sqrt(1-sn*sn)
        X=np.linspace(-.9999,.9999,41)[:,None];w=np.linspace(0,.985,70)[None,:];N=w/(1-w)
        X,N=np.broadcast_arrays(X,N);best=np.full(X.shape,-np.inf);arg=np.zeros(X.shape)
        with np.errstate(all='ignore'):
            for om in oms:
                v,T,L=F1(c,sn,ka,X,N,om);v=np.where(np.isnan(v),-np.inf,v);arg=np.where(v>best,om,arg);best=np.maximum(best,v)
        ok=T>=0;b=np.where(ok,best,np.inf);i=np.unravel_index(b.argmin(),b.shape)
        out.append('%.4f(X%.2f N%.2f om%.2g)Nm%.1f'%(b[i],X[i],N[i],arg[i],N[ok].max()))
    return 'ka%g '%ka+' '.join(out)
if __name__=="__main__":
    with Pool(12) as p:
        for r in p.imap(row,[(k,0) for k in(.001,.1,.3,.5,.7,.8,.9,.95,.97,.99,1.)]):print(r)
E
OMP_NUM_THREADS=1 python3 work/map1.py

description:
Map the minimum margin of the direct formula over the parameter box
````

### TOOL RESULT  2026-12-28T07:11:43

````
ka0.001 0.1763(X-1.00 N0.49 om2)Nm0.5 0.1893(X-1.00 N0.49 om1.4)Nm0.5 0.2214(X-1.00 N0.49 om1.4)Nm0.5 0.3049(X-1.00 N0.49 om1)Nm0.5 0.3969(X1.00 N0.49 om1)Nm0.5 0.4959(X1.00 N0.43 om0.7)Nm0.5 0.5233(X1.00 N0.27 om0.5)Nm0.5 0.5465(X1.00 N0.19 om0.5)Nm0.5 0.5281(X1.00 N0.08 om0.5)Nm0.5 0.5028(X1.00 N0.01 om0.5)Nm0.5
ka0.1 0.1655(X-0.90 N0.46 om1.4)Nm0.6 0.1792(X-0.90 N0.46 om1.4)Nm0.6 0.2116(X-0.90 N0.46 om1.4)Nm0.6 0.2955(X1.00 N0.55 om1)Nm0.6 0.3691(X1.00 N0.52 om1)Nm0.6 0.4174(X1.00 N0.32 om0.7)Nm0.6 0.4278(X1.00 N0.23 om0.5)Nm0.6 0.4011(X1.00 N0.11 om0.5)Nm0.6 0.3698(X1.00 N0.04 om0.5)Nm0.6 0.3474(X1.00 N0.01 om0.5)Nm0.6
ka0.3 0.1607(X-0.80 N0.40 om1.4)Nm0.7 0.1718(X-0.55 N0.43 om1.4)Nm0.7 -481038.4084(X0.45 N65.67 om3)Nm65.7 -inf(X-0.65 N65.67 om0)Nm65.7 -308.1729(X-0.60 N65.67 om3)Nm65.7 0.3038(X1.00 N0.23 om0.5)Nm0.7 0.2661(X1.00 N0.17 om0.3)Nm0.7 0.2302(X1.00 N0.08 om0.3)Nm0.7 0.2034(X1.00 N0.03 om0.3)Nm0.7 0.1867(X1.00 N0.01 om0.3)Nm0.7
ka0.5 0.1504(X-0.50 N0.40 om1)Nm1.0 -inf(X-0.25 N65.67 om0)Nm65.7 -inf(X-0.55 N21.96 om0)Nm65.7 -inf(X-0.80 N33.16 om0)Nm65.7 -inf(X-0.60 N21.96 om0)Nm65.7 -inf(X-0.60 N65.67 om0)Nm65.7 -inf(X-0.60 N65.67 om0)Nm65.7 -inf(X-0.55 N65.67 om0)Nm65.7 -inf(X-0.05 N65.67 om0)Nm65.7 -158.4985(X0.00 N65.67 om3)Nm65.7
ka0.7 0.1328(X-0.80 N0.32 om0.7)Nm1.6 -inf(X-0.75 N33.16 om0)Nm65.7 -inf(X-0.70 N12.87 om0)Nm65.7 -inf(X-0.75 N12.87 om0)Nm65.7 -inf(X-0.85 N21.96 om0)Nm65.7 -inf(X-0.80 N65.67 om0)Nm65.7 -inf(X-0.75 N65.67 om0)Nm65.7 -inf(X-0.75 N65.67 om0)Nm65.7 -inf(X-0.65 N65.67 om0)Nm65.7 -inf(X-0.60 N65.67 om0)Nm65.7
ka0.8 0.1219(X-0.70 N0.32 om0.5)Nm2.5 -inf(X-0.85 N33.16 om0)Nm65.7 -inf(X-0.80 N10.58 om0)Nm65.7 -inf(X-0.85 N12.87 om0)Nm65.7 -inf(X-0.90 N21.96 om0)Nm65.7 -inf(X-0.85 N65.67 om0)Nm65.7 -inf(X-0.85 N65.67 om0)Nm65.7 -inf(X-0.85 N65.67 om0)Nm65.7 -inf(X-0.75 N65.67 om0)Nm65.7 -inf(X-0.70 N65.67 om0)Nm65.7
ka0.9 -3434899464.9074(X0.05 N65.67 om1.4)Nm65.7 -inf(X-0.70 N10.58 om0)Nm65.7 -inf(X-0.95 N21.96 om0)Nm65.7 -inf(X-0.95 N21.96 om0)Nm65.7 -inf(X-0.85 N10.58 om0)Nm65.7 -inf(X-0.90 N65.67 om0)Nm65.7 -inf(X-0.85 N65.67 om0)Nm65.7 -inf(X-0.85 N65.67 om0)Nm65.7 -inf(X-0.75 N65.67 om0)Nm65.7 -inf(X-0.75 N65.67 om0)Nm65.7
ka0.95 0.0995(X-0.35 N0.37 om0.2)Nm8.9 -inf(X-0.70 N12.87 om0)Nm65.7 -inf(X-0.80 N4.37 om0)Nm65.7 -inf(X-0.95 N16.29 om0)Nm65.7 -inf(X-0.95 N21.96 om0)Nm65.7 -inf(X-0.90 N65.67 om0)Nm65.7 -inf(X-0.85 N65.67 om0)Nm65.7 -inf(X-0.85 N65.67 om0)Nm65.7 -inf(X-0.80 N65.67 om0)Nm65.7 -inf(X-0.80 N65.67 om0)Nm65.7
ka0.97 -inf(X-0.35 N65.67 om0)Nm65.7 -inf(X-0.90 N12.87 om0)Nm65.7 -inf(X-0.85 N4.37 om0)Nm65.7 -inf(X-0.85 N5.34 om0)Nm65.7 -inf(X-0.95 N21.96 om0)Nm65.7 -inf(X-0.90 N65.67 om0)Nm65.7 -inf(X-0.90 N65.67 om0)Nm65.7 -inf(X-0.85 N65.67 om0)Nm65.7 -inf(X-0.80 N65.67 om0)Nm65.7 -inf(X-0.80 N65.67 om0)Nm65.7
ka0.99 -inf(X-0.50 N65.67 om0)Nm65.7 -inf(X-0.85 N21.96 om0)Nm65.7 -inf(X-0.90 N3.99 om0)Nm65.7 -inf(X-0.90 N5.97 om0)Nm65.7 -inf(X-0.90 N10.58 om0)Nm65.7 -inf(X-0.90 N65.67 om0)Nm65.7 -inf(X-0.90 N65.67 om0)Nm65.7 -inf(X-0.90 N65.67 om0)Nm65.7 -inf(X-0.85 N65.67 om0)Nm65.7 -inf(X-0.80 N65.67 om0)Nm65.7
ka1 -inf(X-0.55 N1.19 om0)Nm65.7 -inf(X-0.95 N65.67 om0)Nm65.7 -inf(X-0.95 N4.37 om0)Nm65.7 -inf(X-0.95 N10.58 om0)Nm65.7 -inf(X-0.90 N8.94 om0)Nm65.7 -inf(X-0.90 N65.67 om0)Nm65.7 -inf(X-0.90 N65.67 om0)Nm65.7 -inf(X-0.90 N65.67 om0)Nm65.7 -inf(X-0.85 N65.67 om0)Nm65.7 -inf(X-0.80 N65.67 om0)Nm65.7
````

### TOOL CALL Bash  2026-12-28T07:14:35

````
command:
cd /WORK/PC-9011259; date -u; cat >> notes.md <<'E'
(07:3x) Lemmas: tan(beta_+)=p/(D+x^2(sin^2 m-y^2)/(D+G sin m)). cos m>sin e <=> x<sin m. At D=D0,S=S0: m>=m0, so crossing of D=D0 along the
 contact arc is unique (dS=(cos m-sin e)dsigma/sin m >0) => contacts with D>=D0 = connected arc from N=0; bound N by excluding a strip N=w1/(1-kappa X).
 M unique at given (x,g): m+g sin m+D increasing in m.
PLAN: region K (kappa>=k1): TWO-STEP bound b->x1->a: J(y,u)=F_-(a,y,u)-C_- ; step1 J(x1,th1)>0, step2 J(y,u_+ +Delta2)>0, th1+Delta2>pi/2 (limit c=0,
 kappa=1: 60+60 deg). region F (kappa<=k1): F1>0 (4D cover), ellipse comparison.
E
cat > work/two.py <<'E'
import sys;sys.path.insert(0,'work')
import numpy as np
from t3 import base,contact
from multiprocessing import Pool
def Fm(x2,y2,u):
    s=(x2+y2)/2;xy=np.sqrt(x2*y2);p=xy*np.sin(u);G=np.sqrt(np.maximum(s*s-p*p,0));j=np.sqrt(G*G+4*(1-s));g=(G+j)/2;m=np.arccos((j-G)/2);return m+g*np.sin(m)-xy*np.cos(u)
def umin(x2,y2,C,hi=np.pi/2):
    us=np.linspace(0,hi,4001);f=Fm(x2,y2,us)-C;i=np.nonzero(f<=0)[0]
    return us[i[0]] if len(i) else hi
def T2(m0,ka,X):
    v=np.arcsin(X);c,sn,K,d,k=base(m0,ka,v);C=m0+sn-K*k;a2=K*(1+d)
    t1=umin(a2,K*(1+d*X),C)
    q=1-X*X;w=np.linspace(0,.62,40);N=w/(1-ka*X);n=np.arccos(1-K*ka*d*q*N)
    m,g,e,G,D=contact(m0,ka,v,n);ok=np.nonzero(D<K*k*(1-1e-13))[0];last=ok[0] if len(ok) else 40
    best=9;
    for i in range(last):
        y2=1-g[i]*np.cos(m[i])-e[i];u=np.arctan2(np.sin(m[i])*np.sin(n[i]),D[i]);u2=umin(a2,y2,C);best=min(best,u2-u) if True else 0
        if best==u2-u:w0=w[i]
    return t1/(np.pi/2),best/(np.pi/2),w0,w[min(last,39)]
def row(ka):
    o=[]
    for m0 in(.01,.05,.1,.3,.6,.9,1.2,1.5,1.565):
        r=max(((sum(T2(m0,ka,X)[:2]),X)+T2(m0,ka,X) for X in(-.6,-.4,-.2,0,.2,.4,.6)))
        r0=T2(m0,ka,0.);k=np.sqrt(1-(ka*np.cos(m0))**2)
        o.append('%.4f(k%.2f)@%.1f X0:%.4f w%.2f/%.2f'%(1+(r[0]-1)/k,k,r[1],1+(r0[0]+r0[1]-1)/k,r0[2],r0[3]))
    return '%g '%ka+' | '.join(o)
if __name__=="__main__":
    with Pool(12) as p:
        for r in p.imap(row,(.5,.6,.7,.8,.85,.9,.95,.98,.99,.999,1.)):print(r)
E
OMP_NUM_THREADS=1 python3 work/two.py; date -u

description:
Evaluate the two-step angle bound for large kappa
````

### TOOL RESULT  2026-12-28T07:14:36

````
Mon Dec 28 07:14:35 UTC 2026
0.5 0.8661(k0.87)@0.2 X0:0.8630 w0.49/0.51 | 0.8772(k0.87)@0.2 X0:0.8739 w0.49/0.51 | 0.8906(k0.87)@0.2 X0:0.8875 w0.49/0.51 | 0.9400(k0.88)@0.2 X0:0.9364 w0.49/0.51 | 1.0037(k0.91)@0.2 X0:0.9998 w0.48/0.49 | 1.0524(k0.95)@0.2 X0:1.0475 w0.48/0.49 | 1.0772(k0.98)@0.0 X0:1.0772 w0.24/0.49 | 1.0763(k1.00)@0.0 X0:1.0763 w0.05/0.51 | 1.0725(k1.00)@0.0 X0:1.0725 w0.00/0.51
0.6 0.9163(k0.80)@0.4 X0:0.9123 w0.49/0.51 | 0.9287(k0.80)@0.4 X0:0.9245 w0.49/0.51 | 0.9434(k0.80)@0.4 X0:0.9389 w0.49/0.51 | 0.9975(k0.82)@0.4 X0:0.9921 w0.49/0.51 | 1.0656(k0.87)@0.4 X0:1.0596 w0.48/0.49 | 1.1180(k0.93)@0.2 X0:1.1110 w0.48/0.49 | 1.1421(k0.98)@0.0 X0:1.1421 w0.22/0.49 | 1.1444(k1.00)@0.0 X0:1.1444 w0.03/0.51 | 1.1420(k1.00)@0.0 X0:1.1420 w0.00/0.51
0.7 0.9635(k0.71)@0.4 X0:0.9571 w0.49/0.51 | 0.9776(k0.71)@0.4 X0:0.9702 w0.49/0.51 | 0.9938(k0.72)@0.4 X0:0.9862 w0.49/0.51 | 1.0551(k0.74)@0.4 X0:1.0424 w0.49/0.51 | 1.1235(k0.82)@0.4 X0:1.1119 w0.48/0.49 | 1.1736(k0.90)@0.2 X0:1.1648 w0.46/0.48 | 1.1960(k0.97)@0.2 X0:1.1960 w0.19/0.49 | 1.2011(k1.00)@0.0 X0:1.2011 w0.03/0.51 | 1.2010(k1.00)@0.0 X0:1.2010 w0.00/0.51
0.8 1.0111(k0.60)@0.4 X0:1.0008 w0.49/0.51 | 1.0265(k0.60)@0.4 X0:1.0156 w0.49/0.51 | 1.0446(k0.61)@0.4 X0:1.0334 w0.49/0.51 | 1.1104(k0.64)@0.4 X0:1.0916 w0.49/0.51 | 1.1762(k0.75)@0.4 X0:1.1588 w0.48/0.49 | 1.2221(k0.87)@0.2 X0:1.2103 w0.46/0.48 | 1.2418(k0.96)@0.2 X0:1.2415 w0.21/0.48 | 1.2496(k1.00)@0.0 X0:1.2496 w0.03/0.51 | 1.2518(k1.00)@0.0 X0:1.2518 w0.00/0.51
0.85 1.0371(k0.53)@0.4 X0:1.0247 w0.49/0.51 | 1.0537(k0.53)@0.4 X0:1.0412 w0.49/0.51 | 1.0728(k0.53)@0.4 X0:1.0593 w0.49/0.51 | 1.1399(k0.58)@0.4 X0:1.1295 w0.48/0.49 | 1.2039(k0.71)@0.4 X0:1.1808 w0.48/0.49 | 1.2457(k0.85)@0.4 X0:1.2300 w0.46/0.48 | 1.2621(k0.95)@0.2 X0:1.2616 w0.19/0.48 | 1.2712(k1.00)@0.0 X0:1.2712 w0.03/0.51 | 1.2745(k1.00)@0.0 X0:1.2745 w0.00/0.51
0.9 1.0699(k0.44)@0.6 X0:1.0537 w0.49/0.51 | 1.0880(k0.44)@0.6 X0:1.0708 w0.49/0.51 | 1.1081(k0.45)@0.6 X0:1.0907 w0.49/0.51 | 1.1802(k0.51)@0.6 X0:1.1624 w0.48/0.49 | 1.2304(k0.67)@0.6 X0:1.2087 w0.46/0.48 | 1.2687(k0.83)@0.4 X0:1.2480 w0.46/0.48 | 1.2813(k0.95)@0.2 X0:1.2805 w0.21/0.48 | 1.2914(k1.00)@0.0 X0:1.2914 w0.03/0.51 | 1.2958(k1.00)@0.0 X0:1.2958 w0.00/0.51
0.95 1.1156(k0.31)@0.6 X0:1.0977 w0.49/0.51 | 1.1370(k0.32)@0.6 X0:1.1170 w0.49/0.51 | 1.1564(k0.33)@0.6 X0:1.1371 w0.49/0.51 | 1.2255(k0.42)@0.6 X0:1.2060 w0.48/0.49 | 1.2605(k0.62)@0.6 X0:1.2309 w0.46/0.48 | 1.2912(k0.81)@0.4 X0:1.2652 w0.45/0.46 | 1.2992(k0.94)@0.2 X0:1.2979 w0.19/0.48 | 1.3105(k1.00)@0.0 X0:1.3105 w0.03/0.51 | 1.3160(k1.00)@0.0 X0:1.3160 w0.00/0.51
0.98 1.1732(k0.20)@0.6 X0:1.1656 w0.49/0.51 | 1.1956(k0.20)@0.4 X0:1.1864 w0.49/0.51 | 1.2098(k0.22)@0.4 X0:1.1996 w0.49/0.51 | 1.2600(k0.35)@0.6 X0:1.2458 w0.48/0.49 | 1.2817(k0.59)@0.6 X0:1.2444 w0.46/0.48 | 1.3045(k0.79)@0.4 X0:1.2738 w0.45/0.46 | 1.3093(k0.93)@0.2 X0:1.3080 w0.21/0.48 | 1.3210(k1.00)@0.0 X0:1.3210 w0.03/0.51 | 1.3273(k1.00)@0.0 X0:1.3273 w0.00/0.51
0.99 1.2423(k0.14)@0.0 X0:1.2423 w0.49/0.51 | 1.2604(k0.15)@0.2 X0:1.2603 w0.49/0.51 | 1.2549(k0.17)@0.2 X0:1.2534 w0.49/0.51 | 1.2739(k0.32)@0.6 X0:1.2638 w0.48/0.49 | 1.2873(k0.58)@0.6 X0:1.2489 w0.46/0.48 | 1.3087(k0.79)@0.4 X0:1.2768 w0.45/0.46 | 1.3127(k0.93)@0.2 X0:1.3112 w0.21/0.48 | 1.3243(k1.00)@0.0 X0:1.3243 w0.03/0.51 | 1.3310(k1.00)@0.0 X0:1.3310 w0.00/0.51
0.999 2.0337(k0.05)@-0.4 X0:1.9487 w0.49/0.51 | 1.6782(k0.07)@-0.4 X0:1.6567 w0.49/0.51 | 1.4045(k0.11)@-0.2 X0:1.4008 w0.49/0.51 | 1.2874(k0.30)@0.6 X0:1.2851 w0.48/0.49 | 1.2924(k0.57)@0.6 X0:1.2522 w0.46/0.48 | 1.3125(k0.78)@0.4 X0:1.2791 w0.45/0.46 | 1.3156(k0.93)@0.2 X0:1.3142 w0.21/0.48 | 1.3277(k1.00)@0.0 X0:1.3277 w0.03/0.51 | 1.3343(k1.00)@0.0 X0:1.3343 w0.00/0.51
1 7.8813(k0.01)@-0.6 X0:6.4329 w0.49/0.51 | 2.5364(k0.05)@-0.6 X0:2.1519 w0.49/0.51 | 1.9770(k0.10)@-0.6 X0:1.6692 w0.49/0.51 | 1.7330(k0.30)@-0.6 X0:1.5245 w0.48/0.49 | 1.7294(k0.56)@-0.6 X0:1.5055 w0.46/0.48 | 1.7318(k0.78)@-0.6 X0:1.5591 w0.45/0.46 
[... 154 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:15:53

````
command:
cd /WORK/PC-9011259; cat > work/corner.py <<'E'
import sys;sys.path.insert(0,'work')
import numpy as np
from f1 import F1
from scipy.optimize import brentq
np.seterr(all='ignore')
for sn in(1e-4,.02,.05,.1):
  for lam in(.1,.01,.001,1e-4,1e-5,0):
    ka=1-lam;c=np.sqrt(1-sn*sn);k=np.sqrt(1-(ka*c)**2);o=[]
    for X in(-.9,-.5,0,.4,.8,.95):
        Ns=np.linspace(0,.62/(1-ka*X),400);v,T,L=F1(c,sn,ka,X,Ns,0.);bad=np.nonzero(~(T>=0))[0];i=bad[0] if len(bad) else 400
        # refine endpoint
        Ne=Ns[i-1]
        o.append('%.3g(N%.2f,w*%.3f)'%(np.nanmin(v[:i]),Ns[np.nanargmin(v[:i])],Ne*(1-ka*X)))
    print(sn,lam,'k%.3g'%k,' '.join(o))
E
python3 work/corner.py

description:
Check the corner k to 0 behaviour of the normalised margin
````

### TOOL RESULT  2026-12-28T07:15:54

````
0.0001 0.1 k0.436 -0.313(N0.28,w*0.499) 0.0218(N0.34,w*0.499) 0.0688(N0.50,w*0.499) 0.109(N0.78,w*0.499) 0.199(N1.78,w*0.499) 0.271(N3.44,w*0.499)
0.0001 0.01 k0.141 0.0688(N0.26,w*0.499) 0.0518(N0.33,w*0.499) 0.0553(N0.50,w*0.499) 0.076(N0.83,w*0.499) 0.169(N2.40,w*0.499) 0.323(N8.38,w*0.499)
0.0001 0.001 k0.0447 0.135(N0.26,w*0.499) 0.0586(N0.33,w*0.499) 0.0463(N0.50,w*0.499) 0.0507(N0.83,w*0.499) 0.0955(N2.48,w*0.499) 0.242(N9.79,w*0.499)
0.0001 0.0001 k0.0141 0.276(N0.26,w*0.499) 0.0851(N0.33,w*0.499) 0.0563(N0.50,w*0.499) 0.0535(N0.83,w*0.499) 0.0751(N2.49,w*0.499) 0.153(N9.96,w*0.499)
0.0001 1e-05 k0.00447 0.407(N0.26,w*0.499) 0.102(N0.33,w*0.499) 0.0635(N0.50,w*0.499) 0.0584(N0.83,w*0.499) 0.0768(N2.49,w*0.499) 0.134(N9.97,w*0.499)
0.0001 0 k0.0001 0.494(N0.26,w*0.499) 0.111(N0.33,w*0.499) 0.0675(N0.50,w*0.499) 0.0615(N0.83,w*0.499) 0.08(N2.49,w*0.499) 0.136(N9.98,w*0.499)
0.02 0.1 k0.436 -0.266(N0.28,w*0.499) 0.0314(N0.34,w*0.499) 0.0743(N0.50,w*0.499) 0.114(N0.78,w*0.499) 0.204(N1.78,w*0.499) 0.279(N3.44,w*0.499)
0.02 0.01 k0.142 0.0797(N0.26,w*0.499) 0.0538(N0.33,w*0.499) 0.0563(N0.50,w*0.499) 0.0768(N0.83,w*0.499) 0.17(N2.40,w*0.499) 0.327(N8.36,w*0.497)
0.02 0.001 k0.049 0.128(N0.26,w*0.499) 0.0561(N0.33,w*0.499) 0.0446(N0.50,w*0.499) 0.0491(N0.83,w*0.499) 0.093(N2.48,w*0.499) 0.249(N9.76,w*0.497)
0.02 0.0001 k0.0245 0.197(N0.26,w*0.499) 0.0705(N0.33,w*0.499) 0.0489(N0.50,w*0.499) 0.0473(N0.83,w*0.499) 0.0675(N2.49,w*0.499) 0.177(N9.93,w*0.497)
0.02 1e-05 k0.0205 0.22(N0.26,w*0.499) 0.0745(N0.33,w*0.499) 0.0505(N0.50,w*0.499) 0.0479(N0.83,w*0.499) 0.0641(N2.49,w*0.499) 0.162(N9.94,w*0.497)
0.02 0 k0.02 0.223(N0.26,w*0.499) 0.0751(N0.33,w*0.499) 0.0507(N0.50,w*0.499) 0.048(N0.83,w*0.499) 0.0638(N2.49,w*0.499) 0.16(N9.94,w*0.497)
0.05 0.1 k0.438 -0.202(N0.28,w*0.499) 0.0443(N0.34,w*0.499) 0.0816(N0.50,w*0.499) 0.12(N0.78,w*0.499) 0.212(N1.78,w*0.499) 0.289(N3.44,w*0.499)
0.05 0.01 k0.15 0.0918(N0.26,w*0.499) 0.0559(N0.33,w*0.499) 0.057(N0.50,w*0.499) 0.0766(N0.83,w*0.499) 0.174(N2.39,w*0.497) 0.328(N0.81,w*0.491)
0.05 0.001 k0.067 0.109(N0.26,w*0.499) 0.0498(N0.33,w*0.499) 0.0406(N0.50,w*0.499) 0.0452(N0.83,w*0.499) 0.104(N2.48,w*0.497) 0.278(N9.58,w*0.488)
0.05 0.0001 k0.052 0.121(N0.26,w*0.499) 0.0516(N0.33,w*0.499) 0.0389(N0.50,w*0.499) 0.0392(N0.83,w*0.499) 0.104(N2.48,w*0.496) 0.249(N9.74,w*0.488)
0.05 1e-05 k0.0502 0.123(N0.26,w*0.499) 0.052(N0.33,w*0.499) 0.0388(N0.50,w*0.499) 0.0385(N0.83,w*0.499) 0.103(N2.48,w*0.496) 0.245(N9.76,w*0.488)
0.05 0 k0.05 0.124(N0.26,w*0.499) 0.052(N0.33,w*0.499) 0.0387(N0.50,w*0.499) 0.0384(N0.83,w*0.499) 0.103(N2.48,w*0.496) 0.245(N9.76,w*0.488)
0.1 0.1 k0.445 -0.113(N0.28,w*0.499) 0.0622(N0.34,w*0.499) 0.0913(N0.50,w*0.499) 0.13(N0.78,w*0.497) 0.224(N1.76,w*0.494) 0.303(N2.73,w*0.494)
0.1 0.01 k0.172 0.106(N0.26,w*0.499) 0.0587(N0.33,w*0.499) 0.0669(N0.50,w*0.497) 0.0896(N0.82,w*0.496) 0.186(N2.35,w*0.489) 0.214(N0.21,w*0.469)
0.1 0.001 k0.109 0.0994(N0.26,w*0.499) 0.0468(N0.33,w*0.499) 0.0539(N0.50,w*0.497) 0.0687(N0.83,w*0.496) 0.15(N2.43,w*0.488) 0.163(N0.09,w*0.460)
0.1 0.0001 k0.101 0.0984(N0.26,w*0.499) 0.0452(N0.33,w*0.499) 0.0523(N0.50,w*0.497) 0.0657(N0.83,w*0.496) 0.143(N2.44,w*0.488) 0.156(N0.06,w*0.458)
0.1 1e-05 k0.1 0.0983(N0.26,w*0.499) 0.045(N0.33,w*0.499) 0.0521(N0.50,w*0.497) 0.0654(N0.83,w*0.496) 0.142(N2.44,w*0.488) 0.155(N0.06,w*0.458)
0.1 0 k0.1 0.0983(N0.26,w*0.499) 0.045(N0.33,w*0.499) 0.0521(N0.50,w*0.497) 0.0653(N0.83,w*0.496) 0.142(N2.44,w*0.488) 0.155(N0.06,w*0.458)
````

### TOOL CALL Bash  2026-12-28T07:16:13

````
command:
cd /WORK/PC-9011259; cat > work/corner2.py <<'E'
import sys;sys.path.insert(0,'work')
import numpy as np, mpmath as mp
mp.mp.dps=40
# exact endpoint contact D=D0,S=S0 ; F_- on ellipse at param t ; normalised V sn/(K c^2 ka^2 q)
def H(q): return mp.asin(mp.sqrt(q)/2)+mp.sqrt(q*(4-q))/4
def S(s,p): return H(s+2*p)+H(max(s-2*p,mp.mpf(0)))
def endpoint(sn,lam,X):
    sn=mp.mpf(sn);c=mp.sqrt(1-sn**2);ka=1-mp.mpf(lam);K=1-c;d=ka*c;k=mp.sqrt(1-d*d);x2=K*(1+d*X);D0=K*k;S0=2*H(2*K)
    lo=D0*D0/x2;hi=K*(1+d)
    f=lambda y2:S(x2+y2,mp.sqrt(max(x2*y2-D0*D0,0)))-S0
    if f(hi)<0:return None
    for _ in range(120):
        mi=(lo+hi)/2
        if f(mi)<0:lo=mi
        else:hi=mi
    return sn,c,ka,K,d,k,x2,D0,S0,lo,mp.sqrt(x2*lo-D0*D0)
def Vt(e,X,t):
    sn,c,ka,K,d,k,x2,D0,S0,y2,p=e;q=1-X*X;r=K*d*mp.sqrt(q)
    CB=(r*p+D0*D0)/x2;p1=mp.cos(t)*p+mp.sin(t)*CB;X1=X*mp.cos(2*t)+mp.sqrt(q)*mp.sin(2*t);z2=K*(1+d*X1);D1=mp.sqrt(z2*y2-p1*p1)
    return (S(z2+y2,p1)-D1-S0+D0)*sn/(K*c*c*ka*ka*q)
if __name__=="__main__":
    for sn in('1e-3','.02','.1','.3'):
        for lam in('.1','.01','.001','1e-5'):
            o=[]
            for X in(-.9,-.5,0,.4,.8,.95):
                X=mp.mpf(X);e=endpoint(sn,lam,X)
                if e is None:o.append('none');continue
                tm=mp.acos(X)/2;vals=[(Vt(e,X,tm*j/20),j) for j in range(1,21)];v,j=max(vals)
                o.append('%.3g@%d(%.3g)'%(v/e[5]**2,j,vals[-1][0]/e[5]**2))
            print(sn,lam,'k%.3g'%e[5] if e else '',' '.join(o))
E
time python3 work/corner2.py

description:
Evaluate the margin exactly at the endpoint contact near the corner
````

### TOOL RESULT  2026-12-28T07:16:14

````
1e-3 .1 k0.436 0.598@13(-1.7) 0.522@15(0.0898) 0.599@15(0.347) 0.787@14(0.565) 1.25@14(1.04) 1.6@15(1.42)
1e-3 .01 k0.141 3.03@19(1.6) 2.12@19(1.81) 2.48@18(2.25) 3.67@18(3.41) 8.69@17(8.28) 16.6@17(16.2)
1e-3 .001 k0.0447 10.8@20(10.8) 7.24@20(7.24) 8.64@19(8.53) 13.4@19(13.1) 38.2@19(37.6) 117@18(116)
1e-3 1e-5 k0.00458 128@20(128) 77.4@20(77.4) 89.7@20(89.7) 139@20(139) 429@20(429) 1.81e+03@20(1.81e+03)
.02 .1 k0.436 0.718@14(-1.46) 0.554@15(0.139) 0.618@15(0.375) 0.802@15(0.59) 1.27@15(1.07) 1.63@15(1.46)
.02 .01 k0.142 3.52@19(2.14) 2.2@19(1.9) 2.52@18(2.3) 3.68@18(3.44) 8.63@17(8.24) 16.5@17(16)
.02 .001 k0.049 11@20(11) 6.83@20(6.83) 8.04@19(7.9) 12.3@19(12) 34.5@19(33.9) 102@18(101)
.02 1e-5 k0.0205 28.5@20(28.5) 17@20(17) 19.7@20(19.7) 30.3@20(30.3) 90.5@19(90.2) 334@19(332)
.1 .1 k0.445 1.17@15(-0.625) 0.648@15(0.299) 0.665@15(0.459) 0.834@15(0.654) 1.29@15(1.13) 1.66@16(1.53)
.1 .01 k0.172 3.86@18(2.69) 1.99@18(1.72) 2.13@18(1.94) 2.99@18(2.79) 6.52@17(6.22) 11.5@17(11.2)
.1 .001 k0.109 6.09@19(4.93) 3.2@19(2.92) 3.48@19(3.29) 5.05@18(4.84) 12.4@18(12) 26.3@18(25.8)
.1 1e-5 k0.1 6.52@19(5.4) 3.48@19(3.21) 3.82@19(3.63) 5.56@19(5.36) 13.9@18(13.5) 30.7@18(30.1)
.3 .1 k0.513 1.58@16(0.378) 0.667@16(0.425) 0.61@15(0.47) 0.715@15(0.596) 1.03@15(0.93) 1.32@16(1.25)
.3 .01 k0.329 2.26@18(1.4) 1@17(0.81) 0.983@17(0.856) 1.25@17(1.13) 2.12@16(1.99) 3.07@17(2.98)
.3 .001 k0.303 2.37@18(1.51) 1.07@18(0.879) 1.06@17(0.938) 1.37@17(1.25) 2.4@16(2.26) 3.53@17(3.43)
.3 1e-5 k0.3 2.38@18(1.53) 1.08@18(0.887) 1.07@17(0.948) 1.39@17(1.26) 2.44@16(2.29) 3.59@17(3.49)

real	0m0.813s
user	0m0.793s
sys	0m0.020s
````

### TOOL CALL Bash  2026-12-28T07:19:30

````
command:
cd /WORK/PC-9011259; date -u; cat >> notes.md <<'E'
(07:4x) EXACT IDENTITIES: (sm^2-x^2)(sm^2-y^2)=D^2-G^2 sm^2 (sm=sin m). F_-(pair)=Lam(m)-(sm^2-x^2)(sm^2-y^2)/(D+G sm), Lam=m+sin(2m)/2.
 With x'=a, lam=1-kappa, eta=(1+Y)/2, what=(1+cos m'/c)(kappa eta-nu'/K0)/g': sn J/(K0c^2)= c w A + sn lam(1+ka)/(k+sn) - sn(lam+c w)(1+ka-2ka eta+c w)/(Dh'+Gam' sm')
 A = mean of sn cot(m_j)/c (right endpoints, lower bound for both signs of w). J unimodal in u, decreasing while lam+c w>=0.
 REGIONS: F: kappa<=k1 (F1>0); K: kappa>=k1 two-step (X1, vartheta*); C: sn<=.05,kappa>=.99 by hand:
 C1: h1=x1 cos th1<=b cos t(1+O(k^2)); C2: angle(A,B)>=D0/(x a), D'<=C k D => gain (k/2)tan(t/2).
E
cat > work/k2.py <<'E'
import sys;sys.path.insert(0,'work')
import numpy as np
from f1 import solveM,params
from multiprocessing import Pool
np.seterr(all='ignore')
def Jn(c,sn,ka,eta,ph,Dh,nj=4):
    # x'=a, y^2=K(1-d+2 d eta), p^=ph, D^=Dh
    K,d,k=params(c,sn,ka,0);lam=1-ka;Gm=np.sqrt((1+d*eta)**2-ph*ph)
    cs=1-K*ka*eta   # (c-sigma)/c
    g=(K*Gm+np.sqrt((K*Gm)**2+4*c*cs))/2;cm=cs/g  # cos m'/c
    nuK=(1+d*eta-Gm)/(1+c*cm)
    w=(1+cm)*(ka*eta-nuK)/g
    A=sum(np.sqrt((1-j*K*w/nj)/(1+j*c*c*w/(nj*(1+c)))) for j in range(1,nj+1))/nj
    sm=sn*np.sqrt(1+c*c*w/(1+c));Q=(1+ka-2*ka*eta+c*w)/(Dh+Gm*sm)
    b1=sn*((1+ka)/(k+sn)-Q);b2=w*(A-sn*Q)
    return lam*b1+c*b2,b1,b2,lam+c*w
def step1(c,sn,ka,X1,th):
    K,d,k=params(c,sn,ka,0);r=np.sqrt((1+d)*(1+d*X1));return Jn(c,sn,ka,(1+X1)/2,r*np.cos(th),r*np.sin(th))
def step2(c,sn,ka,X1,N,th):
    K,d,k=params(c,sn,ka,0);q=1-X1*X1;M,mu,g,Sig,Q,T,D,sm=solveM(c,sn,ka,X1,N)
    ph=ka*np.sqrt(q)*sm/sn*np.sqrt((1+c)*N*c*(2-K*ka*d*q*N));f=np.sqrt((1+d)/(1+d*X1))
    return Jn(c,sn,ka,(1-X1)/2+ka*q*Sig,f*(ph*np.cos(th)+D*np.sin(th)),f*(D*np.cos(th)-ph*np.sin(th))),T
def best(sn,ka):
    c=np.sqrt(max(1-sn*sn,1e-300)) if sn<1 else 1e-9;r=(-9,)
    N0=np.linspace(0,.62,120)
    for X1 in(0,.2,.4,.6):
        N=N0/(1-ka*X1)
        for th in np.linspace(.02,1.2,60)*1.0:
            a=step1(c,sn,ka,X1,th);b,T=step2(c,sn,ka,X1,N,th);i=np.nonzero(~(T>=0))[0];i=i[0] if len(i) else 120
            l=(1-ka)+c;v=min(a[0]/l,np.min(b[0][:i])/l);ok=a[3]>=0 and np.all(b[3][:i]>=0)
            if ok and v>r[0]:r=(v,X1,th,a[0]/l,np.min(b[0][:i])/l)
    return r
def row(ka):return '%g '%ka+' '.join('%.4f(X%.1f th%.2f)'%best(sn,ka)[:3] for sn in(.001,.05,.1,.2,.4,.6,.8,.9,.98,.9999,.9999999))
if __name__=="__main__":
    with Pool(12) as p:
        for r in p.imap(row,(.7,.8,.85,.9,.93,.96,.98,.99,.995,.999,.99999,1.)):print(r)
E
OMP_NUM_THREADS=1 python3 work/k2.py;date -u

description:
Test the two-step formula in region K in floating point
````

### TOOL RESULT  2026-12-28T07:19:39

````
Mon Dec 28 07:19:31 UTC 2026
0.7 -0.0248(X0.4 th0.30) -0.0144(X0.4 th0.30) -0.0044(X0.4 th0.30) 0.0087(X0.2 th0.36) 0.0297(X0.6 th0.26) 0.0477(X0.4 th0.36) 0.0652(X0.0 th0.62) 0.0717(X0.0 th0.68) 0.0949(X0.0 th0.74) 0.1364(X0.0 th0.78) 0.1390(X0.0 th0.78)
0.8 0.0016(X0.6 th0.20) 0.0114(X0.6 th0.20) 0.0190(X0.6 th0.20) 0.0308(X0.4 th0.26) 0.0494(X0.6 th0.22) 0.0675(X0.4 th0.34) 0.0780(X0.0 th0.60) 0.0879(X0.0 th0.66) 0.1102(X0.0 th0.72) 0.1814(X0.0 th0.78) 0.1888(X0.0 th0.78)
0.85 0.0099(X0.6 th0.18) 0.0192(X0.4 th0.22) 0.0298(X0.4 th0.22) 0.0410(X0.6 th0.18) 0.0560(X0.6 th0.20) 0.0747(X0.4 th0.32) 0.0795(X0.2 th0.48) 0.0863(X0.0 th0.66) 0.1144(X0.0 th0.72) 0.2016(X0.0 th0.78) 0.2136(X0.0 th0.78)
0.9 0.0224(X0.4 th0.18) 0.0275(X0.4 th0.18) 0.0302(X0.4 th0.18) 0.0498(X0.6 th0.16) 0.0606(X0.4 th0.24) 0.0762(X0.4 th0.30) 0.0806(X0.2 th0.46) 0.0848(X0.0 th0.64) 0.1113(X0.0 th0.72) 0.2177(X0.0 th0.78) 0.2383(X0.0 th0.78)
0.93 0.0245(X0.4 th0.16) 0.0331(X0.4 th0.16) 0.0340(X0.4 th0.16) 0.0492(X0.6 th0.14) 0.0677(X0.6 th0.18) 0.0724(X0.4 th0.30) 0.0765(X0.0 th0.58) 0.0821(X0.0 th0.64) 0.1040(X0.0 th0.72) 0.2222(X0.0 th0.78) 0.2528(X0.0 th0.78)
0.96 0.0270(X0.6 th0.10) 0.0302(X0.6 th0.10) 0.0307(X0.6 th0.10) 0.0449(X0.6 th0.12) 0.0602(X0.6 th0.16) 0.0717(X0.4 th0.28) 0.0705(X0.2 th0.44) 0.0741(X0.0 th0.64) 0.0894(X0.0 th0.72) 0.2150(X0.0 th0.78) 0.2667(X0.0 th0.78)
0.98 0.0253(X0.6 th0.08) 0.0263(X0.6 th0.08) 0.0249(X0.6 th0.08) 0.0346(X0.6 th0.10) 0.0622(X0.6 th0.16) 0.0667(X0.4 th0.28) 0.0673(X0.2 th0.44) 0.0666(X0.0 th0.64) 0.0756(X0.0 th0.72) 0.1885(X0.0 th0.78) 0.2742(X0.0 th0.78)
0.99 0.0183(X0.4 th0.08) 0.0171(X0.4 th0.08) 0.0147(X0.6 th0.06) 0.0351(X0.6 th0.10) 0.0551(X0.6 th0.16) 0.0630(X0.4 th0.28) 0.0642(X0.0 th0.56) 0.0623(X0.0 th0.64) 0.0671(X0.0 th0.72) 0.1526(X0.0 th0.78) 0.2744(X0.0 th0.78)
0.995 0.0113(X0.4 th0.06) 0.0122(X0.6 th0.06) 0.0165(X0.6 th0.06) 0.0234(X0.6 th0.10) 0.0508(X0.6 th0.16) 0.0611(X0.4 th0.28) 0.0631(X0.0 th0.56) 0.0600(X0.0 th0.64) 0.0623(X0.0 th0.72) 0.1186(X0.0 th0.78) 0.2678(X0.0 th0.78)
0.999 0.0132(X0.2 th0.08) 0.0113(X0.0 th0.10) 0.0079(X0.4 th0.06) 0.0225(X0.6 th0.08) 0.0477(X0.6 th0.14) 0.0595(X0.4 th0.28) 0.0622(X0.0 th0.56) 0.0581(X0.0 th0.64) 0.0583(X0.0 th0.72) 0.0740(X0.0 th0.78) 0.2171(X0.0 th0.78)
0.99999 0.0132(X0.2 th0.08) 0.0130(X0.2 th0.08) 0.0080(X0.0 th0.10) 0.0226(X0.6 th0.08) 0.0477(X0.6 th0.14) 0.0591(X0.4 th0.28) 0.0620(X0.0 th0.56) 0.0576(X0.0 th0.64) 0.0573(X0.0 th0.72) 0.0589(X0.0 th0.78) 0.0625(X0.0 th0.78)
1 0.0131(X0.2 th0.08) 0.0130(X0.2 th0.08) 0.0081(X0.0 th0.10) 0.0226(X0.6 th0.08) 0.0477(X0.6 th0.14) 0.0591(X0.4 th0.28) 0.0620(X0.0 th0.56) 0.0576(X0.0 th0.64) 0.0573(X0.0 th0.72) 0.0588(X0.0 th0.78) 0.0574(X0.0 th0.78)
Mon Dec 28 07:19:39 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:20:54

````
command:
cd /WORK/PC-9011259; cat > work/ia.py <<'E'
import numpy as np
EPS=3e-16;TINY=1e-300
np.seterr(all='ignore')
def dn(x): return x-(np.abs(x)*EPS+TINY)
def up(x): return x+(np.abs(x)*EPS+TINY)
def fix(lo,hi): return np.where(np.isnan(lo),-np.inf,lo),np.where(np.isnan(hi),np.inf,hi)
def imul(al,ah,bl,bh):
    a=al*bl;b=al*bh;c=ah*bl;d=ah*bh
    return fix(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
class J:
    """interval value (row 0) with interval partial derivatives (rows 1..m), vectorised over boxes"""
    __slots__=('l','h')
    def __init__(s,l,h): s.l=l;s.h=h
    @property
    def lo(s): return s.l[0]
    @property
    def hi(s): return s.h[0]
    @staticmethod
    def var(lo,hi,i,m):
        n=len(lo);l=np.zeros((m+1,n));l[0]=lo;h=np.zeros((m+1,n));h[0]=hi
        if m: l[i+1]=1;h[i+1]=1
        return J(l,h)
    def const(s,lo,hi=None):
        l=np.zeros_like(s.l);h=np.zeros_like(s.l);l[0]=lo;h[0]=lo if hi is None else hi;return J(l,h)
    def __add__(s,o):
        if isinstance(o,J): return J(*fix(dn(s.l+o.l),up(s.h+o.h)))
        l=s.l.copy();h=s.h.copy();l[0]=dn(l[0]+o);h[0]=up(h[0]+o);return J(l,h)
    __radd__=__add__
    def __neg__(s): return J(-s.h,-s.l)
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,J):
            a=s.l*o;b=s.h*o;return J(dn(np.minimum(a,b)),up(np.maximum(a,b)))
        l,h=imul(s.l[:1],s.h[:1],o.l,o.h)
        if len(l)>1:
            l2,h2=imul(s.l[1:],s.h[1:],o.l[:1],o.h[:1]);l[1:]=dn(l[1:]+l2);h[1:]=up(h[1:]+h2);l,h=fix(l,h)
        return J(l,h)
    __rmul__=__mul__
    def chain(s,vl,vh,dl,dh):
        """value [vl,vh], outer derivative [dl,dh]"""
        l=np.empty_like(s.l);h=np.empty_like(s.l);l[0],h[0]=fix(vl,vh)
        if len(l)>1:
            dl,dh=fix(dl,dh);l[1:],h[1:]=imul(s.l[1:],s.h[1:],dl[None],dh[None])
        return J(l,h)
    def inv(s):
        a,b=s.l[0],s.h[0];ok=(a>0)|(b<0)
        vl=np.where(ok,dn(1/b),-np.inf);vh=np.where(ok,up(1/a),np.inf)
        ql,qh=imul(vl,vh,vl,vh);ql=np.where(ok,np.maximum(ql,0),0);return s.chain(vl,vh,-qh,-ql)
    def __truediv__(s,o): return s*o.inv() if isinstance(o,J) else s*(o**-1.0) if o in(2,4,.5,.25,8) else s*s.const(float(o)).inv()
    def __rtruediv__(s,o): return s.inv()*o
    def sq(s):
        a,b=s.l[0],s.h[0];m=np.maximum(np.abs(a),np.abs(b));z=np.where((a<=0)&(b>=0),0,np.minimum(np.abs(a),np.abs(b)))
        return s.chain(np.maximum(dn(z*z),0),up(m*m),2*a,2*b)
    def sqrt(s):
        """callers guarantee that the true argument is >=0 at every point of interest"""
        a=np.maximum(s.l[0],0);b=np.maximum(s.h[0],0);vl=np.maximum(dn(np.sqrt(a)),0);vh=up(np.sqrt(b))
        return s.chain(vl,vh,dn(.5/vh),np.where(s.l[0]>0,up(.5/vl),np.inf))
    def clip(s,lo): # value known to be >= lo at the points of interest (kills nothing in the derivative)
        l=s.l.copy();h=s.h.copy();l[0]=np.maximum(l[0],lo);h[0]=np.maximum(h[0],lo);return J(l,h)
    def widen0(s,a,b): # add constant interval [a,b]
        l=s.l.copy();h=s.h.copy();l[0]=dn(l[0]+a);h[0]=up(h[0]+b);return J(l,h)
def pw(z,co,rem):
    """alternating series in z in [0,1.2]: sum co[i] z^i, remainder between 0 and rem*z^len"""
    r=z.const(co[-1][0],co[-1][1])
    for a,b in co[-2::-1]: r=(r*z).widen0(a,b)
    return r
def fr(p,q):
    v=p/q;return (dn(np.float64(v)),up(np.float64(v)))
_f=[1.,2.,6.,24.,120.,720.,5040.,40320.,362880.,3628800.,39916800.]  # n! = _f[n-1]
def fac(n): return 1. if n==0 else _f[n-1]
def cossinc(z):
    """cos(sqrt z), sinc(sqrt z) with derivatives, 0<=z<=1.2 (checked)"""
    bad=~(z.h[0]<=1.2);zz=J(np.maximum(z.l[:1],0),z.h[:1])
    zp=zz.h[0]
    def ser(co,k):
        r=pw(zz,[fr(*c) for c in co],0);R=zp**k
        return r,R
    c,_=ser([(1,1),(-1,2),(1,24),(-1,720)],0);R=up(up(zp*zp)*up(zp*zp))
    cl,ch=c.l[0],up(c.h[0]+up(R/40320.))
    s,_=ser([(1,1),(-1,6),(1,120),(-1,5040)],0);sl,sh=s.l[0],up(s.h[0]+up(R/362880.))
    d,_=ser([(-1,6),(2,120),(-3,5040)],0);R3=up(up(zp*zp)*zp);dl,dh=d.l[0],up(d.h[0]+up(R3*(4.0001/362880.)))
    for a in(cl,sl,dl): a[bad]=-np.inf
    for a in(ch,sh,dh): a[bad]=np.inf
    return z.chain(cl,ch,-.5*sh,-.5*sl),z.chain(sl,sh,dl,dh)
E
cat > work/core.py <<'E'
from ia import *
import numpy as np
def base(vs,chart):
    """vs[0]: sn (chart A) or sqrt(c) (chart B). returns c, sn, K0, sqrt c"""
    b=vs[0]
    if chart=='A': c=(1-b.sq()).sqrt();return c,b,b.sq()/(1+c),c.sqrt()
    c=b.sq();return c,(1-c.sq()).sqrt(),1-c,b
def phi(M,c,sn,K,ka,d,k,X,q,N,clip):
    kdq=ka*d*q;rho=kdq*M/(1+c);mu2=(sn*rho).sq()
    C1,S1=cossinc(mu2);C2,S2=cossinc(mu2*.25)
    smr=C1+c*rho*S1; DDr=(C2+c*rho*S2*.5)*S2; DS=(c*C2-sn*sn*rho*S2*.5)*S2
    g=1-K*kdq*N;Sig=c*N+g*M*DDr;Q=N-M*DDr
    T=c-2*Q+2*d*X*Sig-kdq*(Sig.sq()-Q.sq())
    rad=k.sq()+kdq*T
    D=rad.sqrt()
    if clip:
        D=J(np.maximum(D.l,np.where(np.arange(len(D.l))[:,None]==0,k.l[:1],-np.inf)),D.h)
    ph=(N*sn.sq()*smr-T*sn/(D+k))/(1+DS)
    return ph,(smr,g,Sig,T,D)
def approxM(c,sn,ka,X,N):
    K=1-c;d=ka*c;k=np.sqrt(1-d*d);q=1-X*X;M=N*sn*sn/(1+c);kdq=ka*d*q
    for _ in range(40):
        rho=kdq*M/(1+c);mu=sn*rho;S1=np.sinc(mu/np.pi);S2=np.sinc(mu/2/np.pi);C2=np.cos(mu/2)
        smr=np.cos(mu)+c*rho*S1;DDr=(C2+c*rho*S2/2)*S2;DS=(c*C2-sn*sn*rho*S2/2)*S2;g=1-K*kdq*N;Sig=c*N+g*M*DDr;Q=N-M*DDr
        T=c-2*Q+2*d*X*Sig-kdq*(Sig**2-Q**2);D=np.sqrt(np.maximum(k*k+kdq*T,k*k*.25));M=.5*M+.5*(N*sn*sn*smr-T*sn/(D+k))/(1+DS)
    return M
def solve(c,sn,K,ka,d,k,X,q,N,pad,clip=False):
    """enclosure (with derivatives) of the root M of M=phi(M). invalid boxes get [-inf,inf]"""
    m=len(c.l)-1;mid=lambda z:.5*(z.l[0]+z.h[0]);M0=approxM(mid(c),mid(sn),mid(ka),mid(X),mid(N))
    v=lambda z:J(z.l[:1],z.h[:1]);A=[v(z) for z in(c,sn,K,ka,d,k,X,q,N)]
    w=pad;l=M0-w;h=M0+w;ok=np.zeros(len(M0),bool)
    for it in range(6):
        p,_=phi(J(l[None],h[None]),*A,clip);pl,ph=p.l[0],p.h[0]
        good=(pl>=l)&(ph<=h);ok|=good
        l=np.where(ok,np.maximum(l,pl),np.minimum(pl,l)-.1*w);h=np.where(ok,np.minimum(h,ph),np.maximum(h,ph)+.1*w)
    # ok boxes: [l,h] contains the root (self-map then intersections)
    l=np.where(ok,l,-np.inf);h=np.where(ok,h,np.inf)
    if m==0: return J(l[None],h[None]),ok
    ext=lambda z:J(np.vstack([z.l,np.zeros_like(z.l[:1])]),np.vstack([z.h,np.zeros_like(z.l[:1])]))
    Mv=J.var(l,h,m,m+1);p,_=phi(Mv,*[ext(z) for z in(c,sn,K,ka,d,k,X,q,N)],clip)
    den=J(1-p.h[-1:],1-p.l[-1:]);den=J(dn(den.l),up(den.h));ok=ok&(den.l[0]>0)
    iv=den.inv();gl,gh=imul(p.l[1:-1],p.h[1:-1],iv.l,iv.h)
    return J(np.vstack([l[None],gl]),np.vstack([h[None],gh])),ok
def F1(c,sn,K,sc,ka,X,z,om,pad):
    """z=sqrt(N(1-kappa X)); returns F1, T, L, ok"""
    d=ka*c;k=(1-d.sq()).sqrt();q=(1-X)*(1+X);iX=1-ka*X;N=z.sq()/iX
    M,ok=solve(c,sn,K,ka,d,k,X,q,N,pad);_,(smr,g,Sig,T,D)=phi(M,c,sn,K,ka,d,k,X,q,N,False)
    h=1/(ka*(1+X)+c.const(om));kh=ka*h;ct2=1/(1+kh.sq()*q);ct=ct2.sqrt();h1=h*(1-X*kh)*ct2
    sh=h1+Sig;r=h1-Sig;nu=1-g;kk=ka.sq()
    pi=smr*z*sc*((1+c)*(2-nu)/iX).sqrt()
    P=(ct*(pi+h*(ka*d*q*pi+k*D)/(1+d*X))).sq()
    G=((1+d*ka*q*sh).sq()-kk*q*P).sqrt()
    gam=(2*c*sh+kk*c.sq()*q*sh.sq()-P)/(G+1)
    e1=2*X*ka*r+kk*q*r.sq()-1
    D1=(G.sq()-d.sq()*(1+q*e1)).sqrt()
    R=(e1*(1+k)-kk*gam-kk*(gam*(G+1)-c.sq()*e1)/(D1+k))/((G+D1)*(1+k))
    j=(K.sq()*G.sq()+4*c*(1-K*kk*q*sh)).sqrt()
    nt=-(gam+(K*gam*(G+1)-4*c*sh)/(j+1+c))*.5
    g1=1-K*kk*q*nt;L=(sh-nt)/g1;cm=c-c*K*kk*q*L
    sr=(1+c*kk*q*L*(c+cm)/(1+c)).sqrt()
    smf=2/(1+sr);Quad=(g1+c)*kk*q*(L*smf).sq()/(2*(1+c))
    val=gam/(1+sn)+sn*R+sh-Quad
    Ln=np.maximum(-L.l[0],0)*smf.h[0];cub=up(up(.65*c.h[0]*K.h[0]*kk.h[0]*kk.h[0]*q.h[0]*q.h[0])*Ln*Ln*Ln*1.0001/ (1+c.l[0]))
    return val,T,L,cub,ok
def mvf(fbox,fmid,rad):
    """lower bound of min over the box: center value + sum of derivative ranges"""
    s=fmid.l[0].copy()
    for i,r in enumerate(rad): s=dn(s+dn(np.minimum(fbox.l[i+1]*(-r),fbox.l[i+1]*r).clip(-np.inf) if False else -up(np.maximum(np.abs(fbox.l[i+1]),np.abs(fbox.h[i+1]))*r)))
    return np.maximum(fbox.l[0],np.where(np.isnan(s),-np.inf,s))
def mvfu(fbox,fmid,rad):
    s=fmid.h[0].copy()
    for i,r in enumerate(rad): s=up(s+up(np.maximum(np.abs(fbox.l[i+1]),np.abs(fbox.h[i+1]))*r))
    return np.minimum(fbox.h[0],np.where(np.isnan(s),np.inf,s))
E
cat > work/tF.py <<'E'
import sys;sys.path.insert(0,'work')
from core import *
import f1,time
rng=np.random.default_rng(3)
n=2000;m=4
def mk(lo,hi,m): return [J.var(lo[i],hi[i],i,m) for i in range(4)]
for w in(0,1e-3,.01,.03):
    for chart in'AB':
        ctr=np.array([rng.uniform(.05,.6 if chart=='A' else .85,n),rng.uniform(0.01,.88,n),rng.uniform(-.95,.95,n),rng.uniform(.03,.7,n)])
        lo=ctr-w/2;hi=ctr+w/2;om=np.full(n,.5);vs=mk(lo,hi,4);b=base(vs,chart)
        t=time.time();v,T,L,cub,ok=F1(*b,vs[1],vs[2],vs[3],om,pad=np.full(n,.02+3*w));t=time.time()-t
        vm=mk(ctr,ctr,0);bm=base(vm,chart);vc,Tc,Lc,cc,okc=F1(*bm,vm[1],vm[2],vm[3],om,pad=np.full(n,.01))
        c=.5*(bm[0].lo+bm[0].hi);sn=bm[1].lo;N=ctr[3]**2/(1-ctr[1]*ctr[2]);ref=f1.F1(c,sn,ctr[1],ctr[2],N,.5)
        rad=[hi[i]-ctr[i] for i in range(4)];low=mvf(v,vc,rad)
        gd=ok&okc&(ref[1]>-.3)
        print(w,chart,'ok',ok.mean(),okc.mean(),'contain',np.all((v.lo<=ref[0]+1e-9)&(v.hi>=ref[0]-1e-9)|~gd),'width',np.median((v.hi-v.lo)[gd]),'ctr err',np.max(np.abs(vc.lo-ref[0])[gd]),'mvf loss',np.median((ref[0]-low)[gd]),'t',round(t,3))
E
python3 work/tF.py

description:
Build the interval jet library and test it on region F
````

### TOOL RESULT  2026-12-28T07:20:55

````
0 A ok 1.0 1.0 contain True width 1.723169428780036e-05 ctr err 0.04063945022539067 mvf loss 4.307852147833469e-06 t 0.073
0 B ok 0.994 0.994 contain True width 0.02979755855110032 ctr err 0.030659944632357994 mvf loss 0.007452820738475793 t 0.066
0.001 A ok 1.0 1.0 contain True width 0.03106669562122158 ctr err 0.027588552050929693 mvf loss 0.0015672510520885474 t 0.064
0.001 B ok 0.796 0.993 contain True width 0.056905981774107495 ctr err 0.0437661015522465 mvf loss 0.006552038382684422 t 0.061
0.01 A ok 0.997 1.0 contain True width 0.30983783189460956 ctr err 0.020999726024393067 mvf loss 0.025420524034018913 t 0.063
0.01 B ok 0.53 0.9955 contain True width 0.3096056536841185 ctr err 0.02602650516747851 mvf loss 0.0186112404964891 t 0.061
0.03 A ok 0.9845 1.0 contain True width 0.9358655759031133 ctr err 0.01989113087286043 mvf loss 0.13423188265518027 t 0.061
0.03 B ok 0.407 0.9915 contain True width 0.9028935088632197 ctr err 0.015308053650590514 mvf loss 0.09664005583084465 t 0.061
````

### TOOL CALL Bash  2026-12-28T07:21:20

````
command:
cd /WORK/PC-9011259; python3 - <<'E'
s=open('work/core.py').read()
a=s.index('    w=pad;l=M0-w');b=s.index('    # ok boxes: [l,h]')
new='''    l=M0-pad;h=M0+pad;ok=np.zeros(len(M0),bool)
    ext=lambda z,r:J(np.vstack([z.l]+[np.zeros_like(z.l[:1])]*r),np.vstack([z.h]+[np.zeros_like(z.l[:1])]*r))
    A1=[ext(z,1) for z in A]
    for it in range(4):
        mc=.5*(l+h);p0,_=phi(J(mc[None],mc[None]),*A,clip);p1,_=phi(J.var(l,h,0,1),*A1,clip)
        den=J(dn(1-p1.h[1:]),up(1-p1.l[1:]));pos=den.l[0]>0
        nw=J(dn(p0.l-mc),up(p0.h-mc))/den+mc;nl,nh=nw.l[0],nw.h[0]
        ok|=pos&(nl>l)&(nh<h)          # interval Newton: unique root inside
        with_=np.isfinite(nl)&np.isfinite(nh)
        l=np.where(ok,np.maximum(l,nl),np.where(with_,np.minimum(nl,mc-pad)-.2*pad,l-pad));h=np.where(ok,np.minimum(h,nh),np.where(with_,np.maximum(nh,mc+pad)+.2*pad,h+pad))
'''
s=s[:a]+new+s[b:]
s=s.replace("    ext=lambda z:J(np.vstack([z.l,np.zeros_like(z.l[:1])]),np.vstack([z.h,np.zeros_like(z.l[:1])]))\n","").replace("[ext(z) for z in","[ext(z,1) for z in")
open('work/core.py','w').write(s)
E
cat > work/adF.py <<'E'
import sys;sys.path.insert(0,'work')
from core import *
import time
from f1 import F1 as F1d
OMS=np.array([0,.03,.08,.15,.25,.35,.5,.7,1.,1.4,2.])
def bestom(ctr,chart):
    c=np.sqrt(1-ctr[0]**2) if chart=='A' else ctr[0]**2;sn=ctr[0] if chart=='A' else np.sqrt(1-c*c)
    N=ctr[3]**2/(1-ctr[1]*ctr[2]);b=np.full(len(N),-np.inf);o=np.full(len(N),.5)
    for om in OMS:
        v=F1d(c,sn,ctr[1],ctr[2],N,om)[0];v=np.where(np.isfinite(v),v,-np.inf);o=np.where(v>b,om,o);b=np.maximum(b,v)
    return o,b
def run(lo,hi,chart,maxlev=40,chunk=20000,limit=3e6,verbose=False):
    """lo,hi arrays (4,n). returns number of boxes evaluated, unresolved"""
    stack=[(lo,hi)];tot=0;kill=[0,0];bad=[]
    while stack:
        lo,hi=stack.pop()
        if lo.shape[1]>chunk: stack.append((lo[:,chunk:],hi[:,chunk:]));lo=lo[:,:chunk];hi=hi[:,:chunk]
        n=lo.shape[1];tot+=n
        if tot>limit: return tot,kill,'LIMIT'
        ctr=.5*(lo+hi);rad=[up(np.maximum(hi[i]-ctr[i],ctr[i]-lo[i])) for i in range(4)]
        om,_=bestom(ctr,chart);wmax=(hi-lo).max(0)
        vs=[J.var(lo[i],hi[i],i,4) for i in range(4)];v,T,L,cub,ok=F1(*base(vs,chart),vs[1],vs[2],vs[3],om,.01+1.5*wmax)
        vm=[J.var(ctr[i],ctr[i],i,0) for i in range(4)];vc,Tc,Lc,cc,okc=F1(*base(vm,chart),vm[1],vm[2],vm[3],om,np.full(n,.01))
        low=mvf(v,vc,rad)-cub;Tup=mvfu(T,Tc,rad);good=ok&okc
        a=good&(low>0);b=good&(Tup<0)&~a;kill[0]+=a.sum();kill[1]+=b.sum();r=~(a|b)
        if r.any():
            inf=np.array([np.maximum(np.abs(v.l[i+1]),np.abs(v.h[i+1]))*rad[i] for i in range(4)]);inf=np.where(np.isfinite(inf),inf,np.array(rad)*10)
            inf=np.where(good[None],inf,np.array(rad)*np.array([1,1,.5,1])[:,None])
            j=inf.argmax(0);idx=np.nonzero(r)[0];l1=lo[:,idx].copy();h1=hi[:,idx].copy();l2=l1.copy();h2=h1.copy();jj=j[idx];mm=ctr[jj,idx];k=np.arange(len(idx));h1[jj,k]=mm;l2[jj,k]=mm
            stack.append((np.hstack([l1,l2]),np.hstack([h1,h2])))
    return tot,kill,'OK'
if __name__=="__main__":
    from multiprocessing import Pool
    jobs=[]
    for sb in ((.0,.05),(.3,.35),(.55,.6)):
        for kb in((0,.05),(.4,.45),(.7,.75),(.85,.9)): jobs.append(('A',sb,kb))
    for sb in ((.0,.05),(.4,.45),(.8,.85)):
        for kb in((0,.05),(.3,.35),(.55,.6)): jobs.append(('B',sb,kb))
    def f(j):
        ch,s,k=j;t=time.time();r=run(np.array([[s[0]],[k[0]],[-1.],[0.]]),np.array([[s[1]],[k[1]],[1.],[.73]]),ch,limit=4e5);return j,r,round(time.time()-t,1)
    with Pool(12) as p:
        for r in p.imap(f,jobs):print(*r)
E
OMP_NUM_THREADS=1 python3 work/tF.py; OMP_NUM_THREADS=1 timeout 100 python3 work/adF.py

description:
Tighten the root solver and run adaptive covering on sample slabs
````

### TOOL RESULT  2026-12-28T07:22:09

````
0 A ok 1.0 1.0 contain True width 7.965850201685498e-14 ctr err 3.8663516832571077e-13 mvf loss 3.9968028886505635e-14 t 0.092
0 B ok 1.0 1.0 contain True width 4.884981308350689e-14 ctr err 1.5037970868547745e-13 mvf loss 2.4452662117369073e-14 t 0.08
0.001 A ok 1.0 1.0 contain True width 0.029956622261852847 ctr err 3.56326079753444e-13 mvf loss 0.0014524420051817977 t 0.077
0.001 B ok 1.0 1.0 contain True width 0.01798392461695908 ctr err 1.4516166046973922e-13 mvf loss 0.0007954889936661463 t 0.077
0.01 A ok 1.0 1.0 contain True width 0.3012138965225427 ctr err 3.254063685176334e-13 mvf loss 0.02507336100039373 t 0.077
0.01 B ok 1.0 1.0 contain True width 0.18252976424104672 ctr err 1.8596235662471372e-13 mvf loss 0.013514205126857262 t 0.076
0.03 A ok 0.997 1.0 contain True width 0.9136680911706179 ctr err 4.0706327197881365e-13 mvf loss 0.13343352822982765 t 0.076
0.03 B ok 1.0 1.0 contain True width 0.555025830283348 ctr err 1.8685053504441385e-13 mvf loss 0.07622558418382572 t 0.076
('A', (0.0, 0.05), (0, 0.05)) (51, [np.int64(26), np.int64(0)], 'OK') 0.5
('A', (0.0, 0.05), (0.4, 0.45)) (2117, [np.int64(1059), np.int64(0)], 'OK') 1.4
('A', (0.0, 0.05), (0.7, 0.75)) (408011, [np.int64(66840), np.int64(213)], 'LIMIT') 44.6
('A', (0.0, 0.05), (0.85, 0.9)) (418333, [np.int64(46999), np.int64(2709)], 'LIMIT') 45.8
('A', (0.3, 0.35), (0, 0.05)) (35, [np.int64(18), np.int64(0)], 'OK') 0.4
('A', (0.3, 0.35), (0.4, 0.45)) (23619, [np.int64(11810), np.int64(0)], 'OK') 4.5
('A', (0.3, 0.35), (0.7, 0.75)) (416793, [np.int64(60159), np.int64(1731)], 'LIMIT') 45.7
('A', (0.3, 0.35), (0.85, 0.9)) (405347, [np.int64(49809), np.int64(1386)], 'LIMIT') 44.8
('A', (0.55, 0.6), (0, 0.05)) (35, [np.int64(18), np.int64(0)], 'OK') 0.4
('A', (0.55, 0.6), (0.4, 0.45)) (403153, [np.int64(154307), np.int64(30)], 'LIMIT') 45.7
('A', (0.55, 0.6), (0.7, 0.75)) (400353, [np.int64(64005), np.int64(1278)], 'LIMIT') 44.0
('A', (0.55, 0.6), (0.85, 0.9)) (408081, [np.int64(53272), np.int64(1773)], 'LIMIT') 44.9
('B', (0.0, 0.05), (0, 0.05)) (9, [np.int64(5), np.int64(0)], 'OK') 0.3
('B', (0.0, 0.05), (0.3, 0.35)) (719, [np.int64(360), np.int64(0)], 'OK') 1.1
('B', (0.0, 0.05), (0.55, 0.6)) (419121, [np.int64(101270), np.int64(234)], 'LIMIT') 45.6
('B', (0.4, 0.45), (0, 0.05)) (21, [np.int64(11), np.int64(0)], 'OK') 0.3
('B', (0.4, 0.45), (0.3, 0.35)) (2263, [np.int64(1132), np.int64(0)], 'OK') 1.9
('B', (0.4, 0.45), (0.55, 0.6)) (402233, [np.int64(109245), np.int64(468)], 'LIMIT') 46.5
('B', (0.8, 0.85), (0, 0.05)) (47, [np.int64(24), np.int64(0)], 'OK') 0.4
('B', (0.8, 0.85), (0.3, 0.35)) (4395, [np.int64(2198), np.int64(0)], 'OK') 2.0
('B', (0.8, 0.85), (0.55, 0.6)) (404787, [np.int64(65675), np.int64(937)], 'LIMIT') 44.4
````

### TOOL CALL Bash  2026-12-28T07:22:21

````
command:
cd /WORK/PC-9011259; cat > work/minF.py <<'E'
import sys;sys.path.insert(0,'work')
import numpy as np
from f1 import F1
from multiprocessing import Pool
np.seterr(all='ignore')
OMS=np.array([0,.02,.05,.1,.15,.2,.25,.3,.35,.4,.5,.6,.7,.85,1,1.2,1.4,1.7,2.])
def one(a):
    sn,ka=a;c=np.sqrt(1-sn*sn);X=np.linspace(-.9999,.9999,101)[:,None];z=np.linspace(0,.73,140)[None,:];X,z=np.broadcast_arrays(X,z);N=z*z/(1-ka*X)
    b=np.full(X.shape,-9.);o=np.zeros(X.shape)
    for om in OMS:
        v,T,L=F1(c,sn,ka,X,N,om);v=np.where(np.isfinite(v),v,-9);o=np.where(v>b,om,o);b=np.maximum(b,v)
    neg=np.cumsum(~(T>=0),axis=1)>0;zs=np.where(neg,9,z);b=np.where(neg,9,b);i=np.unravel_index(b.argmin(),b.shape)
    return '%.4f(X%.2f z%.2f om%.2g zmax%.2f)'%(b[i],X[i],z[i],o[i],np.where(neg,0,z).max())
if __name__=="__main__":
    S=(.01,.3,.58,.8,.95,.999)
    with Pool(12) as p:
        for ka in(.45,.55,.65,.75,.85,.9): print(ka,*p.map(one,[(s,ka) for s in S]))
E
time OMP_NUM_THREADS=1 python3 work/minF.py

description:
Locate the smallest true margins in region F
````

### TOOL RESULT  2026-12-28T07:22:32

````
0.45 0.1602(X-0.80 z0.70 om1 zmax0.70) 0.2674(X0.12 z0.70 om0.85 zmax0.70) 0.2643(X1.00 z0.39 om0.35 zmax0.70) 0.2036(X1.00 z0.27 om0.3 zmax0.70) 0.1530(X1.00 z0.18 om0.25 zmax0.70) 0.1213(X1.00 z0.07 om0.25 zmax0.70)
0.55 0.1556(X-0.60 z0.70 om0.85 zmax0.70) 0.2526(X0.08 z0.70 om0.7 zmax0.70) 0.2232(X1.00 z0.32 om0.3 zmax0.70) 0.1588(X1.00 z0.23 om0.2 zmax0.70) 0.1136(X1.00 z0.15 om0.2 zmax0.70) 0.0882(X1.00 z0.06 om0.2 zmax0.70)
0.65 0.1492(X-0.52 z0.70 om0.7 zmax0.70) 0.2334(X0.02 z0.70 om0.6 zmax0.70) 0.1808(X1.00 z0.25 om0.2 zmax0.70) 0.1187(X1.00 z0.18 om0.15 zmax0.70) 0.0810(X1.00 z0.13 om0.15 zmax0.70) 0.0617(X1.00 z0.05 om0.15 zmax0.70)
0.75 0.1412(X-0.46 z0.70 om0.6 zmax0.70) 0.2111(X-0.16 z0.70 om0.5 zmax0.70) 0.1357(X1.00 z0.19 om0.1 zmax0.70) 0.0820(X1.00 z0.14 om0.1 zmax0.70) 0.0535(X1.00 z0.10 om0.1 zmax0.70) 0.0400(X1.00 z0.04 om0.1 zmax0.70)
0.85 0.1278(X-0.42 z0.70 om0.5 zmax0.70) 0.1822(X-0.28 z0.70 om0.4 zmax0.70) 0.0870(X1.00 z0.13 om0.05 zmax0.70) 0.0480(X1.00 z0.10 om0.05 zmax0.70) 0.0299(X1.00 z0.07 om0.05 zmax0.70) 0.0220(X1.00 z0.03 om0.05 zmax0.70)
0.9 0.1184(X-0.36 z0.70 om0.35 zmax0.70) 0.1522(X1.00 z0.14 om0.05 zmax0.70) 0.0604(X1.00 z0.09 om0.05 zmax0.70) 0.0317(X1.00 z0.07 om0.02 zmax0.70) 0.0193(X1.00 z0.06 om0.05 zmax0.70) 0.0141(X1.00 z0.03 om0.05 zmax0.70)

real	0m10.428s
user	1m1.392s
sys	0m0.417s
````

### TOOL CALL Bash  2026-12-28T07:22:45

````
command:
cd /WORK/PC-9011259; cat > work/dbg.py <<'E'
import sys;sys.path.insert(0,'work')
from adF import *
from multiprocessing import Pool
def f(j):
    ch,s,k=j;lo=np.array([[s[0]],[k[0]],[-1.],[0.]]);hi=np.array([[s[1]],[k[1]],[1.],[.73]]);out=[]
    for lev in range(26):
        n=lo.shape[1];ctr=.5*(lo+hi);rad=[up(np.maximum(hi[i]-ctr[i],ctr[i]-lo[i])) for i in range(4)];om,b=bestom(ctr,ch)
        vs=[J.var(lo[i],hi[i],i,4) for i in range(4)];v,T,L,cub,ok=F1(*base(vs,ch),vs[1],vs[2],vs[3],om,.01+1.5*(hi-lo).max(0))
        vm=[J.var(ctr[i],ctr[i],i,0) for i in range(4)];vc,Tc,Lc,cc,okc=F1(*base(vm,ch),vm[1],vm[2],vm[3],om,np.full(n,.01))
        low=mvf(v,vc,rad)-cub;Tup=mvfu(T,Tc,rad);r=~(ok&okc&((low>0)|(Tup<0)))
        i=np.nonzero(r)[0]
        if len(i)==0 or lev==25 or len(i)>6000: 
            for q in i[:: max(1,len(i)//5)][:5]: out.append((lev,len(i),np.round(ctr[:,q],4).tolist(),np.round((hi-lo)[:,q],4).tolist(),'om%.2f b%.3f low%.3g vc%.3g cub%.3g Tup%.3g Tc%.3g ok%d%d'%(om[q],b[q],low[q],vc.lo[q],cub[q],Tup[q],Tc.lo[q],ok[q],okc[q]),'infl',[float('%.2g'%(max(abs(v.l[a+1][q]),abs(v.h[a+1][q]))*rad[a][q])) for a in range(4)]))
            break
        inf=np.array([np.maximum(np.abs(v.l[a+1]),np.abs(v.h[a+1]))*rad[a] for a in range(4)]);inf=np.where(np.isfinite(inf),inf,np.array(rad)*10)
        inf=np.where((ok&okc)[None],inf,np.array(rad)*np.array([1,1,.5,1])[:,None]);j=inf.argmax(0)[i];l1=lo[:,i].copy();h1=hi[:,i].copy();l2=l1.copy();h2=h1.copy();kk=np.arange(len(i));mm=ctr[j,i];h1[j,kk]=mm;l2[j,kk]=mm;lo=np.hstack([l1,l2]);hi=np.hstack([h1,h2])
    return j if False else (ch,s,k),out
if __name__=="__main__":
    with Pool(6) as p:
        for a,o in p.imap(f,[('A',(.3,.31),(.7,.71)),('A',(0,.01),(.7,.71)),('A',(.55,.56),(.42,.43)),('B',(.8,.81),(.55,.56)),('A',(.3,.31),(.85,.86))]):
            print(a)
            for x in o:print('  ',*x)
E
OMP_NUM_THREADS=1 timeout 60 python3 work/dbg.py

description:
Inspect which boxes fail to resolve
````

### TOOL RESULT  2026-12-28T07:22:50

````
('A', (0.3, 0.31), (0.7, 0.71))
   16 9797 [0.3025, 0.705, -0.9961, 0.0029] [0.005, 0.01, 0.0078, 0.0057] om0.03 b24.100 low-inf vc24.1 cub1.71e+07 Tup0.894 Tc0.892 ok11 infl [inf, inf, inf, inf]
   16 9797 [0.3025, 0.705, -0.582, 0.6074] [0.005, 0.01, 0.0078, 0.0057] om0.25 b0.461 low-inf vc0.461 cub0.000812 Tup0.234 Tc0.227 ok11 infl [inf, inf, inf, inf]
   16 9797 [0.3025, 0.705, -0.457, 0.6701] [0.005, 0.01, 0.0078, 0.0057] om0.35 b0.298 low-inf vc0.298 cub0.000561 Tup0.0932 Tc0.0854 ok11 infl [inf, inf, inf, inf]
   16 9797 [0.3075, 0.705, -0.7305, 0.6986] [0.005, 0.01, 0.0078, 0.0057] om0.35 b0.340 low-inf vc0.34 cub0.00187 Tup0.0271 Tc0.0191 ok11 infl [inf, inf, inf, inf]
   16 9797 [0.3075, 0.705, -0.9805, 0.442] [0.005, 0.01, 0.0078, 0.0057] om0.08 b4.622 low-inf vc4.62 cub9.49 Tup0.547 Tc0.541 ok11 infl [inf, inf, inf, inf]
('A', (0, 0.01), (0.7, 0.71))
   17 9712 [0.0025, 0.7025, -0.9961, 0.0029] [0.005, 0.005, 0.0078, 0.0057] om0.08 b16.193 low-inf vc16.2 cub0.0162 Tup1 Tc0.999 ok11 infl [inf, inf, inf, inf]
   17 9712 [0.0025, 0.7025, -0.9727, 0.0998] [0.005, 0.005, 0.0078, 0.0057] om0.08 b8.523 low-inf vc8.52 cub0.000147 Tup0.981 Tc0.98 ok11 infl [inf, inf, inf, inf]
   17 9712 [0.0025, 0.7075, -0.9492, 0.2139] [0.005, 0.005, 0.0078, 0.0057] om0.08 b5.220 low-inf vc5.22 cub2.85e-05 Tup0.911 Tc0.908 ok11 infl [inf, inf, inf, inf]
   17 9712 [0.0075, 0.7025, -0.8633, 0.4021] [0.005, 0.005, 0.0078, 0.0057] om0.15 b2.027 low-inf vc2.03 cub2.15e-06 Tup0.681 Tc0.675 ok11 infl [inf, inf, inf, inf]
   17 9712 [0.0075, 0.7075, -0.8242, 0.6074] [0.005, 0.005, 0.0078, 0.0057] om0.25 b0.619 low-inf vc0.619 cub1.95e-06 Tup0.269 Tc0.262 ok11 infl [inf, inf, inf, inf]
('A', (0.55, 0.56), (0.42, 0.43))
('B', (0.8, 0.81), (0.55, 0.56))
   18 6903 [0.8025, 0.5525, -0.998, 0.0029] [0.005, 0.005, 0.0039, 0.0057] om0.03 b35.409 low-inf vc35.4 cubinf Tup0.492 Tc0.487 ok11 infl [inf, inf, inf, inf]
   18 6903 [0.8075, 0.5525, -0.9668, 0.077] [0.005, 0.005, 0.0039, 0.0057] om0.08 b5.058 low-39.9 vc5.06 cub0.102 Tup0.493 Tc0.488 ok11 infl [7.7, 26.0, 140.0, 2.2]
   18 6903 [0.8075, 0.5575, -0.998, 0.1055] [0.005, 0.005, 0.0039, 0.0057] om0.03 b33.680 low-inf vc33.7 cubinf Tup0.491 Tc0.485 ok11 infl [inf, inf, inf, inf]
   18 6903 [0.8025, 0.5525, -0.9785, 0.0428] [0.005, 0.005, 0.0039, 0.0057] om0.08 b6.789 low-64.6 vc6.79 cub0.175 Tup0.49 Tc0.485 ok11 infl [15.0, 57.0, 430.0, 3.6]
   18 6903 [0.8075, 0.5575, -0.9434, 0.2994] [0.005, 0.005, 0.0039, 0.0057] om0.08 b2.676 low-80.8 vc2.68 cub0.168 Tup0.411 Tc0.405 ok11 infl [inf, inf, inf, inf]
('A', (0.3, 0.31), (0.85, 0.86))
   15 9660 [0.305, 0.855, -0.9961, 0.0029] [0.01, 0.01, 0.0078, 0.0057] om0.03 b31.210 low-inf vc31.2 cubinf Tup0.912 Tc0.906 ok11 infl [inf, inf, inf, inf]
   15 9660 [0.305, 0.855, 0.707, 0.653] [0.01, 0.01, 0.0078, 0.0057] om0.50 b0.247 low-2.12 vc0.247 cub4.11e-05 Tup0.118 Tc0.0843 ok11 infl [inf, inf, inf, inf]
   15 9660 [0.305, 0.855, -0.832, 0.4249] [0.01, 0.01, 0.0078, 0.0057] om0.08 b1.576 low-inf vc1.58 cub0.0144 Tup0.577 Tc0.569 ok11 infl [inf, inf, inf, inf]
   15 9660 [0.305, 0.855, -0.918, 0.1226] [0.01, 0.01, 0.0078, 0.0057] om0.08 b4.407 low-inf vc4.41 cub0.0235 Tup0.875 Tc0.869 ok11 infl [inf, inf, inf, inf]
   15 9660 [0.305, 0.855, -0.457, 0.5789] [0.01, 0.01, 0.0078, 0.0057] om0.15 b0.426 low-inf vc0.426 cub0.000524 Tup0.294 Tc0.285 ok11 infl [inf, inf, inf, inf]
````

### TOOL CALL Bash  2026-12-28T07:23:01

````
command:
cd /WORK/PC-9011259; python3 - <<'E'
s=open('work/adF.py').read()
a=s.index('def bestom');b=s.index('def run(')
s=s[:a]+'''PW=2.
def bestom(ctr,chart):
    c=np.sqrt(1-ctr[0]**2) if chart=='A' else ctr[0]**2;sn=ctr[0] if chart=='A' else np.sqrt(1-c*c)
    N=ctr[3]**2/(1-ctr[1]*ctr[2]);b=np.full(len(N),-np.inf);o=np.full(len(N),.5)
    for om in OMS:
        v=F1d(c,sn,ctr[1],ctr[2],N,om)[0];v=np.where(np.isfinite(v),v,-np.inf);h=1/(ctr[1]*(1+ctr[2])+om);v=np.where(v>0,v/(1+h)**PW,v)
        o=np.where(v>b,om,o);b=np.maximum(b,v)
    return o,b
'''+s[b:]
s=s[:s.index('if __name__')]+'''
def f(j):
    ch,s,k,p=j
    global PW
    PW=p;t=time.time();r=run(np.array([[s[0]],[k[0]],[-1.],[0.]]),np.array([[s[1]],[k[1]],[1.],[.73]]),ch,limit=2.5e5);return j,r[0],r[2],round(time.time()-t,1)
if __name__=="__main__":
    from multiprocessing import Pool
    jobs=[(ch,sb,kb,p) for ch,sb,kb in(('A',(.3,.32),(.7,.72)),('A',(0,.02),(.7,.72)),('A',(.58,.6),(.58,.6)),('B',(.8,.82),(.55,.57)),('A',(.3,.32),(.86,.88))) for p in (2.,3.,4.)]
    with Pool(12) as p:
        for r in p.imap(f,jobs):print(*r)
'''
open('work/adF.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 110 python3 work/adF.py

description:
Retry the covering with less aggressive test points
````

### TOOL RESULT  2026-12-28T07:23:31

````
('A', (0.3, 0.32), (0.7, 0.72), 2.0) 6703 OK 1.9
('A', (0.3, 0.32), (0.7, 0.72), 3.0) 3963 OK 1.5
('A', (0.3, 0.32), (0.7, 0.72), 4.0) 3337 OK 1.4
('A', (0, 0.02), (0.7, 0.72), 2.0) 2173 OK 1.3
('A', (0, 0.02), (0.7, 0.72), 3.0) 1451 OK 1.1
('A', (0, 0.02), (0.7, 0.72), 4.0) 1451 OK 1.1
('A', (0.58, 0.6), (0.58, 0.6), 2.0) 1381 OK 1.1
('A', (0.58, 0.6), (0.58, 0.6), 3.0) 947 OK 0.9
('A', (0.58, 0.6), (0.58, 0.6), 4.0) 829 OK 0.9
('B', (0.8, 0.82), (0.55, 0.57), 2.0) 1041 OK 0.9
('B', (0.8, 0.82), (0.55, 0.57), 3.0) 791 OK 0.8
('B', (0.8, 0.82), (0.55, 0.57), 4.0) 791 OK 0.8
('A', (0.3, 0.32), (0.86, 0.88), 2.0) 256525 LIMIT 29.3
('A', (0.3, 0.32), (0.86, 0.88), 3.0) 235757 OK 28.6
('A', (0.3, 0.32), (0.86, 0.88), 4.0) 147855 OK 18.5
````

## ASSISTANT  2026-12-28T07:23:37

Fixed. The slabs up to `κ` = 0.72 now close quickly. I am now measuring the cost for `κ` from 0.75 to 0.9 to decide where region K should take over.

### TOOL CALL Bash  2026-12-28T07:23:39

````
command:
cd /WORK/PC-9011259; cat >> notes.md <<'E'
(07:3x) work/ia.py (interval jets), work/core.py (F1), work/adF.py (adaptive cover). Test point chosen by max v/(1+h)^PW (PW~4): cover closes, ~3000 boxes per
 .02x.02 cell at kappa .7. Best v alone picks near-singular points and fails.
E
cat > work/costF.py <<'E'
import sys;sys.path.insert(0,'work')
import adF
from multiprocessing import Pool
jobs=[(ch,(s,s+.02),(k,k+.01),4.) for k in(.76,.80,.84,.88) for ch,s in(('A',0.),('A',.1),('A',.2),('A',.3),('A',.4),('A',.58))]
if __name__=="__main__":
    with Pool(12) as p:
        for r in p.imap(adF.f,jobs):print(*r,flush=True)
E
OMP_NUM_THREADS=1 timeout 100 python3 work/costF.py

description:
Measure covering cost near the region boundary
````

### TOOL RESULT  2026-12-28T07:23:58

````
('A', (0.0, 0.02), (0.76, 0.77), 4.0) 1825 OK 1.2
('A', (0.1, 0.12000000000000001), (0.76, 0.77), 4.0) 2699 OK 1.4
('A', (0.2, 0.22), (0.76, 0.77), 4.0) 3629 OK 1.5
('A', (0.3, 0.32), (0.76, 0.77), 4.0) 4351 OK 1.6
('A', (0.4, 0.42000000000000004), (0.76, 0.77), 4.0) 5067 OK 1.7
('A', (0.58, 0.6), (0.76, 0.77), 4.0) 5009 OK 1.6
('A', (0.0, 0.02), (0.8, 0.81), 4.0) 3605 OK 1.5
('A', (0.1, 0.12000000000000001), (0.8, 0.81), 4.0) 6279 OK 1.9
('A', (0.2, 0.22), (0.8, 0.81), 4.0) 7973 OK 2.2
('A', (0.3, 0.32), (0.8, 0.81), 4.0) 9777 OK 2.4
('A', (0.4, 0.42000000000000004), (0.8, 0.81), 4.0) 10713 OK 2.5
('A', (0.58, 0.6), (0.8, 0.81), 4.0) 10167 OK 2.3
('A', (0.0, 0.02), (0.84, 0.85), 4.0) 10383 OK 2.4
('A', (0.1, 0.12000000000000001), (0.84, 0.85), 4.0) 20853 OK 3.7
('A', (0.2, 0.22), (0.84, 0.85), 4.0) 27767 OK 4.6
('A', (0.3, 0.32), (0.84, 0.85), 4.0) 29853 OK 4.8
('A', (0.4, 0.42000000000000004), (0.84, 0.85), 4.0) 29785 OK 4.7
('A', (0.58, 0.6), (0.84, 0.85), 4.0) 22685 OK 3.8
('A', (0.0, 0.02), (0.88, 0.89), 4.0) 52875 OK 7.5
('A', (0.1, 0.12000000000000001), (0.88, 0.89), 4.0) 99431 OK 12.7
('A', (0.2, 0.22), (0.88, 0.89), 4.0) 128443 OK 15.9
('A', (0.3, 0.32), (0.88, 0.89), 4.0) 126427 OK 16.2
('A', (0.4, 0.42000000000000004), (0.88, 0.89), 4.0) 104157 OK 13.3
('A', (0.58, 0.6), (0.88, 0.89), 4.0) 60619 OK 8.4
````

### TOOL CALL Bash  2026-12-28T07:24:06

````
command:
cd /WORK/PC-9011259; cat > work/coreK.py <<'E'
import sys;sys.path.insert(0,'work')
from core import *
from k2 import step1 as s1d, step2 as s2d
from f1 import F1 as F1d
def baseK(vs,chart):
    """chart A: (sn,kappa). chart B: (sqrt c,kappa). chart P: (eps,beta): lam=eps*beta, c=eps*(1-beta)"""
    if chart=='P':
        e,b=vs[0],vs[1];c=e*(1-b);return c,(1-c.sq()).sqrt(),1-c,c.sqrt(),1-e*b
    return base(vs,chart)+(vs[1],)
def Jn(c,sn,K,ka,d,k,eta,ph,Dh,nj=4):
    Gm=((1+d*eta).sq()-ph.sq()).sqrt();cs=1-K*ka*eta
    g=(K*Gm+(K.sq()*Gm.sq()+4*c*cs).sqrt())*.5;cm=cs/g;nuK=(1+d*eta-Gm)/(1+c*cm)
    w=(1+cm)*(ka*eta-nuK)/g;cw=c*w
    A=0
    for j in range(1,nj+1): A=((1-(j/4.)*(K*w))/(1+(j/4.)*(c*cw)/(1+c))).sqrt()+A
    A=A*.25;sm=sn*(1+c*cw/(1+c)).sqrt();Q=(1+ka-2*ka*eta+cw)/(Dh+Gm*sm)
    b1=sn*((1+ka)/(k+sn)-Q);b2=w*(A-sn*Q);return b1,b2,(1-ka)+cw
def comb(b1,b2,c,ka): return (1-ka)*b1+c*b2
def st1(bs,X1,co,si):
    c,sn,K,sc,ka=bs;d=ka*c;k=(1-d.sq()).sqrt();r=((1+d)*(1+d*X1)).sqrt();return Jn(c,sn,K,ka,d,k,c.const(.5*(1+X1)),r*co,r*si)
def st2(bs,z,X1,co,si,pad):
    c,sn,K,sc,ka=bs;d=ka*c;k=(1-d.sq()).sqrt();X=c.const(X1);q=(1-X)*(1+X);iX=1-ka*X;N=z.sq()/iX
    M,ok=solve(c,sn,K,ka,d,k,X,q,N,pad);_,(smr,g,Sig,T,D)=phi(M,c,sn,K,ka,d,k,X,q,N,False)
    ph=ka*q.sqrt()*smr*z*sc*((1+c)*(2-K*(ka*d*q*N))/iX).sqrt();f=((1+d)/(1+d*X)).sqrt()
    return Jn(c,sn,K,ka,d,k,(1-X)*.5+ka*q*Sig,f*(ph*co+D*si),f*(D*co-ph*si)),T,ok
def csb(th):
    """enclosures of cos, sin at the exact double th (0<=th<=pi/2) from the series at th/4... simple: Taylor with remainder"""
    th=np.asarray(th,float);z=J(np.maximum(dn(th*th/4),0)[None],up(th*th/4)[None]);c,s=cossinc(z)
    h=J((th/2)[None],(th/2)[None]);s=s*h;return c.sq()-s.sq(),2*(s*c)
E
cat > work/costK.py <<'E'
import sys;sys.path.insert(0,'work')
from coreK import *
import time
def cs(t,like):
    c,s=csb(t);f=lambda u:like.const(u.l[0],u.h[0]);return f(c),f(s)
TH=np.linspace(.03,1.05,52)
def dparams(ctr,chart):
    if chart=='P': c=ctr[0]*(1-ctr[1]);ka=1-ctr[0]*ctr[1];sn=np.sqrt(1-c*c)
    elif chart=='A': sn=ctr[0];c=np.sqrt(1-sn*sn);ka=ctr[1]
    else: c=ctr[0]**2;sn=np.sqrt(1-c*c);ka=ctr[1]
    return c,sn,ka
def choose(ctr,chart):
    """X1, theta for each base box center, maximising the smaller of the two margins"""
    c,sn,ka=dparams(ctr,chart);n=len(c);bv=np.full(n,-9.);bx=np.zeros(n);bt=np.full(n,.5);z=np.linspace(0,.707,24)[:,None]
    for X1 in(0.,.2,.4,.6):
        N=z**2/(1-ka*X1)
        for th in TH:
            a=s1d(c,sn,ka,X1,th);b,T=s2d(c,sn,ka,X1,N,th);l=(1-ka)+c
            bb=np.where(T<0,9.,b[0]/l);v=np.minimum(a[0]/l,bb.min(0));v=np.where(a[3]<0,-9,v);v=np.where((np.where(T<0,9,b[3])<0).any(0),-9,v);v=np.where(np.isfinite(v),v,-9)
            u=v>bv;bx=np.where(u,X1,bx);bt=np.where(u,th,bt);bv=np.maximum(bv,v)
    return bx,bt,bv
def positive(bf,bm,rad,cf,kf,cm,km,chart):
    """lower bound >0 of (1-ka) b1 + c b2, or both brackets"""
    f=comb(bf[0],bf[1],cf,kf);m=comb(bm[0],bm[1],cm,km);a=mvf(f,m,rad)>0
    return a|((bf[0].lo>0)&(bf[1].lo>0))
def ge0(f,m,rad): return mvf(f,m,rad)>=0
def cover(lo,hi,chart,limit=4e5,wmax=.12):
    """2D base boxes; for each a z-cover of [0,.73]"""
    stack=[(lo,hi)];tot=0
    while stack:
        lo,hi=stack.pop();n=lo.shape[1]
        if n>400: stack.append((lo[:,400:],hi[:,400:]));lo=lo[:,:400];hi=hi[:,:400];n=400
        ctr=.5*(lo+hi);X1,th,_=choose(ctr,chart);rad=[up(np.maximum(hi[i]-ctr[i],ctr[i]-lo[i])) for i in range(2)]
        vs=[J.var(lo[i],hi[i],i,2) for i in range(2)];vm=[J.var(ctr[i],ctr[i],i,0) for i in range(2)];B=baseK(vs,chart);Bm=baseK(vm,chart)
        co,si=cs(th,B[0]);com,sim=cs(th,Bm[0]);f=st1(B,X1,co,si);m=st1(Bm,X1,com,sim)
        ok=positive(f,m,rad,B[0],B[4],Bm[0],Bm[4],chart)&ge0(f[2],m[2],rad);tot+=n
        # z cover
        id_=np.nonzero(ok)[0];zl=np.zeros(len(id_));zh=np.full(len(id_),.73);dep=0
        while len(id_) and dep<9:
            L=np.vstack([lo[:,id_],zl]);H=np.vstack([hi[:,id_],zh]);C=np.vstack([ctr[:,id_],.5*(zl+zh)]);r3=[r[id_] for r in rad]+[up(.5*(zh-zl))]
            vs=[J.var(L[i],H[i],i,3) for i in range(3)];vm=[J.var(C[i],C[i],i,0) for i in range(3)];B=baseK(vs,chart);Bm=baseK(vm,chart);t=th[id_];x=X1[id_]
            co,si=cs(t,B[0]);com,sim=cs(t,Bm[0]);tot+=len(id_)
            f,T,o=st2(B,vs[2],x,co,si,.02+1.5*np.maximum((hi-lo)[:,id_].max(0),zh-zl));m,Tm,om=st2(Bm,vm[2],x,com,sim,np.full(len(id_),.02))
            g=o&om&((positive(f,m,r3,B[0],B[4],Bm[0],Bm[4],chart)&ge0(f[2],m[2],r3))|(mvfu(T,Tm,r3)<0));u=~g
            i,zl,zh=id_[u],zl[u],zh[u];mz=.5*(zl+zh);dep+=1
            if dep==9: ok[i]=False;break
            # give up early on a base box whose z pieces are much finer than the base box
            id_=np.concatenate([i,i]);zl,zh=np.concatenate([zl,mz]),np.concatenate([mz,zh])
        b=np.nonzero(~ok)[0]
        if tot>limit:return tot,'LIMIT %d'%(len(b)+sum(s[0].shape[1] for s in stack))+' '+str(np.round(ctr[:,b[0]],5) if len(b) else '')
        if len(b):
            l1,h1=lo[:,b],hi[:,b];mm=ctr[:,b];out=[]
            for q in range(4):
                a,c=l1.copy(),h1.copy()
                for d in range(2):
                    if q>>d&1:a[d]=mm[d]
                    else:c[d]=mm[d]
                out.append((a,c))
            stack.append((np.hstack([o[0] for o in out]),np.hstack([o[1] for o in out])))
    return tot,'OK'
def f(j):
    ch,s,k=j;t=time.time();r=cover(np.array([[s[0]],[k[0]]]),np.array([[s[1]],[k[1]]]),ch);return j,r,round(time.time()-t,1)
if __name__=="__main__":
    from multiprocessing import Pool
    jobs=[('A',(.6,.62),(.7,.72)),('A',(.3,.32),(.85,.87)),('A',(.1,.12),(.9,.92)),('A',(0,.02),(.9,.92)),('A',(.3,.32),(.98,1.)),('A',(.1,.12),(.98,1.)),('A',(.5,.52),(.98,1.)),
      ('B',(.5,.52),(.98,1.)),('B',(.3,.32),(.8,.82)),('B',(.05,.07),(.6,.62)),('P',(0,.02),(0,1.)),('P',(.1,.12),(.4,.6))]
    with Pool(12) as p:
        for r in p.imap(f,jobs):print(*r,flush=True)
E
OMP_NUM_THREADS=1 timeout 110 python3 work/costK.py

description:
Build the region K covering and test sample slabs
````

### TOOL RESULT  2026-12-28T07:25:56

````
Exit code 124
('A', (0.6, 0.62), (0.7, 0.72)) (270, 'OK') 2.4
('A', (0.3, 0.32), (0.85, 0.87)) (3110, 'OK') 6.7
````

### TOOL CALL Bash  2026-12-28T07:26:08

````
command:
cd /WORK/PC-9011259; python3 - <<'E'
s=open('work/costK.py').read()
s=s.replace('''        N=z**2/(1-ka*X1)
        for th in TH:
            a=s1d(c,sn,ka,X1,th);b,T=s2d(c,sn,ka,X1,N,th);l=(1-ka)+c
''','''        N=z**2/(1-ka*X1);l=(1-ka)+c
        K=1-c;d=ka*c;k=np.sqrt(1-d*d);q=1-X1*X1;M=approxM(*np.broadcast_arrays(c,sn,ka,np.full(n,X1),N))
        _,_,g,Sig,_,T,D,sm=fin(c,sn,ka,X1,N,M)
        ph=ka*np.sqrt(q)*sm/sn*np.sqrt((1+c)*N*c*(2-K*ka*d*q*N));f=np.sqrt((1+d)/(1+d*X1));eta=(1-X1)/2+ka*q*Sig
        for th in TH:
            a=s1d(c,sn,ka,X1,th);b=JD(c,sn,ka,eta,f*(ph*np.cos(th)+D*np.sin(th)),f*(D*np.cos(th)-ph*np.sin(th)))
''')
s=s.replace("import time\n",'''import time
from k2 import Jn as JD
def fin(c,sn,ka,X,N,M):
    K=1-c;d=ka*c;k=np.sqrt(1-d*d);q=1-X*X;kdq=ka*d*q;rho=kdq*M/(1+c);mu=sn*rho;S2=np.sinc(mu/2/np.pi);C2=np.cos(mu/2)
    smr=np.cos(mu)+c*rho*np.sinc(mu/np.pi);DD=(C2+c*rho*S2/2)*S2;g=1-K*kdq*N;Sig=c*N+g*M*DD;Q=N-M*DD
    T=c-2*Q+2*d*X*Sig-kdq*(Sig**2-Q**2);D=np.sqrt(np.maximum(k*k+kdq*T,k*k*.25));return M,mu,g,Sig,Q,T,D,smr*sn
''',1)
s=s.replace("return tot,'LIMIT","return tot,'LIMIT w=%s '%np.round((hi-lo)[:,b[0]] if len(b) else 0,6)+'")
s=s.replace("r=cover(np.array([[s[0]],[k[0]]]),np.array([[s[1]],[k[1]]]),ch)","r=cover(np.array([[s[0]],[k[0]]]),np.array([[s[1]],[k[1]]]),ch,limit=6e4)")
open('work/costK.py','w').write(s)
E
sed -i "s/step1 as s1d, step2 as s2d/step1 as s1d/" work/coreK.py
OMP_NUM_THREADS=1 timeout 100 python3 work/costK.py

description:
Speed up the chooser and rerun region K slabs
````

### TOOL RESULT  2026-12-28T07:26:42

````
('A', (0.6, 0.62), (0.7, 0.72)) (270, 'OK') 0.8
('A', (0.3, 0.32), (0.85, 0.87)) (3110, 'OK') 1.8
('A', (0.1, 0.12), (0.9, 0.92)) (77512, 'LIMIT w=[0.000312 0.000313]  1297 [0.10016 0.90016]') 6.3
('A', (0, 0.02), (0.9, 0.92)) (63184, 'LIMIT w=[0.000312 0.000312]  1 [0.01984 0.91609]') 5.7
('A', (0.3, 0.32), (0.98, 1.0)) (105880, 'LIMIT w=[0.000625 0.000625]  1024 [0.30031 0.98031]') 6.7
('A', (0.1, 0.12), (0.98, 1.0)) (84756, 'LIMIT w=[0.000625 0.000625]  1024 [0.10031 0.98031]') 5.8
('A', (0.5, 0.52), (0.98, 1.0)) (80386, 'LIMIT w=[0.000625 0.000625]  1024 [0.50031 0.98031]') 5.8
('B', (0.5, 0.52), (0.98, 1.0)) (1216, 'OK') 1.2
('B', (0.3, 0.32), (0.8, 0.82)) (12, 'OK') 0.2
('B', (0.05, 0.07), (0.6, 0.62)) (2, 'OK') 0.1
('P', (0, 0.02), (0, 1.0)) (60341, 'LIMIT w=[0. 0.]  179824 [0. 0.]') 33.8
('P', (0.1, 0.12), (0.4, 0.6)) (270, 'OK') 0.7
````

## ASSISTANT  2026-12-28T07:26:46

Region K now closes on most slabs. Four kinds of slab still fail, so I am checking which condition is responsible.

### TOOL CALL Bash  2026-12-28T07:26:54

````
command:
cd /WORK/PC-9011259; cat > work/dbgK.py <<'E'
import sys;sys.path.insert(0,'work')
from costK import *
def show(ch,p,w):
    ctr=np.array(p,float)[:,None];w=np.broadcast_to(w,(2,));lo=ctr-np.array(w)[:,None]/2;hi=ctr+np.array(w)[:,None]/2;lo=np.maximum(lo,0);ctr=.5*(lo+hi)
    X1,th,bv=choose(ctr,ch);rad=[hi[i]-ctr[i] for i in range(2)];c,sn,ka=dparams(ctr,ch)
    vs=[J.var(lo[i],hi[i],i,2) for i in range(2)];vm=[J.var(ctr[i],ctr[i],i,0) for i in range(2)];B=baseK(vs,ch);Bm=baseK(vm,ch)
    co,si=cs(th,B[0]);com,sim=cs(th,Bm[0]);f=st1(B,X1,co,si);m=st1(Bm,X1,com,sim);F=comb(f[0],f[1],B[0],B[4]);M=comb(m[0],m[1],Bm[0],Bm[4])
    print(ch,p,'X1',X1,'th',th,'choose',bv,'| step1 val',M.lo,'low',mvf(F,M,rad),'mono',m[2].lo,mvf(f[2],m[2],rad),'b1',m[0].lo,'b2',m[1].lo)
    N=101;zz=np.linspace(0,.73,N);zl,zh=zz[:-1],zz[1:];n=N-1;L=np.vstack([np.repeat(lo,n,1),zl]);H=np.vstack([np.repeat(hi,n,1),zh]);C=.5*(L+H);r3=[H[i]-C[i] for i in range(3)]
    vs=[J.var(L[i],H[i],i,3) for i in range(3)];vm=[J.var(C[i],C[i],i,0) for i in range(3)];B=baseK(vs,ch);Bm=baseK(vm,ch);t=np.repeat(th,n);x=np.repeat(X1,n);co,si=cs(t,B[0]);com,sim=cs(t,Bm[0])
    f,T,o=st2(B,vs[2],x,co,si,np.full(n,.05));m,Tm,om=st2(Bm,vm[2],x,com,sim,np.full(n,.02));F=comb(f[0],f[1],B[0],B[4]);M=comb(m[0],m[1],Bm[0],Bm[4]);Tu=mvfu(T,Tm,r3)
    a=mvf(F,M,r3);b=mvf(f[2],m[2],r3);live=~(Tu<0);print('   step2 live',live.sum(),'ok',o[live].all(),om[live].all(),'min val',np.nanmin(M.lo[live]),'min low',a[live].min(),'argz',C[2][live][a[live].argmin()],'mono',m[2].lo[live].min(),b[live].min(),'nfail',((a<=0)|(b<0))[live].sum(),'Tmin',Tm.lo[live].min())
show('A',(.5,.99),1e-4);show('A',(.3,.985),1e-4);show('A',(.11,.99),1e-4);show('A',(.101,.901),1e-4);show('A',(.0195,.916),1e-4);show('P',(.001,.5),1e-4);show('P',(.0001,.01),1e-5);show('P',(.0001,.99),1e-5)
E
python3 work/dbgK.py

description:
Diagnose which condition fails in region K
````

### TOOL RESULT  2026-12-28T07:26:55

````
A (0.5, 0.99) X1 [0.4] th [0.25] choose [0.05873986] | step1 val [0.0614144] low [0.06140118] mono [0.16514707] [0.16513356] b1 [0.38084854] b2 [0.06651758]
   step2 live 96 ok False True min val 0.04712219406482149 min low -inf argz 0.70445 mono 0.06906929444988316 -inf nfail 13 Tmin -0.15385085940208124
A (0.3, 0.985) X1 [0.6] th [0.13] choose [0.05076981] | step1 val [0.04919286] low [0.04918095] mono [0.09617252] [0.09616845] b1 [0.46138487] b2 [0.04431318]
   step2 live 100 ok False False min val -inf min low -inf argz 0.61685 mono -inf -inf nfail 16 Tmin -inf
A (0.11, 0.99) X1 [0.4] th [0.13] choose [0.04588059] | step1 val [0.04606098] low [0.0460356] mono [0.06845577] [0.06845353] b1 [0.47524547] b2 [0.04156073]
   step2 live 100 ok False False min val -inf min low -inf argz 0.60225 mono -inf -inf nfail 18 Tmin -inf
A (0.101, 0.901) X1 [0.] th [0.29] choose [0.04356821] | step1 val [0.04765867] low [0.04762009] mono [0.14603953] [0.14603443] b1 [0.12022329] b2 [0.03594035]
   step2 live 98 ok False True min val -0.06536877959993527 min low -inf argz 0.72635 mono -4.299502468166351e-05 -inf nfail 8 Tmin -0.05613940689076202
A (0.0195, 0.916) X1 [0.4] th [0.17] choose [0.02321685] | step1 val [0.03115848] low [0.03110656] mono [0.11302683] [0.11302607] b1 [0.04280247] b2 [0.02756832]
   step2 live 100 ok False True min val -0.01757708122090753 min low -inf argz 0.6898500000000001 mono 0.0609878629338246 -inf nfail 7 Tmin -0.05506815193077771
P (0.001, 0.5) X1 [0.] th [0.79] choose [0.17340112] | step1 val [0.00017802] low [0.00016911] mono [0.00075203] [0.0007144] b1 [0.29587341] b2 [0.06017107]
   step2 live 100 ok True True min val 0.00017334727434401774 min low 0.00016459261891789398 argz 0.01095 mono 0.0007472437768416675 0.0007097811573373314 nfail 0 Tmin -1.3818178043377078e-05
P (0.0001, 0.01) X1 [0.] th [0.79] choose [0.05990405] | step1 val [6.24497199e-06] low [5.93246454e-06] mono [5.09513209e-05] [4.84032666e-05] b1 [0.29612405] b2 [0.06008937]
   step2 live 100 ok True True min val 5.989713872124214e-06 min low 5.684112154245571e-06 argz 0.01095 mono 5.003262915108296e-05 4.751970332267783e-05 nfail 0 Tmin -2.731867563884013e-06
P (0.0001, 0.99) X1 [0.] th [0.79] choose [0.28724708] | step1 val [2.93715486e-05] low [2.79030203e-05] mono [9.95044617e-05] [9.45289199e-05] b1 [0.29607536] b2 [0.06008764]
   step2 live 100 ok True True min val 2.872621924117663e-05 min low 2.7286652254019156e-05 argz 0.00365 mono 9.949527667155572e-05 9.452005328507424e-05 nfail 0 Tmin -2.7584434182569892e-08
````

### TOOL CALL Bash  2026-12-28T07:27:13

````
command:
cd /WORK/PC-9011259; python3 - <<'E'
s=open('work/ia.py').read()
s=s.replace('''    def widen0(''','''    def pos(s):
        """max(value,0) with a generalised gradient (hull of 0 and the gradient where the sign is not decided)"""
        l=s.l.copy();h=s.h.copy();neg=s.h[0]<=0;mix=(s.l[0]<0)&~neg
        if len(l)>1:
            l[1:]=np.where(neg,0,np.where(mix,np.minimum(l[1:],0),l[1:]));h[1:]=np.where(neg,0,np.where(mix,np.maximum(h[1:],0),h[1:]))
        l[0]=np.maximum(l[0],0);h[0]=np.maximum(h[0],0);return J(l,h)
    def widen0(''')
open('work/ia.py','w').write(s)
s=open('work/core.py').read()
s=s.replace("    rad=k.sq()+kdq*T\n    D=rad.sqrt()\n","    Tp=T.pos();D=(k.sq()+kdq*Tp).sqrt()\n").replace("-T*sn/(D+k))/(1+DS)\n    return ph","-Tp*sn/(D+k))/(1+DS)\n    return ph")
s=s.replace("D=np.sqrt(np.maximum(k*k+kdq*T,k*k*.25));M=","T=np.maximum(T,0);D=np.sqrt(k*k+kdq*T);M=")
a=s.index("    if clip:");b=s.index("    ph=(N*sn");s=s[:a]+s[b:]
open('work/core.py','w').write(s)
s=open('work/coreK.py').read()
s=s.replace("return b1,b2,(1-ka)+cw","return b1,b2,(1-ka)+cw,w")
open('work/coreK.py','w').write(s)
s=open('work/costK.py').read()
s=s.replace("D=np.sqrt(np.maximum(k*k+kdq*T,k*k*.25));return","D=np.sqrt(k*k+kdq*np.maximum(T,0));return")
s=s.replace("return a|((bf[0].lo>0)&(bf[1].lo>0))","return a|((mvf(bf[0],bm[0],rad)>0)&(mvf(bf[1],bm[1],rad)>0))")
s=s.replace("ge0(f[2],m[2],rad)","(ge0(f[2],m[2],rad)|ge0(f[3],m[3],rad))").replace("ge0(f[2],m[2],r3)","(ge0(f[2],m[2],r3)|ge0(f[3],m[3],r3))")
open('work/costK.py','w').write(s)
E
(OMP_NUM_THREADS=1 python3 work/tF.py | cut -c1-120; OMP_NUM_THREADS=1 timeout 100 python3 work/costK.py)

description:
Apply both fixes and rerun region K slabs
````

### TOOL RESULT  2026-12-28T07:27:22

````
0 A ok 1.0 1.0 contain False width 7.965850201685498e-14 ctr err 0.00822151430492346 mvf loss 3.9968028886505635e-14 t 0
0 B ok 1.0 1.0 contain False width 4.884981308350689e-14 ctr err 0.005676793778340267 mvf loss 2.445439684084505e-14 t 0
0.001 A ok 1.0 1.0 contain True width 0.029956622261852403 ctr err 0.002367305947328646 mvf loss 0.0014541468687992165 t
0.001 B ok 1.0 1.0 contain True width 0.01821797157522953 ctr err 0.004272184020899572 mvf loss 0.0008198311104356815 t 
0.01 A ok 1.0 1.0 contain True width 0.3012138965225427 ctr err 0.014245338974501642 mvf loss 0.025164903621802515 t 0.0
0.01 B ok 1.0 1.0 contain True width 0.18771181925223748 ctr err 0.004126359582237671 mvf loss 0.016893179070293703 t 0.
0.03 A ok 1.0 1.0 contain True width 0.9182403409879101 ctr err 0.007440720179097027 mvf loss 0.1342881264267079 t 0.077
0.03 B ok 1.0 1.0 contain True width 0.5749880249819885 ctr err 0.012623152741707666 mvf loss 0.0957048507884041 t 0.077
('A', (0.6, 0.62), (0.7, 0.72)) (286, 'OK') 0.8
('A', (0.3, 0.32), (0.85, 0.87)) (2942, 'OK') 1.8
('A', (0.1, 0.12), (0.9, 0.92)) (72658, 'LIMIT w=[0.000312 0.000313]  1352 [0.10016 0.90016]') 6.0
('A', (0, 0.02), (0.9, 0.92)) (61376, 'LIMIT w=[0.000312 0.000312]  658 [0.01016 0.91516]') 5.6
('A', (0.3, 0.32), (0.98, 1.0)) (88304, 'LIMIT w=[0.000625 0.000625]  1024 [0.30031 0.98031]') 6.2
('A', (0.1, 0.12), (0.98, 1.0)) (77726, 'LIMIT w=[0.000625 0.000625]  1024 [0.10031 0.98031]') 5.6
('A', (0.5, 0.52), (0.98, 1.0)) (75206, 'LIMIT w=[0.000625 0.000625]  1024 [0.50031 0.98031]') 5.6
('B', (0.5, 0.52), (0.98, 1.0)) (1658, 'OK') 1.3
('B', (0.3, 0.32), (0.8, 0.82)) (14, 'OK') 0.2
('B', (0.05, 0.07), (0.6, 0.62)) (4, 'OK') 0.1
('P', (0, 0.02), (0, 1.0)) (88512, 'LIMIT w=[0.02     0.003906]  256 [0.01    0.00195]') 7.3
('P', (0.1, 0.12), (0.4, 0.6)) (322, 'OK') 0.7
````

## ASSISTANT  2026-12-28T07:27:25

The range-end fix is in, but the same slabs still fail. I am looking at the diagnostics again to find the next cause.

### TOOL CALL Bash  2026-12-28T07:27:28

````
command:
cd /WORK/PC-9011259; python3 - <<'E'
s=open('work/dbgK.py').read()
s=s.replace("print('   step2 live'","j=np.nonzero(live&((a<=0)|(b<0)|~o))[0];print('   fails',[(round(C[2][q],4),bool(o[q]),bool(om[q]),float('%.3g'%M.lo[q]),float('%.3g'%a[q]),float('%.3g'%m[2].lo[q]),float('%.3g'%b[q]),float('%.3g'%Tm.lo[q]),float('%.3g'%Tu[q]),float('%.3g'%m[0].lo[q]),float('%.3g'%m[1].lo[q])) for q in j[:12]]);print('   step2 live'")
s=s[:s.index("show('A'")]+"show('A',(.5,.99),1e-3);show('A',(.11,.99),1e-3);show('A',(.101,.901),1e-3);show('P',(.01,.5),(.02,.004));show('P',(.01,.002),(.02,.004))\n"
open('work/dbgK.py','w').write(s)
E
python3 work/dbgK.py

description:
Look at failing contact pieces in detail
````

### TOOL RESULT  2026-12-28T07:27:28

````
A (0.5, 0.99) X1 [0.4] th [0.25] choose [0.05873986] | step1 val [0.0614144] low [0.06126011] mono [0.16514707] [0.16499916] b1 [0.38084854] b2 [0.06651758]
   fails [(np.float64(0.6022), True, True, 0.0565, -0.0218, 0.144, 0.103, 0.139, 0.149, 0.397, 0.0607), (np.float64(0.6096), True, True, 0.0558, -0.23, 0.14, -0.00137, 0.126, 0.135, 0.402, 0.0598), (np.float64(0.6168), True, True, 0.055, -0.282, 0.136, -0.272, 0.112, 0.122, 0.408, 0.0588), (np.float64(0.6242), True, True, 0.0542, -0.307, 0.132, -0.257, 0.0973, 0.108, 0.414, 0.0578), (np.float64(0.6315), True, True, 0.0533, -0.429, 0.128, -0.249, 0.0826, 0.1, 0.421, 0.0567), (np.float64(0.6387), True, True, 0.0524, -0.412, 0.123, -0.233, 0.0674, 0.0855, 0.428, 0.0555), (np.float64(0.646), True, True, 0.0514, -0.393, 0.118, -0.217, 0.0517, 0.0703, 0.437, 0.0543), (np.float64(0.6534), True, True, 0.0503, -0.368, 0.113, -0.201, 0.0357, 0.0547, 0.447, 0.053), (np.float64(0.6606), True, True, 0.0492, -0.29, 0.107, -0.178, 0.0191, 0.0382, 0.458, 0.0515), (np.float64(0.668), True, True, 0.0481, -0.209, 0.101, -0.154, 0.00213, 0.0213, 0.472, 0.0501), (np.float64(0.6752), True, True, 0.0253, -0.148, 0.0443, -0.13, -0.0185, 0.000811, 0.56, 0.0227)]
   step2 live 93 ok True True min val 0.025283260764037252 min low -0.42921644587183805 argz 0.6314500000000001 mono 0.04432693477300291 -0.2717802301562368 nfail 11 Tmin -0.018494048816644258
A (0.11, 0.99) X1 [0.4] th [0.13] choose [0.04588059] | step1 val [0.04606098] low [0.04577949] mono [0.06845577] [0.06842761] b1 [0.47524547] b2 [0.04156073]
   fails [(np.float64(0.6242), True, True, 0.138, -0.194, 0.174, -0.144, 0.203, 0.214, 0.591, 0.133), (np.float64(0.6315), True, True, 0.129, -0.207, 0.162, -0.199, 0.186, 0.198, 0.591, 0.124), (np.float64(0.6387), True, True, 0.119, -0.195, 0.149, -0.187, 0.169, 0.181, 0.591, 0.114), (np.float64(0.646), True, True, 0.108, -0.183, 0.136, -0.174, 0.152, 0.164, 0.591, 0.103), (np.float64(0.6534), True, True, 0.0966, -0.171, 0.121, -0.161, 0.134, 0.147, 0.591, 0.0912), (np.float64(0.6606), True, True, 0.0838, -0.163, 0.105, -0.148, 0.116, 0.13, 0.59, 0.0783), (np.float64(0.668), True, True, 0.0696, -1.27, 0.0881, -0.135, 0.0977, 0.114, 0.588, 0.0641), (np.float64(0.6752), True, True, 0.0538, -inf, 0.0689, -0.122, 0.079, 0.101, 0.584, 0.0483), (np.float64(0.6826), True, True, 0.0361, -inf, 0.0475, -0.109, 0.06, 0.0814, 0.574, 0.0305), (np.float64(0.6899), True, True, 0.0163, -inf, 0.0238, -0.0935, 0.0407, 0.0615, 0.545, 0.0109), (np.float64(0.6971), True, True, -0.00162, -inf, 0.00159, -0.0746, 0.0209, 0.0407, 0.257, -0.00422), (np.float64(0.7044), True, True, 0.0298, -inf, 0.0272, -0.0556, 0.000771, 0.0196, 0.946, 0.0204)]
   step2 live 97 ok True True min val -0.0016237996373753487 min low -inf argz 0.67525 mono 0.0015922787403033988 -0.19928926492192447 nfail 12 Tmin 0.0007712223971036824
A (0.101, 0.901) X1 [0.] th [0.29] choose [0.04356821] | step1 val [0.04765867] low [0.04726422] mono [0.14603953] [0.14598675] b1 [0.12022329] b2 [0.03594035]
   fails [(np.float64(0.6606), True, True, 0.0807, -0.209, 0.168, -0.119, 0.121, 0.131, 0.218, 0.0594), (np.float64(0.668), True, True, 0.0664, -0.202, 0.151, -0.111, 0.102, 0.112, 0.217, 0.0451), (np.float64(0.6752), True, True, 0.0514, -0.195, 0.134, -0.102, 0.0836, 0.0935, 0.216, 0.0302), (np.float64(0.6826), True, True, 0.0358, -0.19, 0.116, -0.0933, 0.0644, 0.0744, 0.215, 0.0146), (np.float64(0.6899), True, True, 0.0194, -0.187, 0.097, -0.0846, 0.045, 0.0551, 0.213, -0.00174), (np.float64(0.6971), True, True, 0.00209, -0.187, 0.0773, -0.0757, 0.0253, 0.0356, 0.21, -0.0188), (np.float64(0.7044), True, True, -0.0161, -0.175, 0.0567, -0.066, 0.00532, 0.0168, 0.204, -0.0365)]
   step2 live 97 ok True True min val -0.016065574521534256 min low -0.20856860882796935 argz 0.66065 mono 0.05673083212841645 -0.1189186575575202 nfail 7 Tmin 0.005317030658592829
P (0.01, 0.5) X1 [0.] th [0.79] choose [0.17100646] | step1 val [0.00177302] low [-6.84819665e-17] mo
[... 3198 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:27:55

````
command:
cd /WORK/PC-9011259; python3 - <<'E'
s=open('work/core.py').read()
a=s.index("def approxM");b=s.index("def solve(")
s=s[:a]+'''def phid(M,c,sn,ka,X,N):
    K=1-c;d=ka*c;k=np.sqrt(1-d*d);q=1-X*X;kdq=ka*d*q;rho=kdq*M/(1+c);mu=sn*rho;S1=np.sinc(mu/np.pi);S2=np.sinc(mu/2/np.pi);C2=np.cos(mu/2)
    smr=np.cos(mu)+c*rho*S1;DDr=(C2+c*rho*S2/2)*S2;DS=(c*C2-sn*sn*rho*S2/2)*S2;g=1-K*kdq*N;Sig=c*N+g*M*DDr;Q=N-M*DDr
    T=c-2*Q+2*d*X*Sig-kdq*(Sig**2-Q**2);D=np.sqrt(k*k+kdq*np.maximum(T,0))
    return (N*sn*sn*smr-np.maximum(T,0)*sn/(D+k))/(1+DS),mu,g,Sig,Q,T,D,smr*sn
def approxM(c,sn,ka,X,N):
    """plain floating point guess: root of the increasing function M-phi(M), bracketing + Newton"""
    c,sn,ka,X,N=np.broadcast_arrays(c,sn,ka,X,N);f=lambda M:M-phid(M,c,sn,ka,X,N)[0]
    M=.5*N*sn*sn/(1+c);lo=np.full(M.shape,-np.inf);hi=np.full(M.shape,np.inf)
    for _ in range(14):
        e=1e-7*(1+np.abs(M));v=f(M);lo=np.where(v<=0,M,lo);hi=np.where(v>=0,M,hi);s=(f(M+e)-v)/e;new=M-v/s
        bad=~((new>=lo)&(new<=hi)&np.isfinite(new));mid=.5*(lo+hi);mid=np.where(np.isfinite(mid),mid,np.where(np.isfinite(hi),hi-1,lo+1));M=np.where(v==0,M,np.where(bad,mid,new))
    return M
'''+s[b:]
open('work/core.py','w').write(s)
s=open('work/costK.py').read()
a=s.index("def fin(");b=s.index("def cs(")
s=s[:a]+"def fin(c,sn,ka,X,N,M): return (M,)+phid(M,c,sn,ka,X,N)[1:]\n"+s[b:]
s=s.replace("if chart=='P': c=ctr[0]*(1-ctr[1]);ka=1-ctr[0]*ctr[1];sn=np.sqrt(1-c*c)","if chart=='P': c=(ctr[0]*ctr[1])**2;ka=1-ctr[0]**2*(1-ctr[1]**2);sn=np.sqrt(1-c*c)")
s=s.replace("bb=np.where(T<0,9.,b[0]/l)","bb=np.where(T<0,9.,b[0]/l);dq=D*np.cos(th)-ph*np.sin(th);bb=np.where((T>=0)&(dq<=.02*D),-9,bb)")
s=s.replace("z=np.linspace(0,.707,24)[:,None]","z=np.concatenate([np.linspace(0,.6,9),np.linspace(.62,.7071,16)])[:,None]")
s=s.replace("('P',(0,.02),(0,1.)),('P',(.1,.12),(.4,.6))","('P',(0,.1),(0,1.)),('P',(.3,.32),(.4,.6))")
open('work/costK.py','w').write(s)
s=open('work/coreK.py').read()
s=s.replace("e,b=vs[0],vs[1];c=e*(1-b);return c,(1-c.sq()).sqrt(),1-c,c.sqrt(),1-e*b","r,b=vs[0],vs[1];sc=r*b;c=sc.sq();return c,(1-c.sq()).sqrt(),1-c,sc,1-r.sq()*(1-b.sq())")
s=s.replace("lam=eps*beta, c=eps*(1-beta)","c=(r b)^2, lam=r^2 (1-b^2)")
open('work/coreK.py','w').write(s)
s=open('work/dbgK.py').read();s=s[:s.index("show('A'")]+"show('A',(.5,.99),1e-3);show('A',(.11,.99),1e-3);show('A',(.101,.901),1e-3);show('P',(.01,.5),(.02,.02));show('P',(.01,.99),(.02,.02))\n";open('work/dbgK.py','w').write(s.replace("j[:12]","j[:3]"))
E
python3 work/dbgK.py; OMP_NUM_THREADS=1 timeout 70 python3 work/costK.py

description:
Fix the guess and the scaling chart, then rerun
````

### TOOL RESULT  2026-12-28T07:28:03

````
A (0.5, 0.99) X1 [0.4] th [0.23] choose [0.05644196] | step1 val [0.04944459] low [0.0493052] mono [0.1409835] [0.14083783] b1 [0.35551262] b2 [0.05298859]
   fails [(np.float64(0.6168), True, True, 0.07, -0.0779, 0.164, 0.0935, 0.112, 0.122, 0.435, 0.0758), (np.float64(0.6242), True, True, 0.0696, -0.272, 0.16, -0.258, 0.0973, 0.108, 0.442, 0.0753), (np.float64(0.6315), True, True, 0.0692, -0.336, 0.156, -0.25, 0.0826, 0.1, 0.45, 0.0747)]
   step2 live 93 ok True True min val 0.05178369378459402 min low -0.3362869496823293 argz 0.6314500000000001 mono 0.09055751738371345 -0.2584859965649067 nfail 9 Tmin -0.018494048816644258
A (0.11, 0.99) X1 [0.6] th [0.07] choose [0.0211677] | step1 val [0.02125093] low [0.0209812] mono [0.03471731] [0.03469227] b1 [0.44365185] b2 [0.01691707]
   fails [(np.float64(0.6315), True, True, 0.132, -0.243, 0.167, -0.233, 0.181, 0.197, 0.586, 0.127), (np.float64(0.6387), True, True, 0.127, -0.231, 0.16, -0.219, 0.164, 0.182, 0.588, 0.122), (np.float64(0.646), True, True, 0.121, -0.221, 0.152, -0.206, 0.147, 0.169, 0.59, 0.116)]
   step2 live 97 ok True True min val 0.010133453422033584 min low -0.24341486029644624 argz 0.6314500000000001 mono 0.014041447306153788 -0.23268289317801902 nfail 11 Tmin -0.003800086300907639
A (0.101, 0.901) X1 [0.6] th [0.15] choose [0.04078066] | step1 val [0.04460941] low [0.04416834] mono [0.13165167] [0.13162913] b1 [0.17958567] b2 [0.02696834]
   fails [(np.float64(0.6971), True, True, 0.0478, -0.0741, 0.135, 0.0306, 0.0209, 0.0336, 0.184, 0.0298), (np.float64(0.7044), True, True, 0.0422, -0.278, 0.128, -0.186, 0.00126, 0.0141, 0.185, 0.024)]
   step2 live 97 ok True True min val 0.0421784306554926 min low -0.27796914916748894 argz 0.70445 mono 0.12785399448550427 -0.18583827758735746 nfail 2 Tmin 0.0012589481392851986
P (0.01, 0.5) X1 [0.] th [0.79] choose [0.23157595] | step1 val [2.37087481e-05] low [-6.58125575e-17] mono [8.76121365e-05] [-2.22044605e-16] b1 [0.29608729] b2 [0.06008806]
   fails [(np.float64(0.0036), True, True, 2.32e-05, -6.44e-17, 8.74e-05, -2.22e-16, 1.25e-05, 0.000211, 0.29, 0.0576), (np.float64(0.011), True, True, 2.32e-05, -6.44e-17, 8.74e-05, -2.22e-16, 1.25e-05, 0.000424, 0.29, 0.0576), (np.float64(0.0182), True, True, 2.32e-05, -6.45e-17, 8.74e-05, -2.22e-16, 1.25e-05, 0.000547, 0.29, 0.0577)]
   step2 live 100 ok True True min val 2.315762945590543e-05 min low -2.326069375530189e-16 argz 0.72635 mono 8.738169390417858e-05 -2.220446049250314e-16 nfail 100 Tmin -1.3793289082570426e-06
P (0.01, 0.99) X1 [0.] th [0.79] choose [0.06220094] | step1 val [6.47864363e-06] low [-6.58020131e-17] mono [5.14417115e-05] [-2.22044605e-16] b1 [0.29612356] b2 [0.06008936]
   fails [(np.float64(0.0036), True, True, 6.22e-06, -6.44e-17, 5.05e-05, -2.22e-16, 4.9e-05, 0.000507, 0.29, 0.0576), (np.float64(0.011), True, True, 6.22e-06, -6.44e-17, 5.05e-05, -2.22e-16, 4.9e-05, 0.00072, 0.29, 0.0576), (np.float64(0.0182), True, True, 6.23e-06, -6.45e-17, 5.06e-05, -2.22e-16, 4.9e-05, 0.000884, 0.29, 0.0577)]
   step2 live 100 ok True True min val 6.219398467791167e-06 min low -2.327378057559386e-16 argz 0.72635 mono 5.0532279591072025e-05 -2.220446049250314e-16 nfail 100 Tmin -5.40881250957687e-06
('A', (0.6, 0.62), (0.7, 0.72)) (274, 'OK') 0.8
('A', (0.3, 0.32), (0.85, 0.87)) (1362, 'OK') 1.3
('A', (0.1, 0.12), (0.9, 0.92)) (76140, 'LIMIT w=[0.000156 0.000156]  1773 [0.10008 0.91758]') 6.7
('A', (0, 0.02), (0.9, 0.92)) (62500, 'LIMIT w=[0.000312 0.000313]  1330 [0.01016 0.91016]') 5.8
('A', (0.3, 0.32), (0.98, 1.0)) (88192, 'LIMIT w=[0.000625 0.000625]  1024 [0.30031 0.98031]') 6.0
('A', (0.1, 0.12), (0.98, 1.0)) (80683, 'LIMIT w=[0.000625 0.000625]  1024 [0.10031 0.98031]') 5.4
('A', (0.5, 0.52), (0.98, 1.0)) (74522, 'LIMIT w=[0.000625 0.000625]  1024 [0.50031 0.98031]') 5.4
('B', (0.5, 0.52), (0.98, 1.0)) (1658, 'OK') 1.3
('B', (0.3, 0.32), (0.8, 0.82)) (14, 'OK') 0.2
('B', (0.05, 0.07), (0.6, 0.62)) (4, 'OK') 0.1
('P', (0, 0.1), (0, 1.0)) (30, 'OK') 0.3

[... 45 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:28:09

````
command:
cd /WORK/PC-9011259; sed -i 's/Gm=((1+d\*eta).sq()-ph.sq()).sqrt()/Gm=((d*(1-eta)).sq()+Dh.sq()).sqrt()/' work/coreK.py; grep -n "Gm=" work/coreK.py
sed -i "s/show('P'.*//" work/dbgK.py
python3 work/dbgK.py; OMP_NUM_THREADS=1 timeout 70 python3 work/costK.py

description:
Use the cancellation-free square root and rerun
````

### TOOL RESULT  2026-12-28T07:28:15

````
11:    Gm=((d*(1-eta)).sq()+Dh.sq()).sqrt();cs=1-K*ka*eta
A (0.5, 0.99) X1 [0.4] th [0.23] choose [0.05644196] | step1 val [0.04944459] low [0.04932005] mono [0.1409835] [0.14084802] b1 [0.35551262] b2 [0.05298859]
   fails []
   step2 live 93 ok True True min val 0.06708042072480268 min low 0.021575799408167756 argz 0.6533500000000001 mono 0.1334940192837362 0.10800618612346441 nfail 0 Tmin -0.018494048816644258
A (0.11, 0.99) X1 [0.6] th [0.07] choose [0.0211677] | step1 val [0.02125093] low [0.02100708] mono [0.03471731] [0.03470315] b1 [0.44365185] b2 [0.01691707]
   fails [(np.float64(0.646), True, True, 0.121, -0.0432, 0.152, 0.0473, 0.147, 0.169, 0.59, 0.116), (np.float64(0.6534), True, True, 0.114, -0.0576, 0.143, -0.0248, 0.129, 0.157, 0.592, 0.109), (np.float64(0.6606), True, True, 0.107, -0.0579, 0.133, -0.0444, 0.111, 0.139, 0.595, 0.101)]
   step2 live 97 ok True True min val 0.033135110124462776 min low -0.05820971390029561 argz 0.66795 mono 0.04179742234061125 -0.04968449702422739 nfail 9 Tmin -0.003800086300907639
A (0.101, 0.901) X1 [0.6] th [0.15] choose [0.04078066] | step1 val [0.04460941] low [0.0441823] mono [0.13165167] [0.13163612] b1 [0.17958567] b2 [0.02696834]
   fails []
   step2 live 97 ok True True min val 0.042178430655616495 min low 0.03290849112226329 argz 0.70445 mono 0.12785399448561388 0.11844490644426402 nfail 0 Tmin 0.0012589481392851986
('A', (0.6, 0.62), (0.7, 0.72)) (44, 'OK') 0.3
('A', (0.3, 0.32), (0.85, 0.87)) (300, 'OK') 0.8
('A', (0.1, 0.12), (0.9, 0.92)) (356, 'OK') 0.8
('A', (0, 0.02), (0.9, 0.92)) (330, 'OK') 1.2
('A', (0.3, 0.32), (0.98, 1.0)) (30208, 'OK') 3.8
('A', (0.1, 0.12), (0.98, 1.0)) (74968, 'LIMIT w=[0.000625 0.000625]  829 [0.10031 0.99031]') 5.5
('A', (0.5, 0.52), (0.98, 1.0)) (2382, 'OK') 1.8
('B', (0.5, 0.52), (0.98, 1.0)) (356, 'OK') 0.8
('B', (0.3, 0.32), (0.8, 0.82)) (12, 'OK') 0.2
('B', (0.05, 0.07), (0.6, 0.62)) (4, 'OK') 0.1
('P', (0, 0.1), (0, 1.0)) (26, 'OK') 0.3
('P', (0.3, 0.32), (0.4, 0.6)) (12, 'OK') 0.2
````

### TOOL CALL Bash  2026-12-28T07:28:33

````
command:
cd /WORK/PC-9011259; cat >> notes.md <<'E'
(07:45) Region K (work/coreK.py, costK.py) closes: chart A (sn,kappa), B (sqrt c,kappa), P (c=(rb)^2, 1-kappa=r^2(1-b^2)) incl. c=0,kappa=1. Use Gm=sqrt((d(1-eta))^2+Dh^2).
 Contact equation uses max(T,0) (same solutions at true contacts). Corner: chart Q sn=r b, 1-kappa=r^2(1-b^2)/2, r in [r0,.25]; below r0 by hand.
E
python3 - <<'E'
s=open('work/coreK.py').read()
s=s.replace("    return base(vs,chart)+(vs[1],)","    if chart=='Q':\n        r,b=vs[0],vs[1];sn=r*b;c=(1-sn.sq()).sqrt();return c,sn,sn.sq()/(1+c),c.sqrt(),1-r.sq()*(1-b.sq())*.5\n    return base(vs,chart)+(vs[1],)")
open('work/coreK.py','w').write(s)
s=open('work/costK.py').read()
s=s.replace("TH=np.linspace(.03,1.05,52)","TH=np.linspace(.2,1.3,45)")
s=s.replace("    elif chart=='A': sn","    elif chart=='Q': sn=ctr[0]*ctr[1];c=np.sqrt(1-sn*sn);ka=1-ctr[0]**2*(1-ctr[1]**2)/2\n    elif chart=='A': sn")
s=s.replace("for X1 in(0.,.2,.4,.6):","for X1 in(0.,.2,.4,.6,.75):").replace("        for th in TH:\n","        for th0 in TH:\n            th=th0*np.sqrt(1-(ka*c)**2)\n").replace("bt=np.where(u,th,bt)","bt=np.where(u,th,bt)")
a=s.index("    jobs=[")
s=s[:a]+'''    jobs=[('A',(.1,.12),(.9,.92)),('A',(0,.02),(.86,.88)),('A',(.3,.32),(.98,1.)),('A',(.2,.22),(.98,1.)),('B',(.5,.52),(.98,1.)),('P',(0,.1),(0,1.)),('Q',(.2,.25),(0.,1.)),('Q',(.1,.12),(0.,1.)),('Q',(.05,.06),(0,.5)),('Q',(.05,.06),(.5,1)),('Q',(.02,.024),(0,.5)),('Q',(.02,.024),(.5,1))]
    with Pool(12) as p:
        for r in p.imap(f,jobs):print(*r,flush=True)
'''
open('work/costK.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 70 python3 work/costK.py

description:
Test the scaled corner chart down to small radius
````

### TOOL RESULT  2026-12-28T07:28:40

````
('A', (0.1, 0.12), (0.9, 0.92)) (302, 'OK') 0.8
('A', (0, 0.02), (0.86, 0.88)) (220, 'OK') 0.8
('A', (0.3, 0.32), (0.98, 1.0)) (24378, 'OK') 3.1
('A', (0.2, 0.22), (0.98, 1.0)) (109214, 'LIMIT w=[0.000625 0.000625]  205 [0.20031 0.99781]') 6.8
('B', (0.5, 0.52), (0.98, 1.0)) (384, 'OK') 0.8
('P', (0, 0.1), (0, 1.0)) (24, 'OK') 0.3
('Q', (0.2, 0.25), (0.0, 1.0)) (85263, 'LIMIT w=[0.003125 0.0625  ]  230 [0.20156 0.03125]') 5.2
('Q', (0.1, 0.12), (0.0, 1.0)) (102917, 'LIMIT w=[0.00125 0.0625 ]  256 [0.10062 0.03125]') 5.7
('Q', (0.05, 0.06), (0, 0.5)) (61522, 'LIMIT w=[0.000625 0.03125 ]  256 [0.05031 0.01562]') 4.6
('Q', (0.05, 0.06), (0.5, 1)) (71948, 'LIMIT w=[0.000625 0.03125 ]  256 [0.05031 0.51562]') 5.0
('Q', (0.02, 0.024), (0, 0.5)) (69010, 'LIMIT w=[0.00025 0.03125]  256 [0.02012 0.01562]') 4.8
('Q', (0.02, 0.024), (0.5, 1)) (73684, 'LIMIT w=[0.00025 0.03125]  256 [0.02012 0.51562]') 5.0
````

## ASSISTANT  2026-12-28T07:28:51

The bottleneck is again the end of the contact range, where `D` behaves like a square root. A change of variable there (`w = 1/2 - v^2`) makes it Lipschitz, so I am adding that chart.

### TOOL CALL Bash  2026-12-28T07:28:55

````
command:
cd /WORK/PC-9011259; python3 - <<'E'
s=open('work/costK.py').read()
s=s.replace("id_=np.nonzero(ok)[0];zl=np.zeros(len(id_));zh=np.full(len(id_),.73);dep=0","i0=np.nonzero(ok)[0];e=np.ones(len(i0));id_=np.concatenate([i0]*3);zl=np.concatenate([0*e,0*e,.7071*e]);zh=np.concatenate([.5*e,.5*e,.73*e]);kd=np.concatenate([0*e,e,0*e]).astype(bool);dep=0")
s=s.replace("f,T,o=st2(B,vs[2],","f,T,o=st2(B,zvar(vs[2],kd),").replace("m,Tm,om=st2(Bm,vm[2],","m,Tm,om=st2(Bm,zvar(vm[2],kd),")
s=s.replace("i,zl,zh=id_[u],zl[u],zh[u];","i,zl,zh,kd=id_[u],zl[u],zh[u],kd[u];").replace("id_=np.concatenate([i,i]);zl,zh","id_=np.concatenate([i,i]);kd=np.concatenate([kd,kd]);zl,zh")
s=s.replace("def positive(",'''def zvar(v,kd):
    """contact variable: z itself, or z=sqrt(1/2-v^2) where kd is set"""
    a=(0.5-v.sq()).sqrt();return J(np.where(kd[None],a.l,v.l),np.where(kd[None],a.h,v.h))
def positive(''')
open('work/costK.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 70 python3 work/costK.py

description:
Add the endpoint chart and rerun the corner slabs
````

### TOOL RESULT  2026-12-28T07:29:01

````
('A', (0.1, 0.12), (0.9, 0.92)) (536, 'OK') 0.8
('A', (0, 0.02), (0.86, 0.88)) (626, 'OK') 0.7
('A', (0.3, 0.32), (0.98, 1.0)) (14684, 'OK') 2.4
('A', (0.2, 0.22), (0.98, 1.0)) (52940, 'OK') 4.3
('B', (0.5, 0.52), (0.98, 1.0)) (444, 'OK') 0.7
('P', (0, 0.1), (0, 1.0)) (26, 'OK') 0.3
('Q', (0.2, 0.25), (0.0, 1.0)) (97563, 'LIMIT w=[0.00625 0.125  ]  64 [0.20312 0.0625 ]') 5.1
('Q', (0.1, 0.12), (0.0, 1.0)) (113771, 'LIMIT w=[0.0025 0.125 ]  64 [0.10125 0.0625 ]') 5.8
('Q', (0.05, 0.06), (0, 0.5)) (81182, 'LIMIT w=[0.00125 0.0625 ]  64 [0.05062 0.03125]') 4.8
('Q', (0.05, 0.06), (0.5, 1)) (103452, 'LIMIT w=[0.00125 0.0625 ]  64 [0.05062 0.53125]') 5.7
('Q', (0.02, 0.024), (0, 0.5)) (96906, 'LIMIT w=[0.0005 0.0625]  64 [0.02025 0.03125]') 5.4
('Q', (0.02, 0.024), (0.5, 1)) (102934, 'LIMIT w=[0.0005 0.0625]  64 [0.02025 0.53125]') 5.6
````

## ASSISTANT  2026-12-28T07:29:04

Better, but the corner slabs still need too many boxes. I am checking which piece dominates there.

### TOOL CALL Bash  2026-12-28T07:29:13

````
command:
cd /WORK/PC-9011259; cat > work/dbgQ.py <<'E'
import sys;sys.path.insert(0,'work')
from costK import *
def show(ch,p,w,nz=64):
    ctr=np.array(p,float)[:,None];lo=ctr-np.array(w)[:,None]/2;hi=ctr+np.array(w)[:,None]/2;lo=np.maximum(lo,0);ctr=.5*(lo+hi)
    X1,th,bv=choose(ctr,ch);rad=[hi[i]-ctr[i] for i in range(2)];c,sn,ka=dparams(ctr,ch);k=np.sqrt(1-(ka*c)**2)
    vs=[J.var(lo[i],hi[i],i,2) for i in range(2)];vm=[J.var(ctr[i],ctr[i],i,0) for i in range(2)];B=baseK(vs,ch);Bm=baseK(vm,ch)
    co,si=cs(th,B[0]);com,sim=cs(th,Bm[0]);f=st1(B,X1,co,si);m=st1(Bm,X1,com,sim);F=comb(f[0],f[1],B[0],B[4]);M=comb(m[0],m[1],Bm[0],Bm[4]);sc=k*k
    print(ch,p,'k',k,'X1',X1,'th/k',th/k,'choose/k2',bv/sc,'| s1 val',M.lo/sc,'low',mvf(F,M,rad)/sc,'mono',m[2].lo/sc,mvf(f[2],m[2],rad)/sc,'infl',[float(max(abs(F.l[i+1][0]),abs(F.h[i+1][0]))*rad[i][0]/sc[0]) for i in range(2)])
    for kd in(0,1):
        zz=np.linspace(0,.5,nz+1);zl,zh=zz[:-1],zz[1:];n=nz;L=np.vstack([np.repeat(lo,n,1),zl]);H=np.vstack([np.repeat(hi,n,1),zh]);C=.5*(L+H);r3=[H[i]-C[i] for i in range(3)];q=np.full(n,bool(kd))
        vs=[J.var(L[i],H[i],i,3) for i in range(3)];vm=[J.var(C[i],C[i],i,0) for i in range(3)];B=baseK(vs,ch);Bm=baseK(vm,ch);t=np.repeat(th,n);x=np.repeat(X1,n);co,si=cs(t,B[0]);com,sim=cs(t,Bm[0])
        f,T,o=st2(B,zvar(vs[2],q),x,co,si,np.full(n,.05));m,Tm,om=st2(Bm,zvar(vm[2],q),x,com,sim,np.full(n,.02));F=comb(f[0],f[1],B[0],B[4]);M=comb(m[0],m[1],Bm[0],Bm[4]);Tu=mvfu(T,Tm,r3)
        a=mvf(F,M,r3)/sc;b=mvf(f[2],m[2],r3)/sc
        for q in (0,1,2,4,8,16,32,63): print('  kd',kd,'v%.3f'%C[2][q],'val %.3g low %.3g mono %.3g %.3g T %.3g/%.3g'%(M.lo[q]/sc[0],a[q],m[2].lo[q]/sc[0],b[q],Tm.lo[q],Tu[q]),'infl',['%.2g'%(max(abs(F.l[i+1][q]),abs(F.h[i+1][q]))*r3[i][q]/sc[0]) for i in range(3)])
show('Q',(.05,.5),(.0005,.01));show('Q',(.05,.05),(.0005,.01))
E
python3 work/dbgQ.py

description:
Break down the corner margins by contact piece
````

### TOOL RESULT  2026-12-28T07:29:13

````
Q (0.05, 0.5) k [0.04997949] X1 [0.6] th/k [0.975] choose/k2 [6.27971962] | s1 val [6.28364414] low [6.27171247] mono [7.24449036] [7.24313551] infl [0.00574469725801677, 0.006186974298728601]
  kd 0 v0.004 val 136 low 135 mono 153 152 T 0.954/0.955 infl ['0.072', '0.15', '0.25']
  kd 0 v0.012 val 136 low 135 mono 152 152 T 0.954/0.955 infl ['0.072', '0.15', '0.25']
  kd 0 v0.020 val 135 low 135 mono 152 151 T 0.953/0.954 infl ['0.072', '0.15', '0.25']
  kd 0 v0.035 val 135 low 134 mono 151 151 T 0.952/0.953 infl ['0.072', '0.15', '0.25']
  kd 0 v0.066 val 133 low 133 mono 150 149 T 0.946/0.948 infl ['0.072', '0.15', '0.27']
  kd 0 v0.129 val 131 low 130 mono 147 146 T 0.923/0.926 infl ['0.073', '0.15', '0.3']
  kd 0 v0.254 val 125 low 124 mono 139 139 T 0.834/0.838 infl ['0.072', '0.15', '0.4']
  kd 0 v0.496 val 103 low 101 mono 113 112 T 0.491/0.5 infl ['0.076', '0.15', '1.3']
  kd 1 v0.004 val 16.1 low 14.6 mono 15.8 14.5 T -0.000591/0.000345 infl ['0.14', '0.096', '3.4']
  kd 1 v0.012 val 16 low 9.93 mono 15.8 10.3 T -0.000347/0.000828 infl ['0.24', '0.17', '5.6']
  kd 1 v0.020 val 15.4 low 5.11 mono 15.2 5.22 T 0.000142/0.00151 infl ['0.48', '0.38', '11']
  kd 1 v0.035 val 10.4 low -inf mono 10.3 -1.25 T 0.00185/0.00369 infl ['inf', 'inf', 'inf']
  kd 1 v0.066 val -0.1 low -inf mono 0.0361 -2.54 T 0.00818/0.0116 infl ['inf', 'inf', 'inf']
  kd 1 v0.129 val 19.2 low -inf mono 20.2 -inf T 0.0324/inf infl ['inf', 'inf', 'inf']
  kd 1 v0.254 val 55.5 low -inf mono 59.1 -inf T 0.126/inf infl ['inf', 'inf', 'inf']
  kd 1 v0.496 val 102 low 99.9 mono 112 110 T 0.476/0.486 infl ['0.076', '0.15', '1.7']
Q (0.05, 0.05) k [0.04998429] X1 [0.75] th/k [0.425] choose/k2 [1.97258171] | s1 val [1.97503511] low [1.96894393] mono [2.46750834] [2.46716478] infl [0.004917989806220887, 0.0011731857664169724]
  kd 0 v0.004 val 95 low 94.7 mono 99.7 99.5 T 0.994/0.995 infl ['0.0084', '0.12', '0.17']
  kd 0 v0.012 val 94.9 low 94.6 mono 99.6 99.4 T 0.994/0.995 infl ['0.0084', '0.12', '0.18']
  kd 0 v0.020 val 94.8 low 94.4 mono 99.5 99.2 T 0.993/0.995 infl ['0.0085', '0.13', '0.18']
  kd 0 v0.035 val 94.5 low 94.2 mono 99.2 99 T 0.991/0.993 infl ['0.0085', '0.13', '0.18']
  kd 0 v0.066 val 94 low 93.7 mono 98.7 98.4 T 0.985/0.987 infl ['0.0086', '0.13', '0.19']
  kd 0 v0.129 val 92.9 low 92.5 mono 97.5 97.2 T 0.961/0.964 infl ['0.0089', '0.13', '0.21']
  kd 0 v0.254 val 90 low 89.5 mono 94.3 93.9 T 0.866/0.871 infl ['0.0093', '0.13', '0.29']
  kd 0 v0.496 val 78.9 low 77.7 mono 82.3 81.1 T 0.506/0.515 infl ['0.012', '0.16', '1']
  kd 1 v0.004 val 2.58 low 2.26 mono 3.05 2.74 T 1.97e-05/0.00104 infl ['0.17', '0.044', '3']
  kd 1 v0.012 val 2.95 low 2.05 mono 3.42 2.53 T 0.000264/0.00142 infl ['0.26', '0.11', '4.8']
  kd 1 v0.020 val 3.66 low 1.79 mono 4.13 2.27 T 0.000752/0.00205 infl ['0.34', '0.2', '7']
  kd 1 v0.035 val 5.93 low 1.15 mono 6.42 1.64 T 0.00246/0.00405 infl ['0.51', '0.48', '12']
  kd 1 v0.066 val 12.5 low -0.321 mono 13 0.141 T 0.0088/0.011 infl ['0.76', '1.3', '21']
  kd 1 v0.129 val 27.1 low 5.2 mono 28 6.87 T 0.0332/0.0368 infl ['0.52', '1.7', '20']
  kd 1 v0.254 val 51 low 47.5 mono 52.7 49.2 T 0.129/0.134 infl ['0.046', '0.26', '3.2']
  kd 1 v0.496 val 78.3 low 76.6 mono 81.6 80 T 0.49/0.501 infl ['0.012', '0.16', '1.5']
````

## ASSISTANT  2026-12-28T07:29:17

The interval part is fine. The step angle is being chosen from too coarse a sample near the end of the contact range, where the relevant scale is `v ~ k`. I am sampling on that scale.

### TOOL CALL Bash  2026-12-28T07:29:19

````
command:
cd /WORK/PC-9011259; python3 - <<'E'
s=open('work/costK.py').read()
s=s.replace("z=np.concatenate([np.linspace(0,.6,9),np.linspace(.62,.7071,16)])[:,None]","kk=np.sqrt(1-(ka*c)**2);z=np.concatenate([np.linspace(0,.6,7)[:,None]*np.ones(n),np.sqrt(np.maximum(.5-(kk*np.linspace(0,4,22)[:,None])**2,0))])")
open('work/costK.py','w').write(s)
E
grep -n "N=z\*\*2" work/costK.py
OMP_NUM_THREADS=1 timeout 70 python3 work/costK.py

description:
Sample the chooser on the right scale and rerun
````

### TOOL RESULT  2026-12-28T07:29:25

````
19:        N=z**2/(1-ka*X1);l=(1-ka)+c
('A', (0.1, 0.12), (0.9, 0.92)) (536, 'OK') 0.8
('A', (0, 0.02), (0.86, 0.88)) (638, 'OK') 0.7
('A', (0.3, 0.32), (0.98, 1.0)) (12772, 'OK') 2.3
('A', (0.2, 0.22), (0.98, 1.0)) (53782, 'OK') 4.3
('B', (0.5, 0.52), (0.98, 1.0)) (444, 'OK') 0.8
('P', (0, 0.1), (0, 1.0)) (26, 'OK') 0.3
('Q', (0.2, 0.25), (0.0, 1.0)) (97091, 'LIMIT w=[0.00625 0.125  ]  60 [0.20312 0.0625 ]') 5.1
('Q', (0.1, 0.12), (0.0, 1.0)) (111771, 'LIMIT w=[0.0025 0.125 ]  64 [0.10125 0.0625 ]') 5.6
('Q', (0.05, 0.06), (0, 0.5)) (71150, 'LIMIT w=[0.00125 0.0625 ]  64 [0.05062 0.03125]') 4.5
('Q', (0.05, 0.06), (0.5, 1)) (106380, 'LIMIT w=[0.00125 0.0625 ]  64 [0.05062 0.53125]') 5.8
('Q', (0.02, 0.024), (0, 0.5)) (96906, 'LIMIT w=[0.0005 0.0625]  64 [0.02025 0.03125]') 5.5
('Q', (0.02, 0.024), (0.5, 1)) (102934, 'LIMIT w=[0.0005 0.0625]  64 [0.02025 0.53125]') 5.8
````

## ASSISTANT  2026-12-28T07:29:30

The cost comes from subdividing the contact variable very deeply on base boxes that are simply too large. I am adding an early give-up rule, so such boxes are split first.

### TOOL CALL Bash  2026-12-28T07:29:32

````
command:
cd /WORK/PC-9011259; python3 - <<'E'
s=open('work/costK.py').read()
s=s.replace("            if dep==9: ok[i]=False;break\n","            if dep==11: ok[i]=False;break\n            cnt=np.bincount(i,minlength=n);bigb=cnt>CAP;ok[bigb]=False;u=~bigb[i];i,zl,zh,kd,mz=i[u],zl[u],zh[u],kd[u],mz[u]\n").replace("dep<9:","dep<11:")
s=s.replace("def cover(","CAP=14\ndef cover(")
s=s.replace("limit=6e4","limit=1.5e5")
s=s.replace("    with Pool","    if len(sys.argv)>1: CAP=int(sys.argv[1])\n    with Pool")
open('work/costK.py','w').write(s)
E
for C in 8 20; do echo CAP $C; OMP_NUM_THREADS=1 timeout 50 python3 work/costK.py $C; done

description:
Add the early give-up rule and compare two settings
````

### TOOL RESULT  2026-12-28T07:29:57

````
CAP 8
('A', (0.1, 0.12), (0.9, 0.92)) (724, 'OK') 1.1
('A', (0, 0.02), (0.86, 0.88)) (216, 'OK') 0.5
('A', (0.3, 0.32), (0.98, 1.0)) (154314, 'LIMIT w=[0. 0.]  14224 [0.3  0.98]') 12.0
('A', (0.2, 0.22), (0.98, 1.0)) (158644, 'LIMIT w=[1.e-06 1.e-06]  13024 [0.2  0.98]') 11.7
('B', (0.5, 0.52), (0.98, 1.0)) (250, 'OK') 0.5
('P', (0, 0.1), (0, 1.0)) (26, 'OK') 0.3
('Q', (0.2, 0.25), (0.0, 1.0)) (151609, 'LIMIT w=[3.0e-06 6.1e-05]  11540 [0.2     0.50003]') 11.5
('Q', (0.1, 0.12), (0.0, 1.0)) (159475, 'LIMIT w=[0.e+00 4.e-06]  16624 [0.1 0. ]') 13.6
('Q', (0.05, 0.06), (0, 0.5)) (158670, 'LIMIT w=[0.e+00 4.e-06]  15424 [0.05 0.  ]') 12.5
('Q', (0.05, 0.06), (0.5, 1)) (157102, 'LIMIT w=[0. 0.]  20224 [0.05 0.5 ]') 13.4
('Q', (0.02, 0.024), (0, 0.5)) (155540, 'LIMIT w=[0.e+00 8.e-06]  14224 [0.02 0.  ]') 12.0
('Q', (0.02, 0.024), (0.5, 1)) (157102, 'LIMIT w=[0. 0.]  20224 [0.02 0.5 ]') 13.5
CAP 20
('A', (0.1, 0.12), (0.9, 0.92)) (374, 'OK') 0.7
('A', (0, 0.02), (0.86, 0.88)) (278, 'OK') 0.6
('A', (0.3, 0.32), (0.98, 1.0)) (11802, 'OK') 2.3
('A', (0.2, 0.22), (0.98, 1.0)) (155654, 'LIMIT w=[0.000156 0.000156]  1956 [0.20008 0.99508]') 8.8
('B', (0.5, 0.52), (0.98, 1.0)) (332, 'OK') 0.6
('P', (0, 0.1), (0, 1.0)) (26, 'OK') 0.3
('Q', (0.2, 0.25), (0.0, 1.0)) (187047, 'LIMIT w=[0.000195 0.003906]  2922 [0.2001  0.75195]') 10.3
('Q', (0.1, 0.12), (0.0, 1.0)) (190033, 'LIMIT w=[7.800e-05 3.906e-03]  3955 [0.10004 0.50195]') 10.4
('Q', (0.05, 0.06), (0, 0.5)) (158794, 'LIMIT w=[7.800e-05 3.906e-03]  2940 [0.05004 0.25195]') 9.2
('Q', (0.05, 0.06), (0.5, 1)) (189482, 'LIMIT w=[3.900e-05 1.953e-03]  4624 [0.05002 0.50098]') 10.2
('Q', (0.02, 0.024), (0, 0.5)) (150604, 'LIMIT w=[3.100e-05 3.906e-03]  3296 [0.02002 0.25195]') 8.5
('Q', (0.02, 0.024), (0.5, 1)) (164410, 'LIMIT w=[1.600e-05 1.953e-03]  4624 [0.02001 0.50098]') 9.4
````

### TOOL CALL Bash  2026-12-28T07:31:21

````
command:
cd /WORK/PC-9011259; cat >> notes.md <<'E'
(07:55) Cancellation-free forms (needed near corner k->0), lam=1-kappa, a2=1-2w, w=N(1-kappa X):
 om=1-d=lam+kappa K, k^2=om(1+d). T=a2-K-(1-a2)kappa X sn^2/(1-kappa X)+2M'(1+g d X)-kdq(Sig-Q)(Sig+Q), M'=M DD, Sig-Q=-K N+(1+g)M'.
 1-eta=(1+X)/2*[1-(1-lam/(1-kX))(1-a2)(1-a3)], a3=1-Sig/N=K-g M'/N.
 delta=kappa eta-nu/K0=[Dh^2-(om-kappa eta K)(d(1-eta)+1-kappa eta)]/[(Gm+1-kappa eta)(1+c cm+kappa eta c K/g)], what=(1+cm)delta/g.
Rewriting everything into work/rig.py.
E
cat > work/rig.py <<'E'
from ia import *
from types import SimpleNamespace as NS
# ---------- charts ----------
def mkbase(vs,ch):
    a,b=vs[0],vs[1]
    if ch=='A': sn=a;lam=1-b;c=(1-sn.sq()).sqrt();sc=c.sqrt();K=sn.sq()/(1+c);sn2=sn.sq()
    elif ch=='B': sc=a;lam=1-b;c=sc.sq();sn2=(1-c)*(1+c);sn=sn2.sqrt();K=1-c
    elif ch=='P': sc=a*b;c=sc.sq();sn2=(1-c)*(1+c);sn=sn2.sqrt();K=1-c;lam=a.sq()*((1-b)*(1+b))
    elif ch=='Q': sn=a*b;sn2=sn.sq();c=(1-sn2).sqrt();sc=c.sqrt();K=sn2/(1+c);lam=a.sq()*((1-b)*(1+b))*.5
    ka=1-lam;d=ka*c;om=lam+ka*K;k2=om*(1+d)
    return NS(c=c,sn=sn,sn2=sn2,K=K,sc=sc,ka=ka,lam=lam,d=d,om=om,k2=k2,k=k2.sqrt())
def dbase(ctr,ch):
    a,b=ctr[0],ctr[1]
    if ch=='A': sn=a;lam=1-b;c=np.sqrt(1-sn*sn)
    elif ch=='B': c=a*a;sn=np.sqrt(1-c*c);lam=1-b
    elif ch=='P': c=(a*b)**2;sn=np.sqrt(1-c*c);lam=a*a*(1-b*b)
    else: sn=a*b;c=np.sqrt(1-sn*sn);lam=a*a*(1-b*b)/2
    return c,sn,1-lam,lam
# ---------- contact: given X and w=N(1-kappa X), a2=1-2w, find M ----------
def pre(b,X,w,a2):
    q=(1-X)*(1+X);iX=1/((1-X)+b.lam*X);N=w*iX;kdq=b.ka*b.d*q
    T0=a2-b.K-(1-a2)*(b.ka*X*b.sn2*iX)
    return NS(X=X,q=q,iX=iX,N=N,kdq=kdq,T0=T0,a2=a2,w=w,g=1-b.K*(kdq*N))
def phi(M,b,p):
    rho=p.kdq*M/(1+b.c);m2=(b.sn*rho).sq();C1,S1=cossinc(m2);C2,S2=cossinc(m2*.25)
    smr=C1+b.c*rho*S1;DDr=(C2+(b.c*rho*S2)*.5)*S2;DS=(b.c*C2-(b.sn2*rho*S2)*.5)*S2
    MD=M*DDr;df=(1+p.g)*MD-b.K*p.N;Sig=b.c*p.N+p.g*MD;su=2*Sig-df
    T=p.T0+2*MD*(1+p.g*b.d*p.X)-p.kdq*df*su;Tp=T.pos();D=(b.k2+p.kdq*Tp).sqrt()
    return (p.N*b.sn2*smr-Tp*b.sn/(D+b.k))/(1+DS),NS(smr=smr,DDr=DDr,MD=MD,Sig=Sig,T=T,D=D)
def _sub(ns,f): return NS(**{k:f(v) for k,v in ns.__dict__.items()})
def solve(b,p,pad,Mg):
    m=len(b.c.l)-1;M0=Mg;l=M0-pad;h=M0+pad;ok=np.zeros(len(M0),bool)
    v0=lambda z:J(z.l[:1],z.h[:1]);ext=lambda z:J(np.vstack([z.l,np.zeros_like(z.l[:1])]),np.vstack([z.h,np.zeros_like(z.l[:1])]))
    b0,p0=_sub(b,v0),_sub(p,v0);b1,p1=_sub(b0,ext),_sub(p0,ext)
    for it in range(4):
        mc=.5*(l+h);f0,_=phi(J(mc[None],mc[None]),b0,p0);f1,_=phi(J.var(l,h,0,1),b1,p1)
        den=J(dn(1-f1.h[1:]),up(1-f1.l[1:]));pos=den.l[0]>0
        nw=J(dn(f0.l-mc),up(f0.h-mc))/den+mc;nl,nh=nw.l[0],nw.h[0];ok|=pos&(nl>l)&(nh<h);fin=np.isfinite(nl)&np.isfinite(nh)
        l=np.where(ok,np.maximum(l,nl),np.where(fin,np.minimum(nl,mc-pad)-.2*pad,l-pad));h=np.where(ok,np.minimum(h,nh),np.where(fin,np.maximum(nh,mc+pad)+.2*pad,h+pad))
    l=np.where(ok,l,-np.inf);h=np.where(ok,h,np.inf)
    if m==0: M=J(l[None],h[None])
    else:
        f,_=phi(J.var(l,h,m,m+1),_sub(b,ext),_sub(p,ext));den=J(dn(1-f.h[-1:]),up(1-f.l[-1:]));ok=ok&(den.l[0]>0);iv=den.inv()
        gl,gh=imul(f.l[1:-1],f.h[1:-1],iv.l,iv.h);M=J(np.vstack([l[None],gl]),np.vstack([h[None],gh]))
    return M,ok
# ---------- two-step function ----------
def Jn(b,eta,eta1,Dh):
    """eta1=1-eta. test vertex x'=a, partner y^2=K(1-d+2 d eta), D'=K Dh. returns brackets b1,b2 (value lam b1+c b2), lam+c w, w"""
    e1=b.d*eta1;Gm=(e1.sq()+Dh.sq()).sqrt();ke=b.ka*eta;ke1=eta1+b.lam*eta;cs=1-b.K*ke
    KG=b.K*Gm;g=(KG+(KG.sq()+4*b.c*cs).sqrt())*.5;cm=cs/g
    dl=(Dh.sq()-(b.om-ke*b.K)*(e1+ke1))/((Gm+ke1)*(1+b.c*cm+ke*b.c*b.K/g))
    w=(1+cm)*dl/g;cw=b.c*w;Kw=b.K*w;ccw=b.c*cw/(1+b.c)
    A=((1-Kw*.25)/(1+ccw*.25)).sqrt()+((1-Kw*.5)/(1+ccw*.5)).sqrt()+((1-Kw*.75)/(1+ccw*.75)).sqrt()+((1-Kw)/(1+ccw)).sqrt()
    sm=b.sn*(1+ccw).sqrt();Q=(2*ke1-b.lam+cw)/(Dh+Gm*sm)
    return b.sn*((1+b.ka)/(b.k+b.sn)-Q),w*(A*.25-b.sn*Q),b.lam+cw,w
def st1(b,X1,si):
    o=b.c.const(1.0);eta=o*(.5*(1+X1));eta1=o*(.5*(1-X1))   # X1 is a multiple of 1/64: exact
    return Jn(b,eta,eta1,(1+b.d).sqrt()*(b.om+2*b.d*eta).sqrt()*si)
def st2(b,w,a2,X1,co,si,pad,Mg):
    X=b.c.const(X1);p=pre(b,X,w,a2);M,ok=solve(b,p,pad,Mg);_,f=phi(M,b,p)
    a1=b.lam*p.iX;a3=b.K-p.g*(f.MD*p.r) if hasattr(p,'r') else None
    # M'/N computed directly: M/N = [sn2 smr - Tp sn/((D+k) N)]/(1+DS) is not needed, use Sig form
    eta=(1-X)*.5+b.ka*p.q*f.Sig
    s3=b.K*p.N-p.g*f.MD                       # = N-Sig
    eta1=(1+X)*.5*(1-(1-a1)*(1-a2))+b.ka*p.q*s3
    ph=b.ka*p.q.sqrt()*f.smr*w.sqrt()*b.sc*((1+b.c)*(1+p.g)*p.iX).sqrt()
    return Jn(b,eta,eta1,((1+b.d)/(1+b.d*X)).sqrt()*(f.D*co-ph*si)),f.T,ok
def comb(b,r): return b.lam*r[0]+b.c*r[1]
def mvf(f,m,rad):
    s=m.l[0].copy()
    for i,r in enumerate(rad): s=dn(s-up(np.maximum(np.abs(f.l[i+1]),np.abs(f.h[i+1]))*r))
    return np.maximum(f.l[0],np.where(np.isnan(s),-np.inf,s))
def mvfu(f,m,rad): return -mvf(-f,-m,rad)
E
cat > work/covK.py <<'E'
import sys;sys.path.insert(0,'work')
from rig import *
import time
def dphi(M,c,sn,ka,lam,X,w):
    K=sn*sn/(1+c);d=ka*c;q=1-X*X;kdq=ka*d*q;N=w/((1-X)+lam*X);k2=(lam+ka*K)*(1+d);rho=kdq*M/(1+c);mu=sn*rho;S1=np.sinc(mu/np.pi);S2=np.sinc(mu/2/np.pi);C2=np.cos(mu/2)
    smr=np.cos(mu)+c*rho*S1;DD=(C2+c*rho*S2/2)*S2;DS=(c*C2-sn*sn*rho*S2/2)*S2;g=1-K*kdq*N;MD=M*DD;Sig=c*N+g*MD;Q=N-MD
    T=1-2*w-K-2*w*ka*X*sn*sn/((1-X)+lam*X)+2*MD*(1+g*d*X)-kdq*(Sig-Q)*(Sig+Q);Tp=np.maximum(T,0);D=np.sqrt(k2+kdq*Tp)
    return (N*sn*sn*smr-Tp*sn/(D+np.sqrt(k2)))/(1+DS),smr,Sig,T,D,g,N,MD
def guess(c,sn,ka,lam,X,w):
    c,sn,ka,lam,X,w=np.broadcast_arrays(c,sn,ka,lam,X,w);f=lambda M:M-dphi(M,c,sn,ka,lam,X,w)[0]
    M=.5*w/((1-X)+lam*X)*sn*sn/(1+c);lo=np.full(M.shape,-np.inf);hi=np.full(M.shape,np.inf)
    for _ in range(14):
        e=1e-7*(1+np.abs(M));v=f(M);lo=np.where(v<=0,M,lo);hi=np.where(v>=0,M,hi);new=M-v/((f(M+e)-v)/e)
        bad=~((new>=lo)&(new<=hi)&np.isfinite(new));mid=.5*(lo+hi);mid=np.where(np.isfinite(mid),mid,np.where(np.isfinite(hi),hi-1,lo+1));M=np.where(v==0,M,np.where(bad,mid,new))
    return M
def dJ(c,sn,ka,lam,eta,eta1,Dh):
    K=sn*sn/(1+c);d=ka*c;om=lam+ka*K;k=np.sqrt(om*(1+d));e1=d*eta1;G=np.sqrt(e1**2+Dh**2);ke=ka*eta;k1=eta1+lam*eta;cs=1-K*ke;g=(K*G+np.sqrt((K*G)**2+4*c*cs))/2;cm=cs/g
    w=(1+cm)/g*(Dh**2-(om-ke*K)*(e1+k1))/((G+k1)*(1+c*cm+ke*c*K/g));cw=c*w;A=sum(np.sqrt((1-j*K*w/4)/(1+j*c*cw/4/(1+c))) for j in(1,2,3,4))/4
    Q=(2*k1-lam+cw)/(Dh+G*sn*np.sqrt(1+c*cw/(1+c)));v=lam*sn*((1+ka)/(k+sn)-Q)+c*w*(A-sn*Q);return np.where(Dh>0,v,-9.),np.where(w>=0,1.,lam+cw)
THR=np.concatenate([np.linspace(.15,.75,31),np.linspace(.8,1.3,14)]);XS=(0.,.25,.5,.75)
def choose(ctr,ch):
    c,sn,ka,lam=dbase(ctr,ch);n=len(c);k=np.sqrt((lam+ka*sn*sn/(1+c))*(1+ka*c));bv=np.full(n,-9.);bx=np.zeros(n);bt=np.full(n,.5)
    w=np.concatenate([np.linspace(0,.35,5)[:,None]*np.ones(n),np.maximum(.5-(k*np.linspace(0,4,26)[:,None])**2,0)])
    for X1 in XS:
        M=guess(c,sn,ka,lam,X1,w);_,smr,Sig,T,D,g,N,MD=dphi(M,c,sn,ka,lam,X1,w);q=1-X1*X1;K=sn*sn/(1+c);d=ka*c
        ph=ka*np.sqrt(q)*smr*np.sqrt(w*c*(1+c)*(1+g)/((1-X1)+lam*X1));f=np.sqrt((1+d)/(1+d*X1));eta=(1-X1)/2+ka*q*Sig
        eta1=(1+X1)/2*(1-(1-lam/((1-X1)+lam*X1))*2*w)+ka*q*(K*N-g*MD)
        for t0 in THR:
            th=t0*k;a,ma=dJ(c,sn,ka,lam,(1+X1)/2,(1-X1)/2,np.sqrt((1+d)*(1+d*X1))*np.sin(th));v,mv=dJ(c,sn,ka,lam,eta,eta1,f*(D*np.cos(th)-ph*np.sin(th)))
            v=np.where(T<-1e-9,9.,np.where(mv<0,-9.,v)).min(0);v=np.where(ma<0,-9,np.minimum(a,v/1.5));v=np.where(np.isfinite(v),v,-9);u=v>bv;bx=np.where(u,X1,bx);bt=np.where(u,th,bt);bv=np.maximum(bv,v)
    return bx,bt,bv
def csb(th):
    z=J(np.maximum(dn(th*th/4),0)[None],up(th*th/4)[None]);c,s=cossinc(z);s=s*J((th/2)[None],(th/2)[None]);return c.sq()-s.sq(),2*(s*c)
def cs(t,like):
    c,s=csb(t);return like.const(c.l[0],c.h[0]),like.const(s.l[0],s.h[0])
def good(bf,bm,f,m,rad):
    pos=(mvf(comb(bf,f),comb(bm,m),rad)>0)|((mvf(f[0],m[0],rad)>0)&(mvf(f[1],m[1],rad)>0))
    return pos&((mvf(f[2],m[2],rad)>=0)|(mvf(f[3],m[3],rad)>=0))
def wv(v,kd):
    """w and 1-2w from the contact variable: w=v (kd=0) or w=1/2-v^2 (kd=1)"""
    s=v.sq();w1,a1=.5-s,2*s;a0=1-2*v;pk=lambda x,y:J(np.where(kd[None],y.l,x.l),np.where(kd[None],y.h,x.h));return pk(v,w1),pk(a0,a1)
WTOP=.54
def pieces(n):
    """initial contact pieces: w in [0,.25], v in dyadic pieces of [0,.5], w in [.5,WTOP]"""
    P=[(0.,.25,0),(.5,WTOP,0)]+[(0.,2.**-7,1)]+[(2.**-j,2.**(1-j),1) for j in range(2,8)]
    i=np.arange(n);return np.concatenate([i]*len(P)),np.concatenate([np.full(n,p[0]) for p in P]),np.concatenate([np.full(n,p[1]) for p in P]),np.concatenate([np.full(n,bool(p[2])) for p in P])
def cover(lo,hi,ch,limit=1e5,cap=40,skip=None,B=400,asp=(1.,1.)):
    stack=[(lo,hi)];tot=0;asp=np.array(asp)[:,None];nb=0
    while stack:
        lo,hi=stack.pop()
        if skip is not None:
            s=~skip(lo,hi);lo,hi=lo[:,s],hi[:,s]
        if lo.shape[1]>B: stack.append((lo[:,B:],hi[:,B:]));lo,hi=lo[:,:B],hi[:,:B]
        n=lo.shape[1]
        if n==0: continue
        nb+=n;ctr=.5*(lo+hi);X1,th,_=choose(ctr,ch);rad=[up(np.maximum(hi[i]-ctr[i],ctr[i]-lo[i])) for i in(0,1)]
        b=mkbase([J.var(lo[i],hi[i],i,2) for i in(0,1)],ch);bm=mkbase([J.var(ctr[i],ctr[i],i,0) for i in(0,1)],ch)
        ok=good(b,bm,st1(b,X1,cs(th,b.c)[1]),st1(bm,X1,cs(th,bm.c)[1]),rad);tot+=n;infl=np.zeros((2,n))
        i,zl,zh,kd=pieces(n);s=ok[i];i,zl,zh,kd=i[s],zl[s],zh[s],kd[s];dep=0
        while len(i):
            zc=.5*(zl+zh);r3=[r[i] for r in rad]+[up(np.maximum(zh-zc,zc-zl))];L=[lo[0,i],lo[1,i],zl];H=[hi[0,i],hi[1,i],zh];C=[ctr[0,i],ctr[1,i],zc]
            vs=[J.var(L[j],H[j],j,3) for j in range(3)];vm=[J.var(C[j],C[j],j,0) for j in range(3)];bb=mkbase(vs,ch);bc=mkbase(vm,ch);x,t=X1[i],th[i];tot+=len(i)
            dc=dbase(np.array(C),ch);wc=np.where(kd,.5-zc*zc,zc);Mg=guess(*dc,x,wc)
            f,T,o=st2(bb,*wv(vs[2],kd),x,*cs(t,bb.c),.01+np.maximum((hi-lo)[:,i].max(0),zh-zl),Mg);m,Tm,om=st2(bc,*wv(vm[2],kd),x,*cs(t,bc.c),np.full(len(i),.01),Mg)
            g=o&om&(good(bb,bc,f,m,r3)|(mvfu(T,Tm,r3)<0));u=~g;i,zl,zh,kd,mz=i[u],zl[u],zh[u],kd[u],zc[u];dep+=1
            if dep>=12: ok[i]=False;break
            big=np.bincount(i,minlength=n)>cap;ok[big]=False;u=~big[i];i,zl,zh,kd,mz=i[u],zl[u],zh[u],kd[u],mz[u]
            i=np.concatenate([i,i]);kd=np.concatenate([kd,kd]);zl,zh=np.concatenate([zl,mz]),np.concatenate([mz,zh])
        bad=np.nonzero(~ok)[0]
        if tot>limit: return tot,nb,'LIMIT left %d'%(len(bad)+sum(s[0].shape[1] for s in stack)),np.round((hi-lo)[:,bad[0]],6) if len(bad) else '',np.round(ctr[:,bad[0]],5) if len(bad) else ''
        if len(bad):
            l,h,mm=lo[:,bad],hi[:,bad],ctr[:,bad];w=(h-l)/asp;j=w.argmax(0);q=np.arange(len(bad));l2,h1=l.copy(),h.copy();h1[j,q]=mm[j,q];l2[j,q]=mm[j,q];stack.append((np.hstack([l,l2]),np.hstack([h1,h])))
    return tot,nb,'OK'
def f(j):
    ch,s,k=j[:3];t=time.time();r=cover(np.array([[s[0]],[k[0]]]),np.array([[s[1]],[k[1]]]),ch,asp=(s[0]+.03,1.) if ch=='Q' else (1,1.),cap=CAP);return j,r,round(time.time()-t,1)
CAP=int(sys.argv[1]) if len(sys.argv)>1 and __name__=="__main__" else 40
if __name__=="__main__":
    from multiprocessing import Pool
    jobs=[('A',(.1,.12),(.9,.92)),('A',(0,.02),(.86,.88)),('A',(.3,.32),(.98,1.)),('A',(.2,.22),(.98,1.)),('B',(.5,.52),(.98,1.)),('P',(0,.1),(0,1.)),('Q',(.2,.25),(0.,1.)),('Q',(.1,.12),(0.,1.)),('Q',(.05,.06),(0,.5)),('Q',(.05,.06),(.5,1)),('Q',(.02,.024),(0,.5)),('Q',(.02,.024),(.5,1))]
    with Pool(12) as p:
        for r in p.imap(f,jobs):print(*r,flush=True)
E
OMP_NUM_THREADS=1 timeout 60 python3 work/covK.py 40

description:
Rewrite the covering code with cancellation-free forms and test it
````

### TOOL RESULT  2026-12-28T07:32:21

````
Exit code 124
('A', (0.1, 0.12), (0.9, 0.92)) (32, 1, 'OK') 0.2
('A', (0, 0.02), (0.86, 0.88)) (180, 3, 'OK') 0.4
('A', (0.3, 0.32), (0.98, 1.0)) (1794, 15, 'OK') 1.7
('A', (0.2, 0.22), (0.98, 1.0)) (1140, 11, 'OK') 1.3
('B', (0.5, 0.52), (0.98, 1.0)) (668, 5, 'OK') 0.9
````

## ASSISTANT  2026-12-28T07:34:14

The rewritten forms close the slabs that failed before, with far fewer boxes. Chart P now stalls, so I'm checking P and Q separately.

### TOOL CALL Bash  2026-12-28T07:34:18

````
command:
cd /WORK/PC-9011259; date -u; mkdir -p work/log
cat > work/runs1.py <<'E'
import sys;sys.path.insert(0,'work')
from covK import *
ch=sys.argv[1];a=list(map(float,sys.argv[2:6]));cap=int(sys.argv[6]);lim=float(sys.argv[7])
t=time.time();r=cover(np.array([[a[0]],[a[2]]]),np.array([[a[1]],[a[3]]]),ch,asp=(a[0]+.03,1.) if ch=='Q' else (1,1.),cap=cap,limit=lim)
print(ch,a,cap,*r,round(time.time()-t,1),flush=True)
E
export OMP_NUM_THREADS=1
run(){ timeout 50 python3 work/runs1.py "$@" 2>&1 | tail -4 || true; }
run P .02 .1 0 .5 40 3e4 & run P .02 .1 .5 1 40 3e4 & run P 0 .02 0 1 40 3e4 & run P .3 .32 .4 .6 40 3e4 &
run Q .2 .25 0 .5 40 6e4 & run Q .2 .25 .5 1 40 6e4 & run Q .1 .12 0 .5 40 6e4 & run Q .1 .12 .5 1 40 6e4 &
run Q .05 .06 0 .5 40 6e4 & run Q .05 .06 .5 1 40 6e4 & run Q .02 .024 0 .5 40 6e4 & run Q .02 .024 .5 1 40 6e4 &
wait; date -u

description:
Test corner and near-singular chart slabs in parallel

timeout:
90000
````

### TOOL RESULT  2026-12-28T07:34:24

````
Mon Dec 28 07:34:18 UTC 2026
P [0.0, 0.02, 0.0, 1.0] 40 28 1 OK 0.2
P [0.02, 0.1, 0.0, 0.5] 40 32 1 OK 0.2
[1]   Done                    run P .02 .1 0 .5 40 3e4
[3]   Done                    run P 0 .02 0 1 40 3e4
P [0.3, 0.32, 0.4, 0.6] 40 66 1 OK 0.3
P [0.02, 0.1, 0.5, 1.0] 40 82 1 OK 0.3
[2]   Done                    run P .02 .1 .5 1 40 3e4
[4]   Done                    run P .3 .32 .4 .6 40 3e4
Q [0.2, 0.25, 0.0, 0.5] 40 2015 29 OK 1.1
[5]   Done                    run Q .2 .25 0 .5 40 6e4
Q [0.2, 0.25, 0.5, 1.0] 40 10099 99 OK 2.4
[6]   Done                    run Q .2 .25 .5 1 40 6e4
Q [0.1, 0.12, 0.0, 0.5] 40 7824 91 OK 2.7
[7]   Done                    run Q .1 .12 0 .5 40 6e4
Q [0.02, 0.024, 0.5, 1.0] 40 65362 511 LIMIT left 256 [0.0005   0.015625] [0.02025 0.50781] 4.4
Q [0.1, 0.12, 0.5, 1.0] 40 44112 441 OK 4.4
[8]   Done                    run Q .1 .12 .5 1 40 6e4
[12]+  Done                    run Q .02 .024 .5 1 40 6e4
Q [0.05, 0.06, 0.5, 1.0] 40 83724 511 LIMIT left 256 [0.00125  0.015625] [0.05062 0.50781] 5.6
Q [0.02, 0.024, 0.0, 0.5] 40 72066 481 LIMIT left 225 [0.0005   0.015625] [0.02025 0.25781] 5.7
Q [0.05, 0.06, 0.0, 0.5] 40 54802 541 OK 6.5
[9]   Done                    run Q .05 .06 0 .5 40 6e4
[10]-  Done                    run Q .05 .06 .5 1 40 6e4
[11]+  Done                    run Q .02 .024 0 .5 40 6e4
Mon Dec 28 07:34:24 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:35:46

````
command:
cd /WORK/PC-9011259
cat >> notes.md <<'E'
(07:36 clock) rig.py/covK.py: slabs that failed now close with 1-2k boxes (A(.2,.22)x(.98,1): 1140).
IDEA corner: scale out sigma. sn=sg*snh, lam=sg^2 lamh, K=sg^2 Kh, k=sg*kh, a2=1-2w=sg^2 a2h, M=sg^2 Mh, T=sg^2 Th, D=sg Dh, theta=r*tau.
 C1: sg=r, a2h=s in [-s0,16]. C2: sg=v=sqrt(a2) in [0,1], r=rho*v, rho in [0,1/4]. Region C={sn^2+2lam<=r1^2}. X1,tau depend on b only. Replaces the hand proof.
E
cat > work/scl.py <<'E'
from ia import *
from types import SimpleNamespace as NS
from rig import guess0 if False else None
E
cat > work/scl.py <<'E'
from ia import *
from types import SimpleNamespace as NS
import rig
def sbase(sg,rh,b):
    """r=sg*rh, sn=r b, lam=r^2(1-b^2)/2"""
    o=b.const(1.0);sg2=sg.sq();snh=rh*b;snh2=snh.sq();sn2=sg2*snh2;c=(1-sn2).sqrt();Kh=snh2/(1+c);lamh=rh.sq()*((1-b)*(1+b))*.5
    lam=sg2*lamh;K=sg2*Kh;ka=1-lam;d=ka*c;omh=lamh+ka*Kh;k2h=omh*(1+d)
    return NS(sg=sg,sg2=sg2,c=c,sc=c.sqrt(),snh=snh,snh2=snh2,sn2=sn2,Kh=Kh,K=K,lamh=lamh,lam=lam,ka=ka,d=d,omh=omh,k2h=k2h,kh=k2h.sqrt())
def pre(b,X,w,a2,a2h):
    q=(1-X)*(1+X);iX=1/((1-X)+b.lam*X);N=w*iX;kdq=b.ka*b.d*q;T0=a2h-b.Kh-(1-a2)*(b.ka*X*b.snh2*iX)
    return NS(X=X,q=q,iX=iX,N=N,kdq=kdq,T0=T0,a2=a2,w=w,g=1-b.K*(kdq*N))
def phi(M,b,p):
    rho=p.kdq*(b.sg2*M)/(1+b.c);m2=b.sn2*rho.sq();C1,S1=cossinc(m2);C2,S2=cossinc(m2*.25)
    smr=C1+b.c*rho*S1;DDr=(C2+(b.c*rho*S2)*.5)*S2;DS=(b.c*C2-(b.sn2*rho*S2)*.5)*S2
    MD=M*DDr;df=(1+p.g)*MD-b.Kh*p.N;Sig=b.c*p.N+p.g*(b.sg2*MD);su=2*Sig-b.sg2*df
    T=p.T0+2*MD*(1+p.g*b.d*p.X)-p.kdq*df*su;Tp=T.pos();D=(b.k2h+p.kdq*Tp).sqrt()
    return (p.N*b.snh2*smr-Tp*(b.snh/(D+b.kh)))/(1+DS),NS(smr=smr,MD=MD,Sig=Sig,T=T,D=D)
def Jn(b,eta,eta1,Dh):
    e1=b.d*eta1;Gm=(e1.sq()+b.sg2*Dh.sq()).sqrt();ke=b.ka*eta;ke1=eta1+b.lam*eta;cs=1-b.K*ke
    KG=b.K*Gm;g=(KG+(KG.sq()+4*b.c*cs).sqrt())*.5;cm=cs/g
    dl=(Dh.sq()-(b.omh-ke*b.Kh)*(e1+ke1))/((Gm+ke1)*(1+b.c*cm+ke*b.c*b.K/g))
    wh=(1+cm)*dl/g;w=b.sg2*wh;cw=b.c*w;Kw=b.K*w;ccw=b.c*cw/(1+b.c)
    A=((1-Kw*.25)/(1+ccw*.25)).sqrt()+((1-Kw*.5)/(1+ccw*.5)).sqrt()+((1-Kw*.75)/(1+ccw*.75)).sqrt()+((1-Kw)/(1+ccw)).sqrt()
    smh=b.snh*(1+ccw).sqrt();Q=(2*ke1-b.lam+cw)/(Dh+Gm*smh)
    return b.snh*((1+b.ka)/(b.kh+b.snh)-Q),wh*(A*.25-b.snh*Q),b.lamh+b.c*wh,wh,Dh
def sc(b,rh,tau):
    """cos and sin/sg of theta=r tau, tau an array of floats"""
    th=b.sg*rh*b.c.const(tau);c2,s2=cossinc((th*.5).sq());return c2.sq()-(th*.5*s2).sq(),rh*b.c.const(tau)*(s2*c2)
def st1(b,rh,X1,tau):
    o=b.c.const(1.0);X1=np.asarray(X1);_,si=sc(b,rh,tau);eta=b.c.const(.5*(1+X1));eta1=b.c.const(.5*(1-X1))
    return Jn(b,eta,eta1,(1+b.d).sqrt()*(b.sg2*b.omh+2*b.d*eta).sqrt()*si)
def st2(b,rh,a2h,X1,tau,pad,Mg):
    X=b.c.const(X1);a2=b.sg2*a2h;w=(1-a2)*.5;p=pre(b,X,w,a2,a2h);rig.phi,old=phi,rig.phi
    try: M,ok=rig.solve(b,p,pad,Mg)
    finally: rig.phi=old
    _,f=phi(M,b,p);co,si=sc(b,rh,tau);a1=b.lam*p.iX
    eta=(1-X)*.5+b.ka*p.q*f.Sig;s3=b.Kh*p.N-p.g*f.MD
    eta1=(1+X)*.5*(1-(1-a1)*(1-a2))+b.ka*p.q*(b.sg2*s3)
    ph=b.ka*p.q.sqrt()*f.smr*w.sqrt()*b.sc*((1+b.c)*(1+p.g)*p.iX).sqrt()
    return Jn(b,eta,eta1,((1+b.d)/(1+b.d*X)).sqrt()*(f.D*co-ph*si)),f.T,ok
def fguess(sg,rh,b,X,a2h):
    """float M/sg^2"""
    sg,rh,b,X,a2h=np.broadcast_arrays(sg,rh,b,X,a2h);r=sg*rh;sn2=(r*b)**2;c=np.sqrt(1-sn2);snh=rh*b;Kh=snh**2/(1+c);K=sg*sg*Kh;lh=rh*rh*(1-b*b)/2;lam=sg*sg*lh;ka=1-lam;d=ka*c;kh=np.sqrt((lh+ka*Kh)*(1+d));w=(1-sg*sg*a2h)/2;iX=1/((1-X)+lam*X);N=w*iX;kdq=ka*d*(1-X*X);g=1-K*kdq*N
    T0=a2h-Kh-2*w*ka*X*snh**2*iX
    def ph(M):
        rho=kdq*sg*sg*M/(1+c);mu=np.sqrt(sn2)*rho;S1=np.sinc(mu/np.pi);S2=np.sinc(mu/2/np.pi);C2=np.cos(mu/2);smr=np.cos(mu)+c*rho*S1;DD=(C2+c*rho*S2/2)*S2;DS=(c*C2-sn2*rho*S2/2)*S2
        MD=M*DD;df=(1+g)*MD-Kh*N;Sig=c*N+g*sg*sg*MD;T=np.maximum(T0+2*MD*(1+g*d*X)-kdq*df*(2*Sig-sg*sg*df),0);return (N*snh**2*smr-T*snh/(np.sqrt(kh**2+kdq*T)+kh))/(1+DS)
    f=lambda M:M-ph(M);M=np.zeros(sg.shape);lo=np.full(M.shape,-np.inf);hi=np.full(M.shape,np.inf)
    for _ in range(16):
        e=1e-7*(1+np.abs(M));v=f(M);lo=np.where(v<=0,M,lo);hi=np.where(v>=0,M,hi);new=M-v/((f(M+e)-v)/e);bad=~((new>=lo)&(new<=hi)&np.isfinite(new));mid=.5*(lo+hi);mid=np.where(np.isfinite(mid),mid,np.where(np.isfinite(hi),hi-1,lo+1));M=np.where(v==0,M,np.where(bad,mid,new))
    return M
E
cat > work/sclt.py <<'E'
import sys;sys.path.insert(0,'work')
from scl import *
# point values: consistency with rig and margins at tiny r
def val(sg,rh,b,X1,tau,a2h):
    n=len(sg);j=lambda x:J(np.array(x)[None],np.array(x)[None]);B=sbase(j(sg),j(rh),j(b));Mg=fguess(sg,rh,b,X1,a2h)
    f,T,ok=st2(B,j(rh),j(a2h),X1,tau,np.full(n,1e-3),Mg);g=st1(B,j(rh),X1,tau);v=lambda f:(B.lamh*f[0]+B.c*f[1]);return v(f).l[0],T.h[0],ok,v(g).l[0],f[2].l[0],f[4].l[0],B
S=np.concatenate([np.linspace(-3,16,150),16/np.linspace(1,.0005,60)**2])
for r in(1e-6,.05,.1,.25):
    for b in(0,.1,.3,.5,.7,.9,1.):
        best=(-9,)
        for X1 in(.25,.5,.75):
            for tau in np.linspace(.2,1.6,57):
                s=S[S*r*r<=1];sg=np.maximum(r,np.where(s>16,r*np.sqrt(np.abs(s)),r));n=len(s);rh=r/sg;a=np.where(s>16,1.,s)
                v,T,ok,g,m3,dd,B=val(sg,rh,np.full(n,b),np.full(n,X1),np.full(n,tau),a);use=~(T<0);vv=np.where((m3<0)|(dd<0)|~ok,-9,v)[use].min();m=min(vv,g[0]*r*r/r**2)
                if m>best[0]: best=(m,X1,tau,vv,g[0],s[use].min())
        print(r,b,*np.round(best,4))
E
OMP_NUM_THREADS=1 timeout 100 python3 work/sclt.py 2>&1 | tail -32

description:
Write the scaled corner formulas and check margins at small r

timeout:
110000
````

### TOOL RESULT  2026-12-28T07:37:27

````
Exit code 143
Terminated
````

## ASSISTANT  2026-12-28T07:37:30

The scan did about 4,800 small calls one after another. I'm splitting it over (r, X1) in parallel with a coarser angle grid.

### TOOL CALL Bash  2026-12-28T07:37:34

````
command:
cd /WORK/PC-9011259
python3 - <<'E'
s=open('work/sclt.py').read()
i=s.index("for r in(1e-6")
s=s[:i]+'''r=float(sys.argv[1]);X1=float(sys.argv[2])
for b in(0,.1,.3,.5,.7,.9,1.):
    best=(-9,);s=S[S*r*r<=1];sg=np.maximum(r,np.where(s>16,r*np.sqrt(np.abs(s)),r));n=len(s);rh=r/sg;a=np.where(s>16,1.,s);TA=np.linspace(.3,1.5,25);m=len(TA);R=lambda x:np.tile(x,m)
    v,T,ok,g,m3,dd,B=val(R(sg),R(rh),np.full(n*m,b),np.full(n*m,X1),np.repeat(TA,n),R(a))
    for i in range(m):
        z=slice(i*n,(i+1)*n);use=~(T[z]<0);vv=np.where((m3[z]<0)|(dd[z]<0)|~ok[z],-9,v[z]);u=vv[use].min();mm=min(u,g[z][0])
        if mm>best[0]: best=(mm,TA[i],u,g[z][0],s[use][vv[use].argmin()],s[use].min())
    print(r,X1,b,*np.round(best,4))
'''
open('work/sclt.py','w').write(s)
E
export OMP_NUM_THREADS=1
for r in 1e-6 .05 .1 .25; do for X in .25 .5 .75; do timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1 & done; done; wait
cat work/log/sclt_* | cut -c1-90

description:
Run the corner margin scan in parallel over radius and intermediate point

timeout:
60000
````

### TOOL RESULT  2026-12-28T07:37:35

````
[1]   Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[2]   Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[4]   Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[5]   Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[6]   Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[7]   Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[8]   Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[9]   Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[10]   Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[11]-  Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[12]+  Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
[3]+  Done                    timeout 50 python3 work/sclt.py $r $X > work/log/sclt_${r}_$X 2>&1
0.05 0.25 0 -9
0.05 0.25 0.1 0.6766 0.6 0.6766 0.6972 385.2673 0.0604
0.05 0.25 0.3 0.6575 0.6 0.6575 0.6827 385.2673 0.0604
0.05 0.25 0.5 0.6387 0.6 0.6387 0.6433 385.2673 0.1879
0.05 0.25 0.7 0.5789 0.6 0.6202 0.5789 385.2673 0.3154
0.05 0.25 0.9 0.4894 0.6 0.6021 0.4894 385.2673 0.443
0.05 0.25 1.0 0.4353 0.6 0.5931 0.4353 385.2673 0.443
0.05 0.5 0 -9
0.05 0.5 0.1 0.4654 0.4 0.4654 0.4824 385.2673 0.0604
0.05 0.5 0.3 0.449 0.4 0.449 0.514 385.2673 0.1879
0.05 0.5 0.5 0.4329 0.4 0.4329 0.5157 385.2673 0.1879
0.05 0.5 0.7 0.4171 0.4 0.4171 0.4875 385.2673 0.443
0.05 0.5 0.9 0.4017 0.4 0.4017 0.4292 385.2673 0.698
0.05 0.5 1.0 0.3934 0.45 0.3934 0.5546 385.2673 0.8255
0.05 0.75 0 -9
0.05 0.75 0.1 0.2391 0.3 0.2391 0.7838 385.2673 0.0604
0.05 0.75 0.3 0.227 0.3 0.227 0.8368 385.2673 0.1879
0.05 0.75 0.5 0.2153 0.3 0.2153 0.8549 385.2673 0.443
0.05 0.75 0.7 0.204 0.3 0.204 0.8382 385.2673 0.953
0.05 0.75 0.9 0.1929 0.3 0.1929 0.7864 385.2673 1.4631
0.05 0.75 1.0 0.1875 0.3 0.1875 0.7474 385.2673 1.8456
0.1 0.25 0 -9
0.1 0.25 0.1 0.5052 0.55 0.6568 0.5052 96.5536 0.0604
0.1 0.25 0.3 0.5071 0.55 0.6213 0.5071 96.5536 0.0604
0.1 0.25 0.5 0.5855 0.6 0.5855 0.6309 96.5536 0.1879
0.1 0.25 0.7 0.5523 0.6 0.5523 0.5675 96.5536 0.3154
0.1 0.25 0.9 0.4788 0.6 0.52 0.4788 96.5536 0.443
0.1 0.25 1.0 0.425 0.6 0.5043 0.425 96.5536 0.443
0.1 0.5 0 -9
0.1 0.5 0.1 0.45 0.4 0.45 0.4692 96.5536 0.0604
0.1 0.5 0.3 0.4199 0.4 0.4199 0.5014 96.5536 0.1879
0.1 0.5 0.5 0.3909 0.4 0.3909 0.5039 96.5536 0.1879
0.1 0.5 0.7 0.3631 0.4 0.3631 0.4765 96.5536 0.443
0.1 0.5 0.9 0.3362 0.4 0.3362 0.4189 96.5536 0.698
0.1 0.5 1.0 0.3231 0.4 0.3231 0.3787 96.5536 0.8255
0.1 0.75 0 -9
0.1 0.75 0.1 0.2292 0.3 0.2292 0.7409 96.5536 0.0604
0.1 0.75 0.3 0.2077 0.3 0.2077 0.7945 96.5536 0.1879
0.1 0.75 0.5 0.1874 0.3 0.1874 0.8137 96.5536 0.443
0.1 0.75 0.7 0.1682 0.3 0.1682 0.7984 96.5536 0.953
0.1 0.75 0.9 0.1499 0.3 0.1499 0.748 96.5536 1.4631
0.1 0.75 1.0 0.1411 0.3 0.1411 0.7096 96.5536 1.7181
0.25 0.25 0 -9
0.25 0.25 0.1 0.3019 0.5 0.4617 0.3019 0.0604 0.0604
0.25 0.25 0.3 0.3223 0.5 0.5162 0.3223 0.0604 0.0604
0.25 0.25 0.5 0.3714 0.55 0.3714 0.4332 0.1879 0.1879
0.25 0.25 0.7 0.3904 0.55 0.4766 0.3904 0.3154 0.3154
0.25 0.25 0.9 0.3208 0.55 0.5214 0.3208 0.443 0.443
0.25 0.25 1.0 0.2757 0.55 0.4572 0.2757 0.443 0.443
0.25 0.5 0 -9
0.25 0.5 0.1 0.3918 0.4 0.574 0.3918 0.0604 0.0604
0.25 0.5 0.3 0.4273 0.4 0.6108 0.4273 0.0604 0.0604
0.25 0.5 0.5 0.435 0.4 0.6981 0.435 0.1879 0.1879
0.25 0.5 0.7 0.5317 0.45 0.5317 0.5592 0.443 0.443
0.25 0.5 0.9 0.4905 0.45 0.4994 0.4905 0.5705 0.5705
0.25 0.5 1.0 0.444 0.45 0.5139 0.444 0.698 0.698
0.25 0.75 0 -9
0.25 0.75 0.1 0.5395 0.3 0.5493 0.5395 0.0604 0.0604
0.25 0.75 0.3 0.5969 0.3 0.6261 0.5969 0.1879 0.1879
0.25 0.75 0.5 0.6226 0.3 0.6832 0.6226 0.443 0.443
0.25 0.75 0.7 0.
[... 1245 more characters cut ...]
````

## ASSISTANT  2026-12-28T07:37:44

The scaled margins stay of order one as k→0. A single choice, X1=0.5 and τ=0.4, works for every b tested except b=0. Next I'm checking the b=0 failure and building the rigorous corner cover.

### TOOL CALL Bash  2026-12-28T07:37:58

````
command:
cd /WORK/PC-9011259
grep -n "def cossinc" -A14 work/ia.py
cat > work/covC.py <<'E'
import sys;sys.path.insert(0,'work')
from scl import *
import time
from rig import mvf,mvfu
X1,TAU,R1,S0,S1=.5,.4,.25,.5,16.
def bs(vs,ch):
    o=vs[0].const(1.0)
    if ch=='C1': return sbase(vs[0],o,vs[1]),o,vs[2]
    if ch=='C2': return sbase(vs[0],vs[1],vs[2]),vs[1],o
    if ch=='S1': return sbase(vs[0],o,vs[1]),o,None
    if ch=='FC': return sbase(vs[0],o,vs[1]),o,o*(-S0)
def ev(vs,ch,C,pad):
    B,rh,a=bs(vs,ch);n=vs[0].l.shape[1];t=np.full(n,TAU)
    if ch=='S1': r=st1(B,rh,np.full(n,X1),t);return B.lamh*r[0]+B.c*r[1],r,None,np.ones(n,bool)
    c0=C[0];Mg=fguess(c0,C[1] if ch=='C2' else 1.,C[2] if ch=='C2' else C[1],X1,1. if ch=='C2' else C[2] if ch=='C1' else -S0)
    r,T,ok=st2(B,rh,a,np.full(n,X1),t,pad,Mg);return B.lamh*r[0]+B.c*r[1],r,T,ok
def cover(lo,hi,ch,limit=1e6,B=4000):
    lo=np.array(lo,float).reshape(-1,1);hi=np.array(hi,float).reshape(-1,1);D=len(lo);tot=0;scale=(hi-lo)[:,0];mn=9;stack=[(lo,hi)]
    while stack:
        lo,hi=stack.pop()
        if lo.shape[1]>B: stack.append((lo[:,B:],hi[:,B:]));lo,hi=lo[:,:B],hi[:,:B]
        n=lo.shape[1];tot+=n;C=.5*(lo+hi);rad=[up(np.maximum(hi[i]-C[i],C[i]-lo[i])) for i in range(D)]
        pad=.02+(hi-lo).max(0)*(1 if ch!='C1' else .5)
        v,r,T,o=ev([J.var(lo[i],hi[i],i,D) for i in range(D)],ch,C,pad);vm,rm,Tm,om=ev([J.var(C[i],C[i],i,0) for i in range(D)],ch,C,np.full(n,.01))
        neg=np.zeros(n,bool) if T is None else mvfu(T,Tm,rad)<0
        if ch=='FC': g=neg
        else: g=neg|((mvf(v,vm,rad)>0)&((mvf(r[2],rm[2],rad)>=0)|(mvf(r[3],rm[3],rad)>=0))&(mvf(r[4],rm[4],rad)>0))
        g&=o&om;bad=~g
        if tot>limit: return tot,'LIMIT',np.round(C[:,bad][:,:3].T,4).tolist(),np.round((hi-lo)[:,bad][:,:3].T,5).tolist(),bad.sum()
        if bad.any():
            l,h,m=lo[:,bad],hi[:,bad],C[:,bad]
            # split by largest gradient*width
            G=np.maximum(np.abs(v.l[1:]),np.abs(v.h[1:]))[:,bad]*(h-l);wd=(h-l)/scale[:,None];G=np.where(np.isfinite(G),G,np.inf);allb=~np.isfinite(G).all(0);j=np.where(allb|(wd.max(0)>8*wd[G.argmax(0),np.arange(G.shape[1])]),wd.argmax(0),G.argmax(0))
            q=np.arange(len(j));l2,h1=l.copy(),h.copy();h1[j,q]=m[j,q];l2[j,q]=m[j,q];stack.append((np.hstack([l,l2]),np.hstack([h1,h])))
    return tot,'OK'
if __name__=="__main__":
    ch=sys.argv[1];a=list(map(float,sys.argv[2:]));t=time.time();D=len(a)//2;print(ch,a,*cover(a[0::2],a[1::2],ch),round(time.time()-t,1))
E
export OMP_NUM_THREADS=1
r(){ timeout 55 python3 work/covC.py "$@" 2>&1 | tail -3; }
(r S1 0 .25 0 1 & r FC 0 .25 0 1 & r C1 0 .25 0 .5 -.5 2 & r C1 0 .25 .5 1 -.5 2 & r C1 0 .25 0 .5 2 16 & r C1 0 .25 .5 1 2 16 & r C2 0 .5 0 .25 0 1 & r C2 .5 1 0 .25 0 1 & wait)
cat > work/b0.py <<'E'
import sys;sys.path.insert(0,'work')
from scl import *
j=lambda x:J(np.array([[x]]),np.array([[x]]))
B=sbase(j(.05),j(1.),j(0.));f,T,ok=st2(B,j(1.),j(1.),np.array([.5]),np.array([.4]),np.array([1e-3]),np.array([0.]));print(ok,T.l,T.h,[(x.l[0,0],x.h[0,0]) for x in f])
E
python3 work/b0.py

description:
Run the rigorous scaled corner covers in parallel

timeout:
70000
````

### TOOL RESULT  2026-12-28T07:38:46

````
78:def cossinc(z):
79-    """cos(sqrt z), sinc(sqrt z) with derivatives, 0<=z<=1.2 (checked)"""
80-    bad=~(z.h[0]<=1.2);zz=J(np.maximum(z.l[:1],0),z.h[:1])
81-    zp=zz.h[0]
82-    def ser(co,k):
83-        r=pw(zz,[fr(*c) for c in co],0);R=zp**k
84-        return r,R
85-    c,_=ser([(1,1),(-1,2),(1,24),(-1,720)],0);R=up(up(zp*zp)*up(zp*zp))
86-    cl,ch=c.l[0],up(c.h[0]+up(R/40320.))
87-    s,_=ser([(1,1),(-1,6),(1,120),(-1,5040)],0);sl,sh=s.l[0],up(s.h[0]+up(R/362880.))
88-    d,_=ser([(-1,6),(2,120),(-3,5040)],0);R3=up(up(zp*zp)*zp);dl,dh=d.l[0],up(d.h[0]+up(R3*(4.0001/362880.)))
89-    for a in(cl,sl,dl): a[bad]=-np.inf
90-    for a in(ch,sh,dh): a[bad]=np.inf
91-    return z.chain(cl,ch,-.5*sh,-.5*sl),z.chain(sl,sh,dl,dh)
S1 [0.0, 0.25, 0.0, 1.0] 11 OK 0.0
FC [0.0, 0.25, 0.0, 1.0] 33 OK 0.2
C2 [0.0, 0.5, 0.0, 0.25, 0.0, 1.0] 1002599 LIMIT [[0.0, 0.0, 0.0], [0.25, 0.0, 0.0], [0.0, 0.125, 0.0]] [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]] 4000 47.0
C2 [0.5, 1.0, 0.0, 0.25, 0.0, 1.0] 1003065 LIMIT [[0.5, 0.0, 0.0], [0.75, 0.0, 0.0], [0.5, 0.0, 0.5]] [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]] 4000 47.1
C1 [0.0, 0.25, 0.0, 0.5, 2.0, 16.0] 1003021 LIMIT [[0.0, 0.0, 2.0], [0.0, 0.25, 2.0], [0.0, 0.0, 9.0]] [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]] 4000 47.5
C1 [0.0, 0.25, 0.0, 0.5, -0.5, 2.0] 1001031 LIMIT [[0.0, 0.0, 0.75], [0.0, 0.25, 0.75], [0.0, 0.125, 0.75]] [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]] 4000 47.7
C1 [0.0, 0.25, 0.5, 1.0, -0.5, 2.0] 1000883 LIMIT [[0.0, 0.5, 0.75], [0.0, 0.75, 0.75], [0.0, 0.625, 0.75]] [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]] 4000 47.7
C1 [0.0, 0.25, 0.5, 1.0, 2.0, 16.0] 1000043 LIMIT [[0.0, 0.5, 2.0], [0.0, 0.75, 2.0], [0.0, 0.5, 9.0]] [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]] 4000 47.9
[ True] [[1.]] [[1.]] [(np.float64(-2.9439815737976283e-300), np.float64(2.9439815737976283e-300)), (np.float64(12.591287592130838), np.float64(12.591287592133266)), (np.float64(13.153278404157959), np.float64(13.15327840416035)), (np.float64(12.653278404157975), np.float64(12.65327840416034)), (np.float64(0.7286038716988206), np.float64(0.7286038716988525))]
````

## ASSISTANT  2026-12-28T07:38:54

The covers refine down to σ=0 or ρ=0. One cause is a square root at ρ=0, where k factors as ρ·k̂. I'm evaluating single points to find the other.

### TOOL CALL Bash  2026-12-28T07:38:59

````
command:
cd /WORK/PC-9011259
python3 - <<'E'
s=open('work/scl.py').read()
s=s.replace("omh=lamh+ka*Kh;k2h=omh*(1+d)","om1=((1-b)*(1+b))*.5+ka*b.sq()/(1+c);kh1=(om1*(1+d)).sqrt();omh=rh.sq()*om1;k2h=omh*(1+d)")
s=s.replace("k2h=k2h,kh=k2h.sqrt())","k2h=k2h,kh=rh*kh1,fr=b*(1+ka)/(kh1+b))")
s=s.replace("return b.snh*((1+b.ka)/(b.kh+b.snh)-Q),","return b.fr-b.snh*Q,")
open('work/scl.py','w').write(s)
E
cat > work/b1.py <<'E'
import sys;sys.path.insert(0,'work')
from covC import *
for r in(0,1e-3,.01,.05,.2):
  for s in(.75,2.,9.):
    if r*r*s>1: continue
    C=np.array([[r],[.5],[s]]);v,rr,T,o=ev([J.var(C[i],C[i],i,3) for i in range(3)],'C1',C,np.full(1,.01));print('C1',r,s,o,v.l[:,0].round(3),v.h[:,0].round(3),rr[2].l[0],rr[4].l[0],T.l[0])
for v0 in(0,.5,1.):
  for rh in(0,.1):
    C=np.array([[v0],[rh],[.5]]);v,rr,T,o=ev([J.var(C[i],C[i],i,3) for i in range(3)],'C2',C,np.full(1,.01));print('C2',v0,rh,o,v.l[:,0].round(3),v.h[:,0].round(3),rr[2].l[0],rr[4].l[0],T.l[0])
E
python3 work/b1.py

description:
Factor out rho and evaluate jets at single points
````

### TOOL RESULT  2026-12-28T07:38:59

````
C1 0 0.75 [ True] [-inf -inf -inf -inf] [inf inf inf inf] [-inf] [0.57689264] [0.5625]
C1 0 2.0 [ True] [-inf -inf -inf -inf] [inf inf inf inf] [-inf] [0.97364972] [1.8125]
C1 0 9.0 [ True] [-inf -inf -inf -inf] [inf inf inf inf] [-inf] [2.38525248] [8.8125]
C1 0.001 0.75 [ True] [ 5.7525600e+02 -5.7689059e+05 -2.7153200e+02  3.6206200e+02] [ 5.7525600e+02 -5.7689059e+05 -2.7153200e+02  3.6206200e+02] [575.72114694] [0.57689306] [0.56250013]
C1 0.001 2.0 [ True] [ 9.70697000e+02 -9.73645799e+05 -2.11204000e+02  2.80868000e+02] [ 9.70697000e+02 -9.73645799e+05 -2.11204000e+02  2.80868000e+02] [971.45607356] [0.9736501] [1.81249912]
C1 0.001 9.0 [ True] [ 2.3753140e+03 -2.3852324e+06 -1.1957300e+02  1.5599700e+02] [ 2.3753140e+03 -2.3852324e+06 -1.1957300e+02  1.5599700e+02] [2377.51322095] [2.38525274] [8.81248469]
C1 0.01 0.75 [ True] [   56.071 -5766.88    -26.417    35.251] [   56.071 -5766.88    -26.417    35.251] [56.53240793] [0.57693486] [0.56251302]
C1 0.01 2.0 [ True] [   94.448 -9732.583   -20.92     27.169] [   94.448 -9732.583   -20.92     27.169] [95.19723913] [0.97368763] [1.81241159]
C1 0.01 9.0 [ True] [ 2.2876600e+02 -2.3832775e+04 -1.3620000e+01  1.4746000e+01] [ 2.2876600e+02 -2.3832775e+04 -1.3620000e+01  1.4746000e+01] [230.902545] [2.38527926] [8.81096932]
C1 0.05 0.75 [ True] [  10.001 -228.736   -4.645    6.253] [  10.001 -228.736   -4.645    6.253] [10.4474864] [0.57794525] [0.56282147]
C1 0.05 2.0 [ True] [  16.711 -385.619   -4.014    4.682] [  16.711 -385.619   -4.014    4.682] [17.42350745] [0.97459605] [1.81028808]
C1 0.05 9.0 [ True] [  38.707 -935.789   -4.231    2.292] [  38.707 -935.789   -4.231    2.292] [40.6100003] [2.38596905] [8.77433185]
C1 0.2 0.75 [ True] [  1.63  -12.728  -0.655   0.989] [  1.63  -12.728  -0.655   0.989] [2.03974417] [0.5929966] [0.56671191]
C1 0.2 2.0 [ True] [  2.639 -21.151  -0.918   0.668] [  2.639 -21.151  -0.918   0.668] [3.25888266] [0.98850508] [1.7767887]
C1 0.2 9.0 [ True] [  5.283 -46.313  -2.56    0.231] [  5.283 -46.313  -2.56    0.231] [6.71115367] [2.41082279] [8.22610469]
C2 0 0 [ True] [-inf -inf -inf -inf] [inf inf inf inf] [-inf] [1.] [1.]
C2 0 0.1 [ True] [-inf -inf -inf -inf] [inf inf inf inf] [-inf] [0.92571285] [0.998125]
C2 0.5 0 [ True] [ 1.317 -3.642 -1.985 -0.   ] [ 1.317 -3.642 -1.985  0.   ] [1.38600094] [1.] [1.]
C2 0.5 0.1 [ True] [ 1.133 -3.314 -1.706 -0.136] [ 1.133 -3.314 -1.706 -0.136] [1.23390991] [0.92598488] [0.97940609]
C2 1.0 0 [ True] [0.466  -inf  -inf  -inf] [0.466   inf   inf   inf] [0.5] [1.] [1.]
C2 1.0 0.1 [ True] [0.388  -inf  -inf  -inf] [0.388   inf   inf   inf] [0.46395748] [0.96329292] [0.92497837]
````

## ASSISTANT  2026-12-28T07:39:09

As σ→0 the second-step partner tends to the maximum, so the value grows like 1/σ. It is positive but badly scaled. I'm factoring that out too and adding a chart for w near 0.

### TOOL CALL Bash  2026-12-28T07:39:20

````
command:
cd /WORK/PC-9011259
python3 - <<'E'
s=open('work/scl.py').read()
s=s.replace("def sc(b,rh,tau):",'''def Jn2(b,eta,e1h,Dh):
    """second step: 1-eta=sg^2 e1h. value multiplied by one more factor sg"""
    sg,sg2=b.sg,b.sg2;de=b.d*e1h;k1=e1h+b.lamh*eta;Gh=((sg*de).sq()+Dh.sq()).sqrt();ke=b.ka*eta;cs=1-b.K*ke
    KG=b.K*(sg*Gh);g=(KG+(KG.sq()+4*b.c*cs).sqrt())*.5;cm=cs/g
    dl=(Dh.sq()-sg2*((b.omh-ke*b.Kh)*(de+k1)))/((Gh+sg*k1)*(1+b.c*cm+ke*b.c*b.K/g))
    w1=(1+cm)*dl/g;cw=b.c*(sg*w1);Kw=b.K*(sg*w1);ccw=b.c*cw/(1+b.c)
    A=((1-Kw*.25)/(1+ccw*.25)).sqrt()+((1-Kw*.5)/(1+ccw*.5)).sqrt()+((1-Kw*.75)/(1+ccw*.75)).sqrt()+((1-Kw)/(1+ccw)).sqrt()
    smh=b.snh*(1+ccw).sqrt();Q=(sg2*(2*k1-b.lamh)+sg*(b.c*w1))/(Dh+sg*(Gh*smh))
    return b.fr-b.snh*Q,w1*(A*.25-b.snh*Q),sg*b.lamh+b.c*w1,w1,Dh
def sc(b,rh,tau):''')
s=s.replace("def st2(b,rh,a2h,X1,tau,pad,Mg):","def st2(b,rh,a2h,X1,tau,pad,Mg,sw=None):")
i=s.index("    eta1=(1+X)*.5*(1-(1-a1)");j=s.index("def fguess")
s=s[:i]+'''    a1h=b.lamh*p.iX;e1h=(1+X)*.5*(a1h+a2h-b.sg2*(a1h*a2h))+b.ka*p.q*s3
    ph=b.ka*p.q.sqrt()*f.smr*(w.sqrt() if sw is None else sw)*b.sc*((1+b.c)*(1+p.g)*p.iX).sqrt()
    return Jn2(b,eta,e1h,((1+b.d)/(1+b.d*X)).sqrt()*(f.D*co-ph*si)),f.T,ok
'''+s[j:]
open('work/scl.py','w').write(s)
s=open('work/covC.py').read()
s=s.replace("    if ch=='C2': return sbase(vs[0],vs[1],vs[2]),vs[1],o\n","    if ch=='C2': return sbase(vs[0],vs[1],vs[2]),vs[1],o\n    if ch=='C3': return sbase(((1-vs[0])*(1+vs[0])).sqrt(),vs[1],vs[2]),vs[1],o\n")
s=s.replace("""    c0=C[0];Mg=fguess(c0,C[1] if ch=='C2' else 1.,C[2] if ch=='C2' else C[1],X1,1. if ch=='C2' else C[2] if ch=='C1' else -S0)
    r,T,ok=st2(B,rh,a,np.full(n,X1),t,pad,Mg);return B.lamh*r[0]+B.c*r[1],r,T,ok""","""    two=ch in('C2','C3');c0=np.sqrt(1-C[0]**2) if ch=='C3' else C[0];Mg=fguess(c0,C[1] if two else 1.,C[2] if two else C[1],X1,1. if two else C[2] if ch=='C1' else -S0)
    r,T,ok=st2(B,rh,a,np.full(n,X1),t,pad,Mg,sw=vs[0]*(o*.5).sqrt() if ch=='C3' else None);return B.sg*(B.lamh*r[0])+B.c*r[1],r,T,ok""")
open('work/covC.py','w').write(s)
E
python3 work/b1.py | cut -c1-150 | awk 'NR%2==1'
export OMP_NUM_THREADS=1
r(){ timeout 40 python3 work/covC.py "$@" 2>&1 | tail -3; }
(r S1 0 .25 0 1 & r FC 0 .25 0 1 & r C1 0 .25 0 .5 -.5 2 & r C1 0 .25 .5 1 -.5 2 & r C1 0 .25 0 .5 2 16 & r C1 0 .25 .5 1 2 16 & r C2 0 .4 0 .25 0 1 & r C2 .4 .75 0 .25 0 1 & r C3 0 .7 0 .25 0 1 & wait)

description:
Rescale the second step and rerun the corner covers

timeout:
70000
````

### TOOL RESULT  2026-12-28T07:39:22

````
C1 0 0.75 [ True] [ 0.577 -1.639 -0.272  0.363] [ 0.577 -1.639 -0.272  0.363] [0.57689264] [0.57689264] [0.5625]
C1 0 9.0 [ True] [ 2.385 -9.959 -0.118  0.157] [ 2.385 -9.959 -0.118  0.157] [2.38525248] [2.38525248] [8.8125]
C1 0.001 2.0 [ True] [ 0.971 -2.949 -0.211  0.281] [ 0.971 -2.949 -0.211  0.281] [0.97145607] [0.9736501] [1.81249912]
C1 0.01 0.75 [ True] [ 0.561 -1.598 -0.264  0.353] [ 0.561 -1.598 -0.264  0.353] [0.56532408] [0.57693486] [0.56251302]
C1 0.01 9.0 [ True] [ 2.288 -9.562 -0.136  0.147] [ 2.288 -9.562 -0.136  0.147] [2.30902545] [2.38527926] [8.81096932]
C1 0.05 2.0 [ True] [ 0.836 -2.57  -0.201  0.234] [ 0.836 -2.57  -0.201  0.234] [0.87117537] [0.97459605] [1.81028808]
C1 0.2 0.75 [ True] [ 0.326 -0.916 -0.131  0.198] [ 0.326 -0.916 -0.131  0.198] [0.40794883] [0.5929966] [0.56671191]
C1 0.2 9.0 [ True] [ 1.057 -3.98  -0.512  0.046] [ 1.057 -3.98  -0.512  0.046] [1.34223073] [2.41082279] [8.22610469]
C2 0 0.1 [ True] [ 0.926 -0.956 -0.686 -0.004] [ 0.926 -0.956 -0.686 -0.004] [0.92571285] [0.92571285] [0.998125]
C2 0.5 0.1 [ True] [ 0.567 -0.524 -0.853 -0.068] [ 0.567 -0.524 -0.853 -0.068] [0.61695496] [0.92598488] [0.97940609]
C2 1.0 0.1 [ True] [0.388  -inf  -inf  -inf] [0.388   inf   inf   inf] [0.46395748] [0.96329292] [0.92497837]
    r,T,ok=st2(B,rh,a,np.full(n,X1),t,pad,Mg,sw=vs[0]*(o*.5).sqrt() if ch=='C3' else None);return B.sg*(B.lamh*r[0])+B.c*r[1],r,T,ok
                                                       ^
NameError: name 'o' is not defined. Did you mean: 'ok'?
S1 [0.0, 0.25, 0.0, 1.0] 15 OK 0.0
FC [0.0, 0.25, 0.0, 1.0] 29 OK 0.2
C1 [0.0, 0.25, 0.0, 0.5, -0.5, 2.0] 193 OK 0.4
C2 [0.0, 0.4, 0.0, 0.25, 0.0, 1.0] 727 OK 0.4
C1 [0.0, 0.25, 0.0, 0.5, 2.0, 16.0] 213 OK 0.5
C2 [0.4, 0.75, 0.0, 0.25, 0.0, 1.0] 1079 OK 0.6
C1 [0.0, 0.25, 0.5, 1.0, -0.5, 2.0] 897 OK 0.6
C1 [0.0, 0.25, 0.5, 1.0, 2.0, 16.0] 1123 OK 0.6
````

### TOOL CALL Bash  2026-12-28T07:39:41

````
command:
cd /WORK/PC-9011259
cat >> notes.md <<'E'
(~07:45) REGION C CLOSED numerically: work/scl.py + covC.py, X1=.5, theta=.4 r, r1=.25, s0=.5, s in[-.5,16], C2 v in[0,.75],rho in[0,.25], C3 t in [0,.7] w=t^2/2.
 second step has 1-eta=O(sg^2), Gm=O(sg) so value is multiplied by sg once more (Jn2). total ~4000 boxes, < 5 s.
E
python3 - <<'E'
s=open('work/covC.py').read()
s=s.replace("sw=vs[0]*(o*.5).sqrt()","sw=vs[0]*(vs[0].const(.5)).sqrt()");open('work/covC.py','w').write(s)
s=open('work/rig.py').read()
s=s.replace("w*(A*.25-b.sn*Q),b.lam+cw,w\ndef st1","w*(A*.25-b.sn*Q),b.lam+cw,w,Dh\ndef st1");open('work/rig.py','w').write(s)
s=open('work/covK.py').read()
s=s.replace("return pos&((mvf(f[2],m[2],rad)>=0)|(mvf(f[3],m[3],rad)>=0))","return pos&((mvf(f[2],m[2],rad)>=0)|(mvf(f[3],m[3],rad)>=0))&(mvf(f[4],m[4],rad)>0)")
s=s.replace("ok=good(b,bm,st1(b,X1,cs(th,b.c)[1]),st1(bm,X1,cs(th,bm.c)[1]),rad);","ok=good(b,bm,st1(b,X1,cs(th,b.c)[1]),st1(bm,X1,cs(th,bm.c)[1]),rad)&face(b,bm,X1,ctr,ch,hi-lo,rad);")
s=s.replace("def cover(",'''def face(b,bm,X1,ctr,ch,wd,rad):
    """T<0 at w=WTOP: every contact with T>=0 has w<WTOP"""
    n=len(X1);w=np.full(n,WTOP);Mg=guess(*dbase(ctr,ch),X1,w);r=[]
    for B,pad in((b,.01+wd.max(0)),(bm,np.full(n,.01))):
        W=B.c.const(WTOP);p=pre(B,B.c.const(X1),W,1-2*W);M,o=solve(B,p,pad,Mg);r.append((phi(M,B,p)[1].T,o))
    return r[0][1]&r[1][1]&(mvfu(r[0][0],r[1][0],rad)<0)
def cover(''',1)
i=s.index('CAP=int(');s=s[:i]+'''CAP=40
if __name__=="__main__":
    ch=sys.argv[1];a=list(map(float,sys.argv[2:6]));t=time.time();CAP=int(sys.argv[6]) if len(sys.argv)>6 else 40;lim=float(sys.argv[7]) if len(sys.argv)>7 else 3e5
    r=cover(np.array([[a[0]],[a[2]]]),np.array([[a[1]],[a[3]]]),ch,cap=CAP,limit=lim);print(ch,a,CAP,*r,round(time.time()-t,1),flush=True)
'''
open('work/covK.py','w').write(s)
E
export OMP_NUM_THREADS=1
timeout 40 python3 work/covC.py C3 0 .7 0 .25 0 1 2>&1 | tail -2
cat > work/jobs.txt <<'E'
A 0 .05 .6 .64
A 0 .05 .7 .74
A 0 .05 .8 .84
A .2 .25 .6 .64
A .2 .25 .7 .74
A .2 .25 .8 .84
A .4 .45 .5 .54
A .4 .45 .6 .64
A .4 .45 .7 .74
A .6 .65 .4 .44
A .6 .65 .5 .54
A .6 .65 .6 .64
A .8 .82 .3 .34
A .8 .82 .4 .44
A .8 .82 .5 .54
B .5 .55 .3 .34
B .5 .55 .4 .44
B .5 .55 .5 .54
B .2 .25 .2 .24
B .2 .25 .3 .34
B .2 .25 .4 .44
B .02 .05 .1 .14
B .02 .05 .2 .24
B .02 .05 .3 .34
E
xargs -a work/jobs.txt -P 12 -L 1 sh -c 'timeout 50 python3 work/covK.py $0 $1 $2 $3 $4 40 1e5 2>&1 | tail -1' | sort

description:
Add missing checks and map the lower limit of region K

timeout:
110000
````

### TOOL RESULT  2026-12-28T07:40:45

````
C3 [0.0, 0.7, 0.0, 0.25, 0.0, 1.0] 2219 OK 0.7
A [0.0, 0.05, 0.8, 0.84] 40 1392 33 OK 1.9
A [0.2, 0.25, 0.6, 0.64] 40 104519 4911 LIMIT left 4512 [4.9e-05 7.8e-05] [0.20002 0.60004] 11.8
A [0.2, 0.25, 0.7, 0.74] 40 213 7 OK 0.5
A [0.2, 0.25, 0.8, 0.84] 40 618 7 OK 0.8
A [0.4, 0.45, 0.5, 0.54] 40 103895 8511 LIMIT left 8112 [3.e-06 2.e-06] [0.4 0.5] 15.2
A [0.4, 0.45, 0.6, 0.64] 40 614 13 OK 1.1
A [0.4, 0.45, 0.7, 0.74] 40 596 7 OK 0.8
A [0.6, 0.65, 0.5, 0.54] 40 101440 2363 LIMIT left 1720 [4.9e-05 3.9e-05] [0.60002 0.50002] 13.4
A [0.6, 0.65, 0.6, 0.64] 40 527 7 OK 0.7
A [0.8, 0.82, 0.4, 0.44] 40 112383 2477 LIMIT left 2008 [0.000312 0.000312] [0.80016 0.40016] 9.3
A [0.8, 0.82, 0.5, 0.54] 40 671 7 OK 0.7
B [0.2, 0.25, 0.4, 0.44] 40 105015 1447 LIMIT left 910 [0.000781 0.00125 ] [0.20039 0.40062] 7.8
B [0.5, 0.55, 0.4, 0.44] 40 102157 789 LIMIT left 341 [0.001563 0.00125 ] [0.50078 0.40062] 7.0
B [0.5, 0.55, 0.5, 0.54] 40 569 7 OK 0.7
````

### TOOL CALL Bash  2026-12-28T07:41:32

````
command:
cd /WORK/PC-9011259
cat > work/alpha.py <<'E'
from sympy import *
t,d=symbols('t d',positive=True) # t=tan(m0/2)
sn=2*t/(1+t**2);c=(1-t**2)/(1+t**2);K=1-c;k=symbols('k',positive=True) # k^2=1-d^2
# a=ab/b, work with a^2,b^2, ab=K k. unknown U=1/alpha, V=1/beta ; put alpha=b*al, beta=a*be: F_x^± alpha = b^2 al/t ± ab al ...
a2=K*(1+d);b2=K*(1-d);D0=K*k
Px=lambda s:b2/t+s*D0
Py=lambda s:a2/t+s*D0
g=lambda s:k/sn+s
U,V=symbols('U V')
sol=solve([U/Px(1)+V/Py(1)-1/(D0*g(1)),U/Px(-1)+V/Py(-1)-1/(D0*g(-1))],[U,V],dict=True)[0]
Ue=a2/(a2-b2)  # 1/al_E, al_E=(a2-b2)/a2
def red(e):
    n,q=fraction(together(e));n=rem(Poly(expand(n),k),Poly(k**2-1+d**2,k)).as_expr();q=rem(Poly(expand(q),k),Poly(k**2-1+d**2,k)).as_expr();return factor(n)/factor(q)
print('diff',factor(red(sol[U]-Ue)));print('V',factor(red(sol[V])))
f=lambdify((t,d,k),[sol[U]-Ue,sol[V]])
import math
for tt in(.05,.3,.7,.95):
    cc=(1-tt*tt)/(1+tt*tt)
    for ka in(.05,.5,.95): dd=ka*cc;print(tt,ka,[round(float(x),5) for x in f(tt,dd,math.sqrt(1-dd*dd))])
E
timeout 60 python3 work/alpha.py; grep -n "def F1" -A40 work/core.py | head -70; wc -l work/adF.py work/core.py; cat work/adF.py | head -60

description:
Derive the curvature inequality symbolically and view region F code
````

### TOOL RESULT  2026-12-28T07:41:32

````
diff -(d - 1)/(2*d)
V -1/d
0.05 0.05 [9.55013, -20.10025]
0.05 0.5 [0.50501, -2.01003]
0.05 0.95 [0.02895, -1.05791]
0.3 0.05 [11.47802, -23.95604]
0.3 0.5 [0.6978, -2.3956]
0.3 0.95 [0.13042, -1.26084]
0.7 0.05 [28.71569, -58.43137]
0.7 0.5 [2.42157, -5.84314]
0.7 0.95 [1.03767, -3.07534]
0.95 0.05 [194.62821, -390.25641]
0.95 0.5 [19.01282, -39.02564]
0.95 0.95 [9.76991, -20.53981]
51:def F1(c,sn,K,sc,ka,X,z,om,pad):
52-    """z=sqrt(N(1-kappa X)); returns F1, T, L, ok"""
53-    d=ka*c;k=(1-d.sq()).sqrt();q=(1-X)*(1+X);iX=1-ka*X;N=z.sq()/iX
54-    M,ok=solve(c,sn,K,ka,d,k,X,q,N,pad);_,(smr,g,Sig,T,D)=phi(M,c,sn,K,ka,d,k,X,q,N,False)
55-    h=1/(ka*(1+X)+c.const(om));kh=ka*h;ct2=1/(1+kh.sq()*q);ct=ct2.sqrt();h1=h*(1-X*kh)*ct2
56-    sh=h1+Sig;r=h1-Sig;nu=1-g;kk=ka.sq()
57-    pi=smr*z*sc*((1+c)*(2-nu)/iX).sqrt()
58-    P=(ct*(pi+h*(ka*d*q*pi+k*D)/(1+d*X))).sq()
59-    G=((1+d*ka*q*sh).sq()-kk*q*P).sqrt()
60-    gam=(2*c*sh+kk*c.sq()*q*sh.sq()-P)/(G+1)
61-    e1=2*X*ka*r+kk*q*r.sq()-1
62-    D1=(G.sq()-d.sq()*(1+q*e1)).sqrt()
63-    R=(e1*(1+k)-kk*gam-kk*(gam*(G+1)-c.sq()*e1)/(D1+k))/((G+D1)*(1+k))
64-    j=(K.sq()*G.sq()+4*c*(1-K*kk*q*sh)).sqrt()
65-    nt=-(gam+(K*gam*(G+1)-4*c*sh)/(j+1+c))*.5
66-    g1=1-K*kk*q*nt;L=(sh-nt)/g1;cm=c-c*K*kk*q*L
67-    sr=(1+c*kk*q*L*(c+cm)/(1+c)).sqrt()
68-    smf=2/(1+sr);Quad=(g1+c)*kk*q*(L*smf).sq()/(2*(1+c))
69-    val=gam/(1+sn)+sn*R+sh-Quad
70-    Ln=np.maximum(-L.l[0],0)*smf.h[0];cub=up(up(.65*c.h[0]*K.h[0]*kk.h[0]*kk.h[0]*q.h[0]*q.h[0])*Ln*Ln*Ln*1.0001/ (1+c.l[0]))
71-    return val,T,L,cub,ok
72-def mvf(fbox,fmid,rad):
73-    """lower bound of min over the box: center value + sum of derivative ranges"""
74-    s=fmid.l[0].copy()
75-    for i,r in enumerate(rad): s=dn(s+dn(np.minimum(fbox.l[i+1]*(-r),fbox.l[i+1]*r).clip(-np.inf) if False else -up(np.maximum(np.abs(fbox.l[i+1]),np.abs(fbox.h[i+1]))*r)))
76-    return np.maximum(fbox.l[0],np.where(np.isnan(s),-np.inf,s))
77-def mvfu(fbox,fmid,rad):
78-    s=fmid.h[0].copy()
79-    for i,r in enumerate(rad): s=up(s+up(np.maximum(np.abs(fbox.l[i+1]),np.abs(fbox.h[i+1]))*r))
80-    return np.minimum(fbox.h[0],np.where(np.isnan(s),np.inf,s))
  43 work/adF.py
  80 work/core.py
 123 total
import sys;sys.path.insert(0,'work')
from core import *
import time
from f1 import F1 as F1d
OMS=np.array([0,.03,.08,.15,.25,.35,.5,.7,1.,1.4,2.])
PW=2.
def bestom(ctr,chart):
    c=np.sqrt(1-ctr[0]**2) if chart=='A' else ctr[0]**2;sn=ctr[0] if chart=='A' else np.sqrt(1-c*c)
    N=ctr[3]**2/(1-ctr[1]*ctr[2]);b=np.full(len(N),-np.inf);o=np.full(len(N),.5)
    for om in OMS:
        v=F1d(c,sn,ctr[1],ctr[2],N,om)[0];v=np.where(np.isfinite(v),v,-np.inf);h=1/(ctr[1]*(1+ctr[2])+om);v=np.where(v>0,v/(1+h)**PW,v)
        o=np.where(v>b,om,o);b=np.maximum(b,v)
    return o,b
def run(lo,hi,chart,maxlev=40,chunk=20000,limit=3e6,verbose=False):
    """lo,hi arrays (4,n). returns number of boxes evaluated, unresolved"""
    stack=[(lo,hi)];tot=0;kill=[0,0];bad=[]
    while stack:
        lo,hi=stack.pop()
        if lo.shape[1]>chunk: stack.append((lo[:,chunk:],hi[:,chunk:]));lo=lo[:,:chunk];hi=hi[:,:chunk]
        n=lo.shape[1];tot+=n
        if tot>limit: return tot,kill,'LIMIT'
        ctr=.5*(lo+hi);rad=[up(np.maximum(hi[i]-ctr[i],ctr[i]-lo[i])) for i in range(4)]
        om,_=bestom(ctr,chart);wmax=(hi-lo).max(0)
        vs=[J.var(lo[i],hi[i],i,4) for i in range(4)];v,T,L,cub,ok=F1(*base(vs,chart),vs[1],vs[2],vs[3],om,.01+1.5*wmax)
        vm=[J.var(ctr[i],ctr[i],i,0) for i in range(4)];vc,Tc,Lc,cc,okc=F1(*base(vm,chart),vm[1],vm[2],vm[3],om,np.full(n,.01))
        low=mvf(v,vc,rad)-cub;Tup=mvfu(T,Tc,rad);good=ok&okc
        a=good&(low>0);b=good&(Tup<0)&~a;kill[0]+=a.sum();kill[1]+=b.sum();r=~(a|b)
        if r.any():
            inf=np.array([np.maximum(np.abs(v.l[i+1]),np.abs(v.h[i+1]))*rad[i] for i in range(4)]);inf=np.where(np.isfinite(inf),inf,np.array(rad)*10)
            inf=np.where(good[None],inf,np.array(rad)*np.array([1,1,.5,1])[:,None])
            j=i
[... 772 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:41:33

````
command:
cd /WORK/PC-9011259; sed -n 1,60p work/core.py; date -u; grep -o '"[a-z_]*issue[a-z_]*": *[^,]*' input/problem.json | head

description:
View contact map in the F code and check the clock
````

### TOOL RESULT  2026-12-28T07:41:33

````
from ia import *
import numpy as np
def base(vs,chart):
    """vs[0]: sn (chart A) or sqrt(c) (chart B). returns c, sn, K0, sqrt c"""
    b=vs[0]
    if chart=='A': c=(1-b.sq()).sqrt();return c,b,b.sq()/(1+c),c.sqrt()
    c=b.sq();return c,(1-c.sq()).sqrt(),1-c,b
def phi(M,c,sn,K,ka,d,k,X,q,N,clip):
    kdq=ka*d*q;rho=kdq*M/(1+c);mu2=(sn*rho).sq()
    C1,S1=cossinc(mu2);C2,S2=cossinc(mu2*.25)
    smr=C1+c*rho*S1; DDr=(C2+c*rho*S2*.5)*S2; DS=(c*C2-sn*sn*rho*S2*.5)*S2
    g=1-K*kdq*N;Sig=c*N+g*M*DDr;Q=N-M*DDr
    T=c-2*Q+2*d*X*Sig-kdq*(Sig.sq()-Q.sq())
    Tp=T.pos();D=(k.sq()+kdq*Tp).sqrt()
    ph=(N*sn.sq()*smr-Tp*sn/(D+k))/(1+DS)
    return ph,(smr,g,Sig,T,D)
def phid(M,c,sn,ka,X,N):
    K=1-c;d=ka*c;k=np.sqrt(1-d*d);q=1-X*X;kdq=ka*d*q;rho=kdq*M/(1+c);mu=sn*rho;S1=np.sinc(mu/np.pi);S2=np.sinc(mu/2/np.pi);C2=np.cos(mu/2)
    smr=np.cos(mu)+c*rho*S1;DDr=(C2+c*rho*S2/2)*S2;DS=(c*C2-sn*sn*rho*S2/2)*S2;g=1-K*kdq*N;Sig=c*N+g*M*DDr;Q=N-M*DDr
    T=c-2*Q+2*d*X*Sig-kdq*(Sig**2-Q**2);D=np.sqrt(k*k+kdq*np.maximum(T,0))
    return (N*sn*sn*smr-np.maximum(T,0)*sn/(D+k))/(1+DS),mu,g,Sig,Q,T,D,smr*sn
def approxM(c,sn,ka,X,N):
    """plain floating point guess: root of the increasing function M-phi(M), bracketing + Newton"""
    c,sn,ka,X,N=np.broadcast_arrays(c,sn,ka,X,N);f=lambda M:M-phid(M,c,sn,ka,X,N)[0]
    M=.5*N*sn*sn/(1+c);lo=np.full(M.shape,-np.inf);hi=np.full(M.shape,np.inf)
    for _ in range(14):
        e=1e-7*(1+np.abs(M));v=f(M);lo=np.where(v<=0,M,lo);hi=np.where(v>=0,M,hi);s=(f(M+e)-v)/e;new=M-v/s
        bad=~((new>=lo)&(new<=hi)&np.isfinite(new));mid=.5*(lo+hi);mid=np.where(np.isfinite(mid),mid,np.where(np.isfinite(hi),hi-1,lo+1));M=np.where(v==0,M,np.where(bad,mid,new))
    return M
def solve(c,sn,K,ka,d,k,X,q,N,pad,clip=False):
    """enclosure (with derivatives) of the root M of M=phi(M). invalid boxes get [-inf,inf]"""
    m=len(c.l)-1;mid=lambda z:.5*(z.l[0]+z.h[0]);M0=approxM(mid(c),mid(sn),mid(ka),mid(X),mid(N))
    v=lambda z:J(z.l[:1],z.h[:1]);A=[v(z) for z in(c,sn,K,ka,d,k,X,q,N)]
    l=M0-pad;h=M0+pad;ok=np.zeros(len(M0),bool)
    ext=lambda z,r:J(np.vstack([z.l]+[np.zeros_like(z.l[:1])]*r),np.vstack([z.h]+[np.zeros_like(z.l[:1])]*r))
    A1=[ext(z,1) for z in A]
    for it in range(4):
        mc=.5*(l+h);p0,_=phi(J(mc[None],mc[None]),*A,clip);p1,_=phi(J.var(l,h,0,1),*A1,clip)
        den=J(dn(1-p1.h[1:]),up(1-p1.l[1:]));pos=den.l[0]>0
        nw=J(dn(p0.l-mc),up(p0.h-mc))/den+mc;nl,nh=nw.l[0],nw.h[0]
        ok|=pos&(nl>l)&(nh<h)          # interval Newton: unique root inside
        with_=np.isfinite(nl)&np.isfinite(nh)
        l=np.where(ok,np.maximum(l,nl),np.where(with_,np.minimum(nl,mc-pad)-.2*pad,l-pad));h=np.where(ok,np.minimum(h,nh),np.where(with_,np.maximum(nh,mc+pad)+.2*pad,h+pad))
    # ok boxes: [l,h] contains the root (self-map then intersections)
    l=np.where(ok,l,-np.inf);h=np.where(ok,h,np.inf)
    if m==0: return J(l[None],h[None]),ok
    Mv=J.var(l,h,m,m+1);p,_=phi(Mv,*[ext(z,1) for z in(c,sn,K,ka,d,k,X,q,N)],clip)
    den=J(1-p.h[-1:],1-p.l[-1:]);den=J(dn(den.l),up(den.h));ok=ok&(den.l[0]>0)
    iv=den.inv();gl,gh=imul(p.l[1:-1],p.h[1:-1],iv.l,iv.h)
    return J(np.vstack([l[None],gl]),np.vstack([h[None],gh])),ok
def F1(c,sn,K,sc,ka,X,z,om,pad):
    """z=sqrt(N(1-kappa X)); returns F1, T, L, ok"""
    d=ka*c;k=(1-d.sq()).sqrt();q=(1-X)*(1+X);iX=1-ka*X;N=z.sq()/iX
    M,ok=solve(c,sn,K,ka,d,k,X,q,N,pad);_,(smr,g,Sig,T,D)=phi(M,c,sn,K,ka,d,k,X,q,N,False)
    h=1/(ka*(1+X)+c.const(om));kh=ka*h;ct2=1/(1+kh.sq()*q);ct=ct2.sqrt();h1=h*(1-X*kh)*ct2
    sh=h1+Sig;r=h1-Sig;nu=1-g;kk=ka.sq()
    pi=smr*z*sc*((1+c)*(2-nu)/iX).sqrt()
    P=(ct*(pi+h*(ka*d*q*pi+k*D)/(1+d*X))).sq()
    G=((1+d*ka*q*sh).sq()-kk*q*P).sqrt()
    gam=(2*c*sh+kk*c.sq()*q*sh.sq()-P)/(G+1)
Mon Dec 28 07:41:33 UTC 2026
"proposal_issue": 11259
````

### TOOL CALL Bash  2026-12-28T07:41:52

````
command:
cd /WORK/PC-9011259
cat >> notes.md <<'E'
(07:42) PROVED (sympy work/alpha.py): two degenerate second-order conditions give exactly alpha=r''(b)=b d, beta=r''(a)=-a d. Ellipse alpha_E=b*2d/(1+d) (=b(a^2-b^2)/a^2). 1/(b... ) b/alpha-b/alpha_E=(1-d)/(2d)>0. So phi>0 near b. (alpha=0 also gives phi>0.)
K covers down to kappa .7 (sn<.25), .6 (sn .4-.65), .5 (sn>=.8 and sqrt c .5). cells .05x.04 take 200-700 boxes. checks D'>0 and face T<0 at w=.54 included.
E
(python3 -I /TOOLS/list_issues.py PC-9011259 | tail -5; python3 -I /TOOLS/list_issues.py PC-9011259 --comments 11259 | cut -c1-600| tail -25)
python3 - <<'E'
s=open('work/core.py').read()
s=s.replace("    return val,T,L,cub,ok\n","""    # D1/(K0 cos t)>0 and sin m'>=max(x',y)
    pos=D*(1+ka*d*q*h/(1+d*X))-kk*q*h*(k*pi/(1+d*X))
    uni=kk*q*L*(c+cm);Xp=X+2*ka*q*h1;Yp=-X+2*ka*q*Sig
    return val,T,L,cub,ok,pos,(1-ka*Xp)+uni,(1-ka*Yp)+uni
""")
open('work/core.py','w').write(s)
E
cat > work/chkF.py <<'E'
import sys;sys.path.insert(0,'work')
from core import *
# direct check of the new quantities at random points
rng=np.random.default_rng(1);n=2000;sn=rng.uniform(.05,.95,n);ka=rng.uniform(.1,.85,n);X=rng.uniform(-.95,.95,n);z=rng.uniform(.02,.65,n);om=rng.uniform(0,1,n)
j=lambda x:J(x[None],x[None]);v,T,L,cub,ok,pos,u1,u2=F1(*base([j(sn)],'A'),j(ka),j(X),j(z),om,np.full(n,.01))
c=np.sqrt(1-sn*sn);K=1-c;d=ka*c;q=1-X*X;w=z*z;N=w/(1-ka*X)
_,mu,g,Sig,Q,T0,D,smr=phid(approxM(c,sn,ka,X,N),c,sn,ka,X,N)
Y=-X+2*ka*q*Sig;x=np.sqrt(K*(1+d*X));y=np.sqrt(K*(1+d*Y));u=np.arccos(K*D/(x*y));A=np.array([x,0*x]);ang=np.pi/2-u;B=np.array([y*np.cos(ang),y*np.sin(ang)])
D0=K*np.sqrt(1-d*d);C=np.array([K*d*np.sqrt(q)/x,D0/x]);t=np.arctan(ka*np.sqrt(q)/(ka*(1+X)+om));Ap=A*np.cos(t)+C*np.sin(t);xp=np.hypot(*Ap);D1=Ap[0]*B[1]-Ap[1]*B[0]
e1=(np.maximum(xp,y)**2);s=(xp**2+y**2)/2-K;Gd=np.sqrt(D1**2+((xp**2-y**2)/2)**2);gg=(Gd+np.sqrt(Gd**2+4*(c-s)))/2;cm=(c-s)/gg;sm2=1-cm**2
use=ok&(T0>0)&(y>0);e=lambda a,b:np.abs(a-b)[use].max()
print(use.sum(),'D1',e(pos.l[0],D1/K/np.cos(t)),'u1',e(u1.l[0],(sm2-xp**2)/(K*c)),'u2',e(u2.l[0],(sm2-y**2)/(K*c)))
S1=np.arccos(cm)+gg*np.sqrt(sm2)-np.abs(D1);C_=np.arccos(c)+sn-D0;V=(S1-C_)*sn/(K*K*c*c*ka*ka*q);print('F1 vs direct: max(val-cub-direct)',(v.l[0]-cub-V)[use].max(),'min',(v.l[0]-V)[use].min(),'margins',v.l[0][use].min(),pos.l[0][use].min(),u1.l[0][use].min(),u2.l[0][use].min())
E
python3 work/chkF.py

description:
Check public thread, add region F conditions and test against direct evaluation
````

### TOOL RESULT  2026-12-28T07:41:54

````
0 issue(s) name PC-9011259
0 issue(s) name PC-9011259
2000 D1 5.306866057708248e-14 u1 2.05613304160579e-13 u2 1.9895196601282805e-13
F1 vs direct: max(val-cub-direct) 14159.292021649688 min -1491.9992057728145 margins -78.0464040492335 0.5927062998480638 0.2022327702131829 0.34006388482703154
````

## ASSISTANT  2026-12-28T07:41:59

D1 and both monotonicity terms match direct geometry to 1e-13. My direct comparison of F1 used K0² where the normalisation is K0. I'm fixing that test.

### TOOL CALL Bash  2026-12-28T07:42:11

````
command:
cd /WORK/PC-9011259
sed -i 's/V=(S1-C_)\*sn\/(K\*K\*c/V=(S1-C_)*sn\/(K*c/' work/chkF.py; python3 work/chkF.py
cat > work/adF2.py <<'E'
import sys;sys.path.insert(0,'work')
from core import *
import time
from f1 import F1 as F1d
OMS=np.array([0,.03,.08,.15,.25,.35,.5,.7,1.,1.4,2.]);PW=4.;ZT=.735
def bestom(ctr,chart):
    c=np.sqrt(1-ctr[0]**2) if chart=='A' else ctr[0]**2;sn=ctr[0] if chart=='A' else np.sqrt(1-c*c)
    N=ctr[3]**2/(1-ctr[1]*ctr[2]);b=np.full(len(N),-np.inf);o=np.full(len(N),.5)
    for om in OMS:
        v=F1d(c,sn,ctr[1],ctr[2],N,om)[0];v=np.where(np.isfinite(v),v,-np.inf);h=1/(ctr[1]*(1+ctr[2])+om);v=np.where(v>0,v/(1+h)**PW,v);o=np.where(v>b,om,o);b=np.maximum(b,v)
    return o
def run(lo,hi,chart,face=False,chunk=8000,limit=3e6):
    D=3 if face else 4;scale=(hi-lo)[:,:1];stack=[(lo,hi)];tot=0
    while stack:
        lo,hi=stack.pop()
        if lo.shape[1]>chunk: stack.append((lo[:,chunk:],hi[:,chunk:]));lo=lo[:,:chunk];hi=hi[:,:chunk]
        n=lo.shape[1];tot+=n
        if tot>limit: return tot,'LIMIT',np.round(ctr[:,idx[:2]],4).tolist()
        ctr=.5*(lo+hi);rad=[up(np.maximum(hi[i]-ctr[i],ctr[i]-lo[i])) for i in range(D)];wmax=(hi-lo).max(0)
        vs=[J.var(lo[i],hi[i],i,D) for i in range(D)];vm=[J.var(ctr[i],ctr[i],i,0) for i in range(D)]
        if face: vs.append(vs[0].const(ZT));vm.append(vm[0].const(ZT))
        om=np.full(n,.5) if face else bestom(ctr,chart)
        v,T,L,cub,ok,p,u1,u2=F1(*base(vs,chart),*vs[1:],om,.01+1.5*wmax);vc,Tc,Lc,cc,okc,pc,u1c,u2c=F1(*base(vm,chart),*vm[1:],om,np.full(n,.01))
        r=~(ok&okc&(mvfu(T,Tc,rad)<0)) if face else ~(ok&okc&(((mvf(v,vc,rad)-cub>0)&(mvf(p,pc,rad)>0)&(mvf(u1,u1c,rad)>=0)&(mvf(u2,u2c,rad)>=0))|(mvfu(T,Tc,rad)<0)))
        if r.any():
            V=T if face else v
            inf=np.array([np.maximum(np.abs(V.l[i+1]),np.abs(V.h[i+1]))*rad[i] for i in range(D)]);fin=np.isfinite(inf).all(0)&ok;wd=np.array(rad)*(np.array([1,1,.5,1])[:D,None]);inf=np.where(fin[None],inf,wd)
            j=inf.argmax(0);idx=np.nonzero(r)[0];l1=lo[:,idx].copy();h1=hi[:,idx].copy();l2=l1.copy();h2=h1.copy();jj=j[idx];mm=ctr[jj,idx];k=np.arange(len(idx));h1[jj,k]=mm;l2[jj,k]=mm
            stack.append((np.hstack([l1,l2]),np.hstack([h1,h2])))
    return tot,'OK'
def slab(ch,a,limit=3e6):
    t=time.time();lo=np.array([[a[0]],[a[2]],[-1.],[0.]]);hi=np.array([[a[1]],[a[3]],[1.],[ZT]]);r=run(lo,hi,ch,limit=limit);f=run(lo[:3],hi[:3],ch,face=True,limit=limit);return r,f,round(time.time()-t,1)
if __name__=="__main__":
    ch=sys.argv[1];a=list(map(float,sys.argv[2:6]));print(ch,a,*slab(ch,a,4e5),flush=True)
E
cat > work/jF.txt <<'E'
A 0 .1 0 .3
A 0 .1 .3 .5
A 0 .1 .5 .6
A 0 .1 .6 .7
A .3 .4 0 .3
A .3 .4 .3 .5
A .3 .4 .5 .6
A .3 .4 .6 .7
A .6 .7 .3 .5
A .6 .7 .5 .6
B .4 .5 .0 .3
B .4 .5 .3 .5
B .0 .1 .0 .3
B .0 .1 .3 .5
E
export OMP_NUM_THREADS=1
xargs -a work/jF.txt -P 12 -L 1 sh -c 'timeout 50 python3 work/adF2.py $0 $1 $2 $3 $4 2>&1 | tail -1' | sort

description:
Fix the direct test and run region F slabs with all checks

timeout:
110000
````

### TOOL RESULT  2026-12-28T07:42:30

````
2000 D1 5.306866057708248e-14 u1 2.05613304160579e-13 u2 1.9895196601282805e-13
F1 vs direct: max(val-cub-direct) 1.5382140006181544e-12 min -0.002492801047791038 margins -78.0464040492335 0.5927062998480638 0.2022327702131829 0.34006388482703154
A [0.0, 0.1, 0.0, 0.3] (517, 'OK') (43, 'OK') 1.3
A [0.0, 0.1, 0.3, 0.5] (2099, 'OK') (75, 'OK') 1.7
A [0.0, 0.1, 0.5, 0.6] (3607, 'OK') (85, 'OK') 1.9
A [0.0, 0.1, 0.6, 0.7] (13235, 'OK') (199, 'OK') 3.4
A [0.3, 0.4, 0.0, 0.3] (515, 'OK') (73, 'OK') 1.2
A [0.3, 0.4, 0.3, 0.5] (2795, 'OK') (159, 'OK') 1.9
A [0.3, 0.4, 0.5, 0.6] (6541, 'OK') (185, 'OK') 2.4
A [0.3, 0.4, 0.6, 0.7] (29953, 'OK') (409, 'OK') 5.3
A [0.6, 0.7, 0.3, 0.5] (5137, 'OK') (541, 'OK') 2.3
A [0.6, 0.7, 0.5, 0.6] (11641, 'OK') (649, 'OK') 3.1
B [0.0, 0.1, 0.0, 0.3] (377, 'OK') (400191, 'LIMIT', [[0.0, 0.0], [0.0, 0.0], [-0.75, 0.0]]) 16.9
B [0.0, 0.1, 0.3, 0.5] (1385, 'OK') (400191, 'LIMIT', [[0.0, 0.0], [0.3, 0.4], [-1.0, 0.0]]) 17.5
B [0.4, 0.5, 0.0, 0.3] (973, 'OK') (14599, 'OK') 2.3
B [0.4, 0.5, 0.3, 0.5] (4885, 'OK') (47753, 'OK') 4.5
````

### TOOL CALL Bash  2026-12-28T07:43:16

````
command:
cd /WORK/PC-9011259
cat >> notes.md <<'E'
(~07:50) REGION F works with unimodality (sin m'>=max(x',y)) + D1>0 checks: work/adF2.py, few 1000 boxes per .1x.1 cell. Direct test chkF.py OK 1e-12.
FACE LEMMA W: at w=.54 solve with Tp=0: M0=N R, R=sn^2 smr/(1+DS); T(M0)<0 => M0 is the unique clipped root. use T/c (c divided out), one 3D cover over (c,kappa,X), kappa X<=.8. work/covW.py
E
sed -n 25,77p work/ia.py
cat > work/covW.py <<'E'
import sys;sys.path.insert(0,'work')
from ia import *
from types import SimpleNamespace as NS
import rig,time
from rig import mvfu
WTOP=.54
def s3f(z):
    """(1-sinc(sqrt z))/z for 0<=z<=1.2: 1/6-z/120+z^2/5040-z^3/362880+..., alternating"""
    zz=J(np.maximum(z.l[:1],0),z.h[:1]);F=lambda n:J(np.full_like(zz.l,1./n)*(1-1e-15),np.full_like(zz.l,1./n)*(1+1e-15))
    v=F(6)-zz*(F(120)-zz*(F(5040)-zz*J(np.zeros_like(zz.l),np.full_like(zz.l,1.001/362880))))
    dv=-F(120)+zz*(F(2520)-zz*J(np.zeros_like(zz.l),np.full_like(zz.l,3.003/362880)))
    bad=~(z.h[0]<=1.2);r=[v.l[0].copy(),v.h[0].copy(),dv.l[0].copy(),dv.h[0].copy()]
    for i,a in enumerate(r):a[bad]=-np.inf if i%2==0 else np.inf
    return z.chain(*r)
def parts(R,b,p):
    r1=p.kq*(p.N*R)/(1+b.c);z=b.sn2*(b.c*r1).sq();C1,S1=cossinc(z);C2,S2=cossinc(z*.25);h=S2.sq()*.5
    return r1,C1,S1,h,s3f(z)
def phi(R,b,p):
    r1,C1,S1,h,s3=parts(R,b,p);cr=b.c.sq()*r1;return b.sn2*(C1+cr*S1)/(1+b.c*(S1-b.sn2*r1*h)),None
def Tc(R,b,p):
    r1,C1,S1,h,s3=parts(R,b,p);c=b.c;DSc=S1-b.sn2*r1*h;z1=b.sn2*r1.sq()
    e=c*(r1*S1-z1*h);f=c*(r1*h-z1*s3)            # smr=1+c e, DD=1+c f
    q1=(DSc+c-b.sn2*(e+f+c*(e*f)))/(1+c*DSc)     # (1-R DD)/c
    N=p.N;Q=c*(N*q1);Sig=c*N+p.g*(N*R*(1+c*f))
    return 1-2*N*q1+2*b.ka*p.X*Sig-p.kq*(Sig-Q)*(Sig+Q)
def setup(c,ka,X):
    sn2=(1-c)*(1+c);iX=1/(1-ka*X);N=WTOP*iX;kq=ka.sq()*((1-X)*(1+X));g=1-(1-c)*(c*(kq*N));return NS(c=c,sn2=sn2),NS(N=N,kq=kq,g=g,X=X),ka
def ev(vs,pad,Rg):
    b,p,ka=setup(*vs);old,rig.phi=rig.phi,phi
    try:R,ok=rig.solve(b,p,pad,Rg)
    finally:rig.phi=old
    b.ka=ka;return Tc(R,b,p),ok
def guessR(c,ka,X):
    sn2=1-c*c;N=WTOP/(1-ka*X);R=sn2/(1+c)
    for _ in range(30):
        r1=ka*ka*(1-X*X)*N*R/(1+c);m=np.sqrt(sn2)*c*r1;S=np.sinc(m/np.pi);h=np.sinc(m/2/np.pi)**2/2;R=.5*R+.5*sn2*(np.cos(m)+c*c*r1*S)/(1+c*(S-sn2*r1*h))
    return R
def cover(lo,hi,limit=2e6,B=8000):
    lo=np.array(lo,float).reshape(3,1);hi=np.array(hi,float).reshape(3,1);stack=[(lo,hi)];tot=0
    while stack:
        lo,hi=stack.pop();s=lo[1]*np.maximum(lo[2],-1)<=.8;s|=lo[2]<0;lo,hi=lo[:,s],hi[:,s]
        if lo.shape[1]>B:stack.append((lo[:,B:],hi[:,B:]));lo,hi=lo[:,:B],hi[:,:B]
        n=lo.shape[1];tot+=n
        if n==0:continue
        C=.5*(lo+hi);rad=[up(np.maximum(hi[i]-C[i],C[i]-lo[i])) for i in range(3)];G=guessR(*C)
        T,o=ev([J.var(lo[i],hi[i],i,3) for i in range(3)],.02+(hi-lo).max(0),G);Tm,om=ev([J.var(C[i],C[i],i,0) for i in range(3)],np.full(n,.01),G)
        r=~(o&om&(mvfu(T,Tm,rad)<0))
        if tot>limit:return tot,'LIMIT',C[:,r][:,:3].round(4).tolist()
        if r.any():
            l,h,m=lo[:,r],hi[:,r],C[:,r];inf=np.maximum(np.abs(T.l[1:]),np.abs(T.h[1:]))[:,r]*(h-l);fin=np.isfinite(inf).all(0);j=np.where(fin,np.where(fin,inf,0).argmax(0),(h-l).argmax(0));k=np.arange(len(j));l2,h1=l.copy(),h.copy();h1[j,k]=m[j,k];l2[j,k]=m[j,k];stack.append((np.hstack([l,l2]),np.hstack([h1,h])))
    return tot,'OK'
if __name__=="__main__":
    # test against unscaled formula
    from covK import dphi
    rng=np.random.default_rng(2);n=500;c=rng.uniform(.02,.99,n);ka=rng.uniform(0,1,n);X=rng.uniform(-1,.75,n);G=guessR(c,ka,X);j=lambda x:J(x[None],x[None]);T,ok=ev([j(c),j(ka),j(X)],np.full(n,.01),G)
    sn=np.sqrt(1-c*c);N=WTOP/(1-ka*X);T2=dphi(N*G,c,sn,ka,1-ka,X,np.full(n,WTOP))[4];print('test',ok.all(),np.abs(T.l[0]*c-T2).max(),'max T/c',T.h[0].max(),flush=True)
    t=time.time();print(cover([0,0,-1],[1,1,1]),round(time.time()-t,1))
E
OMP_NUM_THREADS=1 timeout 60 python3 work/covW.py 2>&1 | tail -5

description:
Write and run the separate face lemma cover

timeout:
70000
````

### TOOL RESULT  2026-12-28T07:43:17

````
def __add__(s,o):
        if isinstance(o,J): return J(*fix(dn(s.l+o.l),up(s.h+o.h)))
        l=s.l.copy();h=s.h.copy();l[0]=dn(l[0]+o);h[0]=up(h[0]+o);return J(l,h)
    __radd__=__add__
    def __neg__(s): return J(-s.h,-s.l)
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,J):
            a=s.l*o;b=s.h*o;return J(dn(np.minimum(a,b)),up(np.maximum(a,b)))
        l,h=imul(s.l[:1],s.h[:1],o.l,o.h)
        if len(l)>1:
            l2,h2=imul(s.l[1:],s.h[1:],o.l[:1],o.h[:1]);l[1:]=dn(l[1:]+l2);h[1:]=up(h[1:]+h2);l,h=fix(l,h)
        return J(l,h)
    __rmul__=__mul__
    def chain(s,vl,vh,dl,dh):
        """value [vl,vh], outer derivative [dl,dh]"""
        l=np.empty_like(s.l);h=np.empty_like(s.l);l[0],h[0]=fix(vl,vh)
        if len(l)>1:
            dl,dh=fix(dl,dh);l[1:],h[1:]=imul(s.l[1:],s.h[1:],dl[None],dh[None])
        return J(l,h)
    def inv(s):
        a,b=s.l[0],s.h[0];ok=(a>0)|(b<0)
        vl=np.where(ok,dn(1/b),-np.inf);vh=np.where(ok,up(1/a),np.inf)
        ql,qh=imul(vl,vh,vl,vh);ql=np.where(ok,np.maximum(ql,0),0);return s.chain(vl,vh,-qh,-ql)
    def __truediv__(s,o): return s*o.inv() if isinstance(o,J) else s*(o**-1.0) if o in(2,4,.5,.25,8) else s*s.const(float(o)).inv()
    def __rtruediv__(s,o): return s.inv()*o
    def sq(s):
        a,b=s.l[0],s.h[0];m=np.maximum(np.abs(a),np.abs(b));z=np.where((a<=0)&(b>=0),0,np.minimum(np.abs(a),np.abs(b)))
        return s.chain(np.maximum(dn(z*z),0),up(m*m),2*a,2*b)
    def sqrt(s):
        """callers guarantee that the true argument is >=0 at every point of interest"""
        a=np.maximum(s.l[0],0);b=np.maximum(s.h[0],0);vl=np.maximum(dn(np.sqrt(a)),0);vh=up(np.sqrt(b))
        return s.chain(vl,vh,dn(.5/vh),np.where(s.l[0]>0,up(.5/vl),np.inf))
    def clip(s,lo): # value known to be >= lo at the points of interest (kills nothing in the derivative)
        l=s.l.copy();h=s.h.copy();l[0]=np.maximum(l[0],lo);h[0]=np.maximum(h[0],lo);return J(l,h)
    def pos(s):
        """max(value,0) with a generalised gradient (hull of 0 and the gradient where the sign is not decided)"""
        l=s.l.copy();h=s.h.copy();neg=s.h[0]<=0;mix=(s.l[0]<0)&~neg
        if len(l)>1:
            l[1:]=np.where(neg,0,np.where(mix,np.minimum(l[1:],0),l[1:]));h[1:]=np.where(neg,0,np.where(mix,np.maximum(h[1:],0),h[1:]))
        l[0]=np.maximum(l[0],0);h[0]=np.maximum(h[0],0);return J(l,h)
    def widen0(s,a,b): # add constant interval [a,b]
        l=s.l.copy();h=s.h.copy();l[0]=dn(l[0]+a);h[0]=up(h[0]+b);return J(l,h)
def pw(z,co,rem):
    """alternating series in z in [0,1.2]: sum co[i] z^i, remainder between 0 and rem*z^len"""
    r=z.const(co[-1][0],co[-1][1])
    for a,b in co[-2::-1]: r=(r*z).widen0(a,b)
    return r
def fr(p,q):
    v=p/q;return (dn(np.float64(v)),up(np.float64(v)))
_f=[1.,2.,6.,24.,120.,720.,5040.,40320.,362880.,3628800.,39916800.]  # n! = _f[n-1]
def fac(n): return 1. if n==0 else _f[n-1]
test True 1.1917319979940229 max T/c -0.08000000984301996
(37841, 'OK') 1.2
````

## ASSISTANT  2026-12-28T07:43:23

The cover closes, but my consistency test shows a mismatch of 1.19, so there's an error in one of the two formulas. I'm tracing it before trusting anything.

### TOOL CALL Bash  2026-12-28T07:43:26

````
command:
cd /WORK/PC-9011259
cat > work/dW.py <<'E'
import sys;sys.path.insert(0,'work')
from covW import *
from covK import dphi
from core import phid
for c,ka,X in((.5,.5,.3),(.9,.8,-.5),(.2,.9,.7),(.5,0.,.3),(.5,.5,0.)):
    a=[np.array([v]) for v in(c,ka,X)];G=guessR(*a);j=lambda x:J(x[None],x[None]);b,p,_=setup(*map(j,a));T,ok=ev([j(v) for v in a],np.full(1,.01),G)
    sn=np.sqrt(1-c*c);N=WTOP/(1-ka*X);r=dphi(N*G,c,sn,ka,1-ka,X,WTOP);r2=phid(N*G,c,sn,ka,X,N)
    print(c,ka,X,'R',G,phi(j(G),b,p)[0].l[0],'T',T.l[0]*c,r[3],r2[5],'phi/N',r[0]/N,'DD,smr',r[7]/(N*G),r[1])
E
python3 work/dW.py

description:
Compare the face formula with two independent versions
````

### TOOL RESULT  2026-12-28T07:43:26

````
0.5 0.5 0.3 R [0.50915397] [0.50915397] T [-0.05946129] [-0.05946129] [-0.05946129] phi/N [0.50915397] DD,smr [1.00605687] [1.01203808]
0.9 0.8 -0.5 R [0.10083988] [0.10083988] T [-0.08321647] [-0.08321647] [-0.08321647] phi/N [0.10083988] DD,smr [1.00397713] [1.00795177]
0.2 0.9 0.7 R [0.83919709] [0.83919709] T [-0.05630426] [-0.05630426] [-0.05630426] phi/N [0.83919709] DD,smr [1.00729043] [1.0134347]
0.5 0.0 0.3 R [0.5] [0.5] T [-0.04] [-0.04] [-0.04] phi/N [0.5] DD,smr [1.] [1.]
0.5 0.5 0.0 R [0.50854297] [0.50854297] T [-0.05499184] [-0.05499184] [-0.05499184] phi/N [0.50854297] DD,smr [1.00565546] [1.01124509]
````

## ASSISTANT  2026-12-28T07:43:30

All five points agree with both independent versions. So the 1.19 must come from particular points in the random set, and I'm locating them.

### TOOL CALL Bash  2026-12-28T07:43:32

````
command:
cd /WORK/PC-9011259
cat > work/dW2.py <<'E'
import sys;sys.path.insert(0,'work')
from covW import *
from covK import dphi
rng=np.random.default_rng(2);n=500;c=rng.uniform(.02,.99,n);ka=rng.uniform(0,1,n);X=rng.uniform(-1,.75,n);G=guessR(c,ka,X);j=lambda x:J(x[None],x[None]);T,ok=ev([j(c),j(ka),j(X)],np.full(n,.01),G)
sn=np.sqrt(1-c*c);N=WTOP/(1-ka*X);r=dphi(N*G,c,sn,ka,1-ka,X,np.full(n,WTOP));d=np.abs(T.l[0]*c-r[3]);i=np.argsort(-d)[:4];print(d[i],c[i],ka[i],X[i],T.l[0][i],T.h[0][i],r[3][i],r[4][i]);print(np.sort(d)[[250,-1]],'index 4 is D, 3 is T')
E
python3 work/dW2.py

description:
Locate the points with mismatch
````

### TOOL RESULT  2026-12-28T07:43:32

````
[1.44041865e-09 8.71109795e-10 8.67719119e-10 8.61031940e-10] [0.34495278 0.61410294 0.40740873 0.4168496 ] [0.98639626 0.93894598 0.91160761 0.92405279] [0.57201347 0.7160967  0.63925156 0.58571236] [-0.41565745 -0.61017801 -0.40808668 -0.38887203] [-0.41565745 -0.61017801 -0.40808668 -0.38887203] [-0.14338219 -0.37471211 -0.16625808 -0.16210115] [0.94033135 0.81701989 0.9284742  0.92283686]
[1.91527003e-12 1.44041865e-09] index 4 is D, 3 is T
````

### TOOL CALL Bash  2026-12-28T07:43:53

````
command:
cd /WORK/PC-9011259
sed -i 's/\[4\];print(.test/[3];print('"'test/" work/covW.py
python3 - <<'E'
s=open('work/covK.py').read()
s=s.replace("&face(b,bm,X1,ctr,ch,hi-lo,rad);",";").replace("skip=None,B=400","skip=None,B=400,note=None")
i=s.index('CAP=40\nif __name__');s=s[:i]+'''R1=.25;RP=.3
def skipC(lo,hi,ch):
    """boxes wholly inside region C (sn^2+2 lam<=R1^2) or, for chart B, inside chart P (sc^2+lam<=RP^2)"""
    lam=up(1-lo[1])
    if ch=='A': return up(up(hi[0]*hi[0])+2*lam)<=R1*R1
    if ch=='B': return up(up(hi[0]*hi[0])+lam)<=.09*(1-1e-12)
    return np.zeros(lo.shape[1],bool)
if __name__=="__main__":
    ch=sys.argv[1];a=list(map(float,sys.argv[2:6]));t=time.time();lim=float(sys.argv[6]) if len(sys.argv)>6 else 5e5
    r=cover(np.array([[a[0]],[a[2]]]),np.array([[a[1]],[a[3]]]),ch,cap=60,limit=lim,skip=lambda l,h:skipC(l,h,ch));print(ch,a,*r,round(time.time()-t,1),flush=True)
'''
open('work/covK.py','w').write(s)
rows=[]
g=[0,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9]
kF=lambda s:.72 if s<.1 else .7 if s<.25 else .66 if s<.4 else .62 if s<.55 else .6 if s<.75 else .56
for s0,s1 in zip(g,g[1:]):
    k=kF(s0);e=[k,(k+.85)/2,.85,.95,1.]
    for x,y in zip(e,e[1:]): rows.append(f"K A {s0} {s1} {x} {y}")
for s0,s1 in((0,.1),(.1,.2),(.2,.3),(.3,.4),(.4,.5),(.5,.6),(.6,.7)):
    for x,y in((.56,.7),(.7,.85),(.85,1)): rows.append(f"K B {s0} {s1} {x} {y}")
for x in(0,.1,.2): rows+= [f"K P {x} {x+.1} 0 .5",f"K P {x} {x+.1} .5 1"]
for s0,s1 in((0,.1),(.1,.25),(.25,.4),(.4,.55),(.55,.75),(.75,.9)):
    k=kF(s0)
    for x,y in((0,.4),(.4,.55),(.55,k)): rows.append(f"F A {s0} {s1} {x} {y}")
for s0,s1 in((0,.35),(.35,.7)):
    for x,y in((0,.4),(.4,.56)): rows.append(f"F B {s0} {s1} {x} {y}")
open('work/all.txt','w').write('\n'.join(rows)+'\n');print(len(rows))
E
python3 - <<'E'
p='/WORK/PC-9011259/work/adF2.py'
s=open(p).read();s=s.replace("f=run(lo[:3],hi[:3],ch,face=True,limit=limit);return r,f,","return (*r,")
s=s.replace("round(time.time()-t,1)\nif","round(time.time()-t,1))\nif");open(p,'w').write(s)
E
export OMP_NUM_THREADS=1
xargs -a work/all.txt -P 12 -L 1 sh -c 'if [ $0 = K ]; then timeout 40 python3 work/covK.py $1 $2 $3 $4 $5; else timeout 40 python3 work/adF2.py $1 $2 $3 $4 $5; fi 2>&1 | tail -1 | sed "s/^/$0 /"' > work/log/all1.txt
wc -l work/log/all1.txt; grep -c OK work/log/all1.txt; grep -v OK work/log/all1.txt | cut -c1-200; awk '/OK/{s+=$NF}END{print "cpu s",s}' work/log/all1.txt; sort -k1,1 work/log/all1.txt | awk '$NF>5'

description:
Run all region covers over the full parameter square in parallel

timeout:
400000
````

### TOOL RESULT  2026-12-28T07:44:33

````
121
120 work/log/all1.txt
117
K A [0.05, 0.1, 0.72, 0.7849999999999999] 531603 4609 LIMIT left 4128 [9.8e-05 6.3e-05] [0.05005 0.72003] 26.0
K A [0.0, 0.05, 0.72, 0.7849999999999999] 516775 12485 LIMIT left 12044 [0. 0.] [0.   0.72] 31.8
K A [0.1, 0.15, 0.7, 0.7749999999999999] 515667 9973 LIMIT left 9324 [0.e+00 1.e-06] [0.1 0.7] 36.5
cpu s 196.1
F A [0.1, 0.25, 0.55, 0.7] 36033 OK 5.5
F B [0.35, 0.7, 0.4, 0.56] 32281 OK 5.3
K A [0.0, 0.05, 0.72, 0.7849999999999999] 516775 12485 LIMIT left 12044 [0. 0.] [0.   0.72] 31.8
K A [0.05, 0.1, 0.72, 0.7849999999999999] 531603 4609 LIMIT left 4128 [9.8e-05 6.3e-05] [0.05005 0.72003] 26.0
K A [0.1, 0.15, 0.7, 0.7749999999999999] 515667 9973 LIMIT left 9324 [0.e+00 1.e-06] [0.1 0.7] 36.5
````

### TOOL CALL Bash  2026-12-28T07:44:42

````
command:
cd /WORK/PC-9011259
python3 - <<'E'
import re
done=set()
for l in open('work/log/all1.txt'):
    m=re.match(r'(\w) (\w) \[([^\]]*)\]',l)
    if m: done.add((m[1],m[2],tuple(round(float(x),6) for x in m[3].split(','))))
for l in open('work/all.txt'):
    t=l.split();k=(t[0],t[1],tuple(round(float(x),6) for x in t[2:]))
    if k not in done: print('missing',l.strip())
rows=[]
g=[0,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9]
kF=lambda s:.8 if s<.1499 else .74 if s<.2499 else .66 if s<.4 else .62 if s<.55 else .6 if s<.75 else .56
for s0,s1 in zip(g,g[1:]):
    if s0<.25:
        k=kF(s0);e=[k,(k+.88)/2,.88,.95,1.]
        for x,y in zip(e,e[1:]): rows.append(f"K A {s0} {s1} {x:.4g} {y:.4g}")
for s0,s1 in((0,.075),(.075,.15),(.15,.25)):
    k=kF(s0)
    for x,y in((0,.4),(.4,.55),(.55,.65),(.65,.7),(.7,k)): rows.append(f"F A {s0} {s1} {x} {y}")
open('work/all2.txt','w').write('\n'.join(rows)+'\n');print(len(rows))
E
export OMP_NUM_THREADS=1
xargs -a work/all2.txt -P 12 -L 1 sh -c 'if [ $0 = K ]; then timeout 40 python3 work/covK.py $1 $2 $3 $4 $5; else timeout 40 python3 work/adF2.py $1 $2 $3 $4 $5; fi 2>&1 | tail -1 | sed "s/^/$0 /"' > work/log/all2.txt
sort work/log/all2.txt | cut -c1-120; date -u

description:
Identify the missing cell and rerun with a shifted border

timeout:
300000
````

### TOOL RESULT  2026-12-28T07:44:59

````
missing K A 0 0.05 0.7849999999999999 0.85
35
F A [0.0, 0.075, 0.0, 0.4] 931 OK 1.2
F A [0.0, 0.075, 0.4, 0.55] 2115 OK 1.3
F A [0.0, 0.075, 0.55, 0.65] 5019 OK 1.8
F A [0.0, 0.075, 0.65, 0.7] 7035 OK 2.0
F A [0.0, 0.075, 0.7, 0.8] 71377 OK 10.7
F A [0.075, 0.15, 0.0, 0.4] 883 OK 1.1
F A [0.075, 0.15, 0.4, 0.55] 2307 OK 1.3
F A [0.075, 0.15, 0.55, 0.65] 5985 OK 1.9
F A [0.075, 0.15, 0.65, 0.7] 9215 OK 2.3
F A [0.075, 0.15, 0.7, 0.8] 97761 OK 13.4
F A [0.15, 0.25, 0.0, 0.4] 1071 OK 1.1
F A [0.15, 0.25, 0.4, 0.55] 3463 OK 1.5
F A [0.15, 0.25, 0.55, 0.65] 10035 OK 2.5
F A [0.15, 0.25, 0.65, 0.7] 14661 OK 3.0
F A [0.15, 0.25, 0.7, 0.74] 28937 OK 4.6
K A [0.0, 0.05, 0.8, 0.84] 1484 33 OK 1.7
K A [0.0, 0.05, 0.84, 0.88] 1253 17 OK 1.0
K A [0.0, 0.05, 0.88, 0.95] 2415 23 OK 1.2
K A [0.0, 0.05, 0.95, 1.0] 1903 20 OK 1.3
K A [0.05, 0.1, 0.8, 0.84] 365 9 OK 0.6
K A [0.05, 0.1, 0.84, 0.88] 571 7 OK 0.6
K A [0.05, 0.1, 0.88, 0.95] 2447 23 OK 1.1
K A [0.05, 0.1, 0.95, 1.0] 1225 12 OK 1.4
K A [0.1, 0.15, 0.8, 0.84] 537 7 OK 0.5
K A [0.1, 0.15, 0.84, 0.88] 762 7 OK 0.7
K A [0.1, 0.15, 0.88, 0.95] 3023 29 OK 1.5
K A [0.1, 0.15, 0.95, 1.0] 3082 23 OK 1.7
K A [0.15, 0.2, 0.74, 0.81] 1009 15 OK 0.8
K A [0.15, 0.2, 0.81, 0.88] 1511 15 OK 0.9
K A [0.15, 0.2, 0.88, 0.95] 2153 19 OK 1.2
K A [0.15, 0.2, 0.95, 1.0] 3954 31 OK 2.2
K A [0.2, 0.25, 0.74, 0.81] 1481 15 OK 0.9
K A [0.2, 0.25, 0.81, 0.88] 1591 15 OK 0.8
K A [0.2, 0.25, 0.88, 0.95] 2859 23 OK 1.3
K A [0.2, 0.25, 0.95, 1.0] 7004 48 OK 2.7
Mon Dec 28 07:44:59 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:45:05

````
command:
cd /WORK/PC-9011259
cat >> notes.md <<'E'
(07:45) *** FULL COVER CLOSED *** all cells of work/all.txt (except the 4 low-kappa K cells at sn<.15, replaced by) + work/all2.txt OK. logs work/log/all1.txt all2.txt. ~4 min CPU total.
 kF(sn): .8 (sn<.15) .74 (<.25) .66 (<.4) .62 (<.55) .6 (<.75) .56 (to .9 and chart B). Region C by covC (R1=.25), P for sc^2+lam<=.09. Face lemma covW (T/c<0 at w=.54, kappa X<=.8).
 NEXT: self-contained out/verify.py, proof.md, README, summary.json.
E
sed -n 1,130p dl/repo/proof.md

description:
Save progress and reread the known reduction
````

### TOOL RESULT  2026-12-28T07:45:05

````
# Can both magnetic fours coexist?

## One table, one field, two senses of circulation

Question due to Michael (Misha) Bialy, Section 14, question 1 of [Magnetic billiards: duality and magnetic Radon property](https://arxiv.org/abs/2610.33782v2).

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Problem presentation and supporting results for review.

Consider a charged particle in a planar convex cavity. It moves in circular arcs in a constant perpendicular magnetic field and reflects specularly. Can a noncircular, centrally symmetric cavity support two continuous families of closed four-impact trajectories, one going around in each sense?

**Here we rule out coexistence near every allowed disk.** Closeness is measured by the ratio of largest to smallest central radius. No derivative closeness or smooth one-parameter deformation is required. The exclusion is uniform down to arbitrarily small positive fields provided the outer radius in Larmor units stays bounded away from one.

We also give a separate, finite-amplitude exclusion with an interval certificate. The outer and inner radii in this test can vary independently in $[0.58,0.62]$ and $[0.38,0.42]$, respectively.

The general question remains beyond these arguments. Reverse traversal of an orbit is not a second solution at the same field.

\newpage

# The literature question

Use a smooth strictly convex closed planar boundary with positive curvature, centrally symmetric about the origin. A unit-speed particle follows counterclockwise arcs of fixed radius $R$ between boundary hits, with mirror reflection at each hit. Require Bialy's weak-field assumption (1):
$$
                       R>\max_{\partial\Omega}\rho ,
$$
where $\rho$ is the radius of curvature. The phase cylinder consists of boundary position and strictly inward outgoing direction; its map $T$ sends a state to the next reflected state.

**Can a noncircular such table at one value of $R$ have two essential invariant circles of four-periodic states, of rotation numbers $1/4$ and $3/4$?** Essential means winding once around the phase cylinder. In the positive boundary lift each step advances strictly between zero and one perimeter. Four steps advance one perimeter on the first circle and three on the second.

These are the two branches of the centrally symmetric magnetic Radon construction in the source. We make explicit the noncircular requirement implicit in seeking coexistence beyond the disk example. The original question asks for a construction. An impossibility theorem would also answer it. Neither isolated periodic orbits nor examples at different fields would suffice.

We use $R=1$ below by scaling lengths. Write $r(\theta)$ for the polar radius, $b=\min r$ and $a=\max r$. Polar angles in radians can replace arclength in measuring turns.

\newpage

# Which hypotheses matter?

Bialy constructs noncircular examples near disks for the branches separately (Theorem 1.1 and Sections 7–13). One cannot simply combine the two constructions: they recover a boundary as output. His Theorem 1.2 concerns an additional matching rotational symmetry of the table, here a quarter turn, with further conditions. A half turn alone does not supply that symmetry.

An entire invariant curve at a rational rotation is a strong requirement. Every initial impact point must belong to the family. The reflection angle may depend on position. We do not assume the two families have the same underlying polygons or the same impact partners.

**Results proved below, for review.** Suppose there is coexistence.

1. Every critical radius has a perpendicular critical partner. On a noncircle the pair must have radii $a,b$ in some order. All boundary pairs satisfy two explicit action bounds, and either bound is attained with a suitable partner at any given point.
2. For every fixed $0<a_0<1$ there is $\eta>0$ such that $a\le a_0$ and $a/b<1+\eta$ imply a disk. This remains uniform as $a$ tends to zero in the scaled units. The p
[... 6218 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:45:06

````
command:
cd /WORK/PC-9011259; sed -n 130,215p dl/repo/proof.md; python3 -I /TOOLS/read_paper.py 2610.33782 | head -60

description:
Read the rest of the reduction and the paper headings
````

### TOOL RESULT  2026-12-28T07:45:06

````
$$
The increasing lift $s\mapsto f^2(s)-jP_0/2$ is an involution, hence the identity. Thus the third vertex is $-A$ and the fourth is $-B$. Since $f$ increases, $f(s)-s$ is below $P_0/2$ for $j=1$ and above $P_0/2$ for $j=3$: applying $f$ would otherwise contradict $f^2(s)=s+jP_0/2$.

Consequently the former graph follows the polygon in positive order. The latter follows it in the opposite order, adding a full turn whenever required by the positive lift. All individual arcs in both cases still turn counterclockwise. The reasoning uses a symmetry of order two, not an assumption of order four.

\newpage

# Two envelopes of the same shape

Take boundary points $A,B$ of polar angles $\theta$ and $\theta+\pi/2+z$ with $|z|<\pi/2$. Put $x=|A|$, $y=|B|$,
$$
 s=x^2+y^2,\qquad w=2xy\sin z,\qquad D=xy\cos z .
$$
From now on $s$ is the squared-radius sum. Define
$$
 S=H(s+w)+H(s-w),\qquad F_\pm(x,y,z)=S\pm D.
$$
Both are even in $z$. For $A,B,-A,-B$ the sum of the four actions is $2F_-$. For $A,-B,-A,B$ it is $2F_+$. These competitors have lift increments one and three perimeters, respectively.

It follows from page 7 that under coexistence there are constants $C_\pm$ with
$$
                F_\pm(x,y,z)\le C_\pm
$$
for every such pair. For each $A$ there is equality with some $B$ for the plus sign, and equality with a possibly different $B$ for the minus sign. In the plus case we took the negative of the actual next vertex as $B$.

We refer to equality pairs as contacts for the corresponding sign. No assertion is made that the contact maps are inverses of each other. The two functions differ by twice the same determinant $D$, a fact we exploit even for very weak fields.

\newpage

# Perpendicular partners at extrema

Let the actual first two vertices of a graph orbit be $A,Q$, with outward normals $n_A,n_Q$ and positive tangents $v_A,v_Q$. Denote the outgoing angles by $d,e$. At $A$ the centers on the preceding and following flights are
$$
             A-\cos d\, n_A\ \pm\ \sin d\,v_A ,
$$
respectively. This follows by adding the left rotation of the velocity to the position and using reflection. The analogous formulas hold at $Q$. The following center at $A$ is the preceding center at $Q$. The preceding center at $A$ is the negative of the following one at $Q$, by the antipodal itinerary and the unique short arcs.

Adding and subtracting these relations yields
$$
 A-\cos d\,n_A=\sin e\,v_Q,\qquad
 Q-\cos e\,n_Q=-\sin d\,v_A .
$$
If $r'(\theta)=0$ at $A$, then $A$ is parallel to $n_A$. Since $\sin e>0$, the first relation forces $n_A\perp n_Q$. The second forces $Q$ parallel to $n_Q$. The normals point radially outward at these points since the origin is inside.

Thus on **both** graphs the partner used in page 9 must lie on the same perpendicular ray at a critical radius. The calculation is also a direct collision-space version of the normal identities in Bialy, Section 6.

\newpage

# Fixing the two constants

At every critical radius $x$ with perpendicular partner $y$,
$$
          C_\pm=2H(x^2+y^2)\pm xy .
$$
Thus $x^2+y^2$ and $xy$ are fixed, since $H$ is strictly increasing on $(0,4)$. These two numbers determine the unordered pair. If the table is not circular, both $a$ and $b$ occur as critical radii and differ, so the common pair is exactly $\{a,b\}$. In particular
$$
       C_\pm=2H(a^2+b^2)\pm ab .
$$
A minimum is followed after angle $\pi/2$ by a maximum. There are no critical radii other than the extreme values. At any plus contact, subtraction of the minus inequality gives
$$
                     D\ge ab,\qquad S\le2H(a^2+b^2).
$$
At minus contacts the inequalities reverse.

As another necessary check, the disk tangent at the minimum must strictly contain the perpendicular maximum. Hence
$$
                 a^2+(1-b)^2<1 .
$$
In particular not every rectangle of possible radii is interesting for testing these conclusions. The box on page 1 satisfies this preliminary test throughout. One can realize each such pair of radii 
[... 3316 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:45:11

````
command:
cd /WORK/PC-9011259; P="python3 -I /TOOLS/read_paper.py 2610.33782"; F=/PAPERS/2610.33782.txt; sed -n 76,125p $F | cut -c1-900; grep -n "^## 14" -A28 $F | cut -c1-700; python3 - <<'E'
import json
d=json.load(open('input/problem.json'));print({k:(str(v)[:900]) for k,v in d.items()})
E

description:
Read the theorem statements, open questions and problem text
````

### TOOL RESULT  2026-12-28T07:45:11

````
###### Theorem 1.1 .

There exists an infinite functional family of convex centrally-symmetric curves (parameterized by a function of one variable) which are close to circles and satisfy the so-called magnetic Radon property, i.e. have a rotational invariant curve (i.e. not null homotopic on the phase cylinder) consisting of 4-periodic orbits of rotation number $1/4$ or $3/4$.

In the sequel we shall explain why we call this property magnetic Radon.

For some of our results we shall require even weaker magnetic field as we specify below.
We don’t know if this requirement is essential indeed.

The following example is helpful.

Example.
Consider a curve $\gamma$ of constant width $D$. Then there is an invariant curve of ordinary Birkhoff billiard consisting of the diameters of $\gamma$. Hence for the Birkhoff magnetic billiard in $\gamma$ there exists an invariant curve of 2-periodic orbits.

Indeed, for any convex curve $\gamma$ for any chord that is orthogonal to $\gamma$ this chord leads to a two periodic trajectory of magnetic billiard (see Fig. 1 )

Figure 1 . Any orthogonal chord for Birkhoff billiard inside $\gamma$ leads to a magnetic 2-periodic orbit for any $R>\rho_{max}$.

Notice that in this example if $\gamma$ is centrally symmetric then it is necessarily a circle.
In this paper we prove the following rigidity result.

###### Theorem 1.2 .

Let $\gamma$ be a closed convex curve that is invariant under the rotation by $\frac{2\pi}{k},k\geq 2$. Assume that either $\gamma$ is close enough to a circle of radius $r,r<R$, or $R>c\rho_{\max}$, where $c=\sqrt{2}$ if $k$ is even, and $c=2\sqrt{2}$ if $k$ is odd.

If the Birkhoff magnetic billiard map inside $\gamma$ has a rotational invariant curve of $k$-periodic points, then $\gamma$ is a circle.

Notice that this type of result is known for other (non-magnetic) billiard models [ 7 ] . In [ 7 ] it is related to number-theoretic properties of a transcendental equation.
Our proof for magnetic billiard relies on the non-standard generating function for dual outer magnetic billiard (see Section 4 ). This approach allows to avoid all arithmetic issues.

Plan of the paper is as follows:

Section 2 gives a needed background on inner and outer magnetic billiards and the duality between them.

In Sections 3 and 4 we find standard and non-standard generating functions for outer billiards.

Section 5 gives a proof of Theorem 1.2 with the help of non-standard generating function.

Section 6 gives necessary and sufficient condition on the magnetic Radon property in terms of the support function $h$ and $t,s$.

In Section 7 we derive the system of ODEs governing the magnetic Radon property and estimate the solutions in Section 8 .

We discuss symmetry property of $\delta$ and geometric examples in
Section 9 .

We study the solutions of this system in Sections 10 , 11 and deduce the main Theorem 1.1 from Theorem 11.3 .

Theorem 11.3 is proved in Section 13 by a topological argument. This argument uses the conservation of action $\mathcal{A}$ along the solutions of the system of ODEs, which is proven in Section 12 .

The last Section 14 contains some open questions.
1190:## 14. Open questions
1191-
1192-1. In our construction we always separate between the cases of rotation numbers $1/4$ and $3/4$. Can one find a construction producing billiard tables with coexisting invariant curves of rotation numbers $1/4$ and $3/4$?
1193-
1194-2. Find non-circular examples with invariant curves of rotation number $1/3$ and $2/3$.
1195-
1196-3. Our construction gives magnetic Radon curves close enough to a circle.
1197-It is not clear how this restriction can be relaxed.
1198-
1199-4. An alternative approach to the construction of magnetic Radon curves could be via the horizontal curves of some differential system, like it was done for other billiards: [ 2 ] (for Birkhoff billiard), [ 14 ] (for outer billiard) and [ 13 ] (for the so-called 4-th billiard). It would be interesting to develop this approa
[... 2141 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:49:47

````
command:
cd /WORK/PC-9011259
cat >> notes.md <<'E'
## PROOF DETAILS (settled 07:55)
- r increasing on [0,T], T<=pi/2 only (T first max after a min 0 with r>b right after). Not "exactly pi/2": six-fold pattern Z_a=Z_b+pi/2 possible. F needs only phi(b)=0, phi(a)=T-pi/2<=0, phi>0 near b. K needs only r(0)=b, r(pi/2)=a, IVT point theta1; partner side z any sign: |z'|<|z|+th.
- At A with r'>0 plus contact has z<0 (F_+x>0, F_+z has sign of -z).
- Clipped contact fn m+g sin m+max(D,D0) strictly increasing on m in [n,pi] (D D_m=sin m(G+g e)>0). => program must check G>0 and sin m>0 at the root.
- Lemma W (range of w): along S=S0, (1/2)dD^2/dg=(G cos m-e)(g+cos m)/(1+g cos m), G cos m-e=sin^2 m-x^2. true contact has m_c<pi/2 because 1-g cos m=(x^2+y^2)/2<1. If T<0 at w_f and contact at larger N: first zero N1 upward => m1>=pi/2 => last N2 with m=pi/2: T(N2)>=0 gives D0<=g=S0-pi/2<K0 k contradiction (i>sin i cos i, m0=pi/2-i), T<0 gives m increasing in N, contradiction.
- S'-S0 identity, (sm^2-x^2)(sm^2-y^2)=D^2-G^2 sm^2, delta: Gm-ke1=delta(1+c/g), Lambda integral: right Riemann sum lower bound for both signs of omega.
- F: |mu'|<=cK kk q|L| 2/(sn(1+sr)) by trapezoid(concave sin); cub coefficient 1/6 with |L|smf.
- alpha in {0,bd}. alpha_E=b 2d/(1+d).
E
sed -n 1,24p work/ia.py

description:
Save the proof details and view interval primitives
````

### TOOL RESULT  2026-12-28T07:49:47

````
import numpy as np
EPS=3e-16;TINY=1e-300
np.seterr(all='ignore')
def dn(x): return x-(np.abs(x)*EPS+TINY)
def up(x): return x+(np.abs(x)*EPS+TINY)
def fix(lo,hi): return np.where(np.isnan(lo),-np.inf,lo),np.where(np.isnan(hi),np.inf,hi)
def imul(al,ah,bl,bh):
    a=al*bl;b=al*bh;c=ah*bl;d=ah*bh
    return fix(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
class J:
    """interval value (row 0) with interval partial derivatives (rows 1..m), vectorised over boxes"""
    __slots__=('l','h')
    def __init__(s,l,h): s.l=l;s.h=h
    @property
    def lo(s): return s.l[0]
    @property
    def hi(s): return s.h[0]
    @staticmethod
    def var(lo,hi,i,m):
        n=len(lo);l=np.zeros((m+1,n));l[0]=lo;h=np.zeros((m+1,n));h[0]=hi
        if m: l[i+1]=1;h[i+1]=1
        return J(l,h)
    def const(s,lo,hi=None):
        l=np.zeros_like(s.l);h=np.zeros_like(s.l);l[0]=lo;h[0]=lo if hi is None else hi;return J(l,h)
````

### TOOL CALL Bash  2026-12-28T07:53:03

````
command:
cd /WORK/PC-9011259
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: a centrally symmetric magnetic billiard table (R > max rho) that carries invariant circles of
four-periodic states of both rotation numbers 1/4 and 3/4 is a circle.

Run:  python3 -I verify.py            (one core, numpy and mpmath)
      python3 -I verify.py --jobs 8   (same work, spread over processes)

Notation follows proof.md.  Everything called a cover is a branch and bound proof in outward rounded interval
arithmetic: a box is accepted only when the interval bound proves the stated inequality for all its points.
Floating point guesses (class V) only choose auxiliary points.  They are never trusted."""
import sys, time
from fractions import Fraction as Fr
from types import SimpleNamespace as NS
import numpy as np
np.seterr(all='ignore')
# ------------------------------------------------------------------ outward rounded interval arithmetic
EPS, TINY = 3e-16, 1e-300
def dn(x): return x - (np.abs(x)*EPS + TINY)
def up(x): return x + (np.abs(x)*EPS + TINY)
def fix(lo, hi): return np.where(np.isnan(lo), -np.inf, lo), np.where(np.isnan(hi), np.inf, hi)
def imul(al, ah, bl, bh):
    a, b, c, d = al*bl, al*bh, ah*bl, ah*bh
    return fix(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
class J:
    """row 0: interval value.  rows 1..m: intervals for the partial derivatives.  columns: boxes"""
    __slots__ = ('l', 'h')
    def __init__(s, l, h): s.l, s.h = l, h
    @staticmethod
    def var(lo, hi, i, m):
        l = np.zeros((m+1, len(lo))); h = l.copy(); l[0], h[0] = lo, hi
        if m: l[i+1] = h[i+1] = 1
        return J(l, h)
    def const(s, lo, hi=None):
        l = np.zeros_like(s.l); h = np.zeros_like(s.l); l[0] = lo; h[0] = lo if hi is None else hi; return J(l, h)
    def __add__(s, o):
        if isinstance(o, J): return J(*fix(dn(s.l+o.l), up(s.h+o.h)))
        l, h = s.l.copy(), s.h.copy(); l[0] = dn(l[0]+o); h[0] = up(h[0]+o); return J(l, h)
    __radd__ = __add__
    def __neg__(s): return J(-s.h, -s.l)
    def __sub__(s, o): return s + (-o)
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, J):
            a, b = s.l*o, s.h*o; return J(*fix(dn(np.minimum(a, b)), up(np.maximum(a, b))))
        l, h = imul(s.l[:1], s.h[:1], o.l, o.h)
        if len(l) > 1:
            l2, h2 = imul(s.l[1:], s.h[1:], o.l[:1], o.h[:1]); l[1:] = dn(l[1:]+l2); h[1:] = up(h[1:]+h2); l, h = fix(l, h)
        return J(l, h)
    __rmul__ = __mul__
    def chain(s, vl, vh, dl, dh):
        """compose with a function whose value lies in [vl,vh] and whose derivative lies in [dl,dh]"""
        l, h = np.empty_like(s.l), np.empty_like(s.l); l[0], h[0] = fix(vl, vh)
        if len(l) > 1: dl, dh = fix(dl, dh); l[1:], h[1:] = imul(s.l[1:], s.h[1:], dl[None], dh[None])
        return J(l, h)
    def inv(s):
        a, b = s.l[0], s.h[0]; ok = (a > 0) | (b < 0)
        vl, vh = np.where(ok, dn(1/b), -np.inf), np.where(ok, up(1/a), np.inf)
        ql, qh = imul(vl, vh, vl, vh); ql = np.where(ok, np.maximum(ql, 0), 0); return s.chain(vl, vh, -qh, -ql)
    def __truediv__(s, o): return s*(o.inv() if isinstance(o, J) else s.const(float(o)).inv())
    def __rtruediv__(s, o): return s.inv()*o
    def sq(s):
        a, b = s.l[0], s.h[0]; m = np.maximum(np.abs(a), np.abs(b)); z = np.where((a <= 0) & (b >= 0), 0, np.minimum(np.abs(a), np.abs(b)))
        return s.chain(np.maximum(dn(z*z), 0), up(m*m), 2*a, 2*b)
    def sqrt(s):
        """square root of max(value,0). the derivative is unbounded when the interval touches 0"""
        a, b = np.maximum(s.l[0], 0), np.maximum(s.h[0], 0); vl, vh = np.maximum(dn(np.sqrt(a)), 0), up(np.sqrt(b))
        return s.chain(vl, vh, np.maximum(dn(.5/vh), 0), np.where((s.l[0] > 0) & (vl > 0), up(.5/vl), np.inf))
    def pos(s):
        """max(value,0) with a generalised gradient"""
        l, h = s.l.copy(), s.h.copy(); neg = s.h[0] <= 0; mix = (s.l[0] < 0) & ~neg
        if len(l) > 1:
            l[1:] = np.where(neg, 0, np.where(mix, np.minimum(l[1:], 0), l[1:])); h[1:] = np.where(neg, 0, np.where(mix, np.maximum(h[1:], 0), h[1:]))
        l[0] = np.maximum(l[0], 0); h[0] = np.maximum(h[0], 0); return J(l, h)
class V(np.ndarray):
    """plain floating point arrays with the same method names, used for guesses only"""
    def sq(s): return s*s
    def sqrt(s): return np.sqrt(np.maximum(s, 0))
    def pos(s): return np.maximum(s, 0)
    def const(s, x): return (np.zeros(s.shape)+x).view(V)
class One:
    """the constant 1 as scale factor (regions without rescaling)"""
    def __mul__(s, o): return o
    def sq(s): return s
ONE = One()
def series(z, co, rlo, rhi):
    """z in [0,1.2]: co[0]-co[1] z+co[2] z^2-..., each 1/co an integer, tail coefficient in [rlo,rhi]"""
    r = J(np.full_like(z.l, dn(rlo)), np.full_like(z.l, up(rhi)))
    for n in co[::-1]: v = 1./n; r = J(np.full_like(z.l, dn(v)), np.full_like(z.l, up(v))) - z*r
    return r
def ser3(z, co, dco, rem, drem):
    """value and derivative of an alternating series in z=max(z,0). boxes reaching beyond 1.2 are marked invalid"""
    zz = J(np.maximum(z.l[:1], 0), np.maximum(z.h[:1], 0)); bad = ~(z.h[0] <= 1.2)
    v, d = series(zz, co, 0., rem), -series(zz, dco, 0., drem); r = [v.l[0], v.h[0], d.l[0], d.h[0]]
    for i in range(4): r[i] = np.where(bad, -np.inf if i % 2 == 0 else np.inf, r[i])
    return z.chain(*r)
def cossinc(z):
    """cos(sqrt z) and sin(sqrt z)/sqrt z"""
    if isinstance(z, V): m = np.sqrt(np.maximum(z, 0)); return np.cos(m), np.sinc(m/np.pi).view(V)
    c = ser3(z, (1, 2, 24, 720, 40320), (2, 12, 240, 10080), 1/3628800, 1/725760)
    s = ser3(z, (1, 6, 120, 5040, 362880), (6, 60, 1680, 90720), 1/39916800, 1/7983360)
    return c, s
def s3f(z):
    """(1-sin(sqrt z)/sqrt z)/z"""
    if isinstance(z, V): m = np.sqrt(np.maximum(z, 1e-6)); return ((1-np.sinc(m/np.pi))/(m*m)).view(V)
    return ser3(z, (6, 120, 5040, 362880), (120, 2520, 120960), 1/39916800, 1/9979200)
def absmax(f): return np.maximum(np.abs(f.l[1:]), np.abs(f.h[1:]))
def mvf(f, m, rad):
    """lower bound over the box: natural bound or mean value form (value at centre minus sum |derivative|*radius)"""
    s = m.l[0].copy(); g = absmax(f)
    for i, r in enumerate(rad): s = dn(s - up(g[i]*r))
    return np.maximum(f.l[0], np.where(np.isnan(s), -np.inf, s))
def mvfu(f, m, rad): return -mvf(-f, -m, rad)
# ------------------------------------------------------------------ parameters (m0, kappa)
def build(sg, snh, c, sc, Kh, lamh, omh, kh, fr, sn2):
    sg2 = sg.sq(); lam = sg2*lamh; ka = 1-lam; K = sg2*Kh; d = ka*c
    return NS(sg=sg, sg2=sg2, snh=snh, snh2=snh.sq(), sn2=sn2, c=c, sc=sc, Kh=Kh, K=K, lamh=lamh, lam=lam, ka=ka, d=d, omh=omh, kh=kh, k2h=omh*(1+d), fr=fr)
def base(vs, ch):
    """A: (sn,kappa).  B: (sqrt c,kappa).  P: sqrt c=r b, 1-kappa=r^2(1-b^2)."""
    a, b = vs[0], vs[1]
    if ch == 'A': snh = a; sn2 = a.sq(); lam = 1-b; c = (1-sn2).sqrt(); sc = c.sqrt(); K = sn2/(1+c)
    else:
        sc = a if ch == 'B' else a*b; lam = 1-b if ch == 'B' else a.sq()*((1-b)*(1+b))
        c = sc.sq(); sn2 = (1-c)*(1+c); snh = sn2.sqrt(); K = 1-c
    ka = 1-lam; om = lam+ka*K; k = (om*(1+ka*c)).sqrt()
    return build(ONE, snh, c, sc, K, lam, om, k, snh*(1+ka)/(k+snh), sn2)
def sbase(sg, rh, b):
    """corner: r=sg*rh, sn=r b, 1-kappa=r^2(1-b^2)/2. hatted quantities are divided by sg or sg^2"""
    snh = rh*b; snh2 = snh.sq(); sn2 = sg.sq()*snh2; c = (1-sn2).sqrt(); lamh = rh.sq()*((1-b)*(1+b))*.5; ka = 1-sg.sq()*lamh
    om1 = ((1-b)*(1+b))*.5+ka*b.sq()/(1+c); kh1 = (om1*(1+ka*c)).sqrt()
    return build(sg, snh, c, c.sqrt(), snh2/(1+c), lamh, rh.sq()*om1, rh*kh1, b*(1+ka)/(kh1+b), sn2)
# ------------------------------------------------------------------ plus contacts (Lemma 5 of proof.md)
def prep(b, X, w, a2h):
    """a2h=(1-2w)/sg^2"""
    q = (1-X)*(1+X); iX = 1/((1-X)+b.lam*X); N = w*iX; kdq = b.ka*b.d*q
    return NS(X=X, q=q, iX=iX, N=N, kdq=kdq, w=w, a2h=a2h, g=1-b.K*(kdq*N), T0=a2h-b.Kh-2*w*(b.ka*X*b.snh2*iX))
def phi(M, b, p):
    rho = p.kdq*(b.sg2*M)/(1+b.c); m2 = b.sn2*rho.sq(); C1, S1 = cossinc(m2); C2, S2 = cossinc(m2*.25)
    smr = C1+b.c*rho*S1; DD = (C2+(b.c*rho*S2)*.5)*S2; DS = (b.c*C2-(b.sn2*rho*S2)*.5)*S2
    MD = M*DD; df = (1+p.g)*MD-b.Kh*p.N; Sig = b.c*p.N+p.g*(b.sg2*MD); su = 2*Sig-b.sg2*df
    T = p.T0+2*MD*(1+p.g*b.d*p.X)-p.kdq*df*su; Tp = T.pos(); D = (b.k2h+p.kdq*Tp).sqrt()
    return (p.N*b.snh2*smr-Tp*(b.snh/(D+b.kh)))/(1+DS), NS(smr=smr, MD=MD, Sig=Sig, T=T, D=D, GK=1-p.kdq*(p.N-b.sg2*MD))
def guess(b, p, phi=phi):
    """floating point root of M=phi(M) by bracketed Newton steps"""
    f = lambda M: np.asarray(M-phi(M.view(V), b, p)[0]); M = np.zeros(np.broadcast(p.N, b.c).shape); lo, hi = M-np.inf, M+np.inf
    for _ in range(15):
        e = 1e-7*(1+np.abs(M)); v = f(M); lo = np.where(v <= 0, M, lo); hi = np.where(v >= 0, M, hi); new = M-v/((f(M+e)-v)/e)
        bad = ~((new >= lo) & (new <= hi) & np.isfinite(new)); mid = .5*(lo+hi); mid = np.where(np.isfinite(mid), mid, np.where(np.isfinite(hi), hi-1, lo+1)); M = np.where(v == 0, M, np.where(bad, mid, new))
    return M
def sub(ns, f): return NS(**{k: f(v) if isinstance(v, J) else v for k, v in ns.__dict__.items()})
def solve(b, p, pad, M0, phi=phi):
    """interval Newton enclosure of the root of M=phi(M), with implicit derivatives. ok: existence and uniqueness in the enclosure"""
    m = len(b.c.l)-1; l, h = M0-pad, M0+pad; ok = np.zeros(len(M0), bool); z = np.zeros_like(b.c.l[:1])
    v0 = lambda x: J(x.l[:1], x.h[:1]); ext = lambda x: J(np.vstack([x.l, z]), np.vstack([x.h, z]))
    b0, p0 = sub(b, v0), sub(p, v0); b1, p1 = sub(b0, ext), sub(p0, ext)
    for it in range(4):
        mc = .5*(l+h); f0, _ = phi(J(mc[None], mc[None]), b0, p0); f1, _ = phi(J.var(l, h, 0, 1), b1, p1)
        den = J(dn(1-f1.h[1:]), up(1-f1.l[1:])); pos = den.l[0] > 0
        nw = J(dn(f0.l-mc), up(f0.h-mc))/den+mc; nl, nh = nw.l[0], nw.h[0]; ok |= pos & (nl > l) & (nh < h); fin = np.isfinite(nl) & np.isfinite(nh)
        l = np.where(ok, np.maximum(l, nl), np.where(fin, np.minimum(nl, mc-pad)-.2*pad, l-pad)); h = np.where(ok, np.minimum(h, nh), np.where(fin, np.maximum(nh, mc+pad)+.2*pad, h+pad))
    l, h = np.where(ok, l, -np.inf), np.where(ok, h, np.inf)
    if m == 0: return J(l[None], h[None]), ok
    f, _ = phi(J.var(l, h, m, m+1), sub(b, ext), sub(p, ext)); den = J(dn(1-f.h[-1:]), up(1-f.l[-1:])); ok = ok & (den.l[0] > 0); iv = den.inv()
    gl, gh = imul(f.l[1:-1], f.h[1:-1], iv.l, iv.h); return J(np.vstack([l[None], gl]), np.vstack([h[None], gh])), ok
def contact(b, X, w, a2h, pad, M0):
    p = prep(b, X, w, a2h); M, ok = solve(b, p, pad, M0); _, f = phi(M, b, p); f.__dict__.update(p.__dict__); f.M = M
    return f, ok & (f.GK.l[0] > 0) & (f.smr.l[0] > 0)          # G>0 and sin m>0: the root is the geometric one
# ------------------------------------------------------------------ two step inequality (Lemmas 8 and 9)
def tail(b, w):
    """right Riemann sum of the integral in Lemma 8, and sin m / sn - like factor"""
    cw = b.c*w; Kw = b.K*w; cc = b.c*cw/(1+b.c); A = 0
    for t in (.25, .5, .75, 1.): A = ((1-Kw*t)/(1+cc*t)).sqrt()+A
    return cw, A*.25, b.snh*(1+cc).sqrt()
def step1(b, rh, X1, s1):
    """pair (maximum, point X1) with D'/K=sg*Dh. returns b1,b2, lamh+c w, Dh.  s1=sin(theta)/sg"""
    o = b.c.const(1.); eta, eta1 = o*(.5*(1+X1)), o*(.5*(1-X1)); Dh = ((1+b.d)*(b.sg2*b.omh+2*b.d*eta)).sqrt()*s1
    e1 = b.d*eta1; Gm = (e1.sq()+b.sg2*Dh.sq()).sqrt(); ke = b.ka*eta; ke1 = eta1+b.lam*eta; KG = b.K*Gm
    g = (KG+(KG.sq()+4*b.c*(1-b.K*ke)).sqrt())*.5; cm = (1-b.K*ke)/g
    wh = (1+cm)*(Dh.sq()-(b.omh-ke*b.Kh)*(e1+ke1))/((Gm+ke1)*(1+b.c/g)*g); cw, A, smh = tail(b, b.sg2*wh)
    Q = (2*ke1-b.lam+cw)/(Dh+Gm*smh); return b.fr-b.snh*Q, wh*(A-b.snh*Q), b.lamh+b.c*wh, Dh
def step2(b, rh, f, th, sw, cs):
    """pair (maximum, plus partner of X1). value multiplied by sg^-1. cs=(cos theta, sin(theta)/sg). sw=sqrt(w)"""
    eta = (1-f.X)*.5+b.ka*f.q*f.Sig; s3 = b.Kh*f.N-f.g*f.MD; a1 = b.lamh*f.iX
    e1h = (1+f.X)*.5*(a1+f.a2h-b.sg2*(a1*f.a2h))+b.ka*f.q*s3                 # (1-eta)/sg^2
    ph = b.ka*f.q.sqrt()*f.smr*sw*b.sc*((1+b.c)*(1+f.g)*f.iX).sqrt()         # A.B/K
    Dh = ((1+b.d)/(1+b.d*f.X)).sqrt()*(f.D*cs[0]-ph*cs[1])
    sg, sg2 = b.sg, b.sg2; de = b.d*e1h; k1 = e1h+b.lamh*eta; Gh = ((sg*de).sq()+Dh.sq()).sqrt(); ke = b.ka*eta; KG = b.K*(sg*Gh)
    g = (KG+(KG.sq()+4*b.c*(1-b.K*ke)).sqrt())*.5; cm = (1-b.K*ke)/g
    w1 = (1+cm)*(Dh.sq()-sg2*((b.omh-ke*b.Kh)*(de+k1)))/((Gh+sg*k1)*(1+b.c/g)*g); cw, A, smh = tail(b, sg*w1)
    Q = (sg2*(2*k1-b.lamh)+sg*(b.c*w1))/(Dh+sg*(Gh*smh)); return b.fr-b.snh*Q, w1*(A-b.snh*Q), sg*b.lamh+b.c*w1, Dh
def val(b, r, second): return (b.sg*(b.lamh*r[0]) if second else b.lamh*r[0])+b.c*r[1]
def good(b, bm, r, rm, rad, second):
    v = mvf(val(b, r, second), val(bm, rm, second), rad) > 0
    v |= (mvf(r[0], rm[0], rad) > 0) & (mvf(r[1], rm[1], rad) > 0)
    return v & (mvf(r[2], rm[2], rad) >= 0) & (mvf(r[3], rm[3], rad) > 0)
def trig(half, like):
    """cos and sin of 2*half, half an array of floats in [0,1]"""
    c, s = cossinc(like.const(half).sq()); s = s*like.const(half); return c.sq()-s.sq(), 2*(s*c)
# ------------------------------------------------------------------ region F: comparison with the ellipse (Lemma 10)
def ellipse(b, f, z, om):
    """returns the normalised F_-(x',y,D1)-C_- (lower bound after subtracting cub), D1>0, sin m' >= x', sin m' >= y"""
    c, sn, K, ka, d, k, X, q = b.c, b.snh, b.K, b.ka, b.d, b.kh, f.X, f.q; kk = ka.sq(); iD = 1/(1+d*X)
    h = 1/(ka*(1+X)+om); kh = ka*h; ct2 = 1/(1+kh.sq()*q); h1 = h*(1-X*kh)*ct2; sh = h1+f.Sig; r = h1-f.Sig
    pi = f.smr*z*b.sc*((1+c)*(1+f.g)*f.iX).sqrt(); P = (pi+h*(f.kdq*pi+k*f.D)*iD).sq()*ct2
    G = ((1+f.kdq*sh).sq()-kk*q*P).sqrt(); gam = (2*c*sh+kk*c.sq()*q*sh.sq()-P)/(G+1); e1 = 2*X*ka*r+kk*q*r.sq()-1
    D1 = (G.sq()-d.sq()*(1+q*e1)).sqrt()
    R = (e1*(1+k)-kk*gam-kk*(gam*(G+1)-c.sq()*e1)/(D1+k))/((G+D1)*(1+k))
    j = (K.sq()*G.sq()+4*c*(1-K*kk*q*sh)).sqrt(); nt = (gam+(K*gam*(G+1)-4*c*sh)/(j+1+c))*-.5
    g1 = 1-K*kk*q*nt; L = (sh-nt)/g1; ccm = 2*c-c*K*kk*q*L; sr = (1+c*kk*q*L*ccm/(1+c)).sqrt(); Ls = L*2/(1+sr)
    v = gam/(1+sn)+sn*R+sh-(g1+c)*kk*q*Ls.sq()/(2*(1+c))
    Ln = np.maximum(-Ls.l[0], 0); cub = up(up(up(up(.16667*c.h[0]*K.h[0]*1.00001)*up(kk.h[0]*kk.h[0])*up(q.h[0]*q.h[0]))*Ln*Ln*Ln*1.00001)/(1+c.l[0]))
    side = f.D*(1+f.kdq*h*iD)-kk*q*h*(k*pi*iD); uni = kk*q*L*ccm
    return v, cub, side, (1-ka*(X+2*ka*q*h1))+uni, (1-ka*(2*ka*q*f.Sig-X))+uni
OMS = (0., .03, .08, .15, .25, .35, .5, .7, 1., 1.4, 2.)
def fl(x): return np.asarray(x, float).view(V)
def evalF(vs, ch, om, pad, M0):
    b = base(vs, ch); w = vs[3].sq(); f, ok = contact(b, vs[2], w, 1-2*w, pad, M0); return ellipse(b, f, vs[3], om), f.T, ok
def testF(lo, hi, C, rad, ch):
    n, D = lo.shape[1], 4; vc = [fl(x) for x in C]; b = base(vc, ch); w = vc[3].sq(); p = prep(b, vc[2], w, 1-2*w); M0 = guess(b, p); _, f = phi(M0.view(V), b, p); f.__dict__.update(p.__dict__)
    best, om = np.full(n, -np.inf), np.full(n, .5)
    for o in ((OMS if FORCE_OM is None else (FORCE_OM,))):
        vsx = np.asarray(ellipse_f(b, f, vc[3], o)); vsx = np.where(np.isfinite(vsx), vsx, -np.inf); hh = 1/(C[1]*(1+C[2])+o); vsx = np.where(vsx > 0, vsx/(1+hh)**4, vsx)
        om = np.where(vsx > best, o, om); best = np.maximum(best, vsx)
    v, T, ok = evalF([J.var(lo[i], hi[i], i, D) for i in range(D)], ch, om, .01+1.5*(hi-lo).max(0), M0)
    vm, Tm, okm = evalF([J.var(C[i], C[i], i, 0) for i in range(D)], ch, om, np.full(n, .01), M0)
    g = (mvf(v[0], vm[0], rad)-v[1] > 0) & (mvf(v[2], vm[2], rad) > 0) & (mvf(v[3], vm[3], rad) >= 0) & (mvf(v[4], vm[4], rad) >= 0)
    return ok & okm & (g | (mvfu(T, Tm, rad) < 0)), np.where(ok[None], absmax(v[0])*np.array(rad), np.nan)
FORCE_OM = None
def ellipse_f(b, f, z, om):
    """floating point value of the first component of ellipse()"""
    c, sn, K, ka, d, k, X, q = b.c, b.snh, b.K, b.ka, b.d, b.kh, f.X, f.q; kk = ka*ka; iD = 1/(1+d*X)
    h = 1/(ka*(1+X)+om); kh = ka*h; ct2 = 1/(1+kh*kh*q); h1 = h*(1-X*kh)*ct2; sh = h1+f.Sig; r = h1-f.Sig
    pi = f.smr*z*b.sc*np.sqrt((1+c)*(1+f.g)*f.iX); P = (pi+h*(f.kdq*pi+k*f.D)*iD)**2*ct2
    G = np.sqrt((1+f.kdq*sh)**2-kk*q*P); gam = (2*c*sh+kk*c*c*q*sh*sh-P)/(G+1); e1 = 2*X*ka*r+kk*q*r*r-1; D1 = np.sqrt(G*G-d*d*(1+q*e1))
    R = (e1*(1+k)-kk*gam-kk*(gam*(G+1)-c*c*e1)/(D1+k))/((G+D1)*(1+k)); j = np.sqrt(K*K*G*G+4*c*(1-K*kk*q*sh)); nt = -(gam+(K*gam*(G+1)-4*c*sh)/(j+1+c))*.5
    L = (sh-nt)/(1-K*kk*q*nt); return gam/(1+sn)+sn*R+sh-kk*q*L*L/2
def cover(lo, hi, test, limit, scale=(1, 1, .5, 1), chunk=6000, keep=None):
    """bisection until test() accepts every box. returns (number of boxes, True) or (number, False) when the limit is hit"""
    lo, hi = np.array(lo, float).reshape(-1, 1), np.array(hi, float).reshape(-1, 1); D = len(lo); stack = [(lo, hi)]; tot = 0; sc = np.array(scale[:D])[:, None]
    while stack:
        lo, hi = stack.pop()
        if keep is not None: s = keep(lo, hi); lo, hi = lo[:, s], hi[:, s]
        if lo.shape[1] > chunk: stack.append((lo[:, chunk:], hi[:, chunk:])); lo, hi = lo[:, :chunk], hi[:, :chunk]
        n = lo.shape[1]; tot += n
        if n == 0: continue
        if tot > limit: return tot, False
        C = .5*(lo+hi); rad = [up(np.maximum(hi[i]-C[i], C[i]-lo[i])) for i in range(D)]; ok, inf = test(lo, hi, C, rad); r = ~ok
        if r.any():
            l, h, m = lo[:, r], hi[:, r], C[:, r]; wd = (h-l)*sc; inf = inf[:, r]; inf = np.where(np.isfinite(inf).all(0)[None], inf, wd); inf = np.where((h-l) < (h-l).max(0)/64, 0, inf)
            j = inf.argmax(0); k = np.arange(len(j)); l2, h1 = l.copy(), h.copy(); h1[j, k] = m[j, k]; l2[j, k] = m[j, k]; stack.append((np.hstack([l, l2]), np.hstack([h1, h])))
    return tot, True
# ------------------------------------------------------------------ region K: two steps through an intermediate point
THR = np.concatenate([np.linspace(.15, .75, 21), np.linspace(.8, 1.3, 8)]); XS = (0., .25, .5, .75); FORCE_TH = None
def choose(C, ch):
    """floating point choice of X1 and theta (stored as theta/2)"""
    b = base([fl(x) for x in C], ch); n = C.shape[1]; k = b.kh; bv, bx, bt = np.full(n, -9.), np.zeros(n), np.full(n, .1)
    w = np.concatenate([np.linspace(0, .35, 5)[:, None]*np.ones(n), np.maximum(.5-(np.asarray(k)*np.linspace(0, 4, 26)[:, None])**2, 0)]).view(V)
    for X1 in XS:
        X = w.const(X1); p = prep(b, X, w, 1-2*w); M = guess(b, p).view(V); _, f = phi(M, b, p); f.__dict__.update(p.__dict__); sw = np.sqrt(w)
        for t0 in (THR if FORCE_TH is None else (FORCE_TH,)):
            th = t0*k; r1 = step1(b, None, X1, np.sin(th)); r2 = step2(b, None, f, th, sw, (np.cos(th), np.sin(th)))
            v2 = np.where(f.T < -1e-9, 9., np.where((r2[3] <= 0) | (r2[2] < 0) | ~np.isfinite(r2[1]), -9., val(b, r2, True))).min(0)
            v = np.where((r1[2] < 0) | ~np.isfinite(r1[1]), -9., np.minimum(val(b, r1, False), v2/1.5)); u = v > bv
            bx, bt, bv = np.where(u, X1, bx), np.where(u, .5*np.asarray(th), bt), np.maximum(bv, v)
    return bx, bt
WTOP = .54
def wv(v, kd):
    """contact variable: w=v, or w=1/2-v^2. returns w and 1-2w"""
    s = v.sq(); pk = lambda x, y: J(np.where(kd[None], y.l, x.l), np.where(kd[None], y.h, x.h)); return pk(v, .5-s), pk(1-2*v, 2*s)
PIECES = [(0., .25, 0), (.5, WTOP, 0), (0., 2.**-7, 1)]+[(2.**-j, 2.**(1-j), 1) for j in range(2, 8)]
R1, RP2 = .25, .09
def skipped(lo, hi, ch):
    """boxes contained in region C (chart A) or in chart P (chart B)"""
    lam = up(1-lo[1])
    if ch == 'A': return up(up(hi[0]*hi[0])+2*lam) <= R1*R1
    if ch == 'B': return up(up(hi[0]*hi[0])+lam) <= RP2*(1-1e-12)
    return np.zeros(lo.shape[1], bool)
def coverK(ch, cell, limit, cap=60, B=400):
    stack = [(np.array([[cell[0]], [cell[2]]]), np.array([[cell[1]], [cell[3]]]))]; tot = 0
    while stack:
        lo, hi = stack.pop(); s = ~skipped(lo, hi, ch); lo, hi = lo[:, s], hi[:, s]
        if lo.shape[1] > B: stack.append((lo[:, B:], hi[:, B:])); lo, hi = lo[:, :B], hi[:, :B]
        n = lo.shape[1]
        if n == 0: continue
        C = .5*(lo+hi); X1, th = choose(C, ch); rad = [up(np.maximum(hi[i]-C[i], C[i]-lo[i])) for i in (0, 1)]; tot += n
        b, bm = base([J.var(lo[i], hi[i], i, 2) for i in (0, 1)], ch), base([J.var(C[i], C[i], i, 0) for i in (0, 1)], ch)
        ok = good(b, bm, step1(b, None, X1, trig(th, b.c)[1]), step1(bm, None, X1, trig(th, bm.c)[1]), rad, False)
        i = np.concatenate([np.arange(n)]*len(PIECES)); zl, zh, kd = [np.repeat([p[j] for p in PIECES], n) for j in range(3)]; kd = kd.astype(bool); s = ok[i]; i, zl, zh, kd = i[s], zl[s], zh[s], kd[s]
        for dep in range(13):
            if len(i) == 0: break
            if dep == 12: ok[i] = False; break
            zc = .5*(zl+zh); r3 = [r[i] for r in rad]+[up(np.maximum(zh-zc, zc-zl))]; L, H, Z = [lo[0, i], lo[1, i], zl], [hi[0, i], hi[1, i], zh], [C[0, i], C[1, i], zc]; tot += len(i)
            bf = base([fl(Z[0]), fl(Z[1])], ch); wc = np.where(kd, .5-zc*zc, zc).view(V); M0 = guess(bf, prep(bf, fl(X1[i]), wc, 1-2*wc)); R = []
            for lo_, hi_, m, pad in ((L, H, 3, .01+np.maximum((hi-lo)[:, i].max(0), zh-zl)), (Z, Z, 0, np.full(len(i), .01))):
                v = [J.var(lo_[j], hi_[j], j, m) for j in range(3)]; bb = base(v[:2], ch); w, a2 = wv(v[2], kd); f, o = contact(bb, bb.c.const(X1[i]), w, a2, pad, M0)
                R.append((bb, step2(bb, None, f, None, w.sqrt(), trig(th[i], bb.c)), f.T, o))
            g = R[0][3] & R[1][3] & (good(R[0][0], R[1][0], R[0][1], R[1][1], r3, True) | (mvfu(R[0][2], R[1][2], r3) < 0)); u = ~g; i, zl, zh, kd, zc = i[u], zl[u], zh[u], kd[u], zc[u]
            big = np.bincount(i, minlength=n) > cap; ok[big] = False; u = ~big[i]; i, zl, zh, kd, zc = i[u], zl[u], zh[u], kd[u], zc[u]
            i = np.concatenate([i, i]); kd = np.concatenate([kd, kd]); zl, zh = np.concatenate([zl, zc]), np.concatenate([zc, zh])
        if tot > limit: return tot, False
        bad = ~ok
        if bad.any():
            l, h, m = lo[:, bad], hi[:, bad], C[:, bad]; j = (h-l).argmax(0); q = np.arange(len(j)); l2, h1 = l.copy(), h.copy(); h1[j, q] = m[j, q]; l2[j, q] = m[j, q]; stack.append((np.hstack([l, l2]), np.hstack([h1, h])))
    return tot, True
# ------------------------------------------------------------------ region C: rescaled corner
CX1, TAU, S0, S1 = .5, .4, .5, 16.
def evalC(vs, ch, pad, C):
    o = vs[0].const(1.); mk = lambda v, one: {'C1': lambda: (v[0], one, v[1], v[2]), 'C2': lambda: (v[0], v[1], v[2], one), 'C3': lambda: (((1-v[0])*(1+v[0])).sqrt(), v[1], v[2], one), 'S1': lambda: (v[0], one, v[1], one), 'FC': lambda: (v[0], one, v[1], one*(-S0))}[ch]()
    sg, rh, bb, a2h = mk(vs, o); b = sbase(sg, rh, bb); n = len(pad); th = sg*rh*o.const(TAU); c2, s2 = cossinc((th*.5).sq()); cs = (c2.sq()-(th*.5*s2).sq(), rh*o.const(TAU)*(s2*c2))
    if ch == 'S1': return b, step1(b, None, CX1, cs[1]), None, np.ones(n, bool)
    vf = [fl(x) for x in C]; sgf, rhf, bf_, af = mk(vf, vf[0].const(1.)); bf = sbase(sgf, rhf, bf_); wf = (1-sgf.sq()*af)*.5; M0 = guess(bf, prep(bf, vf[0].const(CX1), wf, af))
    w = (1-sg.sq()*a2h)*.5; f, ok = contact(b, o.const(CX1), w, a2h, pad, M0); sw = vs[0]*o.const(.5).sqrt() if ch == 'C3' else w.sqrt(); return b, step2(b, None, f, None, sw, cs), f.T, ok
def testC(lo, hi, C, rad, ch):
    D, n = lo.shape; b, r, T, ok = evalC([J.var(lo[i], hi[i], i, D) for i in range(D)], ch, .02+(hi-lo).max(0)*(.5 if ch == 'C1' else 1), C); bm, rm, Tm, okm = evalC([J.var(C[i], C[i], i, 0) for i in range(D)], ch, np.full(n, .01), C)
    neg = np.zeros(n, bool) if T is None else mvfu(T, Tm, rad) < 0; sec = ch != 'S1'; g = neg if ch == 'FC' else neg | good(b, bm, r, rm, rad, sec); return ok & okm & g, np.where(ok[None], absmax(T if ch == 'FC' else val(b, r, sec))*np.array(rad), np.nan)
CELLSC = [('S1', (0, .25, 0, 1)), ('FC', (0, .25, 0, 1)), ('C1', (0, .25, 0, 1, -S0, 2)), ('C1', (0, .25, 0, 1, 2, S1)), ('C2', (0, .75, 0, .25, 0, 1)), ('C3', (0, .7, 0, .25, 0, 1))]
# ------------------------------------------------------------------ contact range: T<0 at w=0.54 (Lemma 7), the factor c divided out
def phiW(R, b, p):
    r1 = p.kq*(p.N*R)/(1+b.c); z = b.sn2*(b.c*r1).sq(); C1, S1 = cossinc(z); _, S2 = cossinc(z*.25); h = S2.sq()*.5; c = b.c
    DSc = S1-b.sn2*r1*h; z1 = b.sn2*r1.sq(); s3 = s3f(z); e = c*(r1*S1-z1*h); f = c*(r1*h-z1*s3); N = p.N      # sin m/sn=1+c e, DD=1+c f, DS=c DSc
    q1 = (DSc+c-b.sn2*(e+f+c*(e*f)))/(1+c*DSc); Q = c*(N*q1); Sig = c*N+p.g*(N*R*(1+c*f))
    return b.sn2*(1+c*e)/(1+c*DSc), NS(T=1-2*N*q1+2*b.ka*p.X*Sig-p.kq*(Sig-Q)*(Sig+Q), GK=1-p.kq*c*Q, smr=1+c*e)
def setW(c, ka, X, WT):
    N = WT/(1-ka*X); kq = ka.sq()*((1-X)*(1+X)); return NS(c=c, ka=ka, sn2=(1-c)*(1+c)), NS(N=N, X=X, kq=kq, g=1-(1-c)*(c*(kq*N)))
WFACE = .54
def testW(lo, hi, C, rad, ch):
    n = lo.shape[1]; vf = [fl(x) for x in C]; M0 = guess(*setW(*vf, WFACE), phiW); out = []
    for l_, h_, D, pad in ((lo, hi, 3, .02+(hi-lo).max(0)), (C, C, 0, np.full(n, .01))):
        b, p = setW(*[J.var(l_[i], h_[i], i, D) for i in range(3)], WFACE); M, ok = solve(b, p, pad, M0, phiW); f = phiW(M, b, p)[1]; out.append((f.T, ok & (f.GK.l[0] > 0) & (f.smr.l[0] > 0)))
    return out[0][1] & out[1][1] & (mvfu(out[0][0], out[1][0], rad) < 0), np.where(out[0][1][None], absmax(out[0][0])*np.array(rad), np.nan)
def keepW(lo, hi): return ~((lo[2] > 0) & (dn(lo[1]*lo[2]) > .8))
# ------------------------------------------------------------------ the region map
STR = [0, .05, .1, .15, .2, .25, .3, .35, .4, .45, .5, .55, .6, .65, .7, .75, .8, .85, .9]
def kF(s): return .8 if s < .15 else .74 if s < .25 else .66 if s < .4 else .62 if s < .55 else .6 if s < .75 else .56
FS = [(0, .05), (.05, .1), (.1, .15), (.15, .25), (.25, .4), (.4, .55), (.55, .75), (.75, .9)]
def cells():
    F, K = [], []
    for s0, s1 in FS:
        ks = [0, .4, .55]+[x for x in (.65, .7, .75) if x < kF(s0)]+[kF(s0)]; F += [('A', (s0, s1, x, y)) for x, y in zip(ks, ks[1:])]
    for s0, s1 in zip(STR, STR[1:]):
        k = kF(s0); ks = [k, .84 if k == .8 else .8, .88, .95, 1.]; K += [('A', (s0, s1, x, y)) for x, y in zip(ks, ks[1:])]
    for s0, s1 in ((0, .35), (.35, .7)): F += [('B', (s0, s1, 0, .4)), ('B', (s0, s1, .4, .56))]
    for i in range(7): K += [('B', (i/10, (i+1)/10, x, y)) for x, y in ((.56, .7), (.7, .85), (.85, 1.))]
    K += [('P', (x, y, u, v)) for x, y in ((0, .1), (.1, .2), (.2, .3)) for u, v in ((0, .5), (.5, 1.))]
    return F, K
def tiles(rects, xmax, ymin, ymax):
    """exact test that the rectangles (x0,x1,y0,y1) cover [0,xmax]x[ymin(x),ymax(x)] strip by strip"""
    xs = sorted({Fr(v) for r in rects for v in r[:2]} | {Fr(0), Fr(xmax)}); xs = [x for x in xs if x <= Fr(xmax)]
    for u, v in zip(xs, xs[1:]):
        ys = sorted((Fr(r[2]), Fr(r[3])) for r in rects if Fr(r[0]) <= u and v <= Fr(r[1])); at = Fr(ymin(float(u)))
        for y0, y1 in ys:
            if y0 <= at: at = max(at, y1)
        if at < Fr(ymax(float(u))): return False
    return True
def mapcheck():
    F, K = cells(); g = lambda L, ch: [r for c, r in L if c == ch]; one = lambda s: 1; zero = lambda s: 0
    ok = tiles(g(F, 'A')+g(K, 'A'), .9, zero, one) and tiles(g(F, 'B')+g(K, 'B'), .7, zero, one) and tiles(g(K, 'P'), .3, zero, one)
    ok &= tiles([r for c, r in F], .9, zero, zero) and max(r[3] for c, r in F) <= .8 and max(XS) <= .75     # kappa X <= 0.8 for Lemma 7
    ok &= Fr(.7)**4+Fr(.9)**2 >= 1                                                       # charts A and B overlap: c<=0.49 or sn<=0.9
    ok &= Fr(R1)**2 <= Fr(1, 16) and Fr(RP2)*(1-Fr(1e-12)) <= Fr(.3)**2                  # skipped boxes lie in region C or chart P
    ok &= Fr(.75)**2+Fr(.7)**2 >= 1 and Fr(S1) >= 16                                     # corner charts C1, C2, C3 overlap
    P = PIECES; ok &= P[0][1] == .25 and P[1][0] == .5 and min(p[0] for p in P if p[2]) == 0 and max(p[1] for p in P if p[2]) == .5 and tiles([(0, 1, p[0], p[1]) for p in P if p[2]], 1, zero, lambda s: .5)
    return bool(ok) and FZ*FZ > WTOP*(1+1e-9) and WFACE <= WTOP
FZ = .735
# ------------------------------------------------------------------ audit against the definition of the action, 50 digits
def audit(seed=7, n=60):
    import mpmath as mp; mp.mp.dps = 50; rng = np.random.default_rng(seed); one = lambda x: J(np.array([[float(x)]]), np.array([[float(x)]])); bad = []; cnt = 0; worst = mp.mpf(0); nK = nF = nC = 0
    def inside(x, v, what):
        nonlocal cnt; cnt += 1
        if not (mp.mpf(float(x.l[0, 0])) <= v <= mp.mpf(float(x.h[0, 0]))): bad.append(what)
    # primitives, random and extreme arguments
    for _ in range(300):
        a, b = [float(v) for v in rng.normal(size=2)*10.**rng.uniform(-8, 8, 2)]; A, B = one(a), one(b); inside(A*B, mp.mpf(a)*mp.mpf(b), 'mul'); inside(A+B, mp.mpf(a)+mp.mpf(b), 'add'); inside(A/B, mp.mpf(a)/mp.mpf(b), 'div'); inside(A.sq(), mp.mpf(a)**2, 'sq'); inside(A.sq().sqrt(), abs(mp.mpf(a)), 'sqrt')
    for z in [0., 1e-300, 1e-30, 1e-12, 1.2, 1.1999]+list(rng.uniform(0, 1.2, 200))+list(10.**rng.uniform(-14, 0, 100)):
        s = mp.sqrt(mp.mpf(float(z))); v = J.var(np.array([float(z)]), np.array([float(z)]), 0, 1); c, si = cossinc(v); s3 = s3f(v); sn_ = mp.sin(s)/s if z else mp.mpf(1)
        big = z > 1e-12; inside(c, mp.cos(s), 'cos'); inside(si, sn_, 'sinc'); inside(s3, (1-sn_)/mp.mpf(float(z)) if z > 1e-20 else mp.mpf(1)/6-mp.mpf(float(z))/120, 's3')
        if big:
            z_ = mp.mpf(float(z)); d1 = -sn_/2; d2 = (mp.cos(s)-sn_)/(2*z_); d3 = -(d2*z_+1-sn_)/z_**2; row = lambda x: J(x.l[1:], x.h[1:]); inside(row(c), d1, 'dcos'); inside(row(si), d2, 'dsinc'); inside(row(s3), d3, 'ds3')
    H = lambda u: mp.asin(mp.sqrt(u)/2)+mp.sqrt(u*(4-u))/4                                    # definition of the action
    def F(A, B, sign):
        u1, u2 = (B[0]-A[0])**2+(B[1]-A[1])**2, (A[0]+B[0])**2+(A[1]+B[1])**2; return H(u1)+H(u2)+sign*(A[0]*B[1]-A[1]*B[0])
    rot = lambda A, t: (A[0]*mp.cos(t)-A[1]*mp.sin(t), A[0]*mp.sin(t)+A[1]*mp.cos(t)); tries = 0
    while (nK < n or nF < n or nC < n) and tries < 40*n:
        tries += 1; mode = tries % 3
        if mode == 2: r_, b_ = float(10.**rng.uniform(-3, -.6)), float(rng.uniform(.05, 1)); sn, lam = mp.mpf(r_)*b_, mp.mpf(r_)**2*(1-mp.mpf(b_)**2)/2; ka = 1-lam
        else: sf, kf = float(rng.uniform(.03, .97)), float(rng.uniform(.6, .97) if mode else rng.uniform(.05, .8)); sn, ka = mp.mpf(sf), mp.mpf(kf)
        c = mp.sqrt(1-sn**2); K = sn**2/(1+c); d = ka*c; a, b = mp.sqrt(K*(1+d)), mp.sqrt(K*(1-d)); P0, P1 = (a, mp.mpf(0)), (mp.mpf(0), b); Cp, Cm = F(P0, P1, 1), F(P0, P1, -1)
        Xf = [.0, .25, .5, .75][rng.integers(4)] if mode == 1 else .5 if mode == 2 else float(rng.uniform(-.95, .95)); X = mp.mpf(Xf); x = mp.sqrt(K*(1+d*X)); q = 1-X**2
        # a plus contact is found from the definition: partner y at offset u, F_+=C_+, with y solved for a random offset
        wf = float(rng.uniform(.01, .49)) if mode < 2 else .5-r_**2*float(rng.uniform(.05, min(8, .49/r_**2)))/1.; N = mp.mpf(wf)/(1-ka*X); cosn = 1-K*ka*d*q*N
        def pair(m):
            e_ = x**2-1+cosn*mp.cos(m); y2 = x**2-2*e_; pp = mp.sin(m)*mp.sqrt(1-cosn**2)
            if y2 <= 0 or pp >= x*mp.sqrt(y2): return None
            y = mp.sqrt(y2); u = mp.asin(pp/(x*y)); return y, u, (y*mp.sin(u), y*mp.cos(u))
        A = (x, mp.mpf(0)); m0 = mp.asin(sn); lo, hi = m0-mp.mpf('.5')*K, m0+mp.mpf('.5')*K; g_ = lambda m: (lambda t: None if t is None else F(A, t[2], 1)-Cp)(pair(m)); grid = [lo+(hi-lo)*i/60 for i in range(61)]; vals = [g_(m) for m in grid]; br = [i for i in range(60) if vals[i] is not None and vals[i+1] is not None and vals[i] <= 0 < vals[i+1]]
        if not br: continue
        l_, h_ = grid[br[0]], grid[br[0]+1]
        for _ in range(170):
            mid = (l_+h_)/2; vv = g_(mid)
            if vv is None: break
            l_, h_ = (mid, h_) if vv <= 0 else (l_, mid)
        else:
            m = (l_+h_)/2; y, u, Bp = pair(m); D = A[0]*Bp[1]
            u1, u2 = (Bp[0]-x)**2+Bp[1]**2, (Bp[0]+x)**2+Bp[1]**2; m1, m2 = 2*mp.asin(mp.sqrt(u1)/2), 2*mp.asin(mp.sqrt(u2)/2)          # half sums from the chords themselves
            if abs((m1+m2)/2-m) > mp.mpf(10)**-40 or abs(mp.cos((m2-m1)/2)-cosn) > mp.mpf(10)**-40: bad.append('half arcs')
            if D < a*b*(1+mp.mpf(10)**-12): continue
            sg = mp.mpf(1)
            if mode == 2:
                rJ, bJ = one(r_), one(b_); B_ = sbase(rJ, one(1.), bJ); sg = mp.mpf(r_); a2h = J(np.array([[dn((1-2*wf)/r_**2*(1-1e-15))]]), np.array([[up((1-2*wf)/r_**2*(1+1e-15))]])); wJ = one(wf)
            else: B_ = base([one(sf), one(kf)], 'A'); wJ = one(wf); a2h = 1-2*wJ
            fl_ = NS(**{k_: (v_.l[0].view(V) if isinstance(v_, J) else v_) for k_, v_ in B_.__dict__.items()}); XJ = one(Xf); M0 = guess(fl_, prep(fl_, fl([Xf]), fl([wf]), a2h.l[0].view(V))); f, ok = contact(B_, XJ, wJ, a2h, np.array([.01]), M0)
            if not ok[0]: bad.append('contact not isolated'); continue
            kdq = ka*d*q; inside(f.M, (m-m0)*(1+c)/(sn*kdq)/sg**2, 'M'); inside(f.D, D/K/sg if mode < 2 else D/K/sg, 'D'); inside(f.Sig, ((x**2+y**2)/2-K)/(K*kdq), 'Sigma'); inside(f.T, ((D/K)**2-(1-d*d))/kdq/sg**2, 'T'); inside(f.smr, mp.sin(m)/sn, 'sin m')
            if mode == 0:
                nF += 1; omf = float(rng.uniform(0, 1)); t = mp.atan(ka*mp.sqrt(q)/(ka*(1+X)+omf)); Cj = (K*d*mp.sqrt(q)/x, a*b/x); Ap = (x*mp.cos(t)+Cj[0]*mp.sin(t), Cj[1]*mp.sin(t)); D1 = Ap[0]*Bp[1]-Ap[1]*Bp[0]
                r = ellipse(B_, f, wJ.sqrt(), omf); true = (F(Ap, Bp, -1)-Cm)*sn/(K*c**2*ka**2*q); lowb = mp.mpf(float(r[0].l[0, 0]))-mp.mpf(float(r[1][0])); cnt += 1
                if D1 > 0 and not lowb <= true: bad.append('ellipse value')
                if D1 > 0: worst = max(worst, (true-lowb)/(1+abs(true)))
                s1, s2 = (Ap[0]-Bp[0])**2+(Ap[1]-Bp[1])**2, (Ap[0]+Bp[0])**2+(Ap[1]+Bp[1])**2; mp_ = mp.asin(mp.sqrt(s1)/2)+mp.asin(mp.sqrt(s2)/2); sm2 = mp.sin(mp_)**2
                inside(r[2], D1/K/mp.cos(t), 'side'); xp2 = Ap[0]**2+Ap[1]**2
                if D1 > 0: inside(r[3], (sm2-xp2)/(K*c), 'mono x'); inside(r[4], (sm2-y**2)/(K*c), 'mono y')
            else:
                nK += mode == 1; nC += mode == 2; th = float(rng.uniform(.2, .8))*float(mp.sqrt(1-d*d)); cs = trig(np.array([th/2]), B_.c); tt = mp.mpf(th/2)*2
                cs = (cs[0], cs[1]*(1/one(r_)) if mode == 2 else cs[1])
                r = step2(B_, None, f, None, wJ.sqrt(), cs); v = val(B_, r, True); Top = rot((a, mp.mpf(0)), -tt); D2 = Top[0]*Bp[1]-Top[1]*Bp[0]         # the maximum, theta behind A
                fac = sn/(K*c**2)/sg; true = (F(Top, Bp, -1)-Cm)*fac; cnt += 1; inside(r[3], D2/K/sg, "D'")
                if D2 > 0 and not mp.mpf(float(v.l[0, 0])) <= true: bad.append('step 2 value')
                if D2 > 0: s1, s2 = (Top[0]-Bp[0])**2+(Top[1]-Bp[1])**2, (Top[0]+Bp[0])**2+(Top[1]+Bp[1])**2; mp_ = mp.asin(mp.sqrt(s1)/2)+mp.asin(mp.sqrt(s2)/2); inside(r[2], (mp.sin(mp_)**2-a*a)/(K*c)/sg, 'mono step 2')
                r = step1(B_, None, Xf, cs[1]); v = val(B_, r, False); Q_ = (x*mp.sin(tt), x*mp.cos(tt)); true = (F((a, mp.mpf(0)), (x*mp.cos(tt), x*mp.sin(tt)), -1)-Cm)*sn/(K*c**2)/sg**2; cnt += 1           # offset pi/2-theta
                if not mp.mpf(float(v.l[0, 0])) <= true: bad.append('step 1 value')
                inside(r[3], a*x*mp.sin(tt)/K/sg, "D' step 1")
    return bad, cnt, (nF, nK, nC), worst
def auditW(seed=3, n=40):
    """the face function T/c of Lemma 7 against the plain formula at 50 digits"""
    import mpmath as mp; mp.mp.dps = 50; rng = np.random.default_rng(seed); bad = 0
    for _ in range(n):
        cf, kf, Xf = float(10.**rng.uniform(-4, -.01)), float(rng.uniform(0, 1)), float(rng.uniform(-1, .78)); v = [np.array([z]) for z in (cf, kf, Xf)]; b, p = setW(*[J.var(z, z, 0, 0) for z in v], WFACE); M, ok = solve(b, p, np.array([.01]), guess(*setW(*[fl(z) for z in v], WFACE), phiW), phiW); T = phiW(M, b, p)[1].T
        c, ka, X = mp.mpf(cf), mp.mpf(kf), mp.mpf(Xf); K = 1-c; sn = mp.sqrt(1-c*c); m0 = mp.acos(c); d = ka*c; q = 1-X*X; N = mp.mpf(WFACE)/(1-ka*X); g = 1-K*ka*d*q*N
        m = mp.findroot(lambda t: t+g*mp.sin(t)-m0-sn, m0+mp.mpf(float(M.l[0, 0]*p.N.l[0, 0]))*sn*ka*d*q/(1+c)); G = g-mp.cos(m); e = K*(1+d*X)-1+g*mp.cos(m); kdq = ka*d*q
        if kdq > mp.mpf(10)**-12: t = ((G*G-e*e)/K**2-(1-d*d))/kdq/c; bad += not (ok[0] and mp.mpf(float(T.l[0, 0]))-mp.mpf(10)**-20 <= t <= mp.mpf(float(T.h[0, 0]))+mp.mpf(10)**-20)
    return bad
def curvature():
    """Lemma 4, exact rational arithmetic on a grid larger than the degrees: 1/alpha=1/(b d), 1/beta=-1/(a d) solve both degenerate Hessian equations"""
    n = 0
    for i in range(1, 13):
        for j in range(1, 13):
            t, s = Fr(i, 13), Fr(j, 13); sn = 2*t/(1+t*t); c = (1-t*t)/(1+t*t); K = 1-c; d, k = (1-s*s)/(1+s*s), 2*s/(1+s*s)
            if d >= c: continue                                                          # kappa<1
            a2, b2, ab = K*(1+d), K*(1-d), K*k; assert a2*b2 == ab*ab; al, be = d, -d    # alpha/b, beta/a
            for sg in (1, -1):
                Px, Py, U = (b2/t+sg*ab)*al, (a2/t+sg*ab)*be, -ab*(k/sn+sg)
                if Px*Py+U*(Px+Py) != 0: return False, n
            if not (0 < al < (a2-b2)/a2): return False, n
            n += 1
    return True, n
# ------------------------------------------------------------------ driver
def job(j):
    kind, ch, cell = j; t = time.time()
    if kind == 'F': r = cover([cell[0], cell[2], -1., 0.], [cell[1], cell[3], 1., FZ], lambda *a: testF(*a, ch), 1.5e6)
    elif kind == 'K': r = coverK(ch, cell, 1e6)
    elif kind == 'C': r = cover(cell[0::2], cell[1::2], lambda *a: testC(*a, ch), 3e5, scale=(4, 4, 1) if ch in ('C2', 'C3') else (4, 1, .1))
    elif kind == 'W': r = cover((0, 0, -1), (1, 1, 1), lambda *a: testW(*a, ch), 1e6, scale=(1, 1, .5), keep=keepW)
    return kind, ch, cell, r[0], r[1], time.time()-t
def negative():
    """wrong inputs that must be rejected"""
    global FORCE_OM, FORCE_TH, WFACE, TAU; out = []
    FORCE_OM = 1000.; out.append(('ellipse comparison with the later point moved back to the contact point', cover([.3, .5, -1., 0.], [.31, .51, 1., FZ], lambda *a: testF(*a, 'A'), 2e4)[1])); FORCE_OM = None
    FORCE_TH = .02; out.append(('two step test with the angle theta twenty to thirty times too small', coverK('A', (.5, .51, .9, .91), 2e4)[1])); FORCE_TH = None
    WFACE = .45; out.append(('contact range w<0.45 instead of w<0.54', cover((0, 0, -1), (1, 1, 1), lambda *a: testW(*a, 'W'), 1e5, scale=(1, 1, .5), keep=keepW)[1])); WFACE = .54
    TAU = 1.5; out.append(('corner cover with theta=1.5 r instead of 0.4 r', cover((0, 0, -S0), (.25, 1, 2), lambda *a: testC(*a, 'C1'), 2e4, scale=(4, 1, .1))[1])); TAU = .4
    return out
def main():
    t0 = time.time(); jobs = int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 1; F, K = cells()
    print('numpy', np.__version__, 'python', sys.version.split()[0]); ok = {}
    c, n = curvature(); ok[1] = c
    print(f"CLAIM 1: {'PASS' if ok[1] else 'FAIL'}  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, {n} rational parameter pairs, general identity in proof.md)", flush=True)
    L = [('W', 'W', None)]+[('C', *x) for x in CELLSC]+[('F', *x) for x in F]+[('K', *x) for x in K]; L.sort(key=lambda j: -(j[0] == 'F')*(j[2][3] if j[0] == 'F' else 0))
    if jobs > 1:
        from multiprocessing import Pool
        with Pool(jobs) as p: R = list(p.imap_unordered(job, L))
    else: R = [job(j) for j in L]
    def tot(k): s = [r for r in R if r[0] == k]; return sum(r[3] for r in s), all(r[4] for r in s), sum(r[5] for r in s), len(s)
    for r in R:
        if not r[4]: print('   open cell', r[:4])
    mp_ = mapcheck(); w, f, k_, co = tot('W'), tot('F'), tot('K'), tot('C'); ok[2] = w[1]
    print(f"CLAIM 2: {'PASS' if ok[2] else 'FAIL'}  T<0 on the face w=0.54 for all c, kappa in [0,1], X in [-1,1] with kappa X<=0.8 ({w[0]} boxes, {w[2]:.0f} s)")
    ok[3] = f[1] and mp_
    print(f"CLAIM 3: {'PASS' if ok[3] else 'FAIL'}  region F: every plus contact violates the minus bound at a later ellipse point ({f[3]} cells, {f[0]} boxes, {f[2]:.0f} s)")
    ok[4] = k_[1] and mp_
    print(f"CLAIM 4: {'PASS' if ok[4] else 'FAIL'}  region K: the two step inequalities hold ({k_[3]} cells, {k_[0]} boxes, {k_[2]:.0f} s). Regions F, K, C cover all (m0,kappa): {'yes' if mp_ else 'NO'} (exact)")
    ok[5] = co[1]
    print(f"CLAIM 5: {'PASS' if ok[5] else 'FAIL'}  region C, sin(m0)^2+2(1-kappa)<=1/16: the rescaled two step inequalities hold, field zero included ({co[0]} boxes, {co[2]:.0f} s)", flush=True)
    bad, cnt, nn, worst = audit(); bw = auditW(); ok[6] = not bad and bw == 0 and min(nn) >= 20 and worst < 1e-2
    print(f"CLAIM 6: {'PASS' if ok[6] else 'FAIL'}  audit at 50 digits against the definition of the action: {cnt} enclosures correct, contacts tested (F,K,C)={nn}, face formula errors {bw}", bad[:5])
    neg = negative()
    for name, r in neg: print(f"NEGATIVE CONTROL: {'correctly rejected' if not r else 'WRONGLY ACCEPTED'}: {name}")
    good_ = all(ok.values()) and not any(r for _, r in neg)
    print('What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.'); print(f"total time {time.time()-t0:.0f} s with {jobs} process(es)"); print('ALL CLAIMS PASS' if good_ else 'NOT ALL CLAIMS PASS'); return 0 if good_ else 1
if __name__ == '__main__': sys.exit(main())
E
cd out && OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py --jobs 12 > ../work/log/v1.txt 2>&1; tail -25 ../work/log/v1.txt | cut -c1-330

description:
Write the self-contained checker and run it in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-28T07:54:53

````
numpy 2.3.4 python 3.12.9
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
````

## ASSISTANT  2026-12-28T07:54:56

The full run didn't finish in 110 s, so some cell is stuck or slow in the rewritten version. I'm running the cells with one result line each and the audit separately, all in parallel.

### TOOL CALL Bash  2026-12-28T07:55:03

````
command:
cd /WORK/PC-9011259
cat > work/vj.py <<'E'
import sys,time;sys.path.insert(0,'out');sys.argv=[sys.argv[0]]+sys.argv[1:]
import verify as v
v_limit={'F':2e5,'K':6e4}
def job(j):
    kind,ch,cell=j;t=time.time()
    if kind=='F':r=v.cover([cell[0],cell[2],-1.,0.],[cell[1],cell[3],1.,v.FZ],lambda *a:v.testF(*a,ch),2e5)
    elif kind=='K':r=v.coverK(ch,cell,6e4)
    elif kind=='C':r=v.cover(cell[0::2],cell[1::2],lambda *a:v.testC(*a,ch),6e4,scale=(4,4,1) if ch in('C2','C3') else (4,1,.1))
    else:r=v.cover((0,0,-1),(1,1,1),lambda *a:v.testW(*a,ch),1e5,scale=(1,1,.5),keep=v.keepW)
    return kind,ch,cell,r[0],r[1],round(time.time()-t,1)
if __name__=='__main__':
    from multiprocessing import Pool
    F,K=v.cells();L=[('W','W',None)]+[('C',*x) for x in v.CELLSC]+[('F',*x) for x in F]+[('K',*x) for x in K]
    if len(sys.argv)>1: L=[j for j in L if j[0] in sys.argv[1]]
    with Pool(10) as p:
        for r in p.imap_unordered(job,L):print(*r,flush=True)
E
export OMP_NUM_THREADS=1
timeout 80 python3 work/vj.py > work/log/vj.txt 2>&1 &
timeout 80 python3 -c "
import sys,time;sys.path.insert(0,'out')
import verify as v
t=time.time();print(v.mapcheck());r=v.audit(n=8);print(r[0][:12],len(r[0]),r[1:],time.time()-t);print(v.auditW(n=10),time.time()-t)" 2>&1 | tail -12 &
wait
wc -l work/log/vj.txt; grep -c True work/log/vj.txt; grep False work/log/vj.txt | head -20; awk '{s+=$NF}END{print s}' work/log/vj.txt; sort -k1,2 work/log/vj.txt | awk '$NF>8' | head; tail -3 work/log/vj.txt

description:
Run each cell with its own report and the audit in parallel

timeout:
100000
````

### TOOL RESULT  2026-12-28T07:56:10

````
True
["D'", 'mono step 2', "D'", 'mono step 2', "D'", 'mono step 2', "D'", 'mono step 2', "D'", 'mono step 2', "D'", 'mono step 2'] 32 (3517, (8, 8, 8), mpf('0.00027937611841557000826043389601560836292762446573003362')) 1.4618871212005615
0 1.7030372619628906
[1]-  Done                    timeout 80 python3 work/vj.py > work/log/vj.txt 2>&1
[2]+  Done                    timeout 80 python3 -c "
import sys,time;sys.path.insert(0,'out')
import verify as v
t=time.time();print(v.mapcheck());r=v.audit(n=8);print(r[0][:12],len(r[0]),r[1:],time.time()-t);print(v.auditW(n=10),time.time()-t)" 2>&1 | tail -12
146 work/log/vj.txt
143
K A (0, 0.05, 0.8, 0.84) 85812 False 7.0
K P (0, 0.1, 0.5, 1.0) 60079 False 37.8
K P (0, 0.1, 0, 0.5) 60111 False 43.0
344.2
K P (0, 0.1, 0, 0.5) 60111 False 43.0
K P (0, 0.1, 0.5, 1.0) 60079 False 37.8
K P (0.2, 0.3, 0.5, 1.0) 7320 True 3.3
K P (0, 0.1, 0.5, 1.0) 60079 False 37.8
K P (0, 0.1, 0, 0.5) 60111 False 43.0
````

### TOOL CALL Bash  2026-12-28T07:56:27

````
command:
cd /WORK/PC-9011259
python3 - <<'E'
p='out/verify.py';s=open(p).read()
s=s.replace("THR = np.concatenate([np.linspace(.15, .75, 21), np.linspace(.8, 1.3, 8)])","THR = np.concatenate([np.linspace(.15, .75, 31), np.linspace(.8, 1.3, 11)])")
s=s.replace("Top = rot((a, mp.mpf(0)), -tt); D2","Top = rot((a, mp.mpf(0)), tt); D2").replace("# the maximum, theta behind A","# the maximum, theta ahead of A")
s=s.replace("j = (h-l).argmax(0); q = np.arange(len(j)); l2, h1 = l.copy(), h.copy(); h1[j, q] = m[j, q]; l2[j, q] = m[j, q]; stack.append((np.hstack([l, l2]), np.hstack([h1, h])))\n    return tot, True\n# ------------------------------------------------------------------ region C","j = ((h-l)*np.array([[8. if ch == 'P' else 1.], [1.]])).argmax(0); q = np.arange(len(j)); l2, h1 = l.copy(), h.copy(); h1[j, q] = m[j, q]; l2[j, q] = m[j, q]; stack.append((np.hstack([l, l2]), np.hstack([h1, h])))\n    return tot, True\n# ------------------------------------------------------------------ region C")
open(p,'w').write(s)
s=open('work/vj.py').read()
s=s.replace("if j[0] in sys.argv[1]]","if j[0] in sys.argv[1] and (len(sys.argv)<3 or j[1]==sys.argv[2])]");open('work/vj.py','w').write(s)
E
export OMP_NUM_THREADS=1
timeout 80 python3 work/vj.py K > work/log/vj.txt 2>&1 &
timeout 80 python3 -c "
import sys,time;sys.path.insert(0,'out')
import verify as v
t=time.time();r=v.audit(n=20);print(r[0][:12],len(r[0]),r[1:3],float(r[3]),time.time()-t)
for x in v.negative(): print(x)
print(time.time()-t)" 2>&1 | tail -12 &
wait
wc -l < work/log/vj.txt; grep -c True work/log/vj.txt; grep False work/log/vj.txt | head -20; awk '{s+=$NF}END{print s}' work/log/vj.txt; sort -k1,2 work/log/vj.txt | awk '$NF>5' | head; date -u

description:
Fix the three issues and rerun region K, audit and controls

timeout:
100000
````

### TOOL RESULT  2026-12-28T07:57:35

````
[] 0 (3865, (20, 20, 20)) 0.0004690925032178186 3.1457712650299072
('ellipse comparison with the later point moved back to the contact point', False)
('two step test with the angle theta twenty to thirty times too small', False)
('contact range w<0.45 instead of w<0.54', False)
('corner cover with theta=1.5 r instead of 0.4 r', False)
20.742465257644653
[1]-  Done                    timeout 80 python3 work/vj.py K > work/log/vj.txt 2>&1
[2]+  Done                    timeout 80 python3 -c "
import sys,time;sys.path.insert(0,'out')
import verify as v
t=time.time();r=v.audit(n=20);print(r[0][:12],len(r[0]),r[1:3],float(r[3]),time.time()-t)
for x in v.negative(): print(x)
print(time.time()-t)" 2>&1 | tail -12
99
97
K P (0, 0.1, 0.5, 1.0) 60134 False 45.8
K P (0, 0.1, 0, 0.5) 60111 False 49.8
297
K P (0, 0.1, 0, 0.5) 60111 False 49.8
K P (0, 0.1, 0.5, 1.0) 60134 False 45.8
Mon Dec 28 07:57:35 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:57:42

````
command:
cd /WORK/PC-9011259
cat > work/dP.py <<'E'
import sys;sys.path.insert(0,'out')
from verify import *
for C in ((0.05,.25),(.025,.25),(.01,.25),(.01,.75),(.001,.5)):
    print(C,[float(x[0]) for x in choose(np.array([[C[0]],[C[1]]]),'P')],end=' ')
    C=np.array([[C[0]],[C[1]]]);X1,th=choose(C,'P');b=base([J.var(C[i],C[i],i,2) for i in(0,1)],'P');r=step1(b,None,X1,trig(th,b.c)[1]);print([float(x.l[0,0]) for x in r],float(b.kh.l[0,0]),val(b,r,False).l[:,0])
for c in((0,.1,0,.5),(0,.02,0,1),(0,.0125,0,.5),(0,.003,0,.1),(.02,.1,0,.5),(.0125,.025,0,.5)): print(c,coverK('P',c,5e3))
E
OMP_NUM_THREADS=1 timeout 60 python3 work/dP.py

description:
Diagnose chart P near c=0
````

### TOOL RESULT  2026-12-28T07:58:02

````
(0.05, 0.25) [0.0, 0.3549999956867934] [0.23177217621365556, 0.038113463751408116, 0.0024076332246819963, 0.6518845676583368] 0.9999999878501208 [ 0.00054917  0.02185917 -0.0002404 ]
(0.025, 0.25) [0.0, 0.3549999997294738] [0.23264296035860912, 0.037973905391414035, 0.0006019890685569525, 0.6518464941557217] 0.999999999237953 [ 1.37797590e-04  1.10103468e-02 -6.07298675e-05]
(0.01, 0.25) [0.0, 0.35499999999306775] [0.23288681789946333, 0.03793419305546882, 9.632186560879879e-05, 0.6518358077973985] 0.9999999999804711 [ 2.20702279e-05  4.41318412e-03 -9.74496472e-06]
(0.01, 0.75) [0.0, 0.3649999994226091] [0.2502090173229449, 0.04353876848427845, 6.837591441325355e-05, 0.6668883887673486] 0.9999999984181058 [ 1.33957002e-05  2.67906876e-03 -3.09968196e-05]
(0.001, 0.5) [0.0, 0.35499999999998894] [0.23293291078627745, 0.03792667611406549, 8.529019387895892e-07, 0.6518338525006661] 0.9999999999999674 [ 1.84181352e-07  3.68362207e-04 -1.95005805e-07]
(0, 0.1, 0, 0.5) (5311, False)
(0, 0.02, 0, 1) (5311, False)
(0, 0.0125, 0, 0.5) (5311, False)
(0, 0.003, 0, 0.1) (5311, False)
(0.02, 0.1, 0, 0.5) (44, True)
(0.0125, 0.025, 0, 0.5) (18, True)
````

### TOOL CALL Bash  2026-12-28T07:58:11

````
command:
cd /WORK/PC-9011259
python3 - <<'E'
p='out/verify.py';s=open(p).read()
s=s.replace("wh*(A-b.snh*Q), b.lamh+b.c*wh, Dh","wh*(A-b.snh*Q), b.lamh+b.c*wh, Dh, wh").replace("w1*(A-b.snh*Q), sg*b.lamh+b.c*w1, Dh","w1*(A-b.snh*Q), sg*b.lamh+b.c*w1, Dh, w1")
s=s.replace("    return v & (mvf(r[2], rm[2], rad) >= 0) & (mvf(r[3], rm[3], rad) > 0)","    mono = (mvf(r[2], rm[2], rad) >= 0) | (mvf(r[4], rm[4], rad) >= 0)          # lam+c omega>=0, implied by omega>=0\n    return v & mono & (mvf(r[3], rm[3], rad) > 0)")
s=s.replace('returns b1,b2, lamh+c w, Dh.  s1','returns b1, b2, lamh+c omega, Dh, omega.  s1')
open(p,'w').write(s)
E
export OMP_NUM_THREADS=1
timeout 60 python3 work/dP.py | tail -6 &
timeout 100 python3 work/vj.py > work/log/vj.txt 2>&1 & wait
wc -l < work/log/vj.txt; grep -c True work/log/vj.txt; grep False work/log/vj.txt | head; awk '{s+=$NF;n+=$(NF-2)}END{print s,n}' work/log/vj.txt; sort -k1,2 work/log/vj.txt | awk '$NF>6' | head -20

description:
Restore the omega condition and rerun every cell

timeout:
110000
````

### TOOL RESULT  2026-12-28T07:58:40

````
(0, 0.1, 0, 0.5) (46, True)
(0, 0.02, 0, 1) (28, True)
(0, 0.0125, 0, 0.5) (28, True)
(0, 0.003, 0, 0.1) (28, True)
(0.02, 0.1, 0, 0.5) (44, True)
(0.0125, 0.025, 0, 0.5) (18, True)
[1]-  Done                    timeout 60 python3 work/dP.py | tail -6
[2]+  Done                    timeout 100 python3 work/vj.py > work/log/vj.txt 2>&1
146
146
270.6 1014052
````

### TOOL CALL Bash  2026-12-28T07:58:47

````
command:
cd /WORK/PC-9011259
echo "(08:01) out/verify.py written, all 146 cells True (work/log/vj.txt), audit 3865 enclosures ok, 4 negative controls rejected. NEXT: single-core run -> out/check_output.txt, proof.md, README, summary.json, prior-work search." >> notes.md
cd out && (OMP_NUM_THREADS=1 setsid nohup python3 -I verify.py > ../work/log/single.txt 2>&1 &) ; cd ..
T=/TOOLS
python3 -I $T/list_issues.py PC-9011259 | tail -3; python3 -I $T/list_citing.py 2610.33782 --grep magnetic,Radon,coexist 2>&1 | tail -15 | cut -c1-250
head -40 notes_literature.md | cut -c1-400; grep -c . out/sources.md; cut -c1-220 out/sources.md | head -30

description:
Start the single-core run and repeat issue and citation searches
````

### TOOL CALL WebSearch  2026-12-28T07:58:48

````
query:
magnetic billiard centrally symmetric table invariant curves 4-periodic orbits rotation number 1/4 and 3/4 coexist circle rigidity Bialy magnetic Radon

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:58:49

````
query:
"magnetic billiards" invariant curve periodic orbits rigidity circle doctoral thesis OR github.io OR Zenodo 2026 "magnetic Radon"

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:58:49

````
query:
Birkhoff theorem invariant essential curve area-preserving monotone twist map Lipschitz graph proof arXiv

mode:
standard
````

### TOOL RESULT  2026-12-28T07:59:43

````
0 issue(s) name PC-9011259
== public issues that name 2610.33782: 0
== papers that cite 2610.33782: FAILED, use a web search for the title instead
[setup line removed]
Closest earlier result: Zhang and Cui, repo DelicateNorman/opposite-magnetic-fours (commit 62808fe, 2026-12-28), proof.md "Relative roundness" to "The angular contradiction" and "The finite exclusion": circle if a <= a0 < 1 and a/b close to 1 (not effective), plus one excluded box. No global theorem.

## By source type (searched 2026-12-28)
- Papers: Bialy arXiv:2610.33782 (Theorems 1.1, 1.2, Sections 6, 7, 14) states the question as open. Related papers (2209.12743, 2106.06956, 2402.19154, 1711.10541, 2609.18937, 2602.12896, 2510.03790, 2508.08990, 2612.22621, 2610.24848) do not answer it. Most were checked by abstract and word search only.
- Citing papers: one listed, Peng and Wu (Zenodo). It mentions Theorem 1.1 only as context. OpenAlex since June 2026 and Crossref since September 2026 show no other candidate by title.
- Public issues: only the proposal #11259 (one automatic comment). No issue names 2610.33782. #1719 (PC-1596, strong field, needs a foliation) is a different regime. #8856, #8857, #8858 and #9485 are about non-magnetic billiards, see Warning.
- Theses: two catalogue searches (50 and 25 hits, first 25 of each seen), a third with no hit, one web search. Nothing on the question by title. Li, ISTA 2026: record page only, abstract is about spectral rigidity. No thesis chapter was opened.
- GitHub: code_search.md has one real match, the proposers' repo. It has one commit. Its owner has no other repo on this among the 30 most recent. Repository search for "magnetic billiard" (8 hits) shows no other candidate by name. The other code_search.md hits were not opened (unrelated by name).
- Zenodo: 5 records for "magnetic billiards". Full sources of 25302665 and 25625401 searched by keyword: both only cite Bialy's separate families. 24852274 is about polynomial integrals (its abstract read on aiXiv).
- Personal pages: Bialy's TAU page (no preprint list beyond arXiv links), aiXiv search page, five web searches aimed at github.io, Zenodo or preprints. Nothing.
- Failed: preprints.org 202512.2440 (blocked). ICM survey DOI 10.1137/25M1804078 gave 403, but the arXiv version 2510.03790 was used.

## Main target: impossibility for all (a,b)
Abstract statement: let K be a centrally symmetric convex curve inside its tangent R-disks. If for each boundary point A both max over B of
[S(A,B) + D(A,B)] and max over B of [S(A,B) - D(A,B)] are independent of A (S = arc length plus segment area terms of the parallelogram A,B,-A,-B, D = its
half-area type determinant), then K is a circle.
- Queries: both rotation numbers with magnetic billiard, "magnetic Radon" with both branches, coexistence with noncircular, parallelograms with perimeter plus
  and minus area constant, two rational caustics and rigidity, the same with github, github.io, Zenodo, preprint, aixiv.
- Read: 2610.33782 cache lines 60 to 150, 640 to 790, 1180 to 1212. Repo proof.md lines 202 to 228, 351 to 372, 511 to 528.
- Found: no theorem giving it as a corollary. Theorem 1.2 needs a quarter-turn symmetry and one curve. 2209.12743 bounds locally maximising orbits
  between the 1/4 and 3/4 curves, but those are one family reversed (no field), so noncircles exist there.
- PUBLIC already: the reduction (facts 1 to 6 of the brief), the two-action comparison, the keep-the-partner-fixed step, the near-disk case for a <= a0.
- NEW: exclusion for all (a,b), the end a -> 1, the weak-field end with b/a not near 1, any effective near-disk constant.

## Fallbacks (the plan names none, these are its natural partial results)
- Weak field only (a <= about 0.25, all b): abstract statement is the same with small a. Not found anywhere. New but partial. The part near a/b = 1 is public.
- Near disk only: abstract statement is the same with a/b near 1. PARTLY KNOWN (repo). Only effectivity and uniformity as a -> 1 would be new. Weak.
- More boxes of (
[... 3091 more characters cut ...]
````

### TOOL RESULT  2026-12-28T07:59:49

````
Web search results for query: ""magnetic billiards" invariant curve periodic orbits rigidity circle doctoral thesis OR github.io OR Zenodo 2026 "magnetic Radon""

Links: [{"title":"Magnetic billiards: duality and magnetic Radon property","url":"https://arxiv.org/pdf/2610.33782"},{"title":"escholarship.org","url":"https://www.escholarship.org/content/qt4dn4d2z1/qt4dn4d2z1.pdf?t=puqdhl"},{"title":"Billiard tables with rotational symmetry","url":"https://arxiv.org/pdf/2106.06956"},{"title":"Effective rigidity away from the boundary for centrally-symmetric billiards","url":"https://arxiv.org/pdf/2209.12743"},{"title":"Integrable Billiards and Related Topics","url":"https://arxiv.org/html/2510.03790v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/chao-dyn/9501009"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1208.2455"},{"title":"Integrable Billiards and Related Topics","url":"https://arxiv.org/pdf/2510.03790"},{"title":"Lyapunov exponents and rigidity in random billiards and standard maps","url":"https://arxiv.org/pdf/2601.08814"},{"title":"On Totally integrable magnetic billiards on constant curvature surface","url":"https://arxiv.org/pdf/1208.2455"}]

The search turned up several relevant papers on magnetic billiards and rigidity, but none on GitHub Pages or Zenodo, and nothing that mentions a "magnetic Radon" property beyond one arXiv title.

- **Closest match:** An arXiv paper titled "Magnetic billiards: duality and magnetic Radon property" (arXiv 2610.33782) includes a section proving that a symmetric table with one invariant curve must be a circle. Its argument uses Aubry-Mather theory for twist maps. Every k-periodic orbit on the invariant curve of the outer magnetic billiard matches an orbit of a rotation, which follows from Aubry-Mather theory of twist maps.
- **Thesis:** A doctoral-style thesis by Sean Gasiorek, "On the Dynamics of Inverse Magnetic Billiards," is on eScholarship. It studies strictly convex tables with a homogeneous stationary magnetic field, but the snippet doesn't address rigidity or circles.
- **Earlier magnetic rigidity result:** Bialy's 2012 arXiv paper (1208.2455) shows that if the billiard map is totally integrable then the boundary curve is necessarily a circle.
- **Related surveys and extensions:** A 2025 survey by Bialy and Mironov covers magnetic and Minkowski billiards (arXiv 2510.03790). A 2026 paper on random billiards (arXiv 2601.08814) notes that a rigidity theorem for magnetic billiards on convex planar tables is only a conjecture.
- **Non-magnetic background:** Bialy and Tsodikovich (arXiv 2106.06956) show that a rotationally symmetric table with an invariant curve of k-periodic Birkhoff orbits has rigidity properties, and they extend this to outer and symplectic billiards.

The 2610.33782 paper is the most direct hit for the "magnetic Radon" and circle-rigidity terms, though I could only see one section of it.


````

### TOOL RESULT  2026-12-28T07:59:49

````
Web search results for query: "magnetic billiard centrally symmetric table invariant curves 4-periodic orbits rotation number 1/4 and 3/4 coexist circle rigidity Bialy magnetic Radon"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2008.03566v4"},{"title":"The Birkhoff-Poritsky conjecture for centrally-symmetric billiard tables","url":"https://arxiv.org/pdf/2008.03566"},{"title":"Baracco 2024 Nonlinearity 37 125025","url":"https://www.research.unipd.it/retrieve/[id]/Baracco_2024_Nonlinearity_37_125025.pdf"},{"title":"effective rigidity away from the boundary for centrally symmetric billiards","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/26C3CC262665033F5108F334AB20F714/S0143385723000706a.pdf/effective-rigidity-away-from-the-boundary-for-centrally-symmetric-billiards.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2008.03566v1"},{"title":"The Birkhoff-Poritsky conjecture for centrally-symmetric billiard tables","url":"https://ar5iv.labs.arxiv.org/html/2008.03566"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2008.03566v3"},{"title":"cambridge.org","url":"https://cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/effective-rigidity-away-from-the-boundary-for-centrally-symmetric-billiards/26C3CC262665033F5108F334AB20F714"},{"title":"The Birkhoff-Poritsky conjecture for centrally-symmetric billiard tables","url":"https://annals.math.princeton.edu/2022/196-1/p02"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2008.03566v2"}]

The search turned up a cluster of papers on Birkhoff-Poritsky-type rigidity for centrally symmetric billiards. None of the results mention magnetic billiards or Radon transforms, so those parts of your query went unaddressed.

- **Bialy and Mironov (arXiv 2008.03566, later in Annals):** For a centrally symmetric convex table, they show that if the billiard map has a continuous rotation-number-1/4 invariant curve made of 4-periodic orbits, and the region between that curve and a boundary of the phase cylinder is foliated by invariant curves, then the table must be an ellipse. It is well-known that all Poncelet 4-gons for an ellipse are parallelograms. Their approach uses integral geometry, extending work on circular billiards. The second one is the remarkable structure of the invariant curve consisting of 4-periodic orbits.
- **Baracco (Nonlinearity 37, 2024):** This paper extends the Bialy–Mironov rigidity to symplectic billiards on centrally symmetric domains. The results apply to Birkhoff, outer, symplectic and Minkowski billiards.
- **Effective rigidity paper (Ergodic Theory and Dynamical Systems, 2023):** This work considers the case where α and ᾱ consist of 4-periodic orbits of rotation numbers 1/4 and 3/4, respectively. That is the coexistence setup you asked about. Under this assumption, the set of locally maximizing orbits lying between the two invariant curves is closed and invariant under the billiard map. The paper also notes that it is an open question how to remove the restriction of central symmetry of the billiard table.
- **Open problem:** Bialy and Mironov list the old open problem on coexistence of caustics with different rotation numbers.

I didn't find any source on magnetic billiards or a magnetic Radon transform. A follow-up search on magnetic billiards specifically would be needed to cover that part.


````

### TOOL RESULT  2026-12-28T07:59:49

````
Web search results for query: "Birkhoff theorem invariant essential curve area-preserving monotone twist map Lipschitz graph proof arXiv"

Links: [{"title":"Birkhoff Conjecture for nearly centrally symmetric domains","url":"https://arxiv.org/pdf/2306.12301"},{"title":"s10240 009 0017 8","url":"https://doi.org/10.1007/s10240-009-0017-8"},{"title":"Diffusion along chains of normally hyperbolic cylinders","url":"https://arxiv.org/pdf/1708.08314"},{"title":"Persistence of invariant graphs for twist maps under analytic perturbations","url":"https://arxiv.org/pdf/2608.05239"},{"title":"On Non-KAM Invariant Circles for Area-Preserving Twist Maps","url":"https://arxiv.org/pdf/2510.21098"},{"title":"On a theorem due to Birkhoff","url":"https://arxiv.org/pdf/1004.0028"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2111.08855"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0207134v1"},{"title":"Discrete and Continuous Weak KAM Theory: an introduction through examples and its applications to twist maps","url":"https://arxiv.org/pdf/2308.06356"},{"title":"a topological version of a theorem of mather on twist maps","url":"https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/311D61A49F57746E56D6AAD6F8BE5A13/S0143385700002662a.pdf/a-topological-version-of-a-theorem-of-mather-on-twist-maps.pdf"}]

The search turned up several arXiv papers and articles that state Birkhoff's theorem and point to where its proof appears. I did not find a single self-contained arXiv proof of the Lipschitz-graph result.

- **Statement:** Several sources give the same core result. One says there exists a Lipschitz function g such that the curve is the graph of g, for a continuous essential circle invariant under an exact conservative twist map of the annulus. Another puts it as every essential curve invariant under a symplectic twist map of the annulus is the graph of a Lipschitz map.
- **Lipschitz constant:** A 2023 arXiv paper (2306.12301) attributes the theorem to Birkhoff and Herman, and notes that the Lipschitz constant depends only on the C^0 norm of D²H and the rotation number ρ. That paper's appendix is the most direct arXiv source for the Lipschitz statement, and it defers the constant's proof to Herman's 1983 work.
- **Proof ingredients:** An arXiv paper on normally hyperbolic cylinders (1708.08314) lists the Birkhoff theorem alongside a second result, that the frontier of an invariant region is an invariant essential circle. A 2023 weak KAM survey (2308.06356) includes a full section on Birkhoff's theorem for exact conservative twist maps, with references.
- **Related regularity:** Arnaud's Publ. IHES paper (2009) goes beyond Lipschitz and shows that invariant graphs are more regular, and in some cases C¹ (doi 10.1007/s10240-009-0017-8). A 2010 arXiv paper (1004.0028) is a further source on the theorem's proof and its generalizations.

For the actual proof, the best starting points are the appendix of arXiv 2306.12301 and the survey in arXiv 2308.06356, which should be checked against Herman's 1983 text and Bangert's or Le Calvez's expositions.


````

## ASSISTANT  2026-12-28T07:59:56

No public answer exists and no new issue has appeared. The one classical input I use is Birkhoff's graph theorem, so I need its exact statement and how the source paper uses it.

### TOOL CALL Bash  2026-12-28T07:59:58

````
command:
cd /WORK/PC-9011259; T=/TOOLS
grep -n -i "birkhoff.*theorem\|lipschitz\|Aubry\|graph" /PAPERS/2610.33782.txt | head -20 | cut -c1-400
python3 -I $T/read_paper.py 2308.06356 --grep "Birkhoff" 2>&1 | cut -c1-420 | head -30
tail -5 work/log/single.txt; date -u

description:
Look up Birkhoff's graph theorem and its use in the source
````

### TOOL RESULT  2026-12-28T08:00:00

````
589:If the curve $\gamma$ is invariant under the rotation on the angle $2\pi/k$ for some natural number $k\geq 2$ then also $\Gamma$ is. The rotation of the plane induces the rotation of the phase cylinder $(\varphi,r)\mapsto(\varphi+2\pi/k,r)$. It then follows that every $k$-periodic orbit lying on the invariant curve of the outer magnetic billiard coincides with an orbit of this rotation. This f
1148:Notice that the conditions on $\delta$ ( 27 ) implies $\delta(0)=\delta(\pi/2)=\pi/2$. Moreover, away of the origin, which is a critical point, the level sets on $\Sigma_{1}$ of $\mathcal{A}$ are regular curves (they are graphs in fact) which are symmetric with respect to the diagonal. They are plotted on Fig. 11(a) .
1188:The level sets on $\Sigma_{2}$ of $\mathcal{A}$ are again regular graphs, which are symmetric with respect to the diagonal (see Fig. 11(b) ). Next we apply the topological argument of Case 1 and get the result.∎
 2076: Examples of closed measures can be constructed using Birkhoff averages. Indeed, given $(x_{1},\cdots,x_{n})\in X^{n}$, the measure $\mu=\frac{1}{n}\sum\limits_{i=1}^{n}\delta_{(x_{i},x_{i+1})}$ 1 1
 2102: Let us now construct such a measure. We use Birkhoff averages. Let $f:X\to\mathbb{R}$ be any continuous function, $x\in X$ and for all $n\in\mathbb{N}$, let $x^{n}_{-n},\cdots,x_{0}^{n}=x$ verify that $T^{-n}f(x)=f(x_{-n}^{n})+\sum\limits_{i=-n}^{-1}c(x_{i}^{n},x_{i+1}^{n})$. Define $\mu_{n}=\frac{1
 3879: #### 5.1.1 Definition and Birkhoff’s theorem
 3942: ###### Theorem 5.1.3 (Birkhoff) .
 4267: The following notions are obtained by considering twist maps for which the annulus $\mathbb{A}$ is foliated by invariant circles. Bare in mind that by Birkhoff’s Theorem 5.1.3 , such circles are automatically Lipschitz graphs. The integrable case corresponds to a classical foliation. The next notion
 4928: The idea behind the previous proof is that all the dynamics of $f$ restricted to the Aubry set ${\mathcal{A}}^{*}_{c}$ can be translated by projecting to a dynamics on ${\mathcal{A}}_{c}$. This dynamics is then the restriction of a circle orientation preserving diffeomorphism (by generalizations of 
 5644: If $\mathfrak{M}_{\frac{p}{q}}=\mathbb{R}$, we infer from Proposition 2.5.1 that if $c\in\mathbb{R}$ verifies $\rho(c)=\frac{p}{q}$, and if $u_{c}$ is a weak KAM solution at cohomology $c$, then $u_{c}$ is derivable on $\mathbb{T}^{1}$ (hence $C^{1}$ and even $C^{1,1}$ by Birkhoff’s Theorem 5.1.3 ) 
 5879: Birkhoff , Geom. Funct. Anal., 20 (2010), pp. 1307–1316.
 6139: G. D. Birkhoff , Sur quelques courbes fermées remarquables ,
 6604: P. Le Calvez , Propriétés des attracteurs de Birkhoff ,
numpy 2.3.4 python 3.12.9
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
Mon Dec 28 08:00:00 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:00:03

````
command:
cd /WORK/PC-9011259; F=/PAPERS/2308.06356.txt
sed -n 3879,3990p $F | grep -v '^$' | cut -c1-700 | head -60; sed -n 589,592p /PAPERS/2610.33782.txt | cut -c1-1500; tail -8 work/log/single.txt | cut -c1-250

description:
Read the theorem statement and check the single-core run
````

### TOOL RESULT  2026-12-28T08:00:03

````
#### 5.1.1 Definition and Birkhoff’s theorem
###### Definition 5.1.1 .
An exact conservative twist map of the annulus (abbreviated ECTM) is a $C^{1}$–diffeomorphism $f:\mathbb{A}\to\mathbb{A}$ such that
1.
$f$ is isotopic to the identity map.
2.
$f$ is exact symplectic: by denoting $f(\theta,r)=\big(\Theta(\theta,r),R(\theta,r)\big)$ the $1$–form $R{\rm d}\Theta-r{\rm d}\theta$ is exact.
3.
$f$ twists verticals to the right: if $\tilde{f}=(\widetilde{\Theta},R):\mathbb{R}^{2}\to\mathbb{R}^{2}$ is a lift of $f$ to the universal cover of $\mathbb{A}$ then for all $\tilde{\theta}\in\mathbb{R}$, the map $r\mapsto\widetilde{\Theta}(\tilde{\theta},r)$ is an increasing $C^{1}$–diffeomorphism of $\mathbb{R}$.
###### Remark 5.1.2 .
1.
The first property means that there is a continuous path of diffeomorphisms of the annulus $(f_{s})_{s\in[0,1]}$ such that $f_{0}$ is the identity map and $f_{1}=f$. In other topological words, $f$ preserves both ends of the annulus in the sense that uniformly in $\theta$, $\lim\limits_{r\to+\infty}R(\theta,r)=+\infty$ and $\lim\limits_{r\to-\infty}R(\theta,r)=-\infty$.
2.
The second point means that there is a function $S:\mathbb{A}\to\mathbb{R}$, called generating function , such that
${\rm d}S=R{\rm d}\Theta-r{\rm d}\theta=R\big(\frac{\partial\Theta}{\partial\theta}{\rm d}\theta+\frac{\partial\Theta}{\partial r}{\rm d}r\big)-r{\rm d}\theta.$
(5.1)
The generating function is defined up to a constant.
Another way of formulating this is to say that if we denote by $\lambda=r{\rm d}\theta$ (the $1$–form called Liouville form) then $f^{*}\lambda-\lambda$ is exact:
This has two major implications.
(i)
(proved by using Stokes’ furmula) if $\mathcal{C}$ is a $C^{1}$ essential circle, meaning an injective $C^{1}$ closed curve going around the cylinder, then the algebraic area between $\mathcal{C}$ and $f(\mathcal{C})$ is $0$. This means that points are not globally shifted up or down by $f$ in the annulus and that it is worth looking for invariant compact sets.
(ii)
The second is that $f$ preserves the canonical symplectic $2$–form which is here the Lebesgue area form. Indeed, as this symplectic form is ${\rm d}\lambda={\rm d}r\wedge{\rm d}\theta$, one finds that
$0={\rm d}{\rm d}S={\rm d}R\wedge{\rm d}\Theta-{\rm d}r\wedge{\rm d}\theta=f^{*}({\rm d}r\wedge{\rm d}\theta)-{\rm d}r\wedge{\rm d}\theta.$
3.
The last point implies that for $\tilde{\theta}_{0}\in\mathbb{R}$ and $\widetilde{\Theta}_{0}\in\mathbb{R}$ there is a unique $r\in\mathbb{R}$ such that $\widetilde{\Theta}(\tilde{\theta}_{0},r)=\widetilde{\Theta}_{0}$. It means that $(\tilde{\theta},r)\mapsto\big(\tilde{\theta},\widetilde{\Theta}(\tilde{\theta},r)\big)$ is a $C^{1}$–diffeomorphism that plays the role of Legendre transform and $(\tilde{\theta},\widetilde{\Theta})$ will serve as coordinates of $\mathbb{R}^{2}$. The latter powerful idea is behind all the variational structure of twist maps.
The twist condition implies that
$\forall(\theta_{0},r_{0})\in\mathbb{A},\quad\frac{\partial\Theta}{\partial r}(\theta_{0},r_{0})>0.$
(5.2)
In fact, it is sometimes replaced by the stronger uniform condition that there exists $\varepsilon>0$ such that
$\frac{\partial\Theta}{\partial r}(\theta_{0},r_{0})>\varepsilon$ for all $(\theta_{0},r_{0})\in\mathbb{A}$.
One can at this stage state an important dynamical property of ECTM on invariant curves (see [ 50 ] ):
###### Theorem 5.1.3 (Birkhoff) .
Let ${\mathcal{C}}\subset\mathbb{A}$ be a continuous essential circle invariant by $f$, i.e. a continuous embedding of $\mathbb{T}^{1}$ that is not homotopic to a point and such that $f({\mathcal{C}})={\mathcal{C}}$. Then there exists a Lipschitz function $g:\mathbb{T}^{1}\to\mathbb{R}$ such that ${\mathcal{C}}=\big\{\big(\theta,g(\theta)\big),\ \ \theta\in\mathbb{T}^{1}\big\}$ is the graph of $g$.
This important Theorem uses all properties of the ECTM. Indeed in [ 130 , Proposition 5.13] are examples of non conservative twist maps leaving invariant essential circles that 
[... 3445 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:01:13

````
command:
cd /WORK/PC-9011259
cat >> notes.md <<'E'
(08:05) Proof points: (1) Birkhoff Thm 5.1.3 of 2308.06356 is for ECTM on T x R. Bridge: circle compact so t-s in [delta,P0-delta]; extend h=L12>0 to positive periodic h~ (=1 far away), solve L~_st=h~ with Cauchy data on t=s+P0/2, L~=L on the strip. r=-p, S=-L~.
(2) F_x>0 at graph contacts: d(sum of actions)/dx=2*2 sin d (n_A.A)/x>0. So F_z=F_x r'>0 => z<0 where r'>0.
(3) R formula of ellipse() equals [gam(D1+k-G-1)+c^2 e1]/(c^2(D1+k)) (checked by hand).
E
sleep 45; cat work/log/single.txt | cut -c1-260; date -u; uptime | sed 's/.*load/load/'

description:
Save proof points and check the single-core run
````

### TOOL RESULT  2026-12-28T08:01:58

````
numpy 2.3.4 python 3.12.9
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
Mon Dec 28 08:01:58 UTC 2026
load average: 15.99, 18.62, 20.54
````

## ASSISTANT  2026-12-28T08:02:05

The single-core run is still going (the server load is about 16). In the meantime I'm writing the full proof.

### TOOL CALL Bash  2026-12-28T08:04:39

````
command:
cd /WORK/PC-9011259
cat > out/proof.md <<'E'
# Coexistence of the two magnetic Radon circles forces a disk (centrally symmetric tables)

## 0. Statement

**Setting.** $\Omega$ is a planar domain whose boundary is a closed $C^\infty$ curve with positive curvature, centrally symmetric about the origin $O$. A unit speed particle moves on counterclockwise arcs of radius $R$ and reflects specularly. $R>\max\rho$, where $\rho$ is the radius of curvature of the boundary. The phase cylinder consists of a boundary point and a strictly inward outgoing direction. An essential circle is a simple closed curve that winds once around this cylinder. The advance of one step along the boundary is lifted to lie strictly between $0$ and one perimeter.

**Theorem.** Suppose that at one value of $R$ the billiard map has two invariant essential circles that consist of four-periodic states, one of rotation number $1/4$ and one of rotation number $3/4$. Then the boundary is a circle centred at $O$.

The converse is clear, since for a disk both circles exist by rotational symmetry. The proof is computer assisted. Sections 1 to 6 are written arguments. They reduce the theorem to explicit inequalities in at most four real variables. Section 7 says how `verify.py` proves these inequalities by interval arithmetic. Section 8 concludes.

**What was known.** The question is item 1 of Section 14 of Bialy, arXiv:2610.33782, read for centrally symmetric tables. The reduction in Sections 1 and 2 (the action, the comparison principle, the two envelopes $F_\pm\le C_\pm$, the perpendicular partners at extrema) is due to Zhang and Cui (repository DelicateNorman/opposite-magnetic-fours, commit 62808fe). They used it to prove the theorem for tables close to a disk (closeness not effective, outer radius bounded away from $R$) and for one box of radii. It is repeated here with full proofs, because everything depends on it. Sections 3 to 7 are new.

We scale to $R=1$. Then $\rho<1$ everywhere. $J$ is the rotation by $+\pi/2$, $A\times B=(JA)\cdot B$, $P_0$ is the perimeter, $\gamma$ the positively oriented arclength parametrisation, $n$ the outward normal and $v=\gamma'$ the tangent, so that $Jv=-n$ and $Jn=v$.

## 1. Action and comparison (Lemmas 1 and 2)

**Lemma 1.** (a) For each boundary point $q$ the unit disk $\Delta_q$ with centre $q-n(q)$ contains $\bar\Omega$, and $q$ is the only boundary point of $\Omega$ on its circle. (b) For distinct boundary points $A,B$ we have $|A-B|<2$, and the counterclockwise unit arc from $A$ to $B$ of length less than $\pi$ has its interior in $\Omega$. It is transverse to the boundary at both ends. Every flight of the particle is such an arc. (c) Put
$$H(u)=\arcsin(\sqrt u/2)+\tfrac14\sqrt{u(4-u)},\qquad L(s,t)=H(|\gamma(t)-\gamma(s)|^2)-\tfrac12\gamma(s)\times\gamma(t),\qquad s<t<s+P_0 .$$
If $v_0,v_1$ are the initial and final velocity of the flight from $A=\gamma(s)$ to $B=\gamma(t)$, then for the partial gradients with respect to the end points as free points of the plane
$$\nabla_AL=-v_0+\tfrac12JA,\qquad \nabla_BL=v_1-\tfrac12JB .$$
(d) $L_{12}>0$, and for fixed $s$ the outgoing angle $\delta\in(0,\pi)$ between $v(s)$ and $v_0$ increases from $0$ to $\pi$ with $t$.

*Proof.* (a) Let $h$ be the support function as a function of the normal angle, $\rho=h+h''$. The support function of $\Delta_q$ minus $h$ is a function $w$ with $w=w'=0$ at the normal angle of $q$ and $w''+w=1-\rho>0$. The sine formula gives $w(\psi_0+\psi)=\int_0^{\psi}\sin(\psi-\tau)(1-\rho)\,d\tau>0$ for $0<|\psi|\le\pi$ (with the obvious sign convention for negative $\psi$). So $\bar\Omega\subset\Delta_q$, and a common boundary point other than $q$ would have a common support line, which is excluded by $w>0$.

(b) A central diameter of length $2a$, $a=\max|\gamma|$, lies in $\Delta_q$ and at most one of its ends is on the circle, so $a<1$. The width in any direction is at most $2a$, and $|A-B|\le|A|+|B|\le 2a<2$. Let $C$ be the centre of the short counterclockwise unit arc from $A$ to $B$ and $D$ the centre of some $\Delta_q$. $D\ne C$, since the circle of $\Delta_q$ contains at most one boundary point. For $e\in\{A-C,B-C\}$ we have $|e-(D-C)|\le1=|e|$, so $e\cdot(D-C)\ge|D-C|^2/2>0$. An inner point of the short arc has the form $C+\alpha e_1+\beta e_2$ with $\alpha,\beta>0$ and $\alpha+\beta>1$ (arc shorter than $\pi$), so it satisfies the strict inequality and lies in the open disk $\Delta_q$. The table is the intersection of all $\Delta_q$, because each supporting half plane at $q$ contains $\Delta_q$. By compactness of the set of $q$ the inner points of the arc are interior points of $\Omega$. If the unit circle of the flight were tangent to the boundary at $B$, it would be equal to the circle of $\Delta_B$ (excluded above) or tangent to it from outside (excluded, since $A\in\Delta_B$). The same holds at $A$. Conversely a flight that starts at $A$ stays in $\Delta_A$, whose centre is not the flight centre since the start is transverse. The part of the flight circle in $\Delta_A$ is given by $e\cdot(D-C)\ge|D-C|^2/2$, which is an arc shorter than $\pi$. So the flight is the short arc to its first hit.

(c) $H'(u)=\frac14\sqrt{(4-u)/u}$ by differentiation. With $\ell=|B-A|$ and $e=(B-A)/\ell$ we get $\nabla_BH=2H'(\ell^2)(B-A)=\sqrt{1-\ell^2/4}\,e$. A counterclockwise unit arc with chord $\ell$ turns by $2\arcsin(\ell/2)$, so $v_0=\sqrt{1-\ell^2/4}\,e-\frac12J(B-A)$ and $v_1=\sqrt{1-\ell^2/4}\,e+\frac12J(B-A)$. Also $\nabla_B(-\frac12A\times B)=-\frac12JA$ and $\nabla_A(-\frac12A\times B)=\frac12JB$. Adding gives both formulas.

(d) By (b) an outgoing state at $\gamma(s)$ determines the first hit $t$, which depends smoothly on $\delta$ by transversality, and each $t$ occurs for exactly one $\delta$. So $t\leftrightarrow\delta$ is a diffeomorphism of $(s,s+P_0)$ onto $(0,\pi)$. As $t\to s^+$ the chord direction tends to $v(s)$ and $\ell\to0$, so $\delta\to0$. As $t\to s+P_0$, $\delta\to\pi$. So $\partial\delta/\partial t>0$. From (c), $L_1=-\cos\delta+\frac12J\gamma\cdot\gamma'(s)$ and $L_{12}=\sin\delta\,\partial\delta/\partial t>0$. $\square$

With the momentum $p=\cos\delta-\frac12J\gamma\cdot\gamma'(s)$ the billiard map $T$ is given by $p=-L_1(s,t)$, $p'=L_2(s,t)$, because reflection keeps the tangential velocity. So $T$ is exact symplectic with a strict twist.

**Lemma 2.** Let $\mathcal C$ be an invariant essential circle of four-periodic states with lifted total advance $jP_0$, $j\in\{1,3\}$. (a) $\mathcal C$ is a Lipschitz graph over the boundary, and induces an increasing Lipschitz lift $f$ with $s<f(s)<s+P_0$ and $f^4(s)=s+jP_0$. (b) Among all sequences $s_0<\dots<s_4=s_0+jP_0$ with $s_i<s_{i+1}<s_i+P_0$, the sum $\sum L(s_i,s_{i+1})$ is maximal exactly for the orbits of $f$. (c) The orbit of $A$ is $A,Q,-A,-Q$. For $j=1$ the polar angle from $A$ to $Q$ is in $(0,\pi)$. For $j=3$ it is in $(\pi,2\pi)$.

*Proof.* (a) $\mathcal C$ is compact in the open cylinder, so $\delta_0\le t-s\le P_0-\delta_0$ on it for some $\delta_0>0$. Choose a smooth function $h>0$ of $(s,t)\in\mathbb R^2$, invariant under $(s,t)\mapsto(s+P_0,t+P_0)$, equal to $L_{12}$ for $\delta_0\le t-s\le P_0-\delta_0$ and equal to $1$ outside $0<t-s<P_0$. Let $\tilde L$ solve $\tilde L_{12}=h$ with the values and first derivatives of $L$ on the line $t=s+P_0/2$. The characteristic triangle of a point of the strip $\delta_0\le t-s\le P_0-\delta_0$ stays in this strip, so $\tilde L=L$ there. By uniqueness $\tilde L$ has the periodicity of its data. Since $h$ is bounded below by a positive constant, $t\mapsto\tilde L_1(s,t)$ and $s\mapsto\tilde L_2(s,t)$ are increasing diffeomorphisms of $\mathbb R$. So $r=\tilde L_1$, $r'=-\tilde L_2$ (that is $r=-p$) defines an exact symplectic twist diffeomorphism of the full annulus, with generating function $-\tilde L$. It agrees with $T$ near $\mathcal C$. Birkhoff's theorem for exact conservative twist maps (Theorem 5.1.3 in arXiv:2308.06356) says that $\mathcal C$ is a Lipschitz graph. The map induced on the base is a homeomorphism of degree one with the stated lift. It is Lipschitz since $T$ is smooth.

(b) Let $p(s)$ be the graph, $U'=p$, and $M(s,t)=L(s,t)+U(s)-U(t)$. Then $M_t(s,t)=L_2(s,t)-L_2(f^{-1}(t),t)$ and both first arguments are in $(t-P_0,t)$. By $L_{12}>0$ this is positive for $t<f(s)$ and negative for $t>f(s)$. So $M(s,\cdot)$ has its strict maximum at $t=f(s)$. The function $s\mapsto M(s,f(s))$ is Lipschitz and has derivative zero wherever $f$ is differentiable, as $M_s=L_1+p=0$ and $M_t=0$ on the graph. So the maximum is a constant $\mu$. $U(s+P_0)-U(s)=c_U$ is constant. Hence $\sum L(s_i,s_{i+1})=\sum M(s_i,s_{i+1})+U(s_0+jP_0)-U(s_0)\le4\mu+jc_U$, with equality exactly if $s_{i+1}=f(s_i)$ for all $i$.

(c) The rotation by $\pi$ maps $\mathcal C$ to an invariant circle with the same $j$ and lift $\hat f(s)=f(s-P_0/2)+P_0/2$. By (b) the orbits of $f$ and of $\hat f$ are the maximisers of the same problem, so $f=\hat f$. So $g(s)=f^2(s)-jP_0/2$ satisfies $g(g(s))=f^4(s)-jP_0=s$. An increasing involution is the identity, so $f^2(s)=s+jP_0/2$. As $j$ is odd, the third vertex is $-A$ and the fourth is $-Q$. If $j=1$ and $f(s)-s\ge P_0/2$, then $f^2(s)\ge f(s)+P_0/2\ge s+P_0$, a contradiction. If $j=3$ and $f(s)-s\le P_0/2$, then $f^2(s)\le s+P_0$, a contradiction. By central symmetry an advance of less than $P_0/2$ is a polar angle less than $\pi$. $\square$

## 2. Two envelopes, extrema, curvature (Lemmas 3 and 4)

For boundary points $A,B$ of polar angles $\theta$ and $\theta+\pi/2+z$, $|z|<\pi/2$, let $x=|A|$, $y=|B|$, $u=|z|$ (the offset),
$$D=A\times B=xy\cos z,\quad p=xy\sin u,\quad S=H(x^2+y^2+2p)+H(x^2+y^2-2p),\quad F_\pm(x,y,z)=S\pm D .$$
$F_\pm$ is even in $z$. The four arcs $A,B,-A,-B$ have total action $2F_-$ and total advance $P_0$. The four arcs $A,-B,-A,B$ have total action $2F_+$ and total advance $3P_0$. Both statements follow from $|B\mp A|^2=x^2+y^2\pm2xy\sin z$ and $A\times B=B\times(-A)=D$.

From now on both circles exist. Lemma 2 gives constants $C_\pm$ with
$$F_\pm\le C_\pm\ \text{ for all such pairs, and for each }A\text{ and each sign there is a }B\text{ with equality.}\tag{1}$$
The point $B$ is taken from the orbit of the circle with $j=1$ for the minus sign ($B=Q$) and from the circle with $j=3$ for the plus sign ($B=-Q$). We call it the minus contact and the plus contact of $A$. It depends continuously on $A$, and $z$ stays in a compact part of $(-\pi/2,\pi/2)$.

**Lemma 3.** Let $r(\theta)$ be the polar radius, $b=\min r$, $a=\max r$, and suppose $a>b$. (a) If $r'=0$ at $A$, then both contacts of $A$ are perpendicular to $A$ and $r'=0$ there. (b) $r$ has only the critical values $a$ and $b$. If $r(\theta)=b$, then $r(\theta\pm\pi/2)=a$, and conversely. $C_\pm=2H(a^2+b^2)\pm ab$. (c) At each plus contact $D\ge ab$ and $S\le S_0:=2H(a^2+b^2)$. (d) At a contact $B$ of $A$ (either sign) $\partial F_\pm/\partial x>0$. (e) $a<1$ and $a^2+(1-b)^2<1$.

*Proof.* (a) Let $\alpha,\beta$ be the outgoing angles at $A$ and $Q$. The centre of a flight is $X+Jv$. With reflection, the preceding and the following centre at $A$ are $A-\cos\alpha\,n_A\pm\sin\alpha\,v_A$, and in the same way at $Q$. The following centre at $A$ is the preceding one at $Q$. The flight that arrives at $A$ starts at $-Q$. So its centre is minus the following centre at $Q$. This gives
$$A-\cos\alpha\,n_A-\sin\alpha\,v_A=Q-\cos\beta\,n_Q+\sin\beta\,v_Q,\qquad A-\cos\alpha\,n_A+\sin\alpha\,v_A=-Q+\cos\beta\,n_Q+\sin\beta\,v_Q .$$
Half the sum and half the difference are $A-\cos\alpha\,n_A=\sin\beta\,v_Q$ and $Q-\cos\beta\,n_Q=-\sin\alpha\,v_A$. If $r'=0$ at $A$, then $A$ is parallel to $n_A$. As $\sin\beta>0$, $n_A$ is parallel to $v_Q$, so $n_A\perp n_Q$. Then $v_A$ is parallel to $n_Q$ and the second relation shows that $Q$ is parallel to $n_Q$. So $r'=0$ at $Q$ and $Q\perp A$.

(b) By (a) and central symmetry both contacts of a critical point of radius $x$ have the same radius $y=r(\theta+\pi/2)$. So $C_\pm=2H(x^2+y^2)\pm xy$. This fixes $xy$ and, as $H$ is increasing on $(0,4)$, also $x^2+y^2$, hence the unordered pair $\{x,y\}$. The critical values $a\ne b$ occur, so the pair is $\{a,b\}$.

(c) Subtract $F_-\le C_-=S_0-ab$ from $F_+=C_+=S_0+ab$, and add.

(d) Let $\xi=A/|A|$. The derivative of the total action of the closed polygon when $A$ moves along $\xi$ and $-A$ along $-\xi$ is $2\,\partial F_\pm/\partial x$. By Lemma 1(c) the terms with $J$ cancel, and at each of the two vertices the derivative is $(v_{in}-v_{out})\cdot\xi=2\sin\alpha\,n_A\cdot\xi>0$, because $O$ is inside.

(e) $a<1$ is in Lemma 1. The disk $\Delta_q$ at a minimum $q$ has its centre at distance $1-b$ from $O$ on the opposite ray. The perpendicular boundary point of radius $a$ is strictly inside. $\square$

**Parameters.** Let
$$K=\tfrac12(a^2+b^2)=1-c,\quad c=\cos m_0,\ \ s_n=\sin m_0,\quad d=\frac{a^2-b^2}{a^2+b^2}=\kappa c,\quad k=\sqrt{1-d^2},\quad \tau=\tan\tfrac{m_0}2=\frac{s_n}{1+c}.$$
So $m_0\in(0,\pi/2)$, $a^2=K(1+d)$, $b^2=K(1-d)$, $ab=D_0:=Kk$, $K=s_n\tau$, $s_n^2=K(1+c)$. By Lemma 3(e), $2K<2b$, so $K<1-d$, which is $d<c$. So **$0<\kappa<1$**. The case $\kappa=0$ is the circle. Every noncircular table has parameters in the open square $(m_0,\kappa)\in(0,\pi/2)\times(0,1)$.

**Half arcs.** For a pair with $D>0$ let $m_1\le m_2$ be the lengths of the arcs with chords$^2$ $x^2+y^2-2p$ and $x^2+y^2+2p$, and $m=(m_1+m_2)/2$, $n=(m_2-m_1)/2$, $g=\cos n$. Since chord$^2=2-2\cos m_i$ and $H=\frac12(m_i+\sin m_i)$,
$$\tfrac12(x^2+y^2)=1-g\cos m,\qquad p=\sin m\sin n,\qquad S=m+g\sin m .\tag{2}$$
Let $G=g-\cos m$, $\sigma=\frac12(x^2+y^2)-K=c-g\cos m$, $e=\frac12(x^2-y^2)$. Then $G\ge0$ because $n\le m$, and
$$G^2=(K+\sigma)^2-p^2=D^2+e^2,\qquad \sin^2m-x^2=G\cos m-e,\qquad \sin^2m-y^2=G\cos m+e,\tag{3}$$
$$(\sin^2m-x^2)(\sin^2m-y^2)=D^2-G^2\sin^2m .\tag{4}$$
*Proof.* $(1-g\cos m)^2-(1-\cos^2m)(1-g^2)=(g-\cos m)^2$ and $x^2y^2=D^2+p^2$ give the first. $x^2=1-g\cos m+e$ gives $\sin^2m-x^2=\cos m(g-\cos m)-e$. The product is $G^2\cos^2m-e^2=G^2-e^2-G^2\sin^2m$. $\square$

At the pair $(a,b)$ with $z=0$: $n=0$, $m=m_0$, $S_0=m_0+s_n$, $C_\pm=S_0\pm D_0$.

**Monotonicity.** For fixed $x,y$ the function $F_-$ depends on $D>0$ only, and
$$\frac{dF_-}{dD}=\frac{D}{G\sin m}-1,\qquad\text{so } F_- \text{ is nondecreasing in } D \text{ on } [D_1,\sqrt{x^2y^2}]\text{ if }\sin^2m\ge\max(x^2,y^2)\text{ at }D_1 .\tag{5}$$
*Proof.* From (2), $dS=(dG+\cos m\,d\sigma)/\sin m$. (Insert $dG=dg+\sin m\,dm$, $d\sigma=-\cos m\,dg+g\sin m\,dm$.) Here $d\sigma=0$ and $G\,dG=D\,dD$. As $D$ grows, $G$ grows and $g\cos m=1-\frac12(x^2+y^2)>0$ is fixed, so $g$ grows, $\cos m>0$ decreases and $\sin m$ grows. So the condition persists, and by (4) $D\ge G\sin m$. $\square$

**Lemma 4.** Let $r(\theta_0)=b$ and $\alpha=r''(\theta_0)$, $\beta=r''(\theta_0+\pi/2)$. Then either $\alpha=0$, or $\alpha=bd$ and $\beta=-ad$. In both cases $\alpha<b(a^2-b^2)/a^2$.

*Proof.* Let $\Phi_\pm(s,t)=F_\pm(r(\theta_0+s),r(\theta_0+\pi/2+t),t-s)-C_\pm\le0$, with equality at $(0,0)$. The gradient vanishes there. By (1) and Lemma 3(a) there is a continuous $t(s)$ with $t(0)=0$ and $\Phi_\pm(s,t(s))=0$. So the Hessian is negative semidefinite and not definite, and its determinant is zero. At $z=0$, using (2), $H'=1/(4\tau)$ and $H''=-1/(16\sin^2(m_0/2)\sin m_0)=-1/(8Ks_n)$ at $u=2K$,
$$\partial_xF_\pm=\tfrac b\tau\pm a,\qquad \partial_yF_\pm=\tfrac a\tau\pm b,\qquad \partial_z^2F_\pm=8a^2b^2H''\mp ab=-ab\,\gamma_\pm,\quad \gamma_\pm=\tfrac k{s_n}\pm1 .$$
$\gamma_->0$ since $k^2-s_n^2=c^2(1-\kappa^2)>0$. With $P_\pm=\alpha\,\partial_xF_\pm$ and $Q_\pm=\beta\,\partial_yF_\pm$ the Hessian is $\begin{pmatrix}P-ab\gamma&ab\gamma\\ab\gamma&Q-ab\gamma\end{pmatrix}$, so $PQ=ab\gamma(P+Q)$ for both signs. Let $\alpha\ne0$, so $\alpha>0$ and $P_+>0$. The plus equation then gives $Q_+\ne0$, so $\beta\ne0$. $\partial_yF_->0$ because $a>b$ and $\tau<1$, so $Q_-\ne0$. If $P_-$ were zero, the minus equation would give $Q_-=0$. So all are nonzero and
$$\frac1{\alpha\,\partial_xF_\pm}+\frac1{\beta\,\partial_yF_\pm}=\frac1{ab\gamma_\pm}.$$
This linear system for $1/\alpha,1/\beta$ is regular, because $(\frac b\tau-a)(\frac a\tau+b)-(\frac b\tau+a)(\frac a\tau-b)=2(b^2-a^2)/\tau\ne0$. Its solution is $1/\alpha=1/(bd)$, $1/\beta=-1/(ad)$. Indeed
$$\frac1{bd(\frac b\tau\pm a)}-\frac1{ad(\frac a\tau\pm b)}=\frac{a^2-b^2}{\tau abd(\frac b\tau\pm a)(\frac a\tau\pm b)}=\frac{2K}{ab\left(ab\frac{1+\tau^2}{\tau}\pm2K\right)}=\frac1{ab(\frac k{s_n}\pm1)},$$
where $a^2-b^2=2Kd$, $(1+\tau^2)/\tau=2/s_n$ and $ab=Kk$ were used. Finally $b(a^2-b^2)/a^2=2bd/(1+d)>bd$, because $d<1$. $\square$

## 3. The plus contact equation (Lemmas 5, 6 and 7)

Fix $(m_0,\kappa)$ and a radius $x$ with $x^2=K(1+dX)$, $X\in[-1,1]$. Let $q=1-X^2$ and $\epsilon=\kappa dq$. For a pair with first radius $x$ and $D>0$ write
$$1-g=K\epsilon N,\qquad m-m_0=\tau\epsilon M,\qquad w=N(1-\kappa X).$$

**Lemma 5.** Let $\mu=m-m_0$, $\mathrm{DD}=\frac{c-\cos m}{K\epsilon M}$, $\mathrm{DS}=\frac{\sin m-s_n}{\mu}-0$ and define
$$\Sigma=cN+gM\,\mathrm{DD},\quad Q=N-M\,\mathrm{DD},\quad T=c-2Q+2dX\Sigma-\epsilon(\Sigma^2-Q^2).$$
Then $\sigma=K\epsilon\Sigma$, $G=K(1-\epsilon Q)$, $D^2=K^2(k^2+\epsilon T)$, $y^2=K(1+dY)$ with $Y=-X+2\kappa q\Sigma$, and
$$p=K\kappa\sqrt q\,\pi,\qquad \pi=\tfrac{\sin m}{s_n}\sqrt{Nc(1+c)(1+g)} .$$
The pair satisfies $F_+=C_+$ exactly if
$$M(1+\mathrm{DS})=N s_n^2\,\frac{\sin m}{s_n}-\frac{s_n\,T}{D/K+k}.\tag{6}$$
The quotients are the entire functions $\mathrm{DD}=[\cos\frac\mu2+\frac{c\varrho}2\mathrm{sc}]\,\mathrm{sc}$, $\mathrm{DS}=[c\cos\frac\mu2-\frac{s_n^2\varrho}2\mathrm{sc}]\,\mathrm{sc}$ with $\mathrm{sc}=\frac{\sin(\mu/2)}{\mu/2}$ and $\varrho=\epsilon M/(1+c)$, $\mu=s_n\varrho$.

*Proof.* $c-\cos m=c(1-\cos\mu)+s_n\sin\mu=2\sin\frac\mu2(c\sin\frac\mu2+s_n\cos\frac\mu2)$ and $\mu s_n=s_n^2\epsilon M/(1+c)=K\epsilon M$ give DD. $\sin m-s_n=2\sin\frac\mu2(c\cos\frac\mu2-s_n\sin\frac\mu2)$ gives DS. Then $\sigma=c-g\cos m=c(1-g)+g(c-\cos m)=K\epsilon\Sigma$ and $G=(1-c)-(1-g)+(c-\cos m)=K(1-\epsilon Q)$. $e=x^2-K-\sigma=K(dX-\epsilon\Sigma)$ and $D^2=G^2-e^2$ give $D^2/K^2=1-d^2X^2-2\epsilon Q+2dX\epsilon\Sigma-\epsilon^2(\Sigma^2-Q^2)$. As $1-d^2X^2=k^2+d^2q=k^2+c\epsilon$, this is $k^2+\epsilon T$. $y^2=2(K+\sigma)-x^2$ gives $Y$. $p^2=\sin^2m(1-g)(1+g)$ with $1-g=K\kappa^2cqN$ and $s_n^2=K(1+c)$ gives $\pi$. Finally $F_+-C_+=\mu+(\sin m-s_n)-(1-g)\sin m+(D-D_0)$ with $D-D_0=K\epsilon T/(D/K+k)$. Divide by $\tau\epsilon$ and use $K/\tau=s_n$. $\square$

The program also uses the equal forms $T=(1-2w)-K-2w\frac{\kappa X s_n^2}{1-\kappa X}+2M\mathrm{DD}(1+gdX)-\epsilon(\Sigma-Q)(\Sigma+Q)$, from $2N(1-\kappa X)=2w$ and $c^2=1-s_n^2$, and $\Sigma-Q=(1+g)M\mathrm{DD}-KN$.

By Lemma 3(c) every plus contact has $T\ge0$. The **clipped equation** is (6) with $T$ replaced by $T^+=\max(T,0)$ and $D/K$ by $\sqrt{k^2+\epsilon T^+}$. It is the equation $m+g\sin m+\max(D,D_0)=S_0+D_0$, where $D:=0$ if $G^2-e^2<0$. Both equations have the same solutions with $T\ge0$.

**Lemma 6.** For fixed $x$ and $g=\cos n\in[0,1]$ the function $\Psi(m)=m+g\sin m+\max(D,D_0)$ is strictly increasing on $\{m\in[n,\pi]\}$. So the clipped equation has at most one root with $\sin m>0$ and $G>0$. If a plus contact with $N=N_c$ exists, then for each $N\in[0,N_c]$ there is exactly one such root $m(N)$ in $[n,\pi]$, and it is continuous in $N$.

*Proof.* The derivative of $m+g\sin m$ is $1+g\cos m>0$ for $m<\pi$. Where $D>D_0$, differentiate $D^2=G^2-e^2$ with $G_m=\sin m$, $e_m=-g\sin m$. This gives $D\,D_m=\sin m\,(G+ge)\ge0$, since $|e|<G$ and $g\le1$. For $m\in(0,\pi)$ and $n\in[0,\pi/2]$, $G>0$ means $m>n$. For existence, at $m=\pi$ we have $\Psi\ge\pi+D_0>S_0+D_0$, because $S_0<\frac\pi2+1<\pi$. At $m=n$, $G=0$, so $\Psi(n)=n+\frac12\sin2n+D_0$. The contact has $m_c>n_c$ (because $G_c\ge D_c>0$), so $S_0\ge S_c>n_c+\frac12\sin2n_c\ge n+\frac12\sin2n$ for $n\le n_c$. Continuity follows from strict monotonicity. $\square$

**Lemma 7 (range of contacts).** Let $w_f>0$ and let the clipped root at $w=w_f$ exist with $T<0$, $G>0$, $\sin m>0$. Then every plus contact at this $x$ has $w<w_f$. This holds with $w_f=0.54$ for all $(c,\kappa,X)$ with $\kappa X\le0.8$.

*Proof.* Let $N_f=w_f/(1-\kappa X)$ and suppose there is a plus contact with $N_c\ge N_f$. Then $N_c>N_f$ by uniqueness, and $m(N)$, $T(N)$ are continuous on $[N_f,N_c]$ by Lemma 6, with $T(N_f)<0\le T(N_c)$. Let $N_1$ be the first zero of $T$ after $N_f$.

*Curve $S=S_0$.* Where $T<0$ the root satisfies $m+g\sin m=S_0$. So $m'=dm/dg=-\sin m/(1+g\cos m)<0$, which means that $m$ strictly increases with $N$. Along this curve, by $D^2=G^2-e^2$, $dG=dg+\sin m\,dm$, $de=\cos m\,dg-g\sin m\,dm$,
$$\tfrac12\frac{dD^2}{dg}=G-e\cos m-\frac{\sin^2m\,(G+ge)}{1+g\cos m}=\frac{(G\cos m-e)(g+\cos m)}{1+g\cos m}.\tag{7}$$

*Case $m(N_1)<\pi/2$.* $S_0=m+g\sin m\le m+\sin m$ gives $m(N_1)\ge m_0$. So $\sin m\ge s_n>a\ge x$ (as $s_n^2=K(1+c)>K(1+d)$), and by (3) $G\cos m-e=\sin^2m-x^2>0$. Also $g\ge g_c\ge0$. So (7) is positive at $N_1$, and $D^2$ strictly decreases with $N$ there. But $D^2<D_0^2$ just before $N_1$, a contradiction.

*Case $m(N_1)\ge\pi/2$.* At the contact $1-g_c\cos m_c=\frac12(x^2+y^2)<1$, so $m_c<\pi/2$. Let $N_2<N_c$ be the last point with $m(N_2)=\pi/2$. If $T(N_2)<0$, then $m$ strictly increases at $N_2$, so $m>\pi/2$ just after $N_2$, a contradiction. If $T(N_2)\ge0$, then $D\ge D_0$ and $S\le S_0$ there. With $m=\pi/2$ this gives $D_0\le D\le G=g\le S_0-\frac\pi2=\cos i-i$, where $i=\frac\pi2-m_0\in(0,\frac\pi2)$. But $k^2>1-c^2$, so $D_0=Kk>(1-\sin i)\cos i$. So $i<\sin i\cos i$, which is false.

The last statement of the lemma is the inequality $T/c<0$ at $w=0.54$. It is proved by the program (Claim 2). There the root is computed for $T^+=0$, that is on the curve $S=S_0$. If $T<0$ at this root, it is the clipped root. Writing $M=NR$, $\varrho=c\varrho_1$, $\sin m/s_n=1+c\,\mathsf e$, $\mathrm{DD}=1+c\,\mathsf f$, $\mathrm{DS}=c\,\mathsf s$, equation (6) is $R=s_n^2(1+c\mathsf e)/(1+c\mathsf s)$ and $Q=cN\frac{\mathsf s+c-s_n^2(\mathsf e+\mathsf f+c\mathsf e\mathsf f)}{1+c\mathsf s}$. So $T/c=1-2Q/c+2\kappa X\Sigma-\kappa^2q(\Sigma^2-Q^2)$ is regular at $c=0$. $\square$

## 4. The exact value of $F_-$ against the maximum (Lemma 8)

Let $\lambda=1-\kappa$. Consider the pair of a boundary point of radius $a$ and a point of radius $y\in[b,a]$, $y^2=K(1-d+2d\eta)$, $\eta\in[0,1]$, with determinant $D'=K\delta'>0$. Let $m',g',G'$ be its quantities in (2) and
$$\Gamma=G'/K=\sqrt{d^2(1-\eta)^2+\delta'^2},\quad g'=\tfrac12\Big(K\Gamma+\sqrt{K^2\Gamma^2+4c(1-K\kappa\eta)}\Big),\quad \cos m'=c\,\frac{1-K\kappa\eta}{g'},$$
$$\omega=\Big(1+\frac{1-K\kappa\eta}{g'}\Big)\frac{\delta'^2-(1-d-\kappa\eta K)\,(d(1-\eta)+1-\kappa\eta)}{(\Gamma+1-\kappa\eta)(1+c/g')\,g'},\qquad \mathcal Q=\frac{2(1-\kappa\eta)-\lambda+c\omega}{\delta'+\Gamma\sin m'} .$$

**Lemma 8.** $\sin^2m'=s_n^2+c^2K\omega$, $\sin^2m'-a^2=Kc(\lambda+c\omega)$, $\sin^2m'-y^2=Kc(2(1-\kappa\eta)-\lambda+c\omega)$, and
$$\frac{s_n}{Kc^2}\,(F_--C_-)\ \ge\ \lambda\,s_n\Big(\frac{1+\kappa}{k+s_n}-\mathcal Q\Big)+c\,\omega\Big(\mathcal A-s_n\mathcal Q\Big),\qquad \mathcal A=\frac14\sum_{j=1}^4\sqrt{\frac{1-K\omega j/4}{1+\frac{c^2}{1+c}\omega j/4}} .$$

*Proof.* $e'=\frac12(a^2-y^2)=Kd(1-\eta)$ gives $\Gamma$. $\sigma'=K\kappa c\eta$, so $g'\cos m'=c-\sigma'=c(1-K\kappa\eta)$. With $G'=g'-\cos m'$ this is a quadratic equation for $g'$, whose positive root is given. Let $1-g'=K\nu$ and $\hat\delta=\kappa\eta-\nu$. Then $g'-(1-K\kappa\eta)=K\hat\delta$, so $c-\cos m'=cK\hat\delta/g'$ and $\sin^2m'-s_n^2=(c-\cos m')(c+\cos m')=c^2K\omega$ with $\omega=(1+\frac{1-K\kappa\eta}{g'})\hat\delta/g'$. Next $K\Gamma=g'-c(1-K\kappa\eta)/g'$ and $K(1-\kappa\eta)=(1-K\kappa\eta)-c$ give $\Gamma-(1-\kappa\eta)=\hat\delta(1+c/g')$. Multiply by $\Gamma+(1-\kappa\eta)$ and use $d(1-\eta)-(1-\kappa\eta)=-(1-d-\kappa\eta K)$. This is the stated $\omega$. The two differences follow from $s_n^2=K(1+c)$, $a^2=K(1+\kappa c)$ and the formula for $y^2$.

Let $\Lambda(m)=m+\frac12\sin2m$. From $g'=G'+\cos m'$ and (4), $F_-=\Lambda(m')+G'\sin m'-D'=\Lambda(m')-\frac{(\sin^2m'-a^2)(\sin^2m'-y^2)}{D'+G'\sin m'}$. For the pair $(a,b)$, $C_-=\Lambda(m_0)-\frac{K^2c^2\lambda(1+\kappa)}{K(k+s_n)}$. So
$$\frac{F_--C_-}{Kc^2}=\frac{\Lambda(m')-\Lambda(m_0)}{Kc^2}+\frac{\lambda(1+\kappa)}{k+s_n}-(\lambda+c\omega)\mathcal Q .$$
With $\zeta=\sin^2m$, $d\Lambda=2\cos^2m\,dm=\sqrt{(1-\zeta)/\zeta}\,d\zeta$ on $(0,\pi/2]$. Substituting $\zeta=s_n^2+c^2K\omega t$ gives $1-\zeta=c^2(1-K\omega t)$, $\zeta=s_n^2(1+\frac{c^2}{1+c}\omega t)$ and
$$\frac{s_n(\Lambda(m')-\Lambda(m_0))}{Kc^3}=\omega\int_0^1\sqrt{\frac{1-K\omega t}{1+\frac{c^2}{1+c}\omega t}}\,dt\ \ge\ \omega\mathcal A .$$
If $\omega>0$ the integrand decreases in $t$ and the right Riemann sum is a lower bound. If $\omega<0$ it increases, the sum is an upper bound, and the factor $\omega$ reverses the inequality. $\square$

## 5. Two steps through an intermediate point (Lemma 9)

**Lemma 9.** Fix $(m_0,\kappa)$. Suppose there are $X_1\in(-1,1)$ and $\vartheta\in(0,\pi/2)$ such that, with $x_1^2=K(1+dX_1)$,

1. the pair of radii $a,x_1$ with $D'=ax_1\sin\vartheta$ has $F_->C_-$ and $\sin m'\ge a$,
2. for every pair of radii $x_1$ and $y$ with offset $u$ that satisfies (6), $T\ge0$ and $b\le y\le a$, the pair of radii $a,y$ with $D'=ay\cos(u+\vartheta)$ has $D'>0$, $F_->C_-$ and $\sin m'\ge a$.

Then no noncircular table with these parameters has both circles.

*Proof.* Let $r(0)=b$, so $r(\pi/2)=a$. Let $M_*$ be the boundary point at angle $\pi/2$. Choose $\theta_1\in(0,\pi/2)$ with $r(\theta_1)=x_1$ and call this point $A_1$. Seen from $M_*$ the pair $(M_*,A_1)$ has offset $\theta_1$ (rotate $A_1$ by $\pi$, which changes nothing), so its determinant is $ax_1\cos\theta_1$. If $\theta_1\le\pi/2-\vartheta$, this is at least $ax_1\sin\vartheta$. By (5) and condition 1, $F_->C_-$, which contradicts (1). So $\frac\pi2-\theta_1<\vartheta$.

Let $B$ be the plus contact of $A_1$, at angle $\theta_1+\frac\pi2+z$, $|z|=u$. By Lemmas 3(c) and 5 it is one of the pairs in condition 2. So $u+\vartheta<\pi/2$. The angle from $M_*$ to $B$ is $\theta_1+z$, which is positive since $\theta_1>\frac\pi2-\vartheta>u$, and less than $\pi$. So the offset of $(M_*,B)$ is $|z-(\frac\pi2-\theta_1)|<u+\vartheta$. Its determinant is larger than $D'=ay\cos(u+\vartheta)>0$. By (5) and condition 2, $F_->C_-$ for this pair, which contradicts (1). $\square$

In terms of Lemma 5, in condition 2, $\eta=\frac12(1-X_1)+\kappa q\Sigma$ and $D'=\frac a{x_1}(D\cos\vartheta-p\sin\vartheta)$. In condition 1, $\eta=\frac12(1+X_1)$. For accuracy the program uses $1-\eta=\frac{1+X}2\big(1-(1-\frac\lambda{1-\kappa X})2w\big)+\kappa q(N-\Sigma)$, which follows from $\kappa qN=\kappa(1-X)(1+X)\frac w{1-\kappa X}$ and $\frac{\kappa(1-X)}{1-\kappa X}=1-\frac\lambda{1-\kappa X}$, and $N-\Sigma=KN-gM\mathrm{DD}$. The condition $\sin m'\ge a$ is $\lambda+c\omega\ge0$ by Lemma 8.

## 6. Comparison with the ellipse (Lemma 10)

Let $E$ be the ellipse with semi-axes $b$ (at polar angle $0$) and $a$. Its arc in the first quadrant is $E(t)=(b\cos t,a\sin t)$, $|E(t)|^2=K(1-d\cos2t)$. For a point of radius $x$, $X=-\cos2t$. The conjugate vector is $E'(t)$ and $E(t)\cdot E'(t)=Kd\sqrt q$, $E(t)\times E'(t)=ab=Kk$, $E(t+h)=\cos h\,E(t)+\sin h\,E'(t)$. A step $h$ with $\tan h=\kappa\sqrt q\,\mathsf h$, $\mathsf h=\frac1{\kappa(1+X)+\varpi}$, $\varpi\ge0$, stays in the first quadrant, because $\tan h\le\sqrt q/(1+X)=\cot t$.

Now let $A$ be any point of radius $x$ and $B$ a plus contact of $A$ with $z=-u$. Put $A'=\cos h\,A+\sin h\,A^*$, where $A^*$ is the vector with $A\cdot A^*=Kd\sqrt q$ and $A\times A^*=Kk$. Let $x'=|A'|$, let $\Delta>0$ be the angle from $A$ to $A'$, and $D_1=A'\times B$.

**Lemma 10.** Fix $(m_0,\kappa)$. Suppose that for each $X\in(-1,1)$ and each solution of (6) with $T\ge0$ there is $\varpi\ge0$ such that $D_1>0$, $\sin m'\ge\max(x',y)$ and $F_->C_-$ for the pair $(A',B)$, where $m'$ is the half sum (2) of this pair. Then no noncircular table with these parameters has both circles.

*Proof.* Since $r$ is not constant, there is an angle, which we call $0$, with $r(0)=b$ and $r>b$ on some interval $(0,\varepsilon)$. Let $\Theta$ be the first angle after $0$ with $r=a$. By Lemma 3(b) $\Theta\le\pi/2$, and $r'\ne0$ on $(0,\Theta)$, because the critical values are only $a,b$, $r<a$ there, and a return to $b$ would need an interior local maximum of value in $(b,a)$. So $r$ increases strictly from $b$ to $a$ on $[0,\Theta]$, with $r'>0$ inside. Let $\theta_c(x)$ be the inverse function, $\theta_E(x)$ the corresponding function for $E$, and $\varphi=\theta_c-\theta_E$ on $[b,a]$. $\varphi$ is continuous, $\varphi(b)=0$ and $\varphi(a)=\Theta-\frac\pi2\le0$.

*$\varphi>0$ near $b$.* The polar radius of $E$ at the angle $0$ has second derivative $b(a^2-b^2)/a^2$. By Lemma 4 $r''(0)$ is smaller. So $r<r_E$ for small positive angles, and $\theta_c>\theta_E$ for $x$ near $b$.

So $\varphi$ has a positive maximum at some $x\in(b,a)$. Let $A$ be the boundary point at the angle $\theta_c(x)$, where $r'>0$, and $B$ its plus contact. The derivative of $F_+$ in the angle of $A$ vanishes, so $\partial_xF_+\,r'=\partial_zF_+$. By Lemma 3(d) $\partial_zF_+>0$. But $\partial_zF_+=2xy\cos z\,(H'(x^2+y^2+2xy\sin z)-H'(x^2+y^2-2xy\sin z))-xy\sin z$ has the sign of $-z$, as $H'$ is decreasing. So $z=-u<0$. Take $A'$ as above. Then $b\le x<x'\le a$ or $x'\ge x$ on the first quadrant arc of $E$ and $\theta_E(x')=\theta_E(x)+\Delta$. By the choice of $x$, $\theta_c(x')-\theta_c(x)\le\theta_E(x')-\theta_E(x)=\Delta$. So the boundary point $A''$ of radius $x'$ at the angle $\theta_c(x')$ is ahead of $A$ by $\Delta'\in(0,\Delta]$. The offset of $(A'',B)$ is $u+\Delta'\le u+\Delta<\frac\pi2$, where the last step is $D_1>0$. So the determinant of $(A'',B)$ is at least $D_1$. By (5), $F_->C_-$ for $(A'',B)$, which contradicts (1). $\square$

**The normalised form.** With $q>0$ and the notation of Lemma 5 let
$$h_1=\frac{\mathsf h(1-X\kappa\mathsf h)}{1+\kappa^2\mathsf h^2q},\quad \bar s=h_1+\Sigma,\quad \bar r=h_1-\Sigma,\quad \mathsf P=\frac{\big(\pi+\mathsf h\frac{\epsilon\pi+kD/K}{1+dX}\big)^2}{1+\kappa^2\mathsf h^2q},\quad \bar e=2X\kappa\bar r+\kappa^2q\bar r^2-1,$$
$$\bar G=\sqrt{(1+\epsilon\bar s)^2-\kappa^2q\mathsf P},\quad \bar\gamma=\frac{2c\bar s+\kappa^2c^2q\bar s^2-\mathsf P}{\bar G+1},\quad \bar D=\sqrt{\bar G^2-d^2(1+q\bar e)}.$$
Then $x'^2=K(1+d(X+2\kappa qh_1))$, $\sigma'=K\epsilon\bar s$, $e'=Kd(X+\kappa q\bar r)$, $A'\cdot B=K\kappa\sqrt{q\mathsf P}$ in absolute value, $G'=K\bar G=K(1+\kappa^2q\bar\gamma)$, $D_1=K\bar D$. *Proof.* $|A'|^2$ corresponds to $-\cos(2t+2h)=X\cos2h+\sqrt q\sin2h=X+2\kappa qh_1$. This and $Y=-X+2\kappa q\Sigma$ give $\sigma'$ and $e'$. $A^*=(Kd\sqrt q\,A+Kk\,JA)/x^2$ gives $A^*\cdot B=(Kd\sqrt q\,p+KkD)/x^2$ and $A^*\times B=(Kd\sqrt q\,D-Kk\,p)/x^2$. The first gives $\mathsf P$. The rest is (3) with $d^2(X+\kappa q\bar r)^2=d^2(1+q\bar e)$. The second gives
$$\frac{D_1}{K\cos h}=\frac DK\Big(1+\frac{\epsilon\mathsf h}{1+dX}\Big)-\frac{\kappa^2q\mathsf hk\pi}{1+dX}.\quad\square$$

Let $m'=m_0+\mu'$. The identity
$$S'-S_0=\frac{(G'-K)+c\sigma'}{s_n}-\frac{(1-\cos\mu')(g'+c)}{s_n}+(\mu'-\sin\mu')\tag{8}$$
holds. *Proof.* Multiply by $s_n$ and insert $G'-K=g'-\cos m'-1+c$ and $c\sigma'=c^2-cg'\cos m'$. With $c\cos\mu'-s_n\sin\mu'=\cos m'$ the right side becomes $s_n\mu'-s_n^2+g'(\cos\mu'-c\cos m')$, and $\cos\mu'-c\cos m'=s_n\sin m'$. $\square$

Furthermore $\bar D-k=\kappa^2q\frac{\bar\gamma(\bar G+1)-c^2\bar e}{\bar D+k}$. Insert this and (8) into $F_--C_-=(S'-S_0)-(D_1-D_0)$ and divide:
$$\frac{s_n(F_--C_-)}{Kc^2\kappa^2q}=\frac{\bar\gamma}{1+s_n}+s_n\bar R+\bar s-E_1+E_2,\qquad \bar R=\frac{\bar\gamma(\bar D+k-\bar G-1)+c^2\bar e}{c^2(\bar D+k)},$$
where $E_1$, $E_2$ come from the last two terms of (8). Since $(\bar G+\bar D)(\bar D-\bar G)=-\kappa^2c^2(1+q\bar e)$, $(k-1)(k+1)=-\kappa^2c^2$ and $\bar G-1=\kappa^2q\bar\gamma$, one finds the form without a division by $c^2$ that the program uses,
$$\bar R=\frac{\bar e(1+k)-\kappa^2\bar\gamma-\kappa^2\frac{\bar\gamma(\bar G+1)-c^2\bar e}{\bar D+k}}{(\bar G+\bar D)(1+k)} .$$
*Check.* Multiply both forms by $(\bar D+k)(\bar G+\bar D)(1+k)$. The difference is $\bar e\,[(1+k)(\bar G-k)-\kappa^2q\bar\gamma(1+k)-\kappa^2c^2]=\bar e\,[(1+k)(1-k)-d^2]=0$.

*Bounds for $E_1,E_2$.* Let $1-g'=K\kappa^2q\,\bar n$. From the quadratic equation for $g'$, with $j=\sqrt{K^2\bar G^2+4c(1-K\kappa^2q\bar s)}$ and $K^2+4c=(1+c)^2$, $\bar n=-\frac12\big[\bar\gamma+\frac{K\bar\gamma(\bar G+1)-4c\bar s}{j+1+c}\big]$. Then $c-\cos m'=cK\kappa^2qL$ with $L=(\bar s-\bar n)/g'$. So $\sin^2m'=s_n^2(1+\frac{c\kappa^2qL(c+\cos m')}{1+c})=:s_n^2\varsigma^2$. The sine is concave on $[0,\pi]$, so $|\cos m_0-\cos m'|=|\int_{m_0}^{m'}\sin|\ge|\mu'|\,s_n(1+\varsigma)/2$, and $|\mu'|\le cK\kappa^2qL_s/s_n$ with $L_s=2|L|/(1+\varsigma)$. With $1-\cos\mu'\le\mu'^2/2$ this gives $E_1\le\frac{(g'+c)\kappa^2qL_s^2}{2(1+c)}$. $E_2\ge0$ if $L\ge0$. If $L<0$, then $\mu'-\sin\mu'\ge-|\mu'|^3/6$ gives $E_2\ge-\frac{cK\kappa^4q^2L_s^3}{6(1+c)}$. $\square$

The conditions $\sin m'\ge x'$ and $\sin m'\ge y$ are, after division by $Kc$, $1-\kappa(X+2\kappa qh_1)+\kappa^2qL(c+\cos m')\ge0$ and $1-\kappa Y+\kappa^2qL(c+\cos m')\ge0$.

## 7. The computation

All inequalities are proved by `verify.py` in outward rounded interval arithmetic. Each operation in double precision has relative error at most $2^{-53}$. The result is moved outward by $3\cdot10^{-16}$ times its size plus $10^{-300}$. Cosine and sine quotients are alternating series on $[0,1.2]$ with a proved tail (a larger argument marks the box as not decided). A box is a product of intervals for the variables. For each quantity the program carries an interval for the value and intervals for the partial derivatives over the box. The lower bound of a quantity is the better one of the natural bound and the mean value bound (value at the centre minus the sum of derivative bound times radius). The function $\max(T,0)$ has the generalised gradient. The root $M$ is Lipschitz and piecewise smooth, so the mean value bound is valid along segments. If a square root has an argument interval that touches zero, its derivative bound is infinite and only the natural bound is used.

The root $M$ of the clipped equation is enclosed by an interval Newton step. If the Newton image of an interval lies strictly inside the interval, the interval contains exactly one root for every parameter in the box. The program also checks $G>0$ and $\sin m>0$ on the enclosure. By Lemma 6 this root is then the one from geometry. A box is accepted if the enclosure is valid and either the wanted inequalities hold on the box or $T<0$ on the box. In the second case it contains no plus contact. Boxes that are not accepted are bisected. So the final answer does not depend on how auxiliary points ($\varpi$, $X_1$, $\vartheta$) were chosen.

**Contact range (Claim 2).** $T/c<0$ at $w=0.54$ for $c,\kappa\in[0,1]$, $X\in[-1,1]$, $\kappa X\le0.8$.

**The square $(m_0,\kappa)$** is covered by three regions. The borders are the cells listed in the function `cells`. Exact rational arithmetic checks that they cover everything.

- **Region F (Claim 3)**, moderate $\kappa$ (up to $0.8$ for $s_n\le0.15$, going down to $0.56$ for $s_n\ge0.75$). The hypotheses of Lemma 10 are proved for all $X\in[-1,1]$ and $\sqrt w\in[0,0.735]$. Chart A has the variables $(s_n,\kappa)$, $s_n\le0.9$. Chart B has $(\sqrt c,\kappa)$, $\sqrt c\le0.7$. They overlap since $0.7^4+0.9^2>1$.
- **Region K (Claim 4)**, larger $\kappa$ up to and including $1$. The hypotheses of Lemma 9 are proved with $X_1\in\{0,\frac14,\frac12,\frac34\}$ and $\vartheta$ constant on each base box, for all $w\in[0,0.54]$. Near $w=\frac12$ the variable is $v$ with $w=\frac12-v^2$. Near $c=0,\kappa=1$ chart P is used, $\sqrt c=\mathsf rb'$, $1-\kappa=\mathsf r^2(1-b'^2)$, $\mathsf r\le0.3$. Boxes in region C are left out.
- **Region C (Claim 5)**, $s_n^2+2(1-\kappa)\le\frac1{16}$. Here $k$ can be arbitrarily small. Put $s_n=\mathsf rb'$, $1-\kappa=\frac12\mathsf r^2(1-b'^2)$, $\mathsf r\in[0,\frac14]$, $b'\in[0,1]$, and take $X_1=\frac12$, $\vartheta=0.4\,\mathsf r$. Let $1-2w=\mathsf s^2a_2$ with a scale $\mathsf s$. Then $K,\lambda,1-d,k^2,M,T$ are $\mathsf s^2$ times regular quantities and $k,D/K,\delta',\sin\vartheta$ are $\mathsf s$ times regular quantities. In condition 2 also $1-\eta=\mathsf s^2(\ldots)$ and $\Gamma=\mathsf s(\ldots)$. The program cancels these powers in the formulas of Lemmas 5 and 8. The bound of Lemma 8 is $\mathsf s^2$ (condition 1) or $\mathsf s$ (condition 2) times a function that stays positive for $\mathsf s\to0$. Chart C1 has $\mathsf s=\mathsf r$ and $a_2\in[-\frac12,16]$. Charts C2 and C3 have $a_2=1$, $\mathsf s=\sqrt{1-2w}\in[0,1]$, $\mathsf r=\rho'\mathsf s$ and $\rho'\in[0,\frac14]$, with the variable $\sqrt{2w}$ in C3. These charts contain all $w\in[0,\frac12+\frac14\mathsf r^2]$. For larger $w$ Lemma 7 is used with the face $a_2=-\frac12$ (cell FC).

**Audit (Claim 6).** At random parameters the plus contact is computed with 50 digits from the definition of $H$ and $F_+=C_+$ alone. The program compares its enclosures for $M,T,\Sigma,D,\sin m$, the determinants, the monotonicity terms and the normalised values of $F_--C_-$ with the values from the definition. This is a test of the formulas and of the code. It is not part of the proof.

## 8. Conclusion

Suppose the table is not a circle and both circles exist. Its parameters satisfy $0<m_0<\frac\pi2$ and $0<\kappa<1$ (Section 2). By the exact covering check, $(m_0,\kappa)$ lies in region F, K or C. By Lemma 7 with Claim 2 (or the face in Claim 5) all plus contacts lie in the range of $w$ that the program treats. In region F the hypotheses of Lemma 10 hold by Claim 3. In regions K and C the hypotheses of Lemma 9 hold by Claims 4 and 5. Each lemma gives a contradiction. So $a=b$ and the boundary is a circle centred at $O$. $\blacksquare$

## 9. Scope

Central symmetry is used in Lemma 2(c) and everywhere after it. The question of Bialy for tables without central symmetry stays open. $C^\infty$ smoothness is assumed as in the question. The condition $R>\max\rho$ is used in Lemma 1. Every value of $R$ with this property is allowed, so there is no extra smallness condition on the field.
E
grep -n ';' out/proof.md | head; tail -6 work/log/single.txt | cut -c1-250; date -u

description:
Write the full proof and check for style and run progress
````

### TOOL RESULT  2026-12-28T08:04:39

````
NEGATIVE CONTROL: correctly rejected: two step test with the angle theta twenty to thirty times too small
NEGATIVE CONTROL: correctly rejected: contact range w<0.45 instead of w<0.54
NEGATIVE CONTROL: correctly rejected: corner cover with theta=1.5 r instead of 0.4 r
What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.
total time 302 s with 1 process(es)
ALL CLAIMS PASS
Mon Dec 28 08:04:39 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:05:15

````
command:
cd /WORK/PC-9011259
echo "(08:05) single-core verify: ALL PASS 302 s. out/proof.md written (Lemmas 1-10). NEXT: speed margin, polish proof, README/summary.json/log/sources, self-attack list." >> notes.md
grep CLAIM work/log/single.txt | cut -c1-330
python3 - <<'E'
import re
r=[l.split() for l in open('work/log/vj.txt')]
from collections import defaultdict
d=defaultdict(lambda:[0,0,0])
for l in r:
    k=l[0]+l[1];d[k][0]+=1;d[k][1]+=int(l[-3]);d[k][2]+=float(l[-1])
print(dict(d))
E
sort -k1,2 work/log/vj.txt | awk '$NF>4.5'
cat > work/prof.py <<'E'
import sys,cProfile,pstats;sys.path.insert(0,'out');sys.argv=['x']
import verify as v
cProfile.run("v.coverK('A',(.3,.35,.88,.95),1e6);v.coverK('A',(.6,.65,.8,.88),1e6)",'/tmp/pk_9011259');pstats.Stats('/tmp/pk_9011259').sort_stats('cumtime').print_stats(14)
E
OMP_NUM_THREADS=1 python3 work/prof.py | grep verify.py | cut -c1-110

description:
See where checker time goes
````

### TOOL RESULT  2026-12-28T08:05:20

````
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
CLAIM 2: PASS  T<0 on the face w=0.54 for all c, kappa in [0,1], X in [-1,1] with kappa X<=0.8 (38362 boxes, 3 s)
CLAIM 3: PASS  region F: every plus contact violates the minus bound at a later ellipse point (40 cells, 518776 boxes, 63 s)
CLAIM 4: PASS  region K: the two step inequalities hold (99 cells, 448192 boxes, 205 s). Regions F, K, C cover all (m0,kappa): yes (exact)
CLAIM 5: PASS  region C, sin(m0)^2+2(1-kappa)<=1/16: the rescaled two step inequalities hold, field zero included (8722 boxes, 4 s)
CLAIM 6: PASS  audit at 50 digits against the definition of the action: 5044 enclosures correct, contacts tested (F,K,C)=(61, 61, 60), face formula errors 0 []
ALL CLAIMS PASS
{'CS1': [1, 15, 0.0], 'CFC': [1, 21, 0.3], 'FA': [36, 416090, 53.199999999999996], 'CC1': [2, 2210, 1.8], 'CC2': [1, 2209, 0.9], 'CC3': [1, 4267, 1.0], 'WW': [1, 38362, 2.8], 'FB': [4, 102686, 9.3], 'KA': [72, 339180, 151.1], 'KB': [21, 98342, 41.5], 'KP': [6, 10670, 8.7]}
        2    0.009    0.005    4.753    2.377 /WORK/PC-9011259/out/verif
     3984    0.192    0.000    3.302    0.001 /WORK/PC-9011259/out/verif
      112    0.002    0.000    3.220    0.029 /WORK/PC-9011259/out/verif
      112    0.018    0.000    2.828    0.025 /WORK/PC-9011259/out/verif
    89052    0.226    0.000    1.988    0.000 /WORK/PC-9011259/out/verif
     8100    0.041    0.000    1.704    0.000 /WORK/PC-9011259/out/verif
   115156    0.721    0.000    1.686    0.000 /WORK/PC-9011259/out/verif
     4520    0.054    0.000    1.626    0.000 /WORK/PC-9011259/out/verif
     9040    0.131    0.000    1.487    0.000 /WORK/PC-9011259/out/verif
   223724    0.825    0.000    0.859    0.000 /WORK/PC-9011259/out/verif
    67416    0.165    0.000    0.695    0.000 /WORK/PC-9011259/out/verif
     1792    0.173    0.000    0.668    0.000 /WORK/PC-9011259/out/verif
````

## ASSISTANT  2026-12-28T08:05:25

Region K takes two thirds of the time because each small cell is processed alone, so the vectorised code runs on tiny arrays. Batching many cells together does the same checks faster.

### TOOL CALL Bash  2026-12-28T08:05:35

````
command:
cd /WORK/PC-9011259
cp out/verify.py work/verify_v1.py
python3 - <<'E'
p='out/verify.py';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
R("lo, hi = np.array(lo, float).reshape(-1, 1), np.array(hi, float).reshape(-1, 1); D = len(lo); stack","lo, hi = np.array(lo, float), np.array(hi, float); lo, hi = lo.reshape(len(lo), -1), hi.reshape(len(hi), -1); D = len(lo); stack")
R("def coverK(ch, cell, limit, cap=60, B=400):\n    stack = [(np.array([[cell[0]], [cell[2]]]), np.array([[cell[1]], [cell[3]]]))]; tot = 0",
  "def coverK(ch, cells_, limit, cap=60, B=400):\n    a = np.array(cells_, float).reshape(-1, 4).T; stack = [(a[[0, 2]], a[[1, 3]])]; tot = 0")
R("""    kind, ch, cell = j; t = time.time()
    if kind == 'F': r = cover([cell[0], cell[2], -1., 0.], [cell[1], cell[3], 1., FZ], lambda *a: testF(*a, ch), 1.5e6)""",
"""    kind, ch, cell = j; t = time.time()
    if kind == 'F': a = np.array(cell, float).T; o = np.ones(len(cell)); r = cover([a[0], a[2], -o, 0*o], [a[1], a[3], o, FZ*o], lambda *a: testF(*a, ch), 2e6)""")
R("r = coverK(ch, cell, 1e6)","r = coverK(ch, cell, 2e6)")
R("L = [('W', 'W', None)]+[('C', *x) for x in CELLSC]+[('F', *x) for x in F]+[('K', *x) for x in K]; L.sort(key=lambda j: -(j[0] == 'F')*(j[2][3] if j[0] == 'F' else 0))",
"L = [('W', 'W', None)]+[('C', *x) for x in CELLSC]                                      # cells of one chart are bisected together in groups\n    for kind, cl, size in (('F', F, 5), ('K', K, 12)):\n        for ch in 'ABP': g = [r for c, r in cl if c == ch]; m = -(-len(g)//size); L += [(kind, ch, g[i::m]) for i in range(m)]")
R("return sum(r[3] for r in s), all(r[4] for r in s), sum(r[5] for r in s), len(s)","return sum(r[3] for r in s), bool(s) and all(r[4] for r in s), sum(r[5] for r in s), sum(len(r[2]) if k in 'FK' else 1 for r in s)")
R("print('   open cell', r[:4])","print('   open cells in', r[:2], str(r[2])[:300])")
open(p,'w').write(s)
s=open('out/proof.md').read()
def P(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
P("$\\mathrm{DS}=\\frac{\\sin m-s_n}{\\mu}-0$","$\\mathrm{DS}=\\frac{\\sin m-s_n}{\\mu}$")
P("Then $b\\le x<x'\\le a$ or $x'\\ge x$ on the first quadrant arc of $E$ and $\\theta_E(x')=\\theta_E(x)+\\Delta$.","Seen on $E$, the point $A'$ lies later on the first quadrant arc, where the radius increases from $b$ to $a$. So $x<x'\\le a$ and $\\theta_E(x')=\\theta_E(x)+\\Delta$.")
open('out/proof.md','w').write(s)
E
cd out; OMP_NUM_THREADS=1 timeout 118 python3 -I verify.py --jobs 6 > ../work/log/v2.txt 2>&1; cut -c1-240 ../work/log/v2.txt

description:
Batch the cells, polish two proof lines, and rerun the checker

timeout:
120000
````

### TOOL RESULT  2026-12-28T08:06:24

````
numpy 2.3.4 python 3.12.9
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
CLAIM 2: PASS  T<0 on the face w=0.54 for all c, kappa in [0,1], X in [-1,1] with kappa X<=0.8 (38362 boxes, 3 s)
CLAIM 3: PASS  region F: every plus contact violates the minus bound at a later ellipse point (40 cells, 518776 boxes, 43 s)
CLAIM 4: PASS  region K: the two step inequalities hold (99 cells, 448192 boxes, 56 s). Regions F, K, C cover all (m0,kappa): yes (exact)
CLAIM 5: PASS  region C, sin(m0)^2+2(1-kappa)<=1/16: the rescaled two step inequalities hold, field zero included (8722 boxes, 4 s)
CLAIM 6: PASS  audit at 50 digits against the definition of the action: 5044 enclosures correct, contacts tested (F,K,C)=(61, 61, 60), face formula errors 0 []
NEGATIVE CONTROL: correctly rejected: ellipse comparison with the later point moved back to the contact point
NEGATIVE CONTROL: correctly rejected: two step test with the angle theta twenty to thirty times too small
NEGATIVE CONTROL: correctly rejected: contact range w<0.45 instead of w<0.54
NEGATIVE CONTROL: correctly rejected: corner cover with theta=1.5 r instead of 0.4 r
What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.
total time 48 s with 6 process(es)
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-28T08:06:48

````
command:
cd /WORK/PC-9011259; mkdir -p out/src out/runs
cat > out/src/independent_test.py <<'E'
"""Floating point test of the two key inequalities, written from the definition of the action only.
It shares no formula and no code with verify.py.  Usage: python3 -I independent_test.py SEED N
For random radii (a,b) all plus contacts (y,u) of a point of radius x are found by bisection of F_+(x,y,u)=C_+ in u
(F_+ decreases in u) for a grid of y in [b,a].
Ellipse test: for each contact some later ellipse point x' violates F_-<=C_- for every offset between u and u+Delta.
Two step test: some (x1,theta) violates F_-<=C_- in both steps.  This is a test, not a proof."""
import sys
import numpy as np
np.seterr(all='ignore')
H = lambda u: np.arcsin(np.sqrt(u)/2)+np.sqrt(u*(4-u))/4
def F(x, y, u, s): e = 2*x*y*np.sin(u); q = x*x+y*y; return H(q+e)+H(np.maximum(q-e, 0))+s*x*y*np.cos(u)
def contacts(a, b, x, n=400):
    C = F(a, b, 0., 1); y = b+(a-b)*(np.linspace(0, 1, n)); y = np.unique(np.concatenate([y, b+(a-b)*np.linspace(0, 1, n)**4, a-(a-b)*np.linspace(0, 1, n)**4])); y = y[F(x, y, 0., 1) >= C]
    lo, hi = np.zeros(len(y)), np.full(len(y), np.pi/2)
    for _ in range(60): m = (lo+hi)/2; g = F(x, y, m, 1) >= C; lo = np.where(g, m, lo); hi = np.where(g, hi, m)
    return y, lo
def ellipse_test(a, b, x):
    y, u = contacts(a, b, x); Cm = F(a, b, 0., -1); t = np.arccos(np.clip(np.sqrt((a*a-x*x)/(a*a-b*b)), 0, 1)); th = np.arctan2(a*np.sin(t), b*np.cos(t)); best = np.full(len(y), -9.)
    for tt in t+(np.pi/2-t)*np.linspace(.01, 1, 100):
        xp = np.hypot(b*np.cos(tt), a*np.sin(tt)); De = np.arctan2(a*np.sin(tt), b*np.cos(tt))-th; v = np.min([F(xp, y, u+De*f, -1)-Cm for f in np.linspace(0, 1, 9)], axis=0); best = np.maximum(best, np.where(u+De < np.pi/2, v, -9))
    return best.min() if len(y) else np.inf, len(y)
def two_step_test(a, b):
    Cm = F(a, b, 0., -1); best = -9.; k = 2*a*b/(a*a+b*b)
    for X in (0., .25, .5, .75):
        x = np.sqrt((a*a+b*b)/2+(a*a-b*b)/2*X); y, u = contacts(a, b, x)
        for th in k*np.linspace(.15, 1.3, 60):
            s1 = F(a, x, np.linspace(0, np.pi/2-th, 9), -1).min()-Cm; v = np.min([F(a, y, u*f+th*g, -1)-Cm for f, g in ((1, 1), (1, .5), (1, 0), (.5, .5), (0, 0))], axis=0); s2 = np.where(u+th < np.pi/2, v, -9).min(); best = max(best, min(s1, s2))
    return best
def main():
    rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2]); kF = lambda s: .8 if s < .15 else .74 if s < .25 else .66 if s < .4 else .62 if s < .55 else .6 if s < .75 else .56
    w1 = w2 = np.inf; n1 = n2 = c = 0; bad = []
    for _ in range(N):
        s, ka = rng.uniform(.05, .999), rng.uniform(.05, .999); K = 1-np.sqrt(1-s*s); d = ka*np.sqrt(1-s*s); a, b = np.sqrt(K*(1+d)), np.sqrt(K*(1-d))
        if ka <= kF(s):
            X = rng.uniform(-.97, .97); v, m = ellipse_test(a, b, np.sqrt(K*(1+d*X))); n1 += 1; c += m; w1 = min(w1, v)
            if v <= 0: bad.append(('ellipse', s, ka, X, v))
        else:
            v = two_step_test(a, b); n2 += 1; w2 = min(w2, v)
            if v <= 0: bad.append(('two step', s, ka, v))
    print(f"seed {sys.argv[1]}: ellipse test {n1} cases, {c} contacts, smallest excess {w1:.2e}. two step test {n2} cases, smallest excess {w2:.2e}. failures {len(bad)}", bad[:4])
main()
E
export OMP_NUM_THREADS=1
for i in 1 2 3 4 5 6 7 8 9 10; do timeout 100 python3 -I out/src/independent_test.py $i 150 > out/runs/ind_$i.txt 2>&1 & done; wait 2>/dev/null; cat out/runs/ind_*.txt | cut -c1-330

description:
Write and run an independent end-to-end test from the definition

timeout:
110000
````

### TOOL RESULT  2026-12-28T08:06:55

````
seed 1: ellipse test 94 cases, 58105 contacts, smallest excess 2.26e-05. two step test 56 cases, smallest excess -2.37e-03. failures 4 [('two step', 0.10951930851965908, 0.8333879349104845, np.float64(-0.0010629315401418649)), ('two step', 0.16811285555719035, 0.7461773475589445, np.float64(-0.0023675959959298942)), ('two step',
seed 10: ellipse test 103 cases, 62447 contacts, smallest excess 2.83e-05. two step test 47 cases, smallest excess -2.77e-04. failures 4 [('two step', 0.33406744439519653, 0.6654903473820774, np.float64(-0.00022229395290118692)), ('two step', 0.15519960950262407, 0.8378188931951479, np.float64(-0.00022432590650844908)), ('two st
seed 2: ellipse test 88 cases, 50366 contacts, smallest excess 1.32e-06. two step test 62 cases, smallest excess -1.34e-03. failures 4 [('two step', 0.06889530064671301, 0.8405141190148111, np.float64(-0.0010128206256991845)), ('two step', 0.2650681341278207, 0.7038867531539914, np.float64(-0.0013395481562644695)), ('two step', 
seed 3: ellipse test 92 cases, 55417 contacts, smallest excess 1.88e-05. two step test 58 cases, smallest excess -1.16e-03. failures 4 [('two step', 0.2150418705694907, 0.778670918794992, np.float64(-6.808178480915972e-05)), ('two step', 0.06163717681457711, 0.8195407072919846, np.float64(-0.0011575222560770981)), ('two step', 0
seed 4: ellipse test 84 cases, 52631 contacts, smallest excess 1.79e-05. two step test 66 cases, smallest excess -3.59e-05. failures 2 [('two step', 0.08982766728502573, 0.9183892839769237, np.float64(-3.588765873593913e-05)), ('two step', 0.05421489273369401, 0.9557132840054324, np.float64(-1.8666985262538738e-05))]
seed 5: ellipse test 91 cases, 53614 contacts, smallest excess -7.59e-06. two step test 59 cases, smallest excess -1.26e-03. failures 6 [('two step', 0.0637949300652588, 0.9356294813139365, np.float64(-8.536919316959324e-05)), ('two step', 0.13144867574140165, 0.8518355345984558, np.float64(-0.000466972217784245)), ('two step', 
seed 6: ellipse test 90 cases, 56342 contacts, smallest excess 9.10e-06. two step test 60 cases, smallest excess -1.86e-03. failures 3 [('two step', 0.11215641401374413, 0.8724557106934576, np.float64(-0.0003913563404847886)), ('two step', 0.15705773734086603, 0.7824580486520668, np.float64(-0.0018649014502397643)), ('two step',
seed 7: ellipse test 93 cases, 56060 contacts, smallest excess -1.25e-05. two step test 57 cases, smallest excess -2.60e-03. failures 5 [('two step', 0.053543795707420086, 0.8377152955818565, np.float64(-0.0009171629712358548)), ('two step', 0.25403883145073014, 0.6875051393181094, np.float64(-0.0025965205812004677)), ('ellipse'
seed 8: ellipse test 91 cases, 51909 contacts, smallest excess 3.56e-05. two step test 59 cases, smallest excess -9.35e-04. failures 1 [('two step', 0.06629651201227989, 0.8456618656108769, np.float64(-0.0009347666827382584))]
seed 9: ellipse test 90 cases, 54057 contacts, smallest excess 1.27e-05. two step test 60 cases, smallest excess -2.20e-03. failures 3 [('two step', 0.07077090416282081, 0.9328707364848776, np.float64(-7.189209747643366e-05)), ('two step', 0.15622718948887104, 0.7677969062464364, np.float64(-0.0022045980427960465)), ('two step',
````

### TOOL CALL Bash  2026-12-28T08:07:06

````
command:
cd /WORK/PC-9011259
cat > work/indchk.py <<'E'
import sys,numpy as np,re
src=open('out/src/independent_test.py').read().rsplit('main()',1)[0];exec(src)
def K2(s,ka):K=1-np.sqrt(1-s*s);d=ka*np.sqrt(1-s*s);return np.sqrt(K*(1+d)),np.sqrt(K*(1-d))
for s,ka in((.10951930851965908,.8333879349104845),(.16811285555719035,.7461773475589445),(.33406744439519653,.6654903473820774),(.0898,.918389),(.2150418705674907,.778670918794992)):
    a,b=K2(s,ka);Cm=F(a,b,0.,-1);k=2*a*b/(a*a+b*b);best={}
    for X in(0.,.25,.5,.75):
        x=np.sqrt((a*a+b*b)/2+(a*a-b*b)/2*X);y,u=contacts(a,b,x);D=x*y*np.cos(u);ok=D>=a*b*(1-1e-12)
        for th in k*np.linspace(.15,1.3,60):
            s1=F(a,x,np.linspace(0,np.pi/2-th,9),-1).min()-Cm;v=np.where(u+th<np.pi/2,np.min([F(a,y,u*f+th*g,-1)-Cm for f,g in((1,1),(1,.5),(1,0),(.5,.5),(0,0))],axis=0),-9)
            for nm,m in(('all',ok|True),('D>=ab',ok),('D<ab',~ok)):
                val=min(s1,v[m].min() if m.any() else 9);best[nm]=max(best.get(nm,-9),val)
    print(s,ka,{k_:float('%.3g'%v_) for k_,v_ in best.items()},'n contacts',ok.sum(),(~ok).sum())
E
python3 work/indchk.py
grep -n "seed 5\|seed 7" out/runs/ind_5.txt out/runs/ind_7.txt | grep -o "('ellipse'[^)]*)[^)]*)" 

description:
Separate failures by the condition D at least ab
````

### TOOL RESULT  2026-12-28T08:07:06

````
0.10951930851965908 0.8333879349104845 {'all': -0.00106, 'D>=ab': 0.00161, 'D<ab': -0.00106} n contacts 396 437
0.16811285555719035 0.7461773475589445 {'all': -0.00237, 'D>=ab': 0.00121, 'D<ab': -0.00237} n contacts 327 526
0.33406744439519653 0.6654903473820774 {'all': -0.000222, 'D>=ab': 0.00306, 'D<ab': -0.000222} n contacts 276 599
0.0898 0.918389 {'all': -3.66e-05, 'D>=ab': 0.00183, 'D<ab': -3.66e-05} n contacts 484 325
0.2150418705674907 0.778670918794992 {'all': -6.81e-05, 'D>=ab': 0.00326, 'D<ab': -6.81e-05} n contacts 356 498
('ellipse', 0.055876114825646236, 0.10492386693937875, -0.8518696261268696, np.float64(-7.586303454057419e-06))
('ellipse', 0.09427297381823893, 0.07874410340109028, -0.930781787689075, np.float64(-1.2459806573522636e-05))
````

### TOOL CALL Bash  2026-12-28T08:07:13

````
command:
cd /WORK/PC-9011259
python3 - <<'E'
p='out/src/independent_test.py';s=open(p).read()
s=s.replace("    return y, lo\n","    m = x*y*np.cos(lo) >= a*b*(1-1e-12); return y[m], lo[m]          # F_+=C_+ and F_-<=C_- force D>=ab at a contact\n")
s=s.replace("(F_+ decreases in u) for a grid of y in [b,a].","(F_+ decreases in u) for a grid of y in [b,a]. Solutions with determinant D<ab are dropped: with F_+=C_+ they have\nF_->C_-, so they cannot occur on a table with both circles.")
open(p,'w').write(s)
E
export OMP_NUM_THREADS=1
for i in 1 2 3 4 5 6 7 8 9 10; do timeout 110 python3 -I out/src/independent_test.py $i 200 > out/runs/ind_$i.txt 2>&1 & done; wait 2>/dev/null; cat out/runs/ind_*.txt | cut -c1-300; date -u

description:
Apply the contact condition and rerun the independent test

timeout:
115000
````

### TOOL RESULT  2026-12-28T08:07:20

````
seed 1: ellipse test 128 cases, 14185 contacts, smallest excess 4.22e-05. two step test 72 cases, smallest excess 6.98e-04. failures 0 []
seed 10: ellipse test 134 cases, 15460 contacts, smallest excess 4.33e-05. two step test 66 cases, smallest excess 7.85e-04. failures 0 []
seed 2: ellipse test 121 cases, 13669 contacts, smallest excess 1.65e-05. two step test 79 cases, smallest excess 8.41e-04. failures 0 []
seed 3: ellipse test 127 cases, 15099 contacts, smallest excess 3.21e-05. two step test 73 cases, smallest excess 5.57e-04. failures 0 []
seed 4: ellipse test 111 cases, 13485 contacts, smallest excess 2.41e-05. two step test 89 cases, smallest excess 1.01e-03. failures 0 []
seed 5: ellipse test 119 cases, 14544 contacts, smallest excess 1.68e-05. two step test 81 cases, smallest excess 2.18e-04. failures 0 []
seed 6: ellipse test 123 cases, 13963 contacts, smallest excess 4.78e-05. two step test 77 cases, smallest excess 2.92e-04. failures 0 []
seed 7: ellipse test 128 cases, 15782 contacts, smallest excess 1.02e-05. two step test 72 cases, smallest excess 5.64e-04. failures 0 []
seed 8: ellipse test 126 cases, 15185 contacts, smallest excess 5.50e-05. two step test 74 cases, smallest excess 8.28e-04. failures 0 []
seed 9: ellipse test 120 cases, 14393 contacts, smallest excess 2.73e-05. two step test 80 cases, smallest excess 2.90e-04. failures 0 []
Mon Dec 28 08:07:20 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:07:32

````
command:
cd /WORK/PC-9011259
cat > work/rangechk.py <<'E'
import numpy as np
src=open('out/src/independent_test.py').read().rsplit('main()',1)[0];exec(src)
rng=np.random.default_rng(5);mx=0;n=0;sg=9
for _ in range(1500):
    s,ka=rng.uniform(.02,.9999),rng.uniform(.02,.9999);X=rng.uniform(-.99,min(.99,.8/ka));K=1-np.sqrt(1-s*s);d=ka*np.sqrt(1-s*s);a,b=np.sqrt(K*(1+d)),np.sqrt(K*(1-d));x=np.sqrt(K*(1+d*X));y,u=contacts(a,b,x,150)
    if not len(y):continue
    e=2*x*y*np.sin(u);q=x*x+y*y;m1,m2=2*np.arcsin(np.sqrt(np.maximum(q-e,0))/2),2*np.arcsin(np.sqrt(q+e)/2);w=2*np.sin((m2-m1)/4)**2/(K*ka*d*(1-X*X))*(1-ka*X);n+=len(y);mx=max(mx,w.max())
print('contacts',n,'largest w from the definition',mx)
E
python3 work/rangechk.py
UA='Mozilla/5.0 (compatible; generic-research-client)'
curl -s -m 20 -A "$UA" https://api.github.com/repos/DelicateNorman/opposite-magnetic-fours/commits | python3 -c "
import sys,json
for c in json.load(sys.stdin)[:8]: print(c['sha'][:10],c['commit']['committer']['date'],c['commit']['message'].split(chr(10))[0][:90])"
python3 -I /TOOLS/list_issues.py PC-9011259 | tail -2
python3 -I /TOOLS/list_issues.py PC-11259 | tail -2
curl -s -m 20 -A "$UA" "https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/11259/comments" | python3 -c "
import sys,json
d=json.load(sys.stdin);print(len(d) if isinstance(d,list) else d)
for c in d if isinstance(d,list) else []: print(c['created_at'],c['body'][:500].replace(chr(10),' '))"
cat out/log.md | tail -5 | cut -c1-300

description:
Check the contact range, proposer repository and public issue thread
````

### TOOL CALL WebSearch  2026-12-28T08:07:33

````
query:
opposite magnetic fours billiard coexistence rotation numbers 1/4 3/4 centrally symmetric noncircular table impossible proof December 2026

mode:
extended
````

### TOOL RESULT  2026-12-28T08:07:37

````
contacts 96842 largest w from the definition 0.4999891833605615
62808fe934 2026-12-28T02:56:55Z Test Bialy's coexistence question by comparing the two four-impact actions
0 issue(s) name PC-9011259

1 issue(s) name PC-11259
1
2026-12-28T03:03:28Z Thank you for proposing this problem to Physics Commons.  What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer quest
- 2026-12-28 06:50 UTC. Finite-step angle bound computed numerically. A root-finding error (the minus action is not monotone in the angle) was found and fixed, and the runs were repeated. All 63 tested pairs of radii then gave more than a quarter turn. Not rigorous.
- 2026-12-28 06:52 UTC. The slope bound for plus contacts alone exceeds a quarter turn in all tests with a at most 0.3. It fails at a = 0.45 for some b, and at a = 0.6. The weak-field limit has a closed integral above a quarter turn.
- 2026-12-28 06:53 UTC. Low values close to the disk were traced to coarse partitions. They rise with refinement.
- 2026-12-28 06:54 UTC. Preparation finished. Next step is a proof of the negative answer.
- 2026-12-28 06:58 UTC. Prior-work search finished. No public answer found. The closest source is the analysis attached to the proposal (near-disk case and one box of radii). Existing constructions with two rational invariant circles concern walls without central symmetry and without a field.
````

### TOOL RESULT  2026-12-28T08:07:44

````
Web search results for query: "opposite magnetic fours billiard coexistence rotation numbers 1/4 3/4 centrally symmetric noncircular table impossible proof December 2026"

Links: [{"title":"Magnetic billiards: duality and magnetic Radon property","url":"https://arxiv.org/pdf/2610.33782"},{"title":"Birkhoff attractors for dissipative symplectic billiards","url":"https://arxiv.org/html/2509.13086v1"},{"title":"Effective rigidity away from the boundary for centrally-symmetric billiards","url":"https://arxiv.org/html/2209.12743"},{"title":"The Birkhoff-Poritsky conjecture for centrally-symmetric billiard tables","url":"https://arxiv.org/html/2008.03566v3"},{"title":"Magnetic billiards:duality and Radon property.","url":"https://arxiv.org/html/2610.33782v1"},{"title":"Effective rigidity away from the boundary for centrally symmetric billiards","url":"https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/effective-rigidity-away-from-the-boundary-for-centrally-symmetric-billiards/26C3CC262665033F5108F334AB20F714"},{"title":"EFFECTIVE RIGIDITY AWAY FROM THE BOUNDARY FOR CENTRALLY-SYMMETRIC BILLIARDS","url":"https://arxiv.org/pdf/2209.12743"},{"title":"The Birkhoff-Poritsky conjecture for centrally-symmetric billiard tables","url":"https://arxiv.org/pdf/2008.03566"},{"title":"[2610.33782] Magnetic billiards:duality and magnetic Radon property","url":"https://arxiv.org/abs/2610.33782"}]

The search didn't turn up a proof that 1/4 and 3/4 rotation curves cannot coexist. The closest hit is an open question, and the related results cover the separate 1/4 and 3/4 cases.

- **Open question:** A 2026 arXiv paper on magnetic billiards ("Magnetic billiards: duality and magnetic Radon property") asks whether a construction can produce tables with coexisting invariant curves of rotation numbers 1/4 and 3/4. Can one find a construction producing billiard tables with coexisting invariant curves of rotation numbers 1/4 and 3/4? The same paper notes that its constructions treat the two cases separately. In our construction we always separate between the cases of rotation numbers 1/4 and 3/4.
- **Magnetic case, related result:** The paper builds centrally symmetric convex tables near circles that have invariant curves of 4-periodic orbits with rotation number 1/4 or 3/4. Its abstract also shows that for discrete rotational symmetry of order k, such a curve exists only if the table is circular. We prove that in this case a rotational invariant curve consisting of $k$-periodic orbits exists, if and only if the billiard table is circular.
- **Non-magnetic (Birkhoff) case:** Papers on centrally symmetric Birkhoff billiards assume a 1/4 curve and its 3/4 partner together. One states We assume that α,ᾱ consist of 4-periodic orbits of rotation numbers 1/4 and 3/4 respectively. These are assumptions for a theorem, not a proof that the pair is impossible.
- **Symplectic (dissipative) case:** A separate paper shows that for centrally symmetric tables, an invariant curve of rotation number 1/4 is generic only in a limited sense. The set of strongly convex, centrally symmetric billiard tables whose associated symplectic billiard map does not have an invariant curve of rotation number 1/4 is dense among B_2.

Overall, I found no impossibility proof for the coexistence of 1/4 and 3/4 curves on a centrally symmetric noncircular table. The 2026 magnetic billiards paper treats it as open. The search did not check for a later result, so a specialist database search would be needed to rule one out.


````

### TOOL CALL Bash  2026-12-28T08:08:31

````
command:
cd /WORK/PC-9011259
(cd out; echo running > ../work/log/exit.txt; OMP_NUM_THREADS=1 setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo exit $? > ../work/log/exit.txt' >/dev/null 2>&1 &)
cat out/runs/ind_*.txt | sort -k2 -n > out/runs/independent_test.txt; rm out/runs/ind_*.txt
cat > out/README.md <<'E'
# Centrally symmetric magnetic billiards: circles of rotation number 1/4 and 3/4 coexist only in a disk

**Result.** Let the wall be a $C^\infty$ closed curve of positive curvature, centrally symmetric about the origin, and let the Larmor radius satisfy $R>\max\rho$. If the magnetic billiard map has, at this one value of $R$, an invariant essential circle of four-periodic states with rotation number 1/4 and another one with rotation number 3/4, then the wall is a circle. So the answer to the question is no: a noncircular wall of this class cannot carry both families. There is no closeness assumption and no extra condition on the field.

The question is item 1 of Section 14 of M. Bialy, *Magnetic billiards: duality and magnetic Radon property*, arXiv:2610.33782: "Can one find a construction producing billiard tables with coexisting invariant curves of rotation numbers 1/4 and 3/4?" It is answered here for centrally symmetric walls, which is the setting of the problem and of the magnetic Radon property.

The proof is computer assisted. `proof.md` reduces the theorem to explicit inequalities in at most four variables. `verify.py` proves these inequalities by interval arithmetic with outward rounding on the whole parameter range.

## Idea

Let $b<a$ be the extreme polar radii. Both circles together give two bounds $F_+\le C_+$ and $F_-\le C_-$ for all pairs of boundary points, and each point has a partner with $F_+=C_+$ (a plus contact).

- **Curvature.** At a minimum $r''$ is $0$ or exactly $bd$, $d=(a^2-b^2)/(a^2+b^2)$. This is less than for the ellipse with semi-axes $a,b$. So the wall starts slower than the ellipse, but it must reach the radius $a$ within a quarter turn. At the radius where it is most behind the ellipse, one keeps the partner of the plus contact and moves the point forward. This breaks $F_-\le C_-$ (region F).
- **Two steps.** For strongly noncircular parameters a comparison with the maximum and one intermediate point already breaks $F_-\le C_-$ (regions K and C). After rescaling this works uniformly down to zero field.

## Claims

1. At a minimum $r''\in\{0,bd\}$, and $bd<b(a^2-b^2)/a^2$, the value for the ellipse. Proved in `proof.md` (Lemma 4). The program confirms the identities in exact rational arithmetic at 66 parameter pairs.
2. All plus contacts lie in the range $w<0.54$ of the contact variable. Lemma 7 reduces this to one sign on a face, which the program proves.
3. Region F: the hypotheses of the ellipse comparison (Lemma 10) hold. Interval proof.
4. Region K: the hypotheses of the two step comparison (Lemma 9) hold. Interval proof. The program also checks exactly that the regions F, K and C cover all parameters.
5. Region C (the weak field corner $\sin^2m_0+2(1-\kappa)\le1/16$, the limit of zero field included): the rescaled hypotheses of Lemma 9 hold. Interval proof.
6. Audit: the formulas and the interval code agree with the definition of the action at random parameters with 50 digits. This is a test and not a part of the proof.

The theorem follows from Claims 1 to 5 and the written lemmas. The PASS lines of the program cover only the inequalities, not the written lemmas.

## Reproduce

    cd out
    python3 -I verify.py            # one core, a few minutes
    python3 -I verify.py --jobs 8   # the same work on 8 processes

Needs Python 3 with numpy and mpmath. The program prints one line per claim, runs four negative controls that must be rejected, and exits with 0 only if everything is as expected. `check_output.txt` is the saved output. Each accepted box is checked by itself, and the choices of auxiliary points are not trusted.

`src/independent_test.py` is a separate floating point test. It uses only the definition of the action and shares no formula with the proof. Its output for 2000 random parameters (no failure) is in `runs/independent_test.txt`.

## What was known, and what is new

- Bialy (arXiv:2610.33782) constructs noncircular centrally symmetric walls near circles with one of the two circles (Theorem 1.1). His Theorem 1.2 gives rigidity from one invariant circle of $k$-periodic orbits if the wall has the matching $k$-fold symmetry. For four-periodic orbits this is a quarter turn symmetry, which is not assumed here.
- The closest earlier result is by X. Zhang and Z. Cui (repository DelicateNorman/opposite-magnetic-fours, commit 62808fe, attached to the proposal of this problem). They derive the two bounds $F_\pm\le C_\pm$ and the perpendicular partners at extreme radii. They prove rigidity for $a/b$ close to 1 (not effective, $a\le a_0<1$) and exclude the box $a\in[0.58,0.62]$, $b\in[0.38,0.42]$. They state that the general question remains open. The reduction is theirs and is repeated in `proof.md` with full proofs.
- New here: the exact curvature at the extrema, the ellipse comparison, the two step comparison with the rescaled corner, and with them the theorem for all $(a,b)$.

## What stays open

Walls without central symmetry. Bialy's item 1 does not mention central symmetry, and the argument here uses it from Lemma 2(c) on.
E
cat > work/mkres.py <<'E'
import json,re
d=dict(
[setup field],claim="full solution",
title="No: a centrally symmetric magnetic billiard with both the 1/4 and 3/4 four-periodic circles is a disk",
open_part="The whole question: whether a noncircular centrally symmetric wall can carry, at one fixed R > max rho, invariant circles of four-periodic states of both rotation numbers 1/4 and 3/4 (Bialy, arXiv:2610.33782, Section 14, item 1, in the centrally symmetric setting).",
builds_on="None among numbered solutions. The reduction to two action bounds comes from the analysis attached to the problem proposal (issue #11259, repository DelicateNorman/opposite-magnetic-fours, commit 62808fe).",
result="Let the wall be a $C^\\infty$ closed curve of positive curvature, centrally symmetric, with $R>\\max\\rho$. If the magnetic billiard map has at this $R$ two invariant essential circles of four-periodic states, one of rotation number 1/4 and one of rotation number 3/4, then the wall is a circle. So a noncircular wall of this class cannot carry both families, with no closeness assumption and no further condition on the field. The two circles give two action bounds for all pairs of boundary points. From these we derive that at a minimum $b$ of the polar radius the second derivative is 0 or exactly $b(a^2-b^2)/(a^2+b^2)$, where $a$ is the maximum. This is smaller than for the ellipse with semi-axes $a,b$, so the wall falls behind the ellipse, and at the radius where it is most behind the second action bound fails. For strongly noncircular parameters a two step comparison with the maximum gives the contradiction, uniformly down to zero field. The remaining inequalities in at most four variables are proved by interval arithmetic on the complete parameter range.",
checker_note="verify.py proves the inequalities by branch and bound with outward rounded intervals on about one million boxes, checks exactly that the regions cover all parameters, compares its formulas with the definition of the action at 50 digits, and rejects four negative controls. The reduction to these inequalities is a written proof in proof.md.",
sources=[
"M. Bialy, Magnetic billiards: duality and magnetic Radon property, arXiv:2610.33782, https://arxiv.org/abs/2610.33782, the question (Section 14, item 1), the setting, Theorems 1.1 and 1.2",
"X. Zhang and Z. Cui, Can both magnetic fours coexist?, https://github.com/DelicateNorman/opposite-magnetic-fours (commit 62808fe), the reduction to two action bounds, perpendicular partners at extrema, the near-disk case and one excluded box",
"Discrete and Continuous Weak KAM Theory: an introduction through examples and its applications to twist maps, arXiv:2308.06356, https://arxiv.org/abs/2308.06356, Definition 5.1.1 and Theorem 5.1.3 (Birkhoff's graph theorem)",
"Effective rigidity away from the boundary for centrally symmetric billiards, arXiv:2209.12743, https://arxiv.org/abs/2209.12743, abstract, comparison with ordinary billiards"],
software="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1",
notes=[
"Method: two action envelopes, exact curvature at the extrema, comparison with an ellipse, two step comparison, interval branch and bound.",
"Hypotheses: C-infinity wall, positive curvature, central symmetry, R larger than the maximal radius of curvature, both circles at the same R.",
"Computer assisted: Claims 2 to 5 are interval proofs, the lemmas that connect them to the theorem are written proofs. Claim 6 is a test.",
"Classical input: Birkhoff's graph theorem for invariant circles of twist maps.",
"Closest earlier result: Zhang and Cui, rigidity for a/b close to 1 (not effective, a bounded away from R) and one excluded box of radii. New: all radii, including the weak field limit and a close to R.",
"Open: walls without central symmetry. Bialy's item 1 does not require central symmetry, so that version is not settled here."],
[setup field])
assert len(d['title'])<=110,len(d['title'])
t=json.dumps(d,indent=1,ensure_ascii=False);assert ';' not in t and '\\\\,' not in t;open('out/summary.json','w').write(t+'\n');print(len(d['title']),len(re.findall(r'[.] ',d['result']))+1)
E
python3 work/mkres.py
python3 - <<'E'
import subprocess,datetime
u=datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')
open('out/log.md','a').write(f"""- 2026-12-28 07:19 UTC (session start 06:59 UTC). Reduction rechecked. Exact formulas for the contact equation and for the minus action at the maximum found and tested. The ellipse comparison and the two step comparison work in all double precision tests.
- 2026-12-28 07:34 UTC. First interval covers fail near the weak field corner because of cancellation. Formulas rewritten without cancellation. The slabs that failed before now close.
- 2026-12-28 07:41 UTC. Corner rescaled by the field scale. It closes with a few thousand boxes, zero field included. A planned hand proof for the corner was dropped.
- 2026-12-28 07:42 UTC. Curvature at the extrema: the two degenerate second order conditions give exactly bd and -ad.
- 2026-12-28 07:45 UTC. All regions closed, the complete parameter square is covered. A face check degenerated at c=0 and was replaced by a separate statement with the factor c divided out.
- 2026-12-28 07:57 UTC. Self-contained checker written. Bugs found on the way: a coarser angle grid left one cell open, a rounding edge at c=0 left two cells open, and the audit had the maximum on the wrong side. All fixed.
- 2026-12-28 08:04 UTC. First complete run on one core passes. The known statement that the radius grows from b to a over exactly a quarter turn was weakened to at most a quarter turn, which is all that the proof needs.
- 2026-12-28 08:06 UTC. Independent test from the definition of the action first reported failures. Cause: it kept solutions with D<ab, which cannot be contacts. With this condition 2000 random cases pass.
- {u}. Search for prior work repeated (public issues, the proposal thread, the proposers' repository, web, citing papers, theses and personal pages). No answer to the question found. Deliverables written.
""")
s=open('out/sources.md').read()
s=s.rstrip()+"""

Added while writing the proof (2026-12-28):

- Discrete and Continuous Weak KAM Theory: an introduction through examples and its applications to twist maps, https://arxiv.org/abs/2308.06356 . Section 5.1.1 read. Taken: Definition 5.1.1 (exact conservative twist map) and Theorem 5.1.3 (Birkhoff: an invariant essential circle is a Lipschitz graph).
- M. Bialy, https://arxiv.org/abs/2610.33782 . Sections 1 and 14 and the proof in Section 5 read again. Taken: exact wording of the question and of Theorems 1.1 and 1.2.
- X. Zhang and Z. Cui, https://github.com/DelicateNorman/opposite-magnetic-fours . File proof.md read again up to "Relative roundness". Commit list checked: still one commit.
"""
open('out/sources.md','w').write(s)
E
grep -l ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json; grep -n -i "notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]" out/* 2>/dev/null | head; cat work/log/exit.txt; tail -2 out/check_output.txt | cut -c1-200

description:
Start the final run and write README, result, log and sources
````

### TOOL RESULT  2026-12-28T08:08:31

````
101 8
<stdin>:2: DeprecationWarning: datetime.datetime.utcnow() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent datetimes in UTC: datetime.datetime.now(datetime.UTC).
running
numpy 2.3.4 python 3.12.9
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
````

## ASSISTANT  2026-12-28T08:08:42

All deliverables are written. While the final run finishes, I'm working through the required self-review checklist, including recomputing every stored constant at 50 digits.

### TOOL CALL Bash  2026-12-28T08:08:52

````
command:
cd /WORK/PC-9011259
cat > work/constchk.py <<'E'
import mpmath as mp;mp.mp.dps=50
f=mp.factorial;u=mp.mpf(2)**-53
print('cos tail',[1/f(2*n) - mp.mpf(1)/v for n,v in enumerate((1,2,24,720,40320,3628800))]==[0]*6,'sinc',[f(2*n+1)-v for n,v in enumerate((1,6,120,5040,362880,39916800))]==[0]*6)
print('dcos',[f(2*n)/n-v for n,v in enumerate((2,12,240,10080,725760),1)],'dsinc',[f(2*n+1)/n-v for n,v in enumerate((6,60,1680,90720,7983360),1)],'ds3',[f(2*n+3)/n-v for n,v in enumerate((120,2520,120960,9979200),1)])
print('cubic coefficient upper bound of 1/6:',mp.mpf(.16667)>mp.mpf(1)/6,' rounding pad: 3e-16(1-u)-u*(1+3e-16) >',mp.nstr(mp.mpf(3e-16)*(1-2*u)-2*u,5),'(needs >0 with 2u for the two roundings)')
print('FZ^2-WTOP',mp.nstr(mp.mpf(.735)**2-mp.mpf(.54),5),'  .7^4+.9^2-1',mp.nstr(mp.mpf(.7)**4+mp.mpf(.9)**2-1,5),' .75^2+.7^2-1',mp.nstr(mp.mpf(.75)**2+mp.mpf(.7)**2-1,5))
# order of terms: alternating series decreasing for z<=1.2
print('terms decrease',all(mp.mpf('1.2')/((2*n+1)*(2*n+2))<1 for n in range(6)))
E
python3 work/constchk.py
cat >> notes.md <<'E'
## SELF-ATTACK CHECKLIST (08:12)
- Direction of bounds: cub is an upper bound of a subtracted term (.16667>1/6, up() everywhere, Ln=upper bound of |L_s|). Riemann sum: lower for omega>0, upper times negative omega. T kill uses upper bound. D'>0, mono, value use lower bounds. pad 3e-16 covers two roundings.
- Stored constants: work/constchk.py, all factorial constants exact.
- Printed numbers: no enclosures printed in README/result except w<0.54 (tested face w=0.54), region borders (exact).
- PASS meaning: claim lines name inequalities, last line says what rests on proof.md.
- Parameter ends: kappa=1 and c=0 included in covers, k->0 region C, kappa=0 is the disk, X=+-1 included (q=0, factor divided out), alpha=0 case handled, D'=0 excluded, m>=pi/2 handled in Lemma 7.
- Model: C-infinity, R>max rho, first return, lifts in (0,P0), both circles same R: same as question.
- Claim type: full solution of the centrally symmetric question as stated in proposal. Title says centrally symmetric.
- Closest earlier result: Zhang-Cui named in README, summary.json, proof.md.
- Independent test: 2000 cases, first failures explained (D<ab not a contact).
E
sleep 50; cat work/log/exit.txt; tail -4 out/check_output.txt | cut -c1-200

description:
Recompute stored constants, record checklist, check final run

timeout:
90000
````

### TOOL RESULT  2026-12-28T08:09:42

````
cos tail True sinc True
dcos [mpf('0.0'), mpf('0.0'), mpf('0.0'), mpf('0.0'), mpf('0.0')] dsinc [mpf('0.0'), mpf('0.0'), mpf('0.0'), mpf('0.0'), mpf('0.0')] ds3 [mpf('0.0'), mpf('0.0'), mpf('0.0'), mpf('0.0')]
cubic coefficient upper bound of 1/6: True  rounding pad: 3e-16(1-u)-u*(1+3e-16) > 7.7955e-17 (needs >0 with 2u for the two roundings)
FZ^2-WTOP 0.000225   .7^4+.9^2-1 0.0501  .75^2+.7^2-1 0.0525
terms decrease True
running
numpy 2.3.4 python 3.12.9
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
````

## ASSISTANT  2026-12-28T08:09:48

Every stored constant is exact or errs on the safe side, and the rounding pad covers both roundings. Waiting for the final single-core run.

### TOOL CALL Bash  2026-12-28T08:09:50

````
command:
cd /WORK/PC-9011259
for i in $(seq 1 11); do grep -q exit work/log/exit.txt && break; sleep 10; done
cat work/log/exit.txt; cut -c1-260 out/check_output.txt; ls -la out out/src out/runs | awk '{print $5,$9}'; python3 -c "
import json;d=json.load(open('out/summary.json'));print(sorted(d))"; date -u

description:
Wait for the final run and inspect deliverables

timeout:
118000
````

### TOOL RESULT  2026-12-28T08:10:40

````
exit 0
numpy 2.3.4 python 3.12.9
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
CLAIM 2: PASS  T<0 on the face w=0.54 for all c, kappa in [0,1], X in [-1,1] with kappa X<=0.8 (38362 boxes, 3 s)
CLAIM 3: PASS  region F: every plus contact violates the minus bound at a later ellipse point (40 cells, 518776 boxes, 41 s)
CLAIM 4: PASS  region K: the two step inequalities hold (99 cells, 448192 boxes, 54 s). Regions F, K, C cover all (m0,kappa): yes (exact)
CLAIM 5: PASS  region C, sin(m0)^2+2(1-kappa)<=1/16: the rescaled two step inequalities hold, field zero included (8722 boxes, 4 s)
CLAIM 6: PASS  audit at 50 digits against the definition of the action: 5044 enclosures correct, contacts tested (F,K,C)=(61, 61, 60), face formula errors 0 []
NEGATIVE CONTROL: correctly rejected: ellipse comparison with the later point moved back to the contact point
NEGATIVE CONTROL: correctly rejected: two step test with the angle theta twenty to thirty times too small
NEGATIVE CONTROL: correctly rejected: contact range w<0.45 instead of w<0.54
NEGATIVE CONTROL: correctly rejected: corner cover with theta=1.5 r instead of 0.4 r
What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.
total time 129 s with 1 process(es)
ALL CLAIMS PASS
 
 
4096 .
4096 ..
5069 README.md
4096 __pycache__
1421 check_output.txt
3024 log.md
38617 proof.md
3940 summary.json
4096 runs
3059 sources.md
4096 src
42142 verify.py
 
 
 
4096 .
4096 ..
1381 independent_test.txt
 
 
 
4096 .
4096 ..
3417 independent_test.py
['builds_on', 'checker_note', 'claim', 'notes', 'open_part', 'result', 'software', 'sources', 'title', 'verdict']
Mon Dec 28 08:10:40 UTC 2026
````

## ASSISTANT  2026-12-28T08:10:45

The final run passes: exit 0, all claims, 129 s on one core. Last cleanup: remove my `__pycache__`, confirm the log and sources files kept their earlier entries, and add the closing log entry.

### TOOL CALL Bash  2026-12-28T08:10:46

````
command:
cd /WORK/PC-9011259
rm -r out/__pycache__
wc -lc out/sources.md out/log.md; cut -c1-90 out/sources.md; cut -c1-70 out/log.md
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Final run on one core: all six claims pass, four negative controls rejected, 129 s, exit code 0. Output saved." >> out/log.md
python3 -I /TOOLS/list_issues.py PC-9011259 | tail -2
grep -c ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json
echo "(08:12) DONE. verdict [setup value]." >> notes.md

description:
Clean up, verify log and sources, final issue check
````

### TOOL RESULT  2026-12-28T08:10:47

````
25 3059 out/sources.md
  18 3024 out/log.md
  43 6083 total
# Sources opened

- M. Bialy, Magnetic billiards: duality and magnetic Radon property, https://arxiv.org/abs
- X. Zhang and Z. Cui, analysis attached to the problem proposal, https://github.com/Delic
- Q. Peng and P. Wu, https://doi.org/10.5281/zenodo.25625401 . Record page only. No statem
- P. Wu and Q. Peng, https://doi.org/10.5281/zenodo.25302665 . Record page only. No statem

Added by the prior-work search (2026-12-28):

- Q. Peng and P. Wu, https://doi.org/10.5281/zenodo.25625401 . Full TeX source searched by
- P. Wu and Q. Peng, https://doi.org/10.5281/zenodo.25302665 . Full TeX source searched by
- https://arxiv.org/abs/2209.12743 . Abstract and statements on circles. Ordinary billiard
- https://arxiv.org/abs/2106.06956 . Abstract. k-fold symmetric tables with a curve of k-p
- https://arxiv.org/abs/1711.10541 . Abstract. Rigidity for coexisting caustics of periods
- https://arxiv.org/abs/2402.19154 . Abstract. Four-periodic curves in centrally symmetric
- https://arxiv.org/abs/2609.18937 . Abstract. Polynomial integrals in strong fields.
- https://arxiv.org/abs/2510.03790 and https://arxiv.org/abs/2602.12896 . Passages on magn
- https://arxiv.org/abs/2612.22621 , https://arxiv.org/abs/2610.24848 , https://arxiv.org/
- Public issues 1719, 7497, 8856, 8857, 8858 and 9485 of OpenRSI-Foundation/physics-common

Added while writing the proof (2026-12-28):

- Discrete and Continuous Weak KAM Theory: an introduction through examples and its applic
- M. Bialy, https://arxiv.org/abs/2610.33782 . Sections 1 and 14 and the proof in Section 
- X. Zhang and Z. Cui, https://github.com/DelicateNorman/opposite-magnetic-fours . File pr
# Log

- 2026-12-28 06:45 UTC. Read the problem statement and the sources. No
- 2026-12-28 06:49 UTC. A slope bound that takes the larger slope over
- 2026-12-28 06:50 UTC. Finite-step angle bound computed numerically. 
- 2026-12-28 06:52 UTC. The slope bound for plus contacts alone exceed
- 2026-12-28 06:53 UTC. Low values close to the disk were traced to co
- 2026-12-28 06:54 UTC. Preparation finished. Next step is a proof of the n
- 2026-12-28 06:58 UTC. Prior-work search finished. No public answer f
- 2026-12-28 07:19 UTC (session start 06:59 UTC). Reduction rechecked.
- 2026-12-28 07:34 UTC. First interval covers fail near the weak field
- 2026-12-28 07:41 UTC. Corner rescaled by the field scale. It closes 
- 2026-12-28 07:42 UTC. Curvature at the extrema: the two degenerate s
- 2026-12-28 07:45 UTC. All regions closed, the complete parameter squ
- 2026-12-28 07:57 UTC. Self-contained checker written. Bugs found on 
- 2026-12-28 08:04 UTC. First complete run on one core passes. The kno
- 2026-12-28 08:06 UTC. Independent test from the definition of the ac
- 2026-12-28 08:08 UTC. Search for prior work repeated (public issues,
0 issue(s) name PC-9011259
out/README.md:0
out/proof.md:0
out/log.md:0
out/sources.md:0
out/summary.json:0
````

## ASSISTANT  2026-12-28T08:10:49

Done.

## USER  2026-12-28T08:28:09

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T08:28:15

````
command:
cd /WORK/PC-9011259; date -u; ls -la --time-order 2>/dev/null || ls -lat | head -20; wc notes_review.md; cut -c1-3000 notes_review.md | head -120

description:
Read the review
````

### TOOL RESULT  2026-12-28T08:28:15

````
Mon Dec 28 08:28:15 UTC 2026
total 156
drwxrwxr-x    8 user user  4096 Dec 28 08:28 .
-rw-rw-r--    1 user user 10915 Dec 28 08:28 notes_review.md
drwxrwxr-x 1048 user user 36864 Dec 28 08:27 ..
-rw-rw-r--    1 user user  9953 Dec 28 08:10 notes.md
drwxrwxr-x    4 user user  4096 Dec 28 08:10 out
drwxrwxr-x    4 user user  4096 Dec 28 08:08 work
-rw-rw-r--    1 user user  4720 Dec 28 06:58 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 28 06:58 probe
drwxrwxr-x    4 user user  4096 Dec 28 06:56 dl
-rw-rw-r--    1 user user  2990 Dec 28 06:56 code_search.md
   75  1896 10915 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, analysis attached to proposal #11259 (github.com/DelicateNorman/opposite-magnetic-fours, commit 62808fe): the two action bounds, rigidity only for a/b close to 1 with a <= a0 < 1 (not effective), and one excluded box a in [0.58,0.62], b in [0.38,0.42]. Bialy, arXiv:2610.33782, Section 14 item 1, states the question as open.
[setup line removed]

Review run 2026-12-28, 08:10 to 08:28 UTC. All my code is in `ref/`.

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| C-infinity strictly convex closed wall, positive curvature, centrally symmetric | settled, same class | Setting of the Theorem, proof.md section 0 |
| Counterclockwise arcs of radius R, specular reflection at first return, R > max rho | settled, same model | Lemma 1 proves from R > max rho that each flight is the short arc to its first hit. No extra field condition |
| Map on the cylinder, essential invariant circle = invariant simple closed curve winding once, advances lifted to (0, P0) | same conventions | Lemma 2 (Birkhoff graph theorem after extending the twist map) |
| Noncircular wall at one fixed R with two essential invariant circles made only of four-periodic states, rotation numbers 1/4 and 3/4 (advances sum to 1 and 3 perimeters) | settled, answer no | Theorem: both circles at one R force a circle centred at O |
| "The circles need not trace the same polygons" | respected | The plus and the minus contact of a point are different partners. Nothing identifies them |
| "or prove impossibility for the whole class" | done | All (a,b), that is all (m0,kappa) in (0,pi/2) x (0,1), covered by regions F, K, C with an exact covering check |

No word was narrowed. No "for large", no closeness, no added symmetry. "Full solution" is the right claim type.

## What I checked and how

1. Statement. Same model and conventions as the problem. Bialy's sentence quoted in the README is in the cached text of arXiv:2610.33782 (line 1192, Section 14 item 1) word for word. Theorem 1.1 and 1.2 say what the README says.

2. Proof, read line by line (Lemmas 1 to 10 and section 8).
   - Lemma 1 (c): I rederived the gradient formulas and the sign of v0, v1. Lemma 1 (b),(d) and Lemma 2 (a),(b),(c): argument followed step by step, including the domain of dependence for the extension and the involution argument f^2(s) = s + j P0/2. No gap.
   - Section 2: total action 2 F_- and 2 F_+ for the two parallelogra
[... 8106 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:29:55

````
command:
cd /WORK/PC-9011259; cp -r out work/out_v1
cat >> notes.md <<'E'
## REVISION after review (08:30 UTC). backup work/out_v1. Fixing items 1-7: rounding (1,2), sqrt derivative (3), float constants wording (4), rename pi->chi (5), sympy check of sec 6 + rescaled formulas written out (6), certificate.npz with separate check mode (7).
E
cat > work/patch2.py <<'E'
p='out/verify.py';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# item 1,2,3,5
R("(mvf(v[0], vm[0], rad)-v[1] > 0)","(dn(mvf(v[0], vm[0], rad)-v[1]) > SLACK)")
R("*Ln*Ln*Ln*1.00001)/(1+c.l[0]))","*up(up(Ln*Ln)*Ln)*1.00001)/dn(1+c.l[0]))")
R("cub = up(up(up(up(.16667","cub = up(up(up(up(.16667")
R("""        \"\"\"square root of max(value,0). the derivative is unbounded when the interval touches 0\"\"\"""",
"""        \"\"\"square root of max(value,0). if the interval reaches 0 or below, the derivative enclosure is [0,inf]: it contains the
        derivative 0 of the clipped part, and the infinite end switches the mean value bound off (mvf then uses the natural bound)\"\"\"""")
R("np.maximum(dn(.5/vh), 0), np.where((s.l[0] > 0) & (vl > 0), up(.5/vl), np.inf))","np.where(s.l[0] > 0, np.maximum(dn(.5/vh), 0), 0), np.where((s.l[0] > 0) & (vl > 0), up(.5/vl), np.inf))")
import re
i=s.index("def ellipse(");j=s.index("OMS = (");s=s[:i]+re.sub(r'\bpi\b','chi',s[i:j])+s[j:]
i=s.index("def ellipse_f(");j=s.index("def cover(");s=s[:i]+re.sub(r'(?<!np\.)\bpi\b','chi',s[i:j])+s[j:]
# slack: used only while searching, so that a certificate has a margin
R("ONE = One()","ONE = One()\nSLACK = 0.          # the search asks for 1e-12 more than needed. the check of the certificate uses 0")
R("rad) > 0\n    v |= (mvf(r[0], rm[0], rad) > 0) & (mvf(r[1], rm[1], rad) > 0)","rad) > SLACK\n    v |= (mvf(r[0], rm[0], rad) > SLACK) & (mvf(r[1], rm[1], rad) > SLACK)")
R("return v & mono & (mvf(r[3], rm[3], rad) > 0)","return v & mono & (mvf(r[3], rm[3], rad) > SLACK)")
R("(mvf(v[2], vm[2], rad) > 0)","(mvf(v[2], vm[2], rad) > SLACK)")
R("(mvfu(T, Tm, rad) < 0)","(mvfu(T, Tm, rad) < -SLACK)")
R("mvfu(T, Tm, rad) < 0;","mvfu(T, Tm, rad) < -SLACK;")
R("(mvfu(R[0][2], R[1][2], r3) < 0)","(mvfu(R[0][2], R[1][2], r3) < -SLACK)")
R("(mvfu(out[0][0], out[1][0], rad) < 0)","(mvfu(out[0][0], out[1][0], rad) < -SLACK)")
# tags
R("def testF(lo, hi, C, rad, ch):","def testF(lo, hi, C, rad, ch, tag=None):\n    \"\"\"tag: index into OMS of the auxiliary point of each box, taken from the certificate or chosen here in search mode\"\"\"")
R("""    best, om = np.full(n, -np.inf), np.full(n, .5)
    for o in ((OMS if FORCE_OM is None else (FORCE_OM,))):
""","""    if tag is None: tag, best, todo = np.zeros(n, int), np.full(n, -np.inf), OMS
    else: todo = ()
    for io, o in enumerate(todo):
""")
R("om = np.where(vsx > best, o, om); best","tag = np.where(vsx > best, io, tag); best")
R("    v, T, ok = evalF(","    om = np.array(OMS)[tag]; v, T, ok = evalF(")
R("absmax(v[0])*np.array(rad), np.nan)\nFORCE_OM = None","absmax(v[0])*np.array(rad), np.nan), tag")
R("def testC(lo, hi, C, rad, ch):","def testC(lo, hi, C, rad, ch, tag=None):")
R("absmax(T if ch == 'FC' else val(b, r, sec))*np.array(rad), np.nan)","absmax(T if ch == 'FC' else val(b, r, sec))*np.array(rad), np.nan), 0")
R("def testW(lo, hi, C, rad, ch):","def testW(lo, hi, C, rad, ch, tag=None):")
R("absmax(out[0][0])*np.array(rad), np.nan)","absmax(out[0][0])*np.array(rad), np.nan), 0")
# cover
i=s.index("def cover(");j=s.index("# ------------------------------------------------------------------ region K")
s=s[:i]+'''class Book:
    """part of the certificate that belongs to one group of cells: arrays that are written by the search and read by the check"""
    def __init__(s, data=None): s.data, s.pos, s.out = data, {}, {}
    def read(s, key, n):
        p = s.pos.get(key, 0); s.pos[key] = p+n; a = s.data[key][p:p+n] if key in s.data else np.zeros(0)
        if len(a) != n: raise ValueError('certificate too short')
        return a
    def write(s, key, a): s.out.setdefault(key, []).append(a)
    def done(s): return all(s.pos.get(k, 0) == len(a) for k, a in s.data.items())
    def arrays(s): return {k: np.concatenate(a) for k, a in s.out.items()}
def bisect(lo, hi, C, axis):
    """halve every box along its axis, both halves are kept"""
    k = np.arange(lo.shape[1]); l2, h1 = lo.copy(), hi.copy(); h1[axis, k] = C[axis, k]; l2[axis, k] = C[axis, k]; return np.hstack([lo, l2]), np.hstack([h1, hi])
def radii(lo, hi, C): return [up(np.maximum(hi[i]-C[i], C[i]-lo[i])) for i in range(len(lo))]
def cover(lo, hi, test, limit, scale=(1, 1, .5, 1), chunk=6000, keep=None, book=None):
    """level by level bisection of the boxes [lo,hi]. code of a box: axis (0 to 3) = bisected, 4+tag = accepted by test().
    With a certificate in book the codes are read, and test() is run on each box that is declared accepted. Nothing is searched.
    Without one, test() is run on every box and the codes are found and recorded. returns (boxes tested, all accepted)"""
    lo, hi = np.array(lo, float), np.array(hi, float); lo, hi = lo.reshape(len(lo), -1), hi.reshape(len(hi), -1); D = len(lo); tot = 0; sc = np.array(scale[:D])[:, None]; check = book is not None and book.data is not None
    while True:
        if keep is not None: s = keep(lo, hi); lo, hi = lo[:, s], hi[:, s]
        n = lo.shape[1]
        if n == 0: return tot, (book.done() if check else True)
        C = .5*(lo+hi)
        if check:
            code = book.read('code', n).astype(int); leaf = np.nonzero(code >= 4)[0]
            if (code[code < 4] >= D).any(): return tot, False
        else: code, leaf = np.zeros(n, int), np.arange(n)
        for a in range(0, len(leaf), chunk):
            i = leaf[a:a+chunk]; l, h, m = lo[:, i], hi[:, i], C[:, i]; tot += len(i); ok, inf, tag = test(l, h, m, radii(l, h, m), tag=code[i]-4 if check else None)
            if check:
                if not ok.all(): return tot, False
                continue
            wd = (h-l)*sc; inf = np.where(np.isfinite(inf).all(0)[None], inf, wd); inf = np.where((h-l) < (h-l).max(0)/64, 0, inf); code[i] = np.where(ok, 4+np.asarray(tag), inf.argmax(0))
            if tot > limit: return tot, False
        if book is not None and not check: book.write('code', code.astype(np.uint8))
        s = code < 4; lo, hi = bisect(lo[:, s], hi[:, s], C[:, s], code[s])
'''+s[j:]
# K
R("; FORCE_TH = None","")
R("            for t0 in (THR if FORCE_TH is None else (FORCE_TH,)):","            for t0 in THR:") if "            for t0 in (THR if" in s else R("for t0 in (THR if FORCE_TH is None else (FORCE_TH,)):","for t0 in THR:")
i=s.index("def coverK(");j=s.index("# ------------------------------------------------------------------ region C: rescaled")
s=s[:i]+'''def coverK(ch, cells_, limit, cap=60, B=400, book=None):
    """base boxes: code 0,1 = bisected along that axis, 2 = skipped (inside region C or chart P), 4+j = accepted with X1=XS[j] and the
    recorded theta/2. contact pieces of an accepted base box: 1 = accepted, 0 = bisected. The certificate is used as in cover()"""
    a = np.array(cells_, float).reshape(-1, 4).T; lo, hi = a[[0, 2]], a[[1, 3]]; tot = 0; check = book is not None and book.data is not None
    while True:
        n = lo.shape[1]
        if n == 0: return tot, (book.done() if check else True)
        C = .5*(lo+hi); code = np.zeros(n, int); sk = skipped(lo, hi, ch)
        if check:
            code = book.read('base', n).astype(int)
            if ((code == 3) | (code > 7) | ((code == 2) & ~sk)).any(): return tot, False
        else: code[sk] = 2
        todo = np.nonzero(code >= 4 if check else code != 2)[0]
        for a in range(0, len(todo), B):
            i = todo[a:a+B]
            if check: X1, th = np.array(XS)[code[i]-4], book.read('theta', len(i))
            else: X1, th = choose(C[:, i], ch)
            ok, m = base_boxes(ch, lo[:, i], hi[:, i], C[:, i], X1, th, cap, book, check); tot += m
            if check:
                if not ok.all(): return tot, False
                continue
            code[i] = np.where(ok, 4+np.searchsorted(XS, X1), ((hi-lo)[:, i]*np.array([[8. if ch == 'P' else 1.], [1.]])).argmax(0))
            if book is not None: book.write('theta', th[ok])
            if tot > limit: return tot, False
        if book is not None and not check: book.write('base', code.astype(np.uint8))
        s = code < 2; lo, hi = bisect(lo[:, s], hi[:, s], C[:, s], code[s])
def base_boxes(ch, lo, hi, C, X1, th, cap, book, check):
    n = lo.shape[1]; tot = n; rad = radii(lo, hi, C); log = []
    if not ((th > 0) & (th < .75)).all(): return np.zeros(n, bool), tot                          # 0<theta<pi/2
    b, bm = base([J.var(lo[i], hi[i], i, 2) for i in (0, 1)], ch), base([J.var(C[i], C[i], i, 0) for i in (0, 1)], ch)
    ok = good(b, bm, step1(b, None, X1, trig(th, b.c)[1]), step1(bm, None, X1, trig(th, bm.c)[1]), rad, False)
    i = np.concatenate([np.arange(n)]*len(PIECES)); zl, zh, kd = [np.repeat([p[j] for p in PIECES], n) for j in range(3)]; kd = kd.astype(bool); s = ok[i]; i, zl, zh, kd = i[s], zl[s], zh[s], kd[s]
    if check and not ok.all(): return ok, tot
    for dep in range(14):
        if len(i) == 0: break
        if dep == 13: ok[i] = False; break
        zc = .5*(zl+zh); acc = book.read('piece', len(i)) == 1 if check else np.ones(len(i), bool); g = np.zeros(len(i), bool); j_ = np.nonzero(acc)[0]; tot += len(j_)
        if len(j_): g[j_] = pieces_ok(ch, lo, hi, C, rad, X1, th, i[j_], zl[j_], zh[j_], zc[j_], kd[j_])
        if check and not g[j_].all(): return np.zeros(n, bool), tot
        log.append((i, g)); u = ~g; i, zl, zh, kd, zc = i[u], zl[u], zh[u], kd[u], zc[u]
        if not check: big = np.bincount(i, minlength=n) > cap; ok[big] = False; u = ~big[i]; i, zl, zh, kd, zc = i[u], zl[u], zh[u], kd[u], zc[u]
        i = np.concatenate([i, i]); kd = np.concatenate([kd, kd]); zl, zh = np.concatenate([zl, zc]), np.concatenate([zc, zh])
    if book is not None and not check:
        for i, g in log: book.write('piece', g[ok[i]].astype(np.uint8))
    return ok, tot
def pieces_ok(ch, lo, hi, C, rad, X1, th, i, zl, zh, zc, kd):
    r3 = [r[i] for r in rad]+[up(np.maximum(zh-zc, zc-zl))]; L, H, Z = [lo[0, i], lo[1, i], zl], [hi[0, i], hi[1, i], zh], [C[0, i], C[1, i], zc]
    bf = base([fl(Z[0]), fl(Z[1])], ch); wc = np.where(kd, .5-zc*zc, zc).view(V); M0 = guess(bf, prep(bf, fl(X1[i]), wc, 1-2*wc)); R = []
    for lo_, hi_, m, pad in ((L, H, 3, .01+np.maximum((hi-lo)[:, i].max(0), zh-zl)), (Z, Z, 0, np.full(len(i), .01))):
        v = [J.var(lo_[j], hi_[j], j, m) for j in range(3)]; bb = base(v[:2], ch); w, a2 = wv(v[2], kd); f, o = contact(bb, bb.c.const(X1[i]), w, a2, pad, M0)
        R.append((bb, step2(bb, None, f, None, w.sqrt(), trig(th[i], bb.c)), f.T, o))
    return R[0][3] & R[1][3] & (good(R[0][0], R[1][0], R[0][1], R[1][1], r3, True) | (mvfu(R[0][2], R[1][2], r3) < -SLACK))
'''+s[j:]
# driver
i=s.index("def job(j):");j=s.index("if __name__ == '__main__'")
s=s[:i]+'''CERT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'certificate.npz')
def groups():
    """cells of one chart are treated together in groups. the cells are part of this program and not of the certificate"""
    F, K = cells(); L = [('W', 'W', None)]+[('C', *x) for x in CELLSC]
    for kind, cl, size in (('F', F, 5), ('K', K, 12)):
        for ch in 'ABP': g = [r for c, r in cl if c == ch]; m = -(-len(g)//size); L += [(kind, ch, g[i::m]) for i in range(m)]
    return [(f'g{i}', *x) for i, x in enumerate(L)]
def run(kind, ch, cell, book, limit=2e6):
    if kind == 'F': a = np.array(cell, float).T; o = np.ones(len(cell)); return cover([a[0], a[2], -o, 0*o], [a[1], a[3], o, FZ*o], lambda *a, tag: testF(*a, ch, tag), limit, book=book)
    if kind == 'K': return coverK(ch, cell, limit, book=book)
    if kind == 'C': return cover(cell[0::2], cell[1::2], lambda *a, tag: testC(*a, ch), limit, scale=(4, 4, 1) if ch in ('C2', 'C3') else (4, 1, .1), book=book)
    return cover((0, 0, -1), (1, 1, 1), lambda *a, tag: testW(*a, ch), limit, scale=(1, 1, .5), keep=keepW, book=book)
def job(j):
    global SLACK
    (name, kind, ch, cell), data = j; t = time.time(); search = data is None; SLACK = 1e-12 if search else 0.; book = Book(data)
    try: r = run(kind, ch, cell, book)
    except ValueError: r = (0, False)
    SLACK = 0.; return kind, ch, cell, r[0], r[1], time.time()-t, {f'{name}_{k}': a for k, a in book.arrays().items()} if search else None
def negative(data):
    """wrong inputs that must be rejected. the first four are small searches, the last two are damaged certificates"""
    global OMS, THR, WFACE, TAU; out = []; keep_ = OMS, THR
    OMS = (1000.,); out.append(('ellipse comparison with the later point moved back to the contact point', run('F', 'A', [(.3, .31, .5, .51)], None, 2e4)[1])); OMS = keep_[0]
    THR = np.array([.02]); out.append(('two step test with the angle theta twenty to thirty times too small', run('K', 'A', [(.5, .51, .9, .91)], None, 2e4)[1])); THR = keep_[1]
    WFACE = .45; out.append(('contact range w<0.45 instead of w<0.54', run('W', 'W', None, None, 1e5)[1])); WFACE = .54
    TAU = 1.5; out.append(('corner cover with theta=1.5 r instead of 0.4 r', run('C', 'C1', (0, .25, 0, 1, -S0, 2), None, 2e4)[1])); TAU = .4
    g = [x for x in groups() if x[1] == 'F'][0]; d = {k: a.copy() for k, a in data[g[0]].items()}; d['code'][0] = 4; out.append(('certificate that declares an undivided cell of region F accepted', job((g, d))[4]))
    g = [x for x in groups() if x[1] == 'K'][0]; d = {k: a.copy() for k, a in data[g[0]].items()}; d['theta'] = d['theta']*.05; out.append(('certificate with the angles theta of region K divided by 20', job((g, d))[4]))
    return out
def main():
    t0 = time.time(); jobs = int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 1; L = groups(); search = '--search' in sys.argv
    print('numpy', np.__version__, 'python', sys.version.split()[0]); ok = {}
    def pool(items):
        if jobs == 1: return [job(x) for x in items]
        from multiprocessing import Pool
        with Pool(jobs) as p: return list(p.imap_unordered(job, items))
    if search:
        R = pool([(g, None) for g in L]); data = {k: a for r in R for k, a in r[6].items()}
        print(f"search: {sum(r[3] for r in R)} boxes tested, complete: {all(r[4] for r in R)}, {time.time()-t0:.0f} s", flush=True)
        if not all(r[4] for r in R): return 1
        np.savez_compressed(CERT, **data)
    with np.load(CERT, allow_pickle=False) as z: raw = {k: z[k] for k in z.files}
    data = {g[0]: {k.split('_')[1]: a for k, a in raw.items() if k.split('_')[0] == g[0]} for g in L}
    c, n = curvature(); ok[1] = c
    print(f"CLAIM 1: {'PASS' if ok[1] else 'FAIL'}  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, {n} rational parameter pairs, general identity in proof.md)", flush=True)
    R = pool([(g, data[g[0]]) for g in L])
    def tot(k): s = [r for r in R if r[0] == k]; return sum(r[3] for r in s), bool(s) and all(r[4] for r in s), sum(r[5] for r in s), sum(len(r[2]) if k in 'FK' else 1 for r in s)
    for r in R:
        if not r[4]: print('   certificate not accepted for', r[:2], str(r[2])[:300])
    mp_ = mapcheck(); w, f, k_, co = tot('W'), tot('F'), tot('K'), tot('C'); ok[2] = w[1]
    print(f"CLAIM 2: {'PASS' if ok[2] else 'FAIL'}  T<0 on the face w=0.54 for all c, kappa in [0,1], X in [-1,1] with kappa X<=0.8 ({w[0]} certificate boxes checked, {w[2]:.0f} s)")
    ok[3] = f[1] and mp_
    print(f"CLAIM 3: {'PASS' if ok[3] else 'FAIL'}  region F: every plus contact violates the minus bound at a later ellipse point ({f[3]} cells, {f[0]} certificate boxes checked, {f[2]:.0f} s)")
    ok[4] = k_[1] and mp_
    print(f"CLAIM 4: {'PASS' if ok[4] else 'FAIL'}  region K: the two step inequalities hold ({k_[3]} cells, {k_[0]} certificate boxes checked, {k_[2]:.0f} s). Regions F, K, C cover all (m0,kappa): {'yes' if mp_ else 'NO'} (exact)")
    ok[5] = co[1]
    print(f"CLAIM 5: {'PASS' if ok[5] else 'FAIL'}  region C, sin(m0)^2+2(1-kappa)<=1/16: the rescaled two step inequalities hold, field zero included ({co[0]} certificate boxes checked, {co[2]:.0f} s)", flush=True)
    bad, cnt, nn, worst = audit(); bw = auditW(); ok[6] = not bad and bw == 0 and min(nn) >= 20 and worst < 1e-2
    print(f"CLAIM 6: {'PASS' if ok[6] else 'FAIL'}  audit at 50 digits against the definition of the action: {cnt} enclosures correct, contacts tested (F,K,C)={nn}, face formula errors {bw}", bad[:5])
    neg = negative(data)
    for name, r in neg: print(f"NEGATIVE CONTROL: {'correctly rejected' if not r else 'WRONGLY ACCEPTED'}: {name}")
    good_ = all(ok.values()) and not any(r for _, r in neg)
    print('What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.'); print(f"total time {time.time()-t0:.0f} s with {jobs} process(es)"); print('ALL CLAIMS PASS' if good_ else 'NOT ALL CLAIMS PASS'); return 0 if good_ else 1
'''+s[j:]
R("import sys, time\n","import os, sys, time\n")
R("""Run:  python3 -I verify.py            (one core, numpy and mpmath)
      python3 -I verify.py --jobs 8   (same work, spread over processes)
""","""Run:  python3 -I verify.py            checks certificate.npz, one core, needs numpy and mpmath
      python3 -I verify.py --jobs 8   the same check, spread over processes
      python3 -I verify.py --search   first finds the certificate again (overwrites certificate.npz), then checks it

The certificate holds the bisection trees and the auxiliary choices (varpi, X1, theta). The check rebuilds the boxes from the
cells in this file, tests every box that is declared accepted, and searches nothing. A wrong certificate can only make it fail.
Decimal constants such as 0.54 mean the nearest binary double. Both sides of a border use the same double.
""")
R("Floating point guesses (class V) only choose auxiliary points.  They are never trusted.","Floating point guesses (class V) choose auxiliary points in the search and start the Newton enclosure.  They are never trusted.")
open(p,'w').write(s)
E
python3 work/patch2.py && grep -n "FORCE" out/verify.py | head
cd out; OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py --search --jobs 10 > ../work/log/v3.txt 2>&1; tail -22 ../work/log/v3.txt | cut -c1-260; ls -la certificate.npz

description:
Back up, patch the checker with certificate mode, search and check

timeout:
120000
````

### TOOL RESULT  2026-12-28T08:30:35

````
Exit code 2
Traceback (most recent call last):
  File "/WORK/PC-9011259/work/patch2.py", line 81, in <module>
    R("; FORCE_TH = None","")
  File "/WORK/PC-9011259/work/patch2.py", line 4, in R
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
           ^^^^^^^^^^^^^
AssertionError: ('; FORCE_TH = None', 2)
numpy 2.3.4 python 3.12.9
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
CLAIM 2: PASS  T<0 on the face w=0.54 for all c, kappa in [0,1], X in [-1,1] with kappa X<=0.8 (38362 boxes, 3 s)
CLAIM 3: PASS  region F: every plus contact violates the minus bound at a later ellipse point (40 cells, 518776 boxes, 42 s)
CLAIM 4: PASS  region K: the two step inequalities hold (99 cells, 448192 boxes, 55 s). Regions F, K, C cover all (m0,kappa): yes (exact)
CLAIM 5: PASS  region C, sin(m0)^2+2(1-kappa)<=1/16: the rescaled two step inequalities hold, field zero included (8722 boxes, 4 s)
CLAIM 6: PASS  audit at 50 digits against the definition of the action: 5044 enclosures correct, contacts tested (F,K,C)=(61, 61, 60), face formula errors 0 []
NEGATIVE CONTROL: correctly rejected: ellipse comparison with the later point moved back to the contact point
NEGATIVE CONTROL: correctly rejected: two step test with the angle theta twenty to thirty times too small
NEGATIVE CONTROL: correctly rejected: contact range w<0.45 instead of w<0.54
NEGATIVE CONTROL: correctly rejected: corner cover with theta=1.5 r instead of 0.4 r
What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.
total time 40 s with 10 process(es)
ALL CLAIMS PASS
ls: cannot access 'certificate.npz': No such file or directory
````

## ASSISTANT  2026-12-28T08:31:13

The patch stopped on a duplicate match before writing anything, so `verify.py` is unchanged. I'll look at those two places.

### TOOL CALL Bash  2026-12-28T08:31:14

````
command:
cd /WORK/PC-9011259; cmp out/verify.py work/out_v1/verify.py && echo same; grep -n "FORCE" out/verify.py | cut -c1-230; nproc; uptime

description:
Locate the switch variables in the unchanged checker
````

### TOOL RESULT  2026-12-28T08:31:14

````
same
221:    for o in ((OMS if FORCE_OM is None else (FORCE_OM,))):
228:FORCE_OM = None
253:THR = np.concatenate([np.linspace(.15, .75, 31), np.linspace(.8, 1.3, 11)]); XS = (0., .25, .5, .75); FORCE_TH = None
260:        for t0 in (THR if FORCE_TH is None else (FORCE_TH,)):
466:    global FORCE_OM, FORCE_TH, WFACE, TAU; out = []
467:    FORCE_OM = 1000.; out.append(('ellipse comparison with the later point moved back to the contact point', cover([.3, .5, -1., 0.], [.31, .51, 1., FZ], lambda *a: testF(*a, 'A'), 2e4)[1])); FORCE_OM = None
468:    FORCE_TH = .02; out.append(('two step test with the angle theta twenty to thirty times too small', coverK('A', (.5, .51, .9, .91), 2e4)[1])); FORCE_TH = None
1
 08:31:14 up 27 days,  9:41,  4 users,  load average: 13.88, 12.90, 15.60
````

### TOOL CALL Bash  2026-12-28T08:31:16

````
command:
cd /WORK/PC-9011259; grep -n "^def choose" -A 14 out/verify.py | cut -c1-260; grep -n "^def base_boxes\|^def pieces\|PIECES\|^XS\|^THR\|^OMS\|^TAU\|^WFACE\|^FZ\|^S0" out/verify.py | cut -c1-200

description:
Show the auxiliary choice function and constants
````

### TOOL RESULT  2026-12-28T08:31:16

````
254:def choose(C, ch):
255-    """floating point choice of X1 and theta (stored as theta/2)"""
256-    b = base([fl(x) for x in C], ch); n = C.shape[1]; k = b.kh; bv, bx, bt = np.full(n, -9.), np.zeros(n), np.full(n, .1)
257-    w = np.concatenate([np.linspace(0, .35, 5)[:, None]*np.ones(n), np.maximum(.5-(np.asarray(k)*np.linspace(0, 4, 26)[:, None])**2, 0)]).view(V)
258-    for X1 in XS:
259-        X = w.const(X1); p = prep(b, X, w, 1-2*w); M = guess(b, p).view(V); _, f = phi(M, b, p); f.__dict__.update(p.__dict__); sw = np.sqrt(w)
260-        for t0 in (THR if FORCE_TH is None else (FORCE_TH,)):
261-            th = t0*k; r1 = step1(b, None, X1, np.sin(th)); r2 = step2(b, None, f, th, sw, (np.cos(th), np.sin(th)))
262-            v2 = np.where(f.T < -1e-9, 9., np.where((r2[3] <= 0) | (r2[2] < 0) | ~np.isfinite(r2[1]), -9., val(b, r2, True))).min(0)
263-            v = np.where((r1[2] < 0) | ~np.isfinite(r1[1]), -9., np.minimum(val(b, r1, False), v2/1.5)); u = v > bv
264-            bx, bt, bv = np.where(u, X1, bx), np.where(u, .5*np.asarray(th), bt), np.maximum(bv, v)
265-    return bx, bt
266-WTOP = .54
267-def wv(v, kd):
268-    """contact variable: w=v, or w=1/2-v^2. returns w and 1-2w"""
214:OMS = (0., .03, .08, .15, .25, .35, .5, .7, 1., 1.4, 2.)
253:THR = np.concatenate([np.linspace(.15, .75, 31), np.linspace(.8, 1.3, 11)]); XS = (0., .25, .5, .75); FORCE_TH = None
270:PIECES = [(0., .25, 0), (.5, WTOP, 0), (0., 2.**-7, 1)]+[(2.**-j, 2.**(1-j), 1) for j in range(2, 8)]
288:        i = np.concatenate([np.arange(n)]*len(PIECES)); zl, zh, kd = [np.repeat([p[j] for p in PIECES], n) for j in range(3)]; kd = kd.astype(bool); s = ok[i]; i, zl, zh, kd = i[s], zl[s], zh[s], 
325:WFACE = .54
362:    P = PIECES; ok &= P[0][1] == .25 and P[1][0] == .5 and min(p[0] for p in P if p[2]) == 0 and max(p[1] for p in P if p[2]) == .5 and tiles([(0, 1, p[0], p[1]) for p in P if p[2]], 1, zero, lamb
364:FZ = .735
````

### TOOL CALL Bash  2026-12-28T08:31:24

````
command:
cd /WORK/PC-9011259; sed -i 's/^R("; FORCE_TH = None","")$/R("; FORCE_TH = None","",2)/' work/patch2.py
python3 work/patch2.py && grep -n "FORCE\|allow_tag" out/verify.py | cut -c1-160
cd out; OMP_NUM_THREADS=1 timeout 280 python3 -I verify.py --search --jobs 10 > ../work/log/v3.txt 2>&1; echo exit $?; tail -26 ../work/log/v3.txt | cut -c1-280; ls -la certificate.npz

description:
Apply the patch, then search for the certificate and check it

timeout:
300000
````

### TOOL RESULT  2026-12-28T08:32:10

````
exit 0
numpy 2.3.4 python 3.12.9
search: 1014090 boxes tested, complete: True, 12 s
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
CLAIM 2: PASS  T<0 on the face w=0.54 for all c, kappa in [0,1], X in [-1,1] with kappa X<=0.8 (18796 certificate boxes checked, 2 s)
CLAIM 3: PASS  region F: every plus contact violates the minus bound at a later ellipse point (40 cells, 259408 certificate boxes checked, 19 s)
CLAIM 4: PASS  region K: the two step inequalities hold (99 cells, 76956 certificate boxes checked, 26 s). Regions F, K, C cover all (m0,kappa): yes (exact)
CLAIM 5: PASS  region C, sin(m0)^2+2(1-kappa)<=1/16: the rescaled two step inequalities hold, field zero included (4364 certificate boxes checked, 2 s)
CLAIM 6: PASS  audit at 50 digits against the definition of the action: 5044 enclosures correct, contacts tested (F,K,C)=(61, 61, 60), face formula errors 0 []
NEGATIVE CONTROL: correctly rejected: ellipse comparison with the later point moved back to the contact point
NEGATIVE CONTROL: correctly rejected: two step test with the angle theta twenty to thirty times too small
NEGATIVE CONTROL: correctly rejected: contact range w<0.45 instead of w<0.54
NEGATIVE CONTROL: correctly rejected: corner cover with theta=1.5 r instead of 0.4 r
NEGATIVE CONTROL: correctly rejected: certificate that declares an undivided cell of region F accepted
NEGATIVE CONTROL: correctly rejected: certificate with the angles theta of region K divided by 20
What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.
total time 46 s with 10 process(es)
ALL CLAIMS PASS
-rw-rw-r-- 1 user user 190978 Dec 28 08:31 certificate.npz
````

## ASSISTANT  2026-12-28T08:32:16

The certificate mode works. The full check now tests stored boxes and searches nothing. Next I start the official single-core run and read the proof sections that need edits.

### TOOL CALL Bash  2026-12-28T08:32:17

````
command:
cd /WORK/PC-9011259/out; (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 600 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../work/log/v3_exit.txt) &
grep -n '^#\|\\pi' proof.md | cut -c1-150; wc proof.md

description:
Start the one-core run in the background and list proof headings and uses of pi
````

### TOOL RESULT  2026-12-28T08:32:17

````
1:# Coexistence of the two magnetic Radon circles forces a disk (centrally symmetric tables)
3:## 0. Statement
13:We scale to $R=1$. Then $\rho<1$ everywhere. $J$ is the rotation by $+\pi/2$, $A\times B=(JA)\cdot B$, $P_0$ is the perimeter, $\gamma$ the positiv
15:## 1. Action and comparison (Lemmas 1 and 2)
17:**Lemma 1.** (a) For each boundary point $q$ the unit disk $\Delta_q$ with centre $q-n(q)$ contains $\bar\Omega$, and $q$ is the only boundary poin
21:(d) $L_{12}>0$, and for fixed $s$ the outgoing angle $\delta\in(0,\pi)$ between $v(s)$ and $v_0$ increases from $0$ to $\pi$ with $t$.
23:*Proof.* (a) Let $h$ be the support function as a function of the normal angle, $\rho=h+h''$. The support function of $\Delta_q$ minus $h$ is a fun
25:(b) A central diameter of length $2a$, $a=\max|\gamma|$, lies in $\Delta_q$ and at most one of its ends is on the circle, so $a<1$. The width in an
29:(d) By (b) an outgoing state at $\gamma(s)$ determines the first hit $t$, which depends smoothly on $\delta$ by transversality, and each $t$ occurs
33:**Lemma 2.** Let $\mathcal C$ be an invariant essential circle of four-periodic states with lifted total advance $jP_0$, $j\in\{1,3\}$. (a) $\mathc
39:(c) The rotation by $\pi$ maps $\mathcal C$ to an invariant circle with the same $j$ and lift $\hat f(s)=f(s-P_0/2)+P_0/2$. By (b) the orbits of $f
41:## 2. Two envelopes, extrema, curvature (Lemmas 3 and 4)
43:For boundary points $A,B$ of polar angles $\theta$ and $\theta+\pi/2+z$, $|z|<\pi/2$, let $x=|A|$, $y=|B|$, $u=|z|$ (the offset),
49:The point $B$ is taken from the orbit of the circle with $j=1$ for the minus sign ($B=Q$) and from the circle with $j=3$ for the plus sign ($B=-Q$)
51:**Lemma 3.** Let $r(\theta)$ be the polar radius, $b=\min r$, $a=\max r$, and suppose $a>b$. (a) If $r'=0$ at $A$, then both contacts of $A$ are pe
57:(b) By (a) and central symmetry both contacts of a critical point of radius $x$ have the same radius $y=r(\theta+\pi/2)$. So $C_\pm=2H(x^2+y^2)\pm 
67:So $m_0\in(0,\pi/2)$, $a^2=K(1+d)$, $b^2=K(1-d)$, $ab=D_0:=Kk$, $K=s_n\tau$, $s_n^2=K(1+c)$. By Lemma 3(e), $2K<2b$, so $K<1-d$, which is $d<c$. So
82:**Lemma 4.** Let $r(\theta_0)=b$ and $\alpha=r''(\theta_0)$, $\beta=r''(\theta_0+\pi/2)$. Then either $\alpha=0$, or $\alpha=bd$ and $\beta=-ad$. I
84:*Proof.* Let $\Phi_\pm(s,t)=F_\pm(r(\theta_0+s),r(\theta_0+\pi/2+t),t-s)-C_\pm\le0$, with equality at $(0,0)$. The gradient vanishes there. By (1) 
92:## 3. The plus contact equation (Lemmas 5, 6 and 7)
100:$$p=K\kappa\sqrt q\,\pi,\qquad \pi=\tfrac{\sin m}{s_n}\sqrt{Nc(1+c)(1+g)} .$$
105:*Proof.* $c-\cos m=c(1-\cos\mu)+s_n\sin\mu=2\sin\frac\mu2(c\sin\frac\mu2+s_n\cos\frac\mu2)$ and $\mu s_n=s_n^2\epsilon M/(1+c)=K\epsilon M$ give D
111:**Lemma 6.** For fixed $x$ and $g=\cos n\in[0,1]$ the function $\Psi(m)=m+g\sin m+\max(D,D_0)$ is strictly increasing on $\{m\in[n,\pi]\}$. So the
113:*Proof.* The derivative of $m+g\sin m$ is $1+g\cos m>0$ for $m<\pi$. Where $D>D_0$, differentiate $D^2=G^2-e^2$ with $G_m=\sin m$, $e_m=-g\sin m$.
122:*Case $m(N_1)<\pi/2$.* $S_0=m+g\sin m\le m+\sin m$ gives $m(N_1)\ge m_0$. So $\sin m\ge s_n>a\ge x$ (as $s_n^2=K(1+c)>K(1+d)$), and by (3) $G\cos 
124:*Case $m(N_1)\ge\pi/2$.* At the contact $1-g_c\cos m_c=\frac12(x^2+y^2)<1$, so $m_c<\pi/2$. Let $N_2<N_c$ be the last point with $m(N_2)=\pi/2$. I
128:## 4. The exact value of $F_-$ against the maximum (Lemma 8)
141:With $\zeta=\sin^2m$, $d\Lambda=2\cos^2m\,dm=\sqrt{(1-\zeta)/\zeta}\,d\zeta$ on $(0,\pi/2]$. Substituting $\zeta=s_n^2+c^2K\omega t$ gives $1-\zet
145:## 5. Two steps through an intermediate point (Lemma 9)
147:**Lemma 9.** Fix $(m_0,\kappa)$. Suppose there are $X_1\in(-1,1)$ and $\vartheta\in(0,\pi/2)$ such that, with $x_1^2=K(1+dX_1)$,
154:*Proof.* Let $r(0)=b$, so $r(\pi/2)=a$. Let $M_*$ be the boundary point at angle $\pi/2$. Choose $\theta_1\in(0,\pi/2)$ with $r(\theta_1)=x_1$ and
156:Let $B$ be the plus contact of $A_1$, at angle $\theta_1+\frac\pi2+z$, $|z|=u$. By Lemmas 3
[... 1077 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:32:19

````
command:
cd /WORK/PC-9011259/out; a=$(grep -n '^## 6' proof.md | cut -d: -f1); b=$(grep -n '^## 9' proof.md | cut -d: -f1); sed -n "${a},${b}p" proof.md

description:
Read proof sections 6 to 8
````

### TOOL RESULT  2026-12-28T08:32:19

````
## 6. Comparison with the ellipse (Lemma 10)

Let $E$ be the ellipse with semi-axes $b$ (at polar angle $0$) and $a$. Its arc in the first quadrant is $E(t)=(b\cos t,a\sin t)$, $|E(t)|^2=K(1-d\cos2t)$. For a point of radius $x$, $X=-\cos2t$. The conjugate vector is $E'(t)$ and $E(t)\cdot E'(t)=Kd\sqrt q$, $E(t)\times E'(t)=ab=Kk$, $E(t+h)=\cos h\,E(t)+\sin h\,E'(t)$. A step $h$ with $\tan h=\kappa\sqrt q\,\mathsf h$, $\mathsf h=\frac1{\kappa(1+X)+\varpi}$, $\varpi\ge0$, stays in the first quadrant, because $\tan h\le\sqrt q/(1+X)=\cot t$.

Now let $A$ be any point of radius $x$ and $B$ a plus contact of $A$ with $z=-u$. Put $A'=\cos h\,A+\sin h\,A^*$, where $A^*$ is the vector with $A\cdot A^*=Kd\sqrt q$ and $A\times A^*=Kk$. Let $x'=|A'|$, let $\Delta>0$ be the angle from $A$ to $A'$, and $D_1=A'\times B$.

**Lemma 10.** Fix $(m_0,\kappa)$. Suppose that for each $X\in(-1,1)$ and each solution of (6) with $T\ge0$ there is $\varpi\ge0$ such that $D_1>0$, $\sin m'\ge\max(x',y)$ and $F_->C_-$ for the pair $(A',B)$, where $m'$ is the half sum (2) of this pair. Then no noncircular table with these parameters has both circles.

*Proof.* Since $r$ is not constant, there is an angle, which we call $0$, with $r(0)=b$ and $r>b$ on some interval $(0,\varepsilon)$. Let $\Theta$ be the first angle after $0$ with $r=a$. By Lemma 3(b) $\Theta\le\pi/2$, and $r'\ne0$ on $(0,\Theta)$, because the critical values are only $a,b$, $r<a$ there, and a return to $b$ would need an interior local maximum of value in $(b,a)$. So $r$ increases strictly from $b$ to $a$ on $[0,\Theta]$, with $r'>0$ inside. Let $\theta_c(x)$ be the inverse function, $\theta_E(x)$ the corresponding function for $E$, and $\varphi=\theta_c-\theta_E$ on $[b,a]$. $\varphi$ is continuous, $\varphi(b)=0$ and $\varphi(a)=\Theta-\frac\pi2\le0$.

*$\varphi>0$ near $b$.* The polar radius of $E$ at the angle $0$ has second derivative $b(a^2-b^2)/a^2$. By Lemma 4 $r''(0)$ is smaller. So $r<r_E$ for small positive angles, and $\theta_c>\theta_E$ for $x$ near $b$.

So $\varphi$ has a positive maximum at some $x\in(b,a)$. Let $A$ be the boundary point at the angle $\theta_c(x)$, where $r'>0$, and $B$ its plus contact. The derivative of $F_+$ in the angle of $A$ vanishes, so $\partial_xF_+\,r'=\partial_zF_+$. By Lemma 3(d) $\partial_zF_+>0$. But $\partial_zF_+=2xy\cos z\,(H'(x^2+y^2+2xy\sin z)-H'(x^2+y^2-2xy\sin z))-xy\sin z$ has the sign of $-z$, as $H'$ is decreasing. So $z=-u<0$. Take $A'$ as above. Seen on $E$, the point $A'$ lies later on the first quadrant arc, where the radius increases from $b$ to $a$. So $x<x'\le a$ and $\theta_E(x')=\theta_E(x)+\Delta$. By the choice of $x$, $\theta_c(x')-\theta_c(x)\le\theta_E(x')-\theta_E(x)=\Delta$. So the boundary point $A''$ of radius $x'$ at the angle $\theta_c(x')$ is ahead of $A$ by $\Delta'\in(0,\Delta]$. The offset of $(A'',B)$ is $u+\Delta'\le u+\Delta<\frac\pi2$, where the last step is $D_1>0$. So the determinant of $(A'',B)$ is at least $D_1$. By (5), $F_->C_-$ for $(A'',B)$, which contradicts (1). $\square$

**The normalised form.** With $q>0$ and the notation of Lemma 5 let
$$h_1=\frac{\mathsf h(1-X\kappa\mathsf h)}{1+\kappa^2\mathsf h^2q},\quad \bar s=h_1+\Sigma,\quad \bar r=h_1-\Sigma,\quad \mathsf P=\frac{\big(\pi+\mathsf h\frac{\epsilon\pi+kD/K}{1+dX}\big)^2}{1+\kappa^2\mathsf h^2q},\quad \bar e=2X\kappa\bar r+\kappa^2q\bar r^2-1,$$
$$\bar G=\sqrt{(1+\epsilon\bar s)^2-\kappa^2q\mathsf P},\quad \bar\gamma=\frac{2c\bar s+\kappa^2c^2q\bar s^2-\mathsf P}{\bar G+1},\quad \bar D=\sqrt{\bar G^2-d^2(1+q\bar e)}.$$
Then $x'^2=K(1+d(X+2\kappa qh_1))$, $\sigma'=K\epsilon\bar s$, $e'=Kd(X+\kappa q\bar r)$, $A'\cdot B=K\kappa\sqrt{q\mathsf P}$ in absolute value, $G'=K\bar G=K(1+\kappa^2q\bar\gamma)$, $D_1=K\bar D$. *Proof.* $|A'|^2$ corresponds to $-\cos(2t+2h)=X\cos2h+\sqrt q\sin2h=X+2\kappa qh_1$. This and $Y=-X+2\kappa q\Sigma$ give $\sigma'$ and $e'$. $A^*=(Kd\sqrt q\,A+Kk\,JA)/x^2$ gives $A^*\cdot B=(Kd\sqrt q\,p+KkD)/x^2$ and $A^*\time
[... 7208 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:32:20

````
command:
cd /WORK/PC-9011259/out; a=$(grep -n 'Lemma 5' proof.md | head -1 | cut -d: -f1); grep -n '\*\*Lemma [5-9]\|\*\*Lemma 10' proof.md | cut -c1-120; sed -n "${a},$((a+45))p" proof.md

description:
Read Lemma 5 and following
````

### TOOL RESULT  2026-12-28T08:32:20

````
97:**Lemma 5.** Let $\mu=m-m_0$, $\mathrm{DD}=\frac{c-\cos m}{K\epsilon M}$, $\mathrm{DS}=\frac{\sin m-s_n}{\mu}$ and de
111:**Lemma 6.** For fixed $x$ and $g=\cos n\in[0,1]$ the function $\Psi(m)=m+g\sin m+\max(D,D_0)$ is strictly increasin
115:**Lemma 7 (range of contacts).** Let $w_f>0$ and let the clipped root at $w=w_f$ exist with $T<0$, $G>0$, $\sin m>0$
134:**Lemma 8.** $\sin^2m'=s_n^2+c^2K\omega$, $\sin^2m'-a^2=Kc(\lambda+c\omega)$, $\sin^2m'-y^2=Kc(2(1-\kappa\eta)-\lamb
147:**Lemma 9.** Fix $(m_0,\kappa)$. Suppose there are $X_1\in(-1,1)$ and $\vartheta\in(0,\pi/2)$ such that, with $x_1^2
166:**Lemma 10.** Fix $(m_0,\kappa)$. Suppose that for each $X\in(-1,1)$ and each solution of (6) with $T\ge0$ there is 
**Lemma 5.** Let $\mu=m-m_0$, $\mathrm{DD}=\frac{c-\cos m}{K\epsilon M}$, $\mathrm{DS}=\frac{\sin m-s_n}{\mu}$ and define
$$\Sigma=cN+gM\,\mathrm{DD},\quad Q=N-M\,\mathrm{DD},\quad T=c-2Q+2dX\Sigma-\epsilon(\Sigma^2-Q^2).$$
Then $\sigma=K\epsilon\Sigma$, $G=K(1-\epsilon Q)$, $D^2=K^2(k^2+\epsilon T)$, $y^2=K(1+dY)$ with $Y=-X+2\kappa q\Sigma$, and
$$p=K\kappa\sqrt q\,\pi,\qquad \pi=\tfrac{\sin m}{s_n}\sqrt{Nc(1+c)(1+g)} .$$
The pair satisfies $F_+=C_+$ exactly if
$$M(1+\mathrm{DS})=N s_n^2\,\frac{\sin m}{s_n}-\frac{s_n\,T}{D/K+k}.\tag{6}$$
The quotients are the entire functions $\mathrm{DD}=[\cos\frac\mu2+\frac{c\varrho}2\mathrm{sc}]\,\mathrm{sc}$, $\mathrm{DS}=[c\cos\frac\mu2-\frac{s_n^2\varrho}2\mathrm{sc}]\,\mathrm{sc}$ with $\mathrm{sc}=\frac{\sin(\mu/2)}{\mu/2}$ and $\varrho=\epsilon M/(1+c)$, $\mu=s_n\varrho$.

*Proof.* $c-\cos m=c(1-\cos\mu)+s_n\sin\mu=2\sin\frac\mu2(c\sin\frac\mu2+s_n\cos\frac\mu2)$ and $\mu s_n=s_n^2\epsilon M/(1+c)=K\epsilon M$ give DD. $\sin m-s_n=2\sin\frac\mu2(c\cos\frac\mu2-s_n\sin\frac\mu2)$ gives DS. Then $\sigma=c-g\cos m=c(1-g)+g(c-\cos m)=K\epsilon\Sigma$ and $G=(1-c)-(1-g)+(c-\cos m)=K(1-\epsilon Q)$. $e=x^2-K-\sigma=K(dX-\epsilon\Sigma)$ and $D^2=G^2-e^2$ give $D^2/K^2=1-d^2X^2-2\epsilon Q+2dX\epsilon\Sigma-\epsilon^2(\Sigma^2-Q^2)$. As $1-d^2X^2=k^2+d^2q=k^2+c\epsilon$, this is $k^2+\epsilon T$. $y^2=2(K+\sigma)-x^2$ gives $Y$. $p^2=\sin^2m(1-g)(1+g)$ with $1-g=K\kappa^2cqN$ and $s_n^2=K(1+c)$ gives $\pi$. Finally $F_+-C_+=\mu+(\sin m-s_n)-(1-g)\sin m+(D-D_0)$ with $D-D_0=K\epsilon T/(D/K+k)$. Divide by $\tau\epsilon$ and use $K/\tau=s_n$. $\square$

The program also uses the equal forms $T=(1-2w)-K-2w\frac{\kappa X s_n^2}{1-\kappa X}+2M\mathrm{DD}(1+gdX)-\epsilon(\Sigma-Q)(\Sigma+Q)$, from $2N(1-\kappa X)=2w$ and $c^2=1-s_n^2$, and $\Sigma-Q=(1+g)M\mathrm{DD}-KN$.

By Lemma 3(c) every plus contact has $T\ge0$. The **clipped equation** is (6) with $T$ replaced by $T^+=\max(T,0)$ and $D/K$ by $\sqrt{k^2+\epsilon T^+}$. It is the equation $m+g\sin m+\max(D,D_0)=S_0+D_0$, where $D:=0$ if $G^2-e^2<0$. Both equations have the same solutions with $T\ge0$.

**Lemma 6.** For fixed $x$ and $g=\cos n\in[0,1]$ the function $\Psi(m)=m+g\sin m+\max(D,D_0)$ is strictly increasing on $\{m\in[n,\pi]\}$. So the clipped equation has at most one root with $\sin m>0$ and $G>0$. If a plus contact with $N=N_c$ exists, then for each $N\in[0,N_c]$ there is exactly one such root $m(N)$ in $[n,\pi]$, and it is continuous in $N$.

*Proof.* The derivative of $m+g\sin m$ is $1+g\cos m>0$ for $m<\pi$. Where $D>D_0$, differentiate $D^2=G^2-e^2$ with $G_m=\sin m$, $e_m=-g\sin m$. This gives $D\,D_m=\sin m\,(G+ge)\ge0$, since $|e|<G$ and $g\le1$. For $m\in(0,\pi)$ and $n\in[0,\pi/2]$, $G>0$ means $m>n$. For existence, at $m=\pi$ we have $\Psi\ge\pi+D_0>S_0+D_0$, because $S_0<\frac\pi2+1<\pi$. At $m=n$, $G=0$, so $\Psi(n)=n+\frac12\sin2n+D_0$. The contact has $m_c>n_c$ (because $G_c\ge D_c>0$), so $S_0\ge S_c>n_c+\frac12\sin2n_c\ge n+\frac12\sin2n$ for $n\le n_c$. Continuity follows from strict monotonicity. $\square$

**Lemma 7 (range of contacts).** Let $w_f>0$ and let the clipped root at $w=w_f$ exist with $T<0$, $G>0$, $\sin m>0$. Then every plus contact at this $x$ has $w<w_f$. This holds with $w_f=0.54$ 
[... 4621 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:32:22

````
command:
cd /WORK/PC-9011259/out; for f in build base sbase prep phi contact step1 step2 val good evalC testC; do n=$(grep -n "^def $f(" verify.py | cut -d: -f1); echo "== $n"; awk -v n=$n 'NR==n{print;next} NR>n && /^[^ #]/{exit} NR>n' verify.py | head -30; done | cut -c1-330

description:
Read the formula functions of the checker
````

### TOOL RESULT  2026-12-28T08:32:22

````
== 121
def build(sg, snh, c, sc, Kh, lamh, omh, kh, fr, sn2):
    sg2 = sg.sq(); lam = sg2*lamh; ka = 1-lam; K = sg2*Kh; d = ka*c
    return NS(sg=sg, sg2=sg2, snh=snh, snh2=snh.sq(), sn2=sn2, c=c, sc=sc, Kh=Kh, K=K, lamh=lamh, lam=lam, ka=ka, d=d, omh=omh, kh=kh, k2h=omh*(1+d), fr=fr)
== 124
def base(vs, ch):
    """A: (sn,kappa).  B: (sqrt c,kappa).  P: sqrt c=r b, 1-kappa=r^2(1-b^2)."""
    a, b = vs[0], vs[1]
    if ch == 'A': snh = a; sn2 = a.sq(); lam = 1-b; c = (1-sn2).sqrt(); sc = c.sqrt(); K = sn2/(1+c)
    else:
        sc = a if ch == 'B' else a*b; lam = 1-b if ch == 'B' else a.sq()*((1-b)*(1+b))
        c = sc.sq(); sn2 = (1-c)*(1+c); snh = sn2.sqrt(); K = 1-c
    ka = 1-lam; om = lam+ka*K; k = (om*(1+ka*c)).sqrt()
    return build(ONE, snh, c, sc, K, lam, om, k, snh*(1+ka)/(k+snh), sn2)
== 133
def sbase(sg, rh, b):
    """corner: r=sg*rh, sn=r b, 1-kappa=r^2(1-b^2)/2. hatted quantities are divided by sg or sg^2"""
    snh = rh*b; snh2 = snh.sq(); sn2 = sg.sq()*snh2; c = (1-sn2).sqrt(); lamh = rh.sq()*((1-b)*(1+b))*.5; ka = 1-sg.sq()*lamh
    om1 = ((1-b)*(1+b))*.5+ka*b.sq()/(1+c); kh1 = (om1*(1+ka*c)).sqrt()
    return build(sg, snh, c, c.sqrt(), snh2/(1+c), lamh, rh.sq()*om1, rh*kh1, b*(1+ka)/(kh1+b), sn2)
# ------------------------------------------------------------------ plus contacts (Lemma 5 of proof.md)
== 139
def prep(b, X, w, a2h):
    """a2h=(1-2w)/sg^2"""
    q = (1-X)*(1+X); iX = 1/((1-X)+b.lam*X); N = w*iX; kdq = b.ka*b.d*q
    return NS(X=X, q=q, iX=iX, N=N, kdq=kdq, w=w, a2h=a2h, g=1-b.K*(kdq*N), T0=a2h-b.Kh-2*w*(b.ka*X*b.snh2*iX))
== 143
def phi(M, b, p):
    rho = p.kdq*(b.sg2*M)/(1+b.c); m2 = b.sn2*rho.sq(); C1, S1 = cossinc(m2); C2, S2 = cossinc(m2*.25)
    smr = C1+b.c*rho*S1; DD = (C2+(b.c*rho*S2)*.5)*S2; DS = (b.c*C2-(b.sn2*rho*S2)*.5)*S2
    MD = M*DD; df = (1+p.g)*MD-b.Kh*p.N; Sig = b.c*p.N+p.g*(b.sg2*MD); su = 2*Sig-b.sg2*df
    T = p.T0+2*MD*(1+p.g*b.d*p.X)-p.kdq*df*su; Tp = T.pos(); D = (b.k2h+p.kdq*Tp).sqrt()
    return (p.N*b.snh2*smr-Tp*(b.snh/(D+b.kh)))/(1+DS), NS(smr=smr, MD=MD, Sig=Sig, T=T, D=D, GK=1-p.kdq*(p.N-b.sg2*MD))
== 171
def contact(b, X, w, a2h, pad, M0):
    p = prep(b, X, w, a2h); M, ok = solve(b, p, pad, M0); _, f = phi(M, b, p); f.__dict__.update(p.__dict__); f.M = M
    return f, ok & (f.GK.l[0] > 0) & (f.smr.l[0] > 0)          # G>0 and sin m>0: the root is the geometric one
# ------------------------------------------------------------------ two step inequality (Lemmas 8 and 9)
== 180
def step1(b, rh, X1, s1):
    """pair (maximum, point X1) with D'/K=sg*Dh. returns b1, b2, lamh+c omega, Dh, omega.  s1=sin(theta)/sg"""
    o = b.c.const(1.); eta, eta1 = o*(.5*(1+X1)), o*(.5*(1-X1)); Dh = ((1+b.d)*(b.sg2*b.omh+2*b.d*eta)).sqrt()*s1
    e1 = b.d*eta1; Gm = (e1.sq()+b.sg2*Dh.sq()).sqrt(); ke = b.ka*eta; ke1 = eta1+b.lam*eta; KG = b.K*Gm
    g = (KG+(KG.sq()+4*b.c*(1-b.K*ke)).sqrt())*.5; cm = (1-b.K*ke)/g
    wh = (1+cm)*(Dh.sq()-(b.omh-ke*b.Kh)*(e1+ke1))/((Gm+ke1)*(1+b.c/g)*g); cw, A, smh = tail(b, b.sg2*wh)
    Q = (2*ke1-b.lam+cw)/(Dh+Gm*smh); return b.fr-b.snh*Q, wh*(A-b.snh*Q), b.lamh+b.c*wh, Dh, wh
== 187
def step2(b, rh, f, th, sw, cs):
    """pair (maximum, plus partner of X1). value multiplied by sg^-1. cs=(cos theta, sin(theta)/sg). sw=sqrt(w)"""
    eta = (1-f.X)*.5+b.ka*f.q*f.Sig; s3 = b.Kh*f.N-f.g*f.MD; a1 = b.lamh*f.iX
    e1h = (1+f.X)*.5*(a1+f.a2h-b.sg2*(a1*f.a2h))+b.ka*f.q*s3                 # (1-eta)/sg^2
    ph = b.ka*f.q.sqrt()*f.smr*sw*b.sc*((1+b.c)*(1+f.g)*f.iX).sqrt()         # A.B/K
    Dh = ((1+b.d)/(1+b.d*f.X)).sqrt()*(f.D*cs[0]-ph*cs[1])
    sg, sg2 = b.sg, b.sg2; de = b.d*e1h; k1 = e1h+b.lamh*eta; Gh = ((sg*de).sq()+Dh.sq()).sqrt(); ke = b.ka*eta; KG = b.K*(sg*Gh)
    g = (KG+(KG.sq()+4*b.c*(1-b.K*ke)).sqrt())*.5; cm = (1-b.K*ke)/g
    w1 = (1+cm)*(Dh.sq()-sg2*((b.omh-ke*b.Kh)*(de+k1)))/((Gh+sg*k1)*(1+b.c/g)*g); cw, A, smh = tail(b, sg*w1)
    Q = (sg2*(2*k1-b.lamh)+sg*(b.c*w1))/(Dh+sg*(Gh*smh)); return b.fr-b.snh*Q, w1*(A-b.snh*Q), sg*b.lam
[... 1949 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:32:56

````
command:
cd /WORK/PC-9011259/out; cat ../work/log/v3_exit.txt; tail -4 check_output.txt | cut -c1-150; n=$(grep -n "^def ellipse(" verify.py | cut -d: -f1); sed -n "$n,$((n+36))p" verify.py | cut -c1-400; n=$(grep -n "^def tail(" verify.py | cut -d: -f1); sed -n "$n,$((n+6))p" verify.py | cut -c1-300; grep -n '\*\*Lemma 9' -A 6 proof.md

description:
Read the ellipse comparison code and Lemma 9
````

### TOOL RESULT  2026-12-28T08:32:56

````
cat: ../work/log/v3_exit.txt: No such file or directory
numpy 2.3.4 python 3.12.9
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational pa
def ellipse(b, f, z, om):
    """returns the normalised F_-(x',y,D1)-C_- (lower bound after subtracting cub), D1>0, sin m' >= x', sin m' >= y"""
    c, sn, K, ka, d, k, X, q = b.c, b.snh, b.K, b.ka, b.d, b.kh, f.X, f.q; kk = ka.sq(); iD = 1/(1+d*X)
    h = 1/(ka*(1+X)+om); kh = ka*h; ct2 = 1/(1+kh.sq()*q); h1 = h*(1-X*kh)*ct2; sh = h1+f.Sig; r = h1-f.Sig
    chi = f.smr*z*b.sc*((1+c)*(1+f.g)*f.iX).sqrt(); P = (chi+h*(f.kdq*chi+k*f.D)*iD).sq()*ct2
    G = ((1+f.kdq*sh).sq()-kk*q*P).sqrt(); gam = (2*c*sh+kk*c.sq()*q*sh.sq()-P)/(G+1); e1 = 2*X*ka*r+kk*q*r.sq()-1
    D1 = (G.sq()-d.sq()*(1+q*e1)).sqrt()
    R = (e1*(1+k)-kk*gam-kk*(gam*(G+1)-c.sq()*e1)/(D1+k))/((G+D1)*(1+k))
    j = (K.sq()*G.sq()+4*c*(1-K*kk*q*sh)).sqrt(); nt = (gam+(K*gam*(G+1)-4*c*sh)/(j+1+c))*-.5
    g1 = 1-K*kk*q*nt; L = (sh-nt)/g1; ccm = 2*c-c*K*kk*q*L; sr = (1+c*kk*q*L*ccm/(1+c)).sqrt(); Ls = L*2/(1+sr)
    v = gam/(1+sn)+sn*R+sh-(g1+c)*kk*q*Ls.sq()/(2*(1+c))
    Ln = np.maximum(-Ls.l[0], 0); cub = up(up(up(up(.16667*c.h[0]*K.h[0]*1.00001)*up(kk.h[0]*kk.h[0])*up(q.h[0]*q.h[0]))*up(up(Ln*Ln)*Ln)*1.00001)/dn(1+c.l[0]))
    side = f.D*(1+f.kdq*h*iD)-kk*q*h*(k*chi*iD); uni = kk*q*L*ccm
    return v, cub, side, (1-ka*(X+2*ka*q*h1))+uni, (1-ka*(2*ka*q*f.Sig-X))+uni
OMS = (0., .03, .08, .15, .25, .35, .5, .7, 1., 1.4, 2.)
def fl(x): return np.asarray(x, float).view(V)
def evalF(vs, ch, om, pad, M0):
    b = base(vs, ch); w = vs[3].sq(); f, ok = contact(b, vs[2], w, 1-2*w, pad, M0); return ellipse(b, f, vs[3], om), f.T, ok
def testF(lo, hi, C, rad, ch, tag=None):
    """tag: index into OMS of the auxiliary point of each box, taken from the certificate or chosen here in search mode"""
    n, D = lo.shape[1], 4; vc = [fl(x) for x in C]; b = base(vc, ch); w = vc[3].sq(); p = prep(b, vc[2], w, 1-2*w); M0 = guess(b, p); _, f = phi(M0.view(V), b, p); f.__dict__.update(p.__dict__)
    if tag is None: tag, best, todo = np.zeros(n, int), np.full(n, -np.inf), OMS
    else: todo = ()
    for io, o in enumerate(todo):
        vsx = np.asarray(ellipse_f(b, f, vc[3], o)); vsx = np.where(np.isfinite(vsx), vsx, -np.inf); hh = 1/(C[1]*(1+C[2])+o); vsx = np.where(vsx > 0, vsx/(1+hh)**4, vsx)
        tag = np.where(vsx > best, io, tag); best = np.maximum(best, vsx)
    om = np.array(OMS)[tag]; v, T, ok = evalF([J.var(lo[i], hi[i], i, D) for i in range(D)], ch, om, .01+1.5*(hi-lo).max(0), M0)
    vm, Tm, okm = evalF([J.var(C[i], C[i], i, 0) for i in range(D)], ch, om, np.full(n, .01), M0)
    g = (dn(mvf(v[0], vm[0], rad)-v[1]) > SLACK) & (mvf(v[2], vm[2], rad) > SLACK) & (mvf(v[3], vm[3], rad) >= 0) & (mvf(v[4], vm[4], rad) >= 0)
    return ok & okm & (g | (mvfu(T, Tm, rad) < -SLACK)), np.where(ok[None], absmax(v[0])*np.array(rad), np.nan), tag
def ellipse_f(b, f, z, om):
    """floating point value of the first component of ellipse()"""
    c, sn, K, ka, d, k, X, q = b.c, b.snh, b.K, b.ka, b.d, b.kh, f.X, f.q; kk = ka*ka; iD = 1/(1+d*X)
    h = 1/(ka*(1+X)+om); kh = ka*h; ct2 = 1/(1+kh*kh*q); h1 = h*(1-X*kh)*ct2; sh = h1+f.Sig; r = h1-f.Sig
    chi = f.smr*z*b.sc*np.sqrt((1+c)*(1+f.g)*f.iX); P = (chi+h*(f.kdq*chi+k*f.D)*iD)**2*ct2
    G = np.sqrt((1+f.kdq*sh)**2-kk*q*P); gam = (2*c*sh+kk*c*c*q*sh*sh-P)/(G+1); e1 = 2*X*ka*r+kk*q*r*r-1; D1 = np.sqrt(G*G-d*d*(1+q*e1))
    R = (e1*(1+k)-kk*gam-kk*(gam*(G+1)-c*c*e1)/(D1+k))/((G+D1)*(1+k)); j = np.sqrt(K*K*G*G+4*c*(1-K*kk*q*sh)); nt = -(gam+(K*gam*(G+1)-4*c*sh)/(j+1+c))*.5
def tail(b, w):
    """right Riemann sum of the integral in Lemma 8, and sin m / sn - like factor"""
    cw = b.c*w; Kw = b.K*w; cc = b.c*cw/(1+b.c); A = 0
    for t in (.25, .5, .75, 1.): A = ((1-Kw*t)/(1+cc*t)).sqrt()+A
    return cw, A*.25, b.snh*(1+cc).sqrt()
def step1(b, rh, X1, s1):
    """pair (maximum, point X1) with D'/K=sg*Dh. retu
[... 574 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:32:57

````
command:
cd /WORK/PC-9011259/out; cat README.md; python3 -I -c "
import json;d=json.load(open('summary.json'))
for k,v in d.items(): print(k,':',v if k!='sources' else len(v))"; tail -12 log.md

description:
Read README, summary.json and the end of the log
````

### TOOL RESULT  2026-12-28T08:32:57

````
# Centrally symmetric magnetic billiards: circles of rotation number 1/4 and 3/4 coexist only in a disk

**Result.** Let the wall be a $C^\infty$ closed curve of positive curvature, centrally symmetric about the origin, and let the Larmor radius satisfy $R>\max\rho$. If the magnetic billiard map has, at this one value of $R$, an invariant essential circle of four-periodic states with rotation number 1/4 and another one with rotation number 3/4, then the wall is a circle. So the answer to the question is no: a noncircular wall of this class cannot carry both families. There is no closeness assumption and no extra condition on the field.

The question is item 1 of Section 14 of M. Bialy, *Magnetic billiards: duality and magnetic Radon property*, arXiv:2610.33782: "Can one find a construction producing billiard tables with coexisting invariant curves of rotation numbers 1/4 and 3/4?" It is answered here for centrally symmetric walls, which is the setting of the problem and of the magnetic Radon property.

The proof is computer assisted. `proof.md` reduces the theorem to explicit inequalities in at most four variables. `verify.py` proves these inequalities by interval arithmetic with outward rounding on the whole parameter range.

## Idea

Let $b<a$ be the extreme polar radii. Both circles together give two bounds $F_+\le C_+$ and $F_-\le C_-$ for all pairs of boundary points, and each point has a partner with $F_+=C_+$ (a plus contact).

- **Curvature.** At a minimum $r''$ is $0$ or exactly $bd$, $d=(a^2-b^2)/(a^2+b^2)$. This is less than for the ellipse with semi-axes $a,b$. So the wall starts slower than the ellipse, but it must reach the radius $a$ within a quarter turn. At the radius where it is most behind the ellipse, one keeps the partner of the plus contact and moves the point forward. This breaks $F_-\le C_-$ (region F).
- **Two steps.** For strongly noncircular parameters a comparison with the maximum and one intermediate point already breaks $F_-\le C_-$ (regions K and C). After rescaling this works uniformly down to zero field.

## Claims

1. At a minimum $r''\in\{0,bd\}$, and $bd<b(a^2-b^2)/a^2$, the value for the ellipse. Proved in `proof.md` (Lemma 4). The program confirms the identities in exact rational arithmetic at 66 parameter pairs.
2. All plus contacts lie in the range $w<0.54$ of the contact variable. Lemma 7 reduces this to one sign on a face, which the program proves.
3. Region F: the hypotheses of the ellipse comparison (Lemma 10) hold. Interval proof.
4. Region K: the hypotheses of the two step comparison (Lemma 9) hold. Interval proof. The program also checks exactly that the regions F, K and C cover all parameters.
5. Region C (the weak field corner $\sin^2m_0+2(1-\kappa)\le1/16$, the limit of zero field included): the rescaled hypotheses of Lemma 9 hold. Interval proof.
6. Audit: the formulas and the interval code agree with the definition of the action at random parameters with 50 digits. This is a test and not a part of the proof.

The theorem follows from Claims 1 to 5 and the written lemmas. The PASS lines of the program cover only the inequalities, not the written lemmas.

## Reproduce

    cd out
    python3 -I verify.py            # one core, a few minutes
    python3 -I verify.py --jobs 8   # the same work on 8 processes

Needs Python 3 with numpy and mpmath. The program prints one line per claim, runs four negative controls that must be rejected, and exits with 0 only if everything is as expected. `check_output.txt` is the saved output. Each accepted box is checked by itself, and the choices of auxiliary points are not trusted.

`src/independent_test.py` is a separate floating point test. It uses only the definition of the action and shares no formula with the proof. Its output for 2000 random parameters (no failure) is in `runs/independent_test.txt`.

## What was known, and what is new

- Bialy (arXiv:2610.33782) constructs noncircular centrally symmetric walls near circles with one of the 
[... 6388 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:34:21

````
command:
cd /WORK/PC-9011259/out; cat > src/identities.py <<'E'
"""Exact symbolic check of the algebra in proof.md (Lemma 5, Lemma 8 rescaled, Section 6) and of the formulas in verify.py.

The formula functions of verify.py (base, sbase, prep, phi, tail, step1, step2, ellipse) are called with sympy expressions in place of
intervals. Every square root becomes a new symbol r with the relation r^2 = argument. An identity is accepted if its numerator
reduces to the zero polynomial modulo these relations. Nothing is evaluated numerically.
Run:  python3 -I src/identities.py     (needs sympy, numpy, mpmath)"""
import importlib.util, os, sys
import sympy as sp
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('verify', os.path.join(here, '..', 'verify.py')); V = importlib.util.module_from_spec(spec); sys.dont_write_bytecode = True; spec.loader.exec_module(V)
REL = []                                             # (symbol, value of its square), in order of creation
def root(e, name='r'):
    r = sp.Symbol(f'{name}{len(REL)}', positive=True); REL.append((r, sp.together(e))); return r
class E:
    """sympy expression with the interface of the interval class"""
    __array_ufunc__ = None
    def __init__(s, e): s.e = sp.sympify(e)
    def _o(o): return o.e if isinstance(o, E) else sp.nsimplify(o)
    def __add__(s, o): return E(s.e+E._o(o))
    __radd__ = __add__
    def __mul__(s, o): return E(s.e*E._o(o))
    __rmul__ = __mul__
    def __sub__(s, o): return E(s.e-E._o(o))
    def __rsub__(s, o): return E(E._o(o)-s.e)
    def __truediv__(s, o): return E(s.e/E._o(o))
    def __rtruediv__(s, o): return E(E._o(o)/s.e)
    def __neg__(s): return E(-s.e)
    def sq(s): return E(s.e**2)
    def sqrt(s): return E(root(s.e))
    def pos(s): return s                             # the case T>=0
    def const(s, x): return E(sp.nsimplify(x))
    l = h = property(lambda s: [np.array([np.nan])])  # only the numerical remainder bound of ellipse() reads these
def zero(e):
    """True if e vanishes modulo the relations"""
    n = sp.numer(sp.together(e))
    for r, v in reversed(REL):
        if n == 0: return True
        if not n.has(r): continue
        a, b = sp.fraction(sp.together(v)); P = sp.Poly(sp.expand(n), r); d = P.degree(); even = odd = 0
        for (i,), co in P.terms(): t = co*a**(i//2)*b**(d//2-i//2); even, odd = (even+t, odd) if i % 2 == 0 else (even, odd+t)
        n = sp.expand(sp.expand(even)+r*sp.expand(odd))
    return sp.expand(n) == 0
bad = 0; count = 0
def check(name, *pairs):
    global bad, count
    r = [bool(zero(sp.sympify(a)-sp.sympify(b))) for a, b in pairs]; count += len(r); bad += r.count(False); print(('ok    ' if all(r) else 'FAILED'), name, '' if all(r) else r, flush=True)
def S(names): return sp.symbols(names, positive=True)
ONE = E(1); V.ONE = ONE
def fresh(): REL.clear()
def param(b): return b.c.e, b.ka.e, b.K.e, b.d.e, b.sg.e
def charts():
    for ch in 'ABP': fresh(); x, y = S('x y'); yield 'chart '+ch, V.base([E(x), E(y)], ch)
    fresh(); s, r, y = S('s rho y'); yield 'region C', V.sbase(E(s), E(r), E(y))
# 1. parameters
for nm, b in charts():
    c, ka, K, d, s = param(b)
    check(nm+': parameters', (K, 1-c), (d, ka*c), (s**2*b.lamh.e, 1-ka), (s**2*b.omh.e, 1-d), ((s*b.kh.e)**2, 1-d**2), ((s*b.snh.e)**2, 1-c**2), (b.sn2.e, 1-c**2), (b.sc.e**2, c), (b.fr.e, b.snh.e*(1+ka)/(b.kh.e+b.snh.e)))
# abstract parameters: everything in terms of s, sh=s_n/s and kappa, with c a root. used from here on
def abstract(scaled=True):
    fresh(); s = S('s') if scaled else sp.Integer(1); sh, ka = S('sh kappa'); c = root(1-s**2*sh**2, 'c'); d = ka*c; k = root((1-d**2)/s**2, 'k')
    K = 1-c; return V.NS(sg=E(s), sg2=E(s**2), snh=E(sh), snh2=E(sh**2), sn2=E(s**2*sh**2), c=E(c), sc=E(root(c, 'q')), Kh=E(K/s**2), K=E(K), lamh=E((1-ka)/s**2), lam=E(1-ka), ka=E(ka), d=E(d), omh=E((1-d)/s**2), kh=E(k), k2h=E((1-d**2)/s**2), fr=E(sh*(1+ka)/(k+sh)))
# 2. Lemma 5 against prep() and phi()
b = abstract(); c, ka, K, d, s = param(b); X, a2, Mh, C1, S1, C2, S2 = S('X a2 Mh C1 S1 C2 S2'); w = (1-s**2*a2)/2; seq = [(C1, S1), (C2, S2)]
V.cossinc = lambda m: tuple(E(z) for z in seq.pop(0))          # cos mu, sin(mu)/mu, cos(mu/2), sin(mu/2)/(mu/2) as free symbols
p = V.prep(b, E(X), E(w), E(a2)); val, f = V.phi(E(Mh), b, p)
q = 1-X**2; eps = ka*d*q; N = w/(1-ka*X); M = s**2*Mh; g = 1-K*ka**2*c*q*N; rho = eps*M/(1+c); sn2 = 1-c**2
DD = (C2+c*rho/2*S2)*S2; DS = (c*C2-sn2*rho/2*S2)*S2; Sig = c*N+g*M*DD; Q = N-M*DD; T = c-2*Q+2*d*X*Sig-eps*(Sig**2-Q**2); smr = C1+c*rho*S1
check('Lemma 5: g, Sigma, Q, T as in the program', (p.g.e, g), (f.Sig.e, Sig), (f.GK.e, 1-eps*Q), (s**2*f.T.e, T), (f.smr.e, smr), ((s*f.D.e)**2, 1-d**2+eps*T))
sn = s*b.snh.e; check('Lemma 5: right side of the contact equation', (s**2*val.e*(1+DS), N*sn2*smr-sn*T/(s*f.D.e+s*b.kh.e)))
x2, sg_, G_ = K*(1+d*X), K*eps*Sig, K*(1-eps*Q); e_ = x2-K-sg_; Y = -X+2*ka*q*Sig
check('Lemma 5: D^2=G^2-e^2, y^2', (G_**2-e_**2, K**2*(1-d**2+eps*T)), (2*(K+sg_)-x2, K*(1+d*Y)))
# 3. Lemma 8 (exact relations for the pair with the maximum) and step1(), step2(), tail()
def lemma8(b, eta, dh, w1, sc_):
    """checks omega=sc_*w1 for delta'=s*dh, with Gamma and g' defined by their quadratic equations. returns Gamma, sin m', Q"""
    c, ka, K, d, s = param(b); de = s*dh; om = sc_*w1
    Gam = [r for r, v in REL if str(r).startswith('r')]; return de, om
def compare8(nm, b, eta, out, order):
    """order=2: condition 1 (omega=s^2 w, sinks s^2). order=1: condition 2 (omega=s w)"""
    c, ka, K, d, s = param(b); r0, r1, r2, Dh, wh = [z.e for z in out]; de = s*Dh; om = s**order*wh; sn = s*b.snh.e; k = s*b.kh.e; lam = 1-ka
    rad = {str(r): (r, v) for r, v in REL if str(r).startswith('r')}; G2 = d**2*(1-eta)**2+de**2
    cand = [r for r, v in rad.values() if zero(s**(2 if order == 1 else 0)*v-G2)]; assert cand, 'Gamma not found'; Gam = cand[0]*(s if order == 1 else 1)
    cj = [r for r, v in rad.values() if zero(v-(K**2*Gam**2+4*c*(1-K*ka*eta)))]; assert cj, 'discriminant not found'; g = (K*Gam+cj[0])/2
    check(nm+': omega', (om, (1+(1-K*ka*eta)/g)*(de**2-(1-d-ka*eta*K)*(d*(1-eta)+1-ka*eta))/((Gam+1-ka*eta)*(1+c/g)*g)))
    sm = [r for r, v in rad.values() if zero(v*(1+c)-(1+c+c**2*om))]; assert sm, 'sin m not found'; smp = sn*sm[0]
    check(nm+': sin^2 m\'', (smp**2, sn**2+c**2*K*om))
    Qc = (2*(1-ka*eta)-lam+c*om)/(de+Gam*smp); A = 0
    for j in (1, 2, 3, 4):
        t = sp.Rational(j, 4); z = [r for r, v in rad.values() if zero(v-(1-K*om*t)/(1+c**2/(1+c)*om*t))]; assert z, 'integrand not found'; A += z[0]/4
    check(nm+': bracket 1, bracket 2, monotonicity', (r0, sn*(1+ka)/(k+sn)-sn*Qc), (s**order*r1, om*(A-sn*Qc)), (s**order*r2, lam+c*om))
    check(nm+': value', (s**order*V.val(b, out, order == 1).e, lam*(sn*(1+ka)/(k+sn)-sn*Qc)+c*om*(A-sn*Qc)))
b = abstract(); s1, X1 = S('s1 X1'); V.ONE = ONE; out = V.step1(b, None, E(X1), E(s1)); c, ka, K, d, s = param(b); eta = (1+X1)/2
check('condition 1: determinant', ((s*out[3].e)**2, (1+d)*(1+d*X1)*(s*s1)**2)); compare8('condition 1', b, eta, out, 2)
b = abstract(); c, ka, K, d, s = param(b); X, a2, Mh, DD, smr, c0, s1, Dc = S('X a2 Mh DD smr c0 s1 Dc'); w = (1-s**2*a2)/2; q = 1-X**2; N = w/(1-ka*X); g = 1-K*ka**2*c*q*N; Sig = c*N+g*s**2*Mh*DD; swr = root(w, 'w')
f = V.NS(X=E(X), q=E(q), Sig=E(Sig), N=E(N), g=E(g), MD=E(Mh*DD), iX=E(1/(1-ka*X)), a2h=E(a2), smr=E(smr), D=E(Dc)); out = V.step2(b, None, f, None, E(swr), (E(c0), E(s1))); eta = (1-X)/2+ka*q*Sig
rt = [r for r, v in REL if str(r).startswith('r')]; chi2 = smr**2*N*c*(1+c)*(1+g); nroot = rt[0]*rt[1]
check('condition 2: p/K squared', ((ka*rt[0]*smr*swr*b.sc.e*rt[1])**2, ka**2*q*chi2)); ph = ka*rt[0]*smr*swr*b.sc.e*rt[1]
check('condition 2: determinant', (s*out[3].e, rt[2]*(s*Dc*c0-ph*s*s1)), (rt[2]**2, (1+d)/(1+d*X))); compare8('condition 2', b, eta, out, 1)
# 4. Section 6. H is the letter h of the step, D the determinant of the pair divided by K
fresh(); t, ka, c, H, Sig, chi = S('t kappa c H Sigma chi'); X = (1-t**2)/(1+t**2); sq = 2*t/(1+t**2); q = 1-X**2; K = 1-c; d = ka*c; eps = ka*d*q; Y = -X+2*ka*q*Sig
k = root(1-d**2, 'k'); D = root((1+d*X)*(1+d*Y)-ka**2*q*chi**2, 'D'); th = ka*sq*H; ct2 = 1/(1+th**2); x2 = K*(1+d*X); p = K*ka*sq*chi
h1 = H*(1-X*ka*H)*ct2; sb, rb = h1+Sig, h1-Sig; P = (chi+H*(eps*chi+k*D)/(1+d*X))**2*ct2; eb = 2*X*ka*rb+ka**2*q*rb**2-1; A2 = (x2+2*th*K*d*sq+th**2*K*(1-d*X))*ct2; y2 = K*(1+d*Y)
check('Section 6: |A*|^2, |A\'|^2', (((K*d*sq)**2+(K*k)**2)/x2, K*(1-d*X)), (A2, K*(1+d*(X+2*ka*q*h1))))
check('Section 6: sigma\', e\'', ((A2+y2)/2-K, K*eps*sb), ((A2-y2)/2, K*d*(X+ka*q*rb)), ((X+ka*q*rb)**2, 1+q*eb))
dot, cr = p+th*(K*d*sq*p+K*k*K*D)/x2, K*D+th*(K*d*sq*K*D-K*k*p)/x2
check('Section 6: A\'.B and A\'xB', (dot**2*ct2, K**2*ka**2*q*P), (cr/K, D*(1+eps*H/(1+d*X))-ka**2*q*H*k*chi/(1+d*X)))
G2 = (1+eps*sb)**2-ka**2*q*P; check('Section 6: D_1^2=K^2 Dbar^2 and G\'^2', (cr**2*ct2, K**2*(G2-d**2*(1+q*eb))), (cr**2*ct2+((A2-y2)/2)**2, K**2*G2))
# 5. Section 6, the remaining algebra, with sbar, ebar, P as free symbols
fresh(); ka, sn, q, sb, eb, P = S('kappa sn q sb eb P'); c = root(1-sn**2, 'c'); K = 1-c; d = ka*c; eps = ka*d*q; k = root(1-d**2, 'k'); G = root((1+eps*sb)**2-ka**2*q*P, 'G'); Db = root(G**2-d**2*(1+q*eb), 'D')
gam = (2*c*sb+ka**2*c**2*q*sb**2-P)/(G+1); check('Section 6: gamma', (G, 1+ka**2*q*gam), (Db-k, ka**2*q*(gam*(G+1)-c**2*eb)/(Db+k)))
R = (gam*(Db+k-G-1)+c**2*eb)/(c**2*(Db+k)); R2 = (eb*(1+k)-ka**2*gam-ka**2*(gam*(G+1)-c**2*eb)/(Db+k))/((G+Db)*(1+k)); check('Section 6: two forms of Rbar', (R, R2))
j = root(K**2*G**2+4*c*(1-K*ka**2*q*sb), 'j'); g1 = (K*G+j)/2; nb = -(gam+(K*gam*(G+1)-4*c*sb)/(j+1+c))/2; L = (sb-nb)/g1; cm = c*(1-K*ka**2*q*sb)/g1
check('Section 6: g\', nbar, L, sin^2 m\'', (g1-cm, K*G), (1-g1, K*ka**2*q*nb), (c-cm, c*K*ka**2*q*L), (1-cm**2, sn**2*(1+c*ka**2*q*L*(c+cm)/(1+c))))
check('Section 6: main terms', (((K*G-K)+c*K*eps*sb-sn*K*(Db-k))/(K*c**2*ka**2*q), gam/(1+sn)+sn*R+sb))
mu, cu = sp.symbols('mu cu'); su = root(1-cu**2, 'z'); cmu = c*cu-sn*su; smu = sn*cu+c*su; g = sp.Symbol('g'); check('Section 6: identity (8)', (mu+g*smu-sn, (g-cmu-1+c+c*(c-g*cmu))/sn-(1-cu)*(g+c)/sn+mu-su))
# 6. ellipse() against Section 6
fresh(); sn, ka = S('sn kappa'); c = root(1-sn**2, 'c'); K = 1-c; d = ka*c; k = root(1-d**2, 'k'); X, Sig, g, smr, D, om = S('X Sigma g smr D om'); q = 1-X**2; eps = ka*d*q
z = root(sp.Symbol('w', positive=True), 'w'); N = REL[-1][1]/(1-ka*X); sc = root(c, 'q'); H = 1/(ka*(1+X)+om)
b = V.NS(c=E(c), snh=E(sn), K=E(K), ka=E(ka), d=E(d), kh=E(k), sc=E(sc)); f = V.NS(X=E(X), q=E(q), iX=E(1/(1-ka*X)), kdq=E(eps), Sig=E(Sig), g=E(g), smr=E(smr), D=E(D)); n0 = len(REL)
v, cub, side, u1, u2 = V.ellipse(b, f, E(z), E(om)); r = [a for a, _ in REL[n0:]]; chi, G, Db, j, vs = smr*z*sc*r[0], r[1], r[2], r[3], r[4]; ct2 = 1/(1+ka**2*H**2*q)
check('program, region F: chi', (chi**2, smr**2*N*c*(1+c)*(1+g)))
h1 = H*(1-X*ka*H)*ct2; sb, rb = h1+Sig, h1-Sig; eb = 2*X*ka*rb+ka**2*q*rb**2-1; P = (chi+H*(eps*chi+k*D)/(1+d*X))**2*ct2; gam = (2*c*sb+ka**2*c**2*q*sb**2-P)/(G+1)
val = dict(REL); check('program, region F: Gbar, Dbar, j', (val[G], (1+eps*sb)**2-ka**2*q*P), (val[Db], G**2-d**2*(1+q*eb)), (val[j], K**2*G**2+4*c*(1-K*ka**2*q*sb)))
y = S('Gam_ Eb_ Sb_ P_')                             # the checks below are identities in gamma, ebar, sbar: compare structure with these inserted
nb = -(gam+(K*gam*(G+1)-4*c*sb)/(j+1+c))/2; g1 = 1-K*ka**2*q*nb; L = (sb-nb)/g1; ccm = 2*c-c*K*ka**2*q*L; Ls = 2*L/(1+vs)
R2 = (eb*(1+k)-ka**2*gam-ka**2*(gam*(G+1)-c**2*eb)/(Db+k))/((G+Db)*(1+k)); same = lambda a, b: sp.simplify(sp.factor(a-b, deep=False)) == 0 if False else sp.cancel(sp.together((a-b).subs(num))) == 0
print('...    program, region F: value, side conditions (exact at random rational points in all symbols)'); import random; random.seed(5); okp = 0
for it in range(20):
    num = {a: sp.Rational(random.randint(1, 999), random.randint(1, 999)) for a in set().union(*(e.free_symbols for e in (v.e, side.e, u1.e, u2.e, gam, Db)))}
    P_ = [(v.e, gam/(1+sn)+sn*R2+sb-(g1+c)*ka**2*q*Ls**2/(2*(1+c))), (side.e, D*(1+eps*H/(1+d*X))-ka**2*q*H*k*chi/(1+d*X)), (u1.e, 1-ka*(X+2*ka*q*h1)+ka**2*q*L*ccm), (u2.e, 1-ka*(-X+2*ka*q*Sig)+ka**2*q*L*ccm), (val[vs], 1+c*ka**2*q*L*ccm/(1+c))]
    okp += all(sp.Rational((a-b).subs(num)) == 0 for a, b in P_)
print('ok    ' if okp == 20 else 'FAILED', f'program, region F: {okp} of 20 exact points agree, all roots treated as free symbols'); bad += okp != 20; count += 5
print(f'{count} identities, {bad} failed'); sys.exit(bad != 0)
E
(time timeout 280 python3 -I src/identities.py) 2>&1 | tail -45 | cut -c1-300; cat ../work/log/v3_exit.txt; tail -3 check_output.txt

description:
Write and run the exact symbolic identity check on the checker's own formulas

timeout:
300000
````

### TOOL RESULT  2026-12-28T08:37:54

````
ok     chart A: parameters 
ok     chart B: parameters 
ok     chart P: parameters 
ok     region C: parameters 
FAILED Lemma 5: g, Sigma, Q, T as in the program [False, False, False, True, False, True]
ok     Lemma 5: right side of the contact equation 
FAILED Lemma 5: D^2=G^2-e^2, y^2 [False, False]
ok     condition 1: determinant 
FAILED condition 1: omega [False]
Traceback (most recent call last):
  File "/WORK/PC-9011259/out/src/identities.py", line 93, in <module>
    check('condition 1: determinant', ((s*out[3].e)**2, (1+d)*(1+d*X1)*(s*s1)**2)); compare8('condition 1', b, eta, out, 2)
                                                                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9011259/out/src/identities.py", line 85, in compare8
    sm = [r for r, v in rad.values() if zero(v*(1+c)-(1+c+c**2*om))]; assert sm, 'sin m not found'; smp = sn*sm[0]
                                                                             ^^
AssertionError: sin m not found

real	3m32.723s
user	3m32.234s
sys	0m0.371s
exit 0
What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.
total time 76 s with 1 process(es)
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-28T08:39:10

````
command:
cd /WORK/PC-9011259/out; cat > src/identities.py <<'E'
"""Exact test of the algebra in proof.md (Lemma 5, Lemma 8 rescaled, Section 6) and of the formulas in verify.py.

The formula functions of verify.py (base, sbase, prep, phi, tail, step1, step2, ellipse) are called with elements of the prime field
F_p, p=2^61-1, in place of intervals. All free variables are random elements. A square root is an exact square root in F_p with a
random sign (a point where one does not exist is drawn again). Every identity is compared exactly, without rounding. A false
rational identity of degree n between these quantities survives one random point with probability of order n/p, about 1e-15.
A wrong variant of each group is tested too and must fail.
Run:  python3 -I src/identities.py     (needs numpy and mpmath, because verify.py imports them)"""
import importlib.util, os, random, sys
from fractions import Fraction
import numpy as np
sys.dont_write_bytecode = True; here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('verify', os.path.join(here, '..', 'verify.py')); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
p = 2**61-1; rng = random.Random(20261228)
class Redraw(Exception): pass
ROOTS = {}                                          # value -> chosen root, for the current point
class E:
    __array_ufunc__ = None
    def __init__(s, n): s.n = n % p
    @staticmethod
    def of(o):
        if isinstance(o, E): return o
        f = Fraction(o) if isinstance(o, int) else Fraction(float(o)).limit_denominator(1000); return E(f.numerator*pow(f.denominator, -1, p))
    def __add__(s, o): return E(s.n+E.of(o).n)
    __radd__ = __add__
    def __mul__(s, o): return E(s.n*E.of(o).n)
    __rmul__ = __mul__
    def __sub__(s, o): return E(s.n-E.of(o).n)
    def __rsub__(s, o): return E(E.of(o).n-s.n)
    def __truediv__(s, o):
        d = E.of(o).n
        if d == 0: raise Redraw
        return E(s.n*pow(d, -1, p))
    def __rtruediv__(s, o): return E.of(o)/s
    def __neg__(s): return E(-s.n)
    def __pow__(s, k): return E(pow(s.n, k, p))
    def __eq__(s, o): return s.n == E.of(o).n
    def sq(s): return s*s
    def sqrt(s):
        if s.n not in ROOTS:
            r = pow(s.n, (p+1)//4, p)
            if r*r % p != s.n: raise Redraw
            ROOTS[s.n] = r if rng.random() < .5 else p-r
        return E(ROOTS[s.n])
    def pos(s): return s                            # the case T>=0
    def const(s, x): return E.of(x)
    l = h = property(lambda s: [np.array([np.nan])]) # only the separate remainder bound cub of ellipse() reads these
def rnd(n): return [E(rng.randrange(2, p-1)) for _ in range(n)]
V.ONE = E(1); res = {}
def check(name, *pairs): res.setdefault(name, []).append([a == b for a, b in pairs])
def points(f, n):
    k = 0
    while k < n:
        ROOTS.clear(); keep = {a: list(v) for a, v in res.items()}
        try: f(); k += 1
        except Redraw: res.clear(); res.update(keep)
def par(b): return b.c, b.ka, b.K, b.d, b.sg
def abstract(scaled):
    """parameters from s, s_n/s, kappa. sqrt(c) is a free variable, so s_n^2=1-c^2 is a root"""
    s = rnd(1)[0] if scaled else E(1); sc, ka = rnd(2); c = sc*sc; sn = (1-c*c).sqrt(); d = ka*c; k = (1-d*d).sqrt(); K = 1-c
    return V.NS(sg=s, sg2=s*s, snh=sn/s, snh2=sn*sn/(s*s), sn2=sn*sn, c=c, sc=sc, Kh=K/(s*s), K=K, lamh=(1-ka)/(s*s), lam=1-ka, ka=ka, d=d, omh=(1-d)/(s*s), kh=k/s, k2h=k*k/(s*s), fr=sn/s*(1+ka)/(k/s+sn/s))
def parameters(ch):
    def f():
        b = V.base(rnd(2), ch) if ch in 'ABP' else V.sbase(*rnd(3)); c, ka, K, d, s = par(b)
        check('parameters in chart '+ch, (K, 1-c), (d, ka*c), (s*s*b.lamh, 1-ka), (s*s*b.omh, 1-d), ((s*b.kh)**2, 1-d*d), (s*s*b.k2h, 1-d*d), ((s*b.snh)**2, 1-c*c), (b.sn2, 1-c*c), (b.sc**2, c), (s*s*b.Kh, K), (b.fr*(b.kh+b.snh), b.snh*(1+ka)))
    return f
def contact():
    b = abstract(True); c, ka, K, d, s = par(b); X, a2, Mh, C1, S1, C2, S2 = rnd(7); w = (1-s*s*a2)/2; seq = [(C1, S1), (C2, S2)]; old = V.cossinc; V.cossinc = lambda m: seq.pop(0)
    try: P = V.prep(b, X, w, a2); val, f = V.phi(Mh, b, P)
    finally: V.cossinc = old
    q = 1-X*X; eps = ka*d*q; N = w/(1-ka*X); M = s*s*Mh; g = 1-K*ka*ka*c*q*N; rho = eps*M/(1+c); sn = s*b.snh; k = s*b.kh
    DD = (C2+c*rho/2*S2)*S2; DS = (c*C2-sn*sn*rho/2*S2)*S2; Sig = c*N+g*M*DD; Q = N-M*DD; T = c-2*Q+2*d*X*Sig-eps*(Sig*Sig-Q*Q); smr = C1+c*rho*S1
    check('Lemma 5 against prep and phi', (P.g, g), (f.Sig, Sig), (f.GK, 1-eps*Q), (s*s*f.T, T), (f.smr, smr), ((s*f.D)**2, k*k+eps*T), (s*s*val*(1+DS), N*sn*sn*smr-sn*T/(s*f.D+k)))
    x2, sig, G = K*(1+d*X), K*eps*Sig, K*(1-eps*Q); e = x2-K-sig; check('Lemma 5: D^2=G^2-e^2 and y^2', (G*G-e*e, K*K*(k*k+eps*T)), (2*(K+sig)-x2, K*(1+d*(-X+2*ka*q*Sig))))
    check('WRONG: T with +2Q', (s*s*f.T, T+4*Q))
def pair8(nm, b, eta, out, order):
    """omega=s^order w. Gamma and g' are determined by their quadratic equations up to the sign of the roots, which are looked up"""
    c, ka, K, d, s = par(b); r0, r1, r2, Dh, wh = out; de = s*Dh; om = s**order*wh; sn = s*b.snh; k = s*b.kh; lam = 1-ka
    look = lambda v: E(ROOTS[v.n]) if v.n in ROOTS else None
    G2 = d*d*(1-eta)**2+de*de; Gam = look(G2) if order == 2 else look(G2/(s*s)); check(nm+': Gamma found', (Gam is not None, 1)) if Gam is None else None; Gam = Gam*(1 if order == 2 else s)
    g = (K*Gam+look(K*K*Gam*Gam+4*c*(1-K*ka*eta)))/2; om0 = (1+(1-K*ka*eta)/g)*(de*de-(1-d-ka*eta*K)*(d*(1-eta)+1-ka*eta))/((Gam+1-ka*eta)*(1+c/g)*g)
    cm = c*(1-K*ka*eta)/g; rad = lambda t: look((1-K*om*t)/(1+c*c/(1+c)*om*t)); sm = sn*look(1+c*c*om/(1+c)); Qc = (2*(1-ka*eta)-lam+c*om)/(de+Gam*sm); A = (rad(E(1)/4)+rad(E(1)/2)+rad(E(3)/4)+rad(E(1)))/4
    B1, B2 = sn*(1+ka)/(k+sn)-sn*Qc, A-sn*Qc
    check(nm+' against the program', (om, om0), (sm*sm, sn*sn+c*c*K*om), (r0, B1), (r1, B2*om/s**order), (s**order*r2, lam+c*om), (s**order*V.val(b, out, order == 1), lam*B1+c*om*B2))
    y2 = K*(1-d+2*d*eta); a2 = K*(1+d); e = (a2-y2)/2; check(nm+': Lemma 8 relations', (g-cm, K*Gam), (g*cm, 1-(a2+y2)/2), (1-cm*cm, sm*sm), (sm*sm-a2, K*c*(lam+c*om)), (sm*sm-y2, K*c*(2*(1-ka*eta)-lam+c*om)), (e*e+(K*de)**2, (K*Gam)**2))
    check('WRONG: omega with 1-d+kappa eta K', (om, (1+(1-K*ka*eta)/g)*(de*de-(1-d+ka*eta*K)*(d*(1-eta)+1-ka*eta))/((Gam+1-ka*eta)*(1+c/g)*g)))
def cond1():
    b = abstract(True); X1, s1 = rnd(2); out = V.step1(b, None, X1, s1); c, ka, K, d, s = par(b)
    check('condition 1: determinant', ((s*out[3])**2, (1+d)*(1+d*X1)*(s*s1)**2)); pair8('condition 1', b, (1+X1)/2, out, 2)
def cond2():
    b = abstract(True); c, ka, K, d, s = par(b); X, sw, Mh, DD, smr, c0, s1, Dc = rnd(8); w = sw*sw; a2 = (1-2*w)/(s*s); q = 1-X*X; N = w/(1-ka*X); g = 1-K*ka*ka*c*q*N; Sig = c*N+g*s*s*Mh*DD
    f = V.NS(X=X, q=q, Sig=Sig, N=N, g=g, MD=Mh*DD, iX=1/(1-ka*X), a2h=a2, smr=smr, D=Dc); out = V.step2(b, None, f, None, sw, (c0, s1)); look = lambda v: E(ROOTS[v.n])
    ph = ka*look(q)*smr*sw*b.sc*look((1+c)*(1+g)/(1-ka*X)); check('condition 2: A.B/K and determinant', (ph*ph, ka*ka*q*smr*smr*N*c*(1+c)*(1+g)), (s*out[3], look((1+d)/(1+d*X))*(s*Dc*c0-ph*s*s1)))
    pair8('condition 2', b, (1-X)/2+ka*q*Sig, out, 1)
def geometry():
    t, ka, c, H, Sig, chi = rnd(6); X = (1-t*t)/(1+t*t); sq = 2*t/(1+t*t); q = 1-X*X; K = 1-c; d = ka*c; eps = ka*d*q; Y = -X+2*ka*q*Sig; k = (1-d*d).sqrt(); D = ((1+d*X)*(1+d*Y)-ka*ka*q*chi*chi).sqrt()
    th = ka*sq*H; ct2 = 1/(1+th*th); x2 = K*(1+d*X); y2 = K*(1+d*Y); P0 = K*ka*sq*chi; h1 = H*(1-X*ka*H)*ct2; sb, rb = h1+Sig, h1-Sig; P = (chi+H*(eps*chi+k*D)/(1+d*X))**2*ct2; eb = 2*X*ka*rb+ka*ka*q*rb*rb-1
    A2 = (x2+2*th*K*d*sq+th*th*K*(1-d*X))*ct2; check('Section 6: conjugate vector and |A\'|^2', (((K*d*sq)**2+(K*k)**2)/x2, K*(1-d*X)), (A2, K*(1+d*(X+2*ka*q*h1))))
    check('Section 6: sigma\' and e\'', ((A2+y2)/2-K, K*eps*sb), ((A2-y2)/2, K*d*(X+ka*q*rb)), ((X+ka*q*rb)**2, 1+q*eb))
    dot, cr = P0+th*(K*d*sq*P0+K*k*K*D)/x2, K*D+th*(K*d*sq*K*D-K*k*P0)/x2; check('Section 6: A\'.B and A\'xB', (dot*dot*ct2, K*K*ka*ka*q*P), (cr/K, D*(1+eps*H/(1+d*X))-ka*ka*q*H*k*chi/(1+d*X)))
    G2 = (1+eps*sb)**2-ka*ka*q*P; check('Section 6: Dbar and Gbar', (cr*cr*ct2, K*K*(G2-d*d*(1+q*eb))), (cr*cr*ct2+((A2-y2)/2)**2, K*K*G2))
    check('WRONG: h1 with +X kappa h', (A2, K*(1+d*(X+2*ka*q*H*(1+X*ka*H)*ct2))))
def algebra():
    ka, sn, q, sb, eb, P, mu, tt = rnd(8); c = (1-sn*sn).sqrt(); K = 1-c; d = ka*c; eps = ka*d*q; k = (1-d*d).sqrt(); G = ((1+eps*sb)**2-ka*ka*q*P).sqrt(); D = (G*G-d*d*(1+q*eb)).sqrt()
    gam = (2*c*sb+ka*ka*c*c*q*sb*sb-P)/(G+1); check('Section 6: gamma and Dbar-k', (G, 1+ka*ka*q*gam), (D-k, ka*ka*q*(gam*(G+1)-c*c*eb)/(D+k)))
    R = (gam*(D+k-G-1)+c*c*eb)/(c*c*(D+k)); R2 = (eb*(1+k)-ka*ka*gam-ka*ka*(gam*(G+1)-c*c*eb)/(D+k))/((G+D)*(1+k)); check('Section 6: two forms of Rbar', (R, R2))
    j = (K*K*G*G+4*c*(1-K*ka*ka*q*sb)).sqrt(); g = (K*G+j)/2; nb = -(gam+(K*gam*(G+1)-4*c*sb)/(j+1+c))/2; L = (sb-nb)/g; cm = c*(1-K*ka*ka*q*sb)/g
    check('Section 6: g\', nbar, L, sin^2 m\'', (g-cm, K*G), (1-g, K*ka*ka*q*nb), (c-cm, c*K*ka*ka*q*L), (1-cm*cm, sn*sn*(1+c*ka*ka*q*L*(c+cm)/(1+c))))
    check('Section 6: main terms', (((K*G-K)+c*K*eps*sb-sn*K*(D-k))/(K*c*c*ka*ka*q), gam/(1+sn)+sn*R+sb))
    cu, su = (1-tt*tt)/(1+tt*tt), 2*tt/(1+tt*tt); g0 = rnd(1)[0]; cmu, smu = c*cu-sn*su, sn*cu+c*su; check('Section 6: identity (8)', (mu+g0*smu-sn, (g0-cmu-1+c+c*(c-g0*cmu))/sn-(1-cu)*(g0+c)/sn+mu-su))
    check('WRONG: Rbar without the factor 1+k', (R, (eb-ka*ka*gam-ka*ka*(gam*(G+1)-c*c*eb)/(D+k))/((G+D)*(1+k))))
def program_ellipse():
    b = abstract(False); c, ka, K, d, _ = par(b); sn, k = b.snh, b.kh; X, Sig, g, smr, D, om, z = rnd(7); q = 1-X*X; eps = ka*d*q; H = 1/(ka*(1+X)+om)
    f = V.NS(X=X, q=q, iX=1/(1-ka*X), kdq=eps, Sig=Sig, g=g, smr=smr, D=D); v, _, side, u1, u2 = V.ellipse(b, f, z, om); look = lambda a: E(ROOTS[a.n]); chi = smr*z*b.sc*look((1+c)*(1+g)/(1-ka*X)); ct2 = 1/(1+ka*ka*H*H*q)
    h1 = H*(1-X*ka*H)*ct2; sb, rb = h1+Sig, h1-Sig; eb = 2*X*ka*rb+ka*ka*q*rb*rb-1; P = (chi+H*(eps*chi+k*D)/(1+d*X))**2*ct2; G = look((1+eps*sb)**2-ka*ka*q*P); gam = (2*c*sb+ka*ka*c*c*q*sb*sb-P)/(G+1); Db = look(G*G-d*d*(1+q*eb))
    R = (gam*(Db+k-G-1)+c*c*eb)/(c*c*(Db+k)); j = look(K*K*G*G+4*c*(1-K*ka*ka*q*sb)); gp = (K*G+j)/2; nb = (1-gp)/(K*ka*ka*q); L = (sb-nb)/gp; cm = c*(1-K*ka*ka*q*sb)/gp; vs = look((1-cm*cm)/(sn*sn)); Ls = 2*L/(1+vs)
    check('Section 6 against ellipse', (chi*chi, smr*smr*z*z/(1-ka*X)*c*(1+c)*(1+g)), (v, gam/(1+sn)+sn*R+sb-(gp+c)*ka*ka*q*Ls*Ls/(2*(1+c))), (side, D*(1+eps*H/(1+d*X))-ka*ka*q*H*k*chi/(1+d*X)), (u1, 1-ka*(X+2*ka*q*h1)+ka*ka*q*L*(c+cm)), (u2, 1-ka*(2*ka*q*Sig-X)+ka*ka*q*L*(c+cm)))
    x2 = K*(1+d*(X+2*ka*q*h1)); y2 = K*(1+d*(2*ka*q*Sig-X)); s2 = 1-cm*cm; check('Section 6: side conditions are (sin^2 m\'-x\'^2)/(Kc), (sin^2 m\'-y^2)/(Kc)', (K*c*u1, s2-x2), (K*c*u2, s2-y2))
    check('WRONG: ellipse with 1/(1-s_n)', (v, gam/(1-sn)+sn*R+sb-(gp+c)*ka*ka*q*Ls*Ls/(2*(1+c))))
for ch in ('A', 'B', 'P', 'C'): points(parameters(ch), 20)
for f, n in ((contact, 20), (cond1, 5), (cond2, 5), (geometry, 20), (algebra, 20), (program_ellipse, 10)): points(f, n)
bad = cnt = 0
for nm, r in res.items():
    wrong = nm.startswith('WRONG'); ok = not any(all(x) for x in r) if wrong else all(all(x) for x in r); bad += not ok; cnt += 0 if wrong else len(r[0])
    print(('rejected' if ok else 'ACCEPTED') if wrong else ('ok      ' if ok else 'FAILED  '), nm, f'({len(r[0])} identities, {len(r)} points)' if not wrong else '', '' if ok else [[i for i, a in enumerate(x) if not a] for x in r][:2])
print(f'{cnt} identities checked in F_p, {bad} unexpected results'); sys.exit(bad != 0)
E
(time timeout 100 python3 -I src/identities.py) 2>&1 | tail -40 | cut -c1-220

description:
Rewrite the identity test in exact prime field arithmetic and run it

timeout:
110000
````

### TOOL RESULT  2026-12-28T08:39:11

````
ok       parameters in chart A (11 identities, 20 points) 
ok       parameters in chart B (11 identities, 20 points) 
ok       parameters in chart P (11 identities, 20 points) 
ok       parameters in chart C (11 identities, 20 points) 
ok       Lemma 5 against prep and phi (7 identities, 20 points) 
ok       Lemma 5: D^2=G^2-e^2 and y^2 (2 identities, 20 points) 
rejected WRONG: T with +2Q  
ok       condition 1: determinant (1 identities, 5 points) 
ok       condition 1 against the program (6 identities, 5 points) 
ok       condition 1: Lemma 8 relations (6 identities, 5 points) 
rejected WRONG: omega with 1-d+kappa eta K  
ok       condition 2: A.B/K and determinant (2 identities, 5 points) 
ok       condition 2 against the program (6 identities, 5 points) 
ok       condition 2: Lemma 8 relations (6 identities, 5 points) 
ok       Section 6: conjugate vector and |A'|^2 (2 identities, 20 points) 
ok       Section 6: sigma' and e' (3 identities, 20 points) 
ok       Section 6: A'.B and A'xB (2 identities, 20 points) 
ok       Section 6: Dbar and Gbar (2 identities, 20 points) 
rejected WRONG: h1 with +X kappa h  
ok       Section 6: gamma and Dbar-k (2 identities, 20 points) 
ok       Section 6: two forms of Rbar (1 identities, 20 points) 
ok       Section 6: g', nbar, L, sin^2 m' (4 identities, 20 points) 
ok       Section 6: main terms (1 identities, 20 points) 
ok       Section 6: identity (8) (1 identities, 20 points) 
rejected WRONG: Rbar without the factor 1+k  
ok       Section 6 against ellipse (5 identities, 10 points) 
ok       Section 6: side conditions are (sin^2 m'-x'^2)/(Kc), (sin^2 m'-y^2)/(Kc) (2 identities, 10 points) 
rejected WRONG: ellipse with 1/(1-s_n)  
105 identities checked in F_p, 0 unexpected results

real	0m0.640s
user	0m0.609s
sys	0m0.031s
````

### TOOL CALL Bash  2026-12-28T08:39:19

````
command:
cd /WORK/PC-9011259/out; for f in phiW setW testW keepW auditW; do n=$(grep -n "^def $f(" verify.py | cut -d: -f1); [ -n "$n" ] && awk -v n=$n 'NR==n{print;next} NR>n && /^[^ #]/{exit} NR>n' verify.py; done | cut -c1-420; grep -n "^(4)\|tag{4}\|tag{5}" -B2 -A2 proof.md | cut -c1-300; grep -n "0\.735\|0\.54\|nearest\|1/16" proof.md | cut -c1-140; grep -n "def cells" -A 22 verify.py | cut -c1-200; tail -12 sources.md | cut -c1-200

description:
Show the face formula code and places with decimal constants
````

### TOOL RESULT  2026-12-28T08:39:19

````
def phiW(R, b, p):
    r1 = p.kq*(p.N*R)/(1+b.c); z = b.sn2*(b.c*r1).sq(); C1, S1 = cossinc(z); _, S2 = cossinc(z*.25); h = S2.sq()*.5; c = b.c
    DSc = S1-b.sn2*r1*h; z1 = b.sn2*r1.sq(); s3 = s3f(z); e = c*(r1*S1-z1*h); f = c*(r1*h-z1*s3); N = p.N      # sin m/sn=1+c e, DD=1+c f, DS=c DSc
    q1 = (DSc+c-b.sn2*(e+f+c*(e*f)))/(1+c*DSc); Q = c*(N*q1); Sig = c*N+p.g*(N*R*(1+c*f))
    return b.sn2*(1+c*e)/(1+c*DSc), NS(T=1-2*N*q1+2*b.ka*p.X*Sig-p.kq*(Sig-Q)*(Sig+Q), GK=1-p.kq*c*Q, smr=1+c*e)
def setW(c, ka, X, WT):
    N = WT/(1-ka*X); kq = ka.sq()*((1-X)*(1+X)); return NS(c=c, ka=ka, sn2=(1-c)*(1+c)), NS(N=N, X=X, kq=kq, g=1-(1-c)*(c*(kq*N)))
def testW(lo, hi, C, rad, ch, tag=None):
    n = lo.shape[1]; vf = [fl(x) for x in C]; M0 = guess(*setW(*vf, WFACE), phiW); out = []
    for l_, h_, D, pad in ((lo, hi, 3, .02+(hi-lo).max(0)), (C, C, 0, np.full(n, .01))):
        b, p = setW(*[J.var(l_[i], h_[i], i, D) for i in range(3)], WFACE); M, ok = solve(b, p, pad, M0, phiW); f = phiW(M, b, p)[1]; out.append((f.T, ok & (f.GK.l[0] > 0) & (f.smr.l[0] > 0)))
    return out[0][1] & out[1][1] & (mvfu(out[0][0], out[1][0], rad) < -SLACK), np.where(out[0][1][None], absmax(out[0][0])*np.array(rad), np.nan), 0
def keepW(lo, hi): return ~((lo[2] > 0) & (dn(lo[1]*lo[2]) > .8))
# ------------------------------------------------------------------ the region map
def auditW(seed=3, n=40):
    """the face function T/c of Lemma 7 against the plain formula at 50 digits"""
    import mpmath as mp; mp.mp.dps = 50; rng = np.random.default_rng(seed); bad = 0
    for _ in range(n):
        cf, kf, Xf = float(10.**rng.uniform(-4, -.01)), float(rng.uniform(0, 1)), float(rng.uniform(-1, .78)); v = [np.array([z]) for z in (cf, kf, Xf)]; b, p = setW(*[J.var(z, z, 0, 0) for z in v], WFACE); M, ok = solve(b, p, np.array([.01]), guess(*setW(*[fl(z) for z in v], WFACE), phiW), phiW); T = phiW(M, b, p)[1].T
        c, ka, X = mp.mpf(cf), mp.mpf(kf), mp.mpf(Xf); K = 1-c; sn = mp.sqrt(1-c*c); m0 = mp.acos(c); d = ka*c; q = 1-X*X; N = mp.mpf(WFACE)/(1-ka*X); g = 1-K*ka*d*q*N
        m = mp.findroot(lambda t: t+g*mp.sin(t)-m0-sn, m0+mp.mpf(float(M.l[0, 0]*p.N.l[0, 0]))*sn*ka*d*q/(1+c)); G = g-mp.cos(m); e = K*(1+d*X)-1+g*mp.cos(m); kdq = ka*d*q
        if kdq > mp.mpf(10)**-12: t = ((G*G-e*e)/K**2-(1-d*d))/kdq/c; bad += not (ok[0] and mp.mpf(float(T.l[0, 0]))-mp.mpf(10)**-20 <= t <= mp.mpf(float(T.h[0, 0]))+mp.mpf(10)**-20)
    return bad
71-Let $G=g-\cos m$, $\sigma=\frac12(x^2+y^2)-K=c-g\cos m$, $e=\frac12(x^2-y^2)$. Then $G\ge0$ because $n\le m$, and
72-$$G^2=(K+\sigma)^2-p^2=D^2+e^2,\qquad \sin^2m-x^2=G\cos m-e,\qquad \sin^2m-y^2=G\cos m+e,\tag{3}$$
73:$$(\sin^2m-x^2)(\sin^2m-y^2)=D^2-G^2\sin^2m .\tag{4}$$
74-*Proof.* $(1-g\cos m)^2-(1-\cos^2m)(1-g^2)=(g-\cos m)^2$ and $x^2y^2=D^2+p^2$ give the first. $x^2=1-g\cos m+e$ gives $\sin^2m-x^2=\cos m(g-\cos m)-e$. The product is $G^2\cos^2m-e^2=G^2-e^2-G^2\sin^2m$. $\square$
75-
--
77-
78-**Monotonicity.** For fixed $x,y$ the function $F_-$ depends on $D>0$ only, and
79:$$\frac{dF_-}{dD}=\frac{D}{G\sin m}-1,\qquad\text{so } F_- \text{ is nondecreasing in } D \text{ on } [D_1,\sqrt{x^2y^2}]\text{ if }\sin^2m\ge\max(x^2,y^2)\text{ at }D_1 .\tag{5}$$
80-*Proof.* From (2), $dS=(dG+\cos m\,d\sigma)/\sin m$. (Insert $dG=dg+\sin m\,dm$, $d\sigma=-\cos m\,dg+g\sin m\,dm$.) Here $d\sigma=0$ and $G\,dG=D\,dD$. As $D$ grows, $G$ grows and $g\cos m=1-\frac12(x^2+y^2)>0$ is fixed, so $g$ grows, $\cos m>0$ decreases and $\sin m$ grows. So the condition per
81-
115:**Lemma 7 (range of contacts).** Let $w_f>0$ and let the clipped root at $w=w_f$ exist with $T<0$, $G>0$, $\sin m>0$. Then every plus co
126:The last statement of the lemma is the inequality $T/c<0$ at $w=0.54$. It is proved by the program (Claim 2). There the root is computed
200:**Contact range (Claim 2).** $T/c<0$ at $w=0.54$ for $c,\kappa\in[0,1]$, $X\in[-1,1]$, $\kappa X\le0.8$.
204:- **Region F (Claim 3)**, moderate $\kappa$ (up to $0.8$ for $s_n\le0.15$, going down to 
[... 3279 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:39:38

````
command:
cd /WORK/PC-9011259/out; grep -n "FZ" verify.py | cut -c1-200; grep -n "^def mapcheck" -A 14 verify.py | tail -11 | cut -c1-260
cat > ../work/patch3.py <<'E'
p='src/identities.py';s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
R("(e*e+(K*de)**2, (K*Gam)**2))\n","(e*e+(K*de)**2, (K*Gam)**2), ((K*de)**2-(K*Gam*sm)**2, (sm*sm-a2)*(sm*sm-y2)), (K*K*(k*k-sn*sn), -K*K*c*c*lam*(1+ka)))\n")
R("def geometry():","""def face():
    \"\"\"Lemma 7: T/c on the curve S=S_0. the root condition is linear in sin(mu)/mu and is solved for it\"\"\"
    ka, X, W, R, S2 = rnd(5); sc = rnd(1)[0]; c = sc*sc; sn = (1-c*c).sqrt(); K = 1-c; b, P = V.setW(c, ka, X, W); q = 1-X*X; d = ka*c; eps = ka*d*q; N = W/(1-ka*X); g = 1-K*ka*ka*c*q*N; M = N*R; rho = eps*M/(1+c); mu = sn*rho; h = S2*S2/2
    C1 = 1-mu*mu*h; S1 = (N*sn*sn*C1-M*(1+sn*(C1-1)/mu))/(M*c-N*sn*sn*c*rho); s3 = (1-S1)/(mu*mu); seq = [(C1, S1), (None, S2)]; old = V.cossinc, V.s3f; V.cossinc, V.s3f = (lambda z: seq.pop(0)), (lambda z: s3)
    try: val, f = V.phiW(R, b, P)
    finally: V.cossinc, V.s3f = old
    DD, DS, smr = (c*(1-C1)+sn*mu*S1)/(K*eps*M), (sn*(C1-1)+c*mu*S1)/mu, C1+c*rho*S1; Sig = c*N+g*M*DD; Q = N-M*DD; T = c-2*Q+2*d*X*Sig-eps*(Sig*Sig-Q*Q)
    check('Lemma 7: T/c on the face against phiW', (val, R), (M*(1+DS), N*sn*sn*smr), (f.smr, smr), (c*f.T, T), (f.GK, 1-eps*Q)); check('WRONG: T/c with T', (f.T, T))
def geometry():""")
R("(contact, 20), ","(contact, 20), (face, 20), ")
open(p,'w').write(s)
E
python3 ../work/patch3.py && timeout 100 python3 -I src/identities.py 2>&1 | grep -v "^ok" | cut -c1-200; python3 -I src/identities.py | grep "Lemma [78]"

description:
Extend the identity test with the face formula and the action identity, and show the map check
````

### TOOL RESULT  2026-12-28T08:39:40

````
418:    return bool(ok) and FZ*FZ > WTOP*(1+1e-9) and WFACE <= WTOP
419:FZ = .735
520:    if kind == 'F': a = np.array(cell, float).T; o = np.ones(len(cell)); return cover([a[0], a[2], -o, 0*o], [a[1], a[3], o, FZ*o], lambda *a, tag: testF(*a, ch, tag), limit, book=book)
414-    ok &= Fr(.7)**4+Fr(.9)**2 >= 1                                                       # charts A and B overlap: c<=0.49 or sn<=0.9
415-    ok &= Fr(R1)**2 <= Fr(1, 16) and Fr(RP2)*(1-Fr(1e-12)) <= Fr(.3)**2                  # skipped boxes lie in region C or chart P
416-    ok &= Fr(.75)**2+Fr(.7)**2 >= 1 and Fr(S1) >= 16                                     # corner charts C1, C2, C3 overlap
417-    P = PIECES; ok &= P[0][1] == .25 and P[1][0] == .5 and min(p[0] for p in P if p[2]) == 0 and max(p[1] for p in P if p[2]) == .5 and tiles([(0, 1, p[0], p[1]) for p in P if p[2]], 1, zero, lambda s: .5)
418-    return bool(ok) and FZ*FZ > WTOP*(1+1e-9) and WFACE <= WTOP
419-FZ = .735
420-# ------------------------------------------------------------------ audit against the definition of the action, 50 digits
421-def audit(seed=7, n=60):
422-    import mpmath as mp; mp.mp.dps = 50; rng = np.random.default_rng(seed); one = lambda x: J(np.array([[float(x)]]), np.array([[float(x)]])); bad = []; cnt = 0; worst = mp.mpf(0); nK = nF = nC = 0
423-    def inside(x, v, what):
424-        nonlocal cnt; cnt += 1
rejected WRONG: T with +2Q  
rejected WRONG: T/c with T  
FAILED   condition 1: Lemma 8 relations (8 identities, 5 points) [[7], [7]]
rejected WRONG: omega with 1-d+kappa eta K  
FAILED   condition 2: Lemma 8 relations (8 identities, 5 points) [[7], [7]]
rejected WRONG: h1 with +X kappa h  
rejected WRONG: Rbar without the factor 1+k  
rejected WRONG: ellipse with 1/(1-s_n)  
114 identities checked in F_p, 2 unexpected results
ok       Lemma 7: T/c on the face against phiW (5 identities, 20 points) 
FAILED   condition 1: Lemma 8 relations (8 identities, 5 points) [[7], [7]]
FAILED   condition 2: Lemma 8 relations (8 identities, 5 points) [[7], [7]]
````

### TOOL CALL Bash  2026-12-28T08:39:49

````
command:
cd /WORK/PC-9011259/out; sed -i 's/(K\*K\*(k\*k-sn\*sn), -K\*K\*c\*c\*lam\*(1+ka))/(K*K*(k*k-sn*sn), K*K*c*c*lam*(1+ka))/' src/identities.py; python3 -I src/identities.py | tail -1
grep -n "RP2\|R1\b" verify.py | cut -c1-330; n=$(grep -n "^def skipped(" verify.py | cut -d: -f1); sed -n "$n,$((n+10))p" verify.py | cut -c1-300
python3 -c "
from fractions import Fraction as F
print(float(F(.09)-F(.3)**2), F(.09)*(1-F(1e-12))<=F(.3)**2)"

description:
Fix the sign typo and inspect the skip rule for chart P
````

### TOOL RESULT  2026-12-28T08:39:50

````
114 identities checked in F_p, 0 unexpected results
301:R1, RP2 = .25, .09
305:    if ch == 'A': return up(up(hi[0]*hi[0])+2*lam) <= R1*R1
306:    if ch == 'B': return up(up(hi[0]*hi[0])+lam) <= RP2*(1-1e-12)
415:    ok &= Fr(R1)**2 <= Fr(1, 16) and Fr(RP2)*(1-Fr(1e-12)) <= Fr(.3)**2                  # skipped boxes lie in region C or chart P
def skipped(lo, hi, ch):
    """boxes contained in region C (chart A) or in chart P (chart B)"""
    lam = up(1-lo[1])
    if ch == 'A': return up(up(hi[0]*hi[0])+2*lam) <= R1*R1
    if ch == 'B': return up(up(hi[0]*hi[0])+lam) <= RP2*(1-1e-12)
    return np.zeros(lo.shape[1], bool)
def coverK(ch, cells_, limit, cap=60, B=400, book=None):
    """base boxes: code 0,1 = bisected along that axis, 2 = skipped (inside region C or chart P), 4+j = accepted with X1=XS[j] and the
    recorded theta/2. contact pieces of an accepted base box: 1 = accepted, 0 = bisected. The certificate is used as in cover()"""
    a = np.array(cells_, float).reshape(-1, 4).T; lo, hi = a[[0, 2]], a[[1, 3]]; tot = 0; check = book is not None and book.data is not None
    while True:
3.3306690738754695e-18 True
````

### TOOL CALL Bash  2026-12-28T08:40:44

````
command:
cd /WORK/PC-9011259/out; cat > ../work/patch4.py <<'E'
p='verify.py';s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
R("R1, RP2 = .25, .09","R1, RP2 = .25, .0899")
R("<= RP2*(1-1e-12)","<= RP2")
R("Fr(RP2)*(1-Fr(1e-12)) <= Fr(.3)**2 ","Fr(RP2) <= Fr(.3)**2 ")
R("return bool(ok) and FZ*FZ > WTOP*(1+1e-9) and WFACE <= WTOP","return bool(ok) and Fr(FZ)**2 >= Fr(WTOP) and WFACE <= WTOP                          # regions F and K contain all w up to the face of Lemma 7")
open(p,'w').write(s)
E
python3 ../work/patch4.py; date -u; OMP_NUM_THREADS=1 python3 -I verify.py --search --jobs 10 > ../work/log/v4.txt 2>&1; echo search exit $?; grep -c PASS ../work/log/v4.txt; sed -n 2p ../work/log/v4.txt
(OMP_NUM_THREADS=1 timeout 600 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../work/log/v4_exit.txt) & 
cat > ../work/patch_proof.py <<'E'
import re
p='proof.md';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# 5: rename the quantity pi to chi
assert r'\chi' not in s
R(r"p=K\kappa\sqrt q\,\pi,\qquad \pi=",r"p=K\kappa\sqrt q\,\chi,\qquad \chi=")
R(r"gives $\pi$. Finally",r"gives $\chi$. Finally")
R(r"\big(\pi+\mathsf h\frac{\epsilon\pi+kD/K}",r"\big(\chi+\mathsf h\frac{\epsilon\chi+kD/K}")
R(r"\frac{\kappa^2q\mathsf hk\pi}{1+dX}.\quad\square$$",r"\frac{\kappa^2q\mathsf hk\chi}{1+dX}.$$"+"\n@@DET@@")
# 6: the steps of the normalised form
i=s.index(r"*Proof.* $|A'|^2$ corresponds to"); j=s.index(r"The second gives"+"\n",i)
s=s[:i]+r"""*Proof.* We go through the formulas one by one. Put $\mathsf t=\tan h=\kappa\sqrt q\,\mathsf h$, so $\cos^2h=1/(1+\kappa^2\mathsf h^2q)$.

(i) *Radius of $A'$.* $|A^*|^2=\frac{(A\cdot A^*)^2+(A\times A^*)^2}{x^2}=\frac{K^2(d^2q+k^2)}{K(1+dX)}=K(1-dX)$, since $d^2q+k^2=1-d^2X^2$. So
$$x'^2=\cos^2h\,[K(1+dX)+2\mathsf tKd\sqrt q+\mathsf t^2K(1-dX)]=K\big(1+d\,\cos^2h\,[X(1-\mathsf t^2)+2\mathsf t\sqrt q]\big).$$
Here $\cos^2h\,[X(1-\mathsf t^2)+2\mathsf t\sqrt q]=X+\cos^2h\,(2\mathsf t\sqrt q-2X\mathsf t^2)=X+2\kappa q\cos^2h\,\mathsf h(1-X\kappa\mathsf h)=X+2\kappa qh_1$.

(ii) *$\sigma'$ and $e'$.* By Lemma 5, $y^2=K(1+d(-X+2\kappa q\Sigma))$. Half the sum of $x'^2$ and $y^2$ is $K+Kd\kappa q(h_1+\Sigma)=K+K\epsilon\bar s$, and half the difference is $Kd(X+\kappa q(h_1-\Sigma))=Kd(X+\kappa q\bar r)$. Also $(X+\kappa q\bar r)^2=X^2+q(2X\kappa\bar r+\kappa^2q\bar r^2)=1+q\bar e$, because $X^2=1-q$.

(iii) *The products with $B$.* In the basis $A,JA$ we have $A^*=(Kd\sqrt q\,A+Kk\,JA)/x^2$. With $A\cdot B=p$, $A\times B=JA\cdot B=D$ and $JA\times B=-A\cdot B=-p$ this gives $A^*\cdot B=(Kd\sqrt q\,p+KkD)/x^2$ and $A^*\times B=(Kd\sqrt q\,D-Kk\,p)/x^2$. Insert $p=K\kappa\sqrt q\,\chi$ and $x^2=K(1+dX)$. Then
$$\frac{A'\cdot B}{\cos h}=p+\mathsf t\,A^*\cdot B=K\kappa\sqrt q\Big(\chi+\mathsf h\,\frac{\kappa dq\,\chi+kD/K}{1+dX}\Big),$$
which is $\mathsf P$, as $\kappa dq=\epsilon$.

(iv) *$G'$ and $D_1$.* By (3), $G'^2=(K+\sigma')^2-(A'\cdot B)^2=K^2[(1+\epsilon\bar s)^2-\kappa^2q\mathsf P]=K^2\bar G^2$ and $D_1^2=G'^2-e'^2=K^2[\bar G^2-d^2(1+q\bar e)]=K^2\bar D^2$. Since $\epsilon=\kappa^2qc$, $\bar G^2-1=\kappa^2q(2c\bar s+\kappa^2c^2q\bar s^2-\mathsf P)$. Division by $\bar G+1$ gives $\bar G=1+\kappa^2q\bar\gamma$.

(v) *Sign of $D_1$.* The second product in (iii) gives $\frac{D_1}{\cos h}=D+\mathsf t\,A^*\times B$. This is
"""+s[j+len("The second gives\n"):]
R("@@DET@@",r"The program proves that the right side is positive. $\square$")
R(r"Furthermore $\bar D-k=\kappa^2q\frac{\bar\gamma(\bar G+1)-c^2\bar e}{\bar D+k}$. Insert this and (8) into $F_--C_-=(S'-S_0)-(D_1-D_0)$ and divide:",
r"""Furthermore $\bar D^2-k^2=(\bar G^2-1)-d^2q\bar e=\kappa^2q[\bar\gamma(\bar G+1)-c^2\bar e]$, so $\bar D-k=\kappa^2q\frac{\bar\gamma(\bar G+1)-c^2\bar e}{\bar D+k}$. Insert this and (8) into $F_--C_-=(S'-S_0)-(D_1-D_0)$ and multiply by $s_n/(Kc^2\kappa^2q)$. The first term of (8) gives $\frac{K\kappa^2q\bar\gamma+cK\epsilon\bar s}{Kc^2\kappa^2q}=\frac{\bar\gamma}{c^2}+\bar s$. The determinants give $-\frac{s_n}{c^2}\cdot\frac{\bar\gamma(\bar G+1)-c^2\bar e}{\bar D+k}=-\frac{s_n\bar\gamma}{c^2}+s_n\bar R$ with $\bar R$ as below. Finally $\frac{\bar\gamma(1-s_n)}{c^2}=\frac{\bar\gamma}{1+s_n}$. So""")
R(r"From the quadratic equation for $g'$, with $j=\sqrt{K^2\bar G^2+4c(1-K\kappa^2q\bar s)}$ and $K^2+4c=(1+c)^2$, $\bar n=",
r"From $g'-\cos m'=K\bar G$ and $g'\cos m'=c-\sigma'=c(1-K\kappa^2q\bar s)$ we get $g'=\frac12(K\bar G+j)$ with $j=\sqrt{K^2\bar G^2+4c(1-K\kappa^2q\bar s)}$. So $2(1-g')=(1+c-j)-K\kappa^2q\bar\gamma$. With $K^2+4c=(1+c)^2$ one has $(1+c)^2-j^2=-K\kappa^2q\,[K\bar\gamma(\bar G+1)-4c\bar s]$. This gives $\bar n=")
R(r"Then $c-\cos m'=cK\kappa^2qL$ with $L=(\bar s-\bar n)/g'$. So",r"Then $c-\cos m'=c\,\frac{g'-1+K\kappa^2q\bar s}{g'}=cK\kappa^2qL$ with $L=(\bar s-\bar n)/g'$. So $\sin^2m'-s_n^2=(c-\cos m')(c+\cos m')$ and $K=s_n^2/(1+c)$ give")
R(r"The conditions $\sin m'\ge x'$ and $\sin m'\ge y$ are, after division by $Kc$,",r"By $s_n^2=K(1+c)$, $\sin^2m'=K(1+c)+cK\kappa^2qL(c+\cos m')$. Subtract $x'^2=K+Kc\kappa(X+2\kappa qh_1)$ or $y^2=K+Kc\kappa Y$. So the conditions $\sin m'\ge x'$ and $\sin m'\ge y$ are, after division by $Kc$,")
# 3,4,7: computation section
R("If a square root has an argument interval that touches zero, its derivative bound is infinite and only the natural bound is used.",
"If the argument interval of a square root reaches zero or below, the root of the positive part is used, its derivative is enclosed by $[0,\\infty]$ (this contains the derivative $0$ of the clipped part), and only the natural bound remains finite and is used.")
R("So the final answer does not depend on how auxiliary points ($\\varpi$, $X_1$, $\\vartheta$) were chosen.",
"""So the final answer does not depend on how auxiliary points ($\\varpi$, $X_1$, $\\vartheta$) were chosen.

**Certificate.** The file `certificate.npz` stores the result of the search: for each group of cells the bisection tree (for each box the axis of its bisection, or the statement that it is accepted) and the auxiliary choice of each accepted box. `verify.py` rebuilds the boxes from the cells in its own text and the tree, tests the inequalities on every box that the file declares accepted, and searches nothing. The two halves of a bisected box are always both kept. A box is left out only if the program itself confirms that it lies in region C or chart P, or outside $\\kappa X\\le0.8$ in Claim 2. The certificate has to be used up exactly at the end. So a wrong certificate can only make the program fail. The inequality functions are shared by the search and the check. They are tested separately by Claim 6 and by the exact identity test below.

**Decimal constants.** Parameters such as $0.54$, $0.735$, $0.8$, $0.3$ and the cell borders mean the binary double nearest to the printed decimal. Nothing depends on the decimal value. The same double is used on both sides of each border. In Claim 2 the face is this double $w_f$, and the regions treat all $w\\le w_f$. That $0.735^2\\ge0.54$, that the skipped boxes lie in chart P ($c+\\lambda\\le0.0899\\le0.3^2$), and that the cells cover the parameter square are checked for these doubles in exact fractions.""")
i=s.index("Then $K,\\lambda,1-d,k^2,M,T$ are"); j=s.index("Chart C1 has",i)
s=s[:i]+"The formulas without the powers of $\\mathsf s$ are written out below. "+s[j:]
i=s.index("**Audit (Claim 6).**")
s=s[:i]+r"""**The rescaled formulas of region C.** A hat marks a quantity divided by its power of $\mathsf s$:
$$s_n=\mathsf s\hat s_n,\ \ \lambda=\mathsf s^2\hat\lambda,\ \ K=\mathsf s^2\hat K,\ \ 1-d=\mathsf s^2\hat\omega_0,\ \ k=\mathsf s\hat k,\ \ M=\mathsf s^2\hat M,\ \ T=\mathsf s^2\hat T,\ \ D/K=\mathsf s\hat D,\ \ \sin\vartheta=\mathsf s\hat s_1 .$$
Here $\hat K=\hat s_n^2/(1+c)$, $\hat\omega_0=\hat\lambda+\kappa\hat K$ (from $1-d=\lambda+\kappa K$) and $\hat k^2=\hat\omega_0(1+d)$.

*Contact equation.* From (6) and the equal form of $T$ after Lemma 5, with $1-2w=\mathsf s^2a_2$,
$$\hat M(1+\mathrm{DS})=N\hat s_n^2\frac{\sin m}{s_n}-\frac{\hat s_n\hat T}{\hat D+\hat k},\qquad \hat D^2=\hat k^2+\epsilon\hat T,\qquad \hat f=(1+g)\hat M\,\mathrm{DD}-\hat KN,$$
$$\hat T=a_2-\hat K-2w\frac{\kappa X\hat s_n^2}{1-\kappa X}+2\hat M\,\mathrm{DD}(1+gdX)-\epsilon\hat f(2\Sigma-\mathsf s^2\hat f).$$
Here $\Sigma-Q=\mathsf s^2\hat f$ and $\Sigma+Q=2\Sigma-\mathsf s^2\hat f$.

*Condition 1.* $\eta=\frac12(1+X_1)$ and $\delta'=\frac{ax_1}K\sin\vartheta=\mathsf s\hat\delta$ with $\hat\delta^2=(1+d)(\mathsf s^2\hat\omega_0+2d\eta)\hat s_1^2$. The numerator in $\omega$ has the factor $\mathsf s^2$, so $\omega=\mathsf s^2\hat\omega$ with
$$\hat\omega=\Big(1+\frac{1-K\kappa\eta}{g'}\Big)\frac{\hat\delta^2-(\hat\omega_0-\kappa\eta\hat K)(d(1-\eta)+1-\kappa\eta)}{(\Gamma+1-\kappa\eta)(1+c/g')g'} .$$
In $s_n\mathcal Q$ and in $\frac{s_n(1+\kappa)}{k+s_n}$ one factor $\mathsf s$ cancels, because $\sin m'=\mathsf s\hat s_n\sqrt{1+c^2\omega/(1+c)}$. So the bound of Lemma 8 is $\mathsf s^2$ times
$$\hat\lambda\,(\mathcal B-\hat s_n\hat{\mathcal Q})+c\,\hat\omega(\mathcal A-\hat s_n\hat{\mathcal Q}),\qquad \mathcal B=\frac{\hat s_n(1+\kappa)}{\hat k+\hat s_n},\quad \hat{\mathcal Q}=\mathsf s\mathcal Q .$$

*Condition 2.* $\eta=\frac12(1+Y)=\frac12(1-X)+\kappa q\Sigma$ with $X=X_1$. From $K\kappa^2cq N=1-g$ one gets $\Sigma=N-\mathsf s^2\hat h$ with $\hat h=\hat KN-g\hat M\,\mathrm{DD}$. From $2w=1-\mathsf s^2a_2$ and $\frac{\kappa(1-X)}{1-\kappa X}=1-\frac{\lambda}{1-\kappa X}$ one gets
$$1-\eta=\mathsf s^2\hat e,\qquad \hat e=\tfrac12(1+X)\big(\hat a+a_2-\mathsf s^2\hat aa_2\big)+\kappa q\hat h,\qquad \hat a=\frac{\hat\lambda}{1-\kappa X}.$$
The determinant is $\delta'=\frac{ay\cos(u+\vartheta)}K=\frac a{x_1}\big(\frac DK\cos\vartheta-\frac pK\sin\vartheta\big)=\mathsf s\hat\delta$ with $\hat\delta=\sqrt{\frac{1+d}{1+dX}}\,(\hat D\cos\vartheta-\kappa\sqrt q\,\chi\,\hat s_1)$. Further $1-\kappa\eta=\mathsf s^2\hat e_1$ with $\hat e_1=\hat e+\hat\lambda\eta$, and $\Gamma=\mathsf s\hat\Gamma$ with $\hat\Gamma^2=(\mathsf sd\hat e)^2+\hat\delta^2$. Now the numerator of $\omega$ is of order $\mathsf s^2$ and its denominator of order $\mathsf s$, so $\omega=\mathsf s\hat\omega$ with
$$\hat\omega=\Big(1+\frac{1-K\kappa\eta}{g'}\Big)\frac{\hat\delta^2-\mathsf s^2(\hat\omega_0-\kappa\eta\hat K)(d\hat e+\hat e_1)}{(\hat\Gamma+\mathsf s\hat e_1)(1+c/g')g'},\qquad s_n\mathcal Q=\hat s_n\,\frac{\mathsf s^2(2\hat e_1-\hat\lambda)+\mathsf sc\hat\omega}{\hat\delta+\mathsf s\hat\Gamma\,\hat s_n\sqrt{1+c^2\omega/(1+c)}} .$$
The bound of Lemma 8 is $\mathsf s$ times $\mathsf s\hat\lambda(\mathcal B-s_n\mathcal Q)+c\hat\omega(\mathcal A-s_n\mathcal Q)$. The condition $\sin m'\ge a$ is $\lambda+c\omega\ge0$, which is $\hat\lambda+c\hat\omega\ge0$ in condition 1 and $\mathsf s\hat\lambda+c\hat\omega\ge0$ in condition 2. For $\mathsf s>0$ these are equivalent to the hypotheses of Lemma 9. In region K the program uses the same formulas with $\mathsf s=1$.

**Exact identity test.** `src/identities.py` calls the formula functions of `verify.py` with elements of the prime field with $2^{61}-1$ elements in place of intervals and compares the results exactly with the formulas of Lemmas 5, 7 and 8, of Section 6 and of this section. Square roots are exact roots in the field, with random signs. All 114 identities hold at all random points, and five wrong variants are rejected. A false identity would survive one point only with a probability of about $10^{-15}$. This confirms the written algebra and its transcription. The derivations above are the proof.

"""+s[i:]
open(p,'w').write(s)
E
python3 ../work/patch_proof.py; grep -n ';' proof.md | head; grep -n '\\pi' proof.md | cut -c1-110 | tail -12; wait; cat ../work/log/v4_exit.txt; cut -c1-210 check_output.txt; ls -la . | awk '{print $5,$9}'

description:
Tighten border constants, search again, run the final one-core check, and edit the proof

timeout:
400000
````

### TOOL RESULT  2026-12-28T08:42:48

````
Mon Dec 28 08:40:44 UTC 2026
search exit 0
7
search: 1014090 boxes tested, complete: True, 12 s
111:**Lemma 6.** For fixed $x$ and $g=\cos n\in[0,1]$ the function $\Psi(m)=m+g\sin m+\max(D,D_0)$ is strictly
113:*Proof.* The derivative of $m+g\sin m$ is $1+g\cos m>0$ for $m<\pi$. Where $D>D_0$, differentiate $D^2=G^2
122:*Case $m(N_1)<\pi/2$.* $S_0=m+g\sin m\le m+\sin m$ gives $m(N_1)\ge m_0$. So $\sin m\ge s_n>a\ge x$ (as $s
124:*Case $m(N_1)\ge\pi/2$.* At the contact $1-g_c\cos m_c=\frac12(x^2+y^2)<1$, so $m_c<\pi/2$. Let $N_2<N_c$ 
141:With $\zeta=\sin^2m$, $d\Lambda=2\cos^2m\,dm=\sqrt{(1-\zeta)/\zeta}\,d\zeta$ on $(0,\pi/2]$. Substituting 
147:**Lemma 9.** Fix $(m_0,\kappa)$. Suppose there are $X_1\in(-1,1)$ and $\vartheta\in(0,\pi/2)$ such that, w
154:*Proof.* Let $r(0)=b$, so $r(\pi/2)=a$. Let $M_*$ be the boundary point at angle $\pi/2$. Choose $\theta_1
156:Let $B$ be the plus contact of $A_1$, at angle $\theta_1+\frac\pi2+z$, $|z|=u$. By Lemmas 3(c) and 5 it is
168:*Proof.* Since $r$ is not constant, there is an angle, which we call $0$, with $r(0)=b$ and $r>b$ on some 
172:So $\varphi$ has a positive maximum at some $x\in(b,a)$. Let $A$ be the boundary point at the angle $\thet
205:*Bounds for $E_1,E_2$.* Let $1-g'=K\kappa^2q\,\bar n$. From $g'-\cos m'=K\bar G$ and $g'\cos m'=c-\sigma'=
253:Suppose the table is not a circle and both circles exist. Its parameters satisfy $0<m_0<\frac\pi2$ and $0<
[1]+  Done                    ( OMP_NUM_THREADS=1 timeout 600 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../work/log/v4_exit.txt )
exit 0
numpy 2.3.4 python 3.12.9
CLAIM 1: PASS  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, 66 rational parameter pairs, general identity in proof.md)
CLAIM 2: PASS  T<0 on the face w=0.54 for all c, kappa in [0,1], X in [-1,1] with kappa X<=0.8 (18796 certificate boxes checked, 2 s)
CLAIM 3: PASS  region F: every plus contact violates the minus bound at a later ellipse point (40 cells, 259408 certificate boxes checked, 19 s)
CLAIM 4: PASS  region K: the two step inequalities hold (99 cells, 76956 certificate boxes checked, 26 s). Regions F, K, C cover all (m0,kappa): yes (exact)
CLAIM 5: PASS  region C, sin(m0)^2+2(1-kappa)<=1/16: the rescaled two step inequalities hold, field zero included (4364 certificate boxes checked, 2 s)
CLAIM 6: PASS  audit at 50 digits against the definition of the action: 5044 enclosures correct, contacts tested (F,K,C)=(61, 61, 60), face formula errors 0 []
NEGATIVE CONTROL: correctly rejected: ellipse comparison with the later point moved back to the contact point
NEGATIVE CONTROL: correctly rejected: two step test with the angle theta twenty to thirty times too small
NEGATIVE CONTROL: correctly rejected: contact range w<0.45 instead of w<0.54
NEGATIVE CONTROL: correctly rejected: corner cover with theta=1.5 r instead of 0.4 r
NEGATIVE CONTROL: correctly rejected: certificate that declares an undivided cell of region F accepted
NEGATIVE CONTROL: correctly rejected: certificate with the angles theta of region K divided by 20
What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.
total time 76 s with 1 process(es)
ALL CLAIMS PASS
 
4096 .
4096 ..
5069 README.md
190978 certificate.npz
1700 check_output.txt
3159 log.md
46324 proof.md
3940 summary.json
4096 runs
3059 sources.md
4096 src
48041 verify.py
````

### TOOL CALL Bash  2026-12-28T08:42:55

````
command:
cd /WORK/PC-9011259/out; date -u; grep -n "RP2" verify.py | cut -c1-120; stat -c '%y %s %n' verify.py certificate.npz check_output.txt proof.md; wc -c check_output.txt; cat ../work/log/v4_exit.txt; sha256sum certificate.npz verify.py | cut -c1-80

description:
Confirm the edit, time stamps and sizes
````

### TOOL RESULT  2026-12-28T08:42:55

````
Mon Dec 28 08:42:55 UTC 2026
301:R1, RP2 = .25, .0899
306:    if ch == 'B': return up(up(hi[0]*hi[0])+lam) <= RP2
415:    ok &= Fr(R1)**2 <= Fr(1, 16) and Fr(RP2) <= Fr(.3)**2                  # skipped boxes lie in region C or chart 
2026-12-28 08:40:44.816952901 +0000 48041 verify.py
2026-12-28 08:40:56.993088023 +0000 190978 certificate.npz
2026-12-28 08:42:48.018319660 +0000 1700 check_output.txt
2026-12-28 08:41:31.701473137 +0000 46324 proof.md
1700 check_output.txt
exit 0
f1b31d00852f79217dbe745b52312d6b88558cab99ca3de3de46f58876f47ad1  certificate.np
f62364eeb57e97b0eee5e418c99b2da72469f7fd8af31f6d0aff763e32fcbe89  verify.py
````

### TOOL CALL Bash  2026-12-28T08:43:00

````
command:
cd /WORK/PC-9011259; cat > work/damage.py <<'E'
# damage the certificate in many random ways: each damaged group must be rejected, or still be a valid cover (then all leaves pass)
import importlib.util,sys,numpy as np
sys.dont_write_bytecode=True
sp=importlib.util.spec_from_file_location('verify','out/verify.py');V=importlib.util.module_from_spec(sp);sp.loader.exec_module(V)
z=np.load('out/certificate.npz');raw={k:z[k] for k in z.files};rng=np.random.default_rng(1);G=V.groups()
print({k:(v.dtype.str,v.shape) for k,v in list(raw.items())[:4]},len(raw))
res={}
for kind in 'WCFK':
    g=min([x for x in G if x[1]==kind],key=lambda g:sum(len(a) for k,a in raw.items() if k.split('_')[0]==g[0])); d0={k.split('_')[1]:a for k,a in raw.items() if k.split('_')[0]==g[0]}
    r=V.job((g,d0)); res[kind,'intact']=r[4]
    key='base' if kind=='K' else 'code'
    for name in ('truncate','extend','leaf_early','skip_all'):
        d={k:a.copy() for k,a in d0.items()}
        if name=='truncate': d[key]=d[key][:-1]
        if name=='extend': d[key]=np.append(d[key],d[key][-1:])
        if name=='leaf_early': i=np.nonzero(d[key]<2)[0][0]; d[key][i]=4
        if name=='skip_all': d[key][:]=2
        res[kind,name]=V.job((g,d))[4]
for k,v in res.items(): print(k,v)
E
OMP_NUM_THREADS=1 timeout 100 python3 -I work/damage.py 2>&1 | tail -24

description:
Damage the certificate in several ways and confirm rejection
````

### TOOL CALL Bash  2026-12-28T08:43:03

````
command:
cd /WORK/PC-9011259/out; mkdir -p runs; timeout 100 python3 -I src/identities.py > runs/identities.txt 2>&1; echo "exit $?"; tail -1 runs/identities.txt; grep -n "verify\|import" src/independent_test.py | head; python3 -I /TOOLS/list_issues.py PC-9011259 2>&1 | tail -4 | cut -c1-300; python3 -I /TOOLS/list_issues.py PC-9011259 --comments 11259 2>&1 | tail -4 | cut -c1-300; sed -n 175,204p proof.md | cut -c1-420

description:
Save the identity test output, check public issues, and reread the edited proof
````

### TOOL RESULT  2026-12-28T08:43:20

````
{'g1_code': ('|u1', (15,)), 'g2_code': ('|u1', (21,)), 'g4_code': ('|u1', (863,)), 'g5_code': ('|u1', (2209,))} 43
('W', 'intact') True
('W', 'truncate') False
('W', 'extend') False
('W', 'leaf_early') False
('W', 'skip_all') False
('C', 'intact') True
('C', 'truncate') False
('C', 'extend') False
('C', 'leaf_early') False
('C', 'skip_all') False
('F', 'intact') True
('F', 'truncate') False
('F', 'extend') False
('F', 'leaf_early') False
('F', 'skip_all') False
('K', 'intact') True
('K', 'truncate') False
('K', 'extend') False
('K', 'leaf_early') False
('K', 'skip_all') False
````

### TOOL RESULT  2026-12-28T08:43:22

````
exit 0
114 identities checked in F_p, 0 unexpected results
2:It shares no formula and no code with verify.py.  Usage: python3 -I independent_test.py SEED N
8:import sys
9:import numpy as np
0 issue(s) name PC-9011259
0 issue(s) name PC-9011259
$$h_1=\frac{\mathsf h(1-X\kappa\mathsf h)}{1+\kappa^2\mathsf h^2q},\quad \bar s=h_1+\Sigma,\quad \bar r=h_1-\Sigma,\quad \mathsf P=\frac{\big(\chi+\mathsf h\frac{\epsilon\chi+kD/K}{1+dX}\big)^2}{1+\kappa^2\mathsf h^2q},\quad \bar e=2X\kappa\bar r+\kappa^2q\bar r^2-1,$$
$$\bar G=\sqrt{(1+\epsilon\bar s)^2-\kappa^2q\mathsf P},\quad \bar\gamma=\frac{2c\bar s+\kappa^2c^2q\bar s^2-\mathsf P}{\bar G+1},\quad \bar D=\sqrt{\bar G^2-d^2(1+q\bar e)}.$$
Then $x'^2=K(1+d(X+2\kappa qh_1))$, $\sigma'=K\epsilon\bar s$, $e'=Kd(X+\kappa q\bar r)$, $A'\cdot B=K\kappa\sqrt{q\mathsf P}$ in absolute value, $G'=K\bar G=K(1+\kappa^2q\bar\gamma)$, $D_1=K\bar D$. *Proof.* We go through the formulas one by one. Put $\mathsf t=\tan h=\kappa\sqrt q\,\mathsf h$, so $\cos^2h=1/(1+\kappa^2\mathsf h^2q)$.

(i) *Radius of $A'$.* $|A^*|^2=\frac{(A\cdot A^*)^2+(A\times A^*)^2}{x^2}=\frac{K^2(d^2q+k^2)}{K(1+dX)}=K(1-dX)$, since $d^2q+k^2=1-d^2X^2$. So
$$x'^2=\cos^2h\,[K(1+dX)+2\mathsf tKd\sqrt q+\mathsf t^2K(1-dX)]=K\big(1+d\,\cos^2h\,[X(1-\mathsf t^2)+2\mathsf t\sqrt q]\big).$$
Here $\cos^2h\,[X(1-\mathsf t^2)+2\mathsf t\sqrt q]=X+\cos^2h\,(2\mathsf t\sqrt q-2X\mathsf t^2)=X+2\kappa q\cos^2h\,\mathsf h(1-X\kappa\mathsf h)=X+2\kappa qh_1$.

(ii) *$\sigma'$ and $e'$.* By Lemma 5, $y^2=K(1+d(-X+2\kappa q\Sigma))$. Half the sum of $x'^2$ and $y^2$ is $K+Kd\kappa q(h_1+\Sigma)=K+K\epsilon\bar s$, and half the difference is $Kd(X+\kappa q(h_1-\Sigma))=Kd(X+\kappa q\bar r)$. Also $(X+\kappa q\bar r)^2=X^2+q(2X\kappa\bar r+\kappa^2q\bar r^2)=1+q\bar e$, because $X^2=1-q$.

(iii) *The products with $B$.* In the basis $A,JA$ we have $A^*=(Kd\sqrt q\,A+Kk\,JA)/x^2$. With $A\cdot B=p$, $A\times B=JA\cdot B=D$ and $JA\times B=-A\cdot B=-p$ this gives $A^*\cdot B=(Kd\sqrt q\,p+KkD)/x^2$ and $A^*\times B=(Kd\sqrt q\,D-Kk\,p)/x^2$. Insert $p=K\kappa\sqrt q\,\chi$ and $x^2=K(1+dX)$. Then
$$\frac{A'\cdot B}{\cos h}=p+\mathsf t\,A^*\cdot B=K\kappa\sqrt q\Big(\chi+\mathsf h\,\frac{\kappa dq\,\chi+kD/K}{1+dX}\Big),$$
which is $\mathsf P$, as $\kappa dq=\epsilon$.

(iv) *$G'$ and $D_1$.* By (3), $G'^2=(K+\sigma')^2-(A'\cdot B)^2=K^2[(1+\epsilon\bar s)^2-\kappa^2q\mathsf P]=K^2\bar G^2$ and $D_1^2=G'^2-e'^2=K^2[\bar G^2-d^2(1+q\bar e)]=K^2\bar D^2$. Since $\epsilon=\kappa^2qc$, $\bar G^2-1=\kappa^2q(2c\bar s+\kappa^2c^2q\bar s^2-\mathsf P)$. Division by $\bar G+1$ gives $\bar G=1+\kappa^2q\bar\gamma$.

(v) *Sign of $D_1$.* The second product in (iii) gives $\frac{D_1}{\cos h}=D+\mathsf t\,A^*\times B$. This is
$$\frac{D_1}{K\cos h}=\frac DK\Big(1+\frac{\epsilon\mathsf h}{1+dX}\Big)-\frac{\kappa^2q\mathsf hk\chi}{1+dX}.$$
The program proves that the right side is positive. $\square$

Let $m'=m_0+\mu'$. The identity
$$S'-S_0=\frac{(G'-K)+c\sigma'}{s_n}-\frac{(1-\cos\mu')(g'+c)}{s_n}+(\mu'-\sin\mu')\tag{8}$$
holds. *Proof.* Multiply by $s_n$ and insert $G'-K=g'-\cos m'-1+c$ and $c\sigma'=c^2-cg'\cos m'$. With $c\cos\mu'-s_n\sin\mu'=\cos m'$ the right side becomes $s_n\mu'-s_n^2+g'(\cos\mu'-c\cos m')$, and $\cos\mu'-c\cos m'=s_n\sin m'$. $\square$

Furthermore $\bar D^2-k^2=(\bar G^2-1)-d^2q\bar e=\kappa^2q[\bar\gamma(\bar G+1)-c^2\bar e]$, so $\bar D-k=\kappa^2q\frac{\bar\gamma(\bar G+1)-c^2\bar e}{\bar D+k}$. Insert this and (8) into $F_--C_-=(S'-S_0)-(D_1-D_0)$ and multiply by $s_n/(Kc^2\kappa^2q)$. The first term of (8) gives $\frac{K\kappa^2q\bar\gamma+cK\epsilon\bar s}{Kc^2\kappa^2q}=\frac{\bar\gamma}{c^2}+\bar s$. The determinants give $-\frac{s_n}{c^2}\
$$\frac{s_n(F_--C_-)}{Kc^2\kappa^2q}=\frac{\bar\gamma}{1+s_n}+s_n\bar R+\bar s-E_1+E_2,\qquad \bar R=\frac{\bar\gamma(\bar D+k-\bar G-1)+c^2\bar e}{c^2(\bar D+k)},$$
where $E_1$, $E_2$ come from the last two terms of (8). Since $(\bar G+\bar D)(\bar D-\bar G)=-\kappa^2c^2(1+q\bar e)$, $(k-1)
[... 431 more characters cut ...]
````

## ASSISTANT  2026-12-28T08:43:28

The edit took effect and the output is fresh. All 16 damaged certificates are rejected, and there are still no public issues on the problem. Now the remaining deliverables.

### TOOL CALL Bash  2026-12-28T08:43:36

````
command:
cd /WORK/PC-9011259; cat > work/patch5.py <<'E'
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,a[:60],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[(r"which is $\mathsf P$, as $\kappa dq=\epsilon$.",r"With $\kappa dq=\epsilon$ and $\cos^2h=1/(1+\kappa^2\mathsf h^2q)$ this gives $(A'\cdot B)^2=K^2\kappa^2q\,\mathsf P$."),
 ("five wrong variants are rejected","six wrong variants are rejected")])
ed('out/README.md',[("`verify.py` proves these inequalities by interval arithmetic with outward rounding on the whole parameter range.","`verify.py` proves these inequalities by interval arithmetic with outward rounding on the whole parameter range. It checks a stored certificate (`certificate.npz`) and does not search."),
 ("    python3 -I verify.py            # one core, a few minutes\n    python3 -I verify.py --jobs 8   # the same work on 8 processes\n",
  "    python3 -I verify.py            # checks certificate.npz, one core, about 80 seconds\n    python3 -I verify.py --jobs 8   # the same check on 8 processes\n    python3 -I verify.py --search   # finds the certificate again (overwrites the file), then checks it\n    python3 -I src/identities.py    # exact test of the algebra, one second\n"),
 ("runs four negative controls that must be rejected","runs six negative controls that must be rejected (two of them are damaged certificates)"),
 ("Each accepted box is checked by itself, and the choices of auxiliary points are not trusted.",
  "The certificate holds the bisection trees and the auxiliary choices, 359524 accepted boxes in total. The program rebuilds each box from its own list of cells and tests the inequalities on it. The choices are not trusted, and a wrong certificate can only make the check fail. The inequality functions are the same in the search and in the check.\n\nDecimal parameters such as 0.54 mean the nearest binary double, the same one on both sides of each border. The theorem does not depend on them.\n\n`src/identities.py` runs the formula functions of `verify.py` in exact arithmetic of a prime field and compares them with the formulas of `proof.md`. All 114 identities hold and six wrong variants are rejected (`runs/identities.txt`)."),
])
ed('work/mkres.py',[("on about one million boxes, checks exactly","on the 359524 boxes of a stored certificate without a search, checks exactly") if False else ("proves the inequalities by branch and bound with outward rounded intervals on about one million boxes","proves the inequalities with outward rounded intervals on the 359524 boxes of a stored certificate (it does not search)"),
 ("rejects four negative controls","rejects six negative controls, two of them damaged certificates")])
E
python3 work/patch5.py; grep -n "checker_note" -A3 work/mkres.py | cut -c1-600; grep -n "Claim 6 is a test" work/mkres.py | cut -c1-250; grep -n "open(\|argv" work/mkres.py
date -u; (cd out; time timeout 110 python3 -I src/independent_test.py 11 600 2>&1 | tail -3); head -5 out/runs/independent_test.txt

description:
Update README, proof and result generator, and rerun the independent test with a new seed

timeout:
120000
````

### TOOL RESULT  2026-12-28T08:43:56

````
8:checker_note="verify.py proves the inequalities with outward rounded intervals on the 359524 boxes of a stored certificate (it does not search), checks exactly that the regions cover all parameters, compares its formulas with the definition of the action at 50 digits, and rejects six negative controls, two of them damaged certificates. The reduction to these inequalities is a written proof in proof.md.",
9-sources=[
10-"M. Bialy, Magnetic billiards: duality and magnetic Radon property, arXiv:2610.33782, https://arxiv.org/abs/2610.33782, the question (Section 14, item 1), the setting, Theorems 1.1 and 1.2",
11-"X. Zhang and Z. Cui, Can both magnetic fours coexist?, https://github.com/DelicateNorman/opposite-magnetic-fours (commit 62808fe), the reduction to two action bounds, perpendicular partners at extrema, the near-disk case and one excluded box",
18:"Computer assisted: Claims 2 to 5 are interval proofs, the lemmas that connect them to the theorem are written proofs. Claim 6 is a test.",
24:t=json.dumps(d,indent=1,ensure_ascii=False);assert ';' not in t and '\\\\,' not in t;open('out/summary.json','w').write(t+'\n');print(len(d['title']),len(re.findall(r'[.] ',d['result']))+1)
Mon Dec 28 08:43:36 UTC 2026
seed 11: ellipse test 357 cases, 40132 contacts, smallest excess 5.60e-06. two step test 243 cases, smallest excess 6.45e-05. failures 0 []

real	0m19.719s
user	0m19.692s
sys	0m0.020s
seed 1: ellipse test 128 cases, 14185 contacts, smallest excess 4.22e-05. two step test 72 cases, smallest excess 6.98e-04. failures 0 []
seed 2: ellipse test 121 cases, 13669 contacts, smallest excess 1.65e-05. two step test 79 cases, smallest excess 8.41e-04. failures 0 []
seed 3: ellipse test 127 cases, 15099 contacts, smallest excess 3.21e-05. two step test 73 cases, smallest excess 5.57e-04. failures 0 []
seed 4: ellipse test 111 cases, 13485 contacts, smallest excess 2.41e-05. two step test 89 cases, smallest excess 1.01e-03. failures 0 []
seed 5: ellipse test 119 cases, 14544 contacts, smallest excess 1.68e-05. two step test 81 cases, smallest excess 2.18e-04. failures 0 []
````

### TOOL CALL Bash  2026-12-28T08:44:09

````
command:
cd /WORK/PC-9011259
OMP_NUM_THREADS=1 python3 -I out/src/independent_test.py 11 600 | tail -1 >> out/runs/independent_test.txt; tail -2 out/runs/independent_test.txt | cut -c1-120
sed -i 's/for 2000 random parameters (no failure)/for 2600 random parameters (no failure)/' out/README.md
python3 - <<'E'
p='work/mkres.py';s=open(p).read()
a='"Computer assisted: Claims 2 to 5 are interval proofs, the lemmas that connect them to the theorem are written proofs. Claim 6 is a test.",'
assert s.count(a)==1
s=s.replace(a,a+'\n"Tests beside the proof: 114 exact identities between the formulas of the program and of the text (src/identities.py), and 2600 random cases from the definition of the action (src/independent_test.py). No failure.",')
open(p,'w').write(s)
E
python3 work/mkres.py
T=$(date -u '+%Y-%m-%d %H:%M UTC')
cat >> out/log.md <<E
- $T (revision after the report). All points of the report handled.
  1. Rounding: the last subtraction in the test of region F and the denominator of the cubic remainder are now rounded outward.
  2. The derivative enclosure of the square root now contains 0 when its argument interval reaches zero.
  3. Decimal constants: the text says that they mean the nearest double, used on both sides of each border. The border tests for w and for chart P are now exact fractions. The border of chart P moved from 0.09 to 0.0899.
  4. The quantity that shared its letter with the number pi is now called chi.
  5. Section 6 and the rescaled formulas of region C are written out step by step. New exact identity test in src/identities.py: 114 identities hold, six wrong variants are rejected. A first version with symbolic algebra was slow and had a bug for expressions that are already zero. It was replaced by exact arithmetic in a prime field.
  6. The search now writes certificate.npz. The checker reads it and does not search. Sixteen damaged certificates were rejected in a separate test, two are part of the checker.
- $T. Final run on one core (finished 08:42 UTC): all six claims pass, six negative controls rejected, 359524 boxes, 76 s, exit code 0. Independent test repeated with a new seed: 600 more cases, no failure. Public issue search repeated: no issue names this problem.
E
cat >> notes.md <<'E'
Revision done: verify.py (certificate mode), certificate.npz, src/identities.py, proof/README/summary.json/log updated. work/damage.py = certificate damage test. Verdict stays [setup value].
E
find out -name __pycache__; echo "-- semicolons"; grep -n ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json | head -5; echo "-- names"; grep -rniE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user' out --include='*' | cut -c1-150 | head; echo "-- stale"; grep -rnE 'one million|four negative|2000 random|box \$?[0-9]+ boxes' out/README.md out/proof.md out/summary.json; python3 -I -m json.tool out/summary.json > /dev/null && echo json ok; tail -5 out/check_output.txt; ls out out/src out/runs; [ out/verify.py -ot out/check_output.txt ] && echo fresh; tail -5 out/README.md | head -3 | cut -c1-100

description:
Regenerate summary.json, write the log, and run the final text checks
````

### TOOL RESULT  2026-12-28T08:44:29

````
seed 10: ellipse test 134 cases, 15460 contacts, smallest excess 4.33e-05. two step test 66 cases, smallest excess 7.85e
seed 11: ellipse test 357 cases, 40132 contacts, smallest excess 5.60e-06. two step test 243 cases, smallest excess 6.45
101 8
-- semicolons
-- names
-- stale
json ok
NEGATIVE CONTROL: correctly rejected: certificate that declares an undivided cell of region F accepted
NEGATIVE CONTROL: correctly rejected: certificate with the angles theta of region K divided by 20
What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.
total time 76 s with 1 process(es)
ALL CLAIMS PASS
out:
README.md
certificate.npz
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
identities.txt
independent_test.txt

out/src:
identities.py
independent_test.py
fresh
- New here: the exact curvature at the extrema, the ellipse comparison, the two step comparison with

## What stays open
````

## ASSISTANT  2026-12-28T08:44:30

Done.
